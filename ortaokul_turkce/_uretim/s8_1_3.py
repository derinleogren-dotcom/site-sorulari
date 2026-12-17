"""8 · T.8.1.3 · Dinlediklerini özetleme · Test 01 (20) + OYSS 01 (5)."""
import sys; sys.path.insert(0, "/home/user/repo/ortaokul_turkce/_uretim")
from ortak8s import *
K = "T.8.1.3"; MET = "Dinlediklerini/izlediklerini özetler."
H = "1. Tema · dinlediğini özetleme"
ETIKETLI = {}
TARIF = plan(K)
kok, SET, V, W = kur(8, K, TARIF, ETIKETLI)
R = "Görseli inceleyiniz.\n\n"
D = {k: "Görselde " + v + "\n\n" for k, v in {
"V01": "sınıfta akıllı tahtada video izleyen öğrenciler arkadan görülmektedir; önde Elif defterine not almaktadır.",
"V02": "altı karelik bir film şeridi vardır: tohum, filiz, buğday tarlası, traktörle hasat, fırın ateşi, ekmek; karelerin altında boş numara daireleri bulunur.",
"V04": "üstten bir huniye çok sayıda küçük simge (kitap, saat, ev, ağaç, kişi silueti, yıldız) girmekte, huninin altından tek bir boş kart çıkmaktadır.",
"V05": "sahnede kürsüde konuşan bir öğretmen ve salonda arkadan görünen dinleyiciler (Ali, Zeynep, Defne) vardır; Zeynep not almaktadır.",
"V06": "600 sözcüklük bir konuşmanın dört farklı özetinin sözcük sayısını gösteren yatay sütun grafik vardır: Ali 400, Zeynep 120, Can 20, Defne 150.",
"V07": "öğretmenin özet ödevlerinde en sık gördüğü hataları gösteren pasta grafik vardır: gereksiz ayrıntı %40, ana fikri atlamak %25, kendi yorumunu eklemek %20, olay sırasını bozmak %15.",
"V08": "bir çember üzerinde altı soru simgesi (kişi silueti, harita iğnesi, saat, ampul, dişli çark, soru işareti) ve ortada boş bir kart vardır.",
"V09": "salonda televizyonda kelebeğin yaşam döngüsünü anlatan bir belgesel oynamaktadır; koltukta izleyen Zeynep'in elinde defter vardır.",
"V10": "koltukta bir nine, kitapsız ve elleriyle anlatarak masal anlatmaktadır; yerde Can ve Elif dinlemektedir.",
"V11": "gri satırlı bir not kâğıdında bazı satır parçaları renkli dikdörtgenlerle kutulanmıştır; sağda bu kutulardan oklarla beslenen boş bir özet kartı vardır.",
"V12": "oklarla bağlı dört kart vardır: kulak (dinle), kalem ve kâğıt (not al), ampul (ana fikri bul), kısa kâğıt (özetle).",
"V13": "10 dakikalık bir videoda iki dakikalık dilimlere göre Elif'in aldığı not sayısını gösteren sütun grafik vardır: 0-2: 3, 2-4: 5, 4-6: 2, 6-8: 6, 8-10: 4.",
"V14": "yatay bir ok üzerinde dört durak vardır: ev, yol tabelası, dağ, dalgalanan bayrak; her durağın altında boş bir kutu bulunur.",
"V15": "Ali elinde iki sayfalık uzun bir özet, Defne elinde kısa tek bir kart tutmaktadır; ikisinin üstünde boş balonlar vardır.",
"V03": "solda satırlarla dolu uzun bir not kâğıdı, ortada daralan huni biçimli bir ok, sağda yalnızca dört satırlık kısa bir kâğıt vardır.",
}.items()}
ILKE = "Dinlenen/izlenen bir metni özetlemek; ana fikri ve temel olayları/bilgileri seçip gereksiz ayrıntı ve kişisel yorum katmadan, sırasını koruyarak kendi cümleleriyle kısaca aktarmaktır."
def q(z, kal, v, metin, kok_, o, veri, c, mantik, tur="görselli", **k):
    return Q(z, [tur] + kal, "grafik" if tur == "grafikli" else "resim", R + D[v] + metin + kok_, o, "A", ILKE, veri, "Doğru cevap A'dır.", c, beceri="özetleme", mantik=mantik, **k, **V(v))
