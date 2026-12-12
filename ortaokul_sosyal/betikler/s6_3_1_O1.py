from s6_3_1_ortak import *
G = {}; S = []; T = "O1"

G[f"{T}_01"] = vv("V11", bant={0: "1", 1: "2", 2: "3", 3: "4"})
S.append(OQ("Görseldeki akışta bir araştırmanın dört aşaması simgelerle gösterilmiştir: büyüteç (merak), konuşma balonu (soru), kitap (kaynak), ampul (çıkarım).\n\nBir öğrenci Uygurların yazılı eserlerini araştıracaktır.\n\nAşağıdaki soruları cevaplayınız.",
            [("a", "Bu araştırma için 1, 2, 3 ve 4 numaralı aşamalarda öğrencinin yapacağı işi birer cümleyle yazınız.", "Her doğru aşama 2 puan. 1: Uygurların yazılı eserlerini merak eder / konuyu belirler. 2: \"Uygurlar eserlerini nasıl çoğaltmıştır?\" gibi kaynakla cevaplanabilecek bir soru sorar. 3: Ansiklopedi, ders kitabı gibi kaynaklardan Uygur yazılı eserleriyle ilgili bilgi toplar. 4: \"Uygurlar yazılı kültüre önem vermiştir.\" gibi bir çıkarım yapar.", 8, "a"),
             ("b", "Öğrenci 3. aşamada tek bir kaynağa bakıp hemen 4. aşamaya geçerse ne gibi bir sorun ortaya çıkabilir? Açıklayınız.", "Bilginin doğruluğu kontrol edilmemiş olur; yanlış bilgiye dayanarak yanlış çıkarım yapılabilir (4).", 4, "ç")],
            "orta", "K16", f"gorseller/{T}_01.svg", "şema", "Sorgulama merak, soru, bilgi toplama, değerlendirme ve çıkarım aşamalarıyla ilerler.", "", cizim=cz("akış", "Sorgulama (V11)")))

G[f"{T}_02"] = vv("V05", isaret={i: "" for i in range(8)})
S.append(OQ("Görselde Türklerin kullandığı 12 hayvanlı takvim gösterilmiştir. Takvim en üstte sağdaki dilimden başlar ve saat yönünde ilerler. Hayvanların sırası şöyledir:\n\nsıçan, sığır, pars, tavşan, ejderha, yılan, at, koyun, maymun, tavuk, köpek, domuz\n\nAşağıdaki soruları cevaplayınız.",
            [("a", "\"Tavşan\" ve \"at\" sözcüklerini çarkta doğru dilimlerdeki boş dairelere yazınız.", "Tavşan 4. dilim (2), at 7. dilim (2): sığırdan sonraki ikinci boş daire tavşan, koyundan hemen önceki boş daire at.", 4, "c"),
             ("b", "Takvimdeki hayvanlardan yola çıkarak ilk Türklerin yaşamıyla ilgili bir çıkarım yapınız. Çıkarımınızı takvimden bir örnekle destekleyiniz.", "Çıkarım (4): ilk Türklerin hayvancılıkla geçindiği / hayvanların yaşamlarında önemli yer tuttuğu / doğayı yakından gözlemledikleri. Takvimden örnek (4): çıkarımla tutarlı herhangi bir hayvan kabul edilir (ör. at, koyun, sığır → hayvancılık; pars → doğayı yakından tanıma).", 8, "d")],
            "orta", "K15", f"gorseller/{T}_02.svg", "çark", "12 hayvanlı takvim ilk Türklerin yaşam biçimini yansıtır.", "", cizim=cz("takvim çarkı", "12 hayvanlı takvim (V05)")))

