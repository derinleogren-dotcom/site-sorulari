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
# ---- Din 6 · 6.2.2 Oruç ibadeti hakkında bilgi toplayabilme ----
BT = []
BO = []
def gunserit(L):
    """24 saatlik şerit: [(ad, imsak, akşam)] ondalık saat; oruçlu süre renkli."""
    o = ""; X = lambda s: 92 + 312 * s / 24; f = lambda s: f"{int(s):02d}.{round(s % 1 * 60):02d}"
    for i, (a, b, c) in enumerate(L):
        y = 30 + i * 66
        o += C.t(6, y + 18, a, 12.5, "start", True, C.KOYU) + f'<rect x="{X(0)}" y="{y}" width="312" height="26" fill="#33416b"/><rect x="{X(b):.1f}" y="{y}" width="{X(c) - X(b):.1f}" height="26" fill="{C.PAL[5]}" stroke="{C.KOYU}"/>'
        o += C.t(X(b), y - 6, f"imsak {f(b)}", 11.5) + C.t(X(c), y - 6, f"akşam {f(c)}", 11.5) + C.t((X(b) + X(c)) / 2, y + 17, "oruçlu", 12, b=True)
    y = 30 + len(L) * 66 - 28
    for s in (0, 6, 12, 18, 24): o += C.t(X(s), y + 6, str(s), 11)
    return C.svg(420, y + 14, o)
