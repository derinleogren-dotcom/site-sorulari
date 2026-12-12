from s6_1_1_ortak import *
G = {}; S = []; T = "T06"

G[f"{T}_01"] = vv("V02", bant={0: "Eylül", 1: "Ekim"})
S.append(Q("Görselde Ali'nin eylül ve ekim aylarında sınıfındaki durumu gösterilmiştir. Ekim ayındaki görselde Ali'nin yakasında sınıf başkanı rozeti vardır.\n\nAli'nin sınıftaki rolünün değişmesinin en olası nedeni aşağıdakilerden hangisidir?",
           ["Ali'nin başka bir okula taşınması", "Ali'nin yaşının bir artması", "Sınıf arkadaşlarının yaptığı seçim", "Ali'nin ailesine yeni bir üye katılması"], "C", "kolay", "Tip3j", "görselli + neden", "resim", f"gorseller/{T}_01.svg", "a",
           "Sınıf başkanlığı seçimle kazanılan bir roldür.", "Sınıf başkanları sınıf arkadaşlarının oylarıyla seçilir; Ali ekimde yapılan seçimle başkan olmuştur. Cevap C.",
           {"A": "Ali iki görselde de aynı sınıftadır.", "B": "Yaşın artması başkanlık kazandırmaz.", "D": "Aile grubundaki değişiklik sınıftaki rolü değiştirmez."}, cizim=cz("önce/sonra", "Ali öğrenci → başkan (V02)")))

G[f"{T}_02"] = vv("V03", bant={0: "Geçen yıl", 1: "Bu yıl"})
S.append(Q("Görselde okul futbol takımının geçen yılki ve bu yılki durumundan birer an gösterilmiştir. Geçen yıl takımda oyuncu olan Defne bu yıl kaptan olmuş; takıma yeni katılan küçük bir öğrenciye yol göstermektedir.\n\nYeni katılan öğrencinin birkaç yıl sonra bu takımda üstlenebileceği rolle ilgili en uygun önerme aşağıdakilerden hangisidir?",
           ["Deneyim kazanarak takımın kaptanı olabilir.", "Takıma katıldığı için hemen antrenör olur.", "Takımda hiçbir zaman farklı bir rol üstlenemez.", "Defne'nin takımdaki rolü ona doğuştan geçer."], "A", "orta", "Tip3k", "görselli + gelecek önermesi", "resim", f"gorseller/{T}_02.svg", "ç",
           "Gruptaki deneyim, gelecekte daha fazla sorumluluk gerektiren rollerin önünü açar.", "Defne de önce oyuncuydu, deneyim kazanınca kaptan oldu. Yeni öğrenci de zamanla deneyim kazanarak kaptan olabilir. Cevap A.",
           {"B": "Antrenörlük yetişkin ve uzman birinin rolüdür.", "C": "Roller zamanla değişebilir.", "D": "Kaptanlık doğuştan geçmez."}, cizim=cz("önce/sonra", "Yeni oyuncu (V03)")))

G[f"{T}_03"] = vv("V07", bant={0: "4", 1: "Hayat evrelerine göre dâhil olunan grup sayısı"})
S.append(Q("Grafikte bir insanın hayat evrelerine göre dâhil olduğu grup sayısı gösterilmiştir. Sütunların altındaki figürler soldan sağa çocukluk, okul çağı, yetişkinlik ve yaşlılık evrelerini simgelemektedir. Kesik çizgiler 2'şer grupluk aralıkları göstermektedir.\n\nGrafiğe göre okul çağında dâhil olunan grup sayısı, çocukluk evresine göre nasıl değişmiştir?",
           ["Yarıya inmiştir.", "Aynı kalmıştır.", "3 katına çıkmıştır.", "2 katına çıkmıştır."], "D", "orta", "Tip5a", "grafikli + işlem", "grafik", f"gorseller/{T}_03.svg", "c",
           "Okula başlamakla birlikte kişinin dâhil olduğu grup sayısı artar.", "Çocukluk sütunu 2'de, öğrencilik sütunu 4'te bitmektedir. 4, 2'nin 2 katıdır. Cevap D.",
           {"A": "Öğrencilikte sayı artmıştır.", "B": "Sütunların boyları farklıdır.", "C": "3 katı için 6 olmalıydı."}, cizim=cz("sütun grafiği", "Evrelere göre grup sayısı (V07)")))

