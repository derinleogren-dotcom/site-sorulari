"""7 · T.Y.7.4 · Yazıda ön bilgilerden yararlanma · Test 01 (20) + OYSS 01 (5)."""
import sys; sys.path.insert(0, "/mnt/project-files/ortaokul_turkce/_calisma/gen5")
from ortak5 import *
K = "T.Y.7.4"; MET = "Yazılı üretim ve yazılı etkileşiminde ön bilgilerinden yararlanabilme"
H = "1. Tema · 1-6. hafta · ön bilgiden yararlanma"
ETIKETLI = {}
TARIF = {
 "V01": "Anı yazısı malzemeleri: bilet, fotoğraf, harita, kartpostal, taş.", "V02": "Kitaptaki renkli notlar deftere aktarılmış.",
 "V03": "Günlükte geçen hafta ve bugün arasında bağ.", "V04": "Emre bisiklet öğrenme anısını hatırlıyor.",
 "V05": "Ansiklopedi ve gözlem birleştirme.", "V06": "Kelime duvarı: kağnı, hilal, telgraf, gemi, sur, bayrak.",
 "G01": "Sütun grafik: yazıda yararlanılan ön bilgi kaynakları.", "G02": "Sütun grafik: ön bilgi notu alan ve almayanların yazı puanı.",
}
kok, SET, V, W = kur(7, K, TARIF, ETIKETLI)
GK = "/mnt/project-files/gorseller/turkce/7/T.Y.7.4/"
bar(GK + "T7_Y4_G01.png", ["Kendi yaşantısı", "Okudukları", "Derste öğrendikleri", "İzledikleri"], [14, 7, 6, 3], "Yazarken en çok yararlanılan ön bilgi", 16, "Öğrenci")
bar(GK + "T7_Y4_G02.png", ["Not alan", "Not almayan"], [84, 61], "Ön bilgi notu alıp almamaya göre yazı puanı", 100, "Ortalama puan")
R = "Görseli inceleyiniz.\n\n"
D = {k: "Görselde " + v + "\n\n" for k, v in {
"V01": "masada bir gezi bileti, tren fotoğrafı, katlanmış harita, kartpostal ve küçük bir taş vardır; bunlardan ortadaki boş yazı kâğıdına oklar çizilmiştir.",
"V02": "açık bir kitabın sayfalarında renkli yapışkan notlar vardır; yanındaki deftere aynı renk işaretlerle üç madde aktarılmıştır.",
"V03": "açık bir günlükte sol sayfada geçen haftanın notu ve yağmurda şemsiye çizimi, sağ sayfada bugünün notu ve güneşte bir fidan çizimi vardır; iki sayfa arasında kıvrık bir ok bulunmaktadır.",
"V04": "Emre masada yazmaktadır; düşünce balonunda bisikletten düşen bir çocuk ve sonra bisiklete binerken gülen çocuk vardır.",
"V05": "solda arı resimli bir ansiklopedi, sağda bahçede kovan ve çiçek gözlemi vardır; ikisinden çıkan oklar ortadaki sayfada birleşmektedir.",
"V06": "sınıf duvarında kağnı, hilal, telgraf, gemi, kale surları ve bayrak resimli kelime kartları vardır; Ayşe kartlara bakarak defterine yazmaktadır.",
}.items()}
ILKE = "Yazar; yaşantılarından, okuduklarından, gözlemlerinden ve önceki öğrenmelerinden yararlanarak yazısını ve yazılı yanıtlarını zenginleştirir."
def q(z, kal, v, metin, kok_, o, veri, c, mantik, **k):
    return Q(z, ["görselli"] + kal, "resim", R + D[v] + metin + kok_, o, "A", ILKE, veri, "Doğru cevap A'dır.", c, beceri="ön bilgi", mantik=mantik, **k, **V(v))
def g(z, kal, v, kok_, o, veri, c, mantik, **k):
    return Q(z, ["grafikli"] + kal, "grafik", kok_, o, "A", ILKE, veri, "Doğru cevap A'dır.", c, beceri="ön bilgi-grafik", mantik=mantik, **k, **V(v))
def t(z, kal, kok_, o, veri, c, mantik, **k):
    return Q(z, ["metin"] + kal, "metin", kok_, o, "A", ILKE, veri, "Doğru cevap A'dır.", c, beceri="ön bilgi", mantik=mantik, **k)
