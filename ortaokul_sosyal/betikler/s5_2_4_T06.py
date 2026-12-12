from s5_2_4_ortak import *
G = {}; S = []; T = "T06"

G[f"{T}_01"] = vv("V10", bant={0: "Defne", 1: "Ali", 2: "Elif"})
S.append(Q("Görselde Defne, sınıfta Türkiye'nin kara sınırı komşularını duvar haritası üzerinde tanıtmaktadır. Haritada Türkiye turuncu, kara sınırı komşuları ise farklı renklerle gösterilmiştir. Defne her komşu ülke için ayrı bir bilgi kartı hazırlamıştır.\n\nDefne'nin hazırladığı bilgi kartı sayısı kaçtır?",
           ["6", "7", "8", "9"], "C", "kolay", "Tip4a", "görselli + bilgi", "resim", f"gorseller/{T}_01.svg", "b",
           "Türkiye'nin sekiz kara sınırı komşusu vardır.", "Türkiye'nin kara sınırı komşuları Yunanistan, Bulgaristan, Gürcistan, Ermenistan, Azerbaycan (Nahçıvan), İran, Irak ve Suriye'dir. Defne sekiz kart hazırlamıştır. Cevap C.",
           {"A": "İki komşu eksik sayılmıştır.", "B": "Çoğunlukla gözden kaçan Azerbaycan (Nahçıvan) sayılmamıştır.", "D": "Türkiye'nin dokuz kara komşusu yoktur."}, cizim=cz("sahne", "Duvar haritasıyla sunum (V10)")))

cap = ["Atina", "Sofya", "Tiflis", "Erivan", "Bakü", "Tahran", "Bağdat", "Şam"]
dil = ["Yunanca", "Bulgarca", "Gürcüce", "Ermenice", "Azerbaycan Türkçesi", "Farsça", "Arapça", "Arapça"]
G[f"{T}_02"] = vv("V07", bant={0: "Başkent", 1: "Dil", 2: "Kıyısı olduğu deniz"}, yazi=[(516, 239 + 210 * i, c, 42, "middle") for i, c in enumerate(cap)] + [(950, 239 + 210 * i, c, 42, "middle") for i, c in enumerate(dil)])
S.append(Q("Görselde bir öğrencinin komşu ülkeler hakkında topladığı bilgileri kaydettiği tablo verilmiştir. Tablonun son sütununu henüz doldurmamıştır.\n\nTabloya göre aynı dilin konuşulduğu iki komşu ülke aşağıdakilerden hangisidir?",
           ["Irak ve Suriye", "İran ve Irak", "Gürcistan ve Ermenistan", "Yunanistan ve Bulgaristan"], "A", "orta", "Tip3l", "görselli + kayıt okuma", "belge", f"gorseller/{T}_02.svg", "ç",
           "Tablo hâlinde kaydedilen bilgiler karşılaştırma yapmayı kolaylaştırır.", "Tablonun son iki satırındaki ülkeler Irak (Bağdat) ve Suriye'dir (Şam). İkisinin dil sütununda da Arapça yazılıdır. Cevap A.",
           {"B": "İran'da Farsça konuşulur.", "C": "Gürcüce ve Ermenice farklı dillerdir.", "D": "Yunanca ve Bulgarca farklı dillerdir."}, cizim=cz("kayıt tablosu", "Başkent ve dil (V07)")))

