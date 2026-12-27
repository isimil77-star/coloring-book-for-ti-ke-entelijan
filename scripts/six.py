import numpy as np
from PIL import Image, ImageFilter
s=open('en.py').read()
s=s[:s.index('exec(s)\n# printable')]
exec(s)
KK=s
i=KK.index('subprocess.run(["node",str(D/"pdf.js"),u("ek.html")'); exec(KK[:i])
O=str(D.parent/"books/English/6x9")+"/";Path(O).mkdir(parents=True,exist_ok=True)
def run(h,o):subprocess.run(["node",str(D/"pdf.js"),u(h),O+o],check=True)
# interior: 34 pages, 6x9
css6=css.replace("8.5in 11in","6in 9in").replace(".p{width:8.5in;height:11in",".p{width:6in;height:9in")
css6=css6[:css6.index(".pg{")]+""".pg{padding:.55in .45in 0}.pg img{width:5.1in;height:6.8in;object-fit:cover;display:block;margin:0 auto;border:2.5px solid #000;border-radius:16px}.pg .o{font-size:46px;margin-top:10px;-webkit-text-stroke:4px #000}.k{font-size:27px;font-weight:800;line-height:1.2}.pg .k{font-size:18px}.e{font-size:19px;font-weight:500;line-height:1.3}.s{position:absolute}.in{position:absolute;left:.295in;top:1.318in;width:8.5in;height:11in;zoom:.66}"""
def wrap(h):
    m=re.match(r'<div class="p"(?: style="([^"]*)")?>(.*)</div>$',h,re.S)
    return f'<div class="p"><div class="in" style="{m[1] or ""}">{m[2]}</div></div>'
(D/"s6.html").write_text(f'<meta charset=utf-8>{T}<style>{css6}</style>'+wrap(title)+wrap(own)+pages.replace(blank,'')+wrap(words)+wrap(end))
run("s6.html","Little-Intelligent-Hearts-6x9-Interior.pdf")
# cover 12.327 x 9.25
W,H,sp=12.327,9.25,.077; fx=.125+6+sp; fw=W-fx
a=Image.open(D/"img/cover4k.jpg").convert("RGB"); w,h=a.size; hh=round(w*H/fw); ex=hh-h
A0=np.asarray(a).astype(float)
r0=A0[:40].mean(0); ks=401; pad=np.pad(r0,((ks//2,ks//2),(0,0)),'edge'); r0=np.stack([np.convolve(pad[:,j],np.ones(ks)/ks,'valid') for j in range(3)],1)
F=np.repeat(r0[None],hh,0)+np.random.default_rng(1).normal(0,1.2,(hh,w,1)); F[ex:]=np.where(np.arange(h)[:,None,None]<90,F[ex:]*(1-np.arange(h)[:,None,None]/90)+A0*(np.arange(h)[:,None,None]/90),A0)
Image.fromarray(F.clip(0,255).astype('uint8')).save(D/"img/cover6.jpg",quality=95)
c=KK[KK.index('th="".join'):KK.index('front=f')]
c=c.replace("{size:{W}in 11.25in","{size:{W}in 9.25in").replace('One picture per sheet</b><br>Every picture has a blank back','Easy words and sentences</b><br>for beginning readers')
W0,fx0=W,fx; fx=8.778; k=fx0/fx; hin=H/k
c=c.replace('height:11.25in;background:radial','height:20in;background:radial')
exec(c)
ccss=ccss.replace("height:11.25in","height:9.25in")+"html{overflow:hidden;height:9.25in}"
bg,rest=back.split('</div>',1)
backh=f'<div class="s" style="left:0;top:0;width:{fx0}in;height:9.25in;background:radial-gradient(ellipse at 50% 45%,#ffdc74,#fbbf3f 80%)"></div><div class="s" style="left:0;top:0;width:{fx}in;height:{hin}in;zoom:{k}"><div class="s" style="left:0;top:.95in;width:{fx}in;transform:scale(.93);transform-origin:50% 45%">{rest}</div></div>'
f=fw/8.625; hf=H/f
fr=f'<div class="s" style="left:{fx0}in;top:0;width:{fw}in;height:9.25in;overflow:hidden"><img src="{u("img/cover6.jpg")}" style="position:absolute;inset:0;width:100%;height:100%"><div class="s" style="left:0;top:0;width:8.5in;height:{hf}in;zoom:{f}">{ws(.75,.75,.6)}{ws(3.95,.55,.5)}{ws(7.1,.85,.55)}<div class="t" style="top:{1.05+hf-11.25}in;text-align:center">{T3}</div><div class="sub" style="bottom:1.05in;text-align:center"><span>Coloring Book</span></div></div></div>'
(D/"s6c.html").write_text(f'<meta charset=utf-8>{T}<style>{ccss}</style>{backh}{fr}')
run("s6c.html","Little-Intelligent-Hearts-6x9-Cover-12.327x9.250.pdf")
from pypdf import PdfReader, PdfWriter
from pypdf.generic import RectangleObject
def trimcover():
    p=O+"Little-Intelligent-Hearts-6x9-Cover-12.327x9.250.pdf"
    g=PdfReader(p).pages[0]; b=RectangleObject([0,0,12.327*72,9.25*72])
    g.mediabox=b; g.cropbox=b; g.trimbox=b; g.bleedbox=b; g.artbox=b
    w=PdfWriter(); w.add_page(g); w.add_metadata({"/Title":"Little Intelligent Hearts"}); w.write(p)
trimcover()
