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
# ---- Din 6 · 6.3.1 Doğru sözlü olmayı kendi hayatına yansıtabilme ----
BT = []
BO = []
T = {
1: on("Doğru sözlü kişi hatasını gizlemez, başkasına yüklemez; olanı anlatır.", "Topu Kerem atmış; konuşmada parçaları saklama ve kediyi suçlama önerileri var.", "Kerem olanı anlatıp özür dilemelidir.",
  S("A", "Olanı anlatıp özür dilemek", "Vazoyu kedinin devirdiğini söylemek", "Konuşmada geçen bahaneyi çözüm sanır; bu söz yalandır.", "Parçaları saklayıp sorulmasını beklemek", "Susmayı dürüstlük sayar; parçaları saklamak gerçeği gizlemektir.", "Aynı vazodan alıp yerine koymak", "Zararı gidermeyi yeterli bulur, annesinden gerçeği saklar.")),
2: on("Kişi, birlikte olduğu insanlardan etkilenir; ayet müminlere doğru insanlarla olmayı emreder.", "“Doğrularla beraber olun” sözü istenen davranışı bildiriyor.", "Müminlerden doğrularla beraber olmaları istenir.",
  S("A", "Doğru insanlarla beraber olmaları", "Yanlış yapanlarla konuşmamaları", "Birlikte olmayı öğütleyen sözden küsmeyi emreden bir anlam çıkarır.", "Doğruları herkese anlatmaları", "“Doğrular” sözünü doğru bilgiler sanır; ayet doğru insanlardan söz eder.", "İbadetleri topluca yapmaları", "“Beraber olun” sözünü birlikte ibadet etmek diye anlar.")),
3: on("Bulunan eşya emanettir; doğruluk, onu sahibine ulaştırmayı gerektirir.", "Cüzdan bulunmuş, muhtarlığa verilmiş; muhtar adrese götürüp sahibine vermiş.", "Son aşamaya “Sahibine ulaşma” yazılır.",
  S("D", "Sahibine ulaşma", "Muhtarlıkta saklanma", "Teslim aşamasını son durum sanır; muhtar cüzdanı adrese götürmüştür.", "Berk'e geri verilme", "Bulan kişinin eşyaya sahip olacağını sanır; cüzdanın sahibi bellidir.", "İçindekileri dağıtma", "Emaneti yardım malı gibi düşünür; içindekiler sahibine aittir.")),
4: on("Hakkı olmayan parayı geri vermek dürüstlüktür.", "Verilmesi gereken 40 TL, verilen 50 TL; Ece fazla olan 10 TL'yi geri vermiş.", "Davranış dürüstlükle ilgilidir.",
  S("B", "Dürüstlük", "Cömertlik", "Para vermeyi ikram sanır; Ece kendisine ait olmayanı geri vermiştir.", "Tutumluluk", "Fişe bakmayı hesaplı harcamak gibi yorumlar.", "Merhamet", "Kasiyere acıdığını düşünür; davranışın nedeni hakkı gözetmektir.")),
5: on("Ayet, doğru söz söyleyenlere Allah'ın iki lütfunu bildirir.", "“İşlerinizi düzeltsin ve günahlarınızı bağışlasın” deniyor.", "Müjde, işlerin düzelmesi ve günahların bağışlanmasıdır.",
  S("C", "İşlerinin düzelmesi ve günahlarının bağışlanması", "Rızıklarının artması ve ömürlerinin uzaması", "Başka iyiliklerin karşılığını bu ayete yakıştırır; ayette rızık geçmez.", "İnsanlarca övülmesi ve sözlerinin dinlenmesi", "Doğruluğun toplumdaki sonucunu ayetin müjdesi sanır.", "Dualarının kabulü ve sıkıntılarının bitmesi", "İşlerin düzelmesini hiç sıkıntı yaşamamak gibi anlar.")),
6: yen("KG8", "ikinci el bisiklet ilanı", "7, 27 ve 33 ile aynı simge-davranış eşlemesi",
  "Doruk, üç yıldır kullandığı bisikletini satmak istemektedir. Bisikletin fren balatası aşınmıştır ve değişmesi gerekmektedir. Doruk dört ilan taslağı yazmıştır.\n\n**Doğru sözlü bir satıcı hangi taslağı yayımlamalıdır?**",
  S("D", "4. taslak", "1. taslak", "“Az kullanıldı” sözünü zararsız bir övgü sayar; bisiklet üç yıl kullanılmıştır.", "2. taslak", "Sürenin doğru yazılmasını yeterli bulur, frendeki kusurun gizlendiğini atlar.", "3. taslak", "Frenden söz edilmesine bakar; balata yeni değil, aşınmıştır."),
  "Satışta doğruluk, malın durumunu ve kusurunu olduğu gibi söylemektir.", "1 süreyi, 2 kusuru gizliyor, 3 yanlış bilgi veriyor; 4 hem süreyi hem kusuru söylüyor.", "Yayımlanacak ilan 4'tür.", zorluk="orta",
  g=ciz(kart, [("1. taslak", "Az kullanıldı, yenisinden farkı yok."), ("2. taslak", "Üç yıl kullanıldı, hiçbir sorunu yok."), ("3. taslak", "Üç yıl kullanıldı, fren balatası yeni."), ("4. taslak", "Üç yıl kullanıldı, fren balatası değişmeli.")])),
7: yen("KG15", "okul gazetesi maç haberi", "6, 27 ve 33 ile aynı simge-davranış eşlemesi",
  "Okul gazetesi muhabiri Yaren'in maçta tuttuğu notlar verilmiştir. Yaren, haberine şu cümleleri yazmıştır:\n\nI. Takımımız ilk yarıyı 2-0 geride kapattı.\nII. Maçı 3-2 kazandık.\nIII. Seyircilerin hepsi maçın sonuna kadar takımı destekledi.\n\n**Yaren'in cümlelerinden hangileri doğru sözlülüğe uygundur?**",
  S("B", "I ve II", "Yalnız II", "Takımın geride olduğunu yazmayı uygunsuz bulur; hoşa gitmese de bilgi doğrudur.", "I ve III", "Coşkulu anlatımı doğru bilgi sayar, sonucu bildiren II'yi atlar.", "I, II ve III", "Güzel göstermek için yapılan abartmayı yalan saymaz."),
  "Doğru sözlü kişi, hoşa gitmese de olanı yazar; abartarak gerçeği değiştirmez.", "Notlar I ve II'yi doğruluyor; III “hepsi” diyor, oysa bir bölüm seyirci ayrılmış.", "I ve II doğru sözlülüğe uygundur.", zorluk="zor",
  g=ciz(form, "Yaren'in maç notları", [("İlk yarı", "Rakip 2 - Biz 0"), ("Sonuç", "Biz 3 - Rakip 2"), ("Seyirci", "80 kişi geldi, 30'u ilk yarıda ayrıldı.")], sol=90)),
8: on("Eksik tartmak, müşteriyi aldatmak ve hakkını yemektir.", "1 kg istenince 800 g, 2 kg istenince 1,6 kg, 3 kg istenince 2,4 kg verilmiş.", "Kemal müşteriyi aldatıp eksik tartmaktadır.",
  S("B", "Müşterilerine eksik ürün vermektedir.", "Müşterilerine fazla ürün vermektedir.", "Terazide görünen ağırlık ile gerçek ağırlığı yer değiştirir.", "Yalnız az alan müşteriyi aldatmaktadır.", "İlk satıra bakar; üç müşterinin ürünü de eksiktir.", "Terazisini doğru ayarlamıştır.", "İstenen ile terazide görünen ağırlığın eşit olmasını yeterli bulur.")),
9: yen("KG2", "internetten çanta", "11, 30, 44 ve 47 ile aynı çürük elma kasası",
  "Nil'in annesi internetten bir çanta sipariş etmiştir. Çanta gelince ilandaki bilgilerle gelen ürünü tabloda karşılaştırmıştır.\n\n**Satıcının doğruluğa aykırı davranışı hangisidir?**",
  S("C", "Çantanın malzemesini farklı tanıtması", "Çantayı geç teslim etmesi", "Teslim süresinin ilanda yazılanla aynı olduğunu görmez.", "Çantanın fiyatını sonradan artırması", "Fiyat satırında bir değişiklik olmadığını fark etmez.", "Çantanın rengini yanlış göndermesi", "Renk satırında iki bilginin aynı olduğunu atlar."),
  "Bir ürünü olduğundan farklı tanıtmak müşteriyi aldatmaktır.", "Renk, fiyat ve süre aynı; ilanda “deri” yazılan malzeme plastik çıkmış.", "Aykırı davranış, malzemenin farklı tanıtılmasıdır.", uyaran="tablo", zorluk="kolay",
  g=ciz(tablo, "Çanta siparişi", ["", "İlanda yazan", "Gelen ürün"], [["Renk", "Lacivert", "Lacivert"], ["Malzeme", "Deri", "Plastik"], ["Fiyat", "650 TL", "650 TL"], ["Teslim", "3 gün", "3 gün"]])),
10: yen("KG3", "yangın alarmı şakası", "16, 18 ve 32 ile aynı yalan zinciri",
  "Bir apartmanda Onur, şaka olsun diye üç kez “Yangın var!” diye bağırmış, komşular aşağı inmiştir. Dördüncüsünde bodrumdan gerçekten duman çıkmıştır. Her seferinde aşağı inen kişi sayısı grafikte gösterilmiştir.\n\n**Grafikteki değişimden hangi sonuca ulaşılır?**",
  S("D", "Şaka için söylenen yalan da güveni azaltır.", "Tehlike gerçek olunca insanlar daha hızlı davranır.", "Dördüncü sütunun en kısa olduğunu görmez; yalnız 2 kişi inmiştir.", "Şaka olduğu bilinen söz güveni etkilemez.", "Şakayı zararsız sayar; aşağı inenler 24'ten 2'ye düşmüştür.", "Doğru söz, önceki yalanları unutturur.", "Dördüncü sözün doğru olmasını yeterli bulur, ona inanılmadığını atlar."),
  "Yalan söyleyen kişi, doğru söylediğinde de inandırıcı olmaz; şaka bunu değiştirmez.", "Aşağı inenler 24, 13, 5 olmuş; gerçek dumanda yalnız 2 kişi inmiş.", "Şaka için söylenen yalan da güveni azaltır.", uyaran="grafik", zorluk="zor",
  g=ciz(C.sutun, ["1. şaka", "2. şaka", "3. şaka", "Gerçek duman"], {"": [24, 13, 5, 2]}, "Aşağı inen kişi sayısı", ymax=25, adim=5)),
11: on("Malın kusurunu gizlemek müşteriyi aldatmaktır; hadis aldatanı uyarır.", "1. kasada çürükler altta gizlenmiş, 2. kasadaki elmaların hepsi sağlam.", "Uyarılan, 1. kasayı hazırlayan satıcıdır.",
  S("A", "1. kasayı hazırlayan; çürükleri gizlemiştir.", "1. kasayı hazırlayan; sağlam elma satmıştır.", "Kasayı doğru bulur; uyarının nedeni sağlam elmalar değil gizlenen çürüklerdir.", "2. kasayı hazırlayan; elmaları üst üste koymuştur.", "Dizilişe bakar; bu kasada müşteriden gizlenen bir şey yoktur.", "2. kasayı hazırlayan; kusuru söylememiştir.", "Kasada kusur bulunduğunu varsayar; bütün elmalar sağlamdır.")),
12: yen("KG5", "hastalanınca verilen söz", "31 ve 48 ile aynı tam saatinde gelme",
  "Rüzgâr, cumartesi günü arkadaşı Mete'nin kitaplığını kurmasına yardım edeceğine söz vermiştir. Cumartesi sabahı ateşi çıkmış, annesi evde dinlenmesi gerektiğini söylemiştir.\n\n**Verdiği söze değer veren Rüzgâr ne yapmalıdır?**",
  S("B", "Mete'ye hemen haber verip yeni bir gün önermeli", "İyileşince Mete'ye olanları anlatmalı", "Sonradan açıklamayı yeterli bulur; Mete cumartesi boşuna bekler.", "Mete arayıp sorunca hasta olduğunu söylemeli", "Haber verme sorumluluğunu söz verilen kişiye yükler.", "Mete'nin yardımsız da kurabileceğini düşünmeli", "İşin yapılmasına bakar, verdiği sözün sorumluluğunu atlar."),
  "Söz veren sözünden sorumludur; elinde olmayan bir engel çıkınca bunu zamanında bildirir ve sözünü telafi eder.", "Engel gerçek; önemli olan Mete'nin bekletilmemesi ve yardımın başka güne alınmasıdır.", "Rüzgâr hemen haber verip yeni bir gün önermelidir.", zorluk="orta"),
13: on("Yalan, şaka için de söylense yanlıştır; güveni zedeler.", "3. kart şaka için söylenen yalanı zararsız sayıyor; diğerleri doğru.", "Yanlış ifade 3. karttadır.",
  G("ABD", "Bir yalanı örtmek için yenisinin söylendiğini düşünmez; 2. kart doğrudur.", "Güven ile doğru söz arasındaki ilişkiyi kurmaz; 1. kart doğrudur.", "Doğruluğu yalnız konuşmayla sınırlar; 4. kart doğrudur.")),
14: on("Yalanın küçüğü de yanlıştır; doğru sözlü kişi güven kazanır, bulduğunu sahibine ulaştırır.", "I yanlış (Y), II doğru (D), III doğru (D). Ağaçta Y, D, D yolu izlenir.", "Efe 5 numaralı çıkışa ulaşır.",
  G("ABD", "I. yargıyı doğru sayar; fark edilmeyen yalanı zararsız bulur.", "II. yargıyı yanlış sayar; doğru sözün güven kazandırdığını atlar.", "III. yargıyı yanlış sayar; bulunan eşyayı emanet saymaz.")),
15: on("Hadis bir zincir kurar: Doğruluk iyiliğe, iyilik cennete götürür.", "“Doğruluk iyiliğe götürür” deniyor; cennet iyiliğin sonucu olarak anılıyor.", "Doğruluk insanı önce iyiliğe götürür.",
  S("D", "İyiliğe", "Sabra", "Doğru söylemenin güç olduğunu düşünür; hadiste sabır geçmez.", "Kötülüğe", "Zincirin öbür yarısını okur; kötülüğe götüren yalandır.", "Zenginliğe", "Dürüst kişinin çok kazanacağını düşünür; hadis böyle bir sonuç bildirmez."),
  kok="Ders kitabının arka kapağında şu hadis yer almaktadır:\n\nPeygamberimiz şöyle buyurmuştur: " + AYET.DOGRULUKHADIS + "\n\n**Hadise göre doğruluğun insanı ilk olarak götürdüğü şey nedir?**"),
16: yen("KG17", "ıslanan kütüphane kitabı", "10, 18 ve 32 ile aynı domino zinciri",
  "Baran'ın ödünç aldığı kütüphane kitabı ıslanmıştır. Sonrasında yaşananlar çizelgede verilmiştir.\n\n**Kazanın başka birinin haksızlığa uğramasına dönüşmesi hangi adımda başlamıştır?**",
  S("B", "2. adımda", "1. adımda", "Kitabın ıslanmasını suç sayar; bu bir kazadır, henüz kimse aldatılmamıştır.", "3. adımda", "Kaydı inceleyen görevliyi sorumlu tutar; görevli Baran'ın sözüne göre davranmıştır.", "4. adımda", "Haksızlığın görüldüğü adımı, başladığı adım sanır."),
  "Doğruyu gizleyen tek bir söz, suçsuz birinin zarar görmesine yol açabilir.", "1. adım kaza; 2. adımda Baran gerçeğe aykırı konuşuyor; 3 ve 4 bu sözün sonucu.", "Haksızlık 2. adımda başlamıştır.", zorluk="orta",
  g=ciz(cizelge, "Kitabın dört günü", [("1. adım", "Çantadaki matara açıldı, kitap ıslandı."), ("2. adım", "Baran görevliye “Kitabı böyle aldım.” dedi."), ("3. adım", "Görevli, kitabı daha önce alan Ceren'in adını buldu."), ("4. adım", "Ceren'den kitabın ücreti istendi.")])),
17: on("Doğruluk; sözde, ticarette, emanette ve verilen sözde görülür.", "a: telefonu teslim (emanet), b: olduğu gibi anlatma (söz), c: söz verilen kitap, d: kusurlu meyveyi ayırma (ticaret).", "Eşleştirme 1-b, 2-d, 3-a, 4-c'dir.",
  G("ABC", "Olduğu gibi anlatmak ile sözünü tutmayı yer değiştirir.", "Annesine doğruyu söylemek ile telefonu teslim etmeyi yer değiştirir.", "Kusurlu meyveyi ayırmak ile söz verilen kitabı getirmeyi yer değiştirir.")),
18: on("Yalan ortaya çıkınca güven kaybolur; güvenini yitiren kişi yalnızlaşır.", "Boşluktan önce yalan söyleme, sonra güvenin kaybolması var.", "Boş kutuya “Yalanın ortaya çıkması” yazılır.",
  S("B", "Yalanın ortaya çıkması", "Hatanın kabul edilmesi", "Hatayı kabul etmenin güveni azalttığını sanır; kabul etmek güveni onarır.", "Verilen sözün tutulması", "Doğruluğa ait bir davranışı seçer; ardından güven kaybı gelmez.", "Kişinin arkadaşından uzaklaşması", "Zincirin son adımını erkene alır; yalnızlaşma güven kaybından sonradır.")),
19: on("Doğru sözlü kişi hatasını kabul eder, bahane uydurmaz.", "Can ödevini unutmuş; arkadaşı defteri evde unuttuğunu söylemesini öneriyor.", "Can, unuttuğunu söyleyip özür dilemelidir.",
  S("A", "Ödevi unuttuğunu söyleyip özür dilemek", "Defterini evde unuttuğunu söylemek", "Arkadaşının önerisini zararsız sayar; ödev hiç yapılmamıştır.", "Öğretmen sorana kadar susup beklemek", "Susarak yalandan kurtulacağını düşünür, hatasını üstlenmez.", "Teneffüste ödevi arkadaşından yazmak", "Ödevin görünmesini yeterli bulur; başkasının emeğini kendisininmiş gibi sunar.")),
20: on("Ayet, ölçü ve tartıda hile yapanları uyarır.", "1. satıcı tam 1 kg veriyor; 2. satıcı mıknatısla 850 g veriyor.", "Ayetin 1. satıcıyı uyardığı söylenemez.",
  S("A", "Ayet, terazisini ayarlayan 1. satıcıyı uyarmaktadır.", "Ayet, 850 g veren 2. satıcıyı uyarmaktadır.", "Mıknatısın hile olduğunu fark etmez; yargı söylenebilir.", "1. satıcı, müşterinin hakkını gözetmektedir.", "Tam 1 kg verilmesinin hakkı gözetmek olduğunu görmez; yargı söylenebilir.", "2. satıcı, müşterisinin parasını haksız almaktadır.", "Eksik 150 gramın karşılığının da alındığını düşünmez; yargı söylenebilir."),
  kok="Pazar yerindeki iki satıcının tartma alışkanlıkları kartlarda verilmiştir. Pazar yerinin girişinde şu ayet yazılıdır:\n\n" + AYET.MUTAFFIFIN1 + "\n\n**Kartlar ve ayetle ilgili hangisi <u>söylenemez</u>?**"),
21: yen("KG9", "grupta yayılan haber", "3 ve 39 ile aynı cüzdan-muhtar kurgusu",
  "Lina'nın sınıf grubuna gelen mesaj verilmiştir. Lina haberi öbür gruplara da göndermek istemektedir ama yanlış bilgi yaymaktan çekinmektedir.\n\n**Lina göndermeden önce neyi öğrenmelidir?**",
  S("B", "Haberin okulun resmî sayfasında yer alıp almadığını", "Haberi daha önce kaç kişinin paylaştığını", "Çok paylaşılan bilginin doğru olacağını sanır.", "Haberi yazan kişinin yakın arkadaşı olup olmadığını", "Arkadaşına güvenmeyi haberin doğruluğuna kanıt sayar.", "Haberin gruba saat kaçta gönderildiğini", "Haberin yeni olmasını doğru olmasıyla karıştırır."),
  "Doğru sözlü kişi, duyduğu haberi doğruluğunu araştırmadan yaymaz.", "Mesajda kaynak yok, “diyorlar” deniyor; tatili duyurma yetkisi okuldadır.", "Lina, haberin okulun resmî sayfasında olup olmadığına bakmalıdır.", zorluk="orta",
  g=ciz(C.sohbet, [("Kaya", "Yarın okul tatilmiş, öyle diyorlar!", "sol"), ("Kaya", "Hemen herkese gönderin.", "sol"), ("Lina", "Bunu nereden öğrendin?", "sag"), ("Kaya", "Bilmiyorum, bana da böyle geldi.", "sol")], "6-C sınıf grubu")),
22: on("Doğruluk; sınavda kendi bilgisini yazmak, borcunu ödemek ve hatasını söylemekle görülür.", "I kendi bildiğini yazıyor, II borcunu ödemiyor, III kırdığını söyleyip yenisini alıyor.", "I ve III doğruluğa örnektir.",
  G("ABD", "Kırdığı kalemi söylemeyi doğruluk saymaz, III'ü atlar.", "Unutmayı özür sayar; Emre ertesi gün de borcunu ödememiştir.", "Ödenmeyen borcun küçük olduğunu düşünüp II'yi de kabul eder.")),
23: on("Doğru söz kırmadan, nezaketle söylenir.", "2. seçenekte Selin hem beğendiğini hem geliştirilecek yeri kibarca söylüyor.", "Uygun olan 2. seçenektir; gerçeği kırmadan söyler.",
  S("C", "2. seçenek; gerçeği kırmadan söyler.", "1. seçenek; arkadaşını üzmediği için doğrudur.", "Nezaketi yeterli bulur; Selin beğenmediği hâlde beğenmiş gibi yapıyor.", "2. seçenek; kusurları söylemeyi öne alır.", "Seçeneği bulur, beğendiği yerleri söylemesindeki nezaketi atlar.", "1. seçenek; duygusunu olduğu gibi söyler.", "“Harika olmuş” sözünün Selin'in gerçek düşüncesi olmadığını görmez.")),
24: yen("KG4", "hazır metinle sunum", "4 ve 40 ile aynı para üstü hesabı",
  "Asel, sunumundaki bir paragrafı internet sitesinden olduğu gibi almış ve sınıfta “Bu bölümü ben yazdım.” demiştir. Öğretmeni, sunumun güzel olduğunu ancak Asel'in doğruluğa aykırı davrandığını söylemiştir.\n\n**Asel, davranışını düzeltmek için ne yapmalıdır?**",
  S("A", "Paragrafı hangi siteden aldığını belirtmeli", "Paragraftaki birkaç kelimeyi değiştirmeli", "Metnin farklı görünmesini yeterli sayar; emek yine başkasınındır.", "Paragrafı ezberleyip kendi sesiyle anlatmalı", "Sunuş biçimini değiştirir, “ben yazdım” yalanını düzeltmez.", "Paragrafı daha kısa bir bölümle değiştirmeli", "Yanlışı metnin uzunluğunda arar; kısa alıntı da sahibine aittir."),
  "Başkasının emeğini kendisininmiş gibi göstermek aldatmaktır; doğru olan kaynağını söylemektir.", "Yanlış olan, metni kullanması değil “ben yazdım” demesidir.", "Asel paragrafı nereden aldığını belirtmelidir.", zorluk="orta"),
25: on("Doğruluk; emaneti sahibine vermek, sözünü tutmak ve hakkı olmayanı geri vermektir.", "1, 4 ve 5 doğruluğa uygun; 2 gizleme, 3 eksik tartma, 6 yalandır.", "“Doğruluğa uygun” sütununa 1, 4 ve 5 yerleştirilir.",
  G("BCD", "Kırdığı vazoyu saklamayı küçük bir hata sayar, para üstünü iade etmeyi atlar.", "Eksik tartmayı doğruluğa aykırı bulmaz, cüzdanı sahibine vermeyi atlar.", "İki sütunu ters kurar; bunlar doğruluğa aykırı davranışlardır."),
  kok="Sınıf panosu için hazırlanan altı davranış kartı, “Doğruluğa uygun” ve “Doğruluğa aykırı” sütunlarına ayrılacaktır.\n\n**“Doğruluğa uygun” sütununa hangi kartlar yerleştirilmelidir?**"),
26: yen("KG2", "yanılma-sır-yalan ayrımı", "1, 43 ve O4 ile aynı kırık vazo",
  "Gerçeğe uymayan her söz yalan değildir. Dört öğrencinin söylediği söz ile o anda bildiği bilgi tabloda karşılaştırılmıştır.\n\n**Hangi öğrenci yalan söylemiştir?**",
  S("C", "Kuzey", "Azra", "Yanlış çıkan her sözü yalan sayar; Azra saatin 14.00 olduğunu sanmaktadır.", "Bulut", "Söylememeyi yalan söylemek sanır; Bulut yanlış bilgi vermemiştir.", "Mina", "Bilmediğini söylemeyi gerçeği gizlemek gibi yorumlar."),
  "Yalan, kişinin doğrusunu bildiği hâlde gerçeğe aykırı söylemesidir.", "Kuzey kitabı kaybettiğini biliyor ama getireceğini söylüyor; ötekilerde bilerek yanıltma yok.", "Yalan söyleyen Kuzey'dir.", uyaran="tablo", zorluk="zor",
  g=ciz(tablo, "Söz ve bilgi", ["Öğrenci", "Söylediği", "O anda bildiği"], [["Azra", "“Film 14.00'te.”", "14.00 sanıyor, doğrusu 15.00."], ["Bulut", "“Bunu söyleyemem.”", "Arkadaşının sırrını biliyor."], ["Kuzey", "“Kitabın evde, yarın getiririm.”", "Kitabı kaybettiğini biliyor."], ["Mina", "“Cevabı bilmiyorum.”", "Cevabı bilmiyor."]], gen=[.6, 1.3, 1.3])),
27: yen("KG18", "kırılan kulaklık", "6, 7 ve 33 ile aynı simge-davranış eşlemesi",
  "Alper, ağabeyinin kulaklığına yanlışlıkla basıp kırmıştır. Durumu açıklamak için ağabeyine bir not bırakacaktır.\n\n**Hatasını doğru sözlülükle üstlenen not hangisidir?**",
  S("D", "Kulaklığına ben bastım, kırıldı; harçlığımla tamir ettireceğim.", "Kulaklığın kırılmış; nasıl olduğunu ben de çok merak ettim.", "Olayı bildirmeyi yeterli sayar, kimin yaptığının gizlendiğini atlar.", "Kulaklığını yerde bırakmasaydın üzerine basılıp kırılmazdı.", "Suçun ağabeye yüklenmesini açıklama sanır.", "Kulaklığın zaten eskiydi; kırılması seni üzmesin, yenisini alırsın.", "Hatayı küçülten sözü teselli sanır; Alper yaptığını söylemiyor."),
  "Hatasını üstlenen kişi, ne yaptığını açıkça söyler ve zararı gidermeye çalışır.", "D'de “ben bastım” deniyor ve tamir sözü veriliyor; ötekiler gizliyor ya da suçu başkasına atıyor.", "Doğru not D'dir.", zorluk="orta"),
28: yen("KG11", "deney raporu", "25 ve O10 ile aynı uygun-aykırı kartları",
  "Fen dersinde Poyraz, su ısındıkça sıcaklığın sürekli artacağını düşünmüştür. Üçüncü ölçümü beklediğinden düşük çıkınca rapora başka bir sayı yazmıştır. Bu durumla ilgili şu yargılar verilmiştir:\n\nI. Rapor, ölçülen değer değiştirildiği için doğruluğa aykırıdır.\nII. Raporun beklenen sonuca uyması, onu doğru yapar.\nIII. Poyraz ölçtüğünü yazıp farkın nedenini araştırmalıydı.\n\n**Bu yargılardan hangileri doğrudur?**",
  S("C", "I ve III", "Yalnız I", "Yanlışı görür, yapılması gerekeni anlatan III'ü atlar.", "I ve II", "Beklenen sonucun yazılmasını doğruluk sayar; ölçülen değer 41'dir.", "II ve III", "Değiştirilen sayının aldatma olduğunu görmez, I'i atlar."),
  "Doğruluk, beklediğimize uymasa da gördüğümüzü olduğu gibi yazmayı gerektirir.", "3. ölçüm 41 iken rapora 52 yazılmış; ölçülen değer gizlenmiş.", "I ve III doğru, II yanlıştır.", uyaran="tablo", zorluk="zor",
  g=ciz(tablo, "Suyun sıcaklığı (°C)", ["Ölçüm", "Ölçülen", "Rapora yazılan"], [["1", "30", "30"], ["2", "44", "44"], ["3", "41", "52"], ["4", "60", "60"]])),
29: on("Mekkeliler, güvenilir olduğu için Peygamberimize el-Emîn diyordu.", "Eşyalarını ona emanet etmeleri, ona güvendiklerini gösteriyor.", "Lakabı el-Emîn'dir.",
  G("BCD", "Hz. Hâlid'in “Allah'ın kılıcı” anlamındaki lakabını seçer.", "Hz. Ömer'in hakkı batıldan ayırdığı için aldığı lakabı seçer.", "Doğrulukla ilgili olduğu için Hz. Ebû Bekir'in lakabını Peygamberimize verir.")),
30: yen("KG17", "dürüst tamirci", "9, 11, 44 ve 47 ile aynı çürük elma kasası",
  "Çamaşır makinesi bozulan Nur Hanım, tamirci çağırmıştır. Tamirci, pahalı bir parça satabilecekken “Yalnızca kablosu gevşemiş, parça değişmesine gerek yok.” demiş ve küçük bir ücret almıştır.\n\n**Tamircinin bu sözünün en olası sonucu hangisidir?**",
  S("B", "Nur Hanım ona güvenir ve onu komşularına da önerir.", "Nur Hanım ucuz olduğu için ustalığından kuşku duyar.", "Düşük ücreti beceriksizlik sayar; arıza doğru bulunmuştur.", "Tamirci az kazandığı için müşterilerini kaybeder.", "O günkü kazanca bakar, doğruluğun getirdiği güveni düşünmez.", "Nur Hanım bundan sonra bütün işlerini ücretsiz ister.", "Dürüst davranmayı bedava çalışmak gibi yorumlar."),
  "Çıkarına aykırı olsa da doğruyu söyleyen kişi güven kazanır.", "Tamirci daha çok kazanabilecekken gerçeği söylemiş.", "En olası sonuç, Nur Hanım'ın güvenmesi ve onu önermesidir.", zorluk="orta"),
31: on("Söz veren sözünden sorumludur; söz, belirtilen yer ve zamanda yerine getirilir.", "Kartta cumartesi 15.00, Zeynep'in evi ve fen ödevi yazılı.", "Elif cumartesi 15.00'te Zeynep'in evinde olmalıdır.",
  S("C", "Cumartesi 15.00'te Zeynep'in evinde olmalıdır.", "Cumartesi uygun olduğu bir saatte gitmelidir.", "Günü tutmayı yeterli sayar; söz belirli bir saate verilmiştir.", "Ödevi kendi yapıp Zeynep'e göndermelidir.", "İşin bitmesine bakar; Elif gelip birlikte çalışmaya söz vermiştir.", "Zeynep yeniden çağırırsa gitmelidir.", "Verilen sözün hatırlatılmadan da bağladığını düşünmez.")),
32: on("Bir yalanı örtmek için yenileri söylenir ve sonunda güven kaybolur.", "Bora üç yalan söylemiş, sonunda her şey ortaya çıkmış.", "Tek yalanın başka yalana yol açmadığı sonucu çıkarılamaz.",
  S("A", "Bir yalan, başka yalanlara yol açmadan unutulur.", "İlk yalan söylenmeseydi ötekilere gerek kalmazdı.", "“Bunu örtmek için” sözünü atlar; bu sonuç çıkarılabilir.", "Yalanlar çoğalsa da gerçek ortaya çıkabilir.", "“Sonunda her şey ortaya çıktı” cümlesini atlar; bu sonuç çıkarılabilir.", "Yalan söyleyen, güvenilirliğini kaybeder.", "“Artık bana güvenilmiyor” sözünü atlar; bu sonuç çıkarılabilir."),
  kok="Bora, yaşadıklarından ders çıkarıp defterine şunları yazmıştır.\n\n**Bora'nın yazdıklarından hangi sonuç <u>çıkarılamaz</u>?**"),
33: yen("KG7", "atasözüyle anlatma", "6, 7 ve 27 ile aynı simge-davranış eşlemesi",
  "Deren, sabah komşunun camını kıranın kendisi olmadığını söylemiştir. Akşam sokaktaki güvenlik kamerası izlenince topu Deren'in attığı anlaşılmıştır. Ninesi bu olayı bir atasözüyle özetlemek istemektedir.\n\n**Ninesi hangi atasözünü söylemelidir?**",
  S("B", "Yalancının mumu yatsıya kadar yanar.", "Dost acı söyler.", "Doğru sözün kırıcı olabileceğini anlatan sözü seçer; olayda gizlenen bir yalan vardır.", "Damlaya damlaya göl olur.", "Küçük şeylerin birikmesini anlatan sözü yalanların çoğalmasına benzetir.", "Söz gümüşse sükût altındır.", "Susmanın değerini anlatan sözü seçer; Deren susmamış, yalan söylemiştir."),
  "“Yalancının mumu yatsıya kadar yanar” sözü, yalanın kısa sürede ortaya çıkacağını anlatır.", "Deren'in yalanı sabah söylenmiş, aynı günün akşamı kamera kaydıyla ortaya çıkmış.", "Uygun atasözü B'dir.", zorluk="orta"),
34: on("Hadiste üç alamet sayılır: yalan söylemek, sözünde durmamak, emanete hıyanet etmek.", "Kibirli davranmak hadiste geçmiyor.", "Sayılmayan davranış kibirli davranmaktır.",
  S("A", "Kibirli davranmak", "Yalan konuşmak", "Hadisteki ilk alameti gözden kaçırır.", "Sözünü tutmamak", "“Sözünde durmaz” ifadesinin aynı anlama geldiğini görmez.", "Emaneti korumamak", "“Hıyanet eder” sözünün anlamını bilmez.")),
35: on("Doğruluk verilen sözü, ticareti ve davranışları kapsar.", "I doğru (D), II yanlış (Y), III yanlış (Y). Ağaçta D, Y, Y yolu izlenir.", "Melis 4 numaralı çıkışa ulaşır.",
  G("ABC", "III. yargıyı doğru sayar; doğruluğu yalnız konuşma sanır.", "II. yargıyı doğru sayar; kusuru gizlemenin aldatmak olduğunu görmez.", "I. yargıyı yanlış sayar; söz tutmayı doğruluktan ayrı düşünür.")),
36: yen("KG5", "müze gişesi", "8, 20 ve O6 ile aynı terazi",
  "On üç yaşını yeni dolduran Cem, müze gişesindeki ücret listesini görmüştür. Yaşından küçük gösterdiği için görevli ona “On iki yaşında mısın?” diye sormuştur.\n\n**Cem doğru sözlü davranırsa ne yapar?**",
  S("C", "On üç yaşında olduğunu söyleyip 40 TL öder.", "Gülümseyip görevlinin kendi karar vermesini bekler.", "Susarak yanlış bilgiden yararlanmayı dürüstlük sayar.", "“Evet.” deyip çıkışta bağış kutusuna para atar.", "Sonradan yapılan iyiliğin yalanı düzelttiğini sanır.", "Birkaç gün önce on iki yaşında olduğunu söyleyip ücretsiz girer.", "Doğru görünen sözle gerçeği gizler; şimdiki yaşı on üçtür."),
  "Doğru sözlü kişi, çıkarına aykırı olsa da gerçeği söyler; yanıltıcı söz ve suskunlukla yarar sağlamaz.", "Cem 13 yaşında; listeye göre 13-18 yaş 40 TL öder.", "Cem yaşını söyleyip 40 TL öder.", zorluk="orta",
  g=ciz(form, "Müze giriş ücretleri", [("0-12 yaş", "Ücretsiz"), ("13-18 yaş", "40 TL"), ("19 yaş ve üstü", "120 TL")])),
37: on("Verilen söz, konu küçük de olsa yerine getirilir.", "Emre söz verip unutmanın önemli olmadığını yazmış; ötekiler güven, emanet ve hatayı söylemeyi anlatıyor.", "Yanlış düşünce Emre'nindir.",
  G("ABD", "Bulunan eşyanın bulana ait olacağını sanır; Zeynep'in düşüncesi doğrudur.", "Doğru söz ile güven arasındaki ilişkiyi kurmaz; Ada'nın düşüncesi doğrudur.", "Hatasını söylemenin zor olabileceğini düşünmez; Can'ın düşüncesi doğrudur.")),
38: on("Bir şeyi söylememek ile yanlış söylemek farklıdır; sır, yalan söylemeden de korunur.", "Defne sürprizi bozmak da yalan söylemek de istemiyor.", "Uygun cevap, söyleyemeyeceğini belirtmesidir.",
  S("B", "“Şimdilik söyleyemem, akşam göreceksin.”", "“Bir planımız yok, evde oturacağız.”", "Sürprizi korumaya bakar; bu cevap gerçeğe aykırıdır.", "“Arkadaşlar ders çalışmaya gelecek.”", "Doğruya yakın görünen cevabı seçer; arkadaşları kutlama için geliyor.", "“Sana sürpriz bir kutlama hazırlıyoruz.”", "Doğru söylemeyi yeterli bulur, sürprizin bozulduğunu atlar.")),
39: yen("KG9", "sahibi aranan matara", "3 ve 21 ile aynı cüzdan-muhtar kurgusu",
  "Nöbetçi öğrenci Beril, kayıp eşya dolabındaki matara için bir kayıt formu tutmaktadır. İki öğrenci, mataranın kendisine ait olduğunu söylemiştir.\n\n**Beril, emaneti gerçek sahibine vermek için ne yapmalıdır?**",
  S("B", "İkisinden de mataranın ayırt edici izini anlatmalarını istemeli", "Matarayı kendisine daha önce başvuran öğrenciye vermeli", "Erken gelmeyi sahip olmanın kanıtı sayar.", "Formu ikisine de okuyup mataranın kime ait olduğunu sormalı", "İpucunu kendisi verir; sahibi olmayan da “benim” diyebilir.", "Matarayı güvendiği arkadaşına verip öbürünü göndermeli", "Arkadaşlığı kanıt sayar; doğruluk herkese eşit davranmayı gerektirir."),
  "Emanet, gerçek sahibine verilir; bunun için sahibinin bileceği bir özellik sorulur.", "Formda kapağın içindeki çizik ve yıldız çıkartması yazılı; bunu ancak sahibi bilebilir.", "Beril, ikisinden de ayırt edici izi anlatmalarını istemelidir.", zorluk="orta",
  g=ciz(form, "Kayıp eşya formu", [("Eşya", "Mavi matara"), ("Bulunduğu yer", "Spor salonu"), ("Ayırt edici iz", "Kapağının içinde yıldız çıkartması var."), ("Teslim alan", "")])),
40: on("Dürüstlük, başkasının görüp görmemesine bağlı değildir.", "Elif “Kimse fark etmemişti ama geri dönüp parayı iade ettim.” diyor.", "Elif görülmese de dürüst davranmaktadır.",
  S("D", "Kimse görmese de dürüst davranmaktadır.", "Annesinden övgü almak için dürüst davranmaktadır.", "Annesinin “Aferin” demesini amaç sanır; Elif parayı daha önce iade etmiştir.", "Kasiyer istediği için parayı geri vermektedir.", "Kasiyerin fark ettiğini varsayar; mesajda kimsenin fark etmediği yazılı.", "Paranın kendisine gerekmediğini düşünmektedir.", "İadenin nedenini ihtiyaçla açıklar; neden hakkı olmamasıdır.")),
41: on("Doğru sözlülük kişinin vicdanını rahatlatır, ilişkileri ve toplumdaki güveni güçlendirir.", "I toplumu, II kişinin kendisini, III ilişkileri anlatıyor; üçü de doğruluğun sonucudur.", "Üç yargı da doğrudur.",
  G("ACD", "Toplum ve kişiye yararını görür, insan ilişkilerine etkisini atlar.", "Yalnız toplumdaki güveni düşünür, kişinin huzurunu ve ilişkilerini atlar.", "Kişisel yararlarını görür, toplumda güven oluşturduğunu atlar.")),
42: yen("KG1", "ödünç alınan bisiklet", "49 ile aynı kavram haritası boşluğu",
  "Tibet, komşusundan ödünç aldığı bisikleti cuma günü saat 17.00'de getireceğini söylemiştir. Bisikleti yağmurda dışarıda bırakmamış, temiz tutmuş ve cuma 17.00'de geri vermiştir.\n\n**Tibet doğruluğun hangi iki yönünü birlikte göstermiştir?**",
  S("D", "Emaneti koruma ve sözünde durma", "Emaneti koruma ve hatasını kabul etme", "Birincisini doğru bulur; metinde Tibet'in yaptığı bir hata yoktur.", "Ticarette dürüstlük ve sözünde durma", "İkincisini doğru bulur; bisiklet satılmamış, ödünç alınmıştır.", "Sır saklama ve doğru tanıklık etme", "Doğrulukla ilgili iki davranış yazar ama metindeki olaya bakmaz."),
  "Ödünç alınan eşya emanettir; zamanında geri vermek ise verilen sözü tutmaktır.", "Bisikleti yağmurdan koruyup temiz tutmuş (emanet), cuma 17.00'de getirmiş (söz).", "İki yön, emaneti koruma ve sözünde durmadır.", zorluk="orta"),
43: on("Hadiste doğruluğun iyiliğe, yalanın kötülüğe götürdüğü bildirilir.", "Ahmet vazoyu kırdığını olduğu gibi anlatmış; hadise göre doğruluk iyiliğe götürür.", "Ahmet'in davranışı onu iyiliğe götürür.",
  S("D", "İyiliğe götürür; çünkü olanı olduğu gibi anlatmıştır.", "Kötülüğe götürür; çünkü vazoyu kırmıştır.", "Kazayı yalanla aynı sayar; hadiste kötülüğe götüren yalandır.", "İyiliğe götürür; çünkü babası ona teşekkür etmiştir.", "Sonucu bulur, nedeni övgüye bağlar; hadiste neden doğruluktur.", "Kötülüğe götürür; çünkü salonda top oynamıştır.", "Oyunu öne alır; hadis söylenen sözle ilgilidir."),
  kok="Ahmet, vazoyu kırdığı günü günlüğüne yazmıştır. Babası günlüğün altına şu hadisi eklemiştir:\n\nPeygamberimiz şöyle buyurmuştur: " + AYET.DOGRULUKHADIS + "\n\n**Hadise göre Ahmet'in davranışı onu neye, niçin götürür?**"),
44: on("Satıcı, malın kusurunu müşteriye açıkça söylemelidir.", "2. seçenekte ezik domatesler ayrılıyor, durum söyleniyor ve ucuza satılıyor.", "Uygun olan 2. seçenektir; kusur gizlenmez.",
  S("A", "2. seçenek; malın kusurunu açıkça söyler.", "1. seçenek; domateslerin israfını önler.", "İsraf etmemeyi aldatmanın özrü sayar; kusur müşteriden gizleniyor.", "2. seçenek; domatesleri aynı fiyata satar.", "Seçeneği bulur, ezik domateslerin ucuza satıldığını atlar.", "1. seçenek; bütün müşterilere eşit davranır.", "Aynı fiyatı eşitlik sanır; müşteri ezik domatesten habersizdir.")),
45: yen("KG14", "aldatan örneğini bulma", "11 ile aynı hadis; soru tek kelimeyi okutuyordu",
  "Ticaretle ilgili bir sergide şu hadis yer almaktadır:\n\nPeygamberimiz şöyle buyurmuştur: " + AYET.ALDATAN + "\n\n**Bu hadisin uyardığı davranışı hangi satıcı yapmaktadır?**",
  S("C", "Son kullanma tarihinin üstüne fiyat etiketi yapıştıran bakkal", "Aynı ürünü karşı dükkândan daha pahalıya satan bakkal", "Pahalı satmayı aldatmak sayar; fiyat açıkça yazılıysa müşteri bilerek alır.", "Satılan ürünü geri almayacağını kapıya yazan bakkal", "Hoşuna gitmeyen kuralı hile sanır; kural müşteriye önceden bildirilmiştir.", "Bayat ekmeği “dünkü ekmek” yazıp ucuza satan bakkal", "Bayat ürün satmayı aldatmak sayar; durum açıkça söylenmiştir."),
  "Aldatmak, müşterinin bilmesi gereken bir gerçeği gizlemek ya da yanlış göstermektir.", "Etiketle son kullanma tarihi gizleniyor; öteki satıcılar durumu açıkça bildiriyor.", "Uyarılan davranışı tarihi kapatan bakkal yapmaktadır.", zorluk="orta"),
46: on("Sözü ile özü bir olan kişi, içinden geçeni ve gerçeği söyler; ona güvenilir.", "Arkadaşları “ne söylerse içimiz rahat eder” diyor.", "Kerem'in belirgin özelliği doğru sözlü olmasıdır.",
  S("D", "Doğru sözlü olması", "Güzel konuşması", "“Söz” kelimesine bakar; övülen, sözün güzelliği değil doğruluğudur.", "Sakin davranması", "“İçimiz rahat eder” sözünü Kerem'in sakinliği sanır.", "Sır saklaması", "Güveni sır tutmaya bağlar; metinde sözü ile özünün birliği anlatılır.")),
47: yen("KG15", "müşteri anketi ve reklam", "9, 11, 30 ve 44 ile aynı çürük elma kasası",
  "Bir oyuncak firması, 200 müşterisine ürününden memnun olup olmadığını sormuştur. Firma, sonucu reklamında kullanacaktır.\n\n**Grafiğe göre doğruluğa uygun reklam cümlesi hangisidir?**",
  S("D", "200 müşterimizden 60'ı ürünümüzden memnun.", "Müşterilerimizin çoğu ürünümüzden memnun.", "Memnun olanların yarıdan az olduğunu görmez.", "100 müşterimiz ürünümüzden memnun.", "En uzun sütunun sayısını alır; 100 kişi memnun olmayanlardır.", "Memnun olanlar, memnun olmayanlardan fazla.", "İki sütunu ters okur; 60, 100'den azdır."),
  "Reklamda doğruluk, sonucu iyi göstermese de gerçek sayıyı söylemektir.", "Memnun 60, kararsız 40, memnun değil 100; toplam 200.", "Doğruluğa uygun cümle D'dir.", uyaran="grafik", zorluk="orta",
  g=ciz(C.sutun, ["Memnun", "Kararsız", "Memnun değil"], {"": [60, 40, 100]}, "Müşteri sayısı", ymax=120, adim=20)),
48: on("Sözünü her zaman tutan kişiye güvenilir.", "Üç buluşmada da söz verilen saat ile gelinen saat aynı.", "Arkadaşları Zeynep'e güvenir.",
  S("A", "Sözüne güvenip onunla rahatça plan yapmaları", "Gelip gelmeyeceğini her seferinde sormaları", "Güven duyulmayan birine gösterilen tutumu seçer; Zeynep hep zamanında gelmiş.", "Buluşmalara kendilerinin geç gelmeye başlaması", "Beklemek zorunda kalmamayı geç gelmek için bir neden sayar.", "Onu buluşma saatini belirlemekle görevlendirmeleri", "Dakik olmayı görev vermeyle karıştırır; en olası etki güvendir.")),
49: on("Bulunan eşya emanettir; onu sahibine vermeye emanete riayet denir.", "Boş alanın altındaki örnek “Bulduğunu sahibine vermek”.", "Boş yere “Emanete riayet” yazılır.",
  S("A", "Emanete riayet", "Hatayı kabul etme", "Doğruluğun başka bir alanını yazar; örnekte yapılmış bir hata yoktur.", "Nezaketli konuşma", "Eşyayı geri vermeyi kibarlık sayar; örnek söz değil emanetle ilgilidir.", "İhtiyaç sahibine yardım", "Sahibine vermeyi bağış sanır; eşya zaten onundur.")),
50: yen("KG8", "sınıf başkanı adayları", "37 ile aynı dört mesaj kurgusu",
  "Sınıf başkanlığı seçiminde adaylar konuşma yapacaktır. Başkanın yapabilecekleri bir kâğıda yazılıp panoya asılmıştır.\n\n**Hangi adayın sözü, tutabileceği bir söz olduğu için doğruluğa uygundur?**",
  S("C", "“Kitaplığa yeni kitap alınmasını okul meclisinde önereceğim.”", "“Beni seçerseniz haftalık sınavların sayısını azaltacağım.”", "Hoşa giden vaadi doğru sayar; sınav sayısına başkan karar vermez.", "“Ders saatlerini herkesin istediği gibi kısaltacağım.”", "Çoğunluğun isteğini yeterli bulur; ders saatini başkan değiştiremez.", "“Kantindeki yiyeceklerin fiyatını yarıya indireceğim.”", "Yararlı bir amacı tutulabilir söz sanır; fiyatlar başkanın görevinde değildir."),
  "Doğru sözlü kişi, yerine getiremeyeceği bir sözü vermez.", "Listede okul meclisine öneri götürmek var; sınav, ders saati ve fiyat belirlemek yok.", "Doğruluğa uygun söz C'dir.", zorluk="orta",
  g=ciz(C.afis, "Sınıf başkanı neler yapabilir?", ["Nöbet listesini hazırlar.", "Okul meclisine öneri götürür.", "Öğretmene sınıfın isteklerini iletir."])),
}
O = {
1: oo(("Doğru sözlülük kavramını kendi cümlenizle tanımlayınız.", "Olanı ve bildiğini gerçeğe uygun söylemek; sözü ile davranışının birbirini tutması.", 3, (1, "Yalnız “yalan söylememek” yazıp gerçeğe uygunluğu ya da söz-davranış uyumunu belirtmeyen cevap 1 puan alır.")),
  ("Gerçeği hiç söylemeyip susan birinin her durumda doğru sözlü sayılıp sayılmayacağını bir örnekle açıklayınız.", "Sayılmaz. Örnek: Suçsuz arkadaşı azarlanırken camı kimin kırdığını bilip susan kişi, gerçeği gizlemiş olur.", 3, (1, "“Sayılmaz” yazıp susmanın gerçeği gizlediği bir örnek vermeyen cevap 1 puan alır."))),
2: oo(("Ayette müminlere verilen iki emri yazınız.", "Allah'a karşı gelmekten sakınmak; doğrularla beraber olmak. (Her biri 1 puan.)", 2, (1, "İki emirden yalnız birini yazan cevap 1 puan alır.")),
  ("Doğru insanlarla arkadaşlık etmenin kişinin sözlerini nasıl etkileyebileceğini bir örnekle açıklayınız.", "Örnek: Hatasını saklamayan arkadaşlarını gören kişi de hatasını söylemekten çekinmez; doğru söylemek alışkanlık olur.", 4, (2, "“İyi etkiler” yazıp arkadaşın hangi davranışının örnek alındığını göstermeyen cevap 2 puan alır."))),
3: oy("KG5", "unutulan minibüs ücreti", "Test 3, 21 ve 39 ile aynı cüzdan kurgusu", "Kalabalık bir minibüste Sarp'tan ücret alınması unutulmuştur. Sarp indikten sonra bunu fark etmiştir. Arkadaşı “Şoför istemedi, senin suçun değil.” demiştir. Aynı minibüs yarın sabah da geçecektir.",
  ("Arkadaşının sözünü doğruluk açısından değerlendiriniz.", "Yanlıştır; istenmese de Sarp yolculuk yapmıştır ve ücret şoförün hakkıdır. Hakkı bilerek vermemek doğruluğa aykırıdır.", 4, (2, "“Yanlıştır” yazıp ücretin şoförün hakkı olduğunu belirtmeyen cevap 2 puan alır.")),
  ("Sarp'ın yarın sabah yapabileceği bir davranış yazınız.", "Örnek: Şoföre durumu anlatıp iki yolculuğun ücretini birden öder.", 2, (1, "Yalnız “öder” yazıp unutulan ücreti ne zaman ya da nasıl ödeyeceğini göstermeyen cevap 1 puan alır."))),
4: oy("KG18", "yaş sınırı olan oyun", "Test 1, 26 ve 43 ile aynı kırık vazo", "On bir yaşındaki Toprak, yalnız on üç yaşından büyüklerin girebildiği bir oyuna üye olurken doğum yılını değiştirmiştir. “Kimseye zararı yok, bu yalan sayılmaz.” diye düşünmektedir.",
  ("Toprak'ın düşüncesini doğru sözlülük açısından değerlendiriniz.", "Yanlıştır; gerçeğe aykırı bilgiyi bilerek vermiştir. Yalan yazıyla da ekrana karşı da söylense yalandır; kendisi de yaşına uygun olmayan içerikten zarar görebilir.", 4, (2, "“Yalan söylemiştir” yazıp bunun bilerek verilen yanlış bilgi olduğunu açıklamayan cevap 2 puan alır.")),
  ("Toprak'ın dürüst kalarak yapabileceği bir davranış yazınız.", "Örnek: Üyeliğini silip ailesiyle yaşına uygun bir oyun seçebilir.", 2, (1, "“Yalan söylememeli” gibi yapacağı işi göstermeyen cevap 1 puan alır."))),
5: oo(("Hadisteki boşlukları doldurunuz.", "Kötülüğe; cehenneme. (Her biri 1 puan.)", 2, (1, "İki boşluktan yalnız birini doğru dolduran cevap 1 puan alır.")),
  ("Hadisteki “götürür” sözü, tek bir yalanın sonuçları hakkında ne düşündürüyor? Bir örnekle açıklayınız.", "Bir yalan orada kalmaz, yeni kötülüklere yol açar. Örnek: Kırdığı eşyayı gizleyen kişi, suçsuz birinin suçlanmasına neden olabilir.", 4, (2, "Yalanın başka kötülüklere yol açtığını yazıp örnek vermeyen cevap 2 puan alır."))),
6: oo(("Hangi teraziyi kullanan satıcının ayetteki uyarının kapsamına girdiğini gerekçesiyle yazınız.", "2. teraziyi kullanan; çünkü gizli ağırlıkla eksik tartıp müşteriyi aldatmaktadır.", 3, (1, "“2. terazi” yazıp gizli ağırlığın müşterinin hakkını eksilttiğini açıklamayan cevap 1 puan alır.")),
  ("Pazardaki herkes 2. satıcı gibi davransaydı alışverişin nasıl değişeceğini açıklayınız.", "Kimse tartıya güvenmez, herkes ürününü yeniden tartmak ister; tartışmalar çoğalır ve insanların hakkı yenir.", 3, (1, "“Kötü olur” ya da “güven kalmaz” yazıp alışverişteki bir değişikliği göstermeyen cevap 1 puan alır."))),
7: oo(("Hadiste sayılan üç alameti yazınız.", "Yalan söylemek; sözünde durmamak; emanete hıyanet etmek. (Her biri 1 puan.)", 3, (2, "Doğru yazılan her alamet 1 puan alır; üç alametten ikisini yazan cevap 2 puan alır.")),
  ("Bu üç davranışın insanlar arasında ortak olarak neyi yok ettiğini nedeniyle açıklayınız.", "Güveni yok eder; çünkü üçünde de kişinin sözü ile yaptığı birbirini tutmaz, karşısındaki kişi aldatılmış olur.", 3, (1, "“Güveni” yazıp sözle davranış arasındaki uyumsuzluğu açıklamayan cevap 1 puan alır."))),
8: oy("KG12", "buruşturulan kâğıt", "Test 10, 16, 18 ve 32 ile aynı domino zinciri", "Rehber öğretmen düz bir kâğıdı göstermiş, sonra onu buruşturup yeniden açmıştır. “Güven bu kâğıda benzer.” demiştir. Kâğıt açılmış ama üzerindeki izler kalmıştır.",
  ("Bu benzetmede buruşturmanın ve kalan izlerin neyi anlattığını yazınız.", "Buruşturma: yalan söylemek, sözünde durmamak. Kalan izler: özür dilense de hemen geri gelmeyen güven. (Her biri 1 puan.)", 2, (1, "Yalnız buruşturmayı ya da yalnız kalan izleri açıklayan cevap 1 puan alır.")),
  ("Arkadaşına yalan söyleyen birinin güveni yeniden kazanmak için atması gereken iki adımı nedenleriyle yazınız.", "Örnek: Gerçeği söyleyip özür diler, çünkü hatasını üstlendiğini gösterir. Bundan sonra verdiği sözleri tutar, çünkü güven davranışla yeniden kurulur. (Her biri 2 puan.)", 4, (2, "Bir adımı nedeniyle ya da iki adımı nedensiz yazan cevap 2 puan alır."))),
9: oo(("Ayete göre doğru söz söylemenin iki sonucunu yazınız.", "Allah'ın işleri düzeltmesi; günahları bağışlaması. (Her biri 1 puan.)", 2, (1, "Ayetteki iki sonuçtan yalnız birini yazan cevap 1 puan alır.")),
  ("“İşlerinizi düzeltsin” ifadesini bir öğrencinin okul hayatından bir örnekle açıklayınız.", "Örnek: Konuyu anlamadığını doğruca söyleyen öğrenciye öğretmeni yeniden anlatır; öğrenci eksiğini tamamlar ve dersi düzelir.", 4, (2, "Doğru söz örneği verip bunun hangi işi düzelttiğini göstermeyen cevap 2 puan alır."))),
10: oy("KG7", "büyük gelen kazak", "Test 25 ve 28 ile aynı uygun-aykırı kartları", "Lara'nın ninesi ona haftalarca uğraşarak bir kazak örmüştür. Kazak Lara'ya büyük gelmiştir. Ninesi “Nasıl, oldu mu?” diye sormuştur.",
  ("Lara'nın hem doğruyu söyleyen hem de ninesini kırmayan cevabını yazınız.", "Örnek: “Ellerine sağlık nineciğim, rengine bayıldım. Biraz büyük geldi, kollarını birlikte kısaltabilir miyiz?”", 3, (1, "Kazağın büyük olduğunu söyleyen ama ninesinin emeğine değer vermeyen cevap 1 puan alır.")),
  ("“Harika oldu, tam geldi.” demenin neden en iyi cevap olmadığını açıklayınız.", "Gerçeğe aykırıdır; ninesi kazağın büyük olduğunu bilemez, düzeltemez ve sonradan öğrenirse Lara'nın sözüne güveni azalabilir.", 3, (1, "“Yalandır” yazıp bunun ninesi ya da kazak için sonucunu açıklamayan cevap 1 puan alır."))),
11: oo(("Hangi kasayı hazırlayan satıcının hadisteki uyarının kapsamına girdiğini gerekçesiyle yazınız.", "1. kasa; çürük elmaları altta gizleyerek müşteriyi aldatmaktadır.", 3, (1, "“1. kasa” yazıp çürüklerin müşteriden gizlendiğini belirtmeyen cevap 1 puan alır.")),
  ("1. kasanın satıcısının çürük elmaları aldatmadan nasıl değerlendirebileceğini yazınız.", "Örnek: Çürükleri ayırır, durumunu söyleyerek ucuza satar ya da hayvan yemi olarak verir.", 3, (2, "Çürükleri ayırmasını yazıp müşteriye durumu bildirmesini ya da ne yapacağını belirtmeyen cevap 2 puan alır.")),
  istem="Two equal panels side by side with a thin border, each showing one open wooden fruit crate cut away at the front so that all three layers of apples are visible. Left panel: the top layer has five shiny red apples, the middle and bottom layers have brown rotten apples with dark spots. Right panel: all three layers have shiny red healthy apples. Both crates stand on a market table. No people, no writing. Leave an empty white strip under each panel."),
12: oo(("Defne'nin yalan söylemeden ve sürprizi bozmadan verebileceği bir cevap yazınız.", "Örnek: “Bunu şimdi söyleyemem, cumartesiyi bekle.” (Gerçeğe aykırı cevap puan almaz.)", 3, (1, "Yalan içermeyen ama sürprizi belli eden cevap 1 puan alır.")),
  ("Sır saklamak ile yalan söylemek arasındaki farkı bu olaydan örnekle açıklayınız.", "Sır saklayan bilgiyi vermez: “Söyleyemem.” Yalan söyleyen yanlış bilgi verir: “Hiçbir planımız yok.”", 3, (1, "Yalnız sır saklamayı ya da yalnız yalanı açıklayan cevap 1 puan alır."))),
13: oo(("Kerem'in davranışını ayete göre değerlendiriniz.", "Yanlıştır; söz vermiş, gelmemiş ve haber de vermemiştir. Ayete göre söz veren, sözünden sorumludur.", 3, (1, "“Yanlıştır” yazıp ayetteki sorumlulukla ilişki kurmayan cevap 1 puan alır.")),
  ("Kerem'in şimdi arkadaşına söyleyebileceği iki cümle yazınız.", "Örnek: “Haber vermeden gelmediğim için özür dilerim. Yarın saat 15.00'te gelip ödevi birlikte bitirelim.”", 3, (2, "Özür dileyen ama sözünü nasıl telafi edeceğini yazmayan cevap 2 puan alır."))),
14: oo(("Mekkelilerin Peygamberimize verdiği lakabı ve anlamını yazınız.", "el-Emîn (1 puan); güvenilir kişi (1 puan).", 2, (1, "Lakabı ya da anlamını tek başına yazan cevap 1 puan alır.")),
  ("Mekkelilerin değerli eşyalarını ona bırakmasından, güvenin nasıl kazanıldığı hakkında çıkardığınız sonucu açıklayınız.", "Güven bir günde ve sözle değil, uzun süre doğru konuşup emanetleri korumakla kazanılır. Onu yıllarca böyle gören insanlar eşyalarını çekinmeden bırakmıştır.", 4, (2, "“Ona güveniyorlardı” yazıp bu güvenin hangi davranışlarla kazanıldığını belirtmeyen cevap 2 puan alır."))),
15: oo(("Sözde, ticarette ve emanette doğruluğu hatırlatan birer slogan yazınız.", "Örnek: “Sözün senin imzandır.” / “Terazin de dilin gibi doğru olsun.” / “Bulduğun senin değil, emanettir.” (Her biri 1 puan.)", 3, (2, "Her uygun slogan 1 puan alır; üç alandan ikisine slogan yazan cevap 2 puan alır.")),
  ("Bu alanlardan birini okulda yaşatacak bir uygulama öneriniz.", "Örnek: Görevlisi olmayan bir kırtasiye rafı kurulur; öğrenci aldığı ürünün parasını kutuya kendisi bırakır. Bu, ticarette doğruluğu yaşatır.", 3, (1, "Uygulamanın adını yazıp nasıl işleyeceğini ya da hangi alanla ilgili olduğunu göstermeyen cevap 1 puan alır."))),
}
