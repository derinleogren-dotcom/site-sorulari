from s7_2_1_ortak import *
G = {}; S = []; T = "O2"

G[f"{T}_01"] = vv("V09", bant={0: "Fabrika dumanının yayılışı"})
S.append(OQ("Haritada bir fabrikadan çıkan dumanın taşınması gösterilmiştir. Haritanın üst kısmı kuzeyi göstermektedir.\n\nAşağıdaki soruları cevaplayınız.",
            [("a", "Haritadaki ok ve bulutları inceleyerek dumanın hangi yöne taşındığını ve bunun nedenini yazınız.", "Doğuya / kuzeydoğuya doğru (2); rüzgâr nedeniyle (2).", 4, "a"),
             ("b", "Haritadaki durumu, haritayı görmeyen birine nesnel ve anlamı değiştirmeden anlatan İKİ cümle yazınız.", "Her uygun cümle 2 puan: Bir fabrikadan çıkan duman rüzgârla doğuya taşınmaktadır. Duman bu sırada birkaç ülkenin üzerinden geçmektedir. Kişisel yargı (\"çok kötü\") ya da haritada olmayan bilgi içeren cümle puan almaz.", 4, "c"),
             ("c", "Bu sorunun çözümü için ülkelerin birlikte yapabileceği İKİ öneri yazınız.", "Her uygun öneri 3 puan: ortak çevre anlaşmaları imzalamak, fabrikalara filtre takılmasını zorunlu kılmak, hava kalitesini birlikte ölçmek ve bilgi paylaşmak, temiz enerjiye geçişi desteklemek.", 6, "a")],
            "orta", "K15", f"gorseller/{T}_01.svg", "harita", "Çevre sorunları sınır tanımaz ve ortak çözüm gerektirir.", "", cizim=cz("harita", "Hava kirliliği (V09)")))

G[f"{T}_02"] = v03()
S.append(OQ("Görselde 1 numaralı panelde geçmişte kullanılan bir haberleşme yolu, 2 numaralı panelde günümüzde yapılan görüntülü bir konuşma gösterilmiştir. Görüntülü konuşmadaki kız şöyle demektedir:\n\nElif: \"Görüntülü konuşma sayesinde başka şehirdeki büyükannemle her gün görüşebiliyorum.\"\n\nAşağıdaki soruları cevaplayınız.",
            [("a", "Elif'in sözünü iki paneli karşılaştırarak destekleyiniz.", "1. panelde mektupla haberleşme uzun zaman alıyordu (kum saati); 2. panelde ise anında görüntülü konuşma yapılabilmektedir, bu yüzden her gün görüşmek mümkündür (4).", 4, "a"),
             ("b", "Görüntülü konuşmanın yaygınlaşmasının bir olumsuz yönünü yazınız ve bu olumsuzluğu azaltmak için bir öneri yazınız.", "Olumsuz yön (3): yüz yüze görüşmelerin azalması, ekran başında fazla zaman geçirme, kişisel bilgilerin güvenliği. Öneri (3): yakınlarla yüz yüze görüşmeye de zaman ayırmak, ekran süresini sınırlamak, güvenli uygulamalar kullanmak.", 6, "a")],
            "orta", "K13", f"gorseller/{T}_02.svg", "resim", "İletişim teknolojileri insan ilişkilerini değiştirir.", "", cizim=cz("önce/sonra", "İletişim (V03)")))

