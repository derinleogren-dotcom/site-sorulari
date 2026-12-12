from s5_2_3_ortak import *
G = {}; S = []; T = "T05"

G[f"{T}_01"] = vv("V13", isaret=N4)
S.append(Q("Görselde bir depremle ilgili dört durum numaralandırılmıştır.\n\nNumaralı durumlardan hangisi depremden önce evde yapılan bir hazırlığı göstermektedir?",
           ["1", "2", "3", "4"], "C", "kolay", "Tip4c", "görselli", "resim", f"gorseller/{T}_01.svg", "a",
           "Deprem çantası depremden önce hazırlanır ve kolay ulaşılabilir bir yerde tutulur.", "3 numaralı görselde anne ve çocuk evde deprem çantası hazırlamaktadır; bu, depremden önce yapılır. 2 deprem anını, 4 ve 1 depremden sonrasını gösterir. Cevap C.",
           {"A": "Toplanma alanına depremden sonra gidilir.", "B": "Çömelme deprem anında yapılır.", "D": "Sınıftan çıkış depremden sonradır."}, cizim=cz("4 panel", "Deprem öncesi-anı-sonrası (V13)")))

G[f"{T}_02"] = vv("V02", bant={0: "Öğretmen", 1: "Ali", 2: "Zeynep", 3: "Defne", 4: "Can"})
S.append(Q("Görselde bir tatbikat sırasında öğrencilerin toplanma alanına gidişi verilmiştir.\n\nÖğrencilerin bu sırada gösterdiği doğru davranış aşağıdakilerden hangisidir?",
           ["Koşmadan, sırayla ve öğretmenin yönlendirmesine uyarak yürümeleri", "Toplanma alanına giderken sınıfa geri dönmeleri", "Toplanma alanı yerine okul kapısından dışarı çıkmaları", "Arkadaşlarını iterek öne geçmeye çalışmaları"], "A", "kolay", "Tip4b", "görselli + davranış", "resim", f"gorseller/{T}_02.svg", "b",
           "Tahliye sırasında koşmadan, itişmeden ve görevlilerin yönlendirmesiyle hareket edilir.", "Öğrenciler tek sıra hâlinde yürümekte, öğretmen de toplanma alanını göstermektedir. Cevap A.",
           {"B": "Tahliyede binaya geri dönülmez.", "C": "Okuldan dışarı çıkılmaz, toplanma alanına gidilir.", "D": "İtişmek kazalara yol açar."}, cizim=cz("sahne", "Toplanma alanına tahliye (V02)")))

G[f"{T}_03"] = vv("V04", bant={1: ["Deprem çantanız", "hazır olsun."], 2: ["Toplanma alanınızı", "öğrenin."], 3: ["Yangın söndürücünün", "yerini bilin."]}, zemin={1, 2, 3})
S.append(Q("Görselde başlığı henüz yazılmamış bir farkındalık afişi verilmiştir.\n\nBu afişe yazılabilecek en uygun başlık aşağıdakilerden hangisidir?",
           ["Sel Geliyor, Dikkat!", "Ormanlarımızı Koruyalım", "Trafik Kurallarına Uyalım", "Afetlere Hazırlıklı Olalım"], "D", "orta", "Tip4d", "görselli + başlık", "belge", f"gorseller/{T}_03.svg", "a",
           "Afiş başlığı, afişteki bilgilerin tamamını kapsamalıdır.", "Afişte deprem çantası, toplanma alanı ve yangın söndürücü bilgileri vardır. Bunların hepsi afetlere hazırlıkla ilgilidir. Cevap D.",
           {"A": "Afişte selle ilgili bilgi yoktur.", "B": "Afiş yalnızca ormanla ilgili değildir.", "C": "Afiş trafikle ilgili değildir."}, cizim=cz("afiş", "Başlıksız afiş (V04)")))

