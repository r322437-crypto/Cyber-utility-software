import customtkinter as tk
import sqlite3
from datetime import datetime ,timedelta
from PIL import Image
import random
import string
from pathlib import Path
import hashlib
from tkinter import filedialog
from pypdf import PdfReader, PdfWriter
username_=[]
def forgetx():
    usernamenew.place_forget()
    new_password.place_forget()
    new2_password.place_forget()
    create_ac.place_forget()
    back_button.place_forget()
    confirmed.place_forget()
    questions.place_forget()
    answer.place_forget()
    creating.place_forget()
    slk.place_forget()
    reset2.place_forget()
    reset.place_forget()
    changespass.place_forget()
    ffff.place_forget()
    back_.place_forget()
    buto3.place_forget()
    ens.place_forget()
    ens2.place_forget()
    buto2.place_forget()
    buto1.place_forget()
    sog.place_forget()
    sgg.place_forget()
    b2.place_forget()
    entt.place_forget()
    level.place_forget()
    levels.place_forget()
    ent.place_forget()
    e.place_forget()
    bd.place_forget()
    framed.place_forget()
    framed2.place_forget()
    ffff.place_forget()
    buto3.place_forget()
    ens.place_forget()
    ens2.place_forget()
    store.place_forget()
    openb_.place_forget()
    store.place_forget()
    result.place_forget()
    ffff.place_forget()
    back_.place_forget()
    buto3.place_forget()
    ens.place_forget()
    ens2.place_forget()
    buto2.place_forget()
    buto1.place_forget()
    sog.place_forget()
    sgg.place_forget()
    b2.place_forget()
    entt.place_forget()
    level.place_forget()
    levels.place_forget()
    ent.place_forget()
    e.place_forget()
    bd.place_forget()
    framed.place_forget()
    framed2.place_forget()
    store.place_forget()
    result.place_forget()
    buto2.place_forget()
    buto1.place_forget()
    pbl.place_forget()
    pb.place_forget()
    pdll.place_forget()
    pdllb.place_forget()
    pds.place_forget()
    pdsb.place_forget()
    kkk.place_forget()
    openb_.place_forget()
    openb_2.place_forget()
    seg2.place_forget()
def login():#backlogin
    image_lab.configure(image=my)
    image_lab.pack()
    user.place(x=740,y=182)
    password.place(x=740,y=240)
    logins.place(x=740,y=310)
    signs.place(x=740,y=400)
    forget_.place(x=970,y=280)
    usernamenew.place_forget()
    new_password.place_forget()
    new2_password.place_forget()
    create_ac.place_forget()
    back_button.place_forget()
    confirmed.place_forget()
    questions.place_forget()
    answer.place_forget()
    creating.place_forget()
    slk.place_forget()
    reset2.place_forget()
    reset.place_forget()
    changespass.place_forget()
#login section
def login_button():
    image_lab.configure(image=my)
    username=user.get()
    pd_data=password.get()
    user.delete(0, "end")
    password.delete(0, "end")
    con = sqlite3.connect("usertest13.db")
    c = con.cursor()
    m=con.cursor()
    m.execute("SELECT name FROM userlog3 WHERE name =?", (username,))
    cm = m.fetchone()
    if cm is not None:
        pass
    else:
        wrong.place(x=720,y=470)
    o = sqlite3.connect("usertest13.db")
    b = o.cursor()
    b.execute("SELECT ac_block FROM userlog3 WHERE name =?", (username,))
    old = ""
    f = b.fetchone()
    if f is None:
        pass
    else:
        for i in f:
            old += i
        now = datetime.now()
        old__ = datetime.fromisoformat(old)
        if now > old__:
            c.execute("SELECT password FROM userlog3 WHERE name =?", (username,))
            p = c.fetchone()
            if p is not None:
                c = p[0]
                if c == pd_data:
                    username_.append(username)
                    homes()
                    wrong.place_forget()
                    g = sqlite3.connect("usertest13.db")
                    c = g.cursor()
                    c.execute("UPDATE userlog3 SET attempt=? WHERE name=?", (0, username,))
                    g.commit()
                    g.close()
                    if image_lab.winfo_manager():
                        creat = tk.CTkImage(light_image=Image.open(r"photos\eng_home.png"),
                                                   dark_image=Image.open(r"photos\eng_home.png"),
                                                   size=(1200, 650), )
                        image_lab.configure(image=creat)
                        user.place_forget()
                        password.place_forget()
                        logins.place_forget()
                        signs.place_forget()
                        forget_.place_forget()
                        image_lab.pack()
                else:
                    wrong.place(x=720,y=470)
                    g = sqlite3.connect("usertest13.db")
                    c = g.cursor()
                    c.execute("SELECT attempt FROM userlog3 WHERE name =?", (username,))
                    attempt = c.fetchone()[0]
                    attempt = attempt + 1
                    c.execute("UPDATE userlog3 SET attempt=? WHERE name=?", (attempt, username))
                    c.execute("SELECT attempt FROM userlog3 WHERE name =?", (username,))
                    og_attempt = c.fetchone()[0]
                    og_attempt = og_attempt
                    g.commit()
                    g.close()
                    o=og_attempt%3
                    if o == 0:
                        def show_toast(parent=root, text="YOUR AC IS BLOCKED", duration=5000, color="#d9534f"):
                            toast = tk.CTkToplevel(parent)
                            toast.overrideredirect(True)
                            toast.attributes("-topmost", True)
                            frame = tk.CTkFrame(toast, fg_color=color, corner_radius=8)
                            frame.pack()
                            tk.CTkLabel(frame, text=text, text_color="white").pack(padx=20, pady=20)
                            toast.after(duration, toast.destroy)
                        show_toast()
                        sql = sqlite3.connect("usertest13.db")
                        v = sql.cursor()
                        stores = datetime.now()
                        hd = stores + timedelta(minutes=1)
                        hs = hd.isoformat()
                        v.execute("UPDATE userlog3 SET ac_block=? WHERE name=?", (hs, username))
                        sql.commit()
                        sql.close()
                        con.commit()
                        con.close()
                    else:
                        pass
        else:
            def show_toast(parent=root, text="YOUR AC IS BLOCKED\n TRY AGIN LATER", duration=5000, color="#d9534f"):
                toast = tk.CTkToplevel(parent)
                toast.overrideredirect(True)
                toast.attributes("-topmost", True)
                frame = tk.CTkFrame(toast, fg_color=color, corner_radius=8)
                frame.pack()
                tk.CTkLabel(frame, text=text, text_color="white").pack(padx=20, pady=20)
                toast.after(duration, toast.destroy)
            show_toast()
