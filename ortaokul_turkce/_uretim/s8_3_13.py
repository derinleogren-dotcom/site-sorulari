"""8 · T.8.3.13 · Özetleme."""
import sys; sys.path.insert(0, "/home/user/repo/ortaokul_turkce/_uretim")
from ortak8s import *
K = "T.8.3.13"; MET = "Okuduklarını özetler."; H = "2. Tema · özetleme"
TARIF = plan(K); kok, SET, V, W = kur(8, K, TARIF, {}); D = betim(K)
ILKE = "Özet; metnin ana fikrini ve temel olaylarını/bilgilerini, gereksiz ayrıntı ve kişisel yorum katmadan, metindeki sıraya uyarak, kısa ve kendi sözcükleriyle aktarmaktır. 5N1K soruları ve paragrafların ana cümleleri özetin iskeletini oluşturur."
q, t = yapici(K, ILKE, "özetleme", D, V)
om = lambda z, v, g, tam, kis, tur="resim": M(z, tur, R + D[v].strip(), g, tam, kis, "Yanıt yok.", **W(v))
S = []
S.append(q("K", ["şerit"], "V01", "", "<b>Sekiz karelik hikâyenin en uygun özeti hangisidir?</b>",
  ["Can'ın uçurtması ağaca takılır; dedesi uçurtmayı kurtarır ve ikisi birlikte uçurtma uçurur.", "Parkta rüzgâr eser, bir kuş geçer ve ağaçlar sallanır.", "Can parka gider, uçurtmasını uçurur, rüzgâr eser, kuş geçer, Can üzülür, dede gelir.", "Can uçurtmasını kaybettiği için bir daha parka gitmez."], "Ana olaylar.",
  {"B": "Ayrıntı.", "C": "Gereksiz ayrıntı.", "D": "Uydurma."}, "K1 hikâye özeti"))
S.append(q("O", ["kısaltma"], "V02", "", "<b>Görselde anlatılan işlemle ilgili hangisi doğrudur?</b>",
  ["Uzun bir metnin ana düşünceleri kısa bir metne aktarılmaktadır.", "Kitap baştan sona kopyalanmaktadır.", "Kitaba yeni bölümler eklenmektedir.", "Kitabın kapağı tasarlanmaktadır."], "Özet kartı.",
  {"B": "Değil.", "C": "Değil.", "D": "Değil."}, "K2 özet kavramı"))
S.append(q("Z", ["sütun"], "V03", "", "<b>Grafiğe göre öğrencilerin en çok yaptığı özet hatası, özetin hangi özelliğine aykırıdır?</b>",
  ["Kısa ve öz olma", "Kendi sözcükleriyle yazılma", "Olay sırasına uyma", "Ana olayı içerme"], "Gereksiz ayrıntı 14.",
  {"B": "Değil.", "C": "6.", "D": "5."}, "K3 hata-ilke", tur="grafikli"))
S.append(q("K", ["şema"], "V04", "\"Güneşli bir sabah pikniğe çıkan aile, yağmur ve şimşekle evlerine sığındı; yağmur dinince gökyüzünde beliren gökkuşağını birlikte izlediler.\"", "<b>Bu özetle ilgili hangisi doğrudur?</b>",
  ["Başlangıç, gelişme ve sonuç bölümlerini sırasıyla kısaca içermektedir.", "Yalnızca sonuç bölümü verilmiştir.", "Özetleyen kişinin yorumları ağır basmaktadır.", "Olay sırası bozulmuştur."], "Üç bölüm.",
  {"B": "Değil.", "C": "Yorum yok.", "D": "Sıra doğru."}, "K4 yapıya uygunluk"))
S.append(q("O", ["pasta"], "V05", "", "<b>Grafiğe göre özetin yarısından fazlası öykünün hangi bölümüne ayrılmıştır ve bunun nedeni ne olabilir?</b>",
  ["Gelişme; olayların büyük kısmı bu bölümde yaşanır.", "Giriş; kişiler burada tanıtılır.", "Sonuç; öykü burada biter.", "Giriş ve sonuç eşit; bölümler aynı uzunluktadır."], "%55.",
  {"B": "%20.", "C": "%25.", "D": "Eşit değil."}, "K5 pasta yorum", tur="grafikli"))
