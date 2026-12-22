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
# ---- Din 6 · 6.2.3 Orucun insana kazandırdıkları konusunda analitik düşünebilme ----
BT = []
BO = []
T = {
1: on("Birlikte açılan iftar, aile ve komşuları bir araya getirerek birlik duygusunu güçlendirir.", "Tek sofrada dört sandalye ve ortak tabaklar var; sofraya komşular da çağrılmış.", "Sofra, birlik ve beraberliği yansıtır.",
  S("B", "Birlik ve beraberliği", "Kişisel iradeyi", "Oruçla ilgili ilk bildiği kazanımı seçer; resim tek kişiyi değil ortak sofrayı anlatır.", "Zamanı planlamayı", "İftarın belli bir saatte yapılmasına takılır; resimde zamanla ilgili öge yoktur.", "Öfkeyi denetlemeyi", "Oruçluyken kavgadan kaçınmayı hatırlar, sofranın paylaşıldığını görmez."),
  kok="Ramazan'da Aslan ailesi, komşularını da çağırarak ortak yemeklerle bir iftar sofrası kurmuştur. Sofranın kuşbakışı resmi verilmiştir.\n\n**Bu sofra orucun en çok hangi kazanımını yansıtır?**"),
2: on("Allah'a karşı gelmekten sakınmaya takva denir; ayet orucun amacını bu kavramla açıklar.", "Amaç, “sakınmanız için” ifadesinde bildirilir; öncekilere farz kılınması ise bir bilgidir.", "Amaç, Allah'ın yasakladığı davranışlardan sakınmaktır.",
  S("A", "Allah'ın yasakladığı davranışlardan sakınmak", "Önceki ümmetlerin ibadetlerini sürdürmek", "“Öncekilere farz kılındığı gibi” sözünü amaç sanır; bu, orucun geçmişini bildirir.", "Bedeni dinlendirip sağlığı güçlendirmek", "Orucun olası bir yararını ayetin bildirdiği amacın yerine koyar.", "Yoksulların açlığını yakından tanımak", "Doğru bir kazanım seçer ama ayet bundan söz etmez.")),
3: on("Sabır, bir zorluğa sızlanmadan dayanabilmektir; iftarı beklemek bu değeri geliştirir.", "Elif 12.30'da acıkmış ama sakin kalmış, ezana kadar beklemiştir.", "Bekleyiş sabretmeyi gösterir.",
  S("D", "Sabretmeyi", "Paylaşmayı", "17.00'de sofraya yardım etmesine bakar; soru gün boyu süren bekleyişi soruyor.", "Şükretmeyi", "İftarda duyulan duyguyu bekleyişin kendisiyle karıştırır.", "Tutumlu olmayı", "Yemek yememeyi tasarruf etmek gibi yorumlar.")),
4: on("İrade, kişinin isteklerine söz geçirebilmesidir.", "Bora'nın canı çekmiş ama oruçlu olduğu için yiyeceklere dokunmamıştır.", "Davranış, isteklerine hâkim olmayı yansıtır.",
  S("D", "İsteklerine hâkim olma", "Yiyeceklerini paylaşma", "Kantindeki arkadaşları görüp ikram düşünür; Bora kimseye bir şey vermemiştir.", "Nimetlere şükretme", "Yiyeceğin değerini anlamakla ondan uzak durabilmeyi karıştırır.", "Zamanını planlama", "“İftarı bekleyeceğim” sözünü günlük plan yapmak sanır.")),
5: on("Oruç, nimetin değerini öğretir; nimeti ihtiyacı aşacak kadar almak ve ziyan etmek israftır.", "Ayette yemeye izin verilir ama “israf etmeyin” denir.", "Tuna, bitirebileceği kadar yemek almalıdır.",
  S("A", "Bitirebileceği kadar yemek almalıdır.", "Gün boyu aç kaldığı için tabağını doldurmalıdır.", "“Yiyin, için” sözünü okur, hemen ardından gelen israf uyarısını atlar.", "İsraf olmasın diye sofradan aç kalkmalıdır.", "İsraf yasağını yemeyi yasaklamak gibi anlar; ayet yemeye izin verir.", "Artanı bırakıp ertesi gün daha az almalıdır.", "İsrafı sonradan telafi edilebilir sanır; ziyan edilen yemek yine israftır.")),
6: yen("KG8", "okul dergisi yazıları", "7, 27 ve 49 ile aynı bireysel-toplumsal sütunu",
  "Okul dergisinin Ramazan sayısında “Toplumsal kazanımlar” başlıklı bir sayfa hazırlanmaktadır. Öğrencilerden gelen dört cümleden biri bu sayfaya, öbür üçü “Bireysel kazanımlar” sayfasına konacaktır.\n\n**“Toplumsal kazanımlar” sayfasına hangi cümle konmalıdır?**",
  S("C", "Küs iki komşumuz aynı iftar sofrasında barıştı.", "Öfkelendiğim anda önce susmayı öğrendim.", "Öfkenin başkasına yöneldiğini düşünür; cümle kişinin kendini denetlemesini anlatır.", "Bir yudum suyun ne kadar değerli olduğunu anladım.", "Su nimetinin herkese ait olmasına bakar; anlatılan kişinin kendi şükrüdür.", "Canım tatlı çektiği hâlde iftarı bekledim.", "İftarı topluca yapılan iş diye düşünür; cümle kişinin iradesini anlatır."),
  "Toplumsal kazanım, insanlar arasındaki ilişkiyi güçlendirir; bireysel kazanım kişinin kendisini geliştirir.", "C cümlesinde iki kişi arasındaki kırgınlık bitiyor; ötekiler öfke denetimi, şükür ve irade anlatıyor.", "Sayfaya iki komşunun barıştığını anlatan cümle konur.", zorluk="orta"),
7: on("Bireysel kazanım kişinin kendi duygu ve davranışını, toplumsal kazanım insanlar arasındaki ilişkiyi geliştirir.", "Sabır ve irade kişiyle; yardımlaşma, birlikte iftar ve bayramlaşma başkalarıyla ilgilidir.", "I ve II doğrudur; bayramlaşma en az iki kişiyle yapıldığından III yanlıştır.",
  S("B", "I ve II", "Yalnız I", "Yardımlaşma ve birlikte iftarı kişinin kendi iyiliği sayar.", "II ve III", "Bayramlaşmayı kişinin kendi sevinci sanır, sabır ile iradeyi atlar.", "I, II ve III", "I ve II'yi doğrular, III'teki “yalnızca” sözünü sınamaz.")),
8: yen("KG18", "veresiye defteri", "10, 20, 33 ve 39 ile aynı yardım kolisi",
  "Ramazan'ın son haftasında bakkala gelen bir kişi, veresiye defterindeki bazı borçları ödemiştir. Bakkal, defterin o sayfasına bir not düşmüştür.\n\n**Bu davranış orucun hangi iki kazanımını birlikte gösterir?**",
  S("D", "Yardımlaşma ve gösterişten uzak durma", "Sabır ve günlük işlerini planlama", "Oruçla ilgili kazanımları genel bilgisiyle yazar, defterdeki davranışa bakmaz.", "Şükür ve yemek israfından kaçınma", "Bakkal ve alışverişi yiyecekle ilişkilendirir; borç ödenmiştir.", "Yardımlaşma ve ailece bir araya gelme", "Yardımı doğru bulur, notta aileyle ilgili bir bilgi olmadığını görmez."),
  "Oruç, ihtiyaç sahibini düşünmeyi ve iyiliği Allah rızası için yapmayı öğretir.", "Yabancı birinin borcunu ödemiş (yardımlaşma), adının söylenmesini istememiş (gösterişten uzak durma).", "İki kazanım yardımlaşma ve gösterişten uzak durmadır.", zorluk="orta",
  g=ciz(form, "Veresiye defteri · sayfa 14", [("H. Demir", "480 TL · ödendi"), ("S. Kurt", "215 TL · ödendi"), ("Ödeyen", "Müşterim değil, borçluları tanımıyor."), ("Bakkalın notu", "“Adımı kimseye söyleme.” dedi.")], sol=120)),
9: on("Empati, kendini başkasının yerine koyarak onun durumunu anlamaktır; açlığı yaşamak bunu kolaylaştırır.", "Ece gün boyu açlık ve susuzluğu hissetmiş, 18.00'de açlığın zorluğunu derinden duymuştur.", "Deneyim, yoksulların hâlini anlamasını sağlar.",
  S("C", "Aç kalan insanların hâlini anlamayı", "Yemek hazırlamanın zorluğunu anlamayı", "İftar sözünü görüp mutfağı düşünür; tabloda yemek yapma yoktur.", "Günlük işlerini saatlere göre bölmeyi", "Tablodaki saatlere bakar; saatler yalnız duyguların sırasını gösterir.", "Kendisine kaba davrananı bağışlamayı", "Oruçluyken kavga etmemeyi hatırlar; tabloda başka bir kişi geçmez.")),
10: yen("KG3", "öfke takip grafiği", "24, 28 ve 47 ile aynı koli verisi",
  "Yaman, evde sık sık tartıştığını fark edince tartışma sayılarını haftalık olarak kaydetmiştir. Grafiğin altına “Ramazan'da kızdığım anda ‘Ben oruçluyum.’ deyip sustum.” diye yazmıştır.\n\n**Grafikteki değişim, orucun hangi kazanımıyla açıklanır?**",
  S("A", "Öfkesini denetleyebilmesiyle", "Yoksulların hâlini anlamasıyla", "Oruçta en çok anlatılan kazanımı seçer; grafik tartışmaları gösterir.", "Nimetlerin değerini bilmesiyle", "Oruçla ilgili doğru bir kazanım seçer ama grafikle bağını kurmaz.", "Günlük işlerini planlamasıyla", "Kayıt tutmayı düzenli yaşama sanır, neyin azaldığına bakmaz."),
  "Oruçlu kişi kaba söze ve öfkeye karşı kendini tutar; bu davranış zamanla alışkanlık olur.", "Tartışma sayısı 9'dan 2'ye inmiş; Yaman kızdığı anda susarak karşılık vermiş.", "Değişim, öfkeyi denetleme kazanımıyla açıklanır.", zorluk="orta", uyaran="grafik",
  g=ciz(C.sutun, ["Ramazan öncesi", "1. hafta", "2. hafta", "3. hafta", "4. hafta"], {"": [9, 6, 5, 3, 2]}, "Tartışma sayısı", ymax=10, adim=2)),
11: on("Oruç yalnız yemekten değil, kötü söz ve kaba davranıştan da korunmaktır.", "Hadiste “kötü söz söylemesin ve kaba davranmasın” denir.", "Oruç, çirkin konuşmaktan ve kavga etmekten de korur.",
  S("C", "Çirkin konuşmaktan ve kavga etmekten", "Hastalanmaktan ve yorgun düşmekten", "Kalkanı bedeni koruyan bir araç gibi düşünür; hadis davranıştan söz eder.", "Arkadaşlarıyla konuşmaktan ve oynamaktan", "Kötü sözü bırakmayı bütün konuşmaları bırakmak sanır.", "Kendisine sataşan kişiyle karşılaşmaktan", "Hadisteki olayı okur; oruç sataşmayı değil ona kaba karşılık vermeyi önler."),
  istem="A kitchen counter seen from the front. A packet of crisps and a can of soft drink stand side by side on the counter, both plain without any logo or writing. A sturdy yellow padlock with a short chain goes around both items and is locked in front of them. The chain must really wrap the two items; nothing floats. Soft daylight, simple light wall. No people, no writing."),
12: on("Nimeti ziyan etmemek, oruçla kazanılan şükür ve israf etmeme bilincinin sonucudur.", "2. sofrada tabaklar bitirilmiş, artan yemek saklanmış; 1. sofrada yemek çöpe atılmıştır.", "Uygun davranılan sofra 2'dir; yemek ziyan edilmemiştir.",
  S("D", "2. sofra; artan yemek saklanmıştır.", "1. sofra; tabaklarda yemek bırakılmıştır.", "Tabakta yemek bırakmayı kibarlık ya da tokluk göstergesi sayar.", "1. sofra; çöp hemen toplanmıştır.", "Temizlikle israf etmemeyi karıştırır; çöpteki şey yemektir.", "2. sofra; az yemek pişirilmiştir.", "Doğru sofrayı seçer ama tabloda olmayan bir nedene dayanır.")),
13: on("Kazanımlar, oruçlunun açlığı ve susuzluğu yaşamasından doğar.", "1, 2 ve 3. kartlar sabır, empati ve şükrü anlatır; 4. kart açlığın hiç yaşanmadığını söyler.", "Yanlış ifade 4. karttadır.",
  G("ACD", "Sabrı yalnız hastalık gibi büyük zorluklarla ilgili sanır, iftarı beklemeyi saymaz.", "Aç kalmakla başkasını anlama arasındaki ilişkiyi kurmaz.", "Nimetin değerinin yokluğunda anlaşıldığını düşünmez.")),
14: on("Oruç, Allah'ın gördüğü bilincini ve sabrı kazandırır; paylaşma ve birlik yoluyla topluma da katkı sağlar.", "I yanlış (Y), II doğru (D), III yanlış (Y). Ağaçta Y, D, Y yolu izlenir.", "Arda 6 numaralı çıkışa ulaşır.",
  G("ABC", "I. yargıyı doğru sayar; orucun Allah için tutulduğunu unutur.", "II. yargıyı yanlış sayar; sabrın oruçla ilişkisini kurmaz.", "III. yargıyı doğru sayar; yardımlaşma ve ortak iftarı düşünmez.")),
15: on("Oruç yalnız bedenle değil dille de tutulur; yalandan uzak durmak orucun amacına uygundur.", "Hadiste “yalan söylemeyi ve yalanla iş görmeyi bırakmazsa” denir.", "Oruçlu, doğru olmayan sözlerden de uzak durmalıdır.",
  S("B", "Doğru olmayan sözler söylemekten", "Gereğinden çok yemek yemekten", "İsrafla ilgili ayeti hatırlar; bu hadis yalandan söz eder.", "Tek başına iftar etmekten", "Birlikte iftarın güzelliğini hadisin konusu sanır.", "Oruçlu olduğunu söylemekten", "“Ben oruçluyum.” denmesini isteyen başka hadisle karıştırır.")),
16: on("Bazı kazanımlar kişi yalnızken de gelişir; kaynaşma ve dayanışma ise insanların bir araya gelmesine bağlıdır.", "Tablodaki dört iftarın dördü de başkalarıyla kurulmuş.", "En çok kaynaşma ve dayanışma zayıflardı.",
  S("D", "İnsanlar arasındaki kaynaşma", "Kişinin isteklerine hâkim olması", "Yalnız oruç tutanın da irade gösterdiğini düşünmez.", "Kişinin iftarı sabırla beklemesi", "Sabrın sofradaki kişi sayısına bağlı olduğunu sanır.", "Kişinin suyun değerini anlaması", "Şükrün tek başına iftar edende de oluşacağını gözden kaçırır.")),
17: on("Sabır beklemek ve dayanmak, empati başkasını anlamak, şükür nimeti fark etmek, irade isteğe söz geçirmektir.", "a: irade, b: sabır, c: şükür, d: empati.", "Eşleştirme 1-b, 2-d, 3-c, 4-a'dır.",
  G("ABD", "Empati ile şükrü karıştırır; suyun değerini fark etmek başkasını anlamak değildir.", "Sabır ile iradeyi yer değiştirir; canı çekeni yememek iradedir.", "Sabır ile empatiyi yer değiştirir; yoksulları anlamak beklemek değildir.")),
18: on("Açlığı yaşayan kişi önce aç olanı anlar, sonra ona yardım etmek ister; neden-sonuç halkası empatidir.", "Akışta açlığı hissetmeden sonra, yardım etmeden önceki halka eksik.", "Eksik aşama yoksulların hâlini anlamaktır.",
  S("D", "Yoksulların hâlini anlama", "İftar sofrasını kurma", "Açlığın ardından yemeği düşünür; sofra kurmak yardım etmenin nedeni değildir.", "Sahur için alarm kurma", "Oruçlu günün işlerini sıralar, neden-sonuç ilişkisini kurmaz.", "Tuttuğu günleri sayma", "Orucun sayısını kazanımı sanır; saymak yardım isteği doğurmaz."), zorluk="orta"),
19: on("Oruç gizli bir ibadettir; kişi kimse görmese de Allah'ın gördüğünü bilerek davranır.", "Kaan yalnızdır, pastayı yese kimse bilmeyecektir; yine de dokunmaz.", "Davranış, Allah'ın gördüğü bilincini gösterir.",
  S("B", "Allah'ın gördüğü bilinciyle davranmayı", "Aç insanların hâlini düşünerek davranmayı", "Orucun bilinen bir kazanımını seçer; Kaan'ın sözü Rabbiyle ilgilidir.", "Ailesinin güvenini korumak için davranmayı", "Başkalarının ne düşüneceğine bakar; Kaan'ı gören kimse yoktur.", "Yiyeceği paylaşmak için bekleterek davranmayı", "Pastaya dokunmamasını ikram amacıyla saklamak sanır.")),
20: yen("KG4", "kompozisyon denetimi", "8, 33 ve 39 ile aynı kumbara ve koli",
  "Merve, “Oruç bana ne kazandırdı?” başlıklı bir yazı yazmıştır. Öğretmeni, yazıdaki bir cümlenin orucun kazandırdıklarıyla çeliştiğini söylemiştir.\n\n**Öğretmenin sözünü ettiği cümle hangisidir?**",
  S("A", "1. cümle", "2. cümle", "Kimse görmezken kurala uymanın orucun kazandırdığı bilinç olduğunu fark etmez.", "3. cümle", "Zorlandığını söylemeyi sabırsızlık sanır; Merve yine de beklemiştir.", "4. cümle", "Tek başına yaşayan komşuyu düşünmeyi oruçla ilgisiz görür."),
  "Oruç, nimetin değerini öğretir; bitirilemeyecek kadar yemek almak ve atmak bu kazanımla çelişir.", "1. cümlede yemeğin atılması aç kalmayla haklı gösteriliyor; ötekiler Allah'ın gördüğü bilinci, sabır ve paylaşmadır.", "Çelişen cümle 1'dir.", zorluk="orta",
  g=ciz(defter, "Oruç bana ne kazandırdı?", ["Aç kaldığım için iftarda tabağımı doldurur, artanı atarım.", "Evde yalnızken de orucumu bozmadım.", "İkindiden sonra zorlandım ama ezanı bekledim.", "Çorbamızdan yalnız yaşayan komşumuza da götürdüm."], True)),
21: yen("KG12", "gözü bağlı yürüyüş", "29 ve 42 ile aynı kavram adı bulma",
  "Engelliler Haftası'nda öğrenciler gözlerini bağlayıp koridorda yürümüş, görme engellilerin yaşadığı zorluğu kendileri deneyerek anlamıştır. Öğretmen, “Oruçta da buna benzer bir öğrenme vardır.” demiştir.\n\n**Öğretmenin sözünü ettiği benzerlik hangisidir?**",
  S("A", "Aç kalarak yoksulun hâlini anlamak", "Ezanı bekleyerek sabretmeyi öğrenmek", "İki etkinliğin de zor olmasına bakar; yürüyüşün amacı başkasını anlamaktır.", "Yalnızken de orucu bozmayıp dürüst kalmak", "Gözün bağlı olmasını kimsenin görmemesiyle eşler.", "Sahur ve iftara göre günü planlamak", "Oruçla ilgili doğru bir kazanım seçer, benzetmenin ortak yönünü kurmaz."),
  "Empati, başkasının zorluğunu kendisi yaşıyormuş gibi anlamaktır; deneyim bunu güçlendirir.", "Yürüyüşte görememe, oruçta açlık yaşanır; ikisinde de başkasının durumu deneyerek anlaşılır.", "Benzerlik, aç kalarak yoksulun hâlini anlamaktır.", zorluk="orta"),
22: on("Oruç, kişiye öğün düzeni ve öz denetim kazandırır; öfkeyi haklı göstermez.", "I düzen, II kötü alışkanlıkla baş etme anlatır; III orucun amacına aykırıdır.", "I ve II doğru, III yanlıştır.",
  S("C", "I ve II", "Yalnız II", "Sahur ile iftarın öğün düzeni oluşturduğunu düşünmez.", "I ve III", "Açlığın öfke için geçerli bir özür olduğunu sanır.", "II ve III", "Öz denetimin öfkeyi de kapsadığını görmez, düzeni atlar.")),
23: on("Hadiste oruçlunun kötü söze “Ben oruçluyum.” diyerek karşılık vermesi istenir; bu, öfkeyi denetlemektir.", "1. seçenekte Selin sakin kalıyor; 2. seçenekte aynı kaba sözleri söylüyor.", "Uygun olan 1. seçenektir ve öfkeyi denetlemeyi gösterir.",
  S("C", "1. seçenek; öfkeyi denetleme", "1. seçenek; arkadaşından uzaklaşma", "Tartışmaya girmemeyi arkadaşlığı bitirmek gibi yorumlar.", "2. seçenek; hakkını koruma", "Kaba söze kaba sözle karşılık vermeyi hak aramak sanır.", "2. seçenek; içinden geçeni söyleme", "Sert konuşmayı dürüstlük sayar, orucun dili de kapsadığını atlar.")),
24: yen("KG8", "okul Ramazan etkinliği", "10, 28 ve 47 ile aynı koli verisi",
  "Okul meclisi Ramazan için bir etkinlik seçecektir. Etkinlik orucun toplumsal kazanımlarını güçlendirmeli, yemek israfına yol açmamalı ve yardım alanları incitmemelidir.\n\n**Bu üç ölçüte uyan öneri hangisidir?**",
  S("A", "I. öneri", "II. öneri", "Yardım yapılmasına bakar, fotoğrafın ihtiyaç sahibini inciteceğini düşünmez.", "III. öneri", "Herkesin bir araya gelmesine bakar, artan yemeğin atıldığını görmez.", "IV. öneri", "İsraf ve incitme olmadığını görür; etkinlik kişileri bir araya getirmez."),
  "Yardımlaşma ve kaynaşma toplumsal kazanımdır; israf ve gösteriş orucun öğrettikleriyle bağdaşmaz.", "II incitir, III israfa yol açar, IV toplumsal değildir; I üç ölçüte de uyar.", "Seçilecek öneri I'dir.", uyaran="tablo", zorluk="orta",
  g=ciz(tablo, "Etkinlik önerileri", ["No", "Öneri"], [["I", "Her ev bir kap yemek getirir; kaplar adsız olarak, ihtiyaç kadar dağıtılır."], ["II", "Yardım kolisi alan ailelerin fotoğrafları okul panosuna asılır."], ["III", "Sınıflar en çok yemeği yapmak için yarışır, artan yemek atılır."], ["IV", "Herkes iftarını evinde yapar, sonra tek başına kitap okur."]], gen=[.4, 2.9])),
25: on("Yokluğu yaşamak, nimetin değerini fark ettirir; bu farkındalık şükre dönüşür.", "Defne gün boyu susuz kalmış, ilk bardak su ona dünyanın en güzel şeyi gibi gelmiştir.", "Deneyim, nimetin değerini bilip şükretmeyi kazandırır.",
  S("B", "Değerini bilip şükretme", "Bol bulunca doyasıya tüketme", "Susuzluktan sonra çok içmek gerektiğini sanır; mesaj değerini anlatır.", "Biriktirip başkasından saklama", "Kıymetli olanı saklamak gerektiğini düşünür; oruç paylaşmayı öğretir.", "Yokluğundan korkup kaygılanma", "Zorlanmayı korkuyla karıştırır; Defne sevinç duymuştur.")),
26: yen("KG10", "gözlemle çürütme", "12 ile aynı artan yemek tablosu",
  "Sarp, “Oruç yalnız mideyi aç bırakır, insanın alışkanlıklarını değiştirmez.” demektedir. Ablası, Ramazan'da yaptığı gözlemlerle bu sözün yanlış olduğunu göstermek istemektedir.\n\n**Ablası hangi gözlemini kullanmalıdır?**",
  S("B", "2. gözlem", "1. gözlem", "Çok çorba içmenin oruçla ilgisini görür; bu bir alışkanlık değişikliği değildir.", "3. gözlem", "Acıkmayı değişim sayar; bu gözlem Sarp'ın sözünü destekler.", "4. gözlem", "Bayramlık almayı oruçla kazanılan bir davranış sanır."),
  "Oruç, isteğe karşı durma alıştırmasıdır; kötü bir alışkanlığı bırakmaya yardım edebilir.", "2. gözlemde dede gündüz sigarasız durabildiğini görmüş ve bayramdan sonra da içmemiş.", "Sarp'ın sözünü çürüten 2. gözlemdir.", zorluk="orta", uyaran="tablo",
  g=ciz(tablo, "Ramazan gözlemlerim", ["No", "Gözlem"], [["1", "Babam iftarda iki tabak çorba içti."], ["2", "Dedem gündüz sigarasız durabildiğini gördü, bayramdan sonra da içmedi."], ["3", "Kuzenim öğleden sonra çok acıktığını söyledi."], ["4", "Annem arife günü bize bayramlık aldı."]], gen=[.4, 2.9])),
27: yen("KG18", "afiş sloganı", "6, 7 ve 49 ile aynı bireysel-toplumsal sütunu",
  "Bir öğrenci grubu, şu hadisi anlatan bir afiş hazırlamaktadır:\n\nPeygamberimiz şöyle buyurmuştur: " + AYET.YALANHADIS + "\n\n**Afişe hangi slogan yazılmalıdır?**",
  S("A", "Miden gibi dilin de oruç tutsun!", "Sahuru kaçırma, güne dinç başla!", "Orucun beslenmeyle ilgili yanını seçer; hadis sözle ilgilidir.", "Sofrana bir tabak da komşuna koy!", "Orucun paylaşma kazanımını seçer; hadiste paylaşma geçmez.", "Tabağını bitir, nimeti çöpe atma!", "İsraf uyarısını seçer; hadis yemeği bırakmanın tek başına yetmediğini söyler."),
  "Hadis, orucun yemeyi içmeyi bırakmaktan ibaret olmadığını, yalandan da uzak durmayı gerektirdiğini bildirir.", "“Yalan söylemeyi bırakmazsa” sözü dille ilgilidir; dilin oruç tutması yalandan kaçınmaktır.", "Uygun slogan “Miden gibi dilin de oruç tutsun!”dur.", zorluk="orta"),
28: on("Grafik okunur, yargılar verilerle sınanır; Ramazan'da yardımın artması orucun paylaşma kazanımıyla ilişkilidir.", "180 − 120 = 60; 120 × 3 = 360 ama 4. hafta 340; sayı her hafta artmış.", "I ve II doğru, III yanlıştır.",
  S("C", "I ve II", "Yalnız II", "60 kolilik farkı bulur ama her noktanın bir öncekinden yüksek olduğunu görmez.", "I ve III", "340'ı 120'nin üç katı gibi görür, 3 × 120 işlemini yapmaz.", "I, II ve III", "I ve II'yi doğrular, III'ü yaklaşık değerle kabul eder."),
  kok="Bir yardım derneğinin Ramazan'da dağıttığı koli sayısı çizgi grafikle gösterilmiştir. Grafikle ilgili şu yargılar verilmiştir.\n\nI. Dağıtılan koli sayısı her hafta artmış, paylaşma güçlenmiştir.\nII. 1. haftadan 2. haftaya 60 koli artış olmuştur.\nIII. 4. haftada dağıtılan koli sayısı, 1. haftadakinin 3 katıdır.\n\n**Yargılardan hangileri doğrudur?**"),
29: on("Empati, bir kişinin kendisini başkasının yerine koyup onun duygusunu anlamasıdır.", "Metinde açlığı hisseden kişinin yiyecek bulamayanları daha iyi anladığı yazılı.", "Tanımın karşılığı empatidir.",
  S("A", "Empati", "Kanaat", "Azla yetinmeyi başkasını anlamakla karıştırır.", "Takva", "Allah'a karşı gelmekten sakınmayı duygudaşlık sanır.", "İrade", "Kişinin kendi isteğine söz geçirmesini başkasını anlamak sanır.")),
30: yen("KG12", "bilgisayar oyunu", "Hayalî bir saatlik oruç kurgusu yapaydı",
  "Kodlama kulübündeki Şule, oruçlu bir günü anlatan bir oyun hazırlamıştır. Oyundaki karakter komşusunu iftara çağırabilmekte, kaba söze sakin karşılık verebilmekte ve tabağını bitirebilmektedir; ama hiç acıkıp susamamaktadır.\n\n**Bu oyun orucun hangi kazanımını göstermekte yetersiz kalır?**",
  S("A", "Açlığı yaşayarak yoksulu anlamayı", "Sofrasını başkasıyla paylaşmayı", "Karakterin komşusunu iftara çağırabildiğini gözden kaçırır.", "Öfkelendiğinde kendini tutmayı", "Karakterin kaba söze sakin karşılık verebildiğini atlar.", "Nimeti ziyan etmeden yemeyi", "Karakterin tabağını bitirebildiğini hesaba katmaz."),
  "Bir model gerçeğin bazı yönlerini gösterir, bazılarını gösteremez; orucun empati kazanımı açlık deneyimine dayanır.", "Oyunda davet, sakin karşılık ve israf etmeme var; acıkma ve susama yok.", "Eksik kalan, açlığı yaşayarak yoksulu anlamadır.", zorluk="zor"),
31: on("Şükür, nimeti verenin Allah olduğunu bilip teşekkür etmek ve nimeti yerinde kullanmaktır.", "Ayette “şükrederseniz elbette size nimetimi artırırım” denir.", "Şükreden kişiye nimetin artırılacağı bildirilmiştir.",
  S("D", "Nimetinin artırılacağı", "Günahlarının silineceği", "Doğru bir müjde sanır ama bu, Ramazan orucuyla ilgili başka bir hadistedir.", "İşlerinin kolaylaşacağı", "Güzel bir sonuç tahmin eder; ayet nimetin artmasını bildirir.", "Zorluk yaşamayacağı", "Şükrü sıkıntısız bir hayat sözü gibi yorumlar; ayette bu geçmez.")),
32: on("Orucun kazanımları yalnız kişiyi değil, insanlar arasındaki ilişkileri de geliştirir.", "Şemada paylaşma ve birlik toplumsal kümede, empati iki kümenin kesişimindedir.", "Hepsinin yalnızca kişiyi ilgilendirdiği yargısı yanlıştır.",
  S("B", "Şemadaki kazanımların hepsi yalnız kişinin kendisini ilgilendirir.", "Empati hem kişiyi hem insanlar arasındaki ilişkiyi geliştirir.", "Kesişim bölümünün iki kümeye de ait olduğunu bilmez; yargı şemaya uygundur.", "Şemanın toplumsal bölümüne “yardımlaşma” da eklenebilir.", "Şemanın yalnız yazılı örneklerle sınırlı olduğunu sanır.", "Sabır ve irade kişinin kendi davranışını denetlemesini sağlar.", "Sabrı başkalarına karşı bir davranış sanır; şemada bireysel kümededir."),
  kok="Rehberlik panosunda orucun kazandırdıkları iki kümeli bir şemada gruplandırılmıştır.\n\n**Şemayla ilgili hangi yargı <u>yanlıştır</u>?**"),
33: yen("KG14", "ders çalışma alışkanlığı", "8, 10, 20 ve 39 ile aynı koli aşamaları",
  "Emir, “Oruç tutarken canımın istediği şeyi erteleyebildiğimi gördüm. Bu gücü Ramazan'dan sonra da kullanacağım.” demiştir.\n\n**Emir'in bu sözüne uygun davranış hangisidir?**",
  S("C", "Ödevi bitmeden bilgisayar oyununu açmamak", "Harçlığının bir bölümünü kumbaraya atmak", "Güzel bir davranış seçer; bu, paylaşma ya da tutumluluktur, isteği ertelemek değildir.", "Üzgün arkadaşının derdini dinlemek", "Empati örneğini seçer; Emir'in sözü kendi isteğiyle ilgilidir.", "Yemekten sonra şükür duası etmek", "Şükür örneğini seçer; burada ertelenen bir istek yoktur."),
  "İrade, bir isteği uygun zamana kadar erteleyebilmektir; oruçta kazanılan bu güç başka alanlarda da kullanılır.", "Oyun isteğini ödev bitene kadar ertelemek, oruçta yemeği iftara ertelemeye benzer.", "Uygun davranış, ödev bitmeden oyunu açmamaktır.", zorluk="orta"),
34: on("Takva, Allah'ın hoşnut olmayacağı davranışlardan sürekli uzak durmaktır.", "Ayetteki “sakınmanız için” ifadesi yalnız yemeyi değil bütün davranışları kapsar.", "Sakınma bilinci, Allah'ın razı olmayacağı davranışlardan uzak durmakla görülür.",
  S("B", "Allah'ın razı olmayacağı davranışlardan uzak durmasıyla", "Yalnızca akşama kadar yiyip içmeden durmasıyla", "Sakınmayı yemekle sınırlar; ayet davranışların tümünü kapsar.", "İnsanlardan uzaklaşıp tek başına yaşamasıyla", "Sakınmayı insanlardan kaçmak sanır; oruç kaynaşmayı da artırır.", "Oruç tutmayanları sürekli uyarmasıyla", "Kendi davranışını düzeltmek yerine başkasını denetlemeyi anlar.")),
35: on("Oruç; zamanı planlamayı, yardımlaşmayı ve nimetin değerini bilmeyi öğretir.", "I doğru (D), II doğru (D), III doğru (D). Ağaçta D, D, D yolu izlenir.", "Melis 1 numaralı çıkışa ulaşır.",
  G("ABD", "III. yargıyı yanlış sayar; aç kalmanın nimeti fark ettirdiğini düşünmez.", "II. yargıyı yanlış sayar; orucu yalnız kişisel bir ibadet görür.", "I. yargıyı yanlış sayar; sahur ve iftarın günü düzenlediğini fark etmez."), zorluk="orta"),
36: yen("KG7", "hastane sırası", "Kart anlamı kökte veriliyordu; kalp simgesi bilgi istemiyordu",
  "Öğrenciler orucun kazandırdıklarını kum saati, asma kilit, kalp, yardım kolisi, ortak sofra ve şeker kâsesi simgeleriyle göstermiştir. Sena, hastanede bir saat sıra beklerken hiç sızlanmamış ve “Bunu oruç tutarken öğrendim.” demiştir.\n\n**Sena'nın davranışını en iyi hangi kart anlatır?**",
  S("A", "1. kart", "2. kart", "Kilidi beklemek sanır; kilit, isteğe engel olmayı yani iradeyi simgeler.", "3. kart", "Hastaneyi görüp şefkati düşünür; Sena başkasına yardım etmemiştir.", "5. kart", "Birçok kişinin bir arada olmasına bakar; sırada beklemek kaynaşma değildir."),
  "Sabır, zorluk ve bekleyiş karşısında sızlanmadan dayanmaktır; akan zamanı kum saati simgeler.", "Sena bir saat beklemiş ve sakin kalmıştır; bekleyişi gösteren simge 1. karttadır.", "Davranışı 1. kart anlatır.", tut=True, gorsel_islev="Simgelerin kart numaraları yalnız görseldedir."),
37: on("Oruç, dili ve davranışları da kötülükten korumayı öğretir.", "Emre orucun dil ve davranışla ilgisi olmadığını yazıyor; ötekiler sabır, yardımlaşma ve şükür anlatıyor.", "Yanlış bilgiyi Emre yazmıştır.",
  G("BCD", "Ada'nın yazdığını yanlış sanır; iftarı beklemek sabrı geliştirir.", "Yardımlaşmanın Ramazan'la ilgisini görmez; Zeynep'in bilgisi doğrudur.", "Nimetin değerini yokluğunda anlamayı kabul etmez; Can'ın bilgisi doğrudur.")),
38: on("Oruç, nimeti ölçülü kullanmayı ve öfkeyi denetlemeyi öğretir.", "Nehir yemeğin yarısını bırakıyor (israf) ve kardeşine bağırıyor (öfke).", "Eksik kalanlar israf etmeme ve öfkeyi denetlemedir.",
  S("C", "İsraf etmeme ve öfkeyi denetleme", "İsraf etmeme ve zamanı planlama", "Yemeği doğru değerlendirir, kardeşine bağırmasını düzensizlik sanır.", "İradeyle aç kalma ve öfkeyi denetleme", "Öfkeyi bulur; oruç tuttuğuna göre aç kalma iradesini göstermiştir.", "Yoksulu anlama ve sahura kalkma", "Metinde bilgi verilmeyen iki kazanımı eksik sayar.")),
39: yen("KG3", "mutfak tartısı", "8, 20 ve 33 ile aynı kumbara ve koli",
  "Fen projesi yapan Rüya, Ramazan boyunca evde çöpe giden yemeği mutfak tartısıyla tartıp grafiğe aktarmıştır. İlk iftardan sonra ailece “Alacağımız kadarını pişirelim.” kararı almışlardır.\n\n**Grafikteki değişim, ailede orucun hangi kazanımının güçlendiğini gösterir?**",
  S("A", "Nimetin değerini bilmenin", "İftarı sabırla beklemenin", "Oruçta en bilinen kazanımı seçer; tartılan şey atılan yemektir.", "Dargınlarla barışmanın", "Ailece karar almayı barışma sanır; metinde dargınlık yoktur.", "Gizlide de dürüst olmanın", "Kayıt tutmayı dürüstlükle ilişkilendirir, azalan miktara bakmaz."),
  "Aç kalan kişi nimetin değerini anlar ve onu ziyan etmemeye çalışır.", "Atılan yemek 900 gramdan 100 grama inmiş; aile ölçülü pişirme kararı almış.", "Güçlenen kazanım nimetin değerini bilmektir.", uyaran="grafik",
  g=ciz(C.cizgi, ["1. hafta", "2. hafta", "3. hafta", "4. hafta"], {"": [900, 550, 250, 100]}, "Atılan yemek (gram)", ymax=1000, adim=200)),
40: on("Küçük görünen israf, herkes yapınca büyük kayba dönüşür; oruç nimeti korumayı öğretir.", "1 ekmek × 200.000 ev × 30 iftar = 6.000.000 ekmek.", "Bu davranış milyonlarca ekmeğin ziyan olmasına yol açar.",
  S("B", "Bir evdeki küçük israf toplumda büyük kayba dönüşür.", "Bir evdeki tek ekmeğin toplum için önemi yoktur.", "Yalnız ilk satıra bakar, çarpımla ulaşılan 6.000.000 sayısını görmez.", "Bir ayda atılan ekmek 200.000 evin sayısı kadardır.", "Ev sayısını toplam ekmek sayısı sanır, 30 iftarı hesaba katmaz.", "Bir şehirdeki israf yalnız kalabalık evlerden kaynaklanır.", "Tabloda her ev için aynı değer verildiğini fark etmez."),
  kok="Belediyenin hazırladığı tabloda, bir şehirde iftardan sonra çöpe giden ekmekle ilgili tahminler verilmiştir. Tablo, oruçla kazanılan “nimeti koruma” bilincini hatırlatmak için hazırlanmıştır.\n\n**Tablo hangi düşünceyi destekler?**"),
41: on("Kimse görmese de orucu sürdürmek; öz denetim, dürüstlük ve Allah'ın gördüğü bilinciyle ilgilidir.", "I kurala uymayı, II dürüst kalmayı, III bu davranışın dayandığı inancı anlatır.", "Üç yargı da doğrudur.",
  G("ABC", "Kurala uymayı görür, bunun dürüstlük ve inançla ilgisini kurmaz.", "Davranışı doğru yorumlar, dayandığı inancı (III) atlar.", "İnancı ve dürüstlüğü görür, kimse yokken de kurala uyulduğunu saymaz."),
  kok="Oruçlu kişi, kimse görmese bile yemez ve içmez. Bu durumla ilgili Zehra şu yargıları ileri sürmüştür.\n\nI. Oruç, kişinin kimse görmese de kurallara uymasını sağlar.\nII. Oruç, dürüstlük bilincini güçlendirir.\nIII. Oruç, Allah'ın her an gördüğü bilincini güçlendirir.\n\n**Zehra'nın yargılarından hangileri doğrudur?**"),
42: yen("KG4", "değer-örnek kartları", "21 ve 29 ile aynı kavram adı bulma",
  "Dört öğrenci, orucun kendilerine kazandırdığı bir değeri ve bu değere bir örneği karta yazmıştır. Kartlardan birinde örnek, yazılan değere uymamaktadır.\n\n**Örneğini değiştirmesi gereken öğrenci hangisidir?**",
  S("D", "Derya", "Ada", "Suyun değerini fark etmeyi susuzluk şikâyeti sanır; örnek şükre uygundur.", "Bilal", "Beklemeyi sıradan bir iş sayar; sızlanmadan beklemek sabırdır.", "Cem", "Çikolatadan uzak durmayı sevmemek sanır; canı çektiği hâlde yememek iradedir."),
  "Empati başkasının duygusunu anlamaktır; örneğin içinde başka bir kişi ve onun durumu bulunmalıdır.", "Derya kendi sevdiği yemeği yediğini yazıyor; başkasının hâlini anlamadan söz etmiyor.", "Örneğini değiştirmesi gereken Derya'dır.", zorluk="orta",
  g=ciz(kart, [("Ada · Şükür", "İftardaki bir bardak suyun değerini anladım."), ("Bilal · Sabır", "Ezana kadar sızlanmadan bekledim."), ("Cem · İrade", "Canım çektiği hâlde çikolataya dokunmadım."), ("Derya · Empati", "İftarda en sevdiğim yemeği iştahla yedim.")])),
43: on("Sabır, zorluğa sızlanmadan dayanmaktır; ayet sabredenlerin Allah'ın yardımını göreceğini bildirir.", "Elif acıkmış ama sızlanmamış; ayette “Allah sabredenlerle beraberdir” denir.", "Sabrederek bekleyen kişi Allah'ın yardımını umar.",
  S("C", "Zorluğa sabırla dayanırken Allah'ın yardımını umar.", "Sabrettiği sürece namaz kılması gerekmez.", "Ayetteki sabır ile namazı birbirinin yerine geçen iki iş sanır; ayet ikisini birlikte anar.", "Yardım istemezse daha çok sabretmiş olur.", "Dua etmeyi sabırsızlık sanır; ayet Allah'tan yardım dilemeyi ister.", "Acıktığını hissederse sabrı boşa gitmiş olur.", "Sabrı hiç zorlanmamak sanır; günlükte Elif çok acıktığını yazmıştır.")),
44: on("Toplumsal kazanım başkalarının iyiliğine yönelir; yardım kolisi yardımlaşma ve dayanışmayı güçlendirir.", "1. seçenekte Kerem kendisine oyun alıyor, 2. seçenekte ihtiyaç sahibi bir aileye koli hazırlıyor.", "2. seçenek yardımlaşma ve dayanışmayı öne çıkarır.",
  S("B", "2. seçenek; yardımlaşma", "1. seçenek; sabrın ödülü", "Biriktirmenin karşılığında kendini ödüllendirmeyi toplumsal kazanım sanır.", "2. seçenek; tutumluluk", "Doğru seçeneği bulur, para biriktirmeyi koli hazırlamanın amacı sanır.", "1. seçenek; aile birliği", "Oyunun evde oynanmasını aileyi kaynaştıran bir davranış gibi yorumlar.")),
45: yen("KG12", "kalkan benzetmesi", "Soru hadisteki tek sözcüğü okutuyordu",
  "Öğretmen, “Kalkan, gelen darbeyi karşılar ve savaşçıyı korur.” dedikten sonra şu hadisi okumuştur:\n\nPeygamberimiz şöyle buyurmuştur: " + AYET.KALKANHADIS + "\n\n**Hadise göre oruç kalkanı hangi durumda, nasıl kullanılır?**",
  S("B", "Sataşıldığında, sakin kalıp oruçlu olduğunu söyleyerek", "Acıkıldığında, iftara kadar kimseyle konuşmayarak", "Kalkanı açlığa karşı düşünür; hadiste açlık değil kötü söz anlatılır.", "Sataşıldığında, aynı sertlikte karşılık verip susturarak", "Durumu bulur, korunmayı saldırıya karşılık vermek sanır.", "Yorulunduğunda, günün büyük bölümünü uyuyarak", "Orucun bedeni koruduğunu düşünür; hadis davranışı korumaktan söz eder."),
  "Benzetmede darbe kötü söz ve kavga, kalkan ise oruçlunun kendini tutmasıdır.", "Hadiste sövme ya da kavga isteğine “Ben oruçluyum.” denmesi istenir.", "Kalkan, sataşma anında sakin kalıp oruçlu olduğunu söyleyerek kullanılır.", zorluk="orta"),
46: on("Sahur ve iftarın belli vakitlerde olması, oruçlu kişinin gününü düzenlemesine yardım eder.", "Ece aynı saatte kalkıyor, ödevlerini iki vakte göre planlıyor, erken uyuyor.", "Davranışlar düzenli ve planlı yaşamayı gösterir.",
  S("A", "Düzenli ve planlı yaşama", "İsteklerine karşı koyma", "Erken uyumayı bir isteği yenmek sanır; metinde canının çektiği bir şey yoktur.", "Başkasının hâlini anlama", "Oruçla ilgili genel bilgisini yazar; metinde başka kişi geçmez.", "Nimeti ziyan etmeme", "Zamanı boşa harcamamayı nimeti israf etmemekle eşler, asıl davranışları atlar.")),
47: yen("KG15", "sınıf anketi", "10, 24 ve 28 ile aynı koli verisi",
  "Bir öğretmen 40 öğrenciye “Oruç sana en çok ne kazandırdı?” diye sormuş, her öğrenci tek yanıt vermiştir. Yanıtlar grafikte gösterilmiştir.\n\n**Buna göre toplumsal bir kazanım söyleyen öğrenci sayısı kaçtır?**",
  S("C", "17", "7", "Yalnız “birlik” yanıtını toplumsal sayar, yardımlaşmayı katmaz.", "10", "Yalnız “yardımlaşma” yanıtını toplumsal sayar, birliği katmaz.", "23", "Sabır ve şükrü toplar; bunlar bireysel kazanımlardır."),
  "Yardımlaşma ve birlik insanlar arasındaki ilişkileri; sabır ve şükür kişinin kendisini geliştirir.", "Yardımlaşma 10, birlik 7; sabır 14, şükür 9.", "Toplumsal kazanım söyleyenler 10 + 7 = 17 kişidir.", uyaran="grafik", zorluk="orta",
  g=ciz(C.sutun, ["Sabır", "Yardımlaşma", "Şükür", "Birlik"], {"": [14, 10, 9, 7]}, "Öğrenci sayısı", ymax=16, adim=2)),
48: on("Yalnız bir komşuyu iftara çağırmak, sofrayı paylaşmak ve onun yalnızlığını düşünmektir.", "Kartta Fatma Teyze'nin kapıdan alınacağı ve sofrada yerinin hazır olduğu yazılı.", "Davranış paylaşma ve merhameti gösterir.",
  S("B", "Paylaşma ve merhamet", "Paylaşma ve tutumluluk", "Sofranın paylaşıldığını görür, tek sofrayı masraftan kaçınma gibi yorumlar.", "Sabır ve merhamet", "Merhameti bulur; ezanı beklemeyi davetin anlattığı kazanım sanır.", "Sabır ve irade", "Orucun bireysel kazanımlarını yazar; kart bir başkasına yapılan iyiliği anlatır.")),
49: yen("KG17", "kazanımın çevreye etkisi", "6, 7 ve 27 ile aynı gruplama şeması",
  "Öğretmen, “Orucun kişiye kazandırdığı bazı özellikler çevresindeki insanları da olumlu etkiler.” demiş ve bir örnek istemiştir.\n\n**Öğretmenin istediği örnek aşağıdakilerden hangisidir?**",
  S("D", "Öfkesini denetleyen kişinin evinde kavgalar azalır.", "Sahura düzenli kalkan kişi gün boyu daha dinç olur.", "Kişideki olumlu sonucu yeterli görür; başka birine etkisi anlatılmıyor.", "Suyun değerini anlayan kişi daha çok şükreder.", "Kazanımın kişide başka bir kazanıma dönüşmesini çevreye etki sanır.", "İradesi güçlenen kişi tatlı isteğini erteleyebilir.", "İradeyi doğru örnekler ama sonuç yine kişinin kendisinde kalır."),
  "Bireysel bir kazanım başkalarıyla ilişkiye yansıdığında toplumsal bir sonuç doğurur.", "D'de kişinin öfke denetimi, evdeki öteki kişilerle ilişkiyi iyileştiriyor.", "İstenen örnek, öfkesini denetleyen kişinin evinde kavgaların azalmasıdır.", zorluk="zor"),
50: yen("KG17", "dörtlük yorumlama", "37 ile aynı dört mesaj kurgusu",
  "Edebiyat kulübünden Asaf, oruçla ilgili bir dörtlük yazmıştır:\n\nBoş tabağım seslendi:\n“Her gün boş kalanlar var.”\nBöldüm sıcak pidemi,\nİkimize yetti, o kadar.\n\n**Dörtlükte orucun hangi kazanımları, hangi sırayla anlatılmıştır?**",
  S("A", "Önce empati, sonra paylaşma", "Önce sabır, sonra paylaşma", "Boş tabağı iftarı beklemek sanır; ikinci dize başka insanların açlığını anlatır.", "Önce empati, sonra irade", "İlk bölümü doğru bulur, pideyi bölmeyi kendini tutmak gibi yorumlar.", "Önce paylaşma, sonra empati", "İki kazanımı bulur, dizelerdeki sırayı ters kurar."),
  "Başkasının yokluğunu düşünmek empati, elindekini bölmek paylaşmadır; ilki ikincisine yol açar.", "İlk iki dizede her gün aç kalanlar düşünülüyor; son iki dizede pide bölünüyor.", "Sıra empati, ardından paylaşmadır.", zorluk="orta"),
}
O = {
1: oo(("Boş kutulara, haritada yazılı olmayan iki kazanım yazınız.", "İrade, paylaşma, yardımlaşma, birlik, düzenli yaşama, israf etmeme gibi haritada bulunmayan iki kazanım. (Her biri 1 puan.)", 2, (1, "Yalnız bir yeni kazanım yazan ya da ikinci kutuya haritadaki sabır, şükür veya empatiyi tekrar yazan cevap 1 puan alır.")),
  ("Yazdığınız kazanımlardan birinin oruçla nasıl kazanıldığını bir örnekle açıklayınız.", "Örnek: İrade. Oruçlu kişi canı çekse de iftara kadar yemez; böylece isteklerine söz geçirmeyi öğrenir.", 4, (2, "Oruçtan uygun bir örnek verip kazanımın nasıl geliştiğini açıklamayan cevap 2 puan alır."))),
2: oy("KG2", "iki kardeşin orucu", "Kavramları ezberden örnekletiyordu", "Oruçlu iki kardeşten Kübra, mutfaktan gelen kek kokusuna rağmen keke dokunmamıştır. Halil ise iftara iki saat kala başı ağrıdığı hâlde söylenmeden ezanı beklemiştir.",
  ("Kardeşlerden hangisinin iradeyi, hangisinin sabrı örneklediğini yazınız.", "Kübra iradeyi, Halil sabrı örnekler. (Her biri 1 puan.)", 2, (1, "Kardeşlerden yalnız birini doğru kavramla eşleştiren cevap 1 puan alır.")),
  ("İrade ile sabır arasındaki farkı bu iki davranışı kullanarak açıklayınız.", "İrade, isteğe karşı koymaktır: Kübra'nın canı çekmiş ama yememiştir. Sabır, zorluğa sızlanmadan dayanmaktır: Halil ağrısına rağmen beklemiştir.", 4, (2, "Yalnız bir kavramı metindeki davranışla açıklayan ya da iki kavramı metinle ilişkilendirmeden tanımlayan cevap 2 puan alır."))),
3: oo(("1, 2, 4 ve 5 numaralı kartları uygun sütunlara yerleştiriniz.", "Bireysel: 1, 2; toplumsal: 4, 5. (Her biri 1 puan.)", 4, (2, "Doğru sütuna yazılan her kart 1 puan alır; yalnız bir sütunu doğru dolduran cevap 2 puan alır.")),
  ("3 numaralı merhamet kartının iki sütuna da yazılabileceğini savunan bir öğrencinin görüşünü gerekçelendiriniz.", "Merhamet kişinin yüreğindeki bir duygu olduğu için bireyseldir; ihtiyaç sahibine yardım etmeye yönelttiği için toplumsaldır.", 2, (1, "Merhametin yalnız bir yönünü (duygu ya da başkasına yardım) yazan cevap 1 puan alır."))),
4: oo(("Ayete göre orucun farz kılınma amacını yazınız.", "Allah'a karşı gelmekten sakınmak (takva).", 2, (1, "“İyi insan olmak” gibi genel bir amaç yazıp sakınmadan söz etmeyen cevap 1 puan alır.")),
  ("Oruç tutup sürekli yalan söyleyen birinin bu amaca ulaşıp ulaşmadığını gerekçesiyle değerlendiriniz.", "Ulaşmamıştır; sakınmak yalnız yemeği bırakmak değildir, Allah'ın yasakladığı yalan gibi davranışları da bırakmayı gerektirir.", 4, (2, "“Ulaşmamıştır” yazıp sakınmanın yalan söylememeyi de kapsadığını belirtmeyen cevap 2 puan alır."))),
5: oo(("Hangi sofrada israf yapıldığını resimdeki iki ipucuyla yazınız.", "1. sofra; tabaklarda yarım bırakılan yemek var ve çöp kutusu yemekle dolu.", 3, (2, "1. sofrayı yalnız bir ipucuyla gösteren cevap 2 puan, ipucu yazmayan cevap 1 puan alır.")),
  ("Orucun israf etmeme bilinci kazandırmasının nedenini açıklayınız.", "Gün boyu aç ve susuz kalan kişi, bir lokmanın ve bir yudum suyun değerini anlar; bu yüzden nimeti ziyan etmek istemez.", 3, (1, "“İsraf günahtır” yazıp açlık deneyimiyle ilişki kurmayan cevap 1 puan alır.")),
  istem="Two equal panels side by side with a thin border, each showing the same school dining table after a meal, seen slightly from above, with a waste bin standing on the floor next to the table. Left panel: four plates on the table with half of the rice and bread left, an open full bin with bread and food on top. Right panel: four clean empty plates stacked neatly, one covered container with leftover food, an almost empty bin. All plates lie on the table. No people, no writing. Leave an empty white strip under each panel."),
6: oo(("Hadiste orucun kalkana benzetilmesinin nedenini açıklayınız.", "Kalkan savaşçıyı darbeden korur; oruç da kişiyi kötü söz, kavga ve günahtan korur.", 3, (1, "“Oruç korur” yazıp neden koruduğunu (kötü söz, kavga) belirtmeyen cevap 1 puan alır.")),
  ("Mert'e sataşan arkadaşına söyleyebileceği, hadise uygun bir yanıt yazınız ve bu yanıtın tartışmayı nasıl etkileyeceğini açıklayınız.", "Örnek: “Ben oruçluyum, seninle tartışmak istemiyorum.” Mert sert karşılık vermediği için tartışma büyümeden biter.", 3, (2, "Hadise uygun bir yanıt yazıp sonucunu açıklamayan cevap 2 puan alır."))),
7: oy("KG17", "sahuru birlikte hazırlama", "Test 8, 20, 33 ve 39 ile aynı kumbara ve koli", "Ahıska ailesinde Ramazan'dan önce herkes yemeğini ayrı saatte, telefonuna bakarak yiyordu. Ramazan'da sahuru ve iftarı birlikte hazırlamaya başladılar. Bayramdan sonra da haftada üç akşam aynı sofrada buluşmaya devam ettiler.",
  ("Ailede Ramazan'dan önce ve sonra görülen iki değişikliği yazınız.", "Örnek: Ayrı saatlerde yerken aynı sofrada buluşmaya başlamışlar; telefona bakmak yerine yemeği birlikte hazırlamışlar. (Her biri 1 puan.)", 2, (1, "Yalnız bir değişikliği yazan cevap 1 puan alır.")),
  ("Orucun bu ailede hangi kazanımı güçlendirdiğini, değişikliğin bayramdan sonra da sürmesini kullanarak açıklayınız.", "Birlik ve kaynaşma güçlenmiştir. İftar ve sahur vakitleri aileyi aynı anda sofrada toplamış, bu alışkanlık bayramdan sonra da sürerek kalıcı olmuştur.", 4, (2, "Kazanımı (birlik, kaynaşma) yazıp alışkanlığın sürmesiyle ilişki kurmayan cevap 2 puan alır."))),
8: oy("KG3", "kan bağışı kayıtları", "Aynı koli verisi testte de vardı; soru toplama işlemiydi", "Bir bölge kan merkezi, iftardan sonra bağış kabul ettiği dört haftanın bağış sayılarını kaydetmiştir. Merkezin görevlisi, bağışçıların çoğunun “Oruçluyken hastaları daha çok düşündüm.” dediğini belirtmiştir.",
  ("Bağış sayısının haftalara göre nasıl değiştiğini iki veri kullanarak yazınız.", "Sayı her hafta artmıştır; örneğin 1. haftada 45 iken 4. haftada 110 olmuştur.", 2, (1, "“Artmıştır” yazıp tablodan iki veri göstermeyen cevap 1 puan alır.")),
  ("Bu değişimi, bağışçıların sözünü kullanarak orucun iki kazanımıyla ilişkilendiriniz.", "Empati: Açlığı yaşayan kişi, zorluk çeken hastaları düşünür. Yardımlaşma: Bu duyguyla kan vererek onlara destek olur. (Her biri 2 puan.)", 4, (2, "İki kazanımdan yalnız birini bağışçıların sözüyle ilişkilendiren cevap 2 puan alır.")),
  uyaran="tablo", g=ciz(tablo, "İftardan sonra kan bağışı", ["Ramazan haftası", "Bağış sayısı"], [["1. hafta", "45"], ["2. hafta", "62"], ["3. hafta", "88"], ["4. hafta", "110"]])),
9: oo(("Kaan'ın davranışının dayandığı inancı yazınız.", "Allah'ın her an, her yerde kendisini gördüğü inancı.", 2, (1, "Yalnız “Allah'a inanıyor” yazıp görüldüğü bilincini belirtmeyen cevap 1 puan alır.")),
  ("Bu bilincin Kaan'ın okul hayatına nasıl yansıyabileceğini bir örnekle açıklayınız.", "Örnek: Öğretmen sınıftan çıksa da kopya çekmez; kimse görmese bile Allah'ın gördüğünü bilir ve dürüst davranır.", 4, (2, "Dürüst bir davranış örneği verip bunun kimse görmediğinde de yapıldığını belirtmeyen cevap 2 puan alır."))),
10: oy("KG14", "değer ailesi", "Kazanımları yalnız listeletiyordu", "Bir öğrenci orucun kazandırdıklarını iki gruba ayırmıştır. 1. grup: sabır, irade, şükür. 2. grup: yardımlaşma, kaynaşma, dayanışma.",
  ("Öğrencinin grupları hangi ölçüte göre ayırdığını açıklayınız.", "1. gruptakiler kişinin kendisini geliştiren bireysel kazanımlar, 2. gruptakiler insanlar arasındaki ilişkiyi geliştiren toplumsal kazanımlardır.", 4, (2, "Yalnız bir grubun ortak özelliğini açıklayan ya da “bireysel ve toplumsal” yazıp anlamını belirtmeyen cevap 2 puan alır.")),
  ("“Zamanı planlama” ve “küsleri barıştırma” kazanımlarını uygun gruplara yerleştiriniz.", "Zamanı planlama 1. gruba, küsleri barıştırma 2. gruba. (Her biri 1 puan.)", 2, (1, "İki kazanımdan yalnız birini doğru gruba yazan cevap 1 puan alır."))),
11: oo(("Defne'nin fark ettiği şeyin orucun hangi kazanımıyla ilgili olduğunu nedeniyle yazınız.", "Şükür; gün boyu susuz kaldığı için suyun değerini anlamıştır.", 2, (1, "“Şükür” yazıp susuzluk deneyimiyle ilişki kurmayan cevap 1 puan alır.")),
  ("Ayette şükredene ne vaat edildiğini ve şükrün davranışa iki yansımasını yazınız.", "Nimetin artırılması (2 puan). Nimeti israf etmemek, ihtiyaç sahibiyle paylaşmak, emeği geçene teşekkür etmek gibi iki davranış (2 puan).", 4, (2, "Yalnız vaadi ya da yalnız iki davranışı yazan cevap 2 puan, tek davranış yazan cevap 1 puan alır."))),
12: oo(("Nehir'in davranışlarında eksik kalan iki kazanımı, metindeki davranışlarla eşleştirerek yazınız.", "Yemeğin yarısını bırakması: israf etmeme eksik. Kardeşine bağırması: öfkeyi denetleme eksik. (Her biri 2 puan.)", 4, (2, "Bir kazanımı davranışıyla eşleştiren ya da iki kazanımı davranış göstermeden yazan cevap 2 puan alır.")),
  ("Nehir'e, bu iki davranıştan birini düzeltmesi için yarın uygulayabileceği bir öneri yazınız.", "Örnek: Tabağına önce az yemek alsın, doymazsa ekleme yapsın. / Kızdığında “Ben oruçluyum.” deyip başka odaya geçsin.", 2, (1, "“İsraf etme” ya da “kızma” gibi nasıl yapılacağı belli olmayan öneri 1 puan alır."))),
13: oo(("Gün boyu 2. resimdeki durumu yaşamanın kişiye kazandırdığı iki duyguyu nedenleriyle yazınız.", "Empati: Yiyecek bulamayanların hâlini anlar. Şükür: Dolu tabağın değerini fark eder. (Her biri 2 puan.)", 4, (2, "Bir duyguyu nedeniyle ya da iki duyguyu nedensiz yazan cevap 2 puan alır.")),
  ("Bu iki duygudan birinin kişiyi hangi davranışa yönelteceğini yazınız.", "Örnek: Empati duyan kişi yemeğini yoksulla paylaşır. / Şükreden kişi yemeğini ziyan etmez.", 2, (1, "Bir davranış yazıp hangi duygudan kaynaklandığını belirtmeyen cevap 1 puan alır.")),
  istem="Two equal panels side by side with a thin border showing the same wooden table and the same white plate and glass, seen slightly from above. Left panel: the plate is full of rice with vegetables and the glass is full of water. Right panel: the plate is completely empty and clean and the glass is empty. Plate, fork and glass rest on the table; nothing floats. No people, no writing. Leave an empty white strip under each panel.",
  kok="Oruç üzerine yapılan sınıf tartışmasında iki resim gösterilmiştir. 1. resimde dolu bir tabak ve su bardağı, 2. resimde boş bir tabak ve boş bir bardak vardır."),
14: oo(("Resmin anlattığı kazanımı ayetle ilişkilendirerek açıklayınız.", "1. panel iftarı bekleyişi, yani sabrı; 2. panel sabrın ardından kavuşulan sofrayı anlatır. Ayet de Allah'ın sabredenlerle beraber olduğunu bildirir.", 4, (2, "“Sabır” yazıp yalnız resimle ya da yalnız ayetle ilişki kuran cevap 2 puan alır.")),
  ("Oruçla kazanılan sabrın okulda kullanılabileceği bir durum yazınız.", "Örnek: Zor bir matematik sorusunda hemen bırakmayıp yeniden denemek; kantinde sıranın kendisine gelmesini beklemek.", 2, (1, "Oruçtan bir sabır örneğini tekrarlayan, okuldan örnek vermeyen cevap 1 puan alır."))),
15: oo(("Orucun toplumsal kazanımlarını yaşatacak bir okul etkinliği öneriniz ve nasıl yapılacağını iki cümleyle anlatınız.", "Örnek: “Bir Kap Fazla” etkinliği. Her aile iftarda bir kap yemek getirir, yemekler okulda birlikte yenir ve artan kaplar yalnız yaşayanlara ulaştırılır.", 3, (1, "Etkinliğin yalnız adını yazan, nasıl yapılacağını anlatmayan cevap 1 puan alır.")),
  ("Etkinliğinizin güçlendireceği toplumsal kazanımı ve bunu nasıl güçlendireceğini açıklayınız.", "Örnek: Kaynaşma ve paylaşma; aileler aynı sofrada tanışır, yemeklerini yalnız yaşayanlarla bölüşür.", 3, (1, "Toplumsal kazanımın adını yazıp etkinlikle bağını kurmayan cevap 1 puan alır; sabır ya da irade gibi bireysel kazanım kabul edilmez."))),
}