#creating new ac
def sign():
    if image_lab.winfo_manager():
        create = tk.CTkImage(light_image=Image.open(r"photos\c1.png"),
                             dark_image=Image.open(r"photos\c1.png"),
                             size=(1200, 650), )
        image_lab.configure(image=create)
        user.place_forget()
        password.place_forget()
        logins.place_forget()
        signs.place_forget()
        forget_.place_forget()
        image_lab.pack()
        usernamenew.place(x=400,y=220)
        new_password.place(x=400,y=290)
        new2_password.place(x=400, y=350)
        create_ac.place(x=400,y=420)
        back_button.place(x=500,y=500)
        confirmed.place(x=732,y=222)
def siging():
    try:
        username=usernamenew.get()
        new_passwords=new_password.get()
        new2_passwords=new2_password.get()
        if new2_passwords == new_passwords:
            v = sqlite3.connect("usertest13.db")
            vs = v.cursor()
            l = usernamenew.get()
            vs.execute("SELECT name FROM userlog3 WHERE name =?", (l,))
            gd = vs.fetchone()
            if gd is not None:
                gr.configure(root, text="USER ALREADY EXIST", text_color="red", bg_color="#0146BF", fg_color="#0146BF")
                create_ac.configure(state="disabled")
                gr.place(x=600, y=259)
            else:
                gr.configure(root, text=" UNIQUE ", text_color="WHITE", bg_color="#0146BF", fg_color="#0146BF")
                create_ac.configure(state="enabled")
                gr.place(x=600, y=259)
            table_name = username
            conn = sqlite3.connect("usertest13.db")
            c = conn.cursor()
            noway = datetime.now()
            pp = noway.isoformat()
            c.execute("CREATE TABLE IF NOT EXISTS userlog3(name TEXT UNIQUE,password TEXT,table_ TEXT ,ac_block TEXT,question TEXT,answer TEXT,attempt INTEGER)")
            c.execute("INSERT INTO userlog3(name , password,table_,ac_block) VALUES(?,?,?,?)",(username, new_passwords, table_name, pp,))
            conn.commit()

            def sign_():
                if image_lab.winfo_manager():
                    create2 = tk.CTkImage(light_image=Image.open(r"photos\c2.png"),
                                               dark_image=Image.open(r"photos\c2.png"),
                                               size=(1200, 650), )
                    image_lab.configure(image=create2)
                    image_lab.pack()
                    usernamenew.place_forget()
                    new_password.place_forget()
                    new2_password.place_forget()
                    create_ac.place_forget()
                    confirmed.place_forget()
                    back_button.place_forget()
                    gr.place_forget()
                    gh.place_forget()
                    questions.place(x=400,y=240)
                    answer.place(x=400,y=300)
                    creating.place(x=400,y=390)
                    creating.configure(command=sign_2)
            def sign_2():
                q=questions.get()
                a=answer.get()
                j=sqlite3.connect("usertest13.db")
                fo=j.cursor()
                fo.execute(f"CREATE TABLE IF NOT EXISTS {table_name}(name TEXT,protect_pass TEXT)")
                fo.execute("UPDATE userlog3 SET question=? WHERE name=?", (q, username))
                fo.execute("UPDATE userlog3 SET answer=? WHERE name=?", (a, username))
                fo.execute("UPDATE userlog3 SET attempt=? WHERE name=?", (0, username))
                image_lab.configure(image=my)
                j.commit()
                j.close()
                login()
            sign_()
            conn.commit()
            conn.close()
        else:
            v = sqlite3.connect("usertest13.db")
            vs = v.cursor()
            l = usernamenew.get()
            vs.execute("SELECT name FROM userlog3 WHERE name =?", (l,))
            gd = vs.fetchone()
            if gd is not None:
                gr.configure(root, text="USER ALREADY EXIST", text_color="red", bg_color="#0146BF", fg_color="#0146BF")
                create_ac.configure(state="disabled")
                gr.place(x=600, y=259)
            else:
                gr.configure(root, text=" UNIQUE ", text_color="WHITE", bg_color="#0146BF", fg_color="#0146BF")
                create_ac.configure(state="enabled")
                gr.place(x=600, y=259)
            gh.configure(root,text="password is not match",text_color="red",bg_color="#0146BF",fg_color="#0146BF")
            gh.place(x=600, y=390)
    except sqlite3.IntegrityError:
        pass
