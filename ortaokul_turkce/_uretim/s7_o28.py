"""7 · T.O.7.28 · Okuma sürecine yönelik öz yansıtma · Test 01 (20) + OYSS 01 (5)."""
import sys; sys.path.insert(0, "/mnt/project-files/ortaokul_turkce/_calisma/gen5")
from ortak5 import *
K = "T.O.7.28"; MET = "Okuma sürecine yönelik öz yansıtma yapabilme/kendini uyarlayabilme"
H = "1. Tema · 1-6. hafta · okuma sürecinde öz yansıtma"
ETIKETLI = {}
TARIF = {
 "V01": "Yedi günlük okuma günlüğü; iki gün boş.", "V02": "Ali'nin öz değerlendirme formu: üç tik, bir kararsız, bir çarpı.",
 "V03": "Zeynep'in beş basamaklı hedef merdiveni; iki basamak tamam.", "V04": "Çizgi grafik: okuma hızı ve anlama puanı.",
 "V05": "Can anlamayınca geri dönüp sözlüğe bakıyor.", "V06": "Okuma çarkı: öncesi, sırası, sonrası, değerlendirme.",
 "V07": "Sınıf okuma termometresi: beş çentikten dördü dolu.", "V08": "Aynada Defne; yarım kitap ve takvim; yeni okuma planı.",
 "G01": "Sütun grafik: Elif'in günlük okuma süresi.", "G02": "Sütun grafik: anlamadığında öğrencilerin yaptığı.", "G03": "Sütun grafik: okuma hedefini tutturan gün sayısı.",
}
kok, SET, V, W = kur(7, K, TARIF, ETIKETLI)
GK = "/mnt/project-files/gorseller/turkce/7/T.O.7.28/"
bar(GK + "T7_O28_G01.png", ["Pzt", "Sal", "Çar", "Per", "Cum", "Cmt", "Paz"], [20, 25, 0, 30, 15, 45, 0], "Elif'in günlük okuma süresi", 50, "Dakika")
bar(GK + "T7_O28_G02.png", ["Geri dönüp okur", "Sözlüğe bakar", "Atlar", "Okumayı bırakır"], [11, 7, 9, 3], "Anlamadığı yerde ne yapıyorsun?", 12, "Öğrenci")
bar(GK + "T7_O28_G03.png", ["Eylül", "Ekim", "Kasım"], [12, 18, 24], "Emre'nin okuma hedefini tutturduğu gün sayısı", 30, "Gün")
R = "Görseli inceleyiniz.\n\n"
D = {k: "Görselde " + v + "\n\n" for k, v in {
"V01": "yedi günlük bir okuma günlüğü vardır; her satırda okunan sayfa sayısını gösteren çubuk ve o günkü okumadan duyulan memnuniyeti gösteren bir yüz ifadesi bulunmaktadır; iki günün satırı boştur.",
"V02": "Ali'nin doldurduğu beş maddelik bir öz değerlendirme formu vardır: üç maddeye \"evet\" (tik), birine \"kararsızım\", birine \"hayır\" (çarpı) işareti koymuştur.",
"V03": "beş basamaklı bir hedef merdiveni vardır: en alt basamakta Zeynep, en üstte bayrak bulunmaktadır; ilk iki basamağa yeşil tik konmuştur.",
"V05": "iki kare vardır: 1. karede Can okurken kaşlarını çatmıştır, başının üstünde karışık çizgiler vardır; 2. karede aynı paragrafa geri dönmüş, sözlüğe bakarak yavaş okumaktadır ve başının üstünde bir ampul yanmaktadır.",
"V06": "dört dilimli bir okuma çarkı vardır: okuma öncesi (göz), okuma sırası (kitap), okuma sonrası (kalem), değerlendirme (ayna).",
"V07": "sınıfın duvarında beş eşit çentikli bir okuma termometresi vardır; kırmızı sıvı dördüncü çentiğe kadar dolmuştur; altta öğrenciler alkışlamaktadır.",
"V08": "Defne elinde kitapla aynanın karşısındadır; yansımasının düşünce balonunda yarım kalmış bir kitap ve bir takvim vardır; masada yeni yazdığı maddeli bir okuma planı durmaktadır.",
}.items()}
ILKE = "Öz yansıtma; okurun okuma sürecini izlemesi, güçlü ve geliştirilmesi gereken yanlarını fark etmesi ve stratejisini buna göre uyarlamasıdır."
def q(z, kal, v, metin, kok_, o, veri, c, mantik, **k):
    return Q(z, ["görselli"] + kal, "resim", R + D[v] + metin + kok_, o, "A", ILKE, veri, "Doğru cevap A'dır.", c, beceri="öz yansıtma", mantik=mantik, **k, **V(v))
