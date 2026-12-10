"""Module 13: testing with unittest."""
import unittest
from math import isclose

def average(values: list[float]) -> float:
    if not values:
        raise ValueError("values cannot be empty")
    return sum(values) / len(values)

class AverageTests(unittest.TestCase):
    def test_average(self):
        self.assertTrue(isclose(average([2, 4, 6]), 4.0))

    def test_empty_values(self):
        with self.assertRaises(ValueError):
            average([])

if __name__ == "__main__":
    unittest.main()