G[f"{T}_03"] = vv("V14", bant={0: ["Gürcistan'ın başkentini", "üç kaynakta da", "Tiflis olarak buldum."], 1: ["O hâlde bu bilgiyi", "tablomuza", "kaydedebiliriz."]})
S.append(Q("Görselde komşu ülkeler hakkında bilgi toplayan Ali (solda) ve Zeynep'in (sağda) konuşması verilmiştir.\n\nAli'nin anlattığı iş ile Zeynep'in önerdiği iş, bilgi toplamanın hangi aşamalarıdır?",
           [["Bilgiyi bulma", "Doğrulama"], ["Doğrulama", "Kaydetme"], ["Kaynak belirleme", "Kaydetme"], ["Kaydetme", "Bilgiyi bulma"]], "B", "orta", "Tip2c", "görselli + eşleştirme + sütunlu", "konuşma", f"gorseller/{T}_03.svg", "c",
           "Doğrulanan bilgi kaydedilir.", "Ali aynı bilgiyi üç kaynakta kontrol etmiştir; bu doğrulamadır. Zeynep doğrulanan bilgiyi tabloya yazmayı önermektedir; bu kaydetmedir. Cevap B.",
           {"A": "Ali birden çok kaynakla karşılaştırma yapmıştır.", "C": "Ali kaynak belirlememiş, bilgiyi kontrol etmiştir.", "D": "Zeynep kaydetmeyi önermektedir."}, sutun=["Ali", "Zeynep"], cizim=cz("görüş", "Ali ve Zeynep (V14)")))

G[f"{T}_04"] = vv("V18", bant={0: "Can", 1: "Elif", 2: ["Bu sitede Ermenistan'ın nüfusu", "var ama tarih yazmıyor."], 3: ["Bu ansiklopedi 2025 baskısı,", "nüfus bilgisi de var."]})
S.append(Q("Görselde Can ve Elif'in Ermenistan'ın nüfusunu araştırırken yaptıkları konuşma verilmiştir. İki kaynaktaki nüfus bilgileri birbirinden farklıdır.\n\nBu durumda hangi kaynaktaki bilgiye daha çok güvenilir ve bunun nedeni nedir?",
           [["Can'ın kaynağı", "İnternet her zaman günceldir."], ["Can'ın kaynağı", "Nüfus bilgisi sayılarla verilmiştir."], ["Elif'in kaynağı", "Ansiklopediler hiç değişmez."], ["Elif'in kaynağı", "Bilginin tarihi belli ve günceldir."]], "D", "orta", "Tip3b", "görselli + güvenilirlik + sütunlu", "konuşma", f"gorseller/{T}_04.svg", "c",
           "Nüfus gibi değişen bilgilerde kaynağın tarihi önemlidir.", "Nüfus zamanla değişir. Elif'in ansiklopedisi 2025 baskısıdır, bilginin tarihi bellidir. Can'ın sitesinde tarih yoktur; bilgi eski olabilir. Cevap D.",
           {"A": "İnternetteki her bilgi güncel değildir.", "B": "Sayı olması bilginin güncel olduğunu göstermez.", "C": "Ansiklopediler yeni baskılarla güncellenir."}, sutun=["Kaynak", "Neden"], cizim=cz("sahne", "Kütüphanede iki kaynak (V18)")))

G[f"{T}_05"] = harita("V20", isaret=N3, bant={0: "Güney ve doğu komşularımız"})
S.append(Q("Haritada Türkiye'nin güneyindeki ve doğusundaki komşular numaralandırılmıştır.\n\nNumaralı ülkelerden hangilerinde Arapça konuşulmaktadır?",
           ["1 ve 2", "2 ve 3", "1 ve 3", "Yalnız 3"], "A", "orta", "Tip2b", "görselli + kodlama", "harita", f"gorseller/{T}_05.svg", "b",
           "Suriye ve Irak'ta Arapça, İran'da Farsça konuşulur.", "1 Suriye, 2 Irak, 3 İran'dır. Suriye ve Irak'ta Arapça, İran'da Farsça konuşulur. Cevap A.",
           {"B": "3 numaralı İran'da Farsça konuşulur.", "C": "3 numaralı İran'da Farsça konuşulur.", "D": "İran'da Arapça değil Farsça konuşulur."}, cizim=cz("harita", "Güney komşuları (V20)")))

