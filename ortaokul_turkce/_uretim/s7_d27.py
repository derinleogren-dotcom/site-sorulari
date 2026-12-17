"""7 · T.D.7.27 · Dinleme sürecine yönelik öz yansıtma · Test 01 (20) + OYSS 01 (5)."""
import sys; sys.path.insert(0, "/mnt/project-files/ortaokul_turkce/_calisma/gen5")
from ortak5 import *
K = "T.D.7.27"; MET = "Dinleme/izleme sürecine yönelik öz yansıtma yapabilme/kendini uyarlayabilme"
H = "1. Tema · 1-2. hafta · dinlemede öz yansıtma"
ETIKETLI = {}
TARIF = {
 "V01": "Çizgi grafik: 40 dakikalık dinlemede dikkat düzeyi.", "V02": "Öz değerlendirme listesi: dikkat ✓, not kısmen, soru ✗, süre ✓.",
 "V03": "Can arka sıradan öne geçip defterini açıyor.", "V04": "Dinleme hedef kartı.", "V05": "Zeynep aynada kendini değerlendiriyor.", "V06": "Haftalık dinleme günlüğü.",
}
kok, SET, V, W = kur(7, K, TARIF, ETIKETLI)
R = "Görseli inceleyiniz.\n\n"
D = {k: "Görselde " + v + "\n\n" for k, v in {
"V01": "Defne'nin 40 dakikalık bir dinleme boyunca dikkat düzeyini (100 üzerinden) gösteren çizgi grafik vardır: 0. dakika 90, 5. dakika 88, 10. dakika 80, 15. dakika 62, 20. dakika 40, 25. dakika 75, 30. dakika 82, 35. dakika 78, 40. dakika 70. 21-24. dakikalar arası sarı renkle \"mola\" olarak işaretlenmiştir.",
"V02": "bir öğrencinin doldurduğu öz değerlendirme listesi vardır. Sütunlar evet (tik), kısmen (çizgi), hayır (çarpı) anlamındadır. Dikkatle dinledim (kulak): evet; not aldım (kalem): kısmen; soru sordum (soru işareti): hayır; süreyi yönettim (saat): evet.",
"V03": "iki kare vardır: 1. karede Can arka sırada tek başına oturmaktadır, defteri kapalıdır, öğretmeni görmemektedir; 2. karede Can öğretmenin karşısındaki sıradadır, defteri açıktır, öğretmen konuşmaktadır.",
"V04": "mantar panoya tutturulmuş bir hedef kartı vardır; kartta üç madde bulunur: kulaklık simgesi (sessiz ortam), saat simgesi (kısa molalar), defter simgesi (not alma); köşede hedef tahtası simgesi vardır.",
"V05": "Zeynep aynaya bakmaktadır; yansımasının yanındaki düşünce balonunda bir kulak simgesi ve yükselen bir ok vardır.",
"V06": "yedi sütunlu haftalık dinleme günlüğü vardır. Pazartesiden pazara sırasıyla: radyo-gülen yüz, televizyon-düşünceli yüz, podcast-gülen yüz, boş-boş, sesli kitap-gülen yüz, televizyon-üzgün yüz, radyo-gülen yüz.",
}.items()}
ILKE = "Öz yansıtma; dinleyicinin kendi dinleme sürecini gözden geçirip güçlü ve gelişmeye açık yönlerini belirlemesi, buna göre strateji ve ortamını uyarlamasıdır."
def q(z, kal, v, metin, kok_, o, veri, c, mantik, **k):
    return Q(z, ["görselli"] + kal, "resim", R + D[v] + metin + kok_, o, "A", ILKE, veri, "Doğru cevap A'dır.", c, beceri="öz yansıtma", mantik=mantik, **k, **V(v))
def gr(z, kal, kok_, o, veri, c, mantik, **k):
    return Q(z, ["grafikli"] + kal, "grafik", R + D["V01"] + kok_, o, "A", ILKE, veri, "Doğru cevap A'dır.", c, beceri="öz yansıtma", mantik=mantik, **k, **V("V01"))
