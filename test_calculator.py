import unittest
from calculator import add


class TestCalculator(unittest.TestCase):
    def test_add(self):
        """Verify add returns the sum of two numbers."""
        self.assertEqual(add(2, 3), 5)


if __name__ == "__main__":
    unittest.main()
