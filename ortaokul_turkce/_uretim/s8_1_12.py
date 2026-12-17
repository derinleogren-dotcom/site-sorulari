"""8 · T.8.1.12 · Dinlediğinde düşünceyi geliştirme yollarını tespit etme."""
import sys; sys.path.insert(0, "/home/user/repo/ortaokul_turkce/_uretim")
from ortak8s import *
K = "T.8.1.12"; MET = "Dinlediklerinde/izlediklerinde başvurulan düşünceyi geliştirme yollarını tespit eder."; H = "1. Tema · düşünceyi geliştirme yolları (dinleme)"
TARIF = plan(K); kok, SET, V, W = kur(8, K, TARIF, {}); D = betim(K)
ILKE = "Örneklendirme bir düşünceyi somut örneklerle açıklamak; tanık gösterme bir uzmanın, ünlü birinin ya da olayın tanığının sözüne başvurmak; sayısal verilerden yararlanma ise düşünceyi istatistik, oran ve rakamlarla desteklemektir."
q, t = yapici(K, ILKE, "düşünceyi geliştirme yolları", D, V)
om = lambda z, v, g, tam, kis, tur="resim": M(z, tur, R + D[v].strip(), g, tam, kis, "Yanıt yok.", **W(v))
S = []
S.append(q("K", ["sağlık programı"], "V01", "", "<b>Doktorun ekrandaki grafikle konuşmasını desteklemesi hangi düşünceyi geliştirme yoludur?</b>",
  ["Sayısal verilerden yararlanma", "Tanık gösterme", "Örneklendirme", "Benzetme"], "Grafik.",
  {"B": "Değil.", "C": "Değil.", "D": "Değil."}, "K1 sayısal veri"))
S.append(q("O", ["radyo"], "V03", "Öğretmen: \"Mevlana'nın dediği gibi 'Ne olursan ol, yine gel.' Hoşgörü, bir arada yaşamanın temelidir.\"\n\n", "<b>Öğretmenin konuşmasında başvurduğu düşünceyi geliştirme yolu hangisidir?</b>",
  ["Tanık gösterme", "Sayısal verilerden yararlanma", "Örneklendirme", "Karşılaştırma"], "Alıntı.",
  {"B": "Değil.", "C": "Değil.", "D": "Değil."}, "K2 tanık gösterme"))
S.append(q("Z", ["sütun"], "V04", "", "<b>Grafiğe göre açık oturumda tanık gösterme yolu sayısal verilerden yararlanma yolundan kaç kez az kullanılmıştır?</b>",
  ["3", "9", "12", "6"], "12-9.",
  {"B": "Tanık.", "C": "Sayısal.", "D": "Benzetme."}, "K3 sütun fark", tur="grafikli"))
S.append(q("O", ["kart"], "V05", "Konuşmacı: \"Ülkemizde her yıl yaklaşık 30 milyon fidan dikiliyor.\"\n\n", "<b>Bu cümlede kullanılan yol görseldeki hangi kartla eşleşir?</b>",
  ["3. kart", "1. kart", "2. kart", "4. kart"], "Sayısal.",
  {"B": "Örnek.", "C": "Tanık.", "D": "Karşılaştırma."}, "K4 kart eşleştirme"))
S.append(q("K", ["itfaiyeci"], "V06", "", "<b>İtfaiyecinin kendi yaşadığı olayı anlatarak konuşmasını desteklemesi hangi yola örnektir?</b>",
  ["Tanık gösterme", "Sayısal verilerden yararlanma", "Tanımlama", "Benzetme"], "Olayın tanığı.",
  {"B": "Sayı yok.", "C": "Değil.", "D": "Değil."}, "K5 olay tanığı"))
S.append(q("Z", ["çizgi"], "V07", "", "<b>Belgeselde grafikteki verilerle desteklenebilecek en uygun düşünce hangisidir?</b>",
  ["Türkiye'de geri dönüşüm oranı yıllar içinde düzenli olarak artmıştır.", "Geri dönüşüm oranı 2021'de azalmıştır.", "Geri dönüşüm oranı her yıl aynıdır.", "Geri dönüşüm oranı 2019'da en yüksektir."], "12→22.",
  {"B": "Arttı.", "C": "Değişti.", "D": "En düşük."}, "K6 çizgi veri", tur="grafikli"))
