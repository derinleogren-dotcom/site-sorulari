from s5_1_3_ortak import *
G = {}; S = []; T = "T01"

# 1 · K · A · Tip4d (görsel kavram)
G[f"{T}_01"] = vg("SB.5.1.3_V02", bant={0: "Çiftçi", 1: "Dede", 2: "Baba", 3: "Emre", 4: "Elif"})
S.append(Q("Görselde, hasat zamanı komşusu Çiftçi Hasan Bey'in tarlasına yardıma giden bir aile verilmiştir. Köyde herkes sırayla birbirinin tarlasında karşılık beklemeden çalışmaktadır.\n\nGörseldeki ailenin katıldığı bu dayanışma geleneği aşağıdakilerden hangisidir?",
           ["İmece", "Kermes", "Askıda ekmek", "Kumbara"], "A", "kolay", "Tip4d", "görselli + bağlam", "resim", f"gorseller/{T}_01.svg", "b",
           "İmece, bir işi köy halkının birlikte ve karşılıksız yapmasıdır.", "Komşular sırayla birbirinin tarlasında birlikte çalışmaktadır; bu imecedir. Cevap A.",
           {"B": "Kermes, satış yapılarak gelir toplanan etkinliktir.", "C": "Askıda ekmek, fırına ihtiyaç sahibi için ekmek bırakmaktır.", "D": "Kumbara, para biriktirme aracıdır."},
           cizim=cz("resim", "Tarlada imece (V02)")))

# 2 · K · B · Tip3h (kavram / örnek)
S.append(Q("Dayanışma, bir topluluktaki insanların ortak bir amaç ya da zor bir durum karşısında güçlerini birleştirmesidir.\n\nAşağıdakilerden hangisi bu kavrama örnektir?",
           ["Mert'in sınavına evde tek başına çalışması", "Apartman sakinlerinin karla kaplanan girişi birlikte temizlemesi",
            "Ece'nin kendi odasını hafta sonu düzenlemesi", "Can'ın okul kütüphanesinden kitap ödünç alması"], "B", "kolay", "Tip3h", "kavram", "metin", None, "a",
           "Dayanışma, ortak bir sorunu çözmek için güçleri birleştirmektir.", "Apartman sakinleri ortak bir sorun için birlikte çalışmıştır. Cevap B.",
           {"A": "Bireysel bir çalışmadır.", "C": "Kişisel bir iştir.", "D": "Bireysel bir kütüphane kullanımıdır."}))

# 3 · O · C · Tip5d (sütun grafik okuma)
G[f"{T}_03"] = v06(["5/A", "5/B", "5/C", "5/D"], "Sınıfların topladığı yardım kolisi sayısı")
S.append(Q("Bir okulda deprem bölgesindeki ailelere gönderilmek üzere yardım kolisi kampanyası düzenlenmiştir. Kampanyada toplam 40 koli toplanması hedeflenmiştir. Grafikte beşinci sınıfların topladığı koli sayıları verilmiştir.\n\nHedefe ulaşmak için beşinci sınıfların kaç koli daha toplaması gerekir?",
           ["8", "10", "12", "14"], "C", "orta", "Tip5d", "grafikli + bağlam", "grafik", f"gorseller/{T}_03.svg", "e",
           "Dayanışma kampanyalarında hedef belirlemek ve sonucu izlemek, çalışmayı eyleme dönüştürmenin parçasıdır.", "6 + 10 + 4 + 8 = 28 koli toplanmıştır. 40 − 28 = 12 koli daha gerekir. Cevap C.",
           {"A": "Toplam yanlış hesaplanmıştır (32 sanılmış).", "B": "5/B'nin koli sayısı hedeften kalan sanılmıştır.", "D": "Toplam 26 sanılmıştır."},
           cizim=cz("sütun grafiği", "6, 10, 4, 8 (V06)")))