def g(z, kal, v, kok_, o, veri, c, mantik, **k):
    return Q(z, ["grafikli"] + kal, "grafik", kok_, o, "A", ILKE, veri, "Doğru cevap A'dır.", c, beceri="öz yansıtma-grafik", mantik=mantik, **k, **V(v))
def t(z, kal, kok_, o, veri, c, mantik, **k):
    return Q(z, ["metin"] + kal, "metin", kok_, o, "A", ILKE, veri, "Doğru cevap A'dır.", c, beceri="öz yansıtma", mantik=mantik, **k)
S = []
S.append(q("K", ["günlük"], "V01", "", "<b>Okuma günlüğü tutmak okura en çok hangi konuda yardımcı olur?</b>",
  ["Okuma düzenini izleyip aksayan günleri fark etmede", "Kitapların fiyatını öğrenmede", "Kitabı daha hızlı bitirmede", "Arkadaşlarıyla yarışmada"], "Boş günler görünür.",
  {"B": "İlgisiz.", "C": "Dar kapsam.", "D": "İlgisiz."}, "K1 günlük"))
S.append(q("O", ["form"], "V02", "Formdaki çarpılı madde: \"Okuduğum metni kendi cümlelerimle özetleyebiliyorum.\"\n\n", "<b>Ali'nin öz değerlendirmesine göre öncelikle neyi geliştirmesi gerekir?</b>",
  ["Okuduğunu kendi cümleleriyle özetleme becerisini", "Okuma hızını", "Kitap seçme becerisini", "Sesli okuma becerisini"], "Çarpı = geliştirilecek alan.",
  {"B": "Formda belirtilmemiş.", "C": "Formda belirtilmemiş.", "D": "Formda belirtilmemiş."}, "K2 zayıf yan"))
S.append(q("O", ["hedef"], "V03", "", "<b>Görsele göre Zeynep'in okuma hedefleriyle ilgili hangisi söylenebilir?</b>",
  ["Beş hedeften ikisine ulaşmış, üçü kalmıştır.", "Bütün hedeflerine ulaşmıştır.", "Hiçbir hedefine ulaşamamıştır.", "Dört hedefine ulaşmıştır."], "İki tik.",
  {"B": "Görsel yanlış okunmuş.", "C": "Görsel yanlış okunmuş.", "D": "Görsel yanlış okunmuş."}, "K3 hedef merdiveni"))
S.append(Q("Z", ["grafikli", "öncüllü"], "grafik", "Grafikte Defne'nin altı haftalık okuma hızı (dakikada okuduğu sözcük) ve anlama puanı verilmiştir. Okuma hızı: 120, 130, 140, 150, 160, 170. Anlama puanı: 80, 82, 65, 78, 85, 88.\n\nI. Okuma hızı her hafta artmıştır.\nII. Üçüncü haftada anlama puanı belirgin biçimde düşmüştür.\nIII. Okuma hızı arttıkça anlama puanı her hafta artmıştır.\n\n<b>Numaralanmış yargılardan hangileri doğrudur?</b>",
  ["I ve II", "Yalnız III", "II ve III", "I, II ve III"], "A", ILKE, "Hız düzenli artıyor; anlama 3. haftada 65.", "Doğru cevap A'dır.",
  {"B": "Grafik yanlış okunmuş.", "C": "III yanlış: 3. hafta düşüş.", "D": "III yanlış."}, beceri="öz yansıtma-grafik", mantik="K4 hız-anlama", sabit_sira=True, **V("V04")))
