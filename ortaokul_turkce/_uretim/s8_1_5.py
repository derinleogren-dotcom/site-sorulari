"""8 · T.8.1.5 · Dinlediğinin konusunu tespit etme."""
import sys; sys.path.insert(0, "/home/user/repo/ortaokul_turkce/_uretim")
from ortak8s import *
K = "T.8.1.5"; MET = "Dinlediklerinin/izlediklerinin konusunu tespit eder."; H = "1. Tema · dinlediğinin konusu"
TARIF = plan(K); kok, SET, V, W = kur(8, K, TARIF, {}); D = betim(K)
ILKE = "Konu, bir metinde üzerinde durulan, söz edilen olay, durum ya da düşüncedir; \"Metin neyi anlatıyor?\" sorusunun kısa cevabıdır ve metnin bütününü kapsamalıdır."
q, t = yapici(K, ILKE, "konu belirleme", D, V)
om = lambda z, v, g, tam, kis, tur="resim": M(z, tur, R + D[v].strip(), g, tam, kis, "Yanıt yok.", **W(v))
S = []
S.append(q("K", ["belgesel"], "V01", "", "<b>Ali ile babasının izlediği belgeselin konusu en çok hangisi olabilir?</b>",
  ["Küresel ısınma nedeniyle buzulların erimesi", "Denizlerdeki balık türleri", "Güneş'in yapısı", "Kutup gezisi hazırlıkları"], "Eriyen buz + güneş.",
  {"B": "Yok.", "C": "Dar.", "D": "Yok."}, "K1 belgesel konusu"))
S.append(q("O", ["radyo"], "V02", "", "<b>Zeynep'in dinlediği radyo programının konusu en çok hangisidir?</b>",
  ["Arıların bal yapımı", "Çiçek yetiştirme teknikleri", "Radyo yayıncılığının tarihi", "Mutfakta tatlı tarifleri"], "Arı-çiçek-petek.",
  {"B": "Kısmi.", "C": "İlgisiz.", "D": "İlgisiz."}, "K2 radyo konusu"))
S.append(q("Z", ["eşleştirme"], "V03", "Dinlenen metin: \"Günde saatlerce telefona bakmak uykumuzu ve derslerimizi olumsuz etkiliyor.\"\n\n", "<b>Bu metnin konusu görseldeki hangi kartla eşleşir?</b>",
  ["2. kart", "1. kart", "3. kart", "4. kart"], "Ekran süresi.",
  {"B": "Çevre.", "C": "Okuma.", "D": "Beslenme."}, "K3 kart eşleştirme"))
S.append(q("K", ["sütun"], "V04", "", "<b>Grafiğe göre okul radyosunda en çok yer verilen program konusu hangisidir?</b>",
  ["Müzik", "Bilim", "Spor", "Çevre"], "10.",
  {"B": "8.", "C": "6.", "D": "5."}, "K4 sütun en çok", tur="grafikli"))
S.append(q("O", ["konferans"], "V05", "", "<b>Defne'nin dinlediği konferansın konusu en çok hangisidir?</b>",
  ["Uzay araştırmaları", "Bilim insanlarının hayatı", "Sahne düzenlemesi", "Okul konferans salonları"], "Gezegen + roket.",
  {"B": "Dar.", "C": "İlgisiz.", "D": "İlgisiz."}, "K5 konferans konusu"))
S.append(q("Z", ["pasta"], "V06", "", "<b>Grafiğe göre podcast bölümünün konusu hangisidir ve bölümün yüzde kaçını oluşturur?</b>",
  ["Uyku düzeni – %60", "Reklam – %15", "Dinleyici soruları – %10", "Giriş-tanıtım – %15"], "Ana konu.",
  {"B": "Konu değil.", "C": "Konu değil.", "D": "Konu değil."}, "K6 pasta ana konu", tur="grafikli"))
S.append(q("O", ["iki panel"], "V07", "", "<b>Videonun bütününün konusu en doğru hangi seçenekte verilmiştir?</b>",
  ["Deprem anında ve sonrasında yapılması gerekenler", "Masa altına saklanma oyunu", "Deprem çantasının içindekiler", "Toplanma alanlarının yerleri"], "İki panel kapsayan.",
  {"B": "Yanlış.", "C": "Dar.", "D": "Dar."}, "K7 kapsayıcı konu"))
S.append(q("K", ["haber bülteni"], "V09", "", "<b>Grafiğe göre haber bülteninde en az süre ayrılan konu hangisidir?</b>",
  ["Kültür-sanat", "Hava durumu", "Sağlık", "Ekonomi"], "1 dk.",
  {"B": "2.", "C": "3.", "D": "4."}, "K8 yatay sütun en az", tur="grafikli"))
