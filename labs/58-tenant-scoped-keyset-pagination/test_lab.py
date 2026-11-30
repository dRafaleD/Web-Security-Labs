import unittest
from keyset import page

class KeysetTests(unittest.TestCase):
    def setUp(self):
        self.rows=[{"id":i,"owner":o,"title":str(i),"private":"x"} for i,o in [(5,"A"),(2,"B"),(1,"A"),(3,"A")]]
    def test_two_pages(self):
        items,cursor=page(self.rows,"A")
        self.assertEqual(items,[{"id":1,"title":"1"},{"id":3,"title":"3"}])
        self.assertEqual(page(self.rows,"A",cursor=cursor),([{"id":5,"title":"5"}],None))
    def test_wrong_scope(self):
        with self.assertRaises(ValueError):
            page(self.rows,"A",cursor=("B",2))
    def test_insertion(self):
        rows=self.rows+[{"id":0,"owner":"A","title":"0"}]
        self.assertEqual(page(rows,"A",cursor=("A",3))[0],[{"id":5,"title":"5"}])
    def test_duplicate(self):
        with self.assertRaises(ValueError):
            page(self.rows+[self.rows[0]],"A")

if __name__ == "__main__":
    unittest.main()
