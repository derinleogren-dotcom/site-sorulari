from s7_1_2_ortak import *
G = {}; S = []; T = "O3"

G[f"{T}_01"] = vv("V04")
S.append(OQ("Görselde bir şehir otobüsünün orta kapısında açılan rampa gösterilmiştir. İki öğrencinin yorumu şöyledir:\n\nAli: \"Bu rampa yalnızca tekerlekli sandalye kullananların işine yarar.\"\nElif: \"Bu rampa başka yolcuların da işine yarar.\"\n\nAşağıdaki soruları cevaplayınız.",
            [("a", "Hangi öğrencinin yorumu doğrudur?", "Elif (4).", 4, "a"),
             ("b", "Seçiminizi, rampadan yararlanabilecek İKİ farklı yolcu grubu örneğiyle açıklayınız.", "Her yolcu grubu 3 puan: bebek arabalı aileler, yaşlılar, koltuk değneği kullananlar, büyük bavul taşıyanlar.", 6, "a"),
             ("c", "Toplu taşımada fırsat eşitliği için yeni bir fikir yazınız.", "Uygulanabilir bir fikir (4): sesli ve yazılı durak anonsu, kabartma yazılı durak tabelası, araçlarda öncelikli alan.", 4, "c")],
            "orta", "K13", f"gorseller/{T}_01.svg", "resim", "Erişilebilir düzenlemeler toplumun tamamına yarar.", "", cizim=cz("sahne", "Otobüs rampası (V04)")))

G[f"{T}_02"] = vv("V05", bant={0: "a", 1: "b", 2: "c", 3: "d", 4: "e", 5: "f"})
S.append(OQ("Görselde kabartma (Braille) alfabesinin ilk harfleri verilmiştir. Her hücrede iki sütun ve üç satır hâlinde altı nokta yeri bulunur. Sol sütundaki noktalar yukarıdan aşağıya 1, 2, 3; sağ sütundakiler 4, 5, 6 olarak numaralandırılır. a harfi 1; b harfi 1 ve 2; c harfi 1 ve 4; d harfi 1, 4 ve 5 numaralı noktalarla yazılır. e ve f harflerinin hücreleri boş bırakılmıştır.\n\nAşağıdaki soruları cevaplayınız.",
            [("a", "e harfi 1 ve 5; f harfi 1, 2 ve 4 numaralı noktalarla yazılır. Görseldeki boş e ve f hücrelerinde kabarık olması gereken noktaları boyayınız.", "e: sol sütunun üst satırı ve sağ sütunun orta satırı (2). f: sol sütunun üst ve orta satırı, sağ sütunun üst satırı (2).", 4, "b"),
             ("b", "Kabartma alfabenin fırsat eşitliğine katkısını açıklayınız ve kabartma yazının okulunuzda kullanılabileceği bir yer önerisi yazınız.", "Katkı (6): görme yetersizliği olan bireylerin dokunarak okuyup yazmasını sağlar; böylece eğitimde, bilgiye ulaşmada ve günlük hayatta (ilaç kutusu, asansör düğmesi) bağımsızlık kazanırlar. Öneri (4): sınıf ve kat tabelaları, kantin menüsü, kütüphane rafları, asansör düğmeleri.", 10, "c")],
            "zor", "K9", f"gorseller/{T}_02.svg", "kart", "Kabartma alfabe bilgiye erişimde fırsat eşitliği sağlar.", "", cizim=cz("kartlar", "Kabartma alfabe (V05)")))

G[f"{T}_03"] = v08(["1", "2", "3", "4"], fs=44)
S.append(OQ("Görselde Can ile Elif'in sınıfının fikir panosu gösterilmiştir. Panodaki notlar 1'den 4'e kadar numaralandırılmıştır. Fikirlerinizi not numaralarıyla aşağıdaki boşluğa yazınız.\n\nAşağıdaki soruları cevaplayınız.",
            [("a", "Numaralı notların her birine, okulunuzu özel gereksinimli öğrenciler için daha erişilebilir yapacak birer fikir yazınız. DÖRT fikir de birbirinden farklı olmalı ve en az üç farklı gereksinime (görme, işitme, bedensel vb.) yönelik olmalıdır.", "Her uygun fikir 3 puan: sınıf kapılarının genişletilmesi, okul zilinde ışıklı uyarı, kantinde kabartma menü, kütüphanede sesli kitap köşesi, işaret dili kulübü, bahçe yollarının düzleştirilmesi. Üç farklı gereksinime yönelik değilse 2 puan düşülür. Aynı fikrin tekrarı ya da setteki başka maddelerde geçen düzenlemelerin aynen yazılması o fikre 1 puan verir.", 12, "c"),
             ("b", "Yazdığınız fikirlerden birini okul yönetimine öneren kısa bir cümle yazınız.", "Saygılı ve açık bir öneri cümlesi: \"Okul zilimize ışıklı uyarı eklenmesini öneriyoruz; böylece işitme yetersizliği olan arkadaşlarımız da zili fark edebilir.\" (2).", 2, "c")],
            "orta", "K7", f"gorseller/{T}_03.svg", "resim", "Yeni fikirler farklı gereksinimler düşünülerek üretilir.", "", cizim=cz("sahne + notlar", "Fikir panosu (V08)")))

