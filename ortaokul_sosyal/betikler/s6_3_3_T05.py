from s6_3_3_ortak import *
G = {}; S = []; T = "T05"

G[f"{T}_01"] = vv("V09", isaret=N(7), bant={0: ""})
S.append(Q("Haritada Semerkant'tan Konya'ya uzanan bir ticaret yolu üzerindeki şehirler, Semerkant 1 olmak üzere batıya doğru sırayla numaralandırılmıştır. 1040'ta Selçuklular ile Gazneliler arasında yapılan Dandanakan Savaşı, Buhara'dan sonra gelen ve Selçukluların ilk merkezlerinden biri olan Merv şehrinin yakınlarında yapılmıştır.\n\nMerv şehri haritada hangi numarayla gösterilmiştir?",
           ["3", "2", "4", "5"], "A", "orta", "Tip2a", "görselli + harita", "harita", f"gorseller/{T}_01.svg", "a",
           "Haritadaki numaralar, metindeki konum bilgisiyle eşleştirilerek okunur.", "Semerkant 1, Buhara 2'dir. Buhara'dan sonra gelen Merv 3 numaradır. Cevap A.",
           {"B": "2 numara Buhara'dır.", "C": "4 numara Nişabur'dur.", "D": "5 numara Rey'dir."}, cizim=cz("harita", "Ticaret yolu (V09)")))

G[f"{T}_02"] = v02_bos("Kümbet", isaret=N(4), fs=60)
S.append(Q("Görselde Türklerin İslamiyet'i kabul etmeden önceki ve sonraki hayatlarından örnekler numaralı satırlarda eşleştirilmiştir. Her satırın solunda önceki dönem, sağında sonraki dönem yer almaktadır.\n\nHangi satırdaki değişim, Türklerin bilgiyi kaydetme ve aktarma biçiminin değiştiğini gösterir?",
           ["1", "2", "3", "4"], "A", "orta", "Tip2c", "görselli + sınıflama", "şema", f"gorseller/{T}_02.svg", "a",
           "Yazılı kaynakların biçimi, bilginin nasıl kaydedildiğini gösterir.", "1. satırda yazıtlı taşın yerini kitap almıştır. Bu, bilginin taşa kazınmak yerine kitaplara yazılmaya başlandığını gösterir. Cevap A.",
           {"B": "2. satır ibadet yeriyle ilgilidir.", "C": "3. satır konaklama ve ticaretle ilgilidir.", "D": "4. satır mezar geleneğiyle ilgilidir."}, cizim=cz("önce-sonra", "Değişim satırları (V02)")))

G[f"{T}_03"] = vv("V04", bant={0: "751", 1: "Talas Savaşı", 2: "1069", 3: "Kutadgu Bilig yazıldı", 4: "1088", 5: "İsfahan Ulu Camii kubbesi", 6: "1114", 7: "Ribat-ı Şerif Kervansarayı"})
S.append(Q("Zaman şeridinde Türk-İslam tarihine ait bazı olaylar tarihleriyle birlikte verilmiştir.\n\nKaşgarlı Mahmut, Divanü Lügati't-Türk'ü 1072-1074 yıllarında yazmıştır. Bu olay zaman şeridinde hangi iki olayın arasına yerleştirilmelidir?",
           ["Kutadgu Bilig'in yazılması ile İsfahan Ulu Camii'ne kubbe yapılması", "Talas Savaşı ile Kutadgu Bilig'in yazılması", "İsfahan Ulu Camii'ne kubbe yapılması ile Ribat-ı Şerif Kervansarayı'nın yapılması", "Ribat-ı Şerif Kervansarayı'nın yapılmasından sonra"], "A", "orta", "Tip5c", "görselli + kronoloji", "şema", f"gorseller/{T}_03.svg", "a",
           "Zaman şeridi olayların sırasını gösterir; yeni bir olay tarihine göre yerleştirilir.", "1072-1074 yılları 1069'dan sonra, 1088'den öncedir. Bu yüzden olay Kutadgu Bilig'in yazılması ile İsfahan Ulu Camii'ne kubbe yapılması arasına gelir. Cevap A.",
           {"B": "1072-1074, 1069'dan sonradır.", "C": "1072-1074, 1088'den öncedir.", "D": "1072-1074, 1114'ten öncedir."}, cizim=cz("zaman şeridi", "Olaylar (V04)")))

