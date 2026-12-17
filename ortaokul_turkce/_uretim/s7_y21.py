"""7 · T.Y.7.21 · Yazım kuralları ve noktalama işaretleri · Test 01 (20) + OYSS 01 (5)."""
import sys; sys.path.insert(0, "/mnt/project-files/ortaokul_turkce/_calisma/gen5")
from ortak5 import *
K = "T.Y.7.21"; MET = "Yazım kuralları ve noktalama işaretlerini uygulayabilme"
H = "1. Tema · 1-6. hafta · yazım ve noktalama"
ETIKETLI = {}
TARIF = {
 "V01": "Sekiz noktalama işareti kartı.", "V02": "Elif cümlesini yarıda bırakıyor: üç nokta.", "V03": "Koşa koşa, ağır ağır.",
 "V04": "Meyve ve sebze grupları arasında noktalı virgül.", "V05": "Kar / kâr, hala / hâlâ.", "V06": "Yağmur → şemsiye → kuru çanta.",
 "V07": "İlk kar (ünlem), hediye kutusu (soru).", "G01": "Sütun grafik: yazılarda en sık yapılan yazım yanlışları.",
}
kok, SET, V, W = kur(7, K, TARIF, ETIKETLI)
GK = "/mnt/project-files/gorseller/turkce/7/T.Y.7.21/"
bar(GK + "T7_Y21_G01.png", ["de/da", "ki", "mi", "Büyük harf"], [14, 6, 9, 11], "Sınıf yazılarında en sık yapılan yazım yanlışları", 16, "Yanlış sayısı")
R = "Görseli inceleyiniz.\n\n"
D = {k: "Görselde " + v + "\n\n" for k, v in {
"V01": "iki sıra hâlinde sekiz kart vardır: 1 nokta, 2 virgül, 3 noktalı virgül, 4 iki nokta, 5 üç nokta, 6 ünlem, 7 soru işareti, 8 düzeltme işareti (^).",
"V02": "Elif bir cümleyi yarıda bırakmaktadır; konuşma balonunun sonunda üç nokta vardır ve balonda giderek soluklaşan bisiklet, dağ ve bulut resimleri bulunmaktadır.",
"V03": "iki kare vardır: 1. karede çocuklar okula hızla koşmaktadır; 2. karede bir kağnı karlı yolda yavaşça ilerlemektedir; karelerin altında iki eş blok ve aralarında boşluk vardır.",
"V04": "aynı satırda iki grup kart vardır: solda virgülle ayrılmış meyve resimleri, ortada noktalı virgül, sağda virgülle ayrılmış sebze resimleri; satırın sonunda nokta vardır.",
"V05": "iki kart çifti vardır: 1. çiftte kar tanesi ile üstünde şapka işareti olan para kesesi; 2. çiftte yaşlı bir kadın (babanın kız kardeşi) ile üstünde iki şapka işareti olan duvar saati.",
"V06": "üç resimli bir zincir vardır: kara bulut ve yağmur → Defne şemsiyesini açıyor → kuru kalmış çanta; oklarda boş bağlaç kutuları bulunmaktadır.",
"V07": "iki kare vardır: 1. karede Can pencereden ilk karı görmüş, kollarını açmıştır, yanında ünlem kartı vardır; 2. karede Ece kapalı bir hediye kutusuna bakmaktadır, başında soru işareti kartı vardır.",
}.items()}
ILKE = "Yazım kuralları (ikilemeler, de/da, ki, mi, düzeltme işareti, büyük harf, kesme işareti) ve noktalama işaretleri anlamı doğru aktarmak için uygulanır."
def q(z, kal, v, metin, kok_, o, veri, c, mantik, **k):
    return Q(z, ["görselli"] + kal, "resim", R + D[v] + metin + kok_, o, "A", ILKE, veri, "Doğru cevap A'dır.", c, beceri="yazım-noktalama", mantik=mantik, **k, **V(v))
def t(z, kal, kok_, o, veri, c, mantik, **k):
    return Q(z, ["metin"] + kal, "metin", kok_, o, "A", ILKE, veri, "Doğru cevap A'dır.", c, beceri="yazım-noktalama", mantik=mantik, **k)
