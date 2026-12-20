import unittest
import pandas as pd
from analysis import make_forecast


class ForecastTests(unittest.TestCase):
    def test_forecast_calculations(self):
        data = pd.DataFrame([
            {"Period": "FY25", "Revenue": 1000, "EBITDA": 200, "CapEx": 30}
        ])
        result = make_forecast(data, 10, 20, 5, years=2)
        self.assertEqual(result.iloc[0]["Period"], "FY26")
        self.assertEqual(result.iloc[0]["Revenue"], 1100)
        self.assertEqual(result.iloc[0]["EBITDA"], 220)
        self.assertEqual(result.iloc[0]["CapEx"], 55)
        self.assertEqual(result.iloc[1]["Revenue"], 1210)


if __name__ == "__main__":
    unittest.main()
