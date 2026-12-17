"""7 · T.D.7.14 · Bilgilendirici metinlerde metin yapısı çözümlemesi · Test 01 (20) + OYSS 01 (5)."""
import sys; sys.path.insert(0, "/mnt/project-files/ortaokul_turkce/_calisma/gen5")
from ortak5 import *
K = "T.D.7.14"; MET = "Bilgilendirici metinlerde metin yapılarından hareketle önemli bilgileri belirlemeye yönelik çözümleme yapabilme"
H = "1. Tema · 3-4. hafta · bilgilendirici metin yapıları"
ETIKETLI = {}
TARIF = {
 "V01": "Sıralama slaydı: tohum, fidan, çınar, meyveli dal.", "V02": "Karşılaştırma slaydı: kedi ve köpek tablosu.",
 "V03": "Neden-sonuç slaydı: fabrika dumanı, bulut, hasta yüz ve kurumuş ağaç.", "V04": "Sorun-çözüm slaydı: kumsal çöpü ve geri dönüşüm.",
 "V05": "Betimleme slaydı: Dünya ve dört dal.", "V06": "Sunumda vurgulanan ikinci başlık.",
 "G01": "Sütun grafik: öğrencilerin doğru belirlediği metin yapıları.",
}
kok, SET, V, W = kur(7, K, TARIF, ETIKETLI)
GK = "/mnt/project-files/gorseller/turkce/7/T.D.7.14/"
bar(GK + "T7_D14_G01.png", ["Sıralama", "Karşılaştırma", "Neden-sonuç", "Sorun-çözüm"], [25, 20, 14, 17], "Metin yapısını doğru belirleyen öğrenci sayısı", 28, "Öğrenci sayısı")
R = "Görseli inceleyiniz.\n\n"
D = {k: "Görselde " + v + "\n\n" for k, v in {
"V01": "bir sunum slaydı vardır: oklarla birbirine bağlanmış dört numaralı daire ve her dairenin üstünde sırasıyla çimlenen tohum, fidan, büyük çınar ve meyveli dal resmi bulunur.",
"V02": "bir sunum slaydı vardır: solda kedi, sağda köpek; altta dört satırlık tablo bulunur. Sunucu satırları şöyle açıklamıştır: ev simgesi \"evde beslenebilir\", top simgesi \"tek başına oyalanabilir\", saat simgesi \"her gün belli saatlerde yürüyüşe çıkarılmalıdır\", kalp simgesi \"sahibine bağlanır\". İşaretler: ev – kedi ✓, köpek ✓; top – kedi ✓, köpek ✗; saat – kedi ✗, köpek ✓; kalp – kedi ✓, köpek ✓.",
"V03": "bir sunum slaydı vardır: soldan sağa, kalın oklarla bağlı olarak fabrika bacasından çıkan kara duman → gri bulut kümesi → öksüren, üzgün bir yüz ve yaprakları solmuş bir ağaç görülmektedir.",
"V04": "bir sunum slaydı vardır: solda kumsalda plastik şişe ve poşet yığını ile kırmızı çarpı; ortada bir ampul; sağda şişeleri geri dönüşüm kutularına atan Defne ve yeşil tik vardır.",
"V05": "bir sunum slaydı vardır: ortada Dünya küresi, çevresinde dört dal; dalların ucunda güneş, bulut, akarsu ve orman resimleri ile boş etiketler bulunur.",
"V06": "konferans salonunda bir bilim insanı perdeyi göstermektedir; perdede üç ara başlık ve altlarında satırlar vardır; ikinci başlık sarıyla vurgulanmış ve yanına yıldız konmuştur. Önde iki öğrenci dinlemektedir.",
}.items()}
ILKE = "Bilgilendirici metinler sıralama, karşılaştırma, neden-sonuç, sorun-çözüm ve tanımlama/betimleme yapılarıyla düzenlenir; yapıyı fark eden dinleyici önemli bilgileri daha kolay belirler."
def q(z, kal, v, metin, kok_, o, veri, c, mantik, **k):
    return Q(z, ["görselli"] + kal, "resim", R + D[v] + metin + kok_, o, "A", ILKE, veri, "Doğru cevap A'dır.", c, beceri="metin yapısı", mantik=mantik, **k, **V(v))
