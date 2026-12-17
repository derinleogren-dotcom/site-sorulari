"""7 · T.K.7.3 · Konuşmada amaç ve içerik seçimleri · Test 01 (20) + OYSS 01 (5)."""
import sys; sys.path.insert(0, "/mnt/project-files/ortaokul_turkce/_calisma/gen5")
from ortak5 import *
K = "T.K.7.3"; MET = "Konuşmasında amaç ve içeriğe yönelik seçimlerini yönetebilme"
H = "1. Tema · 1-2. hafta · konuşmada amaç ve içerik"
ETIKETLI = {}
TARIF = {
 "V01": "Bilgilendirme, ikna, eğlendirme amaçlı üç konuşma.", "V02": "Elif astronomi kulübü için roket konusunu seçiyor.", "V03": "Yusuf huzurevinde ve okul bahçesinde eski oyunları anlatıyor.",
 "V04": "İtfaiyeci yangın güvenliğini anlatıyor.", "V05": "Ece bayrak töreninde konuşuyor.", "V06": "Sütun grafik: sunum konusu tercihleri.",
}
kok, SET, V, W = kur(7, K, TARIF, ETIKETLI)
R = "Görseli inceleyiniz.\n\n"
D = {k: "Görselde " + v + "\n\n" for k, v in {
"V01": "üç konuşma sahnesi vardır: 1. Can arkasındaki bir grafiği göstererek konuşmaktadır; 2. Zeynep geri dönüşüm kutularını göstermektedir, yanında tik vardır; 3. Emre gülerek anlatmaktadır, arkadaşları da gülmektedir.",
"V02": "Elif düşünmektedir; düşünce balonunda kedi yavrusu, futbol topu ve roket resimleri vardır; roket daire içine alınmıştır. Yanda dinleyicileri gösteren kartta teleskop simgesi (astronomi kulübü) vardır.",
"V03": "iki kare vardır: 1. karede Yusuf huzurevinde koltuklarda oturan nine ve dedelere bilye torbası göstererek eski oyunları anlatmaktadır; 2. karede Yusuf okul bahçesinde arkadaşlarına aynı konuyu bir topla anlatmaktadır.",
"V04": "sınıfa gelen bir itfaiyeci öğrencilere yangın söndürücüyü göstermektedir; tahtada yangın alarmı ve toplanma alanı resimleri asılıdır; öğrencilerden birinin balonunda soru işareti vardır.",
"V05": "okul bahçesinde bir tören yapılmaktadır; Ece kürsüde konuşmaktadır; arkasında dalgalanan büyük bir Türk bayrağı vardır; önde sıra olmuş öğrenciler dinlemektedir.",
"V06": "7. sınıf öğrencilerinin sunum konusu tercihlerini gösteren sütun grafik vardır: bilim 8, spor 6, tarih 5, sanat 3, teknoloji 10 öğrenci.",
}.items()}
ILKE = "Konuşmacı; konuşmasının amacını (bilgilendirme, ikna, eğlendirme, duygu paylaşma) belirler, içeriğini bu amaca, dinleyiciye ve ortama göre seçer ve düzenler."
def q(z, kal, v, metin, kok_, o, veri, c, mantik, **k):
    return Q(z, ["görselli"] + kal, "resim", R + D[v] + metin + kok_, o, "A", ILKE, veri, "Doğru cevap A'dır.", c, beceri="amaç ve içerik", mantik=mantik, **k, **V(v))
def gr(z, kal, kok_, o, veri, c, mantik, **k):
    return Q(z, ["grafikli"] + kal, "grafik", R + D["V06"] + kok_, o, "A", ILKE, veri, "Doğru cevap A'dır.", c, beceri="amaç ve içerik", mantik=mantik, **k, **V("V06"))
def t(z, kal, kok_, o, veri, c, mantik, **k):
    return Q(z, ["metin"] + kal, "metin", kok_, o, "A", ILKE, veri, "Doğru cevap A'dır.", c, beceri="amaç ve içerik", mantik=mantik, **k)
