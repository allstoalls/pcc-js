"""Qualified numeric cases from the canonical TS/Node reference."""
import math
import struct
import unittest

from pcc_js import floorNumber, truncNumber


class NumberHelpers(unittest.TestCase):
    def test_fractional_and_integral_results(self):
        for value, truncated, floored in [
            (1.8, 1.0, 1.0), (-1.8, -1.0, -2.0),
            (4503599627370495.5, 4503599627370495.0, 4503599627370495.0),
            (-4503599627370495.5, -4503599627370495.0, -4503599627370496.0),
        ]:
            self.assertEqual(truncNumber(value), truncated)
            self.assertEqual(floorNumber(value), floored)

    def test_ieee_special_values_and_signed_zero(self):
        for function in (truncNumber, floorNumber):
            for value in (0.0, -0.0, math.inf, -math.inf):
                self.assertEqual(struct.pack('>d', function(value)), struct.pack('>d', value))
            self.assertTrue(math.isnan(function(math.nan)))
        self.assertEqual(struct.pack('>d', truncNumber(-5e-324)), bytes.fromhex('8000000000000000'))
        self.assertEqual(floorNumber(-5e-324), -1.0)


if __name__ == '__main__':
    unittest.main()
