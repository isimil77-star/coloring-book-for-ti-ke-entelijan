"""Turn the 6x9 PDFs into picture-only PDFs, so KDP cannot change the lettering. Run six.py first."""
import subprocess, tempfile, img2pdf
from pathlib import Path
from PIL import Image
O=Path.cwd().parent/"books/English/6x9"; F=O/"FINAL"; F.mkdir(exist_ok=True)
T="Little Intelligent Hearts"
def save(files,size,out):
    out.write_bytes(img2pdf.convert([str(f) for f in files],layout_fun=img2pdf.get_layout_fun(size),title=T))
with tempfile.TemporaryDirectory() as t:
    t=Path(t)
    subprocess.run(["pdftoppm","-r","600","-gray","-png",str(O/"Little-Intelligent-Hearts-6x9-Interior.pdf"),str(t/"p")],check=True)
    pages=sorted(t.glob("p-*.png"))
    for p in pages: Image.open(p).convert("L").save(p)
    save(pages,(432,648),F/"FINAL-6x9-Interior.pdf")
    subprocess.run(["pdftoppm","-r","400","-png","-singlefile",str(O/"Little-Intelligent-Hearts-6x9-Cover-12.327x9.250.pdf"),str(t/"cov")],check=True)
    Image.open(t/"cov.png").convert("RGB").save(t/"cov.jpg",quality=95,subsampling=0)
    save([t/"cov.jpg"],(887.544,666),F/"FINAL-6x9-Cover-v2.pdf")
