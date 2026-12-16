import sys
from PIL import Image, ImageDraw
K=sys.argv[1].split(','); W=Image.new('RGB',(5*220,len(K)*220),'white'); d=ImageDraw.Draw(W)
for r,k in enumerate(K):
    for j in range(5):
        try: W.paste(Image.open(f'c_{k}_{j}.png'),(j*220,r*220))
        except: pass
    d.text((4,r*220+4),k,fill='red')
W.save(sys.argv[2],quality=80)
