"""7 · T.Y.7.1 · Yazma sürecini yönetebilme · Test 01 (20) + OYSS 01 (5)."""
import sys; sys.path.insert(0, "/mnt/project-files/ortaokul_turkce/_calisma/gen5")
from ortak5 import *
K = "T.Y.7.1"; MET = "Yazma sürecini yönetebilme"
H = "1. Tema · 1-6. hafta · yazma süreci"
ETIKETLI = {}
TARIF = {
 "V01": "Yazma süreci döngüsü: planlama, taslak, gözden geçirme, düzenleme, yayımlama.", "V02": "Zeynep'in masası: zihin haritası, taslak, temiz kopya, buruşuk kâğıtlar.",
 "V03": "Kerem'in giriş-gelişme-sonuç planı, takvim ve saat.", "V04": "Taslakta düzeltme işaretleri.",
 "V05": "Okul panosunda yayımlanan yazılar.", "V06": "Taslak 1 → Taslak 2.", "V07": "Sütun grafik: basamaklara ayrılan süre.",
 "G01": "Sütun grafik: taslaklardaki hata sayısı.", "G02": "Sütun grafik: öğrencilerin atladığı basamak.",
}
kok, SET, V, W = kur(7, K, TARIF, ETIKETLI)
GK = "/mnt/project-files/gorseller/turkce/7/T.Y.7.1/"
bar(GK + "T7_Y1_G01.png", ["1. taslak", "2. taslak", "Son metin"], [14, 6, 1], "Ece'nin yazısındaki hata sayısı", 16, "Hata")
bar(GK + "T7_Y1_G02.png", ["Planlama", "Taslak", "Gözden geçirme", "Yayımlama"], [12, 0, 15, 3], "Öğrencilerin en çok atladığı basamak", 16, "Öğrenci")
R = "Görseli inceleyiniz.\n\n"
D = {k: "Görselde " + v + "\n\n" for k, v in {
"V01": "daire biçiminde oklarla bağlı beş durak vardır: 1 ampul, 2 karalama kâğıdı, 3 kırmızı kalemle düzeltme, 4 silgi ve kalem, 5 pano/kitap.",
"V02": "Zeynep'in masasında soldan sağa bir zihin haritası, üstü çiziklerle dolu bir taslak ve temiz bir kopya vardır; çöp kutusunda buruşturulmuş kâğıtlar bulunmaktadır.",
"V03": "Kerem'in önünde giriş, gelişme ve sonuç olarak üç kutuya ayrılmış bir plan kâğıdı vardır; kutularda deniz kıyısı, martı ve gün batımı resimleri; yanında takvim yaprağı ve saat bulunmaktadır.",
"V04": "büyütülmüş bir taslak sayfasında düzeltme işaretleri vardır: üstü çizili bir kelime, araya ekleme işareti (^), paragraf başı işareti, daire içine alınmış bir yer ve kenarda soru işareti.",
"V05": "koridordaki okul panosuna öğrenci yazıları asılmıştır; Ece ve Can panoya bakmaktadır; yanında okul dergisi yığını vardır.",
"V06": "iki taslak yan yana verilmiştir: birincide başlık yoktur, dört paragraf karışık uzunluktadır ve kırmızı düzeltme işaretleri vardır; ikincide başlık eklenmiş, paragraflar düzenlenmiş ve bir görsel kutusu eklenmiştir.",
}.items()}
ILKE = "Yazma süreci: planlama, taslak yazma, gözden geçirme, düzenleme ve yayımlama basamaklarından oluşur; yazar süreci izleyip yönetir."
def q(z, kal, v, metin, kok_, o, veri, c, mantik, **k):
    return Q(z, ["görselli"] + kal, "resim", R + D[v] + metin + kok_, o, "A", ILKE, veri, "Doğru cevap A'dır.", c, beceri="yazma süreci", mantik=mantik, **k, **V(v))
def g(z, kal, v, kok_, o, veri, c, mantik, **k):
    return Q(z, ["grafikli"] + kal, "grafik", kok_, o, "A", ILKE, veri, "Doğru cevap A'dır.", c, beceri="yazma süreci-grafik", mantik=mantik, **k, **V(v))
def t(z, kal, kok_, o, veri, c, mantik, **k):
    return Q(z, ["metin"] + kal, "metin", kok_, o, "A", ILKE, veri, "Doğru cevap A'dır.", c, beceri="yazma süreci", mantik=mantik, **k)
