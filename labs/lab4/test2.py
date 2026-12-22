import unittest
from Task2 import find_common_elements

class TestFindCommonElements(unittest.TestCase):
    def test_cases(self):
        self.assertEqual(find_common_elements([10, 25, 30, 45], [45, 10, 99]), [10, 45])
        self.assertEqual(find_common_elements(["a", "b"], ["c", "d"]), [])
        self.assertEqual(find_common_elements([7, 8, 9], []), [])
        self.assertEqual(find_common_elements([5, 3, 5, 8, 3, 5], [8, 5, 5]), [5, 8])

if __name__ == "__main__":
    unittest.main()