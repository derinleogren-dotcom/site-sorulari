"""python3 bas.py <set_klasoru> ...  Öğrenci ve çözümlü PDF'i basar (A düzeni; uzun belge görselleri ve çeldirici açıklamaları için küçük eklerle)."""
import sys,glob,os,subprocess,tempfile
from concurrent.futures import ThreadPoolExecutor
AD='/mnt/project-files/sayfa_duzeni/kod'
s=open(f'{AD}/a_duzeni.py',encoding='utf-8').read()
def deg(a,b):
    global s; assert a in s,a; s=s.replace(a,b)
deg('max-height:62mm','max-height:125mm')
deg('''{md(q.get("sonuc",""))}</div>' if t and''','''{md(q.get("sonuc",""))}'+(('<br><b>Çeldiriciler.</b> '+' '.join(f'<b>{h}:</b> {md(str(g))}' for h,g in sorted(q["celdiriciler"].items()))) if isinstance(q.get("celdiriciler"),dict) and q["celdiriciler"] and all(len(str(g).split())>2 for g in q["celdiriciler"].values()) else "")+'</div>' if t and''')
s=s.replace('__file__',repr(f'{AD}/a_duzeni.py'))
T=tempfile.mkdtemp(); open(f'{T}/a.py','w',encoding='utf-8').write(s)
def bas(k):
    k=os.path.abspath(k); o=''
    for tur,z in (('ogrenci',[]),('cozumlu',['--cozumlu'])):
        ad=glob.glob(f'{k}/*_A-{tur}.pdf'); out=ad[0] if ad else f'{k}/{os.path.basename(k)}_A-{tur}.pdf'
        r=subprocess.run([sys.executable,f'{T}/a.py',k,'-o',out]+z,capture_output=True,text=True,env={**os.environ,'PYTHONPATH':AD})
        o+=(out if r.returncode==0 else 'HATA '+k+' '+r.stderr[-600:])+(' '+r.stderr.strip()[:300] if 'UYARI' in r.stderr else '')+'\n'
    return o
if __name__=='__main__':
    with ThreadPoolExecutor(3) as ex:
        for o in ex.map(bas,sys.argv[1:]): print(o,end='')