def gr(z, kal, metin, kok_, o, veri, c, mantik, **k):
    return Q(z, ["grafikli"] + kal, "grafik", metin + kok_, o, "A", ILKE, veri, "Doğru cevap A'dır.", c, beceri="metin yapısı", mantik=mantik, **k, **V("G01"))
def t(z, kal, kok_, o, veri, c, mantik, **k):
    return Q(z, ["metin"] + kal, "metin", kok_, o, "A", ILKE, veri, "Doğru cevap A'dır.", c, beceri="metin yapısı", mantik=mantik, **k)
GT = "Grafikte 30 kişilik bir sınıfta dinletilen dört bilgilendirici metnin yapısını doğru belirleyen öğrenci sayıları verilmiştir.\n\n"
YP = ["Sıralama", "Karşılaştırma", "Neden-sonuç", "Sorun-çözüm"]
S = []
S.append(q("K", ["yapı adı"], "V01", "", "<b>Bu slayta dayanan sunumun metin yapısı hangisidir?</b>",
  ["Sıralama (süreç)", "Karşılaştırma", "Sorun-çözüm", "Neden-sonuç"], "Numaralı evreler.", {"B": "İki varlık yok.", "C": "Sorun yok.", "D": "Neden yok."}, "K1 sıralama"))
S.append(q("O", ["sinyal sözcük"], "V01", "", "<b>Bu slaytla yapılan sunumda en çok hangi geçiş ifadelerinin kullanılması beklenir?</b>",
  ["\"önce, ardından, daha sonra, en sonunda\"", "\"buna karşın, oysa, benzer şekilde\"", "\"bu nedenle, bunun sonucunda\"", "\"sorun şu ki, çözüm olarak\""], "Sıralama sinyalleri.",
  {"B": "Karşılaştırma.", "C": "Neden-sonuç.", "D": "Sorun-çözüm."}, "K2 sinyal sözcük"))
S.append(q("K", ["tablo"], "V02", "", "<b>Tabloya göre kedi ile köpeğin ortak özellikleri hangileridir?</b>",
  ["Evde beslenebilmeleri ve sahiplerine bağlanmaları", "Tek başına oyalanabilmeleri ve sahiplerine bağlanmaları", "Yürüyüşe çıkarılmaları ve evde beslenebilmeleri", "Tek başına oyalanabilmeleri ve yürüyüşe çıkarılmaları"], "İki tik satırları.",
  {"B": "Köpek ✗.", "C": "Kedi ✗.", "D": "Farklılıklar."}, "K3 ortak özellik"))
S.append(q("O", ["öncüllü"], "V02", "I. Köpek her gün belli saatlerde yürüyüşe çıkarılmalıdır.\nII. Kedi tek başına oyalanabilir.\nIII. Köpek sahibine bağlanmaz.\n\n", "<b>Numaralanmış bilgilerden hangileri tabloyla uyumludur?</b>",
  ["I ve II", "Yalnız I", "II ve III", "I, II ve III"], "III ters.", {"B": "II de.", "C": "III yanlış.", "D": "III yanlış."}, "K4 öncüllü tablo"))
S.append(q("Z", ["sonuç"], "V02", "Gün boyu evde olmayan ve yürüyüşe zaman ayıramayan bir aile sunumu dinlemiştir.\n\n", "<b>Sunumdaki bilgilere göre bu ailenin hangi hayvanı seçmesi daha uygundur?</b>",
  ["Kedi; tek başına oyalanabilir ve yürüyüş gerektirmez.", "Köpek; sahibine bağlanır.", "Köpek; evde beslenebilir.", "İkisi de aynı ölçüde uygundur."], "Ayırt edici satırlar.",
  {"B": "Ortak özellik, ayırt etmez.", "C": "Ortak.", "D": "Farklılık var."}, "K5 karşılaştırmadan karar"))
