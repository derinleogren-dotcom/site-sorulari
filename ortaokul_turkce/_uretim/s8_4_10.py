"""8 · T.8.4.10 · Yabancı sözcüklerin Türkçesi."""
import sys; sys.path.insert(0, "/home/user/repo/ortaokul_turkce/_uretim")
from ortak8s import *
K = "T.8.4.10"; MET = "Yazdıklarında yabancı dillerden alınmış, dilimize henüz yerleşmemiş kelimelerin Türkçelerini kullanır."; H = "Yazma · yabancı sözcüklerin Türkçesi"
TARIF = plan(K); kok, SET, V, W = kur(8, K, TARIF, {}); D = betim(K)
ILKE = "Dilimize henüz yerleşmemiş yabancı sözcükler yerine Türk Dil Kurumunun önerdiği Türkçe karşılıklar kullanılır: e-mail → e-posta, online → çevrim içi, selfie → öz çekim, event → etkinlik, şarj → dolum, mouse → fare, password → parola, notification → bildirim, sale/indirim, shop/mağaza, coiffeur/kuaför (yerleşmiş). Yerleşmiş alıntılar (kitap, radyo gibi) kullanılabilir; özenti amaçlı yabancı sözcük kullanılmaz."
q, t = yapici(K, ILKE, "yabancı sözcüklerin Türkçesi", D, V)
om = lambda z, v, g, tam, kis, tur="resim": M(z, tur, R + D[v].strip(), g, tam, kis, "Yanıt yok.", **W(v))
S = []
S.append(q("K", ["kantin"], "V01", "\"Ali'nin baktığı tabelada 'Fast Food Menü' yazıyordu.\"", "<b>Tabeladaki yabancı ifadenin Türkçe karşılığı hangisidir?</b>",
  ["Hazır yemek", "Pahalı yemek", "Ev yemeği", "Tatlı menüsü"], "TDK: hazır yemek.",
  {"B": "Değil.", "C": "Değil.", "D": "Değil."}, "K1 tabela karşılığı"))
S.append(q("O", ["şarj"], "V02", "\"Telefonumun şarjı bitmek üzere.\"", "<b>Görseldeki durumu anlatan bu cümlede yabancı sözcüğün Türkçesi kullanılırsa cümle nasıl olur?</b>",
  ["Telefonumun dolumu bitmek üzere.", "Telefonumun charge'ı bitmek üzere.", "Telefonumun power'ı bitmek üzere.", "Telefonumun kablosu bitmek üzere."], "Şarj→dolum.",
  {"B": "Yabancı.", "C": "Yabancı.", "D": "Anlam."}, "K2 cümlede karşılık"))
S.append(q("Z", ["yatay sütun"], "V03", "", "<b>Grafiğe göre aşağıdakilerden hangisi <u>söylenemez</u>?</b>",
  ["Öğrencilerin çoğu \"öz çekim\" sözcüğünü \"selfie\" yerine kullanmaktadır.", "Türkçesi en çok kullanılan sözcük \"etkinlik\"tir.", "\"Dolum\" sözcüğü en az kullanılan Türkçe karşılıktır.", "\"E-posta\", \"çevrim içi\"den daha çok kullanılmaktadır."], "%21.",
  {"B": "85.", "C": "9.", "D": "72>48."}, "K3 grafik olumsuz", tur="grafikli"))
S.append(q("K", ["vitrin"], "V04", "\"Vitrinde 'SALE %50' yazıyordu, kapının üstünde de 'Butik Moda Shop' tabelası vardı.\"", "<b>Bu yabancı ifadelerin Türkçeleştirilmiş en uygun biçimi hangisidir?</b>",
  ["İndirim %50 – Moda Mağazası", "Sale %50 – Moda Shop", "Satış %50 – Butik Shop", "İndirim %50 – Fashion Mağaza"], "İkisi de Türkçe.",
  {"B": "İkisi yabancı.", "C": "Shop.", "D": "Fashion."}, "K4 vitrin dönüştürme"))
S.append(q("O", ["menü"], "V05", "I. Cheesecake → peynirli pasta\nII. Coffee → kahve\nIII. Brownie → çikolatalı kek\nIV. Latte → sütlü kahve", "<b>Kafe menüsüne yazılacak bu eşleştirmelerden hangileri doğrudur?</b>",
  ["I, II, III ve IV", "Yalnız II", "I ve III", "II ve IV"], "Hepsi.",
  {"B": "Eksik.", "C": "Eksik.", "D": "Eksik."}, "K5 öncüllü menü"))
S.append(q("Z", ["e-posta"], "V06", "", "<b>Görseldeki ekranda kullanılacak Türkçe sözcüklerden hangisi \"attachment\" karşılığıdır?</b>",
  ["Ek", "Konu", "Gönderen", "Gönder"], "Ekli dosya.",
  {"B": "Subject.", "C": "From.", "D": "Send."}, "K6 arayüz sözcüğü"))
