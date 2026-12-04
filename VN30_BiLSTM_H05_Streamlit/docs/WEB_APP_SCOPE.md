# Web-app scope
This is a Streamlit inference MVP. It accepts a prepared CSV with 200 rows and the 19 named H05 features, loads the trusted bundle and preprocessing, predicts the next Spot log-return, calibrates to VN30F1M and displays a research BUY/HOLD/SELL signal.

It is not yet live end-to-end. Live OHLCV ingestion, CafeF crawling, FiNTA scheduling, exact 19-feature construction, database history and production monitoring must be implemented and tested. If sentiment_surprise is absent, the Train-fitted imputer substitutes its learned median; this is not equivalent to current sentiment news.
