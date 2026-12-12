from s5_2_4_ortak import *
G = {}; S = []; T = "T04"

G[f"{T}_01"] = vv("V04", bant={0: "Zeynep", 1: "Emre", 2: "Öğretmen"})
S.append(Q("Görselde Zeynep ve Emre okul kütüphanesinde komşu ülkeleri araştırmaktadır. Zeynep, tabletinde Gürcistan'ın Türkiye'nin kuzeydoğusunda olduğunu okumuştur. Öğretmen, bu bilgiyi masalardaki başka bir kaynakla kontrol etmelerini istemiştir.\n\nÖğrencilerin bu bilgiyi kontrol etmek için kullanabileceği en uygun kaynak aşağıdakilerden hangisidir?",
           ["Kütüphanedeki bir roman", "Emre'nin masasındaki küre", "Zeynep'in tabletindeki aynı sayfa", "Okul panosundaki bir duyuru"], "B", "kolay", "Tip4c", "görselli + bağlam", "resim", f"gorseller/{T}_01.svg", "c",
           "Bir bilgi, farklı ve uygun bir kaynakla karşılaştırılarak doğrulanır.", "Gürcistan'ın Türkiye'ye göre yönü bir konum bilgisidir. Emre'nin masasındaki küre ülkelerin yerini gösterir; bu bilgiyi doğrulamak için uygundur. Aynı sayfayı tekrar okumak doğrulama değildir. Cevap B.",
           {"A": "Roman konum bilgisi içermez.", "C": "Aynı kaynak bilgiyi doğrulamaz.", "D": "Duyurular konum bilgisi içermez."}, cizim=cz("sahne", "Kütüphanede araştırma (V04)")))

G[f"{T}_02"] = harita("V02", isaret=N8)
S.append(Q("Haritada Türkiye'nin kara sınırı komşuları numaralandırılmıştır.\n\nBuna göre Karadeniz'e kıyısı olan komşularımız hangi numaralarla gösterilmiştir?",
           ["1 ve 2", "3 ve 5", "4 ve 6", "2 ve 3"], "D", "orta", "Tip2b", "görselli + kodlama", "harita", f"gorseller/{T}_02.svg", "b",
           "Bulgaristan ve Gürcistan Karadeniz kıyısındaki komşularımızdır.", "Karadeniz, Türkiye'nin kuzeyindeki denizdir. Kıyısında kuzeybatıdaki Bulgaristan (2) ve kuzeydoğudaki Gürcistan (3) vardır. Cevap D.",
           {"A": "1 Yunanistan'dır; Karadeniz'e kıyısı yoktur.", "B": "5 Azerbaycan'dır; Karadeniz'e kıyısı yoktur.", "C": "Ermenistan ve İran'ın Karadeniz'e kıyısı yoktur."}, cizim=cz("harita", "Numaralı komşular (V02)")))

G[f"{T}_03"] = vv("V05", isaret=N05)
S.append(Q("Görselde bazı bilgi kaynakları numaralandırılmıştır. Nisa aşağıdaki üç bilgiyi aramaktadır:\n\na) Dün bir sınır kapısında yaşanan yoğunluk\nb) Gürcistan'ın Türkiye'ye göre yönü\nc) Ermenistan'ın resmî dili\n\nNisa'nın bu bilgiler için kullanabileceği kaynaklar sırasıyla aşağıdakilerin hangisinde doğru verilmiştir?",
           ["4, 1, 2", "2, 4, 1", "1, 2, 4", "5, 6, 4"], "A", "orta", "Tip2c", "görselli + eşleştirme", "resim", f"gorseller/{T}_03.svg", "a",
           "Her bilgi türü için uygun kaynak seçilir.", "Dünkü bir olay güncel haberdir; gazetede (4) bulunur. Ülkenin yönü kürede (1) görülür. Resmî dil ansiklopedide (2) yer alır. Cevap A.",
           {"B": "Ansiklopedide dünkü haber yer almaz.", "C": "Küre güncel haber içermez.", "D": "Eski kitap dünkü olayı içermez."}, cizim=cz("6 kart", "Kaynak türleri (V05)")))

