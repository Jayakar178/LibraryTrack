import unittest, sqlite3, tempfile
from pathlib import Path
from database import connect
from library import Library

class Tests(unittest.TestCase):
    def setUp(self):
        self.db=connect(':memory:'); self.lib=Library(self.db)
    def tearDown(self): self.db.close()
    def test_crud(self):
        i=self.lib.add_book('Test','Author')
        self.assertEqual(self.lib.books()[0][1:3],('Test','Author'))
        self.assertEqual(self.lib.update_book(i,'New'),1)
        self.assertEqual(len(self.lib.books('New')),1)
        self.assertEqual(self.lib.delete_book(i),1)
        self.assertEqual(self.lib.books(),[])
    def test_loans(self):
        b=self.lib.add_book('Test','Author'); m=self.lib.register('Sam','s@example.com')
        self.lib.borrow(b,m)
        self.assertEqual(self.lib.books()[0][3],'Borrowed')
        self.assertEqual(len(self.lib.loans()),1)
        with self.assertRaises(sqlite3.IntegrityError): self.lib.borrow(b,m)
        self.assertEqual(self.lib.return_book(b),1)
        self.assertEqual(self.lib.books()[0][3],'Available')
    def test_foreign_key(self):
        with self.assertRaises(sqlite3.IntegrityError): self.lib.borrow(999,999)
    def test_stats(self):
        self.lib.add_book('One','Author'); self.lib.add_book('Two','Author')
        self.assertEqual(self.lib.stats(),[('Author',2)])
    def test_persistence(self):
        with tempfile.TemporaryDirectory() as d:
            p=Path(d)/'test.db'; db=connect(p); Library(db).add_book('Saved','Author'); db.close()
            db=connect(p); self.assertEqual(Library(db).books()[0][1],'Saved'); db.close()
if __name__=='__main__': unittest.main()
