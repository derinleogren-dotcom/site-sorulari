# ---- ortak yardımcılar (d6 hattı): kısa yazım ve cizer.py'de bulunmayan şablonlar ----
S = lambda h, d, *c: sec(h, d, [(c[0], c[1]), (c[2], c[3]), (c[4], c[5])])
G = lambda h, *g: dict(celdiriciler=dict(zip(h, g)))
def on(ilke, veri, sonuc, s=None, **k): return dict(karar="onar", ilke=ilke, veri=veri, sonuc=sonuc, **(s or {}), **k)
def yen(kurgu, alan, neden, kok, s, ilke, veri, sonuc, tut=False, **k):
    if "g" in k: k.setdefault("uyaran", "belge"); k.setdefault("gorsel_islev", "Sorunun verisi yalnız görseldedir.")
    elif not tut: k.setdefault("gorsel", None); k.setdefault("uyaran", "metin")
    return dict(karar="yenile", kurgu=kurgu, baglam_alani=alan, neden=neden, kok=kok, **s, ilke=ilke, veri=veri, sonuc=sonuc, **k)
def oo(*p, **k): return dict(karar="onar", parts=list(p), **k)
def oy(kurgu, alan, neden, kok, *p, tut=False, **k):
    if "g" in k: k.setdefault("uyaran", "belge"); k.setdefault("gorsel_islev", "Sorunun verisi yalnız görseldedir.")
    elif not tut: k.setdefault("gorsel", None); k.setdefault("uyaran", "metin")
    return dict(karar="yenile", kurgu=kurgu, baglam_alani=alan, neden=neden, kok=kok, parts=list(p), **k)
ciz = lambda f, *a, **k: (lambda y: svgyaz(y, f(*a, **k)))
def tablo(bas, kol, sat, gen=None, fs=12):
    W = 420; g = gen or [1 / len(kol)] * len(kol); w = [x * (W - 16) / sum(g) for x in g]; o = ""; y = 6
    if bas: o += C.kutu(8, y, W - 16, 28, bas, 13, C.KOYU, C.KOYU, True, "#fff", 4, 60); y += 32
    for r, s in enumerate([kol] + sat):
        L = [C.sar(h, max(5, int((w[i] - 10) / (fs * .55)))) for i, h in enumerate(s)]; h = 11 + 15 * max(map(len, L)); x = 8
        for i, l in enumerate(L):
            o += f'<rect x="{x:.1f}" y="{y}" width="{w[i]:.1f}" height="{h}" fill="{C.ANA if r == 0 else "#fff" if r % 2 else C.ACIK}" stroke="{C.ANA}"/>'
            for j, z in enumerate(l): o += C.t(x + w[i] / 2, y + h / 2 + 4.3 + (j - (len(l) - 1) / 2) * 15, z, fs, b=r == 0 or i == 0, c="#fff" if r == 0 else C.MET)
            x += w[i]
        y += h
    return C.svg(W, y + 6, o)
def defter(bas, sat, no=False, fs=12.5):
    """Çizgili defter sayfası; no=True ise maddeler (1), (2)… diye numaralanır."""
    o = ""; y = 58
    for i, s in enumerate(sat):
        for j, l in enumerate(C.sar(s, 50)):
            if no and j == 0: o += C.t(66, y, f"({i + 1})", fs, "end", True, C.KIR)
            o += C.t(72, y, l, fs, "start") + f'<path d="M12 {y + 5}H408" stroke="#cfe0ea"/>'; y += 21
    H = y + 2
    f = f'<rect x="6" y="4" width="408" height="{H - 8}" rx="4" fill="#fffef8" stroke="#9aa8b0" stroke-width="1.3"/><path d="M40 4V{H - 4}" stroke="#e39a90"/>'
    f += "".join(f'<circle cx="22" cy="{q}" r="4" fill="#dde6ea" stroke="#9aa8b0"/>' for q in range(24, H - 12, 36))
    return C.svg(420, H, f + C.t(224, 28, bas, 14, b=True, c=C.KOYU) + o)
def form(bas, sat, alt="", sol=140):
    """Belge/form: alan adı + değer."""
    o = C.t(210, 27, bas, 14, b=True, c=C.KOYU) + f'<path d="M20 38H400" stroke="{C.ANA}" stroke-width="2"/>'; y = 60
    for a, d in sat:
        L = C.sar(d, int((380 - sol) / 6.9)); o += C.t(22, y, a, 12.5, "start", True)
        for l in L or [""]: o += C.t(sol + 20, y, l, 12.5, "start"); y += 17
        o += f'<path d="M{sol + 16} {y - 11}H400" stroke="#b9c7cc" stroke-dasharray="3 3"/>'; y += 8
    if alt:
        for l in C.sar(alt, 60): o += C.t(210, y + 4, l, 11.5, c=C.KOYU); y += 15
    return C.svg(420, y + 4, f'<rect x="4" y="4" width="412" height="{y - 6}" fill="#fff" stroke="{C.KOYU}" stroke-width="1.6"/>' + o)
def cizelge(bas, L, fs=12):
    """Dikey zaman çizelgesi: [(zaman, olay)]."""
    o = C.t(210, 20, bas, 13.5, b=True, c=C.KOYU) if bas else ""; y = 34 if bas else 8; y0 = y
    for i, (z, m) in enumerate(L):
        s = C.sar(m, 40); zz = C.sar(z, 15); h = 14 + 15 * max(len(s), len(zz))
        o += f'<rect x="136" y="{y}" width="276" height="{h}" rx="6" fill="{C.ACIK}" stroke="{C.ANA}"/>'
        for j, l in enumerate(s): o += C.t(146, y + h / 2 + 4.3 + (j - (len(s) - 1) / 2) * 15, l, fs, "start")
        for j, l in enumerate(zz): o += C.t(104, y + h / 2 + 4.3 + (j - (len(zz) - 1) / 2) * 15, l, fs, "end", True, C.KOYU)
        o += f'<circle cx="120" cy="{y + h / 2}" r="6" fill="{C.PAL[i % 6]}" stroke="{C.KOYU}"/>'; y += h + 8
    return C.svg(420, y, f'<path d="M120 {y0}V{y - 8}" stroke="{C.KOYU}" stroke-width="2"/>' + o)
def venn(a, b, sa, sb, ort="?"):
    o = f'<circle cx="150" cy="128" r="98" fill="#5aa9c9" fill-opacity=".22" stroke="{C.ANA}" stroke-width="1.6"/><circle cx="270" cy="128" r="98" fill="#e8a33d" fill-opacity=".22" stroke="{C.KIR}" stroke-width="1.6"/>'
    o += C.t(125, 18, a, 13.5, b=True, c=C.KOYU) + C.t(295, 18, b, 13.5, b=True, c=C.KIR)
    for x, L in ((108, sa), (312, sb), (210, [ort] if isinstance(ort, str) else ort)):
        q = []
        for s in L: q += C.sar(s, 16 if x != 210 else 11) + [""]
        q = q[:-1]
        for i, l in enumerate(q): o += C.t(x, 132 + (i - (len(q) - 1) / 2) * 14, l, 24 if l == "?" else 11.5, b=l == "?", c=C.KIR if l == "?" else C.MET)
    return C.svg(420, 234, o)
def kart(L, cols=2, fs=12, renk=None):
    """Başlık şeritli kartlar; yazı kenara değmez."""
    W = 420; g = 10; cw = (W - 16 - g * (cols - 1)) / cols; n = max(6, int((cw - 16) / (fs * .53))); o = ""; y = 8
    for r in range(0, len(L), cols):
        P = [(b, C.sar(m, n)) for b, m in L[r:r + cols]]; h = 40 + 15 * max(len(m) for _, m in P)
        for c, (b, m) in enumerate(P):
            x = 8 + c * (cw + g)
            o += f'<rect x="{x:.1f}" y="{y}" width="{cw:.1f}" height="{h}" rx="7" fill="#fff" stroke="{renk or C.ANA}" stroke-width="1.3"/><path d="M{x:.1f} {y + 23}v-16a7 7 0 0 1 7 -7h{cw - 14:.1f}a7 7 0 0 1 7 7v16z" fill="{renk or C.ANA}"/>' + C.t(x + cw / 2, y + 16, b, 12.5, b=True, c="#fff")
            for i, l in enumerate(m): o += C.t(x + cw / 2, y + 23 + (h - 23) / 2 + 4.3 + (i - (len(m) - 1) / 2) * 15, l, fs)
        y += h + g
    return C.svg(W, y, o)
