"""8 · T.8.4.4 · Yazma stratejileri."""
import sys; sys.path.insert(0, "/home/user/repo/ortaokul_turkce/_uretim")
from ortak8s import *
K = "T.8.4.4"; MET = "Yazma stratejilerini uygular."; H = "Yazma · yazma stratejileri"
TARIF = plan(K); kok, SET, V, W = kur(8, K, TARIF, {}); D = betim(K)
ILKE = "Yazma stratejileri: not alma, özet çıkarma, eleştirel yazma (sorgulayarak, kanıtla görüş bildirme), yaratıcı yazma (hayal gücüyle özgün kurgu), serbest yazma (belirli sürede durmadan yazma), kelime ve kavram havuzundan seçerek yazma, bir metinden hareketle yazma ve duyulardan (görme, işitme, koklama, tatma, dokunma) hareketle yazma. Öğrenci amaca uygun stratejiyi seçer."
q, t = yapici(K, ILKE, "yazma stratejileri", D, V)
om = lambda z, v, g, tam, kis, tur="resim": M(z, tur, R + D[v].strip(), g, tam, kis, "Yanıt yok.", **W(v))
S = []
S.append(q("K", ["kartlar"], "V01", "", "<b>Huni simgeli kartın temsil ettiği yazma stratejisi hangisidir?</b>",
  ["Özet çıkarma", "Serbest yazma", "Duyulardan hareketle yazma", "Yaratıcı yazma"], "Huni süzer.",
  {"B": "Kum saati.", "C": "Göz-kulak.", "D": "Ampul."}, "K1 simge-strateji"))
S.append(q("O", ["kavanoz"], "V02", "", "<b>Elif'in kullandığı yazma stratejisinin temel özelliği hangisidir?</b>",
  ["Önceden toplanan kelime ve kavramlardan seçerek metin oluşturmak", "Okunan metni kısaltmak", "Belirli sürede hiç durmadan yazmak", "Bir görüşü kanıtlarla sorgulamak"], "Havuz.",
  {"B": "Özet.", "C": "Serbest.", "D": "Eleştirel."}, "K2 kelime havuzu"))
S.append(q("Z", ["duyu panelleri"], "V03", "I. Görme\nII. İşitme\nIII. Tatma\nIV. Dokunma", "<b>Görseldeki panellerde numaralanmış duyulardan hangileri işlenmiştir?</b>",
  ["I, II ve IV", "I ve II", "II, III ve IV", "I, III ve IV"], "Tatma yok, koklama var.",
  {"B": "IV de.", "C": "III yok.", "D": "III yok."}, "K3 öncüllü duyular"))
S.append(q("K", ["kapı"], "V04", "", "<b>Can'ın ağaç gövdesindeki kapıdan yola çıkarak yazacağı metin en çok hangi stratejiye örnektir?</b>",
  ["Yaratıcı yazma", "Not alma", "Özet çıkarma", "Eleştirel yazma"], "Hayal gücü.",
  {"B": "Değil.", "C": "Değil.", "D": "Değil."}, "K4 yaratıcı"))
S.append(q("O", ["sütun"], "V05", "", "<b>Grafiğe göre aşağıdakilerden hangisi <u>söylenemez</u>?</b>",
  ["Kelime havuzu kullananların ortalaması, duyulardan hareketle yazanlardan yüksektir.", "En yüksek ortalama zihin haritası kullananlarındır.", "Hazırlıksız yazanların ortalaması en düşüktür.", "Not alarak yazanların ortalaması hazırlıksız yazanlardan 15 puan fazladır."], "72<76.",
  {"B": "80.", "C": "55.", "D": "70-55."}, "K5 grafik olumsuz", tur="grafikli"))
S.append(q("Z", ["kum saati"], "V06", "", "<b>Zeynep'in kum saati süresince kalemini kaldırmadan yazması hangi stratejidir?</b>",
  ["Serbest yazma", "Özet çıkarma", "Kelime havuzundan yazma", "Metinden hareketle yazma"], "Süre, durmadan.",
  {"B": "Değil.", "C": "Değil.", "D": "Değil."}, "K6 serbest yazma"))
S.append(q("K", ["büyüteç"], "V07", "", "<b>Gazetedeki habere büyüteçle bakan Ali'nin yazacağı metne en uygun giriş cümlesi hangisidir?</b>",
  ["Haberdeki iddialar hangi kaynağa dayanıyor, bu soruyu sorarak metni inceledim.", "Bir varmış bir yokmuş, gazeteden bir dev çıkmış.", "Haber çok güzeldi, hepsine katılıyorum.", "Gazete kâğıttan yapılır."], "Sorgulama.",
  {"B": "Yaratıcı.", "C": "Sorgusuz.", "D": "Bilgi."}, "K7 eleştirel giriş"))
