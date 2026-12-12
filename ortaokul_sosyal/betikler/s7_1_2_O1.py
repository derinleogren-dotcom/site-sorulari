from s7_1_2_ortak import *
G = {}; S = []; T = "O1"

G[f"{T}_01"] = vv("V01", isaret=N(2), bant={0: "Önce", 1: "Sonra"})
S.append(OQ("Görselde bir okul girişinin yapılan düzenlemeden önceki (1) ve sonraki (2) hâli gösterilmiştir.\n\nAşağıdaki soruları cevaplayınız.",
            [("a", "2. panelde okul girişine eklenen İKİ düzenlemeyi yazınız.", "Her doğru düzenleme 3 puan: rampa, rampa tutamakları/korkuluk. Rampanın başındaki sarı şerit (hissedilebilir yüzey) yazan öğrenci de puan alır.", 6, "a"),
             ("b", "Yazdığınız düzenlemelerden ikisinin kimlere ve nasıl kolaylık sağladığını açıklayınız.", "Her açıklama 3 puan (kimlere 1 + nasıl kolaylık sağladığı 2): rampa tekerlekli sandalye kullananların ve yürümekte zorlananların girmesini sağlar; tutamak düşmeyi önler, yaşlılara ve koltuk değneği kullananlara destek olur; sarı şerit görme yetersizliği olanlara rampanın başladığını bildirir.", 6, "a")],
            "kolay", "K15", f"gorseller/{T}_01.svg", "resim", "Fiziksel düzenlemeler okula erişimde fırsat eşitliği sağlar.", "", cizim=cz("önce/sonra", "Okul girişi (V01)")))

G[f"{T}_02"] = v02()
S.append(OQ("Görselde görme yetersizliği olan yayalara yol gösteren sarı hissedilebilir yüzey gösterilmiştir. 1 numara bir direği, 2 numara bir çöp kutusunu, 3 numara sarı hissedilebilir yüzeyi göstermektedir. Görseli inceleyen Can şöyle demiştir:\n\nCan: \"Sarı yüzeyin üzerine konan çöp kutusu kimseye zarar vermez.\"\n\nAşağıdaki soruları cevaplayınız.",
            [("a", "Can'ın düşüncesi doğru mudur? Gerekçenizle açıklayınız.", "Hayır (2). Görme yetersizliği olan bireyler bu yüzeyi bastonla ve ayaklarıyla izleyerek yürür; yüzeyin üzerindeki çöp kutusu ve direk çarpmaya, düşmeye yol açabilir (4).", 6, "a"),
             ("b", "Bu yolun görme yetersizliği olan bireyler için güvenli hâle gelmesi için İKİ öneri yazınız.", "Her uygun öneri 3 puan: direği ve çöp kutusunu yüzeyin dışına taşımak, yüzeyin üzerine eşya ve araç bırakılmasını yasaklamak, çevredekileri yüzeyin üzerine eşya bırakmamaları için uyaran tabela ya da kampanya, yüzeyi düzenli olarak kontrol etmek.", 6, "c")],
            "orta", "K2", f"gorseller/{T}_02.svg", "resim", "Hissedilebilir yüzeylerin üzeri boş bırakılmalıdır.", "", cizim=cz("sahne", "Hissedilebilir yüzey (V02)")))