S = []
S.append(q("K", ["iki nokta"], "V01", "\"Çantama şunları koydum ( ) defter, kalem, silgi.\"\n\n", "<b>Ayraç içindeki yere hangi karttaki işaret konmalıdır?</b>",
  ["4 (iki nokta)", "3 (noktalı virgül)", "5 (üç nokta)", "2 (virgül)"], "Sıralamadan önce iki nokta.",
  {"B": "Yanlış işaret.", "C": "Yanlış işaret.", "D": "Yanlış işaret."}, "K1 iki nokta"))
S.append(q("O", ["eşleştirme"], "V01", "I. \"Eyvah, otobüsü kaçırdık( )\"\nII. \"Yarın okula gelecek misin( )\"\nIII. \"Sabah erkenden kalktım( )\"\n\n", "<b>Ayraç içindeki yerlere sırasıyla hangi kartlardaki işaretler konmalıdır?</b>",
  ["6 – 7 – 1", "7 – 6 – 1", "1 – 7 – 6", "6 – 1 – 7"], "Ünlem, soru, nokta.",
  {"B": "Sıra hatası.", "C": "Sıra hatası.", "D": "Sıra hatası."}, "K2 cümle sonu"))
S.append(q("K", ["üç nokta"], "V02", "", "<b>Elif'in konuşma balonundaki üç noktanın işlevi hangisidir?</b>",
  ["Tamamlanmamış, yarıda bırakılmış bir cümleyi göstermek", "Soru sormak", "Sıralama yapmak", "Cümleyi kesin bir yargıyla bitirmek"], "Yarıda bırakma.",
  {"B": "Soru işareti.", "C": "Virgül/iki nokta.", "D": "Nokta."}, "K3 üç nokta"))
S.append(q("O", ["ikileme"], "V03", "", "<b>Karelerdeki hareketleri anlatan ikilemelerin doğru yazılışı hangisidir?</b>",
  ["koşa koşa – ağır ağır", "koşakoşa – ağırağır", "koşa, koşa – ağır, ağır", "koşa-koşa – ağır-ağır"], "İkilemeler ayrı, işaretsiz yazılır.",
  {"B": "Bitişik yanlış.", "C": "Virgül konmaz.", "D": "Kısa çizgi konmaz."}, "K4 ikileme yazımı"))
S.append(q("Z", ["noktalı virgül"], "V04", "", "<b>Görseldeki düzene uygun olarak noktalanmış cümle hangisidir?</b>",
  ["\"Pazardan elma, armut, muz; havuç, ıspanak, pırasa aldık.\"", "\"Pazardan elma; armut; muz, havuç, ıspanak, pırasa aldık.\"", "\"Pazardan elma, armut, muz, havuç, ıspanak, pırasa aldık;\"", "\"Pazardan: elma armut muz havuç ıspanak pırasa aldık.\""], "Gruplar arası noktalı virgül, grup içi virgül.",
  {"B": "Yer hatası.", "C": "Grup ayrımı yok; sonda yanlış işaret.", "D": "Virgül yok."}, "K5 noktalı virgül"))
S.append(q("O", ["şapka"], "V05", "", "<b>Kart çiftlerine göre aşağıdaki cümlelerin hangisinde düzeltme işareti doğru kullanılmıştır?</b>",
  ["\"Esnaf bu yıl iyi kâr etti; halam hâlâ bizi bekliyor.\"", "\"Esnaf bu yıl iyi kar etti; hâlam hala bizi bekliyor.\"", "\"Kâr yağınca hâlam sevindi.\"", "\"Kar yağınca hâlam hala kâr etti.\""], "Kâr=kazanç; hala=akraba; hâlâ=şimdi de.",
  {"B": "Şapkalar ters.", "C": "Kar (yağış) şapkasız; hala şapkasız.", "D": "hâlam/hala hatalı."}, "K6 düzeltme işareti"))
S.append(q("O", ["bağlaç"], "V06", "", "<b>Zincirdeki ilişkiyi doğru yazım ve noktalamayla anlatan cümle hangisidir?</b>",
  ["\"Yağmur yağınca Defne şemsiyesini açtı, bu yüzden çantası kuru kaldı.\"", "\"Yağmur yağınca Defne şemsiyesini açtıda çantası kuru kaldı.\"", "\"Yağmur yağınca Defne, şemsiyesini açtı ki çantası, kuru kaldı mı.\"", "\"yağmur yağınca defne şemsiyesini açtı bu yüzden çantası kuru kaldı\""], "Doğru bağlaç, büyük harf, noktalama.",
  {"B": "de bitişik.", "C": "Gereksiz virgül, mi hatası.", "D": "Büyük harf ve noktalama yok."}, "K7 neden-sonuç cümlesi"))
