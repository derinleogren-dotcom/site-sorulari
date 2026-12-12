from s6_3_4_ortak import *
G = {}; S = []; T = "O2"

G[f"{T}_01"] = vv("V02", bant={0: "", 1: "", 2: "", 3: "", 4: ""})
S.append(OQ("Haritada Malazgirt Savaşı'ndan sonra Anadolu'da kurulan ilk Türk beyliklerinin yaklaşık yerleri renklerle gösterilmiştir. Lejanttaki beylik adları boş bırakılmıştır. Bu beylikler Erzurum, Erzincan, Sivas-Tokat-Kayseri, Diyarbakır-Mardin ve İzmir çevresinde kurulmuştur.\n\nAşağıdaki soruları cevaplayınız.",
            [("a", "Lejanttaki boş kutulara renklerine göre beyliklerin adlarını yazınız.", "Mavi: Saltuklular (Erzurum). Yeşil: Mengücekliler (Erzincan). Sarı: Danişmentliler (Sivas, Tokat, Kayseri). Pembe: Artuklular (Diyarbakır, Mardin). Mor: Çaka Beyliği (İzmir). Her doğru ad 2 puan.", 10, "b"),
             ("b", "Çaka Beyliği'ni diğer beyliklerden ayıran özelliği yazınız.", "Deniz kıyısında kurulmuş, donanma oluşturarak denizde mücadele etmiştir (2).", 2, "a")],
            "orta", "K15", f"gorseller/{T}_01.svg", "harita", "Beylikler Anadolu'nun farklı bölgelerinde kurulmuştur.", "", cizim=cz("harita", "İlk beylikler (V02)")))

G[f"{T}_02"] = v05_bos("", fs=60)
S.append(OQ("Şemanın ortasında Malazgirt Savaşı'nı temsil eden çapraz kılıçlar, çevresinde bu savaşın sonuçlarını temsil eden simgeler vardır: çadır, cami ve kervansaray. Sağ alttaki kutu boş bırakılmıştır.\n\nAşağıdaki soruları cevaplayınız.",
            [("a", "Boş kutuya Malazgirt Savaşı'nın siyasi bir sonucunu yazınız.", "Anadolu'da ilk Türk beyliklerinin kurulması ya da Türkiye Selçuklu Devleti'nin kurulması (4).", 4, "b"),
             ("b", "Çadır simgesinin gösterdiği sonuç için \"Neden → Olay → Sonuç\" biçiminde bir şema çiziniz.", "Neden (2): Malazgirt zaferiyle Anadolu'nun kapılarının açılması / yeni yurt arayışı. Olay (2): Türkmenlerin Anadolu'ya göçü. Sonuç (4): Türk nüfusunun artması, yeni yerleşim yerlerinin kurulması, Anadolu'nun Türkleşmesi. Kutu ve ok kullanılmayan ama içeriği doğru cevap en çok 6 puan alır.", 8, "c")],
            "orta", "K14", f"gorseller/{T}_02.svg", "şema", "Bir olayın sonuçları neden-sonuç şemasıyla gösterilebilir.", "", cizim=cz("neden-sonuç", "Malazgirt'in sonuçları (V05)")))

G[f"{T}_03"] = vv("V08", isaret=N(8), bant={0: "Siyasi faaliyet", 1: "Askerî mücadele"})
S.append(OQ("Görselde numaralı kartlar verilmiştir: 1 çapraz kılıç (savaş), 2 antlaşma belgesi, 3 kale, 4 sikke, 5 ordugâh çadırları, 6 elçinin getirdiği mektup, 7 hükümdar çadırı, 8 kervansaray.\n\nAşağıdaki soruları cevaplayınız.",
            [("a", "1, 2, 5 ve 6 numaralı kartları \"Siyasi faaliyet\" ve \"Askerî mücadele\" kutularına yerleştiriniz.", "Siyasi faaliyet: 2, 6. Askerî mücadele: 1, 5. Her doğru yerleştirme 2 puan.", 8, "b"),
             ("b", "4 numaralı sikkenin bir devlet için neden siyasi bir anlam taşıdığını açıklayınız.", "Sikke basmak bağımsızlık ve egemenlik göstergesidir; sikkede hükümdarın adı ve unvanı yer alır (4).", 4, "b")],
            "orta", "K3", f"gorseller/{T}_03.svg", "kart", "Faaliyetler amaçlarına göre sınıflandırılır.", "", cizim=cz("kartlar", "Sınıflama (V08)")))

