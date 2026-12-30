# FOR PDF
def pdf():
    from pypdf import PdfReader, PdfWriter
    from pathlib import Path
    file = input(r"ENTER THE FILE PATH (PDF)")
    password = input("ENTER THE PASSWORD ")
    save = input(r"ENTER  PATH TO SAVE THR PORTRCTED PDF ")
    reader = PdfReader(file)
    writer = PdfWriter(clone_from=reader)
    writer.encrypt(password)
    with open(save, "wb") as f:
        writer.write(f)
    print("protected file")

pdf()