S.append(q("K", ["ünlem-soru"], "V07", "", "<b>İki karedeki çocukların söyleyebileceği cümleler hangi seçenekte doğru noktalanmıştır?</b>",
  ["Can: \"Kar yağıyor!\" – Ece: \"Kutunun içinde ne var?\"", "Can: \"Kar yağıyor?\" – Ece: \"Kutunun içinde ne var!\"", "Can: \"Kar yağıyor.\" – Ece: \"Kutunun içinde ne var.\"", "Can: \"Kar yağıyor...\" – Ece: \"Kutunun içinde ne var;\""], "Sevinç ünlem, soru işareti.",
  {"B": "Ters.", "C": "Duygu ve soru yansımaz.", "D": "Yanlış işaretler."}, "K8 ünlem-soru"))
S.append(q("Z", ["öncüllü"], "V05", "I. \"Kar\" sözcüğü şapkasız yazıldığında gökten yağan yağışı anlatır.\nII. \"Hâlâ\" sözcüğü \"şimdi de, henüz\" anlamındadır.\nIII. \"Hala\" sözcüğü şapkalı yazılmalıdır.\n\n", "<b>Numaralanmış yargılardan hangileri doğrudur?</b>",
  ["I ve II", "Yalnız III", "II ve III", "I, II ve III"], "Hala (akraba) şapkasız.",
  {"B": "Ters.", "C": "III yanlış.", "D": "III yanlış."}, "K9 şapka öncül", sabit_sira=True))
S.append(Q("O", ["grafikli", "öncüllü"], "grafik", "Grafikte bir sınıfın yazılarında en sık yapılan yazım yanlışlarının sayısı verilmiştir: de/da 14, ki 6, mi 9, büyük harf 11.\n\nI. En sık yapılan yanlış \"de/da\"nın yazımıyla ilgilidir.\nII. Büyük harf yanlışları, \"mi\" yanlışlarından fazladır.\nIII. \"ki\" yanlışları toplam yanlışların yarısından fazladır.\n\n<b>Numaralanmış yargılardan hangileri doğrudur?</b>",
  ["I ve II", "Yalnız III", "II ve III", "I, II ve III"], "A", ILKE, "6/40.", "Doğru cevap A'dır.",
  {"B": "Hesap hatası.", "C": "III yanlış.", "D": "III yanlış."}, beceri="yazım-grafik", mantik="K10 grafik-yanlış", sabit_sira=True, **V("G01")))
S.append(q("K", ["virgül"], "V01", "\"Ali ( ) bugün okula gelmeyecek misin?\"\n\n", "<b>Ayraç içindeki yere seslenmeden sonra hangi karttaki işaret konmalıdır?</b>",
  ["2 (virgül)", "1 (nokta)", "4 (iki nokta)", "6 (ünlem)"], "Hitaptan sonra virgül.",
  {"B": "Cümleyi bitirir.", "C": "Açıklama işareti.", "D": "Hitapta ünlem sonra gelir değil."}, "K11 hitap virgülü"))
S.append(t("K", ["de/da"], "<b>Aşağıdaki cümlelerin hangisinde \"de/da\" doğru yazılmıştır?</b>",
  ["\"Ben de sinemaya geleceğim.\"", "\"Bende sinemaya geleceğim.\"", "\"Kitap masa da duruyor.\"", "\"Annem de evde değil, bahçe de.\""], "Bağlaç ayrı; hâl eki bitişik.",
  {"B": "Bağlaç bitişik.", "C": "Hâl eki ayrı.", "D": "\"bahçede\" hâl eki ayrı yazılmış."}, "K12 de/da"))
S.append(t("O", ["ki"], "<b>Aşağıdaki cümlelerin hangisinde \"ki\" yanlış yazılmıştır?</b>",
  ["\"Öyle yorulmuştumki hemen uyudum.\"", "\"Masadaki kitabı bana uzatır mısın?\"", "\"Duydum ki yarın kar yağacakmış.\"", "\"Benimki daha büyük.\""], "Bağlaç \"ki\" ayrı yazılır.",
  {"B": "Sıfat yapan -ki bitişik, doğru.", "C": "Bağlaç ayrı, doğru.", "D": "Zamir -ki bitişik, doğru."}, "K13 ki"))