G[f"{T}_03"] = sutun_grafik("Bir ilçedeki restoranlar (mutfak türüne göre)", ["Türk mutfağı", "İtalyan", "Uzak Doğu", "Amerikan"], [60, 15, 10, 25], eksen="Restoran sayısı", ymax=70, adim=10, deger_yaz=True)
S.append(OQ("Grafikte bir ilçedeki restoranların sayısı mutfak türüne göre gösterilmiştir.\n\nAşağıdaki soruları cevaplayınız.",
            [("a", "En çok ve en az restoranın bulunduğu mutfak türlerini yazınız.", "En çok: Türk mutfağı (2); en az: Uzak Doğu (2).", 4, "a"),
             ("b", "Türk mutfağı dışındaki restoranların toplam sayısını bulunuz ve Türk mutfağı restoranlarının sayısıyla karşılaştırınız.", "15 + 10 + 25 = 50 (2); Türk mutfağı restoranları (60) diğerlerinin toplamından 10 fazladır (2).", 4, "b"),
             ("c", "Grafikteki verilere dayanarak küreselleşmenin yemek kültürüne etkisiyle ilgili abartısız bir yorum yazınız.", "Uygun yorum (4): Farklı ülkelerin mutfakları ilçede yer edinmiş ama Türk mutfağı hâlâ en yaygın olanıdır. Farklı ülke mutfaklarının ilçede bulunduğunu ama Türk mutfağının en yaygın olduğunu belirten yorum tam puan alır; değişim ifadesi şart değildir. \"Türk mutfağı yok oldu\" gibi verilere dayanmayan yorum puan almaz.", 4, "c")],
            "orta", "K10", f"gorseller/{T}_03.svg", "grafik", "Veriler yorumlanırken abartıdan kaçınılır.", "", cizim=cz("sütun grafik", "Restoranlar", "kod (svg)")))

G[f"{T}_04"] = v07()
S.append(OQ("Kartlarda bazı yiyecek ve içecekler verilmiştir. 1 ve 2 numaralılar dünyanın birçok ülkesinde hızlı tüketilen yiyecek olarak yaygınlaşmış yiyecekleri; 4, 5 ve 6 numaralılar Türk sofralarında geleneksel olarak sık yer alan yiyecek ve içecekleri temsil etmektedir.\n\nAşağıdaki soruları cevaplayınız.",
            [("a", "1 ve 2 numaralı kartlardan birini seçiniz ve bu yiyeceğin ülkemizde yaygınlaşmasında küreselleşmenin rolünü açıklayınız.\nSeçimim: ______  Açıklamam: ______", "Seçim (1) ve açıklama (5); açıklama yoksa seçime puan verilmez: uluslararası şirketlerin restoranlar açması, reklamlar, diziler ve internet sayesinde tanınması, hızlı yaşam temposu.", 6, "a"),
             ("b", "4-6 numaralı kartlardan birini seçiniz ve bu yiyecek ya da içeceğin geleneksel kültürümüzdeki yerini korumak için bir öneri yazınız.\nSeçimim: ______  Önerim: ______", "Seçim (1) ve uygun öneri (5); öneri yoksa seçime puan verilmez: okullarda geleneksel yemek günleri, tanıtım festivalleri, aile sofralarında yaşatma, yurt dışında tanıtım.", 6, "a")],
            "orta", "K4", f"gorseller/{T}_04.svg", "kart", "Küresel ve yerel kültür öğeleri bir arada bulunabilir.", "", cizim=cz("kartlar", "Yiyecekler (V07)")))

G[f"{T}_05"] = tablo_svg(["Değişim", "Alan"], [["Bir şirketin farklı ülkelerde fabrika açması", "Kültür"], ["Farklı ülkelerin dizilerinin izlenmesi", "Kültür"], ["Okyanuslarda plastik atıkların birikmesi", "Ekonomi"], ["Haberlerin sosyal medyada hızla yayılması", "İletişim"]], genis=[560, 220], ust="Emre'nin tablosu")
S.append(OQ("Emre, küreselleşmenin yol açtığı bazı değişimleri ve ilgili oldukları alanları tabloya yazmıştır. Ancak tabloda İKİ hata yapmıştır.\n\nAşağıdaki soruyu cevaplayınız.",
            [("a", "Tablodaki iki hatayı bulunuz ve doğrusunu yazınız.", "Şirketin farklı ülkelerde fabrika açması · Ekonomi olmalıdır (hatayı bulma 3 + düzeltme 3). Plastik atıkların birikmesi · Çevre olmalıdır (hatayı bulma 3 + düzeltme 3). Ekonomi yerine \"Ticaret\", Çevre yerine \"doğa\" ya da \"çevre kirliliği\" yazılması da kabul edilir.", 12, "b")],
            "orta", "K1", f"gorseller/{T}_05.svg", "tablo", "Değişimler ilgili oldukları alanlarla eşleştirilir.", "", cizim=cz("tablo", "Emre'nin tablosu", "kod (svg)")))

