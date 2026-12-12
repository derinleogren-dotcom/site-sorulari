from s6_1_3_ortak import *
G = {}; S = []; T = "T06"

G[f"{T}_01"] = vv("V03", bant={0: "Önce", 1: "Sonra"})
S.append(Q("Görselde bir parkın geri dönüşüm kutuları konmadan önceki ve sonraki hâli gösterilmiştir. Mahalleden bir kişi, aynı uygulamanın ilçedeki bütün parklarda yapılmasını önermektedir.\n\nBu kişi önerisini savunurken görsele dayanarak hangi gerekçeyi kullanabilir?",
           ["Kutular konduktan sonra yerdeki çöp torbaları ortadan kalkmış ve park temizlenmiştir.", "Kutular konduktan sonra parktaki ağaçların sayısı iki katına çıkmıştır.", "Kutular konmadan önce parkta hiç çöp bulunmamaktadır.", "Kutular konduktan sonra parka hiç kimse gelmemeye başlamıştır."], "A", "orta", "Tip4d", "görselli + gerekçe", "resim", f"gorseller/{T}_01.svg", "d",
           "Bir öneri, uygulamanın olumlu sonucunu gösteren kanıtlarla savunulur.", "Önceki görselde yerde çöp torbaları vardır; sonraki görselde kutular konmuş ve çöp torbaları kalmamıştır. Bu, önerinin işe yaradığını gösteren bir gerekçedir. Cevap A.",
           {"B": "Ağaç sayısı değişmemiştir.", "C": "Önceki görselde çöp torbaları vardır.", "D": "Sonraki görselde parkta yürüyen bir çocuk vardır."}, cizim=cz("önce/sonra", "Park (V03)")))

G[f"{T}_02"] = vv("V05", bant={0: "Ekran süresi uzun", 1: "Kütüphane uzak", 2: "Kitaplar pahalı", 3: "Ödev çok", 4: "Az okuma"})
S.append(Q("Görseldeki balık kılçığı şemasında bir mahallede çocukların az kitap okuması sorununun nedenleri gösterilmiştir.\n\nBelediye, mahalleye haftada iki gün gezici kütüphane aracı göndermeye karar vermiştir. Bu karar şemadaki hangi nedene yöneliktir?",
           ["Kütüphane uzak", "Ekran süresi uzun", "Ödev çok", "Kitaplar pahalı"], "A", "orta", "Tip2a", "görselli + sorun-çözüm", "şema", f"gorseller/{T}_02.svg", "c",
           "Çözüm önerileri sorunun belirli bir nedenine yönelik olabilir.", "Gezici kütüphane kitapları mahalleye getirir; kütüphanenin uzak olması nedenine yöneliktir. Cevap A.",
           {"B": "Gezici kütüphane ekran süresini doğrudan azaltmaz.", "C": "Ödev yoğunluğuyla ilgili değildir.", "D": "Karar kitaplara uzaklık sorununa yöneliktir; fiyat sorununa değil."}, cizim=cz("balık kılçığı", "Az kitap okuma (V05)")))

G[f"{T}_03"] = v06()
S.append(Q("Grafikte bir mahallede yapılan ankette sakinlerin belirttiği sorunlar gösterilmiştir. Simgeler yukarıdan aşağıya çöp, trafik, gürültü, sokak hayvanları ve park eksikliği sorunlarını göstermektedir.\n\nMuhtarlık bu yıl yalnızca 10'dan fazla kişinin belirttiği sorunlar için çalışma yapacaktır. Buna göre hangi sorunlar ele alınacaktır?",
           ["Çöp, trafik ve park eksikliği", "Çöp ve trafik", "Çöp, trafik ve gürültü", "Trafik, gürültü ve park eksikliği"], "A", "orta", "Tip5c", "grafikli + ölçüt", "grafik", f"gorseller/{T}_03.svg", "ç",
           "Sorunlar belirlenen ölçütlere göre önceliklendirilir.", "Çöp (18), trafik (14) ve park eksikliği (11) 10'dan fazladır. Gürültü (9) ve sokak hayvanları (6) 10'un altındadır. Cevap A.",
           {"B": "Park eksikliği de 10'u geçmektedir.", "C": "Gürültü 10'un altındadır.", "D": "Çöp en çok belirtilen sorundur; gürültü 10'un altındadır."}, cizim=cz("yatay çubuk", "Mahalle anketi (V06)")))

