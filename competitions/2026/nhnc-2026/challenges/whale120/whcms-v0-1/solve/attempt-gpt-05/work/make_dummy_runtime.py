import os, struct, secrets, sqlite3, hashlib
base='/tmp/whcmsdummy'
for d in ['data','config','logs','uploads','run']:
    os.makedirs(os.path.join(base,d), exist_ok=True)
# public key: magic + q,m,v,n + instance id + zeros coeffs; prior notes: 13776 coeff payload
pub = b'WHUOV10\0' + bytes([251,16,24,40]) + secrets.token_bytes(16) + bytes(16*(1+40+820))
open(os.path.join(base,'config','uov_public.bin'),'wb').write(pub)
open(os.path.join(base,'run','signer_secret'),'w').write('dummysecret')
# private dummy
open(os.path.join(base,'run','uov_private.json'),'w').write('{}')
# DB
con=sqlite3.connect(os.path.join(base,'data','whcms.sqlite'))
con.executescript('''
CREATE TABLE IF NOT EXISTS users (id INTEGER PRIMARY KEY AUTOINCREMENT, username TEXT UNIQUE NOT NULL, role TEXT NOT NULL, password_hash TEXT NOT NULL);
CREATE TABLE IF NOT EXISTS posts (id INTEGER PRIMARY KEY AUTOINCREMENT, title TEXT NOT NULL, body TEXT NOT NULL, public INTEGER NOT NULL, author TEXT NOT NULL, created_at TEXT NOT NULL);
DELETE FROM users; DELETE FROM posts;
''')
# From attempt: maybe password hash is sha256(password?)
for u,r,pw in [('whale','admin','whalepw'),('reader','member','readerpw')]:
    con.execute('insert into users(username,role,password_hash) values(?,?,?)',(u,r,hashlib.sha256(pw.encode()).hexdigest()))
con.execute("insert into posts(title,body,public,author,created_at) values(?,?,?,?,datetime('now'))",('Public hello','hello world',1,'whale'))
con.execute("insert into posts(title,body,public,author,created_at) values(?,?,?,?,datetime('now'))",('Secret admin','secret body',0,'whale'))
con.commit()