G[f"{T}_04"] = vv("V11", isaret=N(4), bant={0: "İftar sofrası", 1: "Bayram şekeri", 2: "Ramazan pidesi", 3: "Cami"})
S.append(Q("Görselde bugün de yaşatılan bazı gelenekler ve bir ibadet yeri gösterilmiştir.\n\nBu geleneklerin Türk kültüründe ortaya çıkmasının temel nedeni aşağıdakilerden hangisidir?",
           ["Türklerin İslamiyet'i kabul ederek oruç tutma ve bayram kutlama gibi ibadet ve gelenekleri benimsemesi", "Türklerin şehirlerde vakıf kurmaya başlaması", "Türklerin Kök Türk alfabesini kullanmaya devam etmesi", "Türklerin Çin ile ticaret yapmaya başlaması"], "A", "orta", "Tip3j", "görselli + neden", "resim", f"gorseller/{T}_04.svg", "b",
           "Yeni bir dinin kabulü, gündelik hayattaki geleneklerin de değişmesine yol açar.", "İftar, Ramazan pidesi ve bayram şekeri Ramazan orucu ve Ramazan Bayramı ile ilgilidir. Bunlar Türklerin İslamiyet'i kabul etmesiyle kültüre girmiştir. Cevap A.",
           {"B": "Vakıflar bu geleneklerin nedeni değildir; bu gelenekler Ramazan orucu ve bayramla ilgilidir.", "C": "Alfabe ile bu gelenekler arasında bir ilişki yoktur.", "D": "Bu gelenekler ticaretle değil dinle ilgilidir."}, cizim=cz("görsel dizi", "Ramazan gelenekleri (V11)")))

G[f"{T}_05"] = kavram("Vakıf", [("Medrese", "Öğrencilere eğitim"), ("Çeşme", "Halka su"), ("İmaret", "Yoksullara yemek"), ("Kervansaray", "Yolculara konaklama")])
S.append(Q("Zihin haritasında Türk-İslam devletlerinde vakıfların yaptırdığı bazı yapılar ve bu yapıların verdiği hizmetler gösterilmiştir.\n\nBu zihin haritasına göre vakıfların temel amacı aşağıdakilerden hangisidir?",
           ["Toplumun ihtiyaçlarını karşılamak ve yardımlaşmayı güçlendirmek", "Devlete vergi toplamak", "Orduya asker yetiştirmek", "Yalnızca zengin tüccarlara hizmet etmek"], "A", "orta", "Tip3b", "şemalı + çıkarım", "şema", f"gorseller/{T}_05.svg", "ç",
           "Vakıflar, gelirlerini toplumun yararına harcayan kurumlardır.", "Eğitim, su, yemek ve konaklama gibi hizmetler toplumun ortak ihtiyaçlarıdır. Vakıflar bu ihtiyaçları karşılayarak yardımlaşmayı güçlendirmiştir. Cevap A.",
           {"B": "Vakıflar vergi toplamaz; topladıkları gelirleri hizmete harcar.", "C": "Haritada orduyla ilgili bir hizmet yoktur.", "D": "Yoksullara yemek ve halka su gibi hizmetler herkese yöneliktir."}, cizim=cz("zihin haritası", "Vakıf hizmetleri", "kod (svg)")))

