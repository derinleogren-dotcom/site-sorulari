from s5_2_4_ortak import *
G = {}; S = []; T = "O2"

G[f"{T}_01"] = vv("V08", isaret=N08)
S.append(OQ("Görselin üst kısmında dört komşu ülkenin şekli numaralandırılmış, haritada ise bu ülkelerin yerleri harflerle gösterilmiştir.\n\nAşağıdaki soruları cevaplayınız.",
            [("a", "Her şekli haritadaki doğru harfle eşleştiriniz ve ülkenin adını yazınız.\n\n1 → __ (______)  2 → __ (______)  3 → __ (______)  4 → __ (______)", "1 → N (Gürcistan) · 2 → M (Suriye) · 3 → L (Bulgaristan) · 4 → K (İran). Her doğru eşleştirme 1, ülke adı 1 puan.", 8, "b"),
             ("b", "Bu dört ülkeden hangilerinin Karadeniz'e, hangisinin Akdeniz'e kıyısı vardır?", "Karadeniz: Gürcistan, Bulgaristan · Akdeniz: Suriye. Karadeniz 2, Akdeniz 2 puan.", 4, "b")],
            "orta", "K5", f"gorseller/{T}_01.svg", "harita", "Ülkelerin şekli ve konumu bilgi bulmada ipucu verir.", "", cizim=cz("eşleştirme", "Silüet ve harita (V08)")))

G[f"{T}_02"] = vv("V09", yazi=V09Y)
S.append(OQ("Grafikte Türkiye'nin kara sınırı komşularıyla sınır uzunlukları, ülkelerin şekilleri kullanılarak gösterilmiştir.\n\nAşağıdaki soruları cevaplayınız.",
            [("a", "Türkiye'nin en uzun kara sınırına sahip olduğu üç komşusunu uzundan kısaya doğru sıralayınız.", "Suriye, İran, Irak. Her doğru sıradaki ülke 2 puan.", 6, "b"),
             ("b", "En kısa sınıra sahip komşumuz hangisidir? Bu ülkeyle sınırımızın haritada zor fark edilmesinin nedenini açıklayınız.", "Azerbaycan. Sınırımız yalnızca Nahçıvan üzerinden geçer ve çok kısadır. Ülke 2, açıklama 2 puan.", 4, "b"),
             ("c", "Sınır uzunluklarıyla ilgili kesin sayıları öğrenmek için hangi kaynağa başvurursunuz?", "Resmî kurumların internet siteleri, güncel atlas ya da ansiklopedi.", 2, "a")],
            "orta", "K10", f"gorseller/{T}_02.svg", "grafik", "Grafikler karşılaştırma yapmayı kolaylaştırır.", "", cizim=cz("yatay çubuk", "Sınır uzunlukları (V09)")))

G[f"{T}_03"] = vv("V10", bant={0: "Defne", 1: "Ali", 2: "Elif"})
S.append(OQ("Görselde Defne, komşu ülkelerle ilgili sunumunu duvar haritası yardımıyla yapmaktadır. Defne sunumunda şöyle demiştir:\n\n\"Komşu ülkelerimizin Türkiye'ye göre yönünü anlatmak için en uygun kaynak duvar haritasıdır.\"\n\nAşağıdaki soruları cevaplayınız.",
            [("a", "Defne'nin bu görüşünü destekleyen İKİ gerekçe yazınız.", "Haritada bütün komşular aynı anda görülür; ülkelerin Türkiye'ye göre konumu ve yönleri doğrudan görülür; renkler ülkeleri ayırt etmeyi kolaylaştırır; sınıftaki herkes aynı anda görebilir. Her uygun gerekçe 3 puan.", 6, "a"),
             ("b", "Defne'nin sunumunda komşu ülkelerin dillerini de anlatabilmesi için hangi kaynaktan yararlanması gerektiğini yazınız.", "Ansiklopedi, resmî internet siteleri ya da güncel kitaplar. Haritada dil bilgisi yer almaz.", 4, "a")],
            "kolay", "K13", f"gorseller/{T}_03.svg", "görsel", "Her bilgi türü için uygun kaynak kullanılır.", "", cizim=cz("sahne", "Duvar haritasıyla sunum (V10)")))

