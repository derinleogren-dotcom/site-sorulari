"""8 · T.8.3.21 · Metnin içeriğini yorumlama."""
import sys; sys.path.insert(0, "/home/user/repo/ortaokul_turkce/_uretim")
from ortak8s import *
K = "T.8.3.21"; MET = "Metnin içeriğini yorumlar."; H = "2. Tema · metni yorumlama"
TARIF = plan(K); kok, SET, V, W = kur(8, K, TARIF, {}); D = betim(K)
ILKE = "Metni yorumlamak; yazarın bakış açısını, öznel (kişisel görüş, duygu; kanıtlanamaz) ve nesnel (kanıtlanabilir bilgi) yargıları ayırt etmek, metinden kanıt göstererek görüş bildirmektir. Aynı olay farklı bakış açılarından farklı yorumlanabilir; yorum metindeki ipuçlarına dayanmalıdır."
q, t = yapici(K, ILKE, "metni yorumlama", D, V)
om = lambda z, v, g, tam, kis, tur="resim": M(z, tur, R + D[v].strip(), g, tam, kis, "Yanıt yok.", **W(v))
S = []
S.append(q("K", ["bakış"], "V01", "", "<b>Görseldeki iki panelden çıkarılabilecek en doğru yorum hangisidir?</b>",
  ["Aynı olay, kişilerin beklenti ve ihtiyaçlarına göre farklı duygularla karşılanabilir.", "Yağmur herkes için üzücüdür.", "Çiftçiler pikniği sevmez.", "Yağmur yalnızca tarlalara yağar."], "Bakış açısı.",
  {"B": "Çiftçi sevinçli.", "C": "Yok.", "D": "Yok."}, "K1 bakış açısı farkı"))
S.append(q("O", ["simgeler"], "V02", "\"Bu film, gördüğüm en sürükleyici yapımdı. Film 2 saat 10 dakika sürüyor.\"", "<b>Bu iki cümle, görseldeki simgelerle sırasıyla nasıl eşleştirilir?</b>",
  ["Yıldız (beğeni) – saat", "Cetvel – kalp", "Termometre – gülen yüz", "Saat – yıldız"], "Öznel/nesnel.",
  {"B": "Ters tür.", "C": "Değil.", "D": "Ters."}, "K2 simge öznel-nesnel"))
S.append(q("Z", ["gruplu"], "V03", "", "<b>Grafiğe göre köşe yazısının hangi paragrafı ağırlıklı olarak kanıtlanabilir bilgilere dayanmaktadır?</b>",
  ["2. paragraf", "1. paragraf", "3. paragraf", "4. paragraf"], "Nesnel 5.",
  {"B": "Öznel ağır.", "C": "Eşit.", "D": "Öznel 5."}, "K3 gruplu nesnel", tur="grafikli"))
S.append(q("K", ["özlem"], "V04", "\"Şimdiki çocuklar sokakta oynamayı bilmiyor. Bizim zamanımızda köyün her köşesi oyun alanıydı; o günler ne güzeldi!\"", "<b>Görselle de desteklenen bu metinde yazarın bakış açısıyla ilgili hangisi söylenebilir?</b>",
  ["Geçmişe özlem duyan, bugünü geçmişle karşılaştıran bir bakış açısı vardır.", "Yazar şehir hayatını övmektedir.", "Yazar tamamen nesnel bilgiler vermektedir.", "Yazar çocukluğunu hatırlamamaktadır."], "Ne güzeldi.",
  {"B": "Ters.", "C": "Öznel.", "D": "Ters."}, "K4 yazarın bakış açısı"))
S.append(q("O", ["atıf"], "V05", "\"(1) Kahraman her sabah fırına gidip ekmek alıyordu. (2) Fırıncı, ona her gün bir simit hediye ediyordu. (3) Yıllar sonra fırıncı yaşlanınca kahraman ona her gün yardıma gitti.\"", "<b>Elif, \"Metinde iyiliğin karşılıksız kalmadığı anlatılıyor.\" yorumunu desteklemek için hangi cümleleri kanıt olarak göstermelidir?</b>",
  ["2 ve 3", "Yalnız 1", "1 ve 2", "Yalnız 3"], "İyilik-karşılık.",
  {"B": "Değil.", "C": "Eksik.", "D": "Eksik."}, "K5 kanıt cümle"))