def t(z, kal, kok_, o, veri, c, mantik, **k):
    return Q(z, ["metin"] + kal, "metin", kok_, o, "A", ILKE, veri, "Doğru cevap A'dır.", c, beceri="özetleme", mantik=mantik, **k)
S = []
S.append(q("K", ["not"], "V01", "", "<b>Elif'in video izlerken not alması özetleme açısından en çok neyi kolaylaştırır?</b>",
  ["Ana fikri ve önemli bilgileri unutmadan özete aktarmayı", "Videoyu daha hızlı bitirmeyi", "Arkadaşlarıyla sohbet etmeyi", "Videodaki bütün cümleleri ezberlemeyi"], "Not → özet.",
  {"B": "İlgisiz.", "C": "İlgisiz.", "D": "Özet değil."}, "K1 not alma"))
S.append(q("O", ["sıralama"], "V02", "", "<b>Film şeridini izleyen bir öğrencinin yapacağı en doğru özet hangisidir?</b>",
  ["Toprağa ekilen tohum filizlenip buğday olur, hasat edilir ve fırında pişirilerek ekmeğe dönüşür.", "Ekmek fırında pişer, sonra tarlaya ekilir ve filizlenir.", "Traktörler tarlada çalışır.", "Buğday tarlaları sarı renklidir ve rüzgârda dalgalanır."], "Sıra + bütün.",
  {"B": "Sıra bozuk.", "C": "Eksik.", "D": "Ayrıntı."}, "K2 süreç özeti"))
S.append(q("K", ["benzetme"], "V04", "", "<b>Huniden yalnızca tek bir kartın çıkması özetlemenin hangi aşamasını anlatır?</b>",
  ["Çok sayıda bilgiden ana fikre ulaşmayı", "Bilgileri çoğaltmayı", "Bütün ayrıntıları korumayı", "Dinlemeyi bırakmayı"], "Süzme.",
  {"B": "Ters.", "C": "Ters.", "D": "İlgisiz."}, "K3 huni benzetmesi"))
S.append(q("O", ["konferans"], "V05", "", "<b>Zeynep'in konferansı arkadaşlarına özetlerken ilk cümlesi hangisi olmalıdır?</b>",
  ["Konferansın konusunu ve ana fikrini bildiren bir cümle", "Öğretmenin giydiği kıyafeti betimleyen bir cümle", "Salondaki dinleyici sayısını bildiren bir cümle", "Konferansı beğenip beğenmediğini anlatan bir cümle"], "Ana fikir önce.",
  {"B": "Ayrıntı.", "C": "Ayrıntı.", "D": "Yorum."}, "K4 özete giriş"))
S.append(q("Z", ["grafik"], "V06", "", "<b>Grafiğe göre özet uzunluğu bakımından en dengeli çalışmalar hangi iki öğrenciye aittir?</b>",
  ["Zeynep ve Defne", "Ali ve Can", "Ali ve Defne", "Can ve Zeynep"], "120 ve 150.",
  {"B": "Uzun/çok kısa.", "C": "Ali uzun.", "D": "Can çok kısa."}, "K5 özet uzunluğu", tur="grafikli"))
S.append(q("O", ["pasta"], "V07", "", "<b>Pasta grafiğe göre öğrencilerin özetlerinde en sık yaptığı hata hangisidir?</b>",
  ["Gereksiz ayrıntıya yer vermek", "Ana fikri atlamak", "Kendi yorumunu eklemek", "Olay sırasını bozmak"], "%40.",
  {"B": "%25.", "C": "%20.", "D": "%15."}, "K6 pasta en sık", tur="grafikli"))