S.append(q("O", ["açık oturum"], "V08", "", "<b>Açık oturumdaki üç konuşmacının balonlarına göre kullandıkları yollar sırasıyla hangisidir?</b>",
  ["Örneklendirme – tanık gösterme – sayısal veri", "Sayısal veri – örneklendirme – tanık gösterme", "Tanık gösterme – sayısal veri – örneklendirme", "Örneklendirme – sayısal veri – tanık gösterme"], "Meyve, tırnak, grafik.",
  {"B": "Bozuk.", "C": "Bozuk.", "D": "2-3 ters."}, "K7 sıralı eşleştirme"))
S.append(q("K", ["röportaj"], "V09", "Belgesel anlatıcısı: \"Köyün en yaşlısı Hasan Dede, 1970'teki büyük selin köyü nasıl etkilediğini şöyle anlatıyor...\"\n\n", "<b>Belgeselde Hasan Dede'nin anlattıklarına yer verilmesi hangi yola örnektir?</b>",
  ["Tanık gösterme", "Örneklendirme", "Sayısal verilerden yararlanma", "Benzetme"], "Tanık.",
  {"B": "Değil.", "C": "Yıl tek başına değil.", "D": "Değil."}, "K8 belgesel tanığı"))
S.append(q("Z", ["pasta"], "V11", "", "<b>Grafiğe göre belgeselde en az kullanılan yol ve oranı hangisidir?</b>",
  ["Tanık gösterme – %25", "Sayısal veri – %40", "Örneklendirme – %35", "Benzetme – %10"], "En küçük.",
  {"B": "En çok.", "C": "Orta.", "D": "Grafikte yok."}, "K9 pasta en az", tur="grafikli"))
S.append(q("O", ["okul radyosu"], "V12", "Can: \"Sağlıklı beslenmek için meyve tüketmeliyiz.\"\n\n", "<b>Can'ın düşünce balonundaki görseller bu düşünceyi hangi yolla geliştireceğini gösterir?</b>",
  ["Örneklendirme", "Tanık gösterme", "Sayısal verilerden yararlanma", "Karşılaştırma"], "Elma, portakal, muz.",
  {"B": "Değil.", "C": "Değil.", "D": "Değil."}, "K10 örneklendirme"))
S.append(q("K", ["slayt"], "V13", "", "<b>Öğretmenin sunumundaki 2. ve 3. slaytlar iddiayı hangi yollarla desteklemektedir?</b>",
  ["Sayısal veri ve tanık gösterme", "Örneklendirme ve benzetme", "Tanımlama ve karşılaştırma", "Benzetme ve sayısal veri"], "Grafik, tırnak.",
  {"B": "Değil.", "C": "Değil.", "D": "Yarı."}, "K11 slayt yolları"))
S.append(q("Z", ["gruplu sütun"], "V14", "", "<b>Grafikten çıkarılabilecek en doğru yargı hangisidir?</b>",
  ["Her iki sınıf düzeyinde de sayısal veriyle desteklenen görüşler dinleyiciyi en çok ikna etmiştir.", "Desteksiz görüşler en ikna edicidir.", "Örnekli görüşler tanıklı görüşlerden daha ikna edicidir.", "8. sınıflar her türde 7. sınıflardan daha çok ikna olmuştur."], "70 ve 74.",
  {"B": "Ters.", "C": "Ters.", "D": "Desteksiz/örnekli az."}, "K12 gruplu yorum", tur="grafikli"))
