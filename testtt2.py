
from pathlib import Path
a=[r"C:\Users\r3224\Desktop\2.pdf"]
p=Path(a[0])
a.reverse()
g=str(a[0])
g1=g.replace(".pdf","",)
print(g1)