S.append(Q("Z", ["grafikli", "bağlam"], "grafik", "Grafikte Defne'nin altı haftalık okuma hızı ve anlama puanı verilmiştir. Okuma hızı: 120, 130, 140, 150, 160, 170. Anlama puanı: 80, 82, 65, 78, 85, 88.\n\n<b>Defne üçüncü haftayı değerlendirirken kendine hangi notu yazarsa en doğru öz yansıtmayı yapmış olur?</b>",
  ["\"Hızlanırken anlamayı kaçırdım; zor yerlerde yavaşlamalıyım.\"", "\"Çok hızlı okudum, bu harika.\"", "\"Anlama puanım her hafta arttı.\"", "\"Okuma hızımı düşürmem gerekmiyor çünkü hiç sorun yaşamadım.\""], "A", ILKE, "Hız 140, anlama 65.", "Doğru cevap A'dır.",
  {"B": "Eksik değerlendirme.", "C": "Grafik yanlış okunmuş.", "D": "Ters yorum."}, beceri="öz yansıtma-grafik", mantik="K5 uyarlama notu", **V("V04")))
S.append(q("K", ["strateji"], "V05", "", "<b>Can'ın ikinci karede yaptığı şey okuma sürecinde neyi gösterir?</b>",
  ["Anlamadığını fark edip stratejisini değiştirdiğini", "Okumayı bıraktığını", "Metni ezberlediğini", "Kitabı değiştirdiğini"], "Geri dönme + sözlük + yavaşlama.",
  {"B": "Ters yorum.", "C": "Dayanaksız.", "D": "Dayanaksız."}, "K6 izleme-onarım"))
S.append(q("O", ["evre"], "V06", "\"Elif kitabı bitirdikten sonra kendine 'Bu kitabı okurken en çok nerede zorlandım, bir dahaki sefere ne yapmalıyım?' diye sordu.\"\n\n", "<b>Elif'in bu sorusu okuma çarkının hangi dilimine aittir?</b>",
  ["Değerlendirme (ayna)", "Okuma öncesi (göz)", "Okuma sırası (kitap)", "Okuma sonrası (kalem)"], "Kendini sorgulama = değerlendirme.",
  {"B": "Evre karıştırma.", "C": "Evre karıştırma.", "D": "Yakın ama kalem yazma etkinliği."}, "K7 çark"))
S.append(q("O", ["öncüllü"], "V07", "I. Sınıf, okuma hedefinin büyük bölümüne ulaşmıştır.\nII. Hedefe ulaşmak için bir çentik daha kalmıştır.\nIII. Sınıf hedefinin yarısına bile ulaşamamıştır.\n\n", "<b>Görsele göre numaralanmış yargılardan hangileri doğrudur?</b>",
  ["I ve II", "Yalnız III", "II ve III", "I, II ve III"], "4/5 dolu.",
  {"B": "Görsel yanlış okunmuş.", "C": "III yanlış.", "D": "III yanlış."}, "K8 termometre", sabit_sira=True))
S.append(q("Z", ["uzun şıklı"], "V08", "", "<b>Defne'nin aynada düşündükleri ve masadaki plan birlikte değerlendirildiğinde hangisi söylenebilir?</b>",
  ["Defne, kitaplarını yarım bırakma alışkanlığını fark etmiş ve zamanını planlayarak bu durumu değiştirmeye karar vermiştir.", "Defne, okuduğu kitapları çok sevdiği için her kitabı defalarca yeniden okumaya ve plan yapmamaya karar vermiştir.", "Defne, takvimdeki tatil günlerini saymış ve tatilde hiç kitap okumayacağına dair bir liste hazırlamıştır.", "Defne, aynada kendine bakarak yeni bir kitap satın almaya ve eski kitaplarını arkadaşına vermeye karar vermiştir."], "Yarım kitap + takvim + plan.",
  {"B": "Ters yorum.", "C": "Dayanaksız.", "D": "Dayanaksız."}, "K9 farkındalık-plan"))