S.append(q("O", ["seminer"], "V15", "Astronot: \"Uzay istasyonunda geçirdiğim altı ayda, Dünya'nın atmosferinin ne kadar ince ve korunmaya muhtaç olduğunu kendi gözlerimle gördüm.\"\n\n", "<b>Astronotun konuşmasının dinleyiciyi etkilemesinin temel nedeni hangisidir?</b>",
  ["Kendi yaşadığı deneyime tanıklık ederek konuşması", "Sayısal veri kullanması", "Konuşmasını kısa tutması", "Perdede roket görseli olması"], "Tanıklık.",
  {"B": "Süre var ama asıl değil.", "C": "Değil.", "D": "İkincil."}, "K13 deneyim tanıklığı"))
S.append(t("K", ["tespit"], "\"Dinlenen metin: 'Kitap okumak hayal gücünü geliştirir. Örneğin Jules Verne'in romanlarını okuyan birçok çocuk, ileride bilim insanı olmayı hayal etmiştir.'\"\n\n<b>Bu metinde başvurulan düşünceyi geliştirme yolu hangisidir?</b>",
  ["Örneklendirme", "Sayısal verilerden yararlanma", "Benzetme", "Tanımlama"], "Örneğin.",
  {"B": "Yok.", "C": "Yok.", "D": "Yok."}, "K14 örneklendirme tespiti"))
S.append(t("O", ["ayırt"], "<b>Aşağıdaki cümlelerin hangisinde sayısal verilerden yararlanılmıştır?</b>",
  ["\"Araştırmalara göre gençlerin yüzde 60'ı günde üç saatten fazla ekran başında kalıyor.\"", "\"Ünlü bilim insanı Aziz Sancar, 'Çalışmadan başarı olmaz.' der.\"", "\"Örneğin bisiklet, otobüs ve tren çevreci ulaşım araçlarıdır.\"", "\"Ekran bağımlılığı gençlerin önemli bir sorunudur.\""], "Yüzde.",
  {"B": "Tanık.", "C": "Örnek.", "D": "Yargı."}, "K15 sayısal veri ayırt"))
S.append(t("Z", ["öncüllü"], "\"Dinlenen bir konuşmadan cümleler: (I) 'Atatürk, \"Hayatta en hakiki mürşit ilimdir.\" demiştir.' (II) 'Ülkemizde okuma oranı son on yılda yüzde 20 artmıştır.' (III) 'Kütüphaneler, örneğin Millî Kütüphane, herkese açıktır.'\"\n\n<b>Numaralanmış cümlelerde kullanılan yollar sırasıyla hangisidir?</b>",
  ["Tanık gösterme – sayısal veri – örneklendirme", "Örneklendirme – tanık gösterme – sayısal veri", "Sayısal veri – örneklendirme – tanık gösterme", "Tanık gösterme – örneklendirme – sayısal veri"], "Sıra.",
  {"B": "Bozuk.", "C": "Bozuk.", "D": "2-3 ters."}, "K16 öncüllü yol eşleştirme"))
S.append(t("O", ["işlev"], "<b>Bir konuşmacının görüşünü tanık göstererek desteklemesinin dinleyici üzerindeki etkisi hangisidir?</b>",
  ["Görüşün güvenilir ve inandırıcı bulunmasını sağlar.", "Konuşmayı anlaşılmaz hâle getirir.", "Dinleyicinin dikkatini dağıtır.", "Konuşmayı gereksiz yere uzatır."], "İnandırıcılık.",
  {"B": "Ters.", "C": "Ters.", "D": "Değil."}, "K17 tanığın etkisi"))
S.append(t("K", ["hatalı"], "\"Dinlediği bir konuşmada 'Uzmanlara göre düzenli uyku başarıyı artırır.' cümlesini duyan Arda, bu cümlede sayısal verilerden yararlanıldığını söyledi.\"\n\n<b>Arda'nın tespitindeki yanlışlık hangisidir?</b>",
  ["Cümlede sayı olmadığı, uzman görüşüne başvurulduğu için yolun tanık gösterme olması", "Cümlede örneklendirme yapılmış olması", "Cümlenin hiçbir yol içermemesi", "Cümlede benzetme yapılmış olması"], "Tanık.",
  {"B": "Değil.", "C": "İçeriyor.", "D": "Değil."}, "K18 yanlış tespit"))
