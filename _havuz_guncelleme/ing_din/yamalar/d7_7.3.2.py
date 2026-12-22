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
# ---- Din 7 · 7.3.2 İslam düşüncesindeki yorum biçimleri ----
BT = []
BO = []
T = {
1: yen("KG3", "konferans programı", "soru işaretli tablo hücresi; 8, 13, 23, 47 ile aynı",
  "Bir üniversite, İslam düşüncesiyle ilgili bir konferans düzenlemiştir. Salonun girişine günün programı asılmıştır.\n\n**Programdaki oturumların hepsi hangi yorum biçimiyle ilgilidir?**",
  sec("B", "İtikadi yorum", [("Fıkhi yorum", "İman konularını ibadet hükmü sanır; programda namaz, oruç gibi bir konu yok."), ("Tasavvufi yorum", "Ahiret konusunu kalbin arınmasıyla karıştırır; oturumlar inancı açıklıyor."), ("Hem fıkhi hem tasavvufi yorum", "Üç başlığı üç ayrı alan sayar; hepsi iman esaslarıyla ilgilidir.")]),
  "İtikadi yorum inanç esaslarını, fıkhi yorum ibadet ve davranış hükümlerini, tasavvufi yorum ahlak ve manevi hayatı ele alır.", "Allah'ın sıfatları, kader ve ahirete iman birer inanç konusudur.", "Oturumların hepsi itikadi yorumla ilgilidir.",
  uyaran="belge", gorsel_islev="Oturum konuları yalnız program afişindedir.",
  g=lambda y: svgyaz(y, C.afis("KONFERANS PROGRAMI", ["10.00 · Allah'ın sıfatları nasıl anlaşılmalı?", "11.30 · Kader ve insanın sorumluluğu", "14.00 · Ahirete imanın delilleri"], alt="Giriş ücretsizdir."))),
2: on("İtikad inançla, fıkıh ibadet ve günlük hayat hükümleriyle, tasavvuf ahlak ve kalple ilgilenir.", "a ibadet ve günlük hayat hükümleri, b inanç esasları, c kalbin arınması ve ahlak.", "Eşleştirme 1-b, 2-a, 3-c'dir.",
  dict(A="İtikadı doğru bulur, fıkıh ile tasavvufun alanlarını değiştirir.", B="Tasavvufu doğru bulur, itikad ile fıkhın alanlarını değiştirir.", C="İtikadı ahlakla, tasavvufu inanç esaslarıyla karıştırır.")),
3: yen("KG3", "imamların yaşam yılları", "'?' hücresine mezhep adı yazdıran ezber; 8, 16, 32 ile aynı",
  "Bir öğrenci, dört fıkıh imamının doğum ve vefat yıllarını hicri takvime göre sıralamıştır. Kimin kimden yüz yüze ders almış olabileceğini araştırmaktadır.\n\n**Bu yıllara göre hangi iki kişi arasında hoca–öğrenci ilişkisi kurulmuş <u>olamaz</u>?**",
  sec("C", "Ebû Hanîfe ile İmam Şâfiî", [("İmam Mâlik ile İmam Şâfiî", "Yaş farkını engel sayar; Mâlik öldüğünde Şâfiî 29 yaşındaydı."), ("İmam Şâfiî ile Ahmed b. Hanbel", "Doğum yılları yakın olduğu için eler; 164–204 arasında ikisi de yaşıyordu."), ("İmam Mâlik ile Ahmed b. Hanbel", "İki yaşam süresinin kesiştiğini görmez; 164–179 arasında ikisi de yaşıyordu.")]),
  "Yüz yüze ders için iki kişinin aynı yıllarda yaşamış olması gerekir.", "Ebû Hanîfe 150'de vefat etmiş, Şâfiî aynı yıl doğmuştur.", "Bu ikisi arasında yüz yüze hoca–öğrenci ilişkisi olamaz.",
  kok_tipi="olumsuz", uyaran="belge", gorsel_islev="Doğum ve vefat yılları yalnız çizelgededir.",
  g=lambda y: svgyaz(y, cizelge("Fıkıh imamları (hicri yıllar)", [("80–150", "Ebû Hanîfe"), ("93–179", "İmam Mâlik"), ("150–204", "İmam Şâfiî"), ("164–241", "Ahmed b. Hanbel")]))),
4: on("Üç yorum biçimi farklı alanlarla ilgilenir ama aynı temel kaynaklara dayanır.", "'Dayandığı kaynak' satırının üç hücresinde de Kur'an ve sünnet yazılı.", "Ortak satır Kur'an ve sünneti gösterir.",
  **sec("B", "Yorum biçimlerinin dayandığı temel kaynakları", [("Yorum biçimlerinin öne çıkan ilgi alanlarını", "'İlgi alanı' satırını seçer; bu satırda üç hücre birbirinden farklıdır."), ("Yorum biçimlerine örnek mezhep ve yolları", "'Örnek' satırını seçer; Mâtürîdîlik, Hanefîlik ve Yesevîlik ayrı adlardır."), ("Yorum biçimlerinin ortaya çıktığı şehirleri", "Tabloda bulunmayan bir satırı varmış gibi okur.")])),
5: on("Tasavvuf; zikir, dua ve sohbetle kalbi arındırmayı ve güzel ahlakı amaçlar.", "Programda Mesnevî sohbeti, zikir meclisi ve gönül kırmamak konusu var.", "Program tasavvufi yorumu çağrıştırır.",
  **sec("C", "Tasavvufi yorum", [("Fıkhi yorum", "Dua ve zikri ibadet hükmü sanır; programda hüküm anlatılmıyor."), ("İtikadi yorum", "Dinî sohbeti inanç dersi sanır; konular kibir, tevazu ve gönül."), ("Kelami yorum", "Sohbeti inanç tartışması sayar; kelam inanç esaslarını delille açıklar.")])),
6: yen("KG9", "yolculukta namaz sorusu", "30 ve 40 ile aynı 'zenginlik' benzetmesi",
  "Şâfiî mezhebine göre ibadet eden Rojda, ailesiyle uzun bir yolculuğa çıkacaktır. Yolda namazını nasıl kılacağını öğrenmek için kütüphaneye gitmiştir.\n\n**Rojda'nın işine en çok hangi kitap yarar?**",
  sec("B", "Şâfiî mezhebine göre hazırlanmış bir ilmihâl", [("Eş'arîliğin iman konularını anlatan bir kelam kitabı", "Eş'arîliğin adını bildiği için seçer; kitap namazı değil inancı açıklar."), ("Mevlânâ'nın hikâyelerinden seçilmiş bir Mesnevî kitabı", "Dinî her kitabı yeterli sayar; Mesnevî gönül eğitimiyle ilgilidir."), ("İmam Şâfiî'nin hayatını anlatan bir yaşam öyküsü", "İmamın adını görür; yaşam öyküsü namazın kılınışını öğretmez.")]),
  "Namazın kılınışıyla ilgili bilgi fıkhın alanıdır; ilmihâl bu bilgileri mezhebe göre verir.", "Rojda Şâfiî mezhebine göre ibadet ediyor ve yolculukta namazı soruyor.", "Aradığı bilgi Şâfiî ilmihâlindedir."),
7: on("Hanefîlik, Mâlikîlik, Şâfiîlik ve Hanbelîlik ibadet hükümlerini açıklayan fıkhi mezheplerdir.", "1, 4, 6 ve 8 numaralı kartlar fıkhi; 2 ve 5 itikadi; 3 ve 7 tasavvufi.", "Fıkıh bölümüne bu dört mezhep konur.",
  dict(B="Mâtürîdîlik ve Eş'arîliği fıkhi sanır; ikisi inanç esaslarını açıklar.", C="Yesevîlik ve Mevlevîliği mezheplerle karıştırır; ikisi tasavvufi yoldur.", D="Hanefîlik ve Hanbelîliği bulur, yanına itikadi ve tasavvufi birer örnek ekler.")),
8: yen("KG15", "dedenin aile defteri", "soru işaretli iki hücre; 1, 3, 47 ile aynı",
  "Efe, dedesinin aile defterinde aşağıdaki bilgileri okuyunca “Bir insan üç ayrı mezhebe birden mi bağlanmış?” diye şaşırmıştır.\n\n**Efe'ye verilecek en doğru açıklama hangisidir?**",
  sec("D", "Çelişki yoktur; üçü farklı alanlara ait olduğu için aynı kişide birleşebilir.", [("Çelişki yoktur; üçü de ibadetlerin yapılışını aynı biçimde açıklar.", "Üç adı da fıkhi sayar; Mâtürîdîlik inançla, Mevlevîlik ahlakla ilgilidir."), ("Çelişki vardır; bir kişi inanç ve ibadette aynı mezhebi seçmelidir.", "İtikadi ve fıkhi mezheplerin ayrı alanlara ait olduğunu bilmez."), ("Çelişki vardır; tasavvufi bir yola giren kişi mezhebinden ayrılır.", "Tasavvufu mezhebin yerine geçen bir seçenek sanır.")]),
  "İtikadi yorum inançla, fıkhi yorum ibadetle, tasavvufi yorum ahlakla ilgilenir; alanları ayrıdır.", "Mâtürîdîlik itikadi, Hanefîlik fıkhi, Mevlevîlik tasavvufidir.", "Üçü aynı kişide çelişmeden birleşebilir.",
  uyaran="belge", gorsel_islev="Dedenin bağlı olduğu yorumlar yalnız defterdedir.",
  g=lambda y: svgyaz(y, form("AİLE DEFTERİ · Dedem", [("İnançta:", "Mâtürîdî mezhebinden"), ("İbadette:", "Hanefî mezhebinden"), ("Gönül eğitiminde:", "Mevlevî yolundan")], sol=150))),
9: on("'İtikad' bir şeye gönülden inanmak demektir; itikadi mezhepler inanç esaslarını açıklar.", "Seda, yorum biçimlerinden birinin adı olan 'itikadi' sözcüğünü arıyor.", "'İtikadi', inançla ilgili demektir.",
  dict(A="Mezheplerin tarih içinde doğmasına bakar, sözcüğün anlamını tarihle bağlar.", B="Fıkhi yorumun alanını itikadi yoruma verir; ibadet hükümleri fıkıhtadır.", C="Tasavvufi yorumun alanını seçer; güzel ahlak tasavvufun konusudur.")),
10: on("Ülkemizde inanç konularında Mâtürîdîlik, ibadet konularında Hanefîlik yaygındır.", "Soruda sıra önce itikadi, sonra fıkhi mezhep olarak istenmiş.", "Cevap Mâtürîdîlik – Hanefîlik'tir.",
  dict(B="İki mezhebi doğru bulur, inanç ve ibadet sırasını tersine çevirir.", C="Sırayı doğru kurar, ülkemizde yaygın olmayan iki mezhebi seçer.", D="İtikadi mezhebi doğru bulur; Mâlikîlik Kuzey ve Batı Afrika'da yaygındır.")),
11: on("Terazi hükmü, kalp iç dünyayı, kitap-göz inancı anlatan simgelerdir.", "I ve II simge–alan ilişkisini doğru kuruyor; III namazı inanç simgesine bağlıyor.", "Namaz fıkhın konusu olduğu için doğru yargılar I ve II'dir.",
  dict(A="Kalp simgesini yalnız sevgi sanır, tasavvufla ilişkisini kuramaz.", C="Teraziyi ticaret simgesi sanıp I'i eler, III'teki hatayı görmez.", D="Kitap simgesini namaz bilgisi veren kitap sanır; namaz fıkhın konusudur.")),
12: on("Hanefîlik, Ebû Hanîfe'nin görüşleri etrafında oluşan fıkhi bir mezheptir.", "Berk'in mesajında Hanefîlik için 'tasavvufi bir yoldur' yazıyor; öteki mesajlar doğru.", "Yanlış bilgi Berk'in mesajındadır.",
  dict(A="Fıkhın yalnız günlük işlerle ilgilendiğini sanır; ibadet hükümleri de fıkıhtadır.", B="Eş'arîliği fıkhi sanır; Aslı'nın yazdığı gibi ikisi de itikadidir.", D="Mezheplerin kaynağının farklı olduğunu düşünür; hepsi Kur'an ve sünnete dayanır.")),
13: yen("KG14", "adların kökeni", "soru işaretli kavram kutusu; 1 ve 50 ile aynı",
  "Bir öğrenci, bazı mezhep ve yolların adlarını, öncülerini ve bu kişilerin yaşadığı şehirleri tabloya yazmıştır. Tablodan adların nasıl oluştuğuna dair bir kural çıkarmak istemektedir.\n\n**Tabloya göre bu adlar nereden gelmektedir?**",
  sec("C", "Öncü kabul edilen kişinin adından", [("Öncünün yaşadığı şehrin adından", "Üçüncü sütunu kural sanır; Kûfe ya da Yesi mezhep adında geçmiyor."), ("Yorumun ele aldığı dinî konudan", "Tabloda olmayan bir özelliği seçer; adlarda inanç ya da ibadet sözcüğü yok."), ("Yorumun en çok yayıldığı bölgeden", "Şehir sütununu yayılma bölgesi sanır; tabloda bu bilgi verilmemiştir.")]),
  "Örneklerin hepsine uyan ortak özellik kuraldır.", "Hanefîlik–Ebû Hanîfe, Eş'arîlik–Eş'arî, Mâlikîlik–İmam Mâlik.", "Adlar öncü kabul edilen kişinin adından gelir.",
  uyaran="tablo", gorsel_islev="Adların öncülerle ilişkisi yalnız tablodadır.",
  g=lambda y: svgyaz(y, tablo("Mezhep ve yollar", ["Adı", "Öncüsü", "Yaşadığı şehir"], [["Hanefîlik", "Ebû Hanîfe", "Kûfe"], ["Mâlikîlik", "İmam Mâlik", "Medine"], ["Eş'arîlik", "Ebü'l-Hasan el-Eş'arî", "Basra"], ["Yesevîlik", "Ahmed Yesevî", "Yesi"]], [.3, .42, .28]))),
14: on("Mezhep, dinin anlaşılmasında ortaya çıkan yorumdur; ayrı bir din değildir.", "I yorum, II ortak kaynak, IV saygı diyor; III mezhepleri din sayıyor.", "Yanlış madde III'tür.",
  dict(B="Mezhebi yorum değil kesin hüküm sanır, bu yüzden I'i eler.", C="Tasavvufi yolların kaynağının farklı olduğunu düşünür; hepsi Kur'an ve sünnete dayanır.", D="Saygıyı başka mezhebe geçmek sanır; saygı uygulamayı değiştirmek değildir.")),
15: on("Mâtürîdîlik itikadi, Hanefîlik fıkhi mezheptir; fıkhi mezhepler ibadet hükümlerini açıklar.", "I. yargı D, II. yargı Y, III. yargı D: ağaçta D – Y – D yolu izlenir.", "Bu yol 3 numaralı çıkışa götürür.",
  dict(A="Hanefîliği tasavvufi sayar: D – D – D yolunu izler.", C="Fıkhın alanını bilmez, III'ü yanlış sayar: D – Y – Y yolunu izler.", D="Mâtürîdîliği itikadi saymaz: Y – Y – D yolunu izler.")),
16: yen("KG4", "sınıflandırma adımları", "'?' yerine imam adı yazdıran akış şeması; 3 ile aynı",
  "Defne, Şâfiîliğin hangi yorum biçimine girdiğini dört adımda bulmaya çalışmış ama yanlış sonuca ulaşmıştır.\n\n**Defne ilk hatayı hangi adımda yapmıştır?**",
  sec("D", "4. adımda", [("1. adımda", "Mezhebin adıyla imamın ilişkisini bilmez; Şâfiîlik İmam Şâfiî'ye dayanır."), ("2. adımda", "Şâfiîliği inanç mezhebi sanır; abdest ve namaz hükümlerini açıklar."), ("3. adımda", "Abdesti ibadetle ilgili görmez; abdest namazın hazırlığıdır.")]),
  "İbadetlerle ilgili hükümleri açıklayan yorum biçimi fıkhi yorumdur.", "İlk üç adım doğru; dördüncüde ibadet hükümleri itikadi yoruma bağlanmış.", "İlk hata 4. adımdadır; sonuç 'fıkhi' olmalıydı.",
  uyaran="belge", gorsel_islev="Defne'nin adımları yalnız defterdedir.",
  g=lambda y: svgyaz(y, defter("ŞÂFİÎLİK HANGİ GRUPTA?", ["Şâfiîlik, İmam Şâfiî'nin görüşlerine dayanır.", "Abdest, namaz ve oruçla ilgili hükümleri açıklar.", "Bunlar ibadetlerle ilgili konulardır.", "İbadet hükümlerini açıklayan yorum itikadi yorumdur."], True))),
17: on("İnanç esaslarını açıklayan mezhepler itikadidir: Mâtürîdîlik ve Eş'arîlik.", "2. kart İmam Mâtürîdî'yi ve inanç esaslarını anlatıyor.", "İtikadi mezhebin kartı 2. karttır.",
  dict(A="Ebû Hanîfe'nin tanınmışlığına bakar; kartta ibadet hükümleri yazıyor.", B="'Hükümleri açıklar' sözünü inanç açıklaması sanır; Mâlikîlik fıkhidir.", C="Gönül eğitimini inançla karıştırır; kart Yesevîliği anlatıyor.")),
18: yen("KG8", "sınıfta ilmihâl köşesi", "44 ile aynı 'yol ayrımı' kalıbı",
  "Hanefî ve Şâfiî öğrencilerin bulunduğu bir sınıfta “İlmihâl Köşesi” hazırlanacaktır. Köşede her öğrencinin kendi mezhebine göre bilgi bulması ve kimsenin ayrı tutulmuş hissetmemesi istenmektedir.\n\n**Bu iki isteği de karşılayan düzenleme hangisidir?**",
  sec("C", "Konuları ortak başlıklarla sıralayıp farklı hükümleri yan yana yazmak", [("Sınıfta çoğunluğun bağlı olduğu mezhebin hükümlerini yazmak", "Çoğunluğu yeterli görür; öteki öğrenciler aradığı bilgiyi bulamaz."), ("Her mezhebe ayrı köşe yapıp öğrencileri bu köşelere ayırmak", "Bilgiyi sağlar, öğrencileri mezheplerine göre böler."), ("Farklı hüküm bulunan konuları köşeden tamamen çıkarmak", "Ayrılık görünmesin diye bilgiyi eksiltir; ilk istek karşılanmaz.")]),
  "Fıkhi mezhepler aynı kaynağa dayanır, ayrıntılarda farklı hükümler verebilir.", "Yan yana yazınca iki mezhebin bilgisi de bulunuyor, başlıklar ortak kalıyor.", "İki isteği karşılayan düzenleme budur."),
19: on("Üç yorum biçiminin kaynağı ve inancı ortak, öncüleri farklıdır.", "Kur'an, sünnet ve Allah'ın birliği satırlarında üç işaret var; öncü âlimler satırında adlar ayrı.", "Aynı kişi tarafından kurulmuş olmaları yazılamaz.",
  dict(A="İlk satırdaki üç işareti okumaz; Kur'an üçünün de temel kaynağıdır.", C="İkinci satırı atlar; sünnete dayanmak üç sütunda da işaretlidir.", D="İnancı yalnız itikadi yorumun özelliği sanır; satırda üç işaret var.")),
20: on("Fıkhi mezhepler, görüşlerine dayanılan imamın adıyla anılır.", "Belgesel Kûfe'de yaşayan Ebû Hanîfe'yi ve öğrencilerini anlatıyor.", "Onun görüşleri çevresinde Hanefîlik oluşmuştur.",
  dict(B="Fıkıh imamlarını karıştırır; Mâlikîlik Medineli İmam Mâlik'e dayanır.", C="Fıkıh imamlarını karıştırır; Şâfiîlik İmam Şâfiî'nin görüşlerine dayanır.", D="İtikadi bir mezhep seçer; Eş'arîlik Ebü'l-Hasan el-Eş'arî'ye dayanır.")),
21: on("Namaz, oruç, zekât ve hacla ilgili hükümler fıkhın konusudur.", "Panodaki dört kitap dört fıkhi mezhebe göre birer ibadeti anlatıyor.", "Ortak konu, ibadet ve günlük hayatla ilgili dinî hükümlerdir.",
  **sec("C", "İbadet ve günlük hayatla ilgili dinî hükümler", [("Gönül eğitimi ve güzel ahlakla ilgili öğütler", "Tasavvufun konusunu seçer; kitap adlarında zikir ya da ahlak geçmiyor."), ("Allah'ın sıfatları gibi inançla ilgili konular", "Mezhep adlarını itikadi sanır; dört kitap da ibadetleri anlatıyor."), ("Mezhep imamlarının hayatı ve yaşadıkları dönem", "Mezhep adını görünce imamın yaşam öyküsünü düşünür.")])),
22: on("Sıfatlar ve ahiret inanç, orucu bozan durumlar ibadet hükmü, kalbin arınması ahlak konusudur.", "Elif inançla, Kaan ibadetle, Defne kalple ilgili konu araştırıyor.", "Sıra İtikadi – Fıkhi – Tasavvufi'dir.",
  dict(A="Elif ile Kaan'ın konularını değiştirir; Allah'ın sıfatları inanç konusudur.", C="Kaan ile Defne'nin konularını değiştirir; orucun hükmü fıkıhtadır.", D="Defne'nin konusunu Elif'e verir, sırayı sondan başa kurar.")),
23: yen("KG7", "kitap sayımı grafiği", "11 ile aynı terazi–kitap–kalp simgeleri",
  "Bir ilçe kütüphanesi, İslam düşüncesiyle ilgili kitaplarını konularına göre saymış ve sonucu grafikte göstermiştir. Hanefîlik ve Mâlikîlik gibi mezheplerin görüşlerini anlatan kitaplar bu sütunlardan birinde sayılmıştır.\n\n**Bu mezheplerin kitaplarının sayıldığı sütunda kaç kitap vardır?**",
  sec("A", "60", [("36", "Mezhepleri gönül eğitimiyle eşler, tasavvuf kitaplarının sütununu okur."), ("24", "Hanefîliği itikadi sanır, inanç esasları sütununu okur."), ("84", "İnanç ve ibadet sütunlarını toplar: 24 + 60 = 84.")]),
  "Hanefîlik ve Mâlikîlik fıkhi mezheptir; fıkıh ibadet hükümlerini açıklar.", "Grafikte 'ibadet hükümleri' sütunu 60 gösteriyor.", "Bu kitaplar 60 kitaplık sütundadır.",
  uyaran="grafik", gorsel_islev="Konulara göre kitap sayıları yalnız grafiktedir.",
  g=lambda y: svgyaz(y, C.sutun(["İnanç esasları", "İbadet hükümleri", "Kalp ve ahlak"], {"a": [24, 60, 36]}, "Kitap sayısı", ymax=70, adim=10, H=245))),
24: on("Yunus Emre, tasavvufi yorumun ülkemizdeki temsilcilerindendir; tasavvuf gönül eğitimini öne çıkarır.", "Dizelerde gönül Allah'ın baktığı yer sayılıyor, gönül yıkmanın ağırlığı anlatılıyor.", "Yorum tasavvufi, konu gönül eğitimi ve güzel ahlaktır.",
  **sec("A", "Tasavvufi – gönül eğitimi ve güzel ahlak", [("Fıkhi – namazın kılınışı ve hükümleri", "İkinci dizedeki 'namaz' sözcüğüne takılır; dize gönül kırmayı anlatıyor."), ("İtikadi – Allah'ın sıfatları ve ahiret", "'Çalab' (Allah) sözcüğünü görünce inanç konusunu seçer."), ("Tasavvufi – zekât ve miras hükümleri", "Yorum biçimini bulur, fıkhın konusunu tasavvufa verir.")])),
25: on("Mezhep imamları kendi görüşlerine güvenmiş, yanılma payını da kabul etmiştir.", "Sözde kendi görüşü için 'yanlış olma ihtimali', karşı görüş için 'doğru olma ihtimali' geçiyor.", "Söz güven ile hoşgörüyü birlikte yansıtır.",
  **sec("C", "Kendi görüşüne güvenirken farklı görüşe saygı duymak", [("Tartışma çıkmasın diye görüşünü açıklamamak", "Hoşgörüyü susmak sanır; İmam 'Benim görüşüm doğrudur' diyor."), ("Kendi görüşünün tartışılmasını kabul etmemek", "Sözün ilk bölümünü okur, 'yanlış olma ihtimali vardır' bölümünü atlar."), ("Karşı görüşü kendi görüşünden üstün tutmak", "Saygıyı görüşünü bırakmak sanır; karşı görüşe 'yanlıştır' diyor.")])),
26: on("Mâtürîdîlik ve Eş'arîlik inanç esaslarını açıklayan itikadi mezheplerdir.", "Planda inanç esaslarını açıklayan mezhepler için 1 ve 2 numaralı raflar ayrılmış.", "Kitaplar 1 ve 2 numaralı raflara konur.",
  dict(B="İki mezhebi fıkhi sanır; 3–6. raflar ibadet hükümlerine ayrılmış.", C="Fıkıh raflarının son ikisini seçer; bu raflarda inanç konusu yok.", D="İki mezhebi tasavvufi yol sanır; 7–9. raflar gönül eğitimine ayrılmış.")),
27: on("Üç yorum biçiminden itikadi ve fıkhi yazılıysa kalan tasavvufi yorumdur.", "Şemada itikadi ve fıkhi yorum adlı; adı yazılmayan kolun örneği Mevlevîlik tasavvufi bir yorumdur.", "Tasavvuf kalbin arınması, güzel ahlak ve manevi hayatla ilgilenir.",
  kok="Bir kavram şemasında İslam düşüncesindeki üç temel yorum biçimi ve bunlara birer örnek verilmiş, üçüncü yorum biçiminin adı yazılmamıştır.\n\n**Şemada adı yazılmayan yorum biçiminin öncelikle ilgilendiği alan aşağıdakilerden hangisidir?**",
  uyaran="şema", gorsel_islev="Hangi yorum biçiminin eksik olduğu yalnız şemadan görülür.",
  g=lambda y: svgyaz(y, C.kavram("İslam düşüncesinde yorum biçimleri", [("İtikadi", "Mâtürîdîlik"), ("Fıkhi", "Hanefîlik"), ("?", "Mevlevîlik")])),
  **sec("B", "Kalbin arınması, güzel ahlak ve manevi hayat", [("Namaz, oruç ve zekât gibi ibadetlerin hükümleri", "Şemada adı yazılı olan fıkhi kolun alanını seçer."), ("Allah'ın sıfatları, kader ve ahiret inancı", "Şemada adı yazılı olan itikadi kolun alanını seçer."), ("Alışveriş, miras ve evlilikle ilgili hükümler", "Günlük hayat hükümlerini ayrı bir yorum sanır; bunlar da fıkıhtadır.")])),
28: on("Fıkhi örnekler 4, itikadi örnekler 2'dir; bütün yorum biçimleri Kur'an ve sünnete dayanır.", "I: 4 = 2 × 2, doğru. II: kalp tasavvufun simgesi, yanlış. III: ortak kök yazılı, doğru.", "Doğru yargılar I ve III'tür.",
  dict(A="Tablonun altındaki 'ortak kök' notunu okumadığı için III'ü eler.", B="Kalp simgesini inançla eşler; tabloda kalp tasavvufi satırındadır.", D="4 ile 2'nin oranını hesaplamaz, II'deki simge hatasını da görmez.")),
29: yen("KG6", "kadı defteri", "21 ile aynı ibadet kitabı künyesi",
  "Osmanlı döneminde şehirlerdeki anlaşmazlıklara kadılar bakar, kararları deftere yazılırdı. Bir müzede sergilenen kadı defterinden üç kaydın özeti aşağıdadır.\n\n**Kadı bu kararları verirken özellikle hangi yorum biçiminden yararlanmıştır?**",
  sec("B", "Fıkhi yorumdan", [("İtikadi yorumdan", "Adaletli kararı inanç konusu sanır; kayıtlarda iman esası geçmiyor."), ("Tasavvufi yorumdan", "Tarafları barıştırmayı gönül eğitimi sanır; kayıtlar hak ve borçla ilgili."), ("İtikadi ve tasavvufi yorumdan", "Fıkhın yalnız namaz ve oruçla ilgilendiğini düşünür.")]),
  "Fıkıh yalnız ibadetleri değil alışveriş, kira ve miras gibi günlük hayat hükümlerini de açıklar.", "Kayıtlarda miras paylaşımı, kira borcu ve kusurlu mal satışı var.", "Kadı fıkhi yorumdan yararlanmıştır.",
  uyaran="belge", gorsel_islev="Kadının baktığı konular yalnız defterdedir.",
  g=lambda y: svgyaz(y, defter("KADI DEFTERİ · özet", ["Babalarından kalan tarlanın kardeşler arasında paylaşılması", "Dükkân kirasını ödemeyen kişinin borcunun belirlenmesi", "Kusuru gizlenerek satılan atın geri verilmesi"], True))),
30: on("Benzetmede orkestra İslam'ı, çalgılar yorumları, ortak nota Kur'an ve sünneti anlatır.", "Farklı çalgılar aynı orkestrada, aynı notayla çalıyor.", "Bir çalgının çıkarılmasıyla daha doğru çalınacağı sonucuna ulaşılamaz.",
  **sec("A", "Çalgı sayısı azaldıkça orkestra daha doğru çalar.", [("Çalgılar aynı notaya bağlı kaldıkça uyum sağlanır.", "Nota kâğıdının ortak kaynağı anlattığını fark etmez."), ("Çalgıların farklı olması müziğe zenginlik katar.", "Farklılığı uyumsuzluk sanır; tabloda farklı çalgılar aynı orkestradadır."), ("Her çalgı aynı orkestranın bir parçasıdır.", "Çalgıları ayrı orkestralar sanır; yorumlar aynı dinin içindedir.")])),
31: on("Tasavvuf, kalbi kötü duygulardan arındırıp güzel ahlakla Allah'a yakınlaşmayı amaçlar.", "Can, yorum biçimlerinden tasavvufun amacını merak ediyor.", "Amaç arınma, güzel ahlak ve Allah'a yakınlaşmadır.",
  **sec("C", "Kalbi arındırıp güzel ahlakla Allah'a yakınlaşmak", [("İnanç esaslarını delillerle açıklayıp savunmak", "İtikadi yorumun görevini tasavvufa verir."), ("İbadetlerin farz ve vaciplerini belirlemek", "Fıkhi yorumun görevini tasavvufa verir."), ("Hadisleri toplayıp güvenilirliğini incelemek", "Hadis ilminin işini tasavvufun amacı sanır.")])),
32: yen("KG15", "yurt odası arkadaşları", "2 ve 43 ile aynı eşleştirme biçimi",
  "Üniversite yurdunda aynı odada kalan Cezayirli Yasir ile Malezyalı İdris, kendi ülkelerinde yaygın olan mezhebe göre ibadet etmektedir. Oda arkadaşları Kerem, mezheplerin yaygın olduğu bölgeleri bir tablodan incelemiştir.\n\n**Tabloya göre Yasir ve İdris'in mezhepleri hangisidir?**",
  sec("B", "Yasir: Mâlikîlik, İdris: Şâfiîlik", [("Yasir: Şâfiîlik, İdris: Mâlikîlik", "Ülkelerin kıtalarını karıştırır; Cezayir Kuzey Afrika'dadır."), ("Yasir: Hanbelîlik, İdris: Şâfiîlik", "Cezayir'i Arabistan yarımadasında sanır."), ("Yasir: Mâlikîlik, İdris: Hanefîlik", "Malezya'yı Orta Asya'da sanır; ülke Güneydoğu Asya'dadır.")]),
  "Fıkhi mezhepler farklı bölgelerde yayılmıştır; ülkenin yeri bulunup tabloyla eşleştirilir.", "Cezayir Kuzey Afrika'da (Mâlikîlik), Malezya Güneydoğu Asya'da (Şâfiîlik).", "Yasir Mâlikî, İdris Şâfiî mezhebine göre ibadet eder.",
  uyaran="tablo", gorsel_islev="Mezheplerin yaygın olduğu bölgeler yalnız tablodadır.",
  g=lambda y: svgyaz(y, tablo("Fıkhi mezheplerin yaygın olduğu bölgeler", ["Mezhep", "Bölge"], [["Hanefîlik", "Türkiye, Balkanlar, Orta Asya"], ["Mâlikîlik", "Kuzey ve Batı Afrika"], ["Şâfiîlik", "Güneydoğu Asya, Doğu Afrika"], ["Hanbelîlik", "Arabistan Yarımadası"]], [.35, .65]))),
33: on("Fıkhi mezhepler temel hükümlerde birleşir, ayrıntılarda farklı yorum yapabilir.", "İki mezhep de abdesti farz sayıyor; kan akmasının etkisinde ayrılıyor.", "Mezhepler temelde birleşip ayrıntıda ayrılabilir.",
  **sec("D", "Mezhepler temel hükümde birleşip ayrıntıda ayrılabilir.", [("Mezhepler ibadetlerin farz oluşunda farklı görüştedir.", "Ayrıntıdaki farkı temel hükme taşır; ikisi de abdesti farz sayıyor."), ("Şâfiî mezhebinde abdesti bozan bir durum yoktur.", "Kan örneğini bütün durumlara geneller; hoca yalnız kandan söz ediyor."), ("Hanefî mezhebi abdest konusunda hadislere başvurmaz.", "Hüküm farkını kaynak farkı sanır; iki mezhep de sünnete dayanır.")])),
34: on("'Fıkıh' sözcüğü bir şeyi derinlemesine bilmek ve anlamak demektir.", "Ayette 'din konusunda köklü ve derin bilgi sahibi olmak' teşvik ediliyor.", "Bu çaba, adı derin anlamadan gelen fıkıhla ilişkilidir.",
  dict(A="Dinî bilgi veren her ilmi uygun görür; siyer Peygamberimizin hayatını anlatır.", B="Derin bilgiyi kalbin derinliği sanır; tasavvuf arınma ve ahlakla ilgilenir.", C="İnanç bilgisini seçer; kelam adı 'derin anlama' değil 'söz' anlamına gelir.")),
35: yen("KG10", "mezhep adlarıyla genelleme", "12, 14 ve 37 ile aynı 'hangi kartta yanlış var' kalıbı",
  "Mezhepleri çalışan Tuna şu genellemeyi yapmıştır: “Adını bir âlimden alan mezheplerin hepsi ibadet hükümlerini açıklar.”\n\n**Tuna'nın genellemesini hangi mezhep çürütür?**",
  sec("A", "Mâtürîdîlik", [("Hanbelîlik", "Adı daha az duyulduğu için farklı sanır; Ahmed b. Hanbel'e dayanan fıkhi mezheptir."), ("Mâlikîlik", "Ülkemizde yaygın olmadığı için seçer; İmam Mâlik'e dayanan fıkhi mezheptir."), ("Şâfiîlik", "İmamın farklı görüşlerine bakar; Şâfiîlik ibadet hükümlerini açıklar.")]),
  "Genellemeyi çürüten örnek, koşula uyan ama sonuca uymayan örnektir.", "Mâtürîdîlik adını İmam Mâtürîdî'den alır, ama ibadet hükümlerini değil inanç esaslarını açıklar.", "Genellemeyi Mâtürîdîlik çürütür."),
36: on("Fıkhi mezheplerin farklı uygulamaları Kur'an ve sünnetin yorumuna dayanır.", "Zehra farklı uygulamayı yanlış saymış; kuzeni Şâfiî mezhebine göre ibadet ettiklerini söylemiş.", "Tutumu doğru değildir, çünkü Şâfiîlik de aynı kaynağa dayanır.",
  **sec("D", "Yanlıştır; çünkü Şâfiîlik de Kur'an ve sünnete dayanır.", [("Doğrudur; çünkü farklı uygulama ibadeti geçersiz yapar.", "Farklı ile yanlışı aynı sayar; iki uygulama da bir delile dayanır."), ("Doğrudur; çünkü misafir gördüğü yanlışı düzeltmelidir.", "Uygulamanın yanlış olduğunu baştan kabul eder, dayanağını sormaz."), ("Yanlıştır; çünkü Şâfiîlik ibadetle ilgili bir mezhep değildir.", "Tutumu doğru değerlendirir, Şâfiîliğin fıkhi mezhep olduğunu bilmez.")])),
37: yen("KG5", "seminer konusunun değişmesi", "12 ile aynı mesaj grubu kalıbı",
  "Bir kültür merkezinde konuşmacı, “Zekât kimlere, ne kadar verilir?” konusunu anlatacaktı. Dinleyicilerin isteği üzerine konu, “Zekât veren insanın kalbi cimrilikten nasıl arınır?” olarak değiştirilmiştir.\n\n**Bu değişiklikle konuşmanın ağırlığı hangi yorum biçiminden hangisine geçmiştir?**",
  sec("A", "Fıkhi yorumdan tasavvufi yoruma", [("Tasavvufi yorumdan fıkhi yoruma", "İki konunun alanını bilir, önceki ile sonrakini yer değiştirir."), ("Fıkhi yorumdan itikadi yoruma", "Kalple ilgili konuyu inanç esası sanır; cimrilikten arınma ahlak konusudur."), ("İtikadi yorumdan tasavvufi yoruma", "Zekâtın miktarını inanç konusu sanır; bu bir ibadet hükmüdür.")]),
  "Aynı ibadet farklı yönlerden ele alınabilir: hükmü fıkhın, kalbe etkisi tasavvufun alanıdır.", "İlk konu kime, ne kadar verileceğini; ikinci konu kalbin arınmasını soruyor.", "Ağırlık fıkhi yorumdan tasavvufi yoruma geçmiştir."),
38: on("Âlimler yeni sorunlara Kur'an ve sünnete dayanarak çözüm üretmiş, bu görüşler zamanla sistemleşmiştir.", "Şemada sorular → yayılma ve yeni sorunlar → âlimlerin çözümleri sırası var.", "Son basamakta mezhepler oluşur.",
  **sec("C", "Âlimlerin görüşleri etrafında mezhepler oluşur.", [("Âlimler bütün konularda tek görüşte birleşir.", "Çözüm üretmeyi görüş birliği sanır; farklı bölgelerde farklı yorumlar doğmuştur."), ("Yeni sorunlar için kaynaklara ek yapılır.", "Yorum ile kaynağı karıştırır; Kur'an ve sünnete ekleme yapılmaz."), ("Müslümanlar soru sormaya gerek duymaz.", "Bir çözümün bütün soruları bitirdiğini sanır; yeni durumlar çıkmaya devam eder.")]),
  gorsel_islev="Sürecin basamakları yalnız şemadadır.",
  g=lambda y: svgyaz(y, C.akis(["Peygamber Efendimiz döneminde sorular ona sorulur.", "Vefatından sonra İslam yayılır, yeni sorunlar çıkar.", "Âlimler Kur'an ve sünnete dayanarak çözüm üretir.", "?"]))),
39: yen("KG14", "kart ayırma anahtarı", "15 ile aynı D/Y ağacı",
  "Bir öğrenci, yorum biçimlerini ayırmak için iki soruluk bir anahtar hazırlamış ve şu yedi kartı bu anahtarla üç kutuya dağıtmıştır: Hanefîlik, Eş'arîlik, Mevlevîlik, Hanbelîlik, Mâtürîdîlik, Yesevîlik, Mâlikîlik.\n\n**Anahtar doğru uygulandığında kutulardaki kart sayıları nasıl olur?**",
  sec("B", "1. kutu: 2, 2. kutu: 3, 3. kutu: 2", [("1. kutu: 3, 2. kutu: 2, 3. kutu: 2", "Mâlikîliği inanç mezhebi sanıp 1. kutuya koyar."), ("1. kutu: 2, 2. kutu: 2, 3. kutu: 3", "Hanbelîliği tasavvufi yol sanıp 3. kutuya koyar."), ("1. kutu: 2, 2. kutu: 4, 3. kutu: 1", "Yesevîliği fıkhi mezhep sanıp 2. kutuya koyar.")]),
  "Anahtarın 1. kutusu itikadi, 2. kutusu fıkhi, 3. kutusu tasavvufi yorumları toplar.", "İtikadi: Eş'arîlik, Mâtürîdîlik. Fıkhi: Hanefîlik, Hanbelîlik, Mâlikîlik. Tasavvufi: Mevlevîlik, Yesevîlik.", "Kutularda 2, 3 ve 2 kart olur.",
  uyaran="belge", gorsel_islev="Ayırma kuralı yalnız anahtar belgesindedir.",
  g=lambda y: svgyaz(y, form("AYIRMA ANAHTARI", [("1. soru", "İnanç esaslarını mı açıklar? Evet: 1. kutu. Hayır: 2. soruya geç."), ("2. soru", "İbadet hükümlerini mi açıklar? Evet: 2. kutu. Hayır: 3. kutu.")], sol=70))),
40: yen("KG12", "hastane benzetmesi", "6 ve 30 ile aynı bütün–parça benzetmesi, '?' kutusu",
  "Sude, yorum biçimlerini bir hastaneye benzetmiştir: “Göz, kalp ve kemik bölümleri ayrı işler yapar ama hepsi aynı hastaneye bağlıdır. İtikadi, fıkhi ve tasavvufi yorumlar da böyledir.” Öğretmeni, benzetmenin güzel olduğunu ama bir yönünün eksik kaldığını söylemiştir.\n\n**Benzetmenin gerçeğe uymayan yönü hangisidir?**",
  sec("D", "Hasta çoğunlukla tek bölüme gider, Müslüman ise üç yorumdan birlikte yararlanabilir.", [("Hastanede bölümler ayrı işler yapar, yorum biçimleri ise aynı konuyu ele alır.", "Yorumların alanlarının ayrı olduğunu bilmez; bu yön benzetmeye uyar."), ("Bölümler tek hastaneye bağlıdır, yorum biçimleri ise ayrı dinlere bağlıdır.", "Yorumları ayrı din sanır; bağlılık yönü benzetmeye uyar."), ("Hastanede birden çok bölüm vardır, yorum biçimi ise bir tanedir.", "İslam düşüncesinde üç temel yorum biçimi olduğunu unutur.")]),
  "Benzetme gerçeğin bir yönünü gösterir; uymadığı yön ayrıca belirtilmelidir.", "Ayrı alan ve ortak bağ uyuyor; hastanın tek bölüme gitmesi uymuyor.", "Bir Müslüman inançta, ibadette ve ahlakta üç yorumdan birlikte yararlanabilir."),
41: on("Ayet, Müslümanların çekişmesinin güçlerini zayıflatacağını bildirir.", "'Birbirinizle çekişmeyin. Sonra gevşersiniz' uyarısı mezhep farklarına da uygulanır.", "Mezhep farkı çekişme sebebi yapılmamalı, birlik korunmalıdır.",
  **sec("C", "Mezhep farkları çekişme sebebi yapılmamalı, birlik korunmalıdır.", [("Çekişmeyi önlemek için herkes aynı mezhebe geçmelidir.", "Birliği tek mezhep sanır; ayet çekişmeyi yasaklıyor, farklılığı değil."), ("Farklı mezheptekiler camilerini ayırıp tartışmadan uzak durmalıdır.", "Çekişmeyi ayrılarak önlemeyi düşünür; bu, birliği zayıflatır."), ("Hangi mezhebin üstün olduğu tartışılıp sonuca bağlanmalıdır.", "Üstünlük yarışının çekişmenin kendisi olduğunu görmez.")])),
42: yen("KG8", "panel konuşmacıları", "dört rengi saymaktan ibaret",
  "Bir okulda yorum biçimlerini tanıtan üç kişilik bir panel yapılacaktır. Her konuşmacı bir mezhep ya da yolu tanıtacak, üç yorum biçiminin her birinden bir örnek yer alacaktır.\n\n**Hangi üçlü bu koşulu sağlar?**",
  sec("C", "Eş'arîlik – Mâlikîlik – Yesevîlik", [("Mâtürîdîlik – Eş'arîlik – Mevlevîlik", "İki itikadi mezhebi farklı türden sanır; fıkhi örnek eksik kalır."), ("Hanefîlik – Şâfiîlik – Yesevîlik", "İki fıkhi mezhebi farklı türden sanır; itikadi örnek eksik kalır."), ("Mâtürîdîlik – Hanefîlik – Hanbelîlik", "Hanbelîliği tasavvufi sanır; tasavvufi örnek eksik kalır.")]),
  "İtikadi, fıkhi ve tasavvufi yorumların her birinden bir örnek gerekir.", "Eş'arîlik itikadi, Mâlikîlik fıkhi, Yesevîlik tasavvufidir.", "Koşulu sağlayan üçlü budur."),
43: on("Kibir ahlakla, Allah'ın sıfatları inançla, yolculukta namaz ibadet hükmüyle ilgilidir.", "Tabloda a kibir, b sıfatlar, c yolculukta namaz sorusu var.", "Eşleştirme 1-b, 2-c, 3-a'dır.",
  dict(A="İtikadı doğru bulur, kibri fıkhın, namazı tasavvufun sorusu sanır.", B="Tasavvufu doğru bulur, namazı inanç, sıfatları fıkıh konusu sanır.", C="Fıkhı doğru bulur, kibri inanç, sıfatları tasavvuf konusu sanır.")),
44: yen("KG18", "hac gözlemleri", "18 ile aynı 'yol ayrımı' kalıbı",
  "Bir gazeteci hac izlenimlerini yazarken “Mezhep farkı, Müslümanların birlikte ibadet etmesine engel değildir.” sonucuna ulaşmıştır. Notlarındaki dört bilgi kartlarda verilmiştir.\n\n**Bu sonucun en güçlü kanıtı hangi karttadır?**",
  sec("B", "II. kartta", [("I. kartta", "Mezheplerin kendi kitaplarının olmasını birlik kanıtı sanır."), ("III. kartta", "Ülke çeşitliliğini görür; kartta ibadet ve mezhep bilgisi yoktur."), ("IV. kartta", "Mezheplerin çokluğunu birlikte ibadetin kanıtı sayar.")]),
  "Bir sonucun kanıtı, sonucun iki ögesini birlikte göstermelidir: mezhep farkı ve birlikte ibadet.", "II. kartta dört mezhepten hacılar aynı imamın arkasında aynı safta duruyor.", "En güçlü kanıt II. karttadır.",
  uyaran="belge", gorsel_islev="Gazetecinin gözlemleri yalnız kartlardadır.",
  g=lambda y: svgyaz(y, C.kartlar([("I", "Kitapçılarda her mezhebe göre yazılmış hac rehberleri satılıyor."), ("II", "Dört mezhepten hacılar aynı imamın arkasında, aynı safta namaz kılıyor."), ("III", "Otelimizde yirmiye yakın ülkeden hacı kalıyor."), ("IV", "Rehberimiz dört fıkhi mezhebin adını ve imamlarını anlattı.")]))),
45: on("İnanç esaslarını açıklayan yorum itikadidir; mezhep imamın adıyla anılır.", "Yazıda İmam Mâtürîdî'nin inanç esaslarını akli delillerle açıkladığı yazıyor.", "Mezhep Mâtürîdîlik, türü itikadidir.",
  dict(B="Mezhebin adını bulur, inanç esaslarını açıklamayı fıkhın işi sanır.", C="Türü bulur, Türkler arasında yaygın olan Hanefîliği imamın mezhebi sanır.", D="İtikadi imamları karıştırır, akli açıklamayı da tasavvufa bağlar.")),
46: on("Şemada yalnız fıkha ait bölüme ibadet ve günlük hayat hükümleri yazılır.", "Ortak alanda kaynak, itikadi bölümde Allah'ın sıfatları yazılı; fıkhi bölüm boş.", "Boş yere orucu bozan ve bozmayan durumlar yazılır.",
  dict(B="Şemanın itikadi bölümünde zaten yazılı olan konuyu yeniden seçer.", C="Üçüncü yorum biçimi olan tasavvufun konusunu fıkha verir.", D="Kesişim bölgesinde yazılı olan ortak özelliği yalnız fıkha ait sanır.")),
47: yen("KG2", "ramazan söyleşisi", "iki '?' kutulu kavram şeması; 8 ile aynı",
  "Bir radyo programında üç konuk oruç üzerine konuşmuştur. Her konuk, oruca kendi uzmanlık alanından bakmıştır.\n\n**Konukların bakış açıları sırasıyla hangi yorum biçimlerine uygundur?**",
  sec("D", "Fıkhi – Tasavvufi – İtikadi", [("Fıkhi – İtikadi – Tasavvufi", "İkinci ve üçüncü konuğu karıştırır; kalbi kötülükten korumak ahlak konusudur."), ("Tasavvufi – Fıkhi – İtikadi", "Birinci ve ikinci konuğu karıştırır; orucu bozan durum hükümdür."), ("İtikadi – Tasavvufi – Fıkhi", "Birinci ve üçüncü konuğu karıştırır; farz oluşa inanmak iman konusudur.")]),
  "Konu aynı kalsa da sorulan yön değişir: hüküm fıkhın, kalp tasavvufun, inanma itikadın alanıdır.", "1. konuk bozan durumları, 2. konuk kalp ve dili, 3. konuk Allah'ın emrine inanmayı anlatıyor.", "Sıra Fıkhi – Tasavvufi – İtikadi'dir.",
  uyaran="belge", gorsel_islev="Konukların sözleri yalnız konuşma görselindedir.",
  g=lambda y: svgyaz(y, C.sohbet([("1. konuk", "İmsaktan iftara kadar bilerek bir şey yemek ya da içmek orucu bozar.", "sol"), ("2. konuk", "Oruç, dili kırıcı sözden, kalbi öfkeden korumayı öğretir.", "sag"), ("3. konuk", "Orucun Allah'ın emri olduğuna inanmak, imanın bir gereğidir.", "sol")], "Ramazan Söyleşisi"))),
48: on("Ülkemizde Hanefîlik yaygındır; Doğu ve Güneydoğu Anadolu'daki bazı illerde Şâfiîlik de yaygındır.", "Ömer fıkhi bir mezhep arıyor; ziyaret ettiği il Diyarbakır.", "Öğrendiği mezhep Şâfiîlik'tir.",
  dict(A="Anadolu'da tanınan bir ad seçer; Mevlevîlik mezhep değil tasavvufi yoldur.", B="Ülkemizde yaygın öteki mezhebi seçer; Mâtürîdîlik itikadidir.", D="Şâfiîlerin inançta çoğunlukla bağlı olduğu mezhebi seçer; Eş'arîlik fıkhi değildir.")),
49: yen("KG3", "hoca ve öğrencileri", "33 ile aynı kan–abdest örneği",
  "Ebû Hanîfe'nin öğrencilerinden Ebû Yûsuf ve İmam Muhammed, bazı konularda hocalarından farklı görüş bildirmiştir. Yine de bu iki âlimin görüşleri Hanefî mezhebinin kitaplarında hocalarınınkiyle birlikte yer alır.\n\n**Bu bilgiden hangi sonuca ulaşılır?**",
  sec("B", "Bir mezhebin içinde de ayrıntılarda farklı yorumlar bulunabilir.", [("Hocasından farklı düşünen öğrenci ayrı bir mezhep kurmuş olur.", "Farklı görüşü ayrılma sayar; iki öğrenci Hanefî mezhebi içinde kalmıştır."), ("Hanefî mezhebinde hocanın görüşü öğrencilerinkinden geçersizdir.", "Farklı görüşün hocanınkini kaldırdığını sanır; kitaplarda birlikte yer alıyor."), ("Öğrenciler Kur'an ve sünnetten ayrı bir kaynak kullanmıştır.", "Görüş farkını kaynak farkı sanır; metinde başka kaynaktan söz edilmiyor.")]),
  "Fıkhi mezhepler ayrıntılarda farklı yoruma açıktır; ortak kaynak ve yöntem mezhebi bir arada tutar.", "Öğrenciler farklı görüş bildirmiş, görüşleri yine Hanefî kitaplarında yer almış.", "Aynı mezhep içinde de farklı yorumlar bulunabilir."),
50: yen("KG7", "kitap adı seçimi", "soru işaretli çark; 13 ile aynı",
  "Bir yayınevi, yeni kitabının içindekiler sayfasını hazırlamış ama kitabın adını henüz belirlememiştir.\n\n**Kitabın bütün bölümlerini kapsayan ad hangisidir?**",
  sec("D", "İslam Düşüncesinde Yorum Biçimleri", [("Dört Fıkıh İmamı ve Mezhepleri", "Yalnız ikinci bölümü kapsayan adı seçer."), ("Anadolu'da Tasavvuf Büyükleri", "Yalnız üçüncü bölümü kapsayan adı seçer."), ("İman Esasları ve Delilleri", "Yalnız birinci bölümün konusunu kapsayan adı seçer.")]),
  "Kapsayan ad, bölümlerin ortak üst kavramını taşır.", "1. bölüm itikadi, 2. bölüm fıkhi, 3. bölüm tasavvufi yorumla ilgili.", "Üçünün üst kavramı İslam düşüncesinde yorum biçimleridir.",
  uyaran="belge", gorsel_islev="Kitabın bölümleri yalnız içindekiler sayfasındadır.",
  g=lambda y: svgyaz(y, defter("İÇİNDEKİLER", ["Bölüm: İmam Mâtürîdî ve Eş'arî'nin inanç açıklamaları", "Bölüm: Ebû Hanîfe'den Ahmed b. Hanbel'e ibadet hükümleri", "Bölüm: Yesevî ve Mevlânâ'da gönül eğitimi"], True))),
}
O = {
1: dict(karar="onar", kurgu="KG7", parts=[
  ("Diyagramdaki üç ana kolun adını simgelerine bakarak yazınız.", "Kitap-göz: itikadi; terazi: fıkhi; kalp: tasavvufi.", 3, (1, "Simgesine uygun yazılan her ad 1 puandır.")),
  ("1–6 numaralı kutulara yazılması gereken mezhepleri yazınız.", "1-2: Mâtürîdîlik, Eş'arîlik; 3-6: Hanefîlik, Mâlikîlik, Şâfiîlik, Hanbelîlik.", 6, (1, "Doğru kola yazılan her mezhep 1 puandır; aynı kolda sıra önemli değildir.")),
  ("“Vahdet” adlı bir kitabın kapağında yalnız “ibadetlerin hükümleri” yazdığını düşününüz. Kitabın hangi kola konulacağını gerekçesiyle belirtiniz.", "Fıkhi kola; ibadet hükümlerini fıkıh açıklar, kitabın adı değil konusu belirleyicidir.", 3, (1, "“Fıkhi” yazıp konusuna dayandırmayan cevap 1 puan alır."))]),
2: dict(karar="yenile", kurgu="KG2", baglam_alani="hastane ziyareti sohbeti", neden="üç tanımı ezberden yazdırıyor",
  kok="Dedesini hastanede ziyaret eden Gökçe, ailesinin namaz hakkında üç ayrı şey söylediğini fark etmiş ve sözleri kartlara yazmıştır.",
  parts=[
  ("Her sözün hangi yorum biçimiyle ilgili olduğunu yazınız.", "Annesi: fıkhi; dedesi: tasavvufi; babası: itikadi.", 3, (1, "Doğru yazılan her yorum biçimi 1 puandır.")),
  ("Babasının sözünü seçtiğiniz yorum biçimine bağlayan ipucunu açıklayınız.", "Namazın Allah'ın emri olduğuna inanmaktan söz ediyor; inanmak iman konusudur, bu da itikadi yorumun alanıdır.", 3, (1, "“İnanç” yazıp cümledeki ipucunu göstermeyen cevap 1 puan alır.")),
  ("Oruç konusunda fıkhi ve tasavvufi yoruma birer cümle örneği yazınız.", "Fıkhi: “Bilerek yemek orucu bozar.” Tasavvufi: “Oruç, kalbi öfkeden korumayı öğretir.”", 4, (2, "Yorum biçimlerinden yalnız birine uygun cümle yazan cevap 2 puan alır."))],
  uyaran="belge", gorsel_islev="Aile üyelerinin sözleri yalnız kartlardadır.",
  g=lambda y: svgyaz(y, C.kartlar([("Annesi", "Ayakta duramayan hasta, namazını oturarak kılabilir."), ("Dedesi", "Namazda kalbim yumuşuyor, kırgınlıklarımı bırakıyorum."), ("Babası", "Namazın Allah'ın emri olduğuna inanmak imanımızın gereğidir.")], cols=3))),
3: dict(karar="onar", kurgu="KG3", parts=[
  ("Raftaki etiketlere bakarak bu mezheplerin hangi yorum biçimine ait olduğunu yazınız.", "Fıkhi yorum biçimine.", 2, (1, "“İbadetle ilgili” yazıp yorum biçiminin adını vermeyen cevap 1 puan alır.")),
  ("Her mezhebin dayandığı imamı yazınız.", "Hanefîlik: Ebû Hanîfe; Mâlikîlik: İmam Mâlik; Şâfiîlik: İmam Şâfiî; Hanbelîlik: Ahmed b. Hanbel.", 4, (1, "Doğru eşleştirilen her imam 1 puandır.")),
  ("Kütüphaneciye Eş'arîlikle ilgili bir kitap gelse bu rafa konulup konulmayacağını gerekçesiyle yazınız.", "Konulmaz; Eş'arîlik inanç esaslarını açıklayan itikadi bir mezheptir, raf fıkhi mezheplere ayrılmıştır.", 3, (1, "“Konulmaz” yazıp Eş'arîliğin türünü belirtmeyen cevap 1 puan alır."))]),
4: dict(karar="onar", kurgu="KG12", parts=[
  ("Sağdaki kutulara her simgenin anlattığı yorum biçimini yazınız.", "Kitap-göz: itikadi; terazi: fıkhi; kalp: tasavvufi.", 3, (1, "Doğru yazılan her yorum biçimi 1 puandır.")),
  ("Terazi simgesinin fıkhi yorum için neden seçildiğini açıklayınız.", "Fıkıh, davranışları ölçüp helal, haram, farz gibi hükümlerini belirler; terazi de ölçmeyi anlatır.", 3, (1, "“Adalet için” yazıp davranışların hükmüyle ilişki kurmayan cevap 1 puan alır.")),
  ("Tasavvufi yorum için kalp yerine kullanılabilecek bir simge önerip nedenini yazınız.", "Ayna; tasavvuf kalbi bir ayna gibi temizleyip parlatmayı amaçlar.", 3, (1, "Simgeyi yazıp arınma ya da ahlakla ilişkisini açıklamayan cevap 1 puan alır."))]),
5: dict(karar="onar", kurgu="KG15", parts=[
  ("Ülkemizde yaygın olan itikadi ve fıkhi mezhepleri yazınız.", "İtikadi: Mâtürîdîlik; fıkhi: Hanefîlik.", 4, (2, "Mezheplerden yalnız birini türüyle doğru yazan cevap 2 puan alır.")),
  ("Ülkemizin bazı illerinde yaygın olan öteki fıkhi mezhebi ve bölgeyi yazınız.", "Şâfiîlik; Doğu ve Güneydoğu Anadolu.", 2, (1, "Yalnız mezhebi ya da yalnız bölgeyi yazan cevap 1 puan alır.")),
  ("Bir kişinin hem Mâtürîdî hem Hanefî olabilmesinin nedenini açıklayınız.", "Mâtürîdîlik inanç, Hanefîlik ibadet konularını açıklar; alanları ayrı olduğu için aynı kişide birleşebilir.", 3, (1, "“İkisi de mezhep” yazıp alan farkını belirtmeyen cevap 1 puan alır."))]),
6: dict(karar="onar", kurgu="KG2", parts=[
  ("Dairelerin ortak alanına yazılabilecek iki özelliği yazınız.", "Kur'an ve sünnete dayanmaları; Allah'ın birliğine ve ahirete inanmaları.", 4, (2, "Ortak özelliklerden yalnız birini yazan cevap 2 puan alır.")),
  ("Her dairenin kendine özgü kısmına birer konu örneği yazınız.", "İtikadi: Allah'ın sıfatları; fıkhi: orucu bozan durumlar; tasavvufi: kibirden kurtulmak.", 3, (1, "Doğru daireye yazılan her örnek 1 puandır.")),
  ("Üç dairenin hiç kesişmeyecek biçimde çizilmesinin neden yanlış olacağını açıklayınız.", "Yorumların ayrı kaynaklara dayandığı ya da ayrı dinler olduğu sanılırdı; oysa kaynakları ve inanç esasları ortaktır.", 3, (1, "“Ortak yönleri var” yazıp ortak yönü adlandırmayan cevap 1 puan alır."))]),
7: dict(karar="onar", kurgu="KG3", istem="A quiet reading room of an old Anatolian dervish lodge, seen from the front, with no people in it. In the centre a low carved wooden X-shaped book stand holding one open book with blank pages. To the right of the stand a lit brass oil lamp with a warm glow, to the left a string of dark green prayer beads lying on a small cushion. Behind them a plain whitewashed wall with one arched window showing evening light, a simple red and blue kilim on the wooden floor. Leave the upper wall area empty. No people, no portraits, no calligraphy, no writing.",
  parts=[
  ("Resmin çağrıştırdığı yorum biçimini ve bu yorumun temel amacını yazınız.", "Tasavvufi yorum; kalbi arındırıp güzel ahlakla Allah'a yakınlaşmak.", 4, (2, "Yalnız yorum biçimini ya da yalnız amacını yazan cevap 2 puan alır.")),
  ("Ülkemizde tanınan iki tasavvuf büyüğünün adını yazınız.", "Ahmed Yesevî, Mevlânâ, Yunus Emre, Hacı Bektaş Velî (ikisi yeterli).", 2, (1, "Adlardan yalnız birini doğru yazan cevap 1 puan alır.")),
  ("Tasavvufun öğrettiği bir güzel davranışın sınıfınızda nasıl yaşanabileceğini örnekle yazınız.", "Gönül kırmamak: Oyunda hata yapan arkadaşına kızmak yerine onu yüreklendirmek.", 3, (1, "Davranışın adını yazıp sınıftan örnek vermeyen cevap 1 puan alır."))]),
8: dict(karar="yenile", kurgu="KG4", baglam_alani="sergi etiketleri denetimi", neden="O1 ile aynı üç sütunlu doldurma işi",
  kok="Bir sergi için hazırlanan etiketler asılmadan önce denetlenmektedir. Her etikette yorumun adı, öncüsü ve türü yazılıdır; etiketlerin ikisinde hata vardır.",
  parts=[
  ("Hatalı iki etiketin numarasını yazınız.", "2 ve 4.", 2, (1, "Numaralardan yalnız biri doğruysa 1 puan verilir.")),
  ("Her hatanın öncüyle mi, türle mi ilgili olduğunu belirterek etiketi düzeltiniz.", "2: tür hatalı, Eş'arîlik itikadidir. 4: öncü hatalı, Hanbelîliğin öncüsü Ahmed b. Hanbel'dir.", 4, (2, "Etiketlerden yalnız birini doğru düzelten cevap 2 puan alır.")),
  ("2. etiket düzeltilmeden asılsaydı ziyaretçinin Eş'arîlikten hangi konuda bilgi bekleyeceğini açıklayınız.", "İbadet hükümlerini bekler, ama Eş'arîlik inanç esaslarını açıkladığı için aradığını bulamazdı.", 3, (1, "“Yanlış bilgi öğrenir” yazıp beklenen konuyu belirtmeyen cevap 1 puan alır."))],
  uyaran="tablo", gorsel_islev="Etiketlerdeki bilgiler yalnız tablodadır.",
  g=lambda y: svgyaz(y, tablo("Sergi etiketleri", ["Etiket", "Adı", "Öncüsü", "Türü"], [["1", "Mevlevîlik", "Mevlânâ", "Tasavvufi"], ["2", "Eş'arîlik", "Ebü'l-Hasan el-Eş'arî", "Fıkhi"], ["3", "Şâfiîlik", "İmam Şâfiî", "Fıkhi"], ["4", "Hanbelîlik", "Ebû Hanîfe", "Fıkhi"]], [.15, .26, .37, .22]))),
9: dict(karar="yenile", kurgu="KG3", baglam_alani="kütüphane ödünç kayıtları", neden="T22 ile birebir aynı üç öğrenci",
  kok="Bir okul kütüphanesi, bir ay içinde ödünç alınan din kitaplarını yorum biçimlerine göre saymış ve sonucu grafikte göstermiştir.",
  parts=[
  ("En çok ödünç alınan kitapların hangi yorum biçimine ait olduğunu ve bu yorumun alanını yazınız.", "Fıkhi yorum; ibadet ve günlük hayatla ilgili hükümler.", 3, (1, "Yalnız yorum biçimini ya da yalnız alanını yazan cevap 1 puan alır.")),
  ("Sayımın ramazan ayında yapıldığını düşünerek sonucun nedenini açıklayınız.", "Ramazanda öğrenciler oruç, iftar, zekât ve teravihle ilgili hükümleri merak eder; bu bilgiler fıkıh kitaplarındadır.", 3, (1, "“Ramazan olduğu için” yazıp ibadet hükümleriyle ilişki kurmayan cevap 1 puan alır.")),
  ("Tasavvufla ilgili kitapların okunmasını artıracak bir raf başlığı önerip nedenini yazınız.", "“Öfkemi nasıl yenerim?” Tasavvuf kalbin arınmasıyla ilgilendiği için öğrencinin yaşadığı bir soruna seslenir.", 3, (1, "Başlığı yazıp tasavvufun alanıyla ilişkisini açıklamayan cevap 1 puan alır."))],
  uyaran="grafik", gorsel_islev="Yorum biçimlerine göre ödünç sayıları yalnız grafiktedir.",
  g=lambda y: svgyaz(y, C.sutun(["İtikadi", "Fıkhi", "Tasavvufi"], {"a": [12, 34, 9]}, "Ödünç alınan kitap", ymax=40, adim=10, H=240))),
10: dict(karar="onar", kurgu="KG1", parts=[
  ("Bu örnekte mezheplerin birleştiği ve ayrıldığı noktaları yazınız.", "Birleştikleri nokta abdestin farz oluşu; ayrıldıkları nokta kan akmasının abdesti bozup bozmaması.", 4, (2, "Yalnız birleştikleri ya da yalnız ayrıldıkları noktayı yazan cevap 2 puan alır.")),
  ("Bu örnekten mezhep farklılıklarıyla ilgili bir sonuç çıkarınız.", "Mezhepler temel hükümlerde birleşir, ayrıntılarda farklı yorum yapabilir.", 3, (1, "Örneği tekrar edip genel bir sonuca ulaşmayan cevap 1 puan alır.")),
  ("Abdestliyken elindeki yaradan kan akan biri Hanefî, öteki Şâfiî iki öğrencinin namazdan önce ne yapacağını mezheplerine göre yazınız.", "Hanefî öğrenci yeniden abdest alır; Şâfiî öğrenci kanı temizler, bu yüzden abdestini yenilemesi gerekmez.", 4, (2, "Öğrencilerden yalnız birinin durumunu doğru yazan cevap 2 puan alır."))]),
11: dict(karar="onar", kurgu="KG12", kok="Bir öğretmen, İslam düşüncesindeki yorum biçimlerini bir halının resmiyle anlatmıştır. Halıda birbirinden farklı desenler vardır; hepsi aynı iple tek bir halı olarak dokunmuştur.", istem="One rectangular handwoven Anatolian carpet lying flat, seen from directly above, with a dark red border and white fringes on the two short sides. Inside the border the field is divided into six equal square panels, three across and two down. Each panel has a different geometric pattern and a different main colour: blue star, green diamond, yellow octagon, orange zigzag, turquoise triangles, purple hexagon. The same thin cream thread line runs through and connects all six panels. Plain light background with empty space on the right. No people, no animals, no writing.",
  parts=[
  ("Halıyı, desenleri ve hepsini bağlayan ipi İslam düşüncesindeki yorum biçimleriyle ilişkilendiriniz.", "Halı İslam'ı, desenler mezhep ve yorumları, ip ortak kaynak olan Kur'an ve sünneti anlatır.", 6, (2, "Doğru ilişkilendirilen her öge 2 puandır.")),
  ("Desenlerden birinin kesilip çıkarılmasının halıya etkisini mezhepler açısından yorumlayınız.", "Halının bütünlüğü ve güzelliği bozulur; bir yorumu dışlamak da birliğe ve düşünce zenginliğine zarar verir.", 3, (1, "Yalnız halının bozulacağını yazıp mezheplerle ilişki kurmayan cevap 1 puan alır."))]),
12: dict(karar="onar", kurgu="KG15", parts=[
  ("İki ayete göre farklı mezheplere mensup Müslümanlar arasındaki ilişkinin nasıl olması gerektiğini açıklayınız.", "Kardeş oldukları için mezhep farkını çekişme sebebi yapmamalı, birlik içinde yaşamalıdırlar.", 4, (2, "Yalnız kardeşliği ya da yalnız çekişmemeyi yazan cevap 2 puan alır.")),
  ("Enfâl suresindeki ayete göre çekişmenin sonucunu ve bunun bir okul takımındaki benzerini yazınız.", "Çekişenler gevşer ve gücünü yitirir; birbiriyle tartışan takım da oyundan kopup maçı kaybeder.", 4, (2, "Yalnız ayetteki sonucu ya da yalnız takım örneğini yazan cevap 2 puan alır.")),
  ("Bu anlayışa uygun bir davranış örneği yazınız.", "Farklı mezhepten arkadaşıyla aynı cemaatte namaz kılmak.", 2, (1, "“İyi geçinmek” gibi davranış belirtmeyen cevap 1 puan alır."))]),
13: dict(karar="onar", kurgu="KG8", parts=[
  ("Zehra'nın “Siz yanlış yapıyorsunuz.” sözünü kuzeninin açıklamasına göre değerlendiriniz.", "Doğru değildir; Şâfiîlik de Kur'an ve sünnete dayanan fıkhi bir mezheptir, uygulama farkı yanlışlık göstermez.", 4, (2, "“Yanlış söylemiş” yazıp Şâfiîliğin dayanağını belirtmeyen cevap 2 puan alır.")),
  ("Zehra'nın aynı durumda sorabileceği kırıcı olmayan bir soru yazınız.", "“Bizde farklı kılınıyor; sizin uygulamanız hangi mezhebe göre?”", 2, (1, "Soru yerine yargı bildiren ama kırıcı olmayan cümle 1 puan alır.")),
  ("Kuzeni Zehra'ya “Sen de bizim gibi kılmalısın.” deseydi bunun doğru olup olmayacağını gerekçesiyle yazınız.", "Doğru olmazdı; Zehra'nın uygulaması da bir fıkhi mezhebe dayanır, kimse mezhep değiştirmeye zorlanmaz.", 3, (1, "“Doğru olmazdı” yazıp gerekçe göstermeyen cevap 1 puan alır."))]),
14: dict(karar="onar", kurgu="KG17", parts=[
  ("Sözün farklı görüşlere karşı nasıl bir tutumu yansıttığını açıklayınız.", "Kendi görüşüne güvenirken yanılabileceğini ve karşısındakinin doğru olabileceğini kabul eden hoşgörülü bir tutumu yansıtır.", 4, (2, "Yalnız kendine güveni ya da yalnız hoşgörüyü belirten cevap 2 puan alır.")),
  ("Mezhep imamlarının böyle düşünmesinin Müslümanların birliğine nasıl katkı sağladığını yazınız.", "Kimse kendi yorumunu tek doğru sayıp ötekini dışlamamış, farklı mezhepler bir arada yaşayabilmiştir.", 3, (1, "“Birliği sağlar” yazıp nasıl sağladığını açıklamayan cevap 1 puan alır.")),
  ("Sınıfta grup ödevinin konusunu seçerken bu tutumla söylenebilecek bir cümle yazınız.", "“Bence benim konum daha uygun ama seninkini de dinleyelim, belki daha iyidir.”", 2, (1, "Yalnız kendi görüşünü ya da yalnız karşı görüşü öne çıkaran cümle 1 puan alır."))]),
15: dict(karar="onar", kurgu="KG17", parts=[
  ("Verilen bilgilerden yararlanarak mezheplerin ortaya çıkış sürecini açıklayınız.", "Peygamberimizin vefatından sonra yeni bölgelerde yeni sorunlar çıktı; âlimler Kur'an ve sünnete dayanarak çözüm üretti, görüşleri etrafında mezhepler oluştu.", 4, (2, "Yalnız yeni sorunları ya da yalnız âlimlerin çözümlerini yazan cevap 2 puan alır.")),
  ("Peygamberimiz döneminde mezheplere neden ihtiyaç duyulmadığını yazınız.", "Müslümanlar sorularını doğrudan ona sorup cevabını alabiliyordu.", 2, (1, "“O dönemde mezhep yoktu” yazıp nedenini belirtmeyen cevap 1 puan alır.")),
  ("Mezheplerin Müslümanların dini doğru anlamasına bir katkısını örnekle yazınız.", "Dinî bilgileri düzenli hâle getirmiştir; örneğin ilmihâller namazın nasıl kılınacağını adım adım öğretir.", 3, (1, "Katkıyı yazıp örnek vermeyen cevap 1 puan alır."))]),
}
