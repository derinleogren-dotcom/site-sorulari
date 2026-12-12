from s6_1_3_ortak import *
G = {}; S = []; T = "O1"

G[f"{T}_01"] = vv("V02")
S.append(OQ("Görselde bir şehrin ana caddesinde yaşanan bir sorun gösterilmiştir.\n\nAşağıdaki soruları cevaplayınız.",
            [("a", "Görselde sorunu gösteren İKİ ögeyi daire içine alınız ve görselde hangi sorunun yaşandığını yazınız.", "Art arda dizilmiş otobüs ve kamyonlar; araçlardan yayılan gürültü çizgileri (2 + 2). Sorun: trafik sıkışıklığı ve gürültü (2).", 6, "a"),
             ("b", "Bu sorunun caddede yaşayan ya da çalışan insanları nasıl etkileyebileceğini İKİ örnekle yazınız.", "Örnek: yolda zaman kaybı, işe ya da okula geç kalma, gürültü nedeniyle dinlenememe, egzoz gazından hava kirliliği, stres. Her örnek 3 puan.", 6, "a")],
            "kolay", "K15", f"gorseller/{T}_01.svg", "resim", "Toplumsal sorunlar çevre gözlemlenerek fark edilir.", "", cizim=cz("sahne", "Trafik sıkışıklığı (V02)")))

G[f"{T}_02"] = vv("V05", bant={0: "", 1: "", 2: "", 3: "", 4: ""})
S.append(OQ("Okul gazetesinde şu haber yer almıştır:\n\n\"Okulumuzun önünde her sabah trafik sıkışıklığı yaşanıyor. Velilerin çoğu çocuklarını otomobille getiriyor. Bütün servisler aynı saatte okula geliyor. Okulun önündeki yol dar olduğu için iki araç yan yana geçemiyor. Bazı sürücüler de çocuklarını bırakırken araçlarını yolun ortasında durduruyor.\"\n\nAşağıdaki soruları cevaplayınız.",
            [("a", "Görseldeki balık kılçığı şemasında sağdaki baş kısmının yanındaki boşluğa sorunu, dört kutusuna haberde verilen dört nedeni yazınız.", "Baş: okul önünde trafik sıkışıklığı (2). Nedenler: velilerin otomobil kullanması, servislerin aynı saatte gelmesi, yolun dar olması, sürücülerin yolun ortasında durması. Her neden 2 puan.", 10, "b"),
             ("b", "Haberde yazmayan, bu soruna yol açabilecek bir neden daha yazınız.", "Örnek: okula yürüyerek ya da bisikletle gelmek için güvenli yol olmaması, toplu taşıma seferlerinin az olması. Uygun neden 2 puan.", 2, "b")],
            "orta", "K3", f"gorseller/{T}_02.svg", "şema", "Bir sorunun birden çok nedeni olabilir; nedenler şemaya aktarılarak düzenlenebilir.", "", cizim=cz("balık kılçığı", "Boş şema (V05)")))

G[f"{T}_03"] = tablo_svg(["İfade", "Neden mi, sonuç mu?"], [["Derelere fabrika atıklarının bırakılması", "Sonuç"], ["Dere kenarında kötü koku oluşması", "Sonuç"], ["Derede balıkların ölmesi", "Neden"], ["Atık arıtma tesisinin olmaması", "Neden"]], genis=[620, 380], ust="Elif'in tablosu: Dere kirliliği")
S.append(OQ("Elif dere kirliliği sorunuyla ilgili ifadeleri \"neden\" ve \"sonuç\" olarak bir tabloya yazmıştır. Öğretmeni tabloda İKİ hata olduğunu söylemiştir.\n\nAşağıdaki soruları cevaplayınız.",
            [("a", "Hatalı iki satırı belirleyiniz ve doğrusunu yazınız.", "Fabrika atıklarının bırakılması – neden; balıkların ölmesi – sonuç. Her satır için hatayı bulma 2, düzeltme 2 puan.", 8, "b"),
             ("b", "Düzelttiğiniz tabloya göre nedenlerden birine yönelik bir çözüm önerisi yazınız.", "Örnek: fabrikalara arıtma tesisi kurma zorunluluğu getirilmesi, atık bırakanlara ceza verilmesi, derenin düzenli denetlenmesi. Nedenle ilişkili öneri 4 puan.", 4, "c")],
            "orta", "K1", f"gorseller/{T}_03.svg", "tablo", "Sorunun nedenleri ile sonuçları ayırt edilirse nedene yönelik çözüm üretilebilir.", "", cizim=cz("tablo", "Hatalı neden-sonuç tablosu", "kod (svg)")))