S = []
S.append(q("K", ["anı"], "V01", "", "<b>Masadaki malzemeler en çok hangi tür yazının hazırlığında kullanılabilir?</b>",
  ["Yaşanmış bir geziyi anlatan anı", "Bilimsel bir rapor", "Dilekçe", "Şiir tahlili"], "Bilet, fotoğraf, kartpostal.",
  {"B": "Uyumsuz.", "C": "Uyumsuz.", "D": "Uyumsuz."}, "K1 anı malzemesi"))
S.append(q("O", ["işlev"], "V01", "", "<b>Bu malzemelerin yazara en önemli katkısı hangisidir?</b>",
  ["Yaşantısına ait ayrıntıları hatırlayıp yazısını somut ve canlı kılmasını sağlar.", "Yazım yanlışlarını gidermesini sağlar.", "Yazısını kısaltmasını sağlar.", "Başlık bulmasını gereksiz kılar."], "Hatırlatıcı nesneler → ayrıntı.",
  {"B": "İlgisiz.", "C": "Ters.", "D": "İlgisiz."}, "K2 nesne-hatıra"))
S.append(q("K", ["okuma notu"], "V02", "", "<b>Görselde yazar hangi ön bilgi kaynağından yararlanmaktadır?</b>",
  ["Okuduklarından aldığı notlardan", "Bir gezi anısından", "Bir arkadaşıyla yaptığı konuşmadan", "Hayal gücünden"], "Kitap notları.",
  {"B": "Uyumsuz.", "C": "Uyumsuz.", "D": "Uyumsuz."}, "K3 okuma notu"))
S.append(q("O", ["bağ"], "V03", "", "<b>Günlükteki kıvrık okun anlamı en doğru hangisidir?</b>",
  ["Yazar bugünü anlatırken geçen haftaki yaşantısıyla bağ kurmaktadır.", "Yazar sayfayı yırtmıştır.", "Yazar geçen haftayı unutmuştur.", "İki sayfa birbirinden bağımsızdır."], "Önceki deneyime gönderme.",
  {"B": "Dayanaksız.", "C": "Ters.", "D": "Ters."}, "K4 günlük bağı"))
S.append(q("O", ["yaşantı"], "V04", "Emre'nin yazma görevi: \"Zorlanarak öğrendiğiniz bir beceriyi anlatınız.\"\n\n", "<b>Emre görevi yerine getirirken neden yararlanmaktadır?</b>",
  ["Kendi yaşantısından, bisiklet öğrenme anısından", "Bir ansiklopedi maddesinden", "Bir haber metninden", "Bir arkadaşının günlüğünden"], "Düşünce balonu.",
  {"B": "Uyumsuz.", "C": "Uyumsuz.", "D": "Uyumsuz."}, "K5 kişisel anı"))
S.append(q("Z", ["birleştirme", "uzun şıklı"], "V05", "", "<b>Görseldeki yazma çalışmasıyla ilgili en doğru yorum hangisidir?</b>",
  ["Yazar, kitaptan edindiği bilgilerle kendi gözlemlerini birleştirerek arılar hakkında daha zengin bir yazı oluşturmaktadır.", "Yazar, yalnızca ansiklopediyi kopyalayarak yazısını hazırlamakta ve gözlemi hiç kullanmamaktadır.", "Yazar, arıların resmini çizmekte ve bunun altına hiçbir yazı eklememeyi planlamaktadır.", "Yazar, bahçedeki çiçeklerin türlerini sınıflandıran bir tablo hazırlamakta, arılarla ilgilenmemektedir."], "İki kaynak → tek sayfa.",
  {"B": "Ters yorum.", "C": "Dayanaksız.", "D": "Dayanaksız."}, "K6 iki kaynak"))
S.append(q("K", ["söz varlığı"], "V06", "", "<b>Kelime duvarındaki kartlar Ayşe'ye en çok hangi konuda yazarken yardımcı olur?</b>",
  ["Millî Mücadele", "Uzay yolculuğu", "Sağlıklı beslenme", "Deniz canlıları"], "Kağnı, telgraf, bayrak...",
  {"B": "Uyumsuz.", "C": "Uyumsuz.", "D": "Gemi tek öge."}, "K7 kelime duvarı"))
S.append(q("O", ["öncüllü"], "V06", "I. Ayşe derste öğrendiği sözcüklerden yararlanmaktadır.\nII. Kartlar, yazısının söz varlığını zenginleştirebilir.\nIII. Ayşe kartlardaki sözcükleri anlamlarını bilmeden kullanmalıdır.\n\n", "<b>Numaralanmış yargılardan hangileri doğrudur?</b>",
  ["I ve II", "Yalnız III", "II ve III", "I, II ve III"], "III yanlış ilke.",
  {"B": "Ters.", "C": "III yanlış.", "D": "III yanlış."}, "K8 duvar öncül", sabit_sira=True))