S.append(g("O", ["öncüllü"], "G01", "Grafikte Elif'in bir haftalık okuma süreleri verilmiştir: pazartesi 20, salı 25, çarşamba 0, perşembe 30, cuma 15, cumartesi 45, pazar 0 dakika.\n\nI. Elif haftanın iki gününde hiç okumamıştır.\nII. En uzun süre hafta sonu okumuştur.\nIII. Elif haftada toplam 3 saatten fazla okumuştur.\n\n<b>Numaralanmış yargılardan hangileri doğrudur?</b>",
  ["I ve II", "Yalnız III", "II ve III", "I, II ve III"], "Toplam 135 dk < 180.",
  {"B": "Hesap hatası.", "C": "III yanlış.", "D": "III yanlış."}, "K10 grafik-süre", sabit_sira=True))
S.append(g("Z", ["bağlam"], "G01", "Grafikte Elif'in bir haftalık okuma süreleri verilmiştir: pazartesi 20, salı 25, çarşamba 0, perşembe 30, cuma 15, cumartesi 45, pazar 0 dakika. Elif'in hedefi her gün en az 20 dakika okumaktır.\n\n<b>Elif'in bu grafiğe bakarak yapacağı en uygun uyarlama hangisidir?</b>",
  ["Okumadığı ve az okuduğu günler için kısa da olsa sabit bir okuma saati belirlemek", "Cumartesi okumayı bırakmak", "Hedefini günde 5 dakikaya indirmek", "Okuma günlüğünü tutmayı bırakmak"], "Çarşamba, cuma, pazar hedef altı.",
  {"B": "Ters yorum.", "C": "Kaçınma.", "D": "Ters yorum."}, "K11 grafik-uyarlama"))
S.append(g("O", ["bağlam"], "G02", "Bir sınıftaki 30 öğrenciye \"Okurken anlamadığın bir yer olunca ne yaparsın?\" diye sorulmuştur: geri dönüp yeniden okur 11, sözlüğe bakar 7, atlar 9, okumayı bırakır 3.\n\n<b>Grafiğe göre anlamayı onarmaya yönelik etkili bir strateji kullanan öğrenci sayısı kaçtır?</b>",
  ["18", "11", "21", "12"], "11 + 7.",
  {"B": "Eksik toplam.", "C": "Atlamayı da saymak.", "D": "Atlayan + bırakan."}, "K12 grafik-strateji"))
S.append(g("Z", ["öncüllü"], "G03", "Grafikte Emre'nin okuma hedefini tutturduğu gün sayısı verilmiştir: eylül 12, ekim 18, kasım 24.\n\nI. Emre'nin okuma düzeni her ay gelişmiştir.\nII. Her ay bir önceki aydan 6 gün fazla hedef tutturmuştur.\nIII. Emre kasımda hedefini her gün tutturmuştur.\n\n<b>Numaralanmış yargılardan hangileri doğrudur?</b>",
  ["I ve II", "Yalnız III", "II ve III", "I, II ve III"], "12→18→24; kasım 30 gün.",
  {"B": "Hesap hatası.", "C": "III yanlış.", "D": "III yanlış."}, "K13 grafik-gelişim", sabit_sira=True))
S.append(t("K", ["öz soru"], "<b>Aşağıdaki sorulardan hangisi okurun kendi okuma sürecini değerlendirmesine yöneliktir?</b>",
  ["Bu metni okurken dikkatim nerede dağıldı?", "Yazar bu kitabı kaç yılında yazdı?", "Kitabın kapağı ne renk?", "Kitapta kaç sayfa var?"], "Kendi sürecine bakış.",
  {"B": "Bilgi sorusu.", "C": "Ayrıntı.", "D": "Ayrıntı."}, "K14 öz soru"))
S.append(t("O", ["uyarlama"], "\"Ali, bilim dergisindeki makaleyi öykü okur gibi hızlıca okumuş ama kavramları karıştırmıştı.\"\n\n<b>Ali'nin okuma sürecine yönelik en uygun uyarlaması hangisidir?</b>",
  ["Bilgilendirici metinlerde daha yavaş okuyup kavramları not almak", "Bilim dergisi okumayı bırakmak", "Daha da hızlı okumak", "Yalnızca resimlere bakmak"], "Metin türüne göre hız ayarı.",
  {"B": "Kaçınma.", "C": "Ters yorum.", "D": "Kaçınma."}, "K15 tür-hız"))