# 4 · O · D · Tip1 (öncüllü, bağlam)
S.append(Q("Van'da yaşayan Aras'ın mahallesinde, yoğun kar yüzünden bir evin çatısı zarar görmüştür. Mahalle sakinleri ertesi sabah toplanmıştır. Kimi çatıyı onarmış, kimi aileye sıcak yemek getirmiş, Aras ve arkadaşları da ailenin küçük çocuklarıyla ilgilenmiştir.\n\nBu olaydan,\nI. Dayanışma, zor durumdaki insanların yükünü hafifletir.\nII. İnsanlar yardımlaşmaya kendi gücü ve becerisine göre katkı sağlayabilir.\nIII. Çocuklar da dayanışma faaliyetlerinde görev alabilir.\n\nsonuçlarından hangilerine ulaşılabilir?",
           ["Yalnız I", "I ve II", "II ve III", "I, II ve III"], "D", "orta", "Tip1", "öncüllü + bağlam", "metin", None, "c",
           "Dayanışmada herkes gücüne ve becerisine göre görev alır; çocuklar da katkı sağlayabilir.", "Ailenin yükü hafiflemiştir (I). Herkes farklı bir işi üstlenmiştir (II). Aras ve arkadaşları çocuklarla ilgilenmiştir (III). Cevap D.",
           {"A": "II ve III de metinde vardır.", "B": "Çocukların katkısı da anlatılmıştır.", "C": "Ailenin yükünün hafiflediği açıktır."}))

# 5 · K · B · Tip2c (eşleştirme, 2x2)
G[f"{T}_05"] = vg("SB.5.1.3_V13", isaret={0: "1", 1: "2", 2: "3", 3: "4"})
S.append(Q("Görseldeki numaralı resimlerde bazı öğrencilerin davranışları verilmiştir. Bu davranışlar aşağıda harflerle açıklanmıştır.\n\na) Parka fidan dikerek çevreye katkı sağlamak\nb) Markette yaşlı bir komşusuna alışverişinde yardım etmek\nc) Konuyu anlamayan arkadaşına dersi anlatmak\nd) Yolda kalan bir kedinin güvenli bir yere ulaşmasına yardım etmek\n\nResimler ile açıklamalar aşağıdakilerin hangisinde doğru eşleştirilmiştir?",
           ["1-a, 2-c, 3-d, 4-b", "1-b, 2-c, 3-d, 4-a", "1-b, 2-d, 3-c, 4-a", "1-c, 2-b, 3-d, 4-a"], "B", "kolay", "Tip2c", "görselli + eşleştirme", "resim", f"gorseller/{T}_05.svg", "e",
           "Yardımlaşma; büyüklere, arkadaşlara, hayvanlara ve çevreye yönelik davranışlarla gösterilebilir.", "1 markette nine (b), 2 sınıfta ders anlatma (c), 3 yoldaki kedi (d), 4 parkta fidan (a). Cevap B.",
           {"A": "1. resimde fidan değil market vardır.", "C": "2 ve 3 yer değiştirmiştir.", "D": "1 ve 2 yer değiştirmiştir."}, cizim=cz("resim 2×2", "Dört yardım davranışı (V13)")))

# 6 · O · D · K13 (görüş değerlendirme, müzakere)
G[f"{T}_06"] = vg("SB.5.1.3_V09", bant={0: ["Ali:", "Koli", "toplayalım."], 1: ["Zeynep:", "Hayır, kitap", "toplayalım."],
                                       2: ["Elif:", "İkisini birden", "yapalım."], 3: ["Kerem:", "Oylayıp birlikte", "karar verelim."]})
S.append(Q("Görselde, sınıfın yapacağı yardım kampanyasını planlayan dört öğrenci ve görüşleri verilmiştir.\n\nBu öğrencilerden hangileri, farklı görüşleri uzlaştırmaya yönelik bir öneride bulunmuştur?",
           ["Ali ve Zeynep", "Ali ve Elif", "Zeynep ve Kerem", "Elif ve Kerem"], "D", "orta", "K13", "görselli + görüş", "belge", f"gorseller/{T}_06.svg", "d",
           "Müzakere; farklı görüşleri dinleyip ortak bir karara varmaktır.", "Ali ve Zeynep yalnızca kendi önerisini savunur. Elif iki öneriyi birleştirir, Kerem ortak karar için oylama önerir. Cevap D.",
           {"A": "İkisi de yalnızca kendi önerisini savunur.", "B": "Ali uzlaşma önermez.", "C": "Zeynep uzlaşma önermez."}, cizim=cz("konuşma balonları", "Dört görüş (V09)")))

