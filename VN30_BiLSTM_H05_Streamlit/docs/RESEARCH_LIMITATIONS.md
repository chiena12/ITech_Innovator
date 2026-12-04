# Research limitations
Selected model: two-layer bidirectional BiLSTM, H05 (one 5-minute bar), lookback 200 and 19 ordered features.

- Validation Strategy (2025-12-01 to 2026-02-28): net PnL +86,864,500 VND; daily Sharpe 5.619563; max DD -7.968974%; Profit Factor 1.538181; 353 trades.
- Diagnostic Test (2026-03-02 to 2026-05-29): net PnL +32,106,000 VND; daily Sharpe 2.159740; max DD -21.096750%; Profit Factor 1.186414; 306 trades.
- Diagnostic Test F1M MAE 2.106376 vs Persistence 2.102401; directional accuracy 48.762191%; return R² -0.003059.
- Forward diagnostic (2026-06-01 to 2026-11-17, 5,117 aligned predictions): no fresh sentiment; sentiment_surprise was filled with Train-fitted imputer. Net PnL -8,922,246.85 VND; return -8.922247%; daily Sharpe -1.205969; max DD -13.690088%; PF 0.794504; 103 trades. F1M MAE 1.578251 vs Persistence 1.577018.

These results do not establish a robust live edge. The prior Test has been viewed and is diagnostic. The forward test omitted new sentiment. Continuous Futures rollover and execution assumptions need validation. Slippage was excluded by request. This app is research-only and sends no broker orders.