S.append(t("Z", ["mi"], "<b>Aşağıdaki cümlelerin hangisinde soru eki \"mi\" doğru yazılmıştır?</b>",
  ["\"Yarın bize gelecek misin?\"", "\"Yarın bize gelecekmisin?\"", "\"Kitabı okudunmu?\"", "\"Sen mi geldin mi?\""], "Ayrı yazılır, kişi eki mi'ye eklenir.",
  {"B": "Bitişik.", "C": "Bitişik.", "D": "Gereksiz tekrar."}, "K14 mi"))
S.append(t("O", ["büyük harf"], "<b>Aşağıdaki cümlelerin hangisinde büyük harflerin kullanımı doğrudur?</b>",
  ["\"Atatürk, 19 Mayıs 1919'da Samsun'a çıktı.\"", "\"atatürk, 19 mayıs 1919'da samsun'a çıktı.\"", "\"Atatürk, 19 Mayıs 1919'da Samsun'a Çıktı.\"", "\"ATATÜRK, 19 mayıs 1919'da Samsun'a çıktı.\""], "Özel ad ve belirli tarih büyük harfle.",
  {"B": "Özel adlar küçük.", "C": "Eylem büyük harfle başlamaz.", "D": "Ay adı küçük; tamamı büyük yazım gereksiz."}, "K15 büyük harf"))
S.append(t("Z", ["kesme"], "<b>Aşağıdaki cümlelerin hangisinde kesme işareti yanlış kullanılmıştır?</b>",
  ["\"Okul'a erken geldim.\"", "\"Ankara'ya gittik.\"", "\"TBMM'yi ziyaret ettik.\"", "\"1923'te Cumhuriyet ilan edildi.\""], "Cins adlara kesme işareti konmaz.",
  {"B": "Özel ad, doğru.", "C": "Kısaltma, doğru.", "D": "Sayı, doğru."}, "K16 kesme"))
S.append(t("O", ["öncüllü"], "\"Elif'in yazısı: (I) 'Bahçede ki ağaçlar çiçek açtı.' (II) 'Sende mi bizimle geleceksin?' (III) 'Kardeşim de okula başladı.'\"\n\n<b>Numaralanmış cümlelerden hangilerinde yazım yanlışı vardır?</b>",
  ["I ve II", "Yalnız III", "II ve III", "I, II ve III"], "bahçedeki; sen de.",
  {"B": "III doğru.", "C": "III doğru.", "D": "III doğru."}, "K17 yanlış bulma", sabit_sira=True))
S.append(q("K", ["virgül"], "V01", "\"Kırtasiyeden kalem silgi defter ve cetvel aldım.\"\n\n", "<b>Bu cümlede 2 numaralı karttaki işaret nereye konmalıdır?</b>",
  ["\"kalem\" ve \"silgi\" sözcüklerinden sonra", "\"Kırtasiyeden\" ve \"cetvel\" sözcüklerinden sonra", "\"defter\" ve \"aldım\" sözcüklerinden sonra", "Yalnızca \"ve\" bağlacından önce"], "Eş görevli sözcükler arası.",
  {"B": "Yanlış yer.", "C": "Yanlış yer.", "D": "\"ve\"den önce virgül konmaz."}, "K18 sıralama virgülü"))
S.append(t("Z", ["uzun şıklı"], "<b>Aşağıdaki metinlerden hangisi yazım ve noktalama bakımından kusursuzdur?</b>",
  ["\"Dün akşam babaannem bize geldi. Bize eski bir masal anlattı: 'Bir varmış, bir yokmuş...' Hepimiz can kulağıyla dinledik.\"", "\"Dün akşam babaannem bize geldi, bize eski bir masal anlattıki 'bir varmış bir yokmuş' hepimiz can kulağıyla dinledik.\"", "\"dün akşam Babaannem bize geldi. Bize eski bir masal anlattı; Bir varmış, bir yokmuş... Hepimiz can kulağıyla dinledik\"", "\"Dün akşam babaannem bize geldi. bize eski bir masal anlattı. 'Bir varmış, bir yokmuş?' hepimiz can kulağıyla dinledik!\""], "İki nokta, tırnak, üç nokta, büyük harf.",
  {"B": "ki bitişik, noktalama eksik.", "C": "Büyük harf hataları, nokta eksik.", "D": "Büyük harf ve işaret hataları."}, "K19 kusursuz metin"))
