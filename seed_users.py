import sqlite3
from werkzeug.security import generate_password_hash

conn = sqlite3.connect('points.db')
conn.row_factory = sqlite3.Row
conn.execute('''
CREATE TABLE IF NOT EXISTS users (
    id INTEGER PRIMARY KEY,
    username TEXT NOT NULL UNIQUE,
    password_hash TEXT NOT NULL
)
''')

samples = [
    ('test_user', 'Pass1234!'),
    ('demo_editor', 'DemoPass123!'),
]
for uname, pwd in samples:
    exists = conn.execute('SELECT id FROM users WHERE username = ?', (uname,)).fetchone()
    if not exists:
        conn.execute(
            'INSERT INTO users (username, password_hash) VALUES (?, ?)',
            (uname, generate_password_hash(pwd, method='scrypt')),
        )
conn.commit()

for r in conn.execute('SELECT id, username, password_hash FROM users').fetchall():
    print({'id': r['id'], 'username': r['username'], 'hash_prefix': r['password_hash'][:24] + '...'})
conn.close()