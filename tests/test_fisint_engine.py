import unittest
from scripts.fisint_telemetry_engine import run_fisint_decommutation

class TestFisintTelemetryEngine(unittest.TestCase):
    def test_zero_bit_error_decommutation(self):
        rep = run_fisint_decommutation()
        self.assertEqual(rep["bit_errors"], 0)
        self.assertEqual(rep["frames_locked"], 40)
        self.assertTrue(rep["decommutated_channels_verified"])

if __name__ == "__main__":
    unittest.main()