S.append(q("O", ["Cornell"], "V08", "", "<b>Not sayfasının en altındaki geniş bölüme ne yazılmalıdır?</b>",
  ["Notların kısa özeti", "Dersin tarihi", "Öğretmenin adı", "Ödev listesi"], "Cornell özet.",
  {"B": "Değil.", "C": "Değil.", "D": "Değil."}, "K8 Cornell özet alanı"))
S.append(q("Z", ["pasta"], "V09", "", "<b>Grafiğe göre hangisi doğrudur?</b>",
  ["Öğrencilerin beşte biri hiçbir strateji kullanmamaktadır.", "En çok tercih edilen strateji not almadır.", "Kelime havuzu ile zihin haritası eşit tercih edilmiştir.", "Öğrencilerin yarısı not almayı seçmiştir."], "%20.",
  {"B": "%30 zihin.", "C": "25≠30.", "D": "%25."}, "K9 pasta", tur="grafikli"))
S.append(q("K", ["kurt"], "V10", "", "<b>Görseldeki metinden hareketle yazılacak bir yazıya en uygun olan hangisidir?</b>",
  ["Masaldaki olayları kurdun gözünden yeniden anlatan bir metin", "Kurtların beslenme alışkanlıklarını sıralayan bir liste", "Hiç okunmamış bir kitabın özeti", "Hava durumu raporu"], "Metinden hareket.",
  {"B": "Bağımsız.", "C": "Mantıksız.", "D": "İlgisiz."}, "K10 metinden hareket"))
S.append(q("O", ["kavram haritası"], "V11", "", "<b>Kavram haritasının yazma sürecindeki işlevi hangisidir?</b>",
  ["Ana kavramla ilişkili düşünceleri düzenleyerek yazının planını oluşturmak", "Yazının yazım hatalarını düzeltmek", "Yazıyı başkasına okutmak", "Yazının başlığını süslemek"], "Plan.",
  {"B": "Değil.", "C": "Değil.", "D": "Değil."}, "K11 kavram haritası"))
S.append(q("Z", ["atölye"], "V12", "", "<b>Masanın ortasındaki kâğıt, grubun yazmaya hangi stratejiyle hazırlandığını gösterir?</b>",
  ["Zihin haritasıyla fikirleri birlikte düzenleyerek", "Kum saatiyle serbest yazarak", "Bir gazete haberini sorgulayarak", "Bir masalı özetleyerek"], "Ortada zihin haritası.",
  {"B": "Değil.", "C": "Değil.", "D": "Değil."}, "K12 grupla zihin haritası"))
S.append(q("K", ["çizgi"], "V13", "", "<b>Grafikteki artış en çok hangi iki ölçüm arasında gerçekleşmiştir?</b>",
  ["3. ve 4. ölçüm", "1. ve 2. ölçüm", "2. ve 3. ölçüm", "4. ve 5. ölçüm"], "+80.",
  {"B": "+70.", "C": "+40.", "D": "+60."}, "K13 çizgi artış", tur="grafikli"))
S.append(t("O", ["özet"], "\"Arılar, çiçekten çiçeğe konarak polen taşır. Bu sayede bitkiler tozlaşır ve meyve verir. Arıların azalması, tarım ürünlerinde ciddi düşüşlere yol açabilir.\"\n\n<b>Bu metnin en uygun özeti hangisidir?</b>",
  ["Arılar tozlaşmayı sağladığı için azalmaları tarımı tehdit eder.", "Arılar çiçeklere konar.", "Tarım ürünleri çeşitlidir.", "Bitkiler meyve verir."], "Ana fikir.",
  {"B": "Ayrıntı.", "C": "Dış.", "D": "Ayrıntı."}, "K14 özet"))
S.append(t("Z", ["duyular"], "<b>Koklama duyusundan hareketle yazılmış cümle hangisidir?</b>",
  ["Fırından yeni çıkmış simidin kokusu bütün sokağa yayılmıştı.", "Martıların çığlıkları sabahı uyandırdı.", "Gökyüzü masmavi görünüyordu.", "Kumun sıcaklığı ayaklarımı yaktı."], "Koku.",
  {"B": "İşitme.", "C": "Görme.", "D": "Dokunma."}, "K15 koklama"))
S.append(t("K", ["olumsuz"], "<b>Not alırken aşağıdakilerden hangisi <u>yapılmamalıdır</u>?</b>",
  ["Konuşmacının söylediği her cümleyi kelimesi kelimesine yazmaya çalışmak", "Anahtar kelimeleri yazmak", "Kısaltma ve simgeler kullanmak", "Önemli noktaları işaretlemek"], "Seçici olunmalı.",
  {"B": "Yapılır.", "C": "Yapılır.", "D": "Yapılır."}, "K16 olumsuz not alma"))
