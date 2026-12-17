"""8 · T.8.3.29 · Medya metinlerini analiz etme."""
import sys; sys.path.insert(0, "/home/user/repo/ortaokul_turkce/_uretim")
from ortak8s import *
K = "T.8.3.29"; MET = "Medya metinlerini analiz eder."; H = "2. Tema · medya metinleri"
TARIF = plan(K); kok, SET, V, W = kur(8, K, TARIF, {}); D = betim(K)
ILKE = "Medya metinlerinin amaçları: kültür aktarma (gelenek, sanat, değerleri tanıtma), olay yorumlama (bir olayı yorumcunun bakışıyla değerlendirme), bilgilendirme (nesnel bilgi verme), eğlendirme (hoşça vakit geçirtme), ikna etme (bir ürün ya da düşünceyi benimsetme; reklam). Analizde amaç, hedef kitle ve kullanılan görsel-dilsel teknikler belirlenir."
q, t = yapici(K, ILKE, "medya metinleri", D, V)
om = lambda z, v, g, tam, kis, tur="resim": M(z, tur, R + D[v].strip(), g, tam, kis, "Yanıt yok.", **W(v))
S = []
S.append(q("K", ["kartlar"], "V01", "", "<b>Görseldeki kartlardan hangisi \"ikna etme\" amacını temsil eder?</b>",
  ["Yıldızlı ürün kutusu", "Ebru sanatı", "Hava durumu simgeleri", "Konfeti ve gülen yüz"], "Reklam.",
  {"B": "Kültür.", "C": "Bilgi.", "D": "Eğlence."}, "K1 kart amaç"))
S.append(q("O", ["gönderi"], "V02", "\"Ninemin elinden çıkan bu kilim, yüzyıllardır süren dokuma geleneğimizin bir parçası. Motiflerin her biri bir dilek taşıyor.\"", "<b>Bu sosyal medya gönderisinin temel amacı hangisidir?</b>",
  ["Kültür aktarma", "İkna etme", "Olay yorumlama", "Eğlendirme"], "Gelenek.",
  {"B": "Satış yok.", "C": "Olay yok.", "D": "Değil."}, "K2 kültür aktarma"))
S.append(q("Z", ["iki sayfa"], "V03", "", "<b>Görseldeki iki sayfa amaç bakımından nasıl ayrılır?</b>",
  ["Birinci sayfa olayı bildirerek bilgilendirir, ikinci sayfa aynı olayı yorumlar.", "İki sayfa da eğlendirme amaçlıdır.", "Birinci sayfa reklam, ikinci sayfa haberdir.", "İki sayfa da kültür aktarır."], "Haber/yorum.",
  {"B": "Değil.", "C": "Değil.", "D": "Değil."}, "K3 haber-yorum"))
S.append(q("K", ["sütun"], "V04", "", "<b>Grafiğe göre aşağıdakilerden hangisi <u>söylenemez</u>?</b>",
  ["Grafikteki toplam sürenin yarısından fazlası eğlendirmeye ayrılmıştır.", "En az süre olay yorumlamaya ayrılmıştır.", "Bilgilendirme, reklamdan daha uzun süre yer almaktadır.", "Grafikteki sürelerin toplamı 24 saattir."], "9/24.",
  {"B": "2.", "C": "6>4.", "D": "24."}, "K4 grafik olumsuz", tur="grafikli"))
S.append(q("O", ["bilgi grafiği"], "V05", "", "<b>Görseldeki afişin amacı ve kullandığı teknik hangisidir?</b>",
  ["Bilgilendirme; su tüketimini simgeler ve çubuklarla görselleştirme", "Eğlendirme; komik karakterler", "Olay yorumlama; karşıt görüşler", "Kültür aktarma; geleneksel motifler"], "İnfografik.",
  {"B": "Değil.", "C": "Değil.", "D": "Değil."}, "K5 infografik"))
S.append(q("Z", ["çizgi film"], "V06", "", "<b>Emre'nin izlediği medya metninin temel amacı hangisidir?</b>",
  ["Eğlendirme", "İkna etme", "Olay yorumlama", "Bilgilendirme"], "Gülme.",
  {"B": "Değil.", "C": "Değil.", "D": "Değil."}, "K6 eğlendirme"))
S.append(q("K", ["pasta"], "V07", "", "<b>Grafiğe göre çocuk dergisiyle ilgili hangisi doğrudur?</b>",
  ["Derginin en çok sayfası bilgilendirmeye ayrılmış, kültür aktarma ile reklam eşit yer almıştır.", "Derginin yarısından fazlası reklamdır.", "Eğlendirme en az yer alan amaçtır.", "Dergide kültür aktarmaya hiç yer verilmemiştir."], "%40; 15=15.",
  {"B": "%15.", "C": "%30.", "D": "%15."}, "K7 pasta", tur="grafikli"))