G[f"{T}_03"] = tablo_svg(["Devlet", "Kuruluş", "Katkı"], [["Asya Hun", "MS 220", "Onlu ordu sistemi"], ["Kök Türk", "552", "İpek Yolu ticaretinde etkinlik"], ["Uygur", "744", "Orhun Yazıtları"]], genis=[260, 220, 500], ust="Emre'nin tablosu")
S.append(OQ("Emre, Türkistan'da kurulan ilk Türk devletleriyle ilgili topladığı bilgileri bir tabloya yazmıştır. Tabloda iki hata vardır.\n\nAşağıdaki soruları cevaplayınız.",
            [("a", "Tablodaki iki hatayı bulunuz ve her birinin doğrusunu yazınız.", "Asya Hun Devleti'nin kuruluşu MS 220 değil MÖ 220'dir (4). Orhun Yazıtları Uygurlara değil Kök Türklere aittir; Uygurların katkısı olarak tahta baskı / kâğıt kullanımı / Uygur alfabesi / yerleşik hayat yazılabilir (4). Hatayı bulup doğrusunu yazmayan cevap 2 puan alır.", 8, "ç"),
             ("b", "Emre'nin bu hataları fark etmesi için başvurabileceği İKİ güvenilir kaynak yazınız.", "Her doğru kaynak 2 puan: ders kitabı, ansiklopedi, müze yayını ya da resmî müze sitesi, tarih atlası, öğretmen.", 4, "c")],
            "orta", "K1", f"gorseller/{T}_03.svg", "tablo", "Toplanan bilgilerin doğruluğu güvenilir kaynaklarla değerlendirilir.", "", cizim=cz("hatalı tablo", "Emre'nin tablosu", "kod (svg)")))

G[f"{T}_04"] = sutun_grafik("Bir müzedeki ilk Türk devletleri eserleri", ["Asya Hun", "Kök Türk", "Uygur"], [12, 20, 36], eksen="Eser sayısı", ymax=40, adim=10, deger_yaz=True)
S.append(OQ("Grafikte bir müzede sergilenen ilk Türk devletlerine ait eserlerin sayısı verilmiştir.\n\nEmre: \"Uygurlara ait eserlerin daha çok olması, onların yerleşik hayata geçmesiyle ilgili olabilir.\"\n\nAşağıdaki soruları cevaplayınız.",
            [("a", "Grafikten Emre'nin yorumunu destekleyen bir veri yazınız.", "Uygur eserleri 36 ile en fazladır; Asya Hun (12) ve Kök Türk (20) eserlerinden fazladır (4).", 4, "c"),
             ("b", "Yerleşik hayata geçen bir toplumun neden daha çok eser bırakabileceğini İKİ gerekçeyle açıklayınız.", "Her gerekçe 4 puan: kalıcı binalar ve şehirler yapılır; eşyalar taşınmadığı için korunur; kütüphane ve basılı eser gibi yazılı kültür gelişir; tarım ve zanaatlar gelişir.", 8, "d")],
            "orta", "K13", f"gorseller/{T}_04.svg", "grafik", "Yerleşik hayat kalıcı eserlerin artmasını sağlar.", "", cizim=cz("sütun grafik", "Müze eserleri", "kod (svg)")))

S.append(OQ("Orhun Yazıtları hakkında bir araştırma yapacaksınız.\n\nAşağıdaki soruları cevaplayınız.",
            [("a", "Orhun Yazıtları hakkında kaynaklara dayanarak cevaplayabileceğiniz ÜÇ soru yazınız.", "Her uygun soru 3 puan. Örnek: Orhun Yazıtlarını kimler diktirmiştir? Yazıtlarda hangi olaylar anlatılır? Yazıtlar hangi alfabeyle yazılmıştır? Yazıtlar nerededir? Kişisel duygu soran ya da konu dışı sorular puan almaz.", 9, "b"),
             ("b", "Sorularınızdan birinin cevabını hangi kaynakta arayacağınızı yazınız.", "Uygun bir kaynak (3): ders kitabı, ansiklopedi, müze sitesi, tarih kitabı.", 3, "c")],
            "kolay", "K7", None, "metin", "Kaynaklara dayalı sorular merak edilen konuyu araştırmayı sağlar.", ""))

