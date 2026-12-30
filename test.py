
import sqlite3

sql = sqlite3.connect("usertest13.db")
c = sql.cursor()
c.execute(f"SELECT * FROM afufile")
p = c.fetchall()
for i in p:
    print(i)