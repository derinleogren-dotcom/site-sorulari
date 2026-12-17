"""7 · T.K.7.7 · Yaratıcı konuşma · Test 01 (20) + OYSS 01 (5)."""
import sys; sys.path.insert(0, "/mnt/project-files/ortaokul_turkce/_calisma/gen5")
from ortak5 import *
K = "T.K.7.7"; MET = "Yaratıcı konuşma yapabilme"
H = "1. Tema · 3-4. hafta · yaratıcı konuşma"
ETIKETLI = {}
TARIF = {
 "V01": "Hikâye zarları.", "V02": "\"Ya … olsaydı?\" hayali.", "V03": "Ormanda ışık sızan kapı tablosu.",
 "V04": "Kerem eski radyoyu konuşturuyor.", "V05": "Uçurtma hikâyesinin iki farklı sonu.", "V06": "Kukla gösterisi.",
 "G01": "Sütun grafik: yaratıcı konuşma etkinliklerine katılım.",
}
kok, SET, V, W = kur(7, K, TARIF, ETIKETLI)
GK = "/mnt/project-files/gorseller/turkce/7/T.K.7.7/"
bar(GK + "T7_K7_G01.png", ["Hikâye zarı", "Nesne konuşturma", "Sonu değiştirme", "Kukla"], [14, 9, 11, 6], "Yaratıcı konuşma etkinliklerine katılan öğrenci sayısı", 16, "Öğrenci sayısı")
R = "Görseli inceleyiniz.\n\n"
D = {k: "Görselde " + v + "\n\n" for k, v in {
"V01": "masada atılmış altı zar vardır; üst yüzlerinde roket, kedi, ağaç, şemsiye, pusula ve bulut resimleri bulunur; Emre zarlara bakarak hikâye anlatmaktadır.",
"V02": "Elif düşünmektedir; düşünce balonunda balonların altında bir kedi ve havada yüzen bir balık ve bulut vardır.",
"V03": "bir şövalenin üstünde bir tablo vardır: ormanın ortasında aralık duran ve içinden ışık sızan eski bir kapı. Tablonun önündeki iki öğrenciden birinin balonunda soru işareti, diğerinin balonunda ampul vardır.",
"V04": "Kerem elindeki eski bir radyoyu konuşturmaktadır; radyonun üstüne gözler ve ağız çizilmiştir; radyonun konuşma balonunda eski zamandan bir sahne (kağnı) vardır; arkadaşları gülümseyerek izlemektedir.",
"V05": "bir film şeridinde iki kare vardır: 1. karede Can'ın uçurtması ağaca takılmaktadır, 2. karede Can ağaca bakmaktadır. Üçüncü konumda ok ikiye ayrılır ve iki boş, soru işaretli kareye gider.",
"V06": "kırmızı perdeli küçük bir kukla sahnesinde biri gülen, biri şaşkın iki el kuklası vardır; önde küçük çocuklar izlemektedir.",
}.items()}
ILKE = "Yaratıcı konuşma; hayal gücünü kullanarak özgün hikâyeler kurma, nesneleri konuşturma, olayların sonunu değiştirme, \"Ya … olsaydı?\" sorusuyla yeni durumlar tasarlama gibi etkinliklerle gerçekleştirilir."
def q(z, kal, v, metin, kok_, o, veri, c, mantik, **k):
    return Q(z, ["görselli"] + kal, "resim", R + D[v] + metin + kok_, o, "A", ILKE, veri, "Doğru cevap A'dır.", c, beceri="yaratıcı konuşma", mantik=mantik, **k, **V(v))
def gr(z, kal, kok_, o, veri, c, mantik, **k):
    return Q(z, ["grafikli"] + kal, "grafik", GT + kok_, o, "A", ILKE, veri, "Doğru cevap A'dır.", c, beceri="yaratıcı konuşma", mantik=mantik, **k, **V("G01"))
