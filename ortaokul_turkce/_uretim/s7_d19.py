"""7 · T.D.7.19 · İkna etme teknikleri · Test 01 (20) + OYSS 01 (5)."""
import sys; sys.path.insert(0, "/mnt/project-files/ortaokul_turkce/_calisma/gen5")
from ortak5 import *
K = "T.D.7.19"; MET = "Dinlediğinde/izlediğinde kullanılan ikna etme tekniklerini belirlemeye yönelik çözümleme yapabilme"
H = "1. Tema · 3-4. hafta · ikna teknikleri"
ETIKETLI = {}
TARIF = {
 "V01": "Doktor diş fırçası tutuyor.", "V02": "Beş çocuğun elinde aynı matara.", "V03": "Islak kedi ve bağış kolisi.",
 "V04": "Önce lekeli, sonra beyaz tişört.", "V05": "Kum saati ve kırmızı saat: sınırlı süre.", "V06": "Eksen sayısı olmayan iki sütunlu grafik.",
 "G01": "Sütun grafik: öğrencileri en çok etkileyen reklam teknikleri.",
}
kok, SET, V, W = kur(7, K, TARIF, ETIKETLI)
GK = "/mnt/project-files/gorseller/turkce/7/T.D.7.19/"
bar(GK + "T7_D19_G01.png", ["Uzman görüşü", "Herkes kullanıyor", "Duygulara seslenme", "Sınırlı süre"], [7, 11, 9, 5], "Öğrencileri en çok etkileyen reklam tekniği", 12, "Öğrenci sayısı")
R = "Görseli inceleyiniz.\n\n"
D = {k: "Görselde " + v + "\n\n" for k, v in {
"V01": "bir reklam videosunda önlüklü bir doktor elinde diş fırçası tutmaktadır; yanında parlayan büyük bir diş simgesi, köşede onay rozeti vardır.",
"V02": "bir reklamda yan yana beş çocuk vardır; hepsinin elinde aynı mavi su matarası bulunmaktadır. Köşede matarası olmayan, şaşkın, soluk renkli bir çocuk vardır.",
"V03": "bir kamu spotunda solda yağmur altında ıslak, titreyen bir kedi yavrusu; sağda içi mama ve battaniye dolu bir bağış kolisi; aralarında kalp simgesi vardır.",
"V04": "ikiye bölünmüş bir reklam ekranı vardır: solda lekeli, gri bir tişört ve üzgün yüz; sağda bembeyaz, parıltılı bir tişört ve gülen yüz; ortada bir sabun kalıbı ve sağa doğru ok bulunur.",
"V05": "bir reklamda kurdeleli bir ürün kutusu vardır; yanında kum saati ve son dilimi kırmızı olan bir saat, arka planda parlayan ışınlar ve kırmızı bir bant bulunur.",
"V06": "bir reklam slaydında iki sütunlu bir grafik vardır: reklamı yapılan sütun çok yüksek, diğeri kısadır; grafikte eksen sayıları ve kaynak yoktur. Yanda laboratuvar şişesi simgesi ve bir bardak süt vardır.",
}.items()}
ILKE = "İkna metinleri; uzman görüşü, çoğunluğa uyma, duygulara seslenme, önce-sonra karşılaştırması, acele ettirme ve veri sunma gibi tekniklerle dinleyiciyi etkiler; bilinçli dinleyici bu teknikleri fark edip sorgular."
def q(z, kal, v, metin, kok_, o, veri, c, mantik, **k):
    return Q(z, ["görselli"] + kal, "resim", R + D[v] + metin + kok_, o, "A", ILKE, veri, "Doğru cevap A'dır.", c, beceri="ikna teknikleri", mantik=mantik, **k, **V(v))
def gr(z, kal, kok_, o, veri, c, mantik, **k):
    return Q(z, ["grafikli"] + kal, "grafik", GT + kok_, o, "A", ILKE, veri, "Doğru cevap A'dır.", c, beceri="ikna teknikleri", mantik=mantik, **k, **V("G01"))
