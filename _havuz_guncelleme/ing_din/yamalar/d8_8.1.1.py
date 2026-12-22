# Din 8 · 8.1.1 · yama
# ---- bu yamanın yerel çizim yardımcıları (yalnız C.svg, C.t, C.sar, C.kutu üzerine kurulu) ----
import math as _m
def on(c=None, **k): return dict(karar="onar", **({"celdiriciler": c} if c else {}), **k)
def _n(w, fs=12): return max(6, int(w / (fs * .54)))
def _yaz(x, y, s, w, fs=12, anc="middle", b=False, c=C.MET, ar=1.25):
    L = C.sar(s, _n(w, fs)); return "".join(C.t(x, y + i * fs * ar, l, fs, anc, b, c) for i, l in enumerate(L)), len(L) * fs * ar
def tb(y, baslik, kol, sat, gen, renk=C.ANA, fs=12):
    """tablo: gen = sütun genişlik oranları"""
    W = 420; top = sum(gen); ws = [(W - 12) * g / top for g in gen]; o = ""; yy = 6
    if baslik: o += C.t(W / 2, 20, baslik, 13.5, b=True, c=C.KOYU); yy = 30
    for r, s in enumerate(([kol] if kol else []) + sat):
        bas = kol and r == 0; h = max(len(C.sar(x, _n(w - 10, fs))) for x, w in zip(s, ws)) * fs * 1.25 + 13; x = 6
        for x_, w in zip(s, ws):
            o += f'<rect x="{x:.1f}" y="{yy:.1f}" width="{w:.1f}" height="{h:.1f}" fill="{renk if bas else ("#fff" if r % 2 else "#eef6f6")}" stroke="#8fa5ad" stroke-width="1"/>'
            n = len(C.sar(x_, _n(w - 10, fs))); o += _yaz(x + w / 2, yy + h / 2 - (n - 1) * fs * .625 + fs * .36, x_, w - 10, fs, b=bool(bas), c="#fff" if bas else C.MET)[0]; x += w
        yy += h
    svgyaz(y, C.svg(W, yy + 6, o))
def zaman(y, baslik, ol, bugun=None):
    """zaman çizelgesi: ol = [(tarih, metin)]; bugun = kaçıncı aralıkta kesik çizgi"""
    W = 420; n = len(ol); g = (W - 12) / n; h = max(len(C.sar(m, _n(g - 14, 11.5))) for _, m in ol) * 14.5 + 14
    o = C.t(W / 2, 18, baslik, 13, b=True, c=C.KOYU) + f'<path d="M8 62H{W - 10}" stroke="{C.KOYU}" stroke-width="3" marker-end="url(#a)"/>'
    for i, (a, m) in enumerate(ol):
        cx = 6 + g * (i + .5); o += f'<circle cx="{cx:.1f}" cy="62" r="7" fill="#fff" stroke="{C.KIR}" stroke-width="3"/>' + C.t(cx, 46, a, 12.5, b=True, c=C.KIR)
        o += f'<path d="M{cx:.1f} 70V84" stroke="{C.MET}" stroke-width="1.2"/><rect x="{cx - g / 2 + 4:.1f}" y="84" width="{g - 8:.1f}" height="{h:.1f}" rx="6" fill="#fffdf6" stroke="#b9a77c"/>' + _yaz(cx, 101, m, g - 14, 11.5)[0]
    svgyaz(y, C.svg(W, 92 + h, o))
def defter(y, baslik, sat, fs=12.5):
    """çizgili defter sayfası; sat = satır listesi"""
    W = 420; L = []
    for s in sat: L += C.sar(s, _n(W - 78, fs)) + [None]
    H = 52 + sum(19 if l else 7 for l in L) + 8
    o = f'<rect x="4" y="4" width="{W - 8}" height="{H - 8}" fill="#fffef8" stroke="#8b8b7a" stroke-width="1.4"/><path d="M46 4V{H - 4}" stroke="#d98a8a" stroke-width="1.3"/>' + "".join(f'<circle cx="24" cy="{v}" r="5" fill="#dcdcd2" stroke="#8b8b7a"/>' for v in range(24, int(H) - 12, 38))
    o += C.t(56, 30, baslik, 13.5, "start", True, C.KOYU); yy = 54
    for l in L:
        if l: o += f'<path d="M50 {yy + 5}H{W - 14}" stroke="#cfdbe6" stroke-width=".9"/>' + C.t(56, yy, l, fs, "start"); yy += 19
        else: yy += 7
    svgyaz(y, C.svg(W, H, o))
def icice(y, ad):
    """iç içe üç daire, dıştan içe ad[0..2]"""
    o = ""
    for i, (r, f) in enumerate(((112, "#e4f4f4"), (78, "#fdf3dc"), (42, "#fbece8"))):
        o += f'<circle cx="210" cy="{236 - r}" r="{r}" fill="{f}" stroke="{C.KOYU}" stroke-width="1.8"/>' + C.t(210, 236 - 2 * r + (22 if i < 2 else 48), ad[i], 14, b=True, c=C.KOYU)
    svgyaz(y, C.svg(420, 246, o))
def halka(y, n):
    """ağaç kesiti: n yıllık halka"""
    o = '<ellipse cx="210" cy="126" rx="122" ry="118" fill="#7a5230" stroke="#4d3118" stroke-width="2"/>'; R = 112; d = R / (n + .6)
    for i in range(n): r = R - i * d; o += f'<circle cx="210" cy="126" r="{r:.1f}" fill="{"#f0d9ae" if i % 2 else "#e7c98f"}" stroke="#6b4420" stroke-width="1.7"/>'
    o += '<circle cx="210" cy="126" r="2.5" fill="#6b4420"/>'; svgyaz(y, C.svg(420, 252, o))