G[f"{T}_04"] = vv("V09", bant={0: ["Öğretmendim,", "şimdi emekliyim."], 1: ["Oyuncuydum,", "şimdi antrenörüm."], 2: ["Oyuncuyum,", "antrenör olacağım."]})
S.append(Q("Görselde bir ailenin dede, baba ve çocuk olmak üzere üç kuşağının konuşmaları verilmiştir. Baba, çocukken oynadığı mahalle takımının bugün antrenörüdür; çocuk da aynı takımda oynamaktadır.\n\nBabanın konuşmasında anlattığı değişim aşağıdakilerden hangisine örnektir?",
           ["Bir gruptan ayrılıp hiçbir gruba katılmamaya", "Aynı grupta kalarak farklı bir rol üstlenmeye", "Doğuştan kazanılan bir rolün sona ermesine", "Taşınma nedeniyle yeni bir gruba katılmaya"], "B", "orta", "Tip3e", "görselli + sınıflama", "resim", f"gorseller/{T}_04.svg", "c",
           "Kişi aynı grupta kalarak farklı rollere geçebilir.", "Baba çocukken mahalle takımında oyuncuydu, şimdi aynı takımın antrenörüdür. Aynı grupta rolü değişmiştir. Cevap B.",
           {"A": "Baba takımda kalmıştır.", "C": "Oyunculuk doğuştan kazanılmaz.", "D": "Taşınmadan söz edilmez."}, cizim=cz("görüş balonları", "Üç kuşak (V09)")))

G[f"{T}_05"] = vv("V10", bant=N4)
S.append(Q("Görseldeki akışta bir insanın hayatındaki dört dönem numaralı nesnelerle simgelenmiştir: 1 okul çantası, 2 kitap yığını, 3 beyaz önlük, 4 satranç takımı. Akışa \"bebek arabası\" simgesiyle yeni bir kutu eklenecektir.\n\nBu kutu akışın neresine eklenmelidir?",
           ["1'den önce", "1 ile 2 arasına", "2 ile 3 arasına", "4'ten sonra"], "A", "kolay", "Tip3i", "görselli + sıralama", "şema", f"gorseller/{T}_05.svg", "b",
           "Hayat evreleri bebeklik ve çocuklukla başlar.", "Bebek arabası bebeklik dönemini simgeler; bu dönem okul çağından önce gelir. Kutu 1'den önce eklenmelidir. Cevap A.",
           {"B": "Bebeklik okul çağından sonra gelmez.", "C": "Bebeklik yükseköğrenimden sonra gelmez.", "D": "Bebeklik emeklilikten sonra gelmez."}, cizim=cz("akış", "Çanta → kitaplar → önlük → satranç (V10)")))

G[f"{T}_06"] = vv("V11", bant={0: "Zeynep", 1: "Emre", 2: "Can", 3: "Elif", 4: "Öğretmen"})
S.append(Q("Görselde 6/B sınıfında sınıf başkanı seçimi yapılmaktadır. Yakalarında rozet bulunan Zeynep ve Emre adaydır; Can ile Elif oy kullanacaktır; öğretmen seçimi yönetmektedir.\n\nSeçim sonuçlandığında görseldeki kişilerden hangilerinin sınıftaki rolünün değişmesi mümkündür?",
           ["Yalnız öğretmenin", "Can ile Elif'in", "Zeynep ile Emre'nin", "Hiçbirinin"], "C", "orta", "Tip3c", "görselli + varsayım", "resim", f"gorseller/{T}_06.svg", "a",
           "Seçim, adaylardan birine yeni bir rol kazandırır.", "Seçimi adaylardan biri kazanacak ve öğrencilik rolüne başkanlık eklenecektir. Seçmenlerin ve öğretmenin rolü değişmez. Cevap C.",
           {"A": "Öğretmenin rolü değişmez.", "B": "Seçmenler aday değildir.", "D": "Adaylardan biri başkan olacaktır."}, cizim=cz("sahne", "Seçim (V11)")))

G[f"{T}_07"] = sutun_grafik("Bir köyde çiftçilikle uğraşanların sayısı", ["1995", "2005", "2015", "2025"], [120, 90, 60, 40], eksen="Kişi sayısı", ymax=140, adim=20, deger_yaz=True)
S.append(Q("Grafikte bir köyde çiftçilikle uğraşan kişilerin yıllara göre sayısı verilmiştir.\n\nGrafikteki değişimin en olası nedeni aşağıdakilerden hangisidir?",
           ["Köyde yaşayanların hiçbirinin meslek grubuna dâhil olmaması", "Köyden kente göç edenlerin başka meslek gruplarına geçmesi", "Köyde çiftçilerin sayısının her yıl artması", "Çiftçiliğin doğuştan kazanılan bir rol olması"], "B", "orta", "Tip5b", "grafikli + neden", "grafik", f"gorseller/{T}_07.svg", "d",
           "Göç ve toplumsal değişme, kişilerin meslek gruplarını değiştirir.", "Çiftçi sayısı 120'den 40'a düşmüştür. Köyden kente göç eden pek çok kişi fabrika, ticaret gibi başka meslek gruplarına geçmiştir. Cevap B.",
           {"A": "Köyde yaşayanlar da meslek gruplarına dâhildir.", "C": "Grafikte azalma vardır.", "D": "Meslek rolleri sonradan kazanılır."}, cizim=cz("sütun grafiği", "120-90-60-40", "kod (svg)")))

