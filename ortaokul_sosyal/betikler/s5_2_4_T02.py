from s5_2_4_ortak import *
G = {}; S = []; T = "T02"

G[f"{T}_01"] = harita("V02", isaret=N8)
S.append(Q("Haritada Türkiye'nin kara sınırı komşuları numaralandırılmıştır.\n\nErmenistan, İran ve Irak'ın numaraları aşağıdakilerin hangisinde birlikte verilmiştir?",
           ["3, 5, 7", "4, 6, 7", "4, 5, 8", "2, 6, 8"], "B", "orta", "Tip2b", "görselli + kodlama", "harita", f"gorseller/{T}_01.svg", "b",
           "Haritada ülkelerin yeri ve komşuluk ilişkileri incelenerek bulunur.", "Ermenistan, Gürcistan ile İran arasındaki küçük ülkedir (4). İran doğudaki büyük ülkedir (6). Irak, Suriye ile İran arasında, güneydoğudadır (7). Cevap B.",
           {"A": "3 Gürcistan, 5 Azerbaycan'dır.", "C": "5 Azerbaycan, 8 Suriye'dir.", "D": "2 Bulgaristan, 8 Suriye'dir."}, cizim=cz("harita", "Numaralı komşular (V02)")))

G[f"{T}_02"] = vv("V06", bant={0: "İran", 1: "Irak", 2: "Yunanistan"})
S.append(Q("Arda, üç komşu ülkenin nüfuslarını karşılaştırmak için bir internet sitesine (soldaki tablet) ve bir ansiklopediye (sağdaki kitap) bakmıştır. Görselde iki kaynaktaki bilgiler çubuklarla gösterilmiştir.\n\nArda'nın hangi ülkenin nüfus bilgisini üçüncü bir kaynaktan kontrol etmesi gerekir?",
           ["Yunanistan", "Yunanistan ve İran", "Irak", "İran"], "C", "orta", "Tip3b", "görselli + doğrulama", "grafik", f"gorseller/{T}_02.svg", "c",
           "İki kaynak farklı bilgi verdiğinde bilgi üçüncü güvenilir bir kaynakla doğrulanır.", "Mavi (İran) ve turuncu (Yunanistan) çubuklar iki kaynakta aynı boydadır. Yeşil (Irak) çubuk ise kaynaklarda farklıdır. Irak'ın nüfus bilgisinin üçüncü bir kaynakla kontrol edilmesi gerekir. Cevap C.",
           {"A": "Turuncu çubuklar iki kaynakta aynıdır.", "B": "Turuncu ve mavi çubuklar iki kaynakta aynıdır.", "D": "Mavi çubuklar iki kaynakta aynıdır."}, cizim=cz("karşılaştırma", "Tablet ve ansiklopedi (V06)")))

cap = ["Atina", "Sofya", "Tiflis", "Erivan", "Bakü", "Tahran", "Şam", "Bağdat"]
G[f"{T}_03"] = vv("V07", bant={0: "Başkent", 1: "Dil", 2: "Kıyısı olduğu deniz"}, yazi=[(516, 239 + 210 * i, c, 42, "middle") for i, c in enumerate(cap)])
S.append(Q("Görselde bir öğrencinin komşu ülkeler için hazırladığı kayıt tablosu verilmiştir. Öğrenci, ülkelerin şekillerinin yanına başkentlerini yazmıştır. Öğretmeni iki ülkenin başkentinin yer değiştirdiğini söylemiştir.\n\nBaşkentleri yer değiştiren ülkeler hangileridir?",
           ["Irak ve Suriye", "Gürcistan ve Ermenistan", "Yunanistan ve Bulgaristan", "İran ve Azerbaycan"], "A", "zor", "Tip3l", "görselli + düzeltme", "belge", f"gorseller/{T}_03.svg", "ç",
           "Kayıt tablosundaki bilgiler güvenilir bir kaynakla karşılaştırılarak düzeltilir.", "Son iki satırdaki şekiller sırasıyla Irak ve Suriye'dir. Irak'ın başkenti Bağdat, Suriye'nin başkenti Şam'dır; tabloda ise ters yazılmıştır. Cevap A.",
           {"B": "Tiflis Gürcistan'ın, Erivan Ermenistan'ın başkentidir.", "C": "Atina Yunanistan'ın, Sofya Bulgaristan'ın başkentidir.", "D": "Tahran İran'ın, Bakü Azerbaycan'ın başkentidir."}, cizim=cz("kayıt tablosu", "Başkent sütunu (V07)")))

