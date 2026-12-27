import sys
from PIL import Image
from pathlib import Path
import subprocess
D=Path(__file__).parent
P=[("Bonjou","Bonjou! Nou se Lovelie ak Jojo.","Hello! We are Lovelie and Jojo."),
("Lekòl","Lovelie ak Jojo renmen ale lekòl.","Lovelie and Jojo love going to school."),
("Liv","Lovelie ak Jojo li yon liv anba pye mango a.","Lovelie and Jojo read a book under the mango tree."),
("Konte","Lovelie konte mango yo: en, de, twa, kat, senk!","Lovelie counts the mangoes: one, two, three, four, five!"),
("Desen","Jojo pentire yon flè. Lovelie desine yon kè.","Jojo paints a flower. Lovelie draws a heart."),
("Tanbou","Jojo bat tanbou. Lovelie danse.","Jojo plays the drum. Lovelie dances."),
("Pataje","Lovelie pataje melon dlo ak Jojo.","Lovelie shares watermelon with Jojo."),
("Fanmi","Lovelie ak Jojo renmen fanmi yo.","Lovelie and Jojo love their family."),
("Soup joumou","Lovelie ak Jojo fè soup joumou ak Grann.","Lovelie and Jojo make pumpkin soup with Grandma."),
("Jaden","Jojo plante. Lovelie wouze plant lan.","Jojo plants. Lovelie waters the plant."),
("Lanmè","Lovelie ak Jojo jwe bò lanmè a.","Lovelie and Jojo play by the sea."),
("Taptap","Lovelie ak Jojo monte yon bèl taptap.","Lovelie and Jojo ride a beautiful tap-tap."),
("Kè kalm","Lovelie ak Jojo respire dousman.","Lovelie and Jojo breathe slowly."),
("Kap","Kap Lovelie ak Jojo a vole wo nan syèl la.","Lovelie and Jojo's kite flies high in the sky."),
("Bòn nwit","Bòn nwit, Lovelie! Bòn nwit, Jojo!","Good night, Lovelie! Good night, Jojo!")]
EN=["Hello","School","Book","Count","Drawing","Drum","Share","Family","Pumpkin soup","Garden","Sea","Tap-tap bus","Calm heart","Kite","Good night"]
for i in range(1,16):
    im=Image.open(D/f"img/{i}.png").convert("L")
    im=im.point(lambda v:0 if v<70 else 255 if v>190 else int((v-70)*255/120))
    if i==8: im=im.crop((int(im.width*.055),0,int(im.width*.945),im.height))
    im.save(D/f"img/c{i}.png",optimize=True)
Image.open(D/"img/16.png").convert("RGB").save(D/"img/cover.jpg",quality=92)
u=lambda p:(D/p).as_uri()
ff="".join(f"@font-face{{font-family:B;font-weight:{w};src:url({u(f'fonts/baloo-2-latin-{w}-normal.woff2')})}}" for w in(500,800))
star='<svg viewBox="0 0 100 100"><path d="M50 6 62 37 96 39 70 60 79 93 50 75 21 93 30 60 4 39 38 37Z" fill="#fff" stroke="#000" stroke-width="3.5" stroke-linejoin="round"/></svg>'
heart='<svg viewBox="0 0 100 92"><path d="M50 88C18 62 4 46 4 27 4 12 15 4 27 4c10 0 18 6 23 15C55 10 63 4 73 4c12 0 23 8 23 23 0 19-14 35-46 61Z" fill="#fff" stroke="#000" stroke-width="1"/></svg>'
css=ff+"""@page{size:8.5in 11in;margin:0}*{box-sizing:border-box;margin:0}body{font-family:B;color:#000}
.p{width:8.5in;height:11in;position:relative;overflow:hidden;break-after:page;text-align:center}.p:last-child{break-after:auto}
.o{font-weight:800;color:#fff;-webkit-text-stroke:5px #000;paint-order:stroke fill;line-height:1}
.pg{padding-top:.4in}.pg img{height:8.5in;display:block;margin:0 auto;border:3px solid #000;border-radius:22px}.pg .o{font-size:62px;margin-top:14px}
.k{font-size:27px;font-weight:800;line-height:1.2}.e{font-size:19px;font-weight:500;line-height:1.3}
.cover img{position:absolute;inset:0;width:100%;height:100%;object-fit:cover;object-position:bottom}
.t{position:absolute;left:0;right:0;top:.95in;font-weight:800;color:#ffe01f;-webkit-text-stroke:14px #b8360a;paint-order:stroke fill;line-height:.92}
.sub{position:absolute;left:0;right:0;bottom:.4in}.sub span{background:#b8360a;color:#fff;font-weight:800;font-size:27px;padding:8px 28px 6px;border-radius:40px;display:inline-block}
.s{position:absolute}"""
cover=f'<div class="p cover"><img src="{u("img/cover.jpg")}"><div class="t"><div style="font-size:150px">Ti Kè</div><div style="font-size:112px">Entelijan</div><div style="font-size:37px;line-height:1.05;margin-top:16px;color:#b8360a;-webkit-text-stroke:0">Little Intelligent<br>Hearts</div></div><div class="sub"><span>Liv koloryaj · Coloring Book</span></div></div>'
stars="".join(f'<div class="s" style="left:{x}in;top:{y}in;width:{w}in">{star}</div>' for x,y,w in[(.6,.6,1.1),(6.8,.7,1.1),(.7,9.1,1.2),(6.6,9.1,1.2)])
own=f'<div class="p">{stars}<div class="s" style="left:1in;top:1.9in;width:6.5in">{heart}</div><div class="s" style="left:0;right:0;top:3.4in"><div class="o" style="font-size:54px">Liv sa a se pou</div><div class="e" style="font-size:20px">This book belongs to</div><div style="width:4.2in;border-bottom:3px solid #000;margin:.85in auto 0"></div><div class="e" style="margin-top:6px">Non mwen · My name</div></div></div>'
pages="".join(f'<div class="p pg"><img src="{u(f"img/c{i}.png")}"><div class="o">{w}</div><div class="k">{k}</div><div class="e">{e}</div></div>' for i,(w,k,e) in enumerate(P,1))
rows="".join(f'<div style="display:flex;align-items:center;gap:.25in;height:.535in;border-bottom:2px dotted #000"><div style="width:.36in;height:.36in">{star}</div><b style="font-size:27px;font-weight:800;flex:1;text-align:left">{w[0]}</b><span style="font-size:22px">{e}</span></div>' for w,e in zip(P,EN))
words=f'<div class="p" style="padding:.7in 1in"><div class="o" style="font-size:56px">Mo mwen aprann</div><div class="e" style="font-size:19px;margin-bottom:.15in">Words I learned. Color a star for each word you can say!</div>{rows}</div>'
end=f'<div class="p">{stars}<div class="s" style="left:1in;top:2.2in;width:6.5in">{heart}</div><div class="s" style="left:0;right:0;top:3.7in"><div class="o" style="font-size:100px">Bravo!</div><div class="k" style="font-size:29px;margin-top:.1in">Ou gen yon ti kè entelijan.</div><div class="e" style="font-size:20px">You have a little intelligent heart.</div></div></div>'
(D/"b.html").write_text(f'<meta charset=utf-8><title>Ti Kè Entelijan: Little Intelligent Hearts Coloring Book</title><style>{css}</style>{cover}{own}{pages}{words}{end}')
out=str(D.resolve().parent/"books/Ti-Ke-Entelijan-Coloring-Book.pdf")
subprocess.run(["node",str(D/"pdf.js"),u("b.html"),out],check=True)
