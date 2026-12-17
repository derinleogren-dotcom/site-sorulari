"""7 · T.D.7.25 · Dinlediğini eleştirme · Test 01 (20) + OYSS 01 (5)."""
import sys; sys.path.insert(0, "/mnt/project-files/ortaokul_turkce/_calisma/gen5")
from ortak5 import *
K = "T.D.7.25"; MET = "Dinlediğini/izlediğini eleştirebilme"
H = "1. Tema · 5-6. hafta · eleştirel dinleme"
ETIKETLI = {}
TARIF = {
 "V01": "Zeynep ve Kerem münazarada.", "V02": "Film sonrası üç tik, iki çarpı kartı.", "V03": "Güçlü ve zayıf yönler terazisi.",
 "V04": "Elif film eleştirisi yazıyor: 3 yıldız.", "V05": "Ali ve Defne aynı belgesele farklı tepki veriyor.", "V06": "Pasta grafik: kamu spotu hakkında sınıf görüşü.",
}
kok, SET, V, W = kur(7, K, TARIF, ETIKETLI)
R = "Görseli inceleyiniz.\n\n"
D = {k: "Görselde " + v + "\n\n" for k, v in {
"V01": "sahnede karşılıklı iki kürsü vardır: solda Zeynep, sağda Kerem konuşmaktadır; aralarında masa başında iki jüri üyesi oturmaktadır.",
"V02": "bir film gösteriminden sonra beş öğrenci başlarının üstüne kart kaldırmıştır: üçü yeşil tik (katılıyorum), ikisi kırmızı çarpı (katılmıyorum).",
"V03": "bir terazi vardır: sol kefede üç tik kartı (güçlü yönler), sağ kefede bir çarpı kartı (zayıf yön); terazi tik tarafına eğiktir.",
"V04": "Elif masada film eleştirisi yazmaktadır; masada kağnı ve bayrak silueti olan bir film afişi, yanında açık bir defter vardır; defterin üstünde beş yıldızdan üçü doludur.",
"V05": "Ali ve Defne koltukta yan yana aynı belgeseli izlemektedir; Ali'nin düşünce balonunda gülen yüz ve kalp, Defne'nin düşünce balonunda düşünceli yüz ve soru işareti vardır.",
"V06": "20 öğrencinin bir kamu spotu hakkındaki görüşünü gösteren pasta grafik vardır: yeşil dilim \"katılıyorum\" %55, sarı dilim \"kararsızım\" %15, kırmızı dilim \"katılmıyorum\" %30.",
}.items()}
ILKE = "Eleştirel dinleyici; dinlediğindeki görüşlere katılıp katılmadığını gerekçeleriyle belirtir, güçlü ve zayıf yönleri dengeli biçimde ortaya koyar, farklı bakış açılarına saygı gösterir."
def q(z, kal, v, metin, kok_, o, veri, c, mantik, **k):
    return Q(z, ["görselli"] + kal, "resim", R + D[v] + metin + kok_, o, "A", ILKE, veri, "Doğru cevap A'dır.", c, beceri="eleştirel dinleme", mantik=mantik, **k, **V(v))
def gr(z, kal, kok_, o, veri, c, mantik, **k):
    return Q(z, ["grafikli"] + kal, "grafik", R + D["V06"] + kok_, o, "A", ILKE, veri, "Doğru cevap A'dır.", c, beceri="eleştirel dinleme", mantik=mantik, **k, **V("V06"))
def t(z, kal, kok_, o, veri, c, mantik, **k):
    return Q(z, ["metin"] + kal, "metin", kok_, o, "A", ILKE, veri, "Doğru cevap A'dır.", c, beceri="eleştirel dinleme", mantik=mantik, **k)