G[f"{T}_06"] = kavram("Bulgaristan", [("Başkent", "Sofya"), ("Kıyısı", "Karadeniz"), ("Sınır illeri", "Edirne, Kırklareli"), ("Yönü", "Kuzeybatı")])
S.append(Q("Görselde Ece'nin Bulgaristan hakkında topladığı bilgilerle hazırladığı kavram haritası verilmiştir. Öğretmeni, \"Bilgilerin doğru ama birisi bu bilgileri kontrol etmek isterse nereye bakacağını bilemez.\" demiştir.\n\nEce'nin kavram haritasına eklemesi gereken dal aşağıdakilerden hangisidir?",
           ["Nüfus: 6,4 milyon", "Bayrak: Beyaz, yeşil, kırmızı", "Kaynak: Okul atlası (2025)", "Dil: Bulgarca"], "C", "orta", "Tip3f", "görselli + eksik bulma", "şema", f"gorseller/{T}_06.svg", "ç",
           "Kaydedilen bilgilerin kaynağı belirtilir.", "Öğretmen bilgilerin nereden alındığının belli olmadığını söylemektedir. Kaynak dalı eklenirse bilgiler kontrol edilebilir. Cevap C.",
           {"A": "Yeni bir bilgi eklemek kaynağı göstermez.", "B": "Bayrak bilgisi kaynağı göstermez.", "D": "Dil bilgisi kaynağı göstermez."}, cizim=cz("kavram haritası", "Bulgaristan", "kod (svg)")))

G[f"{T}_07"] = tablo_svg(["Kaynak", "Yazarı belli mi?", "Güncel mi?", "Resmî mi?"], [["Ansiklopedi (2024)", "Evet", "Evet", "Hayır"], ["Kişisel blog (2026)", "Hayır", "Evet", "Hayır"], ["Bakanlık sitesi", "Evet", "Evet", "Evet"], ["Eski gazete (1990)", "Evet", "Hayır", "Hayır"]], genis=[340, 230, 200, 200], ust="Kaynak değerlendirme tablosu")
S.append(Q("Tabloda bir öğrencinin bilgi toplarken kullandığı kaynakları üç ölçüte göre değerlendirdiği sonuçlar verilmiştir.\n\nTabloya göre yalnızca güncellik ölçütünü karşılayan kaynak aşağıdakilerden hangisidir?",
           ["Ansiklopedi", "Kişisel blog", "Bakanlık sitesi", "Eski gazete"], "B", "orta", "Tip5d", "tablolu + ölçüt", "tablo", f"gorseller/{T}_07.svg", "a",
           "Kaynaklar yazar, güncellik ve resmîlik gibi ölçütlerle değerlendirilir.", "Kişisel blog yalnızca \"Güncel mi?\" sütununda \"Evet\" almıştır. Ansiklopedi iki, bakanlık sitesi üç, eski gazete bir ölçütü (yazar) karşılar. Cevap B.",
           {"A": "Ansiklopedi iki ölçütü karşılar.", "C": "Bakanlık sitesi üç ölçütü de karşılar.", "D": "Eski gazete yalnızca yazar ölçütünü karşılar."}, cizim=cz("tablo", "Kaynak değerlendirme", "kod (svg)")))

G[f"{T}_08"] = sutun_grafik("Bilgilerini kaydetme yöntemleri", ["Tablo", "Kavram haritası", "Not kartı", "Kaydetmeyen"], [12, 8, 6, 4], eksen="Öğrenci sayısı", ymax=14, adim=2)
S.append(Q("Grafikte bir sınıftaki öğrencilerin komşu ülkeler hakkında topladıkları bilgileri kaydetmek için kullandıkları yöntemler verilmiştir. Her öğrenci yalnızca bir yöntem kullanmıştır.\n\nGrafiğe göre bilgilerini kaydeden öğrenci sayısı, kaydetmeyen öğrenci sayısının kaç katıdır?",
           ["2", "3", "5", "6,5"], "D", "zor", "Tip5c", "grafikli + işlem", "grafik", f"gorseller/{T}_08.svg", "b",
           "Grafikteki değerler toplanıp karşılaştırılarak sonuç bulunur.", "Kaydeden öğrenci sayısı 12 + 8 + 6 = 26'dır. Kaydetmeyen 4 öğrencidir. 26 ÷ 4 = 6,5. Cevap D.",
           {"A": "Bu, kavram haritası ile kaydetmeyenlerin oranıdır.", "B": "Bu, tablo ile kaydetmeyenlerin oranıdır.", "C": "Hesap hatalıdır; 26 ÷ 4 = 6,5'tir."}, cizim=cz("sütun grafiği", "12-8-6-4", "kod (svg)")))