G[f"{T}_04"] = vv("V11", bant={0: "Bir sınır kapısı"})
S.append(OQ("Görselde Türkiye ile komşu bir ülke arasındaki sınır kapısı verilmiştir.\n\nAşağıdaki soruları cevaplayınız.",
            [("a", "Görselde bu yerin bir sınır kapısı olduğunu gösteren İKİ öğeyi yazınız.", "Bariyer (kapı kolu), kontrol kulübesi, sırada bekleyen kamyonlar. Her doğru öğe 2 puan.", 4, "b"),
             ("b", "Kamyonların sınır kapısında beklemesi, Türkiye ile komşuları arasındaki hangi ilişkiyi gösterir? Açıklayınız.", "Ticaret. Kamyonlar ülkeler arasında mal taşır; sınır kapıları komşularla ticareti sağlar. İlişki 2, açıklama 2 puan.", 4, "b"),
             ("c", "Bu sınır kapısıyla ilgili bilgi toplamak isteseydiniz hangi İKİ kaynağı kullanırdınız?", "Resmî kurumların siteleri, gazeteler, haber siteleri, o bölgede yaşayan kişilerle görüşme vb. Her uygun kaynak 2 puan.", 4, "a")],
            "kolay", "K15", f"gorseller/{T}_04.svg", "görsel", "Sınır kapıları komşu ülkelerle ilişkilerde önemlidir.", "", cizim=cz("sahne", "Sınır kapısı (V11)")))

G[f"{T}_05"] = vv("V12")
S.append(OQ("Görselde bilgi toplama sürecinin adımları simgelerle gösterilmiştir. Simgelerin altındaki kutular boştur.\n\nAşağıdaki soruları cevaplayınız.",
            [("a", "Boş kutulara sırasıyla bilgi toplamanın aşamalarını yazınız.", "1. Kaynak belirleme · 2. Bilgiyi bulma · 3. Doğrulama · 4. Kaydetme. Her doğru aşama 2 puan.", 8, "a"),
             ("b", "Irak hakkında yapacağınız bir araştırmada her aşamada ne yapacağınızı birer cümleyle yazınız.", "Örnek: 1. Atlas ve ansiklopedi kullanmaya karar veririm. 2. Atlasta Irak'ın başkentini ve komşularını bulurum. 3. Bulduğum bilgiyi ansiklopedide kontrol ederim. 4. Bilgileri kaynaklarıyla tabloya yazarım. Her uygun cümle 2 puan.", 8, "ç")],
            "orta", "K9 + K7", f"gorseller/{T}_05.svg", "şema", "Bilgi toplama; kaynak belirleme, bulma, doğrulama ve kaydetme aşamalarından oluşur.", "", cizim=cz("akış", "Bilgi toplama adımları (V12)")))

G[f"{T}_06"] = vv("V13", bant={0: ["Başkenti: Tiflis", "Dili: Gürcüce", "Kıyısı: Karadeniz", "Sınır illerimiz:", "Artvin, Ardahan", "Kaynak: Okul atlası"]}, zemin={0})
S.append(OQ("Görselde bir öğrencinin Gürcistan hakkında hazırladığı bilgi kartı verilmiştir. Kartta ülkenin şekli, bilgileri, kaynağı ve ülkeyi tanıtan simgeler yer almaktadır.\n\nAşağıdaki soruyu cevaplayınız.",
            [("a", "Bu kartı örnek alarak siz de Gürcistan dışındaki bir kara sınırı komşumuz için bir bilgi kartı hazırlayınız. Kartınızda ülkenin adı, başkenti, dili, kıyısı olduğu deniz (varsa), Türkiye ile sınırı olan illerimizden en az biri ve kaynak bulunmalıdır.", "Ülke adı 2, başkent 3, dil 3, deniz bilgisi 2, sınır ili 3, kaynak 3 puan. Kabul edilecek bilgiler: Yunanistan · Atina · Yunanca · Ege/Akdeniz · Edirne. Bulgaristan · Sofya · Bulgarca · Karadeniz · Edirne, Kırklareli. Ermenistan · Erivan · Ermenice · denize kıyısı yok · Kars, Iğdır, Ardahan. Azerbaycan · Bakü · Azerbaycan Türkçesi · Hazar Denizi · Iğdır (Nahçıvan). İran · Tahran · Farsça · Hazar Denizi, Basra Körfezi · Iğdır, Ağrı, Van, Hakkari. Irak · Bağdat · Arapça, Kürtçe · Basra Körfezi · Hakkari, Şırnak. Suriye · Şam · Arapça · Akdeniz · Hatay, Kilis, Gaziantep, Şanlıurfa, Mardin, Şırnak. Kaynak olarak atlas, ansiklopedi, resmî site vb. kabul edilir.", 16, "ç")],
            "orta", "K18", f"gorseller/{T}_06.svg", "belge", "Bilgiler düzenli kartlarla kaynak gösterilerek kaydedilir.", "", cizim=cz("bilgi kartı", "Gürcistan kartı (V13)")))