G[f"{T}_04"] = v11(["Kitap okuma", "Afiş hazırlama", "Resim", "Spor"], not_="Her simge 2, yarım simge 1 öğrenciyi göstermektedir.")
S.append(OQ("Bir okulda düzenlenen farkındalık haftasında öğrenciler, özel gereksinimli arkadaşlarıyla birlikte yapılacak etkinliklere gönüllü olmuştur. Resimli grafikte her simge 2 öğrenciyi, yarım simge 1 öğrenciyi göstermektedir.\n\nAşağıdaki soruları cevaplayınız.",
            [("a", "Her etkinliğe kaç öğrencinin gönüllü olduğunu yazınız.", "Kitap okuma 8, afiş hazırlama 6, resim 5, spor 7 (her biri 1 puan).", 4, "b"),
             ("b", "Toplam gönüllü öğrenci sayısını bulunuz.", "26 (2).", 2, "b"),
             ("c", "En az gönüllünün olduğu etkinliğe özel gereksinimli öğrencilerin de katılabilmesi ve katılımın artması için İKİ öneri yazınız.", "Resim etkinliği için her uygun öneri 4 puan: kabartma boyalarla dokunarak resim yapma, masaların tekerlekli sandalyeye uygun yükseklikte olması, özel gereksinimli bir sanatçının davet edilmesi, etkinliği tanıtan afişler. a'da en azı yanlış belirlese de seçtiği etkinliğe uygun öneriler puan alır.", 8, "c")],
            "orta", "K10", f"gorseller/{T}_04.svg", "grafik", "Resimli grafikte simge sayısı anahtarla çarpılır.", "", cizim=cz("resimli grafik", "Gönüllüler (V11)")))

G[f"{T}_05"] = tablo_svg(["Düzenleme", "Yararlanan bireyler"], [["Sesli betimleme", "İşitme yetersizliği olanlar"], ["Altyazı", "Görme yetersizliği olanlar"], ["Rampa", "Bedensel yetersizliği olanlar"], ["Işıklı kapı zili", "?"]], genis=[300, 420], ust="Kerem'in tablosu")
S.append(OQ("Kerem, bazı düzenlemeleri ve bunlardan yararlanan bireyleri tabloya yazmıştır. Ancak iki satırda hata yapmış, son satırın yararlanan bireyler kısmına da soru işareti koymuştur.\n\nAşağıdaki soruları cevaplayınız.",
            [("a", "Hatalı iki satırı bulunuz ve doğru biçimde yazınız.", "Sesli betimleme: görme yetersizliği olanlar (4). Altyazı: işitme yetersizliği olanlar (4).", 8, "b"),
             ("b", "Soru işaretli yere ne yazılmalıdır?", "İşitme yetersizliği olanlar (4).", 4, "b")],
            "orta", "K1", f"gorseller/{T}_05.svg", "tablo", "Her düzenleme belli bir gereksinime yanıt verir.", "", cizim=cz("tablo", "Kerem'in tablosu", "kod (svg)")))

G[f"{T}_06"] = tablo_svg(["Parktaki düzenleme", "Kimler için?"], [["", ""], ["", ""], ["", ""], ["", ""]], genis=[400, 400], ust="Engelsiz Park tablosu")
S.append(OQ("Aşağıdaki metni okuyunuz.\n\n\"Şehrimizde açılan Engelsiz Park'ta görme yetersizliği olan ziyaretçiler için sesli rehberler ve kabartma yazılı haritalar bulunmaktadır. Tekerlekli sandalye kullanan çocuklar için özel salıncaklar yapılmıştır. Parkın bilgi noktasında işaret dili bilen bir görevli çalışmaktadır.\"\n\nAşağıdaki soruyu cevaplayınız.",
            [("a", "Metindeki DÖRT düzenlemeyi ve bunların kimler için yapıldığını tabloya yazınız.", "Sesli rehber: görme (3). Kabartma yazılı harita: görme (3). Özel salıncak: tekerlekli sandalye kullanan çocuklar (3). İşaret dili bilen görevli: işitme (3). Her satırda düzenleme 1, yararlanan 2 puan.", 12, "b")],
            "kolay", "K3", f"gorseller/{T}_06.svg", "tablo", "Benzer girişimler düzenleme ve yararlanan grup bakımından incelenir.", "", cizim=cz("tablo", "Engelsiz Park", "kod (svg)")))

S.append(OQ("Aşağıda benzer bir girişimden yola çıkılarak üretilen bir fikir model olarak verilmiştir.\n\nModel: İncelediğim girişim: Bazı müzelerde eserlerin dokunarak incelenebilen kopyaları bulunur. · Kimlere yarar? Görme yetersizliği olan ziyaretçilere · Okulum için fikrim: Fen laboratuvarında dokunarak incelenebilen modeller bulundurulması\n\nAşağıdaki soruyu cevaplayınız.",
            [("a", "Siz de modele uygun olarak İKİ farklı girişim için \"İncelediğim girişim · Kimlere yarar? · Okulum için fikrim\" yazınız. Modeldeki girişimi kullanmayınız.", "Her şema 10 puan: gerçekçi bir girişim (3), doğru yararlanan grup (3), girişimden esinlenen ve okula uygulanabilir bir fikir (4). Örnek: Girişim: işaret dili tercümanlı haber · İşitme yetersizliği olanlar · Fikrim: okul törenlerinde işaret dili tercümanı ya da ekranda altyazı. Modeldeki girişimi kullanan şema puan almaz. Setin diğer maddelerinde geçen girişimler kabul edilir; ancak fikir o maddedeki düzenlemeden farklı olmalıdır.", 20, "c")],
            "zor", "K18", None, "metin", "Benzer girişimler yeni fikirlere ilham verir.", ""))

yaz_set(KAZ, T, BAS + "OYSS 3", OC, S, G, oyss=True)
