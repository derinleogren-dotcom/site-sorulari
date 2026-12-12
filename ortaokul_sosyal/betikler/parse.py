import re,sys,json
L=open(sys.argv[1]).read().split('\n')
out=[];cur=None;area=None;grade=None
for i,l in enumerate(L):
    m=re.search(r'(\d)\. ÖĞRENME ALANI: (.+)',l)
    if m: area=m.group(1)+'. '+m.group(2).strip(); continue
    m=re.search(r'DERS SAATİ\s+(\d+)',l)
    if m: areah=int(m.group(1)); continue
    m=re.search(r'(SB\.([4567])\.\d+\.\d+)\.\s*(.+)',l)
    if m:
        cur={'kod':m.group(1),'sinif':int(m.group(2)),'alan':area,'alan_saat':areah,'ad':m.group(3).strip(),'bilesen':[]};out.append(cur);continue
    if cur is None: continue
    s=l.strip()
    if re.match(r'İÇERİK ÇERÇEVESİ',s) or 'ÖĞRENME ÇIKTILARI' in s: 
        if 'İÇERİK' in s: cur=None
        continue
    if not s or re.match(r'^\d+$',s) or 'SOSYAL BILGILER' in s or 'VE SÜREÇ' in s: continue
    m=re.match(r'^([a-zçğ]{1,2})\)\s*(.+)',s)
    if m: cur['bilesen'].append(m.group(1)+') '+m.group(2))
    elif cur['bilesen']: cur['bilesen'][-1]+=' '+s
    else: cur['ad']+=' '+s
for o in out:
    o['ad']=re.sub(r'-\s+','',o['ad']).replace('  ',' ')
    o['bilesen']=[re.sub(r'(\w)- (\w)',r'\1\2',b) for b in o['bilesen']]
json.dump([o for o in out if o['sinif']>=5],open(sys.argv[2],'w'),ensure_ascii=False,indent=1)