def t(z, kal, kok_, o, veri, c, mantik, **k):
    return Q(z, ["metin"] + kal, "metin", kok_, o, "A", ILKE, veri, "Doğru cevap A'dır.", c, beceri="ikna teknikleri", mantik=mantik, **k)
GT = "Grafikte 32 öğrenciye kendilerini en çok etkileyen reklam tekniği sorulmuş, cevaplar gösterilmiştir.\n\n"
S = []
S.append(q("K", ["otorite"], "V01", "", "<b>Reklamda kullanılan ikna tekniği hangisidir?</b>",
  ["Uzman görüşüne başvurma", "Çoğunluğa uyma", "Acele ettirme", "Önce-sonra gösterme"], "Doktor.", {"B": "Kalabalık yok.", "C": "Süre yok.", "D": "Karşılaştırma yok."}, "K1 uzman görüşü"))
S.append(q("O", ["sorgulama"], "V01", "", "<b>Bilinçli bir izleyicinin bu reklamla ilgili sorması gereken en önemli soru hangisidir?</b>",
  ["\"Bu kişi gerçekten diş hekimi mi, ürünü neden öneriyor?\"", "\"Doktorun önlüğü neden beyaz?\"", "\"Diş fırçası hangi renkte?\"", "\"Reklam kaç saniye sürüyor?\""], "Kaynak sorgulama.",
  {"B": "Önemsiz.", "C": "Önemsiz.", "D": "Önemsiz."}, "K2 otoriteyi sorgulama"))
S.append(q("K", ["çoğunluk"], "V02", "", "<b>Reklamda kullanılan ikna tekniği hangisidir?</b>",
  ["Herkesin kullandığını göstererek çoğunluğa uymaya yönlendirme", "Uzman görüşü sunma", "Bilimsel veri gösterme", "Sınırlı süre vurgusu"], "Beş çocuk aynı.",
  {"B": "Yok.", "C": "Yok.", "D": "Yok."}, "K3 çoğunluğa uyma"))
S.append(q("Z", ["öncüllü"], "V02", "I. Matarası olmayan çocuğun soluk gösterilmesi, dışarıda kalma kaygısı uyandırmayı amaçlar.\nII. Reklam, mataranın kalitesi hakkında somut bilgi vermektedir.\nIII. Reklam, \"Herkeste var, sende de olmalı.\" mesajı vermektedir.\n\n", "<b>Numaralanmış yargılardan hangileri doğrudur?</b>",
  ["I ve III", "Yalnız I", "II ve III", "I, II ve III"], "II yok.", {"B": "III de.", "C": "II yok.", "D": "II yok."}, "K4 öncüllü çoğunluk"))
S.append(q("O", ["duygu"], "V03", "", "<b>Kamu spotunda izleyiciyi bağış yapmaya ikna etmek için hangi teknik kullanılmıştır?</b>",
  ["Acıma ve şefkat duygularına seslenme", "Sayısal veri sunma", "Ünlü birini gösterme", "İndirim vurgusu"], "Titreyen kedi.",
  {"B": "Yok.", "C": "Yok.", "D": "Yok."}, "K5 duygulara seslenme"))
S.append(q("K", ["önce-sonra"], "V04", "", "<b>Reklamda kullanılan ikna tekniği hangisidir?</b>",
  ["Önce-sonra karşılaştırması", "Uzman görüşü", "Acele ettirme", "Çoğunluğa uyma"], "İki bölüm, ok.", {"B": "Yok.", "C": "Yok.", "D": "Yok."}, "K6 önce-sonra"))
S.append(q("Z", ["eleştiri"], "V04", "", "<b>Bu reklamla ilgili en eleştirel değerlendirme hangisidir?</b>",
  ["Sonuç abartılı gösterilmiş olabilir; sabunun gerçek etkisi denenmeden bilinemez.", "Sabun kesinlikle her lekeyi çıkarır.", "Gülen yüz, sabunun kaliteli olduğunu kanıtlar.", "Tişörtün rengi önemsizdir."], "Sorgulama.",
  {"B": "Kanıtsız.", "C": "Duygu, kanıt değil.", "D": "İlgisiz."}, "K7 önce-sonra eleştirisi"))