S.append(q("Z", ["ana cümle"], "V06", "", "<b>Emre'nin özet çıkarırken uyguladığı yöntem hangisidir?</b>",
  ["Her paragrafın ana düşüncesini taşıyan cümleyi belirleyip bunları bir araya getirme", "Metni hiç okumadan başlığından tahmin etme", "Bütün paragrafları kelimesi kelimesine kopyalama", "Yalnızca son paragrafı okuma"], "İlk satırlar vurgulu.",
  {"B": "Değil.", "C": "Değil.", "D": "Değil."}, "K6 ana cümle yöntemi"))
S.append(q("K", ["çizgi"], "V07", "", "<b>Grafiğe göre aşağıdakilerden hangisi <u>söylenemez</u>?</b>",
  ["Öğrenciler ikinci denemede hedef aralığa ulaşmıştır.", "Özet uzunluğu her denemede kısalmıştır.", "En büyük kısalma 1. ve 2. denemeler arasındadır.", "4. ve 5. denemeler hedef aralıktadır."], "160 hedef dışı.",
  {"B": "Doğru.", "C": "60.", "D": "90, 85."}, "K7 çizgi olumsuz", tur="grafikli"))
S.append(q("O", ["5N1K"], "V08", "", "<b>Görseldeki özet kartının kutuları hangi sorulara karşılık gelir?</b>",
  ["Kim, ne, nerede, ne zaman, nasıl, niçin", "Yazar, yayınevi, sayfa, fiyat, tür, baskı", "Giriş, gelişme, sonuç, başlık, konu, tema", "Benzetme, kişileştirme, abartma, karşıtlık, konuşturma, deyim"], "Simgeler.",
  {"B": "Değil.", "C": "Değil.", "D": "Değil."}, "K8 5N1K"))
S.append(q("Z", ["gruplu"], "V09", "", "<b>Grafiğe göre Ali'nin özetini geliştirmek için yapması gerekenler hangisidir?</b>",
  ["Özetini kısaltmalı ve metindeki cümleleri kopyalamak yerine kendi sözcükleriyle yazmalıdır.", "Daha fazla ana olay eklemelidir.", "Olay sırasını tamamen değiştirmelidir.", "Hiçbir şey değiştirmemelidir; özeti Elif'inkinden iyidir."], "Kısalık 2, kendi sözcükleri 2.",
  {"B": "5 tam.", "C": "4 iyi.", "D": "Ters."}, "K9 gruplu öneri", tur="grafikli"))
S.append(q("K", ["film"], "V10", "\"Film, fırtınada gemisi batan bir denizcinin ıssız bir adaya sığınıp hayatta kalma mücadelesini anlatıyor.\"", "<b>Defne'nin dedesine yaptığı bu sözlü özette hangi özellik öne çıkmaktadır?</b>",
  ["Filmin ana olayını tek cümlede kısaca aktarması", "Filmdeki bütün sahneleri sırayla anlatması", "Filmi beğenmediğini kanıtlarla anlatması", "Oyuncuların adlarını sıralaması"], "Kısalık.",
  {"B": "Ters.", "C": "Yorum yok.", "D": "Değil."}, "K10 sözlü özet"))
S.append(q("O", ["süzgeç"], "V11", "", "<b>Görseldeki süzgeç benzetmesiyle özetleme hakkında anlatılmak istenen hangisidir?</b>",
  ["Özet yazarken ayrıntılar elenmeli, yalnızca ana noktalar kalmalıdır.", "Özette metnin bütün ayrıntıları korunmalıdır.", "Özet, metinden daha uzun olmalıdır.", "Özet yazarken renkli kalem kullanılmalıdır."], "Ana noktalar.",
  {"B": "Ters.", "C": "Ters.", "D": "İlgisiz."}, "K11 benzetme yorumu"))
S.append(q("Z", ["mektup"], "V13", "\"Annem, teyzemin uzun mektubunu babama sesli mesajla üç cümlede anlattı.\"\n\nI. Anne, mektubu özetlemiştir.\nII. Özet sözlü olarak aktarılmıştır.\nIII. Anne, mektubu kelimesi kelimesine okumuştur.", "<b>Yargılardan hangileri doğrudur?</b>",
  ["I ve II", "Yalnız I", "I ve III", "II ve III"], "III yanlış.",
  {"B": "II de.", "C": "III yanlış.", "D": "III yanlış."}, "K12 öncüllü sözlü özet"))