S = []
S.append(q("K", ["amaç eşleme"], "V01", "", "<b>Üç konuşmanın amaçları sırasıyla hangisidir?</b>",
  ["Bilgilendirme – İkna – Eğlendirme", "İkna – Bilgilendirme – Eğlendirme", "Eğlendirme – İkna – Bilgilendirme", "Bilgilendirme – Eğlendirme – İkna"], "Grafik, tik, gülme.",
  {"B": "1-2 ters.", "C": "Ters.", "D": "2-3 ters."}, "K1 amaç eşleme"))
S.append(q("O", ["cümle"], "V01", "", "<b>Zeynep'in konuşmasına en uygun cümle hangisidir?</b>",
  ["\"Hepimiz atıklarımızı ayrıştırırsak doğayı koruyabiliriz; hadi bugün başlayalım!\"", "\"Geri dönüşüm kutuları üç renktedir.\"", "\"Dün çok komik bir şey oldu.\"", "\"Türkiye'de her yıl kaç ton plastik üretiliyor biliyor musunuz?\""], "İkna çağrısı.",
  {"B": "Bilgi.", "C": "Eğlence.", "D": "Bilgi sorusu."}, "K2 amaca uygun cümle"))
S.append(q("K", ["konu seçimi"], "V02", "", "<b>Elif'in roket konusunu seçmesinin en güçlü gerekçesi hangisidir?</b>",
  ["Dinleyicilerinin (astronomi kulübü) ilgi alanına uygun olması", "Roketin en büyük resim olması", "Kedi yavrularını sevmemesi", "Futbolu bilmemesi"], "Dinleyici.",
  {"B": "Dayanaksız.", "C": "Dayanaksız.", "D": "Dayanaksız."}, "K3 dinleyiciye göre konu"))
S.append(q("O", ["içerik"], "V03", "", "<b>Yusuf'un iki farklı ortamda yaptığı konuşmalarda içeriği nasıl uyarlaması en uygundur?</b>",
  ["Huzurevinde büyüklerin çocukluk anılarını hatırlatacak sorular sormak; okulda ise oyunların kurallarını öğretip oynatmak", "İki ortamda da aynı cümleleri kullanmak", "Huzurevinde yalnızca top oyunlarını anlatmak", "Okulda oyunların tarihini uzun uzun anlatmak"], "Dinleyiciye göre içerik.",
  {"B": "Uyarlama yok.", "C": "Uygunsuz.", "D": "Sıkıcı."}, "K4 ortama göre içerik"))
S.append(q("Z", ["öncüllü"], "V03", "I. Yusuf iki ortamda da aynı konuyu seçmiştir.\nII. Yusuf iki ortamda farklı materyaller kullanmıştır.\nIII. Yusuf'un konuşmalarının dinleyicileri aynı yaş grubundandır.\n\n", "<b>Numaralanmış yargılardan hangileri doğrudur?</b>",
  ["I ve II", "Yalnız I", "II ve III", "I, II ve III"], "III yanlış.", {"B": "II de.", "C": "III yanlış.", "D": "III yanlış."}, "K5 öncüllü ortam"))
S.append(q("K", ["amaç"], "V04", "", "<b>İtfaiyecinin konuşmasının temel amacı hangisidir?</b>",
  ["Öğrencileri yangın güvenliği konusunda bilgilendirmek", "Öğrencileri eğlendirmek", "İtfaiyeci olmayı özendirmek", "Yangın söndürücü satmak"], "Bilgilendirme.",
  {"B": "Değil.", "C": "Yan amaç.", "D": "Yok."}, "K6 konuk konuşmacı amacı"))