S.append(Q("Yaşlılık evresinde de kişi pek çok gruba dâhil olabilir.\n\nAşağıdakilerden hangisi yaşlılık evresinde dâhil olunan gruplara örnek DEĞİLDİR?",
           ["Emekliler derneği", "Torunlarıyla birlikte geniş aile", "İlkokul 1. sınıf öğrencileri", "Mahalledeki satranç grubu"], "C", "kolay", "Tip3a", "olumsuz + örnek", "metin", None, "b",
           "Her hayat evresine özgü gruplar vardır.", "İlkokul 1. sınıf öğrencileri çocukluk evresindeki bir gruptur. Emekliler derneği, geniş aile ve satranç grubu yaşlılıkta dâhil olunabilecek gruplardır. Cevap C.",
           {"A": "Emekliler derneği yaşlılıkta dâhil olunan bir gruptur.", "B": "Yaşlılar torunlarıyla geniş ailede yaşayabilir.", "D": "Yaşlılar mahalledeki gruplara katılabilir."}, kok_tipi="olumsuz"))

G[f"{T}_09"] = tablo_svg(["Olay", "Grup", "Kazanılan rol"], [["Kardeşi doğdu.", "Aile", "Abla"], ["Ortaokula başladı.", "Okul", "Ortaokul öğrencisi"], ["Kaptan seçildi.", "Voleybol takımı", "Kaptan"], ["Yeni bir mahalleye taşındı.", "Aile", "Komşu"]], genis=[360, 300, 340], ust="Defne'nin tablosu")
S.append(Q("Defne, son iki yılda yaşadığı değişiklikleri tabloya yazmıştır. Öğretmeni, bir satırda grubun yanlış yazıldığını söylemiştir.\n\nHatalı satır aşağıdakilerden hangisidir?",
           ["1. satır", "2. satır", "3. satır", "4. satır"], "D", "orta", "Tip3d", "tablolu + hata bulma", "tablo", f"gorseller/{T}_09.svg", "b",
           "Komşuluk rolü mahalle grubunda üstlenilir.", "Yeni bir mahalleye taşınan Defne, mahalle grubunda komşu rolünü kazanır; grup \"Aile\" değil \"Mahalle\" olmalıdır. Cevap D.",
           {"A": "Abla rolü aile grubundadır.", "B": "Ortaokul öğrenciliği okul grubundadır.", "C": "Kaptanlık takım grubundadır."}, cizim=cz("tablo", "Hatalı grup", "kod (svg)")))

S.append(Q("Rollerin zaman içinde değişmesiyle ilgili şu yargılar verilmiştir:\n\nI. Yeni bir rol kazanmak yeni sorumluluklar da getirir.\nII. Evlat olmak gibi bazı roller hayat boyu sürer.\nIII. Kişi aynı anda yalnızca tek bir role sahip olabilir.\n\nBu yargılardan hangileri doğrudur?",
           ["I ve II", "Yalnız I", "II ve III", "I, II ve III"], "A", "orta", "Tip1", "öncüllü + değerlendirme", "metin", None, "d",
           "Roller sorumluluk getirir; bazı roller değişmez; kişi aynı anda birçok rol üstlenir.", "Yeni rol yeni sorumluluk getirir (I) ve evlat olmak hayat boyu sürer (II). Kişi aynı anda öğrenci, evlat, kardeş, oyuncu olabilir; III yanlıştır. Cevap A.",
           {"B": "II de doğrudur.", "C": "III yanlıştır.", "D": "III yanlıştır."}))