def t(z, kal, kok_, o, veri, c, mantik, **k):
    return Q(z, ["metin"] + kal, "metin", kok_, o, "A", ILKE, veri, "Doğru cevap A'dır.", c, beceri="yaratıcı konuşma", mantik=mantik, **k)
GT = "Grafikte 40 öğrencinin bulunduğu iki sınıfta her öğrencinin yalnızca birini seçtiği yaratıcı konuşma etkinliklerine katılım sayıları verilmiştir.\n\n"
S = []
S.append(q("K", ["zar"], "V01", "", "<b>Emre'nin anlatacağı hikâyede aşağıdakilerden hangisinin bulunması zarlara en uygundur?</b>",
  ["Pusulasını kaybeden bir kedinin roketle bulutların arasına yolculuğu", "Bir futbol maçının özeti", "Bir yemek tarifi", "Okulun ders programı"], "Zar ögeleri.",
  {"B": "Yok.", "C": "Yok.", "D": "Yok."}, "K1 zarlarla hikâye"))
S.append(q("O", ["işlev"], "V01", "", "<b>Hikâye zarlarının yaratıcı konuşmaya en önemli katkısı hangisidir?</b>",
  ["Rastgele ögeleri birleştirerek özgün bağlantılar kurmaya yöneltmesi", "Konuşmacının ezberini kolaylaştırması", "Hikâyenin hep aynı olmasını sağlaması", "Konuşmayı kısaltması"], "Özgün bağlantı.",
  {"B": "Değil.", "C": "Ters.", "D": "Değil."}, "K2 zarın işlevi"))
S.append(q("K", ["ya olsaydı"], "V02", "", "<b>Elif'in düşünce balonundaki hayale uygun \"Ya … olsaydı?\" sorusu hangisidir?</b>",
  ["\"Ya hayvanlar gökyüzünde yaşasaydı?\"", "\"Ya bugün okul tatil olsaydı?\"", "\"Ya kedim hasta olsaydı?\"", "\"Ya balıklar da konuşabilseydi?\""], "Balonlu kedi, havada balık.",
  {"B": "İlgisiz.", "C": "İlgisiz.", "D": "Gökyüzü yok."}, "K3 hayal sorusu"))
S.append(q("O", ["resim"], "V03", "", "<b>Tablodan yola çıkarak yapılacak yaratıcı bir konuşmaya en uygun başlangıç cümlesi hangisidir?</b>",
  ["\"Ormanın derinliklerinde yüz yıldır kimsenin açmaya cesaret edemediği bir kapı vardı…\"", "\"Kapılar ahşaptan ya da metalden yapılır.\"", "\"Ormanda pek çok ağaç türü bulunur.\"", "\"Bu tabloyu bir ressam yapmıştır.\""], "Merak uyandıran kurgu.",
  {"B": "Bilgi.", "C": "Bilgi.", "D": "Bilgi."}, "K4 resimden giriş"))
S.append(q("Z", ["öncüllü"], "V03", "I. Kapının içinden sızan ışık merak uyandırarak hikâyeye yön verebilir.\nII. Soru işaretli öğrenci, kapının arkasında ne olduğunu merak etmektedir.\nIII. Tablo yalnızca tek bir hikâyeye uygundur.\n\n", "<b>Numaralanmış yargılardan hangileri doğrudur?</b>",
  ["I ve II", "Yalnız I", "II ve III", "I, II ve III"], "III yanlış.", {"B": "II de.", "C": "III yanlış.", "D": "III yanlış."}, "K5 öncüllü resim"))
S.append(q("K", ["konuşturma"], "V04", "", "<b>Kerem'in yaptığı yaratıcı konuşma etkinliği hangisidir?</b>",
  ["Bir nesneyi kişileştirip onun ağzından anı anlatma", "Bir haberi aynen okuma", "Bir tartışmayı yönetme", "Bir deney gösterme"], "Radyo konuşuyor.",
  {"B": "Yok.", "C": "Yok.", "D": "Yok."}, "K6 nesne konuşturma"))
