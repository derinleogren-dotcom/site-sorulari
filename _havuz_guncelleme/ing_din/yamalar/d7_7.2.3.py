# ---- ortak yardımcılar (d7 hattı): kısa yazım ve cizer.py'de bulunmayan şablonlar ----
def on(ilke, veri, sonuc, cd=None, **k):
    d = dict(karar="onar", ilke=ilke, veri=veri, sonuc=sonuc)
    if cd: d["celdiriciler"] = cd
    d.update(k); return d
def yen(kurgu, alan, neden, kok, s, ilke, veri, sonuc, **k):
    if "g" not in k: k.setdefault("gorsel", None); k.setdefault("uyaran", "metin")
    return dict(karar="yenile", kurgu=kurgu, baglam_alani=alan, neden=neden, kok=kok, **s, ilke=ilke, veri=veri, sonuc=sonuc, **k)
YOK = None
def tablo(bas, kol, sat, gen=None, fs=12):
    W = 420; g = gen or [1 / len(kol)] * len(kol); w = [x * (W - 16) / sum(g) for x in g]; o = ""; y = 6
    if bas: o += C.kutu(8, y, W - 16, 28, bas, 13, C.KOYU, C.KOYU, True, "#fff", 4, 60); y += 32
    for r, s in enumerate([kol] + sat):
        L = [C.sar(h, max(5, int((w[i] - 8) / (fs * .55)))) for i, h in enumerate(s)]; h = 11 + 15 * max(map(len, L)); x = 8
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
        S = []
        for s in L: S += C.sar(s, 16 if x != 210 else 11) + [""]
        S = S[:-1]
        for i, l in enumerate(S): o += C.t(x, 132 + (i - (len(S) - 1) / 2) * 14, l, 24 if l == "?" else 11.5, b=l == "?", c=C.KIR if l == "?" else C.MET)
    return C.svg(420, 234, o)
def kupe(L):
    """Hayvan kulak küpesi etiketleri: [(ad, satır, satır)]."""
    o = ""; n = len(L); w = (420 - 10 * (n + 1)) / n
    for i, s in enumerate(L):
        x = 10 + i * (w + 10)
        o += f'<path d="M{x + 14:.1f} 34H{x + w / 2 - 16:.1f}V20a16 16 0 0 1 32 0V34H{x + w - 14:.1f}a10 10 0 0 1 10 10V118a10 10 0 0 1 -10 10H{x + 14:.1f}a10 10 0 0 1 -10 -10V44a10 10 0 0 1 10 -10z" fill="#f6d65b" stroke="{C.KOYU}" stroke-width="1.4"/><circle cx="{x + w / 2:.1f}" cy="21" r="5" fill="#fff" stroke="{C.KOYU}"/>'
        o += C.t(x + w / 2, 58, s[0], 13, b=True)
        for j, l in enumerate(s[1:]): o += C.t(x + w / 2, 80 + j * 17, l, 11.5)
    return C.svg(420, 134, o)
# ---- Din 7 · 7.2.3 Hac ve kurban ibadetinin kültürümüze yansımaları ----
BT = []
BO = []
def etiket_alta(s, v):
    """cizgi() grafiğinde çizgiye binen değer etiketini noktanın altına alır."""
    import re
    return re.sub(rf'y="([\d.]+)"([^>]*>{v}</text>)', lambda m: f'y="{float(m[1]) + 26:.1f}"{m[2]}', s)
def yolserit(L):
    """Yatay yol: [(ad, km)] duraklar ve aralarındaki uzaklık."""
    o = f'<path d="M24 74H396" stroke="{C.KOYU}" stroke-width="5"/>'; son = L[-1][1]; X = lambda k: 30 + 360 * k / son
    for i, (a, k) in enumerate(L):
        o += f'<path d="M{X(k) - 13:.1f} 66v-20l13 -11 13 11v20z" fill="{C.PAL[1] if i else C.PAL[0]}" stroke="{C.KOYU}"/>' + C.t(X(k), 24, a, 12, b=True)
        if i: o += C.t((X(k) + X(L[i - 1][1])) / 2, 96, f"{k - L[i - 1][1]} km", 12.5, b=True, c=C.KIR)
    return C.svg(420, 112, o)
