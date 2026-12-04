# VN30 BiLSTM H05 — Streamlit Web App

Streamlit-only research dashboard for the selected VN30 Spot 5-minute BiLSTM H05 model.

## Current scope
- Loads the trusted inference bundle exported by the H05 packaging notebook.
- Validates the exact ordered 19-feature contract and 200-bar lookback.
- Accepts a prepared CSV containing 200 rows × 19 named features.
- Predicts the next 5-minute VN30 Spot log-return.
- Applies the stored Spot→VN30F1M calibrator and BUY/HOLD/SELL threshold.
- Does not connect to a broker and does not submit orders.

**This is an inference MVP, not yet an end-to-end live predictor.** It does not yet fetch live market data, crawl CafeF, run FiNTA or create the 19 features from raw OHLCV/news. The production feature builder must be ported from the research notebook and validated before live use.

## Model artifact from Google Drive
Source folder: `We, I-tech/Model BiLSTM H05/`
Expected bundle: `H05_BiLSTM_inference_bundle.joblib`

Place it locally at `artifacts/model/H05_BiLSTM_inference_bundle.joblib`, or set `MODEL_BUNDLE_PATH` to a securely mounted artifact path on the hosting platform. **Never commit model binaries, joblib/pickle files, raw market/news data or credentials to this public repository.**

## Run locally
Python 3.11 recommended:
```bash
python -m venv .venv
# Windows: .venv\Scripts\activate
# macOS/Linux: source .venv/bin/activate
pip install -r requirements.txt
streamlit run streamlit_app.py
```

## Deploy with Streamlit Community Cloud
1. Select repository `chiena12/ITech_Innovator` and branch `feature/vn30-bilstm-h05-streamlit`.
2. App entrypoint: `VN30_BiLSTM_H05_Streamlit/streamlit_app.py`.
3. Configure `MODEL_BUNDLE_PATH` and a secure artifact delivery mechanism for the private model bundle.
4. Put any future data provider credentials in Streamlit Secrets, never Git.
5. Complete `docs/DEPLOYMENT_CHECKLIST.md` and compare a known 200×19 input/output against the original Colab notebook.

## Research caveat
The forward diagnostic from 2026-06-01 to 2026-11-17 had no new sentiment; `sentiment_surprise` was filled using the Train-fitted imputer. That diagnostic recorded net PnL -8.92%, daily Sharpe -1.206 and maximum drawdown -13.69%. Do not present this model as proven profitable. Start with a read-only dashboard and paper trading.

## Structure
- `streamlit_app.py`: single Streamlit UI.
- `src/vn30_h05/`: architecture and inference service.
- `configs/`: immutable H05 feature order.
- `artifacts/model/`: local-only artifact mount (ignored by Git).
- `docs/`: artifact contract, limitations and deployment checklist.
- `tests/`: feature contract tests.
