import unittest

from greeting import greet


class GreetingTest(unittest.TestCase):
    def test_surrounding_spaces(self):
        self.assertEqual(greet("  Ada  "), "Hello, Ada!")