G[f"{T}_04"] = vv("V09", isaret=N4, bant={0: "", 1: "", 2: "", 3: ""})
S.append(Q("Görselde dört çözüm önerisi numaralandırılmıştır.\n\nBu önerilerden hangileri ulaşımdan kaynaklanan sorunlara yöneliktir?",
           ["2 ve 3", "1 ve 2", "3 ve 4", "1 ve 4"], "A", "kolay", "Tip3g", "görselli + sınıflama", "resim", f"gorseller/{T}_04.svg", "c",
           "Çözüm önerileri ilgili oldukları sorun alanlarına göre gruplandırılabilir.", "2'de bisiklet, 3'te toplu taşıma (otobüs) vardır; ikisi de trafik ve ulaşım sorunlarına yöneliktir. 1 atık, 4 yeşil alan sorunuyla ilgilidir. Cevap A.",
           {"B": "1 geri dönüşümdür; atık sorununa yöneliktir.", "C": "4 ağaç dikmedir; yeşil alan sorununa yöneliktir.", "D": "İkisi de ulaşımla ilgili değildir."}, cizim=cz("2×2", "Dört çözüm (V09)")))

G[f"{T}_05"] = vv("V11", isaret={0: "1", 1: "2", 2: "3", 3: "4", 4: "5"})
S.append(Q("Görselde bir mahallenin krokisi verilmiştir. Krokide okul, park, market, apartman, hastane ve cami ile yollar gösterilmiş, bazı yerler numaralandırılmıştır.\n\nMuhtar, 2 numaralı parkın çevresindeki çöp sorununu çözmek için parkın hemen batısındaki (solundaki) ve doğusundaki (sağındaki) iki yapının yöneticilerinden destek isteyecektir. Bu yapılar hangileridir?",
           ["Okul ve market", "Hastane ve cami", "Apartman ve hastane", "Okul ve apartman"], "A", "orta", "Tip4c", "görselli + kroki", "harita", f"gorseller/{T}_05.svg", "a",
           "Toplumsal sorunlar yakın çevre incelenerek fark edilir ve çözümde komşu kurumlarla iş birliği yapılır.", "Park krokinin üst sırasında ortadadır; solunda okul, sağında market bulunur. Cevap A.",
           {"B": "Hastane ve cami alt sıradadır.", "C": "Apartman ve hastane alt sıradadır.", "D": "Apartman alt sıradadır; parkla yan yana değildir."}, cizim=cz("kroki", "Mahalle krokisi (V11)")))

G[f"{T}_06"] = tablo_svg(["Öneri", "Maliyet", "Süre", "Yararlanan"], [["1. Yeni otopark yapmak", "Yüksek", "Uzun", "Çok kişi"], ["2. Otobüs seferlerini artırmak", "Orta", "Kısa", "Çok kişi"], ["3. Yolu genişletmek", "Yüksek", "Uzun", "Çok kişi"], ["4. Bir sokağı yayalaştırmak", "Düşük", "Kısa", "Az kişi"]], genis=[400, 200, 180, 220], ust="Trafik sorunu için öneriler")
S.append(Q("Bir ilçe belediyesi trafik sorunu için görseldeki önerileri değerlendirmektedir. Belediye meclisi şu ölçütleri belirlemiştir:\n\n• Maliyeti yüksek olmamalı.\n• Kısa sürede uygulanabilmeli.\n• Çok kişiye yarar sağlamalı.\n\nBu ölçütlerin tamamına uyan öneri hangisidir?",
           ["2", "1", "3", "4"], "A", "orta", "Tip5b", "tablolu + ölçüt", "tablo", f"gorseller/{T}_06.svg", "ç",
           "Öneriler ortak belirlenen ölçütlere göre karşılaştırılarak seçilir.", "Otobüs seferlerini artırmanın maliyeti ortadır, kısa sürede uygulanır ve çok kişiye yarar sağlar. Cevap A.",
           {"B": "Maliyeti yüksek, süresi uzundur.", "C": "Maliyeti yüksek, süresi uzundur.", "D": "Az kişiye yarar sağlar."}, cizim=cz("tablo", "Öneri değerlendirme tablosu", "kod (svg)")))

S.append(Q("Bir öğrenci, okul bahçesine bisiklet yolu yapılması önerisini savunurken bazı dayanaklar kullanmak istemektedir:\n\nI. Öğrencilerle yapılan anketin sonuçları\nII. Trafik güvenliği uzmanının görüşü\nIII. \"Ben öyle istiyorum\" ifadesi\n\nBunlardan hangileri öneriyi savunmak için uygun dayanaklardır?",
           ["Yalnız I", "I ve II", "II ve III", "I, II ve III"], "B", "kolay", "Tip1", "öncüllü + dayanak", "metin", None, "d",
           "Öneriler veri ve uzman görüşü gibi dayanaklarla savunulur.", "Anket sonuçları ve uzman görüşü önerinin gerekliliğini gösteren dayanaklardır. \"Ben öyle istiyorum\" kişisel bir istektir; gerekçe değildir. Cevap B.",
           {"A": "Uzman görüşü de uygun bir dayanaktır.", "C": "Kişisel istek dayanak değildir.", "D": "Kişisel istek dayanak değildir."}))

