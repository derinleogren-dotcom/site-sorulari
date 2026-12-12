from s5_2_4_ortak import *
G = {}; S = []; T = "O1"

G[f"{T}_01"] = harita("V01", bant={0: "Türkiye ve kara sınırı komşuları"})
S.append(OQ("Haritada Türkiye ve kara sınırı komşuları renkli olarak gösterilmiştir.\n\nHaritayı inceleyerek aşağıdaki soruları cevaplayınız.",
            [("a", "Türkiye'nin kara sınırı komşularını yönlerine göre aşağıdaki gibi gruplandırınız.\n\nBatı ve kuzeybatı: ______\nKuzeydoğu ve doğu: ______\nGüney ve güneydoğu: ______", "Batı ve kuzeybatı: Yunanistan, Bulgaristan · Kuzeydoğu ve doğu: Gürcistan, Ermenistan, Azerbaycan (Nahçıvan), İran · Güney ve güneydoğu: Irak, Suriye. Her doğru yerleştirilen ülke 1 puan.", 8, "b"),
             ("b", "Karadeniz'e kıyısı olan iki komşumuzu yazınız.", "Bulgaristan ve Gürcistan. Her biri 2 puan.", 4, "b"),
             ("c", "Hiçbir denize kıyısı olmayan komşumuzu yazınız.", "Ermenistan.", 2, "b")],
            "kolay", "K5", f"gorseller/{T}_01.svg", "harita", "Komşu devletlerin konumu yönler ve kıyılar yardımıyla belirlenir.", "", cizim=cz("harita", "Türkiye ve komşuları (V01)")))

G[f"{T}_02"] = harita("V02", isaret=N8)
S.append(OQ("Haritada Türkiye'nin kara sınırı komşuları numaralandırılmıştır.\n\nAşağıdaki kurala göre soruları cevaplayınız.\n\nKural: Türkiye'nin batısında ya da kuzeybatısında olan komşular için B, kuzeydoğusunda ya da doğusunda olan komşular için D, güneyinde ya da güneydoğusunda olan komşular için G harfini kullanınız.",
            [("a", "Her numaralı ülkenin yanına kurala uygun harfi yazınız.\n\n1: __  2: __  3: __  4: __  5: __  6: __  7: __  8: __", "1: B · 2: B · 3: D · 4: D · 5: D · 6: D · 7: G · 8: G. Her doğru harf 1 puan.", 8, "b"),
             ("b", "Hangi harf grubunda en çok ülke vardır? Bu gruptaki ülkelerin adlarını yazınız.", "D grubu: Gürcistan, Ermenistan, Azerbaycan (Nahçıvan), İran. Grup 1, ülke adları 1 puan.", 2, "b")],
            "orta", "K9", f"gorseller/{T}_02.svg", "harita", "Kurallara göre kodlama bilgiyi düzenli kaydetmeyi sağlar.", "", cizim=cz("harita", "Numaralı komşular (V02)")))

G[f"{T}_03"] = harita("V03", bant={0: "Araştırılacak komşu ülkeler"})
S.append(OQ("Haritada renkli gösterilen komşu ülkeler hakkında bilgi toplamanız istenmektedir.\n\nAşağıdaki soruları cevaplayınız.",
            [("a", "Bu ülkeler hakkında bilgi toplamak için kullanabileceğiniz İKİ farklı türde kaynak yazınız. Her kaynaktan hangi bilgiyi edineceğinizi belirtiniz.", "Örnek: Atlas, ülkelerin konumu ve başkentleri; ansiklopedi, dil ve kültür; resmî internet sitesi, güncel nüfus; aile büyükleriyle görüşme, gezi anıları vb. Her uygun kaynak-bilgi eşleşmesi 3 puan.", 6, "a"),
             ("b", "Renkli gösterilen ülkelerden hangisinin hiçbir denize kıyısı yoktur? Bu bilgiyi hangi kaynakla doğrularsınız?", "Ermenistan (2 puan). Atlas, harita, küre ya da güncel ansiklopedi (2 puan).", 4, "c")],
            "kolay", "K7", f"gorseller/{T}_03.svg", "harita", "Bilgi toplamaya kaynak belirleyerek başlanır.", "", cizim=cz("harita", "Doğu komşuları (V03)")))

