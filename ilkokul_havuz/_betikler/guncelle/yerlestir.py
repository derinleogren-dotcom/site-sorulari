"""Gelen ya da çizilen görselleri sorulara bağlar: python3 yerlestir.py <klasör: <kod>_T05_y.png …>
Kendi çizdiklerimiz için --cizim ekle.
PNG'yi gorseller/<ders>/<sınıf>/<kazanım>/ altına kopyalar, soruda `gorsel` alanını yazar, bekleyen işaretini kaldırır."""
import glob,json,os,shutil,sys,collections
B=os.path.normpath(os.path.join(os.path.dirname(os.path.abspath(__file__)),'../..'));CIZIM='--cizim' in sys.argv;K=[a for a in sys.argv[1:] if a!='--cizim'][0];n=collections.Counter()
AD={'matematik':'matematik_ilk','fen_bilimleri':'fen','sosyal_bilgiler':'sosyal','din_kulturu':'din'}
V={os.path.splitext(x)[0]:os.path.join(K,x) for x in os.listdir(K) if x.lower().endswith('.png')};bulundu=set()
for f in glob.glob(B+'/*/*_sinif/*/*/sorular.json'):
    ders,s,kod,t=f.split('/')[-5:-1];o=json.load(open(f,encoding='utf-8'));d=0
    for q in o['sorular']:
        gk=q.get('gorsel_bekleyen') or (f"{kod}_{'T' if t=='test' else 'O'}{q['no']:02d}_y" if q.get('gorsel_cizilecek') else None)
        if gk not in V: continue
        h=f"{B}/../gorseller/{AD.get(ders,ders)}/{s[0]}/{kod}";os.makedirs(h,exist_ok=True);shutil.copyfile(V[gk],f'{h}/{gk}.png')
        q['gorsel']=os.path.relpath(f'{h}/{gk}.png',os.path.dirname(f))
        if q.pop('gorsel_cizilecek',None): q['gorsel_kaynak']='kodla çizildi'
        if q.pop('gorsel_bekleyen',None): q['gorsel_kaynak']='kodla çizildi' if CIZIM else 'Gemini/ChatGPT'
        bulundu.add(gk);d+=1;n[kod]+=1
    if d: open(f,'w',encoding='utf-8').write(json.dumps(o,ensure_ascii=False,indent=1))
print(sum(n.values()),dict(n));e=set(V)-bulundu
if e: print('SORUSU BULUNAMAYAN:',sorted(e))