S.append(q("O", ["cümle"], "V04", "", "<b>Radyonun ağzından söylenebilecek en uygun cümle hangisidir?</b>",
  ["\"Ben gençken köydeki herkes akşamları başıma toplanır, haberleri benden dinlerdi.\"", "\"Radyolar elektrikle çalışır.\"", "\"Bu radyo 1950 yılında üretilmiştir.\"", "\"Radyo dinlemek eğlencelidir.\""], "Birinci ağız + anı.",
  {"B": "Bilgi.", "C": "Bilgi.", "D": "Genel."}, "K7 nesnenin ağzından"))
S.append(q("Z", ["son"], "V05", "", "<b>Görseldeki etkinlikte öğrencilerden ne yapmaları beklenmektedir?</b>",
  ["Hikâyeye iki farklı son tasarlayarak anlatmak", "Hikâyeyi baştan sona ezberlemek", "Uçurtmanın nasıl yapıldığını anlatmak", "Ağaç türlerini saymak"], "Ayrılan ok.",
  {"B": "Değil.", "C": "İlgisiz.", "D": "İlgisiz."}, "K8 sonu değiştirme"))
S.append(q("O", ["özgün son"], "V05", "", "<b>Aşağıdakilerden hangisi bu hikâye için en yaratıcı sondur?</b>",
  ["Ağaçtaki bir sincap, uçurtmanın ipini dişleriyle çözüp uçurtmayı Can'a geri uçurur.", "Can eve döner.", "Can ağaçtan uçurtmayı alır.", "Uçurtma ağaçta kalır."], "Beklenmedik, özgün.",
  {"B": "Sıradan.", "C": "Sıradan.", "D": "Sıradan."}, "K9 yaratıcı son"))
S.append(q("K", ["kukla"], "V06", "", "<b>Kukla gösterisinin bu dinleyici kitlesi için uygun olmasının nedeni hangisidir?</b>",
  ["Küçük çocukların ilgisini çekip anlatılanı canlı ve eğlenceli hâle getirmesi", "Bilimsel verileri ayrıntılı sunması", "Uzun ve ciddi bir konuşma olması", "Yalnızca yetişkinlere hitap etmesi"], "Dinleyici uyumu.",
  {"B": "Uygun değil.", "C": "Ters.", "D": "Ters."}, "K10 kukla uygunluğu"))
S.append(q("O", ["diyalog"], "V06", "", "<b>Gülen ve şaşkın kuklanın konuşmasına en uygun diyalog hangisidir?</b>",
  ["Gülen kukla: \"Bugün bahçede konuşan bir çiçek gördüm!\" Şaşkın kukla: \"Ne? Çiçekler konuşur mu?\"", "Gülen kukla: \"Merhaba.\" Şaşkın kukla: \"Merhaba.\"", "Gülen kukla: \"Hava güneşli.\" Şaşkın kukla: \"Evet.\"", "Gülen kukla: \"Bugün salı.\" Şaşkın kukla: \"Yarın çarşamba.\""], "Duygulara uygun, yaratıcı.",
  {"B": "Sıradan.", "C": "Şaşkınlık yok.", "D": "Sıradan."}, "K11 kukla diyaloğu"))
S.append(gr("K", ["sütun"], "<b>Grafiğe göre en çok tercih edilen etkinlik hangisidir?</b>",
  ["Hikâye zarı", "Nesne konuşturma", "Sonu değiştirme", "Kukla"], "14.", {"B": "9.", "C": "11.", "D": "6."}, "K12 grafik en çok"))
S.append(gr("O", ["hesaplama"], "<b>Hikâye zarı ve sonu değiştirme etkinliklerine katılan toplam öğrenci sayısı, diğer etkinliklere katılanlardan kaç fazladır?</b>",
  ["10", "25", "15", "5"], "25-15.", {"B": "Toplam.", "C": "Diğer.", "D": "Yanlış."}, "K13 grafik karşılaştırma"))
