import unittest
from Task3 import is_prime

class TestIsPrime(unittest.TestCase):
    def test_cases(self):
        self.assertFalse(is_prime(-23))
        self.assertFalse(is_prime(0))
        self.assertFalse(is_prime(1))
        self.assertFalse(is_prime(21))
        self.assertFalse(is_prime(100))
        self.assertTrue(is_prime(2))
        self.assertTrue(is_prime(29))
        self.assertTrue(is_prime(7919))


if __name__ == "__main__":
    unittest.main()