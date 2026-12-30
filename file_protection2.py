from file_txt import *
from file_zip import *
from file_pdf import *
wf=input("WHICH TYPE OF FILE YOU WANT TO PROTECT OR DECRYPT").lower()
if wf=="PROTECT":
        which=input("WHICH TYPE FILE TO PROTECT").lower()
        match which:
                case "zip":
                        zip_en()
                case "txt":
                        enc()
                case "pdf":
                        pdf()
elif wf=="DECRYPT":
        which = input("WHICH TYPE FILE TO DECRYPT").lower()
        match which:
                case "zip":
                        zip_en2()
                case "txt":
                        decrypt()
                case "pdf":
                        print("PDF HAS NO DECRYPTION (OPEN THE PDF AND ENTER PASSWORD YOU CAN DECRYPT THE PDF)")



