from s7_1_1_ortak import *
G = {}; S = []; T = "O2"

G[f"{T}_01"] = vv("V03", isaret=N(6), bant={0: "Mektup", 1: "Akıllı telefon", 2: "Radyo", 3: "Gazete", 4: "Televizyon", 5: "Telgraf"})
S.append(OQ("Görselde bazı iletişim araçları numaralı kartlarda verilmiştir. Tek yönlü iletişim araçlarında mesaj alıcıya ulaşır; ancak alıcı aynı araçla göndericiye cevap veremez.\n\nAşağıdaki soruları cevaplayınız.",
            [("a", "Görseldeki tek yönlü iletişim araçlarının numaralarını ve adlarını yazınız.", "3 Radyo (2), 4 Gazete (2), 5 Televizyon (2). Yanlış bir araç eklenirse 2 puan düşülür.", 6, "a"),
             ("b", "Telgraf ile akıllı telefonu, mesajın ulaşma hızı ve iletilebilen mesaj türü bakımından karşılaştırınız.", "Hız: telgrafla mesaj aracılarla ve daha geç ulaşır, akıllı telefonla anında ulaşır (3). \"Telgraf da hızlıydı ama telefon anında iletir\" biçimindeki cevap da tam puan alır. Tür: telgrafla yalnızca kısa yazılı mesaj gönderilir; akıllı telefonla ses, görüntü, yazı ve video gönderilebilir (3).", 6, "c")],
            "orta", "K15", f"gorseller/{T}_01.svg", "kart", "İletişim araçları zamanla gelişmiş ve çeşitlenmiştir.", "", cizim=cz("kartlar", "İletişim araçları (V03)")))

G[f"{T}_02"] = v07("Ne dedin? Duyamadım!")
S.append(OQ("Görselde Ali ile Can, yanlarından geçen bir kamyonun yanında konuşmaya çalışmaktadır. Bu görselle ilgili iki öğrencinin yorumu şöyledir:\n\nSelim: \"Gürültü yalnızca sokakta iletişimi engeller.\"\nAsya: \"Gürültü pek çok ortamda iletişimi engelleyebilir.\"\n\nAşağıdaki soruları cevaplayınız.",
            [("a", "Hangi öğrencinin yorumu doğrudur?", "Asya (4).", 4, "d"),
             ("b", "Seçiminizi, sokak dışındaki İKİ farklı ortamdan örnek vererek açıklayınız.", "Her uygun örnek 4 puan: kalabalık ve gürültülü bir sınıfta öğretmeni duyamamak, televizyonun sesi açıkken evde konuşulanı anlayamamak, maç sırasında stadyumda arkadaşını duyamamak, tamirat sesi varken telefonda konuşamamak.", 8, "d")],
            "orta", "K13", f"gorseller/{T}_02.svg", "resim", "Gürültü fiziksel bir iletişim engelidir.", "", cizim=cz("sahne", "Gürültülü sokak (V07)")))

G[f"{T}_03"] = v09(isaret=N(4))
S.append(OQ("Görselde bir okul kulübünün ilk toplantısı gösterilmiştir. Öğretmen, toplantının verimli geçmesi için öğrencilerden toplantı kuralları belirlemelerini istemiştir.\n\nAşağıdaki soruları cevaplayınız.",
            [("a", "Bu toplantı için ÜÇ kural yazınız.", "Her uygun kural 3 puan: söz almak için el kaldırmak, konuşanın sözünü kesmemek, sırayla konuşmak, farklı görüşlere saygı göstermek, kısa ve konuyla ilgili konuşmak, alınan kararları not etmek.", 9, "d"),
             ("b", "Yazdığınız kurallardan birinin iletişime katkısını açıklayınız.", "Seçilen kurala uygun açıklama: \"Söz kesilmezse herkes düşüncesini sonuna kadar anlatabilir, birbirimizi daha iyi anlarız.\" (3).", 3, "d")],
            "kolay", "K7", f"gorseller/{T}_03.svg", "resim", "Kurallar toplantılarda düzenli ve saygılı iletişim sağlar.", "", cizim=cz("sahne", "Kulüp toplantısı (V09)")))

G[f"{T}_04"] = v10({0: "1. Uzlaş", 1: "2. Dinle, anlat", 2: "3. Çözüm öner", 3: "4. Sakinleş"})
S.append(OQ("Bir öğrenci, anlaşmazlık çözme adımlarını simgelerle göstermiş ve her simgenin altına adımın adını yazmıştır. Ancak iki adımın adı yer değiştirmiştir.\n\nAşağıdaki soruları cevaplayınız.",
            [("a", "Yer değiştirmesi gereken iki adımı yazınız ve doğru sıralamayı gerekçelendiriniz.", "\"Uzlaş\" ile \"Sakinleş\" yer değiştirmelidir (3). Anlaşmazlıkta önce sakinleşilir, en son uzlaşılır; kum saati beklemeyi, onay işareti anlaşmayı gösterir (3).", 6, "d"),
             ("b", "İki arkadaş aynı kitabı okumak istediği için tartışmaktadır. \"Çözüm öner\" adımında söylenebilecek bir cümle yazınız.", "Çözüm içeren bir cümle: \"Kitabı önce sen bir hafta oku, sonra ben okuyayım, olur mu?\" (6). Çözüm içermeyen ya da suçlayıcı cümle puan almaz.", 6, "d")],
            "orta", "K1", f"gorseller/{T}_04.svg", "şema", "Anlaşmazlıklar belli adımlarla barışçıl biçimde çözülür.", "", cizim=cz("akış", "Anlaşmazlık çözme (V10)")))

