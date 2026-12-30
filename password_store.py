import string
import random
from create_new_idlogin_page import *
user = log_in()
def pass_():
    if user is not None:
            name = input("ENTER YOUR ACCOUNT NAME:")
            sql = sqlite3.connect("usertest13.db")
            c = sql.cursor()
            protect_pass=""
            for i in range(0, 24):
                n = [string.ascii_letters, string.digits, string.punctuation]
                a = random.randint(0, 2)
                re = n[a]
                sp = random.choice(re)

                protect_pass += sp
            c.execute(f"INSERT INTO {user}(name,protect_pass)VALUES(?,?)", (name,  protect_pass))
            sql.commit()
            sql.close()
    else:
        print("USER NOT FOUND"
              "YOU NEED TO LOGIN")
def all_():
    sql = sqlite3.connect("usertest13.db")
    c = sql.cursor()
    a = []
    s = 0
    f = 1
    l = True
    c.execute(f"SELECT * FROM {user}")
    p = c.fetchall()
    for i in p:
         a += i
    while l:
        try:
            print("-------------------------------")
            print(f"AC name:{a[s]}")
            print(f"SECURITY PASSWORD::{a[f]}")
            print("-------------------------------")
            s += 3
            f += 3
        except IndexError:
            l = False
            sql.commit()
def searching_():
    try:
        a=input("ENTER YOUR ACCOUNT NAME:")
        sql = sqlite3.connect("usertest13.db")
        c = sql.cursor()
        c.execute(f"SELECT * FROM {user} WHERE name =?", (a,))
        p = c.fetchall()
        b=[]
        for i in p:
            b+=i
            print("-------------------------------")
            print(f"AC name:{b[0]}")
            print(f"SECURITY PASSWORD:{b[1]}")
            print("-------------------------------")
    finally:
        print("")
# searching option
#orga_nise_ all

all_()