S.append(OQ("Kaan şöyle demiştir:\n\n\"Bir sorunun yalnızca bir nedeni olur. O nedeni bulduktan sonra başka insanların görüşlerini dinlemeye gerek yoktur.\"\n\nAşağıdaki soruları cevaplayınız.",
            [("a", "Kaan'ın görüşü doğru mudur? Gerekçesiyle açıklayınız.", "Doğru değildir (2). Toplumsal sorunların çoğu zaman birden çok nedeni vardır; farklı kişiler sorunun farklı yönlerini görebilir (4).", 6, "b"),
             ("b", "Bir toplumsal sorun seçiniz ve bu sorunun İKİ farklı nedenini, bu nedenleri ileri sürebilecek kişilerle birlikte yazınız.", "Örnek: okulda israf – öğrenci: porsiyonlar büyük; aşçı: öğrenciler yemeği beğenmiyor. Her neden-kişi çifti 3 puan.", 6, "b")],
            "kolay", "K2", None, "metin", "Farklı bakış açıları sorunun farklı nedenlerini görmeyi sağlar.", ""))

G[f"{T}_05"] = vv("V10")
S.append(OQ("Bir okulda çevre sorunları için hazırlanan dört öneri oylanmıştır. Görseldeki çetele tablosunda satırlar yukarıdan aşağıya geri dönüşüm, bisikletle gelme, toplu taşıma kullanma ve ağaç dikme önerilerini göstermektedir. Okulun kuralı şudur: \"Bir öneri, kullanılan oyların yarısından fazlasını alırsa kabul edilir. Hiçbir öneri bunu başaramazsa en çok oy alan iki öneri yeniden oylanır.\"\n\nAşağıdaki soruları cevaplayınız.",
            [("a", "Her önerinin aldığı oy sayısını ve toplam oy sayısını yazınız.", "Geri dönüşüm 12, bisiklet 7, toplu taşıma 9, ağaç dikme 4 (her biri 1); toplam 32 (2).", 6, "ç"),
             ("b", "Kurala göre hangi önerinin kabul edildiğini ya da ne yapılması gerektiğini gerekçesiyle açıklayınız.", "32'nin yarısı 16'dır; hiçbir öneri 16'dan fazla oy almamıştır (2). Bu yüzden en çok oy alan geri dönüşüm (12) ve toplu taşıma (9) yeniden oylanmalıdır (2).", 4, "ç"),
             ("c", "Kurala göre bir sonraki aşamaya kalan önerilerden birini seçiniz ve onu savunan bir gerekçe yazınız.", "Geri dönüşüm ya da toplu taşıma seçilmelidir. Örnek: geri dönüşüm çöpleri azaltır ve atıkları yeniden kullanır; toplu taşıma okul önündeki trafiği ve hava kirliliğini azaltır. Somut gerekçe 4 puan; gerekçesiz istek 0; elenen bir öneri seçilirse en çok 2.", 4, "d")],
            "orta", "K10", f"gorseller/{T}_05.svg", "tablo", "Ortak kararlar önceden belirlenen kurallara göre alınır.", "", cizim=cz("çetele", "Oylama çetelesi (V10)")))