def t(z, kal, kok_, o, veri, c, mantik, **k):
    return Q(z, ["metin"] + kal, "metin", kok_, o, "A", ILKE, veri, "Doğru cevap A'dır.", c, beceri="öz yansıtma", mantik=mantik, **k)
S = []
S.append(gr("K", ["çizgi"], "<b>Grafiğe göre Defne'nin dikkatinin en düşük olduğu an hangisidir?</b>",
  ["20. dakika", "15. dakika", "40. dakika", "0. dakika"], "40.", {"B": "62.", "C": "70.", "D": "90."}, "K1 en düşük nokta"))
S.append(gr("O", ["hesaplama"], "<b>Moladan sonra Defne'nin dikkat düzeyi 20. dakikaya göre 25. dakikada kaç puan artmıştır?</b>",
  ["35", "15", "40", "75"], "75-40.", {"B": "Yanlış.", "C": "Değer.", "D": "Değer."}, "K2 mola etkisi"))
S.append(gr("Z", ["uyarlama"], "<b>Grafiğe göre Defne'nin bir sonraki uzun dinlemede yapması gereken en uygun uyarlama hangisidir?</b>",
  ["Dikkatinin düşmeye başladığı 15. dakika civarında kısa bir mola vermek", "Mola vermeden 40 dakika dinlemek", "Yalnızca ilk 10 dakikayı dinlemek", "Molayı dinlemenin sonuna bırakmak"], "Düşüş 15'te başlıyor.",
  {"B": "Ters.", "C": "Kaçınma.", "D": "İşe yaramaz."}, "K3 grafiğe göre uyarlama"))
S.append(gr("O", ["öncüllü"], "I. Mola, dikkatin yeniden yükselmesine katkı sağlamıştır.\nII. Dinlemenin başında dikkat düzeyi en yüksektir.\nIII. Moladan sonra dikkat sürekli artmıştır.\n\n<b>Numaralanmış yargılardan hangileri grafikle uyumludur?</b>",
  ["I ve II", "Yalnız I", "II ve III", "I, II ve III"], "30'dan sonra düşüş.", {"B": "II de.", "C": "III yanlış.", "D": "III yanlış."}, "K4 öncüllü grafik"))
S.append(q("K", ["liste"], "V02", "", "<b>Listeye göre bu öğrencinin dinleme sürecinde en çok geliştirmesi gereken davranış hangisidir?</b>",
  ["Soru sorma", "Dikkatle dinleme", "Süreyi yönetme", "Not alma"], "Hayır.", {"B": "Evet.", "C": "Evet.", "D": "Kısmen."}, "K5 en zayıf davranış"))
S.append(q("O", ["öneri"], "V02", "", "<b>Öğrencinin listesine göre kendisi için koyabileceği en uygun hedef hangisidir?</b>",
  ["\"Bir sonraki dinlemede anlamadığım en az bir noktayı soracağım ve önemli bilgileri eksiksiz not alacağım.\"", "\"Dinlerken daha az dikkat edeceğim.\"", "\"Süreyi yönetmeyi bırakacağım.\"", "\"Her şey yolunda, hiçbir şeyi değiştirmeyeceğim.\""], "Zayıf iki alan.",
  {"B": "Ters.", "C": "Ters.", "D": "Eksik var."}, "K6 listeye göre hedef"))
S.append(q("K", ["uyarlama"], "V03", "", "<b>Can'ın 2. karedeki davranışı hangi öz yansıtma sonucunu göstermektedir?</b>",
  ["Dinleme ortamını ve hazırlığını iyileştirerek kendini uyarlamıştır.", "Dinlemeyi bırakmıştır.", "Öğretmenini değiştirmiştir.", "Defterini kaybetmiştir."], "Ön sıra + açık defter.",
  {"B": "Ters.", "C": "Yok.", "D": "Açık."}, "K7 ortam uyarlama"))