S.append(q("Z", ["iki gazete"], "V06", "\"Birinci gazete: 'Takımımız tarihi bir zafer kazandı!' İkinci gazete: 'Ev sahibi, hakem kararlarıyla güldü.'\"", "<b>Görseldeki iki gazetenin aynı maçı farklı yorumlaması neyi gösterir?</b>",
  ["Haberlerde de yazanın bakış açısının yoruma yansıyabileceğini", "Maçın iki kez oynandığını", "Gazetelerin aynı yazarlarca yazıldığını", "Fotoğrafın sahte olduğunu"], "Öznellik.",
  {"B": "Yok.", "C": "Ters.", "D": "Yok."}, "K6 haberde bakış"))
S.append(q("K", ["pasta"], "V07", "", "<b>Grafiğe göre deneme metniyle ilgili en doğru yorum hangisidir?</b>",
  ["Yazar kişisel görüş ve duygularına ağırlık vermiş, bunları bilgiyle de desteklemiştir.", "Metin yalnızca bilimsel bilgilerden oluşur.", "Metinde hiç kişisel görüş yoktur.", "Nesnel cümleler öznel cümlelerden fazladır."], "%60-%40.",
  {"B": "Değil.", "C": "Ters.", "D": "Ters."}, "K7 pasta yorum", tur="grafikli"))
S.append(q("O", ["sokak"], "V08", "\"Ali için sokak, bisikletiyle özgürce dolaşabileceği bir oyun alanıydı. Dedesi ise aynı sokağa bakınca yalnızca hızla geçen arabaları görüyor, torunu için endişeleniyordu.\"", "<b>Bu metinden hangi yorum çıkarılabilir?</b>",
  ["Kişilerin yaşı ve deneyimi, aynı yeri algılayışlarını etkiler.", "Ali arabaları sevmez.", "Dede bisiklet sürmeyi bilir.", "Sokakta hiç araba yoktur."], "Farklı algı.",
  {"B": "Yok.", "C": "Yok.", "D": "Ters."}, "K8 metinden yorum"))
S.append(q("Z", ["çizgi"], "V10", "\"Kasabamız her yıl daha fazla turist ağırlıyor; bu da ne kadar güzel bir yer olduğunun kanıtıdır.\"", "<b>Grafiğe göre bu yorumla ilgili hangisi doğrudur?</b>",
  ["2020'de ziyaretçi sayısı düştüğü için \"her yıl\" ifadesi verilerle çelişmektedir.", "Grafik yorumu tamamen desteklemektedir.", "Ziyaretçi sayısı her yıl azalmıştır.", "En çok ziyaretçi 2019'da gelmiştir."], "12→5.",
  {"B": "Çelişki.", "C": "Ters.", "D": "2023."}, "K9 grafikle yorumu sınama", tur="grafikli"))
S.append(q("K", ["tanıtım"], "V11", "\"Bu kitap 220 sayfadır. Yazarı 1950'de doğmuştur. Bence bu kitap, herkesin mutlaka okuması gereken bir başyapıttır.\"\n\nI. Birinci cümle nesneldir.\nII. İkinci cümle nesneldir.\nIII. Üçüncü cümle nesneldir.", "<b>Zeynep'in tanıtımıyla ilgili yargılardan hangileri doğrudur?</b>",
  ["I ve II", "Yalnız I", "I ve III", "I, II ve III"], "III öznel.",
  {"B": "II de.", "C": "III öznel.", "D": "III öznel."}, "K10 öncüllü öznel-nesnel"))
S.append(q("O", ["gezi"], "V12", "\"Sahildeki tekneler güneşin altında pırıl pırıl parlıyordu. Bu kasabanın denizi, gördüğüm en büyüleyici deniz.\"", "<b>Gezi yazarının bu cümlelerinden hangi yorum yapılabilir?</b>",
  ["Yazar, gezdiği yerden etkilenmiş ve duygularını öznel ifadelerle aktarmıştır.", "Yazar kasabayı hiç beğenmemiştir.", "Yazar yalnızca istatistik vermiştir.", "Yazar kasabaya hiç gitmemiştir."], "Büyüleyici.",
  {"B": "Ters.", "C": "Değil.", "D": "Ters."}, "K11 gezi yazısı yorumu"))
