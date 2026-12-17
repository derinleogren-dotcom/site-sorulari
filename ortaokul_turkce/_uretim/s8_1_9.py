"""8 · T.8.1.9 · Dinlediğinde tutarlılığı sorgulama."""
import sys; sys.path.insert(0, "/home/user/repo/ortaokul_turkce/_uretim")
from ortak8s import *
K = "T.8.1.9"; MET = "Dinlediklerinde/izlediklerinde tutarlılığı sorgular."; H = "1. Tema · tutarlılığı sorgulama"
TARIF = plan(K); kok, SET, V, W = kur(8, K, TARIF, {}); D = betim(K)
ILKE = "Tutarlılığı sorgulamak; dinlenen/izlenen metindeki bilgilerin birbiriyle, verilerle, zaman ve mekânla, başlıkla ve gerçekle çelişip çelişmediğini dikkatle denetlemektir."
q, t = yapici(K, ILKE, "tutarlılık sorgulama", D, V)
om = lambda z, v, g, tam, kis, tur="resim": M(z, tur, R + D[v].strip(), g, tam, kis, "Yanıt yok.", **W(v))
S = []
S.append(q("K", ["hava"], "V01", "", "<b>Can'ın şaşırmasının nedeni hangisidir?</b>",
  ["Spikerin verdiği bilginin dışarıdaki durumla çelişmesi", "Televizyonun bozulması", "Spikerin annesi olması", "Pencerenin açık olması"], "Güneş/yağmur.",
  {"B": "Yok.", "C": "Değil.", "D": "Değil."}, "K1 gerçekle çelişki"))
S.append(q("O", ["dört kare"], "V02", "", "<b>Çizgi filmdeki tutarsızlık hangi karededir ve nedeni nedir?</b>",
  ["3. kare; aynı yaz gününde kar yağması", "1. kare; plajda güneş olması", "2. kare; dondurma yenmesi", "4. kare; akşam evde olunması"], "Zaman çelişkisi.",
  {"B": "Tutarlı.", "C": "Tutarlı.", "D": "Tutarlı."}, "K2 tutarsız kare"))
S.append(q("Z", ["sunum"], "V03", "Emre: \"Grafikte görüldüğü gibi en yüksek değer ilk yıla aittir.\"\n\n", "<b>Defne'nin bu sözü sorgulamasının nedeni hangisidir?</b>",
  ["Grafikte en uzun sütunun en sağda, yani son yılda olması", "Grafiğin renkli olması", "Emre'nin kürsü yanında durması", "Grafikte dört sütun bulunması"], "Söz-grafik çelişkisi.",
  {"B": "İlgisiz.", "C": "İlgisiz.", "D": "İlgisiz."}, "K3 sunum çelişkisi"))
S.append(q("K", ["reklam grafik"], "V04", "", "<b>Grafiğe göre reklamdaki \"Herkes A markasını seçiyor.\" iddiası neden tutarsızdır?</b>",
  ["A markasının satış payı %12 ile en düşük paylardan biridir.", "A markası %30 ile en çok satandır.", "Bütün markaların payı eşittir.", "Grafikte A markası yer almamaktadır."], "Veri.",
  {"B": "B'nin payı.", "C": "Değil.", "D": "Var."}, "K4 reklam verisi", tur="grafikli"))
S.append(q("O", ["dedektif"], "V05", "", "<b>Zeynep'in büyüteçle kartları incelemesi dinlediklerine karşı hangi tutumu gösterir?</b>",
  ["Dinlediği bilgileri doğrulamadan kabul etmemeyi", "Her bilgiyi olduğu gibi kabul etmeyi", "Radyo dinlemeyi bırakmayı", "Yalnızca not almayı"], "Sorgulama.",
  {"B": "Ters.", "C": "Değil.", "D": "Eksik."}, "K5 sorgulayıcı tutum"))
