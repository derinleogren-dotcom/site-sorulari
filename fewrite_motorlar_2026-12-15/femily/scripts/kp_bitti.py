import json,sys
d=json.load(open(sys.argv[1]))
r=d.get('result') or d.get('output')
if isinstance(r,str): r=json.loads(r)
r=r[0]; p=r['parti']
json.dump(r,open(f'kp_acik_{p}.json','w'),ensure_ascii=False,indent=1)
K=json.load(open('kayit.json'))
for k in K:
  if k['is']=='kp' and k['ad']==p: k['durum']=f"bitti-acik({len(r['acik'])} agir)" if r['acik'] else 'temiz'
json.dump(K,open('kayit.json','w'),ensure_ascii=False,indent=1)
print(p,r['durum'],len(r['acik']),len(r.get('kucuk',[])),sorted({a['soru'] for a in r['acik']}))
