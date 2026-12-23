# Din 8 · 8.1.6 · yama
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
def _ek(y, not_):
    """çizilmiş svg'nin altına not kutusu ekler"""
    import re
    s = open(y, encoding="utf-8").read(); H = float(re.search(r'viewBox="0 0 420 (\d+)"', s).group(1)); n = len(C.sar(not_, 58)); h = n * 16 + 14
    s = s.replace(f'viewBox="0 0 420 {H:.0f}"', f'viewBox="0 0 420 {H + h + 8:.0f}"', 1).replace(f'<rect width="420" height="{H:.0f}"', f'<rect width="420" height="{H + h + 8:.0f}"', 1)
    s = s.replace("</svg>", f'<rect x="6" y="{H + 2:.0f}" width="408" height="{h}" rx="6" fill="#fffdf6" stroke="#b9a77c"/>' + "".join(C.t(16, H + 19 + i * 16, l, 12, "start") for i, l in enumerate(C.sar(not_, 58))) + "</svg>"); svgyaz(y, s)
# ---- soru verisi ----
BT = [5, 10, 36]
BO = []
B_UYKU = "“O'nu ne bir uyuklama tutabilir, ne de bir uyku.”"
B_MULK = "“Göklerdeki her şey, yerdeki her şey O'nundur.”"
B_ILIM = "“Onlar O'nun ilminden, kendisinin dilediği kadarından başka bir şey kavrayamazlar.”"
B_BILIR = "“O, kulların önlerindekileri ve arkalarındakileri (yaptıklarını ve yapacaklarını) bilir.”"
B_KORUR = "“Gökleri ve yeri koruyup gözetmek O'na güç gelmez.”"
B_KURSI = "“O'nun kürsüsü, bütün gökleri ve yeri kaplayıp kuşatmıştır.”"
B_SEFAAT = "“İzni olmaksızın O'nun katında şefaatte bulunacak kimdir?”"
T = {
1: on(**sec("A", "Ayetelkürsi", [
    ("Fatiha suresinin ilk ayeti", "Kur'an'ın ilk suresini düşünür; kartta en uzun sure yazıyor."),
    ("İhlas suresinin ilk ayeti", "Tevhit konusuna bakar, ayetin 255. sırada olduğunu gözden kaçırır."),
    ("Nâs suresinin son ayeti", "Korunma için okunan başka bir bölümü seçer; kartın yer bilgisi buna uymaz.")]),
  veri="Kartta ayetin Kur'an'ın en uzun suresinde 255. sırada olduğu, Allah'ın birliğini ve sıfatlarını anlattığı ve en büyük ayet olarak anıldığı yazıyor."),
2: on(dict(A="Kalan ayet sayısı yerine ayetin sıra numarasını yazar.", C="Çıkarmayı doğru yapar, en uzun surenin Bakara olduğunu bilmez.", D="Son ayeti saymaz, 286'dan 255'i çıkarırken bir eksik bulur."),
  veri="Künyede surenin en uzun sure olduğu ve 286 ayetten oluştuğu yazıyor; bu Bakara suresidir. Ayetelkürsi 255. ayettir, 286 − 255 = 31."),
3: on(dict(B="Özel bir adı olduğu için onu ayrı bir sure sanır.", C="İki ayet gülü arasındaki satır sayısını ayet sayısı sanır.", D="Sayfanın yerini gösteren bir bilgi olmadığı hâlde kendi tahminini ekler."),
  veri="İşaretli bölümün başında bir, sonunda bir ayet gülü vardır; arada başka gül yoktur. Bölümün öncesinde ve sonrasında surenin öteki ayetleri görülür."),
4: on(dict(A="İnsana ait dinlenme ihtiyacını Allah için de düşünür; bölüm bunu reddeder.", B="Saatlerin farklı olmasını düzensizlik sanır.", D="Tabloda aynı anda hem gece hem gündüz yaşandığını okumaz."),
  veri="Aynı anda İstanbul'da insanlar uyurken Tokyo'da okullar açık, New York'ta akşamdır. Hayat hiç durmaz; bölüm de Allah'ı uyku tutmadığını bildirir."),
6: on(dict(A="Kayyum'u yalnız canlılarla sınırlar; günlükte yağmur ve Dünya da vardır.", B="Günlükte yazılan süreleri ve döngüleri rastlantı sayar.", D="'Varlığını sürdürmesini sağlayan' tanımının süreklilik anlamını atlar."),
  veri="Günlükte tohumun günlere göre büyümesi, suyun kesilmeyen döngüsü ve Dünya'nın dönüşü var. Üçü de sürüp giden bir düzendir; Kayyum bu sürekliliği anlatır."),
7: on(**sec("D", "Ayetelkürsi'yi okuyup Allah'a sığınmak", [
    ("Ayetelkürsi'yi ertesi sabah okumak üzere not almak", "Hadisteki 'yatağa girerken' ifadesini gözden kaçırır."),
    ("Mushafı komodinin üzerine koyup uyumak", "Okumanın yerine Mushaf'ın odada bulunmasını yeterli görür."),
    ("Ayetelkürsi'nin sesini kapatıp ışığı açık bırakmak", "Korunmayı ışığın açık kalmasına bağlar; hadiste okumak geçiyor.")]),
  veri="Boş satır 21.30'dadır; hemen ardından ışık kapatılıp uyunacaktır. Hadis, yatağa girerken Ayetelkürsi'yi okuyan kişinin Allah'ın koruması altında olacağını bildirir.",
  g=lambda y: tb(y, "Akşam rutinim", ["Saat", "Yapılacak iş"], [["21.00", "Dişlerimi fırçala"], ["21.10", "Yarınki çantamı hazırla"], ["21.30", "…………………………"], ["21.35", "Işığı kapat, uyu"]], [.7, 2], C.KOYU, 13)),
11: dict(karar="yenile", kurgu="KG17", baglam_alani="anlam öğrenme çizelgesi", neden="yalnız gün sayarak çözülüyordu; Ayetelkürsi bilgisi ölçmüyordu", zorluk="orta",
  kok="Ayetelkürsi'nin mealini beş günde öğrenmek isteyen Elif, ayetin bölümlerini sırasıyla günlere dağıtıp bir çizelge hazırladı. Cuma gününe üç bölüm düştü, Elif bunlardan birinin yerini boş bıraktı.\n\n**Çizelgedeki boş yere aşağıdakilerden hangisi yazılmalıdır?**",
  **sec("A", B_KORUR, [
    (AYET.IHLAS4.split(" (")[0], "Allah'ı tanıttığı için seçer; bu ifade İhlâs suresinin son ayetidir."),
    (AYET.KAMER49.split(" (")[0], "Göklerin ve yerin düzenini düşünür; bu ifade Kamer suresinde geçer."),
    (B_UYKU, "Ayetelkürsi'den bir bölüm seçer ama bu bölümün salı gününe yazıldığını görmez.")]),
  ilke="Ayetelkürsi, Allah'ın kürsüsünün gökleri ve yeri kuşattığını, onları korumanın O'na güç gelmediğini, O'nun yüce ve büyük olduğunu bildirerek sona erer.",
  veri="Boş yer, kürsüyü anlatan bölüm ile 'O, yücedir, büyüktür' ifadesi arasındadır. Ayette bu iki bölümün arasında göklerin ve yerin korunması anlatılır.",
  sonuc="Boş yere “Gökleri ve yeri koruyup gözetmek O'na güç gelmez.” yazılır.",
  uyaran="tablo", gorsel_islev="Hangi bölümlerin yazıldığı ve boş yerin nerede olduğu yalnız çizelgeden görülür.",
  g=lambda y: tb(y, "Elif'in çizelgesi", ["Gün", "Öğreneceği bölümler"], [["Pazartesi", "“Allah, kendisinden başka hiçbir ilâh olmayandır. Diridir, kayyumdur.”"], ["Salı", B_UYKU + " " + B_MULK], ["Çarşamba", B_SEFAAT], ["Perşembe", B_BILIR + " " + B_ILIM], ["Cuma", B_KURSI + " ………………………… “O, yücedir, büyüktür.”"]], [.8, 3.2], C.ANA, 11.5)),
12: on(dict(B="Son haftanın toplam sayısını, o hafta ezberleyenlerin sayısı sanır.", C="İkinci haftanın toplamını alır, birinci haftadaki 6 kişiyi çıkarmaz.", D="Haftayı doğru bulur, artış yerine toplam sayıyı yazar."),
  veri="Grafik toplamları gösterir: 6, 12, 22, 27. Haftalık artışlar 6, 6, 10 ve 5'tir. En büyük artış 22 − 12 = 10 ile üçüncü haftadadır."),
13: on({"A": "Allah'ın hükümranlığını anlatan bölümü seçer; uykuyla ilgisini kuramaz.", "B": "Her şeyin sahibi olmayı anlatan bölümü, yorulmamakla karıştırır.", "D": "Allah'ın iznini anlatan bölümün nöbetle ilişkisi olmadığını görmez."},
  veri="Gül Hanım gece boyunca çalışınca yorulmuş ve uykusu gelmiştir. İnsan uykuya muhtaçtır; bu durum, Allah'ı uyuklama ve uykunun tutmadığını bildiren bölümü hatırlatır."),
14: on(**sec("A", "Allah'ın bilgisi sınırsızdır; insan ancak O'nun dilediği kadarını bilir.", [
    ("İnsan yeterince çalışırsa Allah'ın bildiği her şeyi öğrenebilir.", "İkinci bölümdeki 'dilediği kadarından başka' sınırını okumaz."),
    ("Allah geçmişte yapılanları bilir, gelecekte yapılacakları bilmez.", "'Yapacaklarını' sözcüğünü gözden kaçırır."),
    ("Allah her şeyi bildiği için insanın öğrenmesine gerek yoktur.", "Bölümde bulunmayan bir yasak çıkarır; insana verilen bilgi payını atlar.")]),
  veri="Birinci bölüm Allah'ın yapılanları da yapılacakları da bildiğini, ikinci bölüm insanların O'nun ilminden yalnız dilediği kadarını kavradığını söylüyor."),
15: on(dict(A="Hayy ve uykuyla ilgili bir özelliği ilim kutusuna yazar.", C="Mülk bölümünün anlamını ilimle karıştırır.", D="Ayetin son bölümündeki iki adı, bilgiyle ilgili sanır."),
  veri="Haritada Hayy 'diri', Kayyum 'her şeyi ayakta tutan' diye açıklanmış. İlim bilmek demektir; ayette Allah'ın yapılanları ve yapılacakları bildiği bildirilir."),
17: on(**sec("D", "Dua, insanın üzerine düşen çabayı göstermesiyle birlikte anlam kazanır.", [
    ("Ayetelkürsi'yi okumak, yalnız sınav günlerinde yapılması gereken bir iştir.", "Babaannenin okumayı güzel bulduğunu ve bir gün sınırı koymadığını atlar."),
    ("Ezberlenen bir ayet, anlamı bilinmeden okunursa hiçbir değer taşımaz.", "Konuyu anlam bilgisine çevirir; babaanne sorumluluktan söz ediyor."),
    ("Sınav sonuçları, çalışmaktan çok kişinin o günkü şansına bağlıdır.", "Çabanın önemini vurgulayan sözü şans düşüncesiyle açıklar.")]),
  kok="Ayetelkürsi'yi ezberleyen Sena, babaannesine “Ben bu ayeti her gün okuyorum; artık ödevlerimi yapmasam da sınavlarım iyi geçer.” dedi. Babaannesi “Okuman güzel ama sorumluluklarının yerini tutmaz.” diye cevap verdi.\n\n**Babaannenin cevabını destekleyen düşünce aşağıdakilerden hangisidir?**",
  veri="Sena, okuduğu ayete güvenip ödevlerini bırakıyor. Babaannesi okumayı güzel buluyor ama ödev yapmanın ayrı bir sorumluluk olduğunu söylüyor."),
18: on(dict(A="Allah'ın yarattıklarına benzemediğini bilmez, III'e D der.", B="Şefaatin izne bağlı olduğunu anlatan yargıyı yanlış sayar.", D="Ayetin sure ve sıra bilgisini yanlış sayıp I'e Y der."),
  veri="I ve II doğrudur. III yanlıştır; ayet Allah'ı uyku tutmadığını bildirerek O'nun yarattıklarına benzemediğini anlatır. D-D-Y yolu 2 numaralı çıkışa gider."),
20: on(dict(A="Birinci bölümdeki 'uyku tutmaz' ifadesinin yarattıklarından farkını gösterdiğini atlar.", B="İkinci bölümdeki 'güç gelmez' sözünü evrenle ilişkilendirmez.", C="Uykunun olmamasıyla korumanın sürekli olduğunu birleştiremez."),
  veri="Kartta Allah'ı uyku tutmadığı ve gökleri, yeri korumanın O'na güç gelmediği yazıyor. Korumayı bir başkasına bıraktığını gösteren bir ifade yoktur."),
21: on(**sec("A", "Eşyalarını ve doğadaki kaynakları emanet bilip israf etmeden kullanmak", [
    ("Kendi parasıyla aldığı eşyaları istediği gibi kullanıp eskitmeden değiştirmek", "Satın almayı mutlak sahiplik sanır; bölüm her şeyin Allah'ın olduğunu söyler."),
    ("Doğanın korunmasını Allah'a bırakıp bu konuda bir iş yapmamak", "Allah'a ait olmayı, insanın sorumluluğunun kalkması diye yorumlar."),
    ("Gökyüzünü inceleyip yeryüzündeki varlıklarla ilgilenmemek", "Bölümün 'yerdeki her şey' ifadesini okumaz.")]),
  veri="Bölüm, göklerdeki ve yerdeki her şeyin Allah'ın olduğunu bildirir. İnsan kullandıklarının gerçek sahibi olmadığını bilince onları özenle ve ölçülü kullanır."),
24: on(**sec("B", "“Âl-i İmrân” yerine “Bakara”, “benzer” yerine “benzemeyen” yazılmalıdır.", [
    ("Yalnız “Âl-i İmrân” yerine “Bakara” yazılmalı, geri kalanı değişmemelidir.", "Sure hatasını bulur, Allah'ın yarattıklarına benzetildiğini fark etmez."),
    ("Yalnız “benzer” yerine “benzemeyen” yazılmalı, sure adı değişmemelidir.", "Anlam hatasını bulur, ayetin Bakara suresinde olduğunu bilmez."),
    ("“255.” yerine “286.”, “benzer” yerine “benzemeyen” yazılmalıdır.", "Surenin ayet sayısını, Ayetelkürsi'nin sıra numarası sanır.")]),
  veri="Ayetelkürsi Bakara suresinin 255. ayetidir; numara doğru, sure adı yanlıştır. Ayet, Allah'ın yarattıklarına benzemediğini anlatır; ikinci yanlış da buradadır."),
25: on(dict(A="Sude'nin okumayı sorumluluktan kurtulma yolu saydığını fark etmez.", B="Okumanın görevleri kaldırdığını düşünür; Ayla ve Can'ın söylediklerini atlar.", C="Can'ı bulur, Ayla'nın tevhitle ilgili cevabını gözden kaçırır."),
  veri="Ayla ayetin konusu olan Allah'ın birliğini, Can hadislerde bildirilen korunmayı söylüyor. Sude'nin cevabı ise ayette bulunmayan bir muafiyet düşüncesidir."),
26: on(dict(A="I'i bulur, 'koruyup gözetmek O'na güç gelmez' bölümünü okumaz.", B="II'yi bulur, kürsünün gökleri ve yeri kuşattığını atlar.", D="III'teki 'yalnızca yeryüzü' sınırlamasının ayete aykırı olduğunu görmez."),
  veri="Birinci bölüm hükümranlığın gökleri ve yeri kuşattığını (I), ikinci bölüm korumanın Allah'a zor gelmediğini (II) bildirir. III, gökleri dışarıda bırakır."),
29: on(**sec("A", "Yetki Allah'a aittir; O izin vermedikçe kimse aracılık edemez.", [
    ("Ahirette hiç kimseye, Allah izin verse de şefaat edilemez.", "Bölümdeki 'izni olmaksızın' koşulunu okumaz, şefaati bütünüyle reddeder."),
    ("Dünyada insanlar birbirinden yardım istememelidir.", "Ahiretteki yetkiyle ilgili sözü, günlük yardımlaşmaya taşır."),
    ("Şefaat umudu olan kişinin iyilik yapmasına gerek yoktur.", "Öğretmenin 'garanti göremez' uyarısının tersini seçer.")]),
  kok="Tefsir dersinde öğretmen, Ayetelkürsi'deki “İzni olmaksızın O'nun katında şefaatte bulunacak kimdir?” bölümünü açıklarken “İnsan, Allah'tan başka birine dayanarak kurtuluşunu garanti göremez.” dedi.\n\n**Öğretmenin bu açıklaması aşağıdaki düşüncelerden hangisine dayanmaktadır?**",
  veri="Bölüm bir soru cümlesiyle, Allah'ın izni olmadan kimsenin şefaat edemeyeceğini anlatır. İzin Allah'a ait olunca kişi bir başkasına güvenip sorumluluğunu bırakamaz."),
31: on(dict(A="Ayetteki Allah'ın bilmesi düşüncesini değil, arkadaşının duygusunu ölçüt alır.", B="'Kimse bilmeyecek' derken Allah'ın bildiğini hesaba katmaz.", D="Doğru davranışı seçer, onu dürüstlüğe değil çıkarına dayandırır."),
  veri="Birinci seçenekte Arda teklifi reddedip kendi bildikleriyle yazıyor. Bölüm, Allah'ın yapılan her şeyi bildiğini bildirir; öğretmenin sınıfta olmaması bunu değiştirmez."),
32: on(**sec("B", "Allah'tan başka ibadete layık bir varlık yoktur.", [
    ("Allah, ilahların en büyüğü ve en güçlüsüdür.", "Başka ilahların da bulunduğunu varsayar; ifade bunu reddeder."),
    ("Allah'a ibadet eden kişiler birbirine eşittir.", "İnsanlar arasındaki bir özelliği seçer; ifade Allah'ı anlatıyor."),
    ("Allah'ın varlığı, evrendeki düzenden anlaşılır.", "Doğru olabilecek ama bu cümlede söylenmeyen bir bilgi ekler.")]),
  veri="Cümledeki 'başka hiçbir ilâh olmayan' sözü tek ilahın Allah olduğunu bildirir. İlah, ibadet edilen varlık demektir; öyleyse ibadet yalnız O'na yapılır."),
33: on(dict(A="'Diridir, kayyumdur' bölümünü bilgiyle ilgili sanır.", C="Gökleri ve yeri kuşatmayı, bilmekle karıştırır.", D="Her şeyin sahibi olmayı, bilgi grubuna yazar."),
  veri="Üçüncü bölümde 'bilir' sözcüğü geçer. Birincisi Allah'ın varlığını, ikincisi her şeyin sahibi oluşunu, dördüncüsü hükümranlığını anlatır."),
34: on(**sec("C", "Okul bahçesindeki fidanları gönüllü olarak sulayan ve onları emanet gören Melek", [
    ("Piknikten dönerken çöplerini rüzgârın dağıtmayacağı bir ağacın altına bırakan Deniz", "Çöpün görünmemesini yeterli görür; doğaya yine zarar verilmektedir."),
    ("Kendi parasıyla aldığı defterlerin yarısını kullanıp kalanını yıl sonunda atan Kaan", "Satın almayı israf için yeterli gerekçe sayar."),
    ("Faturayı ailesi ödediği için odasından çıkarken ışığı açık bırakan Efe", "Emanet bilincini, parayı kimin ödediğine bağlar.")]),
  veri="Bölüme göre fidanlar da eşya ve kaynaklar da Allah'ındır. Melek onları koruyor; Deniz kirletiyor, Kaan ve Efe israf ediyor."),
35: on(dict(B="Her şeyin sahibi olma ile bilmeyi birbirine karıştırır.", C="Uyku tutmamayı mülkiyetle, 'her şey O'nundur' bölümünü uyanıklıkla eşler.", D="Korumanın güç gelmemesini yücelikle, 'yücedir, büyüktür' ifadesini kudretle eşler."),
  veri="Uyuklama tutmaz: kesintisiz uyanıklık (c). Her şey O'nundur: mülkiyet (d). Önlerindekini bilir: ilim (a). Korumak güç gelmez: kudret (b). Yücedir: yücelik (e)."),
38: on(dict(A="Allah'ın bilmesiyle yalnızken doğru davranmayı ilişkilendiremez.", B="Nimetleri emanet bilmenin mülk bölümünden çıktığını görmez.", C="Uykunun tutmamasını, Allah'ın her an gözetmesiyle birleştirmez."),
  veri="Dördüncü satırda yücelik ve büyüklük Allah'a aittir. Bunu bilen insanın büyüklenmesi değil, alçakgönüllü olması beklenir; satır tersini söylüyor."),
41: on(**sec("C", "Kapıyı kilitleyip Ayetelkürsi'yi okuyarak Allah'a sığınmak ve uyumak", [
    ("Korkusu geçene kadar bütün ışıkları yakıp sabaha dek uyanık beklemek", "Yalnız kendi önlemine dayanır, bölümde anlatılan korumaya güvenmez."),
    ("Ayetelkürsi'yi okuduğu için kapıyı kilitlemeden rahatça uyumak", "Allah'a güvenmeyi, tedbiri bırakmak diye anlar."),
    ("Bölümün yalnız gökleri anlattığını düşünüp annesine cevap vermemek", "Bölümde yerin de geçtiğini ve korumanın herkesi kapsadığını atlar.")]),
  veri="Bölüm, gökleri ve yeri korumanın Allah'a güç gelmediğini bildirir. Zehra da kapıyı kilitleyerek üzerine düşeni yapmalı, sonra Allah'a sığınmalıdır."),
42: on(**sec("B", "Nisa anlamın önemini hatırlatmış, Yusuf da ayetin mealini öğrenmeye karar vermiştir.", [
    ("Nisa ezberin gereksiz olduğunu söylemiş, Yusuf da ezberini bırakmaya karar vermiştir.", "Nisa'nın anlamla ilgili önerisini, ezbere karşı çıkmak sanır."),
    ("Yusuf anlamı öğrenmenin zor olduğunu söylemiş, Nisa da ona hak vermiştir.", "Hak verenin Yusuf olduğunu ve zorluktan söz edilmediğini okumaz."),
    ("Nisa ayeti ezberlemek istemiş, Yusuf da ona yardım edeceğini söylemiştir.", "Ezberleyenin Yusuf olduğunu ve yazışmanın anlamla ilgili olduğunu karıştırır.")]),
  kok="Ayetelkürsi'yi ezberleyen Yusuf ile arkadaşı Nisa, akşam sınıf grubunda yazıştı.\n\n**Mesaj ekranındaki yazışmayla ilgili aşağıdaki değerlendirmelerden hangisi doğrudur?**",
  veri="Yusuf ezberlediğini ama anlamını merak etmediğini yazıyor. Nisa anlamı bilmenin yararını söylüyor, Yusuf bu hafta mealini okuyup sınıfa anlatacağını belirtiyor."),
43: on(dict(B="I'i bulur, annenin okurken ne düşündüğünü anlatan notu atlar.", C="Dedenin sabah yola çıkmadan okuduğunu görmez, okumayı geceyle sınırlar.", D="I ve II'yi doğrular, sabah okunduğunu yazan notu gözden kaçırır."),
  veri="Defterde baba yatmadan önce, dede sabah yola çıkmadan önce okuduğunu söylüyor: I doğru, III yanlış. Anne okurken Allah'ın gördüğünü düşünüyor: II doğru."),
44: on(dict(A="Firavun'a söylenecek yumuşak sözü Ayetelkürsi'den sanır.", C="Allah'ın diri ve kayyum olduğunu bildiren bölümü Hz. Musa ile ilgili sanır.", D="Hz. Musa'nın gölgede ettiği duayı Ayetelkürsi'ye yerleştirir."),
  veri="2 Firavun'a nasıl konuşulacağını, 4 Hz. Musa'nın kuyu başındaki duasını anlatır. 1, 3 ve 5 Allah'ın sıfatlarını bildiren Ayetelkürsi bölümleridir."),
45: on(**sec("D", "Var olan her şeyin varlığı ve korunması Allah'a bağlıdır.", [
    ("Allah canlıları korur, cansız varlıklar kendiliğinden sürer.", "Bölüm 2'deki 'gökleri ve yeri' ifadesini canlılarla sınırlar."),
    ("Allah evreni yaratmış, korumasını insanlara bırakmıştır.", "Koruyanın Allah olduğunu bildiren ikinci bölümü okumaz."),
    ("Evren büyüdükçe onu korumak Allah'a daha zor gelir.", "'O'na güç gelmez' ifadesini evrenin büyüklüğüyle sınırlandırır.")]),
  veri="Birinci bölümdeki Kayyum, her şeyi ayakta tutan demektir. İkinci bölüm gökleri ve yeri korumanın Allah'a zor gelmediğini bildirir. İkisi birlikte varlığı ve korunmayı anlatır."),
46: on(dict(A="Ayetin Allah'ın birliğini ve sıfatlarını anlattığını bilmez.", B="'Uyku tutmaz' bölümünü ayette yok sanır.", D="Ayetin 'yücedir, büyüktür' ile bittiğini bilmez."),
  veri="IV. cümle, insanların Allah'ın bilgisinin tamamını kavrayabileceğini söylüyor. Ayette ise insanların ancak O'nun dilediği kadarını kavrayabildiği bildirilir."),
47: on(**sec("A", "Başarılı olunca kibirlenmeyip Allah'a şükretmek", [
    ("Başarılı olunca bunu yalnız kendi gücüne bağlamak", "Büyüklüğü kendinde görür; ifade büyüklüğün Allah'a ait olduğunu söyler."),
    ("Kendini küçük görüp yeni işlere girişmekten kaçınmak", "Alçakgönüllülüğü, çalışmaktan vazgeçmekle karıştırır."),
    ("Zor günlerde dua edip rahat günlerde bunu unutmak", "Allah'ın yüceliğini yalnız sıkıntı zamanlarına özgü sanır.")]),
  veri="İfade yüceliğin ve büyüklüğün Allah'a ait olduğunu bildirir. Bunu bilen kişi başarısını kendinden bilip övünmez, onu veren Allah'a şükreder."),
48: on(**sec("D", "Ayetelkürsi, Allah'ın birliğini ve sıfatlarını özlü biçimde anlatır.", [
    ("Ayetelkürsi, peygamberlerin Allah'ı nasıl anlattığını örneklerle aktarır.", "Ayeti bir kıssa sanır; ayette peygamberlerin yaşadıkları geçmez."),
    ("Ayetelkürsi, insanın Allah'a karşı görevlerini sırasıyla açıklar.", "İbadetleri anlatan ayetlerle karıştırır; bu ayet Allah'ı tanıtır."),
    ("Ayetelkürsi, Kur'an'da adı en çok geçen kavramları bir araya getirir.", "Sözcük sıklığıyla ilgili, vaazda geçmeyen bir bilgi ekler.")]),
  veri="İmam, okuyanın Allah'ın kim olduğunu hatırladığını söylüyor. Ayet Allah'ın birliğini, diri ve kayyum oluşunu, ilmini, kudretini ve yüceliğini bildirir."),
50: on(dict(A="Üzerine düşeni yapıp Allah'a güvenmeyi, aracılık etmekle karıştırır.", C="Ayette geçen başka bir kavramı seçer; kürsü hükümranlığı anlatır.", D="Namazdan sonra okunan zikri, bağışlanmaya aracı olmakla karıştırır."),
  veri="Tanımda iki ipucu var: bir kimsenin bağışlanması için aracılık etmek ve bunun Allah'ın iznine bağlı olması. Ayetelkürsi'de bu, şefaat sözcüğüyle anlatılır."),
8: dict(karar="yenile", kurgu="KG14", baglam_alani="Kur'an uygulamasında arama", neden="2 ve 39 ile aynı 'Bakara 255' bilgisini isteme",
  kok="Bir Kur'an uygulamasının arama kutusuna sure ve ayet numarası belirli bir kurala göre yazılıyor. Arama geçmişini inceleyen Sude, kuralı bulup Ayetelkürsi'yi açmak istiyor.\n\n**Sude arama kutusuna aşağıdakilerden hangisini yazmalıdır?**",
  **sec("B", "2:255", [
    ("255:2", "Kuraldaki sırayı ters çevirir; önce ayet, sonra sure numarası yazar."),
    ("2:286", "Bakara suresinin ayet sayısını Ayetelkürsi'nin numarası sanır."),
    ("3:255", "Ayetelkürsi'yi Âl-i İmrân suresinde sanır, onun numarasını kullanır.")]),
  ilke="Ayetelkürsi, Kur'an'ın ikinci suresi olan Bakara'nın 255. ayetidir.", veri="Örneklerde önce sure, sonra ayet numarası yazılmış. Bakara 2:1 örneğinden surenin numarasının 2 olduğu görülür.", sonuc="Ayetelkürsi için 2:255 yazılır.",
  uyaran="tablo", gorsel_islev="Yazım kuralı ve sure numaraları yalnız arama geçmişindedir.",
  g=lambda y: tb(y, "Arama geçmişi", ["Yazılan", "Açılan yer"], [["1:5", "Fatiha suresi, 5. ayet"], ["2:1", "Bakara suresi, 1. ayet"], ["3:159", "Âl-i İmrân suresi, 159. ayet"], ["11:6", "Hûd suresi, 6. ayet"]], [1, 2])),
9: dict(karar="yenile", kurgu="KG6", baglam_alani="radyo programı metni", neden="36 ile aynı kartları ayetteki sıraya dizme",
  kok="Okul radyosu için Ayetelkürsi programı hazırlayan Duru, ayetin bir bölümünü günlük hayattan bir karşılaştırmayla açıkladı. Metnin başına hangi bölümü anlattığını yazmayı unuttu.\n\n**Duru'nun açıkladığı bölüm aşağıdakilerden hangisidir?**",
  **sec("B", B_KORUR, [
    (B_UYKU, "Yorulma sözünden uykuyu düşünür; metin nöbeti değil korumanın zorluğunu anlatıyor."),
    (B_MULK, "'Bütün gökler ve yer' sözüne bakar, sahip olmanın konu edilmediğini görmez."),
    (B_KURSI, "Evrenin genişliğine takılır, 'zorlanmadan korumak' düşüncesini atlar.")]),
  ilke="Bir açıklamanın hangi bölüme ait olduğu, en çok vurguladığı düşünceden anlaşılır.", veri="Metinde bahçeyi korumanın insanı zorladığı, Allah'ın ise bütün evreni zorlanmadan koruduğu anlatılıyor. Vurgu, korumanın güç gelmemesidir.", sonuc="Açıklanan bölüm 'Gökleri ve yeri koruyup gözetmek O'na güç gelmez.' bölümüdür.",
  uyaran="belge", gorsel_islev="Duru'nun açıklaması yalnız defter sayfasındadır.",
  g=lambda y: defter(y, "Program metni", ["Dedem küçük bir bahçeyi dondan, kuştan, böcekten korumak için bütün yıl uğraşıyor ve zorlanıyor.", "Allah ise yalnız bir bahçeyi değil, bütün gökleri ve yeri korur; bu O'na hiç zor gelmez."])),
16: dict(karar="yenile", kurgu="KG12", baglam_alani="ödünç alınan fotoğraf makinesi", neden="30 ile aynı '?' kutulu akış; 21 ve 34 ile aynı sonuç",
  kok="Bir öğretmen, Ayetelkürsi'deki “Göklerdeki her şey, yerdeki her şey O'nundur.” bölümünü anlatırken sahip olduğumuz nimetleri, okuldan ödünç alınan bir fotoğraf makinesine benzetti.\n\n**Ödünç alma fişindeki bilgilere göre bu benzetmeyle anlatılmak istenen düşünce aşağıdakilerden hangisidir?**",
  **sec("D", "Nimetlerin sahibi Allah'tır; insan onları korumak ve doğru kullanmakla sorumludur.", [
    ("Nimetler Allah'ındır; insanın onlardan yararlanması doğru değildir.", "Fişte öğrencinin makineyi projesinde kullandığını okumaz."),
    ("Nimetler insana verilince onun malı olur; onları dilediği gibi harcayabilir.", "Fişteki 'sahibi: okul' satırını ve teslim koşulunu atlar."),
    ("Nimetler yalnız onları hak eden ve iyi kullanan insanlara verilir.", "Benzetmede bulunmayan bir seçme koşulu ekler.")]),
  ilke="Her şey Allah'ındır; insana verilenler emanettir. Emaneti alan onu korur ve hesabını verir.", veri="Fişte makinenin sahibi okuldur; öğrenci onu kullanabilir ama korumak ve sağlam teslim etmek zorundadır.", sonuc="Benzetme, nimetlerin emanet olduğunu ve sorumluluk yüklediğini anlatır.",
  uyaran="belge", gorsel_islev="Ödünç almanın koşulları yalnız fiştedir.",
  g=lambda y: tb(y, "Ödünç alma fişi", None, [["Eşya", "Fotoğraf makinesi"], ["Sahibi", "Okul"], ["Kullanan", "Melih (gezi projesi için)"], ["Koşul", "Özenle kullanılacak, sağlam teslim edilecek."]], [1, 2.2])),
19: dict(karar="yenile", kurgu="KG15", baglam_alani="okyanus tabanının haritalanması", neden="23 ve 40 ile aynı doğru-yanlış bilgi kartı",
  kok="Bir bilim dergisi, 2026 yılında okyanus tabanının ne kadarının ayrıntılı olarak haritalandığını grafikle gösterdi. Grafiği gören Selim, “İnsanlık yüzyıllardır araştırıyor ama Dünya'yı bile tam bilmiyoruz.” dedi.\n\n**Selim'in bu sözüyle en yakından ilişkili Ayetelkürsi bölümü aşağıdakilerden hangisidir?**",
  **sec("C", B_ILIM, [
    (B_BILIR, "'Bilir' sözcüğüne bakar; bu bölüm Allah'ın ilmini, Selim ise insan bilgisinin sınırını anlatıyor."),
    (B_MULK, "Okyanusun kime ait olduğunu düşünür; Selim bilinmeyenlerden söz ediyor."),
    (B_KORUR, "Dünya'nın korunmasını anlatan bölümü seçer; grafikte koruma konu edilmiyor.")]),
  ilke="İnsanın bilgisi sınırlıdır, Allah'ın ilmi ise sınırsızdır; insan ancak Allah'ın dilediği kadarını kavrar.", veri="Grafikte tabanın yaklaşık %29'u haritalanmış, %71'i haritalanmamıştır. Selim de insan bilgisinin sınırlı olduğunu söylüyor.", sonuc="İlgili bölüm, insanların Allah'ın ilminden ancak dilediği kadarını kavradığını bildirir.",
  uyaran="grafik", gorsel_islev="Bilinen ve bilinmeyen bölümlerin oranı yalnız grafiktedir.",
  g=lambda y: yatay(y, "Okyanus tabanı (yaklaşık yüzde)", [("Haritalanan", 29), ("Haritalanmayan", 71)])),
22: dict(karar="yenile", kurgu="KG9", baglam_alani="kitap okurken sorulan sorular", neden="25 ile aynı üç öğrenci görüşü", gorsel=None, uyaran="metin",
  kok="Ece'nin defterinde din kültürü dersiyle ilgili dört soru var. Ece, bu akşam yalnız Ayetelkürsi'nin mealini okuyacak.\n\n**Ece, okuduğu mealde bu sorulardan hangisinin cevabını bulabilir?**",
  **sec("A", "İnsanlar Allah'ın ilminin ne kadarını kavrayabilir?", [
    ("İnsanlar kazançlarının ne kadarını zekât olarak verir?", "Mal ve mülkle ilgili soruyu 'her şey O'nundur' bölümüyle karıştırır."),
    ("İnsanlar ahirette yaptıklarından nasıl hesap verecek?", "'Yaptıklarını bilir' bölümünden hesabın nasıl olacağının anlatıldığını sanır."),
    ("İnsanlar günde kaç vakit namaz kılmakla yükümlüdür?", "Ayetin namazlardan sonra okunmasını, namaz bilgisi içermesi sanır.")]),
  ilke="Ayetelkürsi Allah'ın birliğini, ilmini, kudretini ve yüceliğini anlatır; ibadetlerin ayrıntısını vermez.", veri="Mealde insanların Allah'ın ilminden ancak O'nun dilediği kadarını kavradığı bildirilir. Zekât oranı, hesabın ayrıntısı ve namaz vakitleri geçmez.", sonuc="Ece yalnız A'daki sorunun cevabını bulabilir."),
23: dict(karar="yenile", kurgu="KG12", baglam_alani="gece bekçisi benzetmesi", neden="19 ve 40 ile aynı doğru-yanlış bilgi kartı",
  kok="Allah'ın evreni gözetmesini küçük kardeşine anlatmak isteyen Mina, bir benzetme yazdı. Öğretmeni, “Bu benzetmenin eksik kaldığı yönü de yaz.” dedi.\n\n**Mina'nın benzetmesinin Ayetelkürsi'ye göre eksik kaldığı yön aşağıdakilerden hangisidir?**",
  **sec("D", "Bekçi yorulur ve uykusu gelir; Allah'ı ise uyuklama ve uyku tutmaz.", [
    ("Bekçi siteyi geceleri korur; Allah ise evreni gündüzleri gözetir.", "Allah'ın gözetmesini zamanla sınırlar; ayet kesintisiz olduğunu bildirir."),
    ("Bekçi gördüklerini bilir; Allah ise kendisine anlatılanları bilir.", "Allah'ın yapılan ve yapılacak her şeyi bildiğini unutur."),
    ("Bekçi içeridekileri korur; Allah ise gökleri korur, yeri korumaz.", "'Gökleri ve yeri koruyup gözetmek' ifadesinin yarısını okur.")]),
  ilke="Allah yarattıklarına benzemez; benzetmeler O'nu tam anlatamaz.", veri="Mina'nın yazısında bekçi sabaha doğru yorulup nöbeti devrediyor. Ayette ise Allah'ı ne uyuklamanın ne uykunun tuttuğu bildirilir.", sonuc="Benzetme, yorulma ve uyku yönünden eksiktir.",
  uyaran="belge", gorsel_islev="Benzetmenin ayrıntıları yalnız Mina'nın notundadır.",
  g=lambda y: defter(y, "Mina'nın benzetmesi", ["Sitemizin bekçisi gece boyunca herkesi gözetir.", "Sabaha doğru yorulur, nöbeti arkadaşına bırakıp uyur.", "Allah da bütün evreni böyle gözetir."])),
27: dict(karar="yenile", kurgu="KG7", baglam_alani="sözlük maddesi", neden="5 ve 26 ile aynı 'evren hangi bölümü anlatıyor' işi",
  kok="Kardeşi, Ayetelkürsi'nin mealindeki “O'nun kürsüsü, bütün gökleri ve yeri kaplayıp kuşatmıştır.” bölümünü duyunca Selin'e “Gökte bir sandalye mi var?” diye sordu. Selin sözlüğe baktı.\n\n**Selin'in, sözlükteki anlamlardan yararlanarak vereceği en uygun cevap aşağıdakilerden hangisidir?**",
  **sec("A", "Burada bir eşya değil, Allah'ın hükümranlığı anlatılıyor.", [
    ("Burada camilerdeki vaaz kürsüsünün büyüğü anlatılıyor.", "Sözlükteki ilk anlamı alır, gökleri ve yeri kuşatan bir eşya düşünür."),
    ("Burada gökleri araştıran bir bilim bölümü anlatılıyor.", "Üniversiteyle ilgili ikinci anlamı, gökyüzüyle birleştirir."),
    ("Burada yarışta kazanılan en yüksek basamak anlatılıyor.", "Spordaki üçüncü anlamı seçer; yücelikle derece almayı karıştırır.")]),
  ilke="Allah yarattıklarına benzemez; ayetteki kürsü, O'nun hükümranlığını ve kudretini anlatır.", veri="Bölümde kürsünün gökleri ve yeri kuşattığı söyleniyor. İlk üç anlam sınırlı bir yer ya da eşyadır; dördüncü anlam egemenliktir.", sonuc="Kürsü burada Allah'ın hükümranlığı anlamındadır.",
  uyaran="belge", gorsel_islev="Sözcüğün dört anlamı yalnız sözlük maddesindedir.",
  g=lambda y: tb(y, "kürsü", ["", "Anlamı"], [["1", "Üzerinde konuşma yapılan yüksekçe yer"], ["2", "Üniversitelerde bir bilim dalı bölümü"], ["3", "Yarışta dereceye girenlerin çıktığı yer"], ["4", "Din dilinde: egemenlik, hükümranlık"]], [.3, 3], C.KOYU, 13)),
28: dict(karar="yenile", kurgu="KG4", baglam_alani="şefaat üzerine yazışma", neden="4 ile aynı gece-gündüz ve uyku karşılaştırması",
  kok="Volkan ile Işık, Ayetelkürsi'deki “İzni olmaksızın O'nun katında şefaatte bulunacak kimdir?” bölümü üzerine yazıştı.\n\n**Işık'ın son mesajını, bu bölüme uygun olarak nasıl tamamlaması beklenir?**",
  **sec("B", "Şefaat Allah'ın iznine bağlıdır, sen kendi görevlerini yerine getirmelisin.", [
    ("Şefaat dedenin isteğine bağlıdır, ondan bunu şimdiden istemelisin.", "İzni verenin Allah olduğunu bildiren bölümü okumaz."),
    ("Şefaat diye bir şey yoktur, bu yüzden dedene hiç güvenmemelisin.", "'İzni olmaksızın' sözünün, izinle şefaati kabul ettiğini görmez."),
    ("Şefaat yakın akrabalar için kesindir, sen yine de ibadet etmelisin.", "İbadet önerisi doğru olsa da şefaati izne değil akrabalığa bağlar.")]),
  ilke="Şefaat ancak Allah'ın izniyle olur; kimse buna güvenip sorumluluğunu bırakamaz.", veri="Volkan, dedesinin iyiliğine güvenip kendi görevlerini gereksiz görüyor. Bölüm, izinsiz kimsenin şefaat edemeyeceğini bildiriyor.", sonuc="Işık, iznin Allah'a ait olduğunu ve Volkan'ın sorumlu olduğunu söylemelidir.",
  uyaran="belge", gorsel_islev="Volkan'ın düşüncesi yalnız yazışmadadır.",
  g=lambda y: svgyaz(y, C.sohbet([("Volkan", "Dedem çok iyi bir insandı, ahirette bana nasıl olsa yardım eder.", "sol"), ("Işık", "Bunu neye dayanarak söylüyorsun?", "sag"), ("Volkan", "Onun torunuyum ya! Namazı, orucu dert etmeme gerek yok.", "sol"), ("Işık", "Ayeti yeniden oku. …………", "sag")], "Volkan ve Işık"))),
30: dict(karar="yenile", kurgu="KG17", baglam_alani="takma adla yazılan yorum", neden="16 ile aynı '?' kutulu akış",
  kok="Koray, takma adla açtığı bir hesaptan sınıf arkadaşının videosuna kırıcı bir yorum yazdı. Ayetelkürsi'deki “O, kulların önlerindekileri ve arkalarındakileri (yaptıklarını ve yapacaklarını) bilir.” bölümünü hatırlayınca yaptığını yeniden düşündü.\n\n**Bu bölümün, Koray'ın ekranda yazdığı düşünceyi değiştirmesinin nedeni aşağıdakilerden hangisidir?**",
  **sec("C", "Adını gizlese de Allah'ın yaptığını bildiğini fark etmesi", [
    ("Arkadaşının hesabın sahibini er geç bulacağını anlaması", "Vazgeçmeyi yakalanma korkusuna bağlar; bölüm insanların değil Allah'ın bilmesini anlatır."),
    ("Yorumunun yeterince beğeni almayacağını fark etmesi", "Başkalarının ilgisini ölçüt alır; ayetle bağlantı kurmaz."),
    ("Takma adla hesap açmanın kurallara aykırı olduğunu öğrenmesi", "Uygulama kuralını düşünür; bölümde böyle bir bilgi yoktur.")]),
  ilke="Allah gizli ve açık her şeyi bilir; bunu bilen kişi yalnızken de doğru davranır.", veri="Koray yazışmada kimsenin bilmeyeceğini düşünüyor. Bölüm ise Allah'ın kulların yaptıklarını bildiğini söylüyor; 'kimse bilmez' düşüncesi geçersiz kalıyor.", sonuc="Değişimin nedeni, Allah'ın bildiğini fark etmesidir.",
  uyaran="belge", gorsel_islev="Koray'ın düşüncesi yalnız yazışmadadır.",
  g=lambda y: svgyaz(y, C.sohbet([("Tuna", "O yorumu sen mi yazdın?", "sol"), ("Koray", "Evet ama takma ad kullandım. Kimse bilmez, sorun olmaz.", "sag"), ("Tuna", "Emin misin?", "sol")], "Tuna ve Koray"))),
37: dict(karar="yenile", kurgu="KG14", baglam_alani="kayyum kavramına örnek seçme", neden="19 ve 23 ile aynı 'hangi kart yanlış' işi",
  kok="Kayyum, her şeyi ayakta tutan ve varlığını sürdürmesini sağlayan demektir. Öğretmen, bu ismin “sürdürme” yönünü anlatmak için öğrencilerin getirdiği dört örnekten birini kullanacak.\n\n**Öğretmenin kullanması gereken örnek kaç numaralıdır?**",
  **sec("D", "4", [
    ("1", "Bir varlığın bulunmasına bakar; bulunmak, varlığın sürmesini anlatmaz."),
    ("2", "Yapıp bırakmayı sürdürmek sanır; ustanın işi teslimle bitmiştir."),
    ("3", "Ölçmeyi seçer; bu örnek bilgiyle ilgilidir, ayakta tutmakla değil.")]),
  ilke="Kayyum isminde süreklilik vardır: Allah yarattıklarını kendi hâline bırakmaz, varlıklarını sürdürür.", veri="Dördüncü örnekte insan uyuduğu, yani kendisi bir şey yapmadığı hâlde kalbi atmayı sürdürüyor. Ötekilerde iş bir anda olup bitiyor.", sonuc="Sürdürmeyi anlatan örnek 4'tür.",
  uyaran="tablo", gorsel_islev="Dört örneğin içeriği yalnız tablodadır.",
  g=lambda y: tb(y, "Öğrencilerin örnekleri", ["No", "Örnek"], [["1", "Gökbilimciler yeni bir gezegen keşfetti."], ["2", "Usta evi bitirip anahtarı sahibine verdi."], ["3", "Dalgıç, gölün derinliğini ölçtü."], ["4", "İnsan uyurken de kalbi hiç durmadan attı."]], [.4, 3])),
39: dict(karar="yenile", kurgu="KG17", baglam_alani="satıcısız dürüstlük kantini", neden="1, 2 ve 8 ile aynı 'Bakara 255' bilgisini isteme",
  kok="Bir okulda, satıcısı bulunmayan bir “dürüstlük kantini” açıldı. Öğrenciler, kasanın üstüne Ayetelkürsi'den kantinin amacına en uygun bölümü asacak.\n\n**Kantinin işleyişine göre asılması gereken bölüm aşağıdakilerden hangisidir?**",
  **sec("B", B_BILIR, [
    (B_ILIM, "Bilgiyle ilgili öteki bölümü seçer; bu bölüm insan bilgisinin sınırını anlatır, davranışların bilinmesini değil."),
    (B_KURSI, "Hükümranlığı anlatan bölümü seçer; kantinde sınanan şey, görülmeden de dürüst olmaktır."),
    (B_SEFAAT, "Allah'ın iznini anlatan bölümü seçer; alışverişle ilgisini kuramaz.")]),
  ilke="Allah'ın yapılan her şeyi bildiğine inanan kişi, kimse görmese de doğru davranır.", veri="Levhada satıcı ve kamera olmadığı, herkesin parasını kutuya kendisinin bırakacağı yazıyor. Kantin, görülmeden dürüst davranmaya dayanıyor.", sonuc="Bu amaca en uygun bölüm, Allah'ın kulların yaptıklarını bildiğini bildiren bölümdür.",
  uyaran="belge", gorsel_islev="Kantinin nasıl işlediği yalnız levhalardadır.",
  g=lambda y: levha(y, [("DÜRÜSTLÜK KANTİNİ", "Burada satıcı ve kamera yoktur."), ("NASIL ALIRIM?", "Ürünü al, ücretini kutuya bırak, para üstünü kendin al.")])),
40: dict(karar="yenile", kurgu="KG2", baglam_alani="ezber ve anlam çalışması", neden="19 ve 23 ile aynı doğru-yanlış yargı kartı",
  kok="Bir okulda 20'şer kişilik iki grup Ayetelkürsi'yi ezberledi. Birinci grup yalnız ezber yaptı, ikinci grup her bölümün anlamını da konuştu. Ayeti eksiksiz okuyanların sayısı iki kez ölçüldü.\n\n**Tabloya göre aşağıdakilerden hangisi söylenebilir?**",
  **sec("D", "Anlamını konuşan grup, ezberini bir ay sonra daha çok korumuştur.", [
    ("Yalnız ezber yapan grup, ilk ölçümde öteki gruptan geride kalmıştır.", "İlk ölçümdeki 18 ile 17 sayılarını ters karşılaştırır."),
    ("İki grupta da bir ay sonra eksiksiz okuyanların sayısı artmıştır.", "İkinci ölçümde sayıların düştüğünü okumaz."),
    ("İki grup arasındaki fark, bir ay sonra ilk ölçüme göre azalmıştır.", "Farkın 1'den 7'ye çıktığını hesaplamaz.")]),
  ilke="Ayeti anlamını bilerek okumak, onu akılda tutmaya da yardım eder.", veri="Yalnız ezber grubu 18'den 9'a, anlam grubu 17'den 16'ya düşmüştür. Bir ay sonra fark 16 − 9 = 7'dir.", sonuc="Anlamını konuşan grup ezberini daha çok korumuştur.",
  uyaran="tablo", gorsel_islev="İki ölçümün sonuçları yalnız tablodadır.",
  g=lambda y: tb(y, "Ayeti eksiksiz okuyan öğrenci sayısı", ["Grup", "Ezberin bittiği gün", "Bir ay sonra"], [["Yalnız ezber yapanlar", "18", "9"], ["Anlamını da konuşanlar", "17", "16"]], [1.4, 1.2, 1])),
49: dict(karar="yenile", kurgu="KG10", baglam_alani="tevhitle çelişen davranış", neden="32 ile aynı cümleyle aynı bilgi (tevhit) soruluyor", gorsel=None, uyaran="metin",
  kok="Tarih kitabında farklı toplumların inançlarını okuyan Elif, bazı davranışları Ayetelkürsi'nin “Allah, kendisinden başka hiçbir ilâh olmayandır.” bölümüyle karşılaştırıyor.\n\n**Bu bölümle çelişen davranış aşağıdakilerden hangisidir?**",
  **sec("A", "Kuraklıkta bir heykelin önünde toplanıp ondan yağmur istemek", [
    ("Kuraklıkta bir araya gelip Allah'tan yağmur istemek", "Topluca dua etmeyi, Allah'tan başkasına yönelmek sanır."),
    ("Kuraklıkta su kuyusu açmak için ustalardan yardım istemek", "İnsanlardan yardım istemeyi, onlara tapmakla karıştırır."),
    ("Kuraklıkta yağmurun ne zaman yağacağını uzmanlara sormak", "Bilgi edinmeyi, tevhide aykırı bir davranış sayar.")]),
  ilke="Tevhit, Allah'tan başka ilah tanımamak ve yalnız O'na ibadet etmektir.", veri="Heykelden yağmur isteyenler, bir varlığı Allah'ın yerine koyuyor. Ötekilerde Allah'a dua, insanlardan destek ve bilgi edinme vardır.", sonuc="Tevhitle çelişen davranış A'dadır."),
}
O = {
1: on(kurgu="KG7", parts=[
  ("Şeridin altındaki boş kutulara surenin adını ve Ayetelkürsi'nin ayet numarasını yazınız.", "Bakara suresi; 255. ayet.", 4, (2, "Yalnız sure adını ya da yalnız ayet numarasını doğru yazan cevap 2 puan alır.")),
  ("Ayetelkürsi'nin neden bir sure sayılamayacağını şeritteki gösterimden yararlanarak açıklayınız.", "Şeritte yalnız bir çentikle gösterilmiştir; öncesinde ve sonrasında aynı surenin başka ayetleri vardır. Bir surenin içindeki tek ayettir.", 4, (2, "\"Tek ayettir\" yazıp şeritteki gösterimle ilişkilendirmeyen cevap 2 puan alır."))]),
2: on(kurgu="KG14", parts=[
  ("Şemadaki boş kutulara isimlerin anlamlarını yazınız.", "Hayy: diri, ölümsüz; Kayyum: her şeyi ayakta tutan; Aliyy: yüce; Azîm: büyük.", 8, (4, "Her doğru anlam 2 puandır; iki ismin anlamını doğru yazan cevap 4 puan alır.")),
  ("“Hayy” ile “Kayyum” isimlerinin ayette yan yana gelmesinin anlamını açıklayınız.", "Evreni ayakta tutan varlığın her an diri olması gerekir. Allah ölümsüz olduğu için evreni sürekli ayakta tutar.", 4, (2, "İki ismin anlamını yineleyip aralarında ilişki kurmayan cevap 2 puan alır."))]),
3: on(kurgu="KG1", parts=[
  ("Bu bölümde Allah'ın hangi özelliğinin bildirildiğini yazınız.", "Yorulmaktan, uyuklamaktan ve uyumaktan uzak olduğu; evreni kesintisiz gözettiği.", 4, (2, "Yalnız \"uyumaz\" yazıp kesintisiz gözetmeye değinmeyen cevap 2 puan alır.")),
  ("Doktorun sabaha karşı bu bölümü düşünmesinin nedenini, kendi durumuyla karşılaştırarak açıklayınız.", "Doktor çalıştıkça yorulmuş ve uykuya ihtiyaç duymuştur. Allah ise hiçbir şeye muhtaç değildir; doktor bu farkı kendi yorgunluğunda görmüştür.", 6, (3, "Doktorun yorulduğunu yazıp Allah'ın muhtaç olmamasıyla karşılaştırmayan cevap 3 puan alır."))]),
4: on(kurgu="KG8", parts=[
  ("Hadise göre Ayetelkürsi'yi yatmadan önce okuyan kişinin neyi umduğunu yazınız.", "Sabaha kadar Allah'ın koruması altında olmayı.", 3, (1, "Yalnız \"rahat uyumayı\" yazıp Allah'ın korumasını belirtmeyen cevap 1 puan alır.")),
  ("Ayetelkürsi'nin okunduğu başka iki zaman ya da durum yazınız.", "Namazlardan sonra tesbihatta; yolculuğa çıkarken; sabah ve akşam vb.", 4, (2, "Yatmadan önce dışında yalnız bir zaman ya da durum yazan cevap 2 puan alır.")),
  ("Ayeti okuduktan sonra ocağın açık kaldığını hatırlayan bir kişinin ne yapması gerektiğini gerekçesiyle yazınız.", "Kalkıp ocağı kapatmalıdır. Okumak Allah'a sığınmaktır; insanın yapabileceği tedbirin yerini tutmaz.", 4, (2, "Kapatması gerektiğini yazıp gerekçe göstermeyen cevap 2 puan alır."))]),
5: on(kurgu="KG16", parts=[
  ("Bölümleri ayetteki sıraya göre yazınız.", "L – N – M – K", 4, (2, "L ile başlayıp K ile bitiren ama ortadaki iki bölümün yerini değiştiren cevap 2 puan alır.")),
  ("Ayetin Allah'ın birliğiyle başlamasının, sonra gelen bölümlerin anlaşılmasına katkısını açıklayınız.", "Önce tek ilahın Allah olduğu bildirilir; böylece her şeyin sahibi olmak, evreni kuşatmak ve yüce olmak gibi özelliklerin yalnız O'na ait olduğu anlaşılır.", 6, (3, "Tevhidin önemli olduğunu yazıp öteki bölümlerle ilişki kurmayan cevap 3 puan alır."))]),
6: dict(karar="yenile", kurgu="KG17", baglam_alani="uzay istasyonunun bakımı", neden="T6 ile aynı tohum-yağmur-gezegen örnekleri",
  kok="Bir uzay istasyonunda yaşamın sürmesi, bazı sistemlerin aralıksız çalıştırılmasına bağlıdır. Sinem, bu bilgiyi Ayetelkürsi'deki “Kayyum” ismini anlamak için kullandı.",
  parts=[
  ("Tablodaki sistemlerin ortak özelliğini bir cümleyle yazınız.", "Hepsi sürekli gözetim ve bakım ister; bırakılırsa istasyonda yaşam kısa sürede tehlikeye girer.", 4, (2, "Sistemlerin ne işe yaradığını yazıp sürekli bakım gerektirdiğini belirtmeyen cevap 2 puan alır.")),
  ("İstasyonun ayakta kalmasıyla evrenin ayakta kalmasını, “Kayyum” ismini kullanarak bir benzerlik ve bir farkla karşılaştırınız.", "Benzerlik: İkisi de kendi kendine sürmez, ayakta tutulması gerekir. Fark: İnsanlar istasyonu yorularak ve nöbet değiştirerek ayakta tutar; Kayyum olan Allah evreni kimseye muhtaç olmadan ayakta tutar.", 7, (3, "Yalnız benzerliği ya da yalnız farkı \"Kayyum\" ismiyle açıklayan cevap 3 puan alır."))],
  uyaran="tablo", gorsel_islev="Sistemlerin gözetim bilgisi yalnız tablodadır.",
  g=lambda y: tb(y, "Uzay istasyonunun yaşam sistemleri", ["Sistem", "Gözetim", "Durursa"], [["Oksijen üretimi", "Gün boyu izlenir.", "Hava solunamaz olur."], ["Sıcaklık denetimi", "Gün boyu izlenir.", "İçerisi donar ya da aşırı ısınır."], ["Su arıtma", "Her gün denetlenir.", "İçme suyu tükenir."]], [1.1, 1.1, 1.4])),
7: dict(karar="yenile", kurgu="KG15", baglam_alani="boş zamana göre ezber planı", neden="T12 ile birebir aynı ezber grafiği",
  kok="Mustafa, Ayetelkürsi'yi 10 bölüme ayırdı. Her bölümü ezberlemek 15 dakikasını alıyor. Pazartesi başlayacak ve boş zamanının tamamını ezbere ayıracak.",
  parts=[
  ("Mustafa'nın ezberi hangi gün bitireceğini, her gün kaç bölüm ezberleyeceğini göstererek bulunuz.", "Pazartesi 2, salı 0, çarşamba 3, perşembe 1, cuma 4 bölüm; toplam 10. Ezber cuma günü biter.", 6, (3, "Günlük bölüm sayılarını doğru bulup toplamı yanlış yapan ya da günü işlem göstermeden yazan cevap 3 puan alır.")),
  ("Mustafa'nın planına ayetin anlamını da katacak bir değişiklik önerip bunun yararını açıklayınız.", "Örneğin her gün ezberden önce o bölümün mealini beş dakika okuması. Ne dediğini bildiği bölümü daha kolay hatırlar ve bilinçli okur.", 5, (2, "Bir değişiklik yazıp yararını açıklamayan cevap 2 puan alır."))],
  uyaran="tablo", gorsel_islev="Günlere göre boş zaman yalnız tablodadır.",
  g=lambda y: tb(y, "Mustafa'nın boş zamanı", ["Gün", "Pzt", "Sal", "Çar", "Per", "Cum"], [["Dakika", "30", "0", "45", "15", "60"]], [1.2, 1, 1, 1, 1, 1])),
8: on(kurgu="KG17", parts=[
  ("Bu bölümün anlamını kendi cümlenizle yazınız.", "Allah, insanların yaptıklarını da ileride yapacaklarını da bilir.", 4, (2, "Yalnız geçmişi ya da yalnız geleceği belirten cevap 2 puan alır.")),
  ("Bu inancın, gözetmenin görmediği bir anda kopya çekme fırsatı bulan bir öğrencinin kararına etkisini açıklayınız.", "Kimse görmese de Allah'ın bildiğini düşünür; kopya çekmez, bildiğini yazar. Davranışını yakalanma korkusu değil sorumluluk duygusu belirler.", 6, (3, "Kopya çekmeyeceğini yazıp bunu Allah'ın bilmesiyle ilişkilendirmeyen cevap 3 puan alır."))]),
9: dict(karar="yenile", kurgu="KG4", baglam_alani="yolculuk öncesi araç uyarısı", neden="T41 ile aynı kapıyı kilitlememe olayı",
  kok="Uzun bir yolculuğa çıkacak olan aile, arabada Ayetelkürsi'yi okudu. Gösterge ekranındaki uyarıları gören Cem, babasına “Durmamıza gerek yok, ayeti okuduk.” dedi.",
  parts=[
  ("Ekrandaki uyarılardan yola çıkmadan önce giderilmesi gereken ikisini yazınız.", "Sağ ön lastiğin havasının düşük olması ve arka emniyet kemerinin takılı olmaması.", 4, (2, "Uyarılardan yalnız birini yazan cevap 2 puan alır.")),
  ("Cem'in düşüncesindeki yanlışlığı, tevekkül kavramını kullanarak açıklayınız.", "Ayet okumak Allah'a sığınmaktır ama tedbirin yerini tutmaz. Tevekkülde önce lastik ve kemer gibi yapılabilecek işler yapılır, sonra Allah'a güvenilir.", 7, (3, "Uyarıların giderilmesi gerektiğini yazıp tevekkülle ilişkilendirmeyen cevap 3 puan alır."))],
  uyaran="belge", gorsel_islev="Aracın uyarıları yalnız gösterge ekranındadır.",
  g=lambda y: tb(y, "Aracın gösterge ekranı", ["Denetlenen", "Durum"], [["Yakıt", "Dolu"], ["Sağ ön lastik", "UYARI: Hava basıncı düşük"], ["Arka emniyet kemeri", "UYARI: Takılı değil"], ["Farlar", "Çalışıyor"]], [1, 1.6], C.KOYU)),
10: dict(karar="yenile", kurgu="KG15", baglam_alani="belgeselden üç söz", neden="T33 ile aynı bölümleri iki gruba ayırma",
  kok="Bir belgeselde konuşan üç kişinin sözlerini not alan Zümra, her sözü Ayetelkürsi'den bir bölümle eşleştirmek istiyor.\n\nI. “Göklerdeki her şey, yerdeki her şey O'nundur.”\nII. “O'nu ne bir uyuklama tutabilir, ne de bir uyku.”\nIII. “Onlar O'nun ilminden, kendisinin dilediği kadarından başka bir şey kavrayamazlar.”",
  parts=[
  ("Tablodaki her sözü, ilgili olduğu bölümün numarasıyla eşleştiriniz.", "Gökbilimci: III; dağcı: I; fener bekçisi: II.", 6, (2, "Her doğru eşleştirme 2 puandır; yalnız bir sözü doğru eşleştiren cevap 2 puan alır.")),
  ("Bu eşleştirmelerden birini seçip söz ile bölüm arasındaki ilişkiyi açıklayınız.", "Örneğin gökbilimci, araştırdıkça bilmediklerinin arttığını söylüyor; bölüm de insanların Allah'ın ilminden ancak dilediği kadarını kavradığını bildiriyor.", 5, (2, "Sözü ya da bölümü yineleyip aralarındaki ortak düşünceyi göstermeyen cevap 2 puan alır."))],
  uyaran="tablo", gorsel_islev="Konuşmacıların sözleri yalnız tablodadır.",
  g=lambda y: tb(y, "Belgeselden notlar", ["Konuşan", "Sözü"], [["Gökbilimci", "“Yeni bir yıldız buldukça, bilmediklerimizin ne kadar çok olduğunu görüyoruz.”"], ["Dağcı", "“Zirveye bayrak diktik ama dağ bizim olmadı. Hepimiz burada misafiriz.”"], ["Fener bekçisi", "“Otuz yıl gemileri gözettim. Her gece bir an gelir, gözlerim kapanırdı.”"]], [.8, 2.6])),
11: on(kurgu="KG4", parts=[
  ("Ayten'in notlarından yanlış olanların numaralarını belirleyiniz.", "2 ve 4.", 4, (2, "Yanlış notlardan yalnız birini bulan cevap 2 puan alır.")),
  ("Yanlış notları doğru biçimde yeniden yazınız.", "2: İnsanlar Allah'ın ilminden ancak O'nun dilediği kadarını kavrayabilir. 4: Allah'ın izni olmadan O'nun katında kimse şefaat edemez.", 8, (4, "İki nottan yalnız birini doğru düzelten cevap 4 puan alır."))]),
12: on(kurgu="KG15", parts=[
  ("İki bölümün Allah'ın hangi özelliklerini anlattığını yazınız.", "I: her şeyin sahibi olması; II: gücünün sonsuz olması, evreni zorlanmadan koruması.", 4, (2, "Yalnız bir bölümün anlattığı özelliği doğru yazan cevap 2 puan alır.")),
  ("“Gökleri ve yeri Allah koruyor, benim çevreyi korumam gerekmez.” diyen birine I. bölümden yararlanarak cevap veriniz.", "Yer ve içindekiler Allah'ındır, bize emanettir. Emaneti alan kişi ona zarar vermemek ve onu korumakla sorumludur; Allah'ın koruması bu sorumluluğu kaldırmaz.", 7, (3, "Çevrenin korunması gerektiğini yazıp emanet ya da sahiplik düşüncesine dayandırmayan cevap 3 puan alır."))]),
13: dict(karar="yenile", kurgu="KG8", baglam_alani="yapay zekâyla yazılan ödev", neden="T31 ile birebir aynı kopya teklifi olayı",
  kok="Öğretmen, “Kendi cümlelerinizle bir deneme yazınız.” demişti. Ertesi akşam Doğa ile İdil yazıştı.",
  parts=[
  ("Doğa'nın önerisinin ödevin amacına uymayan yönünü yazınız.", "Ödevde kendi cümleleriyle yazması isteniyor; metni yapay zekâ yazarsa emek ve düşünce İdil'in olmaz.", 4, (2, "\"Doğru değil\" yazıp ödevin istediği koşula değinmeyen cevap 2 puan alır.")),
  ("İdil'in vereceği cevabı, Ayetelkürsi'den bir bölümle gerekçelendirerek yazınız.", "\"Öğretmen anlamasa da Allah yaptığımı bilir; ayette 'O, kulların önlerindekileri ve arkalarındakileri bilir' buyruluyor. Denemeyi kendim yazacağım.\"", 8, (4, "Öneriyi reddedip ayetten bir bölüm göstermeyen ya da bölümü yazıp kararla ilişkilendirmeyen cevap 4 puan alır."))],
  uyaran="belge", gorsel_islev="Doğa'nın önerisi ve gerekçesi yalnız yazışmadadır.",
  g=lambda y: svgyaz(y, C.sohbet([("İdil", "Denemeye bir türlü başlayamadım.", "sag"), ("Doğa", "Konuyu yapay zekâya yaz, bir dakikada hazır olur.", "sol"), ("İdil", "Ama kendi cümlelerimizle yazacaktık.", "sag"), ("Doğa", "Birkaç sözcüğü değiştirirsin, öğretmen anlamaz.", "sol")], "Doğa ve İdil"))),
14: on(kurgu="KG8", parts=[
  ("Levhanın altına, ayetin ana fikrini anlatan bir cümle yazınız.", "Örneğin: \"Allah birdir; diridir, her şeyi bilir, gökleri ve yeri korur.\"", 5, (2, "Allah'ın yalnız bir özelliğini yazıp ayetin bütününü yansıtmayan cevap 2 puan alır.")),
  ("Ayetten seçtiğiniz bir bölüme dayanarak bu hafta uygulayacağınız bir davranış hedefi yazıp bölümle ilişkisini açıklayınız.", "\"Her şey O'nundur\" bölümü: Yemekhanede yiyebileceğim kadar alacağım, çünkü yiyecekler bana emanettir.", 7, (4, "Uygulanabilir bir hedef yazıp bölümle ilişkisini kurmayan cevap 4 puan alır."))]),
15: on(kurgu="KG7", parts=[
  ("Ayette Allah'ın anlatılan dört özelliğini yazınız.", "Birliği, diri olması, uykunun tutmaması, her şeyin sahibi olması, her şeyi bilmesi, gökleri ve yeri koruması, yüce ve büyük olması özelliklerinden dördü.", 4, (2, "Her doğru özellik 1 puandır; iki özellik yazan cevap 2 puan alır.")),
  ("Ayetin anlamını, ilkokula giden bir çocuğun anlayacağı biçimde üç-dört cümleyle yazınız.", "Örneğin: \"Allah birdir ve hep vardır. Hiç uyumaz, yorulmaz. Gökte ve yerde ne varsa O'nundur. O her şeyi bilir ve korur.\"", 8, (4, "Mealdeki cümleleri değiştirmeden aktaran ya da yalnız bir-iki özelliği anlatan cevap 4 puan alır."))]),
}
