from s5_2_3_ortak import *
G = {}; S = []; T = "O3"

G[f"{T}_01"] = vv("V10", bant={0: "İtfaiyeci", 1: "Defne", 2: "Öğretmen", 3: "Can"})
S.append(OQ("Görselde okul bahçesinde yapılan yangın söndürücü eğitimi verilmiştir.\n\nAşağıdaki soruları cevaplayınız.",
            [("a", "Görselde eğitimi veren kişinin mesleğini ve bu kişinin etkinliğe katılmasının bir yararını yazınız.", "İtfaiyeci. Yangın konusunda uzman olduğu için bilgiler doğru ve güvenilir biçimde öğrenilir. Meslek 2, yarar 3 puan.", 5, "b"),
             ("b", "Yangın söndürücü kullanılırken dikkat edilmesi gereken İKİ kural yazınız.", "Alevin dibine sıkmak, rüzgârı arkaya almak, güvenli mesafede durmak, büyük yangında kullanmayıp 112'yi aramak vb. Her doğru kural 3 puan.", 6, "b"),
             ("c", "Yangın görüldüğünde aranacak acil numarayı yazınız.", "112 (110 da kabul edilir).", 3, "a")],
            "orta", "K15 + K7", f"gorseller/{T}_01.svg", "görsel", "Yangın söndürücü küçük yangınlarda doğru kullanılırsa yangının büyümesini önler.", "", cizim=cz("sahne", "Söndürücü eğitimi (V10)")))

G[f"{T}_02"] = vv("V11")
S.append(OQ("Bir farkındalık etkinliğinden sonra katılanlar görüşlerini panoya yapışkan notla bildirmiştir. Yeşil not 'Beğendim', sarı not 'Kısmen beğendim', kırmızı not 'Beğenmedim' anlamına gelmektedir. Kırmızı notlara \"Sesler arkadan duyulmuyordu.\" yazılmıştır.\n\nAşağıdaki soruları cevaplayınız.",
            [("a", "Panoya kaç kişinin not bıraktığını işlemle gösteriniz.", "7 + 4 + 2 = 13 kişi. İşlem 2, sonuç 2 puan.", 4, "c"),
             ("b", "Etkinliği beğenen ve beğenmeyen kişi sayıları arasındaki farkı yazınız.", "7 − 2 = 5.", 3, "c"),
             ("c", "Kırmızı notlardaki görüşe göre bir sonraki etkinlikte yapılması gereken iyileştirmeyi yazınız.", "Mikrofon ve ses düzeni kullanmak, daha yüksek sesle konuşmak, dinleyicileri öne almak vb.", 4, "c"),
             ("ç", "Görüş panosu dışında kullanılabilecek bir değerlendirme yöntemi yazınız.", "Anket, kısa görüşme, soru-cevap vb.", 3, "c")],
            "orta", "K10 + K13", f"gorseller/{T}_02.svg", "belge", "Değerlendirme sonuçları etkinliğin eksiklerini gösterir.", "", cizim=cz("değerlendirme panosu", "V11")))

G[f"{T}_03"] = vv("V14", isaret=N8, bant={0: "Okulun zemin katının tahliye krokisi"}, yazi=KZ14)
S.append(OQ("Görselde bir okulun zemin katının tahliye krokisi verilmiştir. Oklar tahliye yolunu, numaralar sınıfları göstermektedir.\n\nKrokiyi inceleyerek aşağıdaki soruları cevaplayınız.",
            [("a", "Toplanma alanı okul binasının hangi yönündedir?", "Doğusunda.", 3, "b"),
             ("b", "2 numaralı sınıftaki öğrenciler toplanma alanına ulaşmak için koridorda hangi yöne ilerler ve hangi sınıfların önünden geçer?", "Doğuya ilerler; 4, 6 ve 8 numaralı sınıfların önünden geçer. Koridorun karşı tarafındaki 3, 5, 7 ya da iki taraf birlikte yazılırsa da tam puan. Yön 2, sınıflar 4 puan.", 6, "b"),
             ("c", "Tahliye krokilerinin sınıfların kapısına asılmasının bir yararını yazınız.", "Herkes çıkış yolunu ve toplanma alanını önceden öğrenir; afet anında panik azalır.", 5, "a")],
            "orta", "K5", f"gorseller/{T}_03.svg", "harita", "Tahliye krokileri güvenli çıkış yolunu ve toplanma alanını gösterir.", "", cizim=cz("kroki", "V14")))

