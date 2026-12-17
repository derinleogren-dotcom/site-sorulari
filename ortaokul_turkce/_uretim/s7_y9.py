"""7 · T.Y.7.9 · Yazısında karşılaştırma yapabilme · Test 01 (20) + OYSS 01 (5)."""
import sys; sys.path.insert(0, "/mnt/project-files/ortaokul_turkce/_calisma/gen5")
from ortak5 import *
K = "T.Y.7.9"; MET = "Yazısında karşılaştırma yapabilme"
H = "1. Tema · 1-6. hafta · karşılaştırma"
ETIKETLI = {}
TARIF = {
 "V01": "Venn: kedi – köpek.", "V02": "Dün–bugün tablosu: kağnı-kamyon, telgraf-telefon, mektup-bilgisayar.",
 "V03": "Köy ve şehir.", "V04": "Elma–armut özellik tablosu.", "V05": "Çizgi grafik: kıyı ve iç şehir sıcaklıkları.",
 "V06": "Parkın önce ve sonrası.", "G01": "Sütun grafik: kitap ve e-kitap tercihleri.", "G02": "Sütun grafik: iki sınıfın kitap okuma sayısı.",
}
kok, SET, V, W = kur(7, K, TARIF, ETIKETLI)
GK = "/mnt/project-files/gorseller/turkce/7/T.Y.7.9/"
bar(GK + "T7_Y9_G01.png", ["Basılı kitap", "E-kitap", "Sesli kitap"], [18, 8, 4], "7/A sınıfının okuma tercihi", 20, "Öğrenci")
bar(GK + "T7_Y9_G02.png", ["Eylül 7/A", "Eylül 7/B", "Ekim 7/A", "Ekim 7/B"], [40, 55, 62, 58], "İki sınıfın okuduğu kitap sayısı", 70, "Kitap")
R = "Görseli inceleyiniz.\n\n"
D = {k: "Görselde " + v + "\n\n" for k, v in {
"V01": "bir Venn şeması vardır: yalnız kedi tarafında ağaca tırmanma ve kum saati (çok uyuma); yalnız köpek tarafında tasma (dışarıda yürüyüşe çıkarılma); ortak alanda kalp (sevgi gösterme) ve ev (evde beslenebilme) simgeleri bulunmaktadır.",
"V02": "dün ve bugünü karşılaştıran bir tablo vardır: ulaşımda kağnı–kamyon, iletişimde telgraf–akıllı telefon, haberleşmede mektup zarfı–bilgisayar.",
"V03": "iki kare vardır: 1. karede avlulu taş ev, tavuklar, ağaçlar ve geniş gökyüzü olan bir köy; 2. karede yüksek apartmanlar, trafik ışığı, otobüs ve dar gökyüzü olan bir şehir.",
"V04": "elma ve armudu karşılaştıran bir tablo vardır; özellikler 1-5 arası noktayla puanlanmıştır: renk çeşitliliği elma 4 armut 3, ağırlık elma 3 armut 4, sululuk elma 3 armut 5, sevilme elma 5 armut 4.",
"V06": "aynı park köşesinin iki hâli vardır: 1. karede yerde şişeler ve kâğıtlar, kurumuş çiçekler, boş bank; 2. karede çöp kutuları, açmış çiçekler ve bankta kitap okuyan Ece.",
}.items()}
ILKE = "Karşılaştırmada iki ya da daha çok varlık aynı ölçütlere göre benzerlik ve farklılıklarıyla ele alınır; \"ise, oysa, -den daha, her ikisi de, benzer biçimde\" gibi ifadeler kullanılır."
def q(z, kal, v, metin, kok_, o, veri, c, mantik, **k):
    return Q(z, ["görselli"] + kal, "resim", R + D[v] + metin + kok_, o, "A", ILKE, veri, "Doğru cevap A'dır.", c, beceri="karşılaştırma", mantik=mantik, **k, **V(v))
def gr(z, kal, v, metin, kok_, o, veri, c, mantik, **k):
    return Q(z, ["grafikli"] + kal, "grafik", metin + kok_, o, "A", ILKE, veri, "Doğru cevap A'dır.", c, beceri="karşılaştırma-grafik", mantik=mantik, **k, **V(v))
def t(z, kal, kok_, o, veri, c, mantik, **k):
    return Q(z, ["metin"] + kal, "metin", kok_, o, "A", ILKE, veri, "Doğru cevap A'dır.", c, beceri="karşılaştırma", mantik=mantik, **k)