S.append(q("Z", ["bağlam"], "V02", "Kitabın konusu: göçmen kuşlar. Defterdeki üç madde: göç nedenleri, göç yolları, göçte karşılaşılan tehlikeler.\n\n", "<b>Bu notlarla yazılacak bir yazının en uygun planı hangisidir?</b>",
  ["Her maddeyi bir gelişme paragrafı yapıp giriş ve sonuçla tamamlamak", "Notları rastgele tek cümlede birleştirmek", "Notları bırakıp yeniden okumaya başlamak", "Yalnızca birinci maddeyi yazmak"], "Notlar → paragraf planı.",
  {"B": "Düzensiz.", "C": "Kaçınma.", "D": "Eksik."}, "K9 nottan plan"))
S.append(q("O", ["yanıt"], "V04", "Emre'nin arkadaşı Can mesaj atmıştır: \"Bisiklete binmeyi öğrenmek istiyorum ama çok korkuyorum.\"\n\n", "<b>Emre'nin ön bilgisinden yararlanarak yazabileceği en uygun yanıt hangisidir?</b>",
  ["\"Ben de ilk başta çok düştüm ama vazgeçmedim; dizliklerini tak, boş bir alanda dene, başarırsın!\"", "\"Bisiklet tehlikelidir, hiç binme.\"", "\"Bilmiyorum.\"", "\"Bisikletler iki tekerleklidir.\""], "Yaşantıya dayalı destek.",
  {"B": "Ön bilgiyle çelişir.", "C": "Yararlanmıyor.", "D": "İlgisiz bilgi."}, "K10 yazılı etkileşim"))
S.append(g("O", ["öncüllü"], "G01", "Grafikte 30 öğrenciye yazarken en çok hangi ön bilgi kaynağından yararlandıkları sorulmuştur: kendi yaşantısı 14, okudukları 7, derste öğrendikleri 6, izledikleri 3.\n\nI. En çok kendi yaşantısından yararlanılmaktadır.\nII. Okudukları ve derste öğrendiklerinin toplamı kendi yaşantısından azdır.\nIII. İzlediklerinden yararlananlar en azdır.\n\n<b>Numaralanmış yargılardan hangileri doğrudur?</b>",
  ["I, II ve III", "Yalnız I", "I ve II", "II ve III"], "14; 13 < 14; 3.",
  {"B": "Eksik.", "C": "III de doğru.", "D": "I de doğru."}, "K11 grafik-kaynak", sabit_sira=True))
S.append(g("Z", ["bağlam"], "G02", "Bir sınıfta yazmadan önce konuyla ilgili bildiklerini not alan ve almayan öğrencilerin yazı puanları karşılaştırılmıştır: not alan 84, not almayan 61.\n\n<b>Grafikten çıkarılabilecek en doğru yargı hangisidir?</b>",
  ["Yazmadan önce ön bilgileri hatırlayıp not almak yazının niteliğini artırabilir.", "Not almak yazıyı olumsuz etkiler.", "İki grubun puanı eşittir.", "Not almayanlar daha başarılıdır."], "84 > 61.",
  {"B": "Ters.", "C": "Grafik yanlış okunmuş.", "D": "Ters."}, "K12 grafik-not"))
S.append(t("K", ["kaynak"], "\"Zeynep, 'Kış mevsimi' konulu yazısında geçen yıl köyde kardan adam yaptığı günü anlattı.\"\n\n<b>Zeynep hangi ön bilgi kaynağından yararlanmıştır?</b>",
  ["Kendi yaşantısından", "Bir ansiklopediden", "Bir haber bülteninden", "Bir uzman görüşünden"], "Geçen yıl yaşadığı.",
  {"B": "Uyumsuz.", "C": "Uyumsuz.", "D": "Uyumsuz."}, "K13 yaşantı-metin"))
S.append(t("O", ["öncüllü"], "\"Ali, 'Su tasarrufu' yazısında (I) fen dersinde öğrendiği su döngüsünü, (II) evlerinde musluk damlattığı için faturanın arttığını, (III) okuduğu bir dergideki 'Her damla önemlidir' kampanyasını anlattı.\"\n\n<b>Numaralanmış bilgilerde sırasıyla hangi ön bilgi kaynakları kullanılmıştır?</b>",
  ["Ders – yaşantı – okuma", "Okuma – ders – yaşantı", "Yaşantı – okuma – ders", "Ders – okuma – yaşantı"], "Fen dersi, ev, dergi.",
  {"B": "Sıra hatası.", "C": "Sıra hatası.", "D": "Sıra hatası."}, "K14 üç kaynak"))
