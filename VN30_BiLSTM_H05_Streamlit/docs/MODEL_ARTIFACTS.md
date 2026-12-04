# H05 model artifact
Source: Google Drive `We, I-tech/Model BiLSTM H05/`.
Primary runtime artifact: `H05_BiLSTM_inference_bundle.joblib`.

The trusted bundle must contain architecture, horizon, lookback=200, n_features=19, ordered feature_names, model_config, state_dict, Train-fitted imputer, input_scaler, target_scaler, Spot-to-F1M calibrator and trading_assumptions. Verify SHA256 against the Drive manifest before deployment.

Related audit/restore files: `checkpoints/H05_BiLSTM_full_checkpoint.pt`, `preprocessing/H05_input_imputer.joblib`, `preprocessing/H05_input_scaler.joblib`, `preprocessing/H05_target_scaler.joblib`, `preprocessing/H05_spot_to_f1m_calibrator.joblib`, `metadata/H05_BiLSTM_model_metadata.json`, `metadata/H05_BiLSTM_feature_manifest.csv`.

Only load your own trusted joblib artifact: pickle deserialization can execute code. Keep binaries outside the public Git repository.
