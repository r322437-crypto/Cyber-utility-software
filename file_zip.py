# FOR ZIP
from pathlib import Path
def zip_en():
    import pyzipper
    a=True
    while a:
        file = input(r"ENTER FILE PATH (ZIP)")
        d = Path(file)
        k=d.name
        if d.exists():
            a=False
        else:
            print("FILE NOT FOUND")
    g=True
    while g:
        save_file=input(r"ENTER FILE PATH TO SAVE A FOLDER ")
        d = Path(save_file)
        if d.exists():
            print("FILE IS ALREADY EXIST")
        else:
            g=True
    password=input("ENTER PASSWORD")
    password=bytes(password,"utf-8")
    input_=file
    output=save_file
    with pyzipper.AESZipFile(
            output,
            mode="w",
            compression=pyzipper.ZIP_DEFLATED,
            encryption=pyzipper.WZ_AES
    ) as zf:
        zf.setpassword(password)
        zf.write(input_, k)
def zip_en2():
    import pyzipper
    a=True
    while a:
        file = input(r"ENTER PATH OF THE FOLDER")
        d = Path(file)
        if d.exists():
            save_file = input(r"WHICH PATH TO EXTRACT FILE")
            password = input("ENTER PASSWORD")
            password = bytes(password, "utf-8")
            with pyzipper.AESZipFile(file, mode="r") as zf:
                zf.setpassword(password)
                filename = zf.namelist()[0]
                zf.extract(filename, save_file)
                a=False
        else:
            print("FILE NOT FOUND")
