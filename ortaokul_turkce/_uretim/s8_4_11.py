"""8 · T.8.4.11 · Form doldurma."""
import sys; sys.path.insert(0, "/home/user/repo/ortaokul_turkce/_uretim")
from ortak8s import *
K = "T.8.4.11"; MET = "Formları yönergelerine uygun doldurur."; H = "Yazma · form doldurma"
TARIF = plan(K); kok, SET, V, W = kur(8, K, TARIF, {}); D = betim(K)
ILKE = "Form doldururken önce yönerge okunur; zorunlu alanlar (yıldızlı) boş bırakılmaz; harf kutucuklarına her kutuya bir büyük harf yazılır; tarih istenen biçimde (gün-ay-yıl) yazılır; tek seçimli yuvarlak düğmelerde yalnız biri, onay kutularında istenen sayıda kutu işaretlenir; yazı okunaklı olur, bilgiler doğru ve belgeyle uyumlu girilir; imza atılır, kontrol edilip süresi içinde teslim edilir."
q, t = yapici(K, ILKE, "form doldurma", D, V)
om = lambda z, v, g, tam, kis, tur="resim": M(z, tur, R + D[v].strip(), g, tam, kis, "Yanıt yok.", **W(v))
S = []
S.append(q("K", ["boş form"], "V01", "\"Yönerge: Ad ve soyadınızı her kutucuğa bir harf gelecek biçimde BÜYÜK HARFLE yazınız.\"", "<b>Bu yönergeye uygun yazım hangisidir?</b>",
  ["Her kutucukta tek bir büyük harf: A-Y-Ş-E", "Bütün adı ilk kutucuğa sığdırmak", "Küçük harflerle bitişik yazmak", "Kutucukları atlayıp çizginin altına yazmak"], "Yönerge.",
  {"B": "Değil.", "C": "Küçük.", "D": "Dışarı."}, "K1 kutucuk yönergesi"))
S.append(q("O", ["kimlik"], "V02", "", "<b>Ali'nin masasında kimlik kartının bulunması form doldurmada hangi ilkeye hizmet eder?</b>",
  ["Bilgilerin resmî belgeyle uyumlu ve doğru yazılmasına", "Formun daha hızlı atılmasına", "Fotoğrafın gereksiz olmasına", "İmzanın atlanmasına"], "Doğruluk.",
  {"B": "Değil.", "C": "Değil.", "D": "Ters."}, "K2 belge uyumu"))
S.append(q("Z", ["iki form"], "V03", "", "<b>İkinci formda yapılan hatalar hangi seçenekte eksiksiz verilmiştir?</b>",
  ["Yazıların kutu dışına taşması, iki onay kutusunun işaretlenmesi ve imzanın atılmaması", "Yalnızca imzanın atılmaması", "Yazıların kutu dışına taşması ve tarihin yanlış yazılması", "İki onay kutusunun işaretlenmesi ve başlığın boş bırakılması"], "Üç hata.",
  {"B": "Eksik.", "C": "Tarih yok.", "D": "Başlık yok."}, "K3 hata tespiti"))
S.append(q("K", ["kütüphane"], "V04", "", "<b>Kütüphaneciden üyelik formunu alan Defne'nin ilk yapması gereken hangisidir?</b>",
  ["Formun yönergesini dikkatle okumak", "Formu hemen imzalamak", "Kutucukları rastgele doldurmak", "Formu katlayıp çantasına koymak"], "Önce yönerge.",
  {"B": "Sonra.", "C": "Yanlış.", "D": "İlgisiz."}, "K4 ilk adım"))
S.append(q("O", ["çevrim içi"], "V05", "", "<b>Çevrim içi formda yuvarlak seçim düğmelerinin işlevi hangisidir?</b>",
  ["Seçeneklerden yalnızca birinin seçilmesini sağlamak", "Birden çok seçeneği aynı anda işaretletmek", "Formu göndermek", "Uzun metin yazdırmak"], "Tek seçim.",
  {"B": "Kare.", "C": "Düğme.", "D": "Kutu."}, "K5 yuvarlak düğme"))
S.append(q("Z", ["sütun"], "V06", "", "<b>Grafiğe göre aşağıdakilerden hangisi <u>söylenemez</u>?</b>",
  ["İmza eksikliği, okunaksız yazıdan daha sık yapılan bir hatadır.", "En sık yapılan hata boş alan bırakmaktır.", "Tarihi yanlış yazma en az görülen hatadır.", "Yanlış kutucuğu işaretleme, imza eksikliğinin iki katından fazladır."], "12<20.",
  {"B": "35.", "C": "8.", "D": "25>24."}, "K6 grafik olumsuz", tur="grafikli"))