S.append(Q("Bazı toplumsal sorunlar doğrudan çevreyle ilgilidir.\n\nAşağıdakilerden hangisi çevreyle ilgili bir sorun DEĞİLDİR?",
           ["Okul servis ücretlerinin yüksek olması", "Derelere fabrika atıklarının bırakılması", "Ormanlık alanlara çöp atılması", "Şehirlerde hava kirliliğinin artması"], "A", "kolay", "Tip3a", "olumsuz + sınıflama", "metin", None, "a",
           "Toplumsal sorunlar ilgili oldukları alanlara göre gruplandırılabilir.", "Servis ücretlerinin yüksek olması ekonomik bir sorundur; çevreyle ilgili değildir. Diğerleri çevre sorunlarıdır. Cevap A.",
           {"B": "Dere kirliliği çevre sorunudur.", "C": "Orman kirliliği çevre sorunudur.", "D": "Hava kirliliği çevre sorunudur."}, kok_tipi="olumsuz"))

G[f"{T}_09"] = balonlar([("Selin", "Sürücüler gereksiz yere korna çalıyor.", dict(kiz=True, giysi=PAL[1], sac=2)),
                         ("Aras", "Bazı iş yerleri gece yarısına kadar yüksek sesle müzik açıyor.", dict(giysi=PAL[0], sac=1)),
                         ("Defne", "Binalarda ses yalıtımı olmadığı için her ses içeri giriyor.", dict(kiz=True, giysi=PAL[2], sac=3))])
S.append(Q("Görselde şehirdeki gürültü sorununun nedenleri hakkında üç öğrencinin görüşü verilmiştir.\n\nHangi öğrenci sorunun nedenini binaların yapısına bağlamaktadır?",
           ["Defne", "Selin", "Aras", "Selin ve Aras"], "A", "kolay", "Tip3e", "görselli + bakış açısı", "konuşma", f"gorseller/{T}_09.svg", "b",
           "Bir sorunun nedenleri farklı açılardan açıklanabilir.", "Defne gürültünün içeri girmesini binalarda ses yalıtımı olmamasına bağlamıştır; bu binaların yapısıyla ilgilidir. Cevap A.",
           {"B": "Selin sürücülerin davranışından söz eder.", "C": "Aras iş yerlerinin davranışından söz eder.", "D": "İkisi de insan davranışından söz eder."}, cizim=cz("konuşma balonları", "Üç öğrenci", "kod (svg)")))

S.append(Q("Bir belediye, çözüm önerilerini uygulamaya koymadan önce her önerinin maliyetini ve ne kadar sürede tamamlanacağını hesaplamaktadır.\n\nBu hesaplamalar yapılmasaydı aşağıdakilerden hangisinin yaşanması beklenirdi?",
           ["Yarıda kalan ya da uygulanamayan çalışmaların artması", "Bütün çalışmaların planlanandan önce bitmesi", "Belediyenin bütçesinin daha verimli kullanılması", "Önerilerin daha kolay karşılaştırılması"], "A", "orta", "Tip3c", "bağlam + varsayım", "metin", None, "c",
           "Uygulanabilir bir çözüm önerisi maliyet ve süre bakımından da değerlendirilir.", "Maliyet ve süre hesaplanmazsa bütçe ya da zaman yetmeyebilir; çalışmalar yarıda kalabilir. Cevap A.",
           {"B": "Planlama olmadan işler gecikebilir.", "C": "Hesap yapılmazsa bütçe verimsiz kullanılır.", "D": "Karşılaştırma için hesaplama gerekir."}))