S.append(t("K", ["tanım"], "<b>Aşağıdakilerden hangisi yaratıcı konuşmaya örnektir?</b>",
  ["Bir kalemin ağzından okuldaki bir gününü anlatmak", "Ders kitabındaki bir paragrafı aynen okumak", "Bir haberi gazeteden okumak", "Bir sözlükten kelime anlamı okumak"], "Özgün kurgu.",
  {"B": "Okuma.", "C": "Okuma.", "D": "Okuma."}, "K14 yaratıcı konuşma örneği"))
S.append(t("O", ["özgünlük"], "\"Öğretmen 'Bir ağacın gözünden mevsimler' konusunda konuşma yapılmasını istemiştir.\"\n\n<b>Aşağıdaki girişlerden hangisi en yaratıcıdır?</b>",
  ["\"Ben yaşlı bir çınarım; her ilkbaharda dallarımda yeni bir hikâye filizlenir.\"", "\"Mevsimler dört tanedir: ilkbahar, yaz, sonbahar, kış.\"", "\"Ağaçlar mevsimlere göre değişir.\"", "\"Bugün mevsimleri anlatacağım.\""], "Kişileştirme, imge.",
  {"B": "Bilgi.", "C": "Bilgi.", "D": "Sıradan."}, "K15 yaratıcı giriş"))
S.append(t("Z", ["öncüllü"], "\"Doğa'nın 'Ya yerçekimi bir gün yok olsaydı?' konulu konuşmasından: (I) 'Sabah yataktan kalktığımda tavana yapıştım.' (II) 'Kahvaltıdaki çay bardaktan baloncuklar hâlinde uçtu.' (III) 'Yerçekimi, kütlesi olan cisimlerin birbirini çekmesidir.'\"\n\n<b>Numaralanmış cümlelerden hangileri yaratıcı konuşmanın hayal ögesini yansıtmaktadır?</b>",
  ["I ve II", "Yalnız I", "II ve III", "I, II ve III"], "III bilgi.", {"B": "II de.", "C": "III bilgi.", "D": "III bilgi."}, "K16 öncüllü hayal"))
S.append(t("O", ["uzun şıklı"], "<b>Aşağıdaki öğrencilerden hangisi yaratıcı konuşma etkinliğini en başarılı biçimde gerçekleştirmiştir?</b>",
  ["Ece, eski bir saatin ağzından dedesinin gençliğini anlattı; sesini yaşlı bir saat gibi tıkırdatarak konuşmasını canlı kıldı.", "Okan, internetten bulduğu bir hikâyeyi kelimesi kelimesine okudu.", "Deniz, konuşmasında yalnızca saatin nasıl çalıştığını teknik olarak açıkladı.", "Burak, hazırlık yapmadan birkaç cümle söyleyip konuşmayı bitirdi."], "Özgün + canlı.",
  {"B": "Okuma.", "C": "Bilgi.", "D": "Hazırlıksız."}, "K17 başarılı yaratıcı konuşma"))
S.append(t("K", ["ses"], "<b>Yaratıcı konuşmada farklı karakterlerin seslerini taklit etmenin en önemli katkısı hangisidir?</b>",
  ["Anlatımı canlandırıp dinleyicinin karakterleri ayırt etmesini kolaylaştırması", "Konuşmanın süresini kısaltması", "Konuşmacının hazırlanmasını gereksiz kılması", "Dinleyicilerin soru sormasını engellemesi"], "Canlandırma.",
  {"B": "Değil.", "C": "Ters.", "D": "Ters."}, "K18 ses taklidi"))