S = []
S.append(q("K", ["basamak"], "V01", "", "<b>Döngüdeki duraklar sırasıyla hangi yazma basamaklarını gösterir?</b>",
  ["Planlama – taslak – gözden geçirme – düzenleme – yayımlama", "Taslak – planlama – yayımlama – düzenleme – gözden geçirme", "Yayımlama – düzenleme – taslak – planlama – gözden geçirme", "Planlama – gözden geçirme – taslak – yayımlama – düzenleme"], "Ampul, karalama, kırmızı kalem, silgi, pano.",
  {"B": "Sıra hatası.", "C": "Ters sıra.", "D": "Sıra hatası."}, "K1 basamak sırası"))
S.append(q("O", ["döngü"], "V01", "", "<b>Yazma sürecinin daire (döngü) biçiminde gösterilmesinin anlamı hangisidir?</b>",
  ["Yazar gerektiğinde önceki basamaklara dönüp yazısını yeniden ele alabilir.", "Her yazı mutlaka beş kez yazılmalıdır.", "Yayımlanan yazı bir daha değiştirilemez.", "Basamakların sırası önemsizdir."], "Döngü = geri dönülebilirlik.",
  {"B": "Aşırı genelleme.", "C": "Ters yorum.", "D": "Aşırı yorum."}, "K2 döngü anlamı"))
S.append(q("O", ["süreç izi"], "V02", "", "<b>Zeynep'in masasındaki kâğıtlar hangi yazma sürecini yaşadığını gösterir?</b>",
  ["Planlayıp taslak yazmış, düzeltmiş ve temize çekmiştir.", "Hiç plan yapmadan doğrudan temize yazmıştır.", "Yalnızca zihin haritası hazırlamıştır.", "Yazısını yayımlamış ve panoya asmıştır."], "Zihin haritası → çizikli taslak → temiz kopya.",
  {"B": "Görsel yanlış okunmuş.", "C": "Eksik.", "D": "Pano yok."}, "K3 masa izleri"))
S.append(q("K", ["planlama"], "V03", "", "<b>Kerem yazma sürecinin hangi basamağındadır?</b>",
  ["Planlama", "Gözden geçirme", "Yayımlama", "Düzenleme"], "Giriş-gelişme-sonuç kutuları, takvim.",
  {"B": "Basamak karıştırma.", "C": "Basamak karıştırma.", "D": "Basamak karıştırma."}, "K4 planlama"))
S.append(q("O", ["işaret"], "V04", "", "<b>Taslaktaki \"^\" işareti hangi düzeltmeyi gösterir?</b>",
  ["Araya sözcük ya da ifade eklenmesi gerektiğini", "Sözcüğün silinmesi gerektiğini", "Yeni paragrafa geçilmesi gerektiğini", "Yazının yayımlanabileceğini"], "Ekleme işareti.",
  {"B": "Üstü çizme.", "C": "Paragraf işareti.", "D": "İlgisiz."}, "K5 düzeltme işareti"))
S.append(q("Z", ["öncüllü"], "V04", "I. Taslak gözden geçirme basamağındadır.\nII. Kenardaki soru işareti, anlamı belirsiz bir yeri gösterebilir.\nIII. Taslak artık yayımlanmaya hazırdır.\n\n", "<b>Numaralanmış yargılardan hangileri doğrudur?</b>",
  ["I ve II", "Yalnız III", "II ve III", "I, II ve III"], "Çok düzeltme var; hazır değil.",
  {"B": "Ters yorum.", "C": "III yanlış.", "D": "III yanlış."}, "K6 taslak öncül", sabit_sira=True))
S.append(q("K", ["yayımlama"], "V05", "", "<b>Görselde yazma sürecinin hangi basamağı gösterilmektedir?</b>",
  ["Yayımlama", "Planlama", "Taslak yazma", "Gözden geçirme"], "Pano, dergi.",
  {"B": "Basamak karıştırma.", "C": "Basamak karıştırma.", "D": "Basamak karıştırma."}, "K7 yayımlama"))