S = []
S.append(q("K", ["münazara"], "V01", "Konu: \"Okullarda cep telefonu yasaklanmalıdır.\" Zeynep: \"Telefonlar derste dikkati dağıtıyor; okulumuzda yapılan ankette öğretmenlerin yüzde sekseni bu sorunu yaşadığını söyledi.\" Kerem: \"Telefon yasaklanmamalı, çünkü ben telefonsuz duramam.\"\n\n", "<b>Jürinin iki konuşmacıyı değerlendirmesinde en doğru eleştiri hangisidir?</b>",
  ["Zeynep görüşünü veriyle desteklemiş, Kerem ise kişisel isteğini gerekçe olarak sunmuştur.", "Kerem'in gerekçesi daha güçlüdür.", "İki konuşmacı da görüşünü veriyle desteklemiştir.", "Zeynep görüşünü hiç desteklememiştir."], "Gerekçe niteliği.",
  {"B": "Ters.", "C": "Kerem değil.", "D": "Ters."}, "K1 gerekçe niteliği"))
S.append(q("O", ["geliştirme"], "V01", "Kerem: \"Telefon yasaklanmamalı, çünkü ben telefonsuz duramam.\"\n\n", "<b>Kerem'in görüşünü daha güçlü savunması için kullanabileceği en uygun gerekçe hangisidir?</b>",
  ["\"Acil durumlarda öğrencilerin aileleriyle iletişim kurabilmesi gerekir.\"", "\"Arkadaşlarımın hepsinin telefonu var.\"", "\"Telefonumu çok seviyorum.\"", "\"Yasaklar hiçbir zaman işe yaramaz.\""], "Nesnel gerekçe.",
  {"B": "Çoğunluk.", "C": "Kişisel.", "D": "Genelleme."}, "K2 gerekçe geliştirme"))
S.append(q("K", ["görüş dağılımı"], "V02", "", "<b>Kartlara göre filmin ana düşüncesine katılan ve katılmayan öğrenci sayısı sırasıyla kaçtır?</b>",
  ["3 – 2", "2 – 3", "5 – 0", "4 – 1"], "Tik/çarpı.", {"B": "Ters.", "C": "Yanlış.", "D": "Yanlış."}, "K3 kart sayımı"))
S.append(q("Z", ["öncüllü"], "V02", "I. Öğrencilerin hepsi aynı görüştedir.\nII. Katılmayan öğrencilerin de görüşlerini gerekçelendirmesi gerekir.\nIII. Farklı görüşler, filmin daha çok yönden değerlendirilmesini sağlar.\n\n", "<b>Numaralanmış yargılardan hangileri doğrudur?</b>",
  ["II ve III", "Yalnız I", "I ve II", "I, II ve III"], "I yanlış.", {"B": "Yanlış.", "C": "I yanlış.", "D": "I yanlış."}, "K4 öncüllü farklı görüş"))
S.append(q("O", ["denge"], "V03", "", "<b>Terazinin durumuna göre değerlendirilen eserle ilgili en uygun eleştiri cümlesi hangisidir?</b>",
  ["\"Eserin pek çok güçlü yönü olmakla birlikte geliştirilmesi gereken bir yönü de vardır.\"", "\"Eser tamamen başarısızdır.\"", "\"Eserin hiçbir kusuru yoktur.\"", "\"Eserin zayıf yönleri güçlü yönlerinden fazladır.\""], "3 tik, 1 çarpı.",
  {"B": "Ters.", "C": "Çarpı var.", "D": "Ters."}, "K5 dengeli eleştiri"))
S.append(q("K", ["ilke"], "V03", "", "<b>Terazi görseli, eleştiri yaparken hangi ilkeyi anlatmaktadır?</b>",
  ["Güçlü ve zayıf yönleri birlikte, tarafsız biçimde ortaya koymak", "Yalnızca olumsuz yönleri belirtmek", "Yalnızca olumlu yönleri söylemek", "Eleştiriyi kişisel zevke göre yapmak"], "Denge.",
  {"B": "Tek yön.", "C": "Tek yön.", "D": "Öznel."}, "K6 denge ilkesi"))
