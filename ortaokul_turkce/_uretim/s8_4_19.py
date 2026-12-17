"""8 · T.8.4.19 · Cümle türleri."""
import sys; sys.path.insert(0, "/home/user/repo/ortaokul_turkce/_uretim")
from ortak8s import *
K = "T.8.4.19"; MET = "Cümle türlerini tanır."; H = "Yazma · cümle türleri"
TARIF = plan(K); kok, SET, V, W = kur(8, K, TARIF, {}); D = betim(K)
ILKE = "Cümle türleri tanımlara girilmeden örnekler üzerinden tanınır. Yüklemin türüne göre: isim cümlesi (yüklemi isim soylu: Hava soğuk.) ve fiil cümlesi (yüklemi çekimli fiil: Yağmur yağdı.). Yüklemin yerine göre: kurallı (yüklem sonda) ve devrik (yüklem sonda değil) cümle. Anlamına göre: olumlu, olumsuz, soru ve ünlem cümlesi. Yapısına göre: basit, birleşik, sıralı ve bağlı cümle."
q, t = yapici(K, ILKE, "cümle türleri", D, V)
om = lambda z, v, g, tam, kis, tur="resim": M(z, tur, R + D[v].strip(), g, tam, kis, "Yanıt yok.", **W(v))
S = []
S.append(q("K", ["yaya geçidi"], "V01", "", "<b>Görseldeki öğretmenin çocuklara söylediği cümle hangisi olabilir ve hangi türdedir?</b>",
  ["\"Işık kırmızı, karşıya geçmeyin!\" – olumsuz ve ünlem bildiren bir cümle", "\"Karşıya geçebilirsiniz.\" – olumlu cümle", "\"Otobüs nereye gidiyor?\" – soru cümlesi", "\"Bugün hava çok güzel.\" – isim cümlesi"], "Uyarı.",
  {"B": "Görsel ters.", "C": "İlgisiz.", "D": "İlgisiz."}, "K1 durum-cümle"))
S.append(q("O", ["sürpriz"], "V02", "", "<b>Kapıyı açan Zeynep'in o anki duygusunu en iyi yansıtan cümle hangisidir?</b>",
  ["Ne güzel bir sürpriz bu!", "Pasta masanın üstünde.", "Balonlar kaç tane?", "Bugün okula gitmedim."], "Ünlem.",
  {"B": "Bildirme.", "C": "Soru.", "D": "İlgisiz."}, "K2 ünlem cümlesi"))
S.append(q("Z", ["yol sorma"], "V03", "", "<b>Dedenin Emre'ye söylediği cümleye en uygun örnek hangisidir?</b>",
  ["Evladım, müzeye hangi yoldan gidebilirim?", "Müze şu yönde.", "Haritam çok eski.", "Yolu bulamadım."], "Soru.",
  {"B": "Emre.", "C": "Bildirme.", "D": "Olumsuz."}, "K3 soru cümlesi"))
S.append(q("K", ["hava"], "V04", "\"Bugün dışarı çıkamadım.\"", "<b>Sağ paneldeki Ali'nin durumunu anlatan bu cümle anlamına göre hangi türdedir?</b>",
  ["Olumsuz cümle", "Soru cümlesi", "Ünlem cümlesi", "Olumlu cümle"], "-ama-.",
  {"B": "Değil.", "C": "Değil.", "D": "Değil."}, "K4 olumsuz"))
S.append(q("O", ["Ergenekon"], "V05", "\"Demir dağı eritti Türkler, bozkurdun ardından çıktılar vadiden.\"", "<b>Görseldeki sahneyi anlatan bu cümle için hangisi söylenebilir?</b>",
  ["Yüklemleri sonda olmadığı için devrik, iki yargı içerdiği için sıralı bir cümledir.", "Kurallı ve basit bir cümledir.", "Soru cümlesidir.", "İsim cümlesidir."], "Devrik+sıralı.",
  {"B": "Devrik.", "C": "Değil.", "D": "Fiil."}, "K5 devrik sıralı"))
S.append(q("Z", ["ozan"], "V06", "I. Dedem bağlama çalıyor.\nII. Türkü çok güzeldi.\nIII. Çocuklar ozanı dinledi.", "<b>Görseli anlatan bu cümlelerden hangileri fiil cümlesidir?</b>",
  ["I ve III", "Yalnız II", "I ve II", "II ve III"], "II isim.",
  {"B": "İsim.", "C": "II.", "D": "II."}, "K6 öncüllü fiil cümlesi"))
S.append(q("K", ["manzaralar"], "V07", "", "<b>Kareleri anlatan cümlelerden hangisi isim cümlesidir?</b>",
  ["Dağların zirvesi bembeyaz.", "Dalgalar kayalara çarpıyor.", "Akarsu ovayı suluyor.", "Şehirde insanlar koşturuyor."], "İsim yüklem.",
  {"B": "Fiil.", "C": "Fiil.", "D": "Fiil."}, "K7 isim cümlesi"))
