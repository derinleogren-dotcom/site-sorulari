from s6_2_2_ortak import *
G = {}; S = []; T = "O3"

G[f"{T}_01"] = vv("V07", isaret=N(4))
S.append(OQ("Şemada doğal ortamlar (solda) ile bu ortamlardan yararlanılarak yapılan ekonomik faaliyetler (sağda) eşleştirilmiştir. 4 numaralı satırın sağındaki kutu boştur.\n\nAşağıdaki soruları cevaplayınız.",
            [("a", "4 numaralı satırdaki boş kutuya yazılabilecek bir ekonomik faaliyet yazınız.", "Kerestecilik, mobilyacılık, kâğıt üretimi ya da ormancılık (4).", 4, "b"),
             ("b", "Şemaya \"sıcak su kaynakları\" için beşinci bir satır çiziniz ve sağdaki kutuya uygun bir ekonomik faaliyet yazınız.", "Solda sıcak su kaynağı, sağda termal (kaplıca) turizmi ya da sağlık turizmi (4); ok yönü soldan sağa (2).", 6, "b"),
             ("c", "Şemadaki eşleştirmelerden yararlanarak doğal çevre ile ekonomik faaliyetler arasındaki ilişkiyi bir cümleyle genelleyiniz.", "İnsanlar yaşadıkları yerin doğal özelliklerinin sağladığı olanaklara göre ekonomik faaliyetlerde bulunur (6).", 6, "b")],
            "orta", "K14", f"gorseller/{T}_01.svg", "şema", "Doğal ortam ekonomik faaliyetleri belirler.", "", cizim=cz("şema", "Ortam-faaliyet (V07)")))

G[f"{T}_02"] = tablo_svg(["Yer", "Hammaddeye uzaklık", "Ulaşım", "Deprem riski"], [["K", "Yakın", "Demiryolu var", "Yüksek"], ["L", "Uzak", "Liman var", "Düşük"], ["M", "Yakın", "Karayolu var", "Düşük"]], genis=[130, 290, 300, 280], ust="Fabrika için aday yerler")
S.append(OQ("Bir şeker fabrikası kurulacaktır. Tabloda üç aday yerin özellikleri verilmiştir. Fabrikanın kurulacağı yer şu üç koşulun hepsini sağlamalıdır:\n\n• Hammaddeye (şeker pancarı tarlalarına) yakın olmalı.\n• Deprem riski düşük olmalı.\n• En az bir ulaşım yolu bulunmalı.\n\nAşağıdaki soruları cevaplayınız.",
            [("a", "Fabrika hangi yere kurulmalıdır?", "M (4).", 4, "b"),
             ("b", "Diğer iki yerin hangi koşulu sağlamadığı için elendiğini yazınız.", "K: deprem riski yüksek (3). L: hammaddeye uzak (3).", 6, "b"),
             ("c", "Fabrikanın yerini seçerken tabloda olmayan bir doğal koşulu daha göz önünde bulundurmak gerekseydi bu ne olabilirdi? Nedeniyle yazınız.", "Örnek: sel riski (dere yatağından uzaklık), heyelan riski, su kaynağına yakınlık, zeminin sağlamlığı. Doğal koşul 2, neden 2.", 4, "b")],
            "orta", "K10", f"gorseller/{T}_02.svg", "tablo", "Sanayi tesisleri doğal ve beşerî koşullar birlikte değerlendirilerek kurulur.", "", cizim=cz("tablo", "Fabrika yerleri", "kod (svg)")))

