import sqlite3
from pathlib import Path
ROOT = Path(__file__).resolve().parent

def connect(path=ROOT / 'library.db'):
    db = sqlite3.connect(path)
    db.execute('PRAGMA foreign_keys = ON')
    db.executescript((ROOT / 'schema.sql').read_text())
    return db