S.append(q("O", ["sütun"], "V08", "", "<b>Grafiğe göre aşağıdakilerden hangisi <u>söylenemez</u>?</b>",
  ["Soru cümleleri, ünlem cümlelerinin iki katıdır.", "Cümlelerin yarısı olumludur.", "En az ünlem cümlesi kullanılmıştır.", "Olumsuz cümle sayısı soru cümlesinden fazladır."], "4≠6.",
  {"B": "12/24.", "C": "3.", "D": "5>4."}, "K8 grafik olumsuz", tur="grafikli"))
S.append(q("Z", ["yığılmış"], "V09", "", "<b>Grafiğe göre hangisi doğrudur?</b>",
  ["Şiirde devrik cümle, habere göre çok daha sık kullanılmıştır.", "Haberde devrik cümle en çok kullanılan türdür.", "Hikâyede hiç devrik cümle yoktur.", "Şiirde kurallı cümleler devrik cümlelerden fazladır."], "12 vs 1.",
  {"B": "1.", "C": "5.", "D": "4<12."}, "K9 yığılmış", tur="grafikli"))
S.append(q("K", ["kütüphane"], "V10", "", "<b>Görevli öğretmenin Can ve Defne'yi uyarırken kurabileceği bağlı cümle hangisidir?</b>",
  ["Burası kütüphane, ama siz çok yüksek sesle konuşuyorsunuz.", "Lütfen sessiz olun.", "Kitap okumayı sever misiniz?", "Elif kitap okuyor."], "Bağlaç.",
  {"B": "Basit.", "C": "Soru.", "D": "Basit."}, "K10 bağlı cümle"))
S.append(q("O", ["kayıp çanta"], "V11", "\"Can, sınıfta her yere baktı çantasını bulmak için.\"", "<b>Bu cümle için hangisi söylenebilir?</b>",
  ["Yüklemi sonda olmadığı için devrik cümledir.", "Kurallı bir cümledir.", "İsim cümlesidir.", "Olumsuz bir cümledir."], "Yüklem sordu, sonda değil.",
  {"B": "Değil.", "C": "Fiil.", "D": "Değil."}, "K11 devrik"))
S.append(q("Z", ["kürsü"], "V12", "", "<b>Görseldeki yarışmanın sonucunu anlatan sıralı cümle hangisidir?</b>",
  ["Elif birinci oldu, Emre ikinciliği aldı, Defne üçüncü basamağa çıktı.", "Elif birinci oldu.", "Yarışmayı kim kazandı?", "Veliler çok mutluydu."], "Virgülle sıralı.",
  {"B": "Basit.", "C": "Soru.", "D": "Basit."}, "K12 sıralı cümle"))
S.append(q("K", ["mesajlaşma"], "V13", "1. Yarın sinemaya gelir misin?\n2. Maalesef gelemem.\n3. Neden gelemiyorsun?\n4. Ödevim çok fazla.", "<b>Telefon ekranındaki bu mesajlarla ilgili hangisi doğrudur?</b>",
  ["4. mesaj isim cümlesidir.", "2. mesaj olumlu cümledir.", "1. mesaj ünlem cümlesidir.", "3. mesaj olumlu bir bildirim cümlesidir."], "Fazla.",
  {"B": "Olumsuz.", "C": "Soru.", "D": "Soru+olumsuz."}, "K13 mesaj çözümleme"))
S.append(t("O", ["birleşik"], "<b>Hangisi birleşik cümledir?</b>",
  ["Yağmur yağınca sokaklar ıslandı.", "Yağmur yağdı.", "Yağmur yağdı, sokaklar ıslandı.", "Yağmur yağdı ve sokaklar ıslandı."], "Fiilimsi.",
  {"B": "Basit.", "C": "Sıralı.", "D": "Bağlı."}, "K14 birleşik"))
S.append(t("Z", ["dönüştürme"], "\"Okulun bahçesinde çocuklar oynuyor.\"\n\n<b>Bu cümlenin devrik biçimi hangisidir?</b>",
  ["Oynuyor çocuklar okulun bahçesinde.", "Çocuklar okulun bahçesinde oynuyor.", "Okulun bahçesinde çocuklar oynamıyor.", "Okulun bahçesinde çocuklar oynuyor mu?"], "Yüklem başta.",
  {"B": "Kurallı.", "C": "Olumsuz.", "D": "Soru."}, "K15 devrik dönüşüm"))
S.append(t("K", ["olumsuz"], "<b>Hangi cümle yapı bakımından ötekilerden <u>farklıdır</u>?</b>",
  ["Kitabı okudum.", "Hem okudum hem yazdım.", "Okudum, yazdım, uyudum.", "Ders çalıştım ama sınavı kazanamadım."], "Basit.",
  {"B": "Bağlı.", "C": "Sıralı.", "D": "Bağlı."}, "K16 farklı yapı"))