G[f"{T}_04"] = vv("V09", yazi=V09Y)
S.append(Q("Grafikte Türkiye'nin kara sınırı komşularıyla sınır uzunlukları, ülkelerin şekilleri kullanılarak gösterilmiştir.\n\nGrafiğe göre Türkiye ile sınır uzunlukları birbirine en yakın olan iki komşu aşağıdakilerden hangisidir?",
           ["Suriye ve İran", "Gürcistan ve Bulgaristan", "Irak ve Yunanistan", "İran ve Azerbaycan"], "B", "zor", "Tip5b", "grafikli + karşılaştırma", "grafik", f"gorseller/{T}_04.svg", "b",
           "Çubuk boylarının birbirine yakın olması değerlerin yakın olduğunu gösterir.", "Pembe (Gürcistan) ve yeşil (Bulgaristan) çubuklar hemen hemen aynı boydadır. Suriye ile İran, Irak ile Yunanistan ve İran ile Azerbaycan arasında büyük farklar vardır. Cevap B.",
           {"A": "Suriye çubuğu İran'dan çok uzundur.", "C": "Irak çubuğu Yunanistan'dan belirgin biçimde uzundur.", "D": "Azerbaycan çubuğu çok kısadır."}, cizim=cz("yatay çubuk", "Sınır uzunlukları (V09)")))

G[f"{T}_05"] = vv("V12", bant={0: "Kaynak belirleme", 1: "Bilgiyi bulma", 2: "Doğrulama", 3: "Kaydetme"})
S.append(Q("Görselde bilgi toplama sürecinin adımları verilmiştir.\n\nAşağıdakilerden hangisi görseldeki 4. adımda yapılabilecek bir çalışmadır?",
           ["Komşu ülkelerle ilgili hangi kitaplara bakılacağını seçmek", "Atlasta İran'ın başkentini aramak", "İran'ın bilgilerini bir kavram haritasına yazmak", "İnternette bulunan bilgiyi ansiklopedide kontrol etmek"], "C", "kolay", "Tip3i", "görselli + aşama", "şema", f"gorseller/{T}_05.svg", "ç",
           "Kaydetme; bilgilerin tablo, not, kavram haritası gibi araçlarla yazılmasıdır.", "4. adım kaydetmedir. Bilgileri kavram haritasına yazmak kaydetmeye örnektir. Diğerleri sırasıyla kaynak belirleme, bilgiyi bulma ve doğrulamadır. Cevap C.",
           {"A": "Bu, 1. adımdır.", "B": "Bu, 2. adımdır.", "D": "Bu, 3. adımdır."}, cizim=cz("akış", "Bilgi toplama adımları (V12)")))

G[f"{T}_06"] = vv("V16", isaret=N4, bant={0: "Elif", 1: "Can", 2: "Zeynep", 3: "Emre"})
S.append(Q("Görselde dört öğrencinin komşu ülkeler hakkında bilgi toplarken kullandıkları kaynaklar verilmiştir.\n\nBasılı bir kaynaktan yararlanan iki öğrenci aşağıdakilerden hangisidir?",
           ["Elif ve Emre", "Can ve Zeynep", "Elif ve Zeynep", "Can ve Emre"], "A", "orta", "Tip4b", "görselli + sınıflama", "resim", f"gorseller/{T}_06.svg", "a",
           "Kitap, harita, gazete gibi kâğıda basılmış kaynaklar basılı kaynaktır.", "Elif kâğıt bir haritayı, Emre gazeteyi kullanmaktadır; ikisi de basılı kaynaktır. Can dedesini dinlemektedir (sözlü kaynak), Zeynep tablet kullanmaktadır (dijital kaynak). Cevap A.",
           {"B": "Can sözlü, Zeynep dijital kaynak kullanır.", "C": "Zeynep dijital kaynak kullanır.", "D": "Can sözlü kaynak kullanır."}, cizim=cz("2×2", "Dört kaynak (V16)")))

G[f"{T}_07"] = vv("V17", bant={0: ["Sınır ilimiz:", "Edirne"], 1: ["Sınır illerimiz:", "Edirne, Kırklareli"], 2: ["Sınır illerimiz:", "Artvin, Ardahan"]}, zemin={0, 1, 2})
S.append(Q("Görselde bir öğrencinin üç komşu ülkenin Türkiye ile sınırı olan illerini kaydettiği defter sayfası verilmiştir.\n\nDefterdeki notlara göre aşağıdakilerden hangisi söylenebilir?",
           ["Artvin, Yunanistan ile sınırdır.", "Kırklareli, Gürcistan ile sınırdır.", "Ardahan, Bulgaristan ile sınırdır.", "Edirne, hem Yunanistan hem Bulgaristan ile sınırdır."], "D", "orta", "Tip3e", "görselli + çıkarım", "belge", f"gorseller/{T}_07.svg", "ç",
           "Kaydedilen bilgiler karşılaştırılarak yeni sonuçlara ulaşılabilir.", "Şekiller sırasıyla Yunanistan, Bulgaristan ve Gürcistan'dır. Edirne hem Yunanistan'ın hem Bulgaristan'ın satırında yer alır. Cevap D.",
           {"A": "Artvin, Gürcistan'ın satırındadır.", "B": "Kırklareli, Bulgaristan'ın satırındadır.", "C": "Ardahan, Gürcistan'ın satırındadır."}, cizim=cz("defter", "Sınır illeri notları (V17)")))