S.append(q("O", ["acele"], "V05", "", "<b>Kum saati ve kırmızı bandın izleyicide uyandırmak istediği duygu hangisidir?</b>",
  ["Fırsatı kaçırma korkusuyla hemen satın alma isteği", "Ürünün dayanıklı olduğu güveni", "Ürünü bir uzmanın önerdiği düşüncesi", "Ürünü herkesin kullandığı düşüncesi"], "Sınırlı süre.",
  {"B": "Yok.", "C": "Yok.", "D": "Yok."}, "K8 acele ettirme"))
S.append(q("Z", ["tutum"], "V05", "", "<b>Bu reklam karşısında en bilinçli tutum hangisidir?</b>",
  ["Süre baskısına kapılmadan ürüne gerçekten ihtiyaç olup olmadığını düşünmek", "Süre bitmeden hemen satın almak", "Reklamı arkadaşlarına göndermek", "Kum saatinin süresini hesaplamak"], "Bilinçli tüketici.",
  {"B": "Etkiye kapılma.", "C": "İlgisiz.", "D": "İlgisiz."}, "K9 bilinçli tutum"))
S.append(q("K", ["yanıltıcı veri"], "V06", "", "<b>Bu grafikle ilgili en önemli sorun hangisidir?</b>",
  ["Eksen sayıları ve kaynak olmadığı için farkın gerçekte ne kadar olduğu bilinemez.", "Grafiğin renkleri uyumsuzdur.", "Grafikte yalnızca iki sütun vardır.", "Grafiğin yanında süt bardağı vardır."], "Yanıltıcı veri.",
  {"B": "Önemsiz.", "C": "Sorun değil.", "D": "Önemsiz."}, "K10 yanıltıcı grafik"))
S.append(q("O", ["teknik"], "V06", "", "<b>Reklamda laboratuvar şişesi simgesinin kullanılma amacı hangisidir?</b>",
  ["Ürünün bilimsel olarak kanıtlandığı izlenimi uyandırmak", "Sütün nasıl üretildiğini göstermek", "Ürünün fiyatını belirtmek", "Ürünün tadını anlatmak"], "Bilimsellik izlenimi.",
  {"B": "Yok.", "C": "Yok.", "D": "Yok."}, "K11 bilimsellik izlenimi"))
S.append(gr("K", ["sütun"], "<b>Grafiğe göre öğrencileri en çok etkileyen teknik hangisidir?</b>",
  ["Herkes kullanıyor", "Uzman görüşü", "Duygulara seslenme", "Sınırlı süre"], "11.", {"B": "7.", "C": "9.", "D": "5."}, "K12 grafik en çok"))
S.append(gr("O", ["hesaplama"], "<b>Uzman görüşünden ve duygulara seslenmeden etkilenen öğrenci sayısı toplam kaçtır?</b>",
  ["16", "18", "12", "20"], "7+9.", {"B": "Yanlış.", "C": "Yanlış.", "D": "Yanlış."}, "K13 grafik toplam"))
S.append(gr("Z", ["öneri"], "<b>Grafik sonucuna göre öğretmenin öğrencilere en çok hangi konuda farkındalık kazandırması gerekir?</b>",
  ["Bir ürünü başkaları kullanıyor diye almanın doğru olmadığı", "Uzmanların her zaman haklı olduğu", "İndirimleri kaçırmamak gerektiği", "Reklam izlemenin zararsız olduğu"], "En etkili teknik.",
  {"B": "Ters.", "C": "Ters.", "D": "İlgisiz."}, "K14 grafikten öneri"))
S.append(t("K", ["teknik tanıma"], "\"Radyo reklamı: 'Sadece bu hafta sonuna özel! Stoklar tükenmeden koşun!'\"\n\n<b>Reklamda kullanılan ikna tekniği hangisidir?</b>",
  ["Acele ettirme", "Uzman görüşü", "Önce-sonra", "Duygulara seslenme"], "Sınırlı süre.", {"B": "Yok.", "C": "Yok.", "D": "Yok."}, "K15 acele ettirme metin"))