S.append(q("O", ["reklam"], "V08", "\"Bu matarayla her koşu bir zafer! Sen de şampiyonlar gibi hisset!\"", "<b>Bu reklam metninde ikna için kullanılan teknik hangisidir?</b>",
  ["Ürünü başarı ve mutluluk duygusuyla ilişkilendirme", "Bilimsel verilerle kanıtlama", "Ürünün fiyatını karşılaştırma", "Karşıt görüşü çürütme"], "Duygu.",
  {"B": "Veri yok.", "C": "Yok.", "D": "Yok."}, "K8 ikna tekniği"))
S.append(q("Z", ["belgesel"], "V09", "\"Belgeselde davul-zurna eşliğinde oynanan halaylar ve kilim motiflerinin anlamları anlatılıyordu.\"\n\nI. Belgesel kültür aktarma amacı taşır.\nII. Belgesel izleyiciyi bir ürün almaya yönlendirir.\nIII. Belgesel gelenekleri yeni kuşaklara tanıtır.", "<b>Yargılardan hangileri doğrudur?</b>",
  ["I ve III", "Yalnız I", "I ve II", "II ve III"], "II yanlış.",
  {"B": "III de.", "C": "II yanlış.", "D": "II yanlış."}, "K9 öncüllü belgesel"))
S.append(q("K", ["gruplu"], "V11", "", "<b>Grafiğe göre etkinlikten sonra doğru belirleme oranında en büyük artış hangi amaçlarda olmuştur?</b>",
  ["İkna, olay yorumlama ve kültür aktarma (30'ar puan)", "Bilgilendirme (10 puan)", "Eğlendirme (7 puan)", "Bilgilendirme ve eğlendirme (30'ar puan)"], "+30.",
  {"B": "Az.", "C": "Az.", "D": "Yanlış."}, "K10 gruplu artış", tur="grafikli"))
S.append(q("O", ["haber sitesi"], "V12", "", "<b>Haber sitesi sayfasındaki iki bölüm amaç bakımından nasıl ayrılır?</b>",
  ["Ortadaki haber bilgilendirir, sağdaki yıldızlı kutu ürün satmaya yönelik ikna amaçlıdır.", "İki bölüm de eğlendirme amaçlıdır.", "İki bölüm de kültür aktarır.", "Sağdaki kutu, haberin yorumudur."], "Haber/reklam.",
  {"B": "Değil.", "C": "Değil.", "D": "Reklam."}, "K11 sayfada iki amaç"))
S.append(q("Z", ["çizgi"], "V14", "", "<b>Grafiğe göre olaydan sonraki ziyaretçi sayısıyla ilgili hangisi doğrudur?</b>",
  ["Olay günü en yüksek düzeye çıkmış, sonraki günlerde giderek azalmıştır.", "Olaydan sonra sürekli artmıştır.", "Olay günü ziyaretçi azalmıştır.", "4. gün olay gününden fazladır."], "260→70.",
  {"B": "Ters.", "C": "Ters.", "D": "70<260."}, "K12 çizgi eğilim", tur="grafikli"))
S.append(q("K", ["ünlü"], "V15", "", "<b>Reklamda ünlü bir sporcunun kullanılmasının amacı hangisidir?</b>",
  ["İzleyicinin sporcuya duyduğu hayranlığı ürüne aktararak onu satın almaya ikna etmek", "Sporcunun maç sonuçlarını bildirmek", "Futbolun tarihini anlatmak", "İzleyiciyi meyve suyundan uzaklaştırmak"], "Ünlü etkisi.",
  {"B": "Değil.", "C": "Değil.", "D": "Ters."}, "K13 ünlü tekniği"))
S.append(t("O", ["hava durumu"], "\"Yarın İstanbul'da hava parçalı bulutlu, sıcaklık 12-18 derece arasında olacak.\"\n\n<b>Bu medya metninin amacı hangisidir?</b>",
  ["Bilgilendirme", "İkna etme", "Eğlendirme", "Olay yorumlama"], "Nesnel bilgi.",
  {"B": "Değil.", "C": "Değil.", "D": "Değil."}, "K14 bilgilendirme"))
S.append(t("Z", ["yorum"], "\"Dünkü maçta hakemin verdiği penaltı kararı bence yanlıştı; takımımız bu kararla haksız yere puan kaybetti.\"\n\n<b>Bu metnin amacı hangisidir?</b>",
  ["Olay yorumlama", "Kültür aktarma", "Bilgilendirme", "Eğlendirme"], "Bence.",
  {"B": "Değil.", "C": "Öznel.", "D": "Değil."}, "K15 olay yorumlama"))
S.append(t("K", ["olumsuz"], "<b>Reklam metinlerinde aşağıdaki tekniklerden hangisinin kullanılması <u>beklenmez</u>?</b>",
  ["Ürünün olumsuz yönlerini ayrıntılı biçimde sıralamak", "Dikkat çekici slogan kullanmak", "Ünlü kişilerden yararlanmak", "Renkli ve canlı görseller kullanmak"], "Ters amaç.",
  {"B": "Beklenir.", "C": "Beklenir.", "D": "Beklenir."}, "K16 olumsuz reklam"))