S.append(q("O", ["içerik seçimi"], "V04", "", "<b>İtfaiyecinin konuşmasında yer vermesi en gerekli içerik hangisidir?</b>",
  ["Yangın alarmı çaldığında toplanma alanına nasıl gidileceği", "İtfaiye aracının motor gücü", "İtfaiyenin kuruluş yılı", "İtfaiyecilerin üniforma renkleri"], "Amaca uygun.",
  {"B": "Gereksiz.", "C": "Gereksiz.", "D": "Gereksiz."}, "K7 amaca uygun içerik"))
S.append(q("Z", ["özel gün"], "V05", "", "<b>Ece'nin konuşmasında öne çıkması gereken amaç ve içerik hangisidir?</b>",
  ["Millî duyguları paylaşma; günün anlamı ve önemi", "Eğlendirme; komik anılar", "İkna; bir ürünü tanıtma", "Bilgilendirme; okulun yemek listesi"], "Tören.",
  {"B": "Uygunsuz.", "C": "Uygunsuz.", "D": "İlgisiz."}, "K8 özel gün konuşması"))
S.append(q("K", ["ton"], "V05", "", "<b>Ece'nin konuşmasında kullanması gereken dil ve ses tonu hangisidir?</b>",
  ["Ciddi, saygılı ve duygulu", "Şakacı ve gündelik", "Alaycı ve sert", "Fısıltılı ve tekdüze"], "Tören.",
  {"B": "Uygunsuz.", "C": "Uygunsuz.", "D": "Duyulmaz."}, "K9 ortama uygun ton"))
S.append(gr("K", ["sütun"], "<b>Grafiğe göre en çok tercih edilen sunum konusu hangisidir?</b>",
  ["Teknoloji", "Bilim", "Spor", "Sanat"], "10.", {"B": "8.", "C": "6.", "D": "3."}, "K10 grafik en çok"))
S.append(gr("O", ["hesaplama"], "<b>Bilim ve teknoloji konularını seçen öğrenci sayısı, diğer konuları seçenlerden kaç fazladır?</b>",
  ["4", "18", "14", "8"], "18-14.", {"B": "Toplam.", "C": "Diğerleri.", "D": "Yanlış."}, "K11 grafik karşılaştırma"))
S.append(gr("Z", ["öneri"], "<b>Grafiğe göre okulda düzenlenecek bir konuşma etkinliğinde dinleyicilerin ilgisini en çok çekecek konu ve amaç hangisi olur?</b>",
  ["Yeni teknolojileri tanıtan bilgilendirici bir konuşma", "Sanat tarihini anlatan uzun bir konuşma", "Tarihî olayların listelendiği bir konuşma", "Spor müsabakalarının kurallarını okuyan bir konuşma"], "En çok tercih.",
  {"B": "En az.", "C": "5.", "D": "6."}, "K12 grafikten konu seçimi"))
S.append(t("K", ["amaç belirleme"], "\"Nehir'in konuşmasından: 'Kitap okumak bizi başka dünyalara götürür. Bu yüzden her gün en az yarım saat okuyalım. Haydi, bugün okul kütüphanesine üye olun!'\"\n\n<b>Nehir'in konuşmasının amacı hangisidir?</b>",
  ["İkna etmek", "Eğlendirmek", "Bir olayı anlatmak", "Teşekkür etmek"], "Çağrı.", {"B": "Yok.", "C": "Yok.", "D": "Yok."}, "K13 amaç belirleme"))
S.append(t("O", ["gereksiz içerik"], "\"Kaan, 'Sağlıklı beslenme' konulu bilgilendirici konuşmasında şu bölümlere yer vermiştir: (I) Besin gruplarının tanıtımı, (II) Kahvaltının önemi, (III) Dün akşam izlediği futbol maçının sonucu, (IV) Su içmenin yararları.\"\n\n<b>Kaan'ın konuşmasından çıkarması gereken bölüm hangisidir?</b>",
  ["III", "I", "II", "IV"], "Konu dışı.", {"B": "Gerekli.", "C": "Gerekli.", "D": "Gerekli."}, "K14 konu dışı içerik"))