#THIS FUNCTION WORKING FOR  CREATE NEW AC TO CHECK AC IS EXITS OR NOT
def check():
    v=sqlite3.connect("usertest13.db")
    vs=v.cursor()
    l=usernamenew.get()
    vs.execute("SELECT name FROM userlog3 WHERE name =?", (l,))
    gd=vs.fetchone()
    if gd is not None:
        gr.configure(root,text="USER ALREADY EXIST",text_color="red",bg_color="#0146BF",fg_color="#0146BF")
        create_ac.configure(state="disabled")
        gr.place(x=600,y=259)
    else:
        gr.configure(root,text=" UNIQUE ",text_color="WHITE",bg_color="#0146BF",fg_color="#0146BF")
        create_ac.configure(state="enabled")
        gr.place(x=600, y=259)
#AC FORGET SECTION
def forget():
    o=tk.CTkImage(light_image=Image.open(r"photos\f1.png"),
                  dark_image=Image.open(r"photos\f1.png"),
                  size=(1200, 650),)
    image_lab.configure(image=o)
    user.place_forget()
    password.place_forget()
    logins.place_forget()
    signs.place_forget()
    forget_.place_forget()
    foruser.place(x=410,y=292)
    foruser3.place(x=410, y=390)
    foruser3.configure(command=for2)
def for2():
    l=foruser.get()
    v = sqlite3.connect("usertest13.db")
    vs = v.cursor()
    vs.execute("SELECT name FROM userlog3 WHERE name =?", (l,))
    gd = vs.fetchone()
    if gd is not None:
        f2=tk.CTkImage(light_image=Image.open(r"photos\f2.png"),
                       dark_image=Image.open(r"photos\f2.png"),
                       size=(1200, 650),)
        image_lab.configure(image=f2)
        foruser.place_forget()
        foruser3.place_forget()
        foruser2.place_forget()
        vs.execute("SELECT question FROM userlog3 WHERE name =?", (l,))
        h=vs.fetchone()[0]
        foruser21.configure(text=h+"?",font=("",24),bg_color="#0146BF",fg_color="#0146BF")
        foruser21.place(x=410,y=290)
        foruser22.place(x=410, y=390)
        foruser23.place(x=410, y=450)
    else:
        foruser2.place(x=550,y=350)
def for22():
    an=foruser22.get()
    v=sqlite3.connect("usertest13.db")
    w=v.cursor()
    l=foruser.get()
    w.execute("SELECT answer FROM userlog3 WHERE name =?", (l,))
    gd=w.fetchone()[0]
    o = sqlite3.connect("usertest13.db")
    b = o.cursor()
    b.execute("SELECT ac_block FROM userlog3 WHERE name =?", (l,))
    old = ""
    f = b.fetchone()
    print(an)
    print(gd)
    if f is None:
        pass
    else:
        for i in f:
            old += i
        now = datetime.now()
        old__ = datetime.fromisoformat(old)
        if now > old__:
            if gd == an:
                #password rest section
                f3=tk.CTkImage(light_image=Image.open(r"photos\f3.png"),
                               dark_image=Image.open(r"photos\f3.png"),
                               size=(1200, 650),)
                image_lab.configure(image=f3)
                foruser21.place_forget()
                foruser23.place_forget()
                foruser22.place_forget()
                reset.place(x=410, y=290)
                reset2.place(x=410, y=360)
                changespass.place(x=410, y=420)
                homes()
            else:
                g = sqlite3.connect("usertest13.db")
                c = g.cursor()
                c.execute("SELECT attempt FROM userlog3 WHERE name =?", (l,))
                attempt = c.fetchone()[0]
                attempt = attempt + 1
                c.execute("UPDATE userlog3 SET attempt=? WHERE name=?", (attempt, l))
                c.execute("SELECT attempt FROM userlog3 WHERE name =?", (l,))
                og_attempt = c.fetchone()[0]
                og_attempt = og_attempt
                g.commit()
                g.close()
                o = og_attempt % 3
            if o == 0:
                def show_toast(parent=root, text="YOUR AC IS BLOCKED\n TRY AGIN LATER", duration=5000, color="#d9534f"):
                    toast = tk.CTkToplevel(parent)
                    toast.overrideredirect(True)
                    toast.attributes("-topmost", True)
                    frame = tk.CTkFrame(toast, fg_color=color, corner_radius=8)
                    frame.pack()
                    tk.CTkLabel(frame, text=text, text_color="white").pack(padx=20, pady=20)
                    toast.after(duration, toast.destroy)

                show_toast()
                sql = sqlite3.connect("usertest13.db")
                v = sql.cursor()
                stores = datetime.now()
                hd = stores + timedelta(minutes=1)
                hs = hd.isoformat()
                v.execute("UPDATE userlog3 SET ac_block=? WHERE name=?", (hs, l))
                sql.commit()
                sql.close()
            else:
                pass
        else:
            def show_toast(parent=root, text="YOUR AC IS BLOCKED\n TRY AGIN LATER", duration=5000, color="#d9534f"):
                toast = tk.CTkToplevel(parent)
                toast.overrideredirect(True)
                toast.attributes("-topmost", True)
                frame = tk.CTkFrame(toast, fg_color=color, corner_radius=8)
                frame.pack()
                tk.CTkLabel(frame, text=text, text_color="white").pack(padx=20, pady=20)
                toast.after(duration, toast.destroy)
            show_toast()
