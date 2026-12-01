import unittest
from app.greeting import greeting


class GreetingTests(unittest.TestCase):
    def test_greets_name(self):
        self.assertEqual(greeting("Asha"), "Hello, Asha!")

    def test_trims_whitespace(self):
        self.assertEqual(greeting("  Dev  "), "Hello, Dev!")

    def test_rejects_empty_name(self):
        with self.assertRaises(ValueError):
            greeting("   ")


if __name__ == "__main__":
    unittest.main()
