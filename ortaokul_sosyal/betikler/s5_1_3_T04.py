from s5_1_3_ortak import *
G = {}; S = []; T = "T04"

# 1 · O · A · Tip3j (görselli neden)
G[f"{T}_01"] = vg("SB.5.1.3_V19", bant={0: "Dede", 1: "Zeynep", 2: "Nine", 3: "Emre"})
S.append(Q("Görselde, bayramın ilk günü dedesini ve ninesini ziyaret eden Zeynep ile Emre verilmiştir. Bayramlarda büyükler ziyaret edilir, küçüklere ikramda bulunulur, küs olanlar barışır.\n\nBayram ziyaretleri geleneğinin sürdürülmesinin toplumsal birliğe en önemli katkısı aşağıdakilerden hangisidir?",
           ["Aile, akraba ve komşular arasındaki bağları güçlendirmesi", "İnsanların yalnızca kendi evlerinde vakit geçirmesini sağlaması",
            "Bayramlarda alışverişin artmasını sağlaması", "Çocukların okul derslerine daha çok çalışmasını sağlaması"], "A", "orta", "Tip3j", "görselli + neden", "resim", f"gorseller/{T}_01.svg", "b",
           "Bayram ziyaretleri gibi gelenekler, insanlar arasındaki sevgi ve dayanışma bağlarını güçlendirir.", "Ziyaret, ikram ve barışma insanları bir araya getirir; bağlar güçlenir. Cevap A.",
           {"B": "Ziyaret, insanların bir araya gelmesidir.", "C": "Alışveriş bu geleneğin amacı değildir.", "D": "Gelenekle ilgisi yoktur."}, cizim=cz("resim", "Bayram ziyareti (V19)")))

# 2 · K · C · Tip3h (kavram / örnek)
S.append(Q("Gönüllülük, bir kişinin karşılık beklemeden ve kendi isteğiyle topluma yararlı bir işte çalışmasıdır.\n\nAşağıdakilerden hangisi gönüllülüğe örnektir?",
           ["Ücret karşılığında komşusunun bahçesini sulayan Mert", "Öğretmeni zorunlu ödev verdiği için rapor yazan Can",
            "Hafta sonları kendi isteğiyle mahalle kütüphanesinde kitap düzenleyen Selin", "Annesi istediği için odasını toplayan Ece"], "C", "kolay", "Tip3h", "kavram", "metin", None, "a",
           "Gönüllülük; karşılıksız, isteğe bağlı ve topluma yararlı bir çalışmadır.", "Selin kendi isteğiyle, karşılıksız ve topluma yararlı bir iş yapmaktadır. Cevap C.",
           {"A": "Ücret alınmaktadır.", "B": "Zorunlu bir ödevdir.", "D": "İstek üzerine yapılan kişisel bir iştir."}))

# 3 · Z · B · Tip5a (öncüllü + grafik)
G[f"{T}_03"] = sutun_grafik("Fidan kampanyasında sınıfların diktiği fidan sayısı", ["5/A", "5/B", "5/C", "5/D"], [30, 50, 20, 40], eksen="Fidan sayısı", ymax=60, adim=10)
S.append(Q("Bir okulun beşinci sınıfları, erozyonla mücadele için düzenlenen fidan dikme kampanyasına katılmıştır. Grafikte sınıfların diktiği fidan sayıları verilmiştir.\n\nGrafiğe göre,\nI. 5/B ile 5/D'nin diktiği fidan sayılarının toplamı 90'dır.\nII. 5/A'nın diktiği fidan sayısı, 5/C'ninkinin iki katından azdır.\nIII. Sınıflar toplam 150 fidan dikmiştir.\n\nyargılarından hangilerine ulaşılabilir?",
           ["Yalnız I", "I ve II", "I ve III", "II ve III"], "B", "zor", "Tip5a", "öncüllü + grafikli", "grafik", f"gorseller/{T}_03.svg", "e",
           "Çevreye yönelik kampanyalar da toplumsal dayanışmanın bir parçasıdır.", "50 + 40 = 90 (I). 30 < 2 × 20 = 40 (II). 30 + 50 + 20 + 40 = 140 olduğu için III yanlıştır. Cevap B.",
           {"A": "II de grafikten çıkar.", "C": "Toplam 140'tır.", "D": "Toplam 140'tır."}, cizim=cz("sütun grafiği", "30, 50, 20, 40", "kod (svg)")))