S.append(t("O", ["uzun şıklı"], "\"Can bir mesaj yazmıştır: 'yarın saat 10 da kütüphane de buluşalımmı. bende kitap getiricem'\"\n\n<b>Mesajın yazım ve noktalama kurallarına uygun hâli hangisidir?</b>",
  ["\"Yarın saat 10'da kütüphanede buluşalım mı? Ben de kitap getireceğim.\"", "\"Yarın saat 10 da kütüphane de buluşalım mı? Bende kitap getireceğim.\"", "\"yarın saat 10'da kütüphanede buluşalımmı. Ben de kitap getiricem.\"", "\"Yarın saat 10'da kütüphane de buluşalım mı. ben de kitap getireceğim?\""], "Kesme, hâl eki, mi, de, büyük harf.",
  {"B": "Hâl eki ayrı, bende.", "C": "Büyük harf, mi, ağız.", "D": "Hâl eki, işaretler ters."}, "K20 mesaj düzeltme"))
O = []
O.append(M("K", "metin", "\"Can bir mesaj yazmıştır: 'yarın saat 10 da kütüphane de buluşalımmı. bende kitap getiricem'\"",
  [("a", "Mesajdaki dört yazım ya da noktalama yanlışını yazınız.", "10'da, kütüphanede, mi ayrı, ben de, büyük harf, soru işareti, getireceğim", 6),
   ("b", "Mesajı kurallara uygun biçimde yeniden yazınız.", "Yarın saat 10'da kütüphanede buluşalım mı? Ben de kitap getireceğim.", 6)],
  "a ve b doğru: 12 puan.", "a her yanlış 1,5; b 6.", "Yanlış bulunmamış."))
O.append(M("O", "resim", R + D["V05"].strip(),
  [("a", "Kart çiftlerindeki dört sözcüğü doğru yazılışlarıyla yazınız.", "kar, kâr, hala, hâlâ", 6),
   ("b", "\"kâr\" ve \"hâlâ\" sözcüklerini birer cümlede kullanınız.", "Doğru cümleler", 6)],
  "a ve b doğru: 12 puan.", "a 6; b 6.", "Sözcük yazılmamış.", **W("V05")))
O.append(M("O", "resim", R + D["V04"].strip(),
  [("a", "Görseldeki düzene uygun bir cümle yazınız.", "Meyve grubu, noktalı virgül, sebze grubu, nokta", 6),
   ("b", "Noktalı virgülün bu cümledeki işlevini açıklayınız.", "Virgülle ayrılmış grupları birbirinden ayırır", 6)],
  "a ve b doğru: 12 puan.", "a 6; b 6.", "Cümle yazılmamış.", **W("V04")))
O.append(M("Z", "grafik", "Grafikte bir sınıfın yazılarında en sık yapılan yazım yanlışlarının sayısı verilmiştir: de/da 14, ki 6, mi 9, büyük harf 11.",
  [("a", "En sık yapılan yanlışı ve bunun kuralını yazınız.", "de/da; bağlaç ayrı, hâl eki bitişik", 5),
   ("b", "Bu kural için birer doğru örnek cümle (bağlaç ve hâl eki) yazınız.", "Ben de geldim. / Evde kaldım.", 6)],
  "a ve b doğru: 11 puan.", "a 5; b 6.", "Grafik okunamamış.", **W("G01")))
O.append(M("Z", "metin", "Bir arkadaşınıza tatil planınızı anlatan kısa bir mektup yazınız. Mektubunuzda en az bir kez şu ögeleri kurallara uygun biçimde kullanınız: bağlaç olan \"de\", bağlaç olan \"ki\", soru eki \"mi\", bir ikileme, düzeltme işaretli bir sözcük, iki nokta, noktalı virgül ve ünlem. Yazdıktan sonra mektubunuzu yazım ve noktalama bakımından gözden geçirip kullandığınız ögelerin altını çiziniz.",
  [], "Ölçütlerin tamamı: 53 puan.", "Sekiz ögenin doğru kullanımı (her biri 4) 32; mektup biçimi 5; gözden geçirme ve işaretleme 6; anlam bütünlüğü 4; genel yazım-noktalama doğruluğu 6.", "Mektup yazılmamış.",
  puan=53, beklenen="İstenen yazım ve noktalama ögelerinin doğru kullanıldığı ve işaretlendiği mektup.", cevap_mm=140))
bitir(7, K, MET, H, "T7_Y21", "Yazım ve Noktalama", S, O, kok)
