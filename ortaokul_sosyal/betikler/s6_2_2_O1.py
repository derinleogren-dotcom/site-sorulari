from s6_2_2_ortak import *
G = {}; S = []; T = "O1"

G[f"{T}_01"] = vv("V02", bant={0: "Alçak", 1: "Orta yükselti", 2: "Yüksek"})
S.append(OQ("Haritada Türkiye'nin yükselti basamakları renklerle gösterilmiştir.\n\nAşağıdaki soruları cevaplayınız.",
            [("a", "Haritayı inceleyerek alçak, orta yükseltili ve yüksek alanların Türkiye'nin genel olarak hangi kesimlerinde bulunduğunu yazınız.", "Alçak: batı (Ege ve Marmara) ve kıyıların büyük bölümü; haritaya dayanarak güneydoğuyu da yazan öğrenciye tam puan (2). Orta yükselti: İç Anadolu (2). Yüksek: Doğu Anadolu (2).", 6, "a"),
             ("b", "Doğu Anadolu'da yükseltinin fazla olmasının bu bölgenin iklimine ve nüfusuna birer etkisini yazınız.", "İklim: kışlar uzun, soğuk ve karlı geçer; kar yerde uzun süre kalır (4). Nüfus: sert iklim ve engebeli arazi nedeniyle nüfus seyrektir (4).", 8, "b")],
            "orta", "K5", f"gorseller/{T}_01.svg", "harita", "Yükselti iklimi, iklim de nüfus dağılışını etkiler.", "", cizim=cz("harita", "Yükselti basamakları (V02)")))

G[f"{T}_02"] = vv("V08")
S.append(OQ("Görselde yağışlı bir günde bir köyün yanındaki yamaçta meydana gelen bir doğal afet gösterilmiştir.\n\nAşağıdaki soruları cevaplayınız.",
            [("a", "Görselde bu afetin oluşmasına yol açan İKİ doğal etkeni daire içine alınız ve adlarını yazınız. Afetin adını da yazınız.", "Yağmur bulutu / bol yağış (2) ve eğimli yamaç (2) işaretlenir; gevşek toprak gibi eşdeğer doğal etkenler de kabul. Afet: heyelan (toprak kayması) (2).", 6, "a"),
             ("b", "Bu köyde yaşayanların benzer bir afetten korunmak için alabileceği İKİ önlemi yazınız.", "Örnek: evleri eğimli yamaçlardan uzağa, sağlam zemine kurmak; yamaçlara ağaç dikmek; yamaçtaki ağaçları kesmemek; istinat duvarı yapmak. Her önlem 3 puan.", 6, "b")],
            "orta", "K15", f"gorseller/{T}_02.svg", "resim", "Yerleşme yeri seçilirken doğal afet riskleri dikkate alınır.", "", cizim=cz("sahne", "Heyelan (V08)")))

G[f"{T}_03"] = tablo_svg(["No", "Ürün", "Yetiştiği yer", "Selin'in yazdığı neden"], [["1", "Çay", "Doğu Karadeniz", "Her mevsim bol yağış"], ["2", "Turunçgil", "İç Anadolu", "Yazların kurak geçmesi"], ["3", "Buğday", "Konya Ovası", "Düz arazi ve az yağış"], ["4", "Fındık", "Akdeniz kıyıları", "Yazların sıcak ve kurak geçmesi"]], genis=[80, 200, 300, 420], ust="Selin'in tablosu")
S.append(OQ("Selin bazı tarım ürünlerini, yetiştikleri yerleri ve bu yerlerde yetişme nedenlerini bir tabloya yazmıştır. Öğretmeni tablonun İKİ satırında hata olduğunu söylemiştir.\n\nAşağıdaki soruları cevaplayınız.",
            [("a", "Hatalı iki satırı belirleyiniz ve her birinde ürünün yetiştiği yeri ve nedenini doğru olarak yazınız.", "2. satır: turunçgil Akdeniz kıyılarında yetişir; nedeni kışların ılık geçmesidir. 4. satır: fındık Karadeniz kıyılarında yetişir; nedeni her mevsim yağışlı iklimdir. Her satır için hatayı bulma 1, doğru yer 1,5, doğru neden 1,5 puan.", 8, "b"),
             ("b", "Tablodaki doğru satırlardan birini seçiniz ve doğal koşul ile tarım ürünü arasındaki ilişkiyi bir cümleyle açıklayınız.", "Örnek: Doğu Karadeniz'de her mevsim bol yağış görüldüğü için bol su isteyen çay burada yetişir (4).", 4, "b")],
            "orta", "K1", f"gorseller/{T}_03.svg", "tablo", "Tarım ürünlerinin dağılışı iklim ve yer şekillerine bağlıdır.", "", cizim=cz("tablo", "Hatalı ürün tablosu", "kod (svg)")))