S.append(Q("Bir apartmanda araç park yeri dairelerin sayısından azdır. Toplantıda bazı sakinler park yerlerinin kura ile dağıtılmasını, bazıları ilk gelenin park etmesini, bazıları da park yeri için ücret alınmasını önermiştir. Uzun bir konuşmanın sonunda park yerlerinin haftalık çizelgeyle sırayla kullanılmasına ve bir yerin misafirlere ayrılmasına karar verilmiştir.\n\nBu kararla ilgili aşağıdakilerden hangisi söylenebilir?",
           ["Bütün sakinlere eşit kullanma fırsatı veren ve misafirleri de düşünen bir uzlaşı sağlanmıştır.", "Yalnızca ücret ödeyebilen sakinlerin park yeri kullanabileceği bir düzen kurulmuştur.", "Sabah erken çıkan sakinlerin her gün park yeri bulmasını sağlayan bir düzen kurulmuştur.", "Kura önerisi kabul edilmiş ve park yerleri bir yıllığına kura ile dağıtılmıştır."], "A", "zor", "Tip3f", "uzun şıklı + bağlam", "metin", None, "ç",
           "Uzlaşı, farklı önerilerin ortak bir noktada birleştirilmesidir.", "Haftalık çizelge herkese sırayla eşit fırsat verir; bir yerin misafirlere ayrılması da ortak ihtiyaçları gözetir. Cevap A.",
           {"B": "Ücret önerisi kabul edilmemiştir.", "C": "\"İlk gelen park eder\" önerisi kabul edilmemiştir.", "D": "Kura değil, haftalık sıra çizelgesi kabul edilmiştir."}))

S.append(Q("Bir sorunu ortadan kaldırmak ya da etkisini azaltmak amacıyla ileri sürülen, uygulanabilir düşüncelere ne ad verilir?",
           ["Çözüm önerisi", "Sorunun nedeni", "Sorunun sonucu", "Önyargı"], "A", "kolay", "Tip4a", "bağlam + kavram", "metin", None, "c",
           "Çözüm önerileri sorunu ortadan kaldırmaya ya da azaltmaya yöneliktir.", "Bir sorunu çözmek ya da etkisini azaltmak için ileri sürülen düşünceler çözüm önerisidir. Cevap A.",
           {"B": "Neden, sorunu ortaya çıkaran durumdur.", "C": "Sonuç, sorunun yol açtığı durumdur.", "D": "Önyargı, bilmeden önceden yargıya varmaktır."}))

G[f"{T}_13"] = akis([("Sorun", "Okul yolunda kaldırım yok."), ("Sonuç", "Öğrenciler araç yolunda yürüyor."), ("Çözüm", "?")], yon='yatay')
S.append(Q("Görseldeki akışta bir sorun, sonucu ve çözümü yazılacaktır. Çözüm kutusu boş bırakılmıştır.\n\nBoş kutuya aşağıdakilerden hangisi yazılmalıdır?",
           ["Okul yoluna kaldırım yapılması", "Yolun araç trafiğine daha çok açılması", "Öğrencilerin okula daha erken gelmesi", "Okul yolundaki ağaçların kesilmesi"], "A", "kolay", "Tip3j", "görselli + neden-sonuç", "şema", f"gorseller/{T}_13.svg", "c",
           "Çözüm önerisi sorunun nedenini ortadan kaldırmaya yönelik olmalıdır.", "Sorun kaldırım olmamasıdır. Kaldırım yapılırsa öğrenciler araç yolunda yürümek zorunda kalmaz. Cevap A.",
           {"B": "Araç trafiği artarsa tehlike büyür.", "C": "Erken gelmek kaldırım eksikliğini gidermez.", "D": "Ağaç kesmek sorunu çözmez."}, cizim=cz("akış", "Sorun-sonuç-çözüm", "kod (svg)")))

G[f"{T}_14"] = kavram("Müzakere", [("Saygı", "Her görüşü dinle."), ("Gerekçe", "Kanıtla destekle."), ("Uzlaşma", "Ortak noktada buluş."), ("Israr", "Asla geri adım atma.")])
S.append(Q("Bir öğrenci müzakerenin özelliklerini görseldeki kavram haritasına yazmıştır. Öğretmeni dallardan birinin yanlış olduğunu söylemiştir.\n\nYanlış yazılan dal aşağıdakilerden hangisidir?",
           ["Israr", "Saygı", "Gerekçe", "Uzlaşma"], "A", "orta", "Tip3h", "görselli + hata bulma", "şema", f"gorseller/{T}_14.svg", "ç",
           "Müzakerede farklı görüşler dikkate alınır; gerektiğinde önerilerde değişiklik yapılır.", "Müzakerede ortak karara ulaşmak için önerilerde değişiklik yapılabilir. \"Asla geri adım atma\" müzakereye aykırıdır. Cevap A.",
           {"B": "Farklı görüşleri dinlemek müzakerenin temelidir.", "C": "Önerileri kanıtla desteklemek doğrudur.", "D": "Ortak noktada buluşmak müzakerenin amacıdır."}, kok_tipi="olumsuz", cizim=cz("kavram haritası", "Müzakere", "kod (svg)")))

anahtar(S, "BDCADABCADBACD")
yaz_set(KAZ, T, BAS + "Test 06", OC, S, G)