S.append(t("Z", ["uzun şıklı"], "\"Elif'in mektup arkadaşı Selin, yaşadığı şehirdeki tarihî kaleyi anlatan bir mektup göndermiştir.\"\n\n<b>Elif'in yanıt mektubunda ön bilgisinden yararlandığını gösteren en uygun cümle hangisidir?</b>",
  ["\"Kalenizi anlatman bana geçen yaz ailemle gezdiğimiz Rumeli Hisarı'nı hatırlattı; onun da kalın surları ve kuleleri vardı.\"", "\"Mektubunu aldım, teşekkür ederim; ben de iyiyim, okulum da güzel geçiyor, sağlıcakla kal.\"", "\"Kaleler eskiden yapılan büyük yapılardır ve dünyanın birçok yerinde bulunurlar, bunu herkes bilir.\"", "\"Bir dahaki mektubunda bana en sevdiğin yemeği ve en sevdiğin rengi yazar mısın lütfen?\""], "Kendi gezisiyle bağ kurma.",
  {"B": "Ön bilgi yok.", "C": "Genel bilgi, yaşantıyla bağ yok.", "D": "Konuyla bağ yok."}, "K15 mektup yanıtı"))
S.append(t("O", ["bağlam"], "\"Kerem, 'Geleceğin okulu' konulu yazısına başlamadan önce kendine şu soruyu sordu: 'Bu konu hakkında ne biliyorum, neler okudum, nerede gördüm?'\"\n\n<b>Kerem'in bu sorusu yazma sürecinde hangi amaca hizmet eder?</b>",
  ["Ön bilgilerini harekete geçirip yazısının içeriğini belirlemeye", "Yazısını yayımlamaya", "Yazım yanlışlarını bulmaya", "Başlığı silmeye"], "Ön bilgiyi etkinleştirme.",
  {"B": "Sonraki basamak.", "C": "Sonraki basamak.", "D": "İlgisiz."}, "K16 ön bilgi sorusu"))
S.append(t("K", ["tanım"], "<b>Aşağıdakilerden hangisi yazarın ön bilgisi sayılmaz?</b>",
  ["Yazıyı yazarken o an uydurduğu, hiçbir dayanağı olmayan bir istatistik", "Daha önce okuduğu bir kitaptan öğrendiği bilgi", "Derste öğrendiği bir kavram", "Kendi yaşadığı bir olay"], "Dayanaksız bilgi ön bilgi değildir.",
  {"B": "Ön bilgi.", "C": "Ön bilgi.", "D": "Ön bilgi."}, "K17 ön bilgi değil"))
S.append(t("Z", ["öncüllü"], "\"Defne, 'Depreme hazırlık' konulu yazısında okulda yapılan deprem tatbikatındaki deneyimlerini ve Afet Bilinci dersinde öğrendiği 'Çök-Kapan-Tutun' hareketini anlattı.\"\n\nI. Defne yaşantısından yararlanmıştır.\nII. Defne derste öğrendiklerinden yararlanmıştır.\nIII. Defne yalnızca hayal gücünü kullanmıştır.\n\n<b>Numaralanmış yargılardan hangileri doğrudur?</b>",
  ["I ve II", "Yalnız III", "II ve III", "I, II ve III"], "Tatbikat + ders.",
  {"B": "Ters.", "C": "III yanlış.", "D": "III yanlış."}, "K18 kaynak öncül", sabit_sira=True))
S.append(t("O", ["etki"], "\"Can'ın ilk yazısı: 'Deniz güzeldir. Denizde yüzülür.' Can'ın ikinci yazısı: 'Geçen yaz Ayvalık'ta ilk kez dalış maskesiyle denize girdim; kayaların arasında süzülen çizgili balıkları görünce nefesimi tutmayı unuttum.'\"\n\n<b>İkinci yazının birinciden daha etkili olmasının temel nedeni hangisidir?</b>",
  ["Yazarın kendi yaşantısından aldığı somut ayrıntılarla anlatımı canlandırması", "Daha kısa olması", "Hiç ayrıntı içermemesi", "Genel bilgilerle yazılması"], "Yaşantıdan ayrıntı.",
  {"B": "Ters.", "C": "Ters.", "D": "Ters."}, "K19 yaşantı etkisi"))