G[f"{T}_04"] = vv("V09", yazi=V09Y)
S.append(Q("Grafikte Türkiye'nin kara sınırı komşularıyla olan sınır uzunlukları, ülkelerin şekilleri kullanılarak gösterilmiştir.\n\nGrafiğe göre Türkiye'nin en uzun ve en kısa kara sınırına sahip olduğu komşuları aşağıdakilerin hangisinde birlikte verilmiştir?",
           [["İran", "Yunanistan"], ["Suriye", "Yunanistan"], ["İran", "Azerbaycan (Nahçıvan)"], ["Suriye", "Azerbaycan (Nahçıvan)"]], "D", "orta", "Tip5a", "grafikli + karşılaştırma + sütunlu", "grafik", f"gorseller/{T}_04.svg", "b",
           "Çubuk grafiklerde en uzun çubuk en büyük, en kısa çubuk en küçük değeri gösterir.", "En uzun çubuk en üstteki Suriye'ye, en kısa çubuk en alttaki Azerbaycan'a (Nahçıvan sınırı) aittir. Cevap D.",
           {"A": "İran ikinci sıradadır; Yunanistan en kısa değildir.", "B": "En kısa sınır Yunanistan ile değildir.", "C": "En uzun sınır İran ile değildir."}, sutun=["En uzun", "En kısa"], cizim=cz("yatay çubuk", "Sınır uzunlukları (V09)")))

G[f"{T}_05"] = vv("V11", bant={0: "Bir sınır kapısı"})
S.append(Q("Görselde Türkiye ile komşu bir ülke arasındaki sınır kapısında sırada bekleyen kamyonlar verilmiştir.\n\nBu görsel, Türkiye ile komşu ülkeler arasındaki ilişkilerden en çok hangisini göstermektedir?",
           ["Sporda iş birliği", "Eğitimde iş birliği", "Ticaret", "Bilimsel çalışmalar"], "C", "kolay", "Tip4d", "görselli + çıkarım", "resim", f"gorseller/{T}_05.svg", "b",
           "Komşu ülkelerle mal alışverişi çoğunlukla kara yoluyla, sınır kapılarından yapılır.", "Kamyonlar yük taşır. Sınır kapısında bekleyen kamyonlar, komşu ülkelerle mal alışverişi yapıldığını yani ticareti gösterir. Cevap C.",
           {"A": "Görselde sporla ilgili bir öğe yoktur.", "B": "Görselde okul ya da öğrenci yoktur.", "D": "Kamyonlar bilimsel çalışmayı değil yük taşımayı gösterir."}, cizim=cz("sahne", "Sınır kapısı (V11)")))

G[f"{T}_06"] = vv("V16", isaret=N4, bant={0: "Elif", 1: "Can", 2: "Zeynep", 3: "Emre"})
S.append(Q("Görselde dört öğrencinin komşu ülkeler hakkında bilgi toplarken kullandıkları kaynaklar verilmiştir.\n\nHangi öğrenci bilgiyi sözlü bir kaynaktan, yani bir kişiyle konuşarak edinmektedir?",
           ["Elif", "Can", "Zeynep", "Emre"], "B", "kolay", "Tip4a", "görselli + kaynak türü", "resim", f"gorseller/{T}_06.svg", "a",
           "Kişilerle yapılan görüşmeler sözlü kaynaktır.", "Can, dedesini dinlemektedir; bu sözlü kaynaktır. Elif harita, Zeynep tablet, Emre gazete kullanmaktadır. Cevap B.",
           {"A": "Elif harita kullanmaktadır.", "C": "Zeynep tablet kullanmaktadır.", "D": "Emre gazete okumaktadır."}, cizim=cz("2×2", "Dört kaynak (V16)")))

