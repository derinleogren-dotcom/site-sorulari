"""Gemini yerine kodla çizilecek sahne/nesne görselleri: python3 kendim.py <kazanım…>
Liste _gorsel_istem/_g_kendim.json. Çizilip bağlananlar kendiliğinden düşer."""
import glob,json,os,re,sys
B=os.path.normpath(os.path.join(os.path.dirname(os.path.abspath(__file__)),'../..'))
K=set(json.load(open(B+'/_gorsel_istem/_g_kendim.json')));n=0
sade=lambda s:re.sub(r'</?(b|u|i|br|p|span|div)\b[^>]*>',' ',str(s))
for kod in sys.argv[1:]:
    p=f'{B}/_gorsel_istem/{kod}.json'
    I={x['kod']:x for x in json.load(open(p))} if os.path.exists(p) else {}
    for f in sorted(glob.glob(f'{B}/*/*_sinif/{kod}/*/sorular.json')):
        for q in json.load(open(f))['sorular']:
            g=q.get('gorsel_bekleyen')
            if g not in K: continue
            n+=1;x=I.get(g,{})
            print(f"\n### {g}\nTARİF: {x.get('istem','YOK')}\nETİKET: {x.get('etiket') or q.get('gorsel_etiket') or '-'}\nSORU:",sade(q['kok']),'|',q.get('secenekler') or [sade(p['kok'])+' => '+sade(p['beklenen']) for p in q['parts']],q.get('cevap') or '')
print('\nTOPLAM',n)
