from __future__ import annotations

import os
import sys
from pathlib import Path

# Streamlit Community Cloud starts from the repository root even when
# the entrypoint lives in a subfolder. Add this project folder explicitly.
PROJECT_ROOT = Path(__file__).resolve().parent
if str(PROJECT_ROOT) not in sys.path:
    sys.path.insert(0, str(PROJECT_ROOT))

import pandas as pd
import streamlit as st

from configs.h05_feature_manifest import FEATURES, LOOKBACK
from src.vn30_h05.inference import H05Predictor

st.set_page_config(page_title="VN30 BiLSTM H05", page_icon="📈", layout="wide")
st.title("VN30 · BiLSTM H05")
st.caption("Dự báo VN30 5 phút tiếp theo · Dashboard nghiên cứu · Không tự động đặt lệnh")

DEFAULT_BUNDLE = Path(__file__).parent / "artifacts/model/H05_BiLSTM_inference_bundle.joblib"
BUNDLE_PATH = os.getenv("MODEL_BUNDLE_PATH", str(DEFAULT_BUNDLE))

@st.cache_resource(show_spinner="Đang nạp BiLSTM H05 và preprocessing...")
def load_predictor(bundle_path: str) -> H05Predictor:
    predictor = H05Predictor(bundle_path=bundle_path)
    predictor.load()
    return predictor

with st.sidebar:
    st.header("Model contract")
    st.write("**Horizon:** H05 — 5 phút")
    st.write("**Lookback:** 200 nến đã hoàn tất")
    st.write("**Input:** 19 features theo thứ tự cố định")
    st.caption(f"Bundle path: {BUNDLE_PATH}")

predictor = None
try:
    predictor = load_predictor(BUNDLE_PATH)
    st.success("BiLSTM H05 đã được nạp.")
except Exception as exc:
    st.warning("Model chưa sẵn sàng.")
    st.code(str(exc))
    st.info(
        "Lấy H05_BiLSTM_inference_bundle.joblib từ Google Drive → We, I-tech → "
        "Model BiLSTM H05. Đặt file vào artifacts/model/ khi chạy local, hoặc cấu hình "
        "MODEL_BUNDLE_PATH trên máy chủ. Không đưa file joblib lên repository Public."
    )

st.subheader("Chạy dự báo từ feature window đã chuẩn bị")
st.write(
    "Tải CSV có đúng 200 dòng và đủ 19 cột feature. Đây là ma trận feature đã được "
    "engineering theo pipeline nghiên cứu, không phải CSV OHLCV thô."
)
uploaded = st.file_uploader("H05 feature window (.csv)", type=["csv"])
entry_price = st.number_input(
    "Giá Open VN30F1M tại entry (điểm)", min_value=0.01, value=1300.0, step=0.1
)

if uploaded is not None:
    try:
        frame = pd.read_csv(uploaded)
        missing = [name for name in FEATURES if name not in frame.columns]
        if missing:
            st.error(f"CSV thiếu các feature: {missing}")
        elif len(frame) != LOOKBACK:
            st.error(f"Cần đúng {LOOKBACK} dòng; file có {len(frame)} dòng.")
        else:
            x = frame.loc[:, FEATURES].apply(pd.to_numeric, errors="coerce")
            st.caption(
                f"Input shape: {x.shape[0]} × {x.shape[1]} · "
                f"Missing cells: {int(x.isna().sum().sum())}"
            )
            st.dataframe(x.tail(8), use_container_width=True)

            if x["sentiment_surprise"].isna().all():
                st.warning(
                    "sentiment_surprise đang trống ở toàn bộ cửa sổ. Imputer đã fit trên Train "
                    "sẽ thay thế bằng median; điều này không tương đương với sentiment mới từ FiNTA."
                )

            if st.button("Dự báo H05", type="primary", disabled=predictor is None):
                with st.spinner("Đang chạy inference..."):
                    result = predictor.predict(
                        x.to_numpy(dtype="float64"),
                        entry_f1m_open=float(entry_price),
                    )
                st.divider()
                st.subheader("Kết quả dự báo")
                c1, c2, c3 = st.columns(3)
                c1.metric("Spot predicted log-return", f"{result['predicted_spot_log_return']:.8f}")
                c2.metric("F1M predicted return", f"{result['predicted_f1m_return_bps']:.3f} bps")
                c3.metric("Cost threshold", f"{result['threshold_bps']:.3f} bps")

                if result["signal"] == "BUY":
                    st.success("Tín hiệu nghiên cứu: BUY")
                elif result["signal"] == "SELL":
                    st.error("Tín hiệu nghiên cứu: SELL")
                else:
                    st.info("Tín hiệu nghiên cứu: HOLD")

                st.json(result)
                st.warning(
                    "Đây là tín hiệu nghiên cứu, không phải khuyến nghị đầu tư. "
                    "Ứng dụng không gửi lệnh đến công ty chứng khoán."
                )
    except Exception as exc:
        st.exception(exc)

with st.expander("Danh sách và thứ tự 19 features H05"):
    st.code("\n".join(f"{i+1:02d}. {name}" for i, name in enumerate(FEATURES)))

with st.expander("Phần chưa triển khai trong bản MVP"):
    st.markdown(
        "- Kết nối dữ liệu VN30 Spot và VN30F1M 5 phút tự động.\n"
        "- Crawler CafeF và FiNTA worker chạy định kỳ.\n"
        "- Production feature builder chuyển từ notebook nghiên cứu.\n"
        "- Database lưu dự báo, tín hiệu và trạng thái dữ liệu.\n"
        "- Authentication, logging, monitoring và paper-trading."
    )