G[f"{T}_04"] = vv("V17", bant={0: "Zeynep", 1: "Ali", 2: "Elif", 3: "Can", 4: ["Şimdi notlarımı", "okuyorum, lütfen", "dikkatle dinleyin."]})
S.append(OQ("Görselde Zeynep'in sınıfta yaptığı deprem sunumundan bir an verilmiştir. Zeynep'in sunumda okuduğu notlar şunlardır:\n\nDepremde yapılacaklar:\n1. Sağlam bir sıranın yanında çök-kapan-tutun yapılır.\n2. Pencere kenarında durulur.\n3. Asansörle hızla aşağı inilir.\n4. Sarsıntı bitince sakin biçimde toplanma alanına gidilir.\n\nAşağıdaki soruları cevaplayınız.",
            [("a", "Zeynep'in notlarındaki İKİ hatalı bilgiyi bulup doğrularını yazınız.", "2. not: Pencere ve camlardan uzak durulur. 3. not: Asansör kullanılmaz, sarsıntı bitince merdivenle inilir. Her hata ve doğrusu 5 puan.", 10, "c"),
             ("b", "Sunumu dinleyen arkadaşlarının bilgileri doğru öğrendiğini anlamak için Zeynep'in yapabileceği bir çalışmayı yazınız.", "Sunum sonunda kısa sorular sormak, küçük bir anket uygulamak, uygulamalı gösterim yaptırmak vb.", 6, "c")],
            "orta", "K1 + K4", f"gorseller/{T}_04.svg", "görsel", "Farkındalık etkinliğinde verilen bilgiler doğru ve güvenilir olmalıdır.", "", cizim=cz("sahne", "Sınıfta sunum (V17)")))

G[f"{T}_05"] = vv("V18", bant={0: "Esnaf", 1: "Ayşe", 2: "Yusuf", 3: ["Merhaba! Sel tehlikesine karşı", "neler yapılması gerektiğini", "bu broşürde anlattık."]})
S.append(OQ("Görselde Ayşe ve Yusuf'un mahallelerindeki bir esnafa broşür verdiği an gösterilmiştir. Broşürde şunlar yazmaktadır:\n\n\"SELE KARŞI HAZIRLIKLI OLALIM\nDere yataklarına ve kenarlarına ev yapmayalım.\nSel uyarısı geldiğinde elektriği ve doğal gazı kapatıp yüksek yerlere çıkalım.\nAkan suyun içinde yürümeyelim, araçla geçmeyelim.\nAcil durumlarda 112'yi arayalım.\"\n\nAşağıdaki soruları cevaplayınız.",
            [("a", "Broşürde sel anında yapılması gereken İKİ davranışı yazınız.", "Elektrik ve doğal gazı kapatmak, yüksek yerlere çıkmak, suyun içinde yürümemek, araçla geçmemek, 112'yi aramak. Her doğru davranış 2 puan.", 4, "b"),
             ("b", "Broşürdeki bilgilerden hangisi selden önce alınacak bir önlemdir?", "Dere yataklarına ve kenarlarına ev yapmamak.", 3, "b"),
             ("c", "Broşürün esnafa verilmesinin etkinliğin amacına nasıl katkı sağlayacağını açıklayınız.", "Esnaf gün içinde çok kişiyle karşılaşır; bilgiyi müşterilerine ve komşularına da ulaştırabilir.", 4, "a"),
             ("ç", "Broşüre eklenebilecek bir bilgi daha yazınız.", "Bodrum katlara inmeyelim, önemli belgeleri su geçirmez poşette saklayalım, yetkililerin duyurularını takip edelim vb.", 3, "b")],
            "orta", "K8", f"gorseller/{T}_05.svg", "belge", "Broşürler afet bilgisini hedef kitleye ulaştırmanın bir yoludur.", "", cizim=cz("sahne", "Markette broşür (V18)")))

