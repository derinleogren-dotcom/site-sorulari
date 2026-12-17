import json,glob,re
def L(s): return (s or '').replace('İ','i').replace('I','ı').lower()
n=0
def edit(f,fn):
    global n
    d=json.load(open(f)); ch=False
    for q in d.get('sorular',[])+d.get('acik_uclu',[]):
        for p in q.get('parts',[]):
            r=fn(p)
            if r and r!=p['puanlama'].get('kismi'): p['puanlama']['kismi']=r; ch=True; n+=1
    if ch: json.dump(d,open(f,'w',encoding='utf-8'),ensure_ascii=False,indent=1)
# Türkçe 3 cevap düzeltmesi
f='ilkokul_havuz/turkce/3_sinif/T.O.3.5/OYSS/sorular.json'; d=json.load(open(f))
for q in d['sorular']:
    for p in q.get('parts',[]):
        if p.get('cevap','').startswith('1 kitap eksik okudu ve 1 kitabı'):
            c='1 kitap eksik okudu; ayrıca kitapların hepsini anlatamadı (hedef 4 kitabı anlatmaktı, 2 kitap anlattı).'
            p['cevap']=c; p['beklenen']=p['beklenen'].replace(p['beklenen'].split(' <i>')[0],c); p['puanlama']['tam']='1 p: '+c
json.dump(d,open(f,'w'),ensure_ascii=False,indent=1)
DIN={('5.1.3','8.1.'):'8.1. Bu madde tek ve kesin cevaplı olduğundan kısmi puan verilmez.',
('7.2.1','1.2.'):'1.2. Bu madde tek ve kesin cevaplı olduğundan kısmi puan verilmez.',
('7.2.1','4.2.'):'4.2. Bu madde tek ve kesin cevaplı olduğundan kısmi puan verilmez.',
('5.2.2','3.2.'):'3.2. KISMİ PUAN (1 PUAN)\nFarz ve sünnet rekâtlarından yalnızca birini sayısı ve türüyle doğru yazan öğrenciye verilir.',
('5.2.2','7.1.'):'7.1. KISMİ PUAN (1 PUAN)\nDört bölümü yazıp sıralamada hata yapan ya da bölümlerden yalnızca ikisini doğru sırayla yazan öğrenciye verilir.',
('7.1.4','2.2.'):'2.2. KISMİ PUAN (HER DOĞRU İSİM 1 PUAN)\nÜç isimden (Rab, Melik, İlâh) yalnızca bir kısmını doğru yazan öğrenciye her doğru isim için 1 puan verilir.',
('7.2.1','10.1.'):'10.1. KISMİ PUAN (1 PUAN)\nİki davranıştan (kötü söz söylemek, günah işlemek) yalnızca birini yazan öğrenciye verilir.',
('6.2.2','5.1.'):'5.1. KISMİ PUAN (1 PUAN)\nYalnızca "iman edenlere" yazıp önceki ümmetleri belirtmeyen öğrenciye verilir.'}
for (k,oy),t in DIN.items():
    edit(glob.glob(f'ortaokul_din/*/{k}/oyss/sorular.json')[0], lambda p,oy=oy,t=t: t if p.get('oy_no')==oy else None)
# İnkılap
def ink(p):
    pl=p['puanlama']; k=L(pl.get('kismi')); b=str(p.get('beklenen') or ''); oy=p.get('oy_no','')
    m=re.search(r"\((\d+(?:,\d+)?)'?(?:er|ar|şer) puan\)",b)
    if m and re.search(r'kısmi puan (yok|uygulanmaz)|verilmez',k):
        return f"{oy} KISMİ PUAN: Her doğru öğe için {m.group(1)} puan verilir; eksik ya da hatalı öğeler puan almaz."
    if 'rütbe ve unv' in L(p.get('kok')) and re.search(r'uygulanmaz|yok',k):
        return f"{oy} KISMİ PUAN (1,5 PUAN): Rütbe (mareşal) ile unvandan (gazi) yalnızca birini doğru yazan cevaplar."
    bb=re.sub(r'\(.*?\)','',b).strip(' .')
    if re.search(r'yalnız bir kısmını',k) and len(bb.split())<=3 and not re.search(r'[,;/–-]|\bve\b',bb):
        if re.fullmatch(r'\d+',bb) and 'grafi' in L(p.get('kok')): return f"{oy} KISMİ PUAN (2 PUAN): Grafikteki değerleri doğru okuyup toplama işleminde hata yapan cevaplar."
        return f"{oy} KISMİ PUAN: Tek ve kesin cevaplı olduğundan bu maddede kısmi puan uygulanmaz."
for f in glob.glob('ortaokul_havuz/inkilap/ITA8*_havuz/**/sorular.json',recursive=True): edit(f,ink)
print('elle',n)
