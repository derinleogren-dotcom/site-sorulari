from s5_2_4_ortak import *
G = {}; S = []; T = "T05"

G[f"{T}_01"] = harita("V19", isaret={0: "K", 1: "L", 2: "M"}, bant={0: "Batı komşularımız"})
S.append(Q("Haritada Türkiye'nin batısındaki bazı yerler harflerle gösterilmiştir. Bir öğrenci, Türkiye'nin K ve L ile gösterilen ülkelerle kara sınırının nerede olduğunu araştırmaktadır.\n\nHaritaya göre bu kara sınırları Türkiye'nin hangi kesiminde yer alır?",
           ["Karadeniz kıyısındaki doğu kesiminde", "Akdeniz kıyısındaki güney kesiminde", "M ile gösterilen Trakya'da", "Doğu Anadolu'daki dağlık kesimde"], "C", "orta", "Tip4b", "görselli + harita okuma", "harita", f"gorseller/{T}_01.svg", "b",
           "Yunanistan ve Bulgaristan ile kara sınırlarımız Trakya'dadır.", "K Yunanistan, L Bulgaristan'dır. Haritada iki ülke de M ile gösterilen Türkiye toprağına, yani Trakya'ya komşudur. Cevap C.",
           {"A": "Karadeniz'in doğusunda Gürcistan vardır.", "B": "Akdeniz kıyısında Suriye ile sınırımız vardır.", "D": "Doğu Anadolu'da doğu komşularımız vardır."}, cizim=cz("harita", "Batı komşuları (V19)")))

G[f"{T}_02"] = vv("V06", bant={0: "2015", 1: "2020", 2: "2025"})
S.append(Q("Görselde Gürcistan'ın nüfusuyla ilgili bir internet sitesinden (soldaki tablet) ve bir ansiklopediden (sağdaki kitap) alınan bilgiler çubuklarla gösterilmiştir. Çubukların renkleri yılları göstermektedir.\n\nBu bilgileri kaydetmek isteyen bir öğrencinin önce yapması gereken en uygun iş aşağıdakilerden hangisidir?",
           ["2020 yılı bilgisini üçüncü güvenilir bir kaynakla karşılaştırmak", "Yalnızca tabletteki bilgileri kaydedip ansiklopediyi kullanmamak", "İki kaynaktaki bütün bilgileri hiç kontrol etmeden kaydetmek", "2015 yılı bilgisini başka kaynaklarda aramak"], "A", "orta", "Tip3h", "görselli + karar", "grafik", f"gorseller/{T}_02.svg", "c",
           "Kaynaklar arasında farklılık varsa bilgi kaydedilmeden önce doğrulanır.", "Mavi (2015) ve turuncu (2025) çubuklar iki kaynakta aynı, yeşil (2020) çubuklar farklıdır. Farklı olan 2020 bilgisi üçüncü bir güvenilir kaynakla karşılaştırılmalıdır. Cevap A.",
           {"B": "Hangi kaynağın doğru olduğu henüz bilinmemektedir.", "C": "Farklı bilgiler kontrol edilmeden kaydedilmemelidir.", "D": "2015 bilgisi iki kaynakta aynıdır."}, cizim=cz("karşılaştırma", "Tablet ve ansiklopedi (V06)")))

G[f"{T}_03"] = vv("V08", isaret=N08)
S.append(Q("Görselin üst kısmında dört komşu ülkenin şekli numaralandırılmış, haritada ise bu ülkelerin yerleri harflerle gösterilmiştir.\n\n4 numaralı şekildeki ülke ile ilgili aşağıdakilerden hangisi YANLIŞTIR?",
           ["Haritada K harfiyle gösterilmiştir.", "Başkenti Tahran'dır.", "Türkiye'nin doğusunda yer alır.", "Karadeniz'e kıyısı vardır."], "D", "orta", "Tip3a", "görselli + olumsuz", "harita", f"gorseller/{T}_03.svg", "b",
           "Ülkelerin şekli ve konumu harita üzerinde incelenerek bilgi toplanır.", "4 numaralı şekil İran'dır; haritada K ile gösterilmiştir, başkenti Tahran'dır ve Türkiye'nin doğusundadır. İran'ın Karadeniz'e kıyısı yoktur. Cevap D.",
           {"A": "İran haritada K ile gösterilmiştir.", "B": "İran'ın başkenti Tahran'dır.", "C": "İran Türkiye'nin doğusundadır."}, kok_tipi="olumsuz", cizim=cz("eşleştirme", "Silüet ve harita (V08)")))