S.append(q("O", ["eleştiri yazısı"], "V04", "", "<b>Elif'in filme verdiği yıldız sayısına en uygun eleştiri cümlesi hangisidir?</b>",
  ["\"Film konusuyla etkileyici olsa da bazı sahneleri gereğinden uzun tutulmuş.\"", "\"Bu film bugüne kadar izlediğim en kusursuz yapımdı.\"", "\"Film hiçbir yönüyle izlenmeye değmez.\"", "\"Filmi izlemedim ama beğenmedim.\""], "Orta puan: karma.",
  {"B": "5 yıldız.", "C": "1 yıldız.", "D": "İzlenmemiş."}, "K7 puana uygun eleştiri"))
S.append(q("Z", ["bakış açısı"], "V05", "", "<b>Ali ve Defne'nin düşünce balonlarından çıkarılabilecek en doğru yargı hangisidir?</b>",
  ["Aynı içerik farklı kişilerde farklı tepkiler uyandırabilir; her iki tepki de gerekçelendirildiğinde değerlidir.", "Ali belgeseli anlamamıştır.", "Defne belgeseli hiç dinlememiştir.", "İkisinden biri kesinlikle yanılmaktadır."], "Farklı bakış.",
  {"B": "Dayanaksız.", "C": "Dayanaksız.", "D": "Kesinlik."}, "K8 farklı bakış açıları"))
S.append(q("O", ["soru"], "V05", "", "<b>Defne'nin düşünce balonundaki soru işareti, eleştirel dinlemenin hangi özelliğini yansıtır?</b>",
  ["Dinlediklerini hemen kabul etmeyip sorgulama", "Dinlediklerini ezberleme", "Konuşmacıyı taklit etme", "Dinlerken başka işle uğraşma"], "Sorgulama.",
  {"B": "Yok.", "C": "Yok.", "D": "Yok."}, "K9 sorgulama"))
S.append(gr("K", ["pasta"], "<b>Grafiğe göre kamu spotunun ana düşüncesine katılan öğrenci sayısı kaçtır?</b>",
  ["11", "6", "3", "55"], "%55 × 20.", {"B": "Katılmayan.", "C": "Kararsız.", "D": "Yüzde."}, "K10 pasta okuma"))
S.append(gr("O", ["hesaplama"], "<b>Katılmayan öğrenci sayısı, kararsız öğrenci sayısından kaç fazladır?</b>",
  ["3", "6", "8", "15"], "6-3.", {"B": "Katılmayan.", "C": "Yanlış.", "D": "Yüzde."}, "K11 pasta fark"))
S.append(gr("Z", ["yorum"], "<b>Grafiğe göre aşağıdaki yorumlardan hangisi en doğrudur?</b>",
  ["Sınıfın yarıdan fazlası spota katılmakla birlikte, azımsanmayacak bir grup katılmamaktadır.", "Sınıfın tamamı spota katılmaktadır.", "Kararsızlar en büyük gruptur.", "Katılmayanlar katılanlardan fazladır."], "55/30/15.",
  {"B": "Yanlış.", "C": "En küçük.", "D": "Ters."}, "K12 pasta yorum"))
S.append(t("K", ["gerekçe"], "<b>Aşağıdaki eleştiri cümlelerinden hangisi gerekçelendirilmiştir?</b>",
  ["\"Belgeselin anlatıcısı çok hızlı konuştuğu için bazı bilgileri kaçırdım.\"", "\"Belgesel hiç güzel değildi.\"", "\"Belgeseli çok beğendim.\"", "\"Bu belgesel berbattı.\""], "\"için\".",
  {"B": "Gerekçesiz.", "C": "Gerekçesiz.", "D": "Gerekçesiz."}, "K13 gerekçeli eleştiri"))
S.append(t("O", ["kişiye-fikre"], "\"Bir öğrenci, arkadaşının sunumu hakkında 'Sen zaten hiçbir şeyi doğru yapamazsın, sunumun da kötüydü.' demiştir.\"\n\n<b>Bu eleştirinin en önemli kusuru hangisidir?</b>",
  ["Fikri değil kişiyi hedef alması", "Çok uzun olması", "Gerekçeli olması", "Sunumun konusuna değinmesi"], "Kişiye saldırı.",
  {"B": "Kısa.", "C": "Gerekçe yok.", "D": "Değinmiyor."}, "K14 kişiye yönelik eleştiri"))