G[f"{T}_06"] = kartlar([("1", "Okul bahçesinde çöp kutusu yok.", {}), ("2", "Öğrenciler ambalajları yere atıyor.", {}), ("3", "Bahçeye renkli geri dönüşüm kutuları konsun.", {}), ("4", "Bahçe çok kirli görünüyor.", {}), ("5", "Sınıflarda çevre bilinci etkinliği yapılsın.", {}), ("6", "Temizlik görevlisi sayısı az.", {})], sutun=3, numara=False, baslik="Meclis notları")
S.append(OQ("Görselde okul meclisinde bahçedeki kirlilik için alınan notlar verilmiştir.\n\nKural: Sorunun kendisini anlatan karta S, sorunun nedenini anlatan karta N, çözüm önerisi olan karta Ç yazılır.\n\nAşağıdaki soruları cevaplayınız.",
            [("a", "Kurala göre her kartı kodlayınız.", "1 N, 2 N, 3 Ç, 4 S, 5 Ç, 6 N. Her doğru kod 1 puan. 1. kartı S kodlayıp çöp kutusu olmamasının kirliliğe yol açtığını açıklayan öğrenciye de puan verilir.", 6, "a"),
             ("b", "N ile kodladığınız nedenlerden hangisine kartlarda hiçbir çözüm önerilmediğini yazınız ve bu neden için bir çözüm öneriniz.", "Temizlik görevlisi sayısının az olması (6) (2); örnek öneri: okul-aile birliği desteğiyle görevli sayısının artırılması ya da sınıfların sırayla bahçe nöbeti tutması (4).", 6, "c")],
            "orta", "K9", f"gorseller/{T}_06.svg", "kart", "Sorun, neden ve çözüm ayırt edilerek her nedene çözüm aranır.", "", cizim=cz("kartlar", "Meclis notları", "kod (svg)")))

S.append(OQ("Aşağıdaki sorunlardan birini seçiniz:\n\nOkul kantininde ekmek israfı · Mahallede sahipsiz hayvanlar · Okul önünde trafik · Parkta oyun alanı eksikliği\n\nAşağıdaki soruyu cevaplayınız.",
            [("a", "Seçtiğim sorun: ________\nBu sorunun bir nedeni: ________\nÖnerim: ________\nÖnerimin maliyeti ve ne kadar sürede uygulanabileceği hakkındaki tahminim: ________\nÖnerimi savunurken kullanacağım İKİ gerekçe: ________", "Seçim puanlanmaz. Soruna uygun neden (2); nedene yönelik öneri (4); maliyet ve süre tahmini (2); iki somut gerekçe (3 + 3). \"Ben öyle istiyorum\" türü ifadeler gerekçe sayılmaz.", 14, "d")],
            "orta", "K4", None, "metin", "Uygulanabilir bir öneri maliyet ve süre bakımından da düşünülür ve gerekçelerle savunulur.", ""))

S.append(OQ("Aras'ın muhtarlığa yazdığı öneri mektubu aşağıda verilmiştir:\n\n\"Sayın Muhtar, Mahallemizin parkında çöp kutusu olmadığı için çöpler yere atılıyor. Bu durum kötü kokuya yol açıyor ve çocuklar parkta oynayamıyor. Parka üç çöp kutusu konmasını öneriyorum. Böylece park temiz kalır ve herkes parktan yararlanabilir. Saygılarımla, Aras\"\n\nAşağıdaki soruyu cevaplayınız.",
            [("a", "Siz de okulunuzda ya da mahallenizde fark ettiğiniz bir sorun için aynı düzende bir öneri mektubu yazınız. Mektubunuzda sorun, sonucu, öneriniz ve önerinizin yararı yer almalıdır.", "Sorun (3), sorunun sonucu (3), soruna yönelik öneri (3), önerinin yararı (gerekçe) (3).", 12, "c")],
            "zor", "K18", None, "metin", "Öneriler ilgili kurumlara düzenli ve gerekçeli biçimde iletilir.", ""))

yaz_set(KAZ, T, BAS + "OYSS 1", OC, S, G, oyss=True)