S.append(t("O", ["eleştirel"], "\"'Bu şampuanı kullananların %99'u saçlarının güçlendiğini söyledi!' (Ankete 100 kişi katılmıştır.)\"\n\n<b>Bu reklamı eleştirel okuyan biri hangi soruyu sormalıdır?</b>",
  ["Anket kimlerle, nasıl yapıldı ve sonuç bilimsel olarak güvenilir mi?", "Şampuanın rengi nedir?", "Reklamdaki müzik hoş mu?", "Reklam kaç saniye sürüyor?"], "Kaynak sorgulama.",
  {"B": "İlgisiz.", "C": "İlgisiz.", "D": "İlgisiz."}, "K17 eleştirel medya okuma"))
S.append(t("Z", ["hedef kitle"], "\"Renkli çizgi karakterlerin oyuncaklarla dans ettiği, şarkılı bir reklam.\"\n\n<b>Bu reklamın hedef kitlesi büyük olasılıkla hangisidir?</b>",
  ["Çocuklar", "Emekliler", "İş insanları", "Akademisyenler"], "Çizgi, oyuncak.",
  {"B": "Değil.", "C": "Değil.", "D": "Değil."}, "K18 hedef kitle"))
S.append(t("K", ["eşleme"], "\"(1) Ebru sanatını tanıtan belgesel (2) Bir sınav sonucuna ilişkin köşe yazısı (3) Deprem çantasının içeriğini anlatan kamu spotu (4) Komedi dizisi\"\n\n<b>Numaralı medya metinlerinin amaçları sırasıyla hangisidir?</b>",
  ["kültür aktarma – olay yorumlama – bilgilendirme – eğlendirme", "bilgilendirme – kültür aktarma – olay yorumlama – eğlendirme", "kültür aktarma – bilgilendirme – olay yorumlama – eğlendirme", "eğlendirme – olay yorumlama – bilgilendirme – kültür aktarma"], "Sıra.",
  {"B": "Değil.", "C": "2-3 ters.", "D": "Ters."}, "K19 dörtlü eşleme"))
S.append(t("O", ["uzun şıklı"], "<b>Bir medya metnini analiz eden öğrencinin izlemesi gereken en uygun yol hangisidir?</b>",
  ["Metni kimin, kime ve hangi amaçla hazırladığını belirler; kullanılan görsel, renk, müzik, slogan ve dil tekniklerini inceler; verilen bilgilerin kaynağını ve güvenilirliğini sorgular; metnin kendi düşünce ve davranışları üzerindeki olası etkisini değerlendirir.", "Metindeki her bilgiyi sorgulamadan doğru kabul eder.", "Yalnızca metnin ne kadar eğlenceli olduğuna bakar.", "Metnin yalnızca uzunluğunu ölçer."], "Süreç.",
  {"B": "Eleştirisiz.", "C": "Eksik.", "D": "İlgisiz."}, "K20 analiz yolu"))
O = []
O.append(om("K", "V10", [("a", "Tablonun sütunlarını 'Amaç', 'Örnek medya metni', 'Kullanılan teknik' olarak düşünüp üç satırı doldurunuz.", "Uygun", 9), ("b", "Bir medya metnini eleştirel izlemenin önemini yazınız.", "Uygun", 3)], "a ve b doğru: 12 puan.", "a 9; b 3."))
O.append(om("O", "V13", [("a", "Dedenin dinlediği radyo programının amacını yazınız.", "Kültür aktarma", 6), ("b", "Bu amaca hizmet eden başka bir medya metni örneği veriniz.", "Uygun", 6)], "a ve b doğru: 12 puan.", "a 6; b 6."))
O.append(om("O", "V08", [("a", "Reklam afişinin boş slogan bandına bir slogan yazınız.", "Uygun", 6), ("b", "Afişte kullanılan iki ikna tekniğini belirtiniz.", "Gülümseyen kişi, parlama/yıldız", 6)], "a ve b doğru: 12 puan.", "a 6; b 6."))
O.append(om("Z", "V04", [("a", "En çok ve en az süre ayrılan amaçları yazınız.", "Eğlendirme 9, olay yorumlama 2", 5), ("b", "Kanalın yayın akışını değerlendiren bir görüş yazınız.", "Uygun", 6)], "a ve b doğru: 11 puan.", "a 5; b 6.", tur="grafik"))
O.append(M("Z", "metin", "Son günlerde izlediğiniz ya da gördüğünüz bir reklamı (televizyon, internet, afiş vb.) analiz eden bir yazı yazınız. Yazınızda reklamın amacını, hedef kitlesini, kullandığı en az iki ikna tekniğini belirtiniz ve reklamdaki bilgilerin güvenilirliğini sorgulayınız.",
  [], "Ölçütlerin tamamı: 53 puan.", "Amaç ve hedef kitle (12); iki teknik (16); güvenilirlik sorgusu (15); yazım (10).", "Metin yok.",
  puan=53, beklenen="Reklamın amaç, kitle, teknik ve güvenilirlik analizi.", cevap_mm=140))
bitir(8, K, MET, H, "T8_3_29", "Medya metinleri", S, O, kok)
