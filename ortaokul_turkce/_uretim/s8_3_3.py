"""8 · T.8.3.3 · Farklı yazı karakterleriyle yazılmış yazıları okuma."""
import sys; sys.path.insert(0, "/home/user/repo/ortaokul_turkce/_uretim")
from ortak8s import *
K = "T.8.3.3"; MET = "Farklı yazı karakterleri ile yazılmış yazıları okur."; H = "1. Tema · farklı yazı karakterleri"
TARIF = plan(K); kok, SET, V, W = kur(8, K, TARIF, {}); D = betim(K)
ILKE = "Yazılar el yazısı (bitişik, eğik), basılı (düz, kalın, eğik), süslü yazı ve hat gibi farklı karakterlerle yazılabilir; okuyucu bu yazıları tanıyıp akıcı okumayı öğrenir. Yazı karakteri, metnin amacı ve ortamıyla da ilişkilidir."
q, t = yapici(K, ILKE, "farklı yazı karakterleri", D, V)
om = lambda z, v, g, tam, kis, tur="resim": M(z, tur, R + D[v].strip(), g, tam, kis, "Yanıt yok.", **W(v))
S = []
S.append(q("K", ["serüven"], "V01", "", "<b>Kartlardaki yazı araçları yazının hangi özelliğini gösterir?</b>",
  ["Yazının tarih boyunca farklı malzeme ve biçimlerde kaydedildiğini", "Yazının yalnızca kâğıda yazıldığını", "Yazının hiç değişmediğini", "Yazının yalnızca bilgisayarda okunduğunu"], "Serüven.",
  {"B": "Yanlış.", "C": "Ters.", "D": "Yanlış."}, "K1 yazının serüveni"))
S.append(q("O", ["büyüteç"], "V02", "", "<b>Dedenin eski mektubu büyüteçle okumasının en olası nedeni hangisidir?</b>",
  ["Eski el yazısının küçük ve okunması zor olması", "Mektubun boş olması", "Mektubun bilgisayarda yazılması", "Dedenin mektubu yırtmak istemesi"], "El yazısı.",
  {"B": "Yanlış.", "C": "Ters.", "D": "İlgisiz."}, "K2 eski el yazısı"))
S.append(q("K", ["bitişik"], "V03", "", "<b>Ali'nin tahtadaki yazıyı rahat okuyabilmesi için öğrenmesi gereken yazı türü hangisidir?</b>",
  ["Bitişik el yazısı", "Hat sanatı", "Süslü davetiye yazısı", "Matbaa harfleri"], "Tahta.",
  {"B": "Değil.", "C": "Değil.", "D": "Değil."}, "K3 bitişik yazı"))
S.append(q("Z", ["hat"], "V04", "", "<b>Elif ve Zeynep'in baktığı levhadaki yazı türü için hangisi söylenebilir?</b>",
  ["Özel kalemlerle sanatsal biçimde yazılan geleneksel bir yazı sanatıdır.", "Bilgisayarda yazılan düz bir yazıdır.", "Gazete manşetidir.", "Telefon mesajıdır."], "Hat.",
  {"B": "Değil.", "C": "Değil.", "D": "Değil."}, "K4 hat sanatı"))
S.append(q("O", ["sütun"], "V06", "", "<b>Grafiğe göre öğrencilerin okurken en çok zorlandığı yazı türü ve bunu belirten öğrenci sayısı hangisidir?</b>",
  ["Bitişik el yazısı – 14", "Süslü yazı – 9", "Eğik yazı – 5", "Kalın düz yazı – 1"], "En çok.",
  {"B": "İkinci.", "C": "Üçüncü.", "D": "En az."}, "K5 sütun en çok", tur="grafikli"))
S.append(q("K", ["iki panel"], "V07", "", "<b>İki paneldeki yazılar karşılaştırıldığında hangisi söylenebilir?</b>",
  ["Soldaki kişisel el yazısı, sağdaki basılı yazıdır.", "İkisi de el yazısıdır.", "İkisi de basılı yazıdır.", "Soldaki basılı, sağdaki el yazısıdır."], "Kartpostal/yazıcı.",
  {"B": "Değil.", "C": "Değil.", "D": "Ters."}, "K6 el/basılı"))
S.append(q("Z", ["davetiye"], "V08", "", "<b>Davetiyede süslü yazı kullanılmasının en olası amacı hangisidir?</b>",
  ["Özel bir günü zarif ve estetik bir görünümle duyurmak", "Okumayı tamamen zorlaştırmak", "Bilimsel bilgi vermek", "Yazım hatalarını gizlemek"], "Estetik.",
  {"B": "Ters.", "C": "Değil.", "D": "Değil."}, "K7 süslü yazı amacı"))
