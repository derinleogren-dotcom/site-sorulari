"""Kodla çizilen sahneler. Kullanım: python3 yap.py <SORU_KODU|modül|önek*> ... ; PNG'ler /tmp/cizim altına yazılır."""
import os,sys,subprocess,glob,importlib
K0=os.path.dirname(os.path.abspath(__file__)); os.makedirs('/tmp/cizim',exist_ok=True)
sys.path.insert(0,K0)
import lib
for m in sorted(glob.glob(K0+'/s?.py')): importlib.import_module(m[-5:-3])
K=[k for a in sys.argv[1:] for k in lib.S if k==a or (a.endswith('*') and k.startswith(a[:-1])) or lib.S[k].__module__==a]
for k in K: lib.yaz(k)
subprocess.run(['node',K0+'/bas.js',*K],check=True)
from PIL import Image,ImageDraw
W=820;H=461
for i in range(0,len(K),8):
    B=K[i:i+8]; g=Image.new('RGB',(W*2+8,(H+8)*((len(B)+1)//2)),'white')
    for j,k in enumerate(B):
        im=Image.open(f'/tmp/cizim/{k}.png').convert('RGB').resize((W,H)); ImageDraw.Draw(im).text((6,4),k,'red'); g.paste(im,(j%2*(W+8),j//2*(H+8)))
    g.save(f'/tmp/cizim/m{i//8+1}.jpg',quality=88)
print(len(K))
