"""8 · T.8.3.31 · Kaynakların güvenilirliğini sorgulama."""
import sys; sys.path.insert(0, "/home/user/repo/ortaokul_turkce/_uretim")
from ortak8s import *
K = "T.8.3.31"; MET = "Bilgi kaynaklarının güvenilirliğini sorgular."; H = "2. Tema · kaynakların güvenilirliği"
TARIF = plan(K); kok, SET, V, W = kur(8, K, TARIF, {}); D = betim(K)
ILKE = "Bir kaynağın güvenilirliği şu sorularla sorgulanır: Yazar/kurum kim ve konusunda uzman mı? Bilgi güncel mi? Kaynak gösterilmiş mi? Başka güvenilir kaynaklarla örtüşüyor mu? Amaç bilgilendirmek mi, satmak ya da yönlendirmek mi? Resmî kurum ve akademik siteler genellikle daha güvenilirdir; kaynaksız sosyal medya paylaşımları ve zincir mesajlar doğrulanmadan paylaşılmamalıdır."
q, t = yapici(K, ILKE, "kaynakların güvenilirliği", D, V)
om = lambda z, v, g, tam, kis, tur="resim": M(z, tur, R + D[v].strip(), g, tam, kis, "Yanıt yok.", **W(v))
S = []
S.append(q("K", ["üç site"], "V01", "", "<b>Görseldeki üç siteden hangisinin bilgileri, yazar ve kaynak bakımından en dikkatli biçimde sorgulanmalıdır?</b>",
  ["Kişisel blog", "Üniversite sitesi", "Resmî kurum sitesi", "Üçü de eşit sorgulanmayı gerektirmez"], "Denetimsiz.",
  {"B": "Akademik.", "C": "Resmî.", "D": "Yanlış."}, "K1 site sorgulama"))
S.append(q("O", ["şüpheli"], "V02", "\"ACİL! Yarın bütün okullar tatil edilecekmiş, herkese iletin!!!\"", "<b>Emre'nin bu mesaj karşısında yapması gereken en doğru davranış hangisidir?</b>",
  ["Mesajı paylaşmadan önce resmî kurumların açıklamalarından doğrulamak", "Mesajı hemen bütün arkadaşlarına iletmek", "Mesajdaki ünlem sayısına bakarak doğru kabul etmek", "Ertesi gün okula gitmemek"], "Doğrula.",
  {"B": "Yanlış.", "C": "Yanlış.", "D": "Yanlış."}, "K2 zincir mesaj"))
S.append(q("Z", ["yatay"], "V03", "", "<b>Grafiğe göre aşağıdakilerden hangisi <u>söylenemez</u>?</b>",
  ["Öğrenciler kişisel bloglara haber sitelerinden daha çok güvenmektedir.", "En çok güvenilen kaynak resmî kurum sitesidir.", "Sosyal medya paylaşımları en az güvenilen kaynaktır.", "Basılı ansiklopediye verilen güven, haber sitesinden yüksektir."], "2,3<3,4.",
  {"B": "4,6.", "C": "1,8.", "D": "4,2>3,4."}, "K3 grafik olumsuz", tur="grafikli"))
S.append(q("K", ["adımlar"], "V04", "", "<b>Görseldeki takvim kartı, bir kaynağın hangi yönden sorgulanmasını temsil eder?</b>",
  ["Bilginin güncel olup olmadığı", "Yazarın kim olduğu", "Kaynak gösterilip gösterilmediği", "Başka kaynaklarla karşılaştırma"], "Ne zaman.",
  {"B": "Silüet.", "C": "Kitaplar.", "D": "Terazi."}, "K4 sorgulama ölçütü"))
S.append(q("O", ["iki sayfa"], "V05", "", "<b>İki sayfa karşılaştırıldığında ikinci sayfanın daha güvenilir olduğunu gösteren özellik hangisidir?</b>",
  ["Kaynakçasının bulunması ve akademik bir kuruma ait olması", "Daha renkli olması", "Daha çok kalp alması", "Yazar adının olmaması"], "Kaynakça.",
  {"B": "Görünüş.", "C": "Beğeni.", "D": "Ters."}, "K5 güvenilirlik göstergesi"))