G[f"{T}_03"] = balonlar([("Selin", "Doğu Anadolu'da nüfusun seyrek olmasının tek nedeni soğuk iklimdir.", dict(kiz=True, giysi=PAL[1], sac=2))])
S.append(OQ("Görselde Selin'in Doğu Anadolu'nun nüfusu hakkında söyledikleri verilmiştir.\n\nAşağıdaki soruları cevaplayınız.",
            [("a", "Selin'in görüşü doğru mudur? Gerekçesiyle açıklayınız.", "Doğru değildir (2). Soğuk iklim nedenlerden biridir ama tek neden değildir; nüfus dağılışını birden çok doğal ve beşerî etken birlikte belirler (4).", 6, "b"),
             ("b", "Doğu Anadolu'da nüfusun seyrek olmasının İKİ doğal ve BİR beşerî nedenini yazınız.", "Doğal: yükseltinin fazla olması, kışların uzun ve sert geçmesi, arazinin engebeli olması (3 + 3). Beşerî: sanayinin ve iş olanaklarının az olması, ulaşımın zor olması (göç de kabul edilebilir) (2).", 8, "b")],
            "kolay", "K2", f"gorseller/{T}_03.svg", "konuşma", "Nüfus dağılışı doğal ve beşerî koşullarla açıklanır.", "", cizim=cz("konuşma balonu", "Selin'in görüşü", "kod (svg)")))

G[f"{T}_04"] = yatay_grafik("Bazı illerde yaklaşık nüfus yoğunluğu", ["İstanbul", "İzmir", "Ankara", "Erzurum", "Ardahan"], [2970, 375, 225, 30, 17], eksen="Kilometrekareye düşen kişi sayısı", xmax=3000, adim=500)
S.append(OQ("Grafikte bazı illerde bir kilometrekareye düşen yaklaşık kişi sayısı verilmiştir.\n\nBilgi: İstanbul ve İzmir kıyıda, sanayisi gelişmiş illerdir. Erzurum ve Ardahan yükseltisi fazla olan iç illerdir. Ankara iç kesimde, başkenttir.\n\nEge: \"Kıyıda bulunan ve sanayisi gelişmiş illerde nüfus yoğunluğu daha fazladır.\"\nNil: \"Bir ilin yükseltisi arttıkça nüfus yoğunluğu da artar.\"\n\nAşağıdaki soruları cevaplayınız.",
            [("a", "Grafik hangi öğrencinin görüşünü destekler? Grafikten iki il örneği vererek açıklayınız.", "Ege'nin görüşünü destekler (2). Doğru açıklanan her il örneği 3 puan: İstanbul ve İzmir kıyıdadır, sanayisi gelişmiştir ve yoğunlukları yüksektir; ya da Erzurum ve Ardahan yüksektir ve yoğunlukları çok düşüktür (Nil'i çürütür).", 8, "b"),
             ("b", "Ankara kıyıda olmadığı hâlde nüfus yoğunluğu Erzurum ve Ardahan'dan çok fazladır. Bunun bir beşerî nedenini yazınız.", "Örnek: başkent olması, kamu kurumlarının ve hizmetlerin toplanması, sanayi, üniversiteler, ulaşım ağının merkezi olması (6).", 6, "b")],
            "orta", "K13", f"gorseller/{T}_04.svg", "grafik", "Nüfus dağılışını hem doğal hem beşerî etkenler belirler.", "", cizim=cz("çubuk grafik", "Nüfus yoğunluğu", "kod (svg)")))