#rest password section
def changespass_():
    a=reset.get()
    b=reset2.get()
    l = foruser.get()
    if a ==b:
        sql=sqlite3.connect("usertest13.db")
        c=sql.cursor()
        c.execute("UPDATE userlog3 SET password=? WHERE name=?", (a, l))
        sql.commit()
        sql.close()
        login()
    else:
        slk.place(x=410,y=400)

def homes():
    creat = tk.CTkImage(light_image=Image.open(r"photos\eng_home.png"),
                        dark_image=Image.open(r"photos\eng_home.png"),
                        size=(1200, 650), )
    creat_m = tk.CTkImage(light_image=Image.open(r"photos\malahome.png"),
                          dark_image=Image.open(r"photos\malahome.png"),
                          size=(1200, 650), )
    creat2 = tk.CTkImage(light_image=Image.open(r"photos\slide.png"),
                         dark_image=Image.open(r"photos\slide.png"),
                         size=(260, 650), )
    passwordtoool = tk.CTkImage(light_image=Image.open(r"photos\password_tools_page.png"),
                                dark_image=Image.open(r"photos\password_tools_page.png"),
                                size=(1200, 650), )
    slide = tk.CTkLabel(root, image=creat2, text="")
    password_store__ = tk.CTkImage(light_image=Image.open(r"photos\1_password_storage.png"),
                                   dark_image=Image.open(r"photos\1_password_storage.png"),
                                   size=(1200, 650), )
    password_store__2 = tk.CTkImage(light_image=Image.open(r"photos\2_add_account_storing.png"),
                                    dark_image=Image.open(r"photos\2_add_account_storing.png"),
                                    size=(1200, 650), )
    three = tk.CTkImage(light_image=Image.open(r"photos\3.png"),
                        dark_image=Image.open(r"photos\3.png"),
                        size=(1200, 650), )
    hash_ = tk.CTkImage(light_image=Image.open(r"photos\hash1.png"),
                        dark_image=Image.open(r"photos\hash1.png"),
                        size=(1200, 650), )
    pp = tk.CTkImage(light_image=Image.open(r"photos\pdfim.png"),
                     dark_image=Image.open(r"photos\pdfim.png"),
                     size=(1200, 650), )
    def s():

        if slide.winfo_manager():
            slide.place_forget()
            button.place(relx=0.022, rely=0.042, anchor="nw")
            button.lift()
            file_hash.place_forget()
            passwordtool.place_forget()
            homebutton.place_forget()
            passwordstore.place_forget()
            pdf.place_forget()
            txt.place_forget()
            zipp.place_forget()
        else:
            slide.place(x=0, y=0, anchor="nw")
            button.place(relx=0.02, rely=0.04, anchor="nw")
            homebutton.place(relx=0.05, rely=0.16, anchor="nw")
            passwordtool.place(relx=0.05, rely=0.258, anchor="nw")
            passwordstore.place(relx=0.05, rely=0.348, anchor="nw")
            file_hash.place(relx=0.05, rely=0.438, anchor="nw")
            pdf.place(relx=0.05, rely=0.528, anchor="nw")
            txt.place(relx=0.05, rely=0.618, anchor="nw")
            zipp.place(relx=0.05, rely=0.708, anchor="nw")
            slide.lift()
            button.lift()
            homebutton.lift()
            passwordtool.lift()
            pdf.lift()
            passwordstore.lift()
            file_hash.lift()
            txt.lift()
            zipp.lift()
    def home():
        s()
        forgetx()
        image_lab.configure(image=creat)
        seg.set("english")
        seg.place(x=600, y=40)
    def homeseg(value):
        if value == "english":
            image_lab.configure(image=creat)
        elif value == "malayalam":
            image_lab.configure(image=creat_m)
    def passwordtool__():
        seg.place_forget()
        s()
        forgetx()
        level.place(x=890, y=450)
        sog.place(x=650, y=450)
        def g():  # gen button
            try:
                ent.delete(0, "end")
                number = int(e.get())
                if number < 7:
                    def show_toast2(parent=root, text="ENTER NUMBER GRATER THAN SEVEN", duration=5000,
                                    color="#d9534f"):
                        toast = tk.CTkToplevel(parent)
                        toast.overrideredirect(True)
                        toast.attributes("-topmost", True)
                        frame = tk.CTkFrame(toast, fg_color=color, corner_radius=8)
                        frame.pack()
                        tk.CTkLabel(frame, text=text, text_color="white").pack(padx=20, pady=20)
                        toast.after(duration, toast.destroy)

                    show_toast2()
                elif number <= 100:
                    numb = number * 4
                    framed2.configure(width=numb)
                    framed2.place(x=60, y=270)
                    sd = ""
                    for i in range(number):
                        n = [string.ascii_letters, string.digits, string.punctuation]
                        a = random.randint(0, 2)
                        re = n[a]
                        sp = random.choice(re)
                        sd += sp
                    ent.insert(0, sd)
            except ValueError:
                def show_toast2(parent=root, text="ENTER NUMBER", duration=5000,
                                color="#d9534f"):
                    toast = tk.CTkToplevel(parent)
                    toast.overrideredirect(True)
                    toast.attributes("-topmost", True)
                    frame = tk.CTkFrame(toast, fg_color=color, corner_radius=8)
                    frame.pack()
                    tk.CTkLabel(frame, text=text, text_color="white").pack(padx=20, pady=20)
                    toast.after(duration, toast.destroy)

                show_toast2()
        def hh():
            seg.place_forget()
            ens.place_forget()
            ens2.place_forget()
            te = ""
            passs_ = entt.get()
            sgg.place_forget()
            sog.configure(text="SUGGESTION")

            password__ = len(passs_)
            sym = string.punctuation
            total_points = 0
            if password__ >= 8:
                total_points += 1
            else:
                te = "ADD MORE THAN 8 CHARACTERS\n"
                sgg.configure(text=te)
                sgg.place(x=650, y=490)
            if passs_.islower():
                te += "USE UPPER CASE\n"
                sgg.place_forget()
                sgg.configure(text=te)
                sgg.place(x=650, y=490)
            else:
                total_points += 1
            if passs_.isupper():
                sgg.place_forget()
                te += "USE LOWER CASE\n"
                sgg.configure(text=te)
                sgg.place(x=650, y=490)
            else:
                total_points += 1
            if passs_.isdigit():
                sgg.place_forget()
                te += "ADD LETTER AND SYMBOLS\n"
                sgg.configure(text=te)
                sgg.place(x=650, y=490)
            else:
                di = 0
                for i in passs_:
                    if i.isdigit():
                        total_points += 1
                        di += 1
                        break
                if di == 0:
                    sgg.place_forget()
                    te += "ADD DIGITS\n"
                    sgg.configure(text=te)
                    sgg.place(x=650, y=490)
            sym_ = 0
            for i in passs_:
                if i in sym:
                    total_points += 1
                    sym_ += 1
                    break
            if sym_ == 0:
                te += "ADD SYMBOLS\n"
                sgg.place_forget()
                sgg.configure(text=te)
                sgg.place(x=650, y=490)
            spaces = 0
            for i in passs_:
                if i == " ":
                    spaces -= 1
            if spaces == 1:
                te += "NO SPACES \n"
                sgg.place_forget()
                sgg.configure(text=te)
                sgg.place(x=650, y=490)
            if total_points == 0:
                levels.place_forget()
                levels.configure(text="PASSWORD IS EMPTY ")
                levels.place(x=890, y=490)
            elif total_points <= 2:
                level.place_forget()
                levels.configure(text="PASSWORD IS VERY LOW SECURITY  ")
                levels.place(x=890, y=490)
            elif total_points <= 3:
                levels.place_forget()
                levels.configure(text="PASSWORD IS LOW SECURITY  ")
                levels.place(x=890, y=490)
            elif total_points <= 4:
                levels.place_forget()
                levels.configure(text="PASSWORD IS MEDIUM SECURITY  ")
                levels.place(x=890, y=490)
            elif total_points <= 5:
                if password__ > 99:
                    sgg.place_forget()
                    levels.place_forget()
                    levels.configure(text="PASSWORD IS EXTREMELY HIGH SECURITY  ")
                    levels.place(x=890, y=490)
                else:
                    sgg.place_forget()
                    levels.place_forget()
                    levels.configure(text="PASSWORD IS HIGH SECURITY  ")
                    levels.place(x=890, y=490)
        b2.configure(command=hh)
        bd.configure(command=g)
        entt.place(x=635, y=263)
        ent.place(x=80, y=487.5)
        b2.place(x=635, y=372)
        e.place(x=515, y=272, anchor="center")
        bd.place(x=270, y=405, anchor="center")
        framed.place(x=60, y=270)
        image_lab.configure(image=passwordtoool)
    def _password_store():
        s()
        seg.place_forget()
        print(username_[0])
        forgetx()
        image_lab.configure(image=password_store__)
        buto1.place(x=460, y=250)
        buto2.place(x=460, y=350)
        def buto():  # creating new storing acs
            ffff.place_forget()
            buto2.place_forget()
            buto1.place_forget()
            image_lab.configure(image=password_store__2)
            ens.place(x=460, y=250)
            ens2.place(x=460, y=350)
            buto3.place(x=460, y=400)
            back_.place(x=460, y=450)
            def storing():
                account_name = ens.get()
                account_password = ens2.get()
                sql = sqlite3.connect("usertest13.db")
                c = sql.cursor()
                dddd=username_[0]
                user_namess=str(user.get())
                print(user_namess)
                c.execute(f"INSERT INTO {dddd}(name,protect_pass)VALUES(?,?)", (account_name, account_password))
                sql.commit()
                sql.close()
            def back_storing():
                forgetx()
                image_lab.configure(image=password_store__)
                buto1.place(x=460, y=250)
                buto2.place(x=460, y=350)
            back_.configure(command=back_storing)
            buto3.configure(command=storing)
        def but_os():  # viewing
            image_lab.configure(image=three)
            forgetx()
            back_.place(x=460, y=550)
            seg.place_forget()
            ffff.place(relx=0.5, rely=0.5, anchor="center")
            sql = sqlite3.connect("usertest13.db")
            c = sql.cursor()
            a = []
            dddd=username_[0]
            c.execute(f"SELECT * FROM {dddd}")
            p = c.fetchall()
            for i in p:
                a += i
            ass = len(a) // 2
            fc = 0
            sd = 1
            for i in range(ass):
                prin = a[fc]
                pri2 = a[sd]
                t = prin + "    :   " + pri2
                g = tk.CTkEntry(ffff, placeholder_text="", width=400, height=40)
                g.pack()
                g.insert(0, t)
                fc += 2
                sd += 2

            def back_storing():
                forgetx()
                image_lab.configure(image=password_store__)
                buto1.place(x=460, y=250)
                buto2.place(x=460, y=350)
            back_.configure(command=back_storing)
        buto1.configure(command=buto)
        buto2.configure(command=but_os)
    def hashing():
        # seg2= tk.CTkSegmentedButton(root, values=["store", "check"],)
            forgetx()
            s()
            seg.place_forget()
            image_lab.configure(image=hash_)
            seg2.place(x=300, y=150)
            def segg(values):
                if values =="                                   STORE                                             ":
                    print("u")
                    forgetx()
                    store.place(x=500, y=250)
                    openb_.place(x=550, y=350)
                    def open_():
                        file = filedialog.askopenfilename()
                        def soo():
                            file_place = Path(file)
                            if file_place.exists():
                                read = file_place.read_bytes()
                                jcu_ = hashlib.md5(read).hexdigest()
                                a = file_place.name
                                userr_ = str(username_[0]) + "file"
                                sql = sqlite3.connect("usertest13.db")
                                c = sql.cursor()
                                print(userr_)
                                c.execute(f"CREATE TABLE IF NOT EXISTS {userr_}(file_name TEXT,juc_value TEXT)")
                                c.execute(f"INSERT INTO {userr_} VALUES(?,?)", (a, jcu_))
                                sql.commit()
                                sql.close()
                        store.configure(command=soo)
                    openb_.configure(command=open_)
                    image_lab.configure(image=hash_)
                else:
                    forgetx()
                    kkk.place(x=450, y=350)
                    openb_2.place(x=500, y=250)
                    seg.place_forget()
                    def opem():
                        file = filedialog.askopenfilename()

                        def hashl():
                            file_place = Path(file)
                            if file_place.exists():
                                read = file_place.read_bytes()
                                jcu2_ = hashlib.md5(read).hexdigest()
                                a = file_place.name
                                userr_ = str(username_[0]) + "file"
                                sql = sqlite3.connect("usertest13.db")
                                c = sql.cursor()
                                c.execute(f"SELECT juc_value FROM {userr_} WHERE  file_name= ?", (a,))
                                c = c.fetchone()
                                jcu1 = ""
                                for i in c:
                                    jcu1 += i
                                print(jcu1)
                                if jcu1 != jcu2_:
                                    result.configure(text="FILE IS  CHANGED ")
                                    result.place(x=500, y=400)
                                elif jcu1 == jcu2_:
                                    result.configure(text="FILE IS DID T CHANGED ")
                                    result.place(x=500, y=400)

                        kkk.configure(command=hashl)


                    openb_2.configure(command=opem)


            seg2.configure(command=segg)
    def pdfrr():
        seg.place_forget()
        s()
        forgetx()
        image_lab.configure(image=pp)
        pbl.place(x=400, y=240)
        pb.place(x=550,y=240)
        pdll.place(x=400,y=300)
        pdllb.place(x=550,y=300)
        pds.place(x=380,y=380)
        pdsb.place(x=550,y=380)
        ppp=[]
        def select():
            selected=filedialog.askopenfilename()
            ppp.append(selected)
        def lpdf():
            save = filedialog.asksaveasfilename(defaultextension=".pdf",
                                                filetypes=[("PDF", "*.pdf")],
                                                initialfile="pro.pdf",)
            passworxd=pdllb.get()
            reader = PdfReader(ppp[0])
            writer = PdfWriter(clone_from=reader)
            writer.encrypt(passworxd)
            with open(save, "wb") as fggg:
                writer.write(fggg)
            print("protected file")
        pdsb.configure(command=lpdf)
        pb.configure(command=select)


    image_lab.configure(image=hash_)
    image_lab.pack()
    button = tk.CTkButton(root, text="w", width=40, height=40, command=s)
    button.place(relx=0.022, rely=0.042, anchor="nw")
    homebutton = tk.CTkButton(root, text="HOME", width=180, height=43, command=home,border_color="#0148C4",bg_color="#0148C4",fg_color="#38CFFF",)
    passwordtool=tk.CTkButton(root, text="Password tools", width=180, height=43, command=passwordtool__,border_color="#0148C4",bg_color="#0148C4",fg_color="#38CFFF",)
    passwordstore=tk.CTkButton(root, text="Password storing", width=180, height=43, command=_password_store,border_color="#0148C4",bg_color="#0148C4",fg_color="#38CFFF",)
    file_hash=tk.CTkButton(root, text="file hashing", width=180, height=43, command=hashing,border_color="#0148C4",bg_color="#0148C4",fg_color="#38CFFF",)
    pdf=tk.CTkButton(root, text="Pdf protection", width=180, height=43, command=pdfrr,border_color="#0148C4",bg_color="#0148C4",fg_color="#38CFFF",)
    txt=tk.CTkButton(root, text="text protection", width=180, height=43, command=home,border_color="#0148C4",bg_color="#0148C4",fg_color="#38CFFF",)
    zipp=tk.CTkButton(root, text="zip protection", width=180, height=43, command=home,border_color="#0148C4",bg_color="#0148C4",fg_color="#38CFFF",)
    seg=tk.CTkSegmentedButton(root,values=["english","malayalam"],command=homeseg)
    seg.place(x=600, y=40)
    seg.set("english")