S.append(q("K", ["5N1K"], "V08", "", "<b>Ortadaki boş karta yazılacak özetin hazırlanmasında çemberdeki simgeler hangi işlevi görür?</b>",
  ["Özete girecek temel bilgileri soru yoluyla belirlemeyi", "Özeti süslemeyi", "Özeti uzatmayı", "Özetin başlığını belirlemeyi"], "5N1K.",
  {"B": "Değil.", "C": "Değil.", "D": "Kısmen değil."}, "K7 5N1K işlevi"))
S.append(q("Z", ["belgesel"], "V09", "", "<b>Zeynep'in belgeselden yapacağı en uygun özet hangisidir?</b>",
  ["Kelebek; yumurta, tırtıl, koza ve kelebek evrelerinden geçerek yaşam döngüsünü tamamlar.", "Kelebeklerin kanatları çok renkli ve güzeldir.", "Belgesel çok ilginçti, herkes izlemeli.", "Önce kelebek uçar, sonra koza olur, en son yumurtadan çıkar."], "Bilgi sıralı.",
  {"B": "Ayrıntı.", "C": "Yorum.", "D": "Sıra bozuk."}, "K8 belgesel özeti"))
S.append(q("O", ["masal"], "V10", "", "<b>Can, ninesinin anlattığı masalı ertesi gün okulda özetleyecektir. Aşağıdakilerden hangisini <u>yapmamalıdır</u>?</b>",
  ["Ninesinin el hareketlerini ve ses tonunu ayrıntılı biçimde taklit etmek", "Masalın kahramanlarını belirtmek", "Olayları başından sonuna sırayla anlatmak", "Masalın verdiği iletiyi bir cümleyle söylemek"], "Gereksiz.",
  {"B": "Gerekli.", "C": "Gerekli.", "D": "Gerekli."}, "K9 yapılmaması gereken"))
S.append(q("K", ["anahtar sözcük"], "V11", "", "<b>Not kâğıdındaki renkli kutuların özet kartına oklarla bağlanması neyi gösterir?</b>",
  ["Özetin anahtar sözcüklerden yararlanılarak oluşturulduğunu", "Notların tamamının karta kopyalandığını", "Kutuların süs için çizildiğini", "Özetin notlardan bağımsız yazıldığını"], "Anahtar.",
  {"B": "Ters.", "C": "Değil.", "D": "Ters."}, "K10 anahtar sözcük"))
S.append(q("O", ["öncüllü"], "V12", "I. Dinleme adımından sonra not almaya geçilmiştir.\nII. Ana fikir, özetlemeden önce belirlenmiştir.\nIII. Özet, not alma aşamasından önce yazılmıştır.\n\n", "<b>Görseldeki adımlara göre numaralanmış yargılardan hangileri doğrudur?</b>",
  ["I ve II", "Yalnız I", "II ve III", "I, II ve III"], "III ters.",
  {"B": "II de.", "C": "III yanlış.", "D": "III yanlış."}, "K11 öncüllü adımlar"))
S.append(q("Z", ["sütun"], "V13", "", "<b>Grafiğe göre videonun en yoğun bilgi içerdiği düşünülebilecek dilim ve o dilimde alınan not sayısı hangisidir?</b>",
  ["6-8. dakika, 6 not", "2-4. dakika, 5 not", "4-6. dakika, 2 not", "8-10. dakika, 4 not"], "En çok.",
  {"B": "İkinci.", "C": "En az.", "D": "Değil."}, "K12 sütun en çok", tur="grafikli"))
S.append(q("O", ["olay çizgisi"], "V14", "", "<b>Olay çizgisi bir yolculuk hikâyesini özetlemek için kullanılacaktır. Duraklar hangi sırayla anlatılmalıdır?</b>",
  ["Evden çıkış – yolculuk – dağa tırmanış – zirveye bayrak dikme", "Bayrak dikme – evden çıkış – dağ – yol", "Dağ – ev – bayrak – yol", "Yol – bayrak – ev – dağ"], "Soldan sağa.",
  {"B": "Bozuk.", "C": "Bozuk.", "D": "Bozuk."}, "K13 olay çizgisi"))