S.append(t("Z", ["öncüllü"], "\"Ozan, 'Okul bahçesine ağaç dikelim' önerisini müdüre sunacaktır.\"\n\nI. Ağaçların gölge ve temiz hava sağladığını gösteren bilgiler\nII. Dikim için uygun yerleri gösteren bir okul planı\nIII. En sevdiği ağaç türünün hangisi olduğu\n\n<b>Ozan'ın konuşmasının amacına ulaşması için numaralanmış içeriklerden hangilerine yer vermesi gerekir?</b>",
  ["I ve II", "Yalnız I", "II ve III", "I, II ve III"], "III kişisel.", {"B": "II de.", "C": "III gereksiz.", "D": "III gereksiz."}, "K15 öncüllü ikna içeriği"))
S.append(t("O", ["uzun şıklı"], "<b>Aşağıdaki konuşmacılardan hangisi içerik seçimini amacına ve dinleyicisine en uygun biçimde yapmıştır?</b>",
  ["Anaokulunda dişlerin bakımını anlatan Seda, kısa cümleler, renkli resimler ve bir diş fırçalama şarkısı kullandı.", "Velilere okulun başarılarını anlatan müdür, sözlerini öğrencilerin teneffüs oyunlarıyla doldurdu.", "Bilim şenliğinde deneyini anlatan Arda, deneyin aşamalarından hiç söz etmeden sonucunu açıkladı.", "Huzurevinde konuşan Mete, yaşlılara en yeni bilgisayar oyunlarının ayrıntılarını anlattı."], "Uyum.",
  {"B": "Konu dışı.", "C": "Eksik.", "D": "Dinleyiciye uygunsuz."}, "K16 içerik-dinleyici uyumu"))
S.append(t("K", ["eğlendirme"], "<b>Aşağıdaki konuşmalardan hangisinin amacı eğlendirmektir?</b>",
  ["Sınıf gecesinde arkadaşlarına başından geçen komik bir kamp anısını anlatan Burcu'nun konuşması", "Deprem tatbikatında talimat veren müdürün konuşması", "Bilimsel bir deneyin sonuçlarını açıklayan Oya'nın konuşması", "Okul meclisinde kantine sağlıklı yiyecek önerisi sunan Can'ın konuşması"], "Komik anı.",
  {"B": "Bilgi.", "C": "Bilgi.", "D": "İkna."}, "K17 eğlendirme amacı"))
S.append(t("Z", ["amaç değişimi"], "\"Selim, 'Plastik kirliliği' konusunda önce bilgilendirici bir konuşma yapmış; şimdi aynı konuyu ikna amaçlı olarak yeniden sunacaktır.\"\n\n<b>Selim'in yeni konuşmasında yapması gereken en önemli değişiklik hangisidir?</b>",
  ["Bilgilerin yanına dinleyicileri harekete geçirecek somut çağrılar ve gerekçeler eklemek", "Konuyu tamamen değiştirmek", "Bütün sayısal verileri çıkarmak", "Konuşmasını bir fıkrayla bitirmek"], "İkna = çağrı + gerekçe.",
  {"B": "Gereksiz.", "C": "Ters.", "D": "Amaç dışı."}, "K18 amaç değişince içerik"))
S.append(t("O", ["sınırlama"], "\"Gül'ün 'Türkiye'nin doğal güzellikleri' konulu konuşması için 3 dakika süresi vardır.\"\n\n<b>Gül'ün konusunu süreye göre en uygun biçimde nasıl sınırlaması gerekir?</b>",
  ["Konuyu \"Kapadokya'nın peri bacaları\" gibi tek bir doğal güzelliğe odaklamak", "Türkiye'nin bütün doğal güzelliklerini tek tek anlatmaya çalışmak", "Konuyu dünyanın doğal güzelliklerine genişletmek", "Süreyi dikkate almadan konuşmak"], "Daraltma.",
  {"B": "Sığmaz.", "C": "Genişletir.", "D": "Kural dışı."}, "K19 konuyu sınırlama"))