S.append(t("Z", ["öncüllü"], "\"Bir öğrencinin bir sunuma yönelik eleştirisi: 'Konuşmacı geri dönüşümün önemini güncel verilerle anlattı (I). Ancak slaytlarda çok fazla yazı vardı ve okumakta zorlandık (II). Bence konuşmacı çok sevimsiz biriydi (III).'\"\n\n<b>Numaralanmış cümlelerden hangileri yapıcı ve nesnel eleştiri örneğidir?</b>",
  ["I ve II", "Yalnız I", "II ve III", "I, II ve III"], "III kişisel.", {"B": "II de.", "C": "III öznel.", "D": "III öznel."}, "K15 öncüllü nesnel eleştiri"))
S.append(t("O", ["uzun şıklı"], "<b>Aşağıdakilerden hangisi dinlediğini eleştirebilen bir öğrencinin davranışıdır?</b>",
  ["Konuşmacının \"Herkes böyle düşünüyor.\" sözünü sorgulayıp bu iddianın hangi araştırmaya dayandığını sordu.", "Konuşmacının ünlü olduğunu düşünerek söylediği her şeyi doğru kabul etti.", "Konuşmayı dinlemeden konuşmacının yanıldığını söyledi.", "Konuşmacının söylediklerini sadece arkadaşları katıldığı için onayladı."], "Sorgulama.",
  {"B": "Otoriteye teslim.", "C": "Dinlemeden.", "D": "Çoğunluk."}, "K16 eleştirel davranış"))
S.append(t("K", ["katılmama"], "\"Bir konuşmacı: 'Kitap okumak yalnızca zaman kaybıdır; artık her bilgi internette var.'\"\n\n<b>Bu görüşe katılmayan bir dinleyicinin en güçlü karşı gerekçesi hangisi olabilir?</b>",
  ["\"Kitap okumak, odaklanma ve derinlemesine düşünme becerisini geliştirir; internetteki bilgilerin hepsi de güvenilir değildir.\"", "\"Ben kitapları çok severim.\"", "\"Benim ailem de kitap okur.\"", "\"İnterneti hiç sevmiyorum.\""], "Nesnel karşı gerekçe.",
  {"B": "Kişisel.", "C": "Kişisel.", "D": "Kişisel."}, "K17 karşı gerekçe"))
S.append(t("Z", ["sıralama"], "I. Görüşümü gerekçeleriyle ifade etme\nII. Konuşmacının ana düşüncesini belirleme\nIII. Gerekçelerin yeterli ve tutarlı olup olmadığını inceleme\nIV. Konuşmacının düşüncesini hangi gerekçelerle desteklediğini belirleme\n\n<b>Eleştirel dinleme sürecinin doğru sıralaması hangisidir?</b>",
  ["II – IV – III – I", "I – II – IV – III", "II – III – IV – I", "IV – II – I – III"], "Belirle-incele-görüş.",
  {"B": "Görüş sonda.", "C": "Önce gerekçe bulunur.", "D": "Ana düşünce önce."}, "K18 süreç sırası"))
S.append(t("O", ["yapıcılık"], "\"Ece, arkadaşının sunumundan sonra söz almıştır.\"\n\n<b>Ece'nin yapabileceği en yapıcı eleştiri hangisidir?</b>",
  ["\"Konuyu ilginç örneklerle anlatman çok güzeldi; sonuç bölümünde ana düşünceyi tekrar etseydin daha akılda kalıcı olurdu.\"", "\"Sunumun çok sıkıcıydı.\"", "\"Benim sunumum seninkinden daha iyiydi.\"", "\"Hiçbir şey anlamadım, bir daha sunum yapma.\""], "Olumlu + öneri.",
  {"B": "Gerekçesiz.", "C": "Kıyas.", "D": "Kırıcı."}, "K19 yapıcı eleştiri"))