S.append(q("K", ["neden-sonuç"], "V03", "", "<b>Slayta göre aşağıdakilerden hangisi neden, hangisi sonuçtur?</b>",
  ["Neden: fabrika dumanı – Sonuç: insan sağlığının ve bitkilerin zarar görmesi", "Neden: solmuş ağaç – Sonuç: fabrika dumanı", "Neden: öksüren insan – Sonuç: gri bulut", "Neden: gri bulut – Sonuç: fabrika bacası"], "Ok yönü.",
  {"B": "Ters.", "C": "Ters.", "D": "Ters."}, "K6 neden-sonuç yönü"))
S.append(q("O", ["ara halka"], "V03", "", "<b>Slayttaki gri bulut kümesi, neden-sonuç zincirinde hangi bilgiyi temsil eder?</b>",
  ["Dumanın havayı kirletmesi; neden ile sonuç arasındaki ara halka", "Yağmurun yağacağı", "Zincirin ilk nedeni", "Sorunun çözümü"], "Ortada.",
  {"B": "Yüzey.", "C": "İlk duman.", "D": "Çözüm yok."}, "K7 ara halka"))
S.append(q("K", ["sorun-çözüm"], "V04", "", "<b>Slayttaki ampul hangi bölümün başladığını gösterir?</b>",
  ["Soruna yönelik çözüm önerisinin", "Sorunun tanımının", "Sorunun nedenlerinin", "Sunumun giriş bölümünün"], "Ampul = fikir.",
  {"B": "Solda.", "C": "Yok.", "D": "Orta."}, "K8 ampul işlevi"))
S.append(q("Z", ["önemli bilgi"], "V04", "", "<b>Bu yapıdaki bir sunumu dinleyen biri, en önemli bilgileri hangi iki başlık altında not almalıdır?</b>",
  ["Sorun ve çözüm", "Giriş ve teşekkür", "Benzerlik ve farklılık", "Tarih ve yer"], "Yapı.",
  {"B": "Önemsiz.", "C": "Karşılaştırma.", "D": "Haber."}, "K9 yapıya göre not"))
S.append(q("O", ["betimleme"], "V05", "", "<b>Bu slaytla yapılacak sunum hangi soruya cevap vermeye yöneliktir?</b>",
  ["\"Dünya'daki yaşamı sağlayan unsurlar nelerdir?\"", "\"Dünya nasıl oluşmuştur?\"", "\"Güneş mi bulut mu daha önemlidir?\"", "\"Ormanlar neden yok oluyor?\""], "Tanımlama, özellik sayma.",
  {"B": "Süreç.", "C": "Karşılaştırma.", "D": "Neden-sonuç."}, "K10 betimleme amacı"))
S.append(q("K", ["vurgu"], "V06", "", "<b>Konuşmacının sunumdaki en önemli bilgiyi nasıl belirttiği anlaşılmaktadır?</b>",
  ["İkinci ara başlığı renkle ve yıldızla vurgulayarak", "Tüm başlıkları aynı biçimde yazarak", "Sunumu erken bitirerek", "Öğrencilere soru sorarak"], "Görsel vurgu.",
  {"B": "Ters.", "C": "Yok.", "D": "Yok."}, "K11 vurgu ipucu"))
S.append(gr("K", ["sütun"], GT, "<b>Grafiğe göre öğrencilerin en zorlandığı metin yapısı hangisidir?</b>",
  ["Neden-sonuç", "Sıralama", "Karşılaştırma", "Sorun-çözüm"], "14 en az.", {"B": "25.", "C": "20.", "D": "17."}, "K12 grafik en az"))
S.append(gr("O", ["hesaplama"], GT, "<b>Sıralama yapısını doğru belirleyemeyen öğrenci sayısı kaçtır?</b>",
  ["5", "25", "10", "16"], "30-25.", {"B": "Doğru sayısı.", "C": "Yanlış.", "D": "Neden-sonuç yanlışı."}, "K13 grafik tümleyen"))
S.append(gr("Z", ["öneri"], GT, "<b>Grafiğe göre öğretmenin ek çalışma yapması en uygun yapılar hangileridir?</b>",
  ["Neden-sonuç ve sorun-çözüm", "Sıralama ve karşılaştırma", "Sıralama ve neden-sonuç", "Karşılaştırma ve sorun-çözüm"], "En düşük iki.",
  {"B": "En yüksek.", "C": "Sıralama yüksek.", "D": "Karşılaştırma 20."}, "K14 grafikten öneri"))
