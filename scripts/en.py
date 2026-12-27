import re
s=open('kdp.py').read()
def r(a,b,n=1):
    global s
    assert s.count(a)==n,(s.count(a),a); s=s.replace(a,b)
r("list(ThreadPoolExecutor(4).map(prep,order))","""
FIX={18:"It is raining! Lovelie and Jojo splash in the puddles.",31:"Jojo falls. Lovelie helps him up."}
W={5:"Draw",12:"Tap-tap",26:"Carnival",27:"Flag",29:"Stars",23:"Butterflies"}
A={i:(W.get(i,a[3]),FIX.get(i,a[2])) for i,a in A.items()}""")
big='<div class="o" style="font-size:{}px">Little</div><div class="o" style="font-size:{}px">Intelligent</div><div class="o" style="font-size:{}px">Hearts</div>'
r('<div class="o" style="font-size:92px">Ti Kè</div><div class="o" style="font-size:70px">Entelijan</div><div class="k" style="font-size:27px;margin-top:.1in">Little Intelligent Hearts</div><div class="e">Liv koloryaj · Coloring Book</div>',big.format(72,72,72)+'<div class="k" style="font-size:27px;margin-top:.1in">Coloring Book</div>')
r('Otè · Author: Ti Kè Entelijan</b></div></div>\'','By Ti Kè Entelijan</b></div></div>\'')
r('font-size:54px">Liv sa a se pou</div><div class="e" style="font-size:20px">This book belongs to</div>','font-size:54px">This book<br>belongs to</div>')
r('Non mwen · My name','My name')
r('<div class="k">{A[i][1]}</div><div class="e">{A[i][2]}</div>','<div class="k" style="margin-top:6px">{A[i][1]}</div>')
r('<span style="font-size:16px">{A[i][3]}</span>','')
r('Mo mwen aprann','Words I can read'); r('Words I learned. Color a star for each word you can say!','Color a star for each word you can read!')
r('Ou gen yon ti kè entelijan.</div><div class="e" style="font-size:20px">You have a little intelligent heart.','You have a little intelligent heart.')
r('<title>Ti Kè Entelijan: Little Intelligent Hearts</title>','<title>Little Intelligent Hearts: A Coloring Book with Lovelie and Jojo</title>')
r('"k.html"','"ek.html"',2); r('"kc.html"','"ekc.html"',2)
r('books/KDP','books/English'); r('Ti-Ke-Entelijan-KDP','Little-Intelligent-Hearts-KDP',3)
r('Koulore ak Lovelie ak Jojo!</div><div style="font-weight:500;font-size:29px;margin-bottom:.25in">Color with Lovelie and Jojo!</div>','Color with Lovelie and Jojo!</div><div style="font-weight:500;font-size:29px;margin-bottom:.25in">Two friends. Thirty happy moments.</div>')
r('30 desen pou koulore, 30 mo an kreyòl ak angle.','30 pictures to color, 30 words to read')
r('30 pictures to color and 30 words in Haitian Creole and English:<br>school, family, soup joumou, kanaval, and calm, kind hearts.','A joyful coloring book full of Haitian life:<br>school, family, pumpkin soup, carnival, and calm, kind hearts.')
r('Yon sèl desen sou chak fèy</b><br>One picture per sheet, with a blank back','One picture per sheet</b><br>Every picture has a blank back')
r('margin-top:10px">Otè · Author: Ti Kè Entelijan','margin-top:10px">By Ti Kè Entelijan')
T3='<div style="font-size:104px">Little</div><div style="font-size:104px">Intelligent</div><div style="font-size:104px">Hearts</div>'
r('<div style="font-size:150px">Ti Kè</div><div style="font-size:112px">Entelijan</div><div style="font-size:37px;line-height:1.05;margin-top:16px;color:#b8360a;-webkit-text-stroke:0">Little Intelligent<br>Hearts</div>',T3)
r('Liv koloryaj · Coloring Book','Coloring Book')
exec(s)
# printable edition: colour cover, no blank pages
cover=f'<div class="p cover"><img src="{u("img/cover4k.jpg")}"><div class="t">{T3}</div><div class="sub"><span>Coloring Book</span></div></div>'
(D/"ed.html").write_text(f'<meta charset=utf-8>{T}<style>{css}</style>'+cover+own+pages.replace(blank,'')+words+end)
subprocess.run(["node",str(D/"pdf.js"),u("ed.html"),O+"Little-Intelligent-Hearts-Printable.pdf"],check=True)