# 4 · O · C · Tip1 (öncüllü, bağlam)
S.append(Q("Mert'in evinde çıkan yangında okul eşyaları ve ev eşyalarının bir kısmı zarar görmüştür. Sınıf arkadaşları Mert için defter ve kalem toplamıştır. Öğretmeni velilere durumu anlatarak destek istemiş, komşuları da ev onarılana kadar aileyi misafir etmiştir.\n\nBu olaydan,\nI. Dayanışmaya farklı kişi ve gruplar katılmıştır.\nII. Yardımlaşma yalnızca para vererek yapılabilir.\nIII. Zor durumdaki kişiye destek olmak, toplumsal birliği güçlendirir.\n\nsonuçlarından hangilerine ulaşılabilir?",
           ["Yalnız I", "I ve II", "I ve III", "II ve III"], "C", "orta", "Tip1", "öncüllü + bağlam", "metin", None, "b",
           "Dayanışma; eşya, emek ve misafirlik gibi farklı biçimlerde ve farklı kişilerle yapılabilir.", "Arkadaşlar, öğretmen, veliler ve komşular katılmıştır (I). Defter, kalem ve misafirlik para dışı yardımlardır (II yanlış). Destek birliği güçlendirir (III). Cevap C.",
           {"A": "III de olaydan çıkar.", "B": "II olayla çelişir.", "D": "II olayla çelişir."}))

# 5 · K · D · Tip4d (görsel kavram)
G[f"{T}_05"] = vg("SB.5.1.3_V08")
S.append(Q("Görselde, depremden sonra bir toplanma alanına gelen aileye yardım eden itfaiyeci, kurulan çadırlar ve gıda kolisi getiren bir kamyon verilmiştir.\n\nGörseldeki çadırlar ve koliler, afetten etkilenen insanların öncelikle hangi ihtiyaçlarının karşılanmasına yöneliktir?",
           ["Eğlence ve oyun", "Ulaşım ve iletişim", "Eğitim ve öğretim", "Barınma ve beslenme"], "D", "kolay", "Tip4d", "görselli", "resim", f"gorseller/{T}_05.svg", "e",
           "Afetlerden sonra yapılan ilk yardımlar barınma ve beslenme gibi temel ihtiyaçlara yöneliktir.", "Çadır barınma, gıda kolisi beslenme ihtiyacını karşılar. Cevap D.",
           {"A": "Görselde oyun yoktur.", "B": "Kamyon yardımı taşır; amaç ulaşım değildir.", "C": "Okul ya da ders ögesi yoktur."}, cizim=cz("resim", "Toplanma alanı (V08)")))

# 6 · O · C · Tip3d (akış düzeltme)
G[f"{T}_06"] = akis([("1", "İhtiyaçları belirleme"), ("2", "Kolileri dağıtma"), ("3", "Bağışları toplama"), ("4", "Teşekkür etme")])
S.append(Q("Görselde, Elif'in bir yardım kampanyasının aşamalarını göstermek için hazırladığı akış şeması verilmiştir. Öğretmeni, şemada iki aşamanın yerinin yanlış olduğunu söylemiştir.\n\nŞemanın doğru olması için hangi iki aşamanın yeri değiştirilmelidir?",
           ["1 ve 2", "1 ve 3", "2 ve 3", "3 ve 4"], "C", "orta", "Tip3d", "görselli + düzeltme", "şema", f"gorseller/{T}_06.svg", "e",
           "Bir yardım kampanyası ihtiyaç belirleme, toplama, dağıtma ve teşekkür sırasıyla yürütülür.", "Bağışlar toplanmadan dağıtılamaz; 2 ve 3 yer değiştirmelidir. Cevap C.",
           {"A": "İhtiyaç belirleme ilk aşamadır.", "B": "İhtiyaç belirleme toplamadan önce gelir.", "D": "Teşekkür son aşamadır."}, cizim=cz("akış şeması", "Dört aşama, ikisi yanlış yerde", "kod (svg)")))