G[f"{T}_09"] = akis([("1", "Bilgileri tabloya yazdı."), ("2", "Kaynakları belirledi."), ("3", "Bilgileri buldu."), ("4", "Bilgileri doğruladı.")])
S.append(Q("Görselde Kerem'in komşu ülkeler hakkında yaptığı araştırmanın adımları verilmiştir. Öğretmeni adımlardan birinin yanlış yerde olduğunu söylemiştir.\n\nYeri yanlış olan adım ve bu adımın doğru yeri aşağıdakilerin hangisinde birlikte verilmiştir?",
           [["1. adım", "En sona"], ["2. adım", "En sona"], ["3. adım", "En başa"], ["4. adım", "En başa"]], "A", "orta", "Tip3i", "görselli + sıralama + sütunlu", "şema", f"gorseller/{T}_09.svg", "ç",
           "Bilgiler bulunup doğrulandıktan sonra kaydedilir.", "Kerem bilgileri bulmadan ve doğrulamadan tabloya yazmıştır. Kaydetme (1. adım) en sona gelmelidir: kaynak belirleme, bulma, doğrulama, kaydetme. Cevap A.",
           {"B": "Kaynak belirleme doğru olarak başta olmalıdır.", "C": "Bilgi kaynak belirlemeden önce bulunamaz.", "D": "Doğrulama, bilgi bulunduktan sonra yapılır."}, sutun=["Adım", "Doğru yeri"], cizim=cz("akış", "Kerem'in adımları", "kod (svg)")))

S.append(Q("Bir öğrenci, komşu ülkeler hakkında bilgi toplamak için kaynak seçmektedir. Öğrencinin dikkat ettiği bazı özellikler şunlardır:\n\nI. Kaynağın araştırma konusuyla ilgili olması\nII. Kaynağın güvenilir olması\nIII. Kaynağın kütüphanedeki en kalın kitap olması\n\nBu özelliklerden hangileri doğru kaynak seçimi için gereklidir?",
           ["Yalnız I", "I ve II", "II ve III", "I, II ve III"], "B", "kolay", "Tip1", "öncüllü + bağlam", "metin", None, "a",
           "Kaynak seçerken konuyla ilgili ve güvenilir kaynaklar tercih edilir.", "Kaynağın konuyla ilgili (I) ve güvenilir (II) olması gerekir. Kitabın kalın olması (III) bilginin doğru ya da uygun olduğunu göstermez. Cevap B.",
           {"A": "II de gereklidir.", "C": "III gerekli değildir.", "D": "III gerekli değildir."}))

S.append(Q("Bir öğretmen öğrencilerinden komşu ülkeler hakkında güvenilir bir kaynak örneği vermelerini istemiştir.\n\nAşağıdakilerden hangisi güvenilir bir kaynağa örnektir?",
           ["Kimin yazdığı belli olmayan ve tarihi bulunmayan bir internet sayfasındaki yazı", "Bir arkadaşın komşu ülkeler hakkında tahminle söylediği bilgiler", "Yazarı ve basım yılı belli olan, yakın zamanda basılmış güncel bir okul atlası", "Bir sosyal medya hesabında çok beğeni alan ve çokça paylaşılan bir gönderinin altına yazılmış bir yorum"], "C", "orta", "Tip3c", "uzun şıklı + bağlam", "metin", None, "a",
           "Güvenilir kaynakların yazarı, tarihi belli ve bilgileri günceldir.", "Yazarı ve basım yılı belli, güncel bir atlas güvenilir bir kaynaktır. Diğer seçeneklerde yazar belli değildir ya da bilgi tahmine dayanır. Cevap C.",
           {"A": "Yazarı ve tarihi belli değildir.", "B": "Tahmin güvenilir bilgi değildir.", "D": "Beğeni sayısı doğruluğu göstermez."}))

