import sqlite3
from datetime import datetime ,timedelta




def reg():
    s = True
    while s:
        try:
            print("registration")
            a = input("ENTER YOUR NAME:").lower()
            b = input("ENTER YOUR PASSWORD:")
            c = input("CONFIRMED PASSWORD:")
            print("\nIF YOU MISS YOUR PASSWORD YOU FORGET WITH QUESTION AND ANSWER")
            question = input("ENTER YOUR QUESTION:")
            answer = input("WHAT IS THE ANSWER:")
            con = True
            while con:
                if b == c:
                    print("password match")
                    table_name=a
                    conn = sqlite3.connect("usertest13.db")
                    c = conn.cursor()
                    noway=datetime.now()
                    pp=noway.isoformat()
                    c.execute("CREATE TABLE IF NOT EXISTS userlog3(name TEXT UNIQUE,password TEXT,table_ TEXT ,ac_block TEXT,question TEXT,answer TEXT,attempt INTEGER)")
                    c.execute("INSERT INTO userlog3(name , password,table_,ac_block,question,answer,attempt) VALUES(?,?,?,?,?,?,?)", (a, b, table_name,pp, question, answer,0))
                    #for password saving
                    c.execute(f"CREATE TABLE IF NOT EXISTS {table_name}(name TEXT,protect_pass TEXT)")
                    conn.commit()
                    c.close()
                    s = False
                    con = False
                else:
                    print("password not match")
                    c = input("CONFIRMED PASSWORD:")
        except sqlite3.IntegrityError:
            print("user already exists")
def log_in():
    try:
        attempt = 0
        u_attempt = 0
        a=True
        while a:
            print("login")
            con = sqlite3.connect("usertest13.db")
            a = input("ENTER YOUR NAME:").lower()
            bd = input("ENTER YOUR PASSWORD:")

            c = con.cursor()
            c.execute("SELECT name FROM userlog3 WHERE name =?", (a,))
            o=sqlite3.connect("usertest13.db")
            b=o.cursor()
            b.execute("SELECT ac_block FROM userlog3 WHERE name =?", (a,))
            old=""
            f=b.fetchone()
            if f is None:
                pass
            else:
                for i in f:
                    old += i
                now = datetime.now()
                old__ = datetime.fromisoformat(old)
                if now > old__:
                    pass
                else:
                    print("YOUR ACCOUNT BLOCKED FOR LOGIN PLEASE WAIT TRY AGAIN ")
                    break
            # PASSWORD CASE
            c.execute("SELECT password FROM userlog3 WHERE name =?", (a,))
            p = c.fetchone()
            if p is not None:
                c = p[0]
                if c == bd:
                    print("password match")
                    return a
                else:
                    print(attempt)
                    attempt+=1
                    if attempt==1:
                        print("WRONG PASSWORD ")
                    elif attempt==2:
                        print(" AGIN WRONG PASSWORD (LAST TRY) ")
                    elif attempt==3:
                        print("WRONG PASSWORD\n YOU CAN LOGIN AFTER SOME TIMES  ")
                        sql=sqlite3.connect("usertest13.db")
                        v=sql.cursor()
                        store = datetime.now()
                        hd = store + timedelta(minutes=1)
                        hs=hd.isoformat()
                        v.execute("UPDATE userlog3 SET ac_block=? WHERE name=?", (hs, a))
                        sql.commit()
                        sql.close()
                        con.commit()
                        con.close()
                        a=False
            else:

                u_attempt += 1
                if u_attempt  == 1:
                    print("USER NOT FOUND ")
                elif u_attempt  == 2:
                    print(" AGIN USER NOT FOUND (LAST TRY) ")
                elif u_attempt  == 3:
                    print("USER NOT FOUND\n YOU CAN LOGIN AFTER SOME TIMES  ")
                    a = False
    except sqlite3.IntegrityError:
        print("")
def forget():
    attempt = 0
    while True:
        print("forget")
        e = input("ENTER YOUR USERNAME:")
        swql = sqlite3.connect("usertest13.db")
        v = swql.cursor()
        v.execute("SELECT name FROM userlog3 WHERE name =?", (e,))
        if v.fetchone() is not None:
            v.execute("SELECT question FROM userlog3 WHERE name =?", (e,))
            g = str(v.fetchone()) + "?"
            p = input(g)
            v.execute("SELECT answer FROM userlog3 WHERE name =?", (e,))
            l = v.fetchone()
            l = l[0]
            print(l)
            if p == l:
                print("pass")
                change=input("ENTER  NEW  PASSWORD:")
                change_=input("CONFIRMED PASSWORD:")
                if change == change_:
                    print("PASSWORD IS CHANGED")
                    v.execute("UPDATE userlog3 SET password=? WHERE name=?", (change, e))
                    swql.commit()
                    swql.close()
                    break
                else:
                    print("password not match")
            else:
                attempt += 1
                if attempt == 1:
                    print("WRONG PASSWORD ")
                elif attempt == 2:
                    print(" AGIN WRONG PASSWORD (LAST TRY) ")
                elif attempt == 3:
                    print("WRONG PASSWORD\n YOU CAN LOGIN AFTER SOME TIMES  ")
                    sql = sqlite3.connect("usertest13.db")
                    vp = sql.cursor()
                    store = datetime.now()
                    hd = store + timedelta(minutes=1)
                    hs = hd.isoformat()
                    vp.execute("UPDATE userlog3 SET ac_block=? WHERE name=?", (hs, e))
                    sql.commit()
                    sql.close()
                    break
        else:
            print("USER NOT FOUND ")
def tes():
    con = sqlite3.connect("usertest13.db")
    c = con.cursor()
    c.execute("SELECT * FROM  nisham")
    c = c.fetchall()
    print(c)
tes()

