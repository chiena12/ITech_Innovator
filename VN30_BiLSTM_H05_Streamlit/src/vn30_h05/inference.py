from pathlib import Path
import os
import joblib
import numpy as np
import pandas as pd
import torch

from configs.h05_feature_manifest import FEATURES, LOOKBACK, HORIZON
from .model import BiLSTMRegressor

class ModelNotReady(RuntimeError):
    pass

class H05Predictor:
    """Load the trusted self-contained bundle exported by the H05 packaging notebook."""
    def __init__(self, bundle_path=None, device=None):
        default = Path(__file__).resolve().parents[2] / "artifacts/model/H05_BiLSTM_inference_bundle.joblib"
        self.bundle_path = Path(bundle_path or os.getenv("MODEL_BUNDLE_PATH", str(default)))
        requested = device or os.getenv("DEVICE", "cpu")
        self.device = torch.device(requested if requested == "cpu" or torch.cuda.is_available() else "cpu")
        self.bundle = None
        self.model = None

    def load(self):
        if not self.bundle_path.is_file():
            raise ModelNotReady(f"Bundle not found: {self.bundle_path}")
        # joblib/pickle may execute code: only load your own trusted Drive-exported bundle.
        b = joblib.load(self.bundle_path)
        required = {"architecture","horizon","lookback","n_features","feature_names","model_config",
                    "state_dict","imputer","input_scaler","target_scaler","spot_to_f1m_calibrator",
                    "trading_assumptions"}
        missing = required - set(b)
        if missing:
            raise ModelNotReady(f"Bundle missing keys: {sorted(missing)}")
        if b["architecture"] != "BiLSTM" or b["horizon"] != HORIZON:
            raise ModelNotReady("Bundle is not the selected BiLSTM H05 model.")
        if int(b["lookback"]) != LOOKBACK or int(b["n_features"]) != len(FEATURES):
            raise ModelNotReady("Bundle lookback or feature count mismatch.")
        if list(b["feature_names"]) != FEATURES:
            raise ModelNotReady("Bundle feature names/order differs from manifest.")
        cfg = b["model_config"]
        model = BiLSTMRegressor(len(FEATURES), int(cfg["hidden_dim"]), float(cfg["dropout"])).to(self.device)
        model.load_state_dict(b["state_dict"], strict=True)
        model.eval()
        self.bundle, self.model = b, model

    @torch.inference_mode()
    def predict(self, window, entry_f1m_open: float):
        if self.bundle is None or self.model is None:
            raise ModelNotReady("Model has not been loaded.")
        x = np.asarray(window, dtype=np.float64)
        expected = (LOOKBACK, len(FEATURES))
        if x.shape != expected:
            raise ValueError(f"Expected {expected}, received {x.shape}.")
        if np.isinf(x).any():
            raise ValueError("Input contains infinity.")
        if not np.isfinite(entry_f1m_open) or entry_f1m_open <= 0:
            raise ValueError("entry_f1m_open must be positive.")
        x = self.bundle["imputer"].transform(x)
        x = self.bundle["input_scaler"].transform(x).astype(np.float32)
        pred_scaled = self.model(torch.from_numpy(x[None,:,:]).to(self.device)).cpu().numpy().reshape(-1,1)
        pred_spot = float(self.bundle["target_scaler"].inverse_transform(pred_scaled)[0,0])
        pred_f1m = float(self.bundle["spot_to_f1m_calibrator"].predict(
            pd.DataFrame({"Predicted_Spot_Log_Return":[pred_spot]})
        )[0])
        pred_bps = pred_f1m * 10_000.0
        t = self.bundle["trading_assumptions"]
        fee_side = (float(t["HNX_fee_side_vnd"]) + float(t["VSDC_clearing_fee_side_vnd"])
                    + float(t["broker_fee_side_vnd"]))
        round_trip_fee = 2.0 * fee_side
        multiplier = float(t["multiplier_vnd_per_point"])
        safety = float(t.get("safety_buffer_bps", 0.5))
        hurdle = round_trip_fee / (entry_f1m_open * multiplier) * 10_000.0 + safety
        threshold = hurdle + float(self.bundle.get("signal_z_multiplier",0.0)) * float(
            self.bundle.get("calibration_residual_std_bps",0.0))
        signal = "BUY" if pred_bps > threshold else "SELL" if pred_bps < -threshold else "HOLD"
        return {"horizon":HORIZON,"predicted_spot_log_return":pred_spot,
                "predicted_f1m_log_return":pred_f1m,"predicted_f1m_return_bps":pred_bps,
                "cost_hurdle_bps":hurdle,"threshold_bps":threshold,"signal":signal,
                "note":"Research signal only. No exchange order is submitted."}