S.append(q("O", ["karşılaştırma", "uzun şıklı"], "V06", "", "<b>İki taslak arasındaki değişiklikler yazarın hangi çalışmayı yaptığını gösterir?</b>",
  ["Gözden geçirip düzenleme yaparak yazısına başlık eklemiş, paragraflarını dengelemiş ve görsel eklemiştir.", "Yazısını hiç değiştirmeden temize çekmiş, yalnızca yazı karakterini büyütmüştür.", "Yazısının konusunu tamamen değiştirerek yepyeni bir metin yazmıştır.", "İlk taslağı yayımlamış, ikincisini ise planlama aşamasında bırakmıştır."], "Başlık, paragraf düzeni, görsel.",
  {"B": "Görsel yanlış okunmuş.", "C": "Dayanaksız.", "D": "Ters sıra."}, "K8 taslak farkı"))
S.append(q("Z", ["bağlam"], "V06", "Öğretmen, ikinci taslağı da okuduktan sonra Can'a \"Sonuç paragrafın girişle bağlantılı değil\" demiştir.\n\n", "<b>Can'ın bundan sonra ne yapması en uygundur?</b>",
  ["Sonuç paragrafını girişteki düşünceye bağlanacak biçimde yeniden düzenlemek", "Yazıyı bu hâliyle yayımlamak", "Başlığı silmek", "Görsel kutusunu kaldırmak"], "Döngüsel süreç: tekrar düzenleme.",
  {"B": "Geri bildirimi yok sayma.", "C": "İlgisiz.", "D": "İlgisiz."}, "K9 geri bildirim"))
S.append(Q("O", ["grafikli", "öncüllü"], "grafik", "Grafikte bir sınıfın yazma basamaklarına ayırdığı ortalama süre verilmiştir: planlama 5, taslak 20, gözden geçirme 4, düzenleme 6, yayımlama 3 dakika.\n\nI. Sınıf en çok zamanı taslak yazmaya ayırmıştır.\nII. Gözden geçirmeye ayrılan süre en az olandır.\nIII. Toplam süre 38 dakikadır.\n\n<b>Numaralanmış yargılardan hangileri doğrudur?</b>",
  ["I ve III", "Yalnız II", "II ve III", "I, II ve III"], "A", ILKE, "20 en çok; en az 3 (yayımlama); toplam 38.", "Doğru cevap A'dır.",
  {"B": "Grafik yanlış okunmuş: en az yayımlama.", "C": "II yanlış.", "D": "II yanlış."}, beceri="yazma süreci-grafik", mantik="K10 süre grafiği", sabit_sira=True, **V("V07")))
S.append(g("Z", ["bağlam"], "G01", "Grafikte Ece'nin yazısındaki hata sayısının taslaklara göre değişimi verilmiştir: 1. taslak 14, 2. taslak 6, son metin 1.\n\n<b>Grafik, yazma sürecinin hangi özelliğini en iyi gösterir?</b>",
  ["Gözden geçirme ve düzenleme yapıldıkça yazının niteliği artar.", "İlk taslak her zaman hatasızdır.", "Taslak sayısı arttıkça hata da artar.", "Son metinde hiç hata kalmamıştır."], "14 → 6 → 1.",
  {"B": "Ters yorum.", "C": "Ters yorum.", "D": "Grafik yanlış okunmuş: 1."}, "K11 hata grafiği"))
S.append(g("O", ["bağlam"], "G02", "Grafikte 30 öğrenciye yazarken en çok hangi basamağı atladıkları sorulmuştur: planlama 12, taslak 0, gözden geçirme 15, yayımlama 3.\n\n<b>Öğretmen bu sonuca göre en çok hangi çalışmaya ağırlık vermelidir?</b>",
  ["Yazıyı gözden geçirme alışkanlığı kazandıracak etkinliklere", "Yayımlama etkinliklerine", "Taslak yazmaya", "Yazma süresini kısaltmaya"], "15 en çok atlanan.",
  {"B": "En az atlanan.", "C": "Hiç atlanmayan.", "D": "İlgisiz."}, "K12 atlanan basamak"))
S.append(t("K", ["basamak"], "\"Yazmaya başlamadan önce konumu sınırlandırdım, okuyucumu ve amacımı belirledim, aklıma gelenleri bir zihin haritasına yazdım.\"\n\n<b>Bu cümlelerde anlatılan çalışma hangi basamağa aittir?</b>",
  ["Planlama", "Gözden geçirme", "Düzenleme", "Yayımlama"], "Yazmadan önce.",
  {"B": "Sonraki basamak.", "C": "Sonraki basamak.", "D": "Son basamak."}, "K13 metin-basamak"))