S.append(q("Z", ["uçan inek"], "V06", "", "<b>Can'ın bu paylaşımı büyüteçle incelemesi hangi tutumu yansıtır?</b>",
  ["Çok beğeni almış olsa bile inanılması güç bir bilgiyi sorgulamak", "Beğeni sayısı fazla olan her paylaşımı doğru kabul etmek", "Paylaşımı hemen arkadaşlarına iletmek", "Görselin rengini beğenmek"], "Eleştirel.",
  {"B": "Ters.", "C": "Ters.", "D": "İlgisiz."}, "K6 eleştirel tutum"))
S.append(q("K", ["pasta"], "V07", "", "<b>Grafiğe göre aşağıdaki yorumlardan hangisi doğrudur?</b>",
  ["Öğrencilerin yarısı bilgiyi hiç doğrulamadan paylaştığı için yanlış bilgi kolayca yayılabilir.", "Öğrencilerin çoğu her zaman doğrulama yapmaktadır.", "Hiç doğrulamayanlar en az orandadır.", "Bazen doğrulayanlar çoğunluktadır."], "%50.",
  {"B": "%15.", "C": "Ters.", "D": "%35."}, "K7 pasta yorum", tur="grafikli"))
S.append(q("O", ["güncellik"], "V08", "\"Bir öğrenci, akıllı telefonların özelliklerini anlatan 2005 yılına ait bir yazıyı ödevinde kaynak olarak kullandı.\"", "<b>Görselle de ilişkilendirildiğinde bu kaynağın sorunu nedir?</b>",
  ["Hızla değişen bir konuda güncelliğini yitirmiş olması", "Çok yeni olması", "Kaynakçasının çok uzun olması", "Resmî bir kuruma ait olması"], "Eski.",
  {"B": "Ters.", "C": "Değil.", "D": "Değil."}, "K8 güncellik"))
S.append(q("Z", ["karşılaştırma"], "V09", "\"Zeynep, kitapta okuduğu bir bilgiyi bilgisayarda iki farklı güvenilir siteyle karşılaştırdı; üçünde de aynı bilgi yer alıyordu.\"\n\nI. Zeynep bilgiyi birden çok kaynaktan doğrulamıştır.\nII. Bilginin güvenilirliği artmıştır.\nIII. Zeynep'in kitabı hiç açmasına gerek yoktu.", "<b>Yargılardan hangileri doğrudur?</b>",
  ["I ve II", "Yalnız I", "I ve III", "II ve III"], "III yanlış.",
  {"B": "II de.", "C": "III yanlış.", "D": "III yanlış."}, "K9 öncüllü doğrulama"))
S.append(q("K", ["çizgi"], "V10", "", "<b>Grafiğe göre \"Doğrula\" kulübündeki öğrencilerle ilgili hangisi doğrudur?</b>",
  ["Yanlış haberleri tespit etme becerileri haftadan haftaya gelişmiştir.", "Tespit edilen yanlış haber sayısı azalmıştır.", "3. haftada hiç yanlış haber bulunamamıştır.", "1. ve 5. haftada eşit sayıda yanlış haber bulunmuştur."], "2→9.",
  {"B": "Ters.", "C": "5.", "D": "2/9."}, "K10 çizgi gelişim", tur="grafikli"))
S.append(q("O", ["zincir"], "V11", "\"Dede, 'Limonlu su her hastalığı tedavi eder.' diye bir mesaj aldı ve iletmek üzereydi. Defne, mesajın kaynağının belli olmadığını gösterdi.\"", "<b>Defne'nin davranışıyla ilgili hangisi doğrudur?</b>",
  ["Kaynağı belirsiz bir sağlık bilgisinin yayılmasını önlemiştir.", "Dedesini yanlış yönlendirmiştir.", "Mesajı daha çok kişiye iletmiştir.", "Limonlu suyun tedavi ettiğini kanıtlamıştır."], "Önleme.",
  {"B": "Ters.", "C": "Ters.", "D": "Yanlış."}, "K11 zincir mesajı önleme"))
