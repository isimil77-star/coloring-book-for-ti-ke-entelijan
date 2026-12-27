import subprocess
s=open('kdp.py').read(); b=open('build.py').read()
s=s.replace("list(ThreadPoolExecutor(4).map(prep,order))","")
exec(s[:s.index('T="<title>')])
exec(next(l for l in b.splitlines() if l.startswith('cover=')).replace('img/cover.jpg','img/cover4k.jpg'))
pages="".join(f'<div class="p pg"><img src="{u(f"img/k{i}.png")}"><div class="o">{A[i][0]}</div><div class="k">{A[i][1]}</div><div class="e">{A[i][2]}</div></div>' for i in order)
T="<title>Ti Kè Entelijan: Little Intelligent Hearts Coloring Book</title>"
(D/"d.html").write_text(f'<meta charset=utf-8>{T}<style>{css}</style>'+cover+own+pages+words+end)
O=str(D.parent/"books/Shopify")+"/";Path(O).mkdir(parents=True,exist_ok=True)
pdf=O+"Ti-Ke-Entelijan-Printable-Coloring-Book.pdf"
subprocess.run(["node",str(D/"pdf.js"),u("d.html"),pdf],check=True)
for f in D.glob("w-*"):f.unlink()
subprocess.run(["pdftoppm","-r","70","-png",pdf,str(D/"w")],check=True)
subprocess.run(["pdftoppm","-r","170","-f","1","-l","1","-png",pdf,str(D/"wc")],check=True)
subprocess.run(["pdftoppm","-r","150","-f","13","-l","13","-png",pdf,str(D/"wf")],check=True)
g=lambda pat:u(sorted(D.glob(pat))[0].name)
pn=lambda n:u(f"w-{n:02d}.png")
base=ff+"*{box-sizing:border-box;margin:0}body{width:2000px;height:2000px;font-family:B;background:radial-gradient(circle at 50% 45%,#ffe48c,#fbb62f 85%);position:relative;overflow:hidden;color:#b8360a;text-align:center}img{position:absolute;box-shadow:0 18px 50px #7a220555;border-radius:14px}h1{font-size:104px;font-weight:800;line-height:1.05}p{font-size:54px;font-weight:500;color:#7a2205}.b{position:absolute;left:0;right:0}.r{background:#b8360a;color:#fff;font-weight:800;font-size:56px;padding:22px 60px 16px;border-radius:80px;display:inline-block}"
fidx=lambda i:pn(order.index(i)+3)
L={"1-cover":f'<img src="{fidx(12)}" style="width:800px;left:110px;top:330px;transform:rotate(-9deg)"><img src="{fidx(9)}" style="width:800px;right:110px;top:330px;transform:rotate(9deg)"><img src="{g("wc-*")}" style="width:1180px;left:410px;top:120px"><div class="b" style="bottom:95px"><span class="r">Printable PDF · 30 coloring pages</span></div>',
"2-pages":'<div class="b" style="top:80px"><h1>30 desen pou koulore</h1><p>30 pictures to color, in Kreyòl and English</p></div>'+"".join(f'<img src="{fidx(i)}" style="width:430px;left:{100+(k%4)*457}px;top:{350+(k//4)*535}px;height:510px;object-fit:cover;object-position:top">' for k,i in enumerate([1,2,3,6,8,17,18,19,21,26,30,31])),
"3-inside":f'<img src="{g("wf-*")}" style="width:1230px;left:385px;top:80px"><div class="b" style="bottom:90px"><p style="font-weight:800;font-size:66px;color:#b8360a">A Kreyòl word on every page</p><p>with a short sentence and the English below</p></div>'}
for k,h in L.items():
    (D/f"l{k}.html").write_text(f"<meta charset=utf-8><style>{base}</style>{h}")
    subprocess.run(["node",str(D/"shot.js"),u(f"l{k}.html"),O+f"listing-{k}.jpg"],check=True)