# 7 · Z · D · Tip5d (resimli grafik)
G[f"{T}_07"] = vg("SB.5.1.3_V10", bant={0: "= 20 TL"}, bant_kalin=True)
S.append(Q("Ali, Zeynep, Emre ve Can, hayvan barınağı için açılan kumbaraya para atmıştır. Resimli grafikte satırlar yukarıdan aşağıya Ali, Zeynep, Emre ve Can'a aittir.\n\nBuna göre Zeynep ile Can'ın attığı paranın toplamı, Ali ile Emre'nin attığı paranın toplamından kaç TL fazladır?",
           ["20", "40", "60", "80"], "D", "zor", "Tip5d", "grafikli + bağlam", "grafik", f"gorseller/{T}_07.svg", "e",
           "Küçük katkıların toplamı büyük bir yardıma dönüşür.", "Zeynep + Can = 6 + 5 = 11 simge; Ali + Emre = 4 + 3 = 7 simge. Fark 4 simge = 4 × 20 = 80 TL. Cevap D.",
           {"A": "Fark tek simge sanılmıştır.", "B": "Simge değeri 10 TL alınmıştır.", "C": "Fark 3 simge sayılmıştır."}, cizim=cz("resimli grafik", "4, 6, 3, 5 simge (V10)")))

# 8 · K · B · Tip3a (olumsuz)
S.append(Q("Okulda, ihtiyaç sahibi öğrencilere destek olmak için kermes düzenlenmiştir.\n\nKermese katılan bir öğrencinin aşağıdaki davranışlarından hangisi kermesin amacına <u>uygun değildir</u>?",
           ["Evde ailesiyle kek hazırlayıp kermese getirmek", "Satıştan elde ettiği parayı kendi harçlığına eklemek",
            "Stantta satış görevini üstlenmek", "Kermes afişlerini okulun panolarına asmak"], "B", "kolay", "Tip3a", "olumsuz + bağlam", "metin", None, "e",
           "Dayanışma etkinliklerinde elde edilen gelir, amacına uygun biçimde kullanılmalıdır.", "Kermes geliri ihtiyaç sahiplerine ayrılmıştır; kişisel harçlığa eklenemez. Cevap B.",
           {"A": "Ürün getirmek katkıdır.", "C": "Görev üstlenmek katkıdır.", "D": "Duyuru yapmak katkıdır."}, kok_tipi="olumsuz"))

# 9 · O · B · K13 (görüş değerlendirme)
G[f"{T}_09"] = vg("SB.5.1.3_V09", bant={0: ["Ali:", "Sınıfımıza yeni", "top alalım."], 1: ["Zeynep:", "İhtiyacı olan", "arkadaşlarımıza", "kırtasiye alalım."],
                                       2: ["Elif:", "Kermesi", "gelecek ay", "yapalım."], 3: ["Kerem:", "Parayı", "kumbarada", "saklayalım."]})
S.append(Q("Görselde, kermes gelirinin nasıl kullanılacağını konuşan dört öğrencinin önerileri verilmiştir. Kermes, ihtiyaç sahibi öğrencilere destek olmak amacıyla düzenlenmiştir.\n\nHangi öğrencinin önerisi kermesin amacına en uygundur?",
           ["Ali", "Zeynep", "Elif", "Kerem"], "B", "orta", "K13", "görselli + görüş", "belge", f"gorseller/{T}_09.svg", "d",
           "Dayanışma etkinliklerinin geliri, belirlenen amaç doğrultusunda ihtiyaç sahiplerine ulaştırılmalıdır.", "Zeynep'in önerisi geliri ihtiyaç sahibi öğrencilere yönlendirir. Cevap B.",
           {"A": "Top sınıfın kendi isteğidir.", "C": "Elif gelirin kullanımıyla ilgili bir öneri sunmamaktadır.", "D": "Saklanan para kimseye ulaşmaz."}, cizim=cz("konuşma balonları", "Dört öneri (V09)")))

