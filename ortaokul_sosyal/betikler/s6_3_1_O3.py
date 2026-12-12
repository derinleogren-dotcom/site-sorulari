from s6_3_1_ortak import *
G = {}; S = []; T = "O3"

G[f"{T}_01"] = vv("V03", bant={0: ""})
S.append(OQ("Görselde ilk Türk devletlerindeki bir kurultay toplantısı canlandırılmıştır.\n\nAşağıdaki soruları cevaplayınız.",
            [("a", "Görseldeki çadırın adını ve ilk Türk devletlerindeki işlevini yazınız.", "Otağ (2); hükümdarın yaşadığı, kurultayın toplandığı yer (2).", 4, "c"),
             ("b", "Kurultayda görüşülen İKİ devlet işini yazınız.", "Her biri 3 puan: savaş ve barış kararları, yeni hükümdarın belirlenmesi, önemli devlet işleri, boylar arasındaki sorunlar.", 6, "c"),
             ("c", "Kurultaya benzeyen günümüzden bir örnek yazınız ve benzerliğini açıklayınız.", "Türkiye Büyük Millet Meclisi, belediye meclisi ya da okul meclisi (2); kararların bir araya gelinip görüşülerek alınması (2).", 4, "d")],
            "orta", "K15", f"gorseller/{T}_01.svg", "resim", "Kurultay, danışma ve birlikte karar alma geleneğidir.", "", cizim=cz("sahne", "Kurultay (V03)")))

G[f"{T}_02"] = akis([(str(i), " ".join(["……"] * 5)) for i in range(1, 5)], yon='yatay')
S.append(OQ("Sınıfınız Kök Türklerle ilgili bir poster hazırlayacaktır. Adımlar merak etme, soru sorma, bilgi toplama, bilgiyi değerlendirme ve çıkarım yapma sürecine uygun olmalıdır.\n\nAşağıdaki soruyu cevaplayınız.",
            [("a", "Görseldeki dört kutuya, posteri hazırlarken izleyeceğiniz araştırma adımlarını sırasıyla yazınız. Her adımda Kök Türklerle ilgili somut bir örnek veriniz.", "Doğru sıra (2). Her adım 3 puan (adım 1 + somut örnek 2): 1 merak edilen konuyu belirleme (Orhun Yazıtları), 2 kaynaklara dayalı soru sorma (Yazıtlarda neler anlatılır?), 3 kaynaklardan bilgi toplama (ansiklopedi, müze sitesi), 4 bilgilerin doğruluğunu değerlendirme ve çıkarım yapma (tek kutuda birleştirilebilir). Poster çizme, sunma gibi üretim adımları araştırma adımı sayılmaz.", 14, "c")],
            "orta", "K16", f"gorseller/{T}_02.svg", "şema", "Araştırma belirli adımlarla yürütülür.", "", cizim=cz("boş akış", "Araştırma adımları", "kod (svg)")))

G[f"{T}_03"] = akis([("MÖ 220", "Kök Türk"), ("552", "Asya Hun"), ("744", "Uygur")], yon='yatay')
S.append(OQ("Görseldeki akışta Selin, ilk Türk devletlerini kuruluş yıllarıyla sıralamıştır. Akışta bir hata vardır.\n\nAşağıdaki soruları cevaplayınız.",
            [("a", "Akıştaki hatayı bulunuz ve doğrusunu yazınız.", "Kök Türk ile Asya Hun yer değiştirmelidir (4): MÖ 220 Asya Hun, 552 Kök Türk (4). Düzeltilmiş akış kronolojik olmalıdır: Asya Hun (MÖ 220) → Kök Türk (552) → Uygur (744). Yalnızca yılları değiştirip sırayı bozan cevap 4 puan alır.", 8, "ç"),
             ("b", "Selin hatasını fark etmek için hangi kaynağa bakabilirdi? Bu kaynağın neden güvenilir olduğunu yazınız.", "Uygun kaynak (2): ders kitabı, ansiklopedi, tarih atlası, müze sitesi. Gerekçe (2): yazarı / yayımlayanı belli, uzmanlarca hazırlanmış, kaynak gösteriyor vb.", 4, "ç")],
            "orta", "K1", f"gorseller/{T}_03.svg", "şema", "Kronolojik bilgiler kaynaklarla karşılaştırılarak doğrulanır.", "", cizim=cz("hatalı akış", "Kronoloji", "kod (svg)")))

