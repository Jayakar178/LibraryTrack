class Library:
    def __init__(self, db):
        self.db = db

    def add_book(self, title, author):
        with self.db:
            self.db.execute('INSERT OR IGNORE INTO authors(name) VALUES (?)', (author,))
            return self.db.execute('INSERT INTO books(title,author_id) SELECT ?,id FROM authors WHERE name=?', (title,author)).lastrowid

    def books(self, term=''):
        pattern = '%' + term + '%'
        return self.db.execute('''SELECT b.id,b.title,a.name,CASE WHEN l.id IS NULL THEN 'Available' ELSE 'Borrowed' END
            FROM books b JOIN authors a ON a.id=b.author_id
            LEFT JOIN loans l ON l.book_id=b.id AND l.returned IS NULL
            WHERE b.title LIKE ? OR a.name LIKE ? ORDER BY b.title''',(pattern,pattern)).fetchall()

    def update_book(self, book_id, title):
        with self.db:
            return self.db.execute('UPDATE books SET title=? WHERE id=?',(title,book_id)).rowcount

    def delete_book(self, book_id):
        with self.db:
            return self.db.execute('DELETE FROM books WHERE id=?',(book_id,)).rowcount

    def register(self,name,email):
        with self.db:
            return self.db.execute('INSERT INTO members(name,email) VALUES (?,?)',(name,email)).lastrowid

    def members(self):
        return self.db.execute('SELECT id,name,email FROM members ORDER BY name').fetchall()

    def borrow(self,book_id,member_id):
        with self.db:
            return self.db.execute("INSERT INTO loans(book_id,member_id,due) VALUES (?,?,date('now','+14 days'))",(book_id,member_id)).lastrowid

    def return_book(self,book_id):
        with self.db:
            return self.db.execute('UPDATE loans SET returned=CURRENT_DATE WHERE book_id=? AND returned IS NULL',(book_id,)).rowcount

    def loans(self):
        return self.db.execute("""SELECT l.id,b.title,m.name,l.due,CASE WHEN l.due<CURRENT_DATE THEN 'Overdue' ELSE 'Active' END FROM loans l JOIN books b ON b.id=l.book_id JOIN members m ON m.id=l.member_id WHERE l.returned IS NULL ORDER BY l.due""").fetchall()

    def stats(self):
        return self.db.execute('SELECT a.name,COUNT(b.id) FROM authors a LEFT JOIN books b ON b.author_id=a.id GROUP BY a.id ORDER BY COUNT(b.id) DESC').fetchall()