G[f"{T}_07"] = vv("V14", bant={0: ["Tablet daha iyi,", "en güncel bilgiler", "internette."], 1: ["Ansiklopedi daha iyi,", "bilgileri uzmanlar", "yazıyor."]})
S.append(OQ("Görselde Ali (solda) ve Zeynep (sağda), komşu ülkeler hakkında bilgi toplamak için hangi kaynağın daha iyi olduğunu tartışmaktadır.\n\nAşağıdaki soruları cevaplayınız.",
            [("a", "Her iki görüşün de doğru olan yönünü birer cümleyle yazınız.", "Ali: İnternette güncel bilgiye hızlı ulaşılabilir. Zeynep: Ansiklopedilerdeki bilgiler uzmanlarca hazırlanır, güvenilirdir. Her doğru yön 3 puan.", 6, "a"),
             ("b", "İki kaynağın birlikte kullanılmasının bilgi toplamaya katkısını açıklayınız.", "Bir kaynakta bulunan bilgi diğer kaynakla doğrulanabilir; güncellik ve güvenilirlik birlikte sağlanır.", 4, "c")],
            "orta", "K4", f"gorseller/{T}_07.svg", "görsel", "Farklı kaynaklar birlikte kullanılarak bilgi doğrulanır.", "", cizim=cz("görüş", "Ali ve Zeynep (V14)")))

G[f"{T}_08"] = tablo_svg(["Bilgi", "1. kaynak", "2. kaynak", "Kaydedilecek bilgi"], [["Başkent", "Bağdat", "Bağdat", ""], ["Dil", "Arapça, Kürtçe", "Arapça, Kürtçe", ""], ["Sınırı olan illerimiz", "Hakkari, Şırnak", "Hakkari, Mardin", ""]], genis=[290, 240, 240, 230], ust="Irak araştırması")
S.append(OQ("Tabloda bir öğrencinin Irak hakkında iki farklı kaynaktan topladığı bilgiler verilmiştir. Son sütun henüz boştur.\n\nAşağıdaki soruları cevaplayınız.",
            [("a", "Hangi bilgiler doğrudan \"Kaydedilecek bilgi\" sütununa yazılabilir? Nedenini açıklayınız.", "Başkent (Bağdat) ve dil (Arapça, Kürtçe). İki kaynakta aynıdır. Bilgiler 2, neden 2 puan.", 4, "c"),
             ("b", "Hangi bilgi doğrulanmalıdır? Bu bilgiyi nasıl doğrularsınız?", "Sınırı olan illerimiz. Güncel bir atlas ya da resmî bir kaynakla karşılaştırarak. Bilgi 2, yol 2 puan.", 4, "c"),
             ("c", "Atlasta Irak ile sınırı olan illerimizin Hakkari ve Şırnak olduğunu gördünüz. Hangi kaynak hatalıdır? Doğru bilgiyi tabloya nasıl kaydedersiniz?", "2. kaynak hatalıdır (Mardin, Irak ile değil Suriye ile sınırdır). Sütuna \"Hakkari, Şırnak (Kaynak: atlas)\" yazılır. Kaynak 2, kayıt 2 puan.", 4, "ç")],
            "zor", "K10", f"gorseller/{T}_08.svg", "tablo", "Kaynaklar arasında farklılık olan bilgiler doğrulanarak kaydedilir.", "", cizim=cz("tablo", "Irak araştırması", "kod (svg)")))

yaz_set(KAZ, T, BAS + "OYSS 2", OC, S, G, oyss=True)
