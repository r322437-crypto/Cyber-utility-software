#THIS WORK FOR TXT
from pathlib import Path
import pyzipper
def enc():
    w=True
    h=True
    while w:
        while h:
            file_path = input(r"ENTER YOUR PATH TO THE FILE:")
            s=Path(file_path)
            if s.exists():
                h = False
            else:
                print("file not exist")
        password = input("ENTER YOUR PASSWORD:")
        password = bytes(password, "utf-8")
        e=True
        while e:
            save = input(r"ENTER YOUR PATH TO THE SAVE:")
            file = Path(save)
            if file.exists():
                print("CHANGE LOCATION")
                w=False
            if file.suffix == ".zip":
                e=False
            else:
                print("ONLY ZIP")
        with pyzipper.AESZipFile(
        f"{save}",
        "w",
        compression=pyzipper.ZIP_LZMA,
        encryption=pyzipper.WZ_AES
        ) as zf:
         zf.setpassword(password)
         zf.write(file_path)
         print("file protected")
         w=False
def decrypt():
    file_path = input(r"ENTER YOUR PATH TO THE FILE:")
    p=Path(file_path)
    if p.exists():
        filename = Path(file_path)
        filenames = filename.stem + ".zip"
        if filename.exists():
            save = input(r"ENTER YOUR PATH TO THE SAVE:")
            a = len(save)
            ag = a - 4
            file = save[0:ag] + ".zip"
            n = input(f"ENTER {filenames} PASSWORD")
            password = bytes(n, "utf-8")
            with pyzipper.AESZipFile(file, "r") as zf:
                zf.setpassword(password)
                filename = zf.namelist()[0]
                data = zf.read(filename)
                p = data.decode()
                with open(file_path, "w") as f:
                    f.write(p)
    else:
        print("file not exist")



# IN THE CASE "ZIP"  AND CONTINUE
# TEST COMPLETE IN THE CASE OF PDF NEXT WRITE THE CODE MAIN WINDOW