# 7 · K · C · Tip3a (olumsuz)
S.append(Q("Aşağıdakilerden hangisi yardımlaşma ve dayanışmaya katkı sağlayan bir davranış <u>değildir</u>?",
           ["Okulda köy okullarına kitap gönderme kampanyası düzenlemek", "Hasta olan komşusunun ekmeğini ve sütünü almak",
            "Sınıf kitaplığındaki kitapları yalnızca kendisi okumak için evine götürmek", "Kermes gelirini ihtiyaç sahibi öğrencilerin kırtasiyesine ayırmak"], "C", "kolay", "Tip3a", "olumsuz", "metin", None, "a",
           "Yardımlaşma paylaşmayı gerektirir; ortak kaynakları sahiplenmek dayanışmaya aykırıdır.", "Ortak kitaplığı kendine ayırmak paylaşımı engeller. Cevap C.",
           {"A": "Kitap kampanyası dayanışmadır.", "B": "Komşuya yardım yardımlaşmadır.", "D": "Kermes geliri ihtiyaç sahiplerine ayrılmıştır."}, kok_tipi="olumsuz", baglam=False))

# 8 · Z · A · Tip3f (problem, mantık tablosu)
G[f"{T}_08"] = vg("SB.5.1.3_V14")
S.append(Q("Ali, Zeynep, Emre ve Elif bir yardım kampanyasında dört farklı görev üstlenecektir. Görevler kumbarayı takip etmek, koli hazırlamak, afiş boyamak ve kolileri dağıtmaktır. Her öğrenci yalnız bir görev alacaktır.\n\nTablodaki satırlar yukarıdan aşağıya Ali, Zeynep, Emre ve Elif'i; sütunlar soldan sağa kumbara, koli, afiş ve dağıtım görevlerini göstermektedir. ✓ öğrencinin o görevi aldığını, ✗ almadığını belirtir.\n\nBuna göre Zeynep ve Elif'in görevleri aşağıdakilerin hangisinde doğru verilmiştir?",
           [["Kolileri dağıtmak", "Afiş boyamak"], ["Afiş boyamak", "Kolileri dağıtmak"], ["Koli hazırlamak", "Afiş boyamak"], ["Kumbarayı takip etmek", "Kolileri dağıtmak"]],
           "A", "zor", "Tip3f", "görselli + tablo + problem", "tablo", f"gorseller/{T}_08.svg", "c",
           "Grup çalışmasında görevler, herkesin bir işi üstleneceği biçimde paylaştırılır.", "Ali kumbarayı, Emre koliyi almıştır. Geriye afiş ve dağıtım kalır. Zeynep afişi almayacağı için dağıtımı, Elif de afişi alır. Cevap A.",
           {"B": "Zeynep'in afiş satırında ✗ vardır.", "C": "Koli görevi Emre'nindir.", "D": "Kumbara Ali'nindir; Elif'in dağıtım satırında ✗ vardır."},
           sutun=["Zeynep", "Elif"], cizim=cz("mantık tablosu", "4 öğrenci × 4 görev (V14)")))

# 9 · O · C · Tip3i (sıralama, akış)
G[f"{T}_09"] = vg("SB.5.1.3_V05")
S.append(Q("Görseldeki akış şemasında bir yardım kampanyasının aşamaları resimlerle gösterilmiştir. Şemadaki boş kutulara aşağıdaki ifadeler yazılacaktır.\n\nK: Kolileri ihtiyaç sahiplerine ulaştırma\nL: Kampanya fikrini ortaya atma\nM: Görev ve zaman planını deftere yazma\nN: Toplanan bağışları kolilere yerleştirme\nR: Kampanyayı değerlendirip katkı verenlere teşekkür etme\n\nKutulardaki resimler dikkate alındığında ifadelerin soldan sağa doğru sıralaması aşağıdakilerden hangisidir?",
           ["L, N, M, K, R", "M, L, N, K, R", "L, M, N, K, R", "L, M, K, N, R"], "C", "orta", "Tip3i", "görselli + sıralama", "şema", f"gorseller/{T}_09.svg", "e",
           "Bir dayanışma fikri; planlama, uygulama ve değerlendirme aşamalarıyla eyleme dönüştürülür.", "Ampul fikir (L), defter plan (M), koli bağış toplama (N), kamyon dağıtım (K), hediye teşekkür (R). Cevap C.",
           {"A": "Plan, koli hazırlamadan önce gelir.", "B": "Fikir, planlamadan önce gelir.", "D": "Koliler dağıtılmadan önce hazırlanmalıdır."}, kok_tipi="sıralama", cizim=cz("akış şeması", "Ampul → defter → koli → kamyon → hediye (V05)")))

