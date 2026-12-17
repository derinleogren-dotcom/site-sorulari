import re
NUMW={'iki':2,'üç':3,'dört':4,'beş':5,'altı':6,'yedi':7,'sekiz':8}
UNIT=r'\b(cm|mm|km|m|m²|cm²|TL|kg|g|N|L|mL|dakika|dk|saat|sn|saniye|°C|derece|gün|hafta|yıl|metre|litre|lira|kuruş)\b'
def temiz(b):
    b=re.sub(r'<[^>]+>','',str(b or ''))
    b=re.sub(r'\((her|Her)[^)]*puan[^)]*\)','',b)
    b=re.sub(r'\(Ölçüt:.*?\)','',b)
    b=re.sub(r'Bu anlamdaki farklı ifadeler de doğru kabul edilir\.?','',b)
    b=re.sub(r'doğrultusundaki yanıtlar doğru kabul edilir\.?','',b)
    b=re.sub(r'^(Örnek|Örn\.|Örneğin)\s*(\([^)]*\))?\s*:?\s*','',b.strip())
    return re.sub(r'\s+',' ',b).strip(' .;')
def kisalt(s,n=90):
    s=s.strip().replace(':',' –'); return s if len(s)<=n else s[:n].rsplit(' ',1)[0]+'…'
def fmt(x):
    return str(int(x)) if float(x).is_integer() else str(x).replace('.',',')
def low(s): return (s or '').replace('İ','i').replace('I','ı').lower()
def oge_sayisi(kok,bek):
    k=low(kok)
    m=re.search(r'\b(iki|üç|dört|beş|altı|yedi|sekiz) (?:farklı |tane |ayrı |doğru |yeni )?(?:\S+ ){0,1}\S+ (yaz|ver|belirt|söyle|öner|göster|bul|çiz|sırala|listele|örnek)',k)
    if m: return NUMW[m.group(1)]
    if re.search(r'her (bir )?(kart|kutu|satır|çocuk|öğrenci|resim|boşluk|kelime|cümle|adım|sütun|nota|ifade|birinin)',k):
        parts=[x for x in re.split(r';|\s/\s|\n',bek) if x.strip()]
        if len(parts)>=2: return len(parts)
    return 0
def uret(kok,bek,puan,olcut='',birim='puan'):
    """Maddeye özgü kısmi puan ölçütü üretir. (metin, kismi_puan) döner; kismi_puan None => kısmi yok."""
    try: P=float(puan or 0)
    except: P=0
    B=temiz(bek); k=low(kok); O=(olcut or '').strip()
    u=birim
    if P<=1: return ('Tek puanlık maddedir; kısmi puan verilmez.' if u=='puan' else 'Tek puanlık; kısmi puan yok.'),None
    h=P//2 if P>=2 else 0.5
    if P%2 and P>=3: h=(P-1)//2
    # 1) olcut bileşenli: "Seçim 1 p., gerekçe 1 p."
    comps=re.findall(r'([A-Za-zÇĞİÖŞÜçğıöşü][\wçğıöşüÇĞİÖŞÜ\s/-]{1,25}?)\s+(\d+(?:,\d+)?)\s*(?:p|puan)\b',O)
    comps=[(a.strip(),b) for a,b in comps if not low(a).startswith(('her','doğru','uygun','tam','eksiksiz','yol'))]
    if len(comps)>=2:
        return ('; '.join(f'yalnız {a.lower()} doğruysa {b} {u}' for a,b in comps).capitalize()+'.',None)
    mh=re.match(r'Her\s+([\wçğıöşü ]*?)\s*(\d+(?:,\d+)?)\s*(p|puan)',O)
    n=oge_sayisi(kok,B)
    if mh:
        x=mh.group(1).strip() or 'öğe'
        return (f'Her doğru {x} için {mh.group(2)} {u}; eksik ya da hatalı olanlar puan almaz.',None)
    if n>=2:
        per=P/n
        ok=float(per*2).is_integer()
        lst=kisalt(B,110)
        if ok: return (f'İstenen {n} öğeden her doğru öğe için {fmt(per)} {u} verilir (beklenen öğeler «{lst}»).',per)
        return (f'İstenen {n} öğeden bir kısmını doğru yazan cevaba {fmt(h)} {u} verilir (beklenen öğeler «{lst}»).',h)
    gerekce=re.search(r'neden|niçin|gerekçe|açıkla|nasıl|yorumla|ilişkilendir|destekle|göster',k)
    seg=[s.strip() for s in re.split(r';|:|\. (?=[A-ZÇĞİÖŞÜ])| çünkü ',B) if s.strip()]
    if re.search(r'\bçiz|işaretle|yerleştir|boya',k) and not gerekce:
        return (f'Çizimi/işaretlemesi büyük ölçüde doğru olup bir bölümü eksik ya da hatalı olan cevaba {fmt(h)} {u} verilir.',h)
    hesap=re.search(r'\d',B) and (re.search(r'[×÷+−=·/]|\d\s*-\s*\d',B) or re.search(r'kaç|hesapla|bul|toplam|fark',k))
    if gerekce and len(seg)>=2:
        return (f'Yargıyı/sonucu doğru verip («{kisalt(seg[0],60)}») gerekçesini ya da açıklamasını eksik veya hatalı yazan cevaba {fmt(h)} {u} verilir.',h)
    if hesap:
        b2='' if not re.search(UNIT,B) else ' ya da doğru sonucu birimsiz yazan'
        return (f'İşlemi doğru kurup («{kisalt(B,60)}») hesaplama hatası yapan{b2} cevaba {fmt(h)} {u} verilir.',h)
    if len(B.split())<=4 and not re.search(r'[,;/]|\bve\b',B):
        return ('Tek ve kesin cevaplı maddedir; kısmi puan verilmez.',None)
    if len(seg)>=2 or re.search(r',|\bve\b',B):
        return (f'Beklenen cevabın ana fikrini («{kisalt(seg[0] if seg else B,70)}») içerip öğelerin bir kısmını eksik bırakan cevaba {fmt(h)} {u} verilir.',h)
    return (f'Doğru yönde olup eksik ya da genel ifadeyle yazılmış cevaba {fmt(h)} {u} verilir (tam puan için «{kisalt(B,70)}»).',h)