root=tk.CTk()
root.geometry("1200x650")
root.resizable(width=False, height=False)
root.title("CYBER UTILITY SUITE")
my=tk.CTkImage(light_image=Image.open(r"photos\ss.png"),
               dark_image=Image.open(r"photos\ss.png"),
               size=(1200, 650),)
image_lab=tk.CTkLabel(root,text="",image=my)
image_lab.pack()
user=tk.CTkEntry(root,placeholder_text=" Username",placeholder_text_color="#F4F7FF",
                 font=("",16),width=368,
                 height=44,fg_color="#0148C4",bg_color="#0148C4",
                 border_color="blue",corner_radius=6,border_width=2
                 )
user.place(x=740,y=182)
password=tk.CTkEntry(root,placeholder_text="Password",
                 font=("",16),width=370,
                 height=40,fg_color="#0148C4",bg_color="#0148C4",placeholder_text_color="#F4F7FF",
                 border_color="blue")
password.place(x=740,y=240)
logins=tk.CTkButton(root,text="LOGIN",width=368,height=50,corner_radius=10,border_width=2,border_color="#0148C4",bg_color="#0148C4",font=("",14),text_color="black",fg_color="#38CFFF",command=login_button)
logins.place(x=740,y=310)
signs=tk.CTkButton(root,text="CREATE NEW AC",text_color="black",font=("",14),width=368,height=50,corner_radius=10,border_width=2,border_color="#0148C4",bg_color="#0148C4",fg_color="#38CFFF",command=sign)
signs.place(x=740,y=400)
#forget
forget_=tk.CTkButton(root,text="Forget password ?",bg_color="#0146BF",fg_color="#0146BF",command=forget)
forget_.place(x=970,y=280)
wrong = tk.CTkLabel(root, text="SOMETHING WRONG CHECK USERNAME/PASSWORD IN CORRECT ", text_color="white",bg_color="red",fg_color="red")
#create_new ac
usernamenew=tk.CTkEntry(root,placeholder_text=" Username",placeholder_text_color="#F4F7FF",
                 font=("",16),width=330,
                 height=44,fg_color="#0148C4",bg_color="#0148C4",
                 border_color="blue",corner_radius=6,border_width=2
                 )