S.append(q("O", ["sesli kitap"], "V10", "", "<b>Can'ın dinlediği sesli kitabın konusu hakkında en güçlü ipucunu veren öge hangisidir?</b>",
  ["Kitap kapağındaki orman ve kurt resmi", "Can'ın parkta oturması", "Kulaklığın rengi", "Masanın biçimi"], "Kapak.",
  {"B": "Değil.", "C": "Değil.", "D": "Değil."}, "K9 konu ipucu"))
S.append(q("Z", ["gruplu sütun"], "V12", "", "<b>Grafiğe göre belgeseli izledikten sonra konuyu doğru belirleme oranı en çok artan sınıf ve artış miktarı hangisidir?</b>",
  ["8-A, 55 puan", "8-B, 45 puan", "8-A, 85 puan", "8-B, 70 puan"], "85-30.",
  {"B": "Daha az.", "C": "Son değer.", "D": "Son değer."}, "K10 gruplu artış", tur="grafikli"))
S.append(q("O", ["hikâye"], "V13", "Dede: \"Bu kervansaray, yüzyıllar önce yolcuların ve tüccarların konakladığı bir yerdi; deve kervanları burada dinlenirdi.\"\n\n", "<b>Dedenin anlattıklarının konusu hangisidir?</b>",
  ["Kervansarayların eski ticaret yolculuğundaki yeri", "Köy meydanının güzelliği", "Develerin beslenmesi", "Dedenin çocukluğu"], "Bütün.",
  {"B": "İlgisiz.", "C": "Dar.", "D": "Yok."}, "K11 dinlenen hikâye konusu"))
S.append(q("K", ["izleme listesi"], "V14", "", "<b>İzleme listesindeki 3. videonun konusu en çok hangisi olabilir?</b>",
  ["Seyahat ve gezi", "Pasta yapımı", "Futbol maçı", "Mikroskobik canlılar"], "Küre + uçak.",
  {"B": "2.", "C": "1.", "D": "4."}, "K12 video konusu"))
S.append(q("Z", ["tiyatro"], "V15", "", "<b>İzlenen tiyatro oyununun konusu en çok hangisi olabilir?</b>",
  ["İki arkadaşın küsmesi", "Ormanda kamp yapmak", "Tiyatro salonunun tarihi", "Ağaç dikme kampanyası"], "Sırt + kırık kalp.",
  {"B": "Dekor.", "C": "İlgisiz.", "D": "Dekor."}, "K13 tiyatro konusu"))
S.append(t("K", ["tanım"], "<b>Dinlenen bir metnin konusunu belirlemek için sorulması gereken temel soru hangisidir?</b>",
  ["Metinde neden söz ediliyor?", "Metni kim yazmış?", "Metin kaç dakika sürüyor?", "Metinde kaç kişi var?"], "Neyi anlatıyor.",
  {"B": "Değil.", "C": "Değil.", "D": "Değil."}, "K14 konu sorusu"))
S.append(t("O", ["metin"], "\"Dinlenen metin: 'Her yıl tonlarca plastik denizlere karışıyor. Bu atıklar balıkların ve kaplumbağaların yaşamını tehdit ediyor. Plastik kullanımını azaltmak, deniz canlılarını korumanın ilk adımıdır.'\"\n\n<b>Bu metnin konusu hangisidir?</b>",
  ["Plastik atıkların deniz canlılarına etkisi", "Kaplumbağaların beslenmesi", "Balıkçılık", "Denizlerin derinliği"], "Bütün.",
  {"B": "Dar.", "C": "İlgisiz.", "D": "İlgisiz."}, "K15 bilgi metni konusu"))
S.append(t("Z", ["ayırt"], "\"Dinlenen metin: 'Kitap okumak hayal gücünü geliştirir, kelime dağarcığını zenginleştirir. Okuyan bir çocuk kendini daha iyi ifade eder. Bu yüzden her gün biraz da olsa kitap okumalıyız.'\"\n\n<b>Bu metinle ilgili aşağıdakilerden hangisi konu değil ana fikirdir?</b>",
  ["Her gün düzenli olarak kitap okumalıyız.", "Kitap okumanın yararları", "Kitap okuma", "Okumanın kelime dağarcığına etkisi"], "Yargı = ana fikir.",
  {"B": "Konu.", "C": "Konu.", "D": "Konu (dar)."}, "K16 konu-ana fikir ayrımı"))
S.append(t("O", ["öncüllü"], "\"Dinlenen metin: 'Su, canlıların yaşamı için vazgeçilmezdir. Ancak tatlı su kaynakları giderek azalıyor. Dişlerimizi fırçalarken musluğu kapatmak gibi küçük önlemler büyük fark yaratır.'\"\nI. Su tasarrufu\nII. Tatlı su kaynaklarının korunması\nIII. Diş fırçalamanın önemi\n\n<b>Numaralanmış ifadelerden hangileri metnin konusu olarak gösterilebilir?</b>",
  ["I ve II", "Yalnız III", "II ve III", "I, II ve III"], "III ayrıntı.",
  {"B": "Ayrıntı.", "C": "III ayrıntı.", "D": "III ayrıntı."}, "K17 öncüllü konu"))