G[f"{T}_04"] = vv("V04", bant={0: "Zeynep", 1: "Emre", 2: "Öğretmen"})
S.append(OQ("Görselde Zeynep ve Emre okul kütüphanesinde komşu ülkeleri araştırmaktadır. Zeynep tablette, Emre ise ansiklopedide ve kürede bilgi aramaktadır.\n\nAşağıdaki soruları cevaplayınız.",
            [("a", "Görselde öğrencilerin kullandığı kaynaklardan ikisini yazınız. Görseldeki kaynaklardan hangisi dijital bir kaynaktır?", "Tablet (internet), ansiklopedi, küre kaynaklarından herhangi ikisi. Dijital kaynak: tablet. Kaynaklar 2, dijital kaynak 2 puan.", 4, "a"),
             ("b", "Zeynep, tabletteki bir sitede \"Ermenistan Türkiye'nin kuzeybatısındadır.\" yazdığını okumuştur. Emre bu bilgiyi masasındaki küreyle nasıl kontrol edebilir? Kontrol sonucunda neyi fark eder?", "Kürede Türkiye'yi ve Ermenistan'ı bulup Ermenistan'ın Türkiye'ye göre yönüne bakar. Ermenistan'ın doğuda (kuzeydoğuda) olduğunu, sitedeki bilginin yanlış olduğunu fark eder. Kontrol yolu 3, sonuç 3 puan.", 6, "c"),
             ("c", "Bu durumdan bilgi toplamayla ilgili hangi dersi çıkarırsınız?", "İnternetteki her bilgi doğru değildir; bilgiler başka kaynaklarla doğrulanmalıdır.", 2, "c")],
            "orta", "K15 + K10", f"gorseller/{T}_04.svg", "görsel", "Bilgiler farklı kaynaklarla doğrulanır.", "", cizim=cz("sahne", "Kütüphanede araştırma (V04)")))

G[f"{T}_05"] = vv("V05", isaret=N05)
S.append(OQ("Görselde bazı bilgi kaynakları numaralandırılmıştır.\n\nAşağıdaki araştırma soruları için en uygun kaynağın numarasını seçiniz ve seçiminizin gerekçesini yazınız.",
            [("a", "Nahçıvan, Türkiye'nin hangi yönündedir?", "1 (küre) ya da 6 (harita). Gerekçe: ülkelerin yeri ve yönü kürede/haritada görülür. Seçim 2, gerekçe 2 puan.", 4, "a"),
             ("b", "Geçen ay Gürcistan sınır kapısında hangi gelişmeler yaşandı?", "4 (gazete) ya da 3 (tablet/haber sitesi). Gerekçe: güncel haberler gazetede ve haber sitelerinde yer alır. Seçim 2, gerekçe 2 puan.", 4, "a"),
             ("c", "Yunanistan'da hangi dil konuşulur?", "2 (ansiklopedi), 5 (kitap) ya da 3 (tablet/resmî site). Gerekçe: ülkelerin dil, kültür gibi bilgileri ansiklopedide ve güvenilir sitelerde bulunur. Seçim 2, gerekçe 2 puan.", 4, "a")],
            "orta", "K4", f"gorseller/{T}_05.svg", "görsel", "Bilginin türüne göre uygun kaynak seçilir.", "", cizim=cz("6 kart", "Kaynak türleri (V05)")))

G[f"{T}_06"] = vv("V06", bant={0: "İran", 1: "Irak", 2: "Yunanistan"})
S.append(OQ("Görselde üç komşu ülkenin nüfusuyla ilgili bir internet sitesinden (soldaki tablet) ve bir ansiklopediden (sağdaki kitap) alınan bilgiler çubuklarla gösterilmiştir.\n\nAşağıdaki soruları cevaplayınız.",
            [("a", "Hangi ülkenin nüfus bilgisi iki kaynakta farklıdır? Görselden kanıt göstererek yazınız.", "Irak. Yeşil çubuklar iki kaynakta belirgin biçimde farklı boydadır; mavi ve turuncu çubuklar aynıdır. Ülke 2, kanıt 2 puan.", 4, "c"),
             ("b", "Bu bilginin doğru olanını bulmak için ne yapılmalıdır? Adım adım yazınız.", "Üçüncü güvenilir bir kaynak (resmî site, güncel atlas vb.) bulunur; Irak'ın nüfus bilgisi bu kaynakta okunur; iki kaynaktaki bilgiyle karşılaştırılır; hangisiyle aynıysa o bilgi kaydedilir. Her uygun adım 2 puan (en fazla 6).", 6, "c"),
             ("c", "Nüfus gibi bilgilerde kaynakların farklı olmasının bir nedenini yazınız.", "Nüfus zamanla değişir; kaynaklardan biri eski tarihli olabilir ya da hatalı yazılmış olabilir.", 2, "c")],
            "orta", "K10", f"gorseller/{T}_06.svg", "grafik", "Kaynaklar arasında farklılık varsa bilgi doğrulanır.", "", cizim=cz("karşılaştırma", "Tablet ve ansiklopedi (V06)")))

