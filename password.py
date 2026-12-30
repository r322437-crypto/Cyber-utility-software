import random
import string
def password_generator():
    a=True
    while a:
        try:
            length=int(input("ENTER PASSWORD LENGTH TO GENERATE:"))
            for i in range (length):
                n = [string.ascii_letters, string.digits, string.punctuation]
                a = random.randint(0, 2)
                re = n[a]
                sp = random.choice(re)
                print(sp, end="")
            q=input("\nDO YOU WANT TO QUIT (Y/N)").upper()
            if q=="Y":
                a=False
            else:
                pass
        except ValueError:
            print("INVALID INPUT")

def password_checker():
    password_=input("Enter the password to check: ")
    password__=len(passs_)
    sym=string.punctuation
    total_points=0
    if password__>=8:
        total_points+=1
    else:
        print("ADD MORE THAN 8 CHARACTERS")
    if password_.islower()  :
        print("USE UPPER CASE")
    else:
        total_points += 1
    if password_.isupper()  :
        print("USE LOWER CASE")
    else:
        total_points += 1
    if password_.isdigit():
        print("ADD LETTER AND SYMBOLS ")
    else:
        di = 0
        for i in password_:
            if i.isdigit():
                total_points += 1
                di+=1
                break
        if di==0 :
            print("ADD DIGITS")
    sym_ = 0
    for i in password_:
        if i in sym:
            total_points += 1
            sym_+=1
            break
    if sym_==0 :
        print("ADD SYMBOLS ")
    spaces=0
    for i in password_:
        if i==" ":
            spaces-=1
    if spaces==1 :
        print("NO SPACES ")
    if total_points==0 :
        print("PASSWORD IS EMPTY")
    elif total_points<=2 :
        print("PASSWORD IS VERY LOW SECURITY ")
    elif total_points<=3 :
        print("PASSWORD IS  LOW SECURITY ")
    elif total_points<=4 :
        print("PASSWORD IS MEDIUM  SECURITY ")
    elif total_points<=5 :
        print("PASSWORD IS HIGH  SECURITY ")
password_checker()