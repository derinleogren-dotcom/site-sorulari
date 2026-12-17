"""8 · T.8.4.17 · Yazdıklarını paylaşma."""
import sys; sys.path.insert(0, "/home/user/repo/ortaokul_turkce/_uretim")
from ortak8s import *
K = "T.8.4.17"; MET = "Yazdıklarını paylaşır."; H = "Yazma · yazdıklarını paylaşma"
TARIF = plan(K); kok, SET, V, W = kur(8, K, TARIF, {}); D = betim(K)
ILKE = "Öğrenci yazdıklarını sınıf ve okul panosu, okul dergisi, web sitesi, sosyal medya gibi ortamlarda paylaşır; şiir ve kompozisyon yarışmalarına katılır. Paylaşmadan önce yazım-noktalama ve son okuma kontrolü yapar, alıntıların kaynağını belirtir, kişisel bilgilerini korur. Paylaşım ortamını okur kitlesine göre seçer; gelen geri bildirimleri yapıcı biçimde değerlendirir."
q, t = yapici(K, ILKE, "yazdıklarını paylaşma", D, V)
om = lambda z, v, g, tam, kis, tur="resim": M(z, tur, R + D[v].strip(), g, tam, kis, "Yanıt yok.", **W(v))
S = []
S.append(q("K", ["pano"], "V01", "", "<b>Yazıların köşelerindeki kalp ve yıldız çıkartmaları paylaşım sürecinde neyi gösterir?</b>",
  ["Okurların yazılara verdiği olumlu geri bildirimi", "Yazıların yazım hatalarını", "Yazarların kişisel bilgilerini", "Yazıların kaynakçasını"], "Beğeni.",
  {"B": "Değil.", "C": "Değil.", "D": "Değil."}, "K1 geri bildirim"))
S.append(q("O", ["gönderi"], "V02", "", "<b>Şiirini sosyal medyada paylaşan öğrencinin dikkat etmesi gereken en önemli kural hangisidir?</b>",
  ["Ev adresi, telefon gibi kişisel bilgilerini paylaşmamak", "Şiiri olabildiğince uzun yazmak", "Yorumları hiç okumamak", "Fotoğrafı başkasının hesabından almak"], "Güvenlik.",
  {"B": "Değil.", "C": "Ters.", "D": "Etik."}, "K2 dijital güvenlik"))
S.append(q("Z", ["ödül"], "V03", "", "<b>Görseldeki tören öğrencilerin yazdıklarını hangi yolla paylaştığını gösterir?</b>",
  ["Yarışmaya katılarak", "Günlüğüne yazarak", "Kendine saklayarak", "Taslak olarak bırakarak"], "Kupa.",
  {"B": "Kişisel.", "C": "Ters.", "D": "Ters."}, "K3 yarışma"))
S.append(q("K", ["sütun"], "V04", "", "<b>Grafiğe göre aşağıdakilerden hangisi <u>söylenemez</u>?</b>",
  ["Okul web sitesinde paylaşılan yazı sayısı, okul dergisindekinden fazladır.", "Yazılar en çok sınıf panosunda paylaşılmıştır.", "En az yazı yarışmalara gönderilmiştir.", "Sosyal medyada paylaşılan yazılar, yarışmaya gönderilenlerin iki katıdır."], "8<10.",
  {"B": "24.", "C": "6.", "D": "12=2×6."}, "K4 grafik olumsuz", tur="grafikli"))
S.append(q("O", ["dergi"], "V05", "", "<b>Elif'in tuttuğu dergiye öykü gönderecek bir öğrenci hangi okur kitlesini düşünmelidir?</b>",
  ["Okuldaki öğrenciler, öğretmenler ve veliler", "Yalnızca kendisi", "Yalnızca ailesi", "Hiç kimse"], "Okul dergisi.",
  {"B": "Günlük.", "C": "Dar.", "D": "Ters."}, "K5 okur kitlesi"))
S.append(q("Z", ["pasta"], "V06", "", "<b>Grafiğe göre hangisi doğrudur?</b>",
  ["Sınıf düzeyi yükseldikçe başvurular içindeki pay artmaktadır.", "En çok başvuru 5. sınıflardandır.", "6. ve 7. sınıfların başvuruları eşittir.", "8. sınıflar başvuruların yarısından fazlasını oluşturur."], "15-20-25-40.",
  {"B": "En az.", "C": "20≠25.", "D": "%40."}, "K6 pasta", tur="grafikli"))
S.append(q("K", ["okuma saati"], "V07", "", "<b>Can'ın yaptığı paylaşım için hangisi söylenebilir?</b>",
  ["Yazdığı öyküyü sınıf arkadaşlarına sesli okuyarak paylaşmaktadır.", "Öyküsünü sosyal medyada paylaşmaktadır.", "Öyküsünü yarışmaya göndermektedir.", "Öyküsünü kimseye göstermemektedir."], "Sesli okuma.",
  {"B": "Değil.", "C": "Değil.", "D": "Ters."}, "K7 sözlü paylaşım"))
