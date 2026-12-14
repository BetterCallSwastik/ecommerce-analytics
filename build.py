from pathlib import Path
import sqlite3, random, datetime, csv
ROOT=Path(__file__).resolve().parent
rng=random.Random(42)
path=ROOT/'ecommerce.db'
if path.exists(): path.unlink()
con=sqlite3.connect(path)
con.executescript((ROOT/'schema.sql').read_text())
cities=['Kolkata','Bengaluru','Mumbai','Delhi','Hyderabad','Pune']
con.executemany('INSERT INTO customers VALUES (?,?,?)',[(i,f'Customer {i:03}',rng.choice(cities)) for i in range(1,101)])
products=[('Headphones','Electronics',1999),('Keyboard','Electronics',1499),('Monitor','Electronics',12999),('Mouse','Electronics',799),('Backpack','Fashion',1299),('Sneakers','Fashion',2499),('T-shirt','Fashion',599),('Jeans','Fashion',1499),('Mixer','Home',2999),('Lamp','Home',899),('Cookware','Home',2199),('Bottle','Home',499),('Notebook','Stationery',199),('Pen set','Stationery',299),('Planner','Stationery',399)]
con.executemany('INSERT INTO products VALUES (?,?,?,?,?)',[(i,n,c,p,rng.randint(5,90)) for i,(n,c,p) in enumerate(products,1)])
for i in range(1,601):
    date=datetime.date(2025,1,1)+datetime.timedelta(days=rng.randrange(365))
    con.execute('INSERT INTO orders VALUES (?,?,?,?)',(i,rng.randint(1,95),date.isoformat(),rng.choices(['Completed','Cancelled','Pending'],[85,10,5])[0]))
    for p in rng.sample(range(1,16),rng.randint(1,4)):
        con.execute('INSERT INTO order_items VALUES (?,?,?,?)',(i,p,rng.randint(1,3),products[p-1][2]))
con.commit()
assert not con.execute('PRAGMA foreign_key_check').fetchall()
assert con.execute('PRAGMA integrity_check').fetchone()[0]=='ok'
assert con.execute('SELECT COUNT(*) FROM orders').fetchone()[0]==600
out=ROOT/'results';out.mkdir(exist_ok=True)
for i,query in enumerate((ROOT/'queries.sql').read_text().split(';'),1):
    if not query.strip(): continue
    cur=con.execute(query)
    with (out/f'query_{i:02}.csv').open('w',newline='') as f:
        w=csv.writer(f);w.writerow([d[0] for d in cur.description]);w.writerows(cur.fetchall())
print('Database built; all 12 analytical queries executed successfully.')
con.close()