S.append(t("O", ["anlam-biçim"], "\"Bu kadar güzel bir manzarayı kim görmek istemez?\"\n\n<b>Bu cümle için hangisi söylenebilir?</b>",
  ["Biçimce soru, anlamca olumlu bir yargı bildirir.", "Biçimce ve anlamca olumsuzdur.", "İsim cümlesidir.", "Cevap bekleyen gerçek bir soru cümlesidir."], "Herkes ister.",
  {"B": "Anlam olumlu.", "C": "Fiil.", "D": "Sözde soru."}, "K17 biçim-anlam"))
S.append(t("Z", ["afiş"], "<b>Kitap şenliği afişine yazılacak en etkili ünlem cümlesi hangisidir?</b>",
  ["Kitaplarla dolu bir güne hazır olun!", "Şenlik cumartesi günüdür.", "Şenliğe kimler gelecek?", "Şenlik ertelenmedi."], "Ünlem.",
  {"B": "Bildirme.", "C": "Soru.", "D": "Olumsuz biçim."}, "K18 afiş ünlem"))
S.append(t("K", ["levha"], "\"Zemin ıslaktı, Emre levhayı görmedi ve kayıp düştü.\"\n\n<b>Bu cümle yapısına göre hangi türdedir?</b>",
  ["Sıralı ve bağlı cümlelerin birlikte kullanıldığı bir cümle", "Basit cümle", "İsim cümlesi", "Soru cümlesi"], "Virgül+ve.",
  {"B": "Çok yargı.", "C": "Fiil.", "D": "Değil."}, "K19 karma yapı"))
S.append(t("O", ["uzun şıklı"], "<b>Cümle türlerini tanıyan bir öğrencinin yapabildikleri en doğru hangi seçenekte verilmiştir?</b>",
  ["Yüklemin isim ya da fiil oluşuna, yüklemin sonda olup olmadığına, cümlenin olumlu-olumsuz, soru ya da ünlem bildirmesine ve tek yargılı mı yoksa sıralı, bağlı, birleşik mi olduğuna bakarak cümleyi sınıflandırır; yazılarında amacına uygun cümle türünü seçer.", "Bütün cümleleri yalnızca uzunluğuna göre ayırır.", "Soru işareti taşıyan her cümleyi olumsuz sayar.", "Devrik cümlelerin her zaman yanlış olduğunu düşünür."], "Bütüncül.",
  {"B": "Ölçüt yanlış.", "C": "Yanlış.", "D": "Yanlış."}, "K20 sınıflandırma"))
O = []
O.append(om("K", "V14", [("a", "Afişin üç boş satırına biri soru, biri ünlem, biri olumlu cümle olmak üzere üç cümle yazınız.", "Uygun", 9), ("b", "Başlık bandına devrik bir cümle yazınız.", "Uygun", 3)], "a ve b doğru: 12 puan.", "a 9; b 3."))
O.append(om("O", "V15", [("a", "Karelerdeki olayı bir sıralı ve bir bağlı cümleyle anlatınız.", "Uygun", 8), ("b", "Elif'in Emre'ye söyleyebileceği bir olumsuz cümle yazınız.", "Uygun", 4)], "a ve b doğru: 12 puan.", "a 8; b 4."))
O.append(om("O", "V07", [("a", "Karelerden ikisini birer isim cümlesiyle anlatınız.", "Uygun", 6), ("b", "Diğer ikisini birer fiil cümlesiyle anlatınız.", "Uygun", 6)], "a ve b doğru: 12 puan.", "a 6; b 6."))
O.append(om("Z", "V09", [("a", "Devrik cümlenin en çok ve en az kullanıldığı metin türlerini sayılarıyla yazınız.", "Şiir 12, haber 1", 5), ("b", "Haberde devrik cümlenin az kullanılmasının nedenini açıklayınız.", "Nesnel, açık anlatım", 6)], "a ve b doğru: 11 puan.", "a 5; b 6.", tur="grafik"))
O.append(M("Z", "metin", "\"Unutamadığım bir yolculuk\" konulu kısa bir yazı yazınız. Yazınızda en az bir isim cümlesi, bir devrik cümle, bir soru cümlesi, bir ünlem cümlesi ve bir bağlı cümle kullanınız; bu cümlelerin altını çizip türünü yanına yazınız.",
  [], "Ölçütlerin tamamı: 53 puan.", "Beş cümle türü (25); tür belirtme (10); konu bütünlüğü (8); yazım (10).", "Metin yok.",
  puan=53, beklenen="Beş cümle türünün işaretlendiği yazı.", cevap_mm=140))
bitir(8, K, MET, H, "T8_4_19", "Cümle türleri", S, O, kok)