G[f"{T}_05"] = tablo_svg(["Köy", "Doğal özellik", "Ekonomik faaliyet"], [["Karlıyayla", "", ""], ["Ovaköy", "", ""], ["Kıyıköy", "", ""]], genis=[240, 380, 380], ust="Gezi tablosu")
S.append(OQ("Bir öğrenci gezi notlarını şöyle yazmıştır:\n\n\"Karlıyayla köyü 2100 metre yükseltide. Kışın yolları karla kapanıyor; halk hayvancılıkla geçiniyor. Ovaköy geniş bir ovada kurulmuş; sulama kanallarıyla buğday ve şeker pancarı yetiştiriliyor. Kıyıköy deniz kıyısında; köyde balıkçılık ve yazın turizm yapılıyor.\"\n\nAşağıdaki soruları cevaplayınız.",
            [("a", "Gezi notlarındaki bilgileri görseldeki tabloya aktarınız.", "Karlıyayla: yüksek, kışı karlı – hayvancılık. Ovaköy: geniş ova (sulama) – buğday ve şeker pancarı tarımı. Kıyıköy: deniz kıyısı – balıkçılık ve turizm. Her doğru hücre 1,5 puan.", 9, "a"),
             ("b", "Bu köylerden hangisinde kışın nüfusun azalması beklenir? Nedenini yazınız.", "Karlıyayla ya da Kıyıköy (2) + gerekçe (3): Karlıyayla'da kışın yollar kapanır, yaşam zorlaşır; Kıyıköy'de turizm yazın yapılır.", 5, "b")],
            "orta", "K3", f"gorseller/{T}_05.svg", "tablo", "Her yerin doğal özellikleri farklı ekonomik faaliyetlere yol açar.", "", cizim=cz("boş tablo", "Gezi tablosu", "kod (svg)")))

S.append(OQ("Okulunuz, doğal ve beşerî çevre arasındaki ilişkiyi yerinde gözlemlemek için bir gezi düzenleyecektir. İki öneri vardır; bunlardan istediğinizi seçebilirsiniz:\n\n1. öneri: Doğu Karadeniz'de bir yayla ve çay bahçeleri\n2. öneri: Çukurova'da tarım alanları ve fabrikalar\n\nAşağıdaki soruyu cevaplayınız.",
            [("a", "Seçtiğim öneri: ________\nGezide gözlemleyeceğim bir doğal özellik: ________\nBu doğal özellikle ilişkili bir beşerî özellik: ________\nBu gezinin ilişkiyi anlamaya nasıl katkı sağlayacağı hakkındaki gerekçem: ________", "Seçim puanlanmaz. Seçilen yere uygun doğal özellik (4) (örnek: bol yağış, eğimli yamaç / geniş verimli ova, ılıman iklim). Bununla ilişkili beşerî özellik (4) (örnek: çay fabrikası, dağınık yerleşme / pamuk tarlası, tekstil fabrikası). Gerekçe (6): ilişkiyi yerinde görmenin anlamayı kolaylaştırdığını somut örnekle açıklama.", 14, "b")],
            "orta", "K4", None, "metin", "Doğal ve beşerî çevre arasındaki ilişki gözlemle incelenebilir.", ""))

G[f"{T}_07"] = akis([("1", "Sanayi gelişir"), ("2", "İş olanakları artar"), ("3", "Köylerden göç"), ("4", "Şehir hızla büyür")], yon='yatay')
S.append(OQ("Görseldeki akışta bir şehirde sanayinin gelişmesinin sonuçları gösterilmiştir.\n\nAşağıdaki soruları cevaplayınız.",
            [("a", "Akışın devamı olarak şehirde ortaya çıkabilecek İKİ sorunu yazınız.", "Örnek: konut sıkıntısı ve plansız yapılaşma, trafik, hava ve su kirliliği, altyapı yetersizliği, yeşil alanların azalması. Her sorun 3 puan.", 6, "b"),
             ("b", "Yazdığınız sorunlardan her biri için birer çözüm öneriniz ve önerinizin sorunu nasıl azaltacağını açıklayınız.", "Örnek: toplu taşımanın geliştirilmesi – trafiği azaltır; fabrikalara filtre takılması – hava kirliliğini azaltır; planlı konut alanları – plansız yapılaşmayı önler. Her öneri 2, açıklama 2 puan.", 8, "b")],
            "orta", "K7", f"gorseller/{T}_07.svg", "şema", "Beşerî çevredeki değişimler yeni sorunlar ve çözüm ihtiyaçları doğurur.", "", cizim=cz("akış", "Sanayi-göç-şehir", "kod (svg)")))

yaz_set(KAZ, T, BAS + "OYSS 3", OC, S, G, oyss=True)
