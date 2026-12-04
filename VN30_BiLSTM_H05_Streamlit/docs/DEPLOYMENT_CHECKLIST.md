# Streamlit deployment checklist

## Inference MVP
- [ ] Retrieve `H05_BiLSTM_inference_bundle.joblib` from Drive `We, I-tech/Model BiLSTM H05/`.
- [ ] Verify SHA256 against the Drive package manifest.
- [ ] Keep the bundle outside the public Git repository.
- [ ] Configure `MODEL_BUNDLE_PATH` to a secure mounted/private artifact path.
- [ ] Install `requirements.txt`; run `streamlit run streamlit_app.py`.
- [ ] Compare a fixed 200×19 sample with the original Colab output (golden test).

## Before live predictions
- [ ] Port exact causal feature engineering from the research notebook into tested Python modules.
- [ ] Connect approved VN30 Spot and VN30F1M 5-minute sources.
- [ ] Validate timezone, bar_start/bar_close, completed-bar and session rules.
- [ ] Recreate lagged daily context without look-ahead leakage.
- [ ] Run CafeF crawler and FiNTA as a separate scheduled worker.
- [ ] Enforce article available_at < Decision_Time and reproduce sentiment_surprise.
- [ ] Verify executable Futures contract and rollover handling.
- [ ] Store predictions/signals and ingestion status in a database.
- [ ] Add authentication, logging, monitoring, request limits and backups.
- [ ] Paper-trade across multiple market regimes before live use.

For Streamlit Community Cloud, set the app entrypoint to this folder's `streamlit_app.py`. Put credentials in Streamlit Secrets, not Git. Supply the model bundle through private artifact storage; never put it in the public repository.