S.append(q("K", ["zarf"], "V07", "", "<b>Zarfın sağ altındaki büyük bloğa hangi bilgiler yazılmalıdır?</b>",
  ["Mektubun gönderileceği kişinin adı ve adresi", "Mektubu gönderenin adı ve adresi", "Mektubun konusu", "Pulun fiyatı"], "Alıcı.",
  {"B": "Sol üst.", "C": "Değil.", "D": "Değil."}, "K7 alıcı bloğu"))
S.append(q("O", ["hastane"], "V08", "\"Hasta adı: ...... Doğum tarihi: ...... Başvuru nedeni: ......\"", "<b>Annenin dolduracağı formda \"Hasta adı\" alanına hangisi yazılmalıdır?</b>",
  ["Can'ın adı ve soyadı", "Annenin adı ve soyadı", "Doktorun adı", "Hastanenin adı"], "Hasta Can.",
  {"B": "Dolduran.", "C": "Değil.", "D": "Değil."}, "K8 alan anlamı"))
S.append(q("Z", ["seçim öğeleri"], "V09", "\"Yönerge: İlgilendiğiniz kulüpleri işaretleyiniz (birden fazla seçebilirsiniz).\"", "<b>Bu yönergeye uygun seçim öğesi görseldeki kutulardan hangisidir?</b>",
  ["1. kutu (kare onay kutuları)", "2. kutu (yuvarlak seçim düğmeleri)", "3. kutu (takvim)", "4. kutu (açılır liste)"], "Çoklu.",
  {"B": "Tek.", "C": "Tarih.", "D": "Tek."}, "K9 öge seçimi"))
S.append(q("K", ["pasta"], "V10", "", "<b>Grafiğe göre başvuruların yüzde kaçı kabul edilmemiştir?</b>",
  ["%40", "%30", "%10", "%60"], "30+10.",
  {"B": "Eksik.", "C": "Eksik.", "D": "Kabul."}, "K10 pasta toplam", tur="grafikli"))
S.append(q("O", ["yıldız"], "V11", "", "<b>Kırmızı çerçeveli satırın uyarı vermesinin nedeni hangisidir?</b>",
  ["Yıldızla gösterilen zorunlu bir alanın boş bırakılması", "Alanın gereksiz yere doldurulması", "Yazının çok büyük olması", "Formun süresinin geçmesi"], "Zorunlu.",
  {"B": "Ters.", "C": "Değil.", "D": "Değil."}, "K11 zorunlu alan"))
S.append(q("Z", ["adımlar"], "V12", "", "<b>Kartlardaki adımlara göre büyüteç simgeli adımda ne yapılır?</b>",
  ["Doldurulan bilgiler eksik ya da hatalı mı diye kontrol edilir.", "Yönerge okunur.", "Form teslim edilir.", "Form doldurulmaya başlanır."], "Kontrol.",
  {"B": "Göz.", "C": "Zarf.", "D": "Kalem."}, "K12 adım simgesi"))
S.append(q("K", ["çizgi"], "V13", "", "<b>Grafiğe göre üye sayısı en çok hangi iki ay arasında artmıştır?</b>",
  ["Ekim–Kasım", "Eylül–Ekim", "Kasım–Aralık", "Aralık–Ocak"], "+60.",
  {"B": "+50.", "C": "+40.", "D": "+20."}, "K13 çizgi artış", tur="grafikli"))
S.append(t("O", ["tarih"], "\"Doğum tarihinizi GG.AA.YYYY biçiminde yazınız.\"\n\n<b>3 Mart 2012 doğumlu bir öğrenci bu alana ne yazmalıdır?</b>",
  ["03.03.2012", "3 Mart 12", "2012.03.03", "03/2012"], "Biçim.",
  {"B": "Biçim dışı.", "C": "Ters.", "D": "Eksik."}, "K14 tarih biçimi"))
S.append(t("Z", ["öncüllü"], "\"I. Zorunlu alanları doldurmak\nII. Tek seçimli soruda iki seçenek işaretlemek\nIII. Okunaklı yazmak\nIV. İmza atmak\"\n\n<b>Bunlardan hangileri form doldurma kurallarına uygundur?</b>",
  ["I, III ve IV", "I ve II", "II ve III", "Yalnız IV"], "II hatalı.",
  {"B": "II.", "C": "II.", "D": "Eksik."}, "K15 öncüllü kurallar"))
S.append(t("K", ["olumsuz"], "<b>Form doldururken aşağıdakilerden hangisi <u>yapılmamalıdır</u>?</b>",
  ["Emin olunmayan bilgiyi tahminle yazmak", "Yönergeyi okumak", "Bilgileri belgeyle karşılaştırmak", "Teslimden önce formu kontrol etmek"], "Doğruluk.",
  {"B": "Yapılır.", "C": "Yapılır.", "D": "Yapılır."}, "K16 olumsuz"))