S.append(q("K", ["ders"], "V15", "\"Bitkiler, güneş ışığı ve suyu kullanarak kendi besinlerini üretir ve büyür.\"", "<b>Tahtadaki şemaya bakarak yazılan bu özet cümlesiyle ilgili hangisi doğrudur?</b>",
  ["Şemadaki üç kavram arasındaki ilişkiyi tek cümlede doğru biçimde aktarmıştır.", "Şemadaki kavramlardan yalnızca birine yer vermiştir.", "Şemaya olmayan bir kavram eklemiştir.", "Kavramların sırasını tamamen bozmuştur."], "Güneş, su, filiz.",
  {"B": "Üçü var.", "C": "Değil.", "D": "Değil."}, "K13 şemadan özet"))
S.append(t("O", ["metin özeti"], "\"Arılar, çiçekten çiçeğe konarak bitkilerin tozlaşmasını sağlar. Böylece meyve ve sebzelerin oluşmasına yardım ederler. Bilim insanlarına göre arıların azalması, besin üretimini ciddi biçimde tehdit etmektedir. Bu yüzden arıları korumak hepimizin görevidir.\"\n\n<b>Bu metnin en uygun özeti hangisidir?</b>",
  ["Tozlaşmayı sağlayarak besin üretimine katkıda bulunan arılar korunmalıdır.", "Arılar çiçeklere konar.", "Bilim insanları arıları inceler.", "Meyve ve sebzeler çok sağlıklıdır."], "Ana fikir+bilgi.",
  {"B": "Ayrıntı.", "C": "Ayrıntı.", "D": "İlgisiz."}, "K14 paragraf özeti"))
S.append(t("Z", ["yorum tuzağı"], "\"Okuduğum öyküde köyden kente göç eden bir aile, zorluklara rağmen yeni hayatına uyum sağlar. Bence yazar bu öyküyü çok güzel yazmış.\"\n\n<b>Bu özetteki hata hangisidir?</b>",
  ["Özete kişisel yorum eklenmesi", "Ana olayın verilmemesi", "Kişilerin belirtilmemesi", "Olay sırasının bozulması"], "Bence.",
  {"B": "Var.", "C": "Aile.", "D": "Değil."}, "K15 yorum hatası"))
S.append(t("K", ["olumsuz"], "<b>Özet yazarken aşağıdakilerden hangisine <u>dikkat edilmez</u>?</b>",
  ["Metindeki bütün örnek ve ayrıntıların aktarılmasına", "Ana fikrin verilmesine", "Olayların sırasına uyulmasına", "Kendi sözcüklerimizin kullanılmasına"], "Ayrıntı.",
  {"B": "Edilir.", "C": "Edilir.", "D": "Edilir."}, "K16 olumsuz ilke"))
S.append(t("O", ["sıralama"], "\"(1) Ana fikri belirlerim. (2) Metni dikkatle okurum. (3) Özetimi kendi sözcüklerimle yazarım. (4) Paragrafların ana düşüncelerini işaretlerim.\"\n\n<b>Özet yazma adımlarının doğru sırası hangisidir?</b>",
  ["2 – 4 – 1 – 3", "1 – 2 – 3 – 4", "2 – 1 – 3 – 4", "4 – 2 – 1 – 3"], "Oku, işaretle, ana fikir, yaz.",
  {"B": "Okumadan.", "C": "3-4 ters.", "D": "Okumadan."}, "K17 adım sırası"))
S.append(t("Z", ["başlık"], "\"Göç eden leylekler, binlerce kilometre yol alarak kışı sıcak ülkelerde geçirir; ilkbaharda yine aynı yuvaya döner.\"\n\n<b>Bu özete en uygun başlık hangisidir?</b>",
  ["Leyleklerin Göç Yolculuğu", "Sıcak Ülkeler", "Kuş Yuvası Yapımı", "İlkbahar Çiçekleri"], "Konu.",
  {"B": "Dar.", "C": "Değil.", "D": "İlgisiz."}, "K18 özete başlık"))