# 10 · Z · C · Tip5a (öncüllü + grafik)
G[f"{T}_10"] = sutun_grafik("Mahalle fırınında askıya bırakılan ekmek sayısı", ["1. hafta", "2. hafta", "3. hafta", "4. hafta"], [15, 25, 30, 40], eksen="Ekmek sayısı", ymax=45, adim=5)
S.append(Q("Askıda ekmek, ekmek alan bir kişinin ihtiyaç sahibi biri için fazladan bir ekmeğin parasını ödeyip fırında bırakmasıdır. Bir mahallede muhtar, 2. haftanın başında bu uygulamayı duyurmuştur. Grafikte fırında askıya bırakılan ekmek sayıları verilmiştir.\n\nGrafiğe göre,\nI. Duyurudan sonra askıya bırakılan ekmek sayısı her hafta artmıştır.\nII. 3. haftada bırakılan ekmek sayısı, 1. haftadakinin iki katından fazladır.\nIII. Duyurudan sonraki üç haftada toplam 95 ekmek askıya bırakılmıştır.\n\nyargılarından hangilerine ulaşılabilir?",
           ["Yalnız I", "I ve II", "I ve III", "II ve III"], "C", "zor", "Tip5a", "öncüllü + grafikli", "grafik", f"gorseller/{T}_10.svg", "e",
           "Askıda ekmek, toplumda karşılık beklemeden yapılan bir dayanışma geleneğidir.", "25 → 30 → 40 artmıştır (I). 15 × 2 = 30, fazlası değildir (II yanlış). 25 + 30 + 40 = 95 (III). Cevap C.",
           {"A": "III de hesapla doğrulanır.", "B": "3. haftadaki sayı iki katına eşittir, fazla değildir.", "D": "II yanlıştır."}, cizim=cz("sütun grafiği", "15, 25, 30, 40", "kod (svg)")))

# 11 · O · A · Tip3j (görselli neden)
G[f"{T}_11"] = vg("SB.5.1.3_V08")
S.append(Q("Görselde, depremden sonra bir toplanma alanında kurulan çadırlar, görevli bir itfaiyeci, oraya sığınan bir aile ve gelen yardım kamyonu verilmiştir.\n\nAfet dönemlerinde yardımlaşma ve dayanışma faaliyetlerinin artmasının temel nedeni aşağıdakilerden hangisidir?",
           ["Afetten etkilenen insanların barınma ve beslenme gibi ihtiyaçlarını kısa sürede karşılamak", "Toplanma alanlarında yeni oyun alanları kurmak",
            "Yardım kamyonlarının sayısını her yıl artırmak", "Afet bölgesindeki insanların başka şehirlere taşınmasını sağlamak"], "A", "orta", "Tip3j", "görselli + neden", "resim", f"gorseller/{T}_11.svg", "a",
           "Afetlerde dayanışma, zor durumdaki insanların temel ihtiyaçlarının karşılanması için hayati önemdedir.", "Çadırlar barınmayı, koli ve kamyon beslenme ihtiyacını gösterir. Cevap A.",
           {"B": "Görselde oyun alanı yoktur; amaç bu değildir.", "C": "Kamyon sayısı amaç değil araçtır.", "D": "Yardım, insanları yerinde desteklemeye yöneliktir."}, cizim=cz("resim", "Deprem sonrası toplanma alanı (V08)")))