G[f"{T}_11"] = kartlar([("1", "Ece yüzme takımını bıraktı.", {}), ("2", "Kulübün sekreteri olan Bora başkan seçildi.", {}), ("3", "Tuna izci grubuna yazıldı.", {})], sutun=3, numara=False, baslik="Üç değişiklik")
S.append(Q("Görseldeki kartlarda üç öğrencinin gruplarında olan değişiklikler verilmiştir. Aşağıda ise değişiklik türleri harflerle sıralanmıştır.\n\na) Yeni bir gruba katılma\nb) Bir gruptan ayrılma\nc) Aynı grupta rolün değişmesi\n\nKartlar ile değişiklik türleri aşağıdakilerin hangisinde doğru eşleştirilmiştir?",
           ["1-a, 2-c, 3-b", "1-c, 2-b, 3-a", "1-b, 2-a, 3-c", "1-b, 2-c, 3-a"], "D", "kolay", "Tip2c", "görselli + eşleştirme", "kart", f"gorseller/{T}_11.svg", "c",
           "Gruplardaki değişiklikler katılma, ayrılma ve rol değişmesi biçiminde olabilir.", "Ece takımdan ayrılmıştır (b), Bora aynı kulüpte sekreterlikten başkanlığa geçmiştir (c), Tuna yeni bir gruba katılmıştır (a). Cevap D.",
           {"A": "Ayrılma ile katılma yer değiştirmiştir.", "B": "Üç eşleştirme de kaymıştır.", "C": "Bora ile Tuna yer değiştirmiştir."}, cizim=cz("kartlar", "Üç değişiklik", "kod (svg)")))

S.append(Q("Bir ilçede emekli öğretmenler \"Okuma Saati\" adlı bir gönüllü grup kurdu. Grup üyeleri her hafta köy okullarına giderek öğrencilere kitap okuyor ve kütüphane kurulmasına yardım ediyor. Grubun kurucularından Ayten Hanım, \"Sınıflardan ayrıldık ama çocuklardan ayrılmadık.\" diyor.\n\nBu metinden çıkarılabilecek en doğru sonuç aşağıdakilerden hangisidir?",
           ["Emekli olan kişiler hiçbir yeni gruba katılmak istemez ve evde kalır.", "Kişi emekli olsa da deneyimiyle yeni bir grupta rol alabilir.", "Emekli öğretmenler okullarda yeniden kadrolu öğretmen olarak işe başlamıştır.", "Gönüllü gruplara yalnızca okulda okuyan öğrenciler üye olabilir."], "B", "orta", "Tip3f", "uzun şıklı + bağlam", "metin", None, "d",
           "Bir grubun bitmesi kişinin topluma katkısını bitirmez; yeni gruplarda yeni roller alınabilir.", "Öğretmenler emeklilikle okuldaki rollerini bırakmış, ama gönüllü bir grup kurarak deneyimlerini kullandıkları yeni bir rol üstlenmiştir. Cevap B.",
           {"A": "Emekli öğretmenler yeni bir grup kurmuştur.", "C": "Gönüllü olarak gitmektedirler, kadrolu değildirler.", "D": "Grubun üyeleri emekli öğretmenlerdir."}))

S.append(Q("Türkiye'de zorunlu eğitim süresi, geçmişte 5 yıl iken bugün 12 yıla çıkmıştır.\n\nBu değişikliğin çocukların dâhil olduğu gruplara etkisi aşağıdakilerden hangisi olmuştur?",
           ["Çocukların okul grubunda öğrenci olarak geçirdiği süre uzamıştır.", "Çocuklar okul grubuna hiç katılmamaya başlamıştır.", "Çocukların aile grubundaki rolleri sona ermiştir.", "Çocuklar daha erken yaşta meslek gruplarına katılmıştır."], "A", "zor", "Tip3b", "bağlam + çıkarım", "metin", None, "a",
           "Toplumsal düzenlemeler kişilerin grup ve rollerinin süresini etkiler.", "Zorunlu eğitimin 12 yıla çıkması, çocukların okulda öğrenci rolünde daha uzun süre kalmasını sağlamıştır. Cevap A.",
           {"B": "Zorunlu eğitim okula katılmayı artırır.", "C": "Aile rolleri sürer.", "D": "Okulda daha uzun kaldıkları için meslek gruplarına daha geç katılırlar."}))

S.append(Q("Sınıfta \"Gelecekteki Ben\" etkinliği yapılmıştır.\n\nAşağıdaki önermelerden hangisi gelecekte gerçekleşebilir?",
           ["\"Gelecekte dedemin babası olacağım.\"", "\"Büyüyünce yeniden ilkokul birinci sınıfa başlayıp çocuk olacağım.\"", "\"Üniversitede bir öğrenci topluluğuna katılabilirim.\"", "\"Doğduğum ailenin yerine başka bir aileye yeniden doğacağım.\""], "C", "kolay", "Tip4d", "bağlam + önerme", "metin", None, "ç",
           "Gelecekle ilgili önermeler gerçekleşebilir olmalıdır.", "Üniversitede öğrenci topluluklarına katılmak gelecekte mümkündür. Diğer önermeler hayat evrelerinin ve aile ilişkilerinin doğasına aykırıdır. Cevap C.",
           {"A": "Kuşaklar arası ilişki tersine dönmez.", "B": "Çocukluğa geri dönülmez.", "D": "Doğuştan kazanılan aile değişmez."}))

yaz_set(KAZ, T, BAS + "Test 06", OC, S, G)
