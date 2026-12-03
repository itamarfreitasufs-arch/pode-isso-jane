import sys
from PIL import Image, ImageDraw
def icone(S, escala, saida):
    SS=4; W=S*SS
    img=Image.new('RGBA',(W,W),(19,59,50,255))
    cores=[(63,174,111),(227,164,0),(214,69,58)]
    cw,ch=int(W*0.17*escala),int(W*0.27*escala); gap=int(W*0.055*escala)
    total=3*cw+2*gap; x0=(W-total)//2; y0=(W-ch)//2
    for i,c in enumerate(cores):
        card=Image.new('RGBA',(cw*2,ch*2),(0,0,0,0)); d=ImageDraw.Draw(card)
        d.rounded_rectangle([cw//2,ch//2,cw//2+cw,ch//2+ch],radius=int(cw*0.16),fill=c+(255,))
        card=card.rotate(-8,resample=Image.BICUBIC)
        cx=x0+i*(cw+gap)+cw//2; cy=y0+ch//2
        img.alpha_composite(card,(cx-cw,cy-ch))
    img=img.resize((S,S),Image.LANCZOS).convert('RGB').quantize(32,method=Image.Quantize.MEDIANCUT); img.save(saida,optimize=True)
d=sys.argv[1]
icone(192,1.15,d+'/icone-192.png'); icone(512,1.15,d+'/icone-512.png')
icone(512,1.0,d+'/icone-512-maskable.png'); icone(180,1.15,d+'/icone-180.png')