S.append(q("K", ["gönderi"], "V07", "", "<b>Kitap fuarı gönderisinin açıklamasına en uygun cümle hangisidir?</b>",
  ["Bugün kitap fuarında harika bir etkinliğe katıldık, öz çekimlerimizi paylaştık.", "Bugün kitap fuarında harika bir event'e katıldık, selfie'lerimizi paylaştık.", "Bugün kitap fuarında harika bir organizasyona katıldık, selfie'lerimizi share ettik.", "Bugün book fair'de harika vakit geçirdik."], "Türkçe.",
  {"B": "Yabancı.", "C": "Yabancı.", "D": "Yabancı."}, "K7 gönderi açıklaması"))
S.append(q("O", ["duyuru"], "V08", "\"Okul koşusu için ............ yapılacaktır. Katılım için lütfen formu doldurunuz.\"", "<b>Afişteki boşluğa \"registration\" sözcüğünün Türkçesi olarak hangisi yazılmalıdır?</b>",
  ["kayıt", "check-in", "start", "workshop"], "Kayıt.",
  {"B": "Yabancı.", "C": "Yabancı.", "D": "Yabancı."}, "K8 duyuru karşılığı"))
S.append(q("Z", ["kulaklık"], "V09", "Kablosuz – wireless\nGürültü engelleme – noise cancelling\nPil ömrü – charging time\nDokunmatik denetim – touch control", "<b>Can'ın incelediği kutudaki özellikler Türkçe yazılacaksa bu eşleştirmelerden hangisi <u>yanlıştır</u>?</b>",
  ["Pil ömrü – charging time", "Kablosuz – wireless", "Gürültü engelleme – noise cancelling", "Dokunmatik denetim – touch control"], "Charging time = dolum süresi.",
  {"B": "Doğru.", "C": "Doğru.", "D": "Doğru."}, "K9 yanlış eşleme"))
S.append(q("K", ["ödev"], "V10", "\"Hafta sonu ailemle piknik yaptık. Akşam online bir film izledik; sonra herkes mood'unu anlattı. Bu güzel weekend'i unutmayacağım.\"", "<b>Öğretmenin Elif'in kâğıdında daire içine alacağı üç sözcük hangileridir?</b>",
  ["online, mood, weekend", "piknik, film, online", "piknik, mood, weekend", "film, weekend, online"], "Yerleşmemiş üçü.",
  {"B": "Piknik yerleşmiş.", "C": "Piknik.", "D": "Film yerleşmiş."}, "K10 yerleşmiş-yerleşmemiş"))
S.append(q("O", ["tabelalar"], "V11", "", "<b>Dambıl simgeli dükkânın tabelasına \"Fitness Center\" yerine yazılması gereken ifade hangisidir?</b>",
  ["Spor Salonu", "Kuaför", "Kafe", "Market"], "Dambıl.",
  {"B": "Makas.", "C": "Fincan.", "D": "Sepet."}, "K11 simge-tabela"))
S.append(q("Z", ["bildirim"], "V12", "", "<b>Kilit ekranındaki kartların üst bandına \"Notifications\" yerine yazılması gereken sözcük hangisidir?</b>",
  ["Bildirimler", "Uyarılar ve alarmlar", "Mesaj kutusu", "Ayarlar"], "TDK.",
  {"B": "Değil.", "C": "Değil.", "D": "Değil."}, "K12 arayüz bildirim"))
S.append(q("K", ["ilan"], "V13", "", "<b>Kitap simgeli kurs ilanına en uygun başlık hangisidir?</b>",
  ["Yaz Okulu: Çevrim İçi Kodlama Kursu", "Summer School: Online Coding Kursu", "Yaz Okulu: Online Coding", "Workshop: Kodlama Eğitimi"], "Türkçe.",
  {"B": "Yabancı.", "C": "Yabancı.", "D": "Workshop."}, "K13 ilan başlığı"))
S.append(t("O", ["eşleme"], "<b>Hangi eşleştirme <u>yanlıştır</u>?</b>",
  ["password – kullanıcı adı", "mouse – fare", "e-mail – e-posta", "online – çevrim içi"], "Parola.",
  {"B": "Doğru.", "C": "Doğru.", "D": "Doğru."}, "K14 olumsuz eşleme"))
S.append(t("Z", ["cümle"], "<b>Hangi cümlede dilimize yerleşmemiş yabancı bir sözcük kullanılmıştır?</b>",
  ["Toplantıdan sonra sana feedback veririm.", "Radyoda güzel bir şarkı çalıyordu.", "Kütüphaneden iki kitap aldım.", "Televizyonda belgesel izledik."], "Geri bildirim.",
  {"B": "Yerleşmiş.", "C": "Yerleşmiş.", "D": "Yerleşmiş."}, "K15 yerleşmemiş tespit"))
S.append(t("K", ["olumsuz"], "<b>Yazılarda yabancı sözcük kullanımıyla ilgili aşağıdakilerden hangisi <u>yapılmamalıdır</u>?</b>",
  ["Türkçesi bulunan sözcükler yerine özenti amacıyla yabancı sözcükler kullanmak", "Türkçe karşılığı bilinmeyen sözcük için sözlüğe bakmak", "Yerleşmiş alıntı sözcükleri kullanmak", "TDK'nin önerdiği karşılıkları tercih etmek"], "Özenti.",
  {"B": "Yapılır.", "C": "Yapılır.", "D": "Yapılır."}, "K16 olumsuz"))
