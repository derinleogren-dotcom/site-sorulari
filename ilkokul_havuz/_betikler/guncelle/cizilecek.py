"""Kodla çizilecek görsellerin listesi: python3 cizilecek.py <ders>/<n>_sinif [kazanım…]"""
import glob,json,os,re,sys
B=os.path.normpath(os.path.join(os.path.dirname(os.path.abspath(__file__)),'../..'))
for f in sorted(glob.glob(f"{B}/{sys.argv[1].strip('/')}/*/*/sorular.json")):
    kod,t=f.split('/')[-3:-1]
    if sys.argv[2:] and kod not in sys.argv[2:]: continue
    for q in json.load(open(f))['sorular']:
        if q.get('gorsel_cizilecek'):
            print(f"\n### {kod}_{'T' if t=='test' else 'O'}{q['no']:02d}_y\nTARİF: {q['gorsel_cizilecek']}\nETİKET: {q.get('gorsel_etiket') or '-'}\nSORU:",re.sub('<[^>]+>',' ',q['kok']),'|',q.get('secenekler') or [re.sub('<[^>]+>','',p['kok'])+' => '+p['beklenen'] for p in q['parts']],q.get('cevap') or '')
