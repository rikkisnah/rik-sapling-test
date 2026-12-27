import unittest

from python_playground import greet


class TestGreet(unittest.TestCase):
    def test_greets_by_name(self):
        self.assertEqual(greet("Rik"), "Hello, Rik!")

    def test_defaults_to_world_when_blank(self):
        self.assertEqual(greet("  "), "Hello, world!")


if __name__ == "__main__":
    unittest.main()