def yaprak(L, bas=""):
    """Panoya iğnelenmiş not kâğıtları: [(başlık, metin)]."""
    n = len(L); W = 420; g = 12; cw = (W - 28 - g * (n - 1)) / n; P = [C.sar(m, int((cw - 14) / 6.5)) for _, m in L]; h = 48 + 15 * max(map(len, P)); y0 = 44 if bas else 16
    o = f'<rect x="3" y="3" width="414" height="{y0 + h + 9}" rx="6" fill="#e2c79c" stroke="#9a7440" stroke-width="3"/>' + (C.kutu(110, 11, 200, 24, bas, 13, "#fff", "#9a7440", True, C.KOYU, 3) if bas else "")
    for i, (b, _) in enumerate(L):
        x = 14 + i * (cw + g)
        o += f'<rect x="{x:.1f}" y="{y0}" width="{cw:.1f}" height="{h}" fill="{["#fff6b8", "#d9eef7", "#fde1e4", "#e2f1d9"][i % 4]}" stroke="#b9a988" stroke-width=".8"/><circle cx="{x + cw / 2:.1f}" cy="{y0 + 7}" r="4.5" fill="{C.KIR}"/>' + C.t(x + cw / 2, y0 + 28, b, 12.5, b=True, c=C.KOYU)
        for j, l in enumerate(P[i]): o += C.t(x + cw / 2, y0 + 47 + j * 15, l, 11.5)
    return C.svg(W, y0 + h + 15, o)
