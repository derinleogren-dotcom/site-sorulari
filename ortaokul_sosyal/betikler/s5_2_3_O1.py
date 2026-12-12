from s5_2_3_ortak import *
G = {}; S = []; T = "O1"

G[f"{T}_01"] = vv("V01", bant={0: "Öğretmen", 1: "Emre", 2: "Elif", 3: "Can"})
S.append(OQ("Görselde bir sınıfta yapılan deprem tatbikatı verilmiştir.\n\nGörseli inceleyerek aşağıdaki soruları cevaplayınız.",
            [("a", "Öğrencilerin tatbikatta çalıştığı hareketin adını yazınız ve bu hareketin nasıl yapıldığını bir cümleyle açıklayınız.", "Çök-kapan-tutun. Sağlam bir eşyanın (sıra, masa) yanına çökülür, baş ve ense kollarla korunur, eşyaya tutunulur. Ad 2, açıklama 2 puan (açıklama görselden değil, bilgiden beklenir).", 4, "b"),
             ("b", "Deprem anında sınıfta yapılmaması gereken İKİ davranış yazınız.", "Pencereye ya da cama yaklaşmak, koşarak sınıftan çıkmaya çalışmak, merdivenlere koşmak, asansöre binmek, dolap önünde durmak vb. Her doğru davranış 2 puan.", 4, "b"),
             ("c", "Okullarda tatbikatların düzenli olarak yapılmasının bir yararını yazınız.", "Afet anında ne yapılacağı alışkanlık hâline gelir, panik azalır, bina daha hızlı ve güvenli boşaltılır.", 4, "c")],
            "kolay", "K15 + K7", f"gorseller/{T}_01.svg", "görsel", "Tatbikatlar afet anında yapılacakları uygulayarak öğretir.", "", cizim=cz("sahne", "Sınıfta tatbikat (V01)")))

G[f"{T}_02"] = vv("V03", isaret=N8)
S.append(OQ("Görselde bir deprem çantası ve çevresinde numaralandırılmış nesneler verilmiştir.\n\nAşağıdaki tabloyu görselden yararlanarak doldurunuz.\n\nÇantaya konulmalı · Çantaya konulmamalı\n______ · ______",
            [("a", "Numaraları tabloda doğru sütuna yazınız.", "Konulmalı: 1, 2, 3, 4, 5, 6 · Konulmamalı: 7, 8. Her doğru yerleştirilen numara 1 puan (en fazla 6 puan).", 6, "a"),
             ("b", "Görselde olmayan ama deprem çantasına konulması gereken İKİ malzeme daha yazınız.", "Battaniye, yedek kıyafet, önemli belgelerin fotokopisi, radyo, ilaç, kuru yiyecek, hijyen malzemesi vb. Her doğru malzeme 2 puan.", 4, "a"),
             ("c", "Çantadaki yiyecek ve suyun belirli aralıklarla kontrol edilmesi neden gereklidir?", "Son kullanma tarihleri geçebilir; bozulan yiyecek ve su afet anında kullanılamaz.", 2, "c")],
            "kolay", "K3", f"gorseller/{T}_02.svg", "görsel", "Deprem çantası afet anında ilk ihtiyaçları karşılayacak malzemelerle hazırlanır.", "", cizim=cz("düzenek", "Deprem çantası (V03)")))