S.append(t("O", ["optik"], "<b>Optik cevap kâğıdında bir seçeneği işaretlemenin doğru yolu hangisidir?</b>",
  ["Seçilen yuvarlağı taşırmadan tamamen doldurmak", "Yuvarlağın üzerine tik atmak", "İki yuvarlağı birden doldurmak", "Yuvarlağı yarım karalamak"], "Tam dolu.",
  {"B": "Okunmaz.", "C": "Geçersiz.", "D": "Okunmaz."}, "K17 optik işaretleme"))
S.append(t("Z", ["süre"], "\"Başvurular 15 Ekim saat 17.00'ye kadar okul idaresine teslim edilmelidir.\"\n\n<b>Bu yönergeye göre hangisi geçerli bir başvurudur?</b>",
  ["15 Ekim saat 16.30'da idareye teslim edilen form", "16 Ekim sabah teslim edilen form", "15 Ekim saat 18.00'de teslim edilen form", "Öğretmene e-postayla gönderilen form"], "Süre ve yer.",
  {"B": "Geç.", "C": "Geç.", "D": "Yer yanlış."}, "K18 teslim koşulu"))
S.append(t("K", ["imza"], "<b>Formun altına imza atılmasının amacı hangisidir?</b>",
  ["Verilen bilgilerin doğruluğunu onaylamak ve sorumluluğu üstlenmek", "Formu süslemek", "Fotoğraf yerine geçmek", "Formun sayfa sayısını belirtmek"], "Onay.",
  {"B": "Değil.", "C": "Değil.", "D": "Değil."}, "K19 imza işlevi"))
S.append(t("O", ["uzun şıklı"], "<b>Bir formu yönergelerine uygun dolduran öğrencinin izlediği yol hangisidir?</b>",
  ["Önce yönergeyi okur; zorunlu alanları belirler; bilgileri belgeyle karşılaştırarak istenen biçimde, okunaklı ve kutucuklara uygun yazar; seçim öğelerini kurala göre işaretler; imzasını atar, formu kontrol edip süresi içinde istenen yere teslim eder.", "Yönergeyi okumadan doldurur, sonra düzeltir.", "Yalnız bildiği alanları doldurur.", "Formu süresi geçtikten sonra teslim eder."], "Süreç.",
  {"B": "Yanlış.", "C": "Eksik.", "D": "Geç."}, "K20 doldurma süreci"))
O = []
O.append(om("K", "V14", [("a", "Öğrenci kartındaki bilgilerden formda hangi alanlara aktarılacağını üç örnekle yazınız.", "Ad-soyad, okul numarası, sınıf vb.", 6), ("b", "Bilgileri karttan aktarmanın yararını açıklayınız.", "Doğruluk, belgeyle uyum", 6)], "a ve b doğru: 12 puan.", "a 6; b 6."))
O.append(om("O", "V15", [("a", "Optik formdaki beş satırdan hangilerinin geçersiz olduğunu nedenleriyle yazınız.", "2 taşkın, 3 iki işaret, 4 tik, 5 boş", 8), ("b", "Doğru işaretleme kuralını yazınız.", "Tek yuvarlak tam dolu", 4)], "a ve b doğru: 12 puan.", "a 8; b 4."))
O.append(om("O", "V03", [("a", "İkinci formdaki üç hatayı yazınız.", "Taşma, iki işaret, imza yok", 6), ("b", "Bu hataların nasıl önlenebileceğini açıklayınız.", "Yönergeyi oku, kontrol et", 6)], "a ve b doğru: 12 puan.", "a 6; b 6."))
O.append(om("Z", "V06", [("a", "En sık iki hatayı sayılarıyla yazınız.", "Boş alan 35, yanlış kutucuk 25", 5), ("b", "Boş alan bırakma hatasını önlemek için bir öneri yazınız.", "Zorunlu alanları kontrol etmek", 6)], "a ve b doğru: 11 puan.", "a 5; b 6.", tur="grafik"))
O.append(M("Z", "metin", "Okulunuzun bilim kulübüne başvuru formu hazırlayınız ve kendi bilgilerinizle doldurunuz. Formda yönerge, en az bir zorunlu alan (yıldızlı), tarih alanı, tek seçimli ve çok seçimli birer soru ile imza alanı bulunsun.",
  [], "Ölçütlerin tamamı: 53 puan.", "Yönerge (10); zorunlu ve tarih alanları (12); seçim soruları (12); doğru doldurma ve imza (10); düzen (9).", "Metin yok.",
  puan=53, beklenen="Yönergeli, eksiksiz doldurulmuş başvuru formu.", cevap_mm=140))
bitir(8, K, MET, H, "T8_4_11", "Form doldurma", S, O, kok)