# ---- Din 6 · 6.3.2 Merhamet kavramını ayırt edebilme ----
BT = []
BO = []
T = {
1: on("Merhamet, bir canlının sıkıntısını fark edip onu gidermeye çalışmaktır.", "Serçeler karda yiyecek bulamıyor; Zeynep balkona buğday ve su koymuş.", "Davranış merhametle ilgilidir.",
  S("B", "Merhamet", "Tutumluluk", "Buğdayın değerlendirilmesini tasarruf sanır; amaç kuşların açlığını gidermektir.", "Sabır", "Kuşların gelmesini beklemeye bakar; günlükte anlatılan yardımdır.", "Doğruluk", "Günlüğe olanı yazmayı davranışın değeri sanır.")),
2: on("Peygamberimizin gönderilişi bütün varlıklar için rahmettir.", "Ayette “âlemlere rahmet olarak” deniyor; âlemler bütün varlıkları kapsar.", "Peygamberimiz bütün âlemlere rahmet olarak gönderilmiştir.",
  S("A", "Bütün âlemlere rahmet olması için", "Mekke halkına rahmet olması için", "Yaşadığı şehre bakıp kapsamı daraltır; ayette “âlemlere” denir.", "İnananlara rahmet olması için", "Rahmeti Müslümanlarla sınırlar; “âlemler” sözü bütün varlıkları kapsar.", "İnsanlara rahmet olması için", "Hayvanları ve öteki varlıkları dışarıda bırakır, “âlemler” sözünü atlar.")),
3: on("Zarar gören bitkiyi korumak da merhametin parçasıdır.", "Mart: dikildi; nisan: kırıldı; Yusuf kazığa bağlayarak destekledi.", "Mayıs için “Kazıkla desteklenen fidan” yazılır.",
  S("D", "Kazıkla desteklenen fidan", "Yerinden sökülen fidan", "Kırılan fidanın atılacağını varsayar; Yusuf onu yerinde desteklemiştir.", "Yeniden dikilen başka fidan", "Eskisinin yerine yenisinin geldiğini sanır; metinde aynı fidan korunur.", "Fırtınada kırılan fidan", "Nisan aşamasını yineler, Yusuf'un yaptığını atlar.")),
4: on("Merhamet, insanlara olduğu gibi hayvanlara da gösterilir.", "Duyuruda kulübe, mama ve su kabı sokak kedisi için hazırlanmış.", "Merhamet sokak hayvanlarına yönelmiştir.",
  S("D", "Sokakta yaşayan hayvanlara", "Apartmandaki yaşlı komşulara", "Duyurunun apartmanda asılı olmasına bakar; yardım kediye yapılıyor.", "Evi zarar gören ailelere", "Kulübe yapılmasını barınma yardımı sanır; kulübe kedi içindir.", "Apartman bahçesindeki bitkilere", "Her sabah su doldurulmasını bitki sulamak sanır.")),
5: on("Yumuşak ve merhametli davranış insanları yakınlaştırır; katı yüreklilik uzaklaştırır.", "“Kaba, katı yürekli olsaydın… dağılıp giderlerdi” deniyor.", "Merhametli davranmak insanları bir arada tutar.",
  S("A", "Merhametli davranmak insanları bir arada tutar.", "Yumuşak davranan kişinin sözü dinlenmez.", "Yumuşaklığı zayıflık sanır; ayette insanların onun yanında kaldığı bildirilir.", "İnsanları bir arada tutan, kuralların sertliğidir.", "Ayetteki koşulu ters çevirir; sertlik insanları dağıtır.", "Merhamet, yanlış yapanlara gösterilmez.", "Ayette bulunmayan bir sınır koyar; ayet davranışın yumuşaklığından söz eder.")),
6: yen("KG1", "yangın haberini izleyenler", "7, 27 ve 33 ile aynı simge-örnek eşlemesi",
  "Merhamet, başkasının acısını hem yürekte duymak hem de onu gidermeye çalışmaktır. Evi yanan bir aileyle ilgili haberi izleyen dört kişinin yaptıkları kartlara yazılmıştır.\n\n**Merhametin iki yönünü birlikte gösteren kişi hangisidir?**",
  S("C", "3. kişi", "1. kişi", "Üzülmeyi yeterli sayar; kişi yardım etmek için bir şey yapmamıştır.", "2. kişi", "Yardıma bakar, bunu acıyı duyduğu için değil övülmek için yaptığını atlar.", "4. kişi", "Haberi yaymayı yardım sayar; merak etmek acıyı paylaşmak değildir."),
  "Merhamet, acıyı duymak ile onu gidermeye çalışmanın birleşmesidir.", "1 üzülüyor ama yardım etmiyor, 2 övgü için veriyor, 4 yalnız merak ediyor; 3 üzülüp battaniye götürüyor.", "Doğru kişi 3'tür.", zorluk="orta",
  g=ciz(kart, [("1. kişi", "Çok üzüldü, sonra kanalı değiştirdi."), ("2. kişi", "Adı duyurulup övülsün diye para verdi."), ("3. kişi", "İçi sızladı, aileye battaniye götürdü."), ("4. kişi", "Merak edip haberi arkadaşlarına anlattı.")])),
7: yen("KG10", "acı veren iyilik", "6, 27 ve 33 ile aynı simge-örnek eşlemesi",
  "Tuna, “Merhametli kişi, karşısındakini hiç ağlatmaz ve ona hayır demez.” diye düşünmektedir. Öğretmeni bu düşünceyi sınamak için üç durum göstermiştir.\n\n**Hangi durumlarda kişi, karşısındakini üzse de merhametli davranmıştır?**",
  S("B", "I ve II", "Yalnız I", "Hekimin iyileştirmek istediğini görür, babanın kardeşi koruduğunu atlar.", "II ve III", "Kardeşi susturmayı merhamet sayar; verilen şeker onun sağlığına zarar verir.", "I, II ve III", "Niyetin iyi olmasını yeterli bulur, III'teki zararı hesaba katmaz."),
  "Merhamet, karşısındakinin gerçek iyiliğini gözetmektir; bu, bazen onu kısa süre üzebilir.", "I'de tedavi, II'de tehlikeden koruma var; III'te diş ağrısını artıracak bir davranış var.", "Merhametli davranış I ve II'dedir.", zorluk="zor",
  g=ciz(yaprak, [("I", "Diş hekimi, ağlayan çocuğun çürük dişini tedavi etti."), ("II", "Baba, ağlasa da çocuğun yola koşmasına izin vermedi."), ("III", "Ağabey, dişi ağrıyan kardeşini susturmak için şeker verdi.")])),
8: on("Canlıya eziyet veren durumu sona erdirmek merhamettir.", "Serçe kafeste ötmüyor ve tellere çarpıyor; Kaan kapıyı açıp onu bırakmış.", "Kaan serçenin sıkıntısını fark edip ona özgürlüğünü vermiştir.",
  S("D", "Serçenin sıkıntısını fark edip ona özgürlüğünü vermiştir.", "Serçeden sıkıldığı için onu bahçeye bırakmıştır.", "Kapının açılmasını bıkkınlığa bağlar; mesajda kuşun çırpındığı anlatılıyor.", "Ablası istediği için serçeyi kafesten çıkarmıştır.", "Mesajların sırasını karıştırır; ablası sonradan yanıt vermiştir.", "Serçeyi iyileştirmek için kafeste tutmuştur.", "Kuşun yaralı olduğunu varsayar; mesajda böyle bir bilgi yoktur.")),
9: on("Yaşlıların güçlüğünü fark edip onlara yardım etmek merhamettir.", "Hatice Teyze'nin dizi ağrıyor, markete inemiyor; Ece ekmek ve sütü almış.", "Merhamet yaşlı bir komşuya yönelmiştir.",
  S("C", "Yürümekte zorlanan bir komşuya", "Yiyecek alacak parası olmayan birine", "Ekmek ve sütü yoksula yardım sanır; komşunun sorunu dizinin ağrımasıdır.", "Yolda kalmış bir yolcuya", "Markete inememeyi yolculukla karıştırır; komşu evindedir.", "Hastanede yatan bir akrabaya", "Ağrıyı hastaneyle ilişkilendirir; Ece poşeti komşu kapısına bırakmıştır.")),
10: yen("KG3", "cama çarpan kuşlar", "32, 47 ve O8 ile aynı barınak verisi",
  "Bir okulun geniş camlarına çarpan kuşlar yaralanmaktadır. Öğrenciler kuşlara üzülmüş, ekim sonunda camlara renkli çıkartmalar yapıştırmıştır. Aylık çarpma sayıları grafikte verilmiştir.\n\n**Grafikten merhametle ilgili hangi sonuca ulaşılır?**",
  S("A", "Bir canlıyı zarar görmeden korumak da merhamettir.", "Merhamet, canlı yaralandıktan sonra başlar.", "Merhameti tedaviyle sınırlar; çıkartmalar yaralanmayı önlemiştir.", "Canlılar, önlem alınmasa da kendini korur.", "Kasımdaki düşüşün çıkartmalardan sonra geldiğini fark etmez.", "Merhamet, canlıya yiyecek vermekle gösterilir.", "Merhameti beslemekle sınırlar; burada tehlike azaltılmıştır."),
  "Merhamet yalnız yaralıya yardım etmek değil, canlıyı zarardan korumaktır.", "Çarpma sayısı eylülde 14, ekimde 13; çıkartmalardan sonra 5 ve 3 olmuş.", "Sonuç A'dır.", uyaran="grafik", zorluk="orta",
  g=ciz(C.sutun, ["Eylül", "Ekim", "Kasım", "Aralık"], {"": [14, 13, 5, 3]}, "Cama çarpan kuş sayısı", ymax=16, adim=2)),
11: on("Yeryüzündeki canlılara merhamet eden, Allah'ın merhametini umar.", "Selin üç gün serçelere yem koymuş; hadiste “yerdekilere merhamet edin” deniyor.", "Selin, Allah'ın merhametine vesile olacak bir iş yapmıştır.",
  S("C", "Allah'ın merhametini umacağı bir iş yapmıştır.", "Hadisin insanlarla ilgili öğüdünü yerine getirmiştir.", "“Yerdekiler” sözünü yalnız insanlar sanır; kuşlar da yeryüzündedir.", "Serçeler çoğaldığı için ödüllendirilmiştir.", "Tablodaki sayıyı hadisin bildirdiği karşılık sanır.", "Kuşların kendisine teşekkür etmesini beklemiştir.", "Merhameti karşılık bekleyerek yapılan iş gibi anlar; tabloda böyle bilgi yoktur.")),
12: on("Afet yaşayanların sıkıntısını paylaşıp ihtiyacını gidermek merhamettir.", "Duyuruda deprem bölgesine battaniye, mont ve konserve toplandığı yazılı.", "Merhamet afet yaşayan insanlara yönelmiştir.",
  S("D", "Deprem yaşayan insanlara", "Okuldaki yoksul öğrencilere", "Yardımın okulda toplanmasına bakar; koliler çadır kente gidiyor.", "Kışın sokakta kalan hayvanlara", "Battaniyeyi hayvan barınağıyla ilişkilendirir; duyuruda hayvan geçmez.", "Kantinde çalışan görevlilere", "Yardımın bırakılacağı yeri, yardım edilen kişi sanır.")),
13: on("Merhamet insanlara, hayvanlara ve bitkilere yönelir.", "3. kart merhametin yalnız insanlara gösterildiğini söylüyor.", "Yanlış ifade 3. karttadır.",
  G("ACD", "Merhameti yalnız bir yardım işi sanır, yürekte duyulduğunu düşünmez; 1. kart doğrudur.", "Hayvanlara iyi davranmayı merhametten saymaz; 2. kart doğrudur.", "Rahmân ve Rahîm isimlerinin anlamını bilmez; 4. kart doğrudur.")),
14: on("Merhamet bütün canlılara yönelir; merhametli kişi başkasının sıkıntısına duyarsız kalmaz.", "I yanlış (Y), II doğru (D), III doğru (D). Ağaçta Y, D, D yolu izlenir.", "Efe 5 numaralı çıkışa ulaşır.",
  G("ABD", "I. yargıyı doğru sayar; merhameti akrabalarla sınırlar.", "II. yargıyı yanlış sayar; hayvanlara bakmayı merhametten saymaz.", "III. yargıyı yanlış sayar; duyarsızlığın merhamete aykırı olduğunu atlar.")),
15: on("Hadis, merhamet etmeyenin merhamet göremeyeceğini bildirir.", "Mert kardeşine sert davranmış; babası “Merhamet etmeyene merhamet olunmaz.” demiş.", "Vurgulanan, merhamet görmek için merhamet etmek gerektiğidir.",
  S("B", "Merhamet görmek için merhamet etmek gerektiği", "Merhamet etmenin zorunlu olmadığı", "Hadisi bir uyarı değil, serbestlik bildirimi gibi okur.", "Merhametin önce büyüklere gösterileceği", "Kardeşler arasındaki yaşı ölçüt yapar; hadiste böyle bir sıra yoktur.", "Merhametin sert davranışı haklı kıldığı", "Mert'in davranışını savunur; hadis bu davranışı uyarır.")),
16: yen("KG8", "biçilecek tarladaki yuva", "4, 26, 43 ve O14 ile aynı kedi kulübesi",
  "Çiftçi Harun Bey buğdayını biçerken tarlanın ortasında, içinde yavrular bulunan bir kuş yuvası görmüştür. Yağmur yaklaştığı için ürünü bugün toplaması gerekmektedir.\n\n**Hem ürünü kurtaran hem de merhamete uygun olan davranış hangisidir?**",
  S("D", "Yuvanın çevresini biçmeyip tarlanın kalanını toplamak", "Yavrular uçana kadar tarlayı biçmeden beklemek", "Yavruları korur; yaklaşan yağmurda ürünün tamamı ziyan olur.", "Yavruları yol kenarına bırakıp tarlanın tamamını biçmek", "Ürünü kurtarır; anneden ayrılan yavruların zarar göreceğini düşünmez.", "Kuşların kaçması için gürültü yapıp biçmeye devam etmek", "Kaçabilecek kuşları düşünür; yavrular uçamaz."),
  "Merhametli kişi, işini yaparken başka bir canlıya zarar vermemenin yolunu arar.", "Yuva küçük bir yer kaplıyor; çevresi bırakılınca hem yavrular hem ürün korunuyor.", "Uygun davranış D'dir.", zorluk="orta"),
17: on("Merhamet hayvanlara, bitkilere, yaşlılara ve afetzedelere yönelebilir.", "a: battaniye (afetzede), b: susuz köpek (hayvan), c: komşunun alışverişi (yaşlı), d: fidan (bitki).", "Eşleştirme 1-b, 2-d, 3-c, 4-a'dır.",
  G("ABD", "Battaniye göndermek ile köpeğe su vermeyi yer değiştirir.", "Fidanı sulamak ile yaşlının alışverişini taşımayı yer değiştirir.", "Köpeğe su vermek ile yaşlının alışverişini taşımayı yer değiştirir.")),
18: on("Merhamet, başkasının acısını yürekte duymakla başlar ve yardıma dönüşür.", "Boşluktan önce sıkıntıyı görme, sonra yardıma koşma var.", "Boş kutuya “Acıyı yürekte duyma” yazılır.",
  S("D", "Acıyı yürekte duyma", "Yapılan yardımı anlatma", "Sırayı bozar; yardım henüz yapılmamıştır.", "Sorumluyu arayıp bulma", "Yardımdan önce suçlu aramayı gerekli sanır; bu, merhamete götürmez.", "Yardımın karşılığını düşünme", "Yardımı çıkara bağlar; merhamet karşılık beklemez.")),
19: on("Merhamet, incinen kişiyi yalnız bırakmamak ve incinmesini durdurmaya çalışmaktır.", "Küçük çocuğun kalemleri düşmüş, birkaç öğrenci onunla alay ediyor.", "Can hem kalemleri toplamaya yardım etmeli hem alay edenleri uyarmalıdır.",
  S("B", "Kalemleri toplamasına yardım edip alay edenleri uyarmak", "Çocuğa kalemlerini düşürmemesi için dikkatli olmasını söylemek", "Öğüt vermeyi yardım sanır; incinen çocuğu suçlu duruma düşürür.", "Alay edenlerin de bir eşyasını düşürüp onlara gülmek", "Karşılık vermeyi adalet sanır; bir kişiyi daha incitir.", "Zil çalınca olanları ailesine anlatmak için beklemek", "Olayı duyurmayı yeterli sayar; çocuk o anda yalnız kalır.")),
20: on("Hayvanı aç, susuz ve hapis bırakmak merhamete aykırıdır ve kişiyi sorumlu kılar.", "Hadiste kediyi hapsedip aç bırakan kadının azaba uğradığı bildirilir; akışta serçe bırakılıyor.", "Yemi verilmeyen hayvanın hapsedilebileceği söylenemez.",
  S("A", "Hayvanı yem vermeden kapatmakta bir sakınca yoktur.", "Hayvana kötü davranan kişi bundan sorumludur.", "“Azaba uğradı” sözünün sorumluluk bildirdiğini görmez; yargı söylenebilir.", "Serçenin kanat çırpması sıkıntı çektiğini gösterir.", "Akışın ikinci adımını atlar; yargı söylenebilir.", "Kafesi açmak merhamete uygun bir davranıştır.", "Son iki adım arasındaki ilişkiyi kurmaz; yargı söylenebilir."),
  kok="Kaan'ın serçeyle yaşadıkları akış şemasında gösterilmiştir. Öğretmeni şemanın altına şu hadisi yazmıştır:\n\nPeygamberimiz şöyle buyurmuştur: " + AYET.KEDIHADIS + "\n\n**Akış şeması ve hadisle ilgili hangisi <u>söylenemez</u>?**"),
21: yen("KG12", "kalbin kulağı benzetmesi", "49 ile aynı kavram haritası boşluğu",
  "Şiir yazan Eylül, merhameti “kalbin kulağı” diye anlatmıştır. Öğretmeni, “Kulak nasıl sesi duyarsa merhamet de başkasının acısını duyar.” diyerek benzetmeyi beğenmiştir.\n\n**Bu benzetme merhametin hangi yönünü anlatır?**",
  S("A", "Söylenmese bile bir sıkıntıyı fark etmeyi", "Yapılan iyiliği başkalarına duyurmayı", "“Duymak” sözünü duyurmakla karıştırır; benzetme acıyı fark etmeyi anlatır.", "Yardım için uzun süre emek vermeyi", "Merhametin sonraki adımını seçer; benzetme duymakla ilgilidir.", "Yardım isteyenleri sırayla dinlemeyi", "Benzetmeyi gerçek dinleme sanır; kalbin duyduğu, söylenmeyen acıdır."),
  "Merhametli kişi, başkasının acısını o söylemeden de sezer.", "Kulak sesi, merhamet acıyı duyar; ortak yön fark etmektir.", "Benzetme, söylenmese bile sıkıntıyı fark etmeyi anlatır.", zorluk="orta"),
22: on("Merhamet, canlıya zarar vermemeyi ve sıkıntısında yanında olmayı gerektirir.", "I kediyi koruyor, II yavruları yuvasından ayırıyor, III hasta arkadaşına destek oluyor.", "I ve III merhamete örnektir.",
  G("ABD", "Merhameti hayvanlarla sınırlar, hasta arkadaşa desteği atlar.", "Yavruları eve götürmeyi koruma sanır; yuvaları bozulmuş, anneden ayrılmışlardır.", "Üç davranışı da iyi niyetli sayar, bozulan yuvayı atlar.")),
23: on("Merhamet, acı çeken canlıya yapabileceği yardımı ulaştırmaktır.", "2. seçenekte Ahmet bir büyüğüne haber verip kuşun tedavisine yardımcı oluyor.", "Uygun olan 2. seçenektir; kuşun acısını dindirmeye çalışır.",
  S("C", "2. seçenek; kuşun acısını dindirmeye çalışır.", "1. seçenek; kuşun kendi kendine iyileşmesini sağlar.", "Dokunmamayı yardım sanır; kanadı yaralı kuş uçup yiyecek bulamaz.", "2. seçenek; kuşu evinde beslemek için alır.", "Seçeneği bulur, amacı yanlış okur; şemada tedavi yazılıdır.", "1. seçenek; yardım işini büyüklere bırakır.", "Ahmet'in bu seçenekte kimseye haber vermediğini atlar.")),
24: yen("KG8", "çadır kente koli seçimi", "12, 42 ve O4 ile aynı koli sayımı",
  "Kış ayında kurulan bir çadır kentten “Bebekli aileler için ısıtacak eşya ve mama gerekiyor.” mesajı gelmiştir. Dört sınıfın hazırladığı koliler tabloda verilmiştir.\n\n**İhtiyacı karşılayan ve alanı incitmeyecek koli hangisidir?**",
  S("A", "1. koli", "2. koli", "Mont ve mamayı görür; yırtık eşya vermenin alan kişiyi inciteceğini atlar.", "3. koli", "Eşyaların yeni olmasına bakar; yazlık giysi kışın ısıtmaz.", "4. koli", "Battaniyeyi görür; tarihi geçmiş mama bebeğe zarar verir."),
  "Merhamet, kişinin gerçek ihtiyacını düşünmek ve verirken onurunu korumaktır.", "2'de yırtık mont, 3'te yazlık giysi, 4'te tarihi geçmiş mama var; 1 iki ihtiyacı da karşılıyor.", "Uygun koli 1'dir.", uyaran="tablo", zorluk="orta",
  g=ciz(tablo, "Sınıfların kolileri", ["Koli", "Giyecek ve örtü", "Yiyecek"], [["1", "Yeni battaniye", "Bebek maması"], ["2", "Yırtık mont", "Bebek maması"], ["3", "Yeni yazlık tişört", "Bebek maması"], ["4", "Yeni battaniye", "Tarihi geçmiş mama"]], gen=[.5, 1.3, 1.3])),
25: on("Merhamet; hayvana, yaşlıya ve hastaya iyilik etmekle görülür.", "1, 3 ve 5 merhamete uygun; 2 fidana, 4 kuşa, 6 kardeşe zarar veriyor.", "Panoda 1, 3 ve 5 kalmalıdır.",
  G("ACD", "Fidanı koparmayı zararsız sayar, hasta ziyaretini atlar.", "Kuşun kafeste beslendiğini sanır; kartta aç bırakıldığı yazılıdır.", "İstenenin tersini seçer; bunlar kaldırılacak kartlardır.")),
26: yen("KG3", "işaret diliyle günaydın", "4, 16 ve 43 ile aynı kedi görev çizelgesi",
  "6-B sınıfına işitme engelli bir öğrenci gelecektir. Sınıftakiler, “Teneffüste kimseyle konuşamazsa kendini çok yalnız hisseder.” diye düşünüp bir hafta boyunca işaret diliyle selamlaşmayı ve tanışmayı öğrenmiştir.\n\n**Öğrencileri bu davranışa yönelten nedir?**",
  S("B", "Başkasının güçlüğünü duyup onu azaltma isteği", "Yeni bir dil öğrenip başarılı olma isteği", "Öğrenilen işaret diline bakar, bunun kimin için öğrenildiğini atlar.", "Yaptıkları iyiliğin karşılığını alma isteği", "İyiliği çıkara bağlar; metinde beklenen bir karşılık yoktur.", "Sınıf kurallarına eksiksiz uyma isteği", "Davranışı zorunlu görev sanır; karar öğrencilerin düşüncesinden doğmuştur."),
  "Merhamet, kendini başkasının yerine koyup onun güçlüğünü azaltmaya çalışmaktır.", "Öğrenciler yeni arkadaşlarının yalnızlığını düşünmüş, bunun için işaret dili öğrenmiş.", "Onları yönelten, güçlüğü duyup azaltma isteğidir.", zorluk="orta"),
27: yen("KG7", "orman yolu levhası", "6, 7 ve 33 ile aynı simge-örnek eşlemesi",
  "Bir orman yoluna, sürücülerin dikkatini çekmek için bir uyarı levhası konmuştur.\n\n**Levhayı koyanların merhameti hangi davranışla görülmektedir?**",
  S("A", "Canlılar zarar görmesin diye önlem almakla", "Yaralanan canlıları tedavi ettirmekle", "Merhameti yaralıya yardımla sınırlar; levha kazayı önlemek içindir.", "Aç kalan canlılara yiyecek ulaştırmakla", "Hayvanlara iyiliği beslemek sanır; levhada yiyecek geçmez.", "Terk edilen canlıları sahiplenmekle", "Geçen kirpileri evsiz sanır; orman onların yaşam alanıdır."),
  "Canlıyı tehlikeden önceden korumak da merhamettir.", "Levhada kirpilerin yoldan geçtiği ve yavaş gidilmesi gerektiği yazıyor.", "Merhamet, önlem alma davranışıyla görülmektedir.", zorluk="kolay",
  g=ciz(C.afis, "YAVAŞ!", ["Kirpiler bu yoldan geçiyor.", "Hız sınırı: 30 km/sa", "Gece daha dikkatli olunuz."])),
28: on("Merhamet insana, hayvana ve bitkiye yönelebilir; canlıyı aç bırakmak ise eziyettir.", "1 hayvana, 2 bitkiye, 3 ve 5 insana merhamet; 4 ve 6 merhamete aykırı.", "I ve III doğru, II yanlıştır.",
  G("ABD", "Hayvana yardımı görür, tablodaki insan ve bitki örneklerini atlar.", "Kuşa bakıldığını sanır; tabloda aç bırakıldığı yazılıdır.", "Aç bırakmayı merhamet sayar, sokak hayvanını beslemeyi atlar.")),
29: on("Rahmân ve Rahîm isimleri, Allah'ın sonsuz merhametini bildirir.", "Besmelede “Rahmân ve Rahîm olan Allah” deniyor; iki isim de rahmet köküyle ilgilidir.", "Bu isimler Allah'ın merhametini anlatır.",
  G("BCD", "Her şeye gücü yetmeyi anlatan Kadîr ismiyle karıştırır.", "Her şeyi bilmeyi anlatan Alîm ismiyle karıştırır.", "Yaratmayı anlatan Hâlık ismiyle karıştırır.")),
30: on("Zarar gören bitki, korunursa toparlanır; ilgisiz bırakılırsa zayıflar.", "1. fidan bağlanıp sulanmış, yeşermiş; 2. fidana hiçbir şey yapılmamış.", "2. fidanın kuruması beklenir.",
  S("A", "Zayıfladı ve kurumaya başladı.", "1. fidan gibi yeniden yeşerdi.", "Desteğin ve suyun etkisini hesaba katmaz; iki fidana farklı davranılmıştır.", "Kırılmadan önceki hâline döndü.", "Zamanın tek başına iyileştireceğini sanır, bakımın gerekliliğini atlar.", "1. fidandan daha uzun oldu.", "Dokunulmayan bitkinin güçlü büyüyeceğini sanır; fidan kırıktır.")),
31: on("Hadis, küçüklere merhameti ve büyüklere saygıyı birlikte öğütler.", "Elif 78, 80 ve 75 yaşındaki komşularına yardım etmiş.", "Davranış, büyüklere saygı gösterme bölümüne uygundur.",
  S("D", "Büyüklere saygı gösterme", "Küçüklere merhamet etme", "Merhamet sözüne bakar; tablodaki kişiler yaşça büyüktür.", "Komşuya ikramda bulunma", "Komşuluğu düşünür; hadiste ikram geçmez.", "Akrabayı ziyaret etme", "Dede ve nine sözlerini akraba sanır; hadiste akraba ziyareti geçmez.")),
32: yen("KG15", "merhamet anketi", "10, 47 ve O8 ile aynı barınak verisi",
  "Sınıfta 30 öğrenciye “Merhamet kimlere gösterilir?” diye sorulmuş, her öğrenci bir yanıt vermiştir. Yanıtlar grafikte gösterilmiştir.\n\n**Merhametin kapsamını doğru bilen kaç öğrenci vardır?**",
  S("B", "8", "12", "Merhameti insanlarla sınırlar; hayvanlar ve bitkiler de canlıdır.", "10", "Hayvanları ekler, bitkilere merhameti unutur.", "18", "Hayvanları anan iki yanıtı toplar; bunlardan biri bitkileri dışarıda bırakır."),
  "Merhamet insanları, hayvanları ve bitkileri kapsar; bütün canlılara gösterilir.", "“Bütün canlılara” yanıtını 8 öğrenci vermiş; öteki yanıtlar kapsamı daraltıyor.", "Kapsamı doğru bilen 8 öğrenci vardır.", uyaran="grafik", zorluk="orta",
  g=ciz(C.sutun, ["Yalnız insanlara", "İnsan ve hayvanlara", "Bütün canlılara"], {"": [12, 10, 8]}, "Öğrenci sayısı", ymax=14, adim=2)),
33: yen("KG8", "yemeğini getiremeyen arkadaş", "6, 7 ve 27 ile aynı simge-örnek eşlemesi",
  "Ömer, sıra arkadaşının üç gündür öğle yemeği getirmediğini ve bunu belli etmemeye çalıştığını fark etmiştir. Ona yardım etmek ama onu utandırmamak istemektedir.\n\n**Ömer'in bu amacına en uygun davranış hangisidir?**",
  S("C", "“Annem fazla koymuş, birlikte yiyelim mi?” demek", "“Üç gündür aç duruyorsun, neyin var?” diye sınıfta sormak", "İlgi göstermeyi yeterli sayar; herkesin duyması arkadaşını utandırır.", "Sınıfta onun için para toplayıp kendisine vermek", "Yardımın miktarına bakar; gizlemek istediği durum herkese duyurulur.", "Bir gün kendisinin yardım istemesini beklemek", "Utandırmamak için susar; arkadaşı aç kalmaya devam eder."),
  "Merhamet, yardımı karşısındakinin gönlünü incitmeden yapmayı da gerektirir.", "Arkadaşı durumunu gizliyor; paylaşma teklifi hem yemeği sağlıyor hem durumu açığa vurmuyor.", "Uygun davranış C'dir.", zorluk="zor"),
34: on("Ayette müminlerin birbirine iki değeri öğütlediği bildirilir.", "“Sabrı tavsiye edenler” ve “merhameti tavsiye edenler” deniyor.", "Bu değerler sabır ve merhamettir.",
  G("ACD", "Sabrı bulur, merhameti cömertlikle karıştırır; ayette cömertlik geçmez.", "Merhameti bulur, ikinci değer yerine başka bir öğüdü yazar.", "Sabrı bulur, merhamet yerine önceki ünitenin değerini yazar.")),
35: on("Merhamet acıyı duyup yardım etmeyi kapsar; hayvana eziyet ve bitkiye zarar onunla bağdaşmaz.", "I doğru (D), II yanlış (Y), III yanlış (Y). Ağaçta D, Y, Y yolu izlenir.", "Melis 4 numaralı çıkışa ulaşır.",
  G("ABC", "III. yargıyı doğru sayar; bitkilere merhameti düşünmez.", "II. yargıyı doğru sayar; eziyetin merhamete aykırı olduğunu atlar.", "I. yargıyı yanlış sayar; merhametin tanımını bilmez.")),
36: yen("KG5", "yük taşıyan eşek", "1, 8, 20 ve 40 ile aynı serçe ve kafes",
  "Rıfat Amca, tarladaki dört çuvalı eşeğiyle köye taşıyacaktır. Eşek iki çuvalla rahat yürümekte, dört çuvalla zorlanmaktadır. Komşusu “Hepsini yükle, tek seferde bitsin.” demiştir.\n\n**Merhametli davranan Rıfat Amca ne yapmalıdır?**",
  S("A", "İkişer çuvalla iki sefer yapıp arada hayvanı dinlendirmeli", "Dört çuvalı yükleyip hayvanı yolda yavaş yürütmeli", "Yavaş yürümenin yükün ağırlığını giderdiğini sanır.", "Dört çuvalı yükleyip köyde hayvana bol yem vermeli", "Sonradan verilen yemi eziyetin karşılığı sayar.", "Hayvana yük koymayıp çuvalları tarlada bırakmalı", "Merhameti hayvandan hiç yararlanmamak sanır; iki çuvalı rahat taşıyor."),
  "Hayvandan yararlanan kişi, ona gücünün üstünde yük yüklememelidir.", "Eşek iki çuvalı rahat taşıyor, dört çuvalda zorlanıyor.", "Rıfat Amca iki sefer yapmalı, hayvanı dinlendirmelidir.", zorluk="orta"),
37: on("Hayvanlara, bitkilere ve yaşlılara iyi davranmak merhametin parçasıdır.", "Emre sokak hayvanlarını düşünmeye gerek olmadığını yazmış.", "Yanlış düşünce Emre'nindir.",
  G("BCD", "Kuşların kışın kendi başına yiyecek bulacağını sanır; Ada'nın düşüncesi doğrudur.", "Bitkileri merhametin dışında tutar; Zeynep'in düşüncesi doğrudur.", "Yaşlılara yardımı görev saymaz; Can'ın düşüncesi doğrudur.")),
38: on("Merhamet, haksızlığa ortak olmadan başkasının sıkıntısını hafifletmektir.", "Arkadaşı üzgün; ancak kopya vermek öteki öğrencilere haksızlık olur.", "Kerem kopya vermemeli, sonra arkadaşıyla ders çalışmalıdır.",
  S("C", "Kopya vermeyip sınavdan sonra birlikte ders çalışmak", "Üzülmesin diye yalnız bir sorunun cevabını göstermek", "Az kopyayı merhamet sayar; tek soru da haksızlıktır.", "Kopya vermeyip sınavdan sonra konuyu hiç açmamak", "Adil davranmayı yeterli bulur, arkadaşını üzüntüsüyle bırakır.", "Kendi kâğıdını boş verip arkadaşıyla aynı notu almak", "Üzüntüye ortak olmayı yardım sanır; bu, arkadaşına konuyu öğretmez.")),
39: yen("KG3", "itfaiye haberi", "9, 31 ve O13 ile aynı yaşlı komşu alışverişi",
  "Yerel gazetede bir haber yayımlanmıştır. Haberi okuyan Defne, itfaiyecilerin davranışını merhamet kavramıyla açıklayacaktır.\n\n**Defne haberden merhametle ilgili hangi sonucu çıkarır?**",
  S("A", "Küçük bir canlının acısı için de emek verilir.", "Merhamet, görevi bu olan kişilerden beklenir.", "Yalnız itfaiyecilere bakar; onları çağıran, sesleri duyan bir çocuktur.", "Merhamet, tehlike geçince duyulan üzüntüdür.", "Merhameti duyguyla sınırlar; haberde bir saatlik çalışma anlatılıyor.", "Merhamet, yardım edenin tanınmasını sağlar.", "Haberin yayımlanmasını yardımın amacı sanır."),
  "Merhamet, canlının büyüğünü küçüğünü ayırmadan sıkıntısını gidermeye çalışmaktır.", "Beş ördek yavrusu için bir saat çalışılmış, yavrular annelerine verilmiş.", "Sonuç, küçük bir canlının acısı için de emek verileceğidir.", zorluk="orta",
  g=ciz(form, "Yavrular annelerine kavuştu", [("Olay", "Beş ördek yavrusu su kanalına düştü."), ("Fark eden", "Sesleri duyan bir çocuk itfaiyeyi aradı."), ("Çalışma", "Ekip bir saat uğraşıp yavruları çıkardı."), ("Sonuç", "Yavrular anne ördeğin yanına bırakıldı.")], sol=100)),
40: yen("KG6", "yalnız öğrencinin gülümsemesi", "1, 11 ve O2 ile aynı kışın yem kabı",
  "Okula yeni gelen Ilgaz'ın yaşadığı değişim, bir öğrencinin merhametiyle başlamıştır. Rehber öğretmen bu değişimi sondan başa doğru bir akışla göstermiş, ilk adımı boş bırakmıştır.\n\n**Değişimi başlatan merhametli adım hangisidir?**",
  S("D", "Bir öğrencinin onun yalnızlığını fark edip üzülmesi", "Öğretmenin Ilgaz'a derslerdeki başarısını sorması", "Okulla ilgili bir olay seçer; bu, oyuna çağrılmaya yol açmaz.", "Ilgaz'ın teneffüslerde sınıftan çıkmamayı seçmesi", "Yalnızlığı sürdüren davranışı, yardımı başlatan adım sanır.", "Sınıfın oyunda kazanmak için oyuncu araması", "Çağrıyı çıkara bağlar; öğretmen merhametle başlayan bir zincir anlatıyor."),
  "Merhametli davranış, başkasının sıkıntısını fark edip yürekte duymakla başlar.", "Geriye doğru gidince arkadaşlık, oyuna katılma ve davet var; daveti doğuran, yalnızlığın fark edilmesidir.", "Zinciri başlatan adım D'dir.", zorluk="zor",
  kok_tipi="olumlu",
  g=ciz(C.akis, ["Ilgaz okula severek gelir.", "Ilgaz yeni arkadaşlar edinir.", "Ilgaz oyuna çağrılır.", "?"])),
41: on("Merhamet; dayanışmayı, insanların yakınlaşmasını ve canlıların korunmasını sağlar.", "I toplumu, II insan ilişkilerini, III bütün canlıları anlatıyor.", "Üç yargı da doğrudur.",
  G("ACD", "Merhameti insanlar arasında düşünür, canlıların korunmasını atlar.", "Yalnız yardımlaşmayı görür; yakınlaşma ve canlıları koruma sonuçlarını atlar.", "Yakınlaşma ile korumayı bulur, dayanışmaya etkisini atlar.")),
42: yen("KG2", "merhamet mi çıkar mı", "12, 24 ve O4 ile aynı deprem kolisi",
  "Belediye, “Merhametli Şehir” sergisi için gönderilen dört fotoğrafın açıklamalarını incelemektedir. Birinde canlıya duyulan şefkat değil, kişinin kendi çıkarı öne çıkmaktadır.\n\n**Hangi açıklama merhamete örnek <u>sayılamaz</u>?**",
  S("D", "Müşteri çekmek için vitrine yavru kediler koyan mağaza sahibi", "Sıcak günlerde duvarının dibine su kabı bırakan market sahibi", "Market sahibi olmasını çıkar sayar; su kabı susuz hayvanlar içindir.", "Donmasın diye genç ağaçların gövdesini saran park görevlisi", "Görev gereği yapılanı merhamet saymaz; ağaç zarar görmekten korunuyor.", "Yağmurda ıslanan satıcıya şemsiyesini uzatan öğrenci", "Küçük bir yardımı merhametten saymaz; öğrenci başkasının sıkıntısını gidermiştir."),
  "Merhamette amaç, canlının sıkıntısını gidermektir; canlıyı kendi çıkarı için kullanmak merhamet değildir.", "Mağaza sahibi yavruları müşteri çekmek için sergiliyor; ötekiler bir canlıyı korumak istiyor.", "Merhamete örnek sayılamayan D'dir.", zorluk="orta"),
43: on("Hadis, susuz bir köpeğe su veren kişiyi Allah'ın bağışladığını bildirir.", "Apartman sakinleri kediye barınak, mama ve su sağlıyor; hadisteki kişi de susuz köpeğe yardım etmiş.", "Davranış Allah'ın rızasını kazanmaya vesile olabilir.",
  S("C", "Allah'ın rızasını kazanmaya vesile olabilir.", "Kediye yapıldığı için hadisin konusuna girmez.", "Hadisi köpekle sınırlar; anlatılan, hayvana merhametin değeridir.", "Susuz hayvana yapılmadıkça değer taşımaz.", "Merhameti su vermekle sınırlar; barınak ve mama da ihtiyaçtır.", "Tek kişi yapmadığı için sevabı azalır.", "Hadisteki kişinin yalnız olmasını koşul sanır; birlikte yapılan iyilik de değerlidir.")),
44: on("Merhamet, yalnız kalanın duygusunu anlayıp ona yakınlık göstermektir.", "2. seçenekte Elif yeni öğrenciyi oyuna çağırıp okulu tanıtıyor.", "Uygun olan 2. seçenektir; yalnızlığını gidermeye çalışır.",
  S("B", "2. seçenek; onun yalnızlığını gidermeye çalışır.", "1. seçenek; onun alışması için zaman tanır.", "İlgisizliği düşünceli davranmak sanır; öğrenci teneffüslerde yalnız kalıyor.", "2. seçenek; oyunda eksik kalan yeri doldurur.", "Seçeneği bulur, daveti çıkara bağlar; şemada böyle bilgi yoktur.", "1. seçenek; kendi arkadaşlarını kırmaz.", "Yeni birini çağırmayı arkadaşlarına haksızlık sayar.")),
45: yen("KG14", "okul sahasında küçükler", "31 ile aynı hadis; soru tek kelimeyi okutuyordu",
  "Yedinci sınıf öğrencisi Barış, teneffüste sahaya indiğinde birinci sınıfların top oynadığını görmüştür. Saha herkese açıktır. Barış şu hadisi hatırlamıştır:\n\nPeygamberimiz şöyle buyurmuştur: " + AYET.KUCUKLER + "\n\n**Barış'ın bu hadise en uygun davranışı hangisidir?**",
  S("B", "Sahayı sırayla kullanmayı önerip onlara pas vermeyi göstermek", "Büyük oldukları için sahanın kendilerine ait olduğunu anlatmak", "Büyüklere saygı bölümünü ayrıcalık sanır; saha herkese açıktır.", "Oyunlarına katılıp topu onlara hiç vermeden gol atmak", "Birlikte oynamayı yeterli sayar; küçükler oyunun dışında kalır.", "Toplarını alıp teneffüs bitince geri vereceğini söylemek", "Geri vermeyi yeterli sayar; küçüklerin oyununu bozar."),
  "Hadis, büyüklerin küçüklere merhametle davranmasını ister; güçlü olan, gücünü küçüğü ezmek için kullanmaz.", "Barış sahayı paylaşıyor ve küçüklere oyunu öğretiyor.", "Uygun davranış B'dir.", zorluk="orta"),
46: on("Başkasının acısını duyup ona yardım eden kişi merhametlidir.", "Defne üzülenle birlikte üzülüyor, yardım ediyor, aç hayvanın yanından geçemiyor.", "Belirgin özelliği merhametli olmasıdır.",
  S("A", "Merhametli olması", "Kararlı olması", "“Yardım etmeden duramaz” sözünü inatçılık ya da kararlılık sanır.", "Doğru sözlü olması", "Arkadaşlarının ona güvendiğini düşünür; metinde söz ve doğruluk geçmez.", "Sabırlı olması", "Üzülmeyi zorluğa dayanmak sanır; Defne hemen yardıma koşuyor.")),
47: yen("KG13", "huzurevi ziyareti", "10, 32 ve O8 ile aynı barınak verisi",
  "Bir huzurevinde kalan dört yaşlının geçen ayki ziyaretçi sayıları grafikte verilmiştir. Öğrencilerin zamanı bir kişiyi uzun süre ziyaret etmeye yetmektedir. Öğrenciler, en yalnız kalan kişinin yanında olmak istemektedir.\n\n**Öğrenciler kimi, hangi düşünceyle ziyaret etmelidir?**",
  S("C", "Sabri Dede'yi; yalnızlığını paylaşmak için", "Nuri Dede'yi; ziyaretçiye alışık olduğu için", "En çok ziyaret edileni seçer; amaç yalnız kalanın yanında olmaktır.", "Emine Nine'yi; en az ziyaret edilen o olduğu için", "Sıfırı gözden kaçırır; Sabri Dede'nin hiç ziyaretçisi olmamıştır.", "Sabri Dede'yi; kalabalık olmayan odasını görmek için", "Kişiyi doğru bulur, ziyareti merak gidermeye bağlar."),
  "Merhamet, sıkıntısı en çok olanı fark edip onun yanında olmaktır.", "Nuri Dede 6, Hatice Nine 4, Emine Nine 2, Sabri Dede 0 kez ziyaret edilmiş.", "Öğrenciler, yalnızlığını paylaşmak için Sabri Dede'yi ziyaret etmelidir.", uyaran="grafik", zorluk="orta",
  g=ciz(C.sutun, ["Nuri Dede", "Hatice Nine", "Sabri Dede", "Emine Nine"], {"": [6, 4, 0, 2]}, "Ziyaretçi sayısı", ymax=7, adim=1)),
48: yen("KG10", "ağaca kazınan isimler", "3, 30 ve O11 ile aynı kırık fidan",
  "Piknikte Ayaz, çakıyla bir ağacın kabuğuna adını kazımaya başlamış; “Ağaç konuşmaz, ağlamaz; merhamet hayvanlar ve insanlar içindir.” demiştir.\n\n**Ayaz'ın düşüncesinin yanlış olduğunu gösteren açıklama hangisidir?**",
  S("B", "Ağaç da Allah'ın yarattığı bir canlıdır ve yarası ona zarar verir.", "Ağaca kazınan yazı zamanla silinir ve kimse okuyamaz.", "Yazının kalıcılığına bakar; ağacın zarar görmesine değinmez.", "Ağacın meyvesi varsa ona zarar verilmemesi gerekir.", "Merhameti insanın yararına bağlar; meyvesiz ağaç da canlıdır.", "Ağaca başkasının değil, sahibinin adı kazınabilir.", "Sorunu mülkiyet sanır; ağaç yine yaralanır."),
  "Merhamet bütün canlılara yönelir; bitkiler de canlıdır.", "Ayaz merhameti sesini duyduğu canlılarla sınırlıyor; ağaç ses çıkarmasa da zarar görür.", "Doğru açıklama B'dir.", zorluk="orta"),
49: on("Merhamet; hastalara, hayvanlara, bitkilere ve yaşlılara yönelebilir.", "Boş dalın altındaki örnek “Kırık fidanı desteklemek”; fidan bir bitkidir.", "Boş dala “Bitkiler” yazılır.",
  G("ABC", "Ağaçtaki kuşları düşünür; örnekte korunan canlı fidandır.", "Kırılmayı afetle ilişkilendirir; örnekte insana yardım yoktur.", "Fidanı bakıma muhtaç bir çocuğa benzetir; örnek gerçek bir fidanla ilgilidir.")),
50: yen("KG5", "köpekten korkan öğrenci", "37 ile aynı dört mesaj kurgusu",
  "Köpeklerden çok korkan Ada, okul yolunda derin bir çukura düşmüş ve çıkamayan bir köpek görmüştür. Ne korkusunu yenebilmekte ne de köpeğin sesine kayıtsız kalabilmektedir.\n\n**Ada'nın hem merhametli hem de güvenli davranışı hangisidir?**",
  S("A", "Uzakta durup belediyenin ilgili ekibine haber vermek", "Korkusuna rağmen çukura inip köpeği çıkarmaya çalışmak", "Merhamet için kendini tehlikeye atmak gerektiğini sanır.", "Köpekleri seven birinin oradan geçmesini beklemek", "Merhametin o canlıyı sevenlerin işi olduğunu düşünür; yardım gecikir.", "Çukura yaklaşmadan yiyecek atıp yoluna devam etmek", "Açlığı düşünür; köpeğin asıl sıkıntısı çukurdan çıkamamasıdır."),
  "Merhametli olmak için o canlıyla yakın olmak gerekmez; gücünün yettiği yoldan yardım edilir.", "Ada korkuyor ama köpeğin sıkıntısını duyuyor; ekip çağırmak hem köpeği kurtarır hem onu korur.", "Uygun davranış A'dır.", zorluk="orta"),
}
O = {
1: oo(("Merhamet kavramını kendi cümlenizle tanımlayınız.", "Başkasının acısını yürekte duymak ve onu gidermeye çalışmak.", 2, (1, "Yalnız “acımak” ya da yalnız “yardım etmek” yazan cevap 1 puan alır.")),
  ("Yalnızca üzülmenin merhamet için yeterli olup olmadığını bir örnekle açıklayınız.", "Yeterli değildir. Örnek: Ağlayan arkadaşına üzülüp yanından geçen değil, yanına oturup derdini dinleyen kişi merhametlidir.", 4, (2, "“Yeterli değildir” yazıp yardım içeren bir örnek vermeyen cevap 2 puan alır."))),
2: oo(("Resimdeki merhamet davranışını, giderilen ihtiyaçla birlikte yazınız.", "Kar yüzünden yiyecek ve su bulamayan kuşlara yem ve su bırakılmıştır.", 3, (1, "“Kuşları beslemek” yazıp kışın yiyecek bulamamalarıyla ilişki kurmayan cevap 1 puan alır.")),
  ("Aynı kuşlar için yaz aylarında yapılabilecek bir merhamet davranışını nedeniyle yazınız.", "Örnek: Gölge bir yere temiz su kabı koymak; çünkü sıcakta su kaynakları kurur ve kuşlar susuz kalır.", 3, (1, "Bir davranış yazıp yaz mevsimindeki ihtiyaçla ilişkilendirmeyen cevap 1 puan alır.")),
  istem="A snowy garden in winter, daytime. A bare tree with one wooden bird feeder full of seeds hanging from a branch by a string. On the snowy ground under it stands one shallow bowl of water. Three brown sparrows: one sitting on the feeder, two standing on the ground next to the bowl. Everything touches a surface or hangs from the branch. No people, no writing."),
3: oo(("Besmelede geçen iki ismin ortak olarak anlattığı özelliği yazınız ve bu özelliğin bir belirtisine örnek veriniz.", "Allah'ın merhameti (1 puan). Örnek: Bütün canlılara rızık vermesi, tövbe edeni bağışlaması (1 puan).", 2, (1, "“Merhamet” yazıp Allah'ın merhametine örnek vermeyen cevap 1 puan alır.")),
  ("Bir işe besmeleyle başlayan kişinin o işi yaparken nasıl davranması gerektiğini bir örnekle açıklayınız.", "Örnek: Bahçesini besmeleyle çapalayan kişi, Allah'ın merhametini hatırlayıp solucanlara ve fidanlara zarar vermemeye dikkat eder.", 4, (2, "“Merhametli davranır” yazıp yapılan işle ilgili bir davranış göstermeyen cevap 2 puan alır."))),
4: oo(("Resimde merhametin kimlere yöneldiğini bir ipucuyla yazınız.", "Afet yaşayan insanlara; çadırlar ve yardım kolileri bunu gösteriyor.", 2, (1, "“Afetzedelere” yazıp resimdeki çadır ya da kolileri belirtmeyen cevap 1 puan alır.")),
  ("Çadırda yaşayan bir çocuğun hem bedenini hem duygularını düşünerek birer yardım öneriniz.", "Beden: battaniye, mont, sıcak yemek. Duygu: mektup yazmak, oyuncak göndermek, birlikte oyun etkinliği yapmak. (Her biri 2 puan.)", 4, (2, "İki yardımı da eşya ve yiyecekten seçen, duygusal ihtiyacı düşünmeyen cevap 2 puan alır.")),
  istem="A temporary camp after an earthquake in winter: two rows of plain white tents on flat ground, light snow. In front of the nearest tent, on a wooden pallet, stand six closed cardboard boxes in a neat stack and two folded grey blankets on top of a separate box. Cloudy daylight. No people, no writing, no logos or flags, no damaged buildings."),
5: oo(("Hadisteki boşluğu doldurunuz ve bu sözün kimleri kapsadığını yazınız.", "Yerdekilere (1 puan); insanlar, hayvanlar ve bitkiler (1 puan).", 2, (1, "Boşluğu dolduran ama yalnız insanları yazan cevap 1 puan alır.")),
  ("Hadisin ana fikrini, okulda karşılaşabileceğiniz bir olayla açıklayınız.", "Örnek: Kolu kırılan arkadaşının çantasını taşıyan öğrenci, yeryüzündeki bir kula merhamet eder ve Allah'ın merhametini umar.", 4, (2, "Merhamet edenin merhamet göreceğini yazıp okuldan bir olay göstermeyen cevap 2 puan alır."))),
6: oy("KG9", "hediye istenen kaplumbağa", "Test 8, 20 ve 36 ile aynı kafesteki serçe", "Meriç, doğum gününde hediye olarak bir su kaplumbağası istemektedir. Ailesi, “Önce ona iyi bakıp bakamayacağımızı düşünelim.” demiştir.",
  ("Merhametli bir kişi olarak Meriç'in hayvanı almadan önce kendisine sorması gereken iki soruyu yazınız.", "Örnek: “Ona uygun yaşam yerini ve temiz suyu sağlayabilir miyim? Tatile gittiğimizde ona kim bakacak?” (Her biri 1 puan.)", 2, (1, "Hayvanın bakımıyla ilgili yalnız bir soru yazan cevap 1 puan alır.")),
  ("Hevesi geçince kaplumbağayı bir parka bırakmanın merhamete uygun olup olmadığını açıklayınız.", "Uygun değildir; hayvan alışık olmadığı yerde yiyecek ve barınak bulamayabilir. Onu alan kişi bakımından da sorumludur.", 4, (2, "“Uygun değildir” yazıp hayvanın göreceği zararı ya da kişinin sorumluluğunu açıklamayan cevap 2 puan alır."))),
7: oo(("Hadisteki adamın köpeğe yardım etmeden önce ne hissettiğini bir sözüyle göstererek açıklayınız.", "Köpeğin susuzluğunu kendi susuzluğu gibi hissetmiştir; “Bu köpek de benim gibi susamış.” demiştir.", 3, (1, "“Acımıştır” yazıp hadisteki sözle ya da kendi susuzluğuyla ilişki kurmayan cevap 1 puan alır.")),
  ("Arda'nın su kabı koymasını hadisteki davranışla karşılaştırıp ortak iki yön yazınız.", "Örnek: İkisi de hayvanın susuzluğunu gidermiştir; ikisi de bunu karşılık beklemeden yapmıştır.", 3, (1, "Yalnız bir ortak yön yazan cevap 1 puan alır."))),
8: oy("KG3", "teneffüs arkadaşlığı", "Test 10, 32 ve 47'deki veri ile aynı barınak grafiği", "Okula yeni gelen Aren'in haftada kaç teneffüsü yalnız geçirdiği izlenmiştir. Sınıf, ikinci haftadan başlayarak “Teneffüs Arkadaşlığı” uygulaması yapmış; her gün iki öğrenci Aren'i yanına çağırmıştır.",
  ("Aren'in yalnız geçirdiği teneffüs sayısının nasıl değiştiğini iki veri kullanarak yazınız.", "Azalmıştır; örneğin 1. haftada 20 iken 4. haftada 1 olmuştur.", 2, (1, "“Azalmıştır” yazıp grafikten iki veri göstermeyen cevap 1 puan alır.")),
  ("Bu değişimi merhametin iki yönüyle (acıyı duyma ve yardım etme) açıklayınız.", "Acıyı duyma: Öğrenciler Aren'in yalnızlığını fark edip üzülmüştür. Yardım etme: Onu her gün yanlarına çağırıp yalnızlığını gidermişlerdir. (Her biri 2 puan.)", 4, (2, "Merhametin yalnız bir yönünü Aren'in durumuyla açıklayan cevap 2 puan alır.")),
  uyaran="grafik", g=ciz(C.cizgi, ["1. hafta", "2. hafta", "3. hafta", "4. hafta"], {"": [20, 12, 5, 1]}, "Yalnız geçen teneffüs", ymax=24, adim=4)),
9: oo(("Ayete göre katı yürekli davranmanın sonucunu yazınız.", "İnsanlar kişinin etrafından dağılıp gider, onu yalnız bırakır.", 2, (1, "“Kötü olur” ya da “sevilmez” yazıp insanların uzaklaşmasını belirtmeyen cevap 1 puan alır.")),
  ("Maçta hata yapan arkadaşına bağıran bir takım kaptanına, ayete dayanarak ne önerirsiniz? Nedeniyle yazınız.", "Örnek: Bağırmak yerine “Bir dahakine olur, devam!” demesini öneririm; çünkü yumuşak davranan kişi insanları yanında tutar, sertlik takımı dağıtır.", 4, (2, "Yumuşak konuşmasını önerip bunun takımı bir arada tutmasıyla ilişki kurmayan cevap 2 puan alır."))),
10: oy("KG2", "acıma ve merhamet", "Test 25 ve 28 ile aynı davranış sınıflandırma", "Otobüste ağır torbalarla ayakta duran hamile bir kadını gören Demir, yanındaki arkadaşına “Çok yazık, ne kadar yorulmuştur.” demiş ama yerinden kalkmamıştır. Eslem ise “Buyurun, siz oturun.” diyerek yerini vermiş ve torbaları tutmuştur.",
  ("Demir ile Eslem'in davranışlarını merhamet açısından karşılaştırınız.", "Demir kadının yorulduğunu fark edip üzülmüş ama bir şey yapmamıştır. Eslem ise sıkıntıyı fark edip yerini vererek gidermiş, merhamet göstermiştir.", 4, (2, "İki kişiden yalnız birinin davranışını merhametle açıklayan cevap 2 puan alır.")),
  ("Demir'in duygusunu merhamete dönüştürecek bir davranış yazınız.", "Örnek: Yerini teklif etmek, torbaları taşımak.", 2, (1, "“Yardım etmeli” gibi ne yapacağı belli olmayan cevap 1 puan alır."))),
11: oy("KG17", "yangın sonrası orman", "Test 3, 30 ve 48 ile aynı kırık fidan", "Bir orman yangınından sonra bölgedeki okullar her yıl aynı alana fidan dikmekte, fidanları yazın sulamaktadır. Yıllar sonra alana kuşlar yuva yapmaya, insanlar gölgesinde dinlenmeye başlamıştır.",
  ("Bu çalışmanın merhamet sayılmasının nedenini açıklayınız.", "Yanan ormanın canlılarına üzülüp bitkilere yeniden yaşam vermeye çalışmışlardır; merhamet bitkileri de kapsar.", 2, (1, "“Doğayı korumuşlar” yazıp merhametin canlıya şefkat yönünü belirtmeyen cevap 1 puan alır.")),
  ("Fidanlara gösterilen merhametin başka iki canlıya nasıl ulaştığını metinden yararlanarak açıklayınız.", "Kuşlar büyüyen ağaçlarda yuva bulmuştur; insanlar gölgede dinlenmiştir. (Her biri 2 puan.)", 4, (2, "Yalnız kuşların ya da yalnız insanların gördüğü yararı açıklayan cevap 2 puan alır."))),
12: oo(("Ece'nin hem merhametli hem adil kalabilmesi için ne yapması gerektiğini yazınız.", "Kopya vermemeli; sınavdan sonra arkadaşını teselli edip konuyu birlikte çalışmayı önermelidir.", 3, (1, "Yalnız “kopya vermemeli” yazıp arkadaşına desteği belirtmeyen cevap 1 puan alır.")),
  ("Kopya vermenin, aslında arkadaşına da merhamet olmadığını açıklayınız.", "Arkadaşı konuyu öğrenemez, sonraki derslerde daha çok zorlanır; ayrıca ikisi de haksızlık yapmış olur. Merhamet onun gerçek iyiliğini istemektir.", 3, (1, "“Kopya haksızlıktır” yazıp arkadaşına verdiği zararı açıklamayan cevap 1 puan alır."))),
13: oo(("Resimdeki davranışı hadisle ilişkilendiriniz.", "Baston, evde yürümekte zorlanan bir yaşlı olduğunu gösterir; alışverişini kapısına bırakmak hadisteki büyüklere saygıya uygundur.", 3, (1, "“Yaşlıya yardım” yazıp hadisteki büyüklere saygı bölümüyle ilişki kurmayan cevap 1 puan alır.")),
  ("Hadisin küçüklere merhamet bölümünü sizin yapabileceğiniz bir davranışla açıklayınız.", "Örnek: Okulun ilk günü sınıfını bulamayan birinci sınıf öğrencisinin elinden tutup onu sınıfına götürürüm; böylece korkusunu gideririm.", 3, (1, "“Küçükleri severim” gibi somut bir davranış içermeyen cevap 1 puan alır.")),
  istem="The closed door of an apartment seen from the corridor. On the doormat in front of the door stands one paper shopping bag with a loaf of bread and a bottle of milk visible at the top. A wooden walking stick leans against the wall right next to the door, its tip on the floor. Warm corridor light. No people, no writing, no door number."),
14: oo(("Kerem'in düşüncesini hadise göre değerlendiriniz.", "Yanlıştır; hadiste bir kediyi aç bırakan kişinin sorumlu tutulduğu bildirilir. İnsan, çevresindeki hayvanlara eziyet etmemek ve merhamet göstermekle yükümlüdür.", 3, (1, "“Yanlıştır” yazıp hadisteki olayla ilişki kurmayan cevap 1 puan alır.")),
  ("Kerem'in “kulübe binayı kirletiyor” demesi üzerine, hem komşuları hem kediyi gözeten bir çözüm öneriniz.", "Örnek: Kulübe bahçenin bir köşesine taşınır, mama kabını ve çevresini temizlemek için sıra çizelgesi hazırlanır.", 3, (1, "Yalnız kediyi ya da yalnız temizliği düşünen, ikisini birlikte gözetmeyen çözüm 1 puan alır."))),
15: oo(("Bu hafta için insanlara, hayvanlara ve bitkilere yönelik birer etkinlik öneriniz.", "Örnek: huzurevinde şiir dinletisi; kuşlar için geri dönüşüm kutusundan yemlik; bahçedeki fidanlara bakım nöbeti. (Her biri 1 puan.)", 3, (2, "Her uygun etkinlik 1 puan alır; üç alandan ikisine etkinlik yazan cevap 2 puan alır.")),
  ("Etkinliklerden birinin hafta bitince de sürmesi için ne yapılabileceğini açıklayınız.", "Örnek: Fidan bakımı için her sınıfa bir ay verilir ve çizelge panoya asılır; böylece fidanlar yıl boyunca susuz kalmaz.", 3, (1, "“Devam edilmeli” yazıp bunun nasıl sağlanacağını göstermeyen cevap 1 puan alır."))),
}