S.append(t("Z", ["geliştirme"], "\"Melis'in yaratıcı konuşmasından: 'Bir gün bir kedi vardı. Kedi yürüdü. Sonra eve gitti.'\"\n\n<b>Melis'in konuşmasını daha yaratıcı kılmak için yapması gereken en uygun değişiklik hangisidir?</b>",
  ["Kediye bir sorun ve beklenmedik bir macera ekleyip betimleyici ayrıntılarla anlatmak", "Cümleleri daha da kısaltmak", "Kediyi çıkarıp yalnızca evi anlatmak", "Konuşmayı yazılı metinden okumak"], "Çatışma + ayrıntı.",
  {"B": "Ters.", "C": "Ters.", "D": "Ters."}, "K19 yaratıcılığı artırma"))
S.append(gr("Z", ["öneri"], "<b>Grafiğe göre kukla etkinliğine katılımı artırmak için en uygun öneri hangisidir?</b>",
  ["Öğrencilerin kendi kuklalarını tasarlayıp küçük gruplarla kısa gösteriler hazırlamasını sağlamak", "Kukla etkinliğini kaldırmak", "Yalnızca hikâye zarı etkinliğini yapmak", "Kukla gösterisini öğretmenin tek başına yapması"], "Katılımı artırma.",
  {"B": "Kaçınma.", "C": "Kaçınma.", "D": "Katılımı azaltır."}, "K20 grafikten öneri"))
O = []
O.append(M("K", "resim", R + D["V01"].strip(),
  [("a", "Zarlardaki en az dört ögeyi kullanarak bir hikâyenin ilk iki cümlesini yazınız.", "Özgün cümleler", 6),
   ("b", "Hikâyeniz için yaratıcı bir başlık öneriniz.", "Pusulasını Kaybeden Kedi vb.", 6)],
  "a ve b doğru: 12 puan.", "a 6; b 6.", "Yanıt yok.", **W("V01")))
O.append(M("O", "resim", R + D["V04"].strip(),
  [("a", "Kerem'in yaptığı etkinliği adlandırınız.", "Nesne konuşturma / kişileştirme", 6),
   ("b", "Radyonun ağzından iki cümlelik bir anı yazınız.", "Birinci ağızdan özgün anı", 6)],
  "a ve b doğru: 12 puan.", "a 6; b 6.", "Yanıt yok.", **W("V04")))
O.append(M("O", "resim", R + D["V05"].strip(),
  [("a", "Hikâye için iki farklı son yazınız.", "İki özgün son", 6),
   ("b", "Hangi sonun daha yaratıcı olduğunu gerekçesiyle belirtiniz.", "Beklenmedik olması vb.", 6)],
  "a ve b doğru: 12 puan.", "a 6; b 6.", "Yanıt yok.", **W("V05")))
O.append(M("Z", "grafik", GT + "Değerler: hikâye zarı 14, nesne konuşturma 9, sonu değiştirme 11, kukla 6.",
  [("a", "En çok ve en az tercih edilen etkinlikler arasındaki farkı yazınız.", "14-6=8", 5),
   ("b", "Nesne konuşturma etkinliği için sınıfa yaratıcı bir konu önerisi yazınız.", "Bir silginin gözünden sınav günü vb.", 6)],
  "a ve b doğru: 11 puan.", "a 5; b 6.", "Grafik okunamamış.", **W("G01")))
O.append(M("Z", "metin", "\"Ya bir gün bütün kitaplar konuşmaya başlasaydı?\" sorusundan yola çıkarak sınıfta anlatacağınız yaratıcı bir konuşma metni yazınız. Metninizde en az iki kitabı konuşturunuz, beklenmedik bir olay kurgulayınız, betimleyici ayrıntılar ve diyaloglar kullanınız; konuşmanızı dinleyiciyi düşündüren özgün bir sonla bitiriniz.",
  [], "Ölçütlerin tamamı: 53 puan.", "İki kitabın konuşturulması (10); beklenmedik olay (12); betimleme ve diyalog (14); özgün son (10); yazım (7).", "Metin yok.",
  puan=53, beklenen="Kişileştirme, kurgu, betimleme ve özgün son içeren yaratıcı konuşma metni.", cevap_mm=140))
bitir(7, K, MET, H, "T7_K7", "Yaratıcı Konuşma", S, O, kok)
