import sqlite3
db = sqlite3.connect(':memory:')
db.execute('CREATE TABLE events(tenant TEXT, session TEXT, request TEXT, body TEXT, PRIMARY KEY(tenant,session,request))')
rows = [('A','42','r1','access is inactive'),('B','42','r1','access is active'),('A','42','r2','payment settled')]
db.executemany('INSERT INTO events VALUES (?,?,?,?)', rows)
try:
    db.execute('INSERT INTO events VALUES (?,?,?,?)', rows[0])
except sqlite3.IntegrityError:
    print('Duplicate rejected')
def search(tenant, session, term):
    return db.execute('SELECT body FROM events WHERE tenant=? AND session=? AND instr(body,?)>0',(tenant,session,term)).fetchall()
print(search('A','42','access'))
assert search('A','42','access') == [('access is inactive',)]