# 10 · Z · A · Tip3b (uzun şıklı çıkarım)
S.append(Q("2023 yılında Kahramanmaraş merkezli depremlerden sonra ülkenin her yerinden gönüllüler bölgeye gitmiştir. Okullarda yardım kolileri hazırlanmış, birçok aile depremden etkilenenleri evinde misafir etmiştir. Esnaf ürünlerini, sanatçılar konser gelirlerini bölgeye göndermiştir.\n\nBu bilgilerden çıkarılabilecek en kapsamlı yargı aşağıdakilerden hangisidir?",
           ["Zor zamanlarda toplumun farklı kesimleri birlikte dayanışma gösterir.", "Afetlerden sonra yardım çalışmalarına yalnızca resmî kurumların görevlileri katılabilir.",
            "Deprem bölgesine yapılan yardımlar yalnızca gıda kolilerinden oluşmuştur.", "Afetlerden yalnızca afet bölgesinde yaşayan insanlar sorumludur."], "A", "zor", "Tip3b", "uzun şıklı + bilgi metni", "metin", None, "b",
           "Afetler gibi zor zamanlarda toplumun bütün kesimlerinin dayanışması, toplumsal birliği güçlendirir.", "Gönüllüler, okullar, aileler, esnaf ve sanatçılar birlikte yardım etmiştir. Cevap A.",
           {"B": "Gönüllüler ve aileler de katılmıştır.", "C": "Misafirlik, ürün ve konser geliri de vardır.", "D": "Ülkenin her yerinden yardım gelmiştir."}))

# 11 · K · B · Tip4a (görselli öncüllü)
G[f"{T}_11"] = vg("SB.5.1.3_V03", bant={0: "Veli", 1: "Nine"})
S.append(Q("Görselde, bir okulun kermes günü verilmiştir.\n\nGörsele göre,\nI. Kermeste yiyecek ve içecekler bulunmaktadır.\nII. Satış masasında bir bağış kutusu vardır.\nIII. Kermes bir sınıfın içinde yapılmaktadır.\n\nifadelerinden hangileri söylenebilir?",
           ["Yalnız I", "I ve II", "I ve III", "II ve III"], "B", "kolay", "Tip4a", "görselli + öncüllü", "resim", f"gorseller/{T}_11.svg", "e",
           "Kermes, okul ve mahallede yapılan, satış gelirinin yardıma ayrıldığı bir etkinliktir.", "Masada kek, sandviç, meyve suyu ve pizza (I), sağ uçta bağış kutusu (II) vardır. Kermes okul bahçesindedir (III yanlış). Cevap B.",
           {"A": "II de görselde vardır.", "C": "Kermes bahçede yapılmaktadır.", "D": "III görselle çelişir."}, cizim=cz("resim", "Okul kermesi (V03)")))

# 12 · K · A · Tip4c (görsel değer)
G[f"{T}_12"] = vg("SB.5.1.3_V04", bant={0: "1. resim", 1: "2. resim"}, bant_kalin=True)
S.append(Q("Görselde, okuldan dönen Ali ile Zeynep'in yolda karşılaştığı bir durum verilmiştir.\n\n2. resimde Ali ile Zeynep'in davranışı en çok hangi değere örnektir?",
           ["Yardımseverlik", "Tutumluluk", "Bilimsellik", "Estetik"], "A", "kolay", "Tip4c", "görselli + değer", "resim", f"gorseller/{T}_12.svg", "e",
           "Yardımseverlik, ihtiyacı olana karşılık beklemeden destek olmaktır.", "Ali ile Zeynep, yaşlı kadının ağır sepetlerini taşımaktadır. Cevap A.",
           {"B": "Tutumluluk, kaynakları dikkatli kullanmaktır.", "C": "Bilimsellik araştırmayla ilgilidir.", "D": "Estetik güzellikle ilgilidir."}, cizim=cz("önce/sonra", "Nineye yardım (V04)")))

