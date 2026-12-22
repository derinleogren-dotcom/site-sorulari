"""Zip'ten gelen ham görselleri baskıya hazırlar: python3 -I gorsel_isle.py <ham klasör> <çıktı klasörü>
Düz renkli kenar boşluğunu kırpar, uzun kenarı 1400 piksele indirir, paletli PNG kaydeder."""
import os,sys
from PIL import Image,ImageChops
H,C=sys.argv[1:3];os.makedirs(C,exist_ok=True)
for a in sorted(os.listdir(H)):
    if not a.lower().endswith('.png'): continue
    im=Image.open(os.path.join(H,a)).convert('RGB')
    fark=ImageChops.difference(im,Image.new('RGB',im.size,im.getpixel((2,2)))).convert('L').point(lambda v:255 if v>40 else 0)
    k=fark.getbbox()
    if k: im=im.crop((max(0,k[0]-12),max(0,k[1]-12),min(im.width,k[2]+12),min(im.height,k[3]+12)))
    im.thumbnail((1400,1400));im.quantize(200,dither=Image.Dither.NONE).save(os.path.join(C,a))
