# Din 8 · 8.3.2
import sys
sys.dont_write_bytecode = True
sys.path.append("/mnt/project-files/ortaokul_din/havuz/_betikler/faz2_din5")
import ciz5 as Z                                     # tablo, not_kagidi, serit, pano, ikon_kart (okunur)
_s = sec
def ok_(cd, il, ve, so, **k):                        # onar: gerekçe + çözüm (cd=None ise şıklar **sec ile gelir)
    d = dict(karar="onar", ilke=il, veri=ve, sonuc=so, **k)
    if cd: d["celdiriciler"] = cd
    return d
def ye(kg, ba, neden, kok, s, il, ve, so, g=None, gi=None, uy="metin", **k):   # yenile; g=None → görselsiz, g="kal" → eldeki görsel
    d = dict(karar="yenile", kurgu=kg, baglam_alani=ba, neden=neden, kok=kok, ilke=il, veri=ve, sonuc=so, uyaran=uy, **s, **k)
    if gi: d["gorsel_islev"] = gi
    if g is None: d["gorsel"] = None
    elif g != "kal": d["g"] = lambda yol: svgyaz(yol, g())
    return d
def oy(*p, **k): return dict(karar="onar", parts=list(p), **k)
def oyy(kg, ba, neden, kok, *p, g=None, gi=None, uy="metin", **k):
    d = dict(karar="yenile", kurgu=kg, baglam_alani=ba, neden=neden, kok=kok, parts=list(p), uyaran=uy, **k)
    if gi: d["gorsel_islev"] = gi
    if g is None: d["gorsel"] = None
    elif g != "kal": d["g"] = lambda yol: svgyaz(yol, g())
    return d
K = " Bu anlamdaki farklı ifadeler de doğru kabul edilir."
def besgen(y):
    """beş temel değer: adları yazılı, hepsi birbirine bağlı beşgen"""
    import math
    P = [(210 + 118 * math.sin(i * 2 * math.pi / 5), 150 - 112 * math.cos(i * 2 * math.pi / 5)) for i in range(5)]
    o = '<path d="M' + "L".join(f"{a:.1f} {b:.1f}" for a, b in P) + f'z" fill="{C.ACIK}" stroke="{C.KOYU}" stroke-width="2.2"/>'
    o += "".join(f'<path d="M{P[i][0]:.1f} {P[i][1]:.1f}L{P[j][0]:.1f} {P[j][1]:.1f}" stroke="#7fa9ab" stroke-width="1.4"/>' for i, j in ((0, 2), (0, 3), (1, 3), (1, 4), (2, 4)))
    for (a, b), s, f in zip(P, ("Din", "Can", "Akıl", "Mal", "Nesil"), ("#e4f4f4", "#fbece8", "#fdf3dc", "#eaf3e2", "#eeeaf8")): o += f'<circle cx="{a:.1f}" cy="{b:.1f}" r="30" fill="{f}" stroke="{C.KOYU}" stroke-width="2"/>' + C.t(a, b + 5, s, 15, b=True, c=C.KOYU)
    svgyaz(y, C.svg(420, 282, o))
