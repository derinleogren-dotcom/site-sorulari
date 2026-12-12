# Kör çözüm için anahtarsız öğrenci PDF'i: python3 kor_pdf.py <set klasörü> <çıktı.pdf>
import sys,json,shutil,os,subprocess,tempfile
src,out=sys.argv[1],sys.argv[2]
t=tempfile.mkdtemp(); d=os.path.join(t,os.path.basename(src.rstrip('/')))
shutil.copytree(src,d)
j=json.load(open(d+'/sorular.json'))
for q in j['sorular']:
    for k in ('cevap','ilke','sonuc','celdiriciler','veri','cizim'): q.pop(k,None)
    for p in q.get('parts',[]): p.pop('beklenen',None)
    q.pop('beklenen',None)
json.dump(j,open(d+'/sorular.json','w'),ensure_ascii=False)
subprocess.run(['python3','/mnt/project-files/sayfa_duzeni/kod/a_duzeni.py',d,'-o',out],capture_output=True)
shutil.rmtree(t); print(out)