G[f"{T}_04"] = v06()
S.append(Q("Grafikte 20 öğrencinin bulunduğu bir sınıfta, ailelere etkinlikten önce ve sonra uygulanan anketin sonuçları verilmiştir. Simgeler soldan sağa sırasıyla deprem çantası olan, toplanma alanının yerini bilen ve dolaplarını duvara sabitleyen aile sayılarını göstermektedir.\n\nGrafiğe göre etkinlikten sonra en çok ailenin eksik kaldığı konu ve bu konuda eksiği olan aile sayısı aşağıdakilerin hangisinde birlikte verilmiştir?",
           [["Deprem çantası", "9"], ["Dolapları sabitleme", "11"], ["Toplanma alanı", "6"], ["Dolapları sabitleme", "9"]], "B", "zor", "Tip5c", "grafikli + işlem + sütunlu", "grafik", f"gorseller/{T}_04.svg", "c",
           "Değerlendirme sonuçları, bir sonraki etkinlikte üzerinde durulacak konuları gösterir.", "Etkinlikten sonra çantası olmayan 20 − 11 = 9, toplanma alanını bilmeyen 20 − 14 = 6, dolabını sabitlemeyen 20 − 9 = 11 ailedir. En çok eksik dolapları sabitlemededir. Cevap B.",
           {"A": "Çantası olmayan 9 aile vardır ama en çok eksik bu değildir.", "C": "Toplanma alanında eksik 6 ailedir, en az eksik budur.", "D": "9, dolabını sabitleyen aile sayısıdır."}, sutun=["Konu", "Eksiği olan aile"], cizim=cz("gruplu sütun grafik", "V06")))

G[f"{T}_05"] = vv("V08", bant={0: "1. durum", 1: "2. durum"}, bant_kalin=True)
S.append(Q("Görselde bir odadaki kitaplığın iki farklı durumu verilmiştir.\n\n1. durumdaki kitaplığın deprem sırasında oluşturabileceği tehlike aşağıdakilerden hangisidir?",
           ["Devrilip yakınındaki kişileri yaralayabilir.", "Kitapların sayfaları yırtılabilir.", "Odanın penceresi açılabilir.", "Odanın ışıkları sönebilir."], "A", "kolay", "Tip3e", "görselli + sonuç", "resim", f"gorseller/{T}_05.svg", "a",
           "Duvara sabitlenmemiş ağır eşyalar depremde devrilerek yaralanmalara yol açabilir.", "1. durumda kitaplık duvara bağlı değildir. Sarsıntıda devrilip yanındaki çocuğa zarar verebilir. Cevap A.",
           {"B": "Bu, deprem sırasındaki en önemli tehlike değildir.", "C": "Kitaplık pencereyle ilgili değildir.", "D": "Kitaplık ışıklarla ilgili değildir."}, cizim=cz("önce/sonra", "Kitaplık (V08)")))

G[f"{T}_06"] = vv("V16", bant={0: "Anne", 1: "Ali", 2: ["Hazırladığımız çantayı", "kapının yanına koyalım,", "herkes yerini bilsin."]})
S.append(Q("Görselde Ali ve annesinin evde deprem çantası hazırladığı an verilmiştir.\n\nAnnenin çantayı kapının yanına koymak istemesinin nedeni aşağıdakilerden hangisidir?",
           ["Çantanın evde daha az yer kaplaması", "Çantanın güneşte bozulmaması", "Afet anında çantaya hızla ulaşılabilmesi", "Misafirlerin çantayı görebilmesi"], "C", "kolay", "Tip3j", "görselli + neden", "konuşma", f"gorseller/{T}_06.svg", "b",
           "Deprem çantası herkesin bildiği ve kolay ulaşılabilen bir yerde durmalıdır.", "Kapının yanı, evden çıkarken uğranan bir yerdir. Çanta orada olursa afet anında hemen alınabilir. Cevap C.",
           {"A": "Amaç yer kazanmak değildir.", "B": "Amaç çantayı güneşten korumak değildir.", "D": "Amaç çantayı göstermek değildir."}, cizim=cz("sahne", "Evde çanta (V16)")))

G[f"{T}_07"] = vv("V22", bant={0: "Can", 1: "Anne", 2: "Baba", 3: "Dede"})
S.append(Q("Görselde Can'ın veli toplantısında deprem hazırlığı hakkında sunum yaptığı an verilmiştir. Can, sunumun ailelere ne kadar yararlı olduğunu öğrenmek istemektedir.\n\nCan'ın bu amaçla yapabileceği en uygun çalışma aşağıdakilerden hangisidir?",
           ["Sunumu bir hafta sonra aynı şekilde tekrar yapmak", "Sunumda kullandığı resimleri daha büyük hazırlamak", "Sunumun süresini kısaltmak", "Velilerden sunumla ilgili kısa bir form doldurmalarını istemek"], "D", "orta", "Tip3c", "görselli + değerlendirme", "resim", f"gorseller/{T}_07.svg", "c",
           "Değerlendirme formları ve anketler, etkinliğin hedef kitleye etkisini ölçer.", "Velilerin görüşleri bir formla toplanırsa sunumun yararlı olup olmadığı anlaşılır. Diğerleri değerlendirme yöntemi değildir. Cevap D.",
           {"A": "Tekrar yapmak etkiyi ölçmez.", "B": "Resimleri büyütmek bir değerlendirme değildir.", "C": "Süreyi kısaltmak bir değerlendirme değildir."}, cizim=cz("sahne", "Veli toplantısı (V22)")))

