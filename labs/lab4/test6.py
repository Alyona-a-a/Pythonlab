import unittest
from Task6 import compress_string

class TestCompressString(unittest.TestCase):
    def test_cases(self):
        self.assertEqual(compress_string("xxxyyyyyzzzzzz"), "x3y5z6")
        self.assertEqual(compress_string("mnop"), "mnop")
        self.assertEqual(compress_string("z"), "z")
        self.assertEqual(compress_string(""), "")

if __name__ == "__main__":
    unittest.main()