import unittest
from Task1 import count_vowels

class TestCountVowels(unittest.TestCase):
    def test_cases(self):
        self.assertEqual(count_vowels(""), 0)
        self.assertEqual(count_vowels("trnd fghj"), 0)
        self.assertEqual(count_vowels("PyThOn PrOgRaMmInG"), 4)
        self.assertEqual(count_vowels("УнИвЕрСиТеТ 2026!"), 5)

if __name__ == "__main__":
    unittest.main()