import unittest
from configs.h05_feature_manifest import FEATURES, LOOKBACK, HORIZON

class FeatureContractTests(unittest.TestCase):
    def test_h05_contract(self):
        self.assertEqual(HORIZON, "H05")
        self.assertEqual(LOOKBACK, 200)
        self.assertEqual(len(FEATURES), 19)
        self.assertEqual(FEATURES[-1], "sentiment_surprise")
        self.assertEqual(len(FEATURES), len(set(FEATURES)))

if __name__ == "__main__":
    unittest.main()