S.append(t("Z", ["sıralama"], "I. Amaca uygun içerik seçme\nII. Dinleyiciyi ve ortamı tanıma\nIII. Konuşmanın amacını belirleme\nIV. Gereksiz içerikleri ayıklama\n\n<b>Konuşmada amaç ve içerik seçim sürecinin en uygun sıralaması hangisidir?</b>",
  ["III – II – I – IV", "I – III – II – IV", "II – I – IV – III", "IV – III – II – I"], "Amaç, dinleyici, seçim, ayıklama.",
  {"B": "Amaç önce.", "C": "Amaç önce.", "D": "Ayıklama sonda."}, "K20 süreç sırası"))
O = []
O.append(M("K", "resim", R + D["V01"].strip(),
  [("a", "Üç konuşmanın amaçlarını yazınız.", "Bilgilendirme, ikna, eğlendirme", 6),
   ("b", "Emre'nin konuşmasına uygun bir giriş cümlesi yazınız.", "Size geçen yaz başıma gelen çok komik bir olayı anlatayım…", 6)],
  "a ve b doğru: 12 puan.", "a 6; b 6.", "Yanıt yok.", **W("V01")))
O.append(M("O", "resim", R + D["V03"].strip(),
  [("a", "Yusuf'un iki ortamdaki dinleyicilerini karşılaştırınız.", "Yaşlılar / yaşıtlar", 6),
   ("b", "Huzurevindeki konuşma için uygun iki içerik önerisi yazınız.", "Çocukluk oyunlarını sormak, bilye oyununu hatırlatmak", 6)],
  "a ve b doğru: 12 puan.", "a 6; b 6.", "Yanıt yok.", **W("V03")))
O.append(M("O", "resim", R + D["V05"].strip(),
  [("a", "Ece'nin konuşmasının amacını ve uygun ses tonunu yazınız.", "Millî duyguları paylaşma; ciddi, saygılı", 6),
   ("b", "Konuşma için uygun bir giriş cümlesi yazınız.", "Değerli öğretmenlerim, sevgili arkadaşlarım, bugün …", 6)],
  "a ve b doğru: 12 puan.", "a 6; b 6.", "Yanıt yok.", **W("V05")))
O.append(M("Z", "grafik", R + D["V06"].strip(),
  [("a", "Grafikte toplam kaç öğrencinin tercihi vardır ve en az tercih edilen konu hangisidir?", "32; sanat", 5),
   ("b", "Sanat konusunu dinleyicilere ilgi çekici kılmak için bir içerik önerisi yazınız.", "Teknolojiyle sanatı birleştirmek (dijital sanat) vb.", 6)],
  "a ve b doğru: 11 puan.", "a 5; b 6.", "Grafik okunamamış.", **W("G01" if False else "V06")))
O.append(M("Z", "metin", "Okul meclisinde \"Okulumuza bir kitap takas köşesi kurulmalıdır\" önerisini sunacaksınız; dinleyiciler öğretmenler ve öğrenci temsilcileridir. Konuşmanızın amacını belirtiniz ve bu amaca uygun içerik planını yazınız. Planınızda dinleyicileri ikna etmek için kullanacağınız en az üç içerik ögesini (gerekçe, örnek, veri, uygulama önerisi vb.) açıklayınız; konuşmanıza almayacağınız bir içeriği nedeniyle belirtiniz.",
  [], "Ölçütlerin tamamı: 53 puan.", "Amaç (8); üç içerik ögesi (21); dinleyiciye uygunluk (10); ayıklanan içerik ve nedeni (8); yazım (6).", "Plan yok.",
  puan=53, beklenen="İkna amacını belirten, dinleyiciye uygun üç içerik ögesi seçen ve gereksiz içeriği ayıklayan plan.", cevap_mm=140))
bitir(7, K, MET, H, "T7_K3", "Amaç ve İçerik", S, O, kok)