S.append(t("O", ["eşleştirme"], "I. \"Türkiye'nin bir numaralı futbolcusu da bu ayakkabıyı giyiyor.\"\nII. \"Annenizin size verdiği sevgiyi bu çikolatada bulacaksınız.\"\nIII. \"Araştırmalar, bu macunun dişleri yüzde kırk daha iyi koruduğunu gösteriyor.\"\n\n<b>Numaralanmış reklam cümlelerinde kullanılan teknikler sırasıyla hangisidir?</b>",
  ["Ünlü kişi gösterme – Duygulara seslenme – Veri sunma", "Çoğunluğa uyma – Acele ettirme – Uzman görüşü", "Ünlü kişi gösterme – Veri sunma – Duygulara seslenme", "Duygulara seslenme – Ünlü kişi gösterme – Önce-sonra"], "Sinyaller.",
  {"B": "Yanlış.", "C": "II-III ters.", "D": "Yanlış."}, "K16 teknik eşleme"))
S.append(t("Z", ["öncüllü"], "\"Bir öğrenci başkanı adayının konuşması: 'Arkadaşlar, okulumuzun bahçesinde oturacak yer yok; geçen yıl yapılan ankette öğrencilerin yüzde yetmişi bank istedi. Beden eğitimi öğretmenimiz de bunun gerekli olduğunu söylüyor. Beni seçerseniz bahçeye on bank koydurmak için çalışacağım.'\"\n\nI. Sayısal veriye başvurulmuştur.\nII. Uzman/otorite görüşüne başvurulmuştur.\nIII. Acele ettirme tekniği kullanılmıştır.\n\n<b>Numaralanmış yargılardan hangileri doğrudur?</b>",
  ["I ve II", "Yalnız I", "II ve III", "I, II ve III"], "III yok.", {"B": "II de.", "C": "III yok.", "D": "III yok."}, "K17 öncüllü konuşma"))
S.append(t("O", ["uzun şıklı"], "<b>Aşağıdaki dinleyicilerden hangisi ikna tekniklerine karşı en bilinçli davranmıştır?</b>",
  ["Ece, ünlü bir oyuncunun önerdiği şampuanı almadan önce içeriğini ve farklı kullanıcı yorumlarını inceledi.", "Ali, 'Son 2 saat!' yazısını görünce ihtiyacı olmadığı hâlde ayakkabıyı hemen satın aldı.", "Can, bütün arkadaşları aynı çantayı aldığı için kendi çantası sağlam olduğu hâlde yenisini istedi.", "Defne, reklamdaki önce-sonra görüntüsüne bakarak kremin kesinlikle işe yarayacağına karar verdi."], "Sorgulama.",
  {"B": "Acele.", "C": "Çoğunluk.", "D": "Önce-sonra."}, "K18 bilinçli dinleyici"))
S.append(t("K", ["amaç"], "\"Bir kamu spotu: 'Her yıl binlerce fidan dikiyoruz; ama siz de katılmazsanız ormanlarımız yeşermeyecek. Gelecek nesillerin nefes alacağı bir ülke için bir fidan da siz dikin.'\"\n\n<b>Spotun ikna amacına ulaşmak için ağırlıklı olarak başvurduğu teknik hangisidir?</b>",
  ["Sorumluluk duygusuna ve geleceğe yönelik kaygılara seslenme", "İndirim vurgusu", "Ünlü kişi gösterme", "Önce-sonra karşılaştırması"], "Duygu/sorumluluk.",
  {"B": "Yok.", "C": "Yok.", "D": "Yok."}, "K19 kamu spotu amacı"))