G[f"{T}_03"] = vv("V06", isaret={0: "1", 1: "2"})
S.append(OQ("Tabloda iki okuldaki erişilebilirlik düzenlemeleri gösterilmiştir. Satırlar yukarıdan aşağıya rampa, asansör, kabartma yazı, işitme desteği ve tekerlekli sandalyeye uygun tuvalet ile kapıları gösterir. ✓ düzenlemenin olduğunu, ✗ olmadığını belirtir.\n\nAşağıdaki soruları cevaplayınız.",
            [("a", "Hangi okulda daha çok erişilebilirlik düzenlemesi vardır? Sayılarını yazarak gösteriniz.", "1. okul (2): 3 düzenleme; 2. okul: 2 düzenleme (2).", 4, "b"),
             ("b", "İki okulda da bulunmayan düzenleme hangisidir?", "İşitme desteği (4).", 4, "b"),
             ("c", "2. okula tekerlekli sandalye kullanan bir öğrenci kaydolacaktır. Okulun öncelikle yapması gereken İKİ düzenlemeyi gerekçesiyle yazınız.", "Rampa (1) ve tekerlekli sandalyeye uygun tuvalet/geniş kapı (1); her biri için gerekçe 2 puan: rampa okula girişi, uygun tuvalet ve geniş kapılar okul içinde bağımsız hareketi sağlar. Sınıfların zemin katta olması gibi tekerlekli sandalye kullanımına yönelik başka uygun bir düzenleme de kabul edilir. Asansör zaten var; kabul edilmez.", 6, "c")],
            "orta", "K10", f"gorseller/{T}_03.svg", "tablo", "Eksikler belirlenerek öncelikli çözümler üretilir.", "", cizim=cz("tablo", "İki okul (V06)")))

G[f"{T}_04"] = vv("V12", bant={0: "1", 1: "2", 2: "3", 3: "4"})
S.append(OQ("Görseldeki simgeler, özel gereksinimli bireyler için fırsat eşitliğine yönelik bir proje hazırlamanın adımlarını sırasıyla göstermektedir. Adımlar karışık olarak şunlardır: fikri paylaşmak · sorunu fark etmek · yeni fikir üretmek · benzer girişimleri incelemek.\n\nAşağıdaki soruları cevaplayınız.",
            [("a", "Simgelerin gösterdiği DÖRT adımı, karışık verilen adımları simgelere göre sıralayarak yazınız.", "1 Sorunu fark etmek (2), 2 benzer girişimleri incelemek (2), 3 yeni fikir üretmek (2), 4 fikri paylaşmak (2).", 8, "b"),
             ("b", "Okulunuz için 3. adımda üretilebilecek bir fikir yazınız.", "Özel gereksinimli öğrencilere yönelik uygulanabilir bir fikir: kantine kabartma menü, okul zilinde ışıklı uyarı, sınıf kapılarının genişletilmesi, işaret dili kulübü (4). S7 kartlarındaki bir önerinin aynen yazılması 2 puan alır.", 4, "c")],
            "orta", "K7", f"gorseller/{T}_04.svg", "şema", "Fikir üretme süreci sorunu fark etmekle başlar.", "", cizim=cz("akış", "Proje adımları (V12)")))

G[f"{T}_05"] = tablo_svg(["Girişim", "Kimler yararlanır?", "Hangi fırsatı sağlar?"], [["Sesli kütüphane", "", ""], ["Alçak tabanlı otobüs", "", ""], ["İşaret dili tercümanlı haber", "", ""]], genis=[330, 270, 300], ust="Girişimler tablosu")
S.append(OQ("Aşağıdaki metni okuyunuz.\n\n\"Bazı şehirlerde görme yetersizliği olan bireylerin kitap okuyabilmesi için sesli kütüphaneler kurulmuştur. Şehir otobüslerinin pek çoğu, tekerlekli sandalye kullananların kolayca binebileceği alçak tabanlı araçlardan seçilmektedir. Bazı televizyon kanalları da işitme yetersizliği olan izleyiciler için haberlerde işaret dili tercümanına yer vermektedir.\"\n\nAşağıdaki soruyu cevaplayınız.",
            [("a", "Metindeki bilgilere göre tabloyu doldurunuz.", "Sesli kütüphane: görme yetersizliği olanlar (2), okuma / bilgiye ulaşma (2). Alçak tabanlı otobüs: tekerlekli sandalye kullananlar (2), ulaşım (2). İşaret dili tercümanlı haber: işitme yetersizliği olanlar (2), haber alma / bilgiye ulaşma (2).", 12, "b")],
            "kolay", "K3", f"gorseller/{T}_05.svg", "tablo", "Benzer girişimler kimlere ve hangi alanda fırsat sağladıklarına göre incelenir.", "", cizim=cz("tablo", "Girişimler", "kod (svg)")))