G[f"{T}_04"] = vv("V11", bant={0: "Bir sınır kapısı"})
S.append(Q("Görselde bir sınır kapısında bekleyen kamyonlar verilmiştir. Elif, bu sınır kapısından son beş yılda kaç kamyon geçtiğini öğrenmek istemektedir.\n\nElif'in bu bilgiye ulaşmak için kullanabileceği en güvenilir kaynak aşağıdakilerden hangisidir?",
           ["Sınır kapısında bekleyen bir şoförün tahmini", "İlgili bakanlığın resmî internet sitesindeki istatistikler", "Bir sosyal medya hesabının paylaştığı fotoğraf", "Sınır kapısını gösteren eski bir kartpostal"], "B", "kolay", "Tip3k", "görselli + kaynak seçimi", "resim", f"gorseller/{T}_04.svg", "a",
           "Sayısal bilgiler için resmî kurumların istatistikleri güvenilir kaynaktır.", "Beş yıllık kamyon sayısı resmî kayıtlarla tutulur. Bakanlığın resmî sitesindeki istatistikler güvenilirdir. Şoförün tahmini, sosyal medya fotoğrafı ve kartpostal bu bilgiyi doğru vermez. Cevap B.",
           {"A": "Tahmin kesin bilgi değildir.", "C": "Fotoğraf sayısal bilgi vermez.", "D": "Eski bir kartpostal sayı bilgisi içermez."}, cizim=cz("sahne", "Sınır kapısı (V11)")))

G[f"{T}_05"] = vv("V13", bant={0: ["Başkenti: Tiflis", "Dili: Gürcüce", "Kıyısı: Karadeniz", "Sınır illerimiz:", "Artvin, Ardahan"]}, zemin={0})
S.append(Q("Görselde bir öğrencinin Gürcistan hakkında topladığı bilgileri kaydettiği kart verilmiştir.\n\nKarttaki bilgilere göre aşağıdakilerden hangisi söylenebilir?",
           ["Gürcistan'ın Akdeniz'e kıyısı vardır.", "Gürcistan'da Farsça konuşulur.", "Gürcistan, Türkiye'nin iki iliyle sınırdır.", "Gürcistan'ın başkenti Bakü'dür."], "C", "kolay", "Tip4d", "görselli + çıkarım", "belge", f"gorseller/{T}_05.svg", "ç",
           "Düzenli kaydedilen bilgiler kolayca okunup kullanılabilir.", "Kartta Gürcistan'ın sınır illerimiz olarak Artvin ve Ardahan yazılıdır; yani Türkiye'nin iki iliyle sınırdır. Kıyısı Karadeniz, dili Gürcüce, başkenti Tiflis'tir. Cevap C.",
           {"A": "Kartta Karadeniz yazılıdır.", "B": "Kartta Gürcüce yazılıdır.", "D": "Kartta Tiflis yazılıdır."}, cizim=cz("bilgi kartı", "Gürcistan kartı (V13)")))