new_password = tk.CTkEntry(root, placeholder_text="Password",
                               font=("", 16), width=370,
                               height=40, fg_color="#0148C4", bg_color="#0148C4", placeholder_text_color="#F4F7FF",
                               border_color="blue")
new2_password = tk.CTkEntry(root, placeholder_text=" Confirmed-Password",
                                   font=("", 16), width=370,
                                   height=40, fg_color="#0148C4", bg_color="#0148C4", placeholder_text_color="#F4F7FF",
                                   border_color="blue")
create_ac=tk.CTkButton(root,text="CREATE NEW AC",text_color="black",font=("",14),width=368,height=50,corner_radius=10,border_width=2,border_color="#0148C4",bg_color="#0148C4",fg_color="#38CFFF",state="disabled",command=siging)
back_button=tk.CTkButton(root,text="back to login",bg_color="#0146BF",fg_color="#0146BF",command=login)
confirmed=tk.CTkButton(root, text="✓", text_color="black",bg_color="#0146BF",fg_color="green", font=("", 14), width=40, height=40,corner_radius=11,command=check)
gr=tk.CTkLabel(root,text="user already exist ",text_color="red",bg_color="#0146BF",fg_color="#0146BF")
gh=tk.CTkLabel(root,text="password is match",text_color="red",bg_color="#0146BF",fg_color="#0146BF")
#create new 2
questions=tk.CTkEntry(root,placeholder_text="Enter a security question",placeholder_text_color="#F4F7FF",
                 font=("",16),width=370,
                 height=44,fg_color="#0148C4",bg_color="#0148C4",
                 border_color="blue",corner_radius=6,border_width=2
                 )