S.append(t("K", ["tanım"], "<b>Aşağıdakilerden hangisi iyi bir özetin özelliği <u>değildir</u>?</b>",
  ["Dinlenen metindeki bütün örneklere yer vermesi", "Ana fikri içermesi", "Kendi cümleleriyle yazılması", "Olayların sırasını koruması"], "Ayrıntı ayıklanır.",
  {"B": "Özellik.", "C": "Özellik.", "D": "Özellik."}, "K14 özellik değil"))
S.append(t("O", ["hatalı"], "\"Radyoda dinlediği haberi özetleyen Emre şöyle dedi: 'Şehrimizde yeni bir kütüphane açıldı. Bence bu çok gereksiz, para boşa harcandı.'\"\n\n<b>Emre'nin özetindeki temel sorun hangisidir?</b>",
  ["Habere kişisel yorumunu katması", "Haberin konusunu belirtmesi", "Kısa cümle kurması", "Haberi kendi cümleleriyle aktarması"], "Yorum.",
  {"B": "Doğru.", "C": "Doğru.", "D": "Doğru."}, "K15 yorum katma"))
S.append(t("Z", ["metin"], "\"Dinlenen metin: 'Arılar yalnızca bal üretmez; bitkilerin tozlaşmasını sağlayarak meyve ve sebze üretimine de büyük katkı sunar. Arı sayısı azalırsa tarım ürünleri de azalır. Bu yüzden arıları korumak hepimizin görevidir.'\"\n\n<b>Bu metnin en uygun özeti hangisidir?</b>",
  ["Arılar tozlaşmayla tarıma katkı sağladığı için korunmalıdır.", "Arılar bal üretir.", "Meyve ve sebzeler sağlıklıdır.", "Arılar sokabilir, dikkatli olmalıyız."], "Bütün.",
  {"B": "Eksik.", "C": "İlgisiz.", "D": "Metinde yok."}, "K16 bilgi metni özeti"))
S.append(t("O", ["öncüllü"], "\"Bir söyleşiyi özetleyen Selin: (I) Konuşmacının ana düşüncesini ilk cümlede verdi. (II) Söyleşideki şakaları tek tek aktardı. (III) Özeti kendi cümleleriyle yazdı.\"\n\n<b>Selin'in hangi davranışları özetlemeye uygundur?</b>",
  ["I ve III", "Yalnız I", "I ve II", "II ve III"], "II gereksiz.",
  {"B": "III de.", "C": "II hatalı.", "D": "II hatalı."}, "K17 öncüllü davranış"))
S.append(t("K", ["amaç"], "<b>İzlediği bir filmi özetleyen kişinin temel amacı hangisidir?</b>",
  ["Filmin konusunu ve ana olaylarını kısaca aktarmak", "Filmin bütün sahnelerini anlatmak", "Yalnızca filmin sonunu söylemek", "Oyuncuların kıyafetlerini betimlemek"], "Amaç.",
  {"B": "Özet değil.", "C": "Eksik.", "D": "Ayrıntı."}, "K18 özetleme amacı"))
S.append(t("Z", ["uzun şıklı"], "<b>Aşağıdaki öğrencilerden hangisi izlediği belgeseli en doğru biçimde özetlemiştir?</b>",
  ["Deniz, izlerken aldığı notlardaki anahtar sözcüklerden yola çıktı; belgeselin konusunu, ana fikrini ve temel bilgilerini sırasıyla, kendi cümleleriyle beş cümlede anlattı.", "Kerem, belgeseldeki bütün cümleleri hatırladığı kadarıyla aynen tekrar etti.", "Ece, belgeselin yalnızca en çok hoşuna giden sahnesini uzun uzun anlattı.", "Umut, belgesel hakkında yalnızca 'Çok güzeldi.' dedi."], "Tam süreç.",
  {"B": "Tekrar.", "C": "Eksik.", "D": "Yorum."}, "K19 doğru özetleyen"))