G[f"{T}_08"] = tablo_svg(["Ülke", "1. kaynak", "2. kaynak"], [["Gürcistan", "Tiflis", "Tiflis"], ["Ermenistan", "Erivan", "Erivan"], ["İran", "Tahran", "Tebriz"], ["Irak", "Bağdat", "Bağdat"]], genis=[340, 330, 330], ust="İki kaynakta bulunan başkentler")
S.append(Q("Tabloda bir öğrencinin dört komşu ülkenin başkentini iki farklı kaynakta araştırdığında bulduğu bilgiler verilmiştir.\n\nÖğrencinin hangi ülkenin bilgisini üçüncü bir kaynakla kontrol etmesi gerekir ve doğru bilgi nedir?",
           [["Gürcistan", "Tiflis"], ["Irak", "Bağdat"], ["İran", "Tahran"], ["İran", "Tebriz"]], "C", "orta", "Tip5d", "tablolu + doğrulama + sütunlu", "tablo", f"gorseller/{T}_08.svg", "c",
           "Kaynaklar arasında farklılık olan bilgiler üçüncü bir güvenilir kaynakla kontrol edilir.", "İki kaynakta yalnızca İran'ın başkenti farklı yazılmıştır. Üçüncü bir kaynakla kontrol edildiğinde İran'ın başkentinin Tahran olduğu görülür; Tebriz İran'ın başka bir şehridir. Cevap C.",
           {"A": "Gürcistan'ın bilgisi iki kaynakta aynıdır.", "B": "Irak'ın bilgisi iki kaynakta aynıdır.", "D": "Tebriz İran'ın başkenti değildir."}, sutun=["Ülke", "Doğru bilgi"], cizim=cz("tablo", "İki kaynak karşılaştırması", "kod (svg)")))

G[f"{T}_09"] = daire_grafik("Ali'nin araştırma süresi (toplam 60 dakika)", ["Kaynak belirleme: 10 dk", "Bilgiyi bulma: 30 dk", "Doğrulama: 10 dk", "Kaydetme: 10 dk"], [10, 30, 10, 10])
S.append(Q("Grafikte Ali'nin komşu ülkelerle ilgili araştırmasında her aşamaya ayırdığı süre verilmiştir.\n\nGrafiğe göre Ali, toplam sürenin yarısını hangi aşamada geçirmiştir?",
           ["Kaynak belirleme", "Bilgiyi bulma", "Doğrulama", "Kaydetme"], "B", "kolay", "Tip5c", "grafikli + oran", "grafik", f"gorseller/{T}_09.svg", "b",
           "Daire grafiğinde dairenin yarısı toplamın yarısını gösterir.", "Toplam süre 60 dakikadır; yarısı 30 dakikadır. Ali 30 dakikayı bilgiyi bulma aşamasında geçirmiştir. Cevap B.",
           {"A": "10 dakika, toplamın altıda biridir.", "C": "10 dakika, toplamın altıda biridir.", "D": "10 dakika, toplamın altıda biridir."}, cizim=cz("daire grafiği", "10-30-10-10", "kod (svg)")))

S.append(Q("Bir öğrenci, komşu ülkeler hakkında topladığı bilgileri kaydetmek için şu yolları düşünmüştür:\n\nI. Bilgileri ülke, başkent ve dil sütunlarından oluşan bir tabloya yazmak\nII. Her ülke için bir kavram haritası hazırlamak\nIII. Bilgileri doğrulamadan hemen deftere geçirmek\n\nBu yollardan hangileri bilgileri doğru ve düzenli kaydetmeye örnektir?",
           ["I ve II", "Yalnız I", "I ve III", "II ve III"], "A", "orta", "Tip1", "öncüllü + bağlam", "metin", None, "ç",
           "Bilgiler doğrulandıktan sonra tablo, kavram haritası gibi düzenli biçimlerde kaydedilir.", "Tablo (I) ve kavram haritası (II) bilgileri düzenli kaydetmeyi sağlar. Doğrulanmamış bilgiyi kaydetmek (III) yanlış bilgilerin kaydedilmesine yol açabilir. Cevap A.",
           {"B": "II de düzenli bir kayıt yoludur.", "C": "III doğru bir kayıt yolu değildir.", "D": "III doğru bir kayıt yolu değildir."}))