G[f"{T}_06"] = harita("V15", isaret=N5, bant={0: "Bazı sınır illerimiz"})
S.append(Q("Haritada Türkiye'nin bazı sınır illeri numaralandırılmıştır.\n\nNumaralı illerden hangisi yalnızca bir komşu ülkeyle sınırdır ve Akdeniz'e kıyısı vardır?",
           ["1", "2", "4", "5"], "D", "orta", "Tip4a", "görselli + harita okuma", "harita", f"gorseller/{T}_06.svg", "b",
           "Hatay, Suriye ile sınırı olan ve Akdeniz'e kıyısı bulunan ilimizdir.", "5 numaralı il Hatay'dır; yalnızca Suriye ile sınırdır ve Akdeniz kıyısındadır. Artvin (2) de tek komşuya sınırdır ama Karadeniz kıyısındadır. Edirne (1) ve Hakkari (4) iki ülkeye sınırdır. Cevap D.",
           {"A": "Edirne iki ülkeyle sınırdır.", "B": "Artvin Karadeniz kıyısındadır.", "C": "Hakkari iki ülkeyle sınırdır ve kıyısı yoktur."}, cizim=cz("harita", "Sınır illeri (V15)")))

G[f"{T}_07"] = harita("V03", bant={0: "Bir öğrencinin araştırdığı komşu ülkeler"})
S.append(Q("Haritada bir öğrencinin araştırdığı komşu ülkeler renkli olarak gösterilmiştir. Öğrenci, bu ülkelerin başkentlerini bir tabloya kaydetmiştir.\n\nAşağıdaki başkentlerden hangisi bu tabloda YER ALMAZ?",
           ["Şam", "Tiflis", "Erivan", "Tahran"], "A", "orta", "Tip3g", "görselli + olumsuz + kayıt", "harita", f"gorseller/{T}_07.svg", "ç",
           "Renkli ülkeler Gürcistan, Ermenistan, Azerbaycan ve İran'dır.", "Haritada Gürcistan (Tiflis), Ermenistan (Erivan), Azerbaycan (Bakü) ve İran (Tahran) renklidir. Şam, renksiz gösterilen Suriye'nin başkentidir. Cevap A.",
           {"B": "Tiflis Gürcistan'ın başkentidir.", "C": "Erivan Ermenistan'ın başkentidir.", "D": "Tahran İran'ın başkentidir."}, kok_tipi="olumsuz", cizim=cz("harita", "Doğu komşuları (V03)")))

G[f"{T}_08"] = sutun_grafik("Başkentleri doğru yazan öğrenci sayısı", ["Atina", "Sofya", "Tiflis", "Erivan"], [20, 14, 8, 6], eksen="Öğrenci sayısı", ymax=24, adim=4)
S.append(Q("Bir sınıftaki 25 öğrenciye dört komşu ülkenin başkentleri sorulmuştur. Grafikte her başkenti doğru yazan öğrenci sayısı verilmiştir. Öğretmen, başkenti en az bilinen iki ülke hakkında öğrencilerin yeniden bilgi toplamasını istemiştir.\n\nÖğrencilerin yeniden bilgi toplayacağı ülkeler aşağıdakilerden hangisidir?",
           ["Yunanistan ve Bulgaristan", "Gürcistan ve Ermenistan", "Bulgaristan ve Gürcistan", "Yunanistan ve Ermenistan"], "B", "zor", "Tip5c", "grafikli + çıkarım", "grafik", f"gorseller/{T}_08.svg", "b",
           "Grafikte en kısa çubuklar en az bilinen başkentleri gösterir.", "En az bilinen başkentler Tiflis (8) ve Erivan'dır (6). Tiflis Gürcistan'ın, Erivan Ermenistan'ın başkentidir. Cevap B.",
           {"A": "Atina ve Sofya en çok bilinen başkentlerdir.", "C": "Sofya en çok bilinenler arasındadır.", "D": "Atina en çok bilinen başkenttir."}, cizim=cz("sütun grafiği", "20-14-8-6", "kod (svg)")))