G[f"{T}_04"] = etiketle(vv("V11", bant={0: "XIII. yüzyılda Moğol saldırıları"}), [(565, 405, 60, 50, "?")])
S.append(OQ("Haritada XIII. yüzyılda Moğolların Anadolu'ya ilerleyişi oklarla gösterilmiştir. Çapraz kılıçlar 1243'te yapılan bir savaşın yerini, yanındaki soru işareti ise bu savaşın adını göstermektedir.\n\nAşağıdaki soruları cevaplayınız.",
            [("a", "Moğolların Anadolu'ya hangi yönden geldiğini yazınız.", "Doğudan (2).", 2, "a"),
             ("b", "Soru işaretli savaşın adını ve taraflarını yazınız.", "Kösedağ Savaşı (2); Türkiye Selçukluları ile Moğollar (2).", 4, "a"),
             ("c", "Moğol saldırılarının Anadolu'nun Türkleşmesine etkisini yorumlayınız.", "Moğollardan kaçan Türkmenler Anadolu'ya gelmiş, Türk nüfusu artmıştır (3); Selçuklu yönetimi zayıflayınca uçlardaki Türkmen beylikleri güçlenmiş, Türkleşme batıya doğru yayılmıştır (3).", 6, "c")],
            "orta", "K5", f"gorseller/{T}_04.svg", "harita", "Dış baskılar göç ve yerleşmeyi etkiler.", "", cizim=cz("harita", "Moğol saldırıları (V11)")))

S.append(OQ("Haçlı Seferleri'yle ilgili iki öğrencinin yorumu şöyledir:\n\nKaan: \"Haçlı Seferleri Türkleri Anadolu'dan tamamen çıkardı.\"\nSude: \"Haçlı Seferleri Türklerin batıya ilerleyişini bir süre yavaşlattı ama Anadolu'daki Türk varlığını sona erdiremedi.\"\n\nAşağıdaki soruları cevaplayınız.",
            [("a", "Hangi öğrencinin yorumu tarihsel bilgilerle desteklenir?", "Sude (2).", 2, "c"),
             ("b", "Seçtiğiniz yorumu iki kanıtla destekleyiniz.", "Her kanıt 5 puan: İznik kaybedilmiş ama başkent Konya'ya taşınarak devlet sürmüştür; Türkiye Selçukluları ve Danişmentliler Haçlılara karşı başarılı savaşlar yapmıştır; Haçlılar Anadolu'dan geçip Kudüs'e gitmiş, Anadolu'da kalıcı olamamıştır; Miryokefalon gibi zaferlerle Türk varlığı güçlenmiştir.", 10, "c")],
            "orta", "K13", None, "metin", "Yorumlar kanıtlarla desteklenir.", ""))

S.append(OQ("Türkiye Selçukluları XIII. yüzyılda ticarete büyük önem vermiştir.\n\nAşağıdaki soruyu cevaplayınız.",
            [("a", "Türkiye Selçuklularının ticareti geliştirmek için yaptığı ÜÇ uygulamayı yazınız ve her birinin ticarete katkısını açıklayınız.", "Her uygulama 4 puan: uygulama (2), katkısı (2). Kervansaray yaptırmak (güvenli konaklama); Antalya, Sinop, Alanya gibi limanları almak (deniz ticareti); zarara uğrayan tüccarın zararını devletin karşılaması (tüccarın güveni); Venedikliler gibi devletlerle ticaret antlaşmaları yapmak (dış ticaret); Sugdak Seferi (Karadeniz ticareti).", 12, "c")],
            "orta", "K7", None, "metin", "Ticareti geliştiren uygulamalar ekonomik güç sağlar.", ""))