S.append(t("O", ["öncüllü"], "\"Ali kompozisyonunu yazdıktan sonra (I) yüksek sesle okudu, (II) tekrar eden sözcükleri değiştirdi, (III) yazım yanlışlarını düzeltti, (IV) okul dergisine gönderdi.\"\n\n<b>Numaralanmış eylemlerden hangisi yayımlama basamağına aittir?</b>",
  ["IV", "I", "II", "III"], "Dergiye gönderme.",
  {"B": "Gözden geçirme.", "C": "Düzenleme.", "D": "Düzenleme."}, "K14 eylem-basamak"))
S.append(t("Z", ["uzun şıklı"], "\"Defne yazma görevine plan yapmadan başladı. Yazının ortasında ne anlatmak istediğini unuttu, paragrafları birbirine karıştı ve süre bitti.\"\n\n<b>Defne'nin yaşadığı sorunun temel nedeni ve çözümü hangisinde doğru verilmiştir?</b>",
  ["Planlama basamağını atlamıştır; yazmadan önce ana düşünceyi ve bölümleri belirleyen kısa bir plan yapmalıdır.", "Yayımlama basamağını atlamıştır; yazısını mutlaka okul panosuna asmalı ve arkadaşlarına okutmalıdır.", "Taslak yazma basamağını atlamıştır; doğrudan temize çekerek zaman kazanmaya çalışmalıdır.", "Gözden geçirme basamağını çok uzun tutmuştur; yazısını hiç okumadan teslim etmelidir."], "Plan yok → dağınıklık.",
  {"B": "İlgisiz.", "C": "Ters yorum.", "D": "Ters yorum."}, "K15 neden-çözüm"))
S.append(t("O", ["bağlam"], "\"Can, yazısını gözden geçirirken kendine şu soruları sordu: 'Ana düşüncem açık mı? Paragraflarım birbirine bağlı mı? Okuyucum beni anlayacak mı?'\"\n\n<b>Can'ın soruları yazının en çok hangi yönünü denetlemeye yöneliktir?</b>",
  ["İçerik ve düzen", "Yazının kâğıttaki yeri", "Kalemin rengi", "Yazının sayfa sayısı"], "Anlam ve yapı.",
  {"B": "Biçimsel ayrıntı.", "C": "İlgisiz.", "D": "İlgisiz."}, "K16 öz sorgu"))
S.append(t("K", ["tanım"], "<b>Gözden geçirme ile düzenleme arasındaki fark hangisinde doğru verilmiştir?</b>",
  ["Gözden geçirmede yazı okunup sorunlar belirlenir; düzenlemede bu sorunlar giderilir.", "Gözden geçirme yazıdan önce, düzenleme yazıdan sonra yapılır.", "İkisi de yazıyı yayımlamaktır.", "Gözden geçirme yalnızca başlığa bakmaktır."], "Belirleme ↔ giderme.",
  {"B": "Ters zaman.", "C": "Kavram karıştırma.", "D": "Dar kapsam."}, "K17 kavram farkı"))
S.append(t("Z", ["öncüllü"], "\"Okul dergisi için yazı hazırlayan Elif'in adımları: (I) Yazıyı arkadaşına okutup görüş aldı. (II) Konusunu ve okuyucusunu belirledi. (III) İlk taslağını yazdı. (IV) Arkadaşının önerilerine göre yazısını düzeltti. (V) Yazıyı dergiye gönderdi.\"\n\n<b>Elif'in adımlarının doğru sırası hangisidir?</b>",
  ["II – III – I – IV – V", "III – II – I – V – IV", "I – II – III – IV – V", "II – I – III – V – IV"], "Plan → taslak → görüş → düzeltme → yayın.",
  {"B": "Sıra hatası.", "C": "Sıra hatası.", "D": "Sıra hatası."}, "K18 adım sıralama", sabit_sira=True))
S.append(t("O", ["bağlam"], "\"Zeynep, okul dergisinin teslim tarihine üç gün kala yazısına başladı ve günleri şöyle böldü: 1. gün plan ve taslak, 2. gün gözden geçirme ve düzenleme, 3. gün son okuma ve teslim.\"\n\n<b>Zeynep'in bu davranışı yazma sürecinin hangi yönünü yönettiğini gösterir?</b>",
  ["Zamanı basamaklara uygun biçimde planladığını", "Konusunu sınırlandırdığını", "Söz varlığını zenginleştirdiğini", "Yazım kurallarını uyguladığını"], "Zaman yönetimi.",
  {"B": "Metinde yok.", "C": "Metinde yok.", "D": "Metinde yok."}, "K19 zaman yönetimi"))