S.append(q("O", ["not"], "V09", "", "<b>Emre'nin buzdolabındaki notu telefondaki mesaja göre daha yavaş okumasının nedeni hangisidir?</b>",
  ["Notun eğri ve kişisel el yazısıyla yazılmış olması", "Notun daha uzun olması", "Telefonun bozuk olması", "Notun boş olması"], "El yazısı.",
  {"B": "Bilgi yok.", "C": "Değil.", "D": "Değil."}, "K8 el yazısı notu"))
S.append(q("K", ["pasta"], "V10", "", "<b>Grafiğe göre öğrencilerin yarısının okumayı en kolay bulduğu yazı türü hangisidir?</b>",
  ["Kalın düz yazı", "Eğik yazı", "Bitişik el yazısı", "Süslü yazı"], "%50.",
  {"B": "%20.", "C": "%15.", "D": "%15."}, "K9 pasta en kolay", tur="grafikli"))
S.append(q("Z", ["çizgi"], "V11", "", "<b>Grafiğe göre Ali'nin bitişik el yazısını okuma hızı için en doğru yargı hangisidir?</b>",
  ["Çalıştıkça artmış ancak 5. haftada hâlâ düz yazı hızının altında kalmıştır.", "Düz yazı hızını geçmiştir.", "Hiç değişmemiştir.", "Haftadan haftaya azalmıştır."], "40→70 < 90.",
  {"B": "70<90.", "C": "Arttı.", "D": "Ters."}, "K10 çizgi yorumu", tur="grafikli"))
S.append(q("O", ["müze"], "V12", "", "<b>Defne'nin müzede incelediği yazı malzemeleri hangi döneme aittir?</b>",
  ["Kâğıt ve matbaadan önceki eski dönemlere", "Bilgisayar çağına", "Matbaanın icadından sonraya", "Günümüze"], "Kil, papirüs.",
  {"B": "Değil.", "C": "Değil.", "D": "Değil."}, "K11 eski yazı malzemesi"))
S.append(q("K", ["gazete"], "V13", "", "<b>Gazete sayfasında en kalın ve büyük yazının manşette kullanılmasının amacı hangisidir?</b>",
  ["En önemli haberi öne çıkarıp okurun dikkatini çekmek", "Sayfayı doldurmak", "Haberi gizlemek", "Okumayı yavaşlatmak"], "Vurgu.",
  {"B": "Değil.", "C": "Ters.", "D": "Ters."}, "K12 manşet yazısı"))
S.append(q("O", ["tarif"], "V15", "", "<b>Defne'nin ninesinin eski el yazısı tarif kartını okurken yapabileceği en uygun davranış hangisidir?</b>",
  ["Anlayamadığı harfleri ninesine sorup kelimeleri bağlamdan tahmin etmek", "Kartı hemen bırakmak", "Kartı internette aramak", "Tarifi okumadan uydurmak"], "Strateji.",
  {"B": "Kaçış.", "C": "Değil.", "D": "Yanlış."}, "K13 el yazısını okuma stratejisi"))
S.append(t("K", ["tanım"], "<b>Aşağıdakilerden hangisi bir yazı karakteri türü <u>değildir</u>?</b>",
  ["Noktalama yazısı", "Bitişik el yazısı", "Eğik yazı", "Kalın yazı"], "Yok.",
  {"B": "Tür.", "C": "Tür.", "D": "Tür."}, "K14 tür olmayan"))
S.append(t("O", ["eğik yazı"], "<b>Basılı bir metinde bir kitap adının <i>eğik yazı</i> ile yazılmasının amacı hangisidir?</b>",
  ["Kitap adını metnin diğer bölümlerinden ayırıp vurgulamak", "Yazım hatasını göstermek", "Okumayı zorlaştırmak", "Metni süslemek dışında hiçbir amacı yoktur"], "Ayırt etme.",
  {"B": "Değil.", "C": "Ters.", "D": "Yanlış."}, "K15 eğik yazı işlevi"))
S.append(t("Z", ["öncüllü"], "\"Farklı yazı türlerini okumaya çalışan Selin: (I) El yazısıyla yazılmış eski mektupları okuma alıştırması yaptı. (II) Süslü yazıları hiç okumayıp atladı. (III) Okuyamadığı kelimeleri cümlenin anlamından tahmin etmeye çalıştı.\"\n\n<b>Selin'in hangi davranışları farklı yazı karakterlerini okuma becerisini geliştirir?</b>",
  ["I ve III", "Yalnız II", "I ve II", "II ve III"], "II kaçış.",
  {"B": "Yanlış.", "C": "II.", "D": "II."}, "K16 öncüllü beceri"))