S.append(q("Z", ["pasta"], "V06", "", "<b>Grafiğe göre dinleyicilerin en az fark ettiği tutarsızlık türü ve oranı hangisidir?</b>",
  ["Başlık–içerik uyumsuzluğu – %15", "Sayısal veri çelişkisi – %40", "Zaman çelişkisi – %25", "Kendi sözüyle çelişme – %20"], "En az.",
  {"B": "En çok.", "C": "Değil.", "D": "Değil."}, "K6 pasta en az", tur="grafikli"))
S.append(q("O", ["iki panel"], "V07", "", "<b>Elif'in Can'ın konuşmasında fark ettiği tutarsızlık türü hangisidir?</b>",
  ["Konuşmacının kendi sözüyle çelişmesi", "Sayısal veri çelişkisi", "Zaman çelişkisi", "Başlık–içerik uyumsuzluğu"], "Sever/sevmez.",
  {"B": "Değil.", "C": "Değil.", "D": "Değil."}, "K7 kendisiyle çelişme"))
S.append(q("K", ["haber"], "V08", "Spiker: \"Maçı on binlerce taraftar tribünlerden izledi.\"\n\n", "<b>Dedenin bu haberi sorgulamasına yol açan ipucu hangisidir?</b>",
  ["Arkadaki fotoğrafta tribünlerin bomboş görünmesi", "Spikerin takım elbise giymesi", "Haberin akşam verilmesi", "Futbol sahasının yeşil olması"], "Görsel-söz.",
  {"B": "İlgisiz.", "C": "İlgisiz.", "D": "İlgisiz."}, "K8 haber görsel çelişki"))
S.append(q("Z", ["çizgi"], "V10", "", "<b>Konuşmacının \"Kütüphane üye sayımız her yıl artıyor.\" sözü grafiğe göre neden tutarsızdır?</b>",
  ["2023 ve 2025 yıllarında üye sayısı bir önceki yıla göre azalmıştır.", "Üye sayısı hiç artmamıştır.", "Üye sayısı yalnızca 2022'de azalmıştır.", "Her yıl üye sayısı aynı kalmıştır."], "150→140; 170→160.",
  {"B": "Arttı.", "C": "Arttı.", "D": "Değişti."}, "K9 çizgi iddia", tur="grafikli"))
S.append(q("O", ["masal"], "V11", "", "<b>Ninenin anlattığı masaldaki tutarsızlık hangisidir?</b>",
  ["Güneşli gündüz sahnesinde Elif'in elinde yanan fener olması", "Elif'in ormanda olması", "Gece ay ışığının olması", "Masalı ninenin anlatması"], "Gerekçesiz fener.",
  {"B": "Tutarlı.", "C": "Tutarlı.", "D": "Tutarlı."}, "K10 masal tutarsızlığı"))
S.append(q("Z", ["gruplu sütun"], "V12", "", "<b>Grafiğe göre konuşmacının söylediği değerlerden hangisi gerçekle tutarlıdır?</b>",
  ["Spor yapan öğrenci sayısı", "Sınıf mevcudu", "Kitap okuyan öğrenci sayısı", "Hiçbiri"], "20/20.",
  {"B": "30/24.", "C": "30/18.", "D": "Biri tutarlı."}, "K11 tutarlı değer", tur="grafikli"))
S.append(q("K", ["reklam"], "V13", "", "<b>Ali'nin reklamı izlerken sorgulaması gereken nokta hangisidir?</b>",
  ["Ayakkabının hiç yormadığı iddiasının ve küçük yazılan şartların doğruluğu", "Defne'nin koşu hızı", "Reklamdaki yıldızların sayısı", "Televizyonun boyutu"], "Abartılı iddia.",
  {"B": "Değil.", "C": "Değil.", "D": "Değil."}, "K12 reklam iddiası"))