cap = ["Atina", "Sofya", "Bakü", "Erivan", "Tiflis", "Tahran", "Bağdat", "Şam"]
G[f"{T}_07"] = vv("V07", bant={0: "Başkent", 1: "Dil", 2: "Kıyısı olduğu deniz"}, yazi=[(516, 239 + 210 * i, c, 42, "middle") for i, c in enumerate(cap)])
S.append(OQ("Görselde bir öğrencinin komşu ülkeler için hazırladığı kayıt tablosu verilmiştir. Öğrenci başkent sütununu doldurmuş ancak iki hata yapmıştır. Dil sütunu bu soruda kullanılmayacaktır.\n\nAşağıdaki soruları cevaplayınız.",
            [("a", "Başkent sütunundaki iki hatayı bulunuz ve doğrularını yazınız.", "Gürcistan (3. satır) için Bakü yazılmış, doğrusu Tiflis. Azerbaycan (5. satır) için Tiflis yazılmış, doğrusu Bakü. Her hata 4 puan (hatayı bulma 2, düzeltme 2).", 8, "c"),
             ("b", "Yunanistan, Bulgaristan, Gürcistan ve Suriye için \"Kıyısı olduğu deniz\" sütununu doldurunuz.", "Yunanistan: Ege Denizi (Akdeniz ya da İyon Denizi de kabul) · Bulgaristan: Karadeniz · Gürcistan: Karadeniz · Suriye: Akdeniz. Her doğru cevap 1,5 puan.", 6, "ç"),
             ("c", "Bu tabloya bilgilerin güvenilirliğini göstermek için hangi sütun eklenmelidir?", "Kaynak sütunu (bilginin alındığı yer ve tarih).", 2, "ç")],
            "orta", "K1", f"gorseller/{T}_07.svg", "belge", "Kayıt tabloları güvenilir kaynaklarla kontrol edilip düzeltilir.", "", cizim=cz("kayıt tablosu", "Hatalı başkentler (V07)")))

S.append(OQ("Arda, komşu ülkeler hakkındaki ödevi için şöyle demiştir:\n\n\"Bir bilgiyi internette bulduysam doğrudur. Bilgiyi nereden aldığımı yazmama da gerek yok, nasılsa öğretmenim bilir.\"\n\nAşağıdaki soruları cevaplayınız.",
            [("a", "Arda'nın düşüncesindeki İKİ hatayı yazınız ve neden hatalı olduklarını açıklayınız.", "1) İnternetteki her bilgi doğru değildir; yazarı belli olmayan, eski ya da yanlış bilgiler olabilir. 2) Kaynağı yazmamak hatalıdır; kaynak, bilginin kontrol edilmesini sağlar ve emeğe saygıdır. Her hata 4 puan (hata 2, açıklama 2).", 8, "c"),
             ("b", "Arda'nın düşüncesini doğru hâle getirerek yeniden yazınız.", "Örnek: \"İnternette bulduğum bilgiyi güvenilir başka kaynaklarla kontrol etmeliyim ve bilgiyi nereden aldığımı ödevime yazmalıyım.\" Doğrulama 3, kaynak gösterme 3 puan.", 6, "ç")],
            "kolay", "K2", None, "metin", "Bilgiler doğrulanır ve kaynakları belirtilerek kaydedilir.", ""))

yaz_set(KAZ, T, BAS + "OYSS 1", OC, S, G, oyss=True)