S.append(t("K", ["uzunluk"], "<b>300 kelimelik bir metin için yazılan aşağıdaki özetlerden hangisi uzunluk bakımından en uygundur?</b>",
  ["Ana olayları içeren 70 kelimelik özet", "Metnin tamamını içeren 300 kelimelik özet", "Tek kelimelik özet", "Yorumlarla genişletilmiş 400 kelimelik özet"], "Kısa ama yeterli.",
  {"B": "Kopya.", "C": "Yetersiz.", "D": "Uzun."}, "K19 uygun uzunluk"))
S.append(t("O", ["uzun şıklı"], "<b>Bir romanı arkadaşlarına özetleyecek olan öğrencinin izlemesi gereken en uygun yol hangisidir?</b>",
  ["Romanın kişilerini, yerini ve zamanını kısaca tanıtıp ana olayları başlangıç, gelişme ve sonuç sırasıyla, gereksiz ayrıntıya ve kendi yorumuna yer vermeden, kendi sözcükleriyle aktarmak", "Romandaki bütün diyalogları sırasıyla okumak", "Romanın yalnızca sonunu anlatmak", "Romanı beğenip beğenmediğini uzun uzun açıklamak"], "Tam süreç.",
  {"B": "Uzun.", "C": "Eksik.", "D": "Yorum."}, "K20 sözlü özet planı"))
O = []
O.append(om("K", "V12", [("a", "Tablodaki dört ölçütü yazınız.", "Kısalık, ana olay, kendi sözcükleri, sıra", 6), ("b", "Kendi yazdığınız bir özeti bu ölçütlere göre değerlendiriniz.", "Uygun değerlendirme", 6)], "a ve b doğru: 12 puan.", "a 6; b 6."))
O.append(om("O", "V14", [("a", "Okuduğunuz bir kitap için tanıtım kartının yazar ve tür bölümlerini doldurunuz.", "Uygun", 4), ("b", "Özet alanına en çok 60 kelimelik bir özet yazınız.", "Uygun özet", 8)], "a ve b doğru: 12 puan.", "a 4; b 8."))
O.append(om("O", "V01", [("a", "Sekiz karelik hikâyeyi en çok üç cümleyle özetleyiniz.", "Uçurtma takılır, dede kurtarır, birlikte uçururlar", 8), ("b", "Özete almadığınız iki kareyi ve nedenini yazınız.", "Kuş, rüzgâr; ayrıntı", 4)], "a ve b doğru: 12 puan.", "a 8; b 4."))
O.append(om("Z", "V03", [("a", "Grafikteki en sık iki hatayı yazınız.", "Gereksiz ayrıntı 14, yorum ekleme 9", 5), ("b", "Bu hatalardan kaçınmak için iki öneri yazınız.", "Ana noktaları seç, yorum katma", 6)], "a ve b doğru: 11 puan.", "a 5; b 6.", tur="grafik"))
O.append(M("Z", "metin", "\"Yapay zekâ günlük hayatımızda giderek daha fazla yer alıyor. Telefonlarımızdaki sesli asistanlar, alışveriş sitelerinin bize önerdiği ürünler ve harita uygulamalarının gösterdiği en kısa yollar yapay zekâ sayesinde çalışıyor. Bu teknoloji, işlerimizi kolaylaştırıp zaman kazandırıyor. Ancak uzmanlar, kişisel bilgilerimizin korunmasına dikkat etmemiz gerektiği konusunda uyarıyor.\"\n\nYukarıdaki metni en çok 40 kelimeyle özetleyiniz. Ardından özetinize hangi bilgileri alıp hangilerini neden dışarıda bıraktığınızı açıklayınız.",
  [], "Ölçütlerin tamamı: 53 puan.", "Ana fikir ve temel bilgi (20); kısalık/kendi sözcükleri (13); seçim gerekçesi (13); yazım (7).", "Metin yok.",
  puan=53, beklenen="Yapay zekânın yararları ve kişisel veri uyarısını içeren kısa özet ve gerekçe.", cevap_mm=140))
bitir(8, K, MET, H, "T8_3_13", "Özetleme", S, O, kok)
