"""7 · T.Y.7.10 · Yazısında sınıflandırma yapabilme · Test 01 (20) + OYSS 01 (5)."""
import sys; sys.path.insert(0, "/mnt/project-files/ortaokul_turkce/_calisma/gen5")
from ortak5 import *
K = "T.Y.7.10"; MET = "Yazısında sınıflandırma yapabilme"
H = "1. Tema · 1-6. hafta · sınıflandırma"
ETIKETLI = {}
TARIF = {
 "V01": "Ağaç diyagramı: canlılar → hayvanlar, bitkiler.", "V02": "Besin tablosu; sebze sütununda muz işaretli.",
 "V03": "Türlere ayrılmış kitaplık.", "V04": "Ölçme-çizim ve yazı araçları kutuları; hesap makinesi.",
 "V05": "Hareket biçimine göre hayvanlar: gök, su, kara.", "V06": "Daire grafik: kütüphane kitapları.",
 "G01": "Sütun grafik: sınıfın sınıflandırdığı atıklar.",
}
kok, SET, V, W = kur(7, K, TARIF, ETIKETLI)
GK = "/mnt/project-files/gorseller/turkce/7/T.Y.7.10/"
bar(GK + "T7_Y10_G01.png", ["Kâğıt", "Plastik", "Cam", "Metal"], [24, 18, 6, 4], "Bir haftada sınıfta toplanan atıklar", 26, "Adet")
R = "Görseli inceleyiniz.\n\n"
D = {k: "Görselde " + v + "\n\n" for k, v in {
"V01": "bir ağaç diyagramı vardır: tepede boş bir kutu; iki dal: birinci dalın altında kedi, serçe ve balık; ikinci dalın altında çınar, buğday ve çiçek bulunmaktadır.",
"V02": "üç sütunlu bir tablo vardır: 1. sütunda elma ve armut; 2. sütunda salata ve sebze tabağı; 3. sütunda ekmek ve buğday bulunmaktadır; 2. sütuna konmuş bir muz kırmızı daireyle işaretlenmiştir.",
"V03": "her rafı bir türe ayrılmış bir kitaplık vardır; raf uçlarında roket (bilim kurgu), kağnı (tarih), kalp (şiir) ve büyüteç (bilgi) simgeleri bulunur; Elif bir kitabı rafa yerleştirmektedir.",
"V04": "iki kutu vardır: birincide cetvel, gönye, açıölçer ve pergel; ikincide kalem, boya kalemi, silgi ve kalemlik bulunmaktadır; masada henüz yerleştirilmemiş bir hesap makinesi ve soru işareti vardır.",
"V05": "üç renkli şeritten oluşan bir şema vardır: gökyüzü şeridinde serçe ve leylek, su şeridinde iki balık, kara şeridinde kedi ve inek bulunmaktadır.",
}.items()}
ILKE = "Sınıflandırmada varlıklar tek ve tutarlı bir ölçüte göre, her öge yalnız bir gruba girecek biçimde gruplandırılır; \"türleri, gruplara ayrılır, birincisi, ikincisi\" gibi ifadeler kullanılır."
def q(z, kal, v, metin, kok_, o, veri, c, mantik, **k):
    return Q(z, ["görselli"] + kal, "resim", R + D[v] + metin + kok_, o, "A", ILKE, veri, "Doğru cevap A'dır.", c, beceri="sınıflandırma", mantik=mantik, **k, **V(v))
def gr(z, kal, v, metin, kok_, o, veri, c, mantik, **k):
    return Q(z, ["grafikli"] + kal, "grafik", metin + kok_, o, "A", ILKE, veri, "Doğru cevap A'dır.", c, beceri="sınıflandırma-grafik", mantik=mantik, **k, **V(v))
def t(z, kal, kok_, o, veri, c, mantik, **k):
    return Q(z, ["metin"] + kal, "metin", kok_, o, "A", ILKE, veri, "Doğru cevap A'dır.", c, beceri="sınıflandırma", mantik=mantik, **k)