G[f"{T}_07"] = balonlar([("Efe", "Miryokefalon Savaşı'ndan sonra Bizans Anadolu'yu geri aldı.", dict(kiz=False, giysi=PAL[4], sac=1))])
S.append(OQ("Görselde Efe'nin Miryokefalon Savaşı ile ilgili söyledikleri verilmiştir.\n\nAşağıdaki soruları cevaplayınız.",
            [("a", "Efe'nin bilgisi doğru mudur? Gerekçenizle açıklayınız.", "Hayır (2). 1176'da Miryokefalon'u II. Kılıç Arslan komutasındaki Türkiye Selçukluları kazanmıştır (4).", 6, "a"),
             ("b", "Bu savaşın Anadolu'nun Türkleşmesine etkisini yorumlayınız.", "Bizans, Türkleri Anadolu'dan çıkarma umudunu kaybetmiş, savunmaya çekilmiş (3); Anadolu'nun Türk yurdu olduğu kesinleşmiş, Türkleşme batıya doğru hızlanmıştır (3).", 6, "c")],
            "orta", "K2", f"gorseller/{T}_07.svg", "konuşma", "Savaşların sonuçları Türkleşmenin hızını etkilemiştir.", "", cizim=cz("konuşma balonu", "Efe'nin bilgisi", "kod (svg)")))

G[f"{T}_08"] = kartlar([("Ticaret antlaşması (temsilî, sadeleştirilmiş)", "1. Venedikli tüccarlar Selçuklu ülkesinde serbestçe ticaret yapabilecek. 2. Venedikli tüccarlardan düşük gümrük vergisi alınacak. 3. Selçuklu kıyılarında batan Venedik gemilerinin malları sahiplerine geri verilecek.", {})], sutun=1, baslik="1220 · Türkiye Selçukluları ile Venedik")
S.append(OQ("Kartta I. Alaaddin Keykubat döneminde Venediklilerle yapılan ticaret antlaşmasının bazı maddeleri temsilî ve sadeleştirilmiş olarak verilmiştir.\n\nAşağıdaki soruları cevaplayınız.",
            [("a", "Antlaşmanın maddelerinden İKİSİNİN Venedikli tüccarlara sağladığı kolaylığı yazınız.", "Her madde 3 puan: serbest ticaret hakkı, düşük vergi, batan gemilerdeki malların korunması.", 6, "a"),
             ("b", "Bu antlaşmanın Türkiye Selçuklularına sağladığı yararları açıklayınız.", "Ülkeye daha çok tüccar gelir, ticaret ve vergi gelirleri artar, limanlar ve şehirler canlanır, ekonomi güçlenir (5).", 5, "c"),
             ("c", "Günümüzde ülkeler arasında yapılan ticaret anlaşmalarına bir örnek veriniz ve bu örneği kartlardaki antlaşmayla karşılaştırınız.", "Uygun örnek (2): serbest ticaret anlaşmaları, gümrük birliği, vergi indirimi anlaşmaları. Karşılaştırma (3): ikisinde de vergiler düşürülerek ve tüccarlara güvence verilerek ticaret artırılmak istenir.", 5, "c")],
            "orta", "K8", f"gorseller/{T}_08.svg", "kart", "Antlaşmalar devletler arası siyasi ve ekonomik ilişkileri düzenler.", "", cizim=cz("belge kartı", "Ticaret antlaşması", "kod (svg)")))

yaz_set(KAZ, T, BAS + "OYSS 2", OC, S, G, oyss=True)