S.append(q("O", ["e-posta"], "V08", "\"Zeynep, kompozisyonunu yarışma kuruluna e-postayla gönderecektir.\"", "<b>Ekranda konu bandına yazılması en uygun ifade hangisidir?</b>",
  ["Kompozisyon Yarışması Başvurusu – Zeynep Kaya, 8/B", "Merhaba", "Acil!!!", "Dosya"], "Açık konu.",
  {"B": "Belirsiz.", "C": "Uygunsuz.", "D": "Belirsiz."}, "K8 e-posta konusu"))
S.append(q("Z", ["çizgi"], "V09", "", "<b>Grafiğe göre Defne'nin yazısının okunma sayısı için hangisi söylenebilir?</b>",
  ["İlk günlerde hızla artmış, sonraki günlerde artış yavaşlamıştır.", "Her gün aynı miktarda artmıştır.", "Altıncı gün okunma sayısı azalmıştır.", "En büyük artış beşinci gündedir."], "+25,+35… +2.",
  {"B": "Değil.", "C": "102>100.", "D": "+5."}, "K9 çizgi eğilim", tur="grafikli"))
S.append(q("K", ["iki panel"], "V10", "", "<b>İki paneldeki paylaşım ortamlarının ortak özelliği hangisidir?</b>",
  ["Yazıların herkesin görebileceği basılı sergilerle paylaşılması", "Yazıların internet üzerinden paylaşılması", "Yazıların yarışmaya gönderilmesi", "Yazıların sesli okunması"], "Asma, pano.",
  {"B": "Değil.", "C": "Değil.", "D": "Değil."}, "K10 ortam karşılaştırma"))
S.append(q("O", ["kontrol listesi"], "V11", "I. Kalem: yazım ve noktalamayı denetlemek\nII. Kilit: kişisel bilgileri gizlemek\nIII. Göz: yazıyı başkasına yazdırmak", "<b>Kontrol listesindeki simgelerle eşleştirmelerden hangileri doğrudur?</b>",
  ["I ve II", "Yalnız III", "I ve III", "II ve III"], "Göz=son okuma.",
  {"B": "Yanlış.", "C": "III.", "D": "III."}, "K11 öncüllü kontrol"))
S.append(q("Z", ["gruplu"], "V12", "", "<b>Grafiğe göre katılımı bir yılda iki katından fazlasına çıkan yarışma türü hangisidir?</b>",
  ["Hikâye (6'dan 14'e)", "Şiir (12'den 20'ye)", "Kompozisyon (15'ten 18'e)", "Deneme (3'ten 5'e)"], "+8 ve +8; oran.",
  {"B": "+8, oran düşük.", "C": "+3.", "D": "+2."}, "K12 gruplu artış", tur="grafikli"))
S.append(q("K", ["ev"], "V13", "", "<b>Ali'nin yazısını dedesi ve ninesiyle paylaşmasının ona en önemli katkısı hangisi olabilir?</b>",
  ["Yazısına farklı kuşaklardan geri bildirim alarak kendini geliştirmesi", "Yazısının otomatik olarak düzelmesi", "Yarışmayı kazanması", "Tabletin şarjının dolması"], "Geri bildirim.",
  {"B": "Değil.", "C": "Değil.", "D": "İlgisiz."}, "K13 aile paylaşımı"))
S.append(t("O", ["eleştiri"], "\"Arkadaşı, Elif'in panoya astığı şiirde iki yazım yanlışı olduğunu söyledi.\"\n\n<b>Elif'in bu geri bildirime göstermesi gereken en uygun tutum hangisidir?</b>",
  ["Teşekkür edip yanlışları düzelterek şiirini yeniden asmak", "Arkadaşına küsmek", "Şiiri panodan kaldırıp bir daha yazmamak", "Yanlışları görmezden gelmek"], "Yapıcı.",
  {"B": "Olumsuz.", "C": "Olumsuz.", "D": "Olumsuz."}, "K14 geri bildirime tutum"))
S.append(t("Z", ["alıntı"], "<b>Okul blogunda paylaşılacak bir yazıda başka bir yazarın şiirinden dize kullanılacaksa ne yapılmalıdır?</b>",
  ["Dize tırnak içinde verilip şairin adı belirtilmelidir.", "Dize kendi sözü gibi yazılmalıdır.", "Dizenin sözcükleri değiştirilip kaynak gizlenmelidir.", "Dize hiç kullanılmamalıdır."], "Kaynak.",
  {"B": "İntihal.", "C": "İntihal.", "D": "Aşırı."}, "K15 alıntı kuralı"))
S.append(t("K", ["olumsuz"], "<b>Yazdıklarını paylaşırken aşağıdakilerden hangisi <u>yapılmamalıdır</u>?</b>",
  ["Son okumayı yapmadan, yanlışlarla dolu taslağı yayımlamak", "Yazıyı okur kitlesine uygun ortamda paylaşmak", "Yarışma koşullarını okumak", "Kişisel bilgileri korumak"], "Kontrol.",
  {"B": "Yapılır.", "C": "Yapılır.", "D": "Yapılır."}, "K16 olumsuz"))
