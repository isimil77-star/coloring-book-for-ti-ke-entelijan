import subprocess
from PIL import Image, ImageFilter
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path
s=open('build.py').read(); s=s[:s.index('for i in range(1,16):')]
exec(s.replace('__file__',repr(str(Path.cwd()/"kdp.py"))))
src=open('build.py').read(); exec(src[src.index('u=lambda'):src.index('cover=f')])
exec(next(l for l in src.splitlines() if l.startswith('stars=')))
N=[("Mache","Lovelie ak Jojo achte fwi nan mache a.","Lovelie and Jojo buy fruit at the market.","Market"),
("Lapli","Lapli ap tonbe! Lovelie ak Jojo sote nan dlo.","It is raining! Lovelie and Jojo jump in the water.","Rain"),
("Foutbòl","Jojo choute balon an. Lovelie bloke l.","Jojo kicks the ball. Lovelie blocks it.","Soccer"),
("Kòd","Lovelie sote kòd. Jojo bat men.","Lovelie jumps rope. Jojo claps.","Rope"),
("Kabrit","Lovelie ak Jojo bay kabrit la manje.","Lovelie and Jojo feed the goat.","Goat"),
("Poul","Jojo ranmase ze. Lovelie karese poul la.","Jojo gathers eggs. Lovelie pets the hen.","Hen"),
("Papiyon","Lovelie ak Jojo gade papiyon yo.","Lovelie and Jojo watch the butterflies.","Butterfly"),
("Savon","Lovelie ak Jojo lave men yo ak savon.","Lovelie and Jojo wash their hands with soap.","Soap"),
("Dan","Lovelie ak Jojo bwose dan yo.","Lovelie and Jojo brush their teeth.","Teeth"),
("Kanaval","Lovelie ak Jojo danse nan kanaval.","Lovelie and Jojo dance at carnival.","Carnival"),
("Drapo","Lovelie ak Jojo monte drapo a.","Lovelie and Jojo raise the flag.","Flag"),
("Blòk","Lovelie ak Jojo bati yon gwo tou.","Lovelie and Jojo build a big tower.","Blocks"),
("Zetwal","Lovelie ak Jojo gade zetwal yo.","Lovelie and Jojo look at the stars.","Star"),
("Fèt","Bòn fèt, Lovelie! Jojo kontan pou ou.","Happy birthday, Lovelie! Jojo is happy for you.","Birthday"),
("Ede","Jojo tonbe. Lovelie ede l leve.","Jojo falls. Lovelie helps him get up.","Help")]
A={i+1:(*p,e) for i,(p,e) in enumerate(zip(P,EN))}; A.update({i+17:n for i,n in enumerate(N)})
order=[1,8,2,3,4,28,17,5,6,7,31,24,9,10,21,22,23,11,19,20,18,12,27,26,14,30,13,29,25,15]
assert len(set(order))==30
CROP={8:.055}
def prep(i):
    im=Image.open(D/f"img/{i}.png").convert("L")
    if i in CROP:
        c=CROP[i];im=im.crop((int(im.width*c),0,int(im.width*(1-c)),im.height))
    im=im.resize((im.width*2,im.height*2),Image.LANCZOS).filter(ImageFilter.GaussianBlur(1.2))
    im.point(lambda v:0 if v<95 else 255 if v>165 else int((v-95)*255/70)).save(D/f"img/k{i}.png")