S.append(q("O", ["başlık-içerik"], "V14", "", "<b>Emre'nin karşılaştığı tutarsızlık türü hangisidir?</b>",
  ["Başlık ve küçük resimle video içeriğinin uyumsuz olması", "Kendi sözüyle çelişme", "Sayısal veri çelişkisi", "Zaman çelişkisi"], "Kek/bisiklet.",
  {"B": "Değil.", "C": "Değil.", "D": "Değil."}, "K13 başlık uyumsuzluğu"))
S.append(t("K", ["tanım"], "<b>Dinlediği bir metinde tutarlılığı sorgulayan bir kişi aşağıdakilerden hangisini <u>yapmaz</u>?</b>",
  ["Duyduğu her bilgiyi kontrol etmeden doğru kabul eder.", "Söylenenleri verilerle karşılaştırır.", "Konuşmacının önceki sözleriyle sonrakileri karşılaştırır.", "Olayların zaman sırasına dikkat eder."], "Sorgusuz kabul.",
  {"B": "Yapar.", "C": "Yapar.", "D": "Yapar."}, "K14 sorgulamayan davranış"))
S.append(t("O", ["metin"], "\"Dinlenen metin: 'Hiç spor yapmam, sporu sevmem. Her sabah bir saat koşu yaptığım için çok formdayım.'\"\n\n<b>Bu metindeki tutarsızlık hangisidir?</b>",
  ["Spor yapmadığını söyleyen kişinin her sabah koştuğunu söylemesi", "Formda olduğunu söylemesi", "Sabah saatini belirtmesi", "Sporu sevmediğini söylemesi"], "Çelişki.",
  {"B": "Tek başına değil.", "C": "Değil.", "D": "Tek başına değil."}, "K15 metin içi çelişki"))
S.append(t("Z", ["öncüllü"], "\"Bir konuşmacı şunları söyledi: (I) 'Sınıfımızda 28 öğrenci var.' (II) 'Bu öğrencilerin 30'u kitap okumayı seviyor.' (III) 'Kitap okuyanlar dil derslerinde daha başarılı.'\"\n\n<b>Numaralanmış cümlelerden hangileri birbiriyle çelişmektedir?</b>",
  ["I ve II", "I ve III", "II ve III", "Yalnız III"], "30 > 28.",
  {"B": "Çelişmez.", "C": "Çelişmez.", "D": "Tek cümle."}, "K16 öncüllü sayı çelişkisi"))
S.append(t("O", ["zaman"], "\"Dinlenen hikâye: 'Güneş henüz doğmamıştı. Köyün sokakları karanlıktı. Ahmet, öğle güneşinin altında terleyerek tarlaya yürüdü.'\"\n\n<b>Hikâyedeki tutarsızlık hangi türdendir?</b>",
  ["Zaman çelişkisi", "Sayısal veri çelişkisi", "Başlık–içerik uyumsuzluğu", "Kişi adı çelişkisi"], "Doğmamış/öğle.",
  {"B": "Sayı yok.", "C": "Başlık yok.", "D": "Yok."}, "K17 zaman çelişkisi"))
S.append(t("K", ["yarar"], "<b>Dinlediklerinde tutarlılığı sorgulamanın bireye en önemli yararı hangisidir?</b>",
  ["Yanlış ve yanıltıcı bilgilere karşı bilinçli olmasını sağlaması", "Her konuşmacıya inanmasını sağlaması", "Dinlemeyi gereksiz kılması", "Daha hızlı konuşmasını sağlaması"], "Eleştirel.",
  {"B": "Ters.", "C": "Ters.", "D": "İlgisiz."}, "K18 sorgulamanın yararı"))