G[f"{T}_03"] = vv("V05", bant={0: "1. Plan", 1: "2. Hazırlık", 2: "3. Uygulama", 3: "4. Değerlendirme"})
S.append(OQ("Görselde bir farkındalık etkinliğinin aşamaları verilmiştir. Bir sınıf, sel tehlikesi için bu aşamaları aşağıdaki gibi doldurmuştur:\n\n1. Plan: Dere kenarındaki ailelere sel tehlikesini anlatmaya karar verdik; görevleri paylaştık.\n2. Hazırlık: Sel anında yapılacakları anlatan broşürler hazırladık.\n3. Uygulama: Broşürleri ailelere dağıtıp kısa açıklamalar yaptık.\n4. Değerlendirme: Ailelere birkaç soru sorarak neler öğrendiklerini belirledik.\n\nAşağıdaki soruyu cevaplayınız.",
            [("a", "Bu örneği model alarak, yaşadığınız ilde görülebilecek başka bir afet (deprem, orman yangını, heyelan vb.) için siz de dört aşamalı bir farkındalık etkinliği yazınız. Her aşama için en az bir cümle yazınız.", "Seçilen afete uygun; Plan (konu, hedef kitle, görev), Hazırlık (araç-gereç), Uygulama (etkinliğin yapılması), Değerlendirme (anket, görüşme, pano) içeren her doğru aşama 3 puan. Afet seçimi ve aşamalar arasındaki tutarlılık 4 puan.", 16, "a")],
            "orta", "K18", f"gorseller/{T}_03.svg", "şema", "Farkındalık etkinliği plan, hazırlık, uygulama ve değerlendirme aşamalarıyla yürütülür.", "", cizim=cz("akış", "Etkinlik aşamaları (V05)")))

G[f"{T}_04"] = v06()
S.append(OQ("Bir sınıf, öğrencilerin ailelerine yönelik depreme hazırlık etkinliği yapmıştır. Grafikte etkinlikten önce ve sonra yapılan anket sonuçları verilmiştir. Simgeler soldan sağa sırasıyla deprem çantası olan, toplanma alanının yerini bilen ve dolaplarını duvara sabitleyen aile sayılarını göstermektedir. Sınıfta 20 öğrenci vardır.\n\nAşağıdaki soruları cevaplayınız.",
            [("a", "Her konuda etkinlikten sonra kaç aile artış olduğunu yazınız.\n\nDeprem çantası: ____  Toplanma alanı: ____  Dolap sabitleme: ____", "Deprem çantası: 7 · Toplanma alanı: 8 · Dolap sabitleme: 7. Her doğru cevap 2 puan.", 6, "c"),
             ("b", "Etkinlikten sonra dolabını sabitlemeyen kaç aile kalmıştır? İşlemle gösteriniz.", "20 − 9 = 11 aile. İşlem 2, sonuç 2 puan.", 4, "c"),
             ("c", "Sınıfın bir sonraki etkinlikte hangi konuya ağırlık vermesi gerektiğini gerekçesiyle yazınız.", "Dolapları sabitleme; etkinlikten sonra bile en çok eksik bu konudadır (11 aile). Gerekçeli cevap tam puan.", 4, "c")],
            "orta", "K10 + K13", f"gorseller/{T}_04.svg", "grafik", "Değerlendirme sonuçları sonraki etkinlikleri geliştirmek için kullanılır.", "", cizim=cz("gruplu sütun grafik", "V06")))

G[f"{T}_05"] = vv("V12", bant={0: "Konuyu ve amacı belirle", 1: "Afiş ve broşür hazırla", 2: "Deprem çantasını tanıt", 3: "Toplanma alanını göster", 4: "Velilere sunum yap", 5: "Görüşleri topla"})
S.append(OQ("Görselde bir sınıfın farkındalık etkinliği için hazırladığı kontrol listesi verilmiştir. Sınıf başkanı \"Etkinliğimizi tamamladık.\" demiştir.\n\nAşağıdaki soruları cevaplayınız.",
            [("a", "Sınıf başkanının görüşüne katılıyor musunuz? Kontrol listesinden kanıt göstererek açıklayınız.", "Katılmam. Velilere sunum yapma ve görüşleri toplama adımları işaretlenmemiştir; etkinlik tamamlanmamıştır. Gerekçeli cevap tam puan.", 6, "c"),
             ("b", "Tamamlanmayan adımlardan hangisi değerlendirme aşamasına aittir?", "Görüşleri toplamak.", 4, "c")],
            "kolay", "K13", f"gorseller/{T}_05.svg", "belge", "Kontrol listeleri etkinliğin hangi adımlarının tamamlandığını gösterir.", "", cizim=cz("kontrol listesi", "V12")))