S.append(t("K", ["yanıt"], "\"Öğretmen sınıfın dijital panosuna 'Sizi en çok etkileyen kitap hangisi?' diye yazdı.\"\n\n<b>Bu soruya ön bilgiye dayalı en uygun yazılı yanıt hangisidir?</b>",
  ["\"Geçen ay okuduğum 'Çalıkuşu' beni çok etkiledi; çünkü Feride'nin zorluklara rağmen öğretmenlikten vazgeçmemesi bana cesaret verdi.\"", "\"Kitap okumayı severim.\"", "\"Bilmiyorum, sonra bakarım.\"", "\"Kitaplar kâğıttan yapılır.\""], "Okuma deneyimine dayalı gerekçeli yanıt.",
  {"B": "Genel, örneksiz.", "C": "Yanıt yok.", "D": "İlgisiz."}, "K20 pano yanıtı"))
O = []
O.append(M("K", "resim", R + D["V01"].strip(),
  [("a", "Masadaki üç malzemenin yazıya hangi ayrıntıları katabileceğini yazınız.", "Bilet: tarih/yer · Fotoğraf: görünüm · Harita: güzergâh vb.", 6),
   ("b", "Bu malzemelerle yazılacak anı için bir giriş cümlesi yazınız.", "Malzemelere dayanan giriş cümlesi", 6)],
  "a ve b doğru: 12 puan.", "a her malzeme 2; b 6.", "Malzemeler yorumlanmamış.", **W("V01")))
O.append(M("O", "resim", R + D["V05"].strip(),
  [("a", "Ansiklopediden ve gözlemden elde edilebilecek birer bilgi yazınız.", "Ansiklopedi: arıların yaşamı · Gözlem: çiçekten çiçeğe konma", 6),
   ("b", "İki bilgiyi birleştiren bir paragraf başlangıcı yazınız.", "Bilgi + gözlem birleşimi", 6)],
  "a ve b doğru: 12 puan.", "a 6; b 6.", "Bilgi belirlenmemiş.", **W("V05")))
O.append(M("O", "metin", "\"Elif'in mektup arkadaşı Selin, yaşadığı şehirdeki tarihî kaleyi anlatan bir mektup göndermiştir.\"",
  [("a", "Elif'in yanıtında kullanabileceği iki ön bilgi kaynağını yazınız.", "Gezdiği bir kale (yaşantı), tarih dersinde öğrendikleri vb.", 6),
   ("b", "Ön bilgiye dayalı iki cümlelik bir yanıt yazınız.", "Kendi deneyimiyle bağ kuran yanıt", 6)],
  "a ve b doğru: 12 puan.", "a 6; b 6.", "Yanıt yazılmamış."))
O.append(M("Z", "grafik", "Bir sınıfta yazmadan önce konuyla ilgili bildiklerini not alan ve almayan öğrencilerin yazı puanları karşılaştırılmıştır: not alan 84, not almayan 61.",
  [("a", "İki grup arasındaki puan farkını yazınız.", "23 puan", 5),
   ("b", "Bu farkın olası nedenini açıklayınız.", "Ön bilgiyi hatırlamak içeriği zenginleştirir", 6)],
  "a ve b doğru: 11 puan.", "a 5; b 6.", "Grafik okunamamış.", **W("G02")))
O.append(M("Z", "metin", "\"Unutamadığım Bir Gün\" konulu bir yazı yazacaksınız. Yazmaya başlamadan önce bu günle ilgili hatırladıklarınızı (yer, kişiler, duygular, sesler, görüntüler) madde madde not alınız. Ardından bu notlardan yararlanarak en az 8 cümlelik yazınızı yazınız. Yazınızda en az bir yerde, o günü daha önce okuduğunuz ya da öğrendiğiniz bir bilgiyle ilişkilendiriniz.",
  [], "Ölçütlerin tamamı: 53 puan.", "Ön bilgi notları 10; notlardan yararlanma 12; somut ayrıntılar 8; okuma/öğrenmeyle ilişki 7; en az 8 cümle 8; yazım-noktalama 8.", "Yazı yazılmamış.",
  puan=53, beklenen="Ön bilgi notları ve bunlara dayanan, bir okuma/öğrenmeyle ilişkilendirilmiş en az 8 cümlelik anı.", cevap_mm=140))
bitir(7, K, MET, H, "T7_Y4", "Ön Bilgiden Yararlanma", S, O, kok)