G[f"{T}_06"] = karsilastir(("Kök Türkler", ["Hükümdarın unvanı kağandır.", "Yönetme yetkisinin (kut) Gök Tanrı tarafından verildiğine inanılır.", "Önemli devlet işleri kurultayda görüşülür."]), ("Büyük Selçuklular", ["Hükümdarın unvanı sultandır.", "Hükümdarlık Allah'ın bir lütfu sayılır; halifenin onayı önem kazanır.", "Devlet işleri divanda görüşülür."]))
S.append(Q("Görselde İslamiyet'ten önceki Kök Türkler ile İslamiyet'ten sonraki Büyük Selçuklularda yönetim anlayışına ait bazı bilgiler karşılaştırılmıştır.\n\nBir öğrenci \"İslamiyet'in kabulü, Türklerin yönetim anlayışını da etkilemiştir.\" görüşünü desteklemek istemektedir. Öğrencinin kullanacağı en güçlü kanıt aşağıdakilerden hangisidir?",
           ["Hükümdarlığın Allah'ın bir lütfu sayılması ve halifenin onayının önem kazanması", "İki devlette de bir hükümdarın bulunması", "Kök Türklerde devlet işlerinin kurultayda görüşülmesi", "Kök Türk hükümdarlarının kağan unvanını kullanması"], "A", "orta", "Tip3k", "görselli + kanıt seçme", "kart", f"gorseller/{T}_06.svg", "a",
           "Bir görüşü desteklemek için doğrudan o görüşle ilgili bilgi seçilir.", "Hükümdarlık yetkisinin kaynağının Gök Tanrı'dan Allah'a dönüşmesi ve halifenin onayının önem kazanması, yönetim anlayışının İslamiyet'ten etkilendiğini doğrudan gösterir. Cevap A.",
           {"B": "Bu bir değişim değil, iki dönemde de olan bir durumdur.", "C": "Bu yalnızca önceki dönemi anlatır; değişimi göstermez.", "D": "Bu yalnızca önceki dönemi anlatır; değişimi göstermez."}, cizim=cz("karşılaştırma", "Yönetim anlayışı", "kod (svg)")))

S.append(Q("Türk-İslam devletlerinde eğitimle ilgili şu ifadeler verilmiştir:\n\nI. Medreselerde öğrenciler yetiştirilmiştir.\nII. Medreselerin giderleri çoğunlukla vakıflar tarafından karşılanmıştır.\nIII. Medreseler yalnızca göçebe obalarda kurulmuştur.\n\nBu ifadelerden hangileri doğrudur?",
           ["Yalnız I", "Yalnız II", "I ve II", "II ve III"], "C", "orta", "Tip1", "öncüllü + bilgi", "metin", None, "ç",
           "Medreseler vakıflarla desteklenen eğitim kurumlarıdır.", "Medreselerde öğrenci yetiştirilmiş (I), giderleri çoğunlukla vakıflarca karşılanmıştır (II). Medreseler şehirlerde kurulmuştur (III yanlış). Cevap C.",
           {"A": "II de doğrudur.", "B": "I de doğrudur.", "D": "III yanlıştır."}))

S.append(Q("Türkler arasında İslamiyet zamanla ve farklı yollarla yayılmıştır.\n\nAşağıdakilerden hangisi İslamiyet'in Türkler arasında yayılmasını kolaylaştıran etkenlerden biri değildir?",
           ["Kök Türk alfabesinin yaygınlaşması", "Ticaret yoluyla Müslüman tüccarlarla ilişki kurulması", "Ahmet Yesevi gibi mutasavvıfların öğütlerini Türkçe anlatması", "Tek Tanrı ve ahiret inancı gibi benzerliklerin bulunması"], "A", "orta", "Tip3a", "olumsuz + bilgi", "metin", None, "b",
           "Ticaret, Türkçe öğütler ve inanç benzerlikleri İslamiyet'in yayılmasını kolaylaştırmıştır.", "Kök Türk alfabesinin yaygınlaşması İslamiyet'in yayılmasıyla ilgili değildir; İslamiyet'ten sonra Arap alfabesi yaygınlaşmıştır. Cevap A.",
           {"B": "Müslüman tüccarlarla ilişkiler İslamiyet'in tanınmasını sağlamıştır.", "C": "Türkçe anlatılan öğütler halkın İslamiyet'i anlamasını kolaylaştırmıştır.", "D": "İnanç benzerlikleri İslamiyet'in benimsenmesini kolaylaştırmıştır."}, kok_tipi="olumsuz"))