G[f"{T}_06"] = vv("V22", bant={0: "Can", 1: "Anne", 2: "Baba", 3: "Dede"})
S.append(OQ("Görselde Can'ın veli toplantısında sunum yaptığı an verilmiştir. Can sunumuna şöyle başlamıştır:\n\n\"Değerli aileler, depreme hazırlıklı olmak hayat kurtarır. Bugün evlerimizde alabileceğimiz üç basit önlemi anlatacağım.\"\n\nAşağıdaki soruları cevaplayınız.",
            [("a", "Can'ın açılış cümlesini model alarak, siz de mahallenizdeki yaşlılara yönelik bir yangın farkındalık sunumu için açılış cümlesi yazınız.", "Hedef kitleye seslenen, konuyu ve amacı belirten açılış tam puan. Örnek: Değerli büyüklerimiz, evlerimizde yangın çıkmasını önlemek elimizde. Bugün size dikkat etmemiz gereken birkaç kuralı anlatacağım.", 6, "a"),
             ("b", "Can'ın anlatabileceği evde alınacak üç önlemden İKİSİNİ yazınız.", "Eşyaları duvara sabitlemek, deprem çantası hazırlamak, toplanma alanını öğrenmek, ağır eşyaları alt raflara koymak vb. Her doğru önlem 2 puan.", 4, "b"),
             ("c", "Sunumun hedef kitlesi kimlerdir?", "Öğrencilerin aileleri (veliler).", 4, "a")],
            "orta", "K18", f"gorseller/{T}_06.svg", "görsel", "Sunumun dili ve içeriği hedef kitleye göre hazırlanır.", "", cizim=cz("sahne", "Veli sunumu (V22)")))

G[f"{T}_07"] = vv("V23", bant={0: "Görevli", 1: "Nine", 2: "Anne", 3: "Kerem", 4: ["Mahallemizin toplanma alanı", "bu parktır. Afetten sonra", "burada buluşacağız."]})
S.append(OQ("Görselde belediye görevlisinin mahalle halkına parktaki toplanma alanını tanıttığı an verilmiştir. Belediye, bir hafta sonra mahallede tatbikat yapmayı planlamaktadır.\n\nAşağıdaki soruları cevaplayınız.",
            [("a", "Tatbikatı mahalle halkına duyurmak için kısa bir duyuru metni yazınız. Metinde tatbikatın tarihi, yeri ve katılanların ne yapacağı bulunmalıdır.", "Tarih, yer (park/toplanma alanı) ve yapılacaklar (alarm duyulunca evden çıkıp toplanma alanına gelmek vb.) bulunan duyuru tam puan. Her istenen bilgi 3 puan.", 9, "b"),
             ("b", "Tatbikata katılan yaşlılar ve küçük çocuklar için alınabilecek bir önlem yazınız.", "Yakınlarının ya da görevlilerin onlara eşlik etmesi, oturabilecekleri yer hazırlanması vb.", 5, "a")],
            "orta", "K7", f"gorseller/{T}_07.svg", "görsel", "Mahalle tatbikatları afet sonrası toplanma alanının öğrenilmesini sağlar.", "", cizim=cz("sahne", "Mahallede toplanma alanı (V23)")))

yaz_set(KAZ, T, BAS + "OYSS 3", OC, S, G, oyss=True)