S.append(t("K", ["sinyal"], "\"Radyoda dinlenen bir metin: 'Arılar azalırsa bitkiler tozlaşamaz; bu nedenle meyve ve sebze üretimi düşer.'\"\n\n<b>Bu metnin yapısı hangisidir?</b>",
  ["Neden-sonuç", "Sıralama", "Karşılaştırma", "Tanımlama"], "\"bu nedenle\".", {"B": "Sıra yok.", "C": "Kıyas yok.", "D": "Tanım yok."}, "K15 sinyalden yapı"))
S.append(t("O", ["eşleştirme"], "I. \"Yunus ve köpek balığı denizde yaşar; ancak yunus memeli, köpek balığı balıktır.\"\nII. \"Ekmek yapmak için önce un elenir, sonra mayayla yoğrulur, en son fırınlanır.\"\nIII. \"Okul bahçesinde çöpler birikiyor; her sınıfa geri dönüşüm kutusu konulmalı.\"\n\n<b>Numaralanmış metinlerin yapıları sırasıyla hangisidir?</b>",
  ["Karşılaştırma – Sıralama – Sorun-çözüm", "Sıralama – Karşılaştırma – Neden-sonuç", "Karşılaştırma – Neden-sonuç – Sorun-çözüm", "Tanımlama – Sıralama – Neden-sonuç"], "Sinyaller.",
  {"B": "I-II ters.", "C": "II sıralama.", "D": "I karşılaştırma."}, "K16 çoklu eşleme"))
S.append(t("Z", ["öncüllü"], "\"Bir belgeselden: 'Kuraklığın birkaç nedeni vardır. Birincisi yağışların azalması, ikincisi yer altı sularının bilinçsizce kullanılmasıdır. Bunun sonucunda tarım alanları verimsizleşir.'\"\n\nI. Metinde neden-sonuç yapısı kullanılmıştır.\nII. \"Birincisi, ikincisi\" ifadeleri nedenleri sıralamaktadır.\nIII. Metinde iki farklı varlık karşılaştırılmaktadır.\n\n<b>Numaralanmış yargılardan hangileri doğrudur?</b>",
  ["I ve II", "Yalnız I", "II ve III", "I, II ve III"], "Karşılaştırma yok.", {"B": "II de.", "C": "III yok.", "D": "III yok."}, "K17 öncüllü yapı"))
S.append(t("O", ["uzun şıklı"], "\"Dinlenen metin: 'Bal arıları ile yaban arıları görünüşte birbirine benzer. Ancak bal arıları tüylüdür ve bal üretir; yaban arıları ise tüysüzdür ve bal üretmez. Her ikisi de bitkilerin tozlaşmasına yardım eder.'\"\n\n<b>Bu metni dinleyen biri önemli bilgileri en iyi hangi biçimde not alır?</b>",
  ["İki sütunlu bir tablo hazırlayıp benzerlik ve farklılıkları karşılıklı yazarak", "Olayları numaralandırıp zaman çizelgesine yerleştirerek", "Sorunu ve çözümü iki kutuya ayırarak", "Neden ve sonuçları oklarla birbirine bağlayarak"], "Karşılaştırma tablosu.",
  {"B": "Sıralama.", "C": "Sorun-çözüm.", "D": "Neden-sonuç."}, "K18 yapıya uygun not"))
S.append(t("K", ["ana bilgi"], "\"Dinlenen metin: 'Kutup ayıları buzullar üzerinde avlanır. Son yıllarda iklim değişikliği nedeniyle buzullar hızla eriyor. Bu yüzden ayılar avlanacak alan bulamıyor ve sayıları azalıyor.'\"\n\n<b>Metnin yapısı dikkate alındığında en önemli bilgi hangisidir?</b>",
  ["Buzulların erimesi kutup ayılarının sayısının azalmasına yol açmaktadır.", "Kutup ayıları buzullarda avlanır.", "Son yıllar iklim değişikliğiyle geçmiştir.", "Kutup ayıları beyaz renklidir."], "Zincir sonucu.",
  {"B": "Ayrıntı.", "C": "Eksik.", "D": "Metinde yok."}, "K19 yapıdan ana bilgi"))