S.append(q("Z", ["uzman"], "V12", "", "<b>İlaçlarla ilgili bilgi edinmek isteyen biri için iki paneldeki kişilerden hangisinin bilgisi daha güvenilirdir ve neden?</b>",
  ["Doktor; konusunda eğitim almış bir uzmandır.", "Satıcı; daha yüksek sesle konuşmaktadır.", "Satıcı; ilaç kutusu göstermektedir.", "İkisi eşittir; ikisi de konuşmaktadır."], "Uzmanlık.",
  {"B": "Ölçüt değil.", "C": "Ölçüt değil.", "D": "Eşit değil."}, "K12 uzmanlık"))
S.append(q("K", ["sütun"], "V13", "", "<b>Grafiğe göre kaynak gösterme bakımından en zayıf site türü ve bunun anlamı hangisidir?</b>",
  ["Kişisel blog; bilgilerinin doğruluğu kontrol edilmeden kabul edilmemelidir.", "Üniversite; hiç güvenilmemelidir.", "Resmî kurum; kaynak göstermez.", "Haber sitesi; her sayfası kaynaklıdır."], "%15.",
  {"B": "95.", "C": "90.", "D": "%50."}, "K13 kaynakça oranı", tur="grafikli"))
S.append(t("O", ["reklam"], "\"'Bu hap sayesinde bir haftada 10 kilo verdim!' diyen bir internet sayfasının altında hapın satın alma bağlantısı bulunuyor.\"\n\n<b>Bu kaynağın güvenilirliğini zayıflatan en önemli unsur hangisidir?</b>",
  ["Amacının bilgi vermekten çok ürün satmak olması", "İnternette yayımlanması", "Türkçe yazılması", "Sayfanın kısa olması"], "Ticari amaç.",
  {"B": "Tek başına değil.", "C": "İlgisiz.", "D": "İlgisiz."}, "K14 amaç sorgulama"))
S.append(t("Z", ["olumsuz"], "<b>Bir bilginin güvenilir olduğunu düşündüren aşağıdaki durumlardan hangisi <u>yanıltıcıdır</u>?</b>",
  ["Bir paylaşımın çok sayıda beğeni ve paylaşım alması", "Bilginin resmî bir kurumun sitesinde yer alması", "Yazarın konusunda uzman olması", "Bilginin birden çok güvenilir kaynakta bulunması"], "Popülerlik.",
  {"B": "Güvenilir.", "C": "Güvenilir.", "D": "Güvenilir."}, "K15 yanıltıcı ölçüt"))
S.append(t("K", ["soru"], "<b>Bir internet sayfasının güvenilirliğini sorgulayan öğrencinin sorması gereken ilk soru hangisi olmalıdır?</b>",
  ["Bu bilgiyi kim, hangi amaçla yazmış?", "Sayfanın arka plan rengi ne?", "Sayfada kaç resim var?", "Sayfa kaç kez beğenilmiş?"], "Yazar/amaç.",
  {"B": "İlgisiz.", "C": "İlgisiz.", "D": "Yanıltıcı."}, "K16 ilk soru"))
S.append(t("O", ["tarih"], "\"Ödevinde 'Türkiye'nin nüfusu 70 milyondur.' bilgisini kullanan öğrenci, kaynağının 2005 yılına ait olduğunu fark etmedi.\"\n\n<b>Öğrencinin bu hatayı önlemek için yapması gereken hangisidir?</b>",
  ["Bilgiyi güncel resmî istatistiklerle karşılaştırmak", "Bilgiyi olduğu gibi kullanmak", "Nüfus bilgisini tahmin etmek", "Bilgiyi bir arkadaşına sormak"], "Güncel kaynak.",
  {"B": "Hata.", "C": "Kaynaksız.", "D": "Uzman değil."}, "K17 güncel veri"))
S.append(t("Z", ["öncüllü"], "\"Bir haber sitesinde: 'Uzmanlar, düzenli uykunun başarıyı artırdığını söylüyor.' Haberde uzmanların adı ve çalıştıkları kurum belirtilmemiş.\"\n\nI. Haber kaynak göstermediği için eksiktir.\nII. Bilgi başka güvenilir kaynaklarla doğrulanmalıdır.\nIII. 'Uzmanlar' sözcüğü bilgiyi kesin olarak doğru kılar.\n\n<b>Yargılardan hangileri doğrudur?</b>",
  ["I ve II", "Yalnız I", "I ve III", "II ve III"], "III yanlış.",
  {"B": "II de.", "C": "III yanlış.", "D": "III yanlış."}, "K18 öncüllü belirsiz uzman"))
