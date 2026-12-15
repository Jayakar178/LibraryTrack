import sqlite3
from database import connect, ROOT
from library import Library

def ask(prompt):
    value = input(prompt).strip()
    if not value:
        raise ValueError('Value cannot be empty')
    return value

def show(rows):
    for row in rows:
        print(' | '.join(map(str,row)))
    if not rows:
        print('No records found.')

def main():
    db = connect()
    lib = Library(db)
    try:
        while True:
            print('\nLIBRARYTRACK\n1. Add book\n2. View books\n3. Search books\n4. Edit title\n5. Delete book\n6. Register member\n7. View members\n8. Borrow book\n9. Return book\n10. Available books\n11. Active and overdue loans\n12. Statistics\n13. Exit\n14. Load sample data (empty database only)')
            choice = input('Choice: ').strip()
            try:
                if choice == '1': print('Book ID:',lib.add_book(ask('Title: '),ask('Author: ')))
                elif choice == '2': show(lib.books())
                elif choice == '3': show(lib.books(ask('Search: ')))
                elif choice == '4': print('Rows updated:',lib.update_book(int(ask('Book ID: ')),ask('New title: ')))
                elif choice == '5': print('Rows deleted:',lib.delete_book(int(ask('Book ID: '))))
                elif choice == '6': print('Member ID:',lib.register(ask('Name: '),ask('Email: ')))
                elif choice == '7': show(lib.members())
                elif choice == '8': print('Loan ID:',lib.borrow(int(ask('Book ID: ')),int(ask('Member ID: '))))
                elif choice == '9': print('Loans returned:',lib.return_book(int(ask('Book ID: '))))
                elif choice == '10': show([r for r in lib.books() if r[3]=='Available'])
                elif choice == '11': show(lib.loans())
                elif choice == '12': show(lib.stats())
                elif choice == '13': break
                elif choice == '14':
                    if any(db.execute('SELECT EXISTS(SELECT 1 FROM '+t+')').fetchone()[0] for t in ('authors','books','members','loans')): print('Database is not empty.')
                    else:
                        db.executescript('BEGIN;\n'+(ROOT/'seed.sql').read_text()+'\nCOMMIT;')
                        print('Sample data loaded.')
                else: print('Invalid choice.')
            except (ValueError,sqlite3.Error) as e:
                db.rollback()
                print('Unable to complete operation:',e)
    except (EOFError,KeyboardInterrupt):
        print('\nExiting.')
    finally: db.close()

if __name__ == '__main__': main()
