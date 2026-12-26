import sys,subprocess,glob,importlib
sys.path.insert(0,'/tmp/w/svg')
import lib
for m in sorted(glob.glob('/tmp/w/svg/s?.py')): importlib.import_module(m[-5:-3])
K=[k for a in sys.argv[1:] for k in lib.S if k==a or (a.endswith('*') and k.startswith(a[:-1])) or lib.S[k].__module__==a]
for k in K: lib.yaz(k)
subprocess.run(['node','/tmp/w/svg/bas.js',*K],check=True)
from PIL import Image,ImageDraw
W=820;H=461
for i in range(0,len(K),8):
    B=K[i:i+8]; g=Image.new('RGB',(W*2+8,(H+8)*((len(B)+1)//2)),'white')
    for j,k in enumerate(B):
        im=Image.open(f'/tmp/w/cik/{k}.png').convert('RGB').resize((W,H)); ImageDraw.Draw(im).text((6,4),k,'red'); g.paste(im,(j%2*(W+8),j//2*(H+8)))
    g.save(f'/tmp/w/m{i//8+1}.jpg',quality=88)
print(len(K))
