import unittest

from greet import greet


class TestGreet(unittest.TestCase):
    def test_greets_by_name(self):
        self.assertEqual(greet("Rik"), "Hello, Rik!")


if __name__ == "__main__":
    unittest.main()