G[f"{T}_04"] = vv("V11", bant=V11B, kutu=[(1350, 232, 220, 50, "Şehir", True, 38), (1350, 502, 220, 50, "Köy", True, 38)])
S.append(OQ("Grafikte Türkiye'de şehirlerde ve köylerde yaşayanların toplam nüfus içindeki yaklaşık oranları gösterilmiştir.\n\nAli: \"Şehirlerde yaşayanların oranı 1950'den 2023'e kadar artmıştır.\"\nEce: \"Köylerde yaşayanların oranı 2000'den sonra artmıştır.\"\n\nAşağıdaki soruları cevaplayınız.",
            [("a", "Grafik hangi öğrencinin yorumunu destekler? Grafikteki değerleri kullanarak açıklayınız.", "Ali'nin yorumunu destekler (2). Şehir oranı 1950'de yaklaşık %25, 2000'de %65, 2023'te %93'tür (2). Köy oranı 2000'de yaklaşık %35'ten 2023'te %7'ye düşmüştür; Ece'nin yorumu yanlıştır (2).", 6, "a"),
             ("b", "Köylerden şehirlere göçün şehirlerde yol açabileceği İKİ sorunu yazınız.", "Örnek: konut sıkıntısı, trafik yoğunluğu, altyapı yetersizliği, işsizlik, çevre kirliliği, okul ve hastanelerin kalabalıklaşması. Her sorun 3 puan.", 6, "b")],
            "orta", "K13", f"gorseller/{T}_04.svg", "grafik", "Göç, şehir ve köy nüfusunu değiştirir.", "", cizim=cz("yığılmış sütun", "Şehir-köy nüfusu (V11)")))

S.append(OQ("Doğal çevre özellikleri insanların yaşamını, yaptığı işleri ve yapılarını etkiler.\n\nAşağıdaki soruyu cevaplayınız.",
            [("a", "Doğal çevrenin beşerî çevreyi etkilediği ÜÇ örnek yazınız. Her örnekte doğal özelliği ve onun beşerî çevreye etkisini belirtiniz.", "Örnek: bol yağış → çay tarımı; ormanların genişliği → ahşap evler; düz ova → toplu yerleşme ve tahıl tarımı; kıyı → liman ve balıkçılık; yükselti → seyrek nüfus. Her örnek: doğal özellik 2, doğru etki 2.", 12, "b")],
            "orta", "K7", None, "metin", "Doğal çevre beşerî çevreyi etkiler.", ""))

G[f"{T}_06"] = vv("V12")
S.append(OQ("Görselde yaz aylarında dağlık bir yerdeki otlakta kurulan çadır, çoban ve hayvanlar gösterilmiştir. Bu etkinliğe yaylacılık denir.\n\nAşağıdaki soruları cevaplayınız.",
            [("a", "Görselde yaylacılıkla ilgili İKİ ögeyi daire içine alınız ve adlarını yazınız.", "Örnek: çadır (geçici barınak), çoban, koyunlar, inek, gür otlak. Her doğru öge 2 puan.", 4, "a"),
             ("b", "Yaylacılığın nedenini ve sonucunu gösteren dört kutulu bir akış şeması çiziniz. İlk kutuya bir doğal çevre özelliği, son kutuya bir ekonomik sonuç yazınız.", "Örnek: Yüksek dağlar → Yazın serin hava ve gür otlaklar → Hayvanların yaylaya çıkarılması → Süt, peynir, et üretimi. Dört kutu (2), ilk kutuda doğal özellik (2), son kutuda ekonomik sonuç (2), kutuların neden-sonuç sırasına uygun olması (4).", 10, "b")],
            "orta", "K14", f"gorseller/{T}_06.svg", "resim", "Yaylacılık yükselti ve iklimle ilişkili bir ekonomik faaliyettir.", "", cizim=cz("sahne", "Yayla (V12)")))