SIC = "Grafikte kıyıdaki bir şehir ile iç bölgedeki bir şehrin aylık ortalama sıcaklıkları verilmiştir: kıyı şehri ocakta 9 °C, temmuzda 25 °C; iç şehir ocakta 0 °C, temmuzda 26 °C.\n\n"
S = []
S.append(q("K", ["benzerlik"], "V01", "", "<b>Şemaya göre kedi ve köpeğin ortak özelliği hangisidir?</b>",
  ["İkisi de sevgi gösterir ve evde beslenebilir.", "İkisi de ağaca tırmanır.", "İkisi de tasma ile yürüyüşe çıkarılır.", "İkisi de günün çoğunu uyuyarak geçirir."], "Ortak alan.",
  {"B": "Yalnız kedi.", "C": "Yalnız köpek.", "D": "Yalnız kedi."}, "K1 ortak alan"))
S.append(q("O", ["cümle"], "V01", "", "<b>Şemadaki bilgileri doğru kullanan karşılaştırma cümlesi hangisidir?</b>",
  ["\"Kediler ağaca tırmanabilir, köpekler ise tasmayla yürüyüşe çıkarılır; her ikisi de sahiplerine sevgi gösterir.\"", "\"Köpekler ağaca tırmanır, kediler tasmayla yürür.\"", "\"Kedi ve köpeğin hiçbir ortak yönü yoktur.\"", "\"Kediler hiç uyumaz.\""], "Farklılık + benzerlik doğru.",
  {"B": "Ters eşleme.", "C": "Ortak alanı yok sayma.", "D": "Ters bilgi."}, "K2 cümle kurma"))
S.append(q("O", ["ölçüt"], "V02", "", "<b>Tablodaki karşılaştırmanın ölçütleri hangileridir?</b>",
  ["Ulaşım, iletişim ve haberleşme", "Renk, boyut ve fiyat", "Yaş, boy ve kilo", "Hız, ses ve ışık"], "Satır başları.",
  {"B": "Tabloda yok.", "C": "Tabloda yok.", "D": "Tabloda yok."}, "K3 ölçüt"))
S.append(q("Z", ["öncüllü"], "V02", "I. Tablo, araçları geçmiş ve günümüz açısından karşılaştırmaktadır.\nII. Her satırda aynı işi gören iki araç eşleştirilmiştir.\nIII. Tablo, geçmişteki araçların daha hızlı olduğunu gösterir.\n\n", "<b>Numaralanmış yargılardan hangileri doğrudur?</b>",
  ["I ve II", "Yalnız III", "II ve III", "I, II ve III"], "Hız bilgisi yok, ayrıca ters.",
  {"B": "Dayanaksız.", "C": "III yanlış.", "D": "III yanlış."}, "K4 tablo öncül", sabit_sira=True))
S.append(q("O", ["farklılık"], "V03", "", "<b>Görsellerden yola çıkarak yazılan hangi cümle bir farklılık karşılaştırmasıdır?</b>",
  ["\"Köyde gökyüzü geniş ve açıkken şehirde yüksek binalar arasında daralır.\"", "\"Köyde de şehirde de insanlar yaşar.\"", "\"Köyde tavuklar vardır.\"", "\"Şehirde otobüs vardır.\""], "\"-ken\" ile karşıtlık.",
  {"B": "Benzerlik.", "C": "Tek öge.", "D": "Tek öge."}, "K5 farklılık cümlesi"))
S.append(q("Z", ["uzun şıklı"], "V03", "", "<b>Köy ve şehir hayatını karşılaştıran bir yazı için en uygun plan hangisidir?</b>",
  ["Giriş; konut ve doğa açısından karşılaştırma; ulaşım ve kalabalık açısından karşılaştırma; iki yaşamın ortak yönleri ve yargı", "Giriş; yalnızca köydeki tavukların türleri; otobüslerin renkleri; sonuç bölümü olmadan bitiş", "Yalnızca şehrin anlatıldığı, köyden hiç söz edilmeyen tek paragraflık bir betimleme", "Köy ve şehirle ilgili rastgele sıralanmış, ölçütü olmayan cümlelerden oluşan bir liste"], "Ölçütlü, dengeli plan.",
  {"B": "Ayrıntı, sonuçsuz.", "C": "Tek taraflı.", "D": "Ölçütsüz."}, "K6 karşılaştırma planı"))
