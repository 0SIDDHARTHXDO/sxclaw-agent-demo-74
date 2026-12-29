import unittest
from stock import allocate

class Inventory(unittest.TestCase):
    def test_partial(self):
        self.assertEqual(allocate(9, 4), (4, 5))
    def test_available(self):
        self.assertEqual(allocate(2, 8), (2, 0))
    def test_sold_out(self):
        self.assertEqual(allocate(3, 0), (0, 3))
    def test_zero(self):
        self.assertEqual(allocate(0, 6), (0, 0))