G[f"{T}_07"] = harita("V19", isaret={0: "K", 1: "L", 2: "M"}, bant={0: "Batı komşularımız"})
S.append(Q("Haritada Türkiye'nin batısında yer alan bazı yerler harflerle gösterilmiştir.\n\nK ve L ile gösterilen komşu ülkelerin başkentleri aşağıdakilerin hangisinde doğru verilmiştir?",
           [["Atina", "Sofya"], ["Sofya", "Atina"], ["Atina", "Tiflis"], ["Erivan", "Sofya"]], "A", "orta", "Tip3e", "görselli + harita + sütunlu", "harita", f"gorseller/{T}_07.svg", "b",
           "Batı komşularımız Yunanistan ve Bulgaristan'dır.", "K, Ege Denizi kıyısındaki Yunanistan'dır; başkenti Atina'dır. L, Karadeniz kıyısındaki Bulgaristan'dır; başkenti Sofya'dır. M ise Türkiye'nin Trakya bölümüdür. Cevap A.",
           {"B": "Başkentler ters yazılmıştır.", "C": "Tiflis Gürcistan'ın başkentidir.", "D": "Erivan Ermenistan'ın başkentidir."}, sutun=["K", "L"], cizim=cz("harita", "Batı komşuları (V19)")))

G[f"{T}_08"] = kavram("İran", [("Başkent", "Tahran"), ("Yönü", "Doğu"), ("Dil", "Farsça"), ("Bazı sınır illeri", "Iğdır, Van, Hakkari")])
S.append(Q("Görselde bir öğrencinin İran hakkında topladığı bilgilerle hazırladığı kavram haritası verilmiştir.\n\nBu kavram haritasındaki bilgilere göre aşağıdakilerden hangisi söylenemez?",
           ["İran'ın başkenti Tahran'dır.", "İran, Türkiye'nin doğusundadır.", "İran'ın Karadeniz'e kıyısı vardır.", "Van, İran ile sınırı olan illerimizden biridir."], "C", "orta", "Tip3a", "görselli + olumsuz", "şema", f"gorseller/{T}_08.svg", "ç",
           "Kavram haritaları toplanan bilgileri düzenli kaydetmeyi sağlar.", "Haritada başkent (Tahran), yön (doğu) ve Van'ın sınır ili olduğu yazılıdır. Karadeniz kıyısıyla ilgili bir bilgi yoktur; ayrıca İran'ın Karadeniz'e kıyısı yoktur. Cevap C.",
           {"A": "Haritada başkent olarak yazmaktadır.", "B": "Haritada yön olarak yazmaktadır.", "D": "Haritada sınır illeri arasında Van vardır."}, kok_tipi="olumsuz", cizim=cz("kavram haritası", "İran", "kod (svg)")))

