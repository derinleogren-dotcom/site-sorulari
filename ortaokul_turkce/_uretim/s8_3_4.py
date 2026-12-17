"""8 · T.8.3.4 · Okuma stratejileri."""
import sys; sys.path.insert(0, "/home/user/repo/ortaokul_turkce/_uretim")
from ortak8s import *
K = "T.8.3.4"; MET = "Okuma stratejilerini kullanır."; H = "1. Tema · okuma stratejileri"
TARIF = plan(K); kok, SET, V, W = kur(8, K, TARIF, {}); D = betim(K)
ILKE = "Okuma stratejileri: göz atarak (hızlı genel bakış), özetleyerek (ana noktaları kısaltma), not alarak (önemli bilgileri kaydetme), tartışarak (başkalarıyla fikir alışverişi) ve eleştirerek (sorgulayarak) okumadır; okuma amacına göre seçilir."
q, t = yapici(K, ILKE, "okuma stratejileri", D, V)
om = lambda z, v, g, tam, kis, tur="resim": M(z, tur, R + D[v].strip(), g, tam, kis, "Yanıt yok.", **W(v))
S = []
S.append(q("K", ["göz atma"], "V02", "", "<b>Ali'nin kitapçıda uyguladığı okuma stratejisi hangisidir?</b>",
  ["Göz atarak okuma", "Not alarak okuma", "Tartışarak okuma", "Eleştirerek okuma"], "Hızlı bakış.",
  {"B": "Değil.", "C": "Değil.", "D": "Değil."}, "K1 göz atma"))
S.append(q("O", ["not alma"], "V03", "", "<b>Elif'in kullandığı okuma stratejisinin en önemli yararı hangisidir?</b>",
  ["Önemli bilgileri düzenleyip sonradan kolayca hatırlamak", "Kitabı daha hızlı bitirmek", "Kitabı arkadaşına vermek", "Kitabı süslemek"], "Not.",
  {"B": "Değil.", "C": "İlgisiz.", "D": "İlgisiz."}, "K2 not alma yararı"))
S.append(q("Z", ["sütun"], "V04", "", "<b>Grafiğe göre sınıfta en çok ve en az kullanılan okuma stratejileri sırasıyla hangisidir?</b>",
  ["Not alarak – eleştirerek", "Özetleyerek – tartışarak", "Göz atarak – eleştirerek", "Not alarak – tartışarak"], "11 / 2.",
  {"B": "Değil.", "C": "Değil.", "D": "Tartışarak 4."}, "K3 sütun en çok/en az", tur="grafikli"))
S.append(q("K", ["tartışma"], "V05", "", "<b>Masadaki öğrencilerin uyguladığı okuma stratejisi hangisidir?</b>",
  ["Tartışarak okuma", "Göz atarak okuma", "Özetleyerek okuma", "Sessiz okuma"], "Balonlar.",
  {"B": "Değil.", "C": "Değil.", "D": "Değil."}, "K4 tartışarak"))
S.append(q("O", ["pasta"], "V06", "", "<b>Grafiğe göre okuma çalışmasında sürenin yarısı hangi aşamaya ayrılmıştır?</b>",
  ["Okuma ve not alma", "Göz atma", "Özet çıkarma", "Tartışma"], "%50.",
  {"B": "%10.", "C": "%25.", "D": "%15."}, "K5 pasta yarı", tur="grafikli"))
S.append(q("Z", ["özet"], "V07", "", "<b>Can'ın kullandığı stratejiyle ilgili hangisi doğrudur?</b>",
  ["Uzun bir metnin ana noktalarını kısaltarak özetlemektedir.", "Metni kelimesi kelimesine ezberlemektedir.", "Metni hiç okumadan atlamaktadır.", "Metni arkadaşlarıyla tartışmaktadır."], "Huni.",
  {"B": "Değil.", "C": "Değil.", "D": "Değil."}, "K6 özetleyerek"))
S.append(q("O", ["eleştirel"], "V08", "", "<b>Dedenin gazetedeki bazı satırlara soru işareti koyması hangi stratejiyi gösterir?</b>",
  ["Eleştirerek okuma", "Göz atarak okuma", "Özetleyerek okuma", "Tartışarak okuma"], "Sorgulama.",
  {"B": "Değil.", "C": "Değil.", "D": "Değil."}, "K7 eleştirerek"))
S.append(q("K", ["çizgi"], "V10", "", "<b>Grafiğe göre 4. haftada iki grubun hatırlama oranları arasındaki fark kaç puandır?</b>",
  ["40", "80", "30", "10"], "80-40.",
  {"B": "Not alan.", "C": "Yanlış.", "D": "Yanlış."}, "K8 çizgi fark", tur="grafikli"))