# 13 · Z · D · Tip5b (tablo okuma)
G[f"{T}_13"] = tablo_svg(["Öğrenci", "Kitap bağışı", "Kütüphane düzenleme", "Afiş hazırlama"],
                         [["Ece", "Var", "Var", "Yok"], ["Can", "Var", "Yok", "Yok"], ["Defne", "Yok", "Var", "Var"], ["Yusuf", "Var", "Yok", "Var"]],
                         genis=[190, 240, 330, 240], ust="Okul kütüphanesi kampanyasına katkılar")
S.append(Q("Tabloda, okul kütüphanesini zenginleştirme kampanyasına dört öğrencinin yaptığı katkılar \"Var\" ya da \"Yok\" olarak verilmiştir. Kitap bağışı eşya katkısı; kütüphane düzenleme ve afiş hazırlama emek katkısıdır.\n\nBuna göre hem eşya hem de emek katkısı yapan öğrenciler aşağıdakilerin hangisinde birlikte verilmiştir?",
           ["Can ve Defne", "Ece ve Can", "Defne ve Yusuf", "Ece ve Yusuf"], "D", "zor", "Tip5b", "tablolu + bağlam", "tablo", f"gorseller/{T}_13.svg", "c",
           "Dayanışmaya eşya, emek ve zaman gibi farklı biçimlerde katkı sağlanabilir.", "Ece kitap ve düzenleme, Yusuf kitap ve afiş katkısı yapmıştır. Can yalnız eşya, Defne yalnız emek katkısı yapmıştır. Cevap D.",
           {"A": "Can yalnız eşya, Defne yalnız emek vermiştir.", "B": "Can emek katkısı yapmamıştır.", "C": "Defne kitap bağışlamamıştır."}, cizim=cz("tablo", "4 öğrenci × 3 katkı", "kod (svg)")))

# 14 · O · C · Tip3i (sıralama, kartlar)
G[f"{T}_14"] = kartlar([("K", "Toplanan kitaplar köy okuluna gönderildi.", None), ("L", "Öğrenciler, köy okulunun kitaba ihtiyacı olduğunu öğrendi.", None),
                        ("M", "Sınıfta kampanya için görev dağılımı yapıldı.", None), ("N", "Köy okulundan teşekkür mektubu geldi.", None)], 2, numara=False,
                       baslik="5/B sınıfının kitap kampanyası")
S.append(Q("Görselde, 5/B sınıfının düzenlediği kitap kampanyasıyla ilgili olaylar karışık olarak verilmiştir.\n\nBu olayların oluş sırası aşağıdakilerin hangisinde doğru verilmiştir?",
           ["L, K, M, N", "M, L, K, N", "L, M, K, N", "L, M, N, K"], "C", "orta", "Tip3i", "görselli + sıralama", "belge", f"gorseller/{T}_14.svg", "e",
           "Dayanışma faaliyeti ihtiyacın fark edilmesiyle başlar, planlama ve uygulamayla sürer.", "Önce ihtiyaç öğrenilir (L), görevler dağıtılır (M), kitaplar gönderilir (K), teşekkür gelir (N). Cevap C.",
           {"A": "Kitaplar görev dağılımından önce gönderilemez.", "B": "İhtiyaç öğrenilmeden plan yapılmaz.", "D": "Teşekkür, kitaplar ulaştıktan sonra gelir."}, kok_tipi="sıralama", cizim=cz("kartlar", "Karışık dört olay", "kod (svg)")))

yaz_set(KAZ, T, BAS + "Test 04", OC, S, G)