S.append(q("Z", ["çıkarım"], "V03", "", "<b>Can'ın 1. karedeki durumundan sonra kendine sorduğu en olası öz yansıtma sorusu hangisidir?</b>",
  ["\"Öğretmeni göremediğim ve not almadığım için mi dersi kaçırıyorum?\"", "\"Defterimin kapağı neden mavi?\"", "\"Arkadaşlarım neden önde oturuyor?\"", "\"Ders ne zaman bitecek?\""], "Neden-uyarlama.",
  {"B": "Önemsiz.", "C": "Dışa yönelik.", "D": "İlgisiz."}, "K8 öz yansıtma sorusu"))
S.append(q("O", ["hedef"], "V04", "", "<b>Hedef kartındaki maddelerin ortak amacı hangisidir?</b>",
  ["Dinleme sürecini daha verimli hâle getirmek", "Daha fazla müzik dinlemek", "Ders süresini kısaltmak", "Ödevleri hızlı bitirmek"], "Dinleme verimliliği.",
  {"B": "Yok.", "C": "Yok.", "D": "Yok."}, "K9 hedef kartı amacı"))
S.append(q("Z", ["eşleştirme"], "V04", "Kartı hazırlayan öğrenci önceki dinlemeleri için şu notları almıştır:\nI. \"Kardeşimin sesi yüzünden odaklanamadım.\"\nII. \"Yarım saatten sonra çok yoruldum.\"\nIII. \"Dinlediklerimi ertesi gün unuttum.\"\n\n", "<b>Karttaki maddeler hangi notlara karşılık gelmektedir?</b>",
  ["I – kulaklık, II – saat, III – defter", "I – saat, II – defter, III – kulaklık", "I – defter, II – kulaklık, III – saat", "I – kulaklık, II – defter, III – saat"], "Sorun-çözüm.",
  {"B": "Yanlış.", "C": "Yanlış.", "D": "II-III ters."}, "K10 not-hedef eşleme"))
S.append(q("K", ["sembol"], "V05", "", "<b>Zeynep'in düşünce balonundaki yükselen ok neyi simgeler?</b>",
  ["Dinleme becerisinde gelişme hedefini", "Sesin yüksekliğini", "Kulaklığın fiyatını", "Dinleme süresinin azalmasını"], "Gelişim.",
  {"B": "Yüzey.", "C": "Yok.", "D": "Ters."}, "K11 yansıtma sembolü"))
S.append(q("O", ["günlük"], "V06", "", "<b>Günlüğe göre aşağıdaki yargılardan hangisi doğrudur?</b>",
  ["Öğrenci sesli içeriklerden (radyo, podcast, sesli kitap) hep memnun kalmıştır.", "Öğrenci her gün bir şey dinlemiştir.", "Öğrenci televizyon programlarından hep memnun kalmıştır.", "Öğrenci en çok sesli kitap dinlemiştir."], "Hepsi gülen.",
  {"B": "Bir gün boş.", "C": "Düşünceli, üzgün.", "D": "Radyo 2."}, "K12 günlük okuma"))
S.append(q("Z", ["uyarlama"], "V06", "", "<b>Günlüğe göre öğrencinin dinleme alışkanlığında yapacağı en mantıklı uyarlama hangisidir?</b>",
  ["Memnun kalmadığı televizyon programları yerine sesli içeriklere daha çok yer vermek", "Radyo dinlemeyi bırakmak", "Her gün yalnızca televizyon izlemek", "Günlük tutmayı bırakmak"], "Veriye dayalı.",
  {"B": "Ters.", "C": "Ters.", "D": "Yansıtmayı keser."}, "K13 günlüğe göre uyarlama"))