S.append(q("Z", ["sıra"], "V11", "", "<b>Okuma sırası şemasına göre \"okuduktan sonra\" aşamasında uygulanan strateji hangisidir?</b>",
  ["Tartışarak okuma", "Göz atarak okuma", "Not alarak okuma", "Hızlı okuma"], "Balonlar.",
  {"B": "Önce.", "C": "Okurken.", "D": "Yok."}, "K9 okuma aşamaları"))
S.append(q("O", ["gruplu sütun"], "V12", "", "<b>Grafiğe göre not alarak okumanın en çok kullanıldığı metin türü hangisidir?</b>",
  ["Ders kitabı", "Gazete", "Roman", "Hepsinde eşit"], "75.",
  {"B": "10.", "C": "25.", "D": "Değil."}, "K10 gruplu not alma", tur="grafikli"))
S.append(q("K", ["iki panel"], "V13", "", "<b>Zeynep'in iki paneldeki okuma stratejileri sırasıyla hangisidir?</b>",
  ["Not alarak (işaretleyerek) okuma – göz atarak okuma", "Göz atarak okuma – not alarak okuma", "Tartışarak okuma – eleştirerek okuma", "Özetleyerek okuma – tartışarak okuma"], "Altı çizme/tabela.",
  {"B": "Ters.", "C": "Değil.", "D": "Değil."}, "K11 iki panel strateji"))
S.append(q("Z", ["kavram haritası"], "V14", "", "<b>Emre'nin okuduklarından kavram haritası oluşturması hangi stratejinin bir uygulamasıdır?</b>",
  ["Not alarak ve özetleyerek okuma", "Göz atarak okuma", "Tartışarak okuma", "Sesli okuma"], "Düzenleme.",
  {"B": "Değil.", "C": "Değil.", "D": "Değil."}, "K12 kavram haritası"))
S.append(q("O", ["günlük"], "V15", "", "<b>Okuma günlüğündeki simgeli satırlar öğrenciye hangi konuda yardımcı olur?</b>",
  ["Hangi okuma stratejilerini ne ölçüde uyguladığını izlemesine", "Kitabın fiyatını hesaplamasına", "Okumayı bırakmasına", "Kitapları renklerine göre sıralamasına"], "Öz izleme.",
  {"B": "İlgisiz.", "C": "Ters.", "D": "İlgisiz."}, "K13 okuma günlüğü"))
S.append(t("K", ["durum"], "\"Selin, bir ansiklopedide aradığı bilginin hangi sayfada olduğunu bulmak için içindekiler ve başlıklara hızlıca baktı.\"\n\n<b>Selin'in kullandığı strateji hangisidir?</b>",
  ["Göz atarak okuma", "Eleştirerek okuma", "Tartışarak okuma", "Özetleyerek okuma"], "Hızlı tarama.",
  {"B": "Değil.", "C": "Değil.", "D": "Değil."}, "K14 durum-strateji"))
S.append(t("O", ["seçim"], "<b>Sınavdan önce ders kitabındaki bir üniteyi çalışan öğrencinin kullanması gereken en uygun strateji hangisidir?</b>",
  ["Not alarak ve özetleyerek okuma", "Yalnızca göz atarak okuma", "Hiç okumadan tartışma", "Sesli okuma yarışması"], "Kalıcılık.",
  {"B": "Yüzeysel.", "C": "Yanlış.", "D": "İlgisiz."}, "K15 sınav stratejisi"))
S.append(t("Z", ["öncüllü"], "\"Bir köşe yazısını okuyan Emre: (I) Yazarın görüşlerini kanıtlarıyla karşılaştırdı. (II) Yazıda geçen her bilgiyi sorgulamadan doğru kabul etti. (III) Katılmadığı noktaların yanına not düştü.\"\n\n<b>Emre'nin hangi davranışları eleştirerek okumaya uygundur?</b>",
  ["I ve III", "Yalnız II", "I ve II", "II ve III"], "II sorgusuz.",
  {"B": "Yanlış.", "C": "II.", "D": "II."}, "K16 öncüllü eleştirel"))
S.append(t("O", ["tartışma"], "<b>Tartışarak okumanın okuyucuya en önemli katkısı hangisidir?</b>",
  ["Metni farklı bakış açılarıyla değerlendirerek daha derin anlaması", "Metni daha hızlı bitirmesi", "Not almayı gereksiz kılması", "Metni ezberlemesi"], "Derinlik.",
  {"B": "Değil.", "C": "Ters.", "D": "Değil."}, "K17 tartışmanın katkısı"))