answer= tk.CTkEntry(root, placeholder_text="Your answer",
                               font=("", 16), width=370,
                               height=40, fg_color="#0148C4", bg_color="#0148C4", placeholder_text_color="#F4F7FF",
                               border_color="blue")
creating=tk.CTkButton(root,text="CREATE NEW AC",text_color="black",font=("",14),width=368,height=50,corner_radius=10,border_width=2,border_color="#0148C4",bg_color="#0148C4",fg_color="#38CFFF")
foruser=tk.CTkEntry(root,placeholder_text="ENTER YOU USER NAME",placeholder_text_color="#F4F7FF",
                 font=("",16),width=370,
                 height=44,fg_color="#0148C4",bg_color="#0148C4",
                 border_color="blue",corner_radius=6,border_width=2)
foruser2=tk.CTkLabel(root,text="AC DIDIT EXIST ", text_color="white",bg_color="red",fg_color="red")
foruser3=tk.CTkButton(root,text="SEARCHING",text_color="black",font=("",14),width=368,height=50,corner_radius=10,border_width=2,border_color="#0148C4",bg_color="#0148C4",fg_color="#38CFFF")
foruser21=tk.CTkLabel(root)
foruser22=tk.CTkEntry(root,placeholder_text="Your answer",placeholder_text_color="#F4F7FF",
                 font=("",16),width=370,
                 height=44,fg_color="#0148C4",bg_color="#0148C4",
                 border_color="blue",corner_radius=6,border_width=2)
