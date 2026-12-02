import unittest
from lab import page

class Tests(unittest.TestCase):
    def setUp(self):
        self.rows=[{"tenant":"a","timestamp":10,"id":2},
                   {"tenant":"a","timestamp":10,"id":1},
                   {"tenant":"b","timestamp":10,"id":9},
                   {"tenant":"a","timestamp":11,"id":3}]
    def test_ties(self):
        first=page(self.rows,"a",limit=1)
        self.assertEqual(first,{"items":[(10,1)],"next":(10,1)})
        self.assertEqual(page(self.rows,"a",first["next"],2),{"items":[(10,2),(11,3)],"next":None})
    def test_tenant(self):
        self.assertEqual(page(self.rows,"b")["items"],[(10,9)])
    def test_end(self):
        self.assertEqual(page(self.rows,"a",(11,3)),{"items":[],"next":None})
    def test_duplicate(self):
        with self.assertRaises(ValueError): page(self.rows+[self.rows[0]],"a")
    def test_limit(self):
        with self.assertRaises(ValueError): page(self.rows,"a",limit=101)

if __name__ == "__main__":
    unittest.main()
