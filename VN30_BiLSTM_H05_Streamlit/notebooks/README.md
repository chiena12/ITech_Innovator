# Research notebooks

The canonical research notebooks are in Google Drive / We, I-tech and the handoff package. Copy reviewed notebooks here only after:
- Clearing large cell outputs.
- Removing personal local paths and secrets.
- Checking data licensing and removing raw market/news data.
- Verifying they reproduce the committed feature manifest and model bundle.

Expected source notebooks:
1. Feature selection and 48-trial model comparison (PatchTST, BiLSTM, TCN); selected H05 BiLSTM.
2. CafeF crawler → FiNTA sentiment score (date parsing fixed, no OpenAI).
3. H05 model packaging to Drive folder `We, I-tech/Model BiLSTM H05/`.
4. Forward diagnostic on the FromJune data.

Production Streamlit code imports tested Python modules. Never run the research notebooks inside a web request.