G[f"{T}_09"] = balonlar([("Ayşe", "Türkler İslamiyet'i kabul edince bütün eski geleneklerini bıraktı.", dict(kiz=True, giysi=PAL[2], sac=1))])
S.append(Q("Görselde Ayşe'nin söyledikleri verilmiştir. Ayşe'nin bilgisi yanlıştır.\n\nAyşe'nin bilgisini düzeltmek için aşağıdakilerden hangisi söylenmelidir?",
           ["Türkler misafirperverlik, ata binicilik ve büyüklere saygı gibi bazı eski geleneklerini sürdürmüştür.", "Türkler İslamiyet'i kabul ettikten sonra hiçbir şeyi değiştirmemiştir.", "Türkler İslamiyet'i hiçbir zaman kabul etmemiştir.", "Türkler eski geleneklerini yalnızca Araplara öğretmiştir."], "A", "orta", "Tip3d", "görselli + düzeltme", "konuşma", f"gorseller/{T}_09.svg", "ç",
           "Türkler İslamiyet'ten sonra bazı geleneklerini değiştirmiş, bazılarını sürdürmüştür.", "Türkler misafirperverlik, ata binicilik ve büyüklere saygı gibi geleneklerini İslamiyet'ten sonra da yaşatmıştır. Cevap A.",
           {"B": "Bu da yanlıştır; yazı, mimari ve mezar geleneği gibi alanlarda değişim olmuştur.", "C": "Türklerin büyük bölümü İslamiyet'i kabul etmiştir.", "D": "Bu, Ayşe'nin yanılgısını düzeltmez."}, cizim=cz("konuşma balonu", "Ayşe'nin yanılgısı", "kod (svg)")))

S.append(Q("İslamiyet'i kabul eden Türkler, Arap alfabesini kullanmaya başlamıştır. Bu sayede İslam dünyasında Arapça yazılmış din, tıp, matematik ve astronomi kitaplarını okuyabilmişlerdir.\n\nTürkler Arap alfabesini kullanmaya başlamasaydı aşağıdakilerden hangisi beklenirdi?",
           ["İslam dünyasındaki bilimsel ve dinî eserlerden yararlanmaları zorlaşırdı.", "Türkler hiç konuşamazdı.", "Türkçe tamamen ortadan kalkardı.", "Türkler hiç devlet kuramazdı."], "A", "orta", "Tip3c", "bağlam + varsayım", "metin", None, "ç",
           "Ortak alfabe, farklı toplumların eserlerinden yararlanmayı kolaylaştırır.", "Metne göre Arap alfabesi, İslam dünyasındaki kitapları okumayı sağlamıştır. Bu alfabe kullanılmasaydı bu eserlerden yararlanmak zorlaşırdı. Cevap A.",
           {"B": "Alfabe konuşmayı değil yazıyı ilgilendirir.", "C": "Türkçe, alfabeden bağımsız olarak konuşulmaya devam ederdi.", "D": "Türkler İslamiyet'ten önce de devletler kurmuştur."}))

S.append(Q("Yusuf Has Hacib, Kutadgu Bilig'de yöneticinin adaletli olması, halkı gözetmesi ve kanunlara uyması gerektiğini anlatmıştır.\n\nBu öğütlerin günümüzle karşılaştırılmasıyla ilgili en uygun ifade aşağıdakilerden hangisidir?",
           ["Adaletli yönetim ve kanunlara uyma düşüncesi, günümüzde de hukuk devleti ve eşitlik gibi ilkelerle önemini korumaktadır.", "Günümüzde devletler anayasayla yönetildiği için adalet yalnızca mahkemelerin işidir; ülkeyi yönetenlerin adaletli davranması ve halkı gözetmesi beklenmez.", "Kutadgu Bilig'deki öğütler yalnızca XI. yüzyıldaki hükümdarlara yöneliktir, bu nedenle günümüzün yönetim anlayışı için hiçbir anlam ve değer taşımaz.", "Günümüzde kanunlar halk tarafından değil yalnızca hükümdarlar tarafından konulduğu için bu öğütler hiçbir değişiklik olmadan aynen geçerlidir."], "A", "zor", "Tip3f", "uzun şıklı + karşılaştırma", "metin", None, "c",
           "Geçmişteki yönetim öğütleri günümüzün ilkeleriyle karşılaştırılabilir.", "Kutadgu Bilig'deki adalet ve kanunlara uyma vurgusu, günümüzdeki hukuk devleti ve eşitlik ilkeleriyle örtüşür. Cevap A.",
           {"B": "Günümüzde yöneticilerin de adaletli olması ve kanunlara uyması beklenir.", "C": "Adalet gibi değerler günümüzde de önemlidir.", "D": "Günümüzde kanunları hükümdarlar değil, seçilmiş meclisler yapar."}))

