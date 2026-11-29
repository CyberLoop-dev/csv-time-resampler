import unittest
from datetime import datetime, timedelta
from csv_time_resampler.cli import resample

class ResampleTests(unittest.TestCase):
    def test_linear_interpolation(self):
        rows = [(datetime(2026, 1, 1), 0.0), (datetime(2026, 1, 1, 0, 20), 20.0)]
        result = resample(rows, timedelta(minutes=10), "linear")
        self.assertEqual([value for _, value in result], [0.0, 10.0, 20.0])

    def test_duplicate_timestamps_are_averaged(self):
        stamp = datetime(2026, 1, 1)
        result = resample([(stamp, 2.0), (stamp, 4.0)], timedelta(minutes=1), "ffill")
        self.assertEqual(result[0][1], 3.0)

if __name__ == "__main__":
    unittest.main()
