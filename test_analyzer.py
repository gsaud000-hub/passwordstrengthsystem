import unittest
from analyzer import check_strength

class TestAnalyzer(unittest.TestCase):

    def test_weak_password(self):
        strength, _ = check_strength("123")
        self.assertEqual(strength, "Weak")

    def test_strong_password(self):
        strength, _ = check_strength("Strong@12345")
        self.assertEqual(strength, "Strong")

if __name__ == "__main__":
    unittest.main()