S.append(t("O", ["yarışma koşulu"], "\"Şiir yarışması: Şiirler en fazla 20 dize olmalı, daha önce yayımlanmamış olmalı ve 1 Nisan'a kadar postayla gönderilmelidir.\"\n\n<b>Hangi öğrencinin başvurusu kabul edilir?</b>",
  ["16 dizelik yeni şiirini 25 Mart'ta postayla gönderen Emre", "30 dizelik şiirini 20 Mart'ta gönderen Ali", "Dergide yayımlanmış şiirini gönderen Defne", "Şiirini 5 Nisan'da gönderen Can"], "Üç koşul.",
  {"B": "Dize.", "C": "Yayımlanmış.", "D": "Geç."}, "K17 yarışma koşulları"))
S.append(t("Z", ["ortam seçimi"], "<b>Mahallenin kütüphanesi için düzenlenen bağış kampanyasını duyuran bir yazı en çok kişiye ulaşmak için nerede paylaşılmalıdır?</b>",
  ["Okulun web sitesi ve mahalle duyuru panosunda", "Kişisel günlükte", "Sınıf defterinin arkasında", "Kilitli bir dosyada"], "Geniş kitle.",
  {"B": "Kişisel.", "C": "Dar.", "D": "Kapalı."}, "K18 ortam seçimi"))
S.append(t("K", ["katkı"], "<b>Öğrencilerin yazdıklarını paylaşmalarının en önemli yararı hangisidir?</b>",
  ["Yazma isteklerinin artması ve aldıkları geri bildirimle kendilerini geliştirmeleri", "Yazım kurallarını öğrenmelerine gerek kalmaması", "Daha az yazmaları", "Ödevlerinin azalması"], "Motivasyon.",
  {"B": "Ters.", "C": "Ters.", "D": "İlgisiz."}, "K19 yarar"))
S.append(t("O", ["uzun şıklı"], "<b>Yazdıklarını bilinçli biçimde paylaşan bir öğrencinin tutumu hangisidir?</b>",
  ["Yazısını son kez okuyup yazım ve noktalamasını denetler; alıntılarının kaynağını belirtir, kişisel bilgilerini korur; okur kitlesine uygun ortamı (pano, dergi, web sitesi, yarışma) seçer, varsa koşullara uyar ve gelen geri bildirimleri yapıcı biçimde değerlendirerek yazısını geliştirir.", "Yazısını kontrol etmeden her ortamda paylaşır.", "Beğenilmeyeceği korkusuyla hiç paylaşmaz.", "Başkalarının yazılarını kendi adıyla paylaşır."], "Bilinçli.",
  {"B": "Özensiz.", "C": "Çekingen.", "D": "İntihal."}, "K20 paylaşım süreci"))
O = []
O.append(om("K", "V15", [("a", "Tablodaki dört simgeye karşılık gelen paylaşım ortamlarını yazınız.", "Pano, sosyal medya, yarışma, dergi", 4), ("b", "Bunlardan ikisinin okur kitlesini açıklayınız.", "Uygun", 8)], "a ve b doğru: 12 puan.", "a 4; b 8."))
O.append(om("O", "V14", [("a", "Emre'nin yarışma zarfına koyması gereken iki belgeyi yazınız.", "Şiir/yazı, başvuru formu vb.", 6), ("b", "Göndermeden önce kontrol etmesi gereken iki koşulu yazınız.", "Süre, uzunluk vb.", 6)], "a ve b doğru: 12 puan.", "a 6; b 6."))
O.append(om("O", "V11", [("a", "Kontrol listesindeki dört maddeyi kendi cümlelerinizle yazınız.", "Yazım, kişisel bilgi, kaynak, son okuma", 8), ("b", "Kilit simgeli maddenin neden önemli olduğunu açıklayınız.", "Güvenlik", 4)], "a ve b doğru: 12 puan.", "a 8; b 4."))
O.append(om("Z", "V04", [("a", "En çok ve en az kullanılan paylaşım ortamlarını sayılarıyla yazınız.", "Pano 24, yarışma 6", 5), ("b", "Yarışmalara katılımı artırmak için bir öneri yazınız.", "Uygun", 6)], "a ve b doğru: 11 puan.", "a 5; b 6.", tur="grafik"))
O.append(M("Z", "metin", "Okul dergisinde yayımlanmak üzere \"Okulumdaki en güzel köşe\" konulu kısa bir yazı yazınız. Yazınızın altına, paylaşmadan önce yaptığınız üç kontrolü ve yazınızı paylaşmak için seçtiğiniz ikinci bir ortamı gerekçesiyle belirtiniz.",
  [], "Ölçütlerin tamamı: 53 puan.", "Yazı (25); üç kontrol (12); ortam ve gerekçe (8); yazım (8).", "Metin yok.",
  puan=53, beklenen="Yazı, kontrol listesi ve ortam gerekçesi.", cevap_mm=140))
bitir(8, K, MET, H, "T8_4_17", "Yazdıklarını paylaşma", S, O, kok)