# 12 · K · B · Tip4a (görselli öncüllü)
G[f"{T}_12"] = vg("SB.5.1.3_V01", bant={0: "Öğretmen", 1: "Zeynep", 2: "Emre", 3: "Kerem"})
S.append(Q("Görselde, okul bahçesinde başlatılan bir yardım kampanyası verilmiştir.\n\nGörsele göre,\nI. Kampanyada gıda kolileri hazırlanmaktadır.\nII. Emre kampanyaya kitap getirmektedir.\nIII. Bağışlar yalnızca para olarak toplanmaktadır.\n\nifadelerinden hangileri söylenebilir?",
           ["Yalnız I", "I ve II", "I ve III", "II ve III"], "B", "kolay", "Tip4a", "görselli + öncüllü", "resim", f"gorseller/{T}_12.svg", "b",
           "Okul kampanyaları gıda, kitap ve para gibi farklı bağışlarla yapılabilir.", "Masada gıda dolu koliler vardır (I), Emre kitaplarla masaya yürümektedir (II). Koli ve kitap olduğu için III yanlıştır. Cevap B.",
           {"A": "II de görselde vardır.", "C": "III görselle çelişir.", "D": "III görselle çelişir."}, cizim=cz("resim", "Okul bahçesinde kampanya masası (V01)")))

# 13 · Z · B · Tip3k (uzun şıklı karar)
S.append(Q("5/C sınıfı, uzak bir köy okulundaki öğrencilere destek olmak için bir kampanya düzenlemek istemektedir. Sınıf, kampanyanın nasıl yapılacağına karar vermek için toplanmıştır.\n\nAşağıdakilerden hangisi bu kampanyanın amacına ulaşması için en uygun karardır?",
           ["Herkesin evden istediği eşyayı getirmesi; çünkü ihtiyaçları sormadan toplanan bağışların hepsi her zaman işe yarar.",
            "Köy okulundan ihtiyaç listesi alıp görevleri paylaşmak; çünkü ihtiyaca uygun ve planlı yardım daha etkilidir.",
            "Kampanyayı yalnızca sınıf başkanının yürütmesi; çünkü çok kişinin görev aldığı çalışmalarda ortak karar vermek mümkün değildir.",
            "Toplanan bütün bağışları okulun deposunda bekletmek; çünkü bir kampanyada yardımın ulaştırılmasından çok toplanması önemlidir."],
           "B", "zor", "Tip3k", "uzun şıklı + bağlam", "metin", None, "ç",
           "Etkili dayanışma, ihtiyacı doğru belirlemek ve görevleri planlı biçimde paylaşmakla mümkündür.", "İhtiyacı öğrenmek doğru bağış toplamayı, görev paylaşımı da işin düzenli yürümesini sağlar. Cevap B.",
           {"A": "İhtiyaç belirlenmeden yapılan bağış işe yaramayabilir.", "C": "Ortak karar ve görev paylaşımı dayanışmanın temelidir.", "D": "Ulaştırılmayan yardım amacına ulaşmaz."}))

# 14 · Z · D · Tip3d (düzeltme, afiş)
G[f"{T}_14"] = vg("SB.5.1.3_V11", bant={0: ["Gıda Kolisi", "Kampanyası"], 1: "1. Tarih: 10-20 Aralık", 2: "2. Yer: Kantin önündeki masa",
                                       3: "3. Getirilecekler: Un, bakliyat, makarna, yağ", 4: "4. Yardım alan aileler panoda duyurulacak."}, bant_kalin=True)
S.append(Q("Görselde, Ece'nin okulda düzenlenecek bir yardım kampanyası için hazırladığı afiş verilmiştir. Öğretmeni, afişteki maddelerden birinin yardımlaşmanın ilkelerine uygun olmadığını söylemiştir.\n\nÖğretmenin düzeltilmesini istediği madde hangisidir?",
           ["1. madde", "2. madde", "3. madde", "4. madde"], "D", "zor", "Tip3d", "görselli + düzeltme", "belge", f"gorseller/{T}_14.svg", "a",
           "Yardımlaşmada yardım alan kişilerin onuru korunur; adları açıklanmaz.", "Yardım alanların panoda duyurulması onlarını incitir. Yardım gizlilik içinde yapılmalıdır. Cevap D.",
           {"A": "Tarih belirtmek gereklidir.", "B": "Yer belirtmek gereklidir.", "C": "Getirilecekler gıda kolisine uygundur."}, cizim=cz("afiş", "Gıda kolisi kampanyası afişi (V11)")))

yaz_set(KAZ, T, BAS + "Test 01", OC, S, G)
