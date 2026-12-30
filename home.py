from pypdf import PdfReader, PdfWriter
import customtkinter as tk
from tkinter import filedialog
from PIL import Image
import  random
import string
import sqlite3
from pathlib import Path
import hashlib
def homes():
    root=tk.CTk()#
    root.geometry("1200x650")#
    creat = tk.CTkImage(light_image=Image.open(r"photos\eng_home.png"),
                        dark_image=Image.open(r"photos\eng_home.png"),
                        size=(1200, 650), )
    creat_m = tk.CTkImage(light_image=Image.open(r"photos\malahome.png"),
                        dark_image=Image.open(r"photos\malahome.png"),
                        size=(1200, 650), )
    creat2 = tk.CTkImage(light_image=Image.open(r"photos\slide.png"),
                         dark_image=Image.open(r"photos\slide.png"),
                         size=(260, 650), )
    passwordtoool=tk.CTkImage(light_image=Image.open(r"photos\password_tools_page.png"),
                         dark_image=Image.open(r"photos\password_tools_page.png"),
                         size=(1200, 650), )
    slide = tk.CTkLabel(root, image=creat2, text="")
    password_store__=tk.CTkImage(light_image=Image.open(r"photos\1_password_storage.png"),
                         dark_image=Image.open(r"photos\1_password_storage.png"),
                         size=(1200, 650),)
    password_store__2=tk.CTkImage(light_image=Image.open(r"photos\2_add_account_storing.png"),
                                dark_image=Image.open(r"photos\2_add_account_storing.png"),
                                size=(1200, 650),)
    three=tk.CTkImage(light_image=Image.open(r"photos\3.png"),
                                dark_image=Image.open(r"photos\3.png"),
                                size=(1200, 650),)
    hash_ = tk.CTkImage(light_image=Image.open(r"photos\hash1.png"),
                        dark_image=Image.open(r"photos\hash1.png"),
                        size=(1200, 650), )
    hash__=tk.CTkImage(light_image=Image.open(r"photos\hash2.png"),
                                dark_image=Image.open(r"photos\hash2.png"),
                                size=(1200, 650),)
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
        f.place_forget()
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
        image_lab.configure(image=creat)
        seg.set("english")
        seg.place(x=600,y=40)
    def homeseg(value):
        if value == "english":
            image_lab.configure(image=creat)
        elif value == "malayalam":
            image_lab.configure(image=creat_m)
    def passwordtool__():
        f.place_forget()
        buto3.place_forget()
        ens.place_forget()
        ens2.place_forget()
        s()
        seg.place_forget()
        buto2.place_forget()
        buto1.place_forget()
        level.place(x=890,y=450)
        sog.place(x=650, y=450)
        def g():#gen button
            try:
                ent.delete(0,"end")
                number = int(e.get())
                if  number <7 :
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
                elif number <= 100 :
                    numb = number * 4
                    framed2.configure(width=numb)
                    framed2.place(x=60, y=270)
                    sd=""
                    for i in range(number):
                        n = [string.ascii_letters, string.digits, string.punctuation]
                        a = random.randint(0, 2)
                        re = n[a]
                        sp = random.choice(re)
                        sd+=sp
                    ent.insert(0,sd)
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
            ens.place_forget()
            ens2.place_forget()
            te=""
            passs_=entt.get()
            sgg.place_forget()
            sog.configure(text="SUGGESTION")
            password__ = len(passs_)
            sym = string.punctuation
            total_points = 0
            if password__ >= 8:
                total_points += 1
            else:
                te="ADD MORE THAN 8 CHARACTERS\n"
                sgg.configure(text=te)
                sgg.place(x=650,y=490)
            if passs_.islower():
                te+="USE UPPER CASE\n"
                sgg.place_forget()
                sgg.configure(text=te)
                sgg.place(x=650, y=490)
            else:
                total_points += 1
            if passs_.isupper():
                sgg.place_forget()
                te+="USE LOWER CASE\n"
                sgg.configure(text=te)
                sgg.place(x=650, y=490)
            else:
                total_points += 1
            if passs_.isdigit():
                sgg.place_forget()
                te+="ADD LETTER AND SYMBOLS\n"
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
                    te+="ADD DIGITS\n"
                    sgg.configure(text=te)
                    sgg.place(x=650, y=490)
            sym_ = 0
            for i in passs_:
                if i in sym:
                    total_points += 1
                    sym_ += 1
                    break
            if sym_ == 0:
                te+="ADD SYMBOLS\n"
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
                if password__ >99:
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
        entt.place(x=635,y=263)
        ent.place(x=80,y=487.5)
        b2.place(x=635,y=372)
        e.place(x=515, y=272, anchor="center")
        bd.place(x=270, y=405, anchor="center")
        framed.place(x=60, y=270)
        image_lab.configure(image=passwordtoool)
    def _password_store():
        s()
        f.place_forget()
        buto3.place_forget()
        back_.place_forget()
        ens.place_forget()
        ens2.place_forget()
        seg.place_forget()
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
        image_lab.configure(image=password_store__)
        buto1.place(x=460,y=250)
        buto2.place(x=460,y=350)
        def buto():#creating new storing acs
            f.place_forget()
            buto2.place_forget()
            buto1.place_forget()
            image_lab.configure(image=password_store__2)
            ens.place(x=460,y=250)
            ens2.place(x=460, y=350)
            buto3.place(x=460, y=400)
            back_.place(x=460,y=450)
            def storing():
                account_name = ens.get()
                account_password = ens2.get()
                sql = sqlite3.connect("usertest13.db")
                c = sql.cursor()
                c.execute(f"INSERT INTO nisham(name,protect_pass)VALUES(?,?)", (account_name, account_password))
                sql.commit()
                sql.close()
            def back_storing():
                f.place_forget()
                buto3.place_forget()
                back_.place_forget()
                ens.place_forget()
                ens2.place_forget()
                seg.place_forget()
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
                image_lab.configure(image=password_store__)
                buto1.place(x=460, y=250)
                buto2.place(x=460, y=350)
            back_.configure(command=back_storing)
            buto3.configure(command=storing)
        def but_os():#viewing
            image_lab.configure(image=three)
            buto3.place_forget()
            back_.place_forget()
            ens.place_forget()
            ens2.place_forget()
            seg.place_forget()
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
            back_.place(x=460,y=550)
            f.place(relx=0.5, rely=0.5, anchor="center")
            sql = sqlite3.connect("usertest13.db")
            c = sql.cursor()
            a = []
            c.execute(f"SELECT * FROM nisham")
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
                g = tk.CTkEntry(f, placeholder_text="", width=400, height=40)
                g.pack()
                g.insert(0, t)
                fc += 2
                sd += 2
            def back_storing():
                f.place_forget()
                buto3.place_forget()
                back_.place_forget()
                ens.place_forget()
                ens2.place_forget()
                seg.place_forget()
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
                image_lab.configure(image=password_store__)
                buto1.place(x=460, y=250)
                buto2.place(x=460, y=350)
            back_.configure(command=back_storing)
        buto1.configure(command=buto)
        buto2.configure(command=but_os)
    def hashing():
        s()
        hashb2.configure(state="disabled")
        seg.place_forget()
        f.place_forget()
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
        def open_():
            file=filedialog.askopenfilename()
            file_place = Path(file)
            if file_place.exists():
                read = file_place.read_bytes()
                jcu_ = hashlib.md5(read).hexdigest()
                a = file_place.name
                user = "nisham" + "file"
                sql = sqlite3.connect("usertest13.db")
                c = sql.cursor()
                c.execute(f"CREATE TABLE IF NOT EXISTS {user}(file_name TEXT,juc_value TEXT)")
                c.execute(f"INSERT INTO {user} VALUES(?,?)", (a, jcu_))
                sql.commit()
                sql.close()
        #
        def checking_hash():
            pass
        store.place(x=500,y=400)
        hashb1.place(x=324,y=157)
        hashb2.place(x=603, y=157)
        openb_.place(x=550, y=250)
        openb_.configure(command=open_)
        image_lab.configure(image=hash_)
    def pdf ():
        s()
        seg.place_forget()
        f.place_forget()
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
            password=pdllb.get()
            reader = PdfReader(ppp[0])
            writer = PdfWriter(clone_from=reader)
            writer.encrypt(password)
            with open(save, "wb") as fggg:
                writer.write(fggg)
            print("protected file")
        pdsb.configure(command=lpdf)
        pb.configure(command=select)

    image_lab=tk.CTkLabel(root,image=creat,text="")#
    image_lab.pack()
    button = tk.CTkButton(root, text="w", width=40, height=40, command=s)
    button.place(relx=0.022, rely=0.042, anchor="nw")
    homebutton = tk.CTkButton(root, text="HOME", width=180, height=43, command=home,border_color="#0148C4",bg_color="#0148C4",fg_color="#38CFFF",)
    passwordtool=tk.CTkButton(root, text="Password tools", width=180, height=43, command=passwordtool__,border_color="#0148C4",bg_color="#0148C4",fg_color="#38CFFF",)
    passwordstore=tk.CTkButton(root, text="Password storing", width=180, height=43, command=_password_store,border_color="#0148C4",bg_color="#0148C4",fg_color="#38CFFF",)
    file_hash=tk.CTkButton(root, text="file hashing", width=180, height=43, command=hashing,border_color="#0148C4",bg_color="#0148C4",fg_color="#38CFFF",)
    pdf=tk.CTkButton(root, text="Pdf protection", width=180, height=43, command=pdf,border_color="#0148C4",bg_color="#0148C4",fg_color="#38CFFF",)
    txt=tk.CTkButton(root, text="text protection", width=180, height=43, command=home,border_color="#0148C4",bg_color="#0148C4",fg_color="#38CFFF",)
    zipp=tk.CTkButton(root, text="zip protection", width=180, height=43, command=home,border_color="#0148C4",bg_color="#0148C4",fg_color="#38CFFF",)
    seg=tk.CTkSegmentedButton(root,values=["english","malayalam"],command=homeseg)
    seg.place(x=600, y=40)
    seg.set("english")
    framed = tk.CTkFrame(root, width=400, height=5, bg_color="white", fg_color="white", corner_radius=10)#
    framed2 = tk.CTkFrame(root, width=400, height=5, bg_color="black", fg_color="black", corner_radius=10)#
    bd = tk.CTkButton(root, text="GENERATE", text_color="black",width=412, height=41, border_color="#0148C4", bg_color="#0148C4",#
                      fg_color="#38CFFF")#
    e = tk.CTkEntry(root, width=85, height=35, border_color="#0148C4", bg_color="#0148C4", fg_color="#0148C4", )#
    ent=tk.CTkEntry(root,width=470,height=42)
    entt=tk.CTkEntry(root,width=507,height=42,placeholder_text="    ENTER PASSWORD   ",placeholder_text_color="white")
    b2=tk.CTkButton(root, text="CHECK", text_color="black",width=212, height=42, border_color="#0148C4", bg_color="#0148C4",#
                      fg_color="#38CFFF",)
    sog=tk.CTkLabel(root, border_color="#0148C4", bg_color="#0148C4", fg_color="#0148C4",text="SUGGESTION")
    sgg=tk.CTkLabel(root, border_color="#0148C4", bg_color="#0148C4", fg_color="#0148C4")
    level=tk.CTkLabel(root, border_color="#0148C4", bg_color="#0148C4", fg_color="#0148C4",text="LEVEL OF SECURITY")
    levels=tk.CTkLabel(root)
    #PASSWORD STORING ITEMS
    buto1=tk.CTkButton(root,text="+ CREATE NEW AC",width=280, height=43,border_color="#0148C4",bg_color="#0148C4",fg_color="#38CFFF",)
    buto2= tk.CTkButton(root,text="VIEW SAVED PASSWOEDS", width=280, height=43, border_color="#0148C4", bg_color="#0148C4", fg_color="#38CFFF")
    ens=tk.CTkEntry(root,placeholder_text="ACCOUNT NAME Eg(Gmail .)",width=280,height=40)
    ens2= tk.CTkEntry(root, placeholder_text="PASSWORD",width=280,height=40)
    buto3=tk.CTkButton(root,width=280, height=43,border_color="#0148C4",bg_color="#0148C4",fg_color="#38CFFF",)
    back_=tk.CTkButton(root,width=100,text="back", height=43,border_color="#0148C4",bg_color="#0148C4",fg_color="#38CFFF",)
    f = tk.CTkScrollableFrame(root, width=800, height=300,bg_color="#0148C4",fg_color="#0148C4")
    #hashing
    hashb1=tk.CTkButton(root,width=274,text="FILE STORE", height=47,border_color="#0148C4",bg_color="#0148C4",fg_color="#38CFFF",)
    hashb2= tk.CTkButton(root, width=274, text="CHECK HASH", height=47, border_color="#0148C4", bg_color="#0148C4",
                          fg_color="#38CFFF", )
    openb_=tk.CTkButton(root,width=60,height=50,text="SELECT FILE ")
    store=tk.CTkButton(root,width=200,height=50,text="  STORE  ")
    #pdf
    pbl=tk.CTkLabel(root,text="SELECT FILE LOCATION",border_color="#0148C4", bg_color="#0148C4")
    pb=tk.CTkButton(root,text="SELECT",border_color="#0148C4", bg_color="#0148C4")
    pdll=tk.CTkLabel(root,text="ENTER A PASSWORD",border_color="#0148C4", bg_color="#0148C4")
    pdllb=tk.CTkEntry(root,placeholder_text="PASSWORD" ,border_color="#0148C4", bg_color="#0148C4")
    pds=tk.CTkLabel(root,text="SAVE THE PROTECTED FILE")
    pdsb=tk.CTkButton(root,text="SELECT",border_color="#0148C4", bg_color="#0148C4")
    root.mainloop()#
homes()
#forget full in function