S.append(t("K", ["yayımlama"], "<b>Aşağıdakilerden hangisi bir yazıyı yayımlama yollarından biri değildir?</b>",
  ["Yazıyı çekmecede saklamak", "Okul dergisinde yayımlamak", "Sınıf panosuna asmak", "Okul sitesinde paylaşmak"], "Okuyucuya ulaşmıyor.",
  {"B": "Yayımlama.", "C": "Yayımlama.", "D": "Yayımlama."}, "K20 yayımlama yolu"))
O = []
O.append(M("K", "resim", R + D["V01"].strip(),
  [("a", "Döngüdeki beş durağın adlarını yazınız.", "Planlama, taslak, gözden geçirme, düzenleme, yayımlama", 6),
   ("b", "Planlama basamağında yapılması gereken iki işi yazınız.", "Konu-amaç-okuyucu belirleme, zihin haritası/ana hat", 6)],
  "a ve b doğru: 12 puan.", "a 6; b 6.", "Basamaklar yazılmamış.", **W("V01")))
O.append(M("O", "resim", R + D["V04"].strip(),
  [("a", "Taslaktaki üç düzeltme işaretinin anlamını yazınız.", "Üstü çizili: sil · ^: ekle · paragraf işareti: yeni paragraf · soru işareti: belirsiz", 6),
   ("b", "Gözden geçirme yaparken kendinize sorabileceğiniz iki soru yazınız.", "Ana düşünce açık mı? Paragraflar bağlı mı? vb.", 6)],
  "a ve b doğru: 12 puan.", "a her işaret 2; b 6.", "İşaretler açıklanmamış.", **W("V04")))
O.append(M("O", "metin", "\"Defne yazma görevine plan yapmadan başladı. Yazının ortasında ne anlatmak istediğini unuttu, paragrafları birbirine karıştı ve süre bitti.\"",
  [("a", "Defne'nin hangi basamağı atladığını ve sonucunu yazınız.", "Planlama; dağınık yazı, süre yetmedi", 6),
   ("b", "Defne için kısa bir yazma planı şablonu hazırlayınız.", "Konu, amaç, okuyucu, giriş-gelişme-sonuç notları, zaman", 6)],
  "a ve b doğru: 12 puan.", "a 6; b 6.", "Sorun belirlenmemiş."))
O.append(M("Z", "grafik", "Grafikte bir sınıfın yazma basamaklarına ayırdığı ortalama süre verilmiştir: planlama 5, taslak 20, gözden geçirme 4, düzenleme 6, yayımlama 3 dakika.",
  [("a", "Sınıfın en çok ve en az zaman ayırdığı basamakları yazınız.", "Taslak 20; yayımlama 3", 5),
   ("b", "Yazıların niteliğini artırmak için süre dağılımına ilişkin bir öneri yazınız.", "Planlama ve gözden geçirmeye daha çok zaman ayırmak", 6)],
  "a ve b doğru: 11 puan.", "a 5; b 6.", "Grafik okunamamış.", **W("V07")))
O.append(M("Z", "metin", "\"Okulumuzda Bir Gün\" konulu bir yazı hazırlayacaksınız. Yazma sürecinin bütün basamaklarını uygulayınız: (1) planınızı (konu, amaç, okuyucu, ana hatlar) yazınız; (2) en az 8 cümlelik ilk taslağınızı yazınız; (3) taslağınızı gözden geçirip en az üç düzeltme işareti kullanınız; (4) son metni temize çekiniz; (5) yazınızı nerede ve nasıl yayımlayacağınızı belirtiniz.",
  [], "Ölçütlerin tamamı: 53 puan.", "Plan 10; ilk taslak (en az 8 cümle) 10; gözden geçirme işaretleri 9; son metin ve iyileşme 12; yayımlama planı 4; yazım-noktalama 8.", "Süreç uygulanmamış.",
  puan=53, beklenen="Plan, ilk taslak, işaretli gözden geçirme, temiz son metin ve yayımlama planı.", cevap_mm=140))
bitir(7, K, MET, H, "T7_Y1", "Yazma Süreci", S, O, kok)