S.append(t("Z", ["uzun şıklı"], "<b>Aşağıdaki konuşmacılardan hangisi düşüncesini üç yolu da kullanarak geliştirmiştir?</b>",
  ["Selin, su tasarrufunun önemini anlatırken dünyadaki tatlı su oranının yüzde 3 olduğunu söyledi, bir çevre bilimcinin uyarısını aktardı ve musluğu kapatmak gibi örnekler verdi.", "Kerem, su tasarrufunun önemli olduğunu birkaç kez tekrar etti.", "Ece, su tasarrufu için yalnızca örnekler sıraladı.", "Umut, yalnızca bir bilim insanının sözünü aktardı."], "Üç yol.",
  {"B": "Hiçbiri.", "C": "Bir yol.", "D": "Bir yol."}, "K19 üç yol birlikte"))
S.append(t("O", ["dönüşüm"], "\"Spor yapmak sağlığımızı korur.\"\n\n<b>Bu düşünce sayısal verilerle desteklenmek istenirse hangi cümle eklenmelidir?</b>",
  ["\"Haftada 150 dakika egzersiz yapanlarda kalp hastalığı riski yüzde 30 azalıyor.\"", "\"Örneğin yüzme, koşu ve basketbol sağlıklı sporlardır.\"", "\"Ünlü bir sporcu, 'Spor hayattır.' demiştir.\"", "\"Spor, vücudun bakımı gibidir.\""], "Sayı.",
  {"B": "Örnek.", "C": "Tanık.", "D": "Benzetme."}, "K20 sayısal veri ekleme"))
O = []
O.append(om("K", "V10", [("a", "Tablonun her sütununa, dinlediğiniz bir konuşmada kullanılabilecek birer cümle yazınız.", "Örnek, tanık, sayısal cümle", 9), ("b", "Hangi yolun daha ikna edici olduğunu belirtiniz.", "Gerekçeli seçim", 3)], "a ve b doğru: 12 puan.", "a 9; b 3."))
O.append(om("O", "V02", [("a", "Bilim insanının perdedeki pasta grafikle hangi yolu kullandığını yazınız.", "Sayısal veri", 4), ("b", "Bu yolun konuşmaya katkısını iki yönüyle açıklayınız.", "Somutluk, inandırıcılık", 8)], "a ve b doğru: 12 puan.", "a 4; b 8."))
O.append(om("O", "V05", [("a", "Kartlardaki ilk üç yolu birer cümleyle tanımlayınız.", "Örnek, tanık, sayısal", 9), ("b", "Dördüncü kartın hangi yol olduğunu yazınız.", "Karşılaştırma", 3)], "a ve b doğru: 12 puan.", "a 9; b 3."))
O.append(om("Z", "V14", [("a", "8. sınıflarda desteksiz ve sayısal verili görüşler arasındaki ikna farkını hesaplayınız.", "49 puan", 5), ("b", "Bu farkı yorumlayınız.", "Veri ikna gücünü artırır", 6)], "a ve b doğru: 11 puan.", "a 5; b 6.", tur="grafik"))
O.append(M("Z", "metin", "Son dinlediğiniz ya da izlediğiniz bir belgesel, söyleşi veya haberden yararlanarak bir değerlendirme yazısı yazınız. Yazınızda konuşmacının düşüncesini geliştirmek için örneklendirme, tanık gösterme ve sayısal verilerden yararlanma yollarından hangilerini kullandığını birer örnekle gösteriniz ve bu yolların konuşmanın inandırıcılığına etkisini açıklayınız.",
  [], "Ölçütlerin tamamı: 53 puan.", "Üç yolun doğru tespiti ve örnekleri (30); etki açıklaması (14); yazım (9).", "Metin yok.",
  puan=53, beklenen="Dinlenen bir metindeki üç yolu örnekleriyle tespit eden değerlendirme.", cevap_mm=140))
bitir(8, K, MET, H, "T8_1_12", "Düşünceyi geliştirme yolları", S, O, kok)
