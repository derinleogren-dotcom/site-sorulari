import json,glob,re,os
KOK={"Kerem'in kuzenlerinden biriyle evlenmesi ne tür bir evlilik olur?":"Kerem'in kuzenlerinden biriyle evlenmesinin ne tür bir evlilik olacağını yazınız.",
"Çiftçi ıslah edilmiş çeşidi ekerse tarlasından yerel çeşide göre kaç kg fazla ürün alır?":"Çiftçi ıslah edilmiş çeşidi ekerse tarlasından yerel çeşide göre kaç kg fazla ürün alacağını hesaplayınız.",
"Deliklerden çıkan suların eşit uzaklığa fışkırması neyi gösterir?":"Deliklerden çıkan suların eşit uzaklığa fışkırmasının neyi gösterdiğini açıklayınız.",
"pH kâğıdıyla ölçümde kâğıdın rengi neyle karşılaştırılır?":"pH kâğıdıyla ölçümde kâğıdın renginin neyle karşılaştırıldığını yazınız."}
SIFIR="Yetersiz, yanlış, belirsiz cevaplar veya sorunun boş bırakılması sıfır puandır."
ACIK=re.compile(r'açıkla|gerekçe|neden|karşılaştır|yorumla|değerlendir|tartış|öner|örnek ver|savun|ilişki')
def ogeler(b):
    b=re.sub(r'\(.*?\)','',b)
    return [x for x in re.split(r';|,| ve |\n',b) if len(x.strip())>1]
def kismi(p,no):
    n=p['puan']; k=p['kok'].lower(); b=p.get('beklenen','')
    kp=max(1,n//2)
    if len(ogeler(b))>=2:
        return f"{no} KISMİ PUAN ({kp} PUAN): Beklenen cevaptaki öğelerin yalnızca bir bölümünü doğru yazan cevaplar."
    if ACIK.search(k):
        return f"{no} KISMİ PUAN ({kp} PUAN): Doğru sonucu yazıp gerekçesini/açıklamasını eksik veya kısmen hatalı veren cevaplar."
    if n>=3 and len(b.split())>4:
        return f"{no} KISMİ PUAN ({kp} PUAN): Beklenen cevabın ana fikrini içeren ancak eksik ifade edilen cevaplar."
    return f"{no} KISMİ PUAN: Bu maddede kısmi puan yoktur; cevap ya tam ya sıfırdır."
def harf_duzelt(S):
    L="ABCD"
    for _ in range(5):
        c=[q['cevap'] for q in S]; ok=True
        for i in range(2,len(c)):
            if c[i]==c[i-1]==c[i-2]:
                ok=False; q=S[i]; old=q['cevap']; ban={c[i-1]}|({c[i+1]} if i+1<len(c) else set())
                new=next(x for x in "ABCD" if x not in ban and x!=old)
                a,b=L.index(old),L.index(new); sec=q['secenekler']; sec[a],sec[b]=sec[b],sec[a]
                ce=q.get('celdiriciler') or {}
                if new in ce: ce[old]=ce.pop(new)
                for f in ('sonuc','coz','cozum'):
                    if isinstance(q.get(f),str): q[f]=re.sub(r'Cevap '+old+r'\b','Cevap '+new,q[f])
                q['cevap']=new; c[i]=new
        if ok: break
    c=''.join(q['cevap'] for q in S); return max(len(m.group()) for m in re.finditer(r'(.)\1*',c))
for d in sorted(glob.glob('/tmp/f8all/F.8.*')):
    sf=d+'/site_havuzu/sorular.json'; of=d+'/oyss_havuzu/sorular.json'
    s=json.load(open(sf)); o=json.load(open(of))
    S=s['sorular']; O=o['sorular']
    run=harf_duzelt(S)
    oc=s.get('ogrenme_ciktisi') or O[0].get('ogrenme_ciktisi','')
    kod=os.path.basename(d).split('_')[0]
    kay=f"Program {kod} · {oc.split(' ',1)[1] if oc.startswith(kod) else oc} — dayanak"
    for q in S+O: q.setdefault('kaynak',kay)
    for qi,q in enumerate(O,1):
        for pi,p in enumerate(q['parts'],1):
            p['kok']=KOK.get(p['kok'],p['kok'])
            no=p.get('oy_no') or f"{qi}.{pi}."; p['oy_no']=no
            pu=p.get('puanlama') or {}
            pu.setdefault('tam',f"{no} TAM PUAN ({p['puan']} PUAN)"); pu['tam_cevap']=p.get('beklenen','')
            if not pu.get('kismi'): pu['kismi']=kismi(p,no)
            pu['sifir']=SIFIR; p['puanlama']=pu
    json.dump(s,open(sf,'w'),ensure_ascii=False,indent=1); json.dump(o,open(of,'w'),ensure_ascii=False,indent=1)
    print(os.path.basename(d)[:24],'maxrun',run)