S.append(OQ("Öğretmen \"Fırsat eşitliği nedir?\" diye sormuştur. İki öğrencinin cevabı şöyledir:\n\nAli: \"Fırsat eşitliği herkese tamamen aynı şeyi vermektir.\"\nEce: \"Fırsat eşitliği herkesin, ihtiyacına göre destek alarak haklardan eşit biçimde yararlanabilmesidir.\"\n\nAşağıdaki soruları cevaplayınız.",
            [("a", "Hangi öğrencinin cevabı doğrudur?", "Ece (4).", 4, "a"),
             ("b", "Seçiminizi bir örnekle açıklayınız.", "Gerekçe (4): ihtiyaçlar farklı olduğu için herkese aynı şeyi vermek her zaman eşit fırsat sağlamaz. Örnek (4): az gören öğrenciye büyük puntolu sınav kâğıdı verilmesi, tekerlekli sandalye kullanan öğrenci için rampa yapılması.", 8, "a")],
            "orta", "K13", None, "metin", "Fırsat eşitliği ihtiyaca göre destek gerektirebilir.", ""))

G[f"{T}_07"] = kartlar([("Öneri 1", "Okul tiyatrosuna işaret dili tercümanı getirilmesi", {}), ("Öneri 2", "Kantine kabartma yazılı menü konması", {}), ("Öneri 3", "Okul bahçesine rampa yapılması", {})], sutun=1, baslik="Okul meclisine gelen öneriler")
S.append(OQ("Kartlarda okul meclisine gelen üç öneri verilmiştir. Okula yakında tekerlekli sandalye kullanan bir öğrenci kaydolacaktır.\n\nAşağıdaki soruları cevaplayınız.",
            [("a", "Okul meclisi önce hangi öneriyi uygulamalıdır? Seçiminizi gerekçelendiriniz.\nSeçimim: ______  Gerekçem: ______", "Öneri 3 (2). Tekerlekli sandalye kullanan öğrencinin okul bahçesine ve binaya ulaşabilmesi için rampa gereklidir (4).", 6, "c"),
             ("b", "Diğer iki öneriden birinin hangi öğrencilere yarar sağlayacağını yazınız.", "Öneri 1: işitme yetersizliği olan öğrenciler (4) ya da Öneri 2: görme yetersizliği olan öğrenciler (4).", 4, "a")],
            "orta", "K4", f"gorseller/{T}_07.svg", "kart", "Öneriler ihtiyaca göre önceliklendirilir.", "", cizim=cz("kartlar", "Öneriler", "kod (svg)")))

S.append(OQ("Aşağıda bir fikir üretme örneği model olarak verilmiştir.\n\nModel: Sorun: Okul kütüphanesinde kabartma yazılı kitap yok. · İncelediğim benzer girişim: Bir ilçe kütüphanesindeki sesli kitap bölümü · Fikrim: Okul kütüphanesinde sesli ve kabartma yazılı kitap köşesi kurulması\n\nAşağıdaki soruyu cevaplayınız.",
            [("a", "Siz de modele uygun olarak okulunuzda ya da mahallenizde fark ettiğiniz İKİ farklı sorun için \"Sorun · İncelediğim benzer girişim · Fikrim\" yazınız. Modeldeki sorunu kullanmayınız.", "Her şema 8 puan: özel gereksinimli bireylerle ilgili gerçekçi bir sorun (2), soruna uygun benzer bir girişim (3), sorunu çözen uygulanabilir bir fikir (3). Örnek: Sorun: Okul zili yalnızca sesli · Benzer girişim: Işıklı kapı zilleri · Fikrim: Okul ziline ışıklı uyarı eklenmesi. Modeldeki sorunu kullanan şema puan almaz. Setteki diğer maddelerde geçen girişimler (S5 vb.) de benzer girişim olarak kabul edilir; girişim soruna uygun değilse o bölüm 1 puan alır.", 16, "c")],
            "zor", "K18", None, "metin", "Benzer girişimler incelenerek yeni fikirler üretilir.", ""))

yaz_set(KAZ, T, BAS + "OYSS 1", OC, S, G, oyss=True)