S.append(t("K", ["hatalı"], "\"Okuduğu bir roman hakkında özet hazırlayan Kerem, romandaki bütün diyalogları tek tek deftere geçirdi.\"\n\n<b>Kerem'in özetleyerek okuma stratejisindeki yanlışı hangisidir?</b>",
  ["Ana noktaları seçmek yerine her ayrıntıyı aktarması", "Not alması", "Romanı okuması", "Defter kullanması"], "Ayrıntı.",
  {"B": "Doğru.", "C": "Doğru.", "D": "Doğru."}, "K18 özetleme yanlışı"))
S.append(t("Z", ["uzun şıklı"], "<b>Aşağıdaki öğrencilerden hangisi okuma stratejilerini en uygun sırayla ve amaçla kullanmıştır?</b>",
  ["Nehir, bilimsel bir makaleye önce göz atarak başlıklarını inceledi; okurken önemli bilgileri not aldı; okuduktan sonra özet çıkarıp arkadaşlarıyla tartıştı ve kaynakların güvenilirliğini sorguladı.", "Kaan, makaleyi yalnızca başlığına bakarak değerlendirdi.", "Ece, makaleyi hiç not almadan bir kez okuyup bıraktı.", "Umut, makaleyi okumadan arkadaşlarıyla tartıştı."], "Tam süreç.",
  {"B": "Yüzeysel.", "C": "Eksik.", "D": "Sıra yanlış."}, "K19 strateji sırası"))
S.append(t("O", ["amaç"], "\"Bir gazetede sabah hızlıca hangi haberlerin olduğunu öğrenmek isteyen Ahmet...\"\n\n<b>Ahmet'in kullanması gereken strateji ve gerekçesi hangisidir?</b>",
  ["Göz atarak okuma; amaç genel bir fikir edinmek olduğu için", "Not alarak okuma; ayrıntıları ezberlemek için", "Tartışarak okuma; tek başına olduğu için", "Özetleyerek okuma; sınava hazırlanmak için"], "Genel fikir.",
  {"B": "Amaç değil.", "C": "Çelişki.", "D": "Amaç değil."}, "K20 amaca göre strateji"))
O = []
O.append(om("K", "V01", [("a", "Beş strateji kartının adlarını yazınız.", "Göz atarak, özetleyerek, not alarak, tartışarak, eleştirerek", 6), ("b", "Bu stratejilerden ikisinin hangi metinlerde kullanılacağını yazınız.", "Uygun eşleştirme", 6)], "a ve b doğru: 12 puan.", "a 6; b 6."))
O.append(om("O", "V09", [("a", "Tablonun sütunlarını 'Strateji' ve 'Ne zaman kullanılır?' olarak düşünüp beş satırı doldurunuz.", "Uygun cevaplar", 9), ("b", "En çok kullandığınız stratejiyi belirtiniz.", "Uygun", 3)], "a ve b doğru: 12 puan.", "a 9; b 3."))
O.append(om("O", "V14", [("a", "Kavram haritasının merkezine 'Su döngüsü' yazdığınızı düşünerek beş dala uygun kavramlar yazınız.", "Buharlaşma, yoğuşma, yağış vb.", 8), ("b", "Kavram haritasının hangi okuma stratejisini desteklediğini yazınız.", "Özetleme/not alma", 4)], "a ve b doğru: 12 puan.", "a 8; b 4."))
O.append(om("Z", "V10", [("a", "İki grubun 1. ve 4. haftadaki hatırlama oranlarını yazınız.", "70→80; 70→40", 5), ("b", "Grafiğe dayanarak not almanın etkisini açıklayınız.", "Hatırlamayı korur/artırır", 6)], "a ve b doğru: 11 puan.", "a 5; b 6.", tur="grafik"))
O.append(M("Z", "metin", "Bir hafta içinde bir ders kitabı ünitesi, bir gazete haberi ve bir roman bölümü okuyacağınızı düşününüz. Her biri için hangi okuma stratejisini ya da stratejilerini kullanacağınızı ve nedenini açıklayan bir okuma planı yazınız. Planınızda göz atarak, özetleyerek, not alarak, tartışarak ve eleştirerek okuma stratejilerinden en az dördüne yer veriniz.",
  [], "Ölçütlerin tamamı: 53 puan.", "Üç metin için uygun strateji (24); dört strateji (12); gerekçeler (10); yazım (7).", "Metin yok.",
  puan=53, beklenen="Üç metin türü için gerekçeli okuma stratejisi planı.", cevap_mm=140))
bitir(8, K, MET, H, "T8_3_4", "Okuma stratejileri", S, O, kok)