G[f"{T}_09"] = balonlar([("Ayşe", "Irak'ın başkentini okul atlasında buldum.", dict(kiz=True)), ("Emre", "Suriye'nin nüfusunu bir video sitesindeki yorumlarda okudum.", dict(kiz=False)), ("Duru", "Yunanistan'ın dilini bir bakanlığın internet sitesinde öğrendim.", dict(kiz=True))])
S.append(Q("Görselde üç öğrencinin komşu ülkelerle ilgili bilgileri nereden bulduğunu anlattığı konuşmalar verilmiştir.\n\nHangi öğrencinin bulduğu bilginin kesinlikle başka bir kaynakla doğrulanması gerekir?",
           ["Ayşe", "Duru", "Emre", "Ayşe ve Duru"], "C", "orta", "Tip3b", "görselli + güvenilirlik", "konuşma", f"gorseller/{T}_09.svg", "c",
           "Yazarı belli olmayan yorumlar güvenilir kaynak değildir.", "Emre bilgiyi kimin yazdığı belli olmayan yorumlardan almıştır; bu bilgi mutlaka doğrulanmalıdır. Okul atlası ve bakanlık sitesi güvenilir kaynaklardır. Cevap C.",
           {"A": "Okul atlası güvenilir bir kaynaktır.", "B": "Bakanlık sitesi resmî ve güvenilirdir.", "D": "İkisi de güvenilir kaynak kullanmıştır."}, cizim=cz("konuşma balonları", "Üç öğrenci", "kod (svg)")))

S.append(Q("Burak, Iğdır'da yaşayan dedesinin Nahçıvan'a yaptığı yolculukları anlattığını dinlemiştir. Burak'ın bu görüşmeyle ilgili düşünceleri şunlardır:\n\nI. Dedemle yaptığım görüşme sözlü bir kaynaktır.\nII. Dedemin anlattıklarını not almalıyım.\nIII. Dedemin anlattığı sayısal bilgileri (yol uzunluğu gibi) başka bir kaynaktan da kontrol etmeliyim.\n\nBurak'ın düşüncelerinden hangileri doğrudur?",
           ["Yalnız I", "I ve II", "II ve III", "I, II ve III"], "D", "orta", "Tip1", "öncüllü + bağlam", "metin", None, "a",
           "Kişilerle yapılan görüşmeler sözlü kaynaktır; bilgiler not alınır ve gerektiğinde doğrulanır.", "Görüşme sözlü kaynaktır (I). Anlatılanlar not alınmalıdır (II). Hatırlamaya dayalı sayısal bilgiler başka kaynaklarla kontrol edilmelidir (III). Cevap D.",
           {"A": "II ve III de doğrudur.", "B": "III de doğrudur.", "C": "I de doğrudur."}))

S.append(Q("Bilgi toplama sürecinde bulunan bilginin doğru olup olmadığı kontrol edilir.\n\nAşağıdakilerden hangisi bilgiyi doğrulamaya örnektir?",
           ["Ansiklopedide okuduğu Bulgaristan'ın başkenti bilgisini okul atlasında yeniden kontrol etmek", "Araştırmaya başlamadan önce hangi ansiklopedilerden yararlanacağını not etmek", "Bulgaristan ile ilgili bilgileri renkli kalemlerle bir kavram haritasına yazmak", "Kütüphane görevlisine Bulgaristan ile ilgili kitapların hangi rafta olduğunu sormak"], "A", "orta", "Tip3c", "uzun şıklı + bağlam", "metin", None, "c",
           "Doğrulama, bilginin başka güvenilir kaynaklarla karşılaştırılmasıdır.", "Ansiklopediden öğrenilen bilgiyi atlasta tekrar kontrol etmek doğrulamadır. Diğer seçenekler kaynak belirleme, kaydetme ve bilgiyi bulma aşamalarıdır. Cevap A.",
           {"B": "Bu, kaynak belirlemedir.", "C": "Bu, kaydetmedir.", "D": "Bu, bilgiyi bulmaya hazırlıktır."}))