S.append(t("Z", ["dönüştürme"], "\"Bu bisiklet hafif ve dayanıklıdır.\"\n\n<b>Bu cümle çoğunluğa uyma tekniği kullanılarak hangi biçimde yeniden yazılabilir?</b>",
  ["\"Mahalledeki bütün çocuklar bu bisikleti seçti; sen hâlâ ne bekliyorsun?\"", "\"Ünlü bisikletçi Ahmet Usta da bu bisikleti öneriyor.\"", "\"Bu bisiklet yalnızca bugün yarı fiyatına!\"", "\"Testlerde bu bisiklet diğerlerinden yüzde otuz hafif çıktı.\""], "Herkes seçti.",
  {"B": "Uzman.", "C": "Acele.", "D": "Veri."}, "K20 tekniğe dönüştürme"))
O = []
O.append(M("K", "resim", R + D["V02"].strip(),
  [("a", "Reklamdaki ikna tekniğini adlandırınız.", "Çoğunluğa uyma / herkes kullanıyor", 6),
   ("b", "Soluk çizilen çocuğun reklamdaki işlevini açıklayınız.", "Dışarıda kalma kaygısı uyandırma", 6)],
  "a ve b doğru: 12 puan.", "a 6; b 6.", "Yanıt yok.", **W("V02")))
O.append(M("O", "resim", R + D["V04"].strip(),
  [("a", "Reklamdaki ikna tekniğini adlandırınız.", "Önce-sonra karşılaştırması", 6),
   ("b", "Bu reklamı izleyen birinin sorması gereken iki soru yazınız.", "Gerçekten bu kadar temizler mi? Görüntü düzenlenmiş mi?", 6)],
  "a ve b doğru: 12 puan.", "a 6; b 6.", "Yanıt yok.", **W("V04")))
O.append(M("O", "resim", R + D["V06"].strip(),
  [("a", "Grafiğin neden yanıltıcı olabileceğini iki gerekçeyle açıklayınız.", "Eksen sayısı yok, kaynak yok", 6),
   ("b", "Grafiğin güvenilir olması için nelerin eklenmesi gerektiğini yazınız.", "Sayılar, birim, araştırma kaynağı", 6)],
  "a ve b doğru: 12 puan.", "a 6; b 6.", "Yanıt yok.", **W("V06")))
O.append(M("Z", "grafik", GT + "Değerler: uzman görüşü 7, herkes kullanıyor 11, duygulara seslenme 9, sınırlı süre 5.",
  [("a", "En çok ve en az etkileyen teknikleri ve farkını yazınız.", "Herkes kullanıyor 11, sınırlı süre 5; fark 6", 5),
   ("b", "En çok etkileyen tekniğe karşı sınıfa bir öneri yazınız.", "Başkaları aldı diye değil, ihtiyaç olduğu için almak", 6)],
  "a ve b doğru: 11 puan.", "a 5; b 6.", "Grafik okunamamış.", **W("G01")))
O.append(M("Z", "metin", "Aşağıdaki radyo reklamının dinlendiğini düşününüz:\n\"Ünlü yüzücü Deniz Akın: 'Ben her sabah Turbo Meyve Suyu içiyorum!' Sunucu: 'Uzmanlar, Turbo'nun enerjiyi yüzde elli artırdığını söylüyor. Bütün sınıf Turbo içiyor; sen geri kalma! Kampanya yalnızca bu hafta!'\"\nBu reklamı çözümleyen bir değerlendirme yazısı yazınız. Yazınızda reklamda kullanılan en az dört ikna tekniğini örnekleriyle belirleyiniz, her tekniğin dinleyiciyi nasıl etkilemeye çalıştığını açıklayınız ve bilinçli bir tüketicinin bu reklam karşısında nasıl davranması gerektiğini gerekçeleriyle yazınız.",
  [], "Ölçütlerin tamamı: 53 puan.", "Dört teknik ve örnekleri (24); etkinin açıklanması (12); bilinçli tüketici davranışı (12); yazım (5).", "Yazı yok.",
  puan=53, beklenen="Ünlü kişi, uzman/veri, çoğunluk ve acele ettirme tekniklerini çözümleyen ve sorgulayıcı tutum öneren yazı.", cevap_mm=140))
bitir(7, K, MET, H, "T7_D19", "İkna Teknikleri", S, O, kok)