S.append(t("O", ["eşleme"], "\"Kavram havuzu: deniz, fener, fırtına, umut\"\n\n<b>Bu havuzdan seçilen kelimelerle kurulmuş en uygun cümle hangisidir?</b>",
  ["Fırtınalı denizde yolunu kaybeden gemiciler için fener, umudun ışığıydı.", "Bugün okula erken gittim.", "Fener bir futbol takımıdır.", "Deniz mavidir."], "Dördü.",
  {"B": "Yok.", "C": "Biri.", "D": "Biri."}, "K17 havuzdan cümle"))
S.append(t("Z", ["eleştirel"], "<b>Eleştirel yazmanın en belirgin özelliği hangisidir?</b>",
  ["Bir düşünceyi sorgulayıp görüşünü kanıtlarla desteklemek", "Hayal ürünü olaylar kurgulamak", "Metni kısaltmak", "Durmadan yazmak"], "Sorgu+kanıt.",
  {"B": "Yaratıcı.", "C": "Özet.", "D": "Serbest."}, "K18 eleştirel tanım"))
S.append(t("K", ["amaç-strateji"], "<b>Bir bilim belgeselini izledikten sonra sınıfa kısa bilgi sunacak öğrenci için en uygun strateji sırası hangisidir?</b>",
  ["İzlerken not almak, sonra notlardan özet çıkarmak", "Serbest yazıp sonra hikâyeye çevirmek", "Yalnızca yaratıcı yazma yapmak", "Belgeseli izlemeden kelime havuzu kurmak"], "Not→özet.",
  {"B": "Uygunsuz.", "C": "Uygunsuz.", "D": "Kopuk."}, "K19 amaca uygun strateji"))
S.append(t("O", ["uzun şıklı"], "<b>Yazma stratejilerini etkili kullanan bir öğrencinin tutumu hangisidir?</b>",
  ["Yazma amacını belirler; bilgi toplamak için not alır ve özet çıkarır, fikir üretmek için kelime-kavram havuzu ya da serbest yazmadan yararlanır, betimlemelerde duyularını kullanır, görüş bildirirken eleştirel bakışla kanıt sunar ve taslağını gözden geçirir.", "Her yazıda yalnızca tek stratejiyi kullanır.", "Plan yapmadan doğrudan yazar.", "Başkasının metnini olduğu gibi kopyalar."], "Bütüncül.",
  {"B": "Eksik.", "C": "Plansız.", "D": "İntihal."}, "K20 strateji seçimi süreci"))
O = []
O.append(om("K", "V14", [("a", "Pusula, harita ve çadır kartlarından üç kelimelik bir havuz kurup bunlarla iki cümle yazınız.", "Uygun", 8), ("b", "Kullandığınız stratejinin adını yazınız.", "Kelime havuzundan yazma", 4)], "a ve b doğru: 12 puan.", "a 8; b 4."))
O.append(om("O", "V15", [("a", "Defne'nin arıyı gözlemlediği anı en az üç duyuyu kullanarak betimleyiniz.", "Uygun", 9), ("b", "Kullandığınız duyuları yazınız.", "Uygun", 3)], "a ve b doğru: 12 puan.", "a 9; b 3."))
O.append(om("O", "V04", [("a", "Ağaçtaki kapının ardında olabilecekleri anlatan yaratıcı bir paragraf yazınız.", "Uygun", 9), ("b", "Paragrafınıza başlık veriniz.", "Uygun", 3)], "a ve b doğru: 12 puan.", "a 9; b 3."))
O.append(om("Z", "V05", [("a", "En yüksek ve en düşük ortalamalı yöntemleri puanlarıyla yazınız.", "Zihin haritası 80, hazırlıksız 55", 5), ("b", "Hazırlıklı yazmanın başarıyı neden artırdığını açıklayınız.", "Plan, fikir düzeni", 6)], "a ve b doğru: 11 puan.", "a 5; b 6.", tur="grafik"))
O.append(M("Z", "metin", "\"Okulumuzun bahçesi\" konulu bir metin yazınız. Önce beş kelimelik bir kavram havuzu oluşturunuz; metninizde bu kelimeleri ve en az üç duyuya ait betimleme kullanınız, son paragrafta bahçeyle ilgili eleştirel bir öneri sununuz.",
  [], "Ölçütlerin tamamı: 53 puan.", "Kavram havuzu ve kullanımı (14); duyusal betimleme (14); eleştirel öneri (12); yazım ve akıcılık (13).", "Metin yok.",
  puan=53, beklenen="Havuz, duyusal betimleme ve eleştirel öneri içeren metin.", cevap_mm=140))
bitir(8, K, MET, H, "T8_4_4", "Yazma stratejileri", S, O, kok)