BT = [13, 14, 34]
BO = [1, 2, 4, 5, 8, 10, 12, 13]
T = {
1: ok_({"A": "Bilgi edinmeyi ayrı bir değer sayar; bilim, akıl değerinin içinde düşünülür.", "B": "Korunması gereken her kavramı ekler; vatan bu beş temel değerden biri değildir.", "C": "Önemli bir ihtiyacı seçer; sağlık, can değerinin içinde yer alır."},
  "Dinin korumayı amaçladığı beş temel değer can, nesil, akıl, mal ve dindir.", "Tabloda can, akıl, mal ve nesil yazılmış. Boş satırdaki ibadet özgürlüğü örneği din değerine aittir.", "Boş yere din yazılır."),
2: ok_({"B": "Kask ve çantayı eşya olarak görür; bunlar malı değil insanı korumak içindir.", "C": "Tatbikatı bir öğrenme etkinliği sayar; amacı insanları tehlikeden korumaktır.", "D": "Okul etkinliğini din eğitimi sanır; listede ibadetle ilgili bir uygulama yok."},
  "Can emniyeti, insan hayatını ve sağlığını tehlikeden korumaktır.", "Yangın tatbikatı, emniyet kemeri, kask ve deprem çantası yaralanma ile ölümü önlemeye yöneliktir.", "Uygulamalar can değeriyle ilgilidir."),
3: ok_(None, "Din, aklı örten şeyleri yasaklar; aklı kullanmayı ve bilgiyi teşvik eder.", "Ayette aklı örten içki ve kumardan kaçınma isteniyor. Ece ise kitap, satranç ve bilim atölyesiyle aklını geliştiriyor.", "İkisi birlikte aklın korunması ve geliştirilmesini anlatır.",
  **sec("A", "Akıl, zararlı şeylerden uzak durarak ve bilgiyle beslenerek korunur.", [
    ("Akıl, zekâ oyunları oynayan kişilerde kendiliğinden korunmuş olur.", "Yalnız programa bakar; ayet zararlı şeylerden kaçınmayı da ister."),
    ("Ayette sayılanlar yasaklanırken gözetilen değer, kişinin malıdır.", "Kumarda para kaybını düşünür; ayette 'aklı örten' ifadesi geçiyor."),
    ("Boş zamanı dolduran her etkinlik, aklı aynı ölçüde geliştirir.", "Etkinlikleri birbirine eşitler; kumar da bir etkinliktir ama yasaklanmıştır.")])),
4: ok_({"A": "Notlardaki uyarıları bilgi sayar; konu cüzdan, birikim ve tartıdır.", "B": "Kapı kilidini can güvenliği olarak düşünür; öteki notlar malla ilgilidir.", "D": "Kumbarayı çocuklarla ilişkilendirir; not, birikim yapmayı anlatıyor."},
  "Mal emniyeti, kişinin malını korumayı ve başkasının malına saygıyı içerir.", "Cüzdanı sahibine vermek, kumbara, tartı hilesi uyarısı ve kapıyı kilitlemek hep malın korunmasıyla ilgili.", "Ortak değer mal, ilke ise emeğe ve başkasının hakkına saygıdır."),
5: ok_({"A": "Seminer sözüne bakıp eğitimi seçer; eğitimin amacı aileyi güçlendirmektir.", "B": "Merkezin belediye hizmeti olmasını parayla ilişkilendirir; afişte malla ilgili bilgi yok.", "D": "Ayet verildiği için dini seçer; ayette 'ailenizi koruyun' öğüdü öne çıkıyor."},
  "Nesil emniyeti, ailenin ve çocukların maddi ve manevi olarak korunmasıdır.", "Afişte anne-baba okulu, güvenli oyun alanı ve ergenlerle iletişim var; ayet 'ailenizi koruyun' buyuruyor.", "İlgili değer nesildir."),
6: ok_(None, "'Dinde zorlama yoktur' ilkesi, inancın özgür seçimle benimsenmesini gerektirir.", "Şema özgür iradeyle başlayıp inanç özgürlüğüyle bitiyor. Aradaki halka, baskının olmamasıdır.", "Boş yere kimsenin baskı görmemesi yazılır.",
  **sec("B", "Kimse inancı yüzünden baskı görmez.", [
    ("Herkes aynı inancı benimsemeye başlar.", "Özgürlüğün aynı sonuca götüreceğini düşünür; özgür seçimde farklı inançlar olabilir."),
    ("İnsanlar inançları hakkında konuşmaz olur.", "Baskı olmamasını susmak sanır; özgürlükte inanç rahatça ifade edilir."),
    ("İbadetler devletin izniyle yapılır.", "Güvenceyi izinle karıştırır; özgürlük, ibadetin izne bağlı olmamasıdır.")])),
7: ok_({"A": "Kitap satın almayı düşünür; araştırma yapmak aklı geliştirir.", "B": "Spor malzemesine para harcamayı düşünür; spor sağlığı, yani canı korur.", "D": "Bilgiyi bir servet sayar; dini doğru öğrenmek din değeriyle ilgilidir."},
  "Mal emniyetinde kişi kendi malını korur, başkasının malına da el uzatmaz.", "Boş kutu mal sütununda. Seçeneklerden yalnız biri başkasının malıyla ilgili bir davranış anlatıyor.", "Boş yere başkasının malına el sürmemek yazılır."),
8: ok_(None, "Beş temel değer birbirine bağlıdır; birindeki zarar ötekilere de yayılır.", "Bağımlılık, kumar, kaza ve inanç baskısı satırlarının her birinde birden çok değer etkilenmiş.", "Tablo, değerlerin birbiriyle ilişkili olduğunu anlatır.",
  **sec("B", "Değerler birbiriyle ilişkilidir; birinin zararı ötekileri de etkiler.", [
    ("Değerler önem sırasına göre dizilir; ilk sıradaki daha çok korunur.", "Satırları önem sırası sanır; tablo zararların nelere yol açtığını gösteriyor."),
    ("Değerler kişiden kişiye değişir; herkes kendi değerini seçip korur.", "Örneklerin farklı oluşuna bakar; beş temel değer herkes için geçerlidir."),
    ("Değerlere en çok zararı kumar verir; ötekiler kısa sürede düzelir.", "Bir satırı öne çıkarır; tabloda zararların süresiyle ilgili bilgi yok.")])),
9: ok_({"B": "Can ve aklı bulur; aile ve çocukların korunması olan nesli atlar.", "C": "Şöhreti temel değer sayar ve canı gözden kaçırır.", "D": "Listedeki her kavramı doğru kabul eder; şöhret kişisel bir istektir."},
  "Beş temel değer can, nesil, akıl, mal ve dindir.", "Listede can, akıl ve nesil bu değerler arasında. Şöhret beş değerin içinde yer almıyor.", "Doğru olanlar I, II ve IV'tür."),
10: ok_(None, "Din, insanın kendi canını da gereksiz tehlikeye atmasını yasaklar.", "Kerem kask takıyor ve kurallara uyuyor. Burak kasksız ve hızlı gidiyor.", "Kerem canını koruyor, Burak tehlikeye atıyor.",
  **sec("D", "Kerem canını korumaya özen gösterir, Burak ise canını tehlikeye atar.", [
    ("Kerem gereğinden çok önlem alır, Burak ise kendine güvenmeyi öğrenir.", "Tedbiri korkaklık sayar; kask, kaza anında hayat kurtarır."),
    ("İkisi de spor yaptığı için can emniyetine aynı ölçüde özen gösterir.", "Bisiklete binmeyi yeterli görür; aralarındaki fark kask ve hızdır."),
    ("Burak kaza yapmadığı sürece davranışı can emniyetine uygun sayılır.", "Sonuca bakar; tehlike, kaza olmadan önce de vardır.")])),
11: ok_({"A": "Camiyi güvenli bir bina olarak görür; üç resmin ortak yönü ibadettir.", "B": "Seccade ve Mushaf'ı değerli eşya sayar; resimler eşyanın saklanmasını anlatmıyor.", "D": "Mushaf'ı okumayı çocuk eğitimiyle sınırlar; resimlerde çocuk ya da aile yok."},
  "Din emniyeti, inancın ve ibadetin özgürce yaşanabilmesidir.", "Cami toplu ibadeti, seccade namazı, rahledeki Mushaf Kur'an okumayı gösteriyor.", "İlgili değer din, yönü ise inanç ve ibadet özgürlüğüdür."),
12: ok_({"A": "Nesil ile aklın örneklerini değiştirir; aile, nesille ilgilidir.", "B": "Akıl ile malın örneklerini değiştirir; kul hakkı malla ilgilidir.", "D": "Aklı doğru eşler; mal ile neslin örneklerini değiştirir."},
  "Her değer, onu koruyan örnek davranışla eşleştirilir.", "Akıl: zararlı maddelerden uzak durmak (b). Mal: kul hakkına girmemek (c). Nesil: aileyi korumak (a).", "Doğru eşleştirme 1-b, 2-c, 3-a olur."),
15: ok_({"A": "'Koruyun' sözünü hatırlayıp seçer; bu ayet aile sorumluluğunu anlatır.", "B": "Arkadaşını kask takmaya zorlamamak gerektiğini düşünür; ayet inançla ilgilidir.", "D": "Bilinen bir ayet numarasını seçer; bu ayet namazı ve zekâtı emreder."},
  "Bakara suresinin 195. ayeti, insanın kendini tehlikeye atmamasını ister.", "Nisa, arkadaşını kask takmadan bisiklete binmemesi için uyarıyor; dayanağı tehlikeden sakınma öğüdüdür.", "Dayandığı ayet Bakara suresinin 195. ayetidir."),
16: ye("KG8", "arkadaştan alınan ilaç", "35 ve 48 ile aynı bağımlılık konusu; 42 ile aynı yol ayrımı şeması",
  "Boğazı ağrıyan Berat'a arkadaşı, geçen ay doktorun kendisine yazdığı ilacın kalanını uzattı. “Bana iki günde iyi gelmişti.” dedi.\n\n**Can emniyetine göre Berat'ın en uygun davranışı aşağıdakilerden hangisidir?**",
  sec("D", "İlacı almayıp durumunu ailesine ve doktora anlatmak", [
    ("İlacın yarısını içip iyi gelirse kalanını kullanmak", "Az miktarı zararsız sayar; başkasına yazılan ilaç az da olsa zarar verebilir."),
    ("Kutudaki bilgilere bakıp ne kadar içeceğini hesaplamak", "Okumayı yeterli tedbir sanır; hangi ilacın gerektiğine doktor karar verir."),
    ("İlacı alıp ağrısı artarsa diye çantasında taşımak", "İlacı içmemeyi yeterli görür; ağrı artınca doktorsuz kullanmayı planlar.")]),
  "Can emniyeti, sağlığı tehlikeye atacak davranışlardan kaçınmayı gerektirir.",
  "İlaç Berat için yazılmamış. Aynı şikâyetin nedeni farklı olabilir; doğru tedaviyi doktor belirler.",
  "En uygun davranış, ilacı almayıp aileye ve doktora başvurmaktır."),
17: ye("KG5", "yangında geri dönmek isteyen kişi", "41 ile aynı D/Y ağacı",
  "Okulun yangın yönergesinde, “Alarm çaldığında eşyalarınızı almadan çıkın.” yazıyor. Bir öğrenci, “Din malımızı da korumamızı ister, çantamı neden bırakayım?” diye soruyor.\n\n**Bu soruya beş temel değere dayanarak verilebilecek en uygun cevap hangisidir?**",
  sec("B", "“İkisi birden korunamıyorsa can korunur; yitirilen mal yeniden kazanılır.”", [
    ("“Çantanın değeri azsa bırakılır; içinde para varsa almak gerekir.”", "Kararı malın değerine bağlar; hiçbir eşya insan hayatının yerini tutmaz."),
    ("“Mal emniyeti yetişkinleri ilgilendirir; öğrencilerin malı ailesine aittir.”", "Değeri yaşa göre sınırlar; mal herkes için korunması gereken bir değerdir."),
    ("“Çantayı korumak itfaiyenin görevidir; öğrenci çıkmadan onlara haber verir.”", "Sorumluluğu devreder; haber vermek için beklemek de canı tehlikeye atar.")]),
  "Din canı da malı da korumayı ister; can tehlikedeyken eşya için geri dönülmez.",
  "Yangında çantayı almak zaman kaybettirir. Mal yeniden kazanılabilir ama kaybedilen can geri gelmez.",
  "En uygun cevap, önce canın korunacağını söyleyendir."),
18: ok_(None, "Ayet, inancın baskıyla değil özgür seçimle benimsenmesi gerektiğini bildirir.", "Farklı inançtaki komşunun inancına saygı göstermek, onu zorlamamak demektir.", "Ayetin ilkesine uygun olan bu davranıştır.",
  **sec("B", "Farklı inançtaki komşusunun inancına saygı göstermek", [
    ("Arkadaşını kendi inancını seçmesi için hediyeyle ikna etmek", "Zorlamayı yalnız kaba kuvvet sanır; çıkar sunmak da özgür seçimi bozar."),
    ("Farklı inançtaki komşusuyla konuşmamaya özen göstermek", "Uzak durmayı saygı sayar; dışlamak da bir baskıdır."),
    ("Farklı inançtakilerin bayramını uygunsuz bulduğunu söylemek", "Düşüncesini söylemeyi özgürlük sayar; karşısındakinin inancını küçümser.")])),
19: ye("KG3", "ekran süresi ve dikkat testi", "olumsuz kalıp; doğru şık okunmadan bulunuyordu",
  "Günde beş saat ekran başında kalan Kaan, okuldaki dikkat testinin sonuçlarını inceledi. Yirmi soruluk testte, öğrencilerin ekran süresine göre ortalama doğru sayıları grafikte verilmiştir.\n\n**Grafiğe ve akıl emniyetine göre Kaan'a hangi öneri yapılmalıdır?**",
  sec("D", "Ekran süresini azaltmak; süre arttıkça doğru sayısı düşmektedir.", [
    ("Ekran süresini korumak; doğru sayısı süreden etkilenmemektedir.", "Sütunları karşılaştırmaz; doğru sayısı 18'den 8'e inmiştir."),
    ("Ekran süresini üç saate indirmek; en çok doğru bu gruptadır.", "Ortadaki sütunu en yüksek sanır; en çok doğru bir saatlik gruptadır."),
    ("Testi yeniden çözmek; sonuçlar soruların zorluğuna bağlıdır.", "Düşüşü testle açıklar; bütün gruplar aynı yirmi soruyu çözmüştür.")]),
  "Akıl emniyeti, dikkati ve düşünmeyi zayıflatan alışkanlıklardan uzak durmayı da kapsar.",
  "Bir saat: 18, üç saat: 14, beş saat: 8 doğru. Kaan, doğru sayısının en düşük olduğu gruptadır.",
  "Yapılması gereken öneri, ekran süresini azaltmaktır.",
  lambda: C.sutun(["1 saat", "3 saat", "5 saat"], {"Doğru": [18, 14, 8]}, "Doğru sayısı", ymax=20, adim=5),
  "Ekran süresine göre doğru sayıları yalnız grafiktedir.", "grafik"),
20: ok_(None, "Terazi, alışverişte hak ve adaletin simgesidir.", "I. resim malı hırsızlıktan korumayı, II. resim tasarrufu gösteriyor. III. resimdeki terazi ise doğru ölçmeyi anlatıyor.", "Terazi, kimsenin hakkını yememeyi simgeler.",
  **sec("B", "Alışverişte adaleti gözetip kimsenin hakkını yememeyi", [
    ("Harcamaları azaltıp gelecek için para biriktirmeyi", "II. resimdeki kumbaranın anlamını yazar; terazi birikim için kullanılmaz."),
    ("Evi ve eşyaları hırsızlığa karşı güvenceye almayı", "I. resimdeki kilitli kapının anlamını yazar; terazi eşya korumaz."),
    ("Alınacak ürünlerin fiyatlarını karşılaştırmayı", "Teraziyi tercih yapmanın simgesi sanır; terazi doğru tartmayı gösterir.")])),
21: ye("KG14", "eksik kalan tanım", "dört öğrencinin görüş kartı kalıbı",
  "Bir öğrenci, okul sözlüğü için şu tanımı yazdı: “Dinin temel gayesi, insanın ahirette mutlu olmasını sağlamaktır.” Öğretmeni, “Can, akıl, mal ve neslin korunması bu tanımda yer bulmuyor.” dedi.\n\n**Tanıma hangi ifade eklenirse öğretmenin belirttiği eksik giderilir?**",
  sec("D", "“… ve dünyada huzurlu, güvende yaşamasını …”", [
    ("“… ve ibadetlerini eksiksiz yapmasını …”", "Dini ibadetle sınırlar; can, mal ve neslin korunması yine tanımın dışında kalır."),
    ("“… ve dinî bilgisini her gün artırmasını …”", "Akılla ilgili bir ekleme yapar; can ve malın korunmasını karşılamaz."),
    ("“… ve öteki insanlardan üstün olmasını …”", "Dinin gayesini üstünlük sanır; öğretmenin saydığı değerlerle ilgisi yoktur.")]),
  "Dinin temel gayesi, insanın hem dünyada hem ahirette mutlu olmasıdır.",
  "Can, akıl, mal ve nesil dünya hayatında korunur. Tanımda yalnız ahiret var; dünya hayatındaki huzur ve güven eksik.",
  "Eksik, dünyada huzurlu ve güvende yaşama ifadesiyle giderilir."),
22: ok_(None, "Emniyet, bir değerin tehlike ve saldırılara karşı güvencede olmasıdır.", "Metindeki tanım mala uygulanınca, malın hırsızlık ve hile gibi yollarla alınmaması anlaşılır.", "Mal emniyeti, malın haksız yere alınmayıp güvencede olmasıdır.",
  **sec("A", "Malın haksız yere alınmayıp güvencede olması", [
    ("Malın her yıl biraz daha artırılıp büyütülmesi", "Emniyeti kazançla karıştırır; tanım artmayı değil korunmayı anlatıyor."),
    ("Malın polis tarafından sürekli gözetlenmesi", "Emniyet sözcüğünü polis teşkilatı diye anlar; metinde anlamı güvencedir."),
    ("Malın ihtiyaç sahipleriyle eşit bölüşülmesi", "Yardımlaşmayı mal emniyeti sanır; ifade malın korunmasını anlatır.")])),
23: ye("KG2", "kantin yönetmeliği", "35, 36 ve 49 ile aynı '?' akış şeması",
  "Okul kantininin duvarına yeni bir levha asıldı. Bir öğrenci, bu kuralın dinin korumayı amaçladığı değerlerle örtüştüğünü söyledi.\n\n**Levhadaki kural, öncelikle hangi değerleri korumaya yöneliktir?**",
  sec("A", "Can ve akıl", [
    ("Mal ve din", "Kantindeki alışverişi düşünür; kuralın nedeni para değil sağlıktır."),
    ("Nesil ve mal", "Çocuklar için konduğunu görür; levhada harcamayla ilgili bir amaç yazmıyor."),
    ("Din ve akıl", "Dikkati bulur; levhada inanç ya da ibadetle ilgili bir neden yok.")]),
  "Bir kuralın koruduğu değer, konuluş nedenine bakılarak bulunur.",
  "Levhada enerji içeceklerinin çarpıntıya ve dikkat dağınıklığına yol açtığı yazıyor. Çarpıntı sağlığı, dikkat düşünmeyi ilgilendirir.",
  "Kural, can ve akıl değerlerini korumaya yöneliktir.",
  lambda: C.afis("Kantinde enerji içeceği satılmaz", ["Kalp çarpıntısına yol açar.", "Uykuyu bozar, dikkati dağıtır."], "Okul Yönetimi"),
  "Kuralın nedenleri yalnız levhadadır.", "belge"),
24: ok_({"A": "Öğrenci farkı olan 10'u yüzde olarak yazar.", "B": "Artışı başlangıca değil son değere böler: 10 ÷ 50 = %20.", "D": "Yalnız ilk ayın artışını hesaplar: (42 − 40) ÷ 40 = %5."},
  "Yüzde artış, artan miktarın başlangıç değerine oranıdır.", "Eylül 40, Aralık 50 öğrenci: 50 − 40 = 10. 10 ÷ 40 = 0,25.", "Artış %25'tir."),
25: ok_(None, "Hadis, zarar vermeyi de zarara zararla karşılık vermeyi de yasaklar.", "'Zarar vermek yoktur' sözü geneldir; can, mal ve öteki değerler için geçerlidir.", "İlke, kimseye zarar vermemektir.",
  **sec("A", "İnsan ne kendine ne de başkalarına zarar vermelidir.", [
    ("İnsan, uğradığı zarar kadar karşılık verebilir.", "İlk bölümü okuyup durur; hadis zararla karşılık vermeyi de yasaklıyor."),
    ("İnsan, bilmeden verdiği zarardan sorumlu olmaz.", "Hadise olmayan bir koşul ekler; metinde bilerek ya da bilmeden ayrımı yok."),
    ("İnsan, zarar gördüğü kişiyle ilişkisini kesmelidir.", "Karşılık vermemeyi uzaklaşmak sanır; hadiste böyle bir öğüt yok.")])),
26: ok_({"A": "Hazırlık yapmayı birikimle karıştırır; kumbara malı korur.", "C": "Yararlı bir etkinlik olmasına bakar; bulmaca aklı geliştirir.", "D": "İyi bir davranış olduğu için seçer; cuma namazı din değeriyle ilgilidir."},
  "Afet önlemleri can emniyetine yöneliktir.", "Ekranda dolap sabitleme, yangın tüpü, çocuk koltuğu ve toplanma alanı öneriliyor; hepsi hayatı korumak için.", "Aynı amaca hizmet eden, deprem çantası hazırlamaktır."),
27: ok_({"A": "Çocukların da kask takmasına bakar; kask kuralı can emniyetine yöneliktir.", "B": "Koruma sözcüğüne takılır; hesap şifresi malı korur.", "D": "Özgürlüğü çocuk hakkı olarak düşünür; bu düzenleme din emniyetine yöneliktir."},
  "Nesil emniyeti, çocukların güvenli ve sağlıklı yetişmesini amaçlar.", "Afişte güvenli ev, eğitim, sağlık ve gelecek kuşaklar var; ortak konu çocukların korunmasıdır.", "Bu değere yönelik uygulama, çocukları zararlı internet içeriklerinden korumaktır."),
28: ok_(None, "Din emniyeti, herkesin inancını ve ibadetini özgürce yaşamasını gerektirir.", "Tabloda cami, kilise ve sinagog aynı şehirde yer alıyor ve hepsinde ibadet serbest.", "Bu durumu din ve vicdan hürriyeti güvence altına alır.",
  **sec("D", "Herkesin inancını özgürce yaşamasını sağlayan din ve vicdan hürriyeti", [
    ("Tarihî yapıların onarılıp turistlere açılmasını sağlayan koruma yasası", "Yapıların binasına bakar; tabloda anlatılan ibadet özgürlüğüdür."),
    ("Şehirdeki toplantı yerlerinin güvenliğini sağlayan yangın yönetmeliği", "Kalabalık yerlerin güvenliğini düşünür; bu, can emniyetiyle ilgilidir."),
    ("Farklı dillerin okullarda seçmeli ders olarak okutulmasını sağlayan karar", "Kültürel çeşitliliği düşünür; dil öğretimi ibadeti güvence altına almaz.")])),
29: ok_({"B": "I'i bulur; akıl kartındaki düşünme yeteneğini II ile ilişkilendirmez.", "C": "III'ü doğru sayar; kartlarda can, akıl, mal ve nesil de korunuyor.", "D": "Üçünü de onaylar; III, din kartını tek değer gibi görür."},
  "Kartlardaki beş değer, dinin hayatın bütününü koruduğunu gösterir.", "I can kartında, II akıl kartında var. III'ü öteki dört kart çürütür; bunlar ibadetle sınırlı değildir.", "I ve II'ye ulaşılır."),
30: ok_({"B": "Sporu da malla ilgili sayar; spor sağlığı, yani canı korur.", "C": "I'i atlar, IV'ü ekler; cüzdanı sahibine vermek malla ilgilidir.", "D": "Sıra kapmayı mala zarar sayar; bu, hakka saygısızlıktır ama korunan bir mal yoktur."},
  "Başkasının malını sahibine ulaştırmak mal emniyetini korur.", "I'de cüzdan, II'de kitap sahibine dönüyor. III sağlığı ilgilendirir. IV'te ise mala saygı değil, haksız davranış var.", "Mal emniyetini koruyanlar I ve II'dir."),
31: ye("KG4", "sağlıkla ilgili zincir mesaj", "3 ile aynı kitap–satranç ve içki–kumar karşılaştırması",
  "Ela'nın aile grubuna şu mesaj geldi: “Sabahları sirkeyle karbonatı karıştırıp için, hiç hasta olmazsınız. Doktorlar bunu saklıyor!”\n\n**Ela'nın hem akıl hem can emniyetine uygun davranışı aşağıdakilerden hangisidir?**",
  sec("C", "Bilgiyi uzman bir kaynaktan araştırıp grubu uyarmak", [
    ("Karışımı önce az miktarda deneyip sonucunu yazmak", "Denemeyi araştırma sanır; doğruluğu bilinmeyen karışım sağlığa zarar verebilir."),
    ("“Doğru mu?” diye sorup mesajı arkadaşlarına iletmek", "Sormayı yeterli görür; mesaj araştırılmadan daha çok kişiye ulaşır."),
    ("Mesajı kendi telefonundan silip konuyu kapatmak", "Kendini korur; ailesinden birinin karışımı içme tehlikesi sürer.")]),
  "Akıl, bilgiyi sorgulayıp doğrulamayı; can emniyeti, insanları zarardan korumayı gerektirir.",
  "Mesajda kaynak yok ve sağlığı ilgilendiren bir iddia var. Araştırmak aklı kullanmak, uyarmak ailenin canını korumaktır.",
  "Uygun davranış, araştırıp grubu uyarmaktır."),
32: ok_(None, "Değişim, her okulun ilk ve son değerleri karşılaştırılarak bulunur.", "A: 30 → 10; 30 ÷ 3 = 10, yani üçte bire iniyor. B: 28 → 26; 2 kutu azalıyor.", "Çalışma yapılan A Okulu'nda düşüş çok daha büyüktür.",
  **sec("D", "A Okulu'nda tüketim üçte birine inmiş, B Okulu'nda 2 kutu azalmıştır.", [
    ("A Okulu'nda tüketim 2 kutu azalmış, B Okulu'nda üçte birine inmiştir.", "İki okulun değerlerini karıştırır; 30'dan 10'a düşen A Okulu'dur."),
    ("A Okulu'nda tüketim yarısına inmiş, B Okulu'nda hiç değişmemiştir.", "A'nın son ayını okumaz: 30'un yarısı 15'tir; B'de ise 28'den 26'ya inmiştir."),
    ("İki okulda da tüketim her ay eşit miktarda, 10 kutu azalmıştır.", "A'daki aylık azalmayı B'ye de uygular; B'de aylık azalma 1 kutudur.")])),
33: ok_({"B": "Ağaç ile ampulü değiştirir; ağaç ve fidan nesli, ampul aklı simgeler.", "C": "Kalp ile ağacı değiştirir; kalp hayatı, yani canı simgeler.", "D": "Kumbara ile camiyi değiştirir; kumbara malı, cami dini simgeler."},
  "Simgeler: kalp can, ağaç ve fidan nesil, ampul akıl, kumbara mal, cami din.", "Bu değerlerin ilkeleri sağ sütunda sırasıyla a, d, e, b ve c kutularındadır.", "Doğru eşleştirme 1-a, 2-d, 3-e, 4-b, 5-c olur."),
35: ok_({"A": "Bağımlılıktan kurtulan birini düşünür; şemada zarar giderek büyüyor.", "B": "Bozulan sağlığın düzeltilmesini yazar; sonraki kutuda aile de zarar görüyor.", "C": "Ailenin destek olduğunu varsayar; bu, son kutudaki huzursuzluğu açıklamaz."},
  "Bir değere verilen zarar, zincir biçiminde öteki değerlere yayılır.", "Akıl ve sağlık bozulmuş, sonunda aile etkilenmiş. Aradaki halka, para ve iş kaybı yani mal zararıdır.", "Boş yere parasını harcayıp işini kaybettiği yazılır."),
36: ye("KG13", "yeşil ışıkta ambulans", "23, 35 ve 49 ile aynı '?' akış şeması",
  "Yaya geçidinde bekleyen İrfan'a yeşil ışık yandı. Aynı anda sireni çalan bir ambulans kavşağa yaklaşıyordu.\n\n**Can emniyetine göre İrfan'ın yapması gereken aşağıdakilerden hangisidir?**",
  sec("C", "Yeşil yansa da ambulansın geçmesini beklemek", [
    ("Yeşil yandığı için ambulansa bakmadan geçmek", "Kurala uymayı yeterli sayar; ambulans hem onu hem içindeki hastayı ilgilendirir."),
    ("Ambulans gelmeden koşarak karşıya geçmek", "Hızlı olmayı çözüm sanır; düşerse kendi canı da hastanınki de tehlikeye girer."),
    ("Ambulansa yol açmak için araçları durdurmak", "Yardım etmek ister; yola çıkıp araç durdurmak kendi canını tehlikeye atar.")]),
  "Can emniyeti, kendi canını ve başkasınınkini birlikte gözetmeyi gerektirir.",
  "Ambulans bir hastayı taşıyor olabilir. Beklemek birkaç saniye alır; hem İrfan'ı hem hastayı korur.",
  "Yapılması gereken, ambulansın geçmesini beklemektir."),
37: ok_(None, "Hırsızlık yasağı, insanların emek verip kazandığı malı korur.", "Esnaf dükkânını yirmi yıllık alın teriyle kurmuş, birikimi bir gecede gitmiş.", "Yasağın temel amacı, emekle kazanılan malı güvenceye almaktır.",
  **sec("D", "Emekle kazanılan malı güvence altına almak", [
    ("Esnafın dükkânını daha iyi kilitlemesini sağlamak", "Sorumluluğu mal sahibine yükler; yasak, malı alacak kişiye yöneliktir."),
    ("Çalınan malların yerine yenisinin verilmesini sağlamak", "Zararın karşılanmasını düşünür; yasak, zararı baştan önlemeyi amaçlar."),
    ("İnsanların ihtiyacından çok mal edinmesini önlemek", "Mal edinmeyi sakıncalı sanır; din helal yoldan kazanmayı yasaklamaz.")])),
38: ye("KG15", "belediyenin proje bütçesi", "21 ile aynı dört öğrenci kartı; 5 ve 27 ile aynı nesil örneği",
  "Bir belediye dört yeni projesini ve bunlara ayırdığı bütçeyi açıkladı.\n\n**Belediyenin aileyi ve çocukları korumayı, yani nesil emniyetini doğrudan amaçlayan projelere ayırdığı bütçe kaç milyon TL'dir?**",
  sec("A", "5", [
    ("3", "Yalnız aile danışma merkezini sayar; çocuk bakım desteği de nesille ilgilidir."),
    ("9", "Hız kameralarını da ekler: 3 + 2 + 4; kameralar can emniyetine yöneliktir."),
    ("10", "Bütün projeleri toplar; cami onarımı ve kameralar başka değerlerle ilgilidir.")]),
  "Nesil emniyeti, ailenin ve çocukların korunmasıdır.",
  "Aile danışma merkezi 3 milyon, çocuk bakım desteği 2 milyon: 3 + 2 = 5. Kameralar can, cami onarımı din değeriyle ilgilidir.",
  "Nesil için ayrılan bütçe 5 milyon TL'dir.",
  lambda: Z.tablo(["Proje", "Bütçe"], [["Aile danışma merkezi", "3 milyon TL"], ["Hız ölçüm kameraları", "4 milyon TL"], ["Çocuk bakım desteği", "2 milyon TL"], ["Cami onarımı", "1 milyon TL"]], baslik="Belediyenin yeni projeleri"),
  "Projeler ve bütçeleri yalnız tablodadır.", "tablo"),
39: ye("KG16", "iş yeri duyurusu", "15 ve 40 ile aynı iki kişilik konuşma kalıbı",
  "Farklı ülkelerden insanların çalıştığı bir fabrikanın girişine bir duyuru asıldı.\n\n**Duyurudaki uygulama hangi temel değeri, hangi yönden korumaktadır?**",
  sec("B", "Din; çalışanlar ibadetini engellenmeden yapabilmektedir.", [
    ("Akıl; çalışanlar mola vererek zihnini dinlendirmektedir.", "Molayı dinlenme sayar; duyuruda izinlerin nedeni ibadet olarak yazılmış."),
    ("Mal; çalışanlar izinli oldukları sürede de ücret almaktadır.", "Ücret ayrıntısına takılır; ücretin kesilmemesi ibadeti kolaylaştırmak içindir."),
    ("Nesil; çalışanlar bayramı ailesinin yanında geçirmektedir.", "Bayram iznini aileyle ilişkilendirir; duyuruda aileyle ilgili bir amaç yok.")]),
  "Din emniyeti, farklı inançtaki insanların ibadetini özgürce yapabilmesidir.",
  "Müslüman çalışana cuma namazı, Hristiyan çalışana Paskalya için izin veriliyor ve kimsenin ücreti kesilmiyor.",
  "Korunan değer din, yönü ibadet özgürlüğüdür.",
  lambda: Z.not_kagidi("İş yeri duyurusu", ["Cuma namazı kılacaklar 13.00'te molaya çıkabilir.", "Paskalya'yı kutlayacaklar o gün izinlidir.", "Bu izinlerde ücret kesilmez."]),
  "Uygulamanın ayrıntıları yalnız duyurudadır.", "belge"),
40: ok_({"A": "Bildiği bir yasak ayetini seçer; konuşmada içki ve kumardan söz edilmiyor.", "C": "Can için de kullanılabilen bir ayeti seçer ama değerini mal olarak yazar.", "D": "Koruma öğüdünü hatırlar; bu ayet aileye karşı sorumluluğu anlatır."},
  "Mâide suresinin 32. ayeti, bir canı yaşatmayı bütün insanları yaşatmaya benzetir.", "Melek'in sözü, bir insanın hayatını kurtarmanın bütün insanlığı yaşatmak gibi olduğunu anlatıyor.", "Ayet Mâide 32, değer candır."),
41: ye("KG17", "hız kazalarının verileri", "17 ile aynı D/Y ağacı",
  "Bir sürücü, “Hız yapıyorsam kendi canımı tehlikeye atıyorum, bu kimseyi ilgilendirmez.” diyor. Tabloda, bir yılda hız yüzünden olan kazalarda yaralananlar gösterilmiştir.\n\n**Sürücünün düşüncesini çürüten bilgi aşağıdakilerden hangisidir?**",
  sec("C", "Yaralananların yarısından çoğu sürücü değildir.", [
    ("Yaralananlar arasında en kalabalık grup sürücülerdir.", "Doğru bir bilgiyi kanıt sayar; bu bilgi başkalarının zarar gördüğünü göstermez."),
    ("Yaralanan yolcu sayısı, sürücü sayısından azdır.", "İki sayıyı karşılaştırır; bu, sürücünün düşüncesini zayıflatmaz."),
    ("Yaralananların beşte birinden azı yayadır.", "Oranı yanlış hesaplar: 15 ÷ 70, beşte birden fazladır.")]),
  "Bir düşünceyi çürüten bilgi, onun yok saydığı durumu göstermelidir: başkalarının zarar görmesi.",
  "Toplam 30 + 25 + 15 = 70. Sürücü olmayanlar 25 + 15 = 40 kişi; bu, 70'in yarısı olan 35'ten çok.",
  "Yaralananların yarısından çoğunun sürücü olmaması düşünceyi çürütür.",
  lambda: Z.tablo(["Yaralanan", "Kişi sayısı"], [["Sürücü", "30"], ["Yolcu", "25"], ["Yaya", "15"]], baslik="Hız kazalarında yaralananlar"),
  "Yaralananların dağılımı yalnız tablodadır.", "tablo"),
42: ye("KG11", "arkadaşın çizimi", "16 ile aynı yol ayrımı şeması; bulunan cüzdan T30'da da var",
  "Poyraz, okul kermesinde satmak üzere tişört hazırlıyor. Üzerine basmak istediği resmi, sınıf arkadaşı Lale çizip internette paylaşmıştı.\n\n**Emeğin de korunması gereken bir mal olduğu düşünülürse Poyraz ne yapmalıdır?**",
  sec("A", "Lale'den izin isteyip tişörte adını yazmalı", [
    ("Resmin renklerini değiştirip kendi adını yazmalı", "Küçük bir değişikliği yeni bir eser sayar; çizim yine Lale'nin emeğidir."),
    ("Resim herkese açık olduğu için izinsiz basmalı", "Paylaşılanı sahipsiz sanır; herkesin görebilmesi satma hakkı vermez."),
    ("Tişörtleri satıp Lale'ye sonradan haber vermeli", "Haber vermeyi yeterli görür; izin, kullanmadan önce alınır.")]),
  "Mal emniyeti, başkasının eşyası gibi emeğini de izinsiz kullanmamayı gerektirir.",
  "Resmi çizen Lale'dir. İnternette görülebilmesi, Poyraz'ın onu satmasına izin verildiği anlamına gelmez.",
  "Poyraz izin istemeli ve çizenin adını yazmalıdır."),
43: ye("KG15", "taksit ilanı", "14, 24 ve 32'den sonra dördüncü grafik; konu akılla zayıf ilişkili",
  "Bir mağaza, vitrinine telefon için bir ilan astı. Aynı telefonu peşin almak isteyen müşteriye ise 4800 TL fiyat verildi. Kur'an-ı Kerim'de, “…Mallarınızı aranızda batıl yollarla yemeyin…” (Nisâ suresi, 29. ayet) buyrulur.\n\n**İlana inanıp taksitle alan müşteriden, ilandaki sözün tersine kaç TL fazla alınmaktadır?**",
  sec("B", "1200", [
    ("500", "Bir aylık taksiti fazlalık sanır; ödenen toplamı hesaplamaz."),
    ("4800", "Peşin fiyatı yazar; istenen, taksit toplamı ile bu fiyatın farkıdır."),
    ("6000", "Taksitlerin toplamını bulur: 12 × 500; peşin fiyatı çıkarmayı unutur.")]),
  "Müşteriyi yanıltarak alınan fazla para, mal emniyetini zedeleyen haksız kazançtır.",
  "Taksitlerin toplamı 12 × 500 = 6000 TL. Peşin fiyat 4800 TL: 6000 − 4800 = 1200.",
  "Müşteriden 1200 TL fazla alınmaktadır.",
  lambda: C.afis("Peşin fiyatına taksit!", ["Aylık 500 TL", "12 ay"], "Peşin alanla taksitle alan aynı parayı öder."),
  "Taksit tutarı ve süresi yalnız ilandadır.", "belge"),
44: ok_(None, "Ayet, kumardan uzak durmayı ister; miktarın az ya da çok olması bunu değiştirmez.", "Para üzerine oynanan şans oyunu kumardır. Arda'ya düşen, katılmamak ve arkadaşlarını kırmadan uyarmaktır.", "Doğru davranış katılmayıp nazikçe uyarmaktır.",
  **sec("C", "Oyuna katılmayıp arkadaşlarını nazikçe uyarmak", [
    ("Kazandığı parayı yardım için kullanmak üzere katılmak", "İyi amacın kumarı uygun yapacağını düşünür; ayet kumardan kaçınmayı ister."),
    ("Para koymadan oyunu yöneten kişi olmayı kabul etmek", "Para koymamayı yeterli görür; yöneten kişi de kumara katkı sağlar."),
    ("Bir kez oynayıp hoşuna gitmezse oyunu bırakmak", "Bir kerenin zararsız olduğunu sanır; ayette böyle bir ayrım yok.")])),
45: ok_({"A": "Bu maddelere harcanan parayı düşünür; hadiste yasağın nedeni sarhoşluktur.", "C": "Ailenin zarar göreceğini düşünür; bu dolaylı bir sonuçtur, hadis sarhoşluğu anıyor.", "D": "Haram sözcüğüne bakıp dini seçer; soruda yasağın doğrudan koruduğu değer isteniyor."},
  "Sarhoşluk, insanın düşünme ve karar verme gücünü ortadan kaldırır.", "Hadiste yasağın nedeni 'sarhoşluk veren' sözüyle açıklanıyor; bu durum doğrudan aklı etkiler.", "İlgili değer akıldır."),
46: ok_(None, "Hadis, herkesi gözetimi altındakilerden sorumlu tutar.", "Anne ve babanın gözetimindekiler çocuklarıdır; nesil emniyeti onların sağlıklı ve ahlaklı yetişmesini gerektirir.", "Sorumluluk, çocukların iyi yetişmesine çalışmaktır.",
  **sec("A", "Çocuklarının sağlıklı ve güzel ahlaklı yetişmesine çalışmak", [
    ("Çocuklarının eğitimini tümüyle okula ve öğretmene bırakmak", "Okulu yeterli görür; hadis anne ve babayı da sorumlu tutuyor."),
    ("Çocuklarının istediği her şeyi zamanında satın almak", "Sorumluluğu eşya almak sanır; nesil emniyeti ahlak ve sağlığı da kapsar."),
    ("Çocuklarının bütün kararlarını onların yerine vermek", "Korumayı her şeye karar vermek sanır; çocuk sorumluluk almayı öğrenemez.")])),
47: ok_(None, "Hadis, sağlık ve boş vaktin değerinin çoğu kez bilinmediğini söyler.", "Efe tatilde hareketsiz ve uykusuz kalarak iki nimeti de boşa harcıyor.", "Uygun öğüt, sağlığın ve zamanın kıymetini bilip faydalı işler yapmaktır.",
  **sec("B", "“Sağlığının ve zamanının kıymetini bil, faydalı işlere de yer ver.”", [
    ("“Tatil dinlenmek içindir, istediğin kadar ekran başında kal.”", "Tatili boş geçirilecek zaman sayar; hadis boş vakitte aldanmaya karşı uyarır."),
    ("“Gençken hastalık az görülür, sağlığını ileride düşünürsün.”", "Sağlığı yaşlılığa bırakır; hadiste değeri bilinmeyen nimetlerden biri sağlıktır."),
    ("“Gündüz uyuyup gece ekran başında kalırsan yorulmazsın.”", "Yalnız uykusuzluğu çözmeye çalışır; zaman ve sağlık yine boşa gider.")])),
48: ok_(None, "Beş temel değer birbirine bağlıdır; bir zarar zincirleme yayılır.", "Kumar parayı tüketir ve kişinin sağlıklı düşünmesini bozar; şemadaki bağlar ailenin ve sağlığın da etkileneceğini gösterir.", "Zarar önce mal ve akılda, sonra öteki değerlerde görülür.",
  g=besgen,
  **sec("D", "Önce malı ve aklı etkiler; zamanla aile huzurunu ve sağlığı da bozar.", [
    ("Malı etkiler; kişi kazandığında öteki değerler zarardan korunmuş olur.", "Kazanmayı çözüm sanır; bağımlılık sürdükçe akıl ve aile yine zarar görür."),
    ("Aklı etkiler; mal, aile ve sağlık ise bu durumun dışında kalır.", "Bağımlılığı yalnız zihinle açıklar; şemada köşeler birbirine bağlı."),
    ("Dini etkiler; dünya hayatıyla ilgili öteki değerlere zarar vermez.", "Haram oluşuna bakıp dinle sınırlar; kumar parayı ve aileyi de etkiler.")])),
49: ye("KG10", "kayıp eşya dolabı", "23, 35 ve 36 ile aynı '?' akış şeması",
  "Okulun girişine kayıp eşyaların konacağı bir dolap yerleştirildi. Dolabın üzerine, mal emniyetini hatırlatan kısa bir yazı asılacak.\n\n**Dolaba en uygun yazı aşağıdakilerden hangisidir?**",
  sec("B", "“Bulduğun emanettir, sahibine ulaşsın!”", [
    ("“Bir hafta alınmayan, bulanın olsun!”", "Süre geçince eşyanın sahipsiz kaldığını sanır; mal yine sahibinindir."),
    ("“Eşyasını kaybeden, sonucuna katlansın!”", "Sorumluluğu kaybedene yükler; dolabın amacı eşyayı geri vermektir."),
    ("“İhtiyacın varsa dolaptan seçip al!”", "Dolabı bağış dolabıyla karıştırır; eşyaların sahipleri vardır.")]),
  "Bulunan eşya, onu bulana değil sahibine aittir; bulan için emanettir.",
  "Dolap, kaybolan eşyaların sahibine dönmesi için konmuş. Yazı bu amacı ve emaneti hatırlatmalıdır.",
  "En uygun yazı, bulunanın emanet olduğunu söyleyendir."),
50: ok_({"A": "Şefkati can değeriyle ilgili sanır; çocuğa şefkat göstermek nesille ilgilidir ve etiketi doğrudur.", "B": "Kul hakkını din değerine koyar; haksız mal almamak malla ilgilidir, etiketi doğrudur.", "D": "Kitabı eşya sayıp mal etiketi arar; okumak aklı geliştirir, etiketi doğrudur."},
  "Etiket, davranışın koruduğu değeri göstermelidir.", "Borcunu zamanında ödeyen kişi başkasının malını geri verir; panoda ise bu nota nesil etiketi konmuş.", "Yanlış etiketlenen not, borcu zamanında ödemektir."),
}
O = {
3: oy(("Ayette korunması vurgulanan temel değeri yazınız.", "Can (insan hayatı).", 3, None),
  ("Bir insanın hayatını kurtarmanın “bütün insanları yaşatmak” gibi değerlendirilmesinin anlamını açıklayınız.", "Her insanın hayatı çok değerlidir; bir cana yapılan iyilik ya da kötülük bütün insanlığa yapılmış gibi büyüktür." + K, 6, (3, "\"Hayat kurtarmak iyidir\" yazıp bir insanın bütün insanlık kadar değerli görülmesine değinmeyen cevap 3 puan alır."))),
6: oy(("Resimlerdeki nesneler ile ayette yasaklananların akıl üzerindeki etkilerini karşılaştırınız.", "Kitap, satranç ve ampulün simgelediği düşünme aklı geliştirir; ayette yasaklanan içki ve kumar aklı örter, ona zarar verir (her biri 3 puan).", 6, (3, "Yalnız resimlerin ya da yalnız yasaklananların etkisini açıklayan cevap 3 puan alır.")),
  ("Dinin aklı korumak için koyduğu bir yasak ve teşvik ettiği bir davranış yazınız.", "Yasak: içki, uyuşturucu ya da kumar. Teşvik: ilim öğrenmek, düşünmek, araştırmak (her biri 2 puan).", 4, (2, "Yalnız yasağı ya da yalnız teşvik edilen davranışı yazan cevap 2 puan alır.")),
  istem="Three panels side by side separated by thin vertical lines, warm wooden study room style. Left panel: a wooden bookshelf with three full rows of colourful books, all spines blank. Middle panel: a wooden chessboard on a table with a few black and white pieces standing in the middle of a game. Right panel: one large glowing light bulb hanging above an open blank notebook and a pencil. Do not show people, hands, numbers or any writing. Leave an empty white strip under each panel."),
7: oyy("KG15", "sigaranın yıllık gideri", "test 14 ile aynı beş değer grafiği",
  "Baran'ın amcası her ay sigaraya 3000 TL harcıyor. Baran, amcasının bir yılda sigaraya verdiği parayla yapılabilecekleri araştırıp bir tablo hazırladı.",
  ("Amcanın bir yıllık sigara giderini bulup tablodaki harcamaların toplamıyla karşılaştırınız.", "12 × 3000 = 36 000 TL. Tablo: 12 000 + 9000 + 15 000 = 36 000 TL. İkisi eşittir; bu parayla üçü de yapılabilir.", 4, (2, "Yıllık gideri ya da tablonun toplamını doğru bulup karşılaştırma yapmayan cevap 2 puan alır.")),
  ("Sigaranın zarar verdiği iki temel değeri nedenleriyle yazınız.", "Can: sağlığı bozar. Mal: her ay para boşa gider. Nesil: evdeki çocuklar dumandan zarar görür (her biri 2 puan)." + K, 4, (2, "Bir değeri nedeniyle yazan ya da iki değerin yalnız adını yazan cevap 2 puan alır.")),
  ("Baran'ın amcasına, onu kırmadan söyleyebileceği iki cümle yazınız.", "Amca, seninle uzun yıllar bisiklete binmek istiyorum. İstersen bırakmana yardım edecek bir uzman bulalım. Saygılı ve gerekçeli her cevap kabul edilir.", 3, (1, "Yalnız \"Sigarayı bırak\" diyen ya da suçlayan cevap 1 puan alır.")),
  g=lambda: Z.tablo(["Yapılabilecek", "Tutar"], [["Aileye iki bisiklet", "12 000 TL"], ["Yüzme kursu", "9000 TL"], ["Kısa bir aile tatili", "15 000 TL"]], baslik="Baran'ın tablosu"),
  gi="Karşılaştırılacak harcamalar yalnız tablodadır.", uy="tablo"),
9: oy(("Batuhan'ın düşüncesindeki hatayı yazınız.", "Dini ibadet ve ahiretle sınırlamıştır. Dinin gayesi dünya ve ahiret mutluluğudur; can, nesil, akıl, mal ve din emniyetini korumayı amaçlar." + K, 5, (3, "\"Din dünyayla da ilgilenir\" yazıp korunan değerlerden söz etmeyen cevap 3 puan alır.")),
  ("Görüşünüzü bir ayet ya da hadisle destekleyip hangi değeri koruduğunu yazınız.", "“Sarhoşluk veren her şey haramdır.” hadisi aklı korur. Bakara suresinin 195. ayetindeki kendini tehlikeye atmama öğüdü canı korur.", 4, (2, "Ayet ya da hadisi yazıp koruduğu değeri belirtmeyen cevap 2 puan alır; ayetin anlamını kendi sözüyle doğru yazmak yeterlidir."))),
11: oyy("KG14", "gezi planı", "her birimde yinelenen 'hatalı notları bul' kalıbı",
  "8-C sınıfı bir günlük müze gezisine çıkacak. Öğretmenleri, gezi planında dinin korumayı amaçladığı beş temel değerin gözetilmesini istedi. Öğrenciler dört madde yazdı.",
  ("Her maddenin gözettiği temel değeri yazınız.", "1: can. 2: mal. 3: din. 4: akıl (her biri 2 puan).", 8, (6, "Doğru eşleştirilen her madde 2 puandır; üç maddeyi doğru eşleştiren cevap 6 puan alır.")),
  ("Planda gözetilmeyen değeri bulup bu değer için bir madde yazınız.", "Nesil. “Velilere dönüş saati bildirilecek, öğrenciler ailesine teslim edilecek.” Aileyi ya da küçük yaştakileri koruyan her madde kabul edilir (değer 1, madde 3 puan).", 4, (1, "Eksik değerin nesil olduğunu yazıp uygun bir madde öneremeyen cevap 1 puan alır.")),
  g=lambda: Z.not_kagidi("Gezi planı", ["Alerjisi olan öğrencilerin listesi çıkarılacak.", "Harçlıklar, üzerinde ad yazılı zarflarda saklanacak.", "Namaz kılmak isteyenler için mola yeri belirlenecek.", "Müzede her öğrenci bir gözlem formu dolduracak."], numara=True),
  gi="Plandaki maddeler yalnız görseldedir.", uy="belge"),
14: oyy("KG13", "telefon anlaşması", "8.2.3, 8.2.5 ve 8.3.1 ile aynı X ve Y karşılaştırması",
  "On dört yaşındaki Ada ile babası, telefon kullanımı konusunda anlaşamıyor. Akşam yemeğinde ikisi de düşüncesini söyledi.",
  ("Babanın kaygısının ilgili olduğu iki temel değeri nedeniyle yazınız.", "Akıl: uykusuzluk dikkati bozar. Nesil: çocuğunu zararlı kişilerden korumak ister. Can da uykusuzluk ve güvenlik nedeniyle kabul edilir (her biri 2 puan).", 4, (2, "Bir değeri nedeniyle yazan ya da iki değerin yalnız adını yazan cevap 2 puan alır.")),
  ("Ada'nın sözlerinde haklı bulduğunuz bir yönü gerekçesiyle belirtiniz.", "Telefonu ders grubu için de kullanıyor; tümüyle yasaklanırsa derslerinden ve arkadaşlarından kopar." + K, 3, (1, "Haklı yönü yazıp gerekçe göstermeyen cevap 1 puan alır.")),
  ("İkisinin de kabul edebileceği iki kural öneriniz.", "Telefon saat 22.00'de salona bırakılacak. Tanımadığı biri yazarsa Ada babasına söyleyecek, babası da mesajlarını izinsiz okumayacak (her biri 2 puan)." + K, 4, (2, "Yalnız bir tarafın isteğini gözeten iki kural ya da tek uygun kural yazan cevap 2 puan alır.")),
  g=lambda: Z.balon([("Babası", "Gece ikiye kadar telefondasın, sabah uyanamıyorsun. Üstelik tanımadığın kişiler sana yazıyor."), ("Ada", "Ders grubumuz da telefonda. Tümüyle yasaklarsan ödevlerden habersiz kalırım.")]),
  gi="Tarafların gerekçeleri yalnız konuşma balonlarındadır.", uy="belge"),
15: oy(("Hadis ve ayetin dinin temel gayesiyle ilişkisini kendi cümlelerinizle yazınız.", "Hadis, kimseye zarar vermemeyi isteyerek canı, aklı, malı ve nesli korur; ayet, inançta zorlamayı reddederek din emniyetini korur (her biri 3 puan)." + K, 6, (3, "Yalnız hadisi ya da yalnız ayeti temel değerlerle ilişkilendiren cevap 3 puan alır.")),
  ("Bu ilkeleri okulunuzda uygulamak için yapabileceğiniz iki davranış yazınız.", "Merdivende itişme gibi zarar verebilecek şakalardan kaçınmak; farklı inançtaki arkadaşına saygı göstermek (her biri 2 puan)." + K, 4, (2, "Bir davranış yazan ya da iki davranışı da yalnız hadisle ilgili genel ifadeler olan cevap 2 puan alır."))),
}
T[8]["veri"] = "Bağımlılık aklı, kumar malı, kasksız motor kullanmak canı zedeliyor; her satırda başka değerler de etkilenmiş."
T[15]["kok"] = "Parkta kaykay yapan arkadaşı Emir'le konuşan Nisa, onu bir ayete dayanarak uyarmıştır.\n\n**Konuşmada Nisa'nın dayandığı ayet aşağıdakilerden hangisidir?**"
T[15]["veri"] = "Nisa, 'Canımız bize emanettir' diyor ve Kur'an'daki kendini tehlikeye atmama öğüdünü hatırlatıyor."
T[2]["g"] = lambda yol: svgyaz(yol, Z.not_kagidi("Güvenlik haftası denetim listesi", ["Yangın tatbikatı yapıldı, söndürücüler kontrol edildi.", "Servislerde emniyet kemeri takılıyor.", "Bisikletle gelen öğrenciler kask kullanıyor.", "Her sınıfta deprem çantası var."]))
T[2]["gorsel_islev"] = "Yapılan uygulamalar yalnız listededir."