S.append(t("O", ["dönüşüm"], "\"Öğretmen: 'Depremden önce evdeki dolapları duvara sabitlemeli, bir deprem çantası hazırlamalı ve toplanma alanını öğrenmeliyiz. Deprem anında çök-kapan-tutun hareketini yapmalı, sonrasında ise sakin bir biçimde binayı terk etmeliyiz.'\"\n\n<b>Bu konuşmanın en doğru özeti hangisidir?</b>",
  ["Depremden önce hazırlık yapmalı, deprem anında çök-kapan-tutun hareketini uygulamalı, sonra binayı sakince terk etmeliyiz.", "Deprem çantası hazırlamalıyız.", "Depremler çok tehlikelidir ve korkutucudur.", "Önce binayı terk etmeli, sonra dolapları sabitlemeliyiz."], "Sıralı tam.",
  {"B": "Eksik.", "C": "Yorum.", "D": "Sıra bozuk."}, "K20 sıralı bilgi özeti"))
O = []
O.append(M("K", "resim", R + D["V03"].strip(),
  [("a", "Görseldeki uzun nottan kısa kâğıda geçişin özetleme açısından anlamını açıklayınız.", "Ayrıntı elenir, temel bilgi kalır", 6),
   ("b", "Kısa kâğıda geçerken çıkarılması gereken iki bilgi türü yazınız.", "Ayrıntı, tekrar, örnek, yorum", 6)],
  "a ve b doğru: 12 puan.", "a 6; b 6.", "Yanıt yok.", **W("V03")))
O.append(M("O", "resim", R + D["V15"].strip(),
  [("a", "Ali ve Defne'nin özetlerini uzunluk açısından değerlendiriniz.", "Ali uzun; Defne kısa ve öz", 6),
   ("b", "Ali'ye özetini kısaltması için iki öneri yazınız.", "Ana fikre odaklan; ayrıntıyı çıkar", 6)],
  "a ve b doğru: 12 puan.", "a 6; b 6.", "Yanıt yok.", **W("V15")))
O.append(M("O", "resim", R + D["V02"].strip(),
  [("a", "Karelerin altındaki boş dairelere 1'den 6'ya kadar sıra numaralarını yazınız.", "Tohum 1 … ekmek 6", 6),
   ("b", "Film şeridini iki cümleyle özetleyiniz.", "Sıralı özet", 6)],
  "a ve b doğru: 12 puan.", "a 6; b 6.", "Yanıt yok.", **W("V02")))
O.append(M("Z", "grafik", R + D["V07"].strip(),
  [("a", "En sık ve en az yapılan hataları yüzdeleriyle yazınız.", "Gereksiz ayrıntı %40; olay sırası %15", 5),
   ("b", "En sık yapılan hatadan kaçınmak için bir yöntem önerip açıklayınız.", "Anahtar sözcük, 5N1K", 6)],
  "a ve b doğru: 11 puan.", "a 5; b 6.", "Grafik okunamamış.", **W("V07")))
O.append(M("Z", "metin", "Son izlediğiniz bir belgeseli, filmi ya da dinlediğiniz bir söyleşiyi onu izlememiş bir arkadaşınız için özetleyiniz. Özetinizde konuyu ve ana fikri belirtiniz, temel olay veya bilgileri sırasıyla aktarınız, gereksiz ayrıntı ve kişisel yorum eklemeyiniz, özeti kendi cümlelerinizle 80-100 sözcük arasında yazınız.",
  [], "Ölçütlerin tamamı: 53 puan.", "Konu ve ana fikir (12); temel bilgiler sırasıyla (14); ayrıntı/yorum ayıklama (10); kendi cümleleri ve uzunluk (10); yazım (7).", "Metin yok.",
  puan=53, beklenen="Konu ve ana fikri, temel bilgileri sırasıyla veren 80-100 sözcüklük özet.", cevap_mm=140))
bitir(8, K, MET, H, "T8_1_3", "Dinlediğini özetleme", S, O, kok)