S.append(OQ("Arda, farkındalık etkinliğinin aşamalarını şöyle sıralamıştır:\n\n\"Önce etkinliği değerlendiririz, sonra planlarız, en son da uygularız.\"\n\nAşağıdaki soruları cevaplayınız.",
            [("a", "Arda'nın sıralaması doğru mudur? Doğru sıralamayı yazınız.", "Doğru değildir. Doğru sıra: plan, (hazırlık), uygulama, değerlendirme. Hazırlık aşamasının yazılması ya da yazılmaması puanı etkilemez. Cevap 2, doğru sıra 4 puan.", 6, "a"),
             ("b", "Değerlendirmenin neden en sonda yapılması gerektiğini açıklayınız.", "Etkinlik uygulanmadan sonucu ölçülemez; değerlendirme yapılan etkinliğin başarısını ve eksiklerini gösterir.", 4, "c")],
            "kolay", "K2", None, "metin", "Bir etkinlik plan, uygulama ve değerlendirme sırasıyla yürütülür.", ""))

G[f"{T}_07"] = vv("V15", bant={0: "Elif", 1: "Emre", 2: "Öğretmen"})
S.append(OQ("Görselde Elif ve Emre'nin deprem farkındalık afişini okul panosuna astığı an verilmiştir. Öğretmen, afişin başlığının ve mesajlarının kısa ve akılda kalıcı olması gerektiğini söylemiştir.\n\nAşağıdaki soruları cevaplayınız.",
            [("a", "Afiş için kısa ve akılda kalıcı bir başlık yazınız.", "Örnek: Hazır Ol, Güvende Kal! / Depreme Hazır mısın? Konuya uygun, kısa başlık tam puan.", 4, "b"),
             ("b", "Afişteki iki simgeden yararlanarak her biri için afişe yazılabilecek kısa bir mesaj yazınız.", "Örnek: Deprem çantanı hazırla, kapının yanında tut. / Toplanma alanını öğren, afetten sonra orada buluş. Simgeye uygun her kısa mesaj 4 puan.", 8, "b")],
            "orta", "K7", f"gorseller/{T}_07.svg", "görsel", "Afişler kısa ve anlaşılır mesajlarla bilgi verir.", "", cizim=cz("sahne", "Panoya afiş (V15)")))

G[f"{T}_08"] = vv("V20", bant={0: "Öğretmen", 1: "Emre", 2: "Elif", 3: ["Bu dere taşınca evler", "zarar gördü. Etkinliğimizde", "bunu anlatmalıyız."]})
S.append(OQ("Görselde bir öğretmenin öğrencileriyle sel bölgesini incelediği an verilmiştir. Sınıf, dere kenarında yaşayan ailelere yönelik etkinlik için üç seçeneği tartışmaktadır:\n\nI. Okul panosuna afiş asmak\nII. Dere kenarındaki evleri gezip broşür vermek ve kısa açıklama yapmak\nIII. Okulda deprem tatbikatı yapmak\n\nAşağıdaki soruları cevaplayınız.",
            [("a", "Hedef kitleye en uygun seçeneği yazınız ve İKİ gerekçeyle açıklayınız.", "II. Hedef kitle dere kenarında yaşayan ailelerdir; broşür doğrudan onlara ulaşır, sorulara yüz yüze cevap verilebilir. Seçim 2, her gerekçe 3 puan.", 8, "a"),
             ("b", "III. seçeneğin bu etkinlik için neden uygun olmadığını yazınız.", "Deprem tatbikatı selle ilgili değildir ve hedef kitle (aileler) okulda değildir.", 3, "a"),
             ("c", "Seçtiğiniz etkinliğin işe yarayıp yaramadığını anlamak için ne yapılabilir?", "Ailelere kısa anket uygulanabilir, birkaç gün sonra sorular sorulabilir vb.", 3, "c")],
            "orta", "K4", f"gorseller/{T}_08.svg", "görsel", "Etkinlik türü, hedef kitleye ve afetin türüne göre seçilir.", "", cizim=cz("sahne", "Sel bölgesi (V20)")))

yaz_set(KAZ, T, BAS + "OYSS 1", OC, S, G, oyss=True)
