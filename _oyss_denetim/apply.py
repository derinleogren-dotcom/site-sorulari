import json,glob,re,sys,collections
sys.path.insert(0,'/home/user/qc'); from gen import uret,temiz,low
import importlib.util
R='/home/user/site-sorulari/'
SYST=('ilkokul_havuz/turkce/','ilkokul_havuz/sosyal_bilgiler/','ilkokul_havuz/fen_bilimleri/4_','ortaokul_matematik/','ortaokul_sosyal/')
COMP=re.compile(r'yol/yöntem|işlem hatası|birimsiz|işlemi doğru kurup')
EACH=re.compile(r'her doğru|bir kısmını|her biri|yalnız bir kısm|yalnız biri')
ASKG=re.compile(r'açıkla|neden|niçin|gerekçe|nasıl|yorumla|değerlendir|tartış|öner|belirt|ilişkilendir|destekle')
def multi(b): return bool(re.search(r'[,;]|\bve\b|\d\)|herhangi|ikisi|üçü|örnek',low(b)))
def flagged(k,b,q,pu):
    k=low(k)
    if COMP.search(k) and not re.search(r'\d',b): return 1
    if EACH.search(k) and not multi(b): return 1
    if 'gerek' in k and not ASKG.search(q): return 1
    if not k.strip() and pu>=2: return 1
    if re.fullmatch(r'kısmi puan · (her biri )?\d+(,\d+)? puan\.?',k.strip()): return 1
    if ('kısmi puan yok' in k or 'verilmez' in k) and pu>=3 and multi(b): return 1
    return 0
def parts(o):
    if isinstance(o,dict):
        if isinstance(o.get('puanlama'),dict) and 'kismi' in o['puanlama']: yield o
        for v in o.values(): yield from parts(v)
    elif isinstance(o,list):
        for v in o: yield from parts(v)
st=collections.Counter(); changed=[]
files=[f for f in glob.glob(R+'**/*.json',recursive=True) if '/denetim/' not in f and '_eski' not in f and '_pilot' not in f]
for f in sorted(files):
    rel=f[len(R):]
    t=open(f,encoding='utf-8').read()
    if '"kismi"' not in t or not ('oyss' in low(rel) or 'Yazili' in rel or '/setler/' in rel): continue
    d=json.loads(t); ilk=rel.startswith('ilkokul'); mat=rel.startswith('ortaokul_matematik')
    ch=0
    for p in parts(d):
        pl=p['puanlama']; k=pl.get('kismi') if isinstance(pl.get('kismi'),str) else ''
        b=temiz(p.get('cevap') or p.get('beklenen') or pl.get('tam_cevap')); q=low(p.get('kok') or p.get('soru') or '')
        try: pu=float(p.get('puan') or 0)
        except: pu=0
        st['madde']+=1
        sys_=rel.startswith(SYST) or (ilk and 'Yol/yöntem' in k)
        if not sys_: continue
        olc=p.get('olcut','') if ilk else ''
        txt,h=uret(p.get('kok') or p.get('soru'),b,pu,olc,'p' if ilk else 'puan')
        if ilk:
            txt=txt.replace('Her doğru biri','Her doğru öğe')
            new=txt
            if pu>=2 and not re.search(r'kısm|yalnız|eksik|yarım|^her ',low(olc)) and len(re.findall(r'\d+(?:,\d+)? ?(?:p|puan)\b',olc))<2:
                p['olcut']=(olc.rstrip('. ')+'. ' if olc else f'Tam ve doğru cevap {p.get("puan")} p. ')+'Kısmi: '+txt
                c=p.get('cevap') or re.sub(r'\s*<i>\(Ölçüt:.*?\)</i>','',p.get('beklenen') or '').strip()
                if 'beklenen' in p: p['beklenen']=f'{c} <i>(Ölçüt: {p["olcut"]})</i>'
        elif mat:
            new=f'KISMİ PUAN: {txt}' if h is None else f'KISMİ PUAN ({str(h).replace(".0","").replace(".",",")} PUAN): {txt}'
        else:
            oy=p.get('oy_no') or (re.match(r'^(\S+?\.)\s',k).group(1) if re.match(r'^\S+?\.\s',k) else '')
            new=(f'{oy} KISMİ PUAN: {txt}' if h is None else f'{oy} KISMİ PUAN ({str(h).replace(".0","").replace(".",",")} PUAN): {txt}').strip()
        if new!=k:
            pl['kismi']=new; ch+=1; st['degisen']+=1; st[rel.split('/')[0]+'/'+rel.split('/')[1]]+=1
    if ch:
        json.dump(d,open(f,'w',encoding='utf-8'),ensure_ascii=False,indent=1); open(f,'a').write('\n') if t.endswith('\n') else None
        changed.append(rel)
open('/home/user/qc/changed.txt','w').write('\n'.join(changed))
for k,v in sorted(st.items()): print(v,k)