S.append(t("K", ["öz yansıtma"], "<b>Aşağıdakilerden hangisi bir öğrencinin dinleme sürecine yönelik öz yansıtma cümlesidir?</b>",
  ["\"Konuşmanın ortasında dikkatim dağıldı; bir dahaki sefere telefonumu uzağa koyacağım.\"", "\"Konuşmacı çok güzel giyinmişti.\"", "\"Salon çok kalabalıktı.\"", "\"Arkadaşım konuşmayı beğenmedi.\""], "Kendi süreci + plan.",
  {"B": "Dış.", "C": "Dış.", "D": "Başkası."}, "K14 öz yansıtma cümlesi"))
S.append(t("O", ["neden"], "\"Burak, bir belgeseli izledikten sonra hiçbir ayrıntı hatırlamadığını fark etmiş ve 'Belgeseli izlerken bir yandan da oyun oynuyordum.' demiştir.\"\n\n<b>Burak'ın öz yansıtmasında belirlediği sorun hangisidir?</b>",
  ["Aynı anda birden çok işle uğraşarak dikkatini bölmesi", "Belgeselin kötü olması", "Belgeselin çok kısa olması", "Televizyonun küçük olması"], "Kendi davranışı.",
  {"B": "Dış neden.", "C": "Dış.", "D": "Dış."}, "K15 sorun belirleme"))
S.append(t("Z", ["öncüllü"], "\"Selin'in öz değerlendirmesi: 'Bu hafta üç podcast dinledim. (I) Notlarımı düzenli tuttum. (II) Ama bilmediğim kelimeleri hiç araştırmadım. (III) Bundan sonra her podcastten sonra bilmediğim kelimelere sözlükten bakacağım.'\"\n\n<b>Numaralanmış cümlelerin işlevleri sırasıyla hangisidir?</b>",
  ["Güçlü yön – Gelişmeye açık yön – Uyarlama planı", "Uyarlama planı – Güçlü yön – Gelişmeye açık yön", "Gelişmeye açık yön – Güçlü yön – Uyarlama planı", "Güçlü yön – Uyarlama planı – Gelişmeye açık yön"], "İşlevler.",
  {"B": "Yanlış.", "C": "I-II ters.", "D": "II-III ters."}, "K16 cümle işlevleri"))
S.append(t("O", ["uzun şıklı"], "<b>Aşağıdaki öğrencilerden hangisi dinleme sürecine yönelik öz yansıtmayı ve kendini uyarlamayı en iyi biçimde gerçekleştirmiştir?</b>",
  ["Ali, sunumlarda geç kalınca girişi kaçırdığını fark etti; artık derse beş dakika erken gelip not defterini hazırlıyor.", "Ayşe, dinlediği sunumların hepsini sıkıcı bulduğunu söyledi ve dinlemeyi bıraktı.", "Kerem, dinleme sırasında dikkatinin dağıldığını fark etti ama hiçbir şey değiştirmedi.", "Elif, sunumu anlamadığında suçu her zaman konuşmacıya yükledi."], "Fark + uyarlama.",
  {"B": "Kaçınma.", "C": "Uyarlama yok.", "D": "Dışsal."}, "K17 yansıtma + uyarlama"))
S.append(t("K", ["sıralama"], "I. Yeni stratejiyi bir sonraki dinlemede uygulama\nII. Dinleme sürecimi gözden geçirme\nIII. Zorlandığım noktaları ve nedenlerini belirleme\nIV. Bu zorluklar için yeni bir strateji seçme\n\n<b>Öz yansıtma ve uyarlama sürecinin doğru sıralaması hangisidir?</b>",
  ["II – III – IV – I", "III – II – IV – I", "II – IV – III – I", "I – II – III – IV"], "Gözden geçir-belirle-seç-uygula.",
  {"B": "Gözden geçirme önce.", "C": "Belirleme önce.", "D": "Uygulama sonda."}, "K18 süreç sırası"))
