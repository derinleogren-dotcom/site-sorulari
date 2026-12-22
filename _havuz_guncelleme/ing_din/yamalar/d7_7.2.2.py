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
# ---- Din 7 · 7.2.2 Kurban ibadeti ----
BT = []
BO = []
T = {
1: yen("KG8", "kurbanlık taşımacılığı", "9, 21 ve 35 ile aynı gölge-su-yem bilgisi",
  "Tekirdağ'daki bir besici, kurbanlık koyunlarını 9 saat uzaktaki pazara gönderecektir. Kasalarının büyüklüğü aynı olan dört nakliyecinin teklifi kartlardadır. Besici karar verirken kurban ibadetinin hayvana karşı yüklediği sorumluluğu gözetmek ister.\n\n**Besicinin bu sorumluluğa en uygun seçimi hangisidir?**",
  sec("D", "Denge Nakliyat", [
    ("Hızır Nakliyat", "Yolun kısa sürmesine bakar, molasız yolculukta hayvanların susuz kalacağını görmez."),
    ("Yayla Nakliyat", "Su molasını yeterli sayar, 60 koyunun sıkışık taşındığına dikkat etmez."),
    ("Bereket Nakliyat", "Hayvan başına düşen yere bakar, su molası bulunmadığını atlar.")]),
  "Kurbanlık hayvana kesilene kadar iyi davranmak kurban ibadetinin gereğidir; hayvan susuz bırakılmaz ve sıkıştırılmaz.",
  "Su molası Yayla ve Denge'de var; seyrek yerleşim Bereket ve Denge'de var.", "İki ölçütü birden sağlayan tek teklif Denge Nakliyat'ınkidir.",
  uyaran="belge", gorsel_islev="Yolculuk koşulları yalnız teklif kartlarındadır.",
  g=lambda y: svgyaz(y, C.kartlar([("Hızır Nakliyat", "Molasız, 8 saat. Kasada 30 koyun."), ("Yayla Nakliyat", "3 saatte bir su molası. Aynı kasada 60 koyun."), ("Bereket Nakliyat", "Molasız, 9 saat. Kasada 25 koyun."), ("Denge Nakliyat", "3 saatte bir su molası. Kasada 25 koyun.")]))),
2: on("Kurban edilebilen hayvanlar koyun, keçi, sığır, manda ve devedir; kümes hayvanı ve kedi kurban edilmez.", "Panoda koyun, inek, tavuk ve kedi ilanları var; ilk ikisi bu listededir.", "Kurbanlık olabilecekler koyun ile inektir.",
  dict(B="Eti yenen her hayvanın kurban edilebileceğini sanıp tavuğu ekler.", C="İneği doğru seçer, kedi ilanının sahiplendirme ilanı olduğunu görmez.", D="Küçük hayvanları 'küçükbaş' sayar, küçükbaşın koyun ve keçi olduğunu bilmez.")),
3: on("Büyükbaş bir kurbana en çok yedi hisse ile ortak olunur; bir kişi birden çok hisse alabilir.", "Dolu hisseler: 1 + 2 + 1 + 1 + 1 = 6. Kalan: 7 − 6 = 1.", "Listeye bir hisse daha eklenebilir.",
  sec("A", "1", [("2", "Selim Bey'in iki hissesini tek hisse sayar: 7 − 5 = 2 bulur."), ("6", "Dolu hisse sayısını bulur, kalan hisseyi hesaplamadan bırakır."), ("7", "En çok ortak sayısını yazar, listedeki dolu hisseleri çıkarmaz.")])["celdiriciler"],
  secenekler=["1", "2", "6", "7"]),
4: yen("KG15", "et poşetlerinin teslimi", "8, 29, 30 ve 34 ile aynı 'üç eşit pay' sorusu",
  "Er ailesi kurban etini altı eşit poşete koymuş ve dağıtırken bir liste tutmuştur. Aile, etin sünnete uygun biçimde üç eşit paya ayrılmasını istemektedir; elinde bir poşet kalmıştır.\n\n**Paylaşımın tamamlanması için kalan poşet kime verilmelidir?**",
  sec("C", "Geçim sıkıntısı çeken bir aileye", [
    ("Er ailesinin kendi buzdolabına", "Evin payı iki poşetle dolmuştur; üçüncüsü eşitliği bozar."),
    ("Kesimi yapan kasaba, ücret yerine", "Kurbanın hiçbir parçasının ücret olarak verilemeyeceğini bilmez."),
    ("Bayram ziyaretine gelen amcaya", "Hala ve komşuyla akraba-komşu payı dolduğu hâlde bir poşet daha ekler.")]),
  "Sünnete uygun paylaşımda et üç eşit paya ayrılır: ev halkı, akraba ve komşular, ihtiyaç sahipleri. 6 : 3 = 2 poşet.",
  "Ev 2, hala ile yan daire toplam 2, aşevi 1 poşet almış; eksik olan ihtiyaç sahipleri payıdır.", "Kalan poşet ihtiyaç sahibi bir aileye verilir.",
  uyaran="belge", gorsel_islev="Hangi payın eksik kaldığı yalnız teslim listesinden bulunur.",
  g=lambda y: svgyaz(y, form("POŞET TESLİM LİSTESİ", [("1. poşet", "Evimizin mutfağı"), ("2. poşet", "Halam"), ("3. poşet", "Evimizin mutfağı"), ("4. poşet", "Mahallenin aşevi"), ("5. poşet", "Yan dairedeki komşumuz"), ("6. poşet", "")], sol=90))),
5: on("Kurban, Kurban Bayramı'nın ilk günü bayram namazı kılındıktan sonra kesilmeye başlanır.", "Duyuruda bayram namazı 10 Zilhicce saat 06.12, kesim alanı bayramın 1., 2. ve 3. günlerinde açık.", "Kesim 10 Zilhicce'de, namazdan sonra başlar.",
  **{k: v for k, v in sec("B", "10 Zilhicce'de, bayram namazından sonra", [("9 Zilhicce'de, öğle namazından sonra", "Arefe günü pazarın açık olmasını kesimin başlaması sanır."), ("10 Zilhicce'de, sabah saat 06.12'den önce", "Doğru günü bulur, kesimin namazdan sonra başladığını atlar."), ("11 Zilhicce'de, bayramın ikinci günü", "Duyuruda ilk günün de sayıldığını gözden kaçırır.")]).items()}),
6: on("Kurbanın eti, derisi ya da başka bir parçası kesim ücreti olarak verilemez; deri bir hayır kurumuna bağışlanabilir.", "Kasap 3.000 TL'nin 1.000 TL'sini deriyle düşmeyi öneriyor; dernek ise deriyi burs için bağış olarak istiyor.", "Ücretin tamamı parayla ödenir, deri bağışlanır.",
  **sec("B", "Ücreti parayla ödeyip deriyi derneğe vermek; çünkü kurbanın hiçbir parçası ücret yerine geçmez.", [
    ("Deriyi kasaba verip 2.000 TL ödemek; çünkü kasap hayvanı kesmek için emek harcamıştır.", "Emeğin karşılığını kurbanın parçasıyla ödemeyi uygun sayar."),
    ("Deriyi pazarda satıp parasını harcamak; çünkü kurbanın derisi sahibinin malıdır.", "Sahibinin deriyi kullanabilmesini, satıp gelir elde edebilmesiyle karıştırır."),
    ("Deriyi atıp ücretin tamamını ödemek; çünkü ibadette değerli olan yalnızca ettir.", "Ücret kısmını doğru kurar, derinin de değerlendirilmesi gerektiğini bilmez.")])),
7: on("Bir kişinin kurbanını kendi adına başkasına kestirmesine vekâletle kurban denir.", "Bağışçı İzmir'de, kesim Hakkâri'de ve 'derneğimiz, bağışçı adına' yapılmış.", "Makbuz vekâletle kurban kesimini gösterir.",
  dict(A="Bağış ile adağı karıştırır; makbuzda bir dileğe bağlı söz yoktur.", B="Kurumun hayır derneği olmasına bakar, makbuzda deriden söz edilmediğini görmez.", D="Şükür kurbanı sanır; makbuzda çocuk doğumu değil bayram günü yazılıdır.")),
8: yen("KG15", "okul anketi", "4, 29 ve 34 ile aynı eşit pay sorusu",
  "Bir okulda 60 öğrenciye “Sence kurban niçin kesilir?” diye sorulmuştur. Din kültürü öğretmeni, ibadetin dinî amacını ya da topluma faydasını söyleyen öğrencilerin sayısını bulmak istemektedir.\n\n**Öğretmenin aradığı öğrenci sayısı kaçtır?**",
  sec("B", "44", [("24", "Yalnız dinî amacı sayar, paylaşmanın da kurbanın amacı olduğunu atlar."),
    ("54", "Buzdolabını doldurma cevabını da kurbanın topluma faydası sayar."),
    ("60", "Bütün cevapları kabul eder; gösterişin ibadetin amacıyla çeliştiğini görmez.")]),
  "Kurban, Allah'a yakınlaşmak için kesilir; toplumda yardımlaşmayı güçlendirir. Et biriktirme ve gösteriş bu amaçlardan değildir.",
  "Allah'ın rızası 24, eti paylaşmak 20 öğrenci: 24 + 20 = 44.", "İki uygun cevabı toplam 44 öğrenci vermiştir.",
  uyaran="grafik", gorsel_islev="Cevaplar ve öğrenci sayıları yalnız grafiktedir.",
  g=lambda y: svgyaz(y, C.sutun(["Allah'ın rızası için", "Eti paylaşmak için", "Dolabı doldurmak için", "Çevreye göstermek için"], {"a": [24, 20, 10, 6]}, "Öğrenci sayısı", ymax=25, adim=5, H=250))),
9: on("Hadis, hayvana kesimden önce de kesim sırasında da iyi davranmayı ister.", "I. alanda hayvan güneşte ve susuz, bıçak önünde bileniyor. II. alanda gölge, su ve yem var, bıçak önceden bilenmiş.", "Hadisin istediği iyilik ve rahatlatma II. alanda vardır.",
  **sec("A", "II; çünkü hayvan bekletilirken de kesilirken de korunmuştur.", [
    ("I; çünkü güneşte bekleyen hayvan kesim sırasında daha sakin olur.", "Hayvanın hâlsizliğini rahatlık sanır, susuz bırakmanın eziyet olduğunu görmez."),
    ("I; çünkü bıçağın hayvanın yanında bilenmesi kesimi çabuklaştırır.", "Hadisteki 'bilesin' emrine takılır, 'rahatlatsın' emrini atlar."),
    ("II; çünkü gölgede bekletilen hayvandan daha çok et elde edilir.", "Doğru alanı seçer, gerekçeyi merhamet yerine kazanca bağlar.")])),
10: yen("KG2", "iki komşunun kurbanı", "36 ile aynı dört öge, 40 ile aynı eşleştirme biçimi",
  "Aynı apartmanda oturan Kemal Bey ile Neslihan Hanım kurban ibadetlerini farklı biçimlerde yerine getirmiştir. Bilgiler tabloda verilmiştir.\n\n**İki uygulamada da değişmeyen özellik aşağıdakilerden hangisidir?**",
  sec("B", "İbadet niyetiyle ve bayram günleri içinde kesilmesi", [
    ("Kurbanın türü ve hayvanın kesildiği yer", "İkisi de geçerli kurban olduğu için türün ve yerin aynı olduğunu sanır."),
    ("Kesimi yapan kişi ve hissedarların sayısı", "Vekâletle kesimi ve ortaklığı fark etmez, tabloyu satır satır karşılaştırmaz."),
    ("Kurbanın bayramın aynı gününde kesilmesi", "1. ve 2. günün ikisinin de bayram olmasını 'aynı gün' diye yorumlar.")]),
  "Kurbanın hayvanı, yeri, keseni değişebilir; ibadet niyeti ve bayram günlerinde kesilmesi değişmez.",
  "Kemal Bey: koyun, köy, 1. gün. Neslihan Hanım: sığır hissesi, Kars, 2. gün. İkisi de Allah rızası için ve bayramda.", "Ortak olan niyet ile zamandır.",
  uyaran="tablo", gorsel_islev="İki uygulamanın farkları yalnız tablodan karşılaştırılır.",
  g=lambda y: svgyaz(y, tablo("İki komşunun kurbanı", ["", "Kemal Bey", "Neslihan Hanım"], [["Hayvan", "Koyun", "Sığırın yedide biri"], ["Kesen", "Kendisi", "Vekil olarak dernek"], ["Yer", "Köyü", "Kars"], ["Gün", "Bayramın 1. günü", "Bayramın 2. günü"], ["Niyet", "Allah'ın rızası", "Allah'ın rızası"]], [.2, .38, .42]))),
11: yen("KG14", "ibadet türleri panosu", "ayette yazan sözcüğü bulma; düşünme işi yok",
  "Sınıf panosunda ibadetler, bedenle ya da malla yapılmasına göre gruplanmıştır. Öğretmen panoya " + AYET.KEVSER2 + " ayetini asmış, ayette geçen iki ibadetin de gruplara eklenmesini istemiştir.\n\n**Bu iki ibadetin panodaki yeri aşağıdakilerin hangisinde doğru verilmiştir?**",
  sec("B", "Namaz: I. grup, kurban: II. grup", [
    ("Namaz: II. grup, kurban: I. grup", "Zekât ile orucun hangi gruba örnek olduğunu ters okur."),
    ("Namaz: I. grup, kurban: I. grup", "Kesim işini bedenle yapılan ibadet sayar, kurban için harcanan malı düşünmez."),
    ("Namaz: I. grup, kurban: III. grup", "Kurbanı hac ile birlikte anıldığı için onun grubuna koyar.")]),
  "Oruç bedenle, zekât malla, hac hem bedenle hem malla yapılır; yeni ibadetler bu ölçüye göre yerleşir.",
  "Namaz kişinin kendi bedeniyle kıldığı ibadettir; kurban malıyla yaptığı bir ibadettir, bu yüzden vekâletle de kesilebilir.", "Namaz I., kurban II. gruptadır.",
  uyaran="şema", gorsel_islev="Grupların ölçütü yalnız panodaki örneklerden çıkarılır.",
  g=lambda y: svgyaz(y, C.kartlar([("I. grup", "Bedenle yapılır. Örnek: oruç"), ("II. grup", "Malla yapılır. Örnek: zekât"), ("III. grup", "Hem bedenle hem malla yapılır. Örnek: hac")], cols=3))),
12: yen("KG18", "bayram günlüğü", "44 ile aynı ayet ve aynı 'pahalı kurban' olayı",
  "Aylin'in bayram günlüğü dört numaralı cümleden oluşmaktadır. Kurbanla ilgili bir ayette şöyle buyrulur: " + AYET.HAC37A + "\n\n**Günlükteki hangi cümle, ailenin bu ayetteki düşünceyle hareket ettiğine kanıttır?**",
  sec("D", "4. cümle", [
    ("1. cümle", "Erken kalkıp hazırlanmayı ibadetteki içtenliğin kanıtı sayar."),
    ("2. cümle", "Koyunun küçük olmasını alçak gönüllülük sanır; cümle yalnız bütçeyi anlatır."),
    ("3. cümle", "Paylaşmayı takvanın yerine koyar; cümle niyeti değil dağıtımı anlatır.")]),
  "Ayete göre Allah'a ulaşan et ve kan değil takvadır; kanıt, kişinin niyetini gösteren cümledir.",
  "4. cümlede baba 'Allah'ın hoşnutluğu için kesiyoruz' diyerek niyetini açıklıyor.", "Ayetteki düşünceyi 4. cümle gösterir.",
  uyaran="belge", gorsel_islev="Dört cümle yalnız günlük sayfasındadır.",
  g=lambda y: svgyaz(y, defter("Bayramın birinci günü", ["Sabah erkenden kalkıp bayramlıklarımızı giydik.", "Paramız bu yıl küçük bir koyuna yetti.", "Etin bir bölümünü alt kattaki komşuya götürdüm.", "Babam, “Büyüğü küçüğü önemli değil, Allah'ın hoşnutluğu için kesiyoruz.” dedi."], True))),
13: on("Kurban, Hz. İbrahim ile Hz. İsmail'in Allah'ın emrine gösterdiği bağlılığı hatırlatır.", "Baba emri yerine getirmeye hazırdır, oğul da ona destek olur; Allah, İsmail'in yerine bir kurbanlık verir.", "Olay, kurbana teslimiyet ve Allah'a yakınlaşma anlamı kazandırmıştır.",
  **sec("C", "Allah'ın emrine teslim olmak ve O'na yakınlaşmak", [
    ("Peygamberlerin rüyalarını herkesin uygulaması gerektiği", "Peygambere özgü olan emri bütün insanlar için geçerli sayar."),
    ("İnsanın en sevdiği varlıktan vazgeçmesinin zorunlu olduğu", "Ayette İsmail'in kurtarıldığını atlar, olayı yarıda bırakıp yorumlar."),
    ("Kurbanlığın gökten gelmesi beklenerek hazırlanması", "Olaydaki mucizeyi kurban ibadetinin bir kuralı gibi okur.")])),
14: on("Hanefî mezhebine göre kurban; akıllı, ergen, yolcu olmayan ve nisap miktarı mala sahip Müslümana vaciptir.", "Şemada Müslüman olmak ile akıllı ve ergen olmak yazılı; malî ölçü eksik.", "Boş kutuya nisap miktarı mala sahip olmak yazılır.",
  dict(A="Aile kurmayı ibadet yükümlülüğünün başlangıcı sayar; böyle bir şart yoktur.", B="Kurbanın hac günlerinde kesilmesinden, önce hacca gidilmesi gerektiğini çıkarır.", D="Kurbanlığın satın alınabileceğini düşünmez, hayvan yetiştirmeyi şart sanır.")),
15: on("Koyun ve keçi gibi küçükbaşların yanında sığır, manda ve deve de kurban edilir.", "Arda 'yalnızca koyun ve keçiden olur' diyor; Zeynep'in büyükbaş ortaklığı bilgisi de bunun yanlış olduğunu gösterir.", "Yanlış bilgi veren Arda'dır.",
  dict(B="Büyükbaşa ortak olunamayacağını sanır; oysa yedi kişiye kadar olunabilir.", C="Derinin yalnız kurban sahibinde kalması gerektiğini düşünür.", D="Hasta hayvanın da kurban edilebileceğini sanır, sağlık şartını bilmez.")),
16: on("Büyükbaşa yedi kişi ortak olabilir; deri ücret olarak verilemez; kesim bayram namazından sonra başlar.", "I. yargı D, II. yargı Y, III. yargı Y; ağaçta D – Y – Y yolu izlenir.", "Bu yol 4 numaralı çıkışa götürür.",
  sec("C", "4", [("1", "Üç yargıyı da doğru sayar: D – D – D yolunu izler."), ("3", "III'ü doğru sayar: D – Y – D yolunu izler, namaz–kesim sırasını karıştırır."), ("8", "Ortaklık bilgisini de yanlış sayar: Y – Y – Y yolunu izler.")])["celdiriciler"]),
17: on("Kurban, niyet edildikten ve hayvan rahatlatıldıktan sonra besmeleyle kesilir; ardından et paylaştırılır.", "Boş basamak 'hayvanı rahatlatmak' ile 'eti paylaştırmak' arasındadır.", "Eksik basamak besmele çekerek kesmektir.",
  **sec("B", "Besmele çekerek hayvanı kesmek", [
    ("Pazardan uygun hayvanı seçmek", "Hazırlık işini kesim basamağı sanır; hayvan seçimi niyet ve kesimden öncedir."),
    ("Deriyi bir hayır kurumuna vermek", "Deri ancak kesimden sonra ayrılır; sırayı tersine kurar."),
    ("Hissedarların listesini hazırlamak", "Ortaklık kaydını kesimin parçası sayar; liste kesimden önce yapılır.")])),
18: on("Kurbanlık hayvan sağlıklı olmalı, bir organında belirgin kusur bulunmamalı ve yaş şartını taşımalıdır.", "1. hayvanın gözü görmüyor, 2. hayvan yürüyemiyor, 4. hayvan hasta ve zayıf; 3. hayvan sağlıklı ve iki yaşını doldurmuş.", "Uygun olan 3. hayvandır.",
  dict(A="İneğin büyükbaş olmasını yeterli görür, hastalığı kusur saymaz.", B="Tek gözün görmesini yeterli bulur; bir gözün görmemesi kusurdur.", C="Keçinin türüne bakar, yürüyemeyecek kadar topal olmasını önemsemez.")),
19: on("Koyun ve keçi bir kişi adına, sığır yedi hisseyle kesilebilir; burada her sığıra yedi kişi ortaktır.", "Küçükbaş: 40 + 20 = 60 kişi. Sığır: 6 · 7 = 42 kişi. Toplam: 60 + 42 = 102.", "Köyde 102 kişi kurban kesmiştir.",
  dict(A="Yalnız koyun ve keçileri toplar: 40 + 20 = 60, sığır ortaklarını eklemez.", B="Her sığırı bir kişi sayar: 40 + 20 + 6 = 66 bulur.", C="Yalnız sığır ortaklarını hesaplar: 6 · 7 = 42, küçükbaşları unutur."), secenekler=["60", "66", "42", "102"]),
20: on("Hadis, kesilecek hayvana bile acı çektirmeden, iyilikle davranılmasını ister.", "'Bıçağını iyice bilesin, hayvanını rahatlatsın' sözleri hayvanın acısını azaltmaya yöneliktir.", "Vurgulanan değer hayvanlara merhamettir.",
  **sec("A", "Hayvanlara merhamet", [("Araç gereci koruma", "Bıçağın bilenmesine takılır, bunun hayvan için istendiğini görmez."), ("Çevre temizliği", "Kesim alanı afişi olduğu için temizlik mesajı bekler, hadisin sözüne bakmaz."), ("İşini çabuk bitirme", "Keskin bıçağı hız için sanır; amaç hayvanın acı çekmemesidir.")])),
21: on("Kurban, bayram günlerinde kesilir; bayramdan önce kesilen hayvan kurban yerine geçmez.", "I, II ve III hayvana merhametle ilgili doğru kurallardır; IV bayramdan bir gün önce kesime izin veriyor.", "Doğru olmayan madde IV'tür.",
  dict(B="Bıçağın hayvanın önünde bilenmemesini gereksiz bir ayrıntı sanır.", C="Hayvanların birbirinin kesimini görmesinde sakınca bulmaz.", D="Kesim öncesi hayvanın aç bırakılması gerektiğini düşünür.")),
22: yen("KG8", "dört yetişkin ve çocuk", "'yol ayrımı' kalıbı 47'de de var, gerekçeleri bariz",
  "Diyanet İşleri Başkanlığının Hanefî mezhebini esas alan açıklamasından kurbanın kimlere vacip olduğunu öğrenen Mina, çevresindeki dört Müslümanın Kurban Bayramı günlerindeki durumunu kartlara yazmıştır. Kartlardaki kişilerin hepsi akıl sağlığı yerinde olan kişilerdir.\n\n**Kartlara göre kurban kesmek hangisi için vaciptir?**",
  sec("B", "Sevda Hanım", [
    ("Halil Bey", "Yaşına ve evde olmasına bakar, nisap miktarı malı bulunmadığını atlar."),
    ("Umut", "Miras kalan parayı görür, henüz ergenlik çağına girmediğini hesaba katmaz."),
    ("Yasin Bey", "Malı ve yaşı yeterli bulur, bayramı yolcu olarak geçirdiğini gözden kaçırır.")]),
  "Hanefî mezhebine göre kurban için akıllı ve ergen olmak, nisap miktarı mala sahip olmak ve yolcu olmamak gerekir.",
  "Halil Bey'in malı yetersiz, Umut 8 yaşında, Yasin Bey yolculukta; Sevda Hanım üç şartı da taşıyor.", "Kurban Sevda Hanım için vaciptir.",
  uyaran="belge", gorsel_islev="Kişilerin yaş, mal ve yolculuk durumu yalnız kartlardadır.",
  g=lambda y: svgyaz(y, C.kartlar([("Halil Bey", "41 yaşında, kendi evinde. Birikimi nisap miktarının altında."), ("Sevda Hanım", "35 yaşında, kendi evinde. Birikimi nisap miktarının üstünde."), ("Umut", "8 yaşında, kendi evinde. Miras kalan parası nisabın üstünde."), ("Yasin Bey", "50 yaşında, uzak bir şehirde yolcu. Birikimi nisabın üstünde.")]))),
23: yen("KG18", "ortaklık görüşmesi", "tanımda geçen kavramın adını sorma",
  "Bir kesim yerinin görevlisi, büyükbaş kurbana ortak olmak isteyen dört kişiye niyetlerini sormuştur. Görevli, Hanefî mezhebine göre bütün ortakların ibadet niyetiyle katılması gerektiğini bilmektedir.\n\n**Görevli, hangi kişiyi ortaklığa almadan önce bu konuda uyarmalıdır?**",
  sec("D", "“Kasaptan daha ucuza gelsin diye katılıyorum.” diyen Ferit Bey'i", [
    ("“Bayram kurbanımı kestirmek istiyorum.” diyen Canan Hanım'ı", "Bayram kurbanının ibadet olduğunu gözden kaçırır, uyarıyı herkese gerekli sanır."),
    ("“Kızımın doğumuna şükür için kestireceğim.” diyen Onur Bey'i", "Akikayı ibadet saymaz; oysa o da Allah'a şükür için kesilir."),
    ("“Verdiğim adak sözünü yerine getireceğim.” diyen Zerrin Hanım'ı", "Farklı türde kurban niyetlerini ibadet dışı bir amaç sanır.")]),
  "Kurbanı et kesiminden ayıran, Allah'a yakınlaşma niyetidir; ortakların her birinde bu niyet aranır.",
  "Bayram kurbanı, akika ve adak ibadet niyeti taşır; Ferit Bey'in amacı ucuz et almaktır.", "Uyarılması gereken kişi Ferit Bey'dir."),
24: on("Ayete göre müminin namazı, bütün ibadetleri, yaşamı ve ölümü Allah içindir; kurban da bu ibadetlerden biridir.", "'Diğer ibadetlerim de… âlemlerin Rabbi Allah içindir' sözü kurbanın kim için kesileceğini gösterir.", "Kurban gösteriş için değil Allah rızası için kesilir.",
  **sec("C", "Kurban, insanların övgüsü için değil Allah'ın rızası için kesilmelidir.", [
    ("Kurban kesen kişi, o gün kılacağı namazların yerine getirilmesinden sorumlu olmaz.", "Ayette iki ibadetin yan yana anılmasını birinin ötekinin yerine geçmesi sanır."),
    ("Kurban, ömrün sonuna yaklaşıldığında yerine getirilmesi gereken bir ibadettir.", "'Ölümüm de' sözünü kurbanın zamanıyla ilgili bir bilgi sanır."),
    ("Kurban, ayette adı geçen peygamberden başkasına yüklenmemiş bir ibadettir.", "'Ey Muhammed!' seslenişini emrin yalnız ona özgü olduğu biçiminde okur.")])),
25: on("Kurbanda takva aranır, paylaşma dayanışmayı artırır; bayram kurbanı kesmek için hacda olmak gerekmez.", "I ayetin anlamına uygundur; III paylaşmanın sonucudur; II yanlıştır, çünkü hacca gitmeyen Müslümanlar da kurban keser.", "Doğru yargılar I ve III'tür.",
  dict(A="Ayete dayanan yargıyı bulur, paylaşmanın toplumsal etkisini yargı saymaz.", B="Kurban ile haccın aynı günlerde olmasından kurbanın hacılara özgü olduğunu çıkarır.", D="II'yi doğru sayar, takvayla ilgili I. yargıyı da ayete bağlayamaz.")),
26: yen("KG15", "hayvan pazarında yaş bilgisi", "2 ve 41 ile aynı tavuk/kedi ayrımı",
  "Kurbanlıkta koyun ve keçinin bir, sığır ve mandanın iki, devenin beş yaşını doldurmuş olması aranır. Hayvan pazarında görevli veteriner, sağlıklı dört hayvanın yaşını kulak küpelerinden okumuştur.\n\n**Hangi hayvan yaş bakımından kurbanlık olmaya uygundur?**",
  sec("D", "Koyun", [
    ("Deve", "Dört yaşı büyük bulur, devede beş yaş arandığını uygulamaz."),
    ("Dana", "20 ayı iki yaş sayar; oysa iki yaş 24 aydır."),
    ("Keçi", "Keçinin küçükbaş olmasını yeterli görür, 10 ayın bir yılı doldurmadığını atlar.")]),
  "Her hayvan kendi türünün yaş ölçüsüyle karşılaştırılır; aylar yıla çevrilir (1 yıl = 12 ay, 2 yıl = 24 ay).",
  "Deve 4 yaş < 5 yaş; dana 20 ay < 24 ay; keçi 10 ay < 12 ay; koyun 14 ay > 12 ay.", "Yaşı uygun olan yalnız koyundur.",
  uyaran="belge", gorsel_islev="Hayvanların yaşı yalnız kulak küpelerinde yazılıdır.",
  g=lambda y: svgyaz(y, kupe([("DEVE", "TR 0412", "Yaş: 4 yıl"), ("DANA", "TR 7730", "Yaş: 20 ay"), ("KEÇİ", "TR 1586", "Yaş: 10 ay"), ("KOYUN", "TR 9021", "Yaş: 14 ay")]))),
27: yen("KG13", "üç sokağın ortak kurbanı", "3 ve 28 ile aynı 'yedi hisse' sorusu, sayı görselden okunuyor",
  "Üç sokağın sakinleri büyükbaş kurbana ortak olmak için muhtara başvurmuştur. Her başvuran birer hisse alacak ve muhtar olabildiğince az sayıda sığır alacaktır.\n\n**Muhtar kaç sığır almalıdır ve kaç hisse boş kalır?**",
  sec("D", "5 sığır, 5 boş hisse", [
    ("4 sığır, boş hisse yok", "30 ÷ 7 işleminde kalan 2 kişiyi ortaklığa almayı unutur."),
    ("4 sığır, 2 boş hisse", "Bölmedeki kalanı boş hisse sanır; o 2 kişi açıkta kalmıştır."),
    ("5 sığır, 2 boş hisse", "Sığır sayısını bulur, son hayvandaki dolu hisseyi boş hisse yazar.")]),
  "Bir sığıra en çok yedi kişi ortak olur; herkesin hisse alması için kalan kişilere de bir sığır gerekir.",
  "12 + 8 + 10 = 30 kişi. 30 = 7 · 4 + 2, demek ki 5 sığır gerekir. 5 · 7 − 30 = 5 hisse boş kalır.", "Muhtar 5 sığır alır, 5 hisse boş kalır.",
  uyaran="grafik", gorsel_islev="Sokaklardan başvuran kişi sayısı yalnız grafiktedir.",
  g=lambda y: svgyaz(y, C.sutun(["Çınar Sokağı", "Lale Sokağı", "Pınar Sokağı"], {"a": [12, 8, 10]}, "Başvuran kişi", ymax=14, adim=2, H=240))),
28: on("Bir büyükbaş kurban yedi eşit hisseye bölünür; ödenen tutar, dolu hisse sayısıyla bir hissenin bedelinin çarpımıdır.", "84.000 ÷ 7 = 12.000 TL; tabloda 6 hisse ödenmiş: 6 · 12.000 = 72.000 TL.", "Bugüne kadar 72.000 TL ödenmiştir.",
  dict(A="Bir hissenin bedelini bulur, ödeme yapan altı kişiyle çarpmaz.", B="Boş hisseyi de ödenmiş sayıp kurbanın tam bedelini yazar.", D="Bedeli yediye değil altıya böler: 84.000 ÷ 6 = 14.000 bulur.")),
29: on("Sünnete uygun paylaşımda et üç eşit paya bölünür; bir pay evde kalır, iki pay dışarıya verilir.", "Fişte çıkan et 18 kg: 18 ÷ 3 = 6 kg; 2 · 6 = 12 kg.", "Aile dışındakilere 12 kg et verilir.",
  dict(A="Bir payı bulur, akraba-komşu ile ihtiyaç sahiplerini tek pay sayar.", C="Etin tamamını yazar, ailenin kendi payını ayırmaz.", D="Eti ev ve ev dışı diye ikiye böler: 18 ÷ 2 = 9 bulur.")),
30: on("Kurban etinin akraba, komşu ve ihtiyaç sahipleriyle paylaşılması sünnettir ve yardımlaşmayı güçlendirir.", "Tabloda 18 kg etin tamamı ailede; öteki iki paya 0 kg yazılmış.", "Aile kurbanın paylaşma yönünü gözetmemiştir.",
  **sec("A", "Etin tamamını kendine ayırarak kurbanın paylaşma yönünü göz ardı etmiştir.", [
    ("Komşularının payını ihtiyaç sahiplerine vererek paylaşımın sırasını değiştirmiştir.", "İki satırdaki 0 kg değerlerini okumaz, etin başka paya geçtiğini sanır."),
    ("Payları eşit tutmuş ancak dağıtımı bayramdan sonraya bırakmıştır.", "'Sünnete uygun' sütunundaki 6 kg'ları ailenin yaptığı sanır."),
    ("Kendi payını küçülterek daha çok kişinin etten yararlanmasını sağlamıştır.", "18 kg'ın evde kaldığını değil dışarı verildiğini düşünür.")])),
31: yen("KG6", "aile ajandası", "5 ve 50 ile aynı Zilhicce şeridi",
  "Defne, bayram planlarını ajandasına yazarken arefe gününü boş bırakmış, bu güne de “Kabir ziyareti” yazmak istemiştir.\n\n**Defne, kabir ziyaretini hangi güne yazmalıdır?**",
  sec("D", "Pazar", [
    ("Pazartesi", "Üçüncü günden iki gün geri gider, bayramın ilk gününü arefe sanır."),
    ("Salı", "Bir gün geri gider ve bayramın ikinci gününde durur."),
    ("Çarşamba", "Bayramın üçüncü gününü arefe ile karıştırır, geriye saymaz.")]),
  "Arefe, Kurban Bayramı'nın ilk gününden bir önceki gündür; bilinen günden geriye sayılır.",
  "3. gün çarşamba → 2. gün salı → 1. gün pazartesi → arefe pazar.", "Kabir ziyareti pazar gününe yazılır.",
  uyaran="belge", gorsel_islev="Bayramın üçüncü gününün haftanın hangi günü olduğu yalnız ajandadadır.",
  g=lambda y: svgyaz(y, defter("Haziran ajandam", ["Cuma: Karne günü", "Cumartesi: Kuzenimin nikâhı", "Çarşamba: Bayramın üçüncü günü, dedemin bağında yemek", "Perşembe: Kütüphaneye kitapları geri götür"]))),
32: yen("KG4", "imece ile kurban", "6 ile aynı 'deri bağışlanır' bilgisi, görsel süs",
  "Yedi arkadaşın birlikte kestiği kurbanla ilgili yapılanlar bir deftere sırayla yazılmıştır. Notları okuyan müftülük görevlisi, uygulamalardan birinin kurban ibadetine uymadığını söylemiştir.\n\n**Görevlinin söz ettiği uygulama aşağıdakilerden hangisidir?**",
  sec("A", "Etin bir bölümünün satılıp kasabın ücretinin ödenmesi", [
    ("Bir danaya yedi arkadaşın birden ortak olması", "Büyükbaşta ortaklık sınırının yediden az olduğunu sanır."),
    ("Kesimin bayramın ikinci gününe bırakılması", "Kurbanın yalnız bayramın ilk günü kesilebileceğini düşünür."),
    ("Etin tartılarak ortaklar arasında bölünmesi", "Tartarak eşit bölmeyi alışveriş sanır; oysa bu, hakkı gözetmek içindir.")]),
  "Kurbanın eti satılamaz ve kesim ücreti kurbanın kendisinden karşılanamaz.",
  "Defterde yedi ortak, ikinci gün kesim ve tartarak bölme kurala uygun; etin lokantaya satılması uygun değil.", "Yanlış olan, eti satıp ücreti bununla ödemektir.",
  uyaran="belge", gorsel_islev="Yapılan işler ve sırası yalnız defter sayfasındadır.",
  g=lambda y: svgyaz(y, defter("Kurban defterimiz", ["Yedi arkadaş, iki yaşını doldurmuş bir dana aldık.", "Bayramın ikinci günü namazdan sonra kestirdik.", "On kilo eti lokantaya satıp kasabın ücretini ödedik.", "Kalan eti tartıp yedi ortak arasında böldük.", "Herkes kendi payından komşularına da verdi."], True))),
33: on("Vekâletle kurbanda kesim, bağışçı adına ve yine bayram günlerinde yapılır; et kesimin yapıldığı yerde dağıtılır.", "Bağışçılar İstanbul, Ankara ve Bursa'da; et Van, Muş ve Ağrı köylerinde 35 + 28 + 42 = 105 aileye ulaşmış.", "Tablo, etin uzaktaki ailelere ulaştığını gösterir.",
  kok="Bir dernek, vekâletle kestiği kurbanların bir bölümünü tabloyla kamuoyuna duyurmuştur.\n\n**Tablodaki bilgilerden aşağıdakilerin hangisine ulaşılabilir?**",
  **sec("A", "Kurban eti, bağışçıların yaşadığı şehirlerden uzaktaki ailelere ulaşmıştır.", [
    ("Kurbanların bir bölümü bayram günleri geçtikten sonra kesilmiştir.", "'2. gün' ifadesini bayramın sonrası sanır; tablodaki günlerin hepsi bayramdadır."),
    ("En çok et alan aile, bağışçı sayısının en çok olduğu ildedir.", "Et alan aile sayısını bağışçı sayısı gibi okur; tabloda bağışçı sayısı yoktur."),
    ("Kurbanlar, bağışçıların kendi şehirlerinde kesilip köylere gönderilmiştir.", "Birinci ve ikinci sütunu karıştırır; kesim yeri köylerdir.")])),
34: yen("KG9", "vekâlet formu", "4, 8 ve 29 ile aynı üçte bir hesabı",
  "Nurten Hanım, kurbanını kendi adına kestirmek için bir derneğin internet sayfasındaki formu doldurmuştur. Kesimi Nurten Hanım adına yaptıracak görevli, formda ibadet için gerekli bir bilginin sorulmadığını fark edip onu aramıştır.\n\n**Görevlinin Nurten Hanım'a sorması gereken bilgi aşağıdakilerden hangisidir?**",
  sec("B", "Kurbanın hangi niyetle kesileceği", [
    ("Bağışın hangi yolla ödendiği", "Ödeme bilgisinin formda bulunduğunu görmez, dernek için eksik sanır."),
    ("Kesimin hangi ilde yapılacağı", "Kesim yeri formda Şanlıurfa diye yazılıdır; satırı atlar."),
    ("Kurbana kaç hisseyle katıldığı", "Bir hisse aldığı formda yazılıdır; bağış tutarıyla karıştırır.")]),
  "Vekil, kurbanı sahibi adına ve onun niyetiyle keser; bu yüzden bayram, adak ya da akika kurbanı olduğunu bilmelidir.",
  "Formda ad, hisse, kesim yeri ve ödeme dolu; kurbanın bayram, adak ya da akika kurbanı olduğu hiç sorulmamış.", "Eksik bilgi kurbanın hangi niyetle kesileceğidir.",
  uyaran="belge", gorsel_islev="Hangi bilginin eksik olduğu yalnız formdan görülür.",
  g=lambda y: svgyaz(y, form("VEKÂLET FORMU", [("Adı soyadı:", "Nurten Ak"), ("Hisse sayısı:", "1"), ("Kesim yeri:", "Şanlıurfa"), ("Ödeme:", "Banka kartıyla alındı."), ("Vekâlet onayı:", "Kurbanımın adıma kesilmesi için vekâlet veriyorum.")], sol=110))),
35: yen("KG3", "ilçe belediyesi raporu", "1 ve 9 ile aynı sıcakta susuz bekleyen hayvan",
  "Bir ilçe belediyesi, geçen yıl olmayan bir uygulamayı bu yıl başlatmış ve bayramda suyu, tuvaleti, atık toplama yeri bulunan bir kesim alanı kurmuştur. Belediyenin iki yıla ait kayıtları grafikte verilmiştir.\n\n**Grafikten aşağıdakilerin hangisine ulaşılabilir?**",
  sec("A", "Kesim alanı kurulduktan sonra sokakta kesim de çevre şikâyeti de azalmıştır.", [
    ("Kesim alanı kurulduğu için ilçede kurban kesenlerin sayısı azalmıştır.", "Sokakta kesimin azalmasını kurban kesenlerin azalması sanır; toplam sayı verilmemiştir."),
    ("Çevre şikâyetleri bu yıl, sokakta yapılan kesimlerden daha fazladır.", "Bu yılki 12 ve 8 değerlerini ters okur, sütunları karıştırır."),
    ("Sokakta kesim azalmış, atıklarla ilgili çevre şikâyeti ise değişmemiştir.", "Yalnız ilk sütun çiftini inceler; şikâyet 45'ten 8'e düşmüştür.")]),
  "Kurban ibadeti, çevreye ve başkalarının hakkına zarar vermeden yerine getirilir; yorum grafikteki değişime dayanmalıdır.",
  "Sokakta kesim 60'tan 12'ye, çevre şikâyeti 45'ten 8'e inmiştir.", "İki sayı da kesim alanı kurulduktan sonra azalmıştır.",
  uyaran="grafik", gorsel_islev="İki yılın kayıtları yalnız grafiktedir.",
  g=lambda y: svgyaz(y, C.sutun(["Sokakta kesim", "Çevre şikâyeti"], {"Geçen yıl": [60, 45], "Bu yıl": [12, 8]}, "Kayıt sayısı", ymax=70, adim=10, H=250))),
36: on("Etin paylaştırılması ve derinin bağışlanması kurbandan başkalarının yararlanmasını sağlar.", "1. kart kurbanlığın türünü, 2. kart ortaklığı anlatır; 3. ve 4. kartta fayda başka insanlara ulaşır.", "İstenen kartlar 3 ve 4'tür.",
  dict(A="Etin paylaşımını bulur, bir kişi adına kesilen koyunu da yardım sayar.", B="Kesimin nasıl yapıldığını gösteren kartları yararın kime ulaştığıyla karıştırır.", D="Yedi kişinin ortak olmasını ihtiyaç sahiplerine yardım sanır."), kurgu="KG8"),
37: yen("KG14", "kelime kökü çalışması", "42 ve 45 ile aynı kıssa, tek bilgi soruyor",
  "Türkçe ile din kültürü dersinin ortak çalışmasında öğrenciler, “kurban” sözcüğüyle aynı Arapça kökten gelen sözcükleri incelemiştir.\n\n**Sözcük ailesindeki ortak anlam, kurban ibadetinin hangi yönünü açıklar?**",
  sec("B", "Kişinin Allah'a yakınlaşma isteğini", [
    ("Kişinin malını arttırma çabasını", "Akrabalar arası paylaşımı düşünüp mal ile ilgili bir anlam kurar."),
    ("Kişinin geçmiş hatalarını anlatmasını", "Kurbanı tövbe ile karıştırır; sözcüklerin hiçbiri hata bildirmez."),
    ("Kişinin toplumda tanınma arzusunu", "'Yakın çevre' anlamını insanlar arasında ün kazanmak diye yorumlar.")]),
  "Aynı kökten gelen sözcükler ortak bir anlam taşır; bu anlam yeni sözcüğe uygulanır.",
  "Akraba: yakın olanlar; kurbiyet: yakınlık; takarrüp: yakınlaşma. Ortak anlam 'yakın olmak'tır.", "Kurban, Allah'a yakınlaşmak için yapılan ibadettir.",
  uyaran="tablo", gorsel_islev="Aynı kökten sözcükler ve anlamları yalnız sözlük kartındadır.",
  g=lambda y: svgyaz(y, C.kavram("Aynı kökten gelen sözcükler", [("akraba", "birbirine soyca yakın kişiler"), ("kurbiyet", "yakınlık"), ("takarrüp", "yakına gelme, yaklaşma")]))),
38: yen("KG3", "kesimhane kayıt defteri", "15 ile aynı 'mesaj grubunda yanlış bilgi' kalıbı",
  "Bir kesimhanenin defterinde üç müşterinin kurban kestirme nedeni yazılıdır. Bayram yoğunluğunu azaltmak isteyen görevli, bayramdan sonraya bırakılabilecek kesimleri belirleyecektir.\n\n**Hangi kayıtların kesimi bayram günlerinden sonra da yapılabilir?**",
  sec("A", "I ve II", [
    ("I ve III", "Yükümlü kişinin bayram kurbanını da ertelenebilir sanır, adağı bayrama bağlar."),
    ("II ve III", "Akikanın yalnız bayramda kesilebileceğini düşünür, bayram kurbanını erteler."),
    ("I, II ve III", "Bütün kurban türlerinin aynı zaman kuralına bağlı olduğunu sanır.")]),
  "Akika ve adak kurbanı bayram günlerine bağlı değildir; udhiye (bayram kurbanı) bayram günlerinde kesilir.",
  "I: doğum şükrü, akika. II: gerçekleşen dilek için söz, adak. III: bayram kurbanı, udhiye.", "Bayramdan sonraya bırakılabilecek olanlar I ve II'dir.",
  uyaran="belge", gorsel_islev="Kurbanların kesilme nedeni yalnız kayıt defterindedir.",
  g=lambda y: svgyaz(y, tablo("Kesimhane kayıt defteri", ["Kayıt", "Müşteri", "Kestirme nedeni"], [["I", "Mert Bey", "Oğlu dünyaya geldiği için şükür"], ["II", "Hacer Hanım", "Annesi iyileşirse keseceğine söz vermiş, annesi iyileşmiş."], ["III", "Rasim Bey", "Kurban Bayramı kurbanı"]], [.14, .28, .58]))),
39: on("Kurban etinin paylaşılması, durumu iyi olanla olmayan arasında sevgi ve dayanışma kurar.", "Et, maddi durumu iyi olmayan eve komşudan gelmiş; Ayşe bunu 'bereket' diye karşılamıştır.", "Olay kurbanın dayanışmayı güçlendiren yönünü gösterir.",
  **sec("A", "Farklı durumdaki insanlar arasında dayanışmayı güçlendirmesi", [
    ("Kurban kesen kişinin çevresinde daha saygın görülmesini sağlaması", "Komşunun davranışını övgü kazanma isteğine bağlar; metinde buna dair ipucu yoktur."),
    ("İnsanların kendi ihtiyacını kendisinin karşılamasını öğretmesi", "Bereket sözünü ailenin kendi emeğine bağlar, etin komşudan geldiğini atlar."),
    ("Her ailenin bayramda kurban kesmesinin gerekli olduğunu göstermesi", "Et alan ailenin yükümlü sayıldığını düşünür; yükümlülük malî güce bağlıdır.")])),
40: on("Udhiye bayram kurbanı, adak bir dileğe bağlı sözle kesilen kurban, akika ise doğum şükrü kurbanıdır.", "Udhiye → b (bayram günleri), adak → c (verilen söz), akika → a (çocuk doğumu).", "Doğru eşleştirme 1-b, 2-c, 3-a'dır.",
  dict(A="Udhiye ile adağın yerini değiştirir, bayram kurbanını söze bağlar.", B="Udhiyeyi doğum kurbanı sanır, akikayı bayram kurbanı yapar.", C="Udhiyeyi bilir, adak ile akikanın nedenlerini karıştırır.")),
41: yen("KG2", "iki ibadetin karşılaştırılması", "2 ve 26 ile aynı 'tavuk kurban edilmez' bilgisi",
  "Efe, zekât ile kurbanı Hanefî mezhebine göre karşılaştırmak için iki daireli bir şema çizmiştir. Dairelerin kesiştiği bölgeye iki ibadetin ortak özelliğini yazacaktır.\n\n**Kesişim bölgesine aşağıdakilerden hangisi yazılabilir?**",
  sec("C", "Nisap miktarı mala sahip olanı yükümlü kılar.", [
    ("Belirli bayram günleri içinde yerine getirilir.", "Kurbana özgü zamanı zekât için de geçerli sayar; zekât yıl içinde verilir."),
    ("Belirli türdeki hayvanların kesilmesiyle yapılır.", "Hayvan zekâtını kesim sanır; zekâtta hayvanın kesilmesi gerekmez."),
    ("Malın kırkta birinin ayrılmasıyla yerine getirilir.", "Zekâta özgü oranı kurbana da taşır.")]),
  "Kesişim bölgesine yalnız iki ibadette de bulunan özellik yazılır.",
  "Zekât malın belirli oranını vermektir, kurban bayramda hayvan kesmektir; ikisinde de nisap ölçüsü aranır.", "Hanefî mezhebine göre ortak özellik nisap şartıdır.",
  uyaran="şema", gorsel_islev="Karşılaştırılan özellikler yalnız şemadadır.",
  g=lambda y: svgyaz(y, venn("Zekât", "Kurban", ["Farzdır.", "Yıl içinde verilebilir.", "Mal, para ya da ürün verilir."], ["Hanefîlere göre vaciptir.", "Udhiye bayramda kesilir.", "Hayvan kesilir."]))),
42: on("Kıssanın sonunda Allah, baba ile oğlun teslimiyetinden sonra İsmail'in yerine bir kurbanlık vermiştir (Sâffât suresi, 107. ayet).", "Şemada rüya, oğluna anlatma ve teslimiyet basamakları var; sonuç eksik.", "Son basamağa kurbanlığın gönderilmesi yazılır.",
  **sec("C", "Allah, Hz. İsmail'in yerine büyük bir kurbanlık verir.", [
    ("Hz. İbrahim ile oğlu Kâbe'nin duvarlarını yükseltir.", "Aynı peygamberlerin başka bir olayını bu kıssanın devamı sanır."),
    ("Hz. İbrahim, rüyasının gerçek olmadığını anlar.", "Rüyayı sıradan bir düş sayar; kıssada emir yerine getirilmeye çalışılmıştır."),
    ("Hz. İsmail, babasına başka bir kurbanlık getirir.", "Kurbanlığı kimin verdiğini karıştırır; ayet onun Allah'tan geldiğini bildirir.")])),
43: yen("KG17", "konserve et projesi", "18 ile aynı 'sağlıklı olmalı' bilgisi, şıkları bariz",
  "Bir dernek, vekâletle kesilen kurbanların etinin bir bölümünü kavurma konservesine dönüştürmektedir. Derneğin bir yıllık çalışması zaman çizelgesinde verilmiştir.\n\n**Etin konserveye dönüştürülmesi neyi sağlamıştır?**",
  sec("D", "İhtiyaç sahiplerinin etten yıl boyunca yararlanmasını", [
    ("Kurban kesiminin yılın her ayında yapılabilmesini", "Dağıtımın sürmesini kesimin sürmesi sanır; kesim yalnız haziranda yapılmıştır."),
    ("Derneğin et satarak yeni kurbanlık alabilmesini", "Çizelgede satış yoktur; kurban etinin satılamayacağını da düşünmez."),
    ("Kurban sahiplerinin payının sonradan ödenmesini", "Konservelerin kime gittiğini okumaz, bağışçılara döndüğünü sanır.")]),
  "Kurban bayramda kesilir, ama et saklanarak paylaşma uzun süre devam ettirilebilir.",
  "Kesim haziranda; konserveler ekim, ocak ve martta yurda, deprem bölgesine ve aşevine ulaşmış.", "Konserve, paylaşmanın yıl boyunca sürmesini sağlamıştır.",
  uyaran="belge", gorsel_islev="Kesim ve dağıtım zamanları yalnız çizelgededir.",
  istem="Four equal panels in a row with thin borders showing how preserved meat reaches people during a year. Panel 1: a clean food workshop, sealed metal cans stand in rows on a steel table. Panel 2: a truck with a closed box is parked in front of a student dormitory on an autumn day, yellow leaves on the ground, four plain cardboard boxes next to the truck. Panel 3: a snowy street with container houses, five plain cardboard boxes stacked at a door. Panel 4: a soup kitchen in spring with a large steaming pot and a line of empty bowls on a counter. No people, no animals, no blood, no knives. Leave an empty white strip under each panel.",
  g=lambda y: svgyaz(y, cizelge("Derneğin bir yılı", [("Haziran", "Bayramda kesim; et kavurma konservesi yapıldı."), ("Ekim", "Öğrenci yurduna 400 konserve"), ("Ocak", "Deprem bölgesine 900 konserve"), ("Mart", "Aşevine 300 konserve")]))),
44: on("Ayete göre Allah'a ulaşan, kurbanın eti ve kanı değil kişinin takvasıdır.", "Selim Bey hayvanın büyüklüğüyle övünüyor; ayet ise samimiyeti öne çıkarıyor.", "Davranış, kurbanın gösterişten uzak olması gerektiği ilkesiyle çelişir.",
  **sec("A", "Kurbanın değerini takvada değil hayvanın büyüklüğünde aramıştır.", [
    ("Kurbanlığı bayramdan önce aldığı için ibadetin zamanını kaçırmıştır.", "Satın alma ile kesim zamanını karıştırır; metinde kesimle ilgili bilgi yoktur."),
    ("Pahalı hayvan aldığı için takva sahibi olduğunu kanıtlamıştır.", "Harcanan parayı içtenliğin ölçüsü sayar; ayet bunun tersini vurgular."),
    ("Kurbanını duyurarak bu ibadetin şartlarından birini yerine getirmiştir.", "Paylaşmayı ibadetin duyurulması sanır; böyle bir şart yoktur.")])),
45: yen("KG4", "radyo tiyatrosu", "13 ve 42 ile aynı kıssanın tek bilgisini soruyor",
  "Bir okulun radyo tiyatrosu kulübü, kurban kıssasını anlatan bir metin yazmıştır. Öğretmen, metindeki bir bölümün şu ayete uymadığını söylemiştir: " + AYET.SAFFAT107 + "\n\n**Ayete uymadığı için düzeltilmesi gereken bölüm hangisidir?**",
  sec("D", "4. bölüm", [
    ("1. bölüm", "Emrin rüyayla bildirilmesini yanlış sanır; kıssa böyle başlar."),
    ("2. bölüm", "Babanın oğluna danışmasını emre uymamak diye yorumlar."),
    ("3. bölüm", "Oğulun kabul etmesini ayetteki kurtarılmayla çelişkili sanır; önce teslimiyet, sonra kurtuluş vardır.")]),
  "Ayete göre İsmail'i kurtaran kurbanlığı Allah vermiştir.",
  "4. bölümde kurbanlığı Hz. İbrahim sürüsünden seçiyor; ayet 'Biz… kurbanlık vererek' diyor.", "Düzeltilmesi gereken 4. bölümdür.",
  uyaran="belge", gorsel_islev="Bölümlerin içeriği yalnız metin sayfasındadır.",
  g=lambda y: svgyaz(y, C.afis("RADYO TİYATROSU · KURBAN KISSASI", ["1. bölüm: Hz. İbrahim, rüyasında oğlunu kurban ettiğini görür.", "2. bölüm: Rüyasını oğluna anlatır ve ne düşündüğünü sorar.", "3. bölüm: Oğlu, Allah'ın emrini yerine getirmesini söyler.", "4. bölüm: Hz. İbrahim, oğlunun yerine kendi sürüsünden bir koç seçer."], alt="Anlatıcı metni, 1. taslak"))),
46: on("Kesin farz olmayan ama yerine getirilmesi gereken ibadetlere Hanefî mezhebinde vacip denir.", "Notta 'yerine getirilmesi gereken bir ibadettir' deniyor; akıl, ergenlik ve nisap şartları sayılıyor.", "Kurbanın Hanefî mezhebindeki hükmü vaciptir.",
  sec("C", "Vacip", [("Mubah", "Yapılıp yapılmaması serbest olanla yükümlülük bildiren hükmü karıştırır."), ("Mekruh", "Hoş görülmeyen davranışların adını gerekli bir ibadete verir."), ("Haram", "Yasaklanmış işlerin hükmünü bir ibadet için kullanır.")])["celdiriciler"],
  secenekler=["Mubah", "Mekruh", "Vacip", "Haram"]),
47: yen("KG15", "iki bağış kampanyası", "22 ile aynı 'yol ayrımı' kalıbı",
  "Kurban kesmekle yükümlü olan Fatma Hanım, bu ibadeti yerine getirmek istemekte ama kendisi kurban kestirememektedir. Telefonuna gelen iki kampanyayı incelemektedir.\n\n**Fatma Hanım hangi kampanyayı, hangi gerekçeyle seçmelidir?**",
  sec("D", "II'yi; çünkü kurban, bayramda onun adına kesilecektir.", [
    ("I'i; çünkü okula verilen para kurbanın yerine geçer.", "Sadaka ile kurbanı eş tutar; kurban, bedelini bağışlayarak yerine getirilmez."),
    ("I'i; çünkü kalıcı yardım kurbandan daha önceliklidir.", "İki iyiliği yarıştırır, yükümlü olduğu ibadetin sürdüğünü atlar."),
    ("II'yi; çünkü kurbanın parasını ödemek yeterlidir.", "Doğru kampanyayı seçer, ibadeti yapanın kesim değil ödeme olduğunu sanır.")]),
  "Kurban, belirli günlerde hayvan kesilerek yapılan bir ibadettir; vekâletle kestirilebilir, parasını bağışlamak yerini tutmaz.",
  "I genel bir okul bağışıdır; II'de kurban bağışçı adına bayram günlerinde kesiliyor.", "Yükümlülüğü yerine getiren kampanya II'dir.",
  uyaran="belge", gorsel_islev="Kampanyaların ne sunduğu yalnız mesaj görselindedir.",
  g=lambda y: svgyaz(y, C.sohbet([("I · Eğitim Gönüllüleri", "Köy okulunun çatısı için 9.000 TL bağışlayın. Her bağış bir iyiliktir.", "sol"), ("II · Yardım Eli Derneği", "9.000 TL'lik hisseyle kurbanınız bayramın 1. ve 2. günü sizin adınıza kesilsin, eti köylere ulaşsın.", "sol")], "Gelen mesajlar"))),
48: yen("KG8", "aile bütçesi", "16 ile aynı D/Y ağacı",
  "Koçak ailesi, kurbanını kendi ilçesinde kestirip etini elden dağıtmak istemekte ve bunun için en çok 20.000 TL ayırabilmektedir. İlçe panosunda dört ilan vardır.\n\n**Ailenin bütün isteklerine ve kurbanın şartlarına uyan ilan hangisidir?**",
  sec("B", "II. ilan", [
    ("I. ilan", "Türü ve yeri uygun bulur, 24.000 TL'nin bütçeyi aştığını atlar."),
    ("III. ilan", "Ucuz olmasına bakar, kesimin başka ilde yapılacağını görmez."),
    ("IV. ilan", "Fiyatı ve yeri yeterli sayar, kümes hayvanının kurban edilemeyeceğini unutur.")]),
  "Dört ölçüt birlikte aranır: kurban edilebilen hayvan, ilçede kesim, eti elden alma ve en çok 20.000 TL.",
  "II: 126.000 ÷ 7 = 18.000 TL, ilçede. I 24.000 TL; III başka ilde; IV tavuk.", "Bütün şartları karşılayan II. ilandır.",
  uyaran="belge", gorsel_islev="Fiyat, yer ve hayvan bilgisi yalnız ilanlardadır.",
  g=lambda y: svgyaz(y, C.kartlar([("I. ilan", "Koyun, 24.000 TL. İlçe kesim alanında kesim."), ("II. ilan", "Dana, 126.000 TL. Yedi eşit hisse. İlçe kesim alanında kesim."), ("III. ilan", "Dana hissesi, 13.000 TL. Kesim ve dağıtım Iğdır'da."), ("IV. ilan", "20 tavuk, 6.000 TL. İlçe kesim alanında kesim.")]))),
49: on("Artış, iki yılın deri sayısı farkının bir deriden elde edilen gelirle çarpılmasıyla bulunur.", "2025: 210, 2024: 150 deri; fark 60. 60 · 300 = 18.000 TL.", "Burs miktarı 18.000 TL artmıştır.",
  dict(A="Farkı almadan 2025'in tamamını hesaplar: 210 · 300 = 63.000.", B="Yanlış yılları karşılaştırır: (150 − 120) · 300 = 9.000.", D="İlk ve son yılı karşılaştırır: (210 − 120) · 300 = 27.000.")),
50: on("Arefe bayramdan önceki gündür; kurban kesimi bayramın ilk günü bayram namazından sonra başlar.", "Tabloda 9 Zilhicce arefe, 10 Zilhicce'de namaz ve kesim yazılı. I ve II buna uyuyor; III kesimi arefeye alıyor.", "Doğru olanlar I ve II'dir.",
  dict(A="Kesim başlangıcını bulur, 9. günün yanındaki 'arefe' bilgisini doğrulamaz.", C="III'ü doğru sayar; hacıların Arafat'ta olmasını kesim günü sanır.", D="Arefe sabahı kesime izin verildiğini düşünür, 10. gün satırını okumaz.")),
}
O = {
1: dict(karar="yenile", kurgu="KG4", baglam_alani="kurban pazarı kontrol formu", neden="T2 ile aynı dört hayvanı gruplama",
  kok="Kurban pazarında görevli veteriner, dört hayvan için bir kontrol formu doldurmuştur. Kurbanlıkta koyun ve keçinin bir, sığırın iki yaşını doldurmuş ve sağlıklı olması aranır.",
  parts=[
  ("Formdaki hayvanlardan kurbanlık olabilecek olanı yazınız.", "2 numaralı hayvan (dana).", 2, None),
  ("Uygun olmayan iki hayvan seçip her birinin neden kurbanlık olamayacağını formdaki bilgiyle açıklayınız.", "Koyun topaldır, yürüyememektedir; keçi bir yaşını doldurmamıştır (9 aylık); horoz kurban edilen hayvanlardan değildir (herhangi ikisi).", 4, (2, "Bir hayvanı nedeniyle birlikte yazan ya da iki hayvanı nedensiz yazan cevap 2 puan alır.")),
  ("Satıcı, “Keçim iri görünüyor, yaşına bakmayın.” demektedir. Bu sözün keçiyi kurbanlık yapıp yapmayacağını gerekçesiyle belirtiniz.", "Yapmaz; çünkü verilen ölçüte göre keçinin bir yaşını doldurması gerekir, 9 aylık keçi iri de olsa bu şartı taşımaz.", 3, (1, "“Yapmaz” deyip yaş şartına değinmeyen cevap 1 puan alır."))],
  uyaran="tablo", gorsel_islev="Hayvanların yaşı ve sağlık durumu yalnız formdadır.",
  g=lambda y: svgyaz(y, tablo("Kurban pazarı kontrol formu", ["No", "Hayvan", "Yaş", "Durum"], [["1", "Koyun", "2 yaşında", "Topal, yürüyemiyor"], ["2", "Dana", "2 yıl 3 aylık", "Sağlıklı"], ["3", "Keçi", "9 aylık", "Sağlıklı, iri"], ["4", "Horoz", "1 yaşında", "Sağlıklı"]], [.1, .22, .28, .4]))),
2: dict(karar="yenile", kurgu="KG8", baglam_alani="dede ve torun söyleşisi", neden="dört kavramın tanımını art arda yazdıran ezber soru",
  kok="Üç komşu aynı ay içinde kurban kestirmiştir:\n• Sinan Bey, kızı doğduğu için şükretmek istemiştir.\n• Emine Hanım, “Oğlum askerden sağ salim dönerse kurban keseceğim.” demiş ve oğlu dönmüştür.\n• Hüseyin Bey, kurbanını Kurban Bayramı'nın birinci günü kestirmiştir.",
  parts=[
  ("Üç komşunun kurbanının çeşidini yazınız.", "Sinan Bey: akika; Emine Hanım: adak; Hüseyin Bey: udhiye (bayram kurbanı).", 3, (2, "Kurban çeşitlerinden ikisini doğru yazan cevap 2, yalnız birini yazan cevap 1 puan alır.")),
  ("Emine Hanım'ın kurbanını ötekilerden ayıran özelliği açıklayınız.", "Bir dileğin gerçekleşmesine bağlı olarak söz verilmiştir; dilek gerçekleşince kesilmesi gerekir.", 3, (1, "“Söz verdi” deyip kurbanın dileğin gerçekleşmesine bağlı olduğunu yazmayan cevap 1 puan alır.")),
  ("Üç kurbanın ortak amacını bir cümleyle yazınız.", "Üçü de Allah'a yakınlaşmak ve O'nun rızasını kazanmak için ibadet niyetiyle kesilmiştir.", 2, (1, "“Et dağıtmak” gibi yalnız sonucu yazan cevap 1 puan alır."))]),
3: dict(karar="yenile", kurgu="KG5", baglam_alani="yurt mutfağı", neden="O12 ile aynı üç pay ve toplum faydası soruları", 
  kok="Bir öğrenci yurdunun yöneticisi, bayramda gelen kurban etini mutfak defterine yazmıştır. Et gelmediği haftalarda yemeklerde et kullanılmamaktadır; yurtta 45 öğrenci kalmaktadır.",
  parts=[
  ("Kurban Bayramı'ndan sonra öğrencilerin etli yemek yediği gün sayısının kaç arttığını hesaplayınız.", "8 − 2 = 6 gün artmıştır.", 2, (1, "Defterdeki 8 ve 2 değerlerini yazıp farkı bulmayan cevap 1 puan alır.")),
  ("Bu artışın kurban ibadetinin hangi yönüyle ilgili olduğunu açıklayınız.", "Kurban etinin ihtiyaç sahipleriyle paylaşılmasıyla ilgilidir; paylaşma, et alamayanların da bundan yararlanmasını sağlar.", 3, (1, "Yalnız “yardım” yazıp etin paylaşılmasıyla bağ kurmayan cevap 1 puan alır.")),
  ("Bağışçıların tamamı etlerini kendi dolaplarında saklasaydı defterin nasıl değişeceğini ve bunun toplum açısından sonucunu yazınız.", "Bayramdan sonraki sayı da 2 civarında kalırdı; ihtiyacı olanlar etten yararlanamaz, dayanışma zayıflardı.", 4, (2, "Yalnız defterdeki değişimi ya da yalnız toplumsal sonucu yazan cevap 2 puan alır."))],
  uyaran="tablo", gorsel_islev="Et gelen haftalar ve gün sayıları yalnız defterdedir.",
  g=lambda y: svgyaz(y, form("YURT MUTFAK DEFTERİ", [("Bayramdan önceki ay:", "Etli yemek: 2 gün"), ("Bayram haftası:", "Mahalleden 14 aile kurban eti getirdi."), ("Bayramdan sonraki ay:", "Etli yemek: 8 gün")], sol=160))),
4: dict(karar="onar", kurgu="KG17", parts=[
  ("Ayette birlikte anılan iki ibadeti yazınız.", "Namaz ve kurban.", 2, (1, "İbadetlerden yalnız birini yazan cevap 1 puan alır.")),
  ("Kurban ibadetinin tarihî kökenini, olayları sırasıyla vererek anlatınız.", "Hz. İbrahim rüyasında oğlunu kurban ettiğini görür; bunu oğluna anlatır; ikisi de Allah'ın emrine teslim olur; Allah, Hz. İsmail'in yerine bir kurbanlık verir.", 4, (2, "Rüya ve teslimiyeti yazıp kurbanlık verildiğini yazmayan ya da yalnız sonucu yazan cevap 2 puan alır.")),
  ("Ayetteki “Rabbin için” ifadesinin kurban kesen bir kişinin davranışını nasıl etkilemesi gerektiğini bir örnekle açıklayınız.", "Kurbanı gösteriş için değil Allah'ın rızası için kesmelidir; örneğin hayvanının büyüklüğüyle övünmemelidir.", 3, (1, "“Allah için kesmeli” deyip örnek vermeyen cevap 1 puan alır."))]),
5: dict(karar="onar", kurgu="KG8", istem="Two equal panels side by side with a thin border, the same white sheep waiting in two different yards. Left panel: the sheep is tied to a short rope in the open under a strong midday sun, dry cracked ground, an empty metal bowl lying upside down. Right panel: the sheep stands untied under a wooden roof that gives shade, clean straw on the ground, a full water trough and a pile of green hay next to it. Both sheep are the same size and look calm. No people, no blood, no knives. Leave an empty white strip under each panel.",
  kok="Kurban Bayramı'ndan önce iki farklı yerde bekletilen kurbanlık hayvanlar I ve II numaralı resimlerde gösterilmiştir.",
  parts=[
  ("Hayvana iyi davranılan resmin numarasını, resimden iki ayrıntıyla birlikte yazınız.", "II; hayvan gölgededir, yanında suyu ve yemi vardır.", 3, (2, "Resmi doğru seçip bir ayrıntı yazan cevap 2, ayrıntı yazmayan cevap 1 puan alır.")),
  ("Öteki resimdeki koşulların düzeltilmesi için yapılması gereken iki işi yazınız.", "Hayvan gölgeye alınmalı, önüne su ve yem konulmalıdır.", 2, (1, "Yapılması gerekenlerden yalnız birini yazan cevap 1 puan alır.")),
  ("“Hayvan nasılsa kesilecek, nasıl beklediği önemli değil.” diyen birine kurban ibadetinin amacını kullanarak cevap yazınız.", "Kurban Allah'ın rızası için yapılan bir ibadettir; Peygamberimiz hayvana iyi davranmayı istemiştir. Bu yüzden hayvana kesilene kadar eziyet edilmemelidir.", 4, (2, "Yalnız “hayvana eziyet günahtır” yazıp ibadetin amacıyla ya da Peygamberimizin öğüdüyle bağ kurmayan cevap 2 puan alır."))]),
6: dict(karar="onar", kurgu="KG3", parts=[
  ("Şeritteki 9. ve 10. günlerin adını yazınız.", "9. gün arefe, 10. gün Kurban Bayramı'nın birinci günüdür.", 2, (1, "Günlerden yalnız birinin adını doğru yazan cevap 1 puan alır.")),
  ("Hanefî mezhebine göre kurban kesiminin ne zaman başlayıp ne zaman bittiğini yazınız.", "10. gün bayram namazından sonra başlar, bayramın üçüncü günü (12. gün) akşam vaktinde biter.", 4, (2, "Başlangıç ya da bitişten yalnız birini doğru yazan cevap 2 puan alır.")),
  ("13. gün kurban kesmek isteyen iki kişiden birinin Hanefî, ötekinin Şafiî mezhebine uyduğu biliniyor. Hangisinin kurbanını kestirebileceğini gerekçesiyle yazınız.", "Şafiî mezhebine uyan kişi; çünkü Şafiî mezhebine göre bayramın dördüncü günü (13. gün) de kesim yapılabilir, Hanefî mezhebinde süre üçüncü gün biter.", 3, (1, "Kişiyi doğru yazıp gün sayısını gerekçe göstermeyen cevap 1 puan alır."))]),
7: dict(karar="onar", kurgu="KG13", kok="Bir büyükbaş kurbanlığın bedeli 105.000 TL'dir. Altı arkadaş bu kurbanlığa eşit hisselerle ortak olmak istemektedir.",
  parts=[
  ("Altı arkadaşın bu kurbanlığa ortak olup olamayacağını kuralı yazarak belirtiniz.", "Olabilirler; büyükbaş hayvana yedi kişiye kadar ortak olunabilir, altı bu sınırı aşmaz.", 2, (1, "“Olabilirler” yazıp yedi kişilik sınırı belirtmeyen cevap 1 puan alır.")),
  ("Gruba bir kişi daha katılırsa kişi başına ödenecek tutarın kaç TL azalacağını hesaplayınız.", "105.000 ÷ 6 = 17.500; 105.000 ÷ 7 = 15.000; fark 2.500 TL.", 3, (2, "İki hisse bedelini bulup farkı almayan cevap 2, yalnız bir hisse bedelini bulan cevap 1 puan alır.")),
  ("Aynı arkadaşlardan biri “Koyun daha ucuz, yedi kişi bir koyuna ortak olalım.” demektedir. Bu öneriyi değerlendiriniz.", "Öneri uygun değildir; koyun ve keçi bir kişi adına kurban edilir, ortaklık sığır, manda ve deve içindir.", 3, (1, "“Olmaz” deyip küçükbaşın bir kişi adına kesildiğini yazmayan cevap 1 puan alır."))]),
8: dict(karar="onar", kurgu="KG17", istem="Three equal panels in a row with thin borders and a small arrow between them. Panel 1: a plain smartphone lying on a kitchen table next to a bank card and a cup of tea, city apartment blocks visible through the window. Panel 2: a clean cold room with ten white food boxes stacked neatly on shelves. Panel 3: a stone village house below a snowy mountain, one white food box standing on the doorstep. No people, no animals, no writing or logo on the phone, card or boxes. Leave an empty white strip under each panel.",
  parts=[
  ("Resimlerde anlatılan uygulamanın adını yazınız.", "Vekâletle kurban kesimi.", 2, (1, "“Kurban bağışı” yazıp kesimin başkası adına yapıldığını belirtmeyen cevap 1 puan alır.")),
  ("Bu uygulamanın kurban sahibine ve eti alan aileye sağladığı birer yararı yazınız.", "Kurban sahibi: Kesim imkânı olmadığı hâlde ibadetini yerine getirir. Aile: Uzak bir köyde de olsa kurban etinden yararlanır.", 4, (2, "Yalnız kurban sahibinin ya da yalnız ailenin yararını yazan cevap 2 puan alır.")),
  ("Aile bağışı bayramdan bir hafta sonra yapsaydı bunun bayram kurbanı sayılıp sayılmayacağını gerekçesiyle açıklayınız.", "Sayılmaz; vekâletle de olsa bayram kurbanı bayram günlerinde kesilir. Yapılan bağış sadaka olur.", 3, (1, "“Sayılmaz” yazıp zaman şartını belirtmeyen cevap 1 puan alır."))]),
9: dict(karar="onar", kurgu="KG18", parts=[
  ("Ayete göre Allah'a ulaşanın ne olduğunu ve bunun anlamını kendi cümlenizle yazınız.", "Takva ulaşır; yani kişinin Allah'a saygısı, samimiyeti ve iyi niyeti önemlidir.", 3, (1, "“Takva” sözcüğünü ayetten aktarıp anlamını açıklamayan cevap 1 puan alır.")),
  ("Bu ayete uygun ve aykırı birer kurban davranışı yazınız.", "Uygun: Gücünün yettiği kurbanı Allah rızası için kesmek. Aykırı: Komşulara gösteriş yapmak için pahalı hayvan almak.", 4, (2, "Örneklerden yalnız birini yazan cevap 2 puan alır.")),
  ("“O hâlde kurbanlığın sağlıklı olup olmaması da önemli değildir.” diyen birinin bu ayetten doğru sonuç çıkarıp çıkarmadığını değerlendiriniz.", "Doğru sonuç çıkarmamıştır; ayet niyetin önemini anlatır, kurbanın şartlarını kaldırmaz. Sağlıklı hayvan seçmek de Allah'a saygının gereğidir.", 3, (1, "“Çıkarmamıştır” deyip niyet ile şart arasındaki farkı açıklamayan cevap 1 puan alır."))]),
10: dict(karar="onar", kurgu="KG4", kok="Bir öğrencinin defterinde şu üç cümle yazılıdır:\n(1) Kurban yalnızca koyun ve keçiden olur.\n(2) Kurbanın derisi kesim ücreti olarak kasaba verilebilir.\n(3) Kurban, bayram namazından önce kesilmelidir.",
  parts=[
  ("Üç cümlenin doğrusunu numarasıyla birlikte yazınız.", "(1) Sığır, manda ve deve de kurban edilir. (2) Kurbanın hiçbir parçası ücret olarak verilemez, deri bağışlanabilir. (3) Kurban bayram namazından sonra kesilir.", 6, (2, "Doğru düzeltilen her cümle 2 puandır; “yanlıştır” deyip doğrusunu yazmayan cevap o cümleden puan alamaz.")),
  ("Öğrencinin ikinci hatasının kurban ibadetinin hangi amacına zarar vereceğini açıklayınız.", "Kurban Allah için kesilir ve paylaşılır; parçasını ücret yapmak onu alışveriş malına çevirir, ihtiyaç sahibine ulaşacak faydayı azaltır.", 3, (1, "“Günahtır” gibi yalnız hüküm bildirip amaçla bağ kurmayan cevap 1 puan alır."))]),
11: dict(karar="onar", kurgu="KG5", parts=[
  ("Kaan Bey'in kasaba nasıl cevap vermesi gerektiğini gerekçesiyle yazınız.", "Deriyi ücret olarak veremem, ücretin tamamını parayla öderim; çünkü kurbanın hiçbir parçası ücret olarak verilmez.", 4, (2, "Deriyi vermemesi gerektiğini yazıp gerekçesini açıklamayan cevap 2 puan alır.")),
  ("Kurban derisi için iki uygun kullanım yolu yazınız.", "Hayır kurumuna bağışlamak; evde seccade ya da eşya olarak kullanmak.", 2, (1, "Uygun yollardan yalnız birini yazan cevap 1 puan alır.")),
  ("Kaan Bey ücretin tamamını ödedikten sonra maddi sıkıntı çeken kasaba ayrıca bir miktar et verirse durumun değişip değişmeyeceğini açıklayınız.", "Değişir; bu et ücret değil hediye ya da yardım olur, bu yüzden verilebilir.", 3, (1, "“Verebilir” yazıp etin artık ücret yerine geçmediğini belirtmeyen cevap 1 puan alır."))]),
12: dict(karar="onar", kurgu="KG7", parts=[
  ("Adı yazılmayan dilimin kimlere ait olduğunu yazınız.", "İhtiyaç sahiplerine (yoksullara).", 2, None),
  ("Her dilimin kaç kilogram ete karşılık geldiğini hesaplayınız.", "Dilimler eşittir: 24 ÷ 3 = 8 kg.", 2, (1, "24 ÷ 3 işlemini kurup sonucu yanlış bulan cevap 1 puan alır.")),
  ("Aile o yıl ihtiyaç sahiplerinin payını iki katına çıkarıp öteki iki payı eşit bırakırsa her paya kaç kilogram düşeceğini bulunuz ve bunun kurbanın amacına uygunluğunu yazınız.", "İhtiyaç sahiplerine 16 kg, öteki iki paya 4'er kg düşer. Uygundur; daha çok paylaşmak yardımlaşmayı artırır.", 4, (2, "Yalnız doğru dağılımı (16, 4, 4) ya da yalnız amaca uygunluğu yazan cevap 2 puan alır."))]),
13: dict(karar="onar", kurgu="KG17", parts=[
  ("Hz. İbrahim'in ve Hz. İsmail'in davranışlarından birer örnek vererek ortak değerlerini yazınız.", "Hz. İbrahim emri yerine getirmeye hazırlanmış, Hz. İsmail babasına emri uygulamasını söylemiştir; ortak değer Allah'a teslimiyettir.", 3, (1, "“Teslimiyet” yazıp kıssadan örnek vermeyen cevap 1 puan alır.")),
  ("Ayete göre olayın nasıl sonuçlandığını yazınız.", "Allah büyük bir kurbanlık vererek Hz. İsmail'i kurtarmıştır.", 2, (1, "“İsmail kurtuldu” yazıp kurbanlığı kimin verdiğini belirtmeyen cevap 1 puan alır.")),
  ("Bu kıssanın bugün kurban kesen bir kişiye verdiği mesajı günlük hayattan bir örnekle açıklayınız.", "Kurban Allah'a bağlılığı gösterir; örneğin kişi, malından severek ayırıp kurbanını gösterişsiz kesmeli ve paylaşmalıdır.", 4, (2, "Mesajı yazıp örnek vermeyen cevap 2 puan alır."))]),
14: dict(karar="onar", kurgu="KG8", parts=[
  ("Hanefî mezhebine göre kurbanla yükümlü olmanın dört şartını yazınız.", "Müslüman olmak, akıllı ve ergen olmak, nisap miktarı mala sahip olmak, yolcu olmamak.", 4, (2, "Şartlardan iki ya da üçünü yazan cevap 2, birini yazan cevap 1 puan alır.")),
  ("Komşunun sözünün bu şartlara uyup uymadığını gerekçesiyle değerlendiriniz.", "Uymaz; Ali Bey nisap miktarı mala sahip değildir, kurban ona vacip olmaz ve borçlanması gerekmez.", 4, (2, "“Uymaz” deyip nisap şartıyla bağ kurmayan cevap 2 puan alır.")),
  ("Ali Bey'in kurban kesmeden bayramın paylaşma yönüne nasıl katılabileceğine bir örnek yazınız.", "Kesimde yardım edebilir, etlerin dağıtılmasına katılabilir, akraba ve komşularını ziyaret edebilir vb.", 2, (1, "“Yardım eder” gibi ne yapacağı belirtilmeyen cevap 1 puan alır."))]),
15: dict(karar="yenile", kurgu="KG18", baglam_alani="mahalle görüşleri", neden="T36 ile aynı dört uygulama, simgeyi adlandırma ezberi",
  kok="Bir okul gazetesi, “Kurban ibadeti topluma ne kazandırır?” sorusuna iki okurun verdiği cevabı yayımlamıştır.",
  parts=[
  ("Barış Bey'in görüşünü destekleyen bir bilgiyi mahalle kayıtlarından yazınız.", "Kurban eti 130 ihtiyaç sahibi aileye ulaşmıştır. (Deri bağışıyla 12 öğrenciye burs verilmesi de kabul edilir.)", 2, None),
  ("Tülin Hanım'ın kaygısının hangi davranış için haklı, kurban ibadetinin kendisi için neden haklı olmadığını açıklayınız.", "Kurbanla övünmek ve gösteriş yapmak yanlıştır; ama ibadetin amacı Allah'ın rızası ve paylaşmaktır, gösteriş onun gereği değildir.", 4, (2, "Yalnız gösterişin yanlış olduğunu ya da yalnız ibadetin amacını yazan cevap 2 puan alır.")),
  ("Mahallede gösterişi azaltacak ve paylaşmayı artıracak bir uygulama öneriniz.", "Etler adsız poşetlerle tek yerden dağıtılabilir; ihtiyaç sahibi listesini muhtarlık tutabilir vb.", 3, (1, "Yalnız gösterişi azaltan ya da yalnız paylaşmayı artıran öneri 1 puan alır."))],
  uyaran="belge", gorsel_islev="İki görüş ve mahalle kayıtları yalnız gazete kesitindedir.",
  g=lambda y: svgyaz(y, C.kartlar([("Barış Bey", "Kurban, bizi birbirimize yaklaştırıyor. Paylaştıkça komşularımızı daha iyi tanıyoruz."), ("Tülin Hanım", "Bazıları hayvanının büyüklüğüyle övünüyor. Bence kurban, gösterişten başka bir şeye yaramıyor."), ("Mahalle kayıtları", "Et ulaşan ihtiyaç sahibi aile: 130"), ("Deri bağışı", "Bağış geliriyle burs alan öğrenci: 12")]))),
}