G[f"{T}_04"] = yatay_grafik("Öğrencilerin kullandığı kaynak türleri", ["Ansiklopedi", "Ders kitabı", "Sosyal medya", "Müze sitesi", "Video platformu"], [12, 9, 6, 8, 5], eksen="Öğrenci sayısı", xmax=14, adim=2)
S.append(OQ("Grafikte bir sınıftaki öğrencilerin ilk Türk devletleri ödevinde kullandığı kaynak türleri verilmiştir. Her öğrenci yalnızca bir kaynak türü seçmiştir.\n\nAşağıdaki soruları cevaplayınız.",
            [("a", "8'den fazla, 12'den az öğrencinin kullandığı kaynak türünü yazınız.", "Ders kitabı (9) (4).", 4, "c"),
             ("b", "Grafiğe göre öğrencilerin çoğu güvenilir kaynak mı kullanmıştır? Verilerle açıklayınız.", "Evet (yorum 2): ansiklopedi, ders kitabı ve müze sitesi 12 + 9 + 8 = 29 öğrenci; güvenilirliği belirsiz sosyal medya ve video platformu 6 + 5 = 11 öğrenci (veri 2).", 4, "ç"),
             ("c", "Sosyal medyadan bilgi toplayan öğrencilere ne önerirsiniz? Nedeniyle yazınız.", "Bilgiyi ansiklopedi, ders kitabı gibi güvenilir kaynaklarla karşılaştırmaları (3); çünkü sosyal medyadaki bilgilerin yazarı ve kaynağı çoğu zaman belli değildir, yanlış olabilir (3).", 6, "ç")],
            "orta", "K10", f"gorseller/{T}_04.svg", "grafik", "Kaynakların güvenilirliği değerlendirilmelidir.", "", cizim=cz("yatay çubuk grafik", "Kaynak türleri", "kod (svg)")))

S.append(OQ("Bir müze, ilk Türk devletleri salonu için yeni bir eser kopyası hazırlatacaktır. İki öneri vardır; bunlardan istediğinizi seçebilirsiniz:\n\n1. öneri: Orhun Yazıtı kopyası\n2. öneri: 12 hayvanlı takvim çarkı\n\nAşağıdaki soruyu cevaplayınız.",
            [("a", "Seçtiğim öneri: ________\nEserin ilişkili olduğu devlet ya da devletler: ________\nZiyaretçilerin bu eser karşısında merak edebileceği İKİ soru: ________\nGerekçem: ________", "Seçim puanlanmaz. Orhun Yazıtı → Kök Türk; takvim → Kök Türkler başta olmak üzere ilk Türk toplulukları. İlişkili devlet 2 puan. Merak soruları (4 + 4): eserle ilgili, kaynaklarla cevaplanabilir İKİ soru. Gerekçe (6): eserin medeniyetimize katkısını belirtme (3), ziyaretçiye kazandıracağını açıklama (3).", 16, "a")],
            "orta", "K4", None, "metin", "Müze eserleri merak uyandırarak sorgulamayı başlatır.", ""))

S.append(OQ("İlk Türk devletleri medeniyetimize farklı alanlarda katkılar sağlamıştır.\n\nAşağıdaki soruyu cevaplayınız.",
            [("a", "İlk Türk devletlerinin ÜÇ katkısını, her biri farklı bir alandan (askerlik, yazı, kültür ve sanat) olacak biçimde yazınız. Her katkının günümüze bir etkisini belirtiniz.", "Her katkı 2, etkisi 2 puan. Askerlik: onlu sistem → ordumuzdaki takım-bölük-tabur gibi kademeli düzen; Kara Kuvvetlerinin kuruluşunu MÖ 209'a dayandırması. Yazı: Orhun Yazıtları / Kök Türk alfabesi → Türkçenin en eski yazılı belgeleri; tahta baskı → kitap kültürü. Kültür ve sanat: 12 hayvanlı takvim → bazı Türk topluluklarında yıl adlarının hâlâ kullanılması; halı dokumacılığı → günümüzde süren halıcılık.", 12, "c"),
             ("b", "Yazdığınız katkılardan birinin günümüze etkisini ayrıntılı açıklayınız.", "Katkıyla etkisi arasında açık bir bağ kurma (3), somut günümüz örneği verme (3).", 6, "d")],
            "orta", "K7", None, "metin", "İlk Türk devletlerinin katkıları farklı alanlarda günümüze ulaşmıştır.", ""))

G[f"{T}_07"] = balonlar([("Kerem", "Uygurlar yerleşik hayata geçtiği için yazılı kültürleri gelişmiştir.", dict(kiz=False, giysi=PAL[1], sac=0))])
S.append(OQ("Görselde Kerem'in Uygurlarla ilgili yaptığı bir çıkarım verilmiştir.\n\nAşağıdaki soruları cevaplayınız.",
            [("a", "Kerem'in çıkarımını destekleyen İKİ kanıt yazınız.", "Her kanıt 4 puan: Uygur şehirlerinde kütüphaneler vardı; Uygurlar kâğıt kullanmış ve tahta baskı yapmıştır; Uygur alfabesiyle çok sayıda eser yazılmıştır.", 8, "d"),
             ("b", "Kerem'in çıkarımını doğrulamak için kaynaklarda cevabını arayacağınız bir soru yazınız.", "Çıkarımla ilgili, kaynaklarla cevaplanabilecek soru (4). Örnek: \"Uygurların yerleşik hayata geçmeden önce yazılı eserleri var mıydı?\"", 4, "b")],
            "orta", "K13", f"gorseller/{T}_07.svg", "konuşma", "Çıkarımlar kanıtlarla desteklenir ve kaynaklarla doğrulanır.", "", cizim=cz("konuşma balonu", "Kerem'in çıkarımı", "kod (svg)")))

yaz_set(KAZ, T, BAS + "OYSS 3", OC, S, G, oyss=True)