G[f"{T}_09"] = akis([("1", "Konuyu seçti."), ("2", "Kaynakları belirledi."), ("3", "Bilgileri buldu."), ("4", "Bilgileri yazdı.")])
S.append(Q("Görselde Ayşe'nin komşu ülkeler hakkında yaptığı araştırmanın adımları verilmiştir. Öğretmeni, Ayşe'nin bir adımı atladığını söylemiştir.\n\nAyşe'nin atladığı adım ve bu adımın yeri aşağıdakilerin hangisinde birlikte verilmiştir?",
           [["Bilgileri doğrulamak", "3 ile 4 arası"], ["Kaynakları belirlemek", "1'den önce"], ["Bilgileri kaydetmek", "2 ile 3 arası"], ["Konuyu seçmek", "4'ten sonra"]], "A", "orta", "Tip3f", "görselli + eksik adım + sütunlu", "şema", f"gorseller/{T}_09.svg", "c",
           "Bulunan bilgiler kaydedilmeden önce doğrulanır.", "Ayşe bilgileri bulduktan hemen sonra yazmıştır. Bulunan bilgilerin başka bir kaynakla doğrulanması gerekirdi. Bu adım 3 ile 4 arasına gelmelidir. Cevap A.",
           {"B": "Kaynak belirleme 2. adımdadır.", "C": "Kaydetme 4. adımdadır.", "D": "Konu seçimi 1. adımdadır."}, sutun=["Atlanan adım", "Yeri"], cizim=cz("akış", "Araştırma adımları", "kod (svg)")))

S.append(Q("Bir öğretmen, öğrencilerine bilgi toplarken kullanacakları kaynakların güvenilir olması gerektiğini söylemiştir. Bir kaynağın güvenilir olup olmadığını anlamak için şu özellikler incelenebilir:\n\nI. Yazarının ya da yayımlayan kurumun belli olması\nII. Bilgilerin güncel olması\nIII. Çok sayıda renkli resim içermesi\n\nBu özelliklerden hangileri bir kaynağın güvenilirliğini gösterir?",
           ["Yalnız I", "Yalnız III", "I ve II", "II ve III"], "C", "kolay", "Tip1", "öncüllü + bağlam", "metin", None, "a",
           "Güvenilir kaynakların yazarı belli, bilgileri günceldir.", "Yazarın belli olması (I) ve bilgilerin güncel olması (II) güvenilirliği gösterir. Resimlerin çok olması (III) bilginin doğru olduğunu göstermez. Cevap C.",
           {"A": "II de güvenilirlik ölçütüdür.", "B": "Resim sayısı güvenilirlik ölçütü değildir.", "D": "III güvenilirlik ölçütü değildir."}))

S.append(Q("Arda'nın kuzeni birkaç yıldır Azerbaycan'ın başkenti Bakü'de yaşamaktadır. Arda, Azerbaycan'daki günlük yaşam ve yemek kültürü hakkında bilgi toplamak istemektedir.\n\nArda'nın bu konuda bilgi toplamak için yapabileceği en uygun çalışma aşağıdakilerden hangisidir?",
           ["Bir dünya atlasında Azerbaycan'ın Türkiye'ye göre konumunu incelemek", "Kuzeniyle görüşüp günlük yaşam ve yemeklerle ilgili hazırladığı soruları sormak", "Azerbaycan ile Türkiye arasındaki kara sınırının uzunluğunu öğrenmek", "Bir harita üzerinde Bakü'nün hangi denizin kıyısında kurulmuş bir şehir olduğunu bulmak"], "B", "orta", "Tip3h", "uzun şıklı + bağlam + karar", "metin", None, "a",
           "Bir ülkede yaşayan kişilerle görüşmek, o ülkenin günlük yaşamı hakkında bilgi edinmenin iyi bir yoludur.", "Günlük yaşam ve yemek kültürü haritada ya da atlasta yer almaz. Orada yaşayan kuzeniyle görüşmek bu bilgiyi verir. Cevap B.",
           {"A": "Atlas konum gösterir, yemek kültürünü göstermez.", "C": "Sınır uzunluğu günlük yaşamla ilgili değildir.", "D": "Bu bilgi konumla ilgilidir."}))