PIE = "Daire grafikte okul kütüphanesindeki kitapların türlere göre dağılımı verilmiştir: öykü %40, bilgi %25, tarih %20, şiir %15.\n\n"
S = []
S.append(q("K", ["ağaç"], "V01", "", "<b>Diyagramın tepesindeki boş kutuya ve dallara sırasıyla ne yazılmalıdır?</b>",
  ["Canlılar – hayvanlar – bitkiler", "Hayvanlar – bitkiler – canlılar", "Bitkiler – canlılar – hayvanlar", "Doğa – kuşlar – ağaçlar"], "Üst kavram → alt gruplar.",
  {"B": "Hiyerarşi hatası.", "C": "Hiyerarşi hatası.", "D": "Dar kavram."}, "K1 hiyerarşi"))
S.append(q("O", ["cümle"], "V01", "", "<b>Diyagramı yazıya aktaran en uygun cümle hangisidir?</b>",
  ["\"Canlılar hayvanlar ve bitkiler olmak üzere iki gruba ayrılır; kedi, serçe ve balık hayvanlara; çınar, buğday ve çiçek bitkilere örnektir.\"", "\"Kedi, serçe, balık, çınar, buğday ve çiçek güzeldir.\"", "\"Hayvanlar bitkilerden daha hareketlidir.\"", "\"Çınar en uzun ağaçtır.\""], "Grup + örnek.",
  {"B": "Sınıflandırma yok.", "C": "Karşılaştırma.", "D": "İlgisiz."}, "K2 diyagram-yazı"))
S.append(q("O", ["hata"], "V02", "", "<b>Tablodaki işaretli hata nasıl düzeltilmelidir?</b>",
  ["Muz meyve sütununa taşınmalıdır.", "Muz tahıl sütununa taşınmalıdır.", "Muz tablodan çıkarılmalı, salata da meyve sütununa alınmalıdır.", "Sütunların sırası değiştirilmelidir."], "Muz meyvedir.",
  {"B": "Yanlış grup.", "C": "Yeni hata.", "D": "Sorunu çözmez."}, "K3 yanlış öge"))
S.append(q("K", ["ölçüt"], "V02", "", "<b>Tablonun sütun başlıklarına sırasıyla ne yazılmalıdır?</b>",
  ["Meyveler – sebzeler – tahıllar", "Tahıllar – meyveler – sebzeler", "Sebzeler – tahıllar – meyveler", "Tatlılar – tuzlular – içecekler"], "Elma; salata; ekmek.",
  {"B": "Sıra hatası.", "C": "Sıra hatası.", "D": "Ölçüt uyumsuz."}, "K4 başlıklar"))
S.append(q("O", ["yerleştirme"], "V03", "Elif'in elindeki kitap: \"Kurtuluş Savaşı'nda Kağnılar\".\n\n", "<b>Elif bu kitabı hangi rafa koymalıdır?</b>",
  ["Kağnı simgeli tarih rafına", "Roket simgeli bilim kurgu rafına", "Kalp simgeli şiir rafına", "Büyüteç simgeli bilgi rafına"], "Tarih kitabı.",
  {"B": "Uyumsuz.", "C": "Uyumsuz.", "D": "Kısmen ama tarih rafı var."}, "K5 rafa yerleştirme"))
S.append(q("Z", ["öncüllü"], "V04", "I. Kutular araçların kullanım amacına göre oluşturulmuştur.\nII. Hesap makinesi ölçme-çizim araçlarına da yazı araçlarına da tam uymaz; yeni bir grup (hesaplama araçları) gerekebilir.\nIII. Kutulardaki araçlar renklerine göre gruplandırılmıştır.\n\n", "<b>Numaralanmış yargılardan hangileri doğrudur?</b>",
  ["I ve II", "Yalnız III", "II ve III", "I, II ve III"], "Ölçüt amaç, renk değil.",
  {"B": "Ölçüt yanlış.", "C": "III yanlış.", "D": "III yanlış."}, "K6 açıkta kalan öge", sabit_sira=True))
S.append(q("O", ["ölçüt"], "V05", "", "<b>Şemadaki hayvanlar hangi ölçüte göre sınıflandırılmıştır?</b>",
  ["Yaşadıkları ve hareket ettikleri ortama göre", "Renklerine göre", "Büyüklüklerine göre", "Besin türlerine göre"], "Gök, su, kara.",
  {"B": "Dayanaksız.", "C": "Dayanaksız.", "D": "Dayanaksız."}, "K7 ölçüt bulma"))
