import json,glob,re,sys
S0="Yetersiz, yanlış, belirsiz cevaplar veya sorunun boş bırakılması sıfır puandır."
EMIR=re.compile(r'(ınız|iniz|unuz|ünüz)\b')
def kismi(b,p):
    m=re.search(r'\((\d+)(?: \+ (\d+))+\)',b)
    if m: return "Cevabın her doğru bölümü için ayrı puan verilir ("+" + ".join(re.findall(r'\d+',m.group(0)))+"); yanlış ya da eksik bölümler puan almaz."
    m=re.search(r'[Hh]er (?:bir |doğru )?[^.;]{0,60}?(\d+(?:,\d+)?) puan',b)
    if m: return f"Her doğru öğe için {m.group(1)} puan verilir; eksik ya da yanlış öğeler puan almaz."
    parts=re.findall(r'\((\d+)\)',b)
    if len(parts)>=2: return "Cevabın bileşenlerinden yalnız doğru olanların puanı verilir ("+" + ".join(parts)+")."
    if p<=3: return "Kısmi puan yoktur."
    return f"Cevap doğru yönde ancak eksik ya da gerekçesizse {p//2} puan verilir."
for f in sys.argv[1:]:
    d=json.load(open(f)); oy='/OYSS/' in f; oc=d['sorular'][0].get('ogrenme_ciktisi','')
    for qi,q in enumerate(d['sorular'],1):
        if not q.get('kaynak'): kod,ifade=oc.split(' ',1); q['kaynak']=f"Program {kod} · {ifade} — dayanak"
        if not oy: continue
        for pi,p in enumerate(q.get('parts',[]),1):
            pu=p.get('puanlama') or {}
            if not EMIR.search(p['kok']): p['kok']=p['kok'].rstrip()+(" Açıklayınız." if re.search(r'\bneden|niçin|nasıl\b',p['kok']) else " Yazınız.")
            tam_c=pu.get('tam_cevap') or p.get('beklenen','')
            ks=pu.get('kismi') or kismi(p.get('beklenen',''),p['puan'])
            if 'KISMİ PUAN' in ks: ks=ks.split('KISMİ PUAN: ',1)[1]
            p['oy_no']=f"{qi}.{pi}."
            p['puanlama']={"tam":f"{qi}.{pi}. TAM PUAN ({p['puan']} PUAN)","tam_cevap":tam_c,"kismi":f"{qi}.{pi}. KISMİ PUAN: {ks}","sifir":S0}
    json.dump(d,open(f,'w'),ensure_ascii=False,indent=1)
