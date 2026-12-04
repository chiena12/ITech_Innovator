# ITech_Innovator

## VN30 BiLSTM H05 Streamlit app

The selected VN30 5-minute BiLSTM H05 web application is maintained in:

[`VN30_BiLSTM_H05_Streamlit/`](./VN30_BiLSTM_H05_Streamlit)

- Streamlit is the only web UI in this project.
- H05 predicts the next 5-minute VN30 Spot log-return.
- Input contract: 200 completed bars × 19 ordered features.
- The app applies the stored Spot-to-VN30F1M calibrator and displays a research BUY/HOLD/SELL signal.
- No broker integration or automatic order execution is included.

See the project [README](./VN30_BiLSTM_H05_Streamlit/README.md), [deployment checklist](./VN30_BiLSTM_H05_Streamlit/docs/DEPLOYMENT_CHECKLIST.md), and [research limitations](./VN30_BiLSTM_H05_Streamlit/docs/RESEARCH_LIMITATIONS.md).

**Security:** this repository is public. Never commit model bundles/checkpoints, joblib/pickle artifacts, API keys, secrets, or private/raw market/news data. The H05 model artifact is expected from the private Google Drive folder `We, I-tech/Model BiLSTM H05/` and must be provided to the host through a private artifact mechanism.