S.append(q("Z", ["yatay"], "V13", "", "<b>Grafiğe göre öykü yorumunu metinden en az kanıtla destekleyen öğrenci ve bu durumun sonucu hangisidir?</b>",
  ["Can; yorumu metinden yeterince kanıtla desteklenmediği için daha zayıf kalır.", "Ali; yorumu çok güçlüdür.", "Elif; yorumu kanıtsızdır.", "Zeynep; hiç alıntı yapmamıştır."], "1.",
  {"B": "En çok.", "C": "4.", "D": "3."}, "K12 kanıt sayısı", tur="grafikli"))
S.append(q("K", ["sonbahar"], "V15", "\"Sonbahar, dede için yitip giden günlerin hüznüydü; Elif içinse yaprak yığınlarında koşturmanın neşesi.\"", "<b>Bu cümleyle ilgili hangisi <u>söylenemez</u>?</b>",
  ["Sonbahar herkes için hüzün verici bir mevsimdir.", "Aynı mevsim farklı duygular uyandırmıştır.", "Cümlede karşıtlıktan yararlanılmıştır.", "Dedenin bakışında hüzün vardır."], "Elif neşeli.",
  {"B": "Doğru.", "C": "Hüzün-neşe.", "D": "Doğru."}, "K13 olumsuz yorum"))
S.append(t("O", ["nesnel"], "<b>Aşağıdaki cümlelerden hangisi nesneldir?</b>",
  ["Ankara, Türkiye'nin başkentidir.", "Ankara, Türkiye'nin en güzel şehridir.", "Bence Ankara'nın havası çok güzel.", "Ankara'da yaşamak harika bir duygu."], "Kanıtlanabilir.",
  {"B": "Öznel.", "C": "Öznel.", "D": "Öznel."}, "K14 nesnel ayırt"))
S.append(t("Z", ["öznel"], "<b>Aşağıdaki cümlelerin hangisinde kişisel bir görüş vardır?</b>",
  ["Bu şiirin dizeleri insanın içine işleyecek kadar dokunaklı.", "Şiir dört dörtlükten oluşur.", "Şair 1920'de doğmuştur.", "Şiir 1965'te yayımlanmıştır."], "Öznel.",
  {"B": "Nesnel.", "C": "Nesnel.", "D": "Nesnel."}, "K15 öznel ayırt"))
S.append(t("K", ["çıkarım-yorum"], "\"Kemal, sınav sonucunu görünce çantasını fırlattı, kimseyle konuşmadan odasına kapandı.\"\n\n<b>Bu cümleye dayanarak yapılabilecek en uygun yorum hangisidir?</b>",
  ["Kemal sınav sonucundan memnun kalmamıştır.", "Kemal sınavda birinci olmuştur.", "Kemal'in çantası yenidir.", "Kemal odasını çok sever."], "İpucu.",
  {"B": "Ters.", "C": "Yok.", "D": "Yok."}, "K16 davranıştan yorum"))
S.append(t("O", ["dayanaksız"], "\"Okuduğum hikâyede kahraman köyünden ayrılırken arkasına bakmadı.\"\n\n<b>Bu cümleye dayanarak yapılan yorumlardan hangisi metne dayanmayan bir yorumdur?</b>",
  ["Kahraman şehirde zengin olacaktır.", "Kahraman kararlı biri olabilir.", "Kahraman geçmişini geride bırakmak istiyor olabilir.", "Kahraman köyünden ayrılmıştır."], "Dayanaksız.",
  {"B": "Olası.", "C": "Olası.", "D": "Metinde."}, "K17 dayanaksız yorum"))
