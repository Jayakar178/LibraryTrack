# SQL learning guide
- CREATE TABLE: schema.sql defines four tables, primary keys and foreign keys.
- INSERT: add_book and register create records. INSERT OR IGNORE avoids duplicate authors.
- SELECT: books retrieves records; WHERE LIKE filters by title or author.
- UPDATE: update_book changes a title; return_book records a return date.
- DELETE: delete_book removes a record if no loan references it.
- JOIN: books joins authors and left joins active loans; loans joins members and books.
- GROUP BY and COUNT: stats counts books per author.
- Transactions: with self.db commits successful operations and rolls back exceptions.
- Parameter placeholders (?) keep user input separate from SQL syntax.

Practice: add a book, search it, edit it, delete it. Register a member and borrow a different book; try borrowing it twice, then return it. Restart to verify persistence. Independently add a query that counts active loans per member and explain why LEFT JOIN includes members without loans. Record actual observations and time, not estimated or invented work.