S.append(Q("Selin, komşu ülkelerle ilgili ödevini hazırlamıştır. Ödevinde başlık, ülkelerin haritaları ve her ülke hakkında topladığı bilgiler vardır. Öğretmeni ödevi incelediğinde \"Bu bilgileri nereden aldığını göremiyorum.\" demiştir.\n\nSelin'in ödevine eklemesi gereken bölüm aşağıdakilerden hangisidir?",
           ["Ülkelerin renkli resimleri", "Kullandığı kaynakların listesi", "Ödevin süslü bir kapak sayfası", "Ülkelerin bayraklarının çizimleri"], "B", "kolay", "Tip3f", "bağlam + eksik bulma", "metin", None, "ç",
           "Bilgiler kaydedilirken kullanılan kaynaklar da yazılır.", "Öğretmen bilgilerin nereden alındığını sormaktadır. Selin'in kullandığı kaynakların listesini eklemesi gerekir. Cevap B.",
           {"A": "Resimler kaynağı göstermez.", "C": "Kapak sayfası kaynağı göstermez.", "D": "Bayrak çizimleri kaynağı göstermez."}))

S.append(Q("Bir öğrenci, üç komşu ülkenin kıyısı olduğu denizleri kaydetmektedir.\n\nYunanistan, Gürcistan ve Suriye'nin kıyısı olduğu denizler sırasıyla aşağıdakilerin hangisinde doğru verilmiştir?",
           ["Karadeniz, Ege Denizi, Akdeniz", "Akdeniz, Ege Denizi, Karadeniz", "Ege Denizi, Akdeniz, Karadeniz", "Ege Denizi, Karadeniz, Akdeniz"], "D", "kolay", "Tip2c", "eşleştirme + bilgi", "metin", None, "b",
           "Yunanistan Ege, Gürcistan Karadeniz, Suriye Akdeniz kıyısındadır.", "Yunanistan Ege Denizi'ne, Gürcistan Karadeniz'e, Suriye Akdeniz'e kıyıdır. Cevap D.",
           {"A": "Yunanistan ile Gürcistan'ın denizleri ters yazılmıştır.", "B": "Yunanistan ve Suriye'nin denizleri yanlıştır.", "C": "Gürcistan ile Suriye'nin denizleri ters yazılmıştır."}))

S.append(Q("Arda, Türkiye'nin kara sınırı komşularını haritadan saymış ve yedi ülke bulmuştur. Öğretmeni sekiz komşu olduğunu söylemiştir. Arda haritaya yeniden baktığında bir ülkeyi gözden kaçırdığını fark etmiştir.\n\nArda'nın gözden kaçırdığı ülke ve bunun en olası nedeni aşağıdakilerin hangisinde birlikte verilmiştir?",
           [["Suriye", "Sınırımızın büyük bölümü düz ovalardan geçtiği için"], ["İran", "Haritada komşu ülkelerle benzer renge boyandığı için"], ["Azerbaycan", "Sınırımız Nahçıvan üzerinden geçen kısa bir sınır olduğu için"], ["Yunanistan", "Sınırımızın bir bölümü Meriç Nehri boyunca uzandığı için"]], "C", "zor", "Tip3e", "bağlam + neden + sütunlu", "metin", None, "b",
           "Türkiye'nin Azerbaycan ile kara sınırı yalnızca Nahçıvan üzerinden ve yaklaşık 17 km uzunluğundadır.", "Azerbaycan ile kara sınırımız, Azerbaycan'a bağlı Nahçıvan üzerinden geçen çok kısa bir sınırdır. Bu nedenle haritada kolayca gözden kaçabilir. Cevap C.",
           {"A": "Suriye ile en uzun kara sınırımız vardır; kolayca görülür.", "B": "İran'ın sınırı uzundur ve farklı renktedir.", "D": "Meriç boyunca uzanan sınır haritada belirgindir."}, sutun=["Ülke", "Neden"]))

yaz_set(KAZ, T, BAS + "Test 05", OC, S, G)
