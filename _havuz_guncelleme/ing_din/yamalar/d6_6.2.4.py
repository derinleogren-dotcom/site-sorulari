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
# ---- Din 6 · 6.2.4 İftar duasını ve bu duanın anlamını okuyarak yorumlayabilme ----
BT = []
BO = []
OKU = "“Allâhümme leke sumtü ve bike âmentü ve aleyke tevekkeltü ve alâ rızkıke eftartü.”"
ANL = "“Allah'ım! Senin rızan için oruç tuttum, sana inandım, sana güvendim ve senin rızkınla orucumu açtım.”"
T = {
1: on("“Allâhümme leke sumtü…” diye başlayan ve oruç açılırken okunan dua, iftar duasıdır.", "Güneş batmış, ezan okunmuş; hurma ve sudan önce “leke sumtü” diye başlayan dua okunmuş.", "Soru işaretli yere iftar duası yazılır.",
  G("ACD", "Yemek bittikten sonra okunan duayla orucu açarken okunanı karıştırır.", "Vitir namazında okunan duayı “Allâhümme” kelimesinden dolayı seçer.", "Orucun başlangıcındaki sahur ile sonundaki iftarı yer değiştirir.")),
2: on("Duanın anlamı, okunduğu vakti bildirir: Oruç açılırken okunur.", "Anlamın sonunda “senin rızkınla orucumu açtım” deniyor.", "Dua iftar vaktinde okunur.",
  S("D", "Akşam, oruç açılırken", "Gece, sahura kalkılınca", "“Oruç tuttum” sözünü oruca niyet etmek sanır; söz tamamlanmış bir oruçtan söz eder.", "Sabah, bayram namazından önce", "Duayı Ramazan'ın bitişiyle ilgili sanır; oruç her akşam açılır.", "Gece, teravih namazından sonra", "Ramazan'a özgü başka bir ibadetin vaktini seçer, “açtım” sözünü atlar.")),
3: on("İftar duasında “tevekkeltü” kelimesi güvendim anlamına gelir.", "3. satırın anlamı “sana güvendim”; bu anlamın okunuşu “ve aleyke tevekkeltü”dür.", "Boş yere “ve aleyke tevekkeltü” yazılır.",
  S("C", "ve aleyke tevekkeltü", "ve bike âmentü", "İnanmak ile güvenmeyi karıştırır; bu bölüm 2. satırda yazılıdır.", "ve alâ rızkıke eftartü", "Boşluğu duanın sonu sanır; bu bölüm 4. satırda yazılıdır.", "Allâhümme leke sumtü", "Duanın başlangıcını seçer; bu bölüm oruç tuttuğunu bildirir.")),
4: on("Oruç, akşam vaktinin girmesiyle sona erer; oruçlu, iftar duasını okuyup orucunu açar.", "İmsakiyede 18.45, akşam vaktinin karşısında yazılı.", "Oruçlu kişi dua okuyup orucunu açar.",
  S("B", "İftar duasını okuyup orucunu açar.", "Sahur yemeğini yiyip oruca niyet eder.", "Orucun başladığı imsak ile bittiği akşam vaktini karıştırır.", "Teravihi kılıp ardından orucunu açar.", "İftarı yatsıdan sonraya bırakır; oruç akşam vaktinde açılır.", "İkindiyi kılıp yatsı ezanını bekler.", "İmsakiyede 18.45'in hangi satırda olduğunu yanlış okur.")),
5: on("İftar anı, oruçlunun duasının kabul edileceği umulan değerli bir vakittir.", "Hadiste iftar ederken yapılan duanın geri çevrilmeyeceği bildirilir.", "İftar vakti, duaların kabul edildiği değerli bir andır.",
  S("C", "Duaların kabul edildiği değerli bir andır.", "Duaların sahura ertelendiği bir andır.", "İftarda önce yemek yenmesi gerektiğini sanır; hadis duayı iftar anına bağlar.", "Yemeğin duadan önce geldiği bir andır.", "Açlığı öne alır; hadis bu andaki duanın değerini bildirir.", "Kişinin kendisi için dua etmediği bir andır.", "Başkasına duayı övmekle kendine duayı yasaklamayı karıştırır.")),
6: yen("KG14", "kelime akrabalığı", "7, 27 ve 33 ile aynı simge-harf eşlemesi",
  "Türkçe dersinde Arapça kökenli kelimeleri araştıran Sinan, iftar duasındaki bazı kelimelerin Türkçede kullandığımız kelimelerle akraba olduğunu fark etmiştir.\n\n**Sinan bu bilgiyle “orucumu açtım” anlamının hangi bölümde olduğunu nasıl bulur?**",
  S("B", "“ve alâ rızkıke eftartü”; eftartü, iftarla akrabadır.", "“ve aleyke tevekkeltü”; tevekkeltü, iftarla akrabadır.", "Tevekkül kelimesinin güvenmek anlamına geldiğini bilmez.", "“ve bike âmentü”; âmentü, iftarla akrabadır.", "Âmentü ile iman arasındaki benzerliği görmez, bölümü oruçla eşler.", "“Allâhümme leke sumtü”; sumtü, iftarla akrabadır.", "Oruç tutmak ile orucu açmayı aynı iş sanır; sumtü “oruç tuttum”dur."),
  "Aynı kökten gelen kelimeler anlamca da yakındır; iftar, orucu açmak demektir.", "Tabloda eftartü ile iftar aynı satırda; eftartü duanın son bölümünde geçer.", "Aranan bölüm “ve alâ rızkıke eftartü”dür.", uyaran="tablo", zorluk="orta",
  g=ciz(tablo, "Akraba kelimeler", ["Duadaki kelime", "Türkçedeki akrabası"], [["âmentü", "iman, mümin"], ["tevekkeltü", "tevekkül"], ["rızkıke", "rızık"], ["eftartü", "iftar"]])),
7: yen("KG7", "duayı yalın sözle anlatma", "6, 27 ve 33 ile aynı simge-harf eşlemesi",
  "Üç kardeş, iftar duasının bölümlerini küçük kuzenlerinin anlayacağı sözlerle anlatmaya çalışmıştır. Her biri bir bölüm seçmiştir.\n\n**Kardeşlerden hangileri seçtiği bölümün anlamını doğru aktarmıştır?**",
  S("C", "I, II ve III", "Yalnız I", "Allah'ın rızası ile hoşnutluğunun aynı anlama geldiğini görür, öbür iki anlatımı sınamaz.", "I ve II", "Ailenin emeğini düşünüp yemeğin Allah'ın ikramı sayılmasını yanlış bulur.", "II ve III", "“Hoşnutluk” ile “rıza” arasındaki anlam birliğini kurmaz."),
  "Rıza hoşnutluk, iman inanmak, rızık ise Allah'ın verdiği nimet demektir.", "I “leke sumtü”, II “bike âmentü”, III “alâ rızkıke eftartü” bölümünün anlamını koruyor.", "Üç anlatım da doğrudur.", zorluk="zor",
  g=ciz(yaprak, [("I · leke sumtü", "Orucumu sen hoşnut olasın diye tuttum."), ("II · bike âmentü", "Var ve bir olduğunu kalpten kabul ettim."), ("III · eftartü", "Orucumu senin ikram ettiğin nimetle açtım.")])),
8: on("Rızık, Allah'ın kullarına verdiği nimettir; iftar duasının son bölümü bunu dile getirir.", "Buğday tarladan sofraya gelmiş, aile pideyle iftar ediyor.", "Nimetin kaynağını “Senin rızkınla orucumu açtım.” bölümü anlatır.",
  G("BCD", "Nimeti vermekle inanılan olmayı aynı bölümde sanır; bu bölüm imanı anlatır.", "Orucun niçin tutulduğunu, nimetin kimden geldiğiyle karıştırır.", "Rızık için Allah'a güvenmeyi düşünür; bölümde nimetten söz edilmez.")),
9: on("İftar sofrası, nimeti başkalarıyla bölüşme fırsatıdır.", "Hatice Teyze yalnız iftar ediyor; aile sofraya bir tabak daha koyup onu çağırıyor.", "Karar paylaşmayı öne çıkarır.",
  S("D", "Paylaşma", "Sabır", "İftarla ilgili bildiği değeri seçer; konuşmada bekleme ya da zorluk yoktur.", "Tevekkül", "Hatice Teyze'nin yalnızlığını Allah'a güvenmekle ilişkilendirir; karar bir davettir.", "Tutumluluk", "“Bir tabak daha” sözünü hesaplı davranmak sanır; sofra genişletiliyor.")),
10: yen("KG5", "oruç tutamayan çocuk", "24, 39 ve 47 ile aynı ezber çizelgesi hesabı",
  "Ateşi çıktığı için o gün oruç tutmayan Yiğit, ailesiyle iftar sofrasına oturmuştur. İftar duasının anlamını okuyunca bazı bölümlerin o günkü durumuna uymadığını, bazılarının ise her Müslüman için geçerli olduğunu fark etmiştir:\n\n" + ANL + "\n\n**Duanın hangi iki ifadesi Yiğit'in o günkü durumuna da uyar?**",
  S("D", "“Sana inandım.” ve “Sana güvendim.”", "“Oruç tuttum.” ve “Sana inandım.”", "İmanı doğru seçer, Yiğit'in o gün oruç tutmadığını atlar.", "“Oruç tuttum.” ve “Orucumu açtım.”", "Duanın oruçla ilgili bölümlerini seçer; Yiğit'e uymayanlar bunlardır.", "“Sana güvendim.” ve “Orucumu açtım.”", "Sofraya oturmayı oruç açmak sanır; oruç tutmayan orucunu açamaz."),
  "İftar duasında iman ve tevekkül her zaman geçerli tutumlardır; oruç tutmak ve açmak ise o güne aittir.", "Yiğit oruçlu değil; “oruç tuttum” ve “orucumu açtım” ona uymaz.", "Uyan ifadeler “Sana inandım.” ve “Sana güvendim.”dir.", zorluk="zor"),
11: on("Hadiste iftara hurmayla başlanması, bulunamazsa suyla başlanması öğütlenir.", "Kartlarda hurma, su, çorba ve pide var; hadiste önce hurma, sonra su anılır.", "Ahmet orucunu hurmayla, o yoksa suyla açar.",
  S("A", "Hurma ile; bulunamazsa su ile", "Su ile; bulunamazsa hurma ile", "Suyun temizleyici olduğunu okuyup sırayı ters çevirir.", "Çorba ile; bulunamazsa su ile", "İftara çorbayla başlama alışkanlığını hadisteki sıranın yerine koyar.", "Hurma ile; bulunamazsa pide ile", "İlk nimeti doğru bulur, ikincisini Ramazan pidesiyle değiştirir.")),
12: yen("KG3", "otobüste iftar", "1, 4 ve 36 ile aynı vakit adı bulma",
  "Trabzon'dan İzmir'e giden Nuray Hanım oruçludur. Bindiği otobüs 18.30 ile 19.30 arasında Ankara'da mola verecektir. Nuray Hanım, yol üzerindeki şehirlerin o günkü akşam vakitlerini not etmiştir.\n\n**Nuray Hanım iftar duasını okuyup orucunu saat kaçta açar?**",
  S("C", "18.59", "18.32", "Yola çıktığı şehrin vaktini kullanır; o sırada Ankara'da güneş batmamıştır.", "18.46", "Yolda geçtiği Samsun'un vaktini kullanır, mola yerini hesaba katmaz.", "19.22", "Gideceği şehrin vaktini bekler; akşam vakti bulunulan yere göredir."),
  "Oruç, kişinin bulunduğu yerde akşam vakti girince açılır.", "O saatlerde otobüs Ankara'dadır; Ankara'nın akşam vakti 18.59'dur.", "Nuray Hanım orucunu 18.59'da açar.", uyaran="tablo", zorluk="orta",
  g=ciz(tablo, "Akşam vakitleri", ["Şehir", "Akşam"], [["Trabzon", "18.32"], ["Samsun", "18.46"], ["Ankara", "18.59"], ["İzmir", "19.22"]])),
13: on("“Alâ rızkıke eftartü”, “Senin rızkınla orucumu açtım.” demektir.", "4. kartta bu bölüm “Sana dua ettim.” diye yazılmış; ilk üç kart doğru.", "Yanlış anlam 4. karttadır.",
  G("ABD", "“Âmentü” kelimesinin iman ile akraba olduğunu fark etmez; anlam doğrudur.", "“Sumtü” kelimesinin oruç tuttum demek olduğunu bilmez; anlam doğrudur.", "“Tevekkeltü” ile tevekkül arasındaki ilişkiyi kurmaz; anlam doğrudur.")),
14: on("İftar duasında ihlas ve rızık dile getirilir; Allah'a her dilde dua edilebilir.", "I doğru (D), II doğru (D), III yanlış (Y). Ağaçta D, D, Y yolu izlenir.", "Efe 2 numaralı çıkışa ulaşır.",
  G("ABC", "III. yargıyı doğru sayar; Türkçe dua edilemeyeceğini sanır.", "II. yargıyı yanlış sayar; duadaki “senin rızkınla” sözünü hatırlamaz.", "I. yargıyı yanlış sayar; “senin rızan için” sözünü hatırlamaz.")),
15: on("Hadis oruçlunun iki sevincini bildirir; biri bu dünyada iftarda, öbürü ahirette Allah'a kavuşunca yaşanır.", "“Rabbine kavuştuğu zaman” ahireti, “iftar ettiği zaman” bu dünyayı anlatır.", "Bu dünyadaki sevinç iftar anındadır.",
  S("D", "Orucunu açtığı zaman", "Rabbine kavuştuğu zaman", "Hadisteki ikinci sevinci seçer; bu sevinç ahirettedir.", "Sahura kalktığı zaman", "Orucun başlangıcını bitişiyle karıştırır.", "Bayrama ulaştığı zaman", "Ramazan sonundaki sevinci düşünür; hadiste bayram geçmez.")),
16: yen("KG15", "arıcının sözü", "8, 28, 31 ve 42 ile aynı buğday-pide zinciri",
  "Arıcı Halil Usta, iftar sofrasına koyduğu balı gösterip “Kovanları ben taşıdım, ben baktım; ama ne çiçeği açtırdım ne arıya bal yapmayı öğrettim.” demiştir. Ardından iftar duasındaki “Senin rızkınla orucumu açtım.” bölümünü okumuştur.\n\n**Ustanın sözü ile okuduğu bölüm hangi ortak düşünceyi anlatır?**",
  S("B", "Nimeti veren Allah'tır, insan ona emeğiyle ulaşır.", "Nimeti üreten insandır, dua onun emeğini över.", "“Ben taşıdım, ben baktım” sözünde kalır, sözün devamını atlar.", "Nimet insana çalışmadan gelir, dua bunu sağlar.", "Rızkın Allah'tan gelmesini çabaya gerek olmaması gibi anlar.", "Nimeti doğa kendisi verir, insana iş düşmez.", "Arı ve çiçeği nimetin asıl kaynağı sayar, ustanın emeğini görmez."),
  "Rızkı veren Allah'tır; insan çalışarak o rızkı arar ve sofraya getirir.", "Usta kendi emeğini söylüyor, çiçek ve arıyı kendisinin var etmediğini belirtiyor; dua da rızkı Allah'a bağlıyor.", "Ortak düşünce: Nimet Allah'tandır, insan ona emeğiyle ulaşır.", zorluk="orta"),
17: on("Sumtü oruç tuttum, âmentü inandım, tevekkeltü güvendim, eftartü orucumu açtım demektir.", "a: güvendim, b: rızkınla açtım, c: rızan için tuttum, d: inandım.", "Eşleştirme 1-c, 2-d, 3-a, 4-b'dir.",
  G("BCD", "“Sumtü” ile “âmentü” kelimelerinin anlamlarını yer değiştirir.", "İnanmak ile güvenmeyi karıştırır; âmentü inandım demektir.", "Oruç tutmak ile orucu açmayı yer değiştirir; eftartü açtım demektir.")),
18: yen("KG4", "ses kaydı", "3, 21 ve 32 ile aynı sıra boşluğu",
  "Beş yaşındaki Mira, iftar duasını okurken bir bölümü atlamıştır. Ablası, telefona kaydettiği sesi yazıya dökmüştür.\n\n**Mira duanın hangi anlamını söylememiştir?**",
  S("B", "Sana inandım.", "Senin rızan için oruç tuttum.", "“Leke sumtü” bölümünün okunduğunu fark etmez.", "Sana güvendim.", "“Aleyke tevekkeltü” ile “bike âmentü”nün anlamlarını karıştırır.", "Senin rızkınla orucumu açtım.", "Duanın “eftartü” ile bittiğini görmez, sonunun eksik olduğunu sanır."),
  "İftar duası dört bölümdür: leke sumtü, bike âmentü, aleyke tevekkeltü, alâ rızkıke eftartü.", "Kayıtta “ve bike âmentü” yok; bu bölümün anlamı “sana inandım”dır.", "Söylenmeyen anlam “Sana inandım.”dır.", zorluk="orta",
  g=ciz(defter, "Mira'nın ses kaydı", ["Allâhümme leke sumtü", "ve aleyke tevekkeltü", "ve alâ rızkıke eftartü."])),
19: on("İftar duası, nimeti veren Allah'a yönelmek ve şükretmek için okunur.", "Dede, yemekten önce duanın okunmasını istiyor; duada “senin rızkınla orucumu açtım” denir.", "Amaç nimetin sahibine şükretmektir.",
  S("A", "Nimeti verene şükretmek", "Sofrada sırayı korumak", "Yalnız görgü kuralını düşünür; dede duayı hatırlatıyor.", "Orucu geçerli hâle getirmek", "Duayı orucun şartı sanır; oruç akşam vaktiyle tamamlanmıştır.", "Oruca yeniden niyet etmek", "İftar duasıyla sahurdaki niyeti karıştırır.")),
20: on("Oruçluya iftar ettiren, onun kadar sevap kazanır; iftar duası ise tek başına da okunabilir.", "Tabloda iki sofrada da “İftar duası: Okunur” yazılı.", "Tek kişilik sofrada duanın okunmadığını söyleyen yargı yanlıştır.",
  S("C", "1. sofrada tek kişi olduğu için iftar duası okunmaz.", "2. sofrada nimet misafirlerle paylaşılmıştır.", "Tablodaki üç misafiri gözden kaçırır; yargı doğrudur.", "2. sofrayı kuran, misafirleri kadar sevap kazanır.", "Hadisteki “onun sevabı kadar” sözünü atlar; yargı doğrudur.", "2. sofradaki misafirlerin oruç sevabı eksilmez.", "Sevabın bölüşüldüğünü sanır; hadis eksilmeyeceğini bildirir.")),
21: yen("KG7", "tek cümlelik özet", "3, 18 ve 32 ile aynı sıra boşluğu",
  "Okulun Ramazan bülteninde iftar duasının anlamı için tek cümlelik yer kalmıştır. Bülteni hazırlayan Sude, duaya anlam eklemeden kısa bir özet yazmak istemektedir.\n\n**Sude hangi özeti seçmelidir?**",
  S("B", "Orucumu Allah için tuttum, O'nun verdiği nimetle açtım.", "Orucumu bitirdim, Allah'tan daha bol nimet diledim.", "Dualarda hep istek olduğunu düşünür; bu duada nimet istenmez.", "Orucuma niyet ettim, Allah'tan güç ve yardım diledim.", "İftar duasını sahurdaki niyetle karıştırır.", "Orucumu tuttum, hatalarım için bağışlanma diledim.", "Ramazan'da okunan bağışlanma duasını iftar duası sanır."),
  "İyi bir özet, duada bulunan anlamı korur ve bulunmayan bir istek eklemez.", "Duada orucun Allah rızası için tutulduğu ve O'nun rızkıyla açıldığı bildirilir; nimet, yardım ya da af istenmez.", "Uygun özet B'dir.", zorluk="orta"),
22: on("Dua, kulun Allah'a yönelmesidir; her dilde ve her zaman yapılabilir.", "I duanın tanımı, II dil serbestliğidir; III duayı iftarla sınırlıyor.", "I ve II doğru, III yanlıştır.",
  G("ABC", "Duanın yalnız Arapça yapılabileceğini sanır, II'yi yanlış sayar.", "İftar anındaki duanın değerini, duanın başka zaman yapılamaması gibi anlar.", "Duanın tanımını atlar, iftar vaktini tek dua vakti sanır.")),
23: on("Rızkın Allah'tan geldiğini söyleyen kişi, nimete saygı gösterir ve onu küçümsemez.", "2. seçenekte Defne az alıyor, saygı gösteriyor ve şükrediyor.", "Uyumlu olan 2. seçenektir; nimet Allah'ın verdiği rızıktır.",
  S("B", "2. seçenek; nimet Allah'ın rızkıdır.", "1. seçenek; düşünceyi söylemek dürüstlüktür.", "Beğenmediğini kırıcı biçimde söylemeyi dürüstlük sayar.", "2. seçenek; sofrada konuşmak yanlıştır.", "Doğru seçeneği bulur, onu duayla ilgisi olmayan bir kurala bağlar.", "1. seçenek; oruçlu istediğini yemelidir.", "Aç kalmayı nimeti küçümsemenin özrü sanır.")),
24: yen("KG7", "çoğul okuma", "10, 39 ve 47 ile aynı ezber hesabı",
  "Mahalle iftarında duayı okuyan Ege, anlamını sofradaki herkes adına Türkçe söylemek istemiştir. İftar duasının anlamı şöyledir: " + ANL + "\n\n**Ege, duanın anlamını bozmadan nasıl söylemelidir?**",
  S("A", "Senin rızan için oruç tuttuk, sana inandık, sana güvendik ve senin rızkınla orucumuzu açtık.", "Senin rızan için oruç tuttuk, sana inandık, birbirimize güvendik ve senin rızkınla orucumuzu açtık.", "Kalabalık sofrada birlik duygusunu katar; duada güvenilen Allah'tır.", "Senin rızan için oruç tutacağız, sana inandık, sana güvendik ve senin rızkınla orucumuzu açacağız.", "Tamamlanmış orucu gelecek zamanla anlatır; bu sözler niyete benzer.", "Bizim rızkımız için oruç tuttuk, sana inandık, sana güvendik ve senin rızanla orucumuzu açtık.", "“Rıza” ile “rızık” kelimelerini yer değiştirir, orucun amacını bozar."),
  "Kişi “ben” yerine “biz” diye söylerken duanın fiilleri çoğul olur, anlamı değişmez.", "A'da tuttum-tuttuk, inandım-inandık, güvendim-güvendik, açtım-açtık değişimi var; başka söz değişmemiş.", "Doğru söyleyiş A'dır.", zorluk="zor"),
25: on("Rızık, Allah'ın kullarına verdiği bütün nimetlerdir.", "Haritada yiyecek ve içeceklerin yanında sağlık, ev ve aile de rızık sayılmış.", "Rızık, Allah'ın verdiği yiyecek, içecek ve öteki nimetlerdir.",
  S("D", "Allah'ın verdiği yiyecek, içecek ve öteki nimetler", "İnsanın iftar için hazırladığı yiyecek ve içecekler", "Haritanın ilk iki dalına bakar, sağlık ve aileyi atlar.", "İnsanın çalışarak kazandığı para ve mallar", "Rızkı kazanç sanır; haritada para geçmez, sağlık ve aile vardır.", "Oruçluya iftarda ikram edilen hurma ve su", "Rızkı iftarın ilk lokmasıyla sınırlar; harita daha geniştir.")),
26: on("İftar duası, kişinin Allah'a yönelişidir; tek başına da toplulukla da okunabilir.", "Dede evinde yalnız iftar etmiş ve orucunu açmadan önce duayı okumuş.", "İftar duası tek başına da okunabilir.",
  S("A", "Tek başına iftar eden de iftar duasını okuyabilir.", "Yalnız iftar eden, duayı ertesi günkü davette okur.", "Yarınki davete bakar; dede duayı o akşam okumuştur.", "İftar duasını telefonda birlikte okumak gerekir.", "Telefonu duanın aracı sanır; dede okuduğunu telefonda anlatmıştır.", "Evde iftar eden, duayı yemekten sonra okur.", "“Orucunu açmadan önce” sözünü atlar.")),
27: yen("KG2", "iki duanın ortak yönü", "6, 7 ve 33 ile aynı simge-harf eşlemesi",
  "Zümra, günlük hayatta okunan iki duayı karşılaştıran bir tablo hazırlamaktadır. Tablonun “ortak yönleri” satırını henüz doldurmamıştır.\n\n**Zümra ortak yön olarak ne yazmalıdır?**",
  S("B", "Nimetin Allah'tan geldiğini dile getirme", "Orucun tamamlandığını dile getirme", "İftar duasının anlamını iki duaya da yayar; yemek duası oruçsuz da okunur.", "Yemeğe başlamadan önce okunma", "İftar duasının zamanını yemek duasının da zamanı sanır.", "Ramazan ayına özgü bir dua olma", "Yemek duasının her öğünden sonra okunduğunu gözden kaçırır."),
  "İftar duasında rızkın Allah'tan geldiği söylenir; yemek duasında da nimet için Allah'a şükredilir.", "Okunma zamanı ve dönemi farklı; ikisinde de nimeti veren Allah'a yöneliş var.", "Ortak yön, nimetin Allah'tan geldiğini dile getirmektir.", uyaran="tablo", zorluk="orta",
  g=ciz(tablo, "İki dua", ["", "İftar duası", "Yemek duası"], [["Ne zaman?", "Oruç açılırken", "Yemekten sonra"], ["Hangi günler?", "Oruç tutulan günler", "Her gün"], ["Ne söylenir?", "Senin rızkınla orucumu açtım.", "Nimetler için Allah'a şükredilir."], ["Ortak yön", "?", "?"]], gen=[.8, 1.2, 1.2])),
28: on("Nimetin sofraya gelmesinde insan emeği vardır; rızkı veren ise Allah'tır, bu yüzden O'na şükredilir.", "Kartlarda çiftçi, değirmenci, fırıncı ve aile var; duada “senin rızkınla” deniyor.", "I ve II doğru, III yanlıştır.",
  G("ACD", "Kartlardaki emeği görür, duadaki “senin rızkınla” sözünü hesaba katmaz.", "Emek verilen nimet için şükretmenin gereksiz olduğunu düşünür, II'yi atlar.", "İlk iki yargıyı doğrular, III'ün duayla çeliştiğini fark etmez.")),
29: on("“Allâhümme”, dua ederken Allah'a seslenmek için kullanılır ve “Allah'ım” demektir.", "Okunuş ile anlam aynı sırada ilerler; anlam “Allah'ım!” diye başlıyor.", "Allâhümme, “Allah'ım” anlamına gelir.",
  G("ABD", "“Âmentü” kelimesinin anlamını duanın ilk kelimesine verir.", "“Sumtü” kelimesinin anlamını, yanında durduğu için ilk kelimeye verir.", "Duanın son kelimesi olan “eftartü”nün anlamını seçer.")),
30: on("Akşam vaktinin herkes için ortak olması, oruçluları aynı anda aynı duada buluşturur.", "Tabloda dört aile de 18.45'te iftar edip iftar duası okuyor.", "Herkes ayrı saatte açsaydı birlik duygusu zayıflardı.",
  S("A", "Aynı anda dua etmenin verdiği birlik duygusu zayıflardı.", "İftar duasının anlamı her aileye göre değişirdi.", "Duanın okunduğu saat ile anlamını karıştırır; sözler aynı kalırdı.", "Akşam ezanı en erken iftar eden aileye göre okunurdu.", "Ezanın güneşin batışına bağlı olduğunu unutur.", "Aileler sofralarını komşularıyla daha çok paylaşırdı.", "Farklı saatlerin buluşmayı güçleştireceğini düşünmez.")),
31: on("Şükür, nimeti verenin Allah olduğunu bilmek ve nimeti yerinde kullanmaktır; emek verene de teşekkür edilir.", "Tablo nimetlerin çok sayıda kişinin emeğiyle geldiğini, ayet şükredenin nimetinin artırılacağını bildiriyor.", "Allah'a şükredilmeli ve nimet israf edilmemelidir.",
  S("C", "Allah'a şükredilmeli, nimet israf edilmemelidir.", "Emek verenlere teşekkür edilmeli, bununla yetinilmelidir.", "Yalnız tabloya bakar; ayet nimeti verene şükretmeyi ister.", "Allah'a şükredilmeli, nimet sofrada bekletilmelidir.", "Şükrün ilk yönünü bulur, nimeti kullanmaktan kaçınmayı saygı sanır.", "Nimet artırılmalı, ondan sonra şükredilmelidir.", "Ayetteki sırayı ters çevirir; önce şükür, sonra artırma anılır.")),
32: on("“Âmentü” inandım, “tevekkeltü” güvendim demektir.", "3. satırda “ve aleyke tevekkeltü” yazılı; anlamı “sana güvendim”dir.", "3. satırın “Sana inandım.” demek olduğunu söyleyen yargı yanlıştır.",
  S("B", "3. satır “Sana inandım.” anlamına gelir.", "1. satır orucun Allah rızası için tutulduğunu anlatır.", "“Leke” sözünün “senin için” anlamına geldiğini bilmez; yargı doğrudur.", "2. satır Allah'a iman etmeyi anlatır.", "“Âmentü” ile iman arasındaki ilişkiyi kurmaz; yargı doğrudur.", "Defterde orucun açıldığını bildiren bölüm yoktur.", "“Eftartü”nün eksik olduğunu fark etmez; yargı doğrudur.")),
33: yen("KG8", "Tanzanyalı öğrenci", "6, 7 ve 27 ile aynı simge-harf eşlemesi",
  "Türkiye'ye yeni gelen Tanzanyalı Amani, iftar duasının Arapçasını henüz ezberleyememiştir. İftar sofrasında ne yapması gerektiğini Türk arkadaşlarına sormuştur.\n\n**Amani'ye verilecek en doğru öneri hangisidir?**",
  S("D", "Duanın anlamını kendi dilinde söyleyebilirsin.", "Duayı ezberleyene kadar oruç tutmayı bırakabilirsin.", "Duayı orucun şartı sanır; oruç duasız da geçerlidir.", "Ezberleyene kadar iftarı yatsıya bırakabilirsin.", "Öğrenmeye zaman kazanmak ister; iftar akşam vaktinde yapılır.", "Anlamını bilmesen de bizim dilimizi kullanmalısın.", "Duanın herkesin anladığı dilde olması gerektiğini sanır; Allah her dili bilir."),
  "Dua, kulun Allah'a yönelmesidir ve her dilde yapılabilir.", "Amani Arapçasını bilmiyor ama duanın anlamını kendi diliyle söyleyebilir.", "En doğru öneri, anlamı kendi dilinde söylemesidir.", zorluk="orta"),
34: on("Bir ibadeti yalnız Allah'ın rızasını gözeterek yapmaya ihlas denir.", "“Senin rızan için” sözü, orucun kimin için tutulduğunu bildiriyor.", "Öne çıkan tutum, ibadeti Allah rızası için yapmaktır.",
  S("A", "İbadeti Allah rızası için yapmayı", "İbadeti Allah'ın yardımını umarak yapmayı", "“Sana güvendim” bölümünün anlamını bu ifadeye verir.", "İbadeti nimetlere karşılık olarak yapmayı", "“Senin rızkınla” bölümündeki şükrü bu ifadeyle karıştırır.", "İbadeti ailesiyle birlikte yapmayı", "Ortak iftar sofrasını düşünür; ifade orucun amacını bildirir.")),
35: on("İftar duası, akşam vakti girince okunur; oruç, iman, güven ve şükrü dile getirir.", "I yanlış (Y), II yanlış (Y), III doğru (D). Ağaçta Y, Y, D yolu izlenir.", "Melis 7 numaralı çıkışa ulaşır.",
  G("ACD", "III. yargıyı yanlış sayar; “sana güvendim” sözünü hatırlamaz.", "I. yargıyı doğru sayar; orucun güneş batınca açıldığını atlar.", "II. yargıyı doğru sayar; duada yiyecek istenmediğini fark etmez.")),
36: yen("KG9", "bulutlu yayla", "1, 4 ve 12 ile aynı vakit işareti",
  "Karlıyayla'da oruç tutan bir aile, o gün ezanı duyamamış; hava da bulutlu olduğu için güneşi görememiştir. Aile, iftar duasını okuyup orucunu doğru vakitte açmak istemektedir.\n\n**Aile hangi bilgiye göre hareket etmelidir?**",
  S("A", "Takvimde yayla için yazılan akşam vaktine", "Büyük şehirde bir gün önce iftar edilen saate", "Vaktin yere ve güne göre değiştiğini hesaba katmaz.", "Bulutların havayı iyice karartmasına", "Bulutla gelen karanlığı güneşin batması sanır.", "Sofranın hazırlanıp yemeğin pişmesine", "İftar vaktini sofranın hazır olmasına bağlar."),
  "Oruç, bulunulan yerde güneş batınca açılır; güneş görülmüyorsa o yerin güvenilir vakit çizelgesine bakılır.", "Güneş ve ezandan bilgi alınamıyor; takvim, yaylanın o günkü akşam vaktini veriyor.", "Aile, takvimde yayla için yazılan akşam vaktine uyar.", zorluk="orta"),
37: on("İftar duası, oruç başlarken değil açılırken okunur.", "Emre duanın sahurda okunduğunu yazmış; “orucumu açtım” sözü bununla çelişir.", "Yanlış bilgiyi Emre yazmıştır.",
  G("ABC", "İftar anındaki duayla ilgili hadisi hatırlamaz; Can'ın bilgisi doğrudur.", "Duadaki “sana güvendim” sözünü unutur; Ada'nın bilgisi doğrudur.", "Duanın anlamını öğrenmeyi gereksiz sayar; Zeynep'in bilgisi doğrudur.")),
38: on("Tevekkül, elinden geleni yaptıktan sonra sonucu Allah'a bırakıp O'na güvenmektir.", "Ece çalışmış, ardından “Allah'a güveniyorum” demiştir.", "Benzeyen bölüm “ve aleyke tevekkeltü”dür.",
  G("BCD", "Ece'nin çalışmasını ibadet niyetiyle eşler; söz sonucu Allah'a bırakmayla ilgilidir.", "İnanmak ile güvenmeyi aynı sayar; Ece sonucu Allah'a bıraktığını söylüyor.", "Çalışmanın karşılığını rızık sayar; Ece'nin sözünde nimet geçmez.")),
39: yen("KG15", "iftar sevinci", "10, 24 ve 47 ile aynı çizelge sayımı",
  "Tuğba, sofrada bir hurma ve sudan başka bir şey olmadığı hâlde dedesinin iftarda çok mutlu olduğunu görmüştür. Dedesi şu hadisi okumuş, sonra iftar duasındaki “Senin rızan için oruç tuttum.” sözünü hatırlatmıştır:\n\nPeygamberimiz şöyle buyurmuştur: " + AYET.SEVINC + "\n\n**Dedenin sevincinin nedeni nedir?**",
  S("A", "Allah için başladığı ibadeti tamamlaması", "Sofrada sevdiği yiyecekleri bulması", "Sevinci yemeğe bağlar; sofrada bir hurma ve su vardır.", "Ertesi gün oruç tutmayacak olması", "Orucu kurtulunacak bir yük gibi görür; metinde böyle bir bilgi yoktur.", "Torunuyla aynı sofrada oturması", "Aile birliğini düşünür; dede sevincini hadis ve duayla açıklıyor."),
  "Oruçlunun iftar sevinci, Allah rızası için yaptığı ibadeti tamamlamaktan doğar.", "Hadiste sevinç iftara ve oruca bağlanıyor; dede “senin rızan için” sözünü hatırlatıyor.", "Neden, Allah için başladığı ibadeti tamamlamasıdır.", zorluk="orta"),
40: on("İftar davetleri paylaşmayı ve komşular arasındaki kaynaşmayı güçlendirir.", "Ortak iftar sayısı 2023'te 42, 2024'te 48, 2025'te 55'tir; davet olmasa bu buluşmalar yapılmazdı.", "Paylaşma ve kaynaşma azalırdı.",
  S("D", "Komşular arasındaki kaynaşma azalırdı.", "Oruçların geçerliliği ortadan kalkardı.", "Daveti orucun şartı sanır; tek başına iftar edenin orucu da geçerlidir.", "İftar duası okunmaz hâle gelirdi.", "Duanın yalnız kalabalık sofralarda okunduğunu sanır.", "İftar vakti her evde farklı olurdu.", "Vakti davete bağlar; iftar vakti güneşin batışına göredir.")),
41: on("“Âmentü” imanı, “tevekkeltü” elinden geleni yaptıktan sonra Allah'a güvenmeyi, “rızkıke” nimetin Allah'tan geldiğini anlatır.", "II. yargı tevekkülü çalışmadan beklemek diye açıklıyor.", "I ve III doğru, II yanlıştır.",
  G("ABD", "İmanla ilgili yargıyı bulur, rızkın kaynağını anlatan III'ü atlar.", "Tevekkülü çalışmadan beklemek sanır, III'ü atlar.", "Tevekkülü çalışmadan beklemek sanır, imanla ilgili I'i atlar.")),
42: yen("KG10", "yemekhane görevlisi", "8, 16, 28 ve 31 ile aynı buğday-pide zinciri",
  "Okul iftarında Ekrem, “Duada rızkın Allah'tan geldiğini söylüyoruz. Öyleyse aşçıya teşekkür etmemiz gerekmez.” demiştir. Arkadaşı bu düşüncenin yanlış olduğunu açıklamak istemektedir.\n\n**Arkadaşı hangi açıklamayı yapmalıdır?**",
  S("B", "Nimeti verene şükrederiz, emek verene de teşekkür ederiz.", "Aşçıya teşekkür edersek duayı okumamız gerekmez.", "Teşekkür ile şükrü birbirinin yerine geçen iki iş sanır.", "Aşçı bu iş için ücret alır, teşekkürü duaya katarız.", "Emeğin karşılığını yalnız para sayar; Ekrem'in düşüncesini destekler.", "Yemek güzelse aşçıya, değilse Allah'a yöneliriz.", "Şükrü yemeğin tadına bağlar; şükür nimetin kendisi içindir."),
  "Rızkı veren Allah'a şükretmek, o nimete emek veren insana teşekkür etmeye engel değildir.", "Ekrem iki davranışı birbirinin karşıtı saymış; ikisi birlikte yapılır.", "Uygun açıklama B'dir.", zorluk="orta"),
43: on("İftar anı dua için değerlidir; kişi kendisi için de başkaları için de dua edebilir.", "Listede ailesi, hasta komşusu, muhtaç çocuklar ve kendi sınavı var; hadis iftardaki duayı övüyor.", "Oruçlu, kendisi ve başkaları için dua etmelidir.",
  S("C", "Kendisi ve başkaları için dua etmeli", "Yalnız kendi istekleri için dua etmeli", "Listenin son maddesine bakar, ilk üçündeki kişileri atlar.", "Duasını yatsı namazına ertelemeli", "Duayı namazla sınırlar; hadis iftar anını bildiriyor.", "Duayı bir büyüğünün etmesini beklemeli", "Çocuğun duasını yetersiz sanır; Selin'in listesi kendi duasıdır.")),
44: yen("KG8", "sesli rehber taslağı", "23 ile aynı iki seçenekli şema",
  "Bir müze, Ramazan sergisi için iftar duasını tanıtan sesli bir rehber hazırlatmaktadır. Rehberde duanın okunuşu eksiksiz olmalı, anlamı açıklanmalı ve okunduğu vakit doğru verilmelidir.\n\n**Bu üç ölçüte uyan taslak hangisidir?**",
  S("D", "4. taslak", "1. taslak", "Okunuş ile vaktin doğru olmasını yeterli bulur, anlamın eksik olduğunu görmez.", "2. taslak", "Okunuş ile anlama bakar; duanın sahurda okunmadığını fark etmez.", "3. taslak", "Okunuşta “ve aleyke tevekkeltü” bölümünün bulunmadığını fark etmez."),
  "İftar duası dört bölümdür ve oruç açılırken okunur.", "1'de anlam yok, 2'de vakit yanlış, 3'te “ve aleyke tevekkeltü” eksik; 4 tamdır.", "Uygun taslak 4'tür.", uyaran="tablo", zorluk="zor",
  g=ciz(tablo, "Sesli rehber taslakları", ["No", "Okunuş", "Anlam", "Vakit"], [["1", "Dört bölüm", "Yok", "Oruç açılırken"], ["2", "Dört bölüm", "Var", "Sahura başlarken"], ["3", "leke sumtü, bike âmentü, alâ rızkıke eftartü", "Var", "Oruç açılırken"], ["4", "Dört bölüm", "Var", "Oruç açılırken"]], gen=[.35, 1.5, .6, 1.1])),
45: yen("KG14", "yolda kalanlara iftarlık", "11 ile aynı hadis okuma",
  "Belediye görevlileri, iftar saatinde trafikte kalan sürücülere birer hurma dağıtmaktadır. Son araca gelindiğinde hurma bitmiştir; görevlinin çantasında zeytin, su, ayran ve ekmek vardır. Görevli şu hadisi hatırlar:\n\nPeygamberimiz şöyle buyurmuştur: " + AYET.HURMAHADIS + "\n\n**Görevli, sürücünün orucunu açması için önce ne vermelidir?**",
  S("B", "Su; hadiste hurma yoksa o öğütlenir.", "Zeytin; hurma gibi ağaçta yetişir.", "Hurmaya benzeyen yiyeceği arar, hadisteki ikinci öğüdü atlar.", "Ayran; hem besler hem susuzluğu giderir.", "Kendi mantığıyla en yararlı içeceği seçer, hadise başvurmaz.", "Ekmek; sofranın en temel nimetidir.", "Ekmeğe duyulan saygıyı iftar sünnetiyle karıştırır."),
  "Peygamberimiz iftarı hurmayla, bulunamazsa suyla açmayı öğütlemiştir.", "Hurma bitmiş; çantada su var.", "Görevli önce su vermelidir.", zorluk="kolay"),
46: yen("KG3", "duanın fiilleri", "Anlamda geçmeyen ifadeyi buldurmak okuma işiydi",
  "Dualar genellikle “ver, bağışla, koru” gibi istek bildiren fiillerle kurulur. Şevval, iftar duasının anlamındaki fiilleri incelemiştir:\n\n" + ANL + "\n\n**Fiillere göre bu duada kişi ne yapmaktadır?**",
  S("C", "İbadetini, inancını ve güvenini dile getirmektedir.", "Allah'tan sofrasındaki rızkı artırmasını istemektedir.", "“Rızkınla” sözünü istek sanır; fiil “açtım”dır.", "Tuttuğu orucun kabul edilmesini istemektedir.", "Dua sözünden hareketle istek arar; duada “kabul et” denmiyor.", "Ertesi gün de oruç tutacağına söz vermektedir.", "“Oruç tuttum” sözünü geleceğe yönelik bir niyet sanır."),
  "Dua yalnız istemek değildir; kul bazen de inancını, güvenini ve şükrünü Allah'a bildirir.", "Fiiller tuttum, inandım, güvendim, açtım; hiçbiri istek bildirmiyor.", "Kişi ibadetini, inancını ve güvenini dile getirmektedir.", zorluk="zor"),
47: yen("KG15", "zorlanılan bölüm", "10, 24 ve 39 ile aynı ezber hesabı",
  "Bir öğretmen, öğrencilerine iftar duasının hangi bölümünü anlamakta zorlandıklarını sormuş ve yanıtları grafiğe aktarmıştır. Öğretmen, en çok zorlanılan bölüm için kısa bir konu anlatımı hazırlayacaktır.\n\n**Öğretmenin anlatacağı konu hangisi olmalıdır?**",
  S("A", "Çalışıp sonucu Allah'a bırakmak", "İbadeti Allah rızası için yapmak", "Grafikteki en yüksek sütunu bulur, “tevekkeltü”yü “leke sumtü”nün anlamıyla eşler.", "Nimetin Allah'tan geldiğini bilmek", "İkinci yüksek sütunu seçer; bu konu “rızkıke” bölümünü anlatır.", "Allah'ın varlığına ve birliğine inanmak", "Tevekkül ile imanı karıştırır; bu konu “âmentü” bölümünü anlatır."),
  "“Ve aleyke tevekkeltü” bölümü tevekkülü, yani çalışıp sonucu Allah'a bırakmayı anlatır.", "En çok yanıt (14) “aleyke tevekkeltü” sütununda.", "Öğretmen, çalışıp sonucu Allah'a bırakmayı anlatmalıdır.", uyaran="grafik", zorluk="zor",
  g=ciz(C.sutun, ["leke sumtü", "bike âmentü", "aleyke tevekkeltü", "rızkıke eftartü"], {"": [3, 4, 14, 8]}, "Zorlanan öğrenci sayısı", ymax=16, adim=2)),
48: on("İftar duası, ibadetin Allah rızası için yapıldığını ve nimetin O'ndan geldiğini dile getirir.", "Afişte “senin rızan için oruç tuttum” ve “senin rızkınla orucumu açtım” yazılı.", "Kişi orucunu Allah için tuttuğunu, nimetin O'ndan geldiğini söyler.",
  S("A", "Orucu Allah için tuttuğunu, nimetin O'ndan geldiğini", "Orucu Allah için tuttuğunu, nimeti kendisinin kazandığını", "İlk bölümü doğru anlar, “senin rızkınla” sözünü atlar.", "Orucu sağlığı için tuttuğunu, nimetin O'ndan geldiğini", "Son bölümü doğru anlar, “senin rızan için” sözünü atlar.", "Orucu Allah için tuttuğunu, daha bol nimet istediğini", "Rızıktan söz edilmesini istek sanır; duada nimet istenmiyor.")),
49: on("Elinden geleni yapıp sonucu Allah'a bırakmaya ve O'na güvenmeye tevekkül denir.", "Boş kutunun altında “Sana güvendim” yazılı.", "Boş yere tevekkül yazılır.",
  G("ABD", "Zorluğa dayanmayı Allah'a güvenmekle karıştırır; duada bekleme anlatılmaz.", "Günahtan sakınmayı Allah'a güvenmekle karıştırır; bu, orucun amacıdır.", "Ses benzerliğine kapılır; tilavet Kur'an'ı güzel okumaktır.")),
50: yen("KG1", "duaya uygun davranış", "37 ile aynı dört mesaj kurgusu",
  "İftar duasında kişi, orucunu Allah rızası için tuttuğunu ve nimetin O'ndan geldiğini söyler. Dört kişinin iftar akşamındaki davranışları kartlara yazılmıştır.\n\n**Hangi kişinin davranışı duadaki bu iki anlama birden uyar?**",
  S("D", "4. kişinin", "1. kişinin", "Yemeğin bitirilmesine bakar, orucun övülmek için tutulduğunu atlar.", "2. kişinin", "Yardımın gizli yapılmasına bakar, yemeğin çöpe atıldığını atlar.", "3. kişinin", "Sofranın paylaşılmasına bakar, bunun gösteriş için yapıldığını atlar."),
  "Allah rızasını gözeten kişi gösterişten kaçınır; nimetin Allah'tan geldiğini bilen onu ziyan etmez.", "1 övülmek istiyor, 2 yemeği atıyor, 3 gösteriş yapıyor; 4 hem sessizce veriyor hem artanı saklıyor.", "İki anlama birden 4. kişinin davranışı uyar.", zorluk="orta",
  g=ciz(kart, [("1. kişi", "Tabağını bitirdi; oruç tuttuğunu övülmek için herkese anlattı."), ("2. kişi", "Komşusuna gizlice yemek verdi; kalan pilavı çöpe attı."), ("3. kişi", "Sofrasını paylaştı; beğeni almak için fotoğraflarını yaydı."), ("4. kişi", "Komşusuna sessizce yemek götürdü; artanı ertesi güne sakladı.")])),
}
O = {
1: oo(("İftar duasının okunuşunu yazınız.", "Allâhümme leke sumtü ve bike âmentü ve aleyke tevekkeltü ve alâ rızkıke eftartü. (Dört bölümün her biri 1 puan.)", 4, (2, "Doğru yazılan her bölüm 1 puan alır; ezberden iki bölümü yazıp diğerlerini unutan cevap 2 puan alır.")),
  ("Duanın iftarda okunduğunu gösteren bölümü yazınız ve nedenini açıklayınız.", "“Ve alâ rızkıke eftartü”; çünkü anlamı “Senin rızkınla orucumu açtım.”dır.", 2, (1, "“Alâ rızkıke eftartü” bölümünü yazıp anlamıyla ilişki kurmayan cevap 1 puan alır."))),
2: oo(("Duanın anlamını yazınız.", "Allah'ım! Senin rızan için oruç tuttum, sana inandım, sana güvendim ve senin rızkınla orucumu açtım. (Her bölüm 1 puan.)", 4, (2, "Doğru yazılan her bölüm 1 puan alır; yalnız oruç tutma ve açmayla ilgili bölümleri yazan cevap 2 puan alır.")),
  ("Anlamını bilerek dua etmenin kişiye ne kazandırdığını açıklayınız.", "Kişi Allah'a ne söylediğini bilir; duayı daha içten okur ve söylediklerini davranışına yansıtır.", 2, (1, "“Daha iyi olur” gibi genel bir yargı yazıp bunun nedenini söylemeyen cevap 1 puan alır."))),
3: oy("KG4", "yanlış sırayla okuma", "Test 3, 18 ve 21 ile aynı sıra boşluğu", "Ahmet, iftar duasını ezberden şöyle okumuştur: “Allâhümme leke sumtü ve alâ rızkıke eftartü ve aleyke tevekkeltü.” Babası, bir bölümü unuttuğunu ve son bölümün yerini değiştirdiğini söylemiştir.",
  ("Ahmet'in unuttuğu bölümü anlamıyla birlikte yazınız.", "Ve bike âmentü: Sana inandım. (Okunuş 2, anlam 1 puan.)", 3, (2, "Eksik bölümün yalnız okunuşunu yazan cevap 2 puan, yalnız anlamını yazan cevap 1 puan alır.")),
  ("Duayı doğru sırayla yazınız.", "Allâhümme leke sumtü ve bike âmentü ve aleyke tevekkeltü ve alâ rızkıke eftartü.", 3, (1, "“Ve alâ rızkıke eftartü”yü sona alan ama unutulan bölümü eklemeyen cevap 1 puan alır."))),
4: oy("KG7", "duayı küçük kardeşe anlatma", "Test 6, 7, 27 ve 33 ile aynı simge eşlemesi", "Beş yaşındaki Poyraz, iftar duasında geçen “rıza” ve “tevekkeltü” kelimelerinin ne demek olduğunu ablasına sormuştur.",
  ("Bu iki kelimeyi Poyraz'ın anlayacağı sözlerle açıklayınız.", "Rıza: Allah'ın bizden hoşnut olması. Tevekkeltü: Elimden geleni yaptım ve Allah'a güvendim. (Her biri 2 puan.)", 4, (2, "İki kelimeden yalnız birinin anlamını doğru açıklayan cevap 2 puan alır.")),
  ("“Rıza” ile “rızık” kelimelerini karıştıran Poyraz'a aralarındaki farkı bir örnekle anlatınız.", "Örnek: Rızık, sofradaki ekmek ve su gibi nimetlerdir; rıza, Allah'ın iyi bir davranışımızdan hoşnut olmasıdır.", 2, (1, "Rızkı örnekle açıklayıp rızadan farkını belirtmeyen cevap 1 puan alır."))),
5: oo(("Resimdeki vaktin adını, vakti gösteren bir ipucuyla yazınız.", "Akşam (iftar) vakti; güneş batıyor.", 2, (1, "“Akşam” ya da “iftar” yazıp güneşin batışını veya saati belirtmeyen cevap 1 puan alır.")),
  ("Bu vakitte oruçlu kişinin yaptıklarını sırayla yazınız ve iftar duasının bu sıradaki yerini açıklayınız.", "Akşam ezanı okunur, kişi iftar duasını okur, hurma ya da suyla orucunu açar. Dua, nimeti veren Allah'ı anarak oruç açmak için okunur.", 4, (2, "Ezan, dua ve oruç açma sırasını yazıp duanın niçin okunduğunu açıklamayan cevap 2 puan alır."))),
6: oo(("Duada geçen “sana güvendim” ifadesinin hangi kavramı dile getirdiğini yazınız ve bu kavramı bir örnekle açıklayınız.", "Tevekkül. Örnek: Tarlasını ekip sulayan çiftçinin ürün için Allah'a güvenmesi.", 4, (2, "“Tevekkül” yazıp örneğinde önce çalışma, sonra güvenme olduğunu göstermeyen cevap 2 puan alır.")),
  ("“Senin rızan için oruç tuttum.” diyen birinin oruçluyken kaçınması gereken bir tutumu nedeniyle yazınız.", "Gösterişten kaçınır; çünkü orucunu insanlar övsün diye değil, Allah için tutmaktadır.", 2, (1, "“Gösteriş” yazıp Allah rızasıyla karşıtlığını açıklamayan cevap 1 puan alır."))),
7: oy("KG17", "yağmur bekleyen çiftçi", "Test 8, 28 ve 31 ile aynı buğday-pide zinciri", "Kurak geçen bir kışın ardından çiftçi Veysel Bey tarlasını sürmüş, tohumunu ekmiş, gübresini atmıştır. Nisanda yağan yağmurla ekinler yeşermiştir. Ramazan'da yeni ürünün unundan yapılan ekmekle iftar ederken “Senin rızkınla orucumu açtım.” demiştir.",
  ("Ürünün yetişmesinde Veysel Bey'in yaptığı iki işi ve onun elinde olmayan bir şeyi yazınız.", "Yaptıkları: tarlayı sürmek, tohum ekmek, gübre atmak (ikisi). Elinde olmayan: yağmurun yağması. (Her biri 1 puan.)", 3, (2, "Çiftçinin iki işini yazıp elinde olmayan yağmuru belirtmeyen cevap 2 puan alır.")),
  ("Veysel Bey'in çok çalıştığı hâlde ekmeğe “senin rızkın” demesinin nedenini açıklayınız.", "Çünkü çalışmak kendisine düşen görevdir; toprağı, tohumu ve yağmuru yaratıp nimeti veren Allah'tır.", 3, (1, "“Rızkı Allah verir” yazıp Veysel Bey'in emeği ya da yağmurla ilişki kurmayan cevap 1 puan alır."))),
8: oo(("Hadise göre Kaan'ın orucunu neyle açması gerektiğini nedeniyle yazınız.", "Suyla açmalıdır; çünkü evde hurma yoktur ve hadiste hurma bulunamazsa su öğütlenir.", 3, (2, "“Su” yazıp hurma bulunmaması koşulunu belirtmeyen cevap 2 puan alır.")),
  ("Hadisin, sofrasında çok az yiyecek bulunan birine nasıl bir kolaylık sağladığını açıklayınız.", "Orucu açmak için zengin bir sofra gerekmez; herkesin bulabileceği bir yudum su bile yeterlidir.", 3, (1, "“Kolaylık vardır” yazıp suyun kolay bulunmasıyla ilişki kurmayan cevap 1 puan alır."))),
9: oy("KG5", "unutulan dua", "Test 10, 24, 39 ve 47 ile aynı ezber çizelgesi", "Umut, akşam ezanı okununca suyunu içip yemeğe başlamış; çorbasını bitirdiğinde iftar duasını okumadığını fark etmiştir. “Duayı unuttum, bugünkü orucum boşa gitti!” diye üzülmüştür.",
  ("Umut'un orucuyla ilgili düşüncesini değerlendiriniz.", "Düşüncesi yanlıştır; akşam vaktine kadar orucunu tutmuştur. İftar duası güzel bir davranıştır ama orucun geçerli olması için şart değildir.", 4, (2, "“Orucu geçerlidir” yazıp duanın orucun şartı olmadığını açıklamayan cevap 2 puan alır.")),
  ("Umut'un o anda yapabileceği uygun bir davranış yazınız.", "Örnek: Hatırladığı anda duasını okuyabilir ya da kendi sözleriyle Allah'a şükredebilir.", 2, (1, "“Üzülmemeli” gibi duayla ilgili bir davranış içermeyen cevap 1 puan alır."))),
10: oo(("Hadise göre iftar vaktinin önemini açıklayınız.", "Oruçlunun iftar ederken yaptığı dua geri çevrilmez; bu yüzden iftar, duaların kabul edileceği umulan değerli bir andır.", 3, (1, "“İftar önemlidir” yazıp duanın kabulünden söz etmeyen cevap 1 puan alır.")),
  ("Bu vakitte başka insanlar için edilecek iki cümlelik bir dua yazınız.", "Örnek: Allah'ım! Hasta olanlara şifa ver. Yiyecek bulmakta zorlananların sofrasına bolluk ver.", 3, (1, "Yalnız kendisi için dua yazan ya da kimler için dua edileceğini yalnız sıralayan cevap 1 puan alır."))),
11: oo(("İki sofrayı paylaşma açısından karşılaştırınız.", "1. sofrada kişi nimeti tek başına yer; 2. sofrada nimet misafirlerle paylaşılır ve kaynaşma olur.", 3, (1, "Yalnız bir sofrayı anlatan, öbürüyle karşılaştırmayan cevap 1 puan alır.")),
  ("Misafir çağırırsa kendi sevabının azalacağını düşünen birine hadise dayanarak cevap veriniz.", "Azalmaz; hadise göre iftar ettiren, oruçlunun sevabı kadar sevap kazanır ve oruçlunun sevabından da bir şey eksilmez.", 3, (2, "“Azalmaz” yazıp yalnız iftar ettirenin kazancını ya da yalnız eksilmeme bilgisini yazan cevap 2 puan alır.")),
  istem="Two equal panels side by side with a thin border, seen slightly from above. Left panel: a small table with one plate of soup, one glass of water, one small bowl of dates and one chair. Right panel: a large table with six plates, six glasses, a big round flat Ramadan bread, a pot of soup, a bowl of dates and six chairs around it. All dishes rest on the tables. Evening light, warm lamp. No people, no writing. Leave an empty white strip under each panel."),
12: oo(("Ece'nin tevekkül anlayışını değerlendiriniz.", "Yanlıştır; tevekkül, önce elinden geleni yapmak, sonra sonucu Allah'a bırakmaktır. Ece hiç çalışmamıştır.", 4, (2, "“Yanlıştır” yazıp önce çalışmak gerektiğini belirtmeyen ya da tevekkülü yalnız tanımlayan cevap 2 puan alır.")),
  ("Ece'nin sözünü, iftar duasındaki “sana güvendim” ifadesinin anlamına uygun biçimde yeniden yazınız.", "Örnek: “Derslerime düzenli çalıştım, elimden geleni yaptım; sonucu için Allah'a güveniyorum.”", 2, (1, "Çalışmaktan söz eden ama Allah'a güvenmeyi yazmayan cevap 1 puan alır."))),
13: oo(("Resimdeki anı iftar duası ve Peygamberimizin iftarla ilgili öğüdüyle ilişkilendirerek açıklayınız.", "Güneş batmıştır, oruç açılacaktır; iftar duası okunur ve Peygamberimizin öğütlediği gibi hurma ya da suyla oruç açılır.", 4, (2, "Vakti ve duayı yazıp hurma ya da suyun öğütlendiğini belirtmeyen cevap 2 puan alır.")),
  ("Duada, resimdeki hurma ve suyla ilgili ifadeyi yazınız ve nedenini belirtiniz.", "“Senin rızkınla orucumu açtım.” Hurma ve su, Allah'ın verdiği rızıklardır.", 2, (1, "Duadaki ifadeyi yazıp hurma ve suyun rızık olduğunu belirtmeyen cevap 1 puan alır.")),
  istem="A window sill at sunset seen from inside a simple room. On the sill stand one small white bowl filled with brown dates and one clear glass of water, side by side, both resting firmly on the sill. Behind the window the orange sun is half below the horizon over low hills. No people, no writing, no buildings with symbols."),
14: oo(("Duada dile getirilen dört değeri sırasıyla yazınız.", "İhlas (Allah rızası), iman, tevekkül, şükür. (Her biri 1 puan.)", 4, (2, "Doğru yazılan her değer 1 puan alır; dört değerden ikisini yazan cevap 2 puan alır.")),
  ("Bu değerlerden birinin sofrada gösterilebileceği bir davranış yazınız ve hangi değere ait olduğunu belirtiniz.", "Örnek: Şükür; tabağına yiyebileceği kadar yemek alıp artırmamak.", 2, (1, "Uygun bir davranış yazıp hangi değerle ilgili olduğunu belirtmeyen cevap 1 puan alır."))),
15: oo(("Panoda yer alacak iki bölümü ve her bölümde ne anlatılacağını yazınız.", "Örnek: “Duamızı Tanıyalım”: duanın okunuşu ve anlamı. “Duadan Hayata”: Allah rızası, güven ve şükrün günlük örnekleri. (Her bölüm 2 puan.)", 4, (2, "Yalnız bir bölümü içeriğiyle ya da iki bölümü içeriksiz yazan cevap 2 puan alır.")),
  ("Panoyu gören birinin duanın anlamını düşünmesini sağlayacak bir soru yazınız.", "Örnek: “Sofrandaki nimet sana ulaşana kadar kimlerin emeği geçti, onu veren kim?”", 2, (1, "Duanın yalnız okunuşunu ya da vaktini soran cevap 1 puan alır."))),
}
