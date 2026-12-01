from lab import cursor_position
import unittest
class Tests(unittest.TestCase):
    def setUp(self):
        self.cursor={"tenant":"a","query":"recent","after":10,"expires":100}
    def test_valid(self):
        self.assertEqual(cursor_position(self.cursor,"a","recent",99),10)
    def test_scope(self):
        self.assertIsNone(cursor_position(self.cursor,"b","recent",99))
        self.assertIsNone(cursor_position(self.cursor,"a","other",99))
    def test_expiry(self):
        self.assertIsNone(cursor_position(self.cursor,"a","recent",100))
    def test_invalid(self):
        self.cursor["after"]=True
        self.assertIsNone(cursor_position(self.cursor,"a","recent",99))

if __name__ == '__main__':
    unittest.main()