S.append(q("Z", ["ekleme", "uzun şıklı"], "V05", "", "<b>Şemaya eklenecek ördek için en doğru değerlendirme hangisidir?</b>",
  ["Ördek hem uçabildiği hem yüzebildiği için bu sınıflandırma ona tam uymaz; ölçüt daha açık tanımlanmalı ya da yeni bir grup eklenmelidir.", "Ördek yalnızca kara şeridine konmalıdır; çünkü ördekler hiçbir zaman su ortamında bulunmaz.", "Ördek şemaya eklenemez; çünkü kuşlar hiçbir sınıflandırmaya dâhil edilemez.", "Ördek, şemadaki en büyük hayvan olduğu için gökyüzü şeridinin en üstüne konmalıdır."], "Çakışan öge → ölçüt sorunu.",
  {"B": "Ters bilgi.", "C": "Dayanaksız.", "D": "Ölçüt dışı gerekçe."}, "K8 çakışan öge"))
S.append(gr("O", ["öncüllü"], "V06", PIE + "I. Kütüphanede en çok öykü kitabı vardır.\nII. Tarih ve şiir kitaplarının toplamı bilgi kitaplarından fazladır.\nIII. Bilgi kitapları kütüphanenin yarısını oluşturur.\n\n", "<b>Numaralanmış yargılardan hangileri doğrudur?</b>",
  ["I ve II", "Yalnız III", "II ve III", "I, II ve III"], "35 > 25; 25 ≠ 50.",
  {"B": "Grafik yanlış okunmuş.", "C": "III yanlış.", "D": "III yanlış."}, "K9 pasta öncül", sabit_sira=True))
S.append(gr("Z", ["bağlam"], "V06", PIE, "<b>Bu grafiğe dayanarak sınıflandırma yapan en uygun cümle hangisidir?</b>",
  ["\"Kütüphanemizdeki kitaplar türlerine göre dört gruba ayrılır: en büyük grubu öyküler, en küçük grubu ise şiirler oluşturur.\"", "\"Kütüphanemizde çok kitap vardır.\"", "\"Şiir kitapları en çoktur.\"", "\"Kitaplar renklerine göre dizilmiştir.\""], "Ölçüt + grup sayısı + uç değerler.",
  {"B": "Sınıflandırma yok.", "C": "Ters.", "D": "Dayanaksız."}, "K10 pasta cümlesi"))
S.append(gr("O", ["bağlam"], "G01", "Grafikte bir sınıfta bir haftada toplanan atıkların türlere göre sayısı verilmiştir: kâğıt 24, plastik 18, cam 6, metal 4.\n\n", "<b>Grafiğe göre hangi sınıflandırma yazısı cümlesi doğrudur?</b>",
  ["\"Atıklarımız dört gruba ayrılmıştır; bunlardan en çok toplanan kâğıt, en az toplanan ise metaldir.\"", "\"Atıklar yalnızca iki gruba ayrılır.\"", "\"Cam atıklar plastikten fazladır.\"", "\"Metal en çok toplanan atıktır.\""], "4 grup; 24 / 4.",
  {"B": "Grafik yanlış okunmuş.", "C": "6 < 18.", "D": "Ters."}, "K11 grafik-atık"))
S.append(q("K", ["kitaplık"], "V03", "", "<b>Kitaplık hangi ölçüte göre düzenlenmiştir?</b>",
  ["Kitapların türüne", "Kitapların boyutuna", "Kitapların yazarının adına", "Kitapların basım yılına"], "Raf simgeleri tür.",
  {"B": "Dayanaksız.", "C": "Dayanaksız.", "D": "Dayanaksız."}, "K12 raf ölçütü"))
S.append(t("K", ["ifade"], "<b>Aşağıdaki cümlelerin hangisinde sınıflandırma yapılmıştır?</b>",
  ["\"Kelimeler anlamlarına göre gerçek, mecaz ve terim anlamlı olmak üzere üçe ayrılır.\"", "\"Kelimeler cümleleri oluşturur.\"", "\"Bu kelimenin anlamını bilmiyorum.\"", "\"Sözlükte çok kelime vardır.\""], "Ölçüt + gruplar.",
  {"B": "Tanım.", "C": "Kişisel durum.", "D": "Genel bilgi."}, "K13 sınıflandırma cümlesi"))