list(ThreadPoolExecutor(4).map(prep,order))
blank='<div class="p"></div>'
title=f'<div class="p">{stars}<div class="s" style="left:1in;top:1.9in;width:6.5in">{heart}</div><div class="s" style="left:0;right:0;top:3.35in"><div class="o" style="font-size:92px">Ti Kè</div><div class="o" style="font-size:70px">Entelijan</div><div class="k" style="font-size:27px;margin-top:.1in">Little Intelligent Hearts</div><div class="e">Liv koloryaj · Coloring Book</div></div><div class="s e" style="left:0;right:0;top:9.35in"><b class="k" style="font-size:22px">Otè · Author: Ti Kè Entelijan</b></div></div>'
own=f'<div class="p">{stars}<div class="s" style="left:1in;top:1.9in;width:6.5in">{heart}</div><div class="s" style="left:0;right:0;top:3.4in"><div class="o" style="font-size:54px">Liv sa a se pou</div><div class="e" style="font-size:20px">This book belongs to</div><div style="width:4.2in;border-bottom:3px solid #000;margin:.85in auto 0"></div><div class="e" style="margin-top:6px">Non mwen · My name</div></div></div>'
pages=blank.join(f'<div class="p pg"><img src="{u(f"img/k{i}.png")}"><div class="o">{A[i][0]}</div><div class="k">{A[i][1]}</div><div class="e">{A[i][2]}</div></div>' for i in order)
rows="".join(f'<div style="display:flex;align-items:center;gap:.15in;height:.53in;border-bottom:2px dotted #000"><div style="width:.32in;height:.32in">{star}</div><b style="font-size:21px;font-weight:800;flex:1;text-align:left">{A[i][0]}</b><span style="font-size:16px">{A[i][3]}</span></div>' for i in order)
words=f'<div class="p" style="padding:.7in .75in"><div class="o" style="font-size:56px">Mo mwen aprann</div><div class="e" style="font-size:19px;margin-bottom:.15in">Words I learned. Color a star for each word you can say!</div><div style="columns:2;column-gap:.45in">{rows}</div></div>'
end=f'<div class="p">{stars}<div class="s" style="left:1in;top:2.2in;width:6.5in">{heart}</div><div class="s" style="left:0;right:0;top:3.7in"><div class="o" style="font-size:100px">Bravo!</div><div class="k" style="font-size:29px;margin-top:.1in">Ou gen yon ti kè entelijan.</div><div class="e" style="font-size:20px">You have a little intelligent heart.</div></div></div>'
T="<title>Ti Kè Entelijan: Little Intelligent Hearts</title>"
(D/"k.html").write_text(f'<meta charset=utf-8>{T}<style>{css}</style>'+title+blank+own+blank+pages+blank+words+blank+end+blank)
O=str(D.parent/"books/KDP")+"/";Path(O).mkdir(parents=True,exist_ok=True)
subprocess.run(["node",str(D/"pdf.js"),u("k.html"),O+"Ti-Ke-Entelijan-KDP-Interior.pdf"],check=True)
# cover
from pypdf import PdfReader
n=len(PdfReader(O+"Ti-Ke-Entelijan-KDP-Interior.pdf").pages); sp=n*.002252; W=17.25+sp; print(n,"pages; spine",round(sp,4),"cover",round(W,4),"x 11.25")
Image.open(D/"img/cover4k.png").convert("RGB").save(D/"img/cover4k.jpg",quality=95)
fx=8.625+sp
th="".join(f'<div class="s" style="left:{x}in;top:{y}in;width:2.3in;height:3.07in;transform:rotate({r}deg);background:#fff url({u(f"img/{i}.png")}) center/cover;border:5px solid #b8360a;border-radius:16px"></div>' for i,x,y,r in[(9,.72,4.75,-4),(12,3.2,4.5,0),(30,5.68,4.75,4)])
ws=lambda x,y,w:f'<div class="s" style="left:{x}in;top:{y}in;width:{w}in">{star.replace("#000","none").replace("#fff","#fff0b0")}</div>'
ccss=ff+f"@page{{size:{W}in 11.25in;margin:0}}*{{box-sizing:border-box;margin:0}}body{{font-family:B;width:{W}in;height:11.25in;position:relative;overflow:hidden;background:#fbbf3f}}.s{{position:absolute}}"+css[css.index(".t{"):css.index(".s{")]
back=f'''<div class="s" style="left:0;top:0;width:{fx}in;height:11.25in;background:radial-gradient(ellipse at 50% 45%,#ffdc74,#fbbf3f 80%)"></div>
{ws(.6,.6,.6)}{ws(7.45,.55,.65)}{ws(.65,8.3,.55)}{ws(7.5,3.55,.5)}{ws(.65,3.6,.45)}
<div class="s" style="left:.9in;width:7in;top:1.2in;text-align:center;color:#7a2205"><div style="font-weight:800;font-size:49px;line-height:1.1;color:#b8360a">Koulore ak Lovelie ak Jojo!</div><div style="font-weight:500;font-size:29px;margin-bottom:.25in">Color with Lovelie and Jojo!</div>
<div style="font-weight:800;font-size:25px;line-height:1.35">30 desen pou koulore, 30 mo an kreyòl ak angle.</div><div style="font-weight:500;font-size:22px;line-height:1.4">30 pictures to color and 30 words in Haitian Creole and English:<br>school, family, soup joumou, kanaval, and calm, kind hearts.</div></div>{th}
<div class="s" style="left:.9in;top:9.2in;width:4in;color:#7a2205;font-size:18px;font-weight:500;line-height:1.35"><b style="font-weight:800;font-size:21px">Yon sèl desen sou chak fèy</b><br>One picture per sheet, with a blank back<br><b style="font-weight:800;display:block;margin-top:10px">Otè · Author: Ti Kè Entelijan</b></div>'''
front=f'''<div class="s" style="left:{fx}in;top:0;width:8.625in;height:11.25in;overflow:hidden"><img src="{u("img/cover4k.jpg")}" style="position:absolute;width:100%;height:100%;object-fit:cover;object-position:bottom"><div class="s" style="left:0;top:0;width:8.5in;height:11.25in"><div class="t" style="top:1.05in;text-align:center"><div style="font-size:150px">Ti Kè</div><div style="font-size:112px">Entelijan</div><div style="font-size:37px;line-height:1.05;margin-top:16px;color:#b8360a;-webkit-text-stroke:0">Little Intelligent<br>Hearts</div></div><div class="sub" style="bottom:.6in;text-align:center"><span>Liv koloryaj · Coloring Book</span></div></div></div>'''
(D/"kc.html").write_text(f'<meta charset=utf-8>{T}<style>{ccss}</style>{back}{front}')
subprocess.run(["node",str(D/"pdf.js"),u("kc.html"),O+"Ti-Ke-Entelijan-KDP-Cover.pdf"],check=True)