S.append(Q("Bir öğrenci, Türkiye'ye kara sınırı olan komşu devletlerin listesini hazırlamaktadır.\n\nAşağıdakilerden hangisinin bu listede yer alması YANLIŞ olur?",
           ["Ermenistan", "Irak", "Bulgaristan", "Romanya"], "D", "kolay", "Tip3g", "olumsuz + bilgi", "metin", None, "b",
           "Türkiye'nin sekiz kara sınırı komşusu vardır.", "Türkiye'nin kara sınırı komşuları Yunanistan, Bulgaristan, Gürcistan, Ermenistan, Azerbaycan (Nahçıvan), İran, Irak ve Suriye'dir. Romanya ile kara sınırımız yoktur. Cevap D.",
           {"A": "Ermenistan kara sınırı komşumuzdur.", "B": "Irak kara sınırı komşumuzdur.", "C": "Bulgaristan kara sınırı komşumuzdur."}, kok_tipi="olumsuz"))

G[f"{T}_13"] = kartlar([("Not 1", "Irak · Başkent: Bağdat", {}), ("Not 2", "Irak · Başkent: Bağdat · Kaynak: Okul atlası (2025)", {}), ("Not 3", "Irak'ın başkenti bir yerde yazıyordu.", {})], sutun=3, baslik="Yusuf'un not taslakları")
S.append(Q("Görselde Yusuf'un Irak hakkında bulduğu bir bilgiyi kaydetmek için yazdığı üç farklı not taslağı verilmiştir.\n\nYusuf'un bilgiyi kaydetmek için hangi notu seçmesi en uygun olur ve bunun nedeni nedir?",
           [["Not 1", "Bilgiyi kısa ve açık biçimde yazdığı için"], ["Not 3", "Bilginin hangi kaynakta olduğunu hatırlattığı için"], ["Not 2", "Bilginin kaynağını ve tarihini de gösterdiği için"], ["Not 1", "Gereksiz hiçbir ayrıntı içermediği için"]], "C", "orta", "Tip4b", "görselli + gerekçe + sütunlu", "kart", f"gorseller/{T}_13.svg", "ç",
           "Bilgiler kaydedilirken kaynağı ve tarihi de not edilir.", "Not 2'de bilginin yanında kaynağı ve tarihi de yazılıdır. Böylece bilgi gerektiğinde tekrar kontrol edilebilir. Not 1'de kaynak yoktur, Not 3'te ise bilginin kendisi yoktur. Cevap C.",
           {"A": "Kısa olması uygun olduğunu göstermez; kaynak eksiktir.", "B": "Not 3'te başkentin adı bile yoktur.", "D": "Kaynak yazmak gereklidir."}, sutun=["Not", "Neden"], cizim=cz("kartlar", "Üç not taslağı", "kod (svg)")))

S.append(Q("Selim, Gürcistan'ın Türkiye ile sınırı olan illerimizi bulmak için bir haritayı incelemiştir. Haritada Gürcistan'ın Artvin ve Ardahan illerimizle sınırı olduğunu görmüştür. Ardından bu bilgiyi okul atlasından kontrol etmiş, son olarak da defterindeki tabloya yazmıştır.\n\nSelim'in yaptığı çalışmada aşağıdaki bilgi toplama aşamalarından hangisi yer almaz?",
           ["Bilgiyi bulma", "Bilgiyi doğrulama", "Bilgiyi kaydetme", "Bilgiyi bir grafikte gösterme"], "D", "orta", "Tip3j", "bağlam + çıkarım + olumsuz", "metin", None, "c",
           "Bilgi toplama; kaynak belirleme, bulma, doğrulama ve kaydetme aşamalarından oluşur.", "Selim bilgiyi haritada bulmuş, atlasla doğrulamış ve tabloya kaydetmiştir. Bilgiyi bir grafikte göstermemiştir. Cevap D.",
           {"A": "Haritada bilgiyi bulmuştur.", "B": "Atlasla doğrulamıştır.", "C": "Tabloya kaydetmiştir."}, kok_tipi="olumsuz"))

yaz_set(KAZ, T, BAS + "Test 02", OC, S, G)