S.append(t("O", ["hata"], "\"Can'ın yazısı: 'Taşıtlar karada, denizde ve havada kullanılanlar ile kırmızı renkli olanlar olmak üzere dörde ayrılır.'\"\n\n<b>Can'ın sınıflandırmasındaki hata hangisidir?</b>",
  ["Tek bir ölçüt yerine iki farklı ölçüt (ortam ve renk) karıştırılmıştır.", "Grup sayısı azdır.", "Taşıtlar sınıflandırılamaz.", "Cümle çok kısadır."], "Ortam + renk.",
  {"B": "Asıl sorun değil.", "C": "Ters.", "D": "İlgisiz."}, "K14 karışık ölçüt"))
S.append(t("Z", ["öncüllü"], "\"Elif sporları şöyle sınıflandırdı: Takım sporları: futbol, voleybol, basketbol. Bireysel sporlar: yüzme, tenis, okçuluk. Su sporları: yüzme, kürek.\"\n\nI. Yüzme iki grupta birden yer almaktadır.\nII. Elif tek bir ölçüt kullanmamıştır.\nIII. Sınıflandırma kusursuzdur.\n\n<b>Numaralanmış yargılardan hangileri doğrudur?</b>",
  ["I ve II", "Yalnız III", "II ve III", "I, II ve III"], "Çakışma, karışık ölçüt.",
  {"B": "Ters.", "C": "III yanlış.", "D": "III yanlış."}, "K15 çakışma öncül", sabit_sira=True))
S.append(t("O", ["tamamlama"], "\"Gezegenler, Güneş'e yakınlıklarına ve yapılarına göre ikiye ayrılır: Merkür, Venüs, Dünya ve Mars ________; Jüpiter, Satürn, Uranüs ve Neptün ise gaz devleridir.\"\n\n<b>Boşluğa hangisi getirilmelidir?</b>",
  ["kayaç yapılı iç gezegenlerdir", "gaz devleridir", "uydulardır", "yıldızlardır"], "İkinci grubun karşılığı.",
  {"B": "Diğer grup.", "C": "Ters bilgi.", "D": "Ters bilgi."}, "K16 grup tamamlama"))
S.append(t("K", ["bağlaç"], "<b>Sınıflandırma yazılarında aşağıdaki ifadelerden hangisi en az kullanılır?</b>",
  ["\"Bir zamanlar uzak bir ülkede\"", "\"... olmak üzere ikiye ayrılır\"", "\"Birinci grupta ... bulunur\"", "\"Bu türlerden ilki ...\""], "Masal girişi.",
  {"B": "Sınıflandırma ifadesi.", "C": "Sınıflandırma ifadesi.", "D": "Sınıflandırma ifadesi."}, "K17 ifade ayırt"))
S.append(t("Z", ["uzun şıklı"], "\"Zeynep, okul bahçesindeki ağaçlarla ilgili bir sınıflandırma yazısı yazacaktır: çam, ladin, ardıç (yaprağını dökmez), çınar, kavak, ıhlamur (yaprağını döker).\"\n\n<b>Zeynep'in yazısına en uygun giriş cümlesi hangisidir?</b>",
  ["\"Okul bahçemizdeki ağaçlar yapraklarını dökme durumlarına göre her dem yeşil kalanlar ve yaprağını dökenler olmak üzere iki gruba ayrılır.\"", "\"Okul bahçemizde altı ağaç vardır ve hepsi birbirinden çok güzeldir; en çok çınarı seviyorum.\"", "\"Çam ağacı çok güzel kokar, kavak ise çok uzun boylu bir ağaçtır ve rüzgârda sallanır.\"", "\"Bahçemizdeki ağaçları sulamak için her hafta bir öğrenci görevlendirilmektedir.\""], "Ölçüt + iki grup.",
  {"B": "Sınıflandırma yok.", "C": "Betimleme.", "D": "Konu dışı."}, "K18 giriş cümlesi"))