S.append(t("O", ["paragraf"], "\"Yarın okulda bir ............ düzenlenecek. Katılmak isteyenler ............ adresine yazabilir. Etkinlik ............ olarak da izlenebilecek.\"\n\n<b>Bu metindeki boşluklara sırasıyla hangi Türkçe sözcükler gelmelidir?</b>",
  ["söyleşi – e-posta – çevrim içi", "talk show – e-mail – online", "söyleşi – mail – online", "panel – e-mail – çevrim içi"], "Hepsi Türkçe.",
  {"B": "Yabancı.", "C": "Yabancı.", "D": "E-mail."}, "K17 boşluk doldurma"))
S.append(t("Z", ["davetiye"], "\"Mezuniyet ............ davetlisiniz. Dress code: resmî.\"\n\n<b>Davetiyedeki \"dress code\" ifadesinin Türkçesi hangisidir?</b>",
  ["kılık kıyafet kuralı", "giriş kartı", "oturma düzeni", "karşılama"], "TDK.",
  {"B": "Değil.", "C": "Değil.", "D": "Değil."}, "K18 davetiye ifadesi"))
S.append(t("K", ["neden"], "<b>Yabancı sözcükler yerine Türkçe karşılıklarını kullanmanın en önemli gerekçesi hangisidir?</b>",
  ["Dilimizi korumak ve anlatımın herkesçe anlaşılmasını sağlamak", "Yazıyı uzatmak", "Yabancı dil öğrenmeyi engellemek", "Yazıya resmî bir hava katmak"], "Dil bilinci.",
  {"B": "Değil.", "C": "Değil.", "D": "Değil."}, "K19 gerekçe"))
S.append(t("O", ["uzun şıklı"], "<b>Yazılarında Türkçe karşılıkları kullanmaya özen gösteren bir öğrencinin tutumu hangisidir?</b>",
  ["Yazdığı metni gözden geçirerek dilimize yerleşmemiş yabancı sözcükleri belirler, TDK sözlüğünden ya da Yabancı Kelimelere Karşılıklar kılavuzundan Türkçelerini bulur, anlamı bozmadan yerine koyar; yerleşmiş alıntıları ise gereksiz yere değiştirmez.", "Bütün alıntı sözcükleri metinden atar.", "Yabancı sözcükleri daha etkileyici bulduğu için tercih eder.", "Karşılık bulamadığı sözcükleri uydurur."], "Bilinçli.",
  {"B": "Aşırı.", "C": "Özenti.", "D": "Uydurma."}, "K20 süreç"))
O = []
O.append(om("K", "V14", [("a", "Park tabelası ve kural panosu için \"Bike Park\" ve \"No Dogs\" ifadelerinin Türkçelerini yazınız.", "Bisiklet parkı, köpek girmez", 6), ("b", "Paneldeki kurallardan ikisini Türkçe cümlelerle yazınız.", "Uygun", 6)], "a ve b doğru: 12 puan.", "a 6; b 6."))
O.append(om("O", "V15", [("a", "Davetiyenin dört satırını Türkçe sözcüklerle doldurunuz.", "Uygun", 8), ("b", "\"Save the date\" ifadesinin Türkçe karşılığını yazınız.", "Tarihi not edin / ayırın", 4)], "a ve b doğru: 12 puan.", "a 8; b 4."))
O.append(om("O", "V06", [("a", "Görseldeki e-posta ekranında gönderen, konu, ek ve gönder alanlarının adlarını Türkçe yazınız.", "Gönderen, konu, ek, gönder", 4), ("b", "Öğretmeninize yabancı sözcük kullanmadan kısa bir e-posta yazınız.", "Uygun", 8)], "a ve b doğru: 12 puan.", "a 4; b 8."))
O.append(om("Z", "V03", [("a", "Türkçesi en çok ve en az kullanılan sözcükleri oranlarıyla yazınız.", "Etkinlik 85, dolum 9", 5), ("b", "\"Dolum\" sözcüğünün az kullanılmasının nedenine ilişkin görüşünüzü yazınız.", "Şarj yerleşmiş, alışkanlık", 6)], "a ve b doğru: 11 puan.", "a 5; b 6.", tur="grafik"))
O.append(M("Z", "metin", "Okul gazetesi için \"Teknoloji ve günlük hayat\" konulu bir yazı yazınız. Yazınızda e-posta, çevrim içi, bildirim, parola ve öz çekim sözcüklerini kullanınız; hiçbir yerde dilimize yerleşmemiş yabancı sözcük kullanmayınız.",
  [], "Ölçütlerin tamamı: 53 puan.", "Beş sözcüğün yerinde kullanımı (20); yabancı sözcük kullanmama (12); konu bütünlüğü (9); yazım ve akıcılık (12).", "Metin yok.",
  puan=53, beklenen="Türkçe karşılıklarla yazılmış gazete yazısı.", cevap_mm=140))
bitir(8, K, MET, H, "T8_4_10", "Yabancı sözcüklerin Türkçesi", S, O, kok)