G[f"{T}_07"] = kartlar([("1", "Karlı yerlerde çatıların dik yapılması", {}), ("2", "Bataklıkların kurutulması", {}), ("3", "Ormanlık yerlerde ahşap ev yapılması", {}), ("4", "Dağların delinerek tünel açılması", {}), ("5", "Kıyıda yaşayanların balıkçılıkla geçinmesi", {}), ("6", "Akarsuyun önüne baraj yapılması", {})], sutun=3, numara=False, baslik="İnsan ve doğal çevre")
S.append(OQ("Görseldeki kartlarda insan ile doğal çevre arasındaki ilişkiye örnekler verilmiştir.\n\nKural: Doğal çevrenin insanların yaşamını etkilediği karta D, insanların doğal çevreyi değiştirdiği karta İ yazılır.\n\nAşağıdaki soruları cevaplayınız.",
            [("a", "Kurala göre her kartı kodlayınız.", "1 D, 2 İ, 3 D, 4 İ, 5 D, 6 İ. Her doğru kod 1 puan.", 6, "b"),
             ("b", "İ ile kodladığınız kartlardan birini seçiniz. Bu değişikliğin insanlar için bir olumlu, doğal çevre için bir olumsuz sonucunu yazınız.", "Örnek: baraj – olumlu: elektrik ve sulama suyu sağlar (3); olumsuz: tarım alanları ve yaşam alanları su altında kalır, akarsudaki canlılar etkilenir (3).", 6, "b")],
            "orta", "K9", f"gorseller/{T}_07.svg", "kart", "İnsan doğal çevreden etkilenir ve doğal çevreyi değiştirir.", "", cizim=cz("kartlar", "İnsan-doğal çevre", "kod (svg)")))

S.append(OQ("Bir aile yeni bir ev yapmak için iki köyden birini seçecektir. Bu ailenin yerinde siz olsaydınız hangi köyü seçerdiniz? İki köyden istediğinizi seçebilirsiniz.\n\nK köyü: Akarsu kenarında, düz ve verimli bir arazide kuruludur. Yoğun yağışlarda akarsu zaman zaman taşmaktadır.\nL köyü: Ağaçlarla kaplı, eğimi az bir yamaçta, sağlam zeminde kuruludur. Tarım yapılabilecek düz alan azdır.\n\nAşağıdaki soruyu cevaplayınız.",
            [("a", "Seçtiğim köy: ________\nSeçimimi destekleyen İKİ doğal özellik: ________\nSeçtiğim köydeki bir risk ve bu risk için alınabilecek önlem: ________", "Seçim puanlanmaz. Seçimi destekleyen iki doğal özellik (3 + 3). Risk (2) ve uygun önlem (4). Örnek K: düz ve verimli arazi, suya yakınlık; risk sel, önlem evleri dere yatağından uzağa ve yüksek zemine yapmak. Örnek L: sağlam zemin, sel tehlikesinin az olması; risk yamaçta heyelan, önlem ağaçları kesmemek ya da istinat duvarı yapmak (tarım alanının az olması ve buna önlem olarak hayvancılık da kabul). Konu dışı gerekçe 0.", 12, "b")],
            "orta", "K4", None, "metin", "Yerleşme yeri seçiminde doğal özellikler ve riskler birlikte düşünülür.", ""))

yaz_set(KAZ, T, BAS + "OYSS 1", OC, S, G, oyss=True)