S.append(Q("Bilgi toplama sürecinin ilk aşaması, hangi kaynaklardan yararlanılacağını belirlemektir.\n\nAşağıdakilerden hangisi kaynak belirleme aşamasına örnektir?",
           ["Ansiklopediden okuduğu Yunanistan bilgilerini bir tabloya düzenli olarak yazmak", "Atlasta bulduğu başkent bilgisini resmî bir internet sitesinde kontrol etmek", "Kütüphanedeki atlasın dizininden Bulgaristan'ın bulunduğu sayfayı açmak", "Araştırmaya başlamadan önce işine yarayacak kitapların ve sitelerin listesini yapmak"], "D", "orta", "Tip3c", "uzun şıklı + bağlam", "metin", None, "a",
           "Kaynak belirleme, araştırmaya başlamadan önce hangi kaynakların kullanılacağına karar vermektir.", "Kitapların ve sitelerin listesini yapmak kaynak belirlemedir. Diğer seçenekler sırasıyla kaydetme, doğrulama ve bilgiyi bulma aşamalarıdır. Cevap D.",
           {"A": "Bu, kaydetme aşamasıdır.", "B": "Bu, doğrulama aşamasıdır.", "C": "Bu, bilgiyi bulma aşamasıdır."}))

S.append(Q("Zehra, İran'ın kıyısı olduğu denizleri araştırmıştır. Atlas, ansiklopedi ve resmî bir internet sitesi olmak üzere üç farklı kaynakta da İran'ın Hazar Denizi'ne kıyısı olduğu bilgisini bulmuştur.\n\nZehra'nın bu bilgiyle ilgili ulaşabileceği en doğru sonuç aşağıdakilerden hangisidir?",
           ["Bilgi tek bir kaynakta yazsaydı da aynı derecede güvenilir olurdu.", "Bilgiyi kaydetmeden önce dördüncü bir kaynağa bakması zorunludur.", "Bilgi farklı güvenilir kaynaklarla doğrulandığı için güvenle kaydedilebilir.", "Üç kaynağın aynı bilgiyi vermesi bilginin yanlış olduğunu gösterir."], "C", "orta", "Tip3j", "bağlam + sonuç çıkarma", "metin", None, "c",
           "Farklı güvenilir kaynakların aynı bilgiyi vermesi bilginin doğruluğunu destekler.", "Üç farklı güvenilir kaynakta aynı bilgi bulunmuştur. Bu, bilginin doğrulandığını gösterir ve bilgi güvenle kaydedilebilir. Cevap C.",
           {"A": "Tek kaynak yanlış bilgi içerebilir.", "B": "Üç güvenilir kaynak yeterlidir.", "D": "Kaynakların aynı bilgiyi vermesi doğruluğu destekler."}))

S.append(Q("Bir öğretmen, öğrencilerinden komşu ülkeler hakkında internetten bilgi toplamalarını istemiştir.\n\nÖğrencilerin internetten bilgi toplarken aşağıdakilerden hangisini yapması doğru DEĞİLDİR?",
           ["Yazarı belli olmayan bir sitedeki bilgiyi kontrol etmeden doğru kabul etmek", "Resmî kurumların internet sitelerini tercih etmek", "Sitedeki bilginin ne zaman yazıldığına bakmak", "Bulduğu bilgiyi başka bir kaynakla karşılaştırmak"], "A", "kolay", "Tip3g", "olumsuz + bağlam", "metin", None, "c",
           "İnternetteki her bilgi doğru değildir; kaynağın güvenilirliği kontrol edilir.", "Yazarı belli olmayan bir sitedeki bilgi yanlış olabilir; kontrol edilmeden kabul edilmemelidir. Diğer davranışlar güvenilir bilgiye ulaşmayı sağlar. Cevap A.",
           {"B": "Resmî siteler güvenilirdir.", "C": "Tarihe bakmak güncelliği gösterir.", "D": "Karşılaştırmak doğrulamadır."}, kok_tipi="olumsuz"))

S.append(Q("Bir öğrenci, doğu komşularımızın başkentlerini kaydetmektedir.\n\nGürcistan, Ermenistan ve Azerbaycan'ın başkentleri sırasıyla aşağıdakilerin hangisinde doğru verilmiştir?",
           ["Erivan, Tiflis, Bakü", "Bakü, Erivan, Tiflis", "Tiflis, Bakü, Erivan", "Tiflis, Erivan, Bakü"], "D", "kolay", "Tip2a", "eşleştirme + bilgi", "metin", None, "b",
           "Gürcistan'ın başkenti Tiflis, Ermenistan'ın Erivan, Azerbaycan'ın Bakü'dür.", "Gürcistan–Tiflis, Ermenistan–Erivan, Azerbaycan–Bakü eşleşmesi doğrudur. Cevap D.",
           {"A": "Gürcistan ile Ermenistan'ın başkentleri ters yazılmıştır.", "B": "Başkentler yanlış sıralanmıştır.", "C": "Ermenistan ile Azerbaycan'ın başkentleri ters yazılmıştır."}))

yaz_set(KAZ, T, BAS + "Test 04", OC, S, G)