def levha(y, lv, cols=2):
    """ahşap uyarı levhaları [(no, metin)]"""
    W = 420; cw = 200; h = max(len(C.sar(m, _n(cw - 22))) for _, m in lv) * 15 + 34; o = ""
    for i, (a, m) in enumerate(lv):
        x = 6 + (i % cols) * 208; yy = 6 + (i // cols) * (h + 34)
        o += f'<rect x="{x + 94}" y="{yy + h}" width="12" height="24" fill="#8a6239"/><rect x="{x}" y="{yy}" width="{cw}" height="{h}" rx="5" fill="#f3e2c3" stroke="#8a6239" stroke-width="2.5"/>' + C.t(x + cw / 2, yy + 19, a, 13, b=True, c="#6b4420") + _yaz(x + cw / 2, yy + 37, m, cw - 22)[0]
    svgyaz(y, C.svg(W, 6 + _m.ceil(len(lv) / cols) * (h + 34), o))
def venn(y, a, b, sa, ort, sb, W=420):
    """iki küme: başlıklar ve üç bölge metinleri (liste)"""
    o = f'<ellipse cx="148" cy="130" rx="138" ry="98" fill="#5aa9c9" fill-opacity=".22" stroke="{C.KOYU}" stroke-width="1.8"/><ellipse cx="272" cy="130" rx="138" ry="98" fill="#e8a33d" fill-opacity=".22" stroke="{C.KOYU}" stroke-width="1.8"/>' + C.t(110, 20, a, 13, b=True, c=C.KOYU) + C.t(310, 20, b, 13, b=True, c=C.KOYU)
    for cx, L, w in ((72, sa, 112), (210, ort, 118), (348, sb, 112)):
        P = [C.sar(s, _n(w, 11.5)) for s in L]; hh = sum(len(p) * 14 + 7 for p in P) - 7; yy = 134 - hh / 2 + 8
        for p in P:
            for l in p: o += C.t(cx, yy, l, 11.5); yy += 14
            yy += 7
    svgyaz(y, C.svg(W, 236, o))
def gazete(y, ad, baslik, metin):
    W = 420; B1 = C.sar(baslik, 40); M = []
    for m in metin: M += C.sar(m, 62)
    H = 58 + len(B1) * 20 + len(M) * 16 + 14
    o = f'<rect x="4" y="4" width="{W - 8}" height="{H - 8}" fill="#f8f7f2" stroke="#55534a" stroke-width="1.5"/>' + C.t(W / 2, 25, ad, 13, b=True, c="#55534a") + f'<path d="M14 33H{W - 14}M14 36H{W - 14}" stroke="#55534a" stroke-width="1"/>'; yy = 58
    for l in B1: o += C.t(W / 2, yy, l, 16, b=True); yy += 20
    yy += 2
    for l in M: o += C.t(18, yy, l, 12, "start"); yy += 16
    svgyaz(y, C.svg(W, H, o))
def yatay(y, baslik, d, birim="", mx=None):
    """yatay çubuk grafik [(ad, değer)]"""
    W = 420; mx = mx or max(v for _, v in d); o = C.t(W / 2, 18, baslik, 13, b=True, c=C.KOYU); yy = 32
    for i, (a, v) in enumerate(d):
        L = C.sar(a, 22); o += "".join(C.t(146, yy + 16 - (len(L) - 1) * 7 + k * 14, l, 12, "end") for k, l in enumerate(L))
        w = 214 * v / mx; o += f'<rect x="154" y="{yy}" width="{w:.1f}" height="24" fill="{C.PAL[i % 6]}" stroke="{C.KOYU}" stroke-width=".8"/>' + C.t(160 + w, yy + 17, f"{C.num(v)}{birim}", 12.5, "start", True); yy += 36
    o += f'<path d="M154 26V{yy - 4}" stroke="{C.MET}" stroke-width="1.4"/>'; svgyaz(y, C.svg(W, yy + 4, o))
def dongu(y, ad, bas=""):
    """dört kutulu döngü"""
    P = [(210, 34), (330, 116), (210, 198), (90, 116)]; o = C.t(210, 122, bas, 13, b=True, c=C.KOYU)
    for (cx, cy), s in zip(P, ad): o += C.kutu(cx - 78, cy - 26, 156, 52, s, 12, C.KIRA if s == "?" else C.ACIK, C.KIR if s == "?" else C.ANA, s == "?")
    o += "".join(C.ok(*k) for k in ((290, 42, 326, 86), (326, 144, 292, 190), (130, 190, 94, 144), (94, 86, 128, 42))); svgyaz(y, C.svg(420, 232, o))
# ---- soru verisi ----
BT = [1, 2, 3, 4, 5, 6, 7, 9, 15, 22, 43, 49]
BO = []
T = {
10: on(dict(A="Kaderi yalnız inşaat sırasındaki kötü olaylar sanır.", B="Kader ile kazanın yerini değiştirir; planı kaza sayar.", C="Kaderi insanın kararına, kazayı günlük dildeki aksiliğe indirger."),
  ilke="Kader Allah'ın her şeyi ezelde bilip belirlemesi, kaza belirlenenlerin zamanı gelince gerçekleşmesidir."),
12: on(dict(A="I'i doğru bulur, yüz yıldır aynı kalan hesabın plan yapmayı kolaylaştırdığını atlar.", B="Genleşmeyi yalnız yaz mevsimine özgü bir olay sanır.", D="Yazın çatlama örneğini görüp yasanın yalnız yazın geçerli olduğunu da kabul eder.")),
18: on(dict(A="Saatlerin değiştiğini görür, değişimin her gün 50 dakika olduğunu hesaplamaz.", B="Doğru düzeni bulur ama 12 Mart'ın saatini 13 Mart'a yazar.", C="Saatlerin ileri kaydığını görmeyip 50 dakikayı çıkarır.")),
19: on(dict(A="Pazar ortamını görüp ayetteki tartı emrini kazanç artırmaya bağlar.", C="Cömertliği iyi bir davranış diye seçer, eksik tartmanın dengeyi bozduğunu atlar.", D="Evrendeki dengeyi görür, insana düşen sorumluluğu gözden kaçırır.")),
20: on(dict(B="Her iki fideye eşit verilen suyu değiştirilen etken sanır.", C="Bitkinin büyümesini toplum hayatına ait bir yasa sayar.", D="Değiştirilen etkenle ölçülen sonucu yer değiştirir, yasayı da yanlış seçer."),
  ilke="Canlıların büyümesi ve gelişmesi biyolojik yasalarla ilgilidir. Deneyde değiştirilen etken ile ölçülen sonuç ayrı ayrı belirlenir.", veri="Fidelerin türü, toprağı ve suyu aynı, ışığı farklıdır; sayılan şey yeşil yapraktır (15. günde 12'ye karşı 0).", sonuc="Değiştirilen ışık, ölçülen yeşil yaprak sayısı, yasa türü biyolojiktir."),
21: on(dict(B="Güneş ve ayın hareketini canlılara ait bir düzen sanır.", C="Toplumun durumunun değişmesini canlıların gelişmesiyle karıştırır.", D="Geçmiş toplumlara uygulanan yasayı, insanlardan söz ettiği için biyolojik sayar.")),
23: on(dict(A="Kaderi, yapılanların ahiretteki karşılığıyla karıştırır.", C="Tevekkül kavramını takdir kavramının yerine koyar.", D="Kaderi yalnız ömrün sona ereceği zaman olarak düşünür.")),
25: on(dict(A="Farklı olmayı üstün olmak diye yorumlar; ayette üstünlükten söz edilmez.", B="Ayetteki 'belgelerindendir' sözünü atlayıp farklılığı rastlantı sayar.", C="Çeşitliliği düzenin bozulması olarak yorumlar, ayetin tersini söyler."), veri="Ayet, dillerin ve renklerin farklı olmasını Allah'ın varlığının belgelerinden sayıyor; Mete'nin yorumu da çeşitliliği Allah'ın kudretine bağlıyor."),
27: on(dict(B="Ayetin doğrudan söylediği yargıyı söylenemez sanır; olumsuz kökü gözden kaçırır.", C="Bilimin yasaların değişmemesine dayandığını göremez.", D="Metnin ilk cümlesinde verilen bilgiyi, Allah'ın yasalarıyla ilgili sanır."),
  ilke="Allah'ın evrene koyduğu yasalar (sünnetullah) değişmez; insanların koyduğu kurallar değişebilir.", veri="Ayet, Allah'ın yasasında bir değişme bulunamayacağını bildiriyor.", sonuc="Allah'ın yasalarının insan kuralları gibi değiştirilebileceği söylenemez."),
28: on(dict(A="Kemer oranı artarken yaralı sayısının düştüğünü okuyamaz, iki değerin birlikte arttığını sanır.", B="900, 700, 520, 350 değerlerindeki düzenli azalmayı görmez.", C="Dinî kaza kavramını trafik kazası anlamıyla bir tutar.")),
29: on(dict(A="Hesaplanan ve gözlenen saatlerin aynı olmasının düzeni gösterdiğini fark etmez.", C="Farklı yıllardaki tutulmaların aynı hesaba uymasından bu sonuca varamaz.", D="Tutulma hesabının değişmeyen düzen sayesinde yapıldığını göremez.")),
30: on(dict(B="Kaderi insan hayatıyla sınırlar; 'her şey için bir ölçü' sözünü atlar.", C="Yasaları keşfetmeyi yasaları koymak sanır.", D="Ahzâb 62'deki 'değişme bulamazsın' ifadesinin tersini kabul eder.")),
32: on(dict(A="Ayetin yalnız ilk bölümünü okur, 'her şeyi bir ölçüye göre bitirdik' bölümünü atlar.", B="Dört ortamda dört ayrı bitki bulunduğunu karttan okuyamaz.", C="Ölçüyü Allah'ın değil insanların ihtiyacının belirlediğini düşünür."), veri="Kartlarda çöl, kutup, yağmur ormanı ve bataklık bitkilerinin her biri yaşadığı ortama uygun özelliktedir; ayet de her şeyin bir ölçüye göre bitirildiğini bildirir."),
33: on(dict(A="Farklı okullarda aynı sonucun çıkmasını yasanın değiştiğine kanıt sayar, II'ye D der.", C="Pusulanın manyetizmaya dayandığını bilmediği için III'e Y der.", D="Manyetizmayı fiziksel yasa saymadığı için I'e Y der.")),
34: on(dict(A="'Hayrı ve şerriyle' ifadesinin yalnız ilk bölümünü dikkate alır.", C="Takdire inanmayı tedbiri bırakmak diye yorumlar.", D="Hayrı insana, şerri kadere paylaştırır; hadis ikisini birlikte anar.")),
35: on(dict(A="Civciv hesabını doğru yapar, kuzular için kalan 21 gün yerine bir ay ekler.", B="129 günün geride kaldığını görmez, 1 Mart'a 150 gün ekler.", C="Yalnız kuzuların tarihini doğru bulur, tavuğun 21 gününü bir ay sayar.")),
36: on(dict(A="Yâsîn 33'teki ölü toprağın dirilmesiyle tohumu ilişkilendiremez.", C="III'te yalnız yasa türüne bakar, Rahmân 19-20'nin denizlerden söz ettiğini atlar.", D="Ayet ile olayın uyumunu denetlemez; IV'te kaynamayı biyolojik yasa sayar.")),
38: on(dict(B="Fidan dikiminden sonraki düşüşü görmez, değişimi rastlantı sayar.", C="2019'dan sonraki 3, 1, 1 değerlerini artış diye okur.", D="Kaderi insan çabasını gereksiz kılan bir bahane sayar.")),
39: on(dict(A="Şemada bulunmayan tarım bilgisini kendisi ekler, döngüyü daraltır.", C="Çürüyen yaprağın toprağa besin olduğunu gösteren adımı atlar.", D="Ayetteki 'yeryüzünü ölümünden sonra canlandırır' ifadesini toplumlarla karıştırır."), veri="Şemada dökülen yapraklar çürüyor, toprağa besin oluyor ve yeni bitki bu besinle büyüyor; ayet de yeryüzünün ölümünden sonra canlandırıldığını bildiriyor."),
40: on(dict(A="I'i doğru bulur, III'teki belirleme ve gerçekleşme ayrımını denetlemez.", B="II'de belirlemeye kaza, gerçekleşmeye kader dendiğini fark etmez.", D="II'deki yer değiştirmeyi görmez, I'deki doğru kullanımı da atlar."),
  ilke="Allah'ın bir şeyi önceden bilip belirlemesi kader, o şeyin zamanı gelince gerçekleşmesi kazadır.", veri="I ve III'te belirleme kader, gerçekleşme kaza olarak adlandırılmış; II'de iki kavram yer değiştirmiştir.", sonuc="Doğru kullanılan kartlar I ve III'tür."),
44: on(dict(A="1. satırdaki doğru işareti yanlış sanır; şerrin kader kapsamında olmadığını düşünür.", C="Kazanın tanımını bilmediği için 4. satırdaki doğru işareti değiştirir.", D="2 ve 3'ü bulur, kaderin hayrı da şerri de kapsadığını bilmediği için 1'i de ekler.")),
45: on(dict(A="İlk dördün ile son dördünü karıştırıp M'yi N'den önce yazar.", B="Hilalden hemen sonra dolunayın geldiğini sanır.", C="Yarım ayın hilalden önce göründüğünü düşünür.")),
48: on(dict(B="Yağmurun inmesini yasa, suyun döngüsünü gerçekleşme sayar; son iki kavramı değiştirir.", C="Belirlemeyi yasa, yasaları takdir diye adlandırır.", D="Belirleme ile gerçekleşmeyi karıştırır; kader ve kazayı yer değiştirir.")),
8: dict(karar="yenile", kurgu="KG10", baglam_alani="halk konferansı soru-cevap", neden="3, 26 ve 31 ile aynı '?' kutulu kavram şeması", gorsel=None, uyaran="metin",
  kok="Bir konferansta dinleyicilerden Emin Bey, “Kaza dediğimiz şey, insanın başına gelen kötü olaylardır; trafik kazası da iş kazası da budur.” dedi. Konuşmacı, bu tanımın kaza kavramının dinî anlamına uymadığını tek bir örnekle göstermek istedi.\n\n**Konuşmacının vereceği en uygun örnek aşağıdakilerden hangisidir?**",
  **sec("C", "Sağlıklı bir bebeğin, takdir edilen günde dünyaya gelmesi", [
    ("Yağmurlu bir gecede iki aracın kavşakta çarpışması", "Trafik kazasını seçer; bu örnek Emin Bey'in tanımını çürütmez, destekler."),
    ("Bir işçinin kaygan zeminde düşüp ayağını kırması", "İş kazasını seçer; kötü olay olduğu için yanlış tanıma uyar."),
    ("Kar yağışı yüzünden bir köyün yolunun kapanması", "Doğa olayı olmasını yeterli görür, örneğin yine olumsuz bir olay olduğunu fark etmez.")]),
  ilke="Kaza, Allah'ın takdir ettiği şeylerin zamanı gelince gerçekleşmesidir; hayır da şer de bu kapsamdadır. Bir tanımı çürüten örnek, tanıma uymayan örnektir.",
  veri="Emin Bey kazayı 'kötü olay' diye tanımlıyor. Çarpışma, düşme ve yolun kapanması kötü olaylardır ve bu tanıma uyar.", sonuc="Bebeğin doğumu kötü bir olay değildir ama takdir edilenin gerçekleşmesidir; tanımı çürüten örnek budur."),
11: dict(karar="yenile", kurgu="KG15", baglam_alani="sözlük maddesi", neden="8 ve 26 ile aynı şema; tanım ezberi",
  kok="Merve, kitabında okuduğu “kaza” sözcüğünün anlamını bulmak için sözlüğe bakınca dört ayrı anlamla karşılaştı.\n\n**Sözcük, aşağıdaki cümlelerin hangisinde sözlükteki 4. anlamıyla kullanılmıştır?**",
  **sec("A", "Mümin, hayatındaki her olayı Allah'ın kaza ve kaderi olarak görür.", [
    ("Sisli havada meydana gelen kaza nedeniyle yol iki saat kapalı kaldı.", "En sık duyduğu trafik kazası anlamını seçer; bu, 1. anlamdır."),
    ("Dedem, Osmanlı döneminde bu kazanın yöneticisi olarak görev yapmış.", "Sözcüğün burada bir yönetim birimini, 2. anlamı bildirdiğini fark etmez."),
    ("Uyuyakaldığı için kılamadığı sabah namazını öğleden önce kaza etti.", "İbadetle ilgili olduğu için 4. anlam sanır; burada 3. anlam vardır.")]),
  ilke="Bir sözcüğün hangi anlamda kullanıldığı cümledeki öteki sözcüklerden anlaşılır.", veri="Sözlükteki 4. anlam: Allah'ın takdir ettiği şeylerin zamanı gelince gerçekleşmesi. B'de çarpışma, C'de ilçe, D'de sonradan yapılan ibadet anlatılıyor.", sonuc="Kader kavramıyla birlikte, dinî inanç anlamında kullanılan cümle A'dadır.",
  uyaran="belge", gorsel_islev="Öğrenci 4. anlamın ne olduğunu yalnız sözlük sayfasından öğrenir.",
  g=lambda y: defter(y, "kaza (isim, Arapça)", ["1. İstenmeden ortaya çıkan, can ya da mal zararına yol açan kötü olay.", "2. eskimiş  İlçe.", "3. din b.  Zamanında yapılmayan ibadeti sonradan yerine getirme.", "4. din b.  Allah'ın takdir ettiği şeylerin zamanı gelince gerçekleşmesi."])),
13: dict(karar="yenile", kurgu="KG3", baglam_alani="kasaba pazarının tarihi", neden="grafik okuyup yasa adını yazma işi 1, 15 ve 20'de de var",
  kok="Yerel tarih kulübü, bir kasaba pazarının geçmişini arşiv belgelerinden çıkarıp zaman çizelgesine yazdı. Belgelere göre bu yıllar arasında kasabanın nüfusu ve yolları neredeyse hiç değişmemiştir.\n\n**Bu çizelge, toplumsal yasalarla ilgili aşağıdaki sonuçlardan hangisini destekler?**",
  **sec("C", "Güven korunduğunda toplum hayatı canlanır, güven yitirildiğinde zayıflar.", [
    ("Bir toplumun ticareti, yıllar geçtikçe kendiliğinden gelişir ve büyür.", "Yalnız ilk ve son yıla bakar, aradaki gerilemeyi görmez."),
    ("Bir pazarın canlılığını, o yerde yaşayan insanların sayısı belirler.", "Nüfusun değişmediği bilgisini atlayıp kendi tahminini ekler."),
    ("Toplumların gerilemesi, bozulan işlerin düzeltilmesiyle önlenemez.", "1912'de alınan karardan sonra pazarın canlandığını okumaz.")]),
  ilke="Toplumsal yasalar, toplumların yükselme ve gerilemesindeki düzenliliklerdir; insanların davranışı sonucu etkiler.", veri="Dürüst tartı → canlı pazar; hileli tartı → pazar boşalıyor; denetim ve dürüst tartı → pazar yeniden canlanıyor. Nüfus ve yollar aynı.", sonuc="Değişen tek şey güvendir; çizelge güven ile toplum hayatının canlılığı arasındaki bağı gösterir.",
  uyaran="zaman çizelgesi", gorsel_islev="Pazarın yıllara göre durumu ve nedenleri yalnız çizelgededir.",
  g=lambda y: zaman(y, "KASABA PAZARININ GEÇMİŞİ", [("1890", "Esnaf tartıda dürüst. Çevre köylerden 60 tezgâh geliyor."), ("1905", "Hileli tartılar yayılıyor. Tezgâh sayısı 14'e düşüyor."), ("1912", "Esnaf birleşip tartıları denetlemeye karar veriyor."), ("1920", "Tartılar yeniden dürüst. Tezgâh sayısı 57.")])),
14: dict(karar="yenile", kurgu="KG9", baglam_alani="hava durumu iddiası", neden="10, 25 ve 47 ile aynı 'dört öğrencinin görüşü' kartı", gorsel=None, uyaran="metin",
  kok="Selin'in komşusu, “Bizim kasabada salı günleri hep yağmur yağar; bu, evrendeki yasalardan biridir.” diyor. Selin, bu sözün bir yasayı mı yoksa rastlantıyı mı anlattığını anlamak istiyor.\n\n**Selin'in bunun için incelemesi gereken en uygun kayıt aşağıdakilerden hangisidir?**",
  **sec("B", "Kasabanın son otuz yıldaki yağışlı günlerini gösteren çizelge", [
    ("Komşusunun son üç salı gününe ait hava durumu notları", "Birkaç örneği yeterli görür; üç günlük tekrar rastlantı olabilir."),
    ("Kasabada bu söze inanan insanların oranını gösteren anket", "Çok kişinin inanmasını, bir şeyin yasa olmasının kanıtı sayar."),
    ("Kasabanın gelecek salı gününe ait hava durumu tahmini", "Tek bir günün doğru çıkmasıyla düzenin kanıtlanacağını düşünür.")]),
  ilke="Allah'ın evrene koyduğu yasalar süreklidir ve değişmez; bir olayın yasaya bağlı olduğu, uzun süre ve hep aynı biçimde tekrar etmesinden anlaşılır.", veri="Üç salı, bir anket ya da tek günlük tahmin süreklilik göstermez; otuz yıllık çizelge bütün salı günlerini karşılaştırmayı sağlar.", sonuc="Gerekli kayıt, son otuz yılın yağış çizelgesidir."),
16: dict(karar="yenile", kurgu="KG4", baglam_alani="münazara hazırlık notu", neden="OYSS 14 ile aynı not ve aynı hatalı cümle", belge=None,
  kok="Münazaraya hazırlanan Defne, kaderin kapsamıyla ilgili düşüncesini dört adımda yazdı. Her adım bir öncekinden çıkarılmıştır.\n\n**Defne'nin akıl yürütmesindeki ilk hata hangi adımdadır?**",
  **sec("C", "3. adım", [
    ("1. adım", "Ölçü sözcüğünün yalnız eşyanın boyutunu anlattığını düşünür, ayete dayanan adımı hatalı sayar."),
    ("2. adım", "Belirlemenin kaza olduğunu sanır; oysa belirleme kaderdir ve adım doğrudur."),
    ("4. adım", "Yanlış sonucu görür ama onu doğuran daraltmanın bir önceki adımda yapıldığını fark etmez.")]),
  ilke="Kader, evrendeki her şeyi kapsar. İlk hatayı bulmak için her adım kendinden öncekiyle karşılaştırılır.", veri="1. adım Kamer 49'a uygundur, 2. adım kaderin tanımıdır. 3. adımda 'her şey' sözü 'yalnız insanlar' diye daraltılıyor; 4. adım bu yanlışın sonucudur.", sonuc="İlk hata 3. adımdadır.",
  uyaran="şema", gorsel_islev="Akıl yürütmenin adımları yalnız şemada verilir.",
  g=lambda y: svgyaz(y, C.akis(["Her şey bir ölçüye göre yaratılmıştır (Kamer 49).", "Bu ölçüyü Allah belirler; buna kader denir.", "Öyleyse kader yalnız insanların hayatını kapsar.", "Bu yüzden yıldızların hareketi kaderin dışındadır."], numara=True))),
17: dict(karar="yenile", kurgu="KG14", baglam_alani="orman parkı levhaları", neden="2, 9 ve 37 ile aynı olay-yasa eşleştirmesi",
  kok="Bir orman parkının yönetimi, ziyaretçiler için dört uyarı levhası hazırladı. Levhalardaki uyarıların her biri, evrendeki bir yasanın bilinmesine dayanmaktadır.\n\n**Hangi levhalardaki uyarılar biyolojik yasalara dayanır?**",
  **sec("A", "I ve II", [
    ("I ve III", "III'te yol ve ziyaretçi geçtiği için suyun donmasını canlılara ait bir düzen sanır."),
    ("II ve IV", "I'deki kuluçka süresini gözden kaçırır, gölgenin uzamasını canlılara bağlar."),
    ("III ve IV", "Biyolojik ve fiziksel yasaları tam tersine yerleştirir.")]),
  ilke="Canlıların doğması, büyümesi ve yaşayışıyla ilgili düzen biyolojik; madde ve gök cisimleriyle ilgili düzen fiziksel yasadır.", veri="I: kuşların kuluçkası, II: ayının kış uykusu canlılarla ilgilidir. III: suyun donması, IV: güneşin batışı madde ve gök cisimleriyle ilgilidir.", sonuc="Biyolojik yasalara dayanan levhalar I ve II'dir.",
  uyaran="belge", gorsel_islev="Uyarıların hangi düzene dayandığı yalnız levhalardan okunur.",
  g=lambda y: levha(y, [("I", "Kuşlar nisan ve mayısta kuluçkaya yatar. Bu aylarda yuvalara yaklaşmayınız."), ("II", "Ayılar mart ayında kış uykusundan uyanır. Patikadan ayrılmayınız."), ("III", "Sıcaklık 0 °C'nin altına inince yoldaki su donar. Dikkatli yürüyünüz."), ("IV", "Güneş kasımda erken batar. Dönüşe en geç 15.30'da başlayınız.")])),
24: dict(karar="yenile", kurgu="KG2", baglam_alani="güneş saati müzesi", neden="16 ve 41 ile aynı kader-kaza tanım kartları",
  kok="Bir müzede, aynı avluda farklı dönemlerde kurulmuş üç güneş saati sergileniyor. Görevli, saatlerin ölçümlerini tabloya yazıp ziyaretçilerle paylaştı.\nI. Zaman içinde saatin yapıldığı malzeme değişmiştir.\nII. Gölgenin öğle vaktindeki yönü ve boyu aynı kalmıştır.\nIII. İnsanlar yeni saatler yaptıkça Güneş'in hareketiyle ilgili yasa da değişmiştir.\n\n**Tabloya göre bu yargılardan hangileri doğrudur?**",
  **sec("B", "I ve II", [
    ("Yalnız I", "Yalnız malzeme sütununu okur, gölge sütunlarının hiç değişmediğini atlar."),
    ("I ve III", "İnsan yapımı aracın değişmesini yasanın değişmesi sanır."),
    ("I, II ve III", "Değişmeyen gölgeyi görür ama III'ün bununla çeliştiğini fark etmez.")]),
  ilke="İnsanların yaptığı araçlar değişir; Allah'ın evrene koyduğu fiziksel yasalar değişmez.", veri="Malzeme taş, pirinç ve çelik olarak değişiyor. 21 Haziran öğle vaktinde gölge her dönemde kuzeye düşüyor ve 32 cm ölçülüyor.", sonuc="I ve II doğrudur. Gölge aynı kaldığına göre yasa değişmemiştir; III yanlıştır.",
  uyaran="tablo", gorsel_islev="Neyin değişip neyin aynı kaldığı yalnız tablodan anlaşılır.",
  g=lambda y: tb(y, "Üç güneş saati (aynı boyda çubuk, 21 Haziran, öğle vakti)", ["Yapıldığı yıl", "Malzeme", "Gölgenin yönü", "Gölgenin boyu"], [["1580", "Taş", "Kuzey", "32 cm"], ["1790", "Pirinç", "Kuzey", "32 cm"], ["2015", "Çelik", "Kuzey", "32 cm"]], [1, 1, 1.1, 1.1])),
26: dict(karar="yenile", kurgu="KG6", baglam_alani="ağaç kesiti", neden="3, 8 ve 31 ile aynı '?' kutulu kavram şeması",
  kok="Fırtınada devrilen bir çam, 2024 yılının sonunda kesildi. Orman mühendisi, çamların gövdesinde her yıl bir halka oluştuğunu, bu düzenin bütün çamlarda aynı olduğunu söyleyip kesiti öğrencilere gösterdi.\n\n**Kesitteki halkalara göre ağacın büyümeye başladığı yıl ve bu hesabın dayandığı yasa türü aşağıdakilerin hangisinde verilmiştir?**",
  **sec("D", "2006 · Biyolojik yasa", [
    ("2006 · Toplumsal yasa", "Yılı doğru hesaplar, ormanı bir topluluk saydığı için yasa türünü karıştırır."),
    ("2018 · Biyolojik yasa", "Saydığı 18 halkayı doğrudan 2018 yılı olarak yazar, çıkarma yapmaz."),
    ("2018 · Fiziksel yasa", "Halka sayısını yıl sanır, canlının büyümesini de madde değişimi sayar.")]),
  ilke="Canlıların her yıl aynı düzende büyümesi biyolojik yasadır; düzen değişmediği için geçmiş hesaplanabilir.", veri="Kesitte 18 halka vardır; her halka bir yıldır. 2024 yılının halkası da oluşmuştur: ilk halka 2007'de tamamlanır, ağaç 2006 sonunda büyümeye başlar (2024 − 18 = 2006).", sonuc="Ağaç 2006'da büyümeye başlamıştır; hesap biyolojik yasaya dayanır.",
  uyaran="şekil", gorsel_islev="Ağacın yaşı yalnız kesitteki halkalar sayılarak bulunur.", g=lambda y: halka(y, 18)),
31: dict(karar="yenile", kurgu="KG18", baglam_alani="bilim tarihi sergisi", neden="3, 8 ve 26 ile aynı '?' kutulu kavram şeması", gorsel=None, uyaran="metin",
  kok="Bir bilim tarihi sergisini gezen Ali, “İnsanlar keşfetmeden önce de evrendeki yasalar işliyordu.” düşüncesini yer çekimi üzerinden kanıtlamak istiyor.\n\n**Ali'nin düşüncesini en iyi destekleyen sergi bilgisi aşağıdakilerden hangisidir?**",
  **sec("A", "Yer çekimi yasası yazılmadan çok önceki bir gezi notunda ağaçtan düşen meyvelerin anlatılması", [
    ("Yer çekimi yasasını açıklayan kitabın kısa sürede başka dillere çevrilip okunması", "Yasanın kitapta anlatılmasını, yasanın işlemeye başlaması sanır."),
    ("Bilim insanlarının yer çekimini günümüzde daha duyarlı araçlarla ölçebilmesi", "Ölçümün gelişmesini kanıt sayar; bu bilgi keşiften sonrasını anlatır."),
    ("Yer çekimi konusunun bugün bütün okullarda fen bilimleri dersinde anlatılması", "Yasanın bilinmesi ile yasanın işlemesini aynı şey olarak görür.")]),
  ilke="Yasaları Allah koymuştur, insanlar onları keşfeder. Bunun kanıtı, keşiften önceki bir zamanda da aynı olayın görülmesidir.", veri="Kitap, duyarlı ölçüm ve ders keşiften sonraki döneme aittir. Gezi notu ise yasa yazılmadan önce de meyvelerin yere düştüğünü gösterir.", sonuc="Düşünceyi destekleyen bilgi gezi notudur."),
37: dict(karar="yenile", kurgu="KG7", baglam_alani="kapsam şeması", neden="17 ve 43 ile aynı iki sütunlu eşleştirme, tanım ezberi",
  kok="Kerem; kader, sünnetullah ve toplumsal yasalar arasındaki ilişkiyi iç içe üç daireyle göstermek istiyor. Kapsamı geniş olan kavram dışta, onun bir bölümü olan kavram içte yer alacak.\n\n**Kerem'in dairelere yazması gereken kavramlar aşağıdakilerin hangisinde doğru verilmiştir?**",
  **sec("C", "1: Kader · 2: Sünnetullah · 3: Toplumsal yasalar", [
    ("1: Toplumsal yasalar · 2: Sünnetullah · 3: Kader", "Kapsamı en geniş kavramı en küçük daireye yazar, sıralamayı ters kurar."),
    ("1: Sünnetullah · 2: Kader · 3: Toplumsal yasalar", "Kaderi yalnız yasalardan biri sayar; oysa yasalar da takdir edilmiştir."),
    ("1: Kader · 2: Toplumsal yasalar · 3: Sünnetullah", "Sünnetullahı toplumsal yasaların bir türü sanır; ilişki bunun tersidir.")]),
  ilke="Kader, Allah'ın her şeyi bilip belirlemesidir; evrene koyduğu yasalar (sünnetullah) bu takdirin, toplumsal yasalar da sünnetullahın bir bölümüdür.", veri="En dıştaki 1 numaralı daire her şeyi, 2 numaralı daire bütün yasaları, 3 numaralı daire tek bir yasa türünü göstermelidir.", sonuc="Sıralama kader, sünnetullah, toplumsal yasalar olur.",
  uyaran="şekil", gorsel_islev="Hangi numaranın dışta, hangisinin içte olduğu yalnız şekilden görülür.", g=lambda y: icice(y, "123")),
41: dict(karar="yenile", kurgu="KG8", baglam_alani="kaynak fişi seçimi", neden="16, 24 ve 40 ile aynı doğru/yanlış tanım kartı",
  kok="Bir dergiye yazı hazırlayan Zeynep, girişe koyacağı metni kaynak fişlerinden seçecek. Metin bir ayet olmalı, varlıkların belli bir ölçüyle var edildiğini anlatmalı ve toplumlardan söz etmemelidir.\n\n**Zeynep'in seçmesi gereken fiş aşağıdakilerden hangisidir?**",
  **sec("C", "M fişi", [
    ("K fişi", "Kaderle ilgili olduğu için seçer, metnin ayet değil hadis olduğunu kaynağından okumaz."),
    ("L fişi", "Ayet olmasını yeterli bulur; metin toplumların durumundan söz eder."),
    ("N fişi", "Yaratılışı anlattığı için seçer; metinde ölçü değil çeşitlilik vurgulanır.")]),
  ilke="Birden çok ölçüt varsa seçilen kaynak hepsini birlikte sağlamalıdır.", veri="K: hadis. L: ayet ama konusu toplum. M: ayet ve 'belli bir ölçüye göre indiririz' ifadesi var. N: ayet ama konusu dil ve renklerin farklılığı.", sonuc="Üç ölçütü de sağlayan fiş M'dir.",
  uyaran="belge", gorsel_islev="Metinlerin türü ve konusu yalnız fişlerden okunur.",
  g=lambda y: svgyaz(y, C.kartlar([("K", AYET.ACIZLIK), ("L", AYET.RAD11), ("M", AYET.HICR21), ("N", AYET.RUM22)]))),
42: dict(karar="yenile", kurgu="KG7", baglam_alani="bahçe günlüğü", neden="23 ile aynı bilme-belirleme-yaratma sıralaması",
  kok="Esma, 10 Nisan günü dedesinin bahçesindeki üç olayı günlüğüne bir zaman çizgisiyle yazdı.\n\n**Bu olaylar, kader ve kaza kavramları bakımından aşağıdakilerin hangisinde doğru açıklanmıştır?**",
  **sec("A", "Üçü de kaderin kapsamındadır; ilk ikisi kaza olarak gerçekleşmiştir.", [
    ("Üçü de kaderin kapsamındadır; üçü de kaza olarak gerçekleşmiştir.", "Kayısıların olgunlaşmasının henüz gerçekleşmediğini çizgiden okumaz."),
    ("İlk ikisi kaderin kapsamındadır; üçüncüsü henüz takdir edilmemiştir.", "Kaderi olup bitenlerle sınırlar; gelecekteki olayların da bilindiğini atlar."),
    ("Üçüncüsü kaderin kapsamındadır; ilk ikisi yalnız kazadır.", "Olay gerçekleşince kader kapsamından çıktığını düşünür.")]),
  ilke="Kader, olmuş ve olacak her şeyin ezelde bilinip belirlenmesidir; kaza, belirlenenin zamanı gelince gerçekleşmesidir.", veri="Çizgide 10 Nisan bugündür: dolu yağmış ve kuzu doğmuştur; kayısıların olgunlaşması ileri bir tarihtedir.", sonuc="Üç olay da kader kapsamındadır; gerçekleşmiş olan ilk iki olay aynı zamanda kazadır.",
  uyaran="zaman çizelgesi", gorsel_islev="Hangi olayın gerçekleştiği yalnız zaman çizgisinden anlaşılır.",
  g=lambda y: zaman(y, "ESMA'NIN BAHÇE GÜNLÜĞÜ", [("7 Nisan", "Dolu yağdı."), ("10 Nisan (bugün)", "Sabah kuzu doğdu."), ("Haziran sonu", "Kayısılar olgunlaşacak.")])),
46: dict(karar="yenile", kurgu="KG15", baglam_alani="leylek gözlem kaydı", neden="yalnız saat farkı hesabı; öğrenme çıktısıyla ilgisi zayıf", tablo=None,
  kok="Bir köyün gönüllüleri, ayağına halka takılan bir leyleğin köye geliş ve ayrılış günlerini dört yıl boyunca kaydetti. Leyleğin yuvasının bulunduğu direk onarılacak; onarım, leylek köyde yokken ve gelişine en yakın dönemde yapılacak.\n\n**Onarım için en uygun zaman ve bu kararın dayandığı düzen aşağıdakilerin hangisinde birlikte verilmiştir?**",
  **sec("B", "Mart ayının ilk günleri · Biyolojik yasalar", [
    ("Mart ayının son günleri · Biyolojik yasalar", "Dört yılda da leyleğin mart ortasında geldiğini görmez; bu tarihte yuva doludur."),
    ("Mart ayının ilk günleri · Toplumsal yasalar", "Zamanı doğru bulur, köylülerin birlikte çalışmasına bakıp yasa türünü yanlış seçer."),
    ("Ağustos ayının ilk günleri · Biyolojik yasalar", "Ayrılış sütununu yanlış okur; leylek ağustos sonuna kadar köydedir.")]),
  ilke="Göç, canlıların yaşayışına ait değişmeyen bir düzendir (biyolojik yasa); bu düzen bilindiği için plan yapılabilir.", veri="Geliş: 11-14 Mart; ayrılış: 24-27 Ağustos. Leylek köyde değilken gelişine en yakın dönem mart başıdır.", sonuc="Onarım mart ayının ilk günlerinde yapılmalıdır; karar biyolojik yasaya dayanır.",
  uyaran="tablo", gorsel_islev="Leyleğin geliş ve ayrılış günleri yalnız gözlem kaydındadır.",
  g=lambda y: tb(y, "Halkalı leylek gözlem kaydı", ["Yıl", "Köye gelişi", "Köyden ayrılışı"], [["2021", "12 Mart", "26 Ağustos"], ["2022", "14 Mart", "25 Ağustos"], ["2023", "11 Mart", "27 Ağustos"], ["2024", "13 Mart", "24 Ağustos"]], [.7, 1, 1], C.KOYU)),
47: dict(karar="yenile", kurgu="KG12", baglam_alani="gök modeli düzeneği", neden="10, 14 ve 25 ile aynı görüş kartı; iki şıkkı kendiliğinden eleniyor", gorsel=None, uyaran="metin",
  kok="Bir bilim merkezinde, Güneş'in çevresindeki gezegenleri gösteren kollu bir düzenek vardır. Kol çevrilince küreler belirli yollarda, hep aynı hızla döner. Rehber, “Bu düzenek ‘Güneş ve ayın hareketleri bir hesaba göredir.’ (Rahmân suresi, 5. ayet) ayetini anlamamıza yardım eder. Ama her model bir yönüyle eksik kalır.” dedi.\n\n**Bu düzeneğin gösteremeyeceği yön aşağıdakilerden hangisidir?**",
  **sec("A", "Allah'ın ilminin ve kudretinin sınırsız oluşu", [
    ("Gök cisimlerinin belirli yollar izlemesi", "Kürelerin belirli yollarda döndüğü bilgisini metinden okumaz."),
    ("Gök cisimlerinin hareketindeki düzenlilik", "Kürelerin hep aynı hızla dönmesinin düzeni gösterdiğini fark etmez."),
    ("Bir gök cisminin ötekinin çevresinde dolanması", "Düzenekteki kürelerin Güneş'in çevresinde döndüğünü gözden kaçırır.")]),
  ilke="Model, gerçeğin bazı yönlerini gösterir; Allah'ın ilmi ve kudreti hiçbir insan yapımı araçla tam olarak anlatılamaz.", veri="Düzenekte belirli yollar, düzenli hız ve dolanma hareketi vardır. Kolu insan çevirir ve düzenek sınırlı sayıda parçadan oluşur.", sonuc="Düzeneğin gösteremeyeceği yön Allah'ın ilim ve kudretinin sınırsızlığıdır.",
  istem="A museum table display: a hand-cranked brass orrery. One large smooth yellow sphere in the centre, four smaller spheres of different sizes and colours (grey, orange, blue, red) on thin curved brass arms at different distances, each arm on its own circular track. A small wooden crank handle on the right side of the round wooden base. Seen from slightly above, plain light background. No people, no hands, no writing, no numbers, no labels, no zodiac symbols."),
50: dict(karar="yenile", kurgu="KG17", baglam_alani="elma bahçesi", neden="1 ile aynı aylık çizgi grafik okuma",
  kok="Bir elma bahçesinde yaşananlar, neden-sonuç sırasıyla bir şemaya yazıldı; bir halka boş bırakıldı. Bahçe sahibi, şemayı “Biz her şeyi bir ölçüye göre yaratmışızdır.” (Kamer suresi, 49. ayet) ifadesiyle birlikte yorumladı.\n\n**Boş halkaya yazılacak olay ve bahçe sahibinin varacağı sonuç aşağıdakilerin hangisinde birlikte doğru verilmiştir?**",
  **sec("C", "Çiçekler yeterince tozlaşmaz · Canlılar birbirine bağlı bir ölçü içindedir.", [
    ("Çiçekler yeterince tozlaşmaz · Canlıların yaşayışında bir düzen yoktur.", "Halkayı doğru bulur, zincirin düzenli işlediğini görmeyip ters sonuca varır."),
    ("Ağaçlar daha çok çiçek açar · Canlılar birbirine bağlı bir ölçü içindedir.", "Sonucu doğru yazar ama çok çiçek, sonraki halkadaki ürün azalmasını açıklamaz."),
    ("Elmaların fiyatı pazarda artar · İnsan ölçüyü dilediği gibi değiştirir.", "Hasattan sonra olacak bir olayı araya koyar, ölçüyü insanın belirlediğini sanır.")]),
  ilke="Allah canlıları birbirine bağlı bir ölçü ve denge içinde yaratmıştır; zincirin bir halkası bozulunca sonrakiler de etkilenir.", veri="İlaç → arılar azalır → ? → elma hasadı düşer. Arıların azalmasını hasadın düşmesine bağlayan olay tozlaşmanın azalmasıdır.", sonuc="Boş halka tozlaşmanın azalması, varılacak sonuç canlılar arasındaki ölçü ve bağdır.",
  uyaran="şema", gorsel_islev="Boş halkadan önceki ve sonraki olaylar yalnız şemadadır.",
  g=lambda y: svgyaz(y, C.akis(["Bahçeye yanlış zamanda böcek ilacı sıkılır.", "Arıların sayısı azalır.", "?", "Elma hasadı yarıya düşer."]))),
}
O = {
1: on(kurgu="KG1", parts=[
  ("Tablodaki boşlukları kader ve kazanın dinî anlamlarıyla doldurunuz.", "Kader: Allah'ın olmuş ve olacak her şeyi ezelde bilip zamanını, yerini ve özelliklerini belirlemesi. Kaza: Takdir edilenlerin zamanı gelince gerçekleşmesi.", 8, (4, "Kavramlardan yalnız birini doğru tanımlayan ya da iki tanımı yer değiştirerek yazan cevap 4 puan alır.")),
  ("Bir dağa 5 Ocak'ta kar yağması örneğinde kader ve kazanın hangi yönleri gösterdiğini açıklayınız.", "Allah'ın karın ne zaman, nereye ve ne kadar yağacağını ezelde bilip belirlemesi kader; karın 5 Ocak'ta yağması kazadır.", 6, (3, "Yalnız karın yağmasının kaza olduğunu ya da yalnız belirlemenin kader olduğunu yazan cevap 3 puan alır."))]),
2: dict(karar="yenile", kurgu="KG5", baglam_alani="fantastik öykü sayfası", neden="T3 ile aynı '?' kutulu kavram şeması",
  kok="Mina, okul dergisi için “Yasasız Bir Gün” adlı bir öykü yazdı. Öykünün ilk sayfasında, o gün evrendeki yasalar her saat değişmektedir.",
  parts=[
  ("Öyküdeki bir fiziksel yasa ve bir biyolojik yasa değişikliğini yazınız.", "Fiziksel: ateşteki suyun donması ya da topun yukarı düşmesi. Biyolojik: fasulyeden kedi çıkması.", 6, (3, "İki yasa türünden yalnız birine uygun örneği yazan cevap 3 puan alır.")),
  ("Öyküdeki ninenin kahvaltı hazırlamaktan vazgeçmesinin nedenini, yasaların değişmesiyle ilişkilendirerek açıklayınız.", "Ateşin suyu ısıtacağına güvenemez. Yasalar sürekli değiştiği için yaptığı işin sonucunu bilemez ve plan yapamaz.", 6, (3, "\"Su dondu\" gibi yalnız öykü olayını yazıp plan yapamama ya da güvenememe sonucuna bağlamayan cevap 3 puan alır.")),
  ("“Şüphesiz Biz her şeyi bir ölçüye göre yaratmışızdır.” (Kamer suresi, 49. ayet) ayetinin bu öyküdeki dünyayla neden bağdaşmadığını bir cümleyle açıklayınız.", "Ayet her şeyin bir ölçü ve düzen içinde yaratıldığını bildirir; öyküdeki dünyada ise ölçü ve düzen yoktur.", 4, (2, "Ayetin ölçüden söz ettiğini yazıp öyküdeki düzensizlikle karşılaştırmayan cevap 2 puan alır."))],
  uyaran="belge", gorsel_islev="Hangi yasaların değiştiği yalnız öykü sayfasındadır.",
  g=lambda y: defter(y, "Yasasız Bir Gün", ["Ninem çaydanlığı ateşe koydu, su kaynayacağına dondu.", "Dün ektiğimiz fasulyeden bu sabah bir kedi çıktı.", "Kardeşimin attığı top yukarı düştü ve bir daha inmedi.", "Ninem “Bugün kahvaltı hazırlamayacağım, hiçbir şeye güvenemiyorum.” dedi."])),
3: on(kurgu="KG4", parts=[
  ("Ali'nin cümlesindeki kavram yanılgısını belirtiniz.", "Kazayı günlük dildeki \"kötü olay\" anlamıyla sınırlamıştır. Dinî anlamda kaza, takdir edilen her şeyin zamanı gelince gerçekleşmesidir.", 5, (2, "\"Kaza kötü olay demek değildir\" yazıp dinî anlamını belirtmeyen cevap 2 puan alır.")),
  ("Ali'nin cümlesini, hayrı ve şerri kapsayacak biçimde düzelterek yeniden yazınız.", "Kaza, Allah'ın takdir ettiği hayır ve şer her şeyin zamanı gelince gerçekleşmesidir.", 5, (3, "Kazayı \"gerçekleşme\" diye tanımlayıp hayır ve şerri belirtmeyen cevap 3 puan alır."))]),
4: dict(karar="yenile", kurgu="KG15", baglam_alani="kuyruklu yıldız gözlemi", neden="T1 ile aynı gün uzunluğu grafiği",
  kok="Gökbilim kulübü, Halley kuyruklu yıldızının Dünya'dan görüldüğü yılları panoya yazdı. Tabloda 2061 yılı da yer almaktadır.",
  parts=[
  ("Kuyruklu yıldızın 1910 ile 1986 ve 1986 ile 2061 yıllarındaki görünmeleri arasında kaçar yıl olduğunu hesaplayınız.", "1986 − 1910 = 76 yıl; 2061 − 1986 = 75 yıl.", 4, (2, "İki aralıktan yalnız birini doğru hesaplayan cevap 2 puan alır.")),
  ("Henüz yaşanmamış 2061 yılının tabloya nasıl yazılabildiğini, yasa türünü de belirterek açıklayınız.", "Gök cisimleri değişmeyen fiziksel yasalara göre hareket eder. Kuyruklu yıldız yaklaşık 75-76 yılda bir göründüğü için sonraki yıl önceden hesaplanabilir.", 6, (3, "Yalnız fiziksel yasa olduğunu ya da yalnız yaklaşık 76 yılda bir göründüğünü yazan cevap 3 puan alır.")),
  ("Kulüpten bir öğrenci “Kader yalnız insanlarla ilgilidir, gök cisimleriyle ilgisi yoktur.” diyor. Bu görüşün doğru olup olmadığını gerekçesiyle değerlendiriniz.", "Doğru değildir. Kader, Allah'ın evrendeki her şeyi bilip belirlemesidir; gök cisimlerinin hareketi de bu ölçünün içindedir (Rahmân 5: \"Güneş ve ayın hareketleri bir hesaba göredir.\").", 5, (2, "\"Doğru değildir\" deyip kaderin her şeyi kapsadığını belirtmeyen cevap 2 puan alır."))],
  uyaran="tablo", gorsel_islev="Görünme yılları yalnız panodaki tablodadır.",
  g=lambda y: tb(y, "Halley kuyruklu yıldızı", ["Görüldüğü yıl", "Not"], [["1910", "Fotoğrafı ilk kez çekildi."], ["1986", "Uzay aracıyla yakından incelendi."], ["2061", "Yeniden görülmesi bekleniyor."]], [1, 2])),
5: on(kurgu="KG14", parts=[
  ("Zehra'nın listesindeki olayları tabloda ilgili yasa türünün altına yerleştiriniz.", "Fiziksel: mıknatısın demiri çekmesi, Ay'ın evreleri. Biyolojik: kelebeğin tırtıldan çıkması, yaraların iyileşmesi. Toplumsal: adaletsiz toplumların çözülmesi, dayanışan köyün kalkınması.", 12, (6, "Doğru yerleştirilen her olay 2 puandır; üç olayı doğru yerleştiren cevap 6 puan alır.")),
  ("Olayları ayırırken kullandığınız ölçütü bir cümleyle yazınız.", "Olayın maddeyle ve gök cisimleriyle mi, canlıların yaşamıyla mı, yoksa toplumların hayatıyla mı ilgili olduğuna baktım.", 3, (1, "Yalnız bir yasa türünün ölçütünü yazan cevap 1 puan alır."))]),
6: on(kurgu="KG4", parts=[
  ("Kaan'ın tablosunda yasa türü yanlış yazılan satırların numaralarını belirleyiniz.", "2 ve 4.", 4, (2, "Yanlış satırlardan yalnız birini bulan cevap 2 puan alır.")),
  ("Bu iki satırı düzelterek her birinin nedenini açıklayınız.", "2: Biyolojik; tohumun filizlenmesi bir canlının gelişmesidir. 4: Fiziksel; genleşme maddenin ısıyla değişmesidir.", 6, (3, "Bir satırı nedeniyle düzelten ya da iki satırın yalnız yasa türünü düzeltip neden yazmayan cevap 3 puan alır."))]),
7: on(kurgu="KG15", parts=[
  ("Kirlilik değerinin 2018'e kadarki ve 2018'den sonraki değişimini, grafikten birer değer kullanarak açıklayınız.", "2016'da 92, 2018'de 95'tir; hafif artmıştır. 2020'de 70'e, 2024'te 35'e inmiş, yani belirgin biçimde azalmıştır.", 4, (2, "Yalnız bir dönemi değeriyle açıklayan ya da iki dönemi değer kullanmadan yazan cevap 2 puan alır.")),
  ("Şehirde yaşanan değişimi “Bir toplum kendi durumunu değiştirmedikçe Allah onların durumunu değiştirmez.” (Ra'd suresi, 11. ayet) ayetiyle ilişkilendirerek açıklayınız.", "Halk ve belediye 2019'da ortak karar alıp davranışlarını değiştirmiş, bunun sonucunda hava temizlenmiştir. Bu, toplumların çabasıyla durumunun değişmesini anlatan toplumsal yasaya örnektir.", 6, (3, "Alınan kararları yazıp ayetteki \"kendi durumunu değiştirme\" ifadesine bağlamayan cevap 3 puan alır."))]),
8: on(kurgu="KG17", parts=[
  ("Su döngüsü şemasında boş bırakılan adımı yazınız.", "Yağış (yağmur, kar, dolu).", 3, None),
  ("Su döngüsünün hangi yasa türüne örnek olduğunu nedeniyle birlikte yazınız.", "Fiziksel yasa; suyun buharlaşması ve yoğunlaşması maddeyle ilgili değişmeyen bir düzendir.", 4, (2, "\"Fiziksel yasa\" yazıp nedenini belirtmeyen cevap 2 puan alır.")),
  ("“Rüzgarları aşılayıcı olarak gönderdik; yukarıdan su indirdik de sizi onunla suladık. Yoksa siz onu toplayamazdınız.” (Hicr suresi, 22. ayet) ayetinin şemadaki hangi adımla ilgili olduğunu açıklayınız.", "Boş bırakılan yağış adımıyla ilgilidir. Ayet, suyun yukarıdan indirilmesinin Allah'ın koyduğu düzenle olduğunu, insanın bunu kendi başına yapamayacağını bildirir.", 5, (2, "Yalnız yağış adımını yazıp ayetteki \"su indirdik\" ifadesiyle bağ kurmayan cevap 2 puan alır."))]),
9: on(kurgu="KG15", parts=[
  ("Allah'ın buğdayın ne zaman olgunlaşacağını ezelde bilip belirlemesini anlatan kavramı yazınız.", "Kader.", 2, None),
  ("Buğdayın belirlenen zamanda olgunlaşmasını anlatan kavramı yazınız.", "Kaza.", 2, None),
  ("Çiftçinin her yıl eylülde ekip haziranda hasat planlayabilmesini, evrendeki yasalarla ilişkilendirerek açıklayınız.", "Tohumdan başağa kadar geçen aşamalar her yıl aynı düzende işler. Bu biyolojik yasa (sünnetullah) değişmediği için çiftçi hasat zamanını önceden planlayabilir.", 6, (3, "Yalnız biyolojik yasa ya da sünnetullah adını yazıp planlamayla bağını kurmayan cevap 3 puan alır."))]),
10: on(kurgu="KG3", parts=[
  ("Afişteki önerilerin dayandığı ortak düşünceyi yazınız.", "Yer kabuğunun ve yapı malzemesinin değişmeyen özelliklerini bilerek önlem almak gerekir.", 4, (2, "Yalnız \"önlem almak\" yazıp değişmeyen özelliklere değinmeyen cevap 2 puan alır.")),
  ("“Binanın yıkılması kaderse zemin etüdüne gerek yoktur.” diyen birine, afişteki bir öneriyi kullanarak vereceğiniz cevabı yazınız.", "Kadere inanmak önlemi bırakmak değildir. Allah yer kabuğuna ve malzemeye değişmeyen yasalar koymuştur; zemin etüdü yaptırmak ve nitelikli beton kullanmak bu yasalara uygun davranmaktır.", 6, (3, "Önlemin kadere aykırı olmadığını söyleyip afişteki öneriyi ya da değişmeyen yasaları kullanmayan cevap 3 puan alır."))]),
11: dict(karar="yenile", kurgu="KG14", baglam_alani="bebek gelişim kartı", neden="T18 ile birebir aynı gelgit tablosu", tablo=None,
  kok="Bir aile sağlığı merkezinde doğan Ada bebeğin gelişim kartında, annesinin yazdığı tarihler ile bebeklerde beklenen aylar yan yana durmaktadır. Hemşire, farklı ülkelerdeki bebeklerde de aynı sıranın görüldüğünü söylemiştir.",
  parts=[
  ("Farklı ülkelerdeki bebeklerin aynı gelişim sırasını izlemesinin hangi yasa türüne örnek olduğunu, nedeniyle birlikte yazınız.", "Biyolojik yasa; canlıların doğması, büyümesi ve gelişmesiyle ilgili değişmeyen bir düzendir.", 4, (2, "Yalnız \"biyolojik yasa\" yazan cevap 2 puan alır.")),
  ("Ada'nın ilk adımını kartta yazan günde atmasını kader ve kaza kavramlarıyla açıklayınız.", "Allah'ın Ada'nın 9 Mayıs'ta yürüyeceğini ezelde bilip belirlemesi kader, Ada'nın o gün ilk adımını atması kazadır.", 6, (3, "Kavramlardan yalnız birini olayla doğru eşleştiren cevap 3 puan alır.")),
  ("Yaşadığınız çevreden, aynı yasa türüne örnek olacak ve kartta bulunmayan bir olay yazınız.", "Civcivin 21 günde yumurtadan çıkması, ağaçların ilkbaharda çiçek açması, yaraların iyileşmesi vb.", 2, None)],
  uyaran="belge", gorsel_islev="Gelişim sırası ve tarihler yalnız karttadır.",
  g=lambda y: tb(y, "GELİŞİM KARTI · Ada (doğum: 2 Mayıs 2024)", ["Gelişim", "Beklenen ay", "Ada'da görüldüğü gün"], [["Başını dik tutma", "2-4. ay", "10 Ağustos 2024"], ["Desteksiz oturma", "6-8. ay", "5 Aralık 2024"], ["İlk adım", "11-15. ay", "9 Mayıs 2025"]], [1.2, .9, 1.3])),
12: on(kurgu="KG18", parts=[
  ("Hadisteki ifadeye uygun yorum yapan öğrenciyi belirleyiniz.", "Selin.", 2, None),
  ("Diğer öğrencinin yorumundaki yanlışı, hadisteki “hayrı ve şerriyle” ifadesini kullanarak açıklayınız.", "Onur iyiliği insana, kötülüğü kadere ayırmıştır. Hadise göre hayır da şer de Allah'ın takdiri içindedir; insan ise kendi iradesiyle yaptığı her işten sorumludur.", 8, (4, "Hayır ve şerrin birlikte takdir içinde olduğunu yazıp Onur'un yaptığı ayrımı göstermeyen ya da yalnız ayrımı gösteren cevap 4 puan alır."))]),
13: on(kurgu="KG3", parts=[
  ("Mühendisin söylediği üç üründen birini seçerek, bu ürünün hangi değişmeyen yasaya güvenilerek yapıldığını açıklayınız.", "Köprü: metalin sıcakta genleşmesi; uçak: havanın kanadı kaldırması; takvim: Dünya ve Ay'ın düzenli hareketi.", 6, (2, "Ürünü seçip yalnız \"yasalar değişmez\" yazan, hangi yasa olduğunu belirtmeyen cevap 2 puan alır.")),
  ("Yasaların değişmemesinin insanlara sağladığı iki faydayı daha yazınız.", "Önceden plan yapabilme, tehlikeye karşı önlem alabilme, bilim ve teknoloji geliştirme, ekim ve hasat zamanını bilme vb.", 6, (3, "Yalnız bir fayda yazan cevap 3 puan alır."))]),
14: dict(karar="yenile", kurgu="KG12", baglam_alani="çalar saat benzetmesi", neden="T16 ile aynı ders notu ve aynı hatalı cümle",
  kok="Burak, kader ve kazayı kardeşine şöyle anlattı: “Akşam çalar saati 07.00'ye kuruyorum. Sabah olunca saat tam 07.00'de çalıyor. Kader ve kaza da buna benzer.”",
  parts=[
  ("Burak'ın benzetmesinde kaderi ve kazayı karşılayan işleri yazınız.", "Saatin 07.00'ye kurulması kaderi, saatin 07.00'de çalması kazayı karşılar.", 4, (2, "Yalnız bir kavramın karşılığını doğru yazan cevap 2 puan alır.")),
  ("Bu benzetmenin Allah'ın ilmini ve kudretini anlatmakta hangi yönden yetersiz kaldığını açıklayınız.", "Saati kuran insan pilin biteceğini ya da saatin bozulacağını bilemez. Allah'ın ilmi ve kudreti ise sınırsızdır; O'nun takdiri aksamaz.", 6, (3, "\"Allah insana benzemez\" deyip benzetmedeki eksik yönü (saatin bozulması, insanın bilmemesi) göstermeyen cevap 3 puan alır."))]),
15: on(kurgu="KG1", parts=[
  ("I. ayetin kader inancıyla ilişkisini “ölçü” sözcüğünü kullanarak açıklayınız.", "Allah her şeye bir ölçü koymuştur; bu ölçüyü önceden bilip belirlemesi kaderdir.", 4, (2, "Yalnız ayetin ölçüden söz ettiğini yazıp kader kavramına bağlamayan cevap 2 puan alır.")),
  ("II. ayetin evrendeki yasalar hakkında verdiği bilgiyi yazınız.", "Allah'ın koyduğu yasalar değişmez; geçmişte nasıl işlediyse bugün de öyle işler.", 4, (2, "Yalnız \"Allah'ın yasası vardır\" yazıp değişmezliği belirtmeyen cevap 2 puan alır.")),
  ("İki ayetten hareketle insanın evrendeki yasalara karşı bir sorumluluğunu örnekle açıklayınız.", "İnsan yasaları öğrenip onlara uygun davranmalıdır. Örneğin dere yatağının su taşıdığını bilen biri oraya ev yapmaz.", 4, (2, "Sorumluluğu yazıp örnek vermeyen ya da yalnız örnek veren cevap 2 puan alır."))]),
}