S.append(OQ("Sınıf panosunda ilk Türk devletlerinin bir katkısı tanıtılacaktır. İki seçenek vardır; bunlardan istediğinizi seçebilirsiniz:\n\n1. seçenek: Orhun Yazıtları\n2. seçenek: Onlu ordu sistemi\n\nAşağıdaki soruyu cevaplayınız.",
            [("a", "Seçtiğim katkı: ________\nBu katkının ait olduğu devlet: ________\nBu katkının medeniyetimize etkisi: ________\nGerekçem: ________", "Seçim puanlanmaz. Doğru devlet (3): Orhun Yazıtları → Kök Türk; onlu ordu sistemi → Asya Hun. Medeniyetimize etkisi (5): Türkçe yazılmış ilk belgelerden olması, tarihimizi kendi anlatımımızla öğrenmemiz / ordumuzdaki takım-bölük-tabur gibi kademeli düzen, Kara Kuvvetlerinin kuruluşunu MÖ 209'a dayandırması. Gerekçe (8): somut bir bilgi verme (3), katkının neden tanıtılmaya değer olduğunu açıklama (3), günümüzle ilişki kurma (2).", 16, "d")],
            "orta", "K4", None, "metin", "İlk Türk devletlerinin katkıları medeniyetimizin temellerindendir.", ""))

G[f"{T}_07"] = tablo_svg(["No", "Katkı / bilgi", "Kod"], [["1", "Onlu ordu sisteminin ilk kez kurulması", ""], ["2", "Orhun Yazıtları", ""], ["3", "Tahta baskı (matbaa)", ""], ["4", "\"Türk\" adını devlet adı olarak ilk kullanma", ""], ["5", "Yerleşik hayata geçen ilk Türk devleti", ""], ["6", "Mete Han'ın hükümdarlığı", ""]], genis=[80, 680, 140], ust="Kodlama tablosu")
S.append(OQ("Tabloda ilk Türk devletleriyle ilgili bazı katkı ve bilgiler verilmiştir.\n\nKural: Asya Hunlarına ait olanlar H, Kök Türklere ait olanlar K, Uygurlara ait olanlar U ile kodlanacaktır.\n\nAşağıdaki soruları cevaplayınız.",
            [("a", "Kurala göre tablodaki Kod sütununu doldurunuz.", "1 H, 2 K, 3 U, 4 K, 5 U, 6 H. Her doğru kod 1,5 puan.", 9, "c"),
             ("b", "Tabloya U koduyla kodlanacak bir bilgi daha ekleyiniz.", "Örnek: kâğıt kullanımı, kütüphaneler, Uygur alfabesi, tarım, 744'te kurulması (3).", 3, "c")],
            "kolay", "K9", f"gorseller/{T}_07.svg", "tablo", "Katkılar ait oldukları devletlere göre sınıflandırılabilir.", "", cizim=cz("tablo", "Kodlama", "kod (svg)")))

G[f"{T}_08"] = balonlar([("Kaan", "Kök Türk Devleti 552'de kurulduğuna göre Orhun Yazıtları da 552'de dikilmiştir.", dict(kiz=False, giysi=PAL[0], sac=1))])
S.append(OQ("Görselde Kaan'ın Orhun Yazıtları hakkında söyledikleri verilmiştir.\n\nBilgi: Orhun Yazıtları 8. yüzyılın ilk yarısında, 720-735 yılları arasında dikilmiştir.\n\nAşağıdaki soruları cevaplayınız.",
            [("a", "Kaan'ın akıl yürütmesindeki hatayı açıklayınız.", "Bir devletin kuruluş yılı, o devletin eserlerinin yapıldığı yıl demek değildir (3). Yazıtlar devletin kuruluşundan yaklaşık 170-185 yıl sonra dikilmiştir (3). Yazıtların devletin yeniden kurulduğu II. Kök Türk döneminden olduğunu belirten cevap da tam puan alır.", 6, "ç"),
             ("b", "Kaan gibi hatalara düşmemek için tarihî bir bilgiyi okurken nelere dikkat etmek gerekir? İKİ öneri yazınız.", "Her öneri 3 puan: verilen tarihin neyi gösterdiğine (kuruluş, olay, eser) dikkat etmek; bir olayın tarihini başka bir olayın tarihinden tahmin etmemek; aynı bilgiyi birden fazla kaynakta karşılaştırmak; eserin hangi döneme ait olduğunu ayrıca araştırmak.", 6, "ç")],
            "orta", "K2", f"gorseller/{T}_08.svg", "konuşma", "Bilgiler kaynaklarla karşılaştırılarak doğrulanır.", "", cizim=cz("konuşma balonu", "Kaan'ın hatası", "kod (svg)")))

yaz_set(KAZ, T, BAS + "OYSS 1", OC, S, G, oyss=True)