S.append(t("K", ["ansiklopedi"], "<b>Basılı ansiklopedilerin genellikle güvenilir kabul edilmesinin nedeni hangisidir?</b>",
  ["Maddelerin uzmanlarca yazılıp yayımlanmadan önce denetlenmesi", "Kalın ve ağır olmaları", "Pahalı olmaları", "Resimli olmaları"], "Denetim.",
  {"B": "İlgisiz.", "C": "İlgisiz.", "D": "İlgisiz."}, "K19 denetim"))
S.append(t("O", ["uzun şıklı"], "<b>Bir bilgi kaynağının güvenilirliğini sorgulayan öğrencinin izlemesi gereken en uygun yol hangisidir?</b>",
  ["Yazarın ya da kurumun kim olduğunu ve uzmanlığını, bilginin ne zaman yayımlandığını, kaynak gösterilip gösterilmediğini ve yayımlanma amacını inceler; bilgiyi en az bir başka güvenilir kaynakla karşılaştırarak doğrular.", "Beğeni sayısı en yüksek olan kaynağı seçer.", "İlk bulduğu bilgiyi sorgulamadan kullanır.", "Yalnızca sitenin görünüşüne göre karar verir."], "Süreç.",
  {"B": "Yanıltıcı.", "C": "Eleştirisiz.", "D": "Yüzeysel."}, "K20 sorgulama yolu"))
O = []
O.append(om("K", "V14", [("a", "Ali'nin kontrol listesine dört güvenilirlik sorusu yazınız.", "Yazar, tarih, kaynak, karşılaştırma", 8), ("b", "Bu listeyi kullanmanın yararını açıklayınız.", "Uygun", 4)], "a ve b doğru: 12 puan.", "a 8; b 4."))
O.append(om("O", "V15", [("a", "Tablonun sütunlarını 'Yazar belli mi?', 'Kaynak var mı?', 'Güncel mi?' olarak düşünüp dört siteyi değerlendiriniz.", "Uygun", 8), ("b", "En güvenilir bulduğunuz siteyi gerekçelendiriniz.", "Uygun", 4)], "a ve b doğru: 12 puan.", "a 8; b 4."))
O.append(om("O", "V06", [("a", "Bu paylaşımın güvenilir olmadığını gösteren iki ipucu yazınız.", "İnanılmaz görsel, kaynak yok", 6), ("b", "Bu paylaşımı doğrulamak için atılacak iki adım yazınız.", "Görsel arama, güvenilir site", 6)], "a ve b doğru: 12 puan.", "a 6; b 6."))
O.append(om("Z", "V07", [("a", "Her zaman ve hiçbir zaman doğrulayanların oranlarını yazınız.", "%15, %50", 5), ("b", "Bu sonuca göre okulda yapılabilecek bir etkinlik öneriniz.", "Doğrulama kulübü vb.", 6)], "a ve b doğru: 11 puan.", "a 5; b 6.", tur="grafik"))
O.append(M("Z", "metin", "\"Her gün bir bardak kola içmek kemikleri güçlendirir!\" başlıklı, kaynağı belirsiz bir sosyal medya paylaşımı gördüğünüzü düşününüz. Bu bilginin güvenilirliğini nasıl sorgulayacağınızı adım adım anlatan bir yazı yazınız. Yazınızda en az dört sorgulama ölçütü kullanınız ve sonunda bilgiyi paylaşıp paylaşmayacağınıza gerekçesiyle karar veriniz.",
  [], "Ölçütlerin tamamı: 53 puan.", "Dört ölçüt (20); adımların düzeni (12); gerekçeli karar (12); yazım (9).", "Metin yok.",
  puan=53, beklenen="Kaynağı belirsiz bilgiyi dört ölçütle sorgulayan yazı.", cevap_mm=140))
bitir(8, K, MET, H, "T8_3_31", "Kaynakların güvenilirliği", S, O, kok)