S.append(t("Z", ["çelişki"], "\"Bir konuşmacı sağlıklı beslenmeyi anlatırken 'Şekerli içecekler çok zararlı, kesinlikle içmeyin.' demiş; konuşmasının sonunda ise sponsoru olan bir gazlı içecek markasını övmüştür.\"\n\n<b>Eleştirel bir dinleyici bu konuşmayla ilgili hangi sonuca varır?</b>",
  ["Konuşmacının söyledikleriyle çelişen bir tutum sergilediği ve tarafsızlığının sorgulanması gerektiği", "Konuşmacının çok bilgili olduğu", "Gazlı içeceklerin sağlıklı olduğu", "Sponsorun konuşmayla ilgisi olmadığı"], "Çıkar çatışması.",
  {"B": "Dayanaksız.", "C": "Ters.", "D": "İlgisi var."}, "K20 çıkar çatışması"))
O = []
O.append(M("K", "resim", R + D["V03"].strip(),
  [("a", "Terazinin durumunu yorumlayınız.", "Güçlü yönler ağır basıyor; bir zayıf yön var", 6),
   ("b", "Bu duruma uygun, dengeli bir eleştiri cümlesi yazınız.", "Eser genel olarak başarılı ama … geliştirilmeli", 6)],
  "a ve b doğru: 12 puan.", "a 6; b 6.", "Yanıt yok.", **W("V03")))
O.append(M("O", "resim", R + D["V05"].strip(),
  [("a", "Ali ve Defne'nin belgesele tepkilerini karşılaştırınız.", "Ali beğenmiş; Defne sorgulamış", 6),
   ("b", "Defne'nin sorabileceği eleştirel iki soru yazınız.", "Bilgiler kaynaklı mı? Neden tek yön anlatılmış?", 6)],
  "a ve b doğru: 12 puan.", "a 6; b 6.", "Yanıt yok.", **W("V05")))
O.append(M("O", "resim", R + D["V04"].strip(),
  [("a", "Elif'in filme verdiği puana uygun bir güçlü, bir zayıf yön yazınız.", "Güçlü: konu; zayıf: uzun sahneler vb.", 6),
   ("b", "Elif'in eleştirisini kişisel zevkten ayırmak için yapması gerekeni yazınız.", "Ölçüt ve gerekçe kullanmak", 6)],
  "a ve b doğru: 12 puan.", "a 6; b 6.", "Yanıt yok.", **W("V04")))
O.append(M("Z", "grafik", R + D["V06"].strip(),
  [("a", "Her gruptaki öğrenci sayısını yazınız.", "11, 3, 6", 5),
   ("b", "Kararsız öğrencilerin görüş oluşturması için spotu nasıl eleştirel dinlemeleri gerektiğini yazınız.", "Gerekçeleri incelemek, kaynağı sorgulamak", 6)],
  "a ve b doğru: 11 puan.", "a 5; b 6.", "Grafik okunamamış.", **W("V06")))
O.append(M("Z", "metin", "Sınıfta şu görüşü savunan bir konuşma dinlediğinizi düşününüz: \"Ödevler tamamen kaldırılmalıdır; çünkü öğrenciler okulda zaten yeterince çalışıyor ve evde dinlenmeye ihtiyaçları var.\" Bu konuşmayı eleştiren bir yazı yazınız. Yazınızda konuşmanın ana düşüncesini ve gerekçelerini belirleyiniz; gerekçelerin güçlü ve zayıf yönlerini değerlendiriniz; görüşe katılıp katılmadığınızı en az iki nesnel gerekçeyle açıklayınız ve konuşmacıya yapıcı bir öneride bulununuz.",
  [], "Ölçütlerin tamamı: 53 puan.", "Ana düşünce ve gerekçeler (10); güçlü-zayıf yön değerlendirmesi (14); iki nesnel gerekçeyle görüş (14); yapıcı öneri (8); yazım (7).", "Yazı yok.",
  puan=53, beklenen="Gerekçeleri tartan, nesnel gerekçeyle görüş bildiren ve yapıcı öneri sunan eleştiri yazısı.", cevap_mm=140))
bitir(7, K, MET, H, "T7_D25", "Eleştirel Dinleme", S, O, kok)