S.append(t("Z", ["gerekçeli uyarlama"], "\"Hakan, radyo tiyatrosu dinlerken karakterlerin seslerini karıştırdığını fark etmiştir.\"\n\n<b>Hakan'ın bu soruna yönelik en uygun uyarlaması hangisidir?</b>",
  ["Karakterlerin adlarını ve ses özelliklerini dinlerken kısa notlarla kaydetmek", "Radyo tiyatrosu dinlemeyi tamamen bırakmak", "Sesi sonuna kadar açmak", "Yalnızca son bölümü dinlemek"], "Soruna özgü strateji.",
  {"B": "Kaçınma.", "C": "Çözmez.", "D": "Çözmez."}, "K19 soruna özgü uyarlama"))
S.append(t("O", ["yarar"], "<b>Dinleme sürecine yönelik düzenli öz yansıtma yapmanın öğrenciye en önemli katkısı hangisidir?</b>",
  ["Kendi dinleme alışkanlıklarını tanıyıp sürekli geliştirebilmesi", "Daha az dinlemesi", "Başkalarının dinleme hatalarını bulması", "Dinleme süresini kısaltması"], "Gelişim.",
  {"B": "Ters.", "C": "Kendisi.", "D": "İlgisiz."}, "K20 öz yansıtma yararı"))
O = []
O.append(M("K", "grafik", R + D["V01"].strip(),
  [("a", "Dikkatin düşmeye başladığı ve en düşük olduğu dakikaları yazınız.", "15. dakika civarı; 20. dakika (40)", 6),
   ("b", "Molanın etkisini sayılarla açıklayınız.", "40'tan 75'e, 35 puan artış", 6)],
  "a ve b doğru: 12 puan.", "a 6; b 6.", "Grafik okunamamış.", **W("V01")))
O.append(M("O", "resim", R + D["V02"].strip(),
  [("a", "Öğrencinin güçlü ve gelişmeye açık yönlerini yazınız.", "Güçlü: dikkat, süre; gelişmeye açık: soru, not", 6),
   ("b", "Gelişmeye açık yönler için birer strateji öneriniz.", "Soru listesi hazırlamak; maddeli not", 6)],
  "a ve b doğru: 12 puan.", "a 6; b 6.", "Yanıt yok.", **W("V02")))
O.append(M("O", "resim", R + D["V03"].strip(),
  [("a", "Can'ın iki kare arasındaki değişimini açıklayınız.", "Arkadan öne geçti, defterini açtı", 6),
   ("b", "Bu değişimin dinlemesine iki katkısını yazınız.", "Konuşmacıyı görür, not alır", 6)],
  "a ve b doğru: 12 puan.", "a 6; b 6.", "Yanıt yok.", **W("V03")))
O.append(M("Z", "resim", R + D["V06"].strip(),
  [("a", "Öğrencinin hangi içeriklerden memnun kalmadığını yazınız.", "Televizyon (salı düşünceli, cumartesi üzgün)", 5),
   ("b", "Günlüğe dayanarak gelecek hafta için bir dinleme planı yazınız.", "Daha çok sesli içerik, TV yerine belgesel podcast vb.", 6)],
  "a ve b doğru: 11 puan.", "a 5; b 6.", "Yanıt yok.", **W("V06")))
O.append(M("Z", "metin", "Son bir hafta içinde dinlediğiniz ya da izlediğiniz (ders anlatımı, belgesel, podcast vb.) bir içeriği düşününüz. Bu dinleme sürecinize yönelik bir öz yansıtma yazısı yazınız. Yazınızda dinleme sırasında güçlü olduğunuz iki yönü, zorlandığınız iki noktayı ve bunların nedenlerini açıklayınız; bir sonraki dinlemeniz için ölçülebilir üç uyarlama hedefi belirleyiniz.",
  [], "Ölçütlerin tamamı: 53 puan.", "Güçlü iki yön (10); zorlanılan iki nokta ve nedenleri (14); üç ölçülebilir hedef (18); düzen ve yazım (11).", "Yazı yok.",
  puan=53, beklenen="Güçlü/zayıf yönleri nedenleriyle açıklayan ve ölçülebilir uyarlama hedefleri koyan yazı.", cevap_mm=140))
bitir(7, K, MET, H, "T7_D27", "Dinlemede Öz Yansıtma", S, O, kok)