S.append(t("O", ["ölçüt"], "\"Ali sınıfındaki öğrencileri doğdukları mevsime göre dört gruba ayırdı.\"\n\n<b>Ali'nin sınıflandırmasının özelliği hangisidir?</b>",
  ["Tek ve açık bir ölçüt kullanılmış; her öğrenci yalnız bir gruba girer.", "Bir öğrenci birden çok gruba girebilir.", "Ölçüt belirsizdir.", "Gruplar rastgele oluşturulmuştur."], "Mevsim: tek ölçüt.",
  {"B": "Ters.", "C": "Ters.", "D": "Ters."}, "K19 iyi ölçüt"))
S.append(t("K", ["tanım"], "<b>Sınıflandırma ile ilgili hangisi doğrudur?</b>",
  ["Varlıkları ortak özelliklerine göre gruplara ayırmaktır.", "İki varlığın yalnızca farklarını yazmaktır.", "Olayları zaman sırasına koymaktır.", "Bir kavramın ne olduğunu açıklamaktır."], "Tanım.",
  {"B": "Karşılaştırma.", "C": "Sıralama.", "D": "Tanımlama."}, "K20 tanım"))
O = []
O.append(M("K", "resim", R + D["V02"].strip(),
  [("a", "Tablonun sütun başlıklarını ve hatalı yerleştirilen ögeyi yazınız.", "Meyveler, sebzeler, tahıllar; muz", 6),
   ("b", "Tabloyu bir sınıflandırma paragrafına dönüştürünüz.", "Besinler üç gruba ayrılır... vb.", 6)],
  "a ve b doğru: 12 puan.", "a 6; b 6.", "Tablo okunamamış.", **W("V02")))
O.append(M("O", "resim", R + D["V04"].strip(),
  [("a", "Kutuların sınıflandırma ölçütünü yazınız.", "Kullanım amacı", 6),
   ("b", "Hesap makinesi için bir çözüm öneriniz.", "Yeni grup: hesaplama araçları vb.", 6)],
  "a ve b doğru: 12 puan.", "a 6; b 6.", "Ölçüt belirlenmemiş.", **W("V04")))
O.append(M("O", "metin", "\"Elif sporları şöyle sınıflandırdı: Takım sporları: futbol, voleybol, basketbol. Bireysel sporlar: yüzme, tenis, okçuluk. Su sporları: yüzme, kürek.\"",
  [("a", "Sınıflandırmadaki iki sorunu yazınız.", "Karışık ölçüt; yüzme iki grupta", 6),
   ("b", "Tek ölçüte göre yeniden sınıflandırınız.", "Takım / bireysel", 6)],
  "a ve b doğru: 12 puan.", "a 6; b 6.", "Sorun belirlenmemiş."))
O.append(M("Z", "grafik", PIE.strip(),
  [("a", "Grafikteki grupları büyükten küçüğe sıralayınız.", "Öykü, bilgi, tarih, şiir", 5),
   ("b", "Grafiği bir sınıflandırma cümlesine dönüştürünüz.", "Kitaplar türlerine göre dörde ayrılır...", 6)],
  "a ve b doğru: 11 puan.", "a 5; b 6.", "Grafik okunamamış.", **W("V06")))
O.append(M("Z", "metin", "Çevrenizdeki taşıtları, besinleri ya da oyunları konu alan bir sınıflandırma yazısı yazınız. Yazınızda tek ve açık bir ölçüt belirleyiniz, en az üç grup oluşturunuz ve her gruba en az iki örnek veriniz. Sınıflandırma ifadeleri kullanınız ve yazınızın altına sınıflandırmanızı bir ağaç diyagramıyla gösteriniz. Yazınız en az 8 cümle olsun.",
  [], "Ölçütlerin tamamı: 53 puan.", "Tek ve açık ölçüt 8; en az üç grup 9; her gruba iki örnek 9; sınıflandırma ifadeleri 6; ağaç diyagramı 8; en az 8 cümle 5; yazım-noktalama 8.", "Yazı yazılmamış.",
  puan=53, beklenen="Tek ölçüte dayalı, en az üç gruplu, örnekli en az 8 cümlelik sınıflandırma yazısı ve ağaç diyagramı.", cevap_mm=140))
bitir(7, K, MET, H, "T7_Y10", "Sınıflandırma", S, O, kok)