S.append(Q("Öğrenciler, komşu ülkeler hakkında bilgi toplamak için farklı kaynaklardan yararlanabilir.\n\nAşağıdakilerden hangisi komşu ülkeler hakkında bilgi toplamak için uygun bir kaynak DEĞİLDİR?",
           ["Ülkelerin resmî tanıtım siteleri", "Güncel bir ansiklopedi", "Komşu ülkeye gitmiş bir aile büyüğüyle yapılan görüşme", "Konusu komşu ülkelerle ilgisi olmayan bir hikâye kitabı"], "D", "kolay", "Tip3g", "olumsuz + bağlam", "metin", None, "a",
           "Kaynak, araştırma konusuyla ilgili olmalıdır.", "Konusu komşu ülkelerle ilgili olmayan bir hikâye kitabı bu araştırma için uygun değildir. Resmî siteler, ansiklopediler ve görüşmeler uygun kaynaklardır. Cevap D.",
           {"A": "Resmî siteler uygundur.", "B": "Ansiklopedi uygundur.", "C": "Görüşme sözlü bir kaynaktır, uygundur."}, kok_tipi="olumsuz"))

S.append(Q("Can'ın ailesi yaz tatilinde Artvin'deki Sarp Sınır Kapısı'ndan geçerek Gürcistan'a gitmiştir. Can, gezi boyunca gördüğü yerlerin fotoğraflarını çekmiş, insanların günlük yaşamını gözlemlemiş ve her akşam defterine notlar almıştır.\n\nCan'ın yaptıklarından çıkarılabilecek en doğru sonuç aşağıdakilerden hangisidir?",
           ["Gezi ve gözlem de bir ülke hakkında bilgi toplamanın yollarındandır.", "Bir ülke hakkında bilgi toplamak için mutlaka o ülkeye gitmek gerekir.", "Gezide alınan notların doğrulanmasına hiç gerek yoktur.", "Fotoğraflar bilgi toplamak için kullanılamaz."], "A", "orta", "Tip3j", "bağlam + sonuç çıkarma", "metin", None, "b",
           "Gezi, gözlem ve not alma bilgi toplama yollarıdır.", "Can gezi sırasında gözlem yapmış, fotoğraf çekmiş ve not almıştır. Bu, gezi ve gözlemin de bilgi toplama yolu olduğunu gösterir. Cevap A.",
           {"B": "Kitap, atlas ve internetten de bilgi toplanabilir.", "C": "Gözlem notları da gerektiğinde doğrulanır.", "D": "Fotoğraflar önemli bilgi kaynaklarıdır."}))

S.append(Q("Kerem bir internet sitesinde Ermenistan'ın denize kıyısı olduğunu okumuştur. Okul atlasına baktığında ise Ermenistan'ın hiçbir denize kıyısının görünmediğini fark etmiştir.\n\nKerem'in bu durumda yapması gereken en doğru davranış aşağıdakilerden hangisidir?",
           ["İnternet sitesindeki bilgiyi hemen defterine yazmak", "Bilgiyi üçüncü güvenilir bir kaynakla da karşılaştırmak", "Ermenistan'ı araştırmaktan vazgeçmek", "İki bilgiyi de deftere yazıp hangisinin doğru olduğunu belirtmemek"], "B", "kolay", "Tip3h", "bağlam + karar", "metin", None, "c",
           "Kaynaklar farklı bilgi verdiğinde üçüncü güvenilir bir kaynağa başvurulur.", "İki kaynak farklı bilgi verdiği için Kerem bilgiyi güvenilir üçüncü bir kaynakla (ansiklopedi, resmî site) karşılaştırmalıdır. Böylece Ermenistan'ın denize kıyısı olmadığını doğrular. Cevap B.",
           {"A": "Doğrulanmamış bilgi kaydedilmemelidir.", "C": "Araştırmadan vazgeçmek çözüm değildir.", "D": "Çelişkili bilgiler doğrulanmadan bırakılmamalıdır."}))

yaz_set(KAZ, T, BAS + "Test 06", OC, S, G)