S.append(t("Z", ["uzun şıklı"], "<b>Aşağıdaki öğrencilerden hangisi izlediği bir haberi en doğru biçimde sorgulamıştır?</b>",
  ["Nehir, haberde verilen sayıları başka güvenilir bir kaynakla karşılaştırdı, haberdeki görüntülerin anlatılanlarla uyuşup uyuşmadığına baktı ve haberin başlığıyla içeriğini kıyasladı.", "Kaan, haberi izleyip hemen arkadaşlarıyla paylaştı.", "Ece, haberdeki spikeri tanıdığı için her söylenene inandı.", "Umut, haberin yalnızca başlığını okuyup yorum yaptı."], "Çok yönlü.",
  {"B": "Sorgusuz.", "C": "Önyargı.", "D": "Eksik."}, "K19 doğru sorgulama"))
S.append(t("O", ["tanıklık"], "\"Kazayı gören iki tanıktan biri 'Sarı küçük bir araba çarptı.', diğeri 'Büyük bir kamyon çarptı.' demiştir.\"\n\n<b>Olayı araştıran görevlinin yapması gereken en uygun davranış hangisidir?</b>",
  ["Çelişen ifadeleri başka kanıtlarla (kamera kaydı, iz) karşılaştırmak", "İlk tanığa inanmak", "İkinci tanığa inanmak", "İki ifadeyi de dikkate almadan dosyayı kapatmak"], "Doğrulama.",
  {"B": "Sorgusuz.", "C": "Sorgusuz.", "D": "İhmal."}, "K20 tanık çelişkisi"))
O = []
O.append(om("K", "V09", [("a", "Kontrol tablosunun dört satırına, dinlediğiniz bir konuşmadan ikisi tutarlı ikisi tutarsız dört ifade yazıp ilgili sütunu işaretleyiniz.", "Doğru örnek ve işaret", 8), ("b", "Tutarsız ifadelerden birinin neden tutarsız olduğunu açıklayınız.", "Gerekçe", 4)], "a ve b doğru: 12 puan.", "a 8; b 4."))
O.append(om("O", "V15", [("a", "İki tanığın ifadesindeki tutarsızlığı yazınız.", "Araba/kamyon", 6), ("b", "İtfaiyecinin gerçeği bulmak için yapabileceği iki şey yazınız.", "Kamera, başka tanık, iz", 6)], "a ve b doğru: 12 puan.", "a 6; b 6."))
O.append(om("O", "V02", [("a", "Çizgi filmdeki tutarsız kareyi ve nedenini yazınız.", "3. kare; yazda kar", 6), ("b", "Üçüncü kareyi hikâyeyle tutarlı olacak biçimde yeniden tasarlayınız.", "Yaza uygun etkinlik", 6)], "a ve b doğru: 12 puan.", "a 6; b 6."))
O.append(om("Z", "V12", [("a", "Söylenen ve gerçek değerler arasındaki farkları yazınız.", "6; 12; 0", 5), ("b", "Konuşmacının hangi ifadelerinin tutarsız olduğunu ve dinleyicinin bunu nasıl fark edebileceğini açıklayınız.", "Mevcut ve kitap okuyan; veriyle karşılaştırma", 6)], "a ve b doğru: 11 puan.", "a 5; b 6.", tur="grafik"))
O.append(M("Z", "metin", "Son izlediğiniz bir reklamı ya da dinlediğiniz bir haberi düşününüz. Bu metindeki ifadelerin tutarlılığını sorgulayan bir değerlendirme yazısı yazınız. Yazınızda en az iki ifadeyi verilere, gerçeklere ya da metnin diğer bölümlerine göre denetleyiniz; tutarlı ya da tutarsız olduklarını gerekçeleriyle belirtiniz ve dinleyicilere bilgiyi sorgulamaları için bir öneri sununuz.",
  [], "Ölçütlerin tamamı: 53 puan.", "İki ifadenin denetimi (20); gerekçeler (14); öneri (10); yazım (9).", "Metin yok.",
  puan=53, beklenen="İfadeleri gerekçeli biçimde denetleyen değerlendirme yazısı.", cevap_mm=140))
bitir(8, K, MET, H, "T8_1_9", "Tutarlılığı sorgulama", S, O, kok)