G[f"{T}_08"] = vv("V14", isaret=N8, bant={0: "Okulun zemin katının tahliye krokisi"}, yazi=KZ14)
S.append(Q("Görselde bir okulun zemin katının tahliye krokisi verilmiştir. Oklar tahliye yolunu, numaralar sınıfları göstermektedir.\n\n5 numaralı sınıftaki öğrenciler tahliye yolunu izleyerek çıkışa giderken koridorda hangi sınıfların önünden geçer?",
           ["1 ve 2", "3 ve 4", "7 ve 8", "1 ve 3"], "C", "orta", "Tip3k", "görselli + kroki", "şema", f"gorseller/{T}_08.svg", "b",
           "Tahliye krokileri en kısa ve güvenli çıkış yolunu gösterir.", "Oklar koridorda doğuya, çıkışa doğrudur. 5 numaralı sınıftan çıkan öğrenciler doğuya ilerler ve 7 ile 8 numaralı sınıfların önünden geçer. Cevap C.",
           {"A": "1 ve 2 batıda kalır.", "B": "3 ve 4 batıda kalır.", "D": "1 ve 3 batıda kalır."}, cizim=cz("kroki", "Tahliye krokisi (V14)")))

G[f"{T}_09"] = kartlar([("Hedef kitle 1", "Anaokulu çocukları", {}), ("Hedef kitle 2", "Çarşıdaki esnaf", {}), ("Hedef kitle 3", "Okuldaki öğrenciler", {})], sutun=3, baslik="Farkındalık etkinliğinin hedef kitleleri")
S.append(Q("Kartlarda farkındalık etkinliği yapılacak üç hedef kitle verilmiştir. Aşağıda bazı etkinlik türleri harflerle gösterilmiştir.\n\na) Dükkânları gezip kısa broşür bırakmak\nb) Resimli hikâye ve boyama sayfasıyla anlatmak\nc) Bütün sınıfların katıldığı bir tatbikat yapmak\n\nHedef kitleler ile en uygun etkinliklerin eşleştirilmesi aşağıdakilerin hangisinde doğru verilmiştir?",
           ["1-a, 2-b, 3-c", "1-b, 2-a, 3-c", "1-c, 2-a, 3-b", "1-b, 2-c, 3-a"], "B", "orta", "Tip2c", "görselli + eşleştirme", "şema", f"gorseller/{T}_09.svg", "a",
           "Etkinlik türü hedef kitlenin yaşına ve durumuna göre seçilir.", "Küçük çocuklara resimli anlatım (1-b), işinin başındaki esnafa broşür (2-a), okuldaki öğrencilere tatbikat (3-c) uygundur. Cevap B.",
           {"A": "Anaokulu çocukları için broşür uygun değildir.", "C": "Esnaf için tatbikat uygun değildir.", "D": "Esnafa tatbikat uygun değildir."}, cizim=cz("kartlar", "3 hedef kitle", "kod (svg)")))

G[f"{T}_10"] = akis([("1", "Sel uyarısı dinlenir."), ("2", "?"), ("3", "Yüksek bir yere çıkılır."), ("4", "Yetkililerin duyurusu beklenir.")])
S.append(Q("Görselde sel tehlikesine karşı hazırlanan bir broşürdeki adımlar verilmiştir. 2. adım silinmiştir.\n\nSilinen adıma aşağıdakilerden hangisi yazılmalıdır?",
           ["Evin elektriği ve doğal gazı kapatılır.", "Dere kenarına gidilip su izlenir.", "Araçla su basmış yoldan geçilir.", "Bodrum kattaki eşyalar toplanır."], "A", "orta", "Tip3i", "görselli + sıralama", "şema", f"gorseller/{T}_10.svg", "b",
           "Sel uyarısında evden ayrılmadan önce elektrik ve gaz kapatılır, yüksek yerlere çıkılır.", "Elektrik ve doğal gazın kapatılması, su basınca oluşabilecek kazaları önler; sonra yüksek bir yere çıkılır. Diğerleri tehlikelidir. Cevap A.",
           {"B": "Dere kenarına gitmek tehlikelidir.", "C": "Su basmış yoldan geçmek tehlikelidir.", "D": "Bodruma inmek sel sırasında tehlikelidir."}, cizim=cz("akış", "Sel anında yapılacaklar", "kod (svg)")))