S.append(q("O", ["tablo okuma"], "V04", "", "<b>Tabloya göre hangi karşılaştırma cümlesi doğrudur?</b>",
  ["\"Armut elmadan daha sulu ve ağırdır; sevilme bakımından ise elma öndedir.\"", "\"Elma armuttan daha suludur.\"", "\"Armudun renk çeşitliliği elmadan fazladır.\"", "\"Armut elmadan daha çok sevilir.\""], "Sululuk 5>3, ağırlık 4>3, sevilme 5>4.",
  {"B": "Tablo yanlış okunmuş.", "C": "Tablo yanlış okunmuş.", "D": "Ters: 4 < 5."}, "K7 nokta tablosu"))
S.append(gr("O", ["öncüllü"], "V05", SIC + "I. Kıyı şehrinde yıllık sıcaklık farkı iç şehre göre daha azdır.\nII. Yazın iç şehir kıyı şehrinden daha sıcaktır.\nIII. Kışın iç şehir kıyı şehrinden daha ılıktır.\n\n", "<b>Numaralanmış yargılardan hangileri doğrudur?</b>",
  ["I ve II", "Yalnız III", "II ve III", "I, II ve III"], "Fark 16 vs 26; 26>25; 0<9.",
  {"B": "Ters.", "C": "III yanlış.", "D": "III yanlış."}, "K8 sıcaklık öncül", sabit_sira=True))
S.append(gr("Z", ["bağlam"], "V05", SIC, "<b>Bu verilerle yazılmış en doğru karşılaştırma cümlesi hangisidir?</b>",
  ["\"İç şehirde yazlar kıyıdakinden 1 derece daha sıcak, kışlar ise 9 derece daha soğuktur.\"", "\"İki şehrin sıcaklıkları her ay aynıdır.\"", "\"Kıyı şehri yazın iç şehirden daha sıcaktır.\"", "\"İç şehirde kışın sıcaklık 9 derecedir.\""], "26-25=1; 9-0=9.",
  {"B": "Ters.", "C": "Ters.", "D": "Karıştırma."}, "K9 sayısal karşılaştırma"))
S.append(q("K", ["önce-sonra"], "V06", "", "<b>İki kareyi karşılaştıran yazı için en uygun bağlaç/ifade hangisidir?</b>",
  ["\"Eskiden ... ; şimdi ise ...\"", "\"Örneğin ...\"", "\"Kısacası ...\"", "\"Çünkü ...\""], "Önce-sonra karşıtlığı.",
  {"B": "Örnekleme.", "C": "Özet.", "D": "Neden."}, "K10 önce-sonra ifadesi"))
S.append(gr("O", ["bağlam"], "G01", "Grafikte 7/A sınıfının okuma tercihleri verilmiştir: basılı kitap 18, e-kitap 8, sesli kitap 4.\n\n", "<b>Grafiği doğru yorumlayan karşılaştırma cümlesi hangisidir?</b>",
  ["\"Basılı kitabı tercih edenler, e-kitap ve sesli kitabı tercih edenlerin toplamından fazladır.\"", "\"E-kitap en çok tercih edilen türdür.\"", "\"Sesli kitabı tercih edenler e-kitabı tercih edenlerden fazladır.\"", "\"Üç tür eşit tercih edilmiştir.\""], "18 > 12.",
  {"B": "Grafik yanlış okunmuş.", "C": "4 < 8.", "D": "Grafik yanlış okunmuş."}, "K11 grafik-tercih"))
S.append(gr("Z", ["öncüllü"], "G02", "Grafikte iki sınıfın okuduğu kitap sayıları verilmiştir: eylülde 7/A 40, 7/B 55; ekimde 7/A 62, 7/B 58.\n\nI. Eylülde 7/B daha çok kitap okumuştur.\nII. Ekimde 7/A, 7/B'yi geçmiştir.\nIII. 7/B'nin okuduğu kitap sayısı ekimde eylüle göre azalmıştır.\n\n", "<b>Numaralanmış yargılardan hangileri doğrudur?</b>",
  ["I ve II", "Yalnız III", "II ve III", "I, II ve III"], "55→58 arttı.",
  {"B": "Ters.", "C": "III yanlış.", "D": "III yanlış."}, "K12 iki sınıf", sabit_sira=True))