T = {
1: on("Kervansaray, kervanların gecelediği, hayvanlarının bakıldığı yol üstü yapıdır; hacılar da bu yapılarda konaklardı.", "Levhada odalar, ahırlar, avlu ve çeşme var; yapı yol üzerinde ve bir sonrakine bir günlük uzaklıkta.", "Yapı kervansaraydır; yolcuların konaklamasını sağlar.",
  **sec("A", "Kervansaray; yolcuların gecelemesi ve dinlenmesi", [("Medrese; öğrencilerin ders görmesi ve barınması", "Odaları öğrenci odası sanır, ahırların ve yol üstü konumun nedenini sormaz."), ("Saray; yöneticilerin oturması ve devleti yönetmesi", "Büyük ve avlulu yapıyı saray sanır, bir günlük aralığı değerlendirmez."), ("Kale; hac yolunun düşmana karşı savunulması", "Yol üzerindeki taş yapıyı savunma yapısı sanır; levhada sur ya da burç yoktur.")])),
2: on("Vakıf, bir malın gelirini hayır işine ayırmaktır; hacılara hizmet için vakıf kurulması bu hizmete verilen değeri gösterir.", "Üç dükkânın kirası çeşme, kuyu ve kervansaraya ayrılmış; hacılardan ücret alınmaması şart koşulmuş, dua istenmiş.", "Hacılara hizmet hayır olarak görülmüştür.",
  **sec("B", "Hacılara hizmet etmenin bir hayır işi olarak görüldüğünü", [("Hac yolundaki yapıların kâr amacıyla işletildiğini", "Dükkân kirasını yolculardan alınan ücret sanır; belge ücret alınmayacağını söyler."), ("Hac yolculuğunun o dönemde kısa ve kolay olduğunu", "Çeşme ve konaklama yerinin zorluğu azaltmak için yapıldığını düşünmez."), ("Hacca gidenlerin masrafını devletin karşıladığını", "Hizmeti devletin yaptığını sanır; vakfeden bir kişidir.")])),
3: on("Hicaz Demiryolu, hacıların yolculuğunu kolaylaştırmak için Şam ile Medine arasında yapılmıştır.", "Bilette kalkış Şam, varış Medine; yolcu hacı adayı; süre 40 günden 5 güne inmiş.", "Silinen ad Hicaz, yapılış amacı hac yolculuğunu kolaylaştırmaktır.",
  **sec("A", "Hicaz; hacıların yolculuğunu kolaylaştırmak", [("Hicaz; kurbanlık hayvanların taşınmasını sağlamak", "Demiryolunun adını bulur, biletteki 'hacı adayı' bilgisini kullanmaz."), ("Bağdat; hacıları Irak üzerinden Mekke'ye götürmek", "Başka bir Osmanlı hattıyla karıştırır; bilette Şam–Medine yazılıdır."), ("Anadolu; İstanbul ile Ankara'yı birbirine bağlamak", "Ülke içi hattı seçer, kalkış ve varış şehirlerini okumaz.")])),
4: on("Ortak bir ibadet, farklı yerlerde yaşayan Müslümanları aynı amaç için bir araya getirebilir.", "Hindistan, Mısır, Kafkasya ve Anadolu'dan bağış gelmiş; bağışçılar hacıların yolculuğunun kolaylaşmasını istemiş.", "Haber, haccın uzak bölgelerdeki Müslümanları birleştirdiğini gösterir.",
  **sec("A", "Hac, uzak bölgelerdeki Müslümanları ortak bir amaçta buluşturmuştur.", [("Demiryolu, bağış gönderen ülkeleri birbirine bağlayan bir hattır.", "Bağışın geldiği yerleri demiryolunun geçtiği yerler sanır."), ("Demiryolunun parası yalnız bu bağışlarla karşılanmıştır.", "Bağışın varlığından başka gelir olmadığı sonucunu çıkarır; haber bunu söylemez."), ("Hacılar 1903 yılında Medine'ye trenle gitmeye başlamıştır.", "Haberin yılını hattın açılışı sanır; yapım 1908'de bitmiştir.")])),
5: yen("KG18", "kasaba tabelaları", "28 ve 46 ile aynı hacı hediyeleri listesi",
  "Zehra, yaşadığı kasabada dinî hayatın yer adlarına etkisini araştırmakta ve sokak tabelalarının fotoğrafını çekmektedir.\n\n**Tabelalardan hangisi, hac ibadetinin yer adlarına yansımasına örnek gösterilebilir?**",
  sec("C", "III. tabela", [("I. tabela", "'Hancılar' sözcüğünü 'Hacılar' diye okur; hancı, han işleten kişidir."), ("II. tabela", "Bayram geleneğini haccın kendisi sanır; ad bayram eğlencelerinden gelir."), ("IV. tabela", "'Kâtip' sözcüğünü din görevlisi sanır; kâtip yazı işleriyle uğraşan kişidir.")]),
  "Hacca gidenlere verilen 'hacı' unvanı kişi, aile ve yer adlarına da geçmiştir.", "III. tabelada 'Hacılar' sözcüğü var; ötekiler han, bayram ve kâtiplikle ilgilidir.", "Haccın yer adına yansıdığı tabela III'tür.",
  uyaran="belge", gorsel_islev="Yer adları yalnız tabelalarda yazılıdır.",
  g=lambda y: svgyaz(y, C.kartlar([("I. tabela", "Hancılar Çarşısı"), ("II. tabela", "Bayramyeri Meydanı"), ("III. tabela", "Hacılar Çeşmesi Sokağı"), ("IV. tabela", "Kâtip Ali Caddesi")]))),
6: on("Hacı karşılama, dinin şartı değil toplumun hacca duyduğu saygıyı gösteren bir gelenektir.", "Afişte ışıklı süsleme, akrabaların gelişi, 'haccın kabul olsun' duası ve hacıdan dua isteme var.", "Bu gelenekler hacca duyulan saygı ile sevinci yansıtır.",
  **sec("D", "Hacca duyulan saygıyı ve dönüş sevincini", [("Hacının komşularına karşı borcu olduğunu", "Dua isteğini hacının ödemesi gereken bir borç gibi yorumlar."), ("Süslemenin haccı tamamlayan bir görev olduğunu", "Geleneği ibadetin şartı sanır; hac Mekke'de tamamlanır."), ("Haccın topluca yapılması gerektiğini", "Karşılamaya birçok kişinin katılmasını ibadetin yapılışıyla karıştırır.")])),
7: yen("KG18", "yemek tarifi defteri", "8, 18 ve 31 ile aynı kına geleneği",
  "Tuğba, anneannesinin eski tarif defterinde “Bayram kavurması” sayfasını bulmuştur. Sayfada yemeğin yanında bayrama ait notlar da vardır.\n\n**Hangi not, Kurban Bayramı'nın paylaşma geleneğini gösterir?**",
  sec("A", "1. not", [("2. not", "Yemeğin nasıl pişirildiğini anlatan cümleyi gelenek sayar."), ("3. not", "Kuşaktan kuşağa geçen tencereyi görür; bu miras paylaşma değil hatıradır."), ("4. not", "Sofradaki ikinci yemeği başkasına ikram sanır; not yalnız sofra düzenini anlatır.")]),
  "Paylaşma, kurban etinin ya da yemeğinin başkalarına ulaştırılmasıdır.", "1. notta ilk tabak komşuya gidiyor; ötekiler pişirme, tencere ve pilavla ilgili.", "Paylaşmayı 1. not gösterir.",
  uyaran="belge", gorsel_islev="Notlar yalnız defter sayfasındadır.",
  g=lambda y: svgyaz(y, defter("Bayram kavurması", ["Pişince ilk tabak yan komşum Saniye'ye gider.", "Et kuşbaşı doğranır, kısık ateşte iki saat pişer.", "Annemden kalan bakır tencerede yapılır.", "Yanına bol tereyağlı bulgur pilavı konur."], True))),
8: on("Dinî hüküm ile kültürel gelenek ayrıdır; kına kurbanlığa verilen değeri gösterir, kurbanın şartı değildir.", "Ali kınayı geçerlilik şartı sayıyor; Zeynep ilmihalde böyle bir şart olmadığını belirtiyor.", "Ali geleneği dinî şart sanmıştır.",
  kok="Kurban pazarında konuşan iki kardeşin sözleri aşağıda verilmiştir.\n\n**Ali'nin düşüncesi için aşağıdakilerden hangisi söylenebilir?**",
  **sec("A", "Yanlıştır; kına, kurbanlığa verilen değeri gösteren bir gelenektir.", [("Doğrudur; kına, hayvanın kurbanlık olduğunu belgeleyen bir şarttır.", "Kınanın işaret olmasını dinî şart olmasıyla karıştırır."), ("Doğrudur; dedelerin her yıl yaptığı işler dinin emri hâline gelir.", "Uzun süre uygulanan geleneğin hükme dönüştüğünü sanır."), ("Yanlıştır; kurbanlığı süslemek ibadetin sevabını ortadan kaldırır.", "Kınanın şart olmadığını bulur, bu kez geleneği yasak sanır.")])),
9: on("Bayram ziyaretleri akrabalık ve komşuluk bağlarını güçlendirir, küsleri ve yalnız yaşayanları topluma katar.", "Defterde komşu, amca ailesi, barışan arkadaş ve yalnız yaşayan Hasan Dede var.", "Ortak sonuç toplumsal bağların güçlenmesidir.",
  **sec("D", "İnsanlar arasındaki bağların güçlenmesine", [("Ailelerin birbirine hediye borçlanmasına", "İkram sütununu karşılığı ödenecek hediye gibi yorumlar."), ("Kurban etinin satılarak paylaşılmasına", "Son satırdaki kurban eti yemeğini alışveriş sanır."), ("Akrabaların komşulardan önce gelmesine", "Saat sırasını gelenek kuralı sanır; ilk gelen de komşudur.")])),
10: on("Mektup gibi yazılı eserler, yazıldıkları dönemin yaşayışını anlatan tarihî belgelerdir.", "Hacı adayları aylar süren yolda gördüklerini ve duygularını ailelerine yazmıştır.", "Mektuplar geçmişteki hac yolculuğunu tanımamızı sağlar.",
  kok="Bir müzenin hac bölümünde, geçmişte aylar süren yolculuk sırasında hacı adaylarının ailelerine yazdığı mektuplar ile kullandıkları yazı araçları sergilenmektedir.\n\n**Bu mektuplar, bugün hac kültürünü araştıran biri için neden değerlidir?**",
  **sec("C", "Dönemin hac yolculuğunu yaşayanların ağzından anlattığı için", [("Haccın hangi şartlarla geçerli olacağını belirlediği için", "Kişisel mektubu dinî kaynak sanır; hükümler mektuplardan çıkarılmaz."), ("Hacıların dönüşte getirdiği hediyeleri sergilediği için", "Mektubu hacı hediyesi sanır; mektup yoldan aileye gönderilmiştir."), ("Bugünkü hacıların izleyeceği yolu gösterdiği için", "Tarihî belgeyi güncel yol rehberi gibi düşünür.")])),
11: on("Kervansaray hacıların konaklamasıyla, Hicaz Demiryolu ulaşımıyla, zemzem ise dönüş ikramıyla ilgilidir.", "4 (kınalı kurbanlık), 5 (bayram şekeri) ve 6 (deri bağışı) Kurban Bayramı kültüründendir.", "Hac sütununa 1, 2 ve 3 numaralı kartlar gelir.",
  dict(A="Zemzemi doğru seçer, bayram şekeri ile deri bağışını hacla ilgili sanır.", B="Yapıyı ve demiryolunu seçer, kınalı kurbanlığı hac geleneği sayar.", D="Yalnız demiryolunu bilir; kurbanlık ile deriyi hac kartı sanır.")),
12: yen("KG3", "şehirler arası otogar", "13, 35 ve 36 ile aynı deri bağışı grafiği",
  "Bir ilçe otogarının yöneticisi, Kurban Bayramı'na yaklaşılan günlerde ilçeye gelen yolcu sayısını grafiğe aktarmıştır.\n\n**Grafikteki artışı en iyi açıklayan bayram geleneği aşağıdakilerden hangisidir?**",
  sec("A", "Bayramı aile büyükleriyle birlikte geçirmek", [("Hacdan dönen akrabaları evinde karşılamak", "Hacıların bayramdan önce döndüğünü sanır; hac bayram günlerinde tamamlanır."), ("Kurbanlık hayvanı kına ve kurdeleyle süslemek", "Bayram öncesi her geleneğin yolculuk gerektirdiğini düşünür."), ("Kurban derisini bir hayır kurumuna bağışlamak", "Deri ancak kesimden sonra bağışlanır; artış arefede sona ermiştir.")]),
  "Kurban Bayramı'nda memlekete gidip büyükleri ziyaret etmek yaygın bir gelenektir.", "Yolcu sayısı üç gün önceden arefeye kadar 180'den 640'a çıkmış, bayramın birinci günü 150'ye düşmüştür.", "Gelenler bayrama yakınlarının yanında girmek istemiştir.",
  uyaran="grafik", gorsel_islev="Yolcu sayısının hangi gün arttığı yalnız grafiktedir.",
  g=lambda y: svgyaz(y, etiket_alta(C.cizgi(["3 gün önce", "2 gün önce", "Arefe", "1. gün"], {"a": [180, 320, 640, 150]}, "Gelen yolcu", ymax=800, adim=200, H=240), "150"))),
13: yen("KG13", "hac yolu haritası", "12, 35 ve 36 ile aynı deri sayısı, hac kültürüyle ilgisi zayıf",
  "Yüzyıllar önce hac yolunda yürüyen bir kervan, bir günde en çok 40 km yol alabiliyordu. Yolun bir bölümü ve hanlar arasındaki uzaklıklar çizimde gösterilmiştir.\n\n**Hacılara hizmet için yeni bir han yaptıracak hayırsever, hanların yapılış amacını düşünürse yolun hangi bölümünü seçmelidir?**",
  sec("B", "I. han ile II. han arasına", [("Şehir ile I. han arasına", "Yolun başına yapmayı uygun görür; 35 km bir günde alınabilir."), ("II. han ile III. han arasına", "38 km'nin 40 km sınırına yakın olmasını sınırı aşmak sanır."), ("III. han ile IV. han arasına", "Yolun sonundaki en kısa bölümü en ıssız yer diye seçer.")]),
  "Hanlar hacı ve tüccarların geceyi güvenle geçirmesi içindir; bu yüzden aralarındaki yol bir günde alınabilmelidir, 40 km'den uzun bölümde han gerekir.", "Aralıklar 35, 50, 38 ve 30 km; yalnız 50 km bir günde aşılamaz.", "Yeni han, I. ve II. han arasına yapılmalıdır.",
  uyaran="şema", gorsel_islev="Hanlar arasındaki uzaklıklar yalnız çizimdedir.",
  g=lambda y: svgyaz(y, yolserit([("Şehir", 0), ("I. han", 35), ("II. han", 85), ("III. han", 123), ("IV. han", 153)]))),
14: yen("KG4", "müze etiketleri", "42 ile aynı eşleştirme biçimi",
  "Bir müzenin “Hac Yolu” salonunda dört eser sergilenmektedir. Temizlikten sonra iki eserin bilgi etiketi birbirinin yerine konmuştur.\n\n**Hangi iki eserin etiketi yer değiştirmelidir?**",
  sec("C", "2 ve 4", [("1 ve 2", "Hanın su da verdiğini düşünüp zemzem etiketini maketle değiştirir."), ("1 ve 3", "Konaklama ile ulaşımı karıştırır; iki eserin etiketi de doğrudur."), ("3 ve 4", "Hediyelerin trenle gittiğini sanır; Surre geleneği demiryolundan çok eskidir.")]),
  "Zemzem hac dönüşünde ikram edilir; Surre Alayı Mekke ve Medine'ye para ve hediye götürür.", "2. eser zemzem şişesi ama etiketi hediye gönderimini anlatıyor; 4. eser Surre sandığı ama etiketi ikramı anlatıyor.", "2 ve 4'ün etiketleri yer değiştirmelidir.",
  uyaran="belge", gorsel_islev="Eserler ve yanlış etiketler yalnız görseldedir.",
  g=lambda y: svgyaz(y, C.kartlar([("1. Kervansaray maketi", "Kervanlar geceyi burada geçirirdi."), ("2. Zemzem şişesi", "İstanbul'dan Mekke ve Medine'ye hediye götürürdü."), ("3. Demiryolu rayı", "Şam–Medine yolculuğunu kısaltmıştı."), ("4. Surre sandığı", "Hac dönüşünde misafirlere bununla ikramda bulunulurdu.")]))),
15: yen("KG17", "çini sanatı", "'Hacı' sözcüğünü sorma; düşünme işi yok",
  "Osmanlı döneminde ulaşım güç olduğu için birçok kişi hacca gidemiyordu. Bazı çini ustaları Kâbe'nin ve çevresinin resmini çini panolara işlemiş, bu panolar camilerin duvarlarına yerleştirilmiştir.\n\n**Bu panolar o dönemde en çok hangi amaca hizmet etmiştir?**",
  sec("D", "Hacca gidemeyenlerin kutsal mekânları tanımasına", [("Cami cemaatinin haccı orada yapmış sayılmasına", "Resmi görmeyi ibadetin yerine koyar; hac Mekke'de yapılır."), ("Camilerin kıble yönünün panoya göre değişmesine", "Kâbe resmini kıblenin kendisi sanır; yön panoyla belirlenmez."), ("Hac kervanlarının yolda konaklayacağı yeri bulmasına", "Panoyu yol haritası sanır; pano yolu değil Kâbe'yi gösterir.")]),
  "Hac özlemi sanata da yansımıştır; sanat eseri gidilemeyen yeri tanıtabilir.", "Metinde birçok kişinin hacca gidemediği ve panoların herkesin girdiği camilere konduğu yazıyor.", "Panolar kutsal mekânları tanıtmış, hac özlemini canlı tutmuştur.",
  istem="A single Ottoman-style ceramic tile panel mounted on a plain white stone wall, seen from the front. The panel is made of twelve square tiles, three across and four down. The tiles together show a simple flat drawing of the Kaaba as a black cube with a gold band in the centre of an open courtyard surrounded by rows of small arches and domes, in cobalt blue, turquoise and white with a thin tomato-red accent. A border of tulips and carnations frames the panel. No people, no birds, no writing or calligraphy anywhere."),
16: on("Surre Alayı, Mekke ve Medine halkına para ve hediye götüren; hac kafilesiyle birlikte yol alan törenli gönderimdir.", "Notta alayın her yıl düzenlendiği, hediyeler taşıdığı ve hacıların güvenliğinin gözetildiği yazıyor.", "Bu düzen, kutsal beldelere ve hacca verilen önemi gösterir.",
  **sec("B", "Kutsal beldelere yardım ile hac yolunun güvenliği birlikte düşünülmüştür.", [("Alay, hacıların getirdiği malları İstanbul'da satmak için düzenlenmiştir.", "Hediye gönderimini ticaret sanır; notta satıştan söz edilmez."), ("Alay yola çıktığında hac kafileleri İstanbul'da beklemeyi sürdürmüştür.", "'Birlikte yol alır' bilgisini atlar, iki grubu ayrı düşünür."), ("Alay, Kurban Bayramı'nda kesilecek hayvanları Mekke'ye götürmüştür.", "Hac ve kurbanın ilişkisinden yola çıkar, taşınanın para ve hediye olduğunu görmez.")])),
17: on("Atasözünde benzer ilgi ve yaşayışı olanların aynı yerde buluşacağı anlatılır.", "Hacıların buluşma yeri Mekke, dervişlerinki tekkedir; kulüpteki öğrenciler de aynı yazarları seviyor.", "Birbirine benzeyen insanlar bir araya gelir.",
  **sec("C", "İlgileri benzeyen insanlar birbirini bulur.", [("Hacca gidenler zamanla dervişliği seçer.", "Sözü gerçek anlamıyla okur, hacı ile derviş arasında bir geçiş arar."), ("Kişi en iyi dostunu uzak yolculukta tanır.", "Mekke'nin uzaklığına takılır, 'tekkede bulur' bölümünü açıklayamaz."), ("Aynı yerde yaşayanlar zamanla benzeşir.", "Neden ile sonucu ters çevirir; benzerlik buluşmadan önce vardır.")])),
18: yen("KG10", "sınıf tartışması", "8, 19 ve 25 ile aynı 'kına farzdır' yanlışı",
  "Sınıf tartışmasında Ada, “Kurban Bayramı'nda yapılan her şey dinin bir hükmüdür.” demiştir. Öğretmen, bu genellemenin yanlış olduğunu tek bir örnekle göstermek istemektedir.\n\n**Öğretmen aşağıdaki örneklerden hangisini vermelidir?**",
  sec("D", "Çocuklara mendil içinde bayram harçlığı verilmesi", [("Bayram sabahı cemaatle bayram namazı kılınması", "Bu bir ibadettir; Ada'nın sözünü çürütmez, destekler."), ("Kurbanın bayram günleri içinde kesilmesi", "Kesim zamanı dinî bir hükümdür; genellemeye uyan bir örnektir."), ("Kurban kesilirken besmele çekilmesi", "Besmele kurbanla ilgili dinî kurallardandır, gelenek örneği olmaz.")]),
  "Genellemeyi, bayramda yapıldığı hâlde dinî hüküm olmayan bir uygulama çürütür.", "Namaz, kesim zamanı ve besmele dinî kurallardır; mendil içinde harçlık vermek kültürel bir gelenektir.", "Çürüten örnek bayram harçlığıdır."),
19: yen("KG15", "Surre Alayı kaydı", "41 ile aynı D/Y ağacı, 8 ile aynı kına yargısı",
  "Öğrenciler bir Surre Alayı'nın kaydını incelemiştir. Hicri takvimde Recep ayından sonra sırasıyla Şaban, Ramazan, Şevval, Zilkade ve Zilhicce ayları gelir; hac Zilhicce'de yapılır.\nI. Alay, hacdan yaklaşık beş ay önce uğurlanmıştır.\nII. Alayın götürdüklerine saray dışından da katkı yapılmıştır.\nIII. Alay, yola Kurban Bayramı gününde çıkmıştır.\n\n**Kayda göre ifadelerin hangileri doğrudur?**",
  sec("B", "I ve II", [("Yalnız I", "Ay hesabını yapar, 'halkın hediyeleri' satırını II. ifadeyle eşleştirmez."), ("I ve III", "Varış ayıyla uğurlama gününü karıştırıp III'ü doğru sayar."), ("II ve III", "Recep'ten Zilhicce'ye kadar geçen ayları saymaz, III'ü de bayramla ilişkilendirir.")]),
  "Surre Alayı, hac mevsimine yetişmek için aylar önce yola çıkardı; kayıt ile ay sırası birlikte kullanılır.", "Recep → Şaban (1), Ramazan (2), Şevval (3), Zilkade (4), Zilhicce (5): beş ay. Halkın da hediyesi var. Uğurlama 12 Recep.", "I ve II doğru, III yanlıştır.",
  uyaran="belge", gorsel_islev="Uğurlama günü ve alayın yükü yalnız kayıttadır.",
  g=lambda y: svgyaz(y, form("SURRE ALAYI KAYDI", [("Uğurlama:", "12 Recep, İstanbul"), ("Yük:", "Sarayın gönderdiği keseler, halkın verdiği hediyeler"), ("Birlikte gidenler:", "Hacı adayları ve muhafızlar"), ("Ulaşılacak yer:", "Mekke ve Medine, Zilhicce ayı başı")], sol=130))),
20: on("Hac; mimaride han ve çeşmelerle, edebiyatta seyahatname ve mektuplarla, geleneklerde uğurlama ve karşılamayla iz bırakmıştır.", "Şemada mimari ve gelenek dallarının örneği yazılı, edebiyat dalı boş.", "Boş kutuya hac seyahatnameleri ve mektupları yazılır.",
  **sec("C", "Hac seyahatnameleri ve mektupları", [("Hicaz Demiryolu istasyonları", "Ulaşım ve mimari örneğini edebiyat dalına koyar."), ("Hacdan getirilen zemzem ve hurma", "Dönüş ikramını, yani gelenek örneğini yazılı eser sanır."), ("Bayramda söylenen iyi dilekler", "Sözlü olduğu için edebiyat sayar; dilekler hacla değil bayramla ilgilidir.")])),
21: on("Hacca gidecek kişi yola çıkmadan önce yakınları ve komşularıyla helalleşir.", "Boş basamak uğurlamadan öncedir; sonraki basamaklar dua, hac ve dönüştür.", "İlk basamağa helalleşme yazılır.",
  **sec("D", "Akraba ve komşularıyla helalleşir.", [("Komşularına zemzem ve hurma sunar.", "Dönüşte yapılan ikramı yolculuğun başına koyar."), ("Evinin kapısına ışıklar astırır.", "Karşılama süslemesini uğurlama hazırlığı sanır."), ("Kendisini tebrik edenleri ağırlar.", "Hac dönüşü yapılan ziyaretleri gidişten önceye alır.")])),
22: yen("KG17", "köy bayramlaşması", "45 ile aynı 'yol ayrımı' kalıbı, gerekçeleri bariz",
  "Bir köyde bayram namazından çıkanlar cami avlusunda halka olur; herkes sırayla halkadaki öteki kişilerle tokalaşır. Dargın olanlar da bu sırada yüz yüze gelir. Bir yıl fırtına yüzünden halka kurulamamış, o bayram iki dargın aile barışma fırsatı bulamamıştır.\n\n**Bu olay, halka olma geleneğinin hangi yönünü ortaya koyar?**",
  sec("B", "Dargınlara ilk adımı atacakları bir ortam hazırlamasını", [("Dargınlığa yol açan sorunları konuşarak çözüme bağlamasını", "Tokalaşmayı sorunun çözülmesi sanır; halkada tartışma ya da karar yoktur."), ("Barışmayanları köylünün önünde uyararak düzene uymaya çağırmasını", "Yüz yüze gelmeyi baskı gibi yorumlar; metinde uyarıdan söz edilmez."), ("Bayram namazının eksik kalan bölümünü tamamlamasını", "Cami avlusunda yapıldığı için geleneği namazın parçası sanır.")]),
  "Bir geleneğin işlevi, yapılmadığında neyin eksik kaldığına bakılarak anlaşılır.", "Halka kurulunca dargınlar karşılaşıyor; kurulmayınca iki aile barışma fırsatı bulamıyor.", "Gelenek, barışma için ortam hazırlar."),
23: on("Kurbanlığa kına yakmak Kurban Bayramı'na özgü bir gelenektir.", "1. kart Ramazan, 3. kart kandil, 4. kart nevruz geleneğidir; 2. kartta kurbanlık geçiyor.", "Aranan kart 2'dir.",
  dict(B="Dinî gün geleneği olduğu için sahur davulunu Kurban Bayramı'yla karıştırır.", C="Kandil simidi ile bayram ikramını aynı gelenek sanır.", D="Bahar bayramı olan nevruzu dinî bayramla karıştırır.")),
24: yen("KG2", "üç kuşak anketi", "maddelerden bariz yanlış olanı bulma",
  "Mert, bayram geleneklerinin nasıl değiştiğini araştırmak için 50 büyükanne ve büyükbabaya çocukluklarındaki, 50 öğrenciye de bugünkü bayramı sormuştur. Her kişi birden fazla cevap verebilmiştir.\n\n**Grafikteki sonuçlar aşağıdakilerden hangisini gösterir?**",
  sec("A", "Haberleşme yolu değişmiş, büyükleri ziyaret sürmüştür.", [("Görüntülü arama, büyükleri ziyaretin yerini almıştır.", "Aramanın artmasına bakar, ziyaretin 46'dan 42'ye çok az indiğini görmez."), ("Bugün en az yapılan bayram geleneği büyükleri ziyarettir.", "En düşük sütunu yanlış okur; bugün en az olan bayram kartıdır."), ("Bayram kartı gönderme her iki dönemde de yaygındır.", "Geçmişteki 40'ı bugüne de taşır; bugünkü değer 3'tür.")]),
  "Kültür kuşaktan kuşağa aktarılırken bazı biçimler değişir, öz korunabilir.", "Kart 40 → 3, görüntülü arama 0 → 39, büyükleri ziyaret 46 → 42.", "Değişen haberleşme yolu, değişmeyen ziyaret geleneğidir.",
  uyaran="grafik", gorsel_islev="İki kuşağın cevapları yalnız grafiktedir.",
  g=lambda y: svgyaz(y, C.sutun(["Bayram kartı", "Görüntülü arama", "Büyükleri ziyaret"], {"Geçmişte": [40, 0, 46], "Bugün": [3, 39, 42]}, "Kişi sayısı", ymax=50, adim=10, H=250))),
25: on("Kına yakmak ve kapı süslemek gelenektir; haccın şartları arasında değildir. Deri bağışı ise yardımlaşmayı artırır.", "I doğru: kına yaygın bir gelenek. II yanlış: süsleme şart değil. III doğru: bağış topluma yarar sağlar.", "Doğru yargılar I ve III'tür.",
  dict(A="Kına geleneğini bilir, deri bağışının yardımlaşmaya katkısını yargı saymaz.", B="Kapı süslemeyi haccın şartı sanır; geleneği dinî hükümle karıştırır.", D="Kınayı yanlış bulur, süslemeyi ise şart sayarak ikisini ters değerlendirir.")),
26: on("Ulaşım, süre ve konaklama zamanla değişebilir; ibadetin yapılışı değişmez.", "Kervan–uçak, 3 ay–4 saat, kervansaray–otel satırları farklı; 'yapılan ibadetler' satırı iki sütunda aynı.", "Yolculuk değişmiş, ibadet aynı kalmıştır.",
  **sec("D", "Yolculuğun koşulları değişmiş, ibadetin yapılışı aynı kalmıştır.", [("Yolculuk kısaldığı için yapılan ibadetlerin sayısı da azalmıştır.", "Süredeki azalmayı ibadete de uygular; son satırda aynı ibadetler yazılıdır."), ("Kervanla yapılan hac, uçakla yapılana göre daha değerli sayılmıştır.", "Zorluktan değer sonucu çıkarır; tabloda buna dair bilgi yoktur."), ("Hacıların konakladığı yapılar iki dönemde de aynı kalmıştır.", "Konaklama satırını okumaz; birinde kervansaray, ötekinde otel vardır.")])),
27: on("Bir olayın hangi padişah döneminde olduğu, olayın yılları saltanat yıllarıyla karşılaştırılarak bulunur.", "Demiryolu 1900–1908; tabloda bu yılları içine alan aralık 1876–1909'dur.", "Hicaz Demiryolu II. Abdülhamid döneminde yapılmıştır.",
  dict(A="Ünlü padişahı seçer; 1451–1481 aralığı demiryolundan yüzyıllar öncedir.", C="1520–1566 aralığını okumadan en uzun süre tahtta kalanı düşünür.", D="İlk padişahı seçer; 1299–1324 yıllarında demiryolu yoktu.")),
28: on("Zemzem, Mescid-i Haram'daki kuyudan çıkan sudur; hacılar dönüşte yakınlarına ikram eder.", "Paket 1'de 'Mescid-i Haram'daki kuyudan 5 L su' yazılı.", "Aranan hediye 1 numaralı paketteki zemzemdir.",
  dict(B="Medine'den gelen tatlı meyveyi görür, soruda kuyudan alınanın istendiğini atlar.", C="Yaygın hacı hediyesi olan tespihi seçer; dizi kuyudan alınmaz.", D="Namaz halısını seçer, etiketteki yer bilgisiyle eşleştirmez.")),
29: on("Hacı ikramı, haccın manevi havasını yakınlarla paylaşmayı ve komşularla buluşmayı sağlar.", "Elif bütün mahalleyi davet ediyor; komşular dua istiyor, tebrik ediyor ve ailece geliyor.", "Gelenek paylaşmayı ve komşuluğu güçlendirir.",
  **sec("B", "Hac sevincini paylaşarak komşuluğu güçlendirmek", [("İkram alan komşuların da hacı sayılmasını sağlamak", "Zemzem içmeyi haccın yerine geçen bir ibadet sanır."), ("Hac yolculuğunun masraflarını komşularla bölüşmek", "Toplanmayı yardım toplama sanır; mesajlarda para istenmiyor."), ("Yeni hacı adaylarını yolculuktan önce uğurlamak", "Dönüş ikramını gidiş geleneğiyle karıştırır; dede hacdan dönmüştür.")])),
30: yen("KG7", "öğrenci manileri", "6 ve 49 ile aynı kapı süsleme olayı",
  "Halk kültürü dersinde öğrenciler, hac ve bayram gelenekleri için maniler yazmıştır. Umut'un manisi görselde verilmiştir.\n\n**Umut'un manisi hangi geleneği anlatmaktadır?**",
  sec("B", "Hacca gidecek kişinin yakınlarıyla vedalaşmasını", [("Hacdan dönen kişinin evinde ziyaret edilmesini", "Kâbe adını görüp dönüşü düşünür; manide yolculuk henüz başlamamıştır."), ("Kurbanlığın bayramdan önce süslenmesini", "Bohça hazırlığını kurban için yapılan süsleme sanır."), ("Bayramda dargın olan kişilerin barışmasını", "'Hakkını helal eyle' sözünü barışma isteği sanır, yol hazırlığını atlar.")]),
  "Hacca gidenler yola çıkmadan önce yakınlarıyla helalleşir ve onların selamını, duasını götürür.", "'Bohçamı bağladım' yola çıkışı, 'hakkını helal eyle' helalleşmeyi, 'selamını götüreyim' gidiş yönünü bildirir.", "Mani, hac öncesi vedalaşmayı anlatır.",
  uyaran="belge", gorsel_islev="Geleneğin ipuçları yalnız manidedir.",
  g=lambda y: svgyaz(y, defter("Umut'un manisi", ["Bohçamı bağladım ben,", "Hakkını helal eyle.", "Kâbe'ye selamını", "Götüreyim, sen söyle."]))),
31: on("Kurbanlığa kına yakmak onun Allah yoluna ayrıldığını ve değer verildiğini gösteren bir gelenektir.", "Resimdeki koyunun alnında kına, boynunda kurdele var.", "Süsleme, kurbanlığın değerli görüldüğünü anlatır.",
  istem="A calm white sheep standing on short green grass in front of a low wooden fence, seen from the side with its head turned to the viewer. There is a round reddish-brown henna mark on its forehead and a wide red ribbon tied in a bow around its neck. A small wooden bowl with henna paste stands on a stool beside it. Morning light, clear sky. No people, no knife, no other animals, no writing.",
  **sec("D", "Kurbanlığa Allah yoluna ayrıldığı için değer verilmesi", [("Kurbanlığın yarışmada birinci olduğunun gösterilmesi", "Kurdeleyi ödül işareti sanır; süsleme bayram içindir."), ("Kurbanın geçerli olması için gereken şartın sağlanması", "Geleneği dinî şart sayar; süslenmeyen hayvan da kurban edilir."), ("Kurbanlığın satıcısının sürüdeki hayvanı tanıması", "Kınayı mülkiyet işareti sanır; hayvan pazardan alınıp evde süslenmiştir.")])),
32: on("Bayramda akraba ve komşular ziyaret edilir, gelenlere şeker, kolonya, tatlı gibi ikramlarda bulunulur.", "Kapı önündeki ayakkabılar misafiri, masadaki şeker kâsesi ve tabak ikramı gösteriyor.", "Resim bayram ziyareti ve ikram geleneğini yansıtır.",
  kok="Kurban Bayramı'nın ilk sabahı Ayşe'nin evinin girişi bir resimde gösterilmiştir.\n\n**Resimdeki ayrıntılar bayramla ilgili hangi geleneği yansıtmaktadır?**",
  istem="The entrance hall of a tidy family home on a festive morning, seen from inside. The front door is half open and daylight comes in. Seven pairs of shoes of different sizes stand on the mat by the door: three pairs of adult shoes, one pair of old slippers and three pairs of children's shoes. On a wooden side table there is a glass bowl full of wrapped sweets, a tall bottle of cologne and a plate with six pieces of baklava. No people, no animals, no writing.",
  **sec("D", "Ziyarete gelen misafirlere ikramda bulunmak", [("Hacdan dönen kişiye zemzem ikram etmek", "İkram tabağını görür; resimde zemzem, hurma ya da hac süslemesi yoktur."), ("Kurban etini poşetleyip komşulara dağıtmak", "Bayramın öteki paylaşma geleneğini düşünür; masada et değil şeker vardır."), ("Arefe günü büyüklerin kabrini ziyaret etmek", "Ayakkabıları dışarı çıkış hazırlığı sanır; ziyaret eve yapılmıştır.")])),
33: on("17. yüzyıl gezgini Evliya Çelebi, Seyahatname adlı eserinde hac yolculuğuna da yer vermiştir.", "Kartta 17. yüzyıl, gezgin ve Seyahatname bilgileri var.", "Sözü edilen kişi Evliya Çelebi'dir.",
  dict(B="Denizcilik kitabı ve haritalarıyla tanınan kişiyi gezgin yazar sanır.", C="'Çelebi' adından ve aynı yüzyılda yaşamasından ötürü iki yazarı karıştırır.", D="Osmanlı devlet adamını seçer; onun bilinen bir gezi eseri yoktur.")),
34: yen("KG8", "belgesel çekimi", "11 ile aynı 'kartları iki gruba ayır' işi",
  "Bir belgesel ekibi tek bir konu seçecektir. Konunun hac ibadetinden doğmuş olması, bugün Anadolu'da hâlâ yaşaması ve insanları bir araya getirmesi istenmektedir.\n\n**Ekip aşağıdaki konulardan hangisini seçmelidir?**",
  sec("D", "Hac dönüşü yapılan tebrik ziyaretleri", [("İstanbul'dan uğurlanan Surre Alayı", "Hacla ilgisini ve kalabalık töreni görür, geleneğin artık sürmediğini atlar."), ("Kurbanlığa bayram öncesi kına yakılması", "Bugün de yaşayan bir gelenek seçer; bu, hacdan değil kurbandan doğmuştur."), ("Kervansarayda konaklayan hacı kafileleri", "Hacla ilgili yapıyı seçer; kervansarayda konaklama tarihte kalmıştır.")]),
  "Seçilecek konu üç ölçütü birlikte sağlamalıdır: hacdan doğma, bugün sürme, insanları buluşturma.", "Surre ve kervansaray konaklaması bugün yok; kına kurbanla ilgili; tebrik ziyareti üçünü de karşılıyor.", "Uygun konu hac dönüşü ziyaretlerdir."),
35: yen("KG17", "belediye otobüs duyurusu", "12 ve 36 ile aynı deri bağışı grafiği",
  "Bir belediye, Kurban Bayramı için otobüs saatlerini değiştirmiş ve duyurmuştur.\n\n**Belediye bu değişikliği yaparken hangi bayram geleneğini göz önünde bulundurmuştur?**",
  sec("C", "Yakınların kabrini ziyaret etme", [("Kurbanlığı pazardan birlikte seçme", "Bayram öncesi alışverişi düşünür; seferler pazara değil mezarlığa konmuştur."), ("Hacdan dönenleri topluca karşılama", "Kalabalık yolculuğu hacı karşılama sanır; duyuruda hac geçmez."), ("Bayram namazını en büyük camide kılma", "Sabah seferini namaza bağlar; en sık sefer namaz olmayan arefe günündedir.")]),
  "Arefe günü ve bayramda ölmüş yakınların kabrini ziyaret edip dua etmek yaygın bir gelenektir.", "Mezarlık hattında arefe günü 10, bayramda 15 dakikada bir sefer var; öteki günlerde saat başı.", "Seferler kabir ziyareti için artırılmıştır.",
  uyaran="belge", gorsel_islev="Seferlerin nereye ve ne zaman arttığı yalnız duyurudadır.",
  g=lambda y: svgyaz(y, C.afis("OTOBÜS DUYURUSU", ["14 numaralı hat: Çarşı – Şehir Mezarlığı", "Arefe günü: 10 dakikada bir", "Bayramın ilk iki günü: 15 dakikada bir", "Öteki günler: saat başı"], alt="Bayramınız kutlu olsun."))),
36: yen("KG3", "deri bağışı raporu", "ders bilgisi istemeyen çarpma işlemiydi", zorluk="orta",
  kok="Bir hayır kurumu, bağışlanan her kurban derisinden elde ettiği 250 TL'nin tamamını öğrencilere burs olarak vermektedir. Kurumun faaliyet raporunun bir bölümü tabloda verilmiştir.\n\n**Rapor, kurban derisi bağışlama geleneğinin hangi toplumsal sonucunu gösterir?**",
  s=sec("B", "Bağışlar arttıkça eğitim desteği alan öğrenci çoğalmıştır.", [("Bağışlar arttıkça kurban kesenlerin masrafı azalmıştır.", "Deri gelirinin bağışlayana döndüğünü sanır; gelir öğrencilere verilmektedir."), ("Bağışlar arttıkça bir öğrenciye verilen burs yükselmiştir.", "Toplam bursun artmasına bakar; öğrenci başına burs iki yılda da 2.250 TL'dir."), ("Bağışlar arttıkça kurumun kendine ayırdığı pay büyümüştür.", "Kurumun gelirden pay aldığını sanır; 135 · 250 = 33.750 TL'nin tamamı bursa gitmiştir.")]),
  ilke="Kurban derisini hayır kurumuna bağışlamak, bayramın yardımlaşma yönünü kesimden sonra da sürdüren bir gelenektir.", veri="Deri 135'ten 180'e, burs alan öğrenci 15'ten 20'ye çıkmış; öğrenci başına burs değişmemiştir: 33.750 ÷ 15 = 45.000 ÷ 20 = 2.250 TL.", sonuc="Artan bağış, daha çok öğrencinin desteklenmesini sağlamıştır.",
  uyaran="tablo", gorsel_islev="Deri, burs ve öğrenci sayıları yalnız tablodadır.",
  g=lambda y: svgyaz(y, tablo("Faaliyet raporu", ["Yıl", "Bağışlanan deri", "Verilen burs", "Burs alan öğrenci"], [["2024", "135", "33.750 TL", "15"], ["2025", "180", "45.000 TL", "20"]], [.16, .27, .27, .3]))),
37: yen("KG12", "eski han ve dinlenme tesisi", "1, 28 ve 31 ile aynı dört öge",
  "Bir gezi yazarı, hacıların da konakladığı eski bir kervansarayı bugünkü yol üstü dinlenme tesisleriyle karşılaştırmakta; bölümleri gördükleri işe göre eşleştirmektedir.\n\n**Yazarın eşleştirmelerinden hangisi görev bakımından <u>yanlıştır</u>?**",
  sec("B", "Ahırlar – çocuk oyun alanı", [("Odalar – tesisin oteli", "Han odasında gecelendiğini düşünmez; ikisi de konaklama içindir."), ("Aşevi – tesisin lokantası", "'Aşevi'ni yalnız yoksullara özgü sanır; handa yolcular orada yerdi."), ("Çeşme – içme suyu dolabı", "Biçim farkına takılır; ikisi de yolcunun su ihtiyacını karşılar.")]),
  "Eşleştirmede görünüş değil görev önemlidir: ahırlar yolcuların bindiği hayvanlar içindir.", "Ahırların bugünkü karşılığı, araçların bırakıldığı ve bakıldığı otopark ile akaryakıt bölümüdür.", "Yanlış olan ahır – oyun alanı eşleştirmesidir.",
  kok_tipi="olumsuz", uyaran="şema", gorsel_islev="Kervansarayın bölümleri ve görevleri yalnız görseldedir.",
  g=lambda y: svgyaz(y, C.kavram("Kervansarayın bölümleri", [("Odalar", "Yolcular geceler."), ("Ahırlar", "Deve ve atlar bakılır."), ("Aşevi", "Yolculara yemek verilir."), ("Çeşme", "Su sağlanır.")]))),
38: on("Kurban derisinin bağışlanması, gelirinin topluma yararlı işlerde kullanılmasını sağlar.", "Vakıf deri geliriyle okul, hastane ve yurt yaptırmış, yoksullara yardım etmiştir.", "Bağış toplumun farklı ihtiyaçlarının karşılanmasına katkı verir.",
  kok="Kurban derisini ailesiyle bir vakfa bağışlayan Efe, vakfın bu bağışların geliriyle okul, hastane ve öğrenci yurdu yaptırdığını, yoksullara da yardım ettiğini öğrenmiştir.\n\n**Efe'nin öğrendikleri, deri bağışı geleneğinin hangi yönünü gösterir?**",
  **sec("A", "Küçük bağışların birleşip toplumun ihtiyaçlarını karşıladığını", [("Deri bağışlayan ailelerin bu kurumlardan ücretsiz yararlandığını", "Bağışı karşılığı alınan bir hizmet gibi düşünür."), ("Kurban kesmeyenlerin deri bağışıyla kurban kesmiş sayıldığını", "Bağış ile kurban ibadetini birbirinin yerine koyar."), ("Kurbanın eti yerine derisini vermenin daha çok sevap olduğunu", "Derinin yararını görüp et ile deri arasında bir üstünlük kurar.")])),
39: on("'Kurban olmak' deyimi birini çok sevdiğini, onun için her şeyi göze aldığını anlatır.", "Anneanne torununu kucaklarken söylüyor; durum sevgi bildiriyor.", "Deyim 'çok sevmek' anlamında kullanılmıştır.",
  **sec("C", "Çok sevmek", [("Çok özür dilemek", "Kendini feda etme anlamından pişmanlık çıkarır; ortada hata yoktur."), ("Çok yorulmak", "Bayram telaşını düşünür, sözün kucaklarken söylendiğini atlar."), ("Çok şaşırmak", "Seslenişi şaşkınlık ünlemi sanır; cümlede beklenmedik olay yoktur.")])),
40: yen("KG9", "sözlü tarih görüşmesi", "18 ile aynı 'mesaj grubunda yanlış bilgi' kalıbı",
  "Melis, “Hac yolculuğu komşuluk ilişkilerini nasıl etkiler?” konusunu araştırmaktadır. Hacdan yeni dönen Ayten Hanım'la görüşecek ve ona tek bir soru sorabilecektir.\n\n**Melis'in araştırması için en uygun soru aşağıdakilerden hangisidir?**",
  sec("D", "“Komşularınızla vedalaşırken ve dönüşte neler yaşadınız?”", [("“Tavaf ederken ve sa'y yaparken en çok neye dikkat ettiniz?”", "Hacla ilgili her sorunun konuya uyduğunu sanır; bu soru ibadetin yapılışını sorar."), ("“Hacca giderken hangi şehirlerden geçtiniz, kaç gün kaldınız?”", "Yolculuk sözcüğüne takılır; komşuluk ilişkisi hakkında bilgi vermez."), ("“Mekke'de komşu odalarda hangi ülkelerin hacıları kalıyordu?”", "'Komşu' sözcüğünü görür; bu kişiler mahallesindeki komşuları değildir.")]),
  "İyi bir araştırma sorusu, araştırılan iki ögeyi (hac ve komşuluk) birlikte ele alır.", "D'deki soru gidiş ve dönüşte komşularla yaşananları soruyor; ötekiler yalnız haccı ya da yolu soruyor.", "Araştırmaya en uygun bilgi D'deki soruyla toplanır."),
41: on("Surre Alayı hediye gönderme törenidir; Hicaz Demiryolu Şam ile Medine arasındadır; bayramda barışma toplumsal barışı güçlendirir.", "I. yargı D, II. yargı Y (İstanbul–Mekke değil), III. yargı D: ağaçta D – Y – D yolu.", "Bu yol 3 numaralı çıkışa götürür.",
  dict(A="II'yi doğru sayar; hattın Mekke'ye ulaşmadığını bilmez: D – D – D.", C="III'ü yanlış sayar, geleneğin toplumsal sonucunu görmez: D – Y – Y.", D="Surre Alayı'nı bilmez, I'i yanlış sayar: Y – Y – D.")),
42: on("Kervansaray konaklama yapısı, Surre Alayı hediye gönderme töreni, bayramlaşma karşılıklı ziyarettir.", "1 → c (yol üzerinde konaklama), 2 → a (hediye gönderme), 3 → b (ziyaret).", "Doğru eşleştirme 1-c, 2-a, 3-b'dir.",
  dict(A="Kervansarayı ziyaret yeri sanır, bayramlaşmayı yolda konaklama yapar.", B="Kervansarayı tören, Surre Alayı'nı konaklama yapısı sanır.", C="Kervansarayı bilir, Surre Alayı ile bayramlaşmanın açıklamasını değiştirir.")),
43: yen("KG3", "gözlem formu", "20 ile aynı 'boş kutuyu doldur' şeması",
  "Kerem, bayram geleneklerini incelemek için dedesinin evindeki bir saati gözlemlemiştir. Öğretmeni, formda yalnız görülüp duyulanların yazılması gerektiğini söylemiş ve bir maddeyi çıkarmasını istemiştir.\n\n**Kerem formdan hangi maddeyi çıkarmalıdır?**",
  sec("C", "3. madde", [("1. madde", "Kapının çalınmasını önemsiz bulur; oysa saat ve kişi sayısı gözlemdir."), ("2. madde", "Mendil vermeyi kendi yorumuyla karıştırır; bu, görülen bir davranıştır."), ("4. madde", "Söylenen sözü yorum sanır; duyulan söz de gözlem verisidir.")]),
  "Gözlem görülen ve duyulan olayı bildirir; yorum ise olayın nedeni hakkında kişinin düşüncesidir.", "1, 2 ve 4'te sayı, davranış ve söz var; 3'te çocukların niçin geldiğine dair tahmin var.", "Çıkarılması gereken 3. maddedir.",
  uyaran="belge", gorsel_islev="Gözlem maddeleri yalnız formdadır.",
  g=lambda y: svgyaz(y, defter("Gözlem formu · Bayramın 1. günü", ["09.10: Üç çocuk kapıyı çaldı.", "Dedem her çocuğa şeker ve mendil verdi.", "Çocuklar ziyarete şeker için geliyor.", "09.40: Komşu Ali Amca “Bayramınız mübarek olsun.” dedi."], True))),
44: yen("KG15", "ziyaret planı", "21 ile aynı 'boş basamağı doldur' akış şeması",
  "Aydın ailesi bayramın ilk günü saat 10.00, 11.00 ve 12.00'de birer akrabasını ziyaret edecektir. Aile, her saat için o sırada evde olanlar arasından bayramlaşma geleneğimizin öncelik verdiği kişiyi seçecektir.\n\n**Ailenin ziyaret sırası aşağıdakilerden hangisidir?**",
  sec("B", "Dayı – hala – babaanne", [("Babaanne – dayı – hala", "Yalnız yaş sırasını uygular, babaannenin 10.00'da evde olmadığını atlar."), ("Dayı – babaanne – hala", "İlk ziyareti doğru bulur, 11.00'de babaannenin henüz dönmediğini hesaplamaz."), ("Hala – dayı – babaanne", "Bütün gün evde olanı öne alır, dayının haladan yaşlı olduğunu görmez.")]),
  "Bayramda ziyarete en büyükten başlamak gelenektir; burada yaş sırası, evde bulunma saatleriyle birlikte uygulanır.", "10.00: babaanne yok, dayı (71) var. 11.00: dayı ziyaret edildi, babaanne yok, hala (64) var. 12.00: babaanne evde.", "Sıra dayı, hala, babaannedir.",
  uyaran="tablo", gorsel_islev="Yaşlar ve evde olunan saatler yalnız tablodadır.",
  g=lambda y: svgyaz(y, tablo("Aile büyüklerimiz", ["Kim?", "Yaş", "Evde olduğu saatler"], [["Babaanne", "79", "11.30'dan sonra"], ["Dayı", "71", "9.00 – 12.00"], ["Hala", "64", "Bütün gün"]], [.3, .2, .5]))),
45: yen("KG17", "kurban pazarında pazarlık", "22 ile aynı 'yol ayrımı' kalıbı",
  "Kurban pazarında alıcı ile satıcı el sıkışır; anlaşana kadar ellerini bırakmaz. Bir büyük araya girip ikisini orta bir fiyatta buluşturur. Sonunda alıcı “Hakkını helal et.”, satıcı “Helal olsun, Allah kabul etsin.” der.\n\n**Bu pazarlık geleneği en çok hangi değeri yaşatmaktadır?**",
  sec("A", "Alışverişte iki tarafın da gönül rızasını", [("Alışverişte satıcının yüksek kazancını", "Uzun pazarlığı satıcının üstünlüğü sanır; fiyat orta yerde buluşur."), ("Alışverişte işin çabuk bitirilmesini", "El sıkışmayı anlaşmanın bittiği an sanır; el sıkışma pazarlık boyunca sürer."), ("Alışverişte malın gösterişli olmasını", "Pazar ortamını düşünür; metinde hayvanın görünüşünden söz edilmez.")]),
  "Kurban için yapılan alışverişte hakkın karşılıklı helal edilmesi önemlidir; gelenekler bu değeri korur.", "Büyüğün iki tarafı orta fiyatta buluşturması ve helalleşme sözleri rızayı gösteriyor.", "Yaşatılan değer karşılıklı rızadır."),
46: yen("KG13", "hediye poşetleri", "5 ve 28 ile aynı 'hacı hediyesi hangisi değildir' işi", zorluk="orta",
  kok="Hacdan dönen Fatma Hanım, kendisini ziyarete gelecek 14 komşusuna birer hediye poşeti hazırlayacaktır. Her poşete 1 şişe zemzem, 1 tespih ve 5 hurma koymak istemektedir. Elindeki hediyeleri bir kâğıda yazmıştır.\n\n**Fatma Hanım'ın tamamlaması gereken hediye ve bu geleneğin amacı hangi seçenekte doğru verilmiştir?**",
  s=sec("D", "10 hurma; hac sevincini komşularla paylaşmak", [("2 tespih; hac yolculuğunun masrafını karşılamak", "16 tespihin 14 poşete yettiğini görmez, hediyeyi satılan bir eşya sanır."), ("10 hurma; komşuların hac görevini yerine getirmek", "Eksiği doğru bulur; hediye almanın hacca gitmenin yerini tuttuğunu sanır."), ("4 hurma; hac sevincini komşularla paylaşmak", "Amacı doğru bilir; 60'ı 14'e bölüp çıkan 4'ü eksik hurma sayısı sanır.")]),
  ilke="Hacıların yakınlarına zemzem, hurma ve tespih ikram etmesi, hac sevincini paylaşma geleneğidir; hediye hac ibadetinin yerine geçmez.", veri="Gereken: 14 zemzem, 14 tespih, 14 · 5 = 70 hurma. Eldeki: 20, 16, 60. Yalnız hurma eksiktir: 70 − 60 = 10.", sonuc="10 hurma eksiktir; amaç hac sevincini komşularla paylaşmaktır.",
  uyaran="belge", gorsel_islev="Eldeki hediye sayıları yalnız kâğıttadır.",
  g=lambda y: svgyaz(y, form("ELİMDEKİ HEDİYELER", [("Zemzem:", "20 küçük şişe"), ("Tespih:", "16 tane"), ("Hurma:", "60 tane")], sol=110))),
47: on("Dinî değerlerden beslenen gelenekler, koşullar değişse de kuşaktan kuşağa aktarılarak yaşar.", "Yolculuk uçakla birkaç saate inmiş; helalleşme, karşılama ve zemzem ikramı sürüyor.", "Haber kültürel sürekliliği gösterir.",
  **sec("C", "Yolculuk değişse de hacla ilgili geleneklerin sürdüğünü", [("Kısa süren yolculuklarda helalleşmeye gerek kalmadığını", "Sürenin kısalmasından geleneğin bittiği sonucunu çıkarır; haber tersini söyler."), ("Hac geleneklerinin uçak yolculuğuyla birlikte başladığını", "İki bilginin aynı haberde geçmesini neden–sonuç ilişkisi sanır."), ("Geleneklerin yolculuğun güçlüğünü azaltmak için doğduğunu", "Karşılama ve ikramı ulaşım hizmeti sanır; haberde böyle bir amaç yoktur.")])),
48: on("Kabir ziyareti, bayramda vefat etmiş yakınları anma ve onlara dua etme geleneğidir; yüzde, bölümün bütüne oranının 100 katıdır.", "Kabir ziyaretini 8 öğrenci seçmiştir, toplam 40 öğrenci vardır: 8 ÷ 40 = 0,20.", "Bu geleneği öğrencilerin %20'si seçmiştir.",
  kok="Okul gazetesi için anket yapan Defne, 40 öğrenciye “En sevdiğin bayram geleneği hangisidir?” diye sormuş ve yanıtları bir grafikte göstermiştir. Haberinde, vefat etmiş yakınların anıldığı geleneğe ayrı bir bölüm ayıracaktır.\n\n**Defne'nin ayrı bölüm ayıracağı geleneği öğrencilerin yüzde kaçı seçmiştir?**",
  **sec("B", "20", [("10", "Küslerin barışmasını seçer (4 ÷ 40); bu gelenek yaşayanların arasını düzeltir."), ("25", "Şeker ikramını seçer (10 ÷ 40); bu gelenek gelen misafirler içindir."), ("45", "Büyükleri ziyareti seçer (18 ÷ 40); bu ziyaret hayattaki büyüklere yapılır.")])),
49: yen("KG3", "yapı envanteri", "6 ve 25 ile aynı süsleme olayı ve aynı öncüller",
  "Bir ilin kültür müdürlüğü, eski hac yolu üzerindeki üç yapının bilgilerini tabloya yazmıştır.\nI. Yapıların hepsi yolculara hizmet etmek için yapılmıştır.\nII. Yapıların hepsi bugün de ilk yapılış amacıyla kullanılmaktadır.\nIII. Hac yolculuğu, farklı yüzyıllarda yeni yapıların inşa edilmesine vesile olmuştur.\n\n**Tabloya göre ifadelerin hangileri doğrudur?**",
  sec("C", "I ve III", [("Yalnız I", "Yapılış amaçlarını okur, yüzyıl sütununu III. ifadeyle ilişkilendirmez."), ("I ve II", "Çeşmenin hâlâ kullanılmasını bütün yapılara geneller."), ("II ve III", "'İlk yapılış amacı' ile 'bugünkü kullanım' sütununu karşılaştırmaz, I'i de doğrulamaz.")]),
  "'Hepsi' diyen ifade her satırda ayrı ayrı doğrulanır; tek karşı örnek ifadeyi yanlış yapar.", "Amaç: konaklama, su, ulaşım (I doğru). Han kültür merkezi, istasyon müze olmuş (II yanlış). 13., 17. ve 20. yüzyıl (III doğru).", "Doğru ifadeler I ve III'tür.",
  uyaran="tablo", gorsel_islev="Yapıların amacı, yüzyılı ve bugünkü kullanımı yalnız tablodadır.",
  g=lambda y: svgyaz(y, tablo("Hac yolu üzerindeki yapılar", ["Yapı", "Yüzyıl", "Yapılış amacı", "Bugün"], [["Taş Han", "13.", "Hacı ve tüccarların konaklaması", "Kültür merkezi"], ["Yolcu Çeşmesi", "17.", "Hac kervanlarına su sağlanması", "Çeşme"], ["Eski İstasyon", "20.", "Hacıların trenle taşınması", "Müze"]], [.24, .13, .37, .26]))),
50: on("Hac yolculuğunu anlatan mektup, günlük ve seyahatnameler haccın yazılı kültürümüze yansımasıdır.", "Belge, 1890'da yoldan yazılmış bir mektuptur; yolculuğu yazıyla anlatır.", "Mektup yazılı kültür ve edebiyat alanına girer.",
  **sec("A", "Yazılı kültür ve edebiyat", [("Mimari ve süsleme sanatı", "Mektupta kervansaray adının geçmesine takılır; belgenin türüne bakmaz."), ("Ticaret ve ulaşım araçları", "Mektuptaki yol bilgisini alan sanır; yansıma yazının kendisidir."), ("Mutfak ve sofra gelenekleri", "Hac kültürünün ikram yönünü düşünür; mektupta yemek anlatılmaz.")]),
  uyaran="belge", gorsel_islev="Mektubun içeriği yalnız belgededir.",
  g=lambda y: svgyaz(y, defter("Hac yolundan mektup · 1890", ["Tebük'ten selam ederim. Kervanımız Şam'dan yola çıktı, dün buraya vardı.", "Yolda gördüğüm çarşıları, kervansarayları size bir bir yazıyorum.", "Mekke'ye varınca hepinize dua edeceğim. Ellerinizden öperim.", "Hacı Mustafa"]))),
}
O = {
1: dict(karar="onar", kurgu="KG12", istem="A 13th century Anatolian stone caravanserai standing alone on a wide dry plain at sunset, seen from a slightly raised front corner. A tall carved stone portal in the middle of the front wall, thick walls with round corner towers, an open courtyard visible behind the portal with a small raised prayer room on arches in its centre and a row of arched rooms around it. A dirt road leads to the portal and continues towards low hills. No people, no animals, no vehicles, no writing. Leave empty sky at the top.",
  parts=[
  ("Yapının adını ve hacılar için gördüğü işi yazınız.", "Kervansaray; hacıların geceleri güvenle konaklamasını ve dinlenmesini sağlar.", 3, (1, "Yalnız adını ya da yalnız işlevini yazan cevap 1 puan alır.")),
  ("Kervansarayların birbirine yaklaşık bir günlük uzaklıkta yapılmasının nedenini açıklayınız.", "Kervanlar bir günde sınırlı yol alabildiği için her akşam güvenli bir konaklama yerine ulaşsınlar diye.", 3, (1, "“Yakın olsun diye” yazıp günlük yol ile gecelemeyi ilişkilendirmeyen cevap 1 puan alır.")),
  ("Hac yolundaki yolculara yardım için bugün yapılabilecek bir hayır eseri öneriniz ve yararını yazınız.", "Örneğin ücretsiz su ve gölgelik istasyonu; sıcakta yolcuların su içip dinlenmesini sağlar.", 3, (2, "Eseri önerip yararını yazmayan cevap 2 puan alır."))]),
2: dict(karar="yenile", kurgu="KG9", baglam_alani="gözlem planı", neden="T11 ve O10 ile aynı altı kart",
  kok="Nehir, Kurban Bayramı'nda dayısının köyünde “Bayram gelenekleri insanları nasıl bir araya getiriyor?” konusunu gözlemleyecektir. Hazırladığı planda üç yer ve saat vardır.",
  parts=[
  ("Plandaki yerlerden birini seçip orada gözlemlenebilecek bir geleneği yazınız.", "Cami avlusu: namazdan sonra topluca bayramlaşma. Mezarlık: kabir ziyareti ve dua. Köy odası: ortak bayram yemeği.", 2, (1, "Yalnız “bayramlaşma” gibi geleneği yazıp yer seçmeyen cevap 1 puan alır.")),
  ("Nehir'in bu gelenek hakkında bir köylüye sorabileceği, konuya uygun bir soru yazınız.", "“Bu yemeğe kimler katılır, küs olanlar da gelir mi?” gibi insanların bir araya gelmesini araştıran bir soru.", 3, (1, "Gelenekle ilgili ama insanların bir araya gelmesini araştırmayan soru 1 puan alır.")),
  ("“Köy odası yemeği dinin emridir.” diyen birinin düşüncesini değerlendiriniz.", "Doğru değildir; toplu yemek kültürel bir gelenektir, dinin emri değildir. Ama paylaşma ve kardeşlik gibi dinî değerlerden beslenir.", 4, (2, "Yalnız “emir değildir, gelenektir” yazıp dinî değerlerle ilişkisini kurmayan cevap 2 puan alır."))],
  uyaran="belge", gorsel_islev="Gözlem yerleri ve saatleri yalnız plandadır.",
  g=lambda y: svgyaz(y, cizelge("Nehir'in gözlem planı · Bayramın 1. günü", [("07.00", "Cami avlusu, bayram namazından çıkış"), ("09.00", "Köy mezarlığı"), ("12.30", "Köy odası, her evden getirilen yemekler")]))),
3: dict(karar="yenile", kurgu="KG15", baglam_alani="hac yolculuğunun süresi", neden="dört kavramın tanımını art arda yazdıran ezber soru",
  kok="Şam'dan Medine'ye giden hacı adaylarının yolculuğu üç dönem için tabloda karşılaştırılmıştır.",
  parts=[
  ("Demiryolunun yolculuğu kervana göre kaç gün kısalttığını hesaplayınız.", "40 − 5 = 35 gün.", 2, (1, "40 ve 5 değerlerini seçip farkı yanlış bulan cevap 1 puan alır.")),
  ("Kervan döneminde hac yolunda kervansaray ve çeşme yapılmasına neden daha çok gerek duyulduğunu tablodaki bilgiyle açıklayınız.", "Yolculuk 40 gün sürdüğü için hacılar yolda birçok gece konaklamak, su ve yiyecek bulmak zorundaydı.", 3, (1, "“Yol uzundu” yazıp konaklama ya da su ihtiyacıyla bağ kurmayan cevap 1 puan alır.")),
  ("Yolculuk kısaldığı hâlde hacıların helalleşerek uğurlanmasının neden sürdüğünü yazınız.", "Helalleşme yolun uzunluğuyla değil, hacca kul hakkından arınarak gitme isteğiyle ve komşuluk bağıyla ilgilidir.", 4, (2, "“Gelenek olduğu için” yazıp geleneğin anlamını açıklamayan cevap 2 puan alır."))],
  uyaran="tablo", gorsel_islev="Araç, süre ve konaklama bilgisi yalnız tablodadır.",
  g=lambda y: svgyaz(y, tablo("Şam – Medine yolculuğu", ["Dönem", "Araç", "Yaklaşık süre", "Geceleme"], [["1800'ler", "Deve kervanı", "40 gün", "Kervansaray, çadır"], ["1908 sonrası", "Hicaz Demiryolu", "5 gün", "Tren, istasyon"], ["Bugün", "Uçak", "2 saat", "Gerekmez"]], [.23, .27, .22, .28]))),
4: dict(karar="onar", kurgu="KG3", parts=[
  ("Numaralı hediyelerin adlarını yazınız.", "1 zemzem, 2 hurma, 3 tespih, 4 seccade.", 4, (2, "Hediyelerden iki ya da üçünü doğru yazan cevap 2, birini yazan cevap 1 puan alır.")),
  ("Bu hediyelerden birini seçerek hacla ya da ibadetle bağını açıklayınız.", "Zemzem: Mescid-i Haram'daki kuyudan getirilir. Seccade: Namaz kılarken kullanılır vb.", 2, (1, "Hediyeyi seçip yalnız “kutsaldır” yazan cevap 1 puan alır.")),
  ("Hatice Teyze hediyelerini postayla göndermek yerine komşularını evine çağırmıştır. Bunun komşuluk ilişkilerine katkısını yazınız.", "Komşular bir araya gelir, hac anılarını dinler, birlikte dua eder; aralarındaki bağ güçlenir.", 3, (1, "“İyi olur” gibi genel bir yargı yazıp bir araya gelmenin sonucunu belirtmeyen cevap 1 puan alır."))]),
5: dict(karar="onar", kurgu="KG7", parts=[
  ("Atasözünün anlamını yazınız.", "Birbirine benzeyen, aynı şeyleri seven insanlar aynı yerde buluşur.", 3, (1, "“Hacılar Mekke'ye gider” gibi sözün yalnız gerçek anlamını yazan cevap 1 puan alır.")),
  ("“Kurban olmak” deyimini doğru anlamıyla bir cümlede kullanınız.", "“Dedem beni görünce ‘Kurban olurum sana!’ diye sarıldı.” gibi çok sevme anlamı taşıyan cümle.", 3, (1, "Deyimi hayvan kesmek anlamında kullanan ama kurallı cümle kuran cevap 1 puan alır.")),
  ("Hac ve kurbanla ilgili sözlerin günlük konuşmamıza girmesinin neyi gösterdiğini açıklayınız.", "Bu ibadetlerin toplum hayatında önemli yer tuttuğunu ve kültürümüzü, dilimizi etkilediğini gösterir.", 3, (1, "Yalnız “dinimizi gösterir” yazıp dil ve kültüre etkisini belirtmeyen cevap 1 puan alır."))]),
6: dict(karar="onar", kurgu="KG17", parts=[
  ("Hicaz Demiryolu'nun yapılış amacını yazınız.", "Hacıların yolculuğunu kısaltmak, kolaylaştırmak ve güvenli hâle getirmek.", 3, (1, "“Ulaşım için” yazıp hacılardan söz etmeyen cevap 1 puan alır.")),
  ("Dünyanın farklı yerlerinden bağış gelmesinin Müslümanlar arasındaki ilişki hakkında neyi gösterdiğini açıklayınız.", "Farklı ülkelerde yaşasalar da hac için ortak bir amaçta birleştiklerini ve dayanıştıklarını gösterir.", 3, (1, "“Yardımsever olduklarını” yazıp ortak ibadetle bağ kurmayan cevap 1 puan alır.")),
  ("Demiryolu, hacıların yanında yol üzerindeki şehirleri de etkilemiştir. Bu etkiye bir örnek yazınız.", "Şehirlere daha çok yolcu gelmesi ticareti canlandırmış, haberleşme ve ulaşım kolaylaşmıştır vb.", 3, (1, "“Şehirler gelişti” yazıp nasıl geliştiğine örnek vermeyen cevap 1 puan alır."))]),
7: dict(karar="onar", kurgu="KG2", istem="The front of a two-storey village house at dusk, prepared to welcome a pilgrim home. The wooden front door is framed with a string of warm yellow light bulbs and green branches, small green and white plain flags hang above the door, a red carpet lies on the steps. Beside the door there is a table with a glass water jug, small glasses and a plate of dates. No people, no animals, no writing on the flags or door.",
  parts=[
  ("Hacca gideni uğurlama ve hacdan döneni karşılama geleneklerine ikişer örnek yazınız.", "Uğurlama: helalleşme, dua ile yolcu etme. Karşılama: kapıyı süsleme, ziyarete gidip tebrik etme.", 4, (2, "Örneklerden iki ya da üçünü yazan cevap 2, birini yazan cevap 1 puan alır.")),
  ("Kapıyı süslemenin dinî bir zorunluluk olup olmadığını gerekçesiyle yazınız.", "Zorunluluk değildir; haccın şartları arasında yoktur, hacca verilen değeri gösteren bir gelenektir.", 3, (1, "“Zorunlu değildir” yazıp gerekçe göstermeyen cevap 1 puan alır.")),
  ("Ailenin çok pahalı süslemeler için borçlandığını düşününüz. Bu durumun geleneğin amacına uygun olup olmadığını yazınız.", "Uygun değildir; amaç sevinci ve saygıyı paylaşmaktır, gösteriş ve borçlanma bu amacı gölgeler.", 3, (1, "“Uygun değildir” deyip geleneğin amacına değinmeyen cevap 1 puan alır."))]),
8: dict(karar="onar", kurgu="KG3", parts=[
  ("Bir önceki yıla göre bağışlanan deri sayısının azaldığı yılı ve azalma miktarını yazınız.", "2024 yılında 150 − 135 = 15 deri azalmıştır.", 2, (1, "Yalnız yılı ya da yalnız azalma miktarını doğru yazan cevap 1 puan alır.")),
  ("Kurumun 2025'te verebildiği burs miktarını hesaplayınız.", "180 · 250 = 45.000 TL.", 2, (1, "180 · 250 işlemini kurup sonucu yanlış bulan cevap 1 puan alır.")),
  ("Bu kayıtlardan yararlanarak insanları deri bağışına çağıran iki cümlelik bir duyuru yazınız. Duyuruda grafikten bir sayı kullanınız.", "“2025'te bağışladığınız 180 deri öğrencilere burs oldu. Bu bayram da derinizi bağışlayın, bir öğrencinin yanında olun.”", 4, (2, "Çağrı yapıp grafikten sayı kullanmayan ya da sayıyı yazıp bağışın yararını belirtmeyen cevap 2 puan alır."))]),
9: dict(karar="onar", kurgu="KG3", parts=[
  ("Surre Alayı'nın iki amacını yazınız.", "Mekke ve Medine halkına para ve hediye ulaştırmak; hac kafilesinin yolda güvenliğini sağlamak.", 4, (2, "Amaçlardan yalnız birini yazan cevap 2 puan alır.")),
  ("Alayın sessizce değil törenle uğurlanmasının toplum üzerindeki etkisini açıklayınız.", "Halk hac sevincine ortak olur, kutsal beldelere bağlılığını gösterir; hacca verilen önem herkesçe hissedilir.", 3, (1, "“Önemli olduğu için” yazıp halka etkisini belirtmeyen cevap 1 puan alır.")),
  ("Bugün hacıların toplu dualarla uğurlanması ile Surre Alayı arasındaki bir benzerliği yazınız.", "İkisinde de topluluk hacıları birlikte uğurlar, dua eder ve hac sevincini paylaşır.", 2, (1, "Benzerlik yerine yalnız bugünkü uğurlamayı anlatan cevap 1 puan alır."))]),
10: dict(karar="yenile", kurgu="KG5", baglam_alani="yurt dışındaki aile", neden="O2 ve T14 ile aynı simgeleri adlandırma",
  kok="Almanya'da yaşayan Elçin, Türkiye'deki arkadaşına Kurban Bayramı'nı nasıl geçirdiklerini yazmıştır.",
  parts=[
  ("Elçin'in ailesinin sürdürdüğü iki bayram geleneğini mesajdan bulup yazınız.", "Sabah bayram namazına gitmek ve büyükleri (görüntülü de olsa) arayıp bayramlaşmak; komşulara tatlı ikram etmek de kabul edilir.", 2, (1, "Geleneklerden yalnız birini yazan cevap 1 puan alır.")),
  ("Ailenin kurbanını Türkiye'de vekâletle kestirmesinin gelenek açısından ne kazandırdığını, ne kaybettirdiğini yazınız.", "Kazanç: Kurban eti memleketteki ihtiyaç sahiplerine ulaşır, ibadet yerine gelir. Kayıp: Aile kesim ve dağıtım heyecanını birlikte yaşayamaz.", 4, (2, "Yalnız kazancı ya da yalnız kaybı yazan cevap 2 puan alır.")),
  ("Elçin'in küçük kardeşine bayram kültürünü tanıtması için evde yapabileceği bir etkinlik öneriniz ve nedenini yazınız.", "Bayram sofrasını birlikte hazırlayıp geleneklerin anlamını anlatabilir; çünkü gelenekler yaşanarak öğrenilir.", 3, (2, "Uygun bir etkinlik önerip nedenini yazmayan cevap 2 puan alır."))],
  uyaran="belge", gorsel_islev="Ailenin bayram günü yalnız mesajlardadır.",
  g=lambda y: svgyaz(y, C.sohbet([("Elçin", "Bayramın mübarek olsun! Sabah babamla bayram namazına gittik.", "sol"), ("Ceren", "Sizin de! Kurbanınızı orada mı kestirdiniz?", "sag"), ("Elçin", "Hayır, dernek bizim adımıza Sivas'ta kestirdi. Biz de Alman komşularımıza baklava götürdük.", "sol"), ("Elçin", "Birazdan dedemi görüntülü arayıp elini öper gibi yapacağım!", "sol")], "Bayram sabahı"))),
11: dict(karar="onar", kurgu="KG4", parts=[
  ("Öğrencinin iki cümlesindeki ortak yanılgıyı açıklayınız.", "Kına yakma ve kapı süsleme birer gelenektir; öğrenci bunları ibadetin geçerlilik şartı sanmıştır.", 4, (2, "“İkisi de yanlış” deyip gelenek–şart ayrımını yazmayan cevap 2 puan alır.")),
  ("Kurbanla ilgili bir dinî hüküm ve bir gelenek yazarak ikisinin farkını gösteriniz.", "Hüküm: Kurbanın bayram günlerinde kesilmesi. Gelenek: Kurbanlığa kurdele takılması. Hüküm yerine gelmezse kurban olmaz, gelenek yapılmasa da olur.", 4, (2, "Doğru iki örnek yazıp aralarındaki farkı açıklamayan cevap 2 puan alır.")),
  ("“Şart değilse bu gelenekleri bırakalım.” diyen birine cevap yazınız.", "Şart olmasalar da ibadete duyulan saygıyı ve sevinci gösterir, insanları birbirine yaklaştırır; dine aykırı olmadıkça yaşatılabilir.", 3, (1, "“Bırakmayalım” yazıp geleneğin yararını belirtmeyen cevap 1 puan alır."))]),
12: dict(karar="onar", kurgu="KG2", parts=[
  ("Geçmişteki ve bugünkü hac yolculuğu arasında iki fark yazınız.", "Ulaşım aracı (kervan – uçak) ve süre (aylar – saatler); konaklama farkı da kabul edilir.", 4, (2, "Farklardan yalnız birini iki dönemi karşılaştırarak yazan cevap 2 puan alır.")),
  ("Yolculuk kısaldığı hâlde uğurlama ve karşılamanın sürmesinin nedenini açıklayınız.", "Gelenekler yolun uzunluğundan değil hacca duyulan saygıdan ve yakınlık duygusundan beslenir, kuşaktan kuşağa aktarılır.", 3, (1, "“Alışkanlık” yazıp hacca verilen değerle bağ kurmayan cevap 1 puan alır.")),
  ("Elli yıl sonra değişebilecek ve değişmeyecek birer hac geleneğini tahmin ediniz, nedenini yazınız.", "Değişebilir: Tebrik ziyaretlerinin bir bölümü çevrim içi yapılabilir. Değişmez: Helalleşme; çünkü hak ve gönül almayla ilgilidir.", 4, (2, "Tahminlerden yalnız birini nedeniyle yazan ya da ikisini nedensiz yazan cevap 2 puan alır."))]),
13: dict(karar="onar", kurgu="KG8", parts=[
  ("Emre'nin bayram kültürümüze uygun davranışını gerekçesiyle yazınız.", "Yanına gidip bayramını kutlamalıdır; bayramlar dargınlıkların bittiği günlerdir.", 4, (2, "Uygun davranışı yazıp bayramla ilgili gerekçe göstermeyen cevap 2 puan alır.")),
  ("Emre'nin Can'a söyleyebileceği, onu suçlamayan iki cümle yazınız.", "“Bayramın mübarek olsun Can. Seninle yine arkadaş olmak istiyorum.”", 3, (1, "Yalnız bayram kutlaması yazan ya da Can'ı suçlayan bir ifade içeren cevap 1 puan alır.")),
  ("Bir bayramda yalnız iki kişinin barışmasının sınıfın geri kalanını nasıl etkileyebileceğini açıklayınız.", "Arkadaşları taraf tutmak zorunda kalmaz, sınıftaki gerginlik azalır, birlikte iş yapmak kolaylaşır.", 3, (1, "“İyi olur” gibi genel bir yargı yazıp sınıfa etkisini belirtmeyen cevap 1 puan alır."))]),
14: dict(karar="onar", kurgu="KG12", parts=[
  ("Bu mektupların bugünkü araştırmacılar için değerini açıklayınız.", "Dönemin yol koşullarını, konaklama yerlerini ve insanların duygularını yaşayanların ağzından anlatır.", 3, (1, "“Eski oldukları için” yazıp hangi bilgiyi verdiklerini belirtmeyen cevap 1 puan alır.")),
  ("Yüz elli yıl önce hacca giden biri gibi ailenize üç cümlelik bir mektup yazınız. Mektupta yolculuğun bir zorluğuna ve bir dileğinize yer veriniz.", "“Kırk gündür yoldayız, su bulmak güç oluyor. Bu gece bir kervansarayda dinleniyoruz. Hakkınızı helal edin, dualarınızı bekliyorum.”", 5, (3, "Yalnız zorluğu ya da yalnız dileği içeren mektup 3 puan alır.")),
  ("Bugün hacıların attığı kısa mesajların ileride böyle bir belge olup olamayacağını gerekçesiyle yazınız.", "Saklanırsa olabilir; çünkü onlar da dönemin yolculuğunu ve duygularını gösterir. (Kısa oldukları ya da silindikleri için güçlüğü belirten cevap da kabul edilir.)", 3, (1, "“Olur” ya da “olmaz” deyip gerekçe yazmayan cevap 1 puan alır."))]),
15: dict(karar="onar", kurgu="KG8", parts=[
  ("Bu hafta için Kurban Bayramı geleneklerini tanıtan iki etkinlik öneriniz.", "Eski bayram fotoğrafları sergisi; büyüklerle bayram söyleşisi vb.", 4, (2, "Etkinliklerden yalnız birini bir bayram geleneğiyle ilişkilendiren cevap 2 puan alır.")),
  ("Etkinliklerinizden birinin hangi geleneği, nasıl yaşatacağını açıklayınız.", "Söyleşide büyükler bayramlaşmayı anlatır; öğrenciler onları dinleyerek büyüklere saygı ve ziyaret geleneğini öğrenir.", 3, (1, "Geleneğin adını yazıp nasıl yaşatılacağını açıklamayan cevap 1 puan alır.")),
  ("Okulda bu bayramı kutlamayan öğrenciler de bulunduğunu düşünerek etkinliğe herkesin katılabilmesi için bir öneri yazınız.", "Her öğrencinin kendi ailesindeki bayram ya da kutlama sofrasını tanıtabileceği bir köşe açılabilir; katılım gönüllü olur.", 3, (1, "“Herkes katılsın” yazıp bunun nasıl sağlanacağını belirtmeyen cevap 1 puan alır."))]),
}
