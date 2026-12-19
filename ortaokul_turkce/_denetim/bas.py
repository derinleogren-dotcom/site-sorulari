"""Kullanım: python3 bas.py <set_klasoru> ...  (sorular.json'dan öğrenci ve çözümlü PDF'i mevcut adlarıyla yeniden basar)"""
import sys,glob,os,subprocess
AD='/mnt/project-files/sayfa_duzeni/kod/a_duzeni.py'
for k in sys.argv[1:]:
    k=os.path.abspath(k)
    for tur,z in (('ogrenci',[]),('cozumlu',['--cozumlu'])):
        ad=glob.glob(f'{k}/*_A-{tur}.pdf')
        out=ad[0] if ad else f'{k}/{os.path.basename(k)}_A-{tur}.pdf'
        r=subprocess.run([sys.executable,AD,k,'-o',out]+z,capture_output=True,text=True)
        print(out if r.returncode==0 else 'HATA '+k+' '+r.stderr[-400:], r.stderr.strip()[:300] if 'UYARI' in r.stderr else '')
