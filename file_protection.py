import sqlite3
from pathlib import Path
import hashlib
import create_new_idlogin_page as login
user_name=login.log_in()
def saving():
    file=input(r"ENTER FILE PATH:")
    file_place = Path(file)
    if file_place.exists():
        read = file_place.read_bytes()
        jcu_ = hashlib.md5(read).hexdigest()
        a=file_place.name
        user=user_name+"file"
        sql=sqlite3.connect("usertest12.db")
        c=sql.cursor()
        c.execute(f"CREATE TABLE IF NOT EXISTS {user}(file_name TEXT,juc_value TEXT)")
        c.execute(f"INSERT INTO {user} VALUES(?,?)",(a,jcu_))
        sql.commit()
        sql.close()
    else:
        print("file does not exist")
def check():
    print("check")
    file=input(r"ENTER FILE PATH:")
    file_place = Path(file)
    if file_place.exists():
        read = file_place.read_bytes()
        jcu2_ = hashlib.md5(read).hexdigest()
        a = file_place.name
        user = user_name+"file"
        sql=sqlite3.connect("usertest12.db")
        c=sql.cursor()
        c.execute(f"SELECT juc_value FROM {user} WHERE  file_name= ?",(a,))
        c = c.fetchone()
        jcu1 = ""
        for i in c:
            jcu1 += i
        print(jcu1)
        if jcu1 == "":
            print("file does not exist")
        elif jcu1 == jcu2_:
            print("FILE IS DID T CHANGED ")
        elif jcu1 != jcu2_:
            print("FILE IS  CHANGED ")
#unique the file_name