S.append(t("Z", ["öncüllü"], "\"Zeynep okuma günlüğüne şunları yazdı: (I) 'Bugün 30 sayfa okudum.' (II) 'Diyalogların olduğu yerlerde daha hızlı okuyorum, betimlemelerde sıkılıyorum.' (III) 'Yarından itibaren betimlemeleri gözümde canlandırarak okumayı deneyeceğim.' (IV) 'Kitabın kapağı çok güzel.'\"\n\n<b>Numaralanmış cümlelerden hangileri öz yansıtma ve kendini uyarlama örneğidir?</b>",
  ["II ve III", "I ve IV", "I ve II", "III ve IV"], "Fark etme + uyarlama.",
  {"B": "Bilgi ve görüş.", "C": "I yalnız bilgi.", "D": "IV görüş."}, "K16 günlük cümleleri", sabit_sira=True))
S.append(t("O", ["uzun şıklı"], "\"Can, sınavdaki okuma sorularında hep süre yetiştiremiyordu. Bir hafta boyunca okurken kendini kronometreyle ölçtü ve uzun paragrafları baştan sona iki kez okuduğunu fark etti.\"\n\n<b>Can'ın bu fark edişten sonra yapabileceği en uygun uyarlama hangisidir?</b>",
  ["Önce soruyu okuyup paragrafta aradığı bilgiye odaklanarak tek seferde dikkatle okumak", "Paragrafları okumadan, yalnızca seçeneklere bakarak tahminde bulunmak", "Sınavlarda okuma sorularını hiç yapmadan diğer sorulara geçmek", "Paragrafları daha da yavaş, kelime kelime ve üç kez okumak"], "Amaçlı, tek seferde okuma.",
  {"B": "Kaçınma.", "C": "Kaçınma.", "D": "Sorunu büyütme."}, "K17 süre sorunu"))
S.append(t("K", ["tanım"], "\"Öz yansıtma, kişinin kendi düşünme ve öğrenme sürecini gözden geçirmesidir.\"\n\n<b>Bu tanıma göre aşağıdakilerden hangisi bir öz yansıtma örneğidir?</b>",
  ["\"Bu konuyu anlamakta zorlandım; çünkü önceki konuyu tekrar etmemiştim.\"", "\"Kitap 200 sayfadır.\"", "\"Öğretmenimiz bize ödev verdi.\"", "\"Kitabın yazarı ünlüdür.\""], "Kendi süreci + neden.",
  {"B": "Bilgi.", "C": "Olay.", "D": "Bilgi."}, "K18 örnek seçme"))
S.append(t("Z", ["bağlam"], "\"Elif, okuduğu öykünün sonunu tahmin ettiği gibi bulmadı. Bunun üzerine öyküyü yeniden gözden geçirip yazarın verdiği ipuçlarını kaçırdığını fark etti.\"\n\n<b>Elif'in bu davranışı ona ileride en çok hangi konuda katkı sağlar?</b>",
  ["Okurken ipuçlarına daha dikkatli olmaya", "Öyküleri hiç tahmin etmeden okumaya", "Yalnızca sonu belli öyküler okumaya", "Öykünün sonunu önce okumaya"], "Fark etme → dikkat artışı.",
  {"B": "Kaçınma.", "C": "Kaçınma.", "D": "Kaçınma."}, "K19 tahmin-ipucu"))
S.append(t("O", ["sıra"], "<b>Okuma sürecinde öz yansıtma basamakları hangi sırayla gerçekleşir?</b>",
  ["Sorunu fark etme – nedenini düşünme – yeni strateji belirleme – stratejiyi deneyip sonucu izleme", "Yeni strateji belirleme – sorunu fark etme – sonucu izleme – nedenini düşünme", "Sonucu izleme – yeni strateji belirleme – nedenini düşünme – sorunu fark etme", "Nedenini düşünme – sonucu izleme – sorunu fark etme – yeni strateji belirleme"], "Fark → neden → plan → izleme.",
  {"B": "Sıra hatası.", "C": "Ters sıra.", "D": "Sıra hatası."}, "K20 basamaklar"))