foruser23=tk.CTkButton(root,text="Verify Answer",text_color="black",font=("",14),width=368,height=50,corner_radius=10,border_width=2,border_color="#0148C4",bg_color="#0148C4",fg_color="#38CFFF",command=for22)
# reset password
reset=tk.CTkEntry(root,placeholder_text="New password",placeholder_text_color="#F4F7FF",
                 font=("",16),width=370,
                 height=44,fg_color="#0148C4",bg_color="#0148C4",
                 border_color="blue",corner_radius=6,border_width=2)
reset2=tk.CTkEntry(root,placeholder_text="confirmed-password",placeholder_text_color="#F4F7FF",
                 font=("",16),width=370,
                 height=44,fg_color="#0148C4",bg_color="#0148C4",
                 border_color="blue",corner_radius=6,border_width=2)
changespass=tk.CTkButton(root,text="CHANGE PASSWORD ",text_color="black",font=("",14),width=368,height=50,corner_radius=10,border_width=2,border_color="#0148C4",bg_color="#0148C4",fg_color="#38CFFF",command=changespass_)
slk=tk.CTkLabel(root,text="password not match ")
framed = tk.CTkFrame(root, width=400, height=5, bg_color="white", fg_color="white",corner_radius=10)
framed2 = tk.CTkFrame(root, width=400, height=5, bg_color="black", fg_color="black",corner_radius=10)
bd = tk.CTkButton(root, text="GENERATE", text_color="black",width=412, height=41, border_color="#0148C4", bg_color="#0148C4",#
                      fg_color="#38CFFF")
e = tk.CTkEntry(root, width=85, height=35, border_color="#0148C4", bg_color="#0148C4", fg_color="#0148C4", )

ent = tk.CTkEntry(root, width=470, height=42)
entt = tk.CTkEntry(root, width=507, height=42, placeholder_text="    ENTER PASSWORD   ", placeholder_text_color="white")
b2 = tk.CTkButton(root, text="CHECK", text_color="black", width=212, height=42, border_color="#0148C4",
                  bg_color="#0148C4",  #
                  fg_color="#38CFFF", )
sog = tk.CTkLabel(root, border_color="#0148C4", bg_color="#0148C4", fg_color="#0148C4", text="SUGGESTION")
sgg = tk.CTkLabel(root, border_color="#0148C4", bg_color="#0148C4", fg_color="#0148C4")
level = tk.CTkLabel(root, border_color="#0148C4", bg_color="#0148C4", fg_color="#0148C4", text="LEVEL OF SECURITY")
levels = tk.CTkLabel(root)
buto1=tk.CTkButton(root,text="+ CREATE NEW AC",width=280, height=43,border_color="#0148C4",bg_color="#0148C4",fg_color="#38CFFF",)
buto2= tk.CTkButton(root,text="VIEW SAVED PASSWORDS", width=280, height=43, border_color="#0148C4", bg_color="#0148C4", fg_color="#38CFFF")
ens=tk.CTkEntry(root,placeholder_text="ACCOUNT NAME Eg(Gmail .)",width=280,height=40)
ens2= tk.CTkEntry(root, placeholder_text="PASSWORD",width=280,height=40)
buto3=tk.CTkButton(root,width=280, height=43,border_color="#0148C4",bg_color="#0148C4",fg_color="#38CFFF",)
back_=tk.CTkButton(root,width=100,text="back", height=43,border_color="#0148C4",bg_color="#0148C4",fg_color="#38CFFF",)
ffff = tk.CTkScrollableFrame(root, width=800, height=300)
# hashing
hashb1 = tk.CTkButton(root, width=274, text="FILE STORE", height=47, border_color="#0148C4", bg_color="#0148C4",
                      fg_color="#38CFFF", )
hashb2 = tk.CTkButton(root, width=274, text="CHECK HASH", height=47, border_color="#0148C4", bg_color="#0148C4",
                      fg_color="#38CFFF", )
openb_ = tk.CTkButton(root, width=60, height=50, text="SELECT FILE ")
openb_2 = tk.CTkButton(root, width=60, height=50, text="SELECT FILE ")
store = tk.CTkButton(root, width=200, height=50, text="  STORE  ")
kkk= tk.CTkButton(root, width=200, height=50, text="  CHECK  ")
result=tk.CTkLabel(root,text="RESULT")
pbl = tk.CTkLabel(root, text="SELECT FILE LOCATION", border_color="#0148C4", bg_color="#0148C4")
pb = tk.CTkButton(root, text="SELECT", border_color="#0148C4", bg_color="#0148C4")
pdll = tk.CTkLabel(root, text="ENTER A PASSWORD", border_color="#0148C4", bg_color="#0148C4")
pdllb = tk.CTkEntry(root, placeholder_text="PASSWORD", border_color="#0148C4", bg_color="#0148C4")
pds = tk.CTkLabel(root, text="SAVE THE PROTECTED FILE")
pdsb = tk.CTkButton(root, text="SELECT", border_color="#0148C4", bg_color="#0148C4")
seg2= tk.CTkSegmentedButton(root, values=["                                   STORE                                             ",
                                              "                                   CHECK                                              "],
                                width=9000,height=60,bg_color="#0148C4",fg_color="#0148C4",)

root.mainloop()