T = {
1: on("Oruç, tan yerinin ağardığı imsak vaktinde başlar ve güneşin battığı akşam vaktinde biter.", "Şeritte imsak 04.20, akşam 19.45; güneşin doğuşu ve öğle orucun sınırı değildir.", "Zeynep 04.20 ile 19.45 arasında oruçludur.",
  G("BCD", "Orucun imsakta değil güneş doğunca başladığını sanır; 06.00'yı alır.", "Başlangıcı doğru bulur, orucu öğle ezanında bitirir.", "Başlangıcı güneşin doğuşu, bitişi öğle ezanı sanır; iki sınırı da kaçırır."),
  kok="Zeynep, Ramazan'da bir günün önemli vakitlerini saatleriyle zaman şeridine yazmıştır.\n\n**Zeynep o gün hangi saatler arasında oruçlu kalmıştır?**"),
2: on("Farz, dinin yapılmasını kesin olarak istediği görevdir; oruç önceki ümmetlere de farz kılınmıştır.", "Ayette “sizden öncekilere farz kılındığı gibi” denir.", "Ayete göre oruç, Müslümanlardan önceki ümmetlerin de ibadetidir.",
  S("A", "Oruç, önceki ümmetlere de emredilmiş bir ibadettir.", "Oruç, ilk kez Müslümanlara emredilmiş bir ibadettir.", "“Size de farz kılındı” sözünü okur, “öncekilere” sözünü atlar.", "Oruç, dileyenin tutacağı isteğe bağlı bir ibadettir.", "Ramazan orucunu nafile oruçla karıştırır; ayette “farz kılındı” denir.", "Oruç, önceki ümmetlerden sonra kaldırılmış bir ibadettir.", "“Öncekilere” sözünü geçmişte kalmış bir görev gibi yorumlar.")),
3: yen("KG4", "misafir öğrenci rehberi", "4, 18 ve 42 ile aynı vakit boşluğu",
  "Okula yurt dışından gelen öğrenciler için “Orucu Tanıyalım” adlı bir rehber hazırlanmıştır. Din kültürü öğretmeni, basılmadan önce rehberin taslağını incelemiş ve bir maddenin düzeltilmesini istemiştir.\n\n**Öğretmenin düzeltilmesini istediği madde hangisidir?**",
  S("D", "4. madde", "1. madde", "Orucun imsakta değil güneş doğunca başladığını sanır.", "2. madde", "Sahura kalkmayı orucun şartı sanır; sahur sünnettir.", "3. madde", "Unutarak yemenin orucu bozduğunu sanır; kişi orucuna devam eder."),
  "Yolculuk geçici bir engeldir; yolcu tutamadığı orucu sonra kaza eder. Fidye, oruca hiç gücü yetmeyenler içindir.", "1, 2 ve 3. maddeler doğru; 4. madde yolcuya fidye vermesini söylüyor.", "Düzeltilecek madde 4'tür: Yolcu, tutamadığı günler sayısınca oruç tutar.",
  g=ciz(defter, "Orucu Tanıyalım (taslak)", ["Oruç, tan yeri ağarınca (imsakta) başlar.", "Sahura kalkmayan kişi de oruç tutabilir.", "Oruçlu olduğunu unutup yiyen kişi, hatırlayınca bırakır ve orucuna devam eder.", "Yolculuk nedeniyle tutulamayan her gün için fidye verilir."], True)),
4: yen("KG8", "dört ilçenin vakitleri", "3, 18 ve 42 ile aynı vakit boşluğu",
  "Bir il müftülüğünün hazırladığı tabloda dört ilçenin aynı güne ait vakitleri verilmiştir.\n\n**O gün hangi ilçede oruç en uzun sürer?**",
  S("B", "II. ilçe", "I. ilçe", "Süreyi imsaktan değil güneşin doğuşundan başlatır; 05.35-19.42 arasını en uzun bulur.", "III. ilçe", "İmsak vakti en erken olan ilçeyi seçer, akşam vaktine bakmaz.", "IV. ilçe", "Akşam vakti en geç olan ilçeyi seçer, imsak vaktine bakmaz."),
  "Oruç süresi, imsak ile akşam vakti arasında geçen zamandır; güneşin doğuşu başlangıç değildir.", "I: 15 saat 17 dk; II: 15 saat 30 dk; III: 15 saat 15 dk; IV: 15 saat 12 dk.", "En uzun oruç II. ilçede tutulur.", zorluk="zor", uyaran="tablo",
  g=ciz(tablo, "Vakitler", ["İlçe", "İmsak", "Güneş", "Akşam"], [["I", "04.25", "05.35", "19.42"], ["II", "04.10", "05.45", "19.40"], ["III", "04.00", "05.50", "19.15"], ["IV", "04.58", "06.10", "20.10"]])),
5: on("Bakara suresinin 187. ayeti orucun iki sınırını belirler: tan yerinin ağarması ve akşam.", "“Tan yeri ağarıncaya kadar yiyin, için.” başlangıcı; “akşama kadar orucu tam tutun” bitişi gösterir.", "Oruç tan yeri ağarınca başlar, akşam olunca biter.",
  S("C", "Tan yeri ağarınca başlar, akşam olunca biter.", "Akşam olunca başlar, tan yeri ağarınca biter.", "Ayetteki iki zamanı bulur, yeme içmeye izin verilen geceyi oruç süresi sanır.", "Güneş doğunca başlar, akşam olunca biter.", "Tan yerinin ağarmasını güneşin doğuşuyla aynı an sanır.", "Tan yeri ağarınca başlar, öğle olunca biter.", "Başlangıcı bulur, “akşama kadar” ifadesini atlar.")),
6: yen("KG8", "öğretmene sorulan sorular", "7, 32, 37 ve 46 ile aynı bozar/bozmaz listesi",
  "Ramazan'da din kültürü öğretmeninin soru kutusuna dört oruçlu öğrenci not bırakmıştır. Notlarda, oruçluyken yaptıkları işler yazılıdır.\n\n**Öğretmen hangi öğrenciye “Bu orucu kaza etmelisin.” yanıtını verir?**",
  S("D", "Mina", "Ali", "Unutarak yemenin orucu bozduğunu sanır; kişi hatırlayınca orucuna devam eder.", "Nil", "Suyun tene değmesini su içmek gibi sayar; yıkanmak orucu bozmaz.", "Can", "Her ilacın orucu bozduğunu sanır; göz damlası orucu bozmaz."),
  "Yemek, içmek ve ağızdan ilaç almak orucu bozar; unutarak yemek, yıkanmak ve göz damlası bozmaz. Bozulan oruç kaza edilir.", "Mina şurubu bilerek ve ağızdan içmiştir; öteki üç durumda oruç bozulmaz.", "Kaza etmesi gereken öğrenci Mina'dır.", zorluk="orta",
  g=ciz(kart, [("Ali", "Unutup bir elmanın yarısını yedim, hatırlayınca bıraktım."), ("Nil", "Öğle sıcağında duş aldım, saçımı yıkadım."), ("Can", "Gözüme doktorun verdiği damlayı damlattım."), ("Mina", "Boğazım ağrıyınca öğle vakti öksürük şurubu içtim.")])),
7: on("Bir davranışın orucu bozup bozmadığına, ağız yoluyla bilerek bir şey alınıp alınmadığına bakılarak karar verilir.", "1, 2 ve 3. kartlarda bilerek yeme, içme ve ağızdan ilaç alma var; 4, 5 ve 6. kartlarda yok.", "I ve II doğrudur; III, ağızdan alınan ilaç orucu bozduğu için yanlıştır.",
  S("C", "I ve II", "Yalnız I", "4, 5 ve 6. kartları doğru yerleştirir, bilerek su içmeyi bozmaz sayar.", "I ve III", "İlacı yiyecek saymadığı için orucu bozmadığını düşünür.", "I, II ve III", "I ve II'yi doğrular, 3. karttaki ilacın ağızdan alındığını gözden kaçırır.")),
8: on("Geçici engeli olan (hasta, yolcu) orucunu sonra kaza eder; oruca hiç gücü yetmeyen fidye verir.", "Selin'in gribi ve Ahmet Bey'in yolculuğu geçicidir; Nuri Dede'nin iyileşme ümidi yoktur.", "“Fidye verir” ifadesi 3. satıra yazılır.",
  S("B", "Yalnız 3. satıra", "Yalnız 1. satıra", "Her hastanın fidye vereceğini sanır; Selin birkaç günde iyileşecektir.", "2. ve 3. satırlara", "Yolculuğu da kalıcı engel sayar; yolcu orucunu kaza eder.", "1. ve 3. satırlara", "Hastalık ile iyileşme ümidi olmayan durumu birbirinden ayırmaz."),
  kok="Ramazan'da oruç tutamayan üç kişinin durumu, din kültürü dersinde bir tabloya yazılmıştır.\n\n**“Fidye verir” ifadesi tablonun hangi satırına ya da satırlarına yazılmalıdır?**"),
9: yen("KG3", "yıllık oruç defteri", "39 ve 43 ile aynı pazartesi-perşembe bilgisi; tik işaretleri basılmıyor",
  "Selma Hanım, bir hicri yıl boyunca tuttuğu oruçları defterine yazmıştır.\n\n**Deftere göre Selma Hanım o yıl kaç gün nafile oruç tutmuştur?**",
  S("C", "8", "2", "Yalnız Muharrem'deki orucu nafile sayar, Şevval'in ikinci kaydını atlar.", "6", "Yalnız Şevval'deki nafile orucu alır, Muharrem'i eklemez.", "12", "Kaza orucunu da nafile sayar: 4 + 6 + 2."),
  "Nafile oruç, farz olmadığı hâlde kişinin kendi isteğiyle tuttuğu oruçtur; tutulamayan günün yerine tutulan oruç kazadır.", "Kendi isteğiyle: Şevval'de 6, Muharrem'de 2 gün. Şevval'deki 4 gün kazadır.", "Nafile oruç 6 + 2 = 8 gündür.", zorluk="orta",
  g=ciz(form, "Selma Hanım'ın oruç defteri", [("Muharrem", "2 gün, kendi isteğimle"), ("Ramazan", "26 gün oruç, 4 gün hastalık"), ("Şevval", "4 gün, hasta olduğum günlerin yerine"), ("Şevval", "6 gün, kendi isteğimle")], sol=100)),
10: yen("KG5", "aile albümü", "28, 30 ve 47 ile aynı mevsim grafiği; soru yalnız çıkarma işlemiydi",
  "Yağız, aile albümündeki iftar fotoğraflarının arkasında yazan tarihlerden Ramazan'ın başladığı günleri çizelgeye aktarmıştır.\n\n**Çizelgedeki değişim, aynı şehirde yaşayan ailenin günlük oruç süresini nasıl etkilemiştir?**",
  S("A", "Kısaltmıştır; Ramazan, gündüzün kısaldığı aylara kaymıştır.", "Uzatmıştır; Ramazan, gecenin uzun sürdüğü aylara kaymıştır.", "Orucun gündüz tutulduğunu unutur, süreyi geceye göre düşünür.", "Değiştirmemiştir; oruç her mevsimde aynı saatte biter.", "İftarın güneşin batışına bağlı olduğunu bilmez, saati sabit sanır.", "Değiştirmemiştir; Ramazan ayı her yıl aynı sayıda gündür.", "Ayın kaç gün sürdüğü ile bir günlük orucun kaç saat sürdüğünü karıştırır."),
  "Oruç imsaktan güneşin batışına kadar tutulur; gündüz kısaldıkça oruç süresi de kısalır.", "Ramazan haziran ortasından mart başına kaymış; martta gündüz hazirandakinden kısadır.", "Günlük oruç süresi kısalmıştır.", zorluk="orta",
  g=ciz(cizelge, "Ramazan'ın ilk günü", [("2015", "18 Haziran"), ("2020", "24 Nisan"), ("2025", "1 Mart")])),
11: yen("KG3", "sahur sofrası", "5 ve 31 ile aynı ayet ve aynı cevap",
  "Hira gece 03.30'da sahura kalkmıştır. Pencereden bakınca gökyüzünün karanlık olduğunu ve yıldızların parladığını görür. “Uyandığım an oruç başladı, artık su bile içemem.” der.\n\n**Hira'nın bu düşüncesi için aşağıdakilerden hangisi söylenebilir?**",
  S("A", "Yanlıştır; tan yeri ağarıncaya kadar yiyip içebilir.", "Yanlıştır; güneş ufukta görününceye kadar yiyip içebilir.", "Hatayı fark eder ama orucun başlangıcını güneşin doğuşu sanır.", "Doğrudur; oruç, kişinin sahura kalktığı anda başlar.", "Sahura kalkmayı niyetle birlikte orucun başlangıcı sayar.", "Doğrudur; oruç, gece yarısı geçtikten sonra başlar.", "Takvimde günün değiştiği gece yarısını oruç vaktiyle karıştırır."),
  "Oruç imsakta, yani tan yeri ağarınca başlar; o vakte kadar yemek içmek serbesttir.", "Gökyüzü karanlık ve yıldızlı olduğuna göre tan yeri henüz ağarmamıştır.", "Hira yiyip içebilir; düşüncesi yanlıştır.", tut=True, zorluk="orta",
  istem="A quiet kitchen at night seen from the front. A wooden table with a bowl of lentil soup, a round flat bread, a small bowl of dates and a glass of water, all standing firmly on the table. Behind the table a large window shows a completely dark sky with many stars and a thin crescent moon above dark apartment roofs; two windows of the neighbouring buildings are lit. A warm ceiling lamp lights the table. No people, no clock, no sunrise colours on the horizon."),
12: on("Ramazan, hicri takvimin dokuzuncu ayıdır; farz oruç bu ayda tutulur ve onu Şevval izler.", "Şeritte 9. kutu koyu renkli ve hilallidir; bayram şekeri 10. kutunun üstündedir.", "İşaretlenen ay Ramazan'dır ve 9. aydır.",
  G("ACD", "Bayram şekerinin durduğu ayı oruç ayı sanır; o ay Şevval'dir.", "Ramazan'dan önceki ayı seçer; şeritte 8. kutu işaretli değildir.", "Farz orucun hicri yılın ilk ayında tutulduğunu sanır.")),
13: on("Ramazan orucunun farz olması için Müslüman, akıllı ve ergenlik çağına girmiş olmak gerekir.", "1, 2 ve 3. kartlar bu üç şartı yazıyor; zenginlik zekât ve hac için aranan bir şarttır.", "Şart olmayan ifade 4. karttadır.",
  G("ABD", "Akıllı olmayı şart saymaz; aklı yerinde olmayan kişi sorumlu değildir.", "Müslüman olmayı şart saymaz; ibadetler Müslümanlara farzdır.", "Çocukların da sorumlu olduğunu düşünür, ergenlik şartını atlar.")),
14: on("Unutarak yemek ve göz damlası orucu bozmaz; yolcu tutamadığı orucu kaza eder.", "I yanlış (Y), II doğru (D), III doğru (D). Ağaçta sırayla Y, D, D yolu izlenir.", "Efe 5 numaralı çıkışa ulaşır.",
  G("ACD", "I. yargıyı doğru sayar; unutarak yemenin orucu bozduğunu düşünür.", "II. yargıyı yanlış sayar; göz damlasını ağızdan ilaç gibi değerlendirir.", "III. yargıyı yanlış sayar; yolcunun fidye vereceğini düşünür."),
  kok="Bilgi yarışmasında Efe, oruçla ilgili üç yargıyı doğru-yanlış ağacında değerlendiriyor.\n\nI. Oruçlu olduğunu unutarak yiyip içen kişinin orucu bozulur.\nII. Göze damla damlatmak orucu bozmaz.\nIII. Yolculuk sebebiyle tutulamayan oruç sonra kaza edilir.\n\n**Yargıları doğru değerlendiren Efe kaç numaralı çıkışa ulaşır?**"),
15: on("Unutarak yiyip içmek orucu bozmaz; kişi hatırlayınca bırakır ve orucunu sürdürür.", "Hadiste “orucunu tamamlasın” denir ve bunun Allah'ın ikramı olduğu belirtilir.", "Kaan o gün orucuna devam etmelidir.",
  S("D", "Orucuna akşama kadar devam etmelidir.", "O gün yiyip içmeye devam etmelidir.", "“Allah yedirmiş ve içirmiştir” sözünü yemeyi sürdürme izni sanır.", "Orucunu bozup başka gün kaza etmelidir.", "Unutarak içmeyi bilerek içmek gibi değerlendirir.", "O gün için bir fidye vermelidir.", "Fidyeyi her hatanın karşılığı sanır; fidye oruca gücü yetmeyenler içindir.")),
16: on("Oruca gücü yetmeyen ve iyileşme ümidi olmayan kişi, her gün için bir yoksulu doyuracak kadar yardım yapar.", "Nuri Bey'in iyileşme ümidi yok; tutamadığı her gün için yardım gönderiyor.", "Bu yardımın adı fidyedir.",
  G("ACD", "Tutulamayan oruçla ilgili olduğunu görür ama kaza, orucu sonradan tutmaktır.", "Ramazan'da yoksula verilen yardımları karıştırır; fitre bayramdan önce, oruç tutana da gereken sadakadır.", "Allah'a verilmiş bir söz olduğunu sanır; metinde dilek ya da söz yoktur."),
  istem="A doorstep of a modest single-storey house in daylight. On the step in front of a closed wooden door stands an open cardboard box filled with a bag of flour, a bottle of oil, pasta packets, a bag of lentils and a loaf of bread. An envelope lies on top of the food. A small street with a tree is in the background. No people, no arrows, no coins, no writing on the packages."),
17: on("Oruç çeşitleri tutulma nedenine göre ayrılır: emir (farz), tamamlama (kaza), istek (nafile), söz (adak).", "Ramazan'da tutulan b; tutulamayanın yerine tutulan d; isteyerek tutulan a; dilek için söz verilen c.", "Doğru eşleştirme 1-b, 2-d, 3-a, 4-c'dir.",
  G("ABC", "Farz ile kazanın açıklamalarını yer değiştirir; ikisi de Ramazan orucuyla ilgilidir.", "Kaza ile adağı karıştırır; adakta önce Allah'a söz verilir.", "Farz ile nafileyi karıştırır; pazartesi-perşembe orucu isteğe bağlıdır.")),
18: yen("KG8", "kaynak seçme", "3, 4 ve 42 ile aynı akış boşluğu",
  "Öykü, “Kimler oruç tutmakla sorumludur?” sorusunu araştırırken bulduğu dört kaynağı tabloya yazmıştır. Ödevinde, hazırlayanı ve dinî dayanağı belli bir kaynak kullanmak istemektedir.\n\n**Öykü hangi kaynağı kullanmalıdır?**",
  S("B", "2. kaynak", "1. kaynak", "Videonun ilgi çekici olmasına bakar; hazırlayan ve dayanak belli değildir.", "3. kaynak", "Yazarın adını yeterli bulur; bilgi anılara dayanır, dinî bir dayanak verilmez.", "4. kaynak", "Çok beğenilmeyi doğruluk ölçütü sanır; dayanak yalnız yaygın uygulamadır."),
  "Dinî bilgi toplarken hazırlayanın kim olduğuna ve bilginin ayet ya da hadise dayanıp dayanmadığına bakılır.", "2. kaynakta kurum adı var, ayet ve hadisler kaynağıyla verilmiş; ötekilerde ölçütlerden en az biri eksik.", "Öykü 2. kaynağı kullanmalıdır.", uyaran="tablo", zorluk="kolay",
  g=ciz(tablo, "Bulduğum kaynaklar", ["No", "Tür", "Hazırlayan", "Dayanağı"], [["1", "Video", "Takma adlı bir hesap", "Belirtilmemiş"], ["2", "İlmihal kitabı", "Diyanet İşleri Başkanlığı", "Ayet ve hadisler, kaynağıyla"], ["3", "Gezi yazısı", "Adı yazılı bir gezgin", "Kendi anıları"], ["4", "Paylaşım, 12 bin beğeni", "Bir öğrenci", "“Herkes böyle yapıyor”"]], gen=[.5, 1.3, 1.5, 1.6])),
19: on("Ramazan orucu, ergenlik çağına girmiş ve akıllı Müslümanlara farzdır; farz olmayan orucun kazası ya da fidyesi gerekmez.", "Elif 10 yaşındadır ve ergenlik çağına girmemiştir.", "Oruç ona farz değildir; tuttuğu günler alışmasına yardım eder.",
  S("D", "Oruç ona henüz farz değildir; tuttuğu günler onu alıştırır.", "Oruç ona farzdır; tutamadığı günleri kaza etmesi gerekir.", "Ailesiyle oruç tutmasını sorumlu olduğunun kanıtı sayar, ergenlik şartını atlar.", "Oruç ona farz değildir; tutmadığı günler için fidye verir.", "Farz olmadığını bulur ama fidyeyi oruç tutmayan herkese gerekli sanır.", "Oruç ona henüz farz değildir; tuttuğu günlerin değeri yoktur.", "Farz olmamayı değersiz olmakla karıştırır.")),
20: on("Hasta ve yolcu tutamadığı günler sayısınca başka günlerde oruç tutar; oruca gücü yetmeyen fidye verir.", "Ayette yolculuk hastalıkla birlikte anılır ve “başka günlerde tutar” denir.", "Yolcu için fidyeden söz eden yargı yanlıştır.",
  G("BCD", "Hastanın da fidye vereceğini sanır; Ece'nin hastalığı geçicidir, yargı ayete uygundur.", "Fidyeyi hiç kimsenin veremeyeceğini sanır; gücü yetmeyen için ayet bunu söyler.", "Yolculuğu orucu ortadan kaldıran bir durum sanır; ayet başka günlerde tutmayı ister.")),
21: yen("KG9", "kaza gününü hesaplama", "33 ve 40 ile aynı oruç çeşidi boşluğu",
  "Dedesi Ramazan'da grip olmuş ve iyileşinceye kadar oruç tutamamıştır. Bayramdan sonra Asya'ya, “Tutamadığım oruçları tamamlayacağım.” der. Asya, dedesinin kaç gün oruç tutacağını hesaplamak ister.\n\n**Asya'nın bilmesi gereken bilgi aşağıdakilerden hangisidir?**",
  S("B", "Dedesinin kaç gün hasta yattığı için oruç tutamadığı", "O yıl Ramazan ayının otuz gün sürüp sürmediği", "Dedesinin bütün ayı yeniden tutacağını sanır; yalnız tutamadığı günler kaza edilir.", "O yıl belirlenen bir günlük fidyenin kaç lira olduğu", "Geçici hastalıkta da fidye verildiğini düşünür.", "Şevval ayında kaç pazartesi ve perşembe bulunduğu", "Kaza orucunu pazartesi-perşembe tutulan nafile oruçla karıştırır."),
  "Kaza orucu, tutulamayan gün sayısı kadar tutulur.", "Hastalık geçicidir; dede iyileşmiştir ve fidye gerekmez.", "Gerekli bilgi, oruç tutulamayan gün sayısıdır.", zorluk="orta"),
22: on("Niyet kalbin kararıdır; oruç için sahura kalkmak bu kararı gösterir ve niyetin belli bir dille söylenmesi gerekmez.", "I ve II bu bilgiye uygundur; III, niyeti Arapça söze bağlıyor.", "I ve II doğru, III yanlıştır.",
  S("D", "I ve II", "Yalnız I", "Sahura kalkmanın orucu amaçladığını, bunun da niyet olduğunu görmez.", "I ve III", "Niyetin kalple yapıldığını bilir, dille söylenen sözün Arapça olmasını şart sanır.", "II ve III", "Niyeti söz ve davranıştan ibaret görür, kalbin kararını atlar.")),
23: yen("KG10", "yanlış genelleme", "15 ile aynı unutarak içme olayı",
  "Tarık, “Ramazan'da orucunu tutamayan herkes fidye verir.” demektedir. Arkadaşı bu genellemenin yanlış olduğunu göstermek için bir örnek aramaktadır.\n\n**Kartlardaki kişilerden hangisi Tarık'ın genellemesini çürütür?**",
  S("C", "Ayşe", "Nuri Dede", "Genellemeye uyan örneği seçer; o gerçekten fidye vermektedir.", "Hasan", "Orucunu tam tutan kişinin genellemenin konusu olmadığını fark etmez.", "Sevim Hanım", "Bayramdan önce verilen fitreyi fidye sanır; onun tutamadığı oruç yoktur."),
  "Geçici bir engel yüzünden tutulamayan oruç kaza edilir; bir genellemeyi, ona uymayan tek örnek çürütür.", "Ayşe dört gün oruç tutamamış ama fidye vermemiş, iyileşince dört gün oruç tutmuştur.", "Genellemeyi Ayşe'nin durumu çürütür.", zorluk="zor",
  g=ciz(kart, [("Nuri Dede", "Kalıcı hastalığı var; tutamadığı her gün için bir yoksulu doyuruyor."), ("Hasan", "Ramazan'ın bütün günlerini oruçlu geçirdi."), ("Ayşe", "Kızamık olduğu dört günü bayramdan sonra oruçla tamamladı."), ("Sevim Hanım", "Orucunu tuttu, bayramdan önce fitresini verdi.")])),
24: yen("KG15", "Şevval takvimi", "10 ve 47 ile aynı gün toplama işi",
  "Selin, hastalığı nedeniyle Ramazan'da 5 gün oruç tutamamıştır. Şevval takviminde “Oruç” yazan günlerde önce bu borcunu tamamlamış, kalan günlerde kendi isteğiyle oruç tutmuştur.\n\n**Takvime göre Selin'in Şevval'deki oruçları nasıl sınıflandırılır?**",
  S("A", "5 gün kaza, 3 gün nafile", "3 gün kaza, 5 gün nafile", "Toplamı doğru sayar, kaza ile nafilenin anlamını yer değiştirir.", "5 gün farz, 3 gün kaza", "Ramazan'ın yerine tutulanı farz, isteyerek tutulanı kaza diye adlandırır.", "8 gün nafile, 0 gün kaza", "Ramazan dışında tutulan her orucun nafile olduğunu sanır."),
  "Tutulamayan Ramazan orucunun yerine tutulan oruç kaza, isteyerek tutulan oruç nafiledir.", "Takvimde 8 oruç günü var; 5'i tutulamayan günlerin yerine, 8 − 5 = 3'ü istekle tutulmuş.", "5 gün kaza, 3 gün nafiledir.", tut=True, gorsel_islev="Oruç tutulan gün sayısı yalnız takvimdedir."),
25: on("Niyet, ibadeti Allah için yapmaya kalben karar vermektir; oruç niyetle başlar.", "Annenin “kalbimizle başlatırız” sözü ve resimdeki kalp bu kararı anlatır.", "Kalp simgesi niyeti anlatır.",
  S("A", "Niyet", "Sahur", "Sofrayı görüp kalbi yemekle ilişkilendirir; söz, orucu başlatan karardan söz eder.", "İftar", "Orucun başlangıcını değil bitişini düşünür.", "Teravih", "Gece manzarasını görüp Ramazan gecelerinde kılınan namazı seçer."),
  kok="Annesi Ramazan'ın ilk gecesi Ali'yi sahura kaldırmış ve “Orucu kalbimizle başlatırız.” demiştir. Ali bu sözü gece, kalp ve sahur sofrasından oluşan bir resimle anlatmıştır.\n\n**Ali'nin resmindeki kalp, orucun hangi unsurunu anlatmaktadır?**",
  istem="A child's drawing style page: dark blue night sky with a thin crescent moon and many small stars; in the middle a large simple red heart; below it a low round table standing on the ground with a bowl of soup, a round bread and a glass of water. The objects must stand firmly on the table. No people, no writing, no mosque, no clock."),
26: yen("KG8", "sorumluluk tablosu", "1, 3 ve 42 ile aynı imsak-iftar saati",
  "Ömer, aynı sokakta yaşayan dört kişinin durumunu tabloya yazmış ve Ramazan orucunun kime farz olduğunu bulmaya çalışmaktadır.\n\n**Ramazan orucu tablodaki kişilerden hangisine farzdır?**",
  S("C", "Kaan", "Bulut", "Müslüman olmasına bakar, ergenlik çağına girmediğini atlar.", "Peter", "Yetişkin ve sağlıklı olmayı yeterli sayar, Müslüman olma şartını atlar.", "Rıza Dede", "Müslüman ve yetişkin olmasına bakar, akıl şartının kalktığını görmez."),
  "Ramazan orucu Müslüman, akıllı ve ergenlik çağına girmiş kişiye farzdır; üç şart birlikte aranır.", "Bulut ergen değil; Peter Müslüman değil; Rıza Dede bunama yüzünden günleri ayırt edemiyor; Kaan üç şartı da taşıyor.", "Oruç Kaan'a farzdır.", uyaran="tablo",
  g=ciz(tablo, "Sokağımızdan dört kişi", ["Kişi", "Yaşı", "Dini", "Durumu"], [["Bulut", "8", "İslam", "Sağlıklı, ilkokul öğrencisi"], ["Peter", "34", "Hristiyanlık", "Sağlıklı, mühendis"], ["Kaan", "19", "İslam", "Sağlıklı, üniversite öğrencisi"], ["Rıza Dede", "86", "İslam", "Bunama hastası, günleri ayırt edemiyor"]], gen=[.9, .5, 1, 1.8])),
27: on("Hicri takvimde Ramazan'dan sonraki ay Şevval'dir; Ramazan Bayramı bu ayın ilk üç gününde kutlanır.", "Tabloda 9. ay Ramazan, soru işaretli ay 10. aydır ve ilk üç günü bayramdır.", "Ay Şevval, bayram Ramazan Bayramı'dır.",
  G("ABC", "Ayı doğru bulur, bayramı Zilhicce'de kutlanan Kurban Bayramı'yla karıştırır.", "Bayramı doğru bulur, ayı Ramazan'dan önceki Şaban sanır.", "Bayram deyince Kurban Bayramı'nı düşünür; Zilhicce 12. aydır.")),
28: on("Oruç gündüz tutulduğu için gündüzün uzunluğuna göre süresi değişir; grafikteki değerler karşılaştırılarak yargılar sınanır.", "Yaz 16, ilkbahar 14, sonbahar 13, kış 11 saat; süreler imsaktan güneşin batışına kadardır.", "I ve II doğru; 16'nın yarısı 8 olduğu için III yanlıştır.",
  S("B", "I ve II", "Yalnız I", "Süreyi güneşin doğuşundan başlatır, II'yi yanlış sayar.", "I ve III", "11 saati 16 saatin yarısı gibi görür, grafikte oran hesabı yapmaz.", "I, II ve III", "I ve II'yi doğrular, III'teki “yarısı” sözünü hesaplamadan kabul eder."),
  kok="Meteoroloji kulübünden Burak, aynı şehirde mevsimlere göre bir günlük orucun süresini çizgi grafikle gösteriyor. Grafikle ilgili şu yargılar verilmiştir.\n\nI. En uzun oruç yaz mevsiminde tutulur.\nII. Grafikteki süreler, imsaktan güneşin batışına kadar geçen zamanı gösterir.\nIII. Kışın tutulan oruç, yazın tutulanın yarısı kadardır.\n\n**Yargılardan hangileri doğrudur?**"),
29: on("Tutulamayan farz orucun yerine, gün sayısınca sonradan tutulan oruca kaza orucu denir.", "Kemal Bey yolculuk yüzünden beş gün tutamamış, bu beş günü Ramazan'dan sonra tutacaktır.", "Bu oruç kaza orucudur.",
  S("A", "Kaza orucu", "Adak orucu", "Sonradan tutulacağını söylemesini Allah'a verilmiş bir söz sanır.", "Nafile oruç", "Ramazan dışında tutulan her orucu isteğe bağlı sanır.", "Sünnet oruç", "Peygamberimizin tavsiye ettiği oruçlarla karıştırır; burada bir borç tamamlanmaktadır.")),
30: yen("KG2", "yaz ve kış orucu", "10 ve 28 ile aynı mevsim verisi",
  "Bir köyde haziran ve aralık aylarında tutulan iki oruç günü, 24 saatlik şeritlerle karşılaştırılmıştır.\n\n**İki oruç günü arasında değişmeyen nedir?**",
  S("B", "Orucun imsakta başlayıp güneş batınca bitmesi", "Oruçlunun yeme içmeden uzak kaldığı sürenin uzunluğu", "Şeritlerdeki renkli bölümlerin uzunluğunu karşılaştırmaz; hazirandaki daha uzundur.", "Ailenin iftar için sofraya oturduğu saatin kendisi", "İftarın kural olarak akşam vaktine bağlı olmasını sabit bir saat sanır.", "Sahur yemeğini bitirmek için gereken en geç saat", "İmsak saatinin mevsime göre değiştiğini şeritten okumaz."),
  "Oruç saate göre değil, güneşin hareketine göre belirlenen vakitlerle tutulur; saatler değişir, vakitler değişmez.", "Haziranda 03.24-20.30, aralıkta 06.24-17.00 oruçludur; süre ve saatler farklıdır.", "Değişmeyen, başlangıcın imsak, bitişin güneşin batışı olmasıdır.", zorluk="orta", uyaran="grafik",
  g=ciz(gunserit, [("Haziran", 3.4, 20.5), ("Aralık", 6.4, 17)])),
31: on("Tan yerinin ağardığı vakte imsak denir ve oruç bu anda başlar; güneşin batışı iftar vaktidir.", "Ayette “şafağın aydınlığı” yemeyi bırakma anıdır; şemada tan yeri 1. anda ağarır.", "Aranan yer 1 numara, vaktin adı imsaktır.",
  G("ABD", "Anın yerini doğru bulur, imsak ile iftarın adlarını karıştırır.", "Akşamki gün batımı aydınlığını şafak sanır; şafak sabahtadır.", "Vaktin adını bilir, onu güneşin battığı 2. ana yerleştirir."),
  kok="Kur'an kursunda hoca, oruçla ilgili şu ayeti okuyup akış şemasıyla açıklıyor:\n\n" + AYET.BAKARA187A + "\n\n**Ayetteki “şafağın aydınlığı” şemada kaç numarayla gösterilmiştir ve bu vaktin adı nedir?**"),
32: yen("KG18", "sunum kanıtı", "7 ile aynı altı durum ve aynı kural metni",
  "İrem, sunumunda “Ramazan'da yemek içmek geceleri serbesttir.” cümlesini kuracaktır. Bu bilginin dayanağını dört kart arasından seçmek istemektedir.\n\n**İrem hangi kartı dayanak göstermelidir?**",
  S("A", "1. kart", "2. kart", "Oruçla ilgili ilk bildiği ayeti seçer; bu ayet orucun farz oluşunu ve amacını anlatır.", "3. kart", "“Başka günlerde” sözünü yeme izni sanır; ayet kaza ve fidyeden söz eder.", "4. kart", "“Yer veya içerse” sözünü yeme izni sanır; hadis unutarak yemeyi anlatır."),
  "Bir bilginin dayanağı, o bilgiyi doğrudan söyleyen ayet ya da hadistir.", "1. kartta “tan yeri ağarıncaya kadar yiyin, için” denir; bu, gece yemeye izin verildiğini gösterir.", "Dayanak 1. karttır.", zorluk="zor",
  g=ciz(kart, [("1. kart", "“…tan yeri ağarıncaya kadar yiyin, için. Sonra da akşama kadar orucu tam tutun…” (Bakara, 187)"), ("2. kart", "“…oruç, sizden öncekilere farz kılındığı gibi, size de farz kılındı.” (Bakara, 183)"), ("3. kart", "“…tutamadığı günler sayısınca başka günlerde tutar…” (Bakara, 184)"), ("4. kart", "“Kim oruçlu olduğunu unutarak yer veya içerse orucunu tamamlasın…” (Buhârî, Savm, 26)")], fs=11.5)),
33: yen("KG2", "karşılaştırma şeması", "21 ve 40 ile aynı oruç çeşidi boşluğu",
  "Arda, Ramazan orucu ile nafile orucu iki kümeli bir şemada karşılaştırıyor. İki orucun ortak özelliğini kesişim bölümüne yazacaktır.\n\n**Soru işaretli yere aşağıdakilerden hangisi yazılabilir?**",
  S("B", "İmsaktan akşama kadar tutulması", "Ergen ve akıllı Müslümana farz olması", "Farz olma özelliğini her oruç için geçerli sanır; nafile oruç farz değildir.", "Hicri yılın belirli bir ayında tutulması", "Ramazan orucunun zamanını nafile oruca da genişletir.", "Kişinin gününü kendisinin seçmesi", "Nafile orucun özelliğini Ramazan orucuna da genişletir."),
  "Oruçların hükmü ve zamanı değişebilir; yapılışı, yani imsaktan akşama kadar yeme içmeden uzak durmak ortaktır.", "Şemada solda farz ve Ramazan'da olma, sağda isteğe bağlı olma yazılı.", "Ortak özellik, imsaktan akşama kadar tutulmasıdır.", uyaran="şema",
  g=ciz(venn, "Ramazan orucu", "Nafile oruç", ["Farzdır", "Ramazan ayında tutulur"], ["İsteğe bağlıdır", "Yılın birçok gününde tutulabilir"])),
34: on("Geçici hastalık bitince tutulamayan gün sayısı kadar oruç tutulur; fidye oruca gücü yetmeyenler içindir.", "Ayette “tutamadığı günler sayısınca başka günlerde tutar” denir; Ayten Hanım iyileşmiştir.", "Başka günlerde beş gün oruç tutmalıdır.",
  S("A", "Başka günlerde beş gün oruç tutmalıdır.", "Her gün için birer fidye vermelidir.", "Ayetin son cümlesini hasta için sanır; fidye gücü yetmeyenler içindir.", "Gelecek Ramazan'ı on gün uzatmalıdır.", "Kazanın ancak Ramazan'da tutulabileceğini sanır; ayet “başka günlerde” der.", "İyileştiği gün bir gün oruç tutmalıdır.", "Tek bir orucun bütün günlerin yerine geçeceğini sanır.")),
35: on("Sahur sünnettir; hasta iyileşinceye kadar orucu erteleyebilir; fidyeyi oruca gücü yetmeyenler verir.", "I doğru (D), II yanlış (Y), III doğru (D). Ağaçta D, Y, D yolu izlenir.", "Melis 3 numaralı çıkışa ulaşır.",
  G("BCD", "II. yargıyı doğru sayar; hastaya tanınan kolaylığı bilmez.", "III. yargıyı yanlış sayar; fidyeyi başka bir yardımla karıştırır.", "I. yargıyı yanlış sayar; sahurun sünnet olduğunu bilmez.")),
36: yen("KG15", "doktor raporu", "8, 20 ve 44 ile aynı mazeret kartları",
  "Nermin Hanım Ramazan'da ameliyat olmuş ve oruç tutamamıştır. Komşusu, “Artık her gün için fidye ver.” demiştir. Nermin Hanım'ın elinde doktorunun raporu vardır.\n\n**Rapora göre komşusunun önerisi için ne söylenebilir?**",
  S("C", "Yanlıştır; iyileşince tutamadığı gün kadar oruç tutar.", "Doğrudur; ameliyat olan kişi orucun yerine fidye verir.", "Ameliyatı kalıcı bir engel sayar, raporun son satırını okumaz.", "Doğrudur; hasta kişi isterse oruç, isterse fidye seçer.", "Kaza ile fidyeyi iki serbest seçenek sanır; fidye gücü yetmeyenler içindir.", "Yanlıştır; raporlu günler için bir şey yapması gerekmez.", "Hastalığın orucu tümüyle kaldırdığını sanır; oruç yalnız ertelenir."),
  "Fidye, iyileşme ümidi olmayan ya da oruca gücü yetmeyenler içindir; geçici hastalıkta oruç kaza edilir.", "Rapor 20 günlük dinlenmeden sonra oruç tutabileceğini yazıyor; engel geçicidir.", "Nermin Hanım iyileşince kaza orucu tutar; öneri yanlıştır.", zorluk="orta",
  g=ciz(form, "HASTA RAPORU", [("Hasta", "Nermin Yalın, 41 yaşında"), ("İşlem", "Apandisit ameliyatı"), ("Dinlenme", "20 gün"), ("Oruç", "Dinlenme bitince tutabilir.")], sol=90)),
37: yen("KG4", "bir oruç günlüğü", "50 ile aynı dört mesaj kurgusu",
  "Utku, oruçlu geçirdiği bir günü saatleriyle yazmıştır. Günlüğü okuyan ablası, bir satırdaki kararın yanlış olduğunu söylemiştir.\n\n**Utku yanlış kararı saat kaçta vermiştir?**",
  S("C", "14.10", "04.05", "Sahuru orucun parçası sanır, imsaktan önce yemenin serbest olduğunu unutur.", "12.30", "Yıkanmanın orucu bozduğunu düşünür; duş almak orucu bozmaz.", "19.36", "İftar için yatsı ezanını beklemek gerektiğini sanır; oruç akşam ezanıyla açılır."),
  "Unutarak yiyen ya da içen kişinin orucu bozulmaz; hatırlayınca bırakıp orucuna devam eder.", "14.10'da Utku unutarak su içmiş, orucunun bozulduğunu sanıp yemeğe oturmuştur.", "Yanlış karar 14.10'dadır.", zorluk="orta",
  g=ciz(cizelge, "Utku'nun oruç günü", [("04.05", "Sahur yaptım. İmsak 04.40'ta."), ("12.30", "Sıcaktan bunaldım, duş aldım."), ("14.10", "Unutup su içtim. “Orucum bozuldu.” deyip yemek yedim."), ("19.36", "Akşam ezanı okundu, hurma yedim.")])),
38: on("Hastalık ve yolculuk geçici engellerdir; ikisinde de tutulamayan gün kadar kaza orucu tutulur.", "4 gün hastalık + 2 gün yolculuk = 6 gün; engellerin ikisi de sona ermiş.", "6 gün kaza orucu tutar, fidye vermesi gerekmez.",
  S("B", "6 gün oruç tutar, fidye vermez.", "6 gün oruç tutar, 6 gün de fidye verir.", "Kaza ile fidyeyi birlikte gerekli sanır; gücü yeten yalnız kaza eder.", "4 gün oruç tutar, 2 gün fidye verir.", "Hastalık için kaza, yolculuk için fidye gerektiğini sanır.", "2 gün oruç tutar, 4 gün fidye verir.", "Yolculuk için kaza, geçici hastalık için fidye gerektiğini sanır."),
  kok="Yusuf Bey, Ramazan'ın 4 gününde hastalığı, 2 gününde de yolculuğu sebebiyle oruç tutamamıştır. Ramazan'dan sonra sağlığına kavuşmuş ve yolculuğu da bitmiştir.\n\n**Yusuf Bey bu günler için ne yapmalıdır?**"),
39: on("Farz ya da borç olmadığı hâlde sevap umarak tutulan oruca nafile oruç denir.", "Kerem, Ramazan'dan iki ay sonra, perşembe günü ve kendi isteğiyle oruçlu olduğunu yazıyor.", "Bu oruç nafiledir.",
  S("B", "Nafile oruç", "Farz oruç", "Oruç denince yalnız Ramazan orucunu düşünür; Kerem farz olmadığını yazıyor.", "Kaza orucu", "Ramazan'dan sonra tutulan her orucu kaza sanır; tutamadığı günden söz edilmiyor.", "Adak orucu", "Sevap umarak tutmayı bir dilek için söz vermek gibi yorumlar.")),
40: on("Oruç çeşidini, hangi ayda tutulduğu değil neden tutulduğu belirler; tutulamayan günün yerine tutulan oruç kazadır.", "Selin, Ramazan'da hastalık yüzünden tutamadığı üç günü Şevval'de tutuyor.", "Oruç 3. karttaki kaza orucuna örnektir.",
  S("D", "Yalnız 3", "Yalnız 1", "Yerine tutulduğu için Ramazan orucunun kendisi sanır; ay artık Şevval'dir.", "Yalnız 2", "Şevval'de tutulan her orucu nafile sayar.", "2 ve 3", "Aynı orucun hem isteğe bağlı hem borç olabileceğini sanır.")),
41: on("Fidye, oruca gücü yetmeyen ve iyileşme ümidi olmayan kişinin her gün için bir yoksulu doyuracak yardımıdır.", "I tanıma uygundur; III yardımın yoksula ulaştığını söyler; II'deki bir yıl bekleme şartı yoktur.", "I ve III doğru, II yanlıştır.",
  G("ABD", "I'i doğrular, fidyenin bir yoksulu doyurma yardımı olduğunu atlar.", "Fidyeyi kaza gibi Ramazan'dan sonraya bırakılan bir borç sanır.", "Fidyenin kimlere ait olduğunu bilmez, bekleme şartını doğru sayar."),
  kok="Fidye konusunu araştıran Burak, öğrendiklerini üç maddeyle sunumuna yazmıştır.\n\nI. Fidye, iyileşme ümidi olmayan hasta ve yaşlıların tutamadıkları oruç için verdikleri yardımdır.\nII. Fidye ancak Ramazan bittikten bir yıl sonra verilebilir.\nIII. Fidye ile ihtiyaç sahiplerine yardım edilmiş olur.\n\n**Burak'ın yargılarından hangileri doğrudur?**"),
42: yen("KG4", "oruç sözlüğü", "3, 4 ve 18 ile aynı vakit boşluğu",
  "Sınıfın hazırladığı oruç sözlüğünde dört kavram açıklanmıştır. Açıklamalardan birinde hata vardır.\n\n**Sözlükte hangi kavramın açıklaması düzeltilmelidir?**",
  S("D", "İmsak", "Sahur", "Sahuru gece yarısı yenen yemek diye bilir; açıklama sahur için doğrudur.", "İftar", "Orucun yatsı vaktinde açıldığını sanır; iftar güneş batınca yapılır.", "Kaza", "Kazayı ceza olarak düşünür; tutulamayan orucu sonradan tutmaktır."),
  "İmsak, tan yerinin ağardığı ve orucun başladığı vakittir; güneş daha sonra doğar.", "Sözlük imsakı güneşin ufukta göründüğü an diye açıklıyor.", "Düzeltilecek kavram imsaktır.", uyaran="tablo",
  g=ciz(tablo, "Oruç sözlüğü", ["Kavram", "Açıklama"], [["Sahur", "Oruca hazırlık için imsaktan önce yenen yemek"], ["İftar", "Güneş batınca orucu açma"], ["Kaza", "Tutulamayan farz orucu sonradan tutma"], ["İmsak", "Güneşin ufukta göründüğü, orucun başladığı an"]], gen=[.8, 2.4])),
43: on("Peygamberimiz bazı günlerde nafile oruç tutmuş ve bunun nedenini açıklamıştır.", "Hadiste “ameller pazartesi ve perşembe günleri arz edilir” denir ve oruçlu olma isteği belirtilir.", "Sebep, amellerin bu günlerde Allah'a arz edilmesidir.",
  S("D", "Amellerin bu günlerde Allah'a arz edilmesi", "Bu günlerde oruç tutmanın farz olması", "Peygamberimizin sık yaptığı ibadeti farz sanır; bu oruç nafiledir.", "Bu günlerin Ramazan ayının içinde kalması", "Kartlardaki haftalık günleri Ramazan'la sınırlar; oruç yıl boyunca tutulabilir.", "Bu günlerde sahura kalkmanın kolay olması", "Hadiste yazmayan bir kolaylık nedeni üretir.")),
44: yen("KG18", "ayet ve uygulama eşleştirme", "16 ile ve OYSS 13 ile aynı yaşlı hasta olayı",
  "Bir öğrenci, şu ayetin oruçla ilgili hükümlerde nasıl görüldüğünü araştırmaktadır:\n\n“Allah, hiçbir kimseye gücünün yeteceğinden başkasını yüklemez…” (Bakara suresi, 286. ayet)\n\n**Oruçla ilgili hangi hüküm bu ayete örnek gösterilebilir?**",
  S("B", "İyileşme ümidi olmayan hastanın oruç yerine fidye vermesi", "Orucun Müslümanlardan önceki ümmetlere de farz kılınması", "Farz sözcüğünü görüp yükümlülükle ilgili sanır; burada bir kolaylık yoktur.", "Orucun tan yeri ağarınca başlayıp akşam olunca bitmesi", "Orucun zaman sınırını güçle ilgili bir kolaylık gibi yorumlar.", "Peygamberimizin pazartesi ve perşembe oruç tutması", "Güzel bir örnek davranışı gücü aşan yükün kaldırılması sanır."),
  "Din, insana gücünün yetmediğini yüklemez; oruçta kaza ve fidye bu ilkenin sonucudur.", "Oruca gücü yetmeyen hasta için oruç yerine fidye konmuştur.", "Ayete örnek olan hüküm fidyedir."),
45: on("Sahur, imsaktan önce yenen yemektir ve Peygamberimiz onu bereketli olduğu için tavsiye etmiştir.", "Hadiste “sahurda bereket vardır” denir.", "Vurgulanan özellik sahurun bereketli olmasıdır.",
  S("C", "Bereketli olması", "Farz olması", "“Sahur yapınız” emrini farz hükmü sanır; sahur sünnettir.", "İftardan üstün olması", "Övgüyü bir karşılaştırma gibi okur; hadiste iftar geçmez.", "Kısa sürmesi", "Dedesinin öğüdünü çabuk kalkmakla ilgili sanır; hadiste süre yoktur.")),
46: yen("KG9", "güncel bilgi arama", "6 ve 7 ile aynı kural metnini okuma işi",
  "Belinay'ın ninesi oruca gücü yetmediği için bu Ramazan fidye verecektir. Fidye miktarı, bir kişinin günlük yemek giderine göre her yıl yeniden belirlenmektedir. Belinay bu yılın miktarını öğrenmek istemektedir.\n\n**Belinay hangi kaynağa başvurmalıdır?**",
  S("D", "Diyanet İşleri Başkanlığının bu yılki fidye duyurusuna", "Diyanet İşleri Başkanlığının on yıl önce bastığı ilmihale", "Kurumun güvenilir olmasını yeterli sayar, miktarın her yıl değiştiğini unutur.", "Komşusunun geçen yıl ödediği fidyenin makbuzuna", "Gerçek bir belge olmasına bakar; makbuz eski yılın miktarını gösterir.", "Mahalle marketinin bu yılki Ramazan kolisi ilanına", "Güncel olmasına bakar; koli fiyatı fidye miktarı değildir."),
  "Bilgi toplarken kaynağın hem güvenilir hem güncel olması gerekir.", "Miktar her yıl yeniden belirleniyor; yetkili kurumun bu yılki duyurusu iki ölçütü birlikte sağlar.", "Başvurulacak kaynak Diyanet'in bu yılki duyurusudur.", zorluk="orta"),
47: yen("KG15", "sınıf bilgi yoklaması", "10 ve 24 ile aynı hesap işi",
  "Öğretmen, 24 kişilik sınıfta “Orucu bozar mı?” yoklaması yapmış ve her durumu kaç öğrencinin doğru bildiğini grafiğe aktarmıştır. Derste önce en az bilinen durumu açıklayacaktır.\n\n**Öğretmenin önce açıklayacağı bilgi hangisidir?**",
  S("D", "Unutarak yemek orucu bozmaz.", "Bilerek su içmek orucu bozar.", "En kısa sütunu değil en uzun sütunu, yani herkesin bildiği durumu seçer.", "Göz damlası orucu bozmaz.", "İkinci en kısa sütunu en kısa sanır; 13 kişi doğru bilmiştir.", "Unutarak yemek orucu bozar.", "Durumu grafikten doğru bulur, kendisi de aynı yanlışa düşer."),
  "Grafikte en kısa sütun en az bilinen durumu gösterir; o durumun doğru hükmü ayrıca bilinmelidir.", "Unutarak yemeyi 7 kişi doğru bilmiş; hadise göre unutarak yiyen orucuna devam eder.", "Açıklanacak bilgi: Unutarak yemek orucu bozmaz.", zorluk="orta", uyaran="grafik",
  g=ciz(C.sutun, ["Bilerek su içmek", "Yıkanmak", "Göz damlası", "Unutarak yemek"], {"": [24, 19, 13, 7]}, "Doğru bilen öğrenci sayısı", ymax=28, adim=4)),
48: on("Niyet kalple yapılır; dille söylemek güzeldir ama şart değildir. Oruç için sahura kalkmak niyet sayılır.", "Mert oruç tutmak için 03.30'da sahura kalktığını yazmış, yalnız niyet cümlesini söylememiştir.", "Mert niyet etmiştir ve orucu geçerlidir.",
  S("A", "Niyet etmiştir; orucu geçerlidir.", "Niyet etmemiştir; orucunu kaza eder.", "Niyeti dille söylenen bir cümle sanır, kalpteki kararı saymaz.", "Niyet etmemiştir; ama orucu geçerlidir.", "Orucun niyetsiz de olabileceğini düşünür; niyet orucun şartıdır.", "Niyet etmiştir; ama yeniden sahur yapar.", "Niyeti doğru değerlendirir, sözün eksikliğini sahuru yineleyerek giderilir sanır."),
  kok="Mert, sahurdan sonra arkadaşıyla mesajlaşmaktadır.\n\n**Mert'in o günkü orucu için aşağıdakilerden hangisi doğrudur?**"),
49: on("İmsak, tan yerinin ağardığı ve orucun başladığı vakittir; sahur ondan önce, iftar güneş batınca yapılır.", "Şemada sahur “imsaktan önce”, iftar “güneş batınca” diye açıklanmış.", "Boşluğa orucun tan yeri ağarırken başladığı vakit yazılır.",
  S("A", "Tan yeri ağarınca orucun başladığı vakit", "Güneş doğunca orucun başladığı vakit", "Tan yerinin ağarmasını güneşin doğuşuyla aynı sanır.", "Güneş tepedeyken öğle ezanının okunduğu vakit", "İmsakı gündüzün ortasında bir vakit sanır.", "Güneş batınca akşam ezanının okunduğu vakit", "İmsak ile iftarın yerini karıştırır; iftar şemada ayrıca açıklanmış."), zorluk="orta"),
50: yen("KG6", "röportaj", "37 ile aynı dört mesaj kurgusu",
  "Okul gazetesi için mahalle imamıyla röportaj yapan Duru, ses kaydının bir bölümünde kendi sorusunu duyamamıştır. İmamın yanıtı ise kayıtta açıkça anlaşılmaktadır.\n\n**Duru'nun sorduğu soru aşağıdakilerden hangisi olabilir?**",
  S("C", "Sahur ne zaman yapılır ve neden önemlidir?", "İftar ne zaman yapılır ve neden önemlidir?", "Yemekten söz edildiğini görür; iftar tan yeri ağarmadan değil güneş batınca yapılır.", "Teravih ne zaman kılınır ve neden önemlidir?", "Gece yapılan her ibadeti teravih sanır; yanıtta yemek anlatılıyor.", "İmsak ne zaman girer ve nasıl anlaşılır?", "Tan yeri sözünü görüp imsakı seçer; yanıt imsaktan önceki yemeği anlatıyor."),
  "Yanıttaki zaman, iş ve gerekçe hangi kavrama uyuyorsa soru o kavramla ilgilidir.", "Tan yeri ağarmadan yenen, güç veren ve hadiste bereketli olduğu bildirilen yemek sahurdur.", "Sorulan soru sahurla ilgilidir.",
  g=ciz(C.sohbet, [("Duru", "… (soru duyulmuyor)", "sag"), ("İmam", "Tan yeri ağarmadan hemen önce. Gün boyu insana güç verir. Peygamberimiz de bunda bereket olduğunu söylemiştir.", "sol")], "Röportaj kaydı")),
}
O = {
1: oy("KG4", "tanım düzeltme", "Tanımı ezberden yazdırıyordu", "Bir öğrenci defterine “Oruç, güneş doğunca başlayan ve akşama kadar yalnız yemek yememekten oluşan bir ibadettir.” diye yazmıştır.",
  ("Bu tanımdaki iki yanlışı belirleyip doğrularını yazınız.", "Oruç güneş doğunca değil imsakta (tan yeri ağarınca) başlar. Yalnız yemekten değil, içmekten ve orucu bozan öteki şeylerden de uzak durulur. (Her düzeltme 2 puan.)", 4, (2, "Başlangıç vaktini ya da uzak durulan şeyleri düzeltip öteki yanlışı fark etmeyen cevap 2 puan alır.")),
  ("Tanıma niyetin de eklenmesi gerektiğini gerekçesiyle açıklayınız.", "Niyet, kişinin bunu Allah için ibadet olarak yapmaya karar vermesidir; niyet olmazsa aç kalmak oruç sayılmaz.", 2, (1, "Niyetin gerekli olduğunu yazıp aç kalmakla ibadet arasındaki farkı açıklamayan cevap 1 puan alır."))),
2: oo(("1 ve 2 numaralı kutulara yazılması gereken vakitlerin adlarını yazınız.", "1: İmsak, 2: İftar (akşam). (Her biri 2 puan.)", 4, (2, "Yalnız bir vaktin adını doğru yere yazan cevap 2 puan; iki adı yer değiştirerek yazan cevap 1 puan alır.")),
  ("Merve'nin 1 numaralı vakitten önce su içmesinin orucunu bozup bozmayacağını gerekçesiyle yazınız.", "Bozmaz; oruç imsakta başlar, imsaktan önce yiyip içmek serbesttir.", 2, (1, "“Bozmaz” yazıp orucun imsakta başladığını belirtmeyen cevap 1 puan alır."))),
3: oy("KG8", "abla ile kardeş", "Üç şartı ezberden yazdırıyordu", "Sekiz yaşındaki Can, Ramazan'da bir gün oruç tutmuş, ertesi gün acıkınca orucunu bozmuştur. Ablası ona “Bu orucu bozduğun için kaza etmen farzdır.” demiştir.",
  ("Ramazan orucunun bir kişiye farz olması için gereken üç şartı yazınız.", "Müslüman olmak, akıllı olmak, ergenlik çağına girmiş olmak. (Her biri 1 puan.)", 3, (1, "Doğru yazılan her şart 1 puan alır; “zengin olmak” gibi başka ibadetlerin şartları sayılmaz.")),
  ("Ablanın sözünün doğru olup olmadığını bu şartlara göre değerlendiriniz.", "Doğru değildir; Can ergenlik çağına girmediği için oruç ona farz değildir, bu yüzden kaza etmesi de farz olmaz.", 3, (1, "Sözün yanlış olduğunu yazıp ergenlik şartıyla ilişki kurmayan cevap 1 puan alır."))),
4: oo(("Orucu bozan durumları gösteren kartların numaralarını yazınız.", "1, 2 ve 3. (Her biri 1 puan.)", 3, (1, "Doğru yazılan her kart 1 puan alır; 4, 5 ya da 6'yı da listeye katan cevaptan her yanlış için 1 puan düşülür.")),
  ("Ozan yedinci bir karta “Oruçlu olduğunu unutup simit yedi.” yazıyor. Bu kartın konacağı sepeti gerekçesiyle yazınız.", "“Orucu bozmaz” sepeti; çünkü kişi bilerek değil unutarak yemiştir, hatırlayınca bırakıp orucuna devam eder.", 3, (1, "Sepeti doğru yazıp unutarak yeme gerekçesini belirtmeyen cevap 1 puan alır."))),
5: oo(("Ayete göre orucun kimlere farz kılındığını yazınız.", "İman edenlere ve onlardan önceki ümmetlere.", 3, (1, "Yalnız “iman edenlere” ya da yalnız “öncekilere” yazan cevap 1 puan alır.")),
  ("Ayetteki “sakınmanız için” ifadesinden orucun amacını çıkarıp bu amacın bir davranışa yansımasını örnekleyiniz.", "Amaç, Allah'a karşı gelmekten sakınmaktır (takva). Örnek: Oruçlu kişi yalan söylemekten, kalp kırmaktan uzak durur.", 3, (2, "Amacı yazıp davranış örneği vermeyen cevap 2 puan; yalnız uygun bir davranış örneği yazan cevap 1 puan alır."))),
6: oo(("1, 2 ve 3 numaralı kutulara, bu kişilerin tutamadıkları oruç için ne yapacaklarını yazınız.", "1: kaza eder, 2: kaza eder, 3: fidye verir. (Her biri 1 puan.)", 3, (1, "Doğru doldurulan her kutu 1 puan alır; üçüne de aynı sözcüğü yazan cevap en çok 2 puan alabilir.")),
  ("1. ve 3. kişinin yapacaklarının farklı olmasının nedenini açıklayınız.", "1. kişinin hastalığı geçicidir, iyileşince oruç tutabilir. 3. kişinin iyileşme ümidi yoktur; sonradan da tutamayacağı için bir yoksulu doyurur.", 3, (1, "Engelin yalnız birinin geçici ya da kalıcı olduğunu yazan, karşılaştırma yapmayan cevap 1 puan alır."))),
7: oy("KG14", "üç kişinin sözü", "Görseldeki simgeler belirsizdi; tür adı yazdırıyordu", "Oruç tutan üç kişinin sözleri panoya yazılmıştır.",
  ("Bu üç kişinin tuttuğu orucun çeşidini yazınız.", "Aylin: adak orucu, Sinan: kaza orucu, Meryem: nafile oruç. (Her biri 1 puan.)", 3, (1, "Doğru adlandırılan her oruç 1 puan alır; Meryem için “sünnet oruç” yazan cevap da kabul edilir.")),
  ("Meryem'in tuttuğu oruç ile Ramazan orucu arasındaki hüküm farkını açıklayınız.", "Ramazan orucu farzdır, şartları taşıyan Müslüman onu tutmakla yükümlüdür. Nafile oruç isteğe bağlıdır; tutan sevap kazanır, tutmayan sorumlu olmaz.", 3, (1, "Yalnız birinin hükmünü (farz ya da isteğe bağlı) yazan cevap 1 puan alır.")),
  g=ciz(yaprak, [("Aylin", "Annem iyileşirse iki gün oruç tutacağıma Allah'a söz verdim."), ("Sinan", "Ramazan'da yolda olduğum günlerin yerine tutuyorum."), ("Meryem", "Borcum yok; sevap umarak perşembe günü tutuyorum.")], "Bugün oruçluyum")),
8: oo(("Hadise göre unutarak yiyip içen kişinin ne yapması gerektiğini yazınız.", "Hatırladığı anda yemeyi bırakır ve orucunu akşama kadar tamamlar; orucu bozulmaz.", 3, (2, "Orucun bozulmadığını yazıp tamamlaması gerektiğini belirtmeyen cevap 2 puan alır.")),
  ("Bir arkadaşınız “Hatırladıktan sonra da yemeğimi bitirebilirim.” diyor. Bu sözü hadise göre değerlendiriniz.", "Yanlıştır; hadis yalnız unutarak yenileni hoş görür. Hatırladıktan sonra yemeye devam eden bilerek yemiş olur ve orucu bozulur.", 3, (1, "Sözün yanlış olduğunu yazıp unutarak yemek ile bilerek yemek arasındaki farkı belirtmeyen cevap 1 puan alır."))),
9: oo(("En uzun ve en kısa orucun tutulduğu mevsimleri ve aralarındaki farkı yazınız.", "En uzun yaz (16 saat), en kısa kış (11 saat); fark 5 saattir. (Her biri 1 puan.)", 3, (1, "Doğru yazılan her öge (yaz, kış, 5 saat) 1 puan alır.")),
  ("Oruç süresinin mevsimlere göre değişmesinin nedenini orucun başlangıç ve bitiş vakitlerini kullanarak açıklayınız.", "Oruç imsakta başlar, güneş batınca biter. Bu iki vaktin arası yazın uzadığı, kışın kısaldığı için oruç süresi de değişir.", 3, (1, "“Yazın günler uzundur” deyip imsak ve akşam vakitleriyle ilişki kurmayan cevap 1 puan alır."))),
10: oy("KG4", "imsakiye okuma", "Kavramları yalnız sıralatıyor ve tanımlatıyordu", "Ali, oruç tutacağı sabah saat 05.40'ta uyanıp bir bardak su içmiş, “Güneş daha doğmadı, orucum geçerli.” demiştir. İmsakiyenin o güne ait satırları verilmiştir.",
  ("Ali'nin düşüncesinin doğru olup olmadığını imsakiyedeki saati kullanarak değerlendiriniz.", "Yanlıştır; oruç güneş doğunca değil imsakta, 04.52'de başlar. Ali 05.40'ta, yani imsaktan sonra bilerek su içmiştir.", 4, (2, "Düşüncenin yanlış olduğunu yazıp imsak saatini (04.52) kanıt olarak göstermeyen cevap 2 puan alır.")),
  ("Ali'nin ertesi gün su içip oruca başlayabilmesi için ne yapması gerektiğini yazınız.", "Saat 04.52'den önce kalkıp suyunu içmeli ve imsak girince yemeyi içmeyi bırakmalıdır.", 2, (1, "“Daha erken kalkmalı” yazıp hangi vakitten önce olduğunu belirtmeyen cevap 1 puan alır.")),
  uyaran="tablo", g=ciz(tablo, "İmsakiye · 8 Ramazan", ["Vakit", "Saat"], [["İmsak", "04.52"], ["Güneş", "06.18"], ["Öğle", "13.06"], ["Akşam", "19.31"]])),
11: oo(("Defne'nin tutamadığı oruçlar için ne yapması gerektiğini nedeniyle yazınız.", "Hastalığı geçici olduğu için iyileşince 3 gün kaza orucu tutar.", 2, (1, "“Kaza eder” yazıp gün sayısını ya da hastalığın geçici olduğunu belirtmeyen cevap 1 puan alır.")),
  ("Defne Ramazan'dan sonraki 3 hafta boyunca çizelgedeki gibi nafile oruç tutar ve kaza oruçlarını başka günlerde tamamlarsa toplam kaç gün oruç tutacağını işlemiyle hesaplayınız.", "Çizelgede haftada 2 oruç günü var: 3 × 2 = 6 nafile; 6 + 3 kaza = 9 gün.", 4, (2, "Yalnız 6 nafile günü bulup kazayı eklemeyen ya da 6 + 3 işlemini kurup sonucu yanlış yazan cevap 2 puan alır."))),
12: oo(("Öğrencinin yazdığı üç cümledeki yanlışları düzelterek yeniden yazınız.", "Unutarak su içmek orucu bozmaz. Yolcu, tutamadığı orucu sonra kaza eder. Göze damla damlatmak orucu bozmaz. (Her biri 1 puan.)", 3, (1, "Doğru düzeltilen her cümle 1 puan alır; yalnız “yanlış” yazılan cümleye puan verilmez.")),
  ("Fidyenin yolcuya değil de kimlere gerektiğini nedeniyle açıklayınız.", "Oruca gücü yetmeyen ve iyileşme ümidi olmayan yaşlı ya da hastalara gerekir; çünkü onlar orucu sonradan da tutamazlar, yolcu ise dönünce tutabilir.", 3, (1, "Yalnız “yaşlılar ve hastalar” yazıp sonradan tutamama nedenini belirtmeyen cevap 1 puan alır.")),
  kok="Bir öğrenci defterine şunları yazmıştır: “Oruçlu olduğunu unutarak su içen kişinin orucu bozulur. Yolcu, tutamadığı oruç için fidye verir. Göze damla damlatmak orucu bozar.”"),
13: oo(("Hasan Dede'nin dinen ne yapması gerektiğini gerekçesiyle yazınız.", "Oruç yerine tutamadığı her gün için fidye vermelidir; din insana gücünün yetmediğini yüklemez, sağlığını korumak da görevidir.", 4, (2, "“Fidye verir” yazıp gücün yetmemesi ya da sağlığı koruma gerekçesini belirtmeyen cevap 2 puan alır.")),
  ("Bir günlük fidyenin ne kadar olduğunu açıklayınız.", "Bir yoksulu bir gün doyuracak kadar yiyecek ya da bunun karşılığı para.", 2, (1, "“Bir yoksula yardım” yazıp bir günlük yemek ölçüsünü belirtmeyen cevap 1 puan alır."))),
14: oo(("Ayete göre sahurun ne zaman sona erdiğini ve orucun ne zaman bittiğini yazınız.", "Sahur, tan yeri ağarınca (imsakta) sona erer; oruç akşam, güneş batınca biter. (Her biri 2 puan.)", 4, (2, "İki vakitten yalnız birini doğru yazan cevap 2 puan alır.")),
  ("Emir “Uykum var, sahura kalkmadan oruç tutarım.” diyor. Sahurun hükmünü ve Peygamberimizin sahurla ilgili sözünü dikkate alarak ona bir öneri yazınız.", "Sahur şart değildir, sünnettir; oruç sahursuz da tutulur. Ama Peygamberimiz sahurda bereket olduğunu bildirmiştir; kalkması güzel olur.", 2, (1, "Yalnız sahurda bereket olduğunu ya da yalnız sahurun sünnet olduğunu yazan cevap 1 puan alır.")),
  istem="A kitchen at night. A wooden table stands on the floor in the middle of the room; on it a bowl of soup with a spoon, a round bread, a plate of white cheese and olives and a glass of water, all resting on the table top. Through the window behind the table the sky is fully dark with stars and a thin crescent moon, and the roofs of a small town are visible. One ceiling lamp is on. No people, no candle, no clock, no dawn light."),
15: oo(("Bilgi toplayabileceğiniz iki güvenilir kaynağı, neden güvenilir olduklarıyla birlikte yazınız.", "Örnek: Kur'an-ı Kerim meali (dinin ilk kaynağıdır), Diyanet İşleri Başkanlığının ilmihali (uzmanlarca hazırlanır), güvenilir hadis kitapları, din görevlisi. (Her kaynak 1, her gerekçe 1 puan.)", 4, (2, "İki kaynağı gerekçesiz yazan ya da bir kaynağı gerekçesiyle yazan cevap 2 puan alır.")),
  ("Bu kaynaklarda cevabını arayacağınız iki araştırma sorusu yazınız.", "Örnek: Oruç kimlere farzdır? Tutulamayan oruç nasıl tamamlanır? Hangi durumlar orucu bozmaz? (Her soru 1 puan.)", 2, (1, "Soru cümlesi yerine yalnız başlık (ör. “oruç çeşitleri”) yazan ya da tek soru yazan cevap 1 puan alır."))),
}