S.append(t("K", ["hatalı"], "\"Okulda dinlediği bir söyleşinin konusunu soran öğretmenine Kerem, 'Konuşmacı mavi bir ceket giymişti.' dedi.\"\n\n<b>Kerem'in cevabındaki yanlış hangisidir?</b>",
  ["Konu yerine konuyla ilgisiz bir ayrıntıyı söylemesi", "Kısa cevap vermesi", "Söyleşiyi dinlemesi", "Öğretmenine cevap vermesi"], "Ayrıntı.",
  {"B": "Değil.", "C": "Değil.", "D": "Değil."}, "K18 ayrıntıyı konu sanma"))
S.append(t("Z", ["uzun şıklı"], "<b>Aşağıdaki öğrencilerden hangisi dinlediği metnin konusunu doğru belirlemek için en uygun yolu izlemiştir?</b>",
  ["Nil, metni dinlerken sık tekrarlanan kavramları not etti, metnin başında ve sonunda vurgulanan düşünceye dikkat etti ve 'Metin neyi anlatıyor?' sorusuna kısa bir cevap verdi.", "Arda, metnin yalnızca ilk cümlesini dinledi ve onu konu olarak söyledi.", "Ece, metinde geçen en ilginç örneği konu olarak belirledi.", "Batu, metnin başlığını hiç düşünmeden konu olarak kabul etti."], "Doğru yol.",
  {"B": "Eksik.", "C": "Ayrıntı.", "D": "Yanıltıcı."}, "K19 konu bulma yolu"))
S.append(t("O", ["başlık-konu"], "\"Dinlenen metin: 'Selçuklu döneminde yapılan kervansaraylar, ticaret yolları üzerinde yolculara güvenli konaklama sağlıyordu. Bu yapılar ticaretin gelişmesine büyük katkı sundu.'\"\n\n<b>Bu metnin konusu hangisidir?</b>",
  ["Selçuklu kervansaraylarının ticarete katkısı", "Selçuklu sultanları", "Günümüz otelleri", "Yolculuk hazırlıkları"], "Bütün.",
  {"B": "İlgisiz.", "C": "İlgisiz.", "D": "İlgisiz."}, "K20 tarih metni konusu"))
O = []
O.append(om("K", "V03", [("a", "Kartların her birinin konusunu birer ifadeyle yazınız.", "Çevre kirliliği; teknoloji bağımlılığı; okuma alışkanlığı; sağlıklı beslenme", 8), ("b", "Bu konulardan birini seçerek bir radyo programı adı öneriniz.", "Uygun ad", 4)], "a ve b doğru: 12 puan.", "a 8; b 4."))
O.append(om("O", "V11", [("a", "Tablonun iki sütun başlığını 'Medya türü' ve 'Dinlediğim/izlediğim içeriğin konusu' olarak düşünüp her satıra bir örnek konu yazınız.", "Dört uygun konu", 8), ("b", "Konuyu belirlerken hangi soruyu sorduğunuzu yazınız.", "Metin neyi anlatıyor?", 4)], "a ve b doğru: 12 puan.", "a 8; b 4."))
O.append(om("O", "V08", [("a", "Öğretmenin okuduğu metnin konusunu belirlemek için öğrencilerin dikkat etmesi gereken iki noktayı yazınız.", "Tekrarlanan kavram, başta-sonda vurgu", 6), ("b", "Konu ile ana fikir arasındaki farkı açıklayınız.", "Konu: neyi anlatıyor; ana fikir: verilmek istenen ileti", 6)], "a ve b doğru: 12 puan.", "a 6; b 6."))
O.append(om("Z", "V04", [("a", "En çok ve en az yer verilen konuları sayılarıyla yazınız.", "Müzik 10; kitap tanıtımı 4", 5), ("b", "Okul radyosu için daha az işlenen bir konuyu artırmaya yönelik bir öneri yazınız.", "Kitap tanıtımı programı", 6)], "a ve b doğru: 11 puan.", "a 5; b 6.", tur="grafik"))
O.append(M("Z", "metin", "Son dinlediğiniz ya da izlediğiniz bir programı (belgesel, radyo programı, podcast, haber) düşününüz. Bu programın konusunu tek bir ifadeyle belirtiniz; konuyu nasıl belirlediğinizi programdan iki ayrıntıyla açıklayınız ve programın konusu ile ana fikri arasındaki farkı bu örnek üzerinden gösteren kısa bir yazı yazınız.",
  [], "Ölçütlerin tamamı: 53 puan.", "Konunun doğru ve kapsayıcı belirlenmesi (14); iki ayrıntıyla gerekçe (14); konu-ana fikir farkı (14); yazım (11).", "Metin yok.",
  puan=53, beklenen="Programın konusunu belirleyip gerekçelendiren ve ana fikirden ayıran yazı.", cevap_mm=140))
bitir(8, K, MET, H, "T8_1_5", "Dinlediğinin konusu", S, O, kok)