O = []
O.append(M("K", "resim", R + D["V02"].strip() + "\n\nFormdaki maddeler: 1 Metnin konusunu bulabiliyorum (✓). 2 Bilmediğim sözcükleri bağlamdan tahmin ediyorum (✓). 3 Okurken notlar alıyorum (?). 4 Metni kendi cümlelerimle özetleyebiliyorum (✗). 5 Okuma hedeflerime uyuyorum (✓).",
  [("a", "Ali'nin güçlü ve geliştirmesi gereken yanlarını yazınız.", "Güçlü: 1, 2, 5 · Geliştirilecek: 4 (ve 3)", 6),
   ("b", "Ali için özetleme becerisini geliştirecek iki somut öneri yazınız.", "Paragraf notları, hikâye haritası vb.", 6)],
  "a ve b doğru: 12 puan.", "a 6; b her öneri 3.", "Değerlendirme yapılmamış.", **W("V02")))
O.append(M("O", "grafik", "Grafikte Elif'in bir haftalık okuma süreleri verilmiştir: pazartesi 20, salı 25, çarşamba 0, perşembe 30, cuma 15, cumartesi 45, pazar 0 dakika. Hedefi her gün en az 20 dakikadır.",
  [("a", "Hedefin tutturulamadığı günleri ve haftalık toplam süreyi yazınız.", "Çarşamba, cuma, pazar; 135 dakika", 6),
   ("b", "Elif için gelecek haftaya yönelik bir okuma planı önerisi yazınız.", "Sabit saat, kısa günlük okumalar vb.", 6)],
  "a ve b doğru: 12 puan.", "a 6; b 6.", "Grafik okunamamış.", **W("G01")))
O.append(M("O", "resim", R + D["V05"].strip(),
  [("a", "Can'ın ilk karede yaşadığı sorunu ve ikinci karede kullandığı stratejileri yazınız.", "Anlamama · Geri dönme, sözlüğe bakma, yavaşlama", 6),
   ("b", "Benzer bir durumda kendi kullandığınız bir stratejiyi yazınız.", "Kişisel strateji", 6)],
  "a ve b doğru: 12 puan.", "a 6; b 6.", "Strateji belirlenmemiş.", **W("V05")))
O.append(M("Z", "metin", "\"Can, sınavdaki okuma sorularında hep süre yetiştiremiyordu. Bir hafta boyunca okurken kendini kronometreyle ölçtü ve uzun paragrafları baştan sona iki kez okuduğunu fark etti.\"",
  [("a", "Can'ın fark ettiği sorunu ve nedenini yazınız.", "Süre yetişmemesi; paragrafları iki kez okuması", 5),
   ("b", "Can için bir uyarlama önerisi yazınız.", "Önce soruyu okuyup amaçlı okuma vb.", 6)],
  "a ve b doğru: 11 puan.", "a 5; b 6.", "Sorun belirlenmemiş."))
O.append(M("Z", "metin", "Son bir ayda okuduğunuz kitapları ve okuma alışkanlıklarınızı düşününüz. Okuma sürecinizi değerlendiren bir \"okur mektubu\"nu kendinize yazınız. Mektubunuzda güçlü olduğunuz iki yanı, zorlandığınız iki durumu ve bunların nedenlerini, bu zorluklar için deneyeceğiniz somut stratejileri ve gelecek ay için ölçülebilir bir okuma hedefini belirtiniz. Mektubunuz en az 8 cümle olsun.",
  [], "Ölçütlerin tamamı: 53 puan.", "İki güçlü yan 8; iki zorluk ve nedenleri 12; somut stratejiler 10; ölçülebilir hedef 8; mektup biçimi 4; en az 8 cümle 3; yazım-noktalama 8.", "Mektup yazılmamış.",
  puan=53, beklenen="Güçlü yanları, zorlukları ve nedenleri, stratejileri ve ölçülebilir hedefi içeren en az 8 cümlelik okur mektubu.", cevap_mm=120))
bitir(7, K, MET, H, "T7_O28", "Okumada Öz Yansıtma", S, O, kok)
