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
# ---- Din 7 · 7.2.4 Kâfirûn suresi ve anlamı ----
BT = []
BO = []
ML = [x.strip("“”").replace("De ki: “", "De ki: ") for x in AYET.KAF_ML]
OK = AYET.KAF_OK
T = {
1: on("Kâfirûn, Mushaf'ta 109. sıradaki altı ayetlik Mekkî suredir; müşriklerin ortak ibadet teklifi üzerine inmiştir.", "Formda 6 ayet, Mekke, 109. sıra ve ortak ibadet teklifi yazılı.", "Bilgilerin hepsi Kâfirûn suresine aittir.",
  dict(A="Mekkî olmasına bakar; Tekâsür mal ve çoklukla övünmeyi konu alır, 102. suredir.", B="Altı ayetli başka bir sureyi seçer; Nâs 114. suredir ve sığınmayı anlatır.", C="Tevhid konusunu ortak görür; İhlas dört ayettir ve 112. suredir.")),
2: yen("KG3", "sözcük sayımı", "19, 26, 34 ve 46 ile aynı 'kaç ayettir' okuması",
  "Bir öğrenci, Kâfirûn suresinin mealinde aynı kökten gelen sözcüklerin kaçar kez geçtiğini saymış ve sonucu grafiğe aktarmıştır.\n\n**Grafikte en çok geçen sözcük ailesi, surenin en çok hangi konu üzerinde durduğunu gösterir?**",
  sec("D", "Kime ibadet edilip edilmeyeceği", [("Hangi dinin daha kalabalık olduğu", "'Din' sözcüğünü görür; bu aile 2 kez geçer ve sayıdan söz edilmez."), ("İnkâr edenlerin nasıl cezalandırılacağı", "Surenin adına bakar, mealde ceza bildiren bir sözcük olmadığını görmez."), ("İnsanların birbirine nasıl yardım edeceği", "'Kulluk' sözcüğünü insana hizmet diye anlar; burada ibadet anlamındadır.")]),
  "Bir metinde en çok yinelenen sözcük ana konunun ipucudur; kulluk, ibadet etmek demektir.", "Kulluk ailesi 8, din ailesi 2, kâfir sözcüğü 1 kez geçiyor.", "Sure en çok, kime kulluk edileceği üzerinde durur.",
  uyaran="grafik", gorsel_islev="Sözcüklerin kaç kez geçtiği yalnız grafiktedir.",
  g=lambda y: svgyaz(y, C.sutun(["kulluk (etmek)", "din (dininiz, dinim)", "kâfir(ler)"], {"a": [8, 2, 1]}, "Geçiş sayısı", ymax=10, adim=2, H=240))),
3: on("Surede 3. ve 5. ayetler aynı sözlerle, 2. ve 4. ayetler benzer sözlerle tekrar edilir.", "Defterde 3. ve 5. satırın ikisi de 'Siz de benim kulluk ettiğime kulluk edecek değilsiniz.' diyor.", "Aynı olan meal 3. ve 5. ayetlerindir.",
  dict(A="Son ayeti seçer; bu ifade defterde yalnız 6. satırda geçer.", C="Surenin başlangıcını tekrar sanır; bu seslenme yalnız 1. ayettedir.", D="2. ve 4. ayetlerin benzerliğini aynılık sayar: biri 'etmem', öteki 'edecek değilim' der.")),
4: on("Kâfirûn suresinin son ayeti herkesin dininin kendine ait olduğunu bildirir; bu, saygıyla birlikte yaşamanın temelidir.", "Afişte inanca saygı, zorlamama ve iyi kötü günde dayanışma maddeleri var.", "Ortak vurgu, inanca saygı duyarak barış içinde yaşamaktır.",
  **sec("C", "Herkesin inancına saygı duyup birlikte yaşamayı", [("Farklı inançların ortak bir inançta birleştirilmesini", "Birlikte yaşamayı inançları birleştirmek sanır; ayet dinleri ayrı tutar."), ("Komşuların inançlarını birbirinden gizlemesini", "Zorlamamayı inancı saklamak diye anlar; afişte böyle bir istek yoktur."), ("Farklı inançtaki komşularla ilişkinin azaltılmasını", "'Sizin dininiz size' sözünü uzaklaşmak sanır; afiş dayanışma istiyor.")])),
5: on("Tevhid, yalnız Allah'a kulluk etmektir; ibadet sırayla ya da paylaşılarak başka varlıklara yöneltilemez.", "Tabloda teklifin 1. ve 2. yılının karşısında da çarpı var: iki kısım da reddedilmiştir.", "Çarpılar, tevhidden ödün verilmediğini gösterir.",
  **sec("D", "Tevhidden ödün verilmeyeceği için teklifin reddedildiğini", [("Yalnız birinci yıla ait isteğin kabul edilmediğini", "İlk satırdaki çarpıyı görür, ikinci satırı okumaz."), ("İki tarafın anlaşamayıp teklifi sonraya bıraktığını", "Çarpıyı erteleme işareti sanır; sure kesin bir ret bildirir."), ("Müşriklerin kendi tekliflerinden vazgeçtiğini", "Reddeden tarafı karıştırır; cevap Peygamberimize inen sureyle verilmiştir.")])),
6: yen("KG4", "ezber uygulaması", "18, 31 ve 40 ile aynı eşleştirme biçimi",
  "Bir ezber uygulaması, okunan ayetleri duydukça sırayla ekrana yazmaktadır. Poyraz, Kâfirûn suresini ezberden okuduğunda ekrana yalnız dört ayet yazılmış, uygulama “2 ayet atlandı” uyarısı vermiştir.\n\n**Poyraz hangi ayetleri atlamıştır?**",
  sec("C", "4 ve 6", [("2 ve 4", "Ekrandaki ikinci satırı 4. ayet sanır, son ayetin eksik olduğunu görmez."), ("3 ve 5", "Aynı okunan iki satırı uygulamanın hatası sanır; oysa 3. ve 5. ayetlerin okunuşu aynıdır."), ("5 ve 6", "Dördüncü satırı 4. ayet sayar; 4. ayet 'Ve lâ ene âbidün' diye başlar.")]),
  "Sure altı ayettir; 3. ve 5. ayetlerin okunuşu aynıdır. Ekrandakiler sırasına yerleştirilince boş kalan yerler bulunur.", "Ekranda 1, 2, 3 ve 5. ayetler var. 'Ve lâ ene âbidün mâ abedtüm' (4) ile 'Leküm dînüküm veliye dîn' (6) yok.", "Atlananlar 4. ve 6. ayetlerdir.",
  uyaran="belge", gorsel_islev="Okunan ayetler yalnız uygulama ekranındadır.",
  g=lambda y: svgyaz(y, C.sohbet([("okunan ayet", OK[0], "sol"), ("okunan ayet", OK[1], "sol"), ("okunan ayet", OK[2], "sol"), ("okunan ayet", OK[4], "sol"), ("UYARI", "Kâfirûn suresinden 2 ayet atlandı.", "sag")], "Ezber Yardımcısı"))),
7: yen("KG9", "okul kütüphanesi", "32 ve 33 ile aynı ezber planı hesabı",
  "Kâfirûn suresinin mealini okuyan Rüya'nın aklına “Bu sözler kime, hangi olaydan sonra söylendi?” sorusu takılmıştır. Kütüphanede surenin geçtiği dört kaynak vardır.\n\n**Rüya sorusunun cevabını hangi kaynakta aramalıdır?**",
  sec("A", "Ayetlerin iniş sebebini anlatan bir tefsirde", [("Harflerin okunuş kurallarını anlatan bir tecvit kitabında", "Okuma kuralını anlam bilgisi sanır; tecvit olayları anlatmaz."), ("Surelerin sayfa ve cüz numaralarını veren bir dizinde", "Surenin yerini bulmayı, indiği ortamı öğrenmekle karıştırır."), ("Mealdeki sözcükleri alfabe sırasıyla veren bir sözlükte", "Sözcük anlamı öğrenince olayın da öğrenileceğini sanır.")]),
  "Bir ayetin hangi olay üzerine indiğine iniş (nüzul) sebebi denir; tefsirler ayeti bu bilgiyle açıklar.", "Rüya'nın sorusu kişi ve olayla ilgilidir: müşriklerin ortak ibadet teklifi.", "Aranan bilgi tefsirde bulunur."),
8: on("Sure, baskı ve teklifler karşısında tevhid inancından ayrılmamayı öğretir.", "Çınarın dalları sallanıyor ama gövdesi yerinden oynamıyor; gölgesinde herkes dinlenebiliyor.", "Benzetme, insanlara iyilikle davranırken inançta sağlam kalmayı anlatır.",
  gorsel_bekleyen=None, **sec("D", "İnançta sağlam durup insanlara iyi davranmayı", [("Zor zamanlarda inancını koşullara göre değiştirmeyi", "Dalların sallanmasına bakar, gövdenin yerinden oynamadığını atlar."), ("Baskı yapanlara aynı sertlikte karşılık vermeyi", "Fırtınayı kavga gibi yorumlar; çınar fırtınaya saldırmaz, yerinde durur."), ("Zarar görmemek için insanlardan uzak yaşamayı", "Çınarın tek başına durmasına takılır, gölgesinde herkesin dinlendiğini görmez.")])),
9: yen("KG14", "sözcük ailesi çalışması", "35 ve 50 ile aynı hat levhası",
  "Türkçede kullandığımız bazı sözcükler Kâfirûn suresinde geçen sözcüklerle aynı aileden gelir. Dilek, böyle bir aileyi kartlara yazmış ve bu ailenin a-b-d seslerini surenin okunuşunda aramıştır.\n\n**Hangi ayette bu sözcük ailesinden bir sözcük <u>geçmez</u>?**",
  sec("D", OK[5], [(OK[1], "'a'büdü' ve 'ta'büdûn' sözcüklerindeki b-d seslerini fark etmez."), (OK[2], "'âbidûne' sözcüğünün karttaki 'âbid' ile aynı olduğunu görmez."), (OK[3], "'abedtüm' sonundaki eke takılır, baştaki a-b-d seslerini ayıramaz.")]),
  "Aynı kökten gelen sözcükler ortak sesler ve ortak bir anlam taşır: a-b-d, kulluk etmek.", "İlk üç seçenekte a'büdü, âbidûne, âbidün, abedtüm var; son ayette dîn ailesi geçer.", "Bu aile 6. ayette geçmez; o ayet dinden söz eder.",
  kok_tipi="olumsuz", uyaran="şema", gorsel_islev="Aranacak sözcük ailesi yalnız kartlardadır.",
  g=lambda y: svgyaz(y, C.kavram("a-b-d ailesi", [("ibadet", "kulluk etme"), ("âbid", "kulluk eden"), ("mabet", "ibadet edilen yer")]))),
10: on("Müslüman kendi inancını korur, başkasını inancından dolayı zorlamaz ve komşuluk hakkını gözetir.", "Komşular elma ve börek paylaşıyor; cuma namazına saygı gösterilip çay daveti namaz sonrasına konuyor.", "Uygun tutum, inancını koruyarak saygılı ve iyi geçinmektir.",
  **sec("B", "İnancını korumalı, komşusuna saygılı ve yardımsever davranmalıdır.", [("İkram kabul etmeli, ibadetinden söz edip komşusunu üzmemelidir.", "İnancını saklamayı saygı sanır; komşu zaten cuma namazını biliyor ve saygı duyuyor."), ("Dostluğu sürdürmek için komşusunun dinî törenlerine katılmalıdır.", "Komşuluk ile ortak ibadeti karıştırır; sure ibadette ortaklığı reddeder."), ("Komşusunu kendi dinine çağırana kadar ikramı ertelemelidir.", "İyiliği din değiştirme şartına bağlar; 'dinde zorlama yoktur' ilkesine uymaz.")])),
11: on("Rivayete göre Peygamberimiz sabah namazının sünnetinde Kâfirûn ve İhlas surelerini okurdu.", "Müslim'deki rivayette Kâfirûn'un yanında anılan sure İhlas'tır; ikisi de tevhidi anlatır.", "Birlikte okunan sure İhlas'tır.",
  dict(B="Kısa ve bilinen bir sure seçer; Fil suresi Kâbe'ye saldıran orduyu anlatır.", C="Kısalığına bakarak seçer; Kevser suresi namaz ve kurbanı anar.", D="Namazdan söz ettiği için Maûn'u düşünür; rivayette bu sure geçmez.")),
12: on("Surenin 2-5. ayetleri kullukta ortaklığı reddeder, 6. ayeti herkesin dininin kendine ait olduğunu bildirir.", "'Kulluk etmem', 'kulluk edecek değilim' ve 'Sizin dininiz size' ifadeleri birlikte okunur.", "Ana fikir tevhidde kararlılık ve inançta kişisel sorumluluktur.",
  kok="Kur'an kursunda hoca, Kâfirûn suresinin mealini öğrencilere okumuştur: “De ki: ‘Ey Kâfirler! Ben sizin kulluk ettiklerinize kulluk etmem. Siz de benim kulluk ettiğime kulluk edecek değilsiniz. Ben sizin kulluk ettiklerinize kulluk edecek değilim. Siz de benim kulluk ettiğime kulluk edecek değilsiniz. Sizin dininiz size, benim dinim de banadır.’” (Kâfirûn suresi, 1-6. ayetler)\n\n**Hocanın okuduğu surenin ana fikri aşağıdakilerden hangisidir?**",
  **sec("A", "Yalnız Allah'a kulluk edilir; herkesin inancı kendi sorumluluğundadır.", [("Farklı dinler arasında ortak bir ibadet yolu aranmalıdır.", "Surenin reddettiği teklifi surenin önerisi sanır."), ("İnanmayanlar ibadet etmeye çağrılmalı, kabul etmezse zorlanmalıdır.", "'Ey Kâfirler' seslenişini zorlama sanır, son ayeti hesaba katmaz."), ("İnancın doğruluğu, ona uyanların çokluğuyla ölçülmelidir.", "Mekke'de müşriklerin çok oluşunu düşünür; surede sayı ölçüsü yoktur.")])),
13: on("Sure, ibadetten ödün vermemeyi öğretir; bu, insanlarla kavga etmek anlamına gelmez.", "Arkadaşları iyi geçinmenin şartı olarak namazı bırakmayı istiyor; Selim iyi geçinmek istiyor.", "Namazını sürdürür, arkadaşlarına saygılı davranır.",
  **sec("B", "Namazını sürdürüp arkadaşlarına saygılı davranmak", [("Kampta namazı bırakıp eve dönünce yeniden başlamak", "Geçici bir ödünü zararsız sanır; müşriklerin 'bir yıllık' teklifine benzer."), ("Namazını kılıp alay eden arkadaşlarıyla küsmek", "İnancını korur, surenin son ayetindeki birlikte yaşama anlamını atlar."), ("Arkadaşlarını da namaz kılmaya mecbur tutmak", "Baskıya baskıyla cevap verir; inanç zorla benimsetilmez.")])),
14: on("Surenin son ayeti herkesin dininin kendine ait olduğunu bildirir; bu inanç özgürlüğüdür.", "Tevhid ve kararlılık kutuları dolu; boş kutunun altında 'Herkesin dini kendine.' yazıyor.", "Boş kutuya inanç özgürlüğü yazılır.",
  **sec("B", "İnanç özgürlüğü", [("Dinde birlik", "'Herkes' sözcüğünden tek din anlamı çıkarır; ifade dinleri ayrı tutar."), ("Sabır", "Müslümanların baskı gördüğünü düşünür; kutudaki açıklama sabrı anlatmaz."), ("Ahiret inancı", "Sorumluluğu hesap günüyle bağlar; kutuda dünyadaki inanç tercihi anlatılıyor.")])),
15: yen("KG4", "ansiklopedi maddesi", "41 ve 44 ile aynı 'yanlış bilgi veren öğrenci' kalıbı",
  "Okulun çevrim içi ansiklopedisi için Kâfirûn suresi maddesi hazırlanmıştır. Editör öğretmen, metni yayımlamadan önce bir cümlenin düzeltilmesini istemiştir.\n\n**Düzeltilmesi gereken cümle hangisidir?**",
  sec("C", "3. cümle", [("1. cümle", "Surenin Medine'de indiğini sanır; teklifi yapanlar Mekkeli müşriklerdir."), ("2. cümle", "109. sırayı iniş sırasıyla karıştırır; bu, Mushaf'taki sıradır."), ("4. cümle", "Reddin sertliğini düşünür, son ayetin herkesin dinini kendine bıraktığını atlar.")]),
  "Kâfirûn suresi, müşriklerin 'bir yıl siz bizim ilahlarımıza, bir yıl biz sizin ilahınıza' teklifi üzerine inmiştir.", "3. cümle iniş sebebini hicret izni olarak veriyor; ötekiler surenin yeri, sırası ve son ayetiyle uyumlu.", "Düzeltilecek cümle 3. cümledir.",
  uyaran="belge", gorsel_islev="Maddenin cümleleri yalnız metin sayfasındadır.",
  g=lambda y: svgyaz(y, defter("KÂFİRÛN SURESİ · taslak", ["Mekke döneminde inen, altı ayetlik bir suredir.", "Mushaf'ta 109. sırada yer alır.", "Müslümanlara Medine'ye hicret izni vermek için inmiştir.", "Son ayeti, herkesin dininin kendine ait olduğunu bildirir."], True))),
16: on("Sure altı ayettir; ortak ibadet teklifini reddeder; son ayeti inanç özgürlüğünü vurgular.", "I. yargı D, II. yargı Y, III. yargı D: ağaçta D – Y – D yolu izlenir.", "Bu yol 3 numaralı çıkışa götürür.",
  dict(A="Teklifin kabul edildiğini sanır, üç yargıyı da doğru sayar: D – D – D.", C="Son ayetin inanç özgürlüğüyle ilgisini kuramaz: D – Y – Y.", D="Ayet sayısını yanlış bilir, ötekileri doğru değerlendirir: Y – Y – D.")),
17: on("Müşriklerin ortak ibadet teklifi üzerine Kâfirûn suresi inmiş, Peygamberimiz teklifi bu sureyle reddetmiştir.", "Boş basamak teklif ile ret arasındadır.", "Bu basamağa Kâfirûn suresinin inmesi yazılır.",
  **sec("D", "Kâfirûn suresi iner.", [("İhlas suresi iner.", "Tevhidi anlatan başka bir sureyi seçer; teklife cevap veren Kâfirûn'dur."), ("Müslümanlar Medine'ye hicret eder.", "Mekke dönemindeki teklifi hicretten sonraki olaylarla karıştırır."), ("Müşrikler Müslüman olur.", "Teklifi iman etme isteği sanır; sonraki basamakta teklif reddedilmektedir.")]),
  gorsel_islev="Boş basamağın yeri yalnız şemadadır.",
  g=lambda y: svgyaz(y, C.akis(["Müşrikler ortak ibadet teklifinde bulunur.", "?", "Peygamber Efendimiz teklifi reddeder.", "Müslümanlar tevhid inancına bağlı kalır."]))),
18: yen("KG15", "mini sözlükle anlam çıkarma", "6, 31 ve 40 ile aynı eşleştirme biçimi",
  "Kerem, ezberlediği bir ayetin anlamını tek tek sözcüklerden bulmaya çalışmaktadır. Hocası ona küçük bir sözlük kartı vermiştir. Kerem'in ezberlediği ayet şudur: “" + OK[3] + "”\n\n**Sözlük kartına göre bu ayetin meali aşağıdakilerden hangisidir?**",
  sec("D", ML[3], [(ML[0], "Surenin ilk ayetinin mealini seçer; ayette 'kul' ya da 'kâfirûn' sözcüğü yoktur."), (ML[4], "'Ene' (ben) sözcüğünü 'entüm' (siz) ile karıştırır, yapanı değiştirir."), (ML[5], "Son ayeti seçer; ayette 'dîn' ve 'leküm' sözcükleri geçmez.")]),
  "Sözcüklerin anlamı birleştirilince ayeti kimin söylediği ve neyi reddettiği anlaşılır.", "lâ: değil, ene: ben, âbid: kulluk eden, abedtüm: kulluk ettiniz.", "Ben + değil + kulluk eden → 'Ben sizin kulluk ettiklerinize kulluk edecek değilim.'",
  uyaran="tablo", gorsel_islev="Sözcüklerin anlamı yalnız sözlük kartındadır.",
  g=lambda y: svgyaz(y, tablo("Küçük sözlük", ["Sözcük", "Anlamı"], [["lâ", "değil, hayır"], ["ene", "ben"], ["entüm", "siz"], ["âbid", "kulluk eden"], ["abedtüm", "kulluk ettiniz"], ["leküm", "size, sizin"]], [.4, .6]))),
19: on("Felak ve Nâs sureleri Allah'a sığınmayı öğretir; Kâfirûn suresi müşriklerin ortak ibadet teklifine cevap olarak inmiştir.", "Felak + Nâs = 5 + 6 = 11 ayet; Kâfirûn = 6 ayet; 11 − 6 = 5.", "Fark 5 ayettir.",
  kok="Bir öğrenci, dört kısa surenin Mushaftaki sırasını ve ayet sayısını bir tabloya yazmıştır. Ezber planı yaparken Allah'a sığınmayı öğreten iki sureyi bir güne, müşriklerin ortak ibadet teklifine cevap olarak inen sureyi başka bir güne koyar.\n\n**Öğrencinin iki sureye ayırdığı günde, öteki güne göre kaç ayet fazla vardır?**",
  **sec("C", "5", [("3", "İhlas ile Felak'ı sığınma suresi sanır: 4 + 5 − 6 = 3."), ("4", "İhlas ile Nâs'ı sığınma suresi sanır: 4 + 6 − 6 = 4."), ("11", "Felak ile Nâs'ın ayetlerini toplar, Kâfirûn'un 6 ayetini çıkarmaz.")])),
20: on("Kâfirûn suresi altı ayettir; tevhidde ödün verilmeyeceğini ve herkesin dininin kendine ait olduğunu bildirir.", "2. ve 3. kart altı ayet diyor; yalnız 3. kartın konusu taviz vermemek.", "Kâfirûn'un kartı 3'tür.",
  dict(A="Felak suresini seçer; karanlık ve hasetten sığınma onun konusudur, beş ayettir.", B="Tevhid konusuna bakar; dört ayetlik kart İhlas suresinindir.", C="Yalnız altı ayete bakar; vesveseden sığınma Nâs suresinin konusudur.")),
21: yen("KG8", "okul takımı", "15 ve 41 ile aynı 'yanlış maddeyi bul' işi",
  "Okulun masa tenisi takımında farklı inançtan öğrenciler vardır. Final günü, Daniel'in ailesiyle katılacağı dinî bayrama rastlamıştır. Antrenör, kimsenin inancından vazgeçmek zorunda kalmamasını ve kimsenin takımdan dışlanmamasını istemektedir.\n\n**Antrenörün iki isteğini birden karşılayan karar hangisidir?**",
  sec("A", "Maçın başka bir güne alınması için rakip okulla görüşmek", [("Daniel'den bu yıl bayramına değil finale katılmasını istemek", "Dışlanmamayı sağlar ama öğrencinin inancından ödün vermesine yol açar."), ("Daniel'in yerine kalıcı olarak başka bir oyuncu almak", "Bayramına engel olmaz ama onu inancı yüzünden takımdan çıkarır."), ("Bütün takımı maç yerine Daniel'in törenine götürmek", "Birlikteliği korur sanır; öteki öğrencileri başka bir ibadete zorlar.")]),
  "Kâfirûn suresinin son ayeti herkesin inancını yaşayabilmesini gerektirir; saygı, kimseyi ödün vermeye ya da dışlanmaya zorlamaz.", "Tarih değişirse Daniel bayramını yaşar ve takımda kalır; öteki seçeneklerde bir istek karşılanmaz.", "İki ölçütü birden karşılayan karar maçın ertelenmesidir."),
22: yen("KG8", "nezaket mi ödün mü?", "47 ile aynı 'yol ayrımı' kalıbı, gerekçeleri bariz",
  "Kâfirûn suresini işleyen bir sınıf, “nezaket” ile “inançtan ödün verme” arasındaki farkı tartışmaktadır. Öğretmen, Müslüman kişilerin yaşadığı dört olayı kartlara yazmıştır.\n\n**Kartların hangilerinde kişi inancından ödün vermiştir?**",
  sec("D", "II ve IV", [("I ve II", "Başka dinden birine başsağlığı dilemeyi ödün sanır; bu, insani bir davranıştır."), ("I ve III", "Farklı inançtan kişiyle kurulan her ilişkiyi ödün sayar."), ("III ve IV", "Hasta komşuya yardımı onun inancını benimsemekle karıştırır.")]),
  "Ödün, kişinin kendi ibadetinden ya da inancından başkalarının isteğiyle vazgeçmesidir; komşuluk ve nezaket ödün değildir.", "II: ısrar üzerine orucunu bozuyor. IV: alay edilmemek için namazı bırakıyor. I ve III: komşuluk ve nezaket.", "Ödün verilen kartlar II ve IV'tür.",
  uyaran="belge", gorsel_islev="Dört olay yalnız kartlarda yazılıdır.",
  g=lambda y: svgyaz(y, C.kartlar([("I", "Farklı dinden komşusunun cenazesinden sonra ailesine başsağlığı diledi."), ("II", "Arkadaşları ısrar edince niyetli olduğu orucunu bozdu."), ("III", "Farklı dinden komşusu hastalanınca ona çorba götürdü."), ("IV", "Kendisiyle alay edilmesin diye namaz kılmayı bıraktı.")]))),
23: on("Kâfirûn, 'kâfir' sözcüğünün çoğuludur ve inkâr edenler anlamına gelir; sure bu adı ilk ayetinden alır.", "İlk ayet 'De ki: Ey Kâfirler!' diyerek inkâr edenlere seslenir.", "Sözcüğün anlamı 'inkâr edenler'dir.",
  dict(A="Sure adlarını karıştırır; sabah aydınlığı Felak sözcüğünün anlamıdır.", B="'Ey' seslenişini bütün insanlara yapılmış sanır; insanlar Nâs'ın anlamıdır.", D="Tevhid konusundan yola çıkar; samimiyet İhlas adının anlamıdır.")),
24: on("Kur'an'da bir ifadenin tekrarlanması o anlamı güçlendirir ve kesinleştirir.", "2 ile 4. ve 3 ile 5. ayetler ortak ibadeti iki kez reddediyor.", "Tekrarın amacı kararlılığı pekiştirmektir.",
  **sec("C", "Tevhiddeki kararlılığı güçlü biçimde vurgulamak", [("Teklifin iki yıl için de ayrı ayrı reddedildiğini saymak", "Tekrarı yıl hesabına bağlar; ayetler süre değil kesinlik bildirir."), ("Surenin altı ayete tamamlanmasını sağlamak", "Tekrarın anlamını değil ayet sayısını gerekçe gösterir."), ("Farklı kişilerin aynı sözü söylediğini göstermek", "Konuşanın değiştiğini sanır; 'De ki' buyruğuyla hepsini Peygamberimiz söyler.")])),
25: on("Mekke'de inen sure ortak ibadet teklifini reddeder; insanlara kötü davranmayı emretmez.", "I ve II sure bilgisiyle uyumlu. III, 'Sizin dininiz size, benim dinim de banadır.' ayetiyle çelişir.", "Doğru yargılar I ve II'dir.",
  dict(A="Mekke'de indiğini bilir, iniş sebebindeki teklifin reddini yargıya bağlamaz.", C="Reddetmeyi kötü davranmakla bir tutar, indiği yeri de karıştırır.", D="İnançtaki kesinliği insanlara kötü davranma emri sanar, III'ü doğru sayar.")),
26: yen("KG17", "meal okuma saati", "2 ve 46 ile aynı 'kaç ayettir' hesabı",
  "Meal okuma saatinde Ömer, Kâfirûn suresindeki şu ayeti okumuştur: “Ben sizin kulluk ettiklerinize kulluk etmem.” Arkadaşı ona “Buradaki ‘ben’ ve ‘siz’ kimdir?” diye sormuştur.\n\n**Surenin iniş sebebine göre bu sorunun cevabı hangisidir?**",
  sec("B", "Ben: Hz. Muhammed (sav), siz: Mekkeli müşrikler", [("Ben: Mekkeli müşrikler, siz: ilk Müslümanlar", "Teklifi yapan ile cevap vereni birbirinin yerine koyar."), ("Ben: Hz. Muhammed (sav), siz: Medineli Müslümanlar", "Konuşanı bulur, olayın hicretten önce Mekke'de geçtiğini unutur."), ("Ben: vahiy meleği Cebrail, siz: Mekkeli müşrikler", "Vahyi getireni konuşan sanır; 'De ki' buyruğu Peygamberimize yöneliktir.")]),
  "Sure, müşriklerin Peygamberimize yaptığı teklife cevaptır ve 'De ki' buyruğuyla başlar.", "Teklifi yapanlar Mekkeli müşrikler, cevabı söyleyecek olan Hz. Muhammed'dir.", "'Ben' Hz. Muhammed, 'siz' Mekkeli müşriklerdir."),
27: on("Hicretten önce inen sureler Mekkî sayılır; olayın yeri zaman çizelgesinden çıkarılır.", "Teklif 615–619 arasında, hicret ise 622'de; bu yıllarda Peygamberimiz Mekke'dedir.", "Kâfirûn suresi Mekke'de inmiştir.",
  dict(A="Kudüs'ü ilk kıble olduğu için seçer; çizelgede buna dair bilgi yoktur.", B="Hicretin çizelgede yer almasına takılır, surenin ondan önce indiğini görmez.", C="Peygamberimizin Taif yolculuğunu düşünür; teklifi yapanlar Mekkelilerdir.")),
28: on("2. ve 4. ayetlerde konuşan 'ben'dir; ikisi de müşriklerin taptıklarına kulluğu reddeder.", "Kartlarda 'kulluk etmem' ve 'kulluk edecek değilim' yazılı; ikisinin de nesnesi 'sizin kulluk ettikleriniz'.", "Ortak mesaj, onların taptıklarına kulluk edilmeyeceğidir.",
  **sec("C", "Peygamberimiz müşriklerin taptıklarına kulluk etmeyecektir.", [("Müşrikler Peygamberimizin ilahına kulluk etmeyecektir.", "'Ben' ile 'siz'i karıştırır; bu, 3. ve 5. ayetlerin mesajıdır."), ("Herkesin dini kendisine aittir, kimse ona karışamaz.", "Surenin son ayetindeki mesajı bu iki ayete taşır."), ("Müşriklerle ortak ibadet bir yıl sonra yeniden konuşulacaktır.", "İki ayeti teklifin iki yılı gibi okur; ayetler kesin ret bildirir.")])),
29: on("Herkesin inancının kendine ait olduğunu bildiren ayet surenin 6. ayetidir.", "Taslakta ayrı kapılı evler 'herkesin inancı kendine', zeytin dalı 'barış' diye açıklanmış.", "Başlığa 'Sizin dininiz size, benim dinim de banadır.' yazılır.",
  dict(A="Surenin ilk ayetini başlık yapmayı düşünür; bu ayet yalnız seslenmedir.", C="Kulluğu reddeden ayeti seçer; taslaktaki barış simgesini karşılamaz.", D="'Siz' ve 'ben' ayrımını görür ama ayet inanç özgürlüğünü değil müşriklerin tutumunu bildirir.")),
30: on("İbadeti Allah ile başka varlıklar arasında paylaştırmak şirktir ve tevhidi bozar.", "Teklife göre bir yıl putlara, bir yıl Allah'a ibadet edilecekti.", "Kabul edilseydi Allah'a ortak koşulmuş olurdu.",
  **sec("D", "Allah'a ortak koşulur ve tevhid inancı bozulurdu.", [("Müşrikler iki yılın sonunda tevhidi benimserdi.", "İkinci yılı iman etmek sanır; teklif putlara ibadeti de sürdürüyordu."), ("Herkes kendi inancını özgürce yaşamış olurdu.", "Birbirinin ibadetini yapma şartını özgürlük sanır."), ("İbadetler yine yalnız Allah için yapılmış olurdu.", "Yalnız ikinci yıla bakar, birinci yılda putlara ibadet edileceğini atlar.")])),
31: on("'Kul' de ki, 'yâ eyyühe' ey, 'kâfirûn' inkâr edenler demektir; ayet surenin başlangıcındaki seslenmedir.", "Tabloda 'Kul yâ eyyühel kâfirûn' okunuşunun karşısı boş; öteki iki ayetin meali yazılı.", "Boş yere 'De ki: Ey Kâfirler!' yazılır.",
  dict(A="Tablonun ikinci satırında zaten yazılı olan meali yeniden seçer.", B="Son ayetin mealini ilk ayete verir; okunuşta 'dîn' sözcüğü yoktur.", D="'Kul' ile başlayan başka bir sureyle karıştırır; bu, İhlas suresinin ilk ayetidir.")),
32: yen("KG18", "hastane duyurusu", "7 ve 33 ile aynı ezber planı hesabı",
  "Bir hastanenin girişinde “Manevi Destek” başlıklı bir duyuru asılıdır. Duyuruyu gören Asya, bu uygulamanın Kâfirûn suresinin son ayetindeki anlayışa uyduğunu söylemiştir.\n\n**Asya'nın sözünü destekleyen en uygun gerekçe hangisidir?**",
  sec("A", "Her hastaya kendi inancına göre ibadet etme imkânı verilmesi", [("Bütün hastaların aynı odada ortak bir ibadet yapmasının istenmesi", "Dua odasını ortak ibadet sanır; surede reddedilen tam da budur."), ("Hastaların tedavi sırasında inançlarından söz etmesinin yasaklanması", "Tarafsızlığı inancı gizlemek sanır; duyuruda yasak yoktur."), ("Din görevlisinin her hastayı istemese de ziyaret etmesinin sağlanması", "'İstek üzerine' ifadesini atlar, görevlinin zorunlu geldiğini düşünür.")]),
  "6. ayet herkesin dininin kendine ait olduğunu bildirir; buna uyan uygulama farklı inançlara yer verir ve zorlamaz.", "Mescit ve dua odası ayrı; görevli yalnız hastanın isteğiyle geliyor.", "Uygulama herkesin kendi inancını yaşamasına imkân tanıyor.",
  uyaran="belge", gorsel_islev="Hastanenin uygulaması yalnız duyuruda anlatılır.",
  g=lambda y: svgyaz(y, C.afis("MANEVİ DESTEK", ["Zemin kat: Mescit", "1. kat: Farklı inançlardan hastalar için dua odası", "Hastalar istedikleri dinin görevlisiyle görüşebilir.", "Görüşme yalnız hastanın isteği üzerine yapılır."], alt="Başvuru: Hasta Hakları Birimi"))),
33: on("Her gün iki ayet ezberlenirse üçüncü günün ayetleri 5 ve 6'dır; 5. ayet 3. ayetle aynıdır.", "İlk iki günde 1–4. ayetler bitmiş; Elif bugünkü ayetlerden birini bildiğini söylüyor.", "Tanıdık gelen 5. ayettir, çünkü 3. ayeti ezberlemişti.",
  **sec("B", "5. ayet, ikinci gün ezberlediği 3. ayetle aynıdır.", [("6. ayet, birinci gün ezberlediği 1. ayetle aynıdır.", "Bugünün ayetini bulur, 1. ayetin yalnız seslenme olduğunu unutur."), ("4. ayet, birinci gün ezberlediği 2. ayete benzer.", "Benzer ayetleri bilir; 4. ayet bugün değil ikinci gün ezberlenmiştir."), ("5. ayet, birinci gün ezberlediği 2. ayetle aynıdır.", "'Kulluk' sözcüğü ortak olduğu için 2 ile 5'i aynı sanır.")])),
34: yen("KG17", "cümle şeritleri", "2 ile aynı ayet sayısı okuması, konuyla ilgisi yok",
  "Bir kursta Kâfirûn suresinin mealinden üç ayet şeritlere yazılmış ve karıştırılmıştır.\n\n**Şeritlerin suredeki sırası aşağıdakilerden hangisidir?**",
  sec("C", "II – III – I", [("I – II – III", "Şeritleri numara sırasıyla bırakır, seslenmenin başta olduğunu düşünmez."), ("II – I – III", "Başlangıcı bulur, sonuç cümlesini reddin önüne koyar."), ("III – II – I", "Son ayeti bilir, 'De ki' buyruğunun ilk ayette olduğunu atlar.")]),
  "Sure seslenmeyle başlar, kulluk ortaklığını reddeder ve herkesin dinini kendine bırakarak biter.", "II: 1. ayet (seslenme), III: 2. ayet (ret), I: 6. ayet (sonuç).", "Sıra II – III – I'dir.",
  uyaran="belge", gorsel_islev="Şeritlerdeki mealler yalnız görseldedir.",
  g=lambda y: svgyaz(y, C.kartlar([("I", ML[5]), ("II", ML[0]), ("III", ML[1])], cols=1))),
35: on("İnanç özgürlüğünü bildiren ayet 'Sizin dininiz size, benim dinim de banadır.' mealindeki 6. ayettir.", "Defterde 2. levhanın meali bu ayet; okunuşu boş.", "Okunuşu 'Leküm dînüküm veliye dîn'dir.",
  dict(A="Olumsuz ayeti seçer; 'Siz de benim kulluk ettiğime kulluk edecek değilsiniz.' demektir.", B="Birinci levhada zaten yazılı olan 2. ayetin okunuşunu tekrar seçer.", C="Surenin başındaki seslenmeyi seçer; bu okunuşta 'dîn' sözcüğü geçmez.")),
36: on("Surenin mesajı iki yönlüdür: inançta sağlam durmak ve insanlara iyi davranmak.", "Pusula hep aynı yönü gösterir (kararlılık); fener dalgaya dayanır ve herkese ışık verir (iyilik).", "İki özelliği birlikte taşıyan Ece'dir.",
  **sec("A", "Alaylara karşın ibadetini sürdüren, kimseyi kırmayan Ece", [("Alay edilince ibadetini gizleyen, sonra da bırakan Kaan", "Çatışmadan kaçmayı erdem sanır; pusula iğnesi yön değiştirmez."), ("İbadetini aksatmayan ama komşusuna selam vermeyen Ozan", "Kararlılığı bulur, fenerin herkese ışık verdiğini atlar."), ("Her arkadaş grubunda onların inancına uyan Selin", "Uyumlu olmayı iyilik sanır; bu, kararlılığın tersidir.")])),
37: yen("KG3", "radyo programı", "35 ve 50 ile aynı levha, 14 ile aynı kavram",
  "Bir çocuk radyosunun din programını arayan dinleyici, “Kâfirûn suresini okudum. Farklı dinden olan sıra arkadaşımla arkadaşlığımı bitirmem mi gerekiyor?” diye sormuştur.\n\n**Sunucunun surenin mesajına uygun cevabı hangisi olmalıdır?**",
  sec("C", "“Hayır; sen kendi inancını koru, onun inancına da saygı göster.”", [("“Evet; sure, inancı farklı olanlardan uzak durmanı istiyor.”", "Ortak ibadetin reddini insan ilişkilerinin reddi sanır."), ("“Hayır; onun dinini de seninki gibi benimsersen sorun kalmaz.”", "Arkadaşlığı korur ama inançları birleştirir; sure bunu reddeder."), ("“Evet; ama o senin dinine geçerse arkadaşlığınız sürebilir.”", "Arkadaşlığı din değiştirme şartına bağlar, son ayeti gözetmez.")]),
  "Sure ortak ibadeti reddeder, insanlarla ilişkiyi değil; son ayet herkesin dinini kendine bırakır.", "Dinleyici, inanç ayrılığını arkadaşlığın bitmesi sanıyor.", "Uygun cevap, inancını koruyup arkadaşına saygı göstermesidir."),
38: on("İki ayet de inancın zorla benimsetilemeyeceğini, herkesin tercihinden kendisinin sorumlu olduğunu bildirir.", "Birinci ayet zorlamayı kaldırır, ikincisi herkesin dinini kendine bırakır.", "Ortak mesaj, inançta zorlama olmamasıdır.",
  **sec("A", "Kimse bir inancı kabul etmeye zorlanamaz.", [("İnsanlar dinlerini birbirine anlatmamalıdır.", "Zorlamamayı hiç konuşmamak sanır; anlatmak zorlamak değildir."), ("Bütün dinler insandan aynı ibadeti ister.", "Saygıyı dinlerin aynı olması diye yorumlar; ikinci ayet dinleri ayırır."), ("İnanmayan kişi yaptıklarından sorumlu olmaz.", "Özgürlüğü sorumsuzluk sanır; kişi tercihinden sorumludur.")])),
39: on("'De ki' buyruğu, sözün kaynağının Allah olduğunu; Peygamberimizin onu bildirdiğini gösterir.", "Hocaya göre ifade, Allah'ın Peygamberimize söyleteceği sözü bildiriyor.", "Teklife verilen cevap Allah'ın buyruğudur.",
  **sec("C", "Teklife verilen cevabın Allah'ın buyruğu olduğunu", [("Surenin yalnız müşriklerin yanında okunacağını", "Seslenilen kişilerle sureyi okuyacak kişileri karıştırır."), ("Peygamberimizin cevabı arkadaşlarıyla kararlaştırdığını", "Cevabı insan görüşü sanır; 'De ki' vahyi gösterir."), ("Müşriklerin bu sözü Peygamberimize ilettiğini", "Sözün söyleyeniyle dinleyenini ters çevirir.")])),
40: on("Tevhid yalnız Allah'a kulluk, şirk Allah'a ortak koşmak, inanç özgürlüğü herkesin dininin kendine olmasıdır.", "1 → b (yalnız Allah'a kulluk), 2 → c (ortak koşmak), 3 → a (herkesin dini kendine).", "Doğru eşleştirme 1-b, 2-c, 3-a'dır.",
  dict(B="Tevhid ile şirkin anlamlarını birbirinin yerine yazar.", C="Tevhidi inanç özgürlüğü sanır, özgürlüğü kulluk ile eşler.", D="Tevhidi bilir, şirk ile inanç özgürlüğünün anlamlarını değiştirir.")),
41: yen("KG2", "iki surenin karşılaştırılması", "15 ile aynı 'Medine'de indi' yanlışı",
  "Eylül, Kâfirûn ve İhlas surelerini karşılaştıran bir şema çizmiştir. İki dairenin kesiştiği yere iki surenin ortak yönünü yazacaktır.\n\n**Kesişim bölgesine aşağıdakilerden hangisi yazılmalıdır?**",
  sec("A", "Tevhid inancını anlatması", [("Altı ayetten oluşması", "Kâfirûn'un ayet sayısını İhlas için de geçerli sayar; İhlas dört ayettir."), ("Bir teklife ret cevabı vermesi", "Ortak ibadet teklifini iki surenin de konusu sanır; bu, Kâfirûn'a özgüdür."), ("Allah'ın doğurmadığını bildirmesi", "İhlas'taki bilgiyi Kâfirûn'a taşır; bu surede böyle bir ayet yoktur.")]),
  "Kesişime yalnız iki surede de bulunan özellik yazılır; iki sure de 'De ki' buyruğuyla başlayıp tevhidi anlatır.", "Kâfirûn başka varlığa kulluğu reddeder; İhlas Allah'ın bir olduğunu bildirir.", "Ortak yön tevhid inancıdır.",
  uyaran="şema", gorsel_islev="Surelerin ayrı özellikleri yalnız şemadadır.",
  g=lambda y: svgyaz(y, venn("Kâfirûn", "İhlas", ["109. sure", "Son ayeti dinden söz eder.", "'Ey Kâfirler' diye seslenir."], ["112. sure", "Dört ayettir.", "Allah'ın dengi olmadığını bildirir."]))),
42: yen("KG5", "sınıf tartışması", "11 ile aynı rivayet ve aynı cevap",
  "Müşrikler, Peygamberimize “Bir yıl sen bizim ilahlarımıza, bir yıl biz senin ilahına ibadet edelim.” demişti. Sınıf tartışmasında Kuzey, “Bir yıl yerine tek bir gün isteselerdi kabul edilebilirdi.” görüşünü öne sürmüştür.\n\n**Kâfirûn suresine göre bu görüşe verilecek en uygun cevap hangisidir?**",
  sec("D", "Süre kısalsa da ret değişmezdi; çünkü başkasına kulluk etmek reddedilmiştir.", [("Süre kısalınca teklif kabul edilirdi; çünkü surede bir yıl reddedilmiştir.", "Reddin gerekçesini süreye bağlar; surede bir yıldan söz edilmez."), ("Süre kısalsa da ret değişmezdi; çünkü müşriklere güven duyulmuyordu.", "Sonucu doğru bulur, gerekçeyi inanç yerine kişilere güvene bağlar."), ("Süre kısalınca karar Müslümanlara bırakılırdı; çünkü herkesin dini kendinedir.", "Son ayeti ibadette ortaklığa izin gibi yorumlar.")]),
  "Reddedilen şey sürenin uzunluğu değil, Allah'tan başkasına kulluk edilmesidir.", "'Ben sizin kulluk ettiklerinize kulluk etmem.' ayetinde süre sınırı yoktur.", "Bir gün için de aynı cevap verilirdi."),
43: on("'Ben sizin kulluk ettiklerinize kulluk etmem.' anlamındaki ayet Kâfirûn suresinin 2. ayetidir.", "'Sizin kulluk ettikleriniz' sözü başka bir topluluğa seslenildiğini gösterir; bu, müşriklere verilen cevaptır.", "Ayet Kâfirûn suresine aittir.",
  dict(A="Tevhidi anlatan sureyi seçer; İhlas'ta kimseye 'siz' diye seslenilmez.", C="Kısa surelerden birini seçer; Nâs'ta Allah'a sığınma anlatılır.", D="'Rabbin için namaz kıl' ayetini düşünür; Kevser'de reddetme ifadesi yoktur.")),
44: yen("KG12", "tren vagonu benzetmesi", "15 ile aynı 'mesaj grubunda yanlış yorum' kalıbı",
  "Bir öğretmen Kâfirûn suresinin son ayetini şöyle bir benzetmeyle anlatmıştır: “Aynı vagondaki yolcuların her biri kendi kitabını okur. Kimse ötekinin kitabını elinden almaz. Biri pencereyi açmak istediğinde yanındakine sorar.”\n\n**Benzetmedeki ögeler aşağıdakilerden hangisini karşılar?**",
  sec("A", "Kitaplar kişilerin inancını, izin istemek karşılıklı saygıyı", [("Kitaplar kutsal metinleri, vagon bütün dinlerin birleşmesini", "Aynı vagonda olmayı dinlerin birleşmesi sanır; herkes ayrı kitap okuyor."), ("Yolcular ilk Müslümanları, pencere hicret edilen şehri", "Benzetmeyi tarihî olaya çevirir; ayetin mesajı günümüzü de kapsar."), ("Tren hayatın sonunu, kitaplar yapılan işlerin yazılmasını", "Yolculuğu ahiretle bağlar; benzetme birlikte yaşamayı anlatıyor.")]),
  "Benzetmede her öge anlatılmak istenen düşüncede bir şeyin yerini tutar.", "Kendi kitabını okumak 'benim dinim bana', kitabını almamak zorlamama, sormak saygıdır.", "Kitap inancı, izin istemek saygıyı karşılar."),
45: yen("KG17", "Mekke dönemi çizelgesi", "16 ile aynı D/Y ağacı",
  "Mekke döneminde müşriklerin Müslümanlara karşı tutumu zaman içinde değişmiştir. Bir öğrenci bu tutumları bir çizelgede sıralamıştır.\n\n**Çizelgedeki sıraya göre ortak ibadet teklifinin yapılması nasıl açıklanabilir?**",
  sec("B", "Baskıyla sonuç alamayan müşrikler, uzlaşma görüntüsüyle inancı değiştirmek istemiştir.", [("İslam'ı benimsemeye başlayan müşrikler, ibadetleri öğrenmek için fırsat aramıştır.", "Teklifin ikinci bölümüne bakar, karşılığında putlara ibadet istendiğini atlar."), ("Baskıdan yorulan Müslümanlar, müşriklere ortak ibadet yapmayı önermiştir.", "Teklifi yapan tarafı karıştırır; Müslümanlar inançlarını bırakmamıştır."), ("İki taraf da tartışmayı sürdürmemek için ortak bir ibadette anlaşmıştır.", "Teklifi anlaşma sanır; çizelgenin son satırında teklifin reddedildiği yazıyor.")]),
  "Olaylar sırasıyla incelendiğinde bir adımın nedeni önceki adımın sonucunda aranır.", "Alay ve işkenceye karşın Müslümanlar inançlarından dönmemiş; ardından teklif gelmiş.", "Teklif, baskının sonuç vermemesi üzerine denenen yeni bir yoldur.",
  uyaran="belge", gorsel_islev="Olayların sırası yalnız çizelgededir.",
  g=lambda y: svgyaz(y, cizelge("Müşriklerin tutumu", [("1", "Davetle ve Müslümanlarla alay ettiler."), ("2", "Güçsüz Müslümanlara işkence yaptılar; Müslümanlar inançlarından dönmedi."), ("3", "Peygamberimize ortak ibadet teklif ettiler."), ("4", "Teklif, Kâfirûn suresiyle reddedildi.")]))),
46: yen("KG15", "sınıf kısa sınavı", "2 ve 26 ile aynı ayet sayısı okuması",
  "Öğretmen, Kâfirûn suresinden sonra 36 öğrenciye dört soruluk bir kısa sınav yapmış ve her soruyu doğru cevaplayanların sayısını grafikte göstermiştir. En az bilinen konu bir sonraki derste yeniden işlenecektir.\n\n**Bir sonraki derste hangi konu işlenmelidir?**",
  sec("A", "Herkesin dininin kendine ait olması", [("Ortak ibadet teklifinin reddedilmesi", "İkinci en az bilinen soruyu seçer: 27 öğrenci doğru cevaplamış."), ("Surenin Mekke döneminde inmesi", "Tarih bilgisini zor sanır; 33 öğrenci bu soruyu bilmiş."), ("Surenin altı ayetten oluşması", "En yüksek sütunu en az bilinen konu sanır; 35 öğrenci bilmiş.")]),
  "En kısa sütun en az bilinen soruyu gösterir; soru başlığı surenin içeriğiyle eşleştirilir.", "6. ayetin mesajı 14, iniş sebebi 27, indiği yer 33, ayet sayısı 35 doğru.", "6. ayet, herkesin dininin kendine ait olduğunu bildirir; bu konu işlenmelidir.",
  uyaran="grafik", gorsel_islev="Soruların doğru cevaplanma sayısı yalnız grafiktedir.",
  g=lambda y: svgyaz(y, C.sutun(["İndiği yer", "Ayet sayısı", "İniş sebebi", "6. ayetin mesajı"], {"a": [33, 35, 27, 14]}, "Doğru cevaplayan öğrenci", ymax=40, adim=10, H=245))),
47: yen("KG8", "ibadethane gezisi", "22 ile aynı 'yol ayrımı' kalıbı",
  "Tarih gezisinde 7. sınıf öğrencileri, başka bir dinin mensuplarının ibadet ettiği eski bir yapıyı ziyaret etmiştir. O sırada içeride bir ayin yapılmaktadır.\n\n**Kâfirûn suresinin mesajına en uygun davranan Müslüman öğrenci hangisidir?**",
  sec("A", "Ayini bölmeden sessizce bekleyip yapıyı sonra gezen Levent", [("Ayıp olmasın diye ayine kendi ibadeti gibi katılan Sude", "Nezaket ile ibadette ortaklığı karıştırır; sure ortak kulluğu reddeder."), ("Ayin yapanlara inançlarının yanlış olduğunu söyleyen Çınar", "Kendi inancını savunmayı başkasının ibadetine karışmak sanır."), ("Farklı bir dine ait diye arkadaşlarını geziden vazgeçiren Ada", "İnanç ayrılığını tanımaktan kaçmak diye anlar, başkalarını da engeller.")]),
  "Sure hem kendi inancını korumayı hem başkasının dinini ona bırakmayı öğretir.", "Levent ibadete katılmıyor, onu bölmüyor da; ötekiler ortaklık, müdahale ya da engelleme içeriyor.", "En uygun davranış Levent'inkidir."),
48: on("İbadette ödün vermemek ile insanlarla iyi ilişki kurmak birbirine engel değildir.", "Peygamberimiz teklifi reddetmiş, ama alışveriş, komşuluk ve antlaşmaları sürdürmüştür.", "Kararlılık ve iyi ilişki birlikte yaşanabilir.",
  **sec("B", "İnançta ödün vermemek, insanlarla iyi ilişkiye engel değildir.", [("İnançta ödün verilmedikçe insanlarla güvenli ilişki kurulamaz.", "Müşriklerin mantığını savunur; not bunun tersini gösteriyor."), ("Farklı inançtakilerle ilişki, zorunlu alışverişle sınırlı kalmalıdır.", "Notta komşuluk ve antlaşmaların da geçtiğini atlar."), ("Teklifin reddi, müşriklerle daha önce kurulan ilişkileri bitirmiştir.", "Reddin ilişkileri kestiğini sanır; not 'hayatı boyunca sürdürmüştür' diyor.")])),
49: on("2. ve 4. ayetler benzer sözlerle, 3. ve 5. ayetler aynı sözle tekrar edilir; 1. ve 6. ayetler bir kez geçer.", "I: 2 ve 4 'kulluk etmem / edecek değilim' der, doğru. II: tabloda 'aynı ifade' yazıyor, doğru. III: 6. ayetin karşısı boş, yanlış.", "Doğru yargılar I ve II'dir.",
  dict(A="'Benzer söz' satırını doğrular, 'aynı ifade' satırını okumaz.", C="Boş bırakılan 6. ayeti tekrar edilenlerden sanır, I'i de doğrulayamaz.", D="Tablodaki çizginin 'eşi yok' anlamına geldiğini anlamaz, III'ü doğru sayar.")),
50: on("Kur'an harflerinin kamış kalemle, belli ölçülere göre güzel yazılmasına hat sanatı denir.", "Etikette kamış kalem, is mürekkebi, sülüs ve nesih yazı türleri var.", "Silinen sanat dalı hat sanatıdır.",
  dict(A="Camilerdeki yazılı çinileri düşünür; çini pişmiş toprağa yapılır, burada kâğıt var.", B="Aharlı kâğıda takılır; ebru, su üzerine serpilen boyayla yapılır.", D="El yazması kitap süslemesini düşünür; minyatür yazı değil küçük resimdir.")),
}
O = {
1: dict(karar="onar", kurgu="KG3", parts=[
  ("Kartta boş bırakılan satırlara surenin ayet sayısını ve indiği şehri yazınız.", "6 ayet; Mekke.", 2, (1, "Yalnız ayet sayısını ya da yalnız şehri doğru yazan cevap 1 puan alır.")),
  ("Surenin hangi teklif üzerine indiğini yazınız.", "Mekkeli müşriklerin, bir yıl putlara, bir yıl Allah'a birlikte ibadet etme teklifi üzerine.", 3, (1, "“Bir teklif üzerine” yazıp teklifin ne olduğunu belirtmeyen cevap 1 puan alır.")),
  ("Surenin hicretten sonra indiğini söyleyen birinin yanıldığını iniş sebebini kullanarak gösteriniz.", "Teklifi yapanlar Mekke'de yaşayan müşriklerdi ve Peygamberimiz o sırada Mekke'deydi; bu yüzden sure hicretten önce inmiştir.", 3, (1, "“Mekke'de indi” yazıp teklifi yapanlarla bağ kurmayan cevap 1 puan alır."))]),
2: dict(karar="yenile", kurgu="KG7", baglam_alani="meal karşılaştırma tablosu", neden="T19 ile aynı ayet sayısı okuması, sureyi anlamayı ölçmüyor",
  kok="Asude, Kâfirûn suresinin 2-6. ayetlerini “Kim söz ediliyor?” sorusuna göre bir tabloya ayırmıştır.",
  parts=[
  ("Tablonun ikinci sütununda anlatılan kişilerin kimler olduğunu yazınız.", "Mekkeli müşrikler (Peygamberimize ortak ibadet teklif edenler).", 2, (1, "“İnanmayanlar” yazıp teklifle ya da Mekke'yle ilişki kurmayan cevap 1 puan alır.")),
  ("İki sütunda karşılıklı duran ayetlerin ortak düşüncesini bir cümleyle yazınız.", "İki tarafın kulluk ettiği varlık ayrıdır; ibadette ortaklık olmaz.", 3, (1, "Ayetlerden birini tekrar yazıp ortak düşünceyi çıkarmayan cevap 1 puan alır.")),
  ("6. ayetin neden iki sütuna da yazıldığını ve sureyi nasıl tamamladığını açıklayınız.", "Ayette hem “sizin dininiz” hem “benim dinim” geçer. Ortak ibadeti reddettikten sonra herkesin inancının kendine ait olduğunu bildirerek sonucu verir.", 4, (2, "Yalnız iki tarafın anılmasını ya da yalnız sonuç cümlesi olduğunu yazan cevap 2 puan alır."))],
  uyaran="tablo", gorsel_islev="Ayetlerin iki tarafa göre ayrımı yalnız tablodadır.",
  g=lambda y: svgyaz(y, tablo("Surede iki taraf", ["Ayet", "Ben", "Siz"], [["2 ve 3", ML[1], ML[2]], ["4 ve 5", ML[3], ML[4]], ["6", "…benim dinim de banadır.", "Sizin dininiz size…"]], [.14, .43, .43]))),
3: dict(karar="yenile", kurgu="KG8", baglam_alani="karikatür dergisi", neden="üç kavramın tanımını yazdıran ezber soru",
  kok="Bir okul dergisine üç kısa olay gönderilmiştir. Editör, her olayın altına “tevhid”, “şirk” ya da “inanç özgürlüğü” başlığını koyacaktır.",
  parts=[
  ("Her olaya uygun başlığı yazınız.", "I: inanç özgürlüğü; II: tevhid; III: şirk.", 3, (2, "Başlıklardan ikisini doğru yazan cevap 2, yalnız birini yazan cevap 1 puan alır.")),
  ("III. olaydaki davranışın neden bu başlığı aldığını açıklayınız.", "Koruma ve yardım gücünü Allah'tan başka bir varlığa, bir heykele vermekte ve ona tapınmaktadır; bu, Allah'a ortak koşmaktır.", 3, (1, "“Yanlış olduğu için” yazıp Allah'a ortak koşma anlamını belirtmeyen cevap 1 puan alır.")),
  ("Kâfirûn suresinin son ayetinin hangi olayla ilgili olduğunu gerekçesiyle yazınız.", "I. olayla; ayet herkesin dininin kendine ait olduğunu bildirir, olayda da kimse inancını değiştirmeye zorlanmıyor.", 3, (1, "Olayı doğru seçip ayetin anlamıyla bağ kurmayan cevap 1 puan alır."))],
  uyaran="belge", gorsel_islev="Üç olay yalnız kartlardadır.",
  g=lambda y: svgyaz(y, C.kartlar([("I", "Bir köyde iki dinden insanlar yaşıyor; herkes kendi ibadetini yapıyor, kimse kimseye karışmıyor."), ("II", "Yunus zor bir günde ellerini açıyor ve yalnız Allah'tan yardım istiyor."), ("III", "Eski bir şehirde halk, kendisini koruduğuna inandığı bir heykele tapıyor.")], cols=3))),
4: dict(karar="onar", kurgu="KG7", parts=[
  ("Her okunuşun mealini numarasıyla yazınız.", "1. De ki: Ey Kâfirler! 2. Ben sizin kulluk ettiklerinize kulluk etmem. 3. Sizin dininiz size, benim dinim de banadır.", 6, (2, "Doğru yazılan her meal 2 puandır; anlamı koruyan farklı sözcükler kabul edilir.")),
  ("Surenin adını hangi okunuştaki hangi sözcükten aldığını yazınız.", "1. okunuştaki “kâfirûn” sözcüğünden.", 2, (1, "Yalnız okunuşun numarasını yazan cevap 1 puan alır.")),
  ("Bu üç ayeti okuyan birinin surenin hem kararlılık hem saygı öğrettiğini hangi ayetlerden çıkarabileceğini açıklayınız.", "Kararlılığı 2. okunuştan, çünkü başkasına kulluğu reddeder; saygıyı 3. okunuştan, çünkü herkesin dinini kendine bırakır.", 4, (2, "Yalnız kararlılığı ya da yalnız saygıyı doğru ayetle eşleyen cevap 2 puan alır."))]),
5: dict(karar="onar", kurgu="KG3", kok="Bir öğretmen, Kâfirûn suresinin altı ayetini sırasıyla numaralandırmış; aynı ya da benzer sözler taşıyan ayetleri yaylarla birleştirmiştir.",
  parts=[
  ("Yaylarla birleştirilen iki ayet çiftinin numaralarını yazınız.", "2 ile 4 ve 3 ile 5.", 2, (1, "Çiftlerden yalnız birini doğru yazan cevap 1 puan alır.")),
  ("Bu çiftlerden hangisinin birebir aynı olduğunu yazarak ortak mealini belirtiniz.", "3 ve 5; “Siz de benim kulluk ettiğime kulluk edecek değilsiniz.”", 3, (1, "Çifti bulup meali yazmayan cevap 1 puan alır.")),
  ("Ayetlerin tekrar edilmesinin, teklifte bulunan müşriklere ne anlattığını açıklayınız.", "Cevabın kesin olduğunu, pazarlık yapılamayacağını ve Peygamberimizin tevhidden dönmeyeceğini anlatır.", 3, (1, "“Vurgulamak için” yazıp neyin vurgulandığını belirtmeyen cevap 1 puan alır."))]),
6: dict(karar="onar", kurgu="KG5", parts=[
  ("Görseldeki çarpı işaretinin neyi anlattığını yazınız.", "Müşriklerin ortak ibadet teklifinin reddedildiğini.", 2, (1, "“Hayır” ya da “yanlış” yazıp teklifle bağ kurmayan cevap 1 puan alır.")),
  ("Teklifin kabul edilmesinin tevhid inancı açısından sonucunu açıklayınız.", "Allah'a ibadet edildiği gibi putlara da ibadet edilecek, Allah'a ortak koşulmuş olacaktı; bu tevhidi bozar.", 4, (2, "“Şirk olurdu” yazıp nedenini açıklamayan cevap 2 puan alır.")),
  ("Müşrikler ibadet yerine ortak bir ticaret kervanı kurmayı teklif etseydi cevabın aynı olup olmayacağını gerekçesiyle yazınız.", "Aynı olması gerekmezdi; ticaret ibadet değildir, dürüst yapılırsa inançtan ödün verilmez. Reddedilen şey kullukta ortaklıktır.", 4, (2, "“Aynı olmazdı” yazıp ibadet ile alışverişin farkını belirtmeyen cevap 2 puan alır."))]),
7: dict(karar="yenile", kurgu="KG4", baglam_alani="ses kaydı geri bildirimi", neden="T33 ile aynı ezber planı ve aynı cevap",
  kok="Mustafa, Kâfirûn suresinin okunuşunu ve mealini kaydedip hocasına göndermiştir. Hocası kaydı yazıya dökmüş, mealdeki iki yeri işaretlemiştir.",
  parts=[
  ("(2) numaralı satırdaki meal hatasını düzelterek yazınız.", "Ben sizin kulluk ettiklerinize kulluk etmem.", 2, None),
  ("(2)'deki hatanın surenin anlamını nasıl değiştirdiğini açıklayınız.", "Olumsuz anlam olumluya dönmüş; Peygamberimiz müşriklerin putlarına kulluğu kabul etmiş gibi olmuştur. Bu, surenin mesajının tersidir.", 3, (1, "“Anlamı bozuyor” yazıp hangi anlama dönüştüğünü belirtmeyen cevap 1 puan alır.")),
  ("(4) numaralı satırı düzelterek Mustafa'nın sureyi yanlış anlamasına yol açabilecek noktayı yazınız.", "“Sizin dininiz size, benim dinim de banadır.” Hatalı meal iki dinin birleştiğini düşündürür; ayet ise dinlerin ayrı olduğunu bildirir.", 4, (2, "Meali düzeltip yanlış anlamayı açıklamayan cevap 2 puan alır."))],
  uyaran="belge", gorsel_islev="Hatalı meal satırları yalnız hocanın notundadır.",
  g=lambda y: svgyaz(y, tablo("Mustafa'nın kaydı", ["Satır", "Okunuş", "Söylediği meal"], [["(1)", OK[0], ML[0]], ["(2)", OK[1], "Ben sizin kulluk ettiklerinize kulluk ederim. (işaretli)"], ["(3)", OK[2], ML[2]], ["(4)", OK[5], "Sizin dininiz de benim dinim de birdir. (işaretli)"]], [.12, .4, .48]))),
8: dict(karar="onar", kurgu="KG2", parts=[
  ("Rivayette Kâfirûn suresiyle birlikte anılan sureyi ve ana konusunu yazınız.", "İhlas suresi; Allah'ın birliği.", 2, (1, "Yalnız surenin adını ya da yalnız konusunu yazan cevap 1 puan alır.")),
  ("İki surenin tevhidi anlatma biçimindeki farkı açıklayınız.", "İhlas, Allah'ın bir ve benzersiz olduğunu tanıtır; Kâfirûn, Allah'tan başkasına kulluğu reddeder.", 4, (2, "Yalnız bir surenin anlatım biçimini yazan cevap 2 puan alır.")),
  ("Güne bu iki sureyle başlayan birinin gün içindeki bir davranışına nasıl yansıyabileceğini örnekle yazınız.", "Arkadaş baskısıyla karşılaşınca inancına aykırı bir işi kibarca reddeder; Allah'ın kendisini gördüğünü hatırlar.", 3, (1, "“İyi bir insan olur” gibi davranış belirtmeyen cevap 1 puan alır."))]),
9: dict(karar="onar", kurgu="KG15", parts=[
  ("İki ayetin ortak mesajını yazınız.", "Kimse bir inancı benimsemeye zorlanamaz; herkes inancından kendisi sorumludur.", 3, (1, "Yalnız bir ayeti kendi cümlesiyle açıklayan cevap 1 puan alır.")),
  ("Bu mesaja uygun iki okul davranışı yazınız.", "Farklı inançtan arkadaşını oyuna almak; kimseyi inancı yüzünden sorgulamamak ya da alaya almamak.", 4, (2, "Davranışlardan yalnız birini yazan cevap 2 puan alır.")),
  ("“Dinde zorlama yoksa kimseye dinimi anlatmamalıyım.” diyen birinin bu ayetleri doğru anlayıp anlamadığını değerlendiriniz.", "Doğru anlamamıştır; güzel bir dille anlatmak zorlamak değildir. Ayet baskıyı yasaklar, konuşmayı değil.", 3, (1, "“Yanlış anlamış” yazıp anlatma ile zorlama farkını belirtmeyen cevap 1 puan alır."))]),
10: dict(karar="onar", kurgu="KG4", parts=[
  ("Üç cümlenin doğrusunu numarasıyla yazınız.", "I. Sure Mekke'de inmiştir. II. Aynı ifadede olan ayetler 3. ve 5. ayetlerdir. III. Sure dinlerin ayrı olduğunu, herkesin dininin kendine ait olduğunu bildirir.", 6, (2, "Doğru düzeltilen her cümle 2 puandır; cümleyi yalnız olumsuza çeviren (“Medine'de inmemiştir”) cevap o cümleden 1 puan alır.")),
  ("III. cümledeki hatanın hangi ayetle çürütülebileceğini gerekçesiyle yazınız.", "6. ayetle; “Sizin dininiz size, benim dinim de banadır.” sözü iki ayrı dinden söz eder.", 3, (1, "Ayeti gösterip cümleyi neden çürüttüğünü açıklamayan cevap 1 puan alır."))]),
11: dict(karar="onar", kurgu="KG12", istem="Two neighbouring small houses side by side under a clear sky, seen from the front. The left house is cream with a brown door, the right house is light blue with a dark blue door; each house has its own separate door, its own path and one window. Between the two houses there is a shared garden with one young olive tree, and two garden chairs with a small table and two tea glasses under the tree. No fence between the houses. No people, no religious symbols, no writing.",
  kok="Din kültürü öğretmeni, Kâfirûn suresinin son ayetini anlatmak için kapıları ayrı, aralarında zeytin ağacı bulunan iki komşu evin resmini göstermiştir.",
  parts=[
  ("Ayrı kapıların ve zeytinin neyi simgelediğini ayetle ilişki kurarak yazınız.", "Ayrı kapılar herkesin dininin kendine ait olmasını, zeytin iki komşunun barış içinde yaşamasını simgeler.", 4, (2, "Simgelerden yalnız birini açıklayan cevap 2 puan alır.")),
  ("Resme iki evin arasına yüksek bir duvar eklenseydi ayetin mesajının nasıl değişmiş olacağını açıklayınız.", "İnançların ayrı olması, insanların birbirinden kopması gibi anlaşılırdı; oysa sure birlikte yaşamayı yasaklamaz.", 3, (1, "“Kötü olurdu” yazıp ilişkinin kesilmesi anlamını belirtmeyen cevap 1 puan alır.")),
  ("Farklı inançtan bir komşuyla kurulabilecek iyi bir ilişkiye örnek veriniz.", "Hastalandığında ziyaret etmek, bayramında tebrik etmek, gürültü yapmamak vb.", 2, (1, "“İyi geçinmek” gibi davranış belirtmeyen cevap 1 puan alır."))]),
12: dict(karar="onar", kurgu="KG12", istem="A round brass compass lying open on an old wooden ship table, seen from above at a slight angle. The red end of the needle points straight up to the top of the picture. Around it signs of a storm: rain drops on the table, a tipped-over tin cup, a rope sliding across the table, a round porthole behind showing high dark waves. The compass itself is perfectly level and steady. The compass dial has only short tick marks, no letters and no numbers. No people, no writing.",
  parts=[
  ("Pusula ile Kâfirûn suresinin mesajı arasındaki benzerliği açıklayınız.", "Pusulanın iğnesi fırtınada da aynı yönü gösterir; Müslüman da baskı ve tekliflere karşın tevhidden ayrılmaz.", 4, (2, "Pusulanın özelliğini yazıp sureyle bağ kurmayan ya da yalnız surenin mesajını yazan cevap 2 puan alır.")),
  ("Pusula benzetmesinin surenin son ayetini anlatmakta neden yetersiz kaldığını yazınız.", "Pusula yalnız kararlılığı gösterir; son ayetteki başkasının inancına saygıyı ve birlikte yaşamayı göstermez.", 3, (1, "“Son ayeti anlatmıyor” yazıp hangi anlamın eksik kaldığını belirtmeyen cevap 1 puan alır.")),
  ("Hem kararlılığı hem insanlara iyi davranmayı gösteren yeni bir benzetme kurunuz.", "Kökleri sağlam, gölgesi herkese açık bir ağaç gibi: yerinden ayrılmaz ama herkese yararı dokunur.", 3, (1, "Yalnız kararlılığı ya da yalnız iyiliği gösteren benzetme 1 puan alır."))]),
13: dict(karar="onar", kurgu="KG8", parts=[
  ("Zeynep'in surenin mesajına uygun davranışını gerekçesiyle yazınız.", "Namazını bırakmamalı, arkadaşlarına kırıcı olmadan kararını anlatmalıdır; sure hem ödün vermemeyi hem herkesin inancına saygıyı öğretir.", 4, (2, "Yalnız namazı sürdürmesini ya da yalnız saygılı olmasını yazan cevap 2 puan alır.")),
  ("Arkadaşlarının isteği ile müşriklerin teklifi arasındaki bir benzerliği yazınız.", "İkisi de iyi geçinmenin şartı olarak ibadetten ödün verilmesini ister.", 3, (1, "“İkisi de kötü” yazıp ödün isteğini belirtmeyen cevap 1 puan alır.")),
  ("Zeynep'in arkadaşlarına söyleyebileceği iki cümle yazınız.", "“Namazım benim için önemli, bırakmayacağım. Ama sizinle voleybol oynamayı da çok isterim.”", 3, (1, "Yalnız kararlılığı ya da yalnız arkadaşlık isteğini anlatan cevap 1 puan alır."))]),
14: dict(karar="onar", kurgu="KG15", parts=[
  ("Medine Sözleşmesi ile surenin son ayeti arasındaki ilişkiyi açıklayınız.", "Ayet herkesin dininin kendine ait olduğunu bildirir; sözleşme de toplulukların dinlerini serbestçe yaşamasını kabul ederek bunu uygular.", 4, (2, "İkisinde de inanç özgürlüğü olduğunu yazıp metinden kanıt göstermeyen cevap 2 puan alır.")),
  ("Kâfirûn suresi indiğinde Müslümanlar Mekke'de azınlıktaydı, sözleşme yapılırken Medine'de yönetimdeydiler. Bu bilginin inanç özgürlüğü için neyi gösterdiğini yazınız.", "Müslümanların bu ilkeyi yalnız güçsüzken değil, güçlüyken de uyguladığını gösterir.", 4, (2, "İki dönemin farkını yazıp ilkenin değişmediği sonucuna varmayan cevap 2 puan alır.")),
  ("Bugün farklı inançların yaşadığı bir mahallede bu anlayışı koruyacak bir kural öneriniz.", "Her inancın bayram ve ibadet saatlerinde ortak alanlarda gürültü yapılmaz vb.", 2, (1, "“Saygılı olalım” gibi uygulaması belirtilmeyen cevap 1 puan alır."))]),
15: dict(karar="onar", kurgu="KG8", parts=[
  ("Pano için Kâfirûn suresinin mesajını yansıtan bir başlık yazınız.", "“Benim inancım bana, seninki sana; bahçemiz ortak” vb.", 2, (1, "Yalnız “Saygı” gibi sureyle bağı görünmeyen başlık 1 puan alır.")),
  ("Panoya, biri inançta kararlılığı biri başkasına saygıyı anlatan iki madde yazınız.", "“Alay edilse de inancımdan vazgeçmem.” “Kimseyi inancı yüzünden oyundan çıkarmam.”", 4, (2, "Maddelerden yalnız biri istenen anlamı taşıyorsa 2 puan verilir.")),
  ("Bir arkadaşınızın panoya “Bütün dinler aynıdır.” yazmak istediğini düşününüz. Bu cümlenin surenin mesajına uyup uymadığını gerekçesiyle belirtiniz.", "Uymaz; sure “sizin dininiz” ve “benim dinim” diyerek dinlerin ayrı olduğunu bildirir. Saygı duymak, dinleri aynı saymak değildir.", 3, (1, "“Uymaz” yazıp ayetle gerekçelendirmeyen cevap 1 puan alır."))]),
}