S.append(Q("Bir öğrenci, deprem farkındalık etkinliği için bir plan hazırlamaktadır. Plana yazmayı düşündüğü bilgiler şunlardır:\n\nI. Etkinliğin amacı\nII. Kimin hangi görevi yapacağı\nIII. Etkinliğe katılacakların her birinin doğum tarihi\n\nBu bilgilerden hangilerinin planda yer alması gerekir?",
           ["Yalnız I", "I ve II", "I ve III", "II ve III"], "B", "kolay", "Tip1", "öncüllü + bağlam", "metin", None, "a",
           "Bir etkinlik planında amaç, hedef kitle, görevler, zaman, yer ve malzemeler bulunur.", "Amaç (I) ve görev dağılımı (II) planda bulunmalıdır. Katılanların doğum tarihleri plan için gerekli değildir (III). Cevap B.",
           {"A": "Görev dağılımı da gereklidir.", "C": "III gerekli değildir.", "D": "III gerekli değildir."}))

S.append(Q("Kerem'in sınıfı, okulun anasınıfındaki çocuklara depremde yapılacakları anlatmak istemektedir.\n\nBu hedef kitle için en uygun etkinlik aşağıdakilerden hangisidir?",
           ["Çocuklara depremin nedenlerini anlatan uzun bir yazı okumak", "Çocuklara deprem istatistiklerinden oluşan tablolar göstermek", "Çocuklardan depremle ilgili bir kompozisyon yazmalarını istemek", "Çocuklarla çök-kapan-tutun hareketini şarkı eşliğinde oyunla uygulamak"], "D", "orta", "Tip3g", "uzun şıklı + hedef kitle", "metin", None, "a",
           "Etkinlik yöntemi, hedef kitlenin yaşına ve özelliklerine uygun seçilir.", "Anasınıfı çocukları okuma-yazma bilmez ve uzun anlatımları izlemekte zorlanır. Oyun ve şarkıyla uygulama yapmak onlar için en uygunudur. Cevap D.",
           {"A": "Uzun yazı küçük çocuklar için uygun değildir.", "B": "İstatistik tabloları küçük çocuklar için uygun değildir.", "C": "Anasınıfı çocukları kompozisyon yazamaz."}))

S.append(Q("Bir sınıf, deprem çantasıyla ilgili bir broşür hazırlamaktadır.\n\nAşağıdakilerden hangisi bu broşürde yer alacak doğru bir bilgi DEĞİLDİR?",
           ["Çantadaki yiyeceklerin son kullanma tarihleri düzenli kontrol edilmelidir.", "Çanta evin en zor ulaşılan yerinde saklanmalıdır.", "Çantada su, fener, düdük ve ilk yardım malzemesi bulunmalıdır.", "Çantanın yeri ailedeki herkes tarafından bilinmelidir."], "B", "kolay", "Tip3a", "olumsuz + bağlam", "metin", None, "b",
           "Deprem çantası kolay ulaşılan bir yerde durmalı ve düzenli kontrol edilmelidir.", "Çanta afet anında hemen alınabilmelidir; zor ulaşılan yerde saklanması yanlıştır. Cevap B.",
           {"A": "Tarih kontrolü doğru bir bilgidir.", "C": "Bu malzemeler çantada bulunmalıdır.", "D": "Çantanın yeri herkesçe bilinmelidir."}, kok_tipi="olumsuz"))

S.append(Q("Bir sınıf, okul bahçesindeki açık panoya deprem afişleri asmıştır. İki gün sonra yağan yağmur nedeniyle afişlerin yazıları okunmaz hâle gelmiştir.\n\nSınıfın bu sorunu çözmek için yapabileceği en uygun çalışma aşağıdakilerden hangisidir?",
           ["Afiş asmaktan vazgeçmek", "Afişleri yalnızca sınıf içine asıp kimseye göstermemek", "Yağmur durana kadar etkinliği tamamen ertelemek", "Afişleri şeffaf dosyalara koyarak ya da kapalı alanlara asmak"], "D", "kolay", "Tip3f", "problem + bağlam", "metin", None, "b",
           "Uygulama sırasında karşılaşılan sorunlara uygun çözümler üretilir.", "Afişleri yağmurdan koruyacak bir yöntem seçmek, etkinliğin sürmesini sağlar. Cevap D.",
           {"A": "Vazgeçmek sorunu çözmez.", "B": "Afişin amacı çok kişiye ulaşmaktır.", "C": "Ertelemek kalıcı bir çözüm değildir."}))

yaz_set(KAZ, T, BAS + "Test 05", OC, S, G)