S.append(t("Z", ["bakış"], "\"Kimi insanlar şehrin gürültüsünden yakınır; oysa ben bu gürültüde hayatın canlılığını duyarım.\"\n\n<b>Yazarın bakış açısıyla ilgili hangisi doğrudur?</b>",
  ["Şehir gürültüsünü olumlu bir canlılık belirtisi olarak görmektedir.", "Şehirden nefret etmektedir.", "Sessizliği gürültüye tercih etmektedir.", "Şehir hakkında görüş bildirmemektedir."], "Oysa ben.",
  {"B": "Ters.", "C": "Ters.", "D": "Var."}, "K18 yazar tutumu"))
S.append(t("K", ["dönüştürme"], "\"Bu park 5000 metrekaredir.\"\n\n<b>Bu nesnel cümle öznel hâle nasıl getirilir?</b>",
  ["Bu park, şehrin en huzur veren köşesidir.", "Bu park 1990'da açılmıştır.", "Parkta 120 ağaç vardır.", "Park sabah 7'de açılır."], "Görüş.",
  {"B": "Nesnel.", "C": "Nesnel.", "D": "Nesnel."}, "K19 öznel dönüştürme"))
S.append(t("O", ["uzun şıklı"], "<b>Okuduğu bir metni yorumlayan öğrencinin izlemesi gereken en uygun yol hangisidir?</b>",
  ["Metindeki öznel ve nesnel yargıları ayırır, yazarın bakış açısını belirler; kendi görüşünü açıkça ifade ederken bu görüşü metinden alıntılarla destekler ve metinde dayanağı olmayan yorumlardan kaçınır.", "Metni okumadan görüş bildirir.", "Yazarın her söylediğini sorgulamadan doğru kabul eder.", "Yorumunu metne değil, yalnızca başkalarının söylediklerine dayandırır."], "Süreç.",
  {"B": "Dayanaksız.", "C": "Eleştirisiz.", "D": "Dayanaksız."}, "K20 yorum yolu"))
O = []
O.append(om("K", "V09", [("a", "\"Spor\" konusunda iki öznel ve iki nesnel cümle yazarak tabloyu doldurunuz.", "Uygun", 8), ("b", "Bir cümlenin neden nesnel olduğunu açıklayınız.", "Kanıtlanabilir", 4)], "a ve b doğru: 12 puan.", "a 8; b 4."))
O.append(om("O", "V14", [("a", "Tahtadaki metinden iki satırın işaretlenmesinin yorum yapmadaki önemini yazınız.", "Kanıt", 6), ("b", "Bir yorumu metinden alıntıyla destekleyen bir cümle örneği yazınız.", "Uygun", 6)], "a ve b doğru: 12 puan.", "a 6; b 6."))
O.append(om("O", "V08", [("a", "Ali ve dedenin sokağa bakışlarını birer cümleyle yazınız.", "Oyun alanı/tehlike", 6), ("b", "Bu farkın nedenini yorumlayınız.", "Yaş, deneyim", 6)], "a ve b doğru: 12 puan.", "a 6; b 6."))
O.append(om("Z", "V10", [("a", "En düşük ve en yüksek ziyaretçi yıllarını sayılarıyla yazınız.", "2020: 5 bin; 2023: 18 bin", 5), ("b", "Verilere dayanan nesnel bir yorum cümlesi yazınız.", "2020'den sonra sürekli artış", 6)], "a ve b doğru: 11 puan.", "a 5; b 6.", tur="grafik"))
O.append(M("Z", "metin", "\"Herkes kendi derdini en büyük dert sanır; oysa başkalarının yükünü görebilen insan, kendi yükünü daha kolay taşır.\"\n\nYukarıdaki sözü yorumlayan bir paragraf yazınız. Paragrafınızda sözdeki bakış açısını açıklayınız, sözü kendi yaşantınızdan bir örnekle destekleyiniz ve yorumunuzda en az bir öznel, bir nesnel cümleye yer veriniz.",
  [], "Ölçütlerin tamamı: 53 puan.", "Doğru yorum (16); bakış açısı (10); yaşantı örneği (12); öznel-nesnel cümle (8); yazım (7).", "Metin yok.",
  puan=53, beklenen="Sözü kanıt ve örnekle yorumlayan paragraf.", cevap_mm=140))
bitir(8, K, MET, H, "T8_3_21", "Metni yorumlama", S, O, kok)
