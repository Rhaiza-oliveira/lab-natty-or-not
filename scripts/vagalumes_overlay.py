# Pos-edicao da pagina 8: adiciona centenas de vaga-lumes (pontos de luz com brilho) sobre a imagem gerada.
# Uso: vagalumes_overlay.py entrada.png saida.png [quantidade] [semente]
import sys,random
from PIL import Image,ImageFilter,ImageChops
ent,sai=sys.argv[1],sys.argv[2]; N=int(sys.argv[3]) if len(sys.argv)>3 else 260; random.seed(int(sys.argv[4]) if len(sys.argv)>4 else 7)
img=Image.open(ent).convert('RGB'); W,H=img.size
brilho=Image.new('RGB',(W,H),'black'); nucleo=Image.new('RGB',(W,H),'black')
from PIL import ImageDraw
db,dn=ImageDraw.Draw(brilho),ImageDraw.Draw(nucleo)
for _ in range(N):
    x,y=random.uniform(0,W),random.uniform(0,H*0.9)
    # menos vaga-lumes sobre o rosto/corpo da raposa, no centro da imagem
    if abs(x-W*0.5)<W*0.14 and abs(y-H*0.5)<H*0.3 and random.random()<0.97: continue
    perto=random.random()<0.05; r=random.uniform(5,9) if perto else random.uniform(1.5,4.5)
    cor=(255,random.randint(200,235),random.randint(90,140)); a=random.uniform(0.5,1)
    c=tuple(int(v*a) for v in cor)
    db.ellipse([x-r*3,y-r*3,x+r*3,y+r*3],fill=c); dn.ellipse([x-r*0.6,y-r*0.6,x+r*0.6,y+r*0.6],fill=(255,250,220))
brilho=brilho.filter(ImageFilter.GaussianBlur(9)); nucleo=nucleo.filter(ImageFilter.GaussianBlur(1.2))
out=ImageChops.screen(ImageChops.screen(img,brilho),nucleo)
out.save(sai)