S.append(t("Z", ["yapı değişimi"], "\"Bir konuşmacı, 'Telefon ve kitap' konulu sunumunu karşılaştırma yapısıyla hazırlamıştır. Şimdi aynı konuyu sorun-çözüm yapısıyla anlatmak istemektedir.\"\n\n<b>Konuşmacının yeni sunumuna en uygun giriş cümlesi hangisidir?</b>",
  ["\"Gençler ekran başında çok vakit geçirdiği için kitap okuma azalıyor; peki bunu nasıl değiştirebiliriz?\"", "\"Telefon da kitap da bilgi edinmemizi sağlar.\"", "\"Telefon hızlıdır, kitap ise derinlemesine okumayı sağlar.\"", "\"Önce telefonların, sonra kitapların tarihini anlatacağım.\""], "Sorun + çözüm sorusu.",
  {"B": "Benzerlik.", "C": "Karşılaştırma.", "D": "Sıralama."}, "K20 yapıya uygun giriş"))
O = []
O.append(M("K", "resim", R + D["V01"].strip(),
  [("a", "Slaydın metin yapısını yazınız.", "Sıralama / süreç", 6),
   ("b", "Slayta uygun, sıralama sözcükleri içeren iki cümle yazınız.", "Önce tohum çimlenir, ardından fidan olur.", 6)],
  "a ve b doğru: 12 puan.", "a 6; b 6.", "Yanıt yok.", **W("V01")))
O.append(M("O", "resim", R + D["V02"].strip(),
  [("a", "Kedi ve köpeğin iki benzerliğini ve iki farkını yazınız.", "Benzer: evde beslenir, bağlanır; fark: oyalanma, yürüyüş", 6),
   ("b", "Bu bilgileri karşılaştırma sinyal sözcükleriyle bir cümlede birleştiriniz.", "Kedi tek başına oyalanabilir; oysa köpek her gün yürüyüşe çıkarılmalıdır.", 6)],
  "a ve b doğru: 12 puan.", "a 6; b 6.", "Yanıt yok.", **W("V02")))
O.append(M("O", "resim", R + D["V03"].strip(),
  [("a", "Slayttaki neden-sonuç zincirini oklarla yazınız.", "Duman → hava kirliliği → sağlık sorunu, solan bitki", 6),
   ("b", "Bu zinciri kırmak için bir çözüm öneriniz.", "Baca filtresi vb.", 6)],
  "a ve b doğru: 12 puan.", "a 6; b 6.", "Yanıt yok.", **W("V03")))
O.append(M("Z", "grafik", GT + "Değerler: sıralama 25, karşılaştırma 20, neden-sonuç 14, sorun-çözüm 17.",
  [("a", "En kolay ve en zor belirlenen yapıları ve aralarındaki farkı yazınız.", "Sıralama 25, neden-sonuç 14; fark 11", 5),
   ("b", "Neden-sonuç yapısını tanımak için iki ipucu yazınız.", "Bu nedenle, bunun sonucunda, -dığı için vb.", 6)],
  "a ve b doğru: 11 puan.", "a 5; b 6.", "Grafik okunamamış.", **W("G01")))
O.append(M("Z", "metin", "\"Okulumuzda gıda israfı\" konusunda sınıfta bilgilendirici bir sunum yapacaksınız. Sunumunuzun metnini sorun-çözüm yapısıyla yazınız. Metninizde sorunu ve nedenlerini (en az iki) açıklayınız, en az üç çözüm önerisi sununuz; yapıyı belli eden sinyal ifadelerini kullanınız ve dinleyicinin not alması gereken en önemli bilgiyi sonuç bölümünde vurgulayınız.",
  [], "Ölçütlerin tamamı: 53 puan.", "Sorunun tanımı (8); iki neden (10); üç çözüm (15); sinyal ifadeleri (8); vurgulanan önemli bilgi (7); yazım (5).", "Metin yok.",
  puan=53, beklenen="Sorun, nedenler ve çözümleri sinyal ifadeleriyle düzenleyen bilgilendirici metin.", cevap_mm=140))
bitir(7, K, MET, H, "T7_D14", "Metin Yapıları", S, O, kok)