S.append(Q("İslamiyet'in kabulünden sonra Türkler arasında yaygınlaşan, Arap harfleriyle güzel yazı yazma sanatına ne ad verilir?",
           ["Hat", "Tezhip", "Ebru", "Minyatür"], "A", "orta", "Tip4a", "bağlam + kavram", "metin", None, "b",
           "Hat, yazıyı bir sanata dönüştürür.", "Arap harfleriyle güzel yazı yazma sanatına hat denir. Cevap A.",
           {"B": "Tezhip, kitap sayfalarını altın ve boyayla süsleme sanatıdır.", "C": "Ebru, su üzerine boya serpilerek yapılan kâğıt süsleme sanatıdır.", "D": "Minyatür, kitaplarda konuyu anlatan küçük resimlerdir."}))

G[f"{T}_13"] = sutun_grafik("Bir kervansaraya bir ayda gelen tüccarlar", ["Semerkant", "Buhara", "Rey", "Bağdat"], [8, 4, 10, 6], eksen="Tüccar sayısı", ymax=12, adim=2, deger_yaz=True)
S.append(Q("Grafikte bir kervansaraya bir ayda farklı şehirlerden gelen tüccarların sayısı gösterilmiştir.\n\nBu kervansaraya bir ayda gelen tüccarların toplam sayısı kaçtır?",
           ["28", "24", "30", "18"], "A", "kolay", "Tip5a", "grafikli + işlem", "grafik", f"gorseller/{T}_13.svg", "a",
           "Toplam, grafikteki bütün değerlerin toplanmasıyla bulunur.", "8 + 4 + 10 + 6 = 28. Cevap A.",
           {"B": "Bir değer eksik toplanmıştır.", "C": "Toplama işleminde hata yapılmıştır.", "D": "Yalnızca Rey ve Semerkant toplanmıştır."}, cizim=cz("sütun grafik", "Kervansaray", "kod (svg)")))

G[f"{T}_14"] = akis([("1", "Ticaret yolunun geçmesi"), ("2", "Kervansaray yapılması"), ("3", "?"), ("4", "Şehrin büyümesi")], yon='yatay')
S.append(Q("Görseldeki akışta ticaret yolu üzerindeki bir yerleşim yerinin büyüme süreci gösterilmiştir. Üçüncü kutu boş bırakılmıştır.\n\nBoş kutuya aşağıdakilerden hangisi yazılmalıdır?",
           ["Tüccar ve zanaatkârların buraya yerleşmesi", "Kurgan yapılması", "Halkın göçebe hayata dönmesi", "Ticaret yolunun kapanması"], "A", "orta", "Tip3i", "görselli + sıralama", "şema", f"gorseller/{T}_14.svg", "ç",
           "Ticaret yolları ve kervansaraylar yerleşim yerlerinin büyümesini sağlamıştır.", "Kervansaray çevresinde ticaret canlanınca tüccar ve zanaatkârlar yerleşir, böylece şehir büyür. Cevap A.",
           {"B": "Kurgan, İslamiyet'ten önceki mezar geleneğidir.", "C": "Göçebeliğe dönüş şehrin büyümesini açıklamaz.", "D": "Yolun kapanması şehrin küçülmesine yol açar."}, cizim=cz("akış", "Şehrin büyümesi", "kod (svg)")))

anahtar_s(S, 3305, {6: "C"})
yaz_set(KAZ, T, BAS + "Test 05", OC, S, G)