S.append(t("O", ["ortam"], "<b>Aşağıdaki yazı türü–kullanım yeri eşleştirmelerinden hangisi en uygundur?</b>",
  ["Süslü yazı – düğün davetiyesi", "Kalın manşet yazısı – kişisel günlük", "Bitişik el yazısı – trafik levhası", "Hat sanatı – ders kitabı alıştırması"], "Uygun.",
  {"B": "Uygunsuz.", "C": "Uygunsuz.", "D": "Uygunsuz."}, "K17 yazı-ortam eşleştirme"))
S.append(t("K", ["amaç"], "<b>Farklı yazı karakterlerini okuyabilmenin bireye en önemli katkısı hangisidir?</b>",
  ["Günlük hayatta karşılaştığı her tür yazıyı anlayabilmesi", "Yalnızca bilgisayarda okuyabilmesi", "El yazısını unutması", "Kitap okumayı bırakması"], "Katkı.",
  {"B": "Dar.", "C": "Ters.", "D": "Ters."}, "K18 beceri katkısı"))
S.append(t("Z", ["uzun şıklı"], "<b>Aşağıdaki öğrencilerden hangisi farklı yazı karakterleriyle yazılmış yazıları okuma konusunda en etkili çalışmayı yapmıştır?</b>",
  ["Nehir, her hafta bir el yazısı mektup, bir gazete ve bir davetiye okuyup okuma hızını not etti; zorlandığı yazı türlerinde daha çok alıştırma yaptı.", "Kaan, yalnızca bilgisayar ekranındaki düz yazıları okudu.", "Ece, el yazısıyla yazılmış metinleri okumadan arkadaşına okuttu.", "Umut, süslü yazılı davetiyeleri okumadan çöpe attı."], "Planlı.",
  {"B": "Dar.", "C": "Kaçış.", "D": "Kaçış."}, "K19 etkili çalışma"))
S.append(t("O", ["büyük harf"], "\"Bir uyarı levhasında 'DİKKAT! KAYGAN ZEMİN' yazısının tamamı büyük harfle yazılmıştır.\"\n\n<b>Bu yazım biçiminin amacı hangisidir?</b>",
  ["Okuyucunun dikkatini hemen çekip uyarıyı vurgulamak", "Okumayı zorlaştırmak", "Yazıyı süslemek", "Yer kazanmak"], "Uyarı.",
  {"B": "Ters.", "C": "Değil.", "D": "Değil."}, "K20 büyük harf amacı"))
O = []
O.append(om("K", "V14", [("a", "Tablonun sütunlarını 'Yazı türü' ve 'Nerede karşılaşırız?' olarak düşünüp dört satırı doldurunuz.", "El yazısı/defter, basılı/ekran, hat/levha, tabela yazısı/çarşı", 8), ("b", "En zor okuduğunuz yazı türünü gerekçesiyle yazınız.", "Gerekçe", 4)], "a ve b doğru: 12 puan.", "a 8; b 4."))
O.append(om("O", "V05", [("a", "Dükkân tabelalarında farklı yazı karakterleri kullanılmasının amacını yazınız.", "Dikkat çekme, tanıtım", 6), ("b", "Bir kitapçı tabelası için uygun yazı karakterini gerekçesiyle öneriniz.", "Uygun öneri", 6)], "a ve b doğru: 12 puan.", "a 6; b 6."))
O.append(om("O", "V02", [("a", "Eski el yazısıyla yazılmış metinleri okumayı kolaylaştıracak iki yöntem yazınız.", "Büyüteç, bağlamdan tahmin", 6), ("b", "Bu metinleri okuyabilmenin kültürel önemini açıklayınız.", "Geçmişle bağ", 6)], "a ve b doğru: 12 puan.", "a 6; b 6."))
O.append(om("Z", "V11", [("a", "Ali'nin 1. ve 5. haftadaki okuma hızlarını ve artış miktarını yazınız.", "40, 70; +30", 5), ("b", "Ali'nin düz yazı hızına ulaşması için bir öneri yazınız.", "Düzenli alıştırma", 6)], "a ve b doğru: 11 puan.", "a 5; b 6.", tur="grafik"))
O.append(M("Z", "metin", "Ninenizin size el yazısıyla bıraktığı eski bir mektup, sokakta gördüğünüz bir dükkân tabelası ve elinize geçen bir davetiye arasındaki yazı farklarını anlatan bir yazı yazınız. Yazınızda her yazı türünün özelliklerini, okurken karşılaştığınız zorlukları ve bu zorlukları nasıl aştığınızı açıklayınız.",
  [], "Ölçütlerin tamamı: 53 puan.", "Üç yazı türünün özellikleri (21); zorluklar (12); çözümler (12); yazım (8).", "Metin yok.",
  puan=53, beklenen="Üç farklı yazı karakterini karşılaştıran ve okuma stratejisi öneren yazı.", cevap_mm=140))
bitir(8, K, MET, H, "T8_3_3", "Farklı yazı karakterleri", S, O, kok)