G[f"{T}_06"] = v10()
S.append(OQ("Görselde Can, evinde tabletten çevrim içi bir derse katılmaktadır.\n\nAşağıdaki soruyu cevaplayınız.",
            [("a", "Dijital teknolojilerin eğitimde yol açtığı ÜÇ değişimi yazınız. Değişimlerden en az biri olumsuz olmalıdır.", "Her uygun değişim 4 puan. Olumlu: derse farklı yerlerden katılabilme, ders kayıtlarını yeniden izleyebilme, e-kitap ve çevrim içi kaynaklara ulaşma. Olumsuz: internet bağlantısı olmayanların zorlanması, ekran süresinin artması, arkadaşlarla yüz yüze etkileşimin azalması. Olumsuz değişim yazılmazsa 4 puan düşülür.", 12, "a")],
            "orta", "K7", f"gorseller/{T}_06.svg", "resim", "Dijitalleşme eğitimin biçimini değiştirmiştir.", "", cizim=cz("sahne", "Çevrim içi ders (V10)")))

G[f"{T}_07"] = kartlar([("KARGO TAKİP BİLGİSİ", "Sipariş tarihi: 3 Mart · Çıkış ülkesi: Almanya · Taşıma: Uçak · Türkiye'ye varış ve gümrük işlemi: 6 Mart · Tahmini teslim: 9 Mart · Teslim adresi: Ankara", {})], sutun=1, numara=False, baslik="Kargo takip belgesi")
S.append(OQ("Görselde, internetten yurt dışındaki bir mağazadan sipariş veren Selin'in kargo takip bilgisi verilmiştir.\n\nAşağıdaki soruları cevaplayınız.",
            [("a", "Ürünün, sipariş tarihinden kaç gün sonra teslim edilmesi beklenmektedir? Ürün hangi ulaşım yoluyla Türkiye'ye gelmektedir?", "6 gün (3); uçakla / hava yoluyla (3).", 6, "a"),
             ("b", "Bu belgedeki alışverişin küreselleşmeyle ilişkisini açıklayınız.", "Uygun açıklama (6): internet ve hızlı ulaşım sayesinde başka bir ülkedeki mağazadan alışveriş yapılabilmekte, ürün birkaç günde eve ulaşabilmektedir; ülkeler arasındaki ticaret bireylerin günlük hayatına girmiştir.", 6, "a")],
            "kolay", "K8", f"gorseller/{T}_07.svg", "belge", "E-ticaret küreselleşmenin günlük hayattaki yansımasıdır.", "", cizim=cz("belge", "Kargo takip", "kod (svg)")))

S.append(OQ("Aşağıda bir cümlenin anlamı değiştirilmeden yeniden ifade edilmesine ilişkin bir model verilmiştir.\n\nModel: Cümle: \"Küreselleşme bilgiye ulaşmayı hızlandırmıştır.\" · Yeniden ifade: \"Küreselleşmeyle birlikte insanlar bilgiye daha kısa sürede ulaşabilmektedir.\"\n\nCümle 1: \"Küreselleşme, ülkeler arasındaki ticareti artırırken bazı yerel üreticilerin zorlanmasına yol açmıştır.\"\nCümle 2: \"Ulaşımın hızlanması turizmi artırmış, ancak bazı tarihî yerlerde aşırı kalabalığa yol açmıştır.\"\n\nAşağıdaki soruyu cevaplayınız.",
            [("a", "Siz de modele uygun olarak Cümle 1 ve Cümle 2'yi anlamlarını değiştirmeden kendi sözcüklerinizle yeniden ifade ediniz.", "Her yeniden ifade 8 puan: cümledeki bütün yargıları koruma (4), yeni bilgi ya da abartı eklememe (2), farklı sözcüklerle anlatma (2). Örnek 1: \"Ülkeler arasındaki alışveriş küreselleşmeyle arttı ama bu durum bazı yerel üreticileri zor durumda bıraktı.\" Örnek 2: \"Ulaşım hızlandıkça daha çok insan gezmeye başladı ama bazı tarihî yerler çok kalabalıklaştı.\" Cümlenin bir yargısı atlanırsa o ifade en çok 4 puan alır; cümle aynen kopyalanırsa puan almaz.", 16, "c")],
            "zor", "K18", None, "metin", "Yeniden ifade, anlamı koruyarak farklı sözcüklerle anlatmaktır.", ""))

yaz_set(KAZ, T, BAS + "OYSS 2", OC, S, G, oyss=True)