G[f"{T}_05"] = sutun_grafik("Bir ailenin günlük iletişim süreleri", ["Telefon", "Televizyon", "Yüz yüze sohbet", "Radyo", "Gazete"], [120, 90, 70, 15, 10], eksen="Süre (dakika)", ymax=140, adim=20, deger_yaz=True)
S.append(OQ("Grafikte bir ailenin bir günde farklı iletişim yollarına ayırdığı süreler gösterilmiştir.\n\nAşağıdaki soruları cevaplayınız.",
            [("a", "En çok ve en az süre ayrılan iletişim yollarını yazınız.", "En çok: telefon (2); en az: gazete (2).", 4, "c"),
             ("b", "Telefon ve televizyona ayrılan toplam süre, yüz yüze sohbete ayrılan sürenin kaç katıdır? İşleminizi gösteriniz.", "120 + 90 = 210 (2); 210 : 70 = 3 kat (2).", 4, "c"),
             ("c", "Grafikten yola çıkarak bu ailenin aile içi iletişimini güçlendirmek için bir öneri yazınız ve gerekçesini açıklayınız.", "Öneri (3): yüz yüze sohbet süresini artırmak, yemekte ekranları kapatmak. Gerekçe (3): ekran süresi yüz yüze sohbetin üç katıdır; birlikte konuşmak aile bağlarını güçlendirir.", 6, "d")],
            "orta", "K10", f"gorseller/{T}_05.svg", "grafik", "Grafik verilerinden yararlanarak öneri geliştirilir.", "", cizim=cz("sütun grafik", "İletişim süreleri", "kod (svg)")))

G[f"{T}_06"] = kartlar([("DUYURU", "Kütüphane Haftası etkinliği 25 Mart Salı günü saat 10.00'da konferans salonunda yapılacaktır. Katılmak isteyen öğrencilerin 20 Mart'a kadar sınıf öğretmenine adını yazdırması gerekmektedir. — Okul Müdürlüğü (Okul panosuna asılmıştır.)", {})], sutun=1, numara=False, baslik="Okul panosundaki duyuru")
S.append(OQ("Görselde okul panosuna asılan bir duyuru verilmiştir.\n\nAşağıdaki soruları cevaplayınız.",
            [("a", "Bu duyurudaki iletişimin göndericisini, alıcısını ve kanalını yazınız.", "Gönderici: Okul Müdürlüğü (2). Alıcı: öğrenciler (2). Kanal: okul panosu / yazılı duyuru (2). Alıcı için \"okuldaki öğrenciler\", \"etkinliğe katılmak isteyenler\" cevapları da kabul edilir.", 6, "c"),
             ("b", "Etkinliğe katılmak isteyen bir öğrenci en geç hangi tarihe kadar, kime adını yazdırmalıdır?", "20 Mart'a kadar (2), sınıf öğretmenine (2).", 4, "c")],
            "kolay", "K8", f"gorseller/{T}_06.svg", "belge", "Yazılı belgelerdeki bilgiler dikkatle okunur.", "", cizim=cz("belge", "Okul duyurusu", "kod (svg)")))

S.append(OQ("Öğretmen, iletişimin hangi yollarla kurulabileceğini sormuştur. Ece şöyle cevap vermiştir:\n\nEce: \"İletişim yalnızca konuşarak kurulur.\"\n\nAşağıdaki soruları cevaplayınız.",
            [("a", "Ece'nin cevabı doğru mudur? Gerekçenizle açıklayınız.", "Hayır (2). İletişim konuşmanın yanında yazı, jest, mimik, beden dili ve işaret diliyle de kurulabilir (4).", 6, "a"),
             ("b", "Konuşma kullanılmadan kurulan İKİ iletişim örneği yazınız.", "Her uygun örnek 3 puan: el sallayarak selam vermek, başını sallayarak onaylamak, mektup yazmak, işaret diliyle anlaşmak, gülümsemek, trafik polisinin el işaretleri.", 6, "a")],
            "orta", "K2", None, "metin", "İletişim sözlü, yazılı ve sözsüz yollarla kurulur.", ""))

S.append(OQ("Aşağıda bir öğrencinin araştırma planı model olarak verilmiştir.\n\nModel: Merak ettiğim konu: Dedemin çocukluğunda insanların haberleşmesi · Sorum: Telefon yokken uzaktaki yakınlara nasıl haber gönderilirdi? · Kaynağım: Dedemle görüşme, kütüphanedeki kitaplar · Doğrulama yolum: Dedemin anlattıklarını kitaplardaki bilgilerle karşılaştırmak\n\nAşağıdaki soruyu cevaplayınız.",
            [("a", "Siz de modele uygun olarak kendi merak ettiğiniz bir konu için \"Merak ettiğim konu · Sorum · Kaynağım · Doğrulama yolum\" yazınız. Modeldeki konuyu kullanmayınız.", "Her bölüm 4 puan: açık ve sınırlı bir konu (4), konuyla ilgili ve araştırılabilir bir soru (4), konuya uygun en az bir güvenilir kaynak (4), bilginin doğruluğunu kontrol eden uygun bir yol: başka bir kaynakla karşılaştırmak, yazar ve tarihe bakmak, uzmana sormak (4). Modeldeki konuyu kullanan plan puan almaz.", 16, "b")],
            "zor", "K18", None, "metin", "Araştırma merak, soru, bilgi toplama ve doğrulama basamaklarıyla yapılır.", ""))

yaz_set(KAZ, T, BAS + "OYSS 2", OC, S, G, oyss=True)
