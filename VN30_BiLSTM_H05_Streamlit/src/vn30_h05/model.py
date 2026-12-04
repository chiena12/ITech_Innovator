import torch
from torch import nn

class BiLSTMRegressor(nn.Module):
    """Two-layer bidirectional LSTM matching the H05 model packaging notebook."""
    def __init__(self, n_features: int, hidden_dim: int = 64, dropout: float = 0.20):
        super().__init__()
        self.rnn = nn.LSTM(n_features, hidden_dim, num_layers=2, batch_first=True,
                           bidirectional=True, dropout=dropout)
        self.drop = nn.Dropout(dropout)
        self.head = nn.Linear(hidden_dim * 2, 1)

    def forward(self, x: torch.Tensor) -> torch.Tensor:
        _, (h, _) = self.rnn(x)
        return self.head(self.drop(torch.cat([h[-2], h[-1]], dim=1))).squeeze(-1)
