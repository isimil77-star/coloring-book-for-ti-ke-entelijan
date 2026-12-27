import subprocess
from pathlib import Path
D=Path.cwd();O=str(D.parent/"books/English")+"/";pdf=O+"Little-Intelligent-Hearts-Printable.pdf"
order=[1,8,2,3,4,28,17,5,6,7,31,24,9,10,21,22,23,11,19,20,18,12,27,26,14,30,13,29,25,15]
for a in(["-r","70",pdf,"ew"],["-r","170","-f","1","-l","1",pdf,"ewc"],["-r","150","-f","13","-l","13",pdf,"ewf"]):subprocess.run(["pdftoppm","-png",*a],check=True)
s=open('dl.py').read();u=lambda p:(D/p).as_uri()
b=open('build.py').read();exec(next(l for l in b.splitlines() if l.startswith('ff=')))
t=s[s.index('g=lambda'):]
for a,c in[('"w-{n:02d}','"ew-{n:02d}'),('wc-*','ewc-*'),('wf-*','ewf-*'),('30 desen pou koulore','30 pictures to color'),('30 pictures to color, in Kreyòl and English','Join Lovelie and Jojo for everyday Haitian fun'),('A Kreyòl word on every page','A word to color on every page'),('with a short sentence and the English below','with a short, easy sentence to read'),('f"l{k}.html"','f"el{k}.html"')]:
    assert a in t,a; t=t.replace(a,c)
exec(t)