S.append(t("K", ["ifade"], "<b>Aşağıdaki cümlelerin hangisinde karşılaştırma yapılmıştır?</b>",
  ["\"Bisiklet, otomobile göre daha çevrecidir.\"", "\"Bisikletin iki tekerleği vardır.\"", "\"Otomobil benzinle çalışır.\"", "\"Dün bisiklete bindim.\""], "\"-e göre daha\".",
  {"B": "Tek varlık.", "C": "Tek varlık.", "D": "Anlatım."}, "K13 karşılaştırma cümlesi"))
S.append(t("O", ["bağlaç"], "\"Kara kurbağaları kuru derili ve pütürlüdür; su kurbağaları ________ nemli ve kaygan bir deriye sahiptir.\"\n\n<b>Boşluğa karşılaştırmayı en uygun biçimde sağlayan ifade hangisidir?</b>",
  ["ise", "çünkü", "örneğin", "sonuç olarak"], "Karşıtlık.",
  {"B": "Neden.", "C": "Örnek.", "D": "Sonuç."}, "K14 karşıtlık bağlacı"))
S.append(t("Z", ["öncüllü"], "\"(I) Arılar da karıncalar da kalabalık koloniler hâlinde yaşar. (II) Arılar çiçeklerden nektar toplarken karıncalar çeşitli besinleri yuvaya taşır. (III) Arılar uçabilir, karıncaların çoğu ise uçamaz.\"\n\n<b>Numaralanmış cümlelerle ilgili hangisi doğrudur?</b>",
  ["I benzerlik, II ve III farklılık bildirir.", "Üçü de benzerlik bildirir.", "I farklılık, II ve III benzerlik bildirir.", "Üçü de farklılık bildirir."], "\"da...da\" benzerlik.",
  {"B": "Ters.", "C": "Ters.", "D": "I benzerlik."}, "K15 benzerlik-farklılık"))
S.append(t("O", ["ölçüt"], "\"Can'ın karşılaştırma yazısı: 'Futbol on bir kişiyle oynanır. Basketbol topu turuncudur. Futbol sahası çimdir. Basketbolda pota vardır.'\"\n\n<b>Can'ın yazısındaki temel sorun hangisidir?</b>",
  ["İki spor aynı ölçütlere göre karşılaştırılmamış, bilgiler dağınık verilmiştir.", "Yazıda hiç bilgi yoktur.", "Yazı çok uzundur.", "Yazıda yalnızca benzerlikler vardır."], "Ölçüt eşleşmesi yok.",
  {"B": "Ters.", "C": "Dayanaksız.", "D": "Benzerlik yok."}, "K16 ölçüt sorunu"))
S.append(t("Z", ["uzun şıklı"], "\"Can'ın yazısını düzeltmek için şu cümle yazılacaktır.\"\n\n<b>Futbol ile basketbolu aynı ölçüte göre karşılaştıran en uygun cümle hangisidir?</b>",
  ["\"Futbol on birer kişilik iki takımla oynanırken basketbolda her takımda beş oyuncu bulunur.\"", "\"Futbol çok eğlencelidir ve basketbol topu turuncu renklidir.\"", "\"Basketbolda pota vardır; futbol ise dünyanın en çok izlenen sporlarından biridir.\"", "\"Futbol sahası çimdir; basketbolda ise oyuncular çok uzun boyludur.\""], "Oyuncu sayısı ölçütü.",
  {"B": "Farklı ölçütler.", "C": "Farklı ölçütler.", "D": "Farklı ölçütler."}, "K17 aynı ölçüt"))
S.append(t("K", ["benzerlik"], "<b>Aşağıdakilerden hangisi benzerlik bildiren bir ifadedir?</b>",
  ["\"her ikisi de\"", "\"oysa\"", "\"-den daha\"", "\"buna karşın\""], "Ortaklık.",
  {"B": "Karşıtlık.", "C": "Üstünlük.", "D": "Karşıtlık."}, "K18 benzerlik ifadesi"))
S.append(t("O", ["bağlam"], "\"Elif, 'Mektup ve e-posta' konulu karşılaştırma yazısının sonuç bölümünü yazacaktır.\"\n\n<b>Bu yazı için en uygun sonuç cümlesi hangisidir?</b>",
  ["\"Görüldüğü gibi e-posta hız, mektup ise samimiyet bakımından öne çıksa da ikisi de duygu ve düşüncelerimizi paylaşmamızı sağlar.\"", "\"Mektup zarfa konur.\"", "\"E-posta internetle gönderilir.\"", "\"Bu yazıda mektubu anlatacağım.\""], "Farklılık + benzerlik toparlama.",
  {"B": "Ayrıntı.", "C": "Ayrıntı.", "D": "Giriş ifadesi."}, "K19 sonuç cümlesi"))
