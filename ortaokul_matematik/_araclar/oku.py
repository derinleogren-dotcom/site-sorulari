import json,sys,re
k,t,a,b=sys.argv[1],sys.argv[2],int(sys.argv[3]),int(sys.argv[4])
d=json.load(open(f'/home/user/site-sorulari/ortaokul_matematik/{"8" if k[:2]=="M." else k[4]}_sinif/{k}/{t}/sorular.json'))
for q in d['sorular']:
  if not a<=q['no']<=b: continue
  g=(q.get('gorsel') or '')[-8:-4]
  print(q['no'],q.get('mantik') or q.get('oyss_kalip'),q['zorluk'][:3],g,'T' if q.get('tablo') else '','B' if q.get('belge') else '','|',re.sub(r'\s*\n+\s*',' / ',q['kok']),'|',' ; '.join(q.get('secenekler') or []),q.get('cevap',''), ' || '.join(p['kok']+' => '+p['beklenen'] for p in q.get('parts') or []))