S.append(t("Z", ["öncüllü"], "\"Karşılaştırma yazısı yazan bir öğrenci için verilen öneriler: (I) Karşılaştırılacak varlıklar için önce ölçütler belirlenmelidir. (II) Her ölçüt için iki varlık da ele alınmalıdır. (III) Yalnızca farklılıklar yazılmalı, benzerliklerden söz edilmemelidir.\"\n\n<b>Hangi öneriler doğrudur?</b>",
  ["I ve II", "Yalnız III", "II ve III", "I, II ve III"], "Benzerlikler de yazılır.",
  {"B": "Ters.", "C": "III yanlış.", "D": "III yanlış."}, "K20 öneri öncül", sabit_sira=True))
O = []
O.append(M("K", "resim", R + D["V01"].strip(),
  [("a", "Şemadan bir benzerlik ve iki farklılık yazınız.", "Benzerlik: sevgi/ev · Farklılık: tırmanma, tasmayla yürüyüş", 6),
   ("b", "Bu bilgileri karşılaştırma ifadeleriyle tek paragrafta yazınız.", "\"ise, her ikisi de\" vb. ile paragraf", 6)],
  "a ve b doğru: 12 puan.", "a 6; b 6.", "Karşılaştırma yok.", **W("V01")))
O.append(M("O", "resim", R + D["V02"].strip(),
  [("a", "Tablodaki üç ölçütü yazınız.", "Ulaşım, iletişim, haberleşme", 6),
   ("b", "Bir ölçüte göre dün ve bugünü karşılaştıran iki cümle yazınız.", "Kağnı yavaş, kamyon hızlı vb.", 6)],
  "a ve b doğru: 12 puan.", "a 6; b 6.", "Ölçüt yok.", **W("V02")))
O.append(M("O", "grafik", SIC.strip(),
  [("a", "Yaz ve kış sıcaklıkları bakımından iki şehri karşılaştırınız.", "Yazın iç şehir 1 derece sıcak, kışın 9 derece soğuk", 6),
   ("b", "Bu farkın nedeni hakkında bir tahmin yazınız.", "Denizin ılıtıcı etkisi", 6)],
  "a ve b doğru: 12 puan.", "a 6; b 6.", "Grafik okunamamış.", **W("V05")))
O.append(M("Z", "metin", "\"Can'ın karşılaştırma yazısı: 'Futbol on bir kişiyle oynanır. Basketbol topu turuncudur. Futbol sahası çimdir. Basketbolda pota vardır.'\"",
  [("a", "Yazıdaki sorunu yazınız.", "Aynı ölçüte göre karşılaştırma yok", 5),
   ("b", "İki ölçüt belirleyip her biri için karşılaştırma cümlesi yazınız.", "Oyuncu sayısı, saha/top vb.", 6)],
  "a ve b doğru: 11 puan.", "a 5; b 6.", "Sorun belirlenmemiş."))
O.append(M("Z", "metin", "\"Basılı kitap mı, e-kitap mı?\" konulu bir karşılaştırma yazısı yazınız. Yazınızda en az üç ölçüt (ör. taşınabilirlik, göz sağlığı, maliyet, okuma keyfi) belirleyiniz ve her ölçüte göre iki türü karşılaştırınız. En az bir benzerliğe de yer veriniz, karşılaştırma ifadeleri kullanınız ve kendi tercihinizi gerekçesiyle belirten bir sonuçla bitiriniz. Yazınız en az 8 cümle olsun.",
  [], "Ölçütlerin tamamı: 53 puan.", "Üç ölçüte göre karşılaştırma (her biri 8) 24; benzerlik 5; karşılaştırma ifadeleri 5; gerekçeli sonuç 6; düzen 5; yazım-noktalama 8.", "Yazı yazılmamış.",
  puan=53, beklenen="En az üç ölçüte dayalı, benzerlik içeren, karşılaştırma ifadeleri kullanılmış ve gerekçeli sonuçla biten en az 8 cümlelik yazı.", cevap_mm=140))
bitir(7, K, MET, H, "T7_Y9", "Karşılaştırma", S, O, kok)
