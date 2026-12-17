"""8 · T.8.3.34 · Düşünceyi geliştirme yolları."""
import sys; sys.path.insert(0, "/home/user/repo/ortaokul_turkce/_uretim")
from ortak8s import *
K = "T.8.3.34"; MET = "Okuduklarında kullanılan düşünceyi geliştirme yollarını belirler."; H = "2. Tema · düşünceyi geliştirme yolları"
TARIF = plan(K); kok, SET, V, W = kur(8, K, TARIF, {}); D = betim(K)
ILKE = "Düşünceyi geliştirme yolları: tanımlama (bir kavramın ne olduğunu açıklama; '... -dır'), karşılaştırma (iki varlığın benzer/farklı yönlerini ortaya koyma), örneklendirme (düşünceyi somut örneklerle açıklama), tanık gösterme (bir uzmanın ya da ünlü kişinin sözüne başvurma), sayısal verilerden yararlanma (istatistik, oran), benzetme (bir varlığı başka bir varlığa benzeterek anlatma)."
q, t = yapici(K, ILKE, "düşünceyi geliştirme yolları", D, V)
om = lambda z, v, g, tam, kis, tur="resim": M(z, tur, R + D[v].strip(), g, tam, kis, "Yanıt yok.", **W(v))
S = []
S.append(q("K", ["kartlar"], "V01", "\"Bir araştırmaya göre ülkemizde kişi başına yılda ortalama 7 kitap okunuyor.\"", "<b>Bu cümlede kullanılan düşünceyi geliştirme yolu görseldeki kartlardan hangisiyle temsil edilir?</b>",
  ["Sütun grafik (sayısal veri)", "Sözlük (tanımlama)", "Terazi (karşılaştırma)", "Tırnak işareti (tanık gösterme)"], "7 kitap.",
  {"B": "Değil.", "C": "Değil.", "D": "Değil."}, "K1 kart-sayısal veri"))
S.append(q("O", ["tanık"], "V02", "\"Bilim insanı Prof. Dr. Aziz Sancar'ın dediği gibi 'Bilim, merakla başlar.' Merak eden çocuklar, geleceğin bilim insanlarıdır.\"", "<b>Bu metinde düşünceyi desteklemek için hangi yola başvurulmuştur?</b>",
  ["Tanık gösterme", "Karşılaştırma", "Sayısal veri", "Tanımlama"], "Söz aktarma.",
  {"B": "Yok.", "C": "Yok.", "D": "Yok."}, "K2 tanık gösterme"))
S.append(q("Z", ["gazete"], "V03", "", "<b>Gazete sayfasındaki grafik kutuları, haberde hangi düşünceyi geliştirme yolunun kullanıldığını gösterir?</b>",
  ["Sayısal verilerden yararlanma", "Benzetme", "Tanık gösterme", "Tanımlama"], "Grafik.",
  {"B": "Değil.", "C": "Değil.", "D": "Değil."}, "K3 görselde sayısal"))
S.append(q("K", ["kurt-köpek"], "V04", "\"Kurt, ormanda sürüsüyle avlanarak yaşarken köpek, insanla birlikte yaşar ve beslenmesini ondan sağlar.\"", "<b>Bu cümlede kullanılan düşünceyi geliştirme yolu hangisidir?</b>",
  ["Karşılaştırma", "Tanık gösterme", "Sayısal veri", "Benzetme"], "-ken.",
  {"B": "Yok.", "C": "Yok.", "D": "Gibi yok."}, "K4 karşılaştırma"))
S.append(q("O", ["benzetme"], "V05", "\"Kitaplar, bizi hiç görmediğimiz diyarlara götüren birer pencere gibidir.\"", "<b>Bu cümlede kullanılan düşünceyi geliştirme yolu ve amacı hangisidir?</b>",
  ["Benzetme; soyut bir düşünceyi somutlaştırarak etkili kılmak", "Tanımlama; kitabın sözlük anlamını vermek", "Sayısal veri; okuma oranını göstermek", "Tanık gösterme; bir yazarın sözünü aktarmak"], "Gibi.",
  {"B": "Değil.", "C": "Değil.", "D": "Değil."}, "K5 benzetme amacı"))
S.append(q("Z", ["tanım"], "V06", "\"Çınar, gövdesi kalın, uzun ömürlü ve geniş yapraklı büyük bir ağaçtır.\"", "<b>Ansiklopedi sayfasındaki bu cümlede hangi yol kullanılmıştır?</b>",
  ["Tanımlama", "Örneklendirme", "Karşılaştırma", "Tanık gösterme"], "-dır.",
  {"B": "Yok.", "C": "Yok.", "D": "Yok."}, "K6 tanımlama"))
S.append(q("K", ["örnek"], "V07", "\"Kâğıt hayatımızın her yerindedir; örneğin okuduğumuz kitaplar, gazeteler, mektup zarfları ve takvimler kâğıttan yapılır.\"", "<b>Bu cümlede düşünce hangi yolla geliştirilmiştir?</b>",
  ["Örneklendirme", "Tanık gösterme", "Benzetme", "Sayısal veri"], "Örneğin.",
  {"B": "Yok.", "C": "Yok.", "D": "Yok."}, "K7 örneklendirme"))
S.append(q("O", ["sütun"], "V08", "", "<b>Grafikteki verilere dayanarak yazılabilecek en uygun cümle hangisidir?</b>",
  ["Her bir ton kâğıt için 17 ağaç kesildiğinden, 4 ton kâğıt 68 ağaca mal olur.", "Kâğıt üretimi için hiç ağaç kesilmez.", "Kâğıt miktarı arttıkça kesilen ağaç sayısı azalır.", "3 ton kâğıt için 34 ağaç kesilir."], "17x4.",
  {"B": "Ters.", "C": "Ters.", "D": "51."}, "K8 grafikten cümle", tur="grafikli"))
S.append(q("Z", ["pasta"], "V09", "", "<b>Grafiğe göre aşağıdakilerden hangisi <u>söylenemez</u>?</b>",
  ["Yazıda en az kullanılan yol karşılaştırmadır.", "En çok sayısal veriden yararlanılmıştır.", "Örneklendirme, tanımlamadan daha çok kullanılmıştır.", "Tanık gösterme cümlelerinin oranı %10'dur."], "Tanık %10.",
  {"B": "30.", "C": "25>20.", "D": "10."}, "K9 pasta olumsuz", tur="grafikli"))
S.append(q("K", ["Venn"], "V10", "", "<b>Öğretmenin tahtaya çizdiği şema, metinde en çok hangi düşünceyi geliştirme yolunu planlamak için kullanılır?</b>",
  ["Karşılaştırma", "Tanık gösterme", "Tanımlama", "Benzetme"], "Ortak/farklı.",
  {"B": "Değil.", "C": "Değil.", "D": "Değil."}, "K10 Venn-karşılaştırma"))
S.append(q("O", ["gruplu"], "V12", "\"Karadeniz kıyısındaki Rize, her mevsim bol yağış alırken iç bölgedeki Konya'da yağış oldukça azdır; örneğin yaz aylarında Rize'ye 400 mm yağış düşerken Konya'ya yalnızca 30 mm düşer.\"\n\nI. Karşılaştırma\nII. Sayısal veri\nIII. Tanık gösterme", "<b>Grafikle de desteklenen bu metinde numaralı yollardan hangileri kullanılmıştır?</b>",
  ["I ve II", "Yalnız I", "I ve III", "II ve III"], "Tanık yok.",
  {"B": "II de.", "C": "III yok.", "D": "III yok."}, "K11 öncüllü çoklu yol", tur="grafikli"))
S.append(q("Z", ["hazine"], "V13", "\"Kütüphaneler, içi paha biçilmez bilgilerle dolu birer hazine sandığıdır.\"", "<b>Bu cümlede kütüphane hazine sandığına hangi yönden benzetilmiştir?</b>",
  ["İçinde çok değerli şeyler barındırması", "Altından yapılmış olması", "Kilitli olması", "Küçük olması"], "Değer.",
  {"B": "Gerçek değil.", "C": "Değil.", "D": "Değil."}, "K12 benzetme yönü"))
S.append(q("K", ["çizgi"], "V14", "", "<b>Grafiğe dayanarak tasarruf kampanyasının etkisini anlatan bir yazıda hangi cümle sayısal veriyi doğru kullanır?</b>",
  ["Kampanyanın başladığı 2023'ten sonra tüketim 1000 kg'dan 750 kg'a düşmüştür.", "Kampanyadan sonra tüketim 1250 kg'a çıkmıştır.", "Tüketim her yıl artmıştır.", "2020'de tüketim 750 kg'dır."], "1000→750.",
  {"B": "Ters.", "C": "Yanlış.", "D": "900."}, "K13 grafikle sayısal veri", tur="grafikli"))
S.append(t("O", ["olumsuz"], "\"Deniz kaplumbağaları 100 yıldan fazla yaşayabilir. Bunlar, kabuklu ve denizde yaşayan sürüngenlerdir. Örneğin Caretta caretta türü Akdeniz kıyılarımızda yumurtlar.\"\n\n<b>Bu metinde aşağıdaki yollardan hangisi <u>kullanılmamıştır</u>?</b>",
  ["Tanık gösterme", "Sayısal veri", "Tanımlama", "Örneklendirme"], "Söz yok.",
  {"B": "100 yıl.", "C": "Sürüngenlerdir.", "D": "Örneğin."}, "K14 olumsuz yol"))
S.append(t("Z", ["benzetme-karşılaştırma"], "\"Kardeşim benden daha çalışkandır.\" / \"Kardeşim arı gibi çalışkandır.\"\n\n<b>Bu iki cümlede kullanılan yollar sırasıyla hangisidir?</b>",
  ["Karşılaştırma – benzetme", "Benzetme – karşılaştırma", "Tanımlama – örneklendirme", "Örneklendirme – tanımlama"], "Daha/gibi.",
  {"B": "Ters.", "C": "Değil.", "D": "Değil."}, "K15 benzetme-karşılaştırma ayrımı"))
S.append(t("K", ["katkı"], "<b>Bir yazıda sayısal verilerden yararlanmanın en önemli katkısı hangisidir?</b>",
  ["Düşünceyi kanıtlayarak inandırıcılığını artırmak", "Yazıyı daha duygusal kılmak", "Okurun hayal gücünü harekete geçirmek", "Yazıyı daha kısa göstermek"], "Kanıt.",
  {"B": "Değil.", "C": "Değil.", "D": "Değil."}, "K16 katkı"))
S.append(t("O", ["tanık"], "<b>Aşağıdaki cümlelerin hangisinde tanık göstermeden yararlanılmıştır?</b>",
  ["Atatürk, \"Hayatta en hakiki mürşit ilimdir.\" diyerek bilimin önemini vurgulamıştır.", "Bilim, insanlığa yol gösterir.", "Bilim insanları her gün yeni buluşlar yapıyor.", "Bilimsel çalışmaların sayısı her yıl %5 artıyor."], "Söz.",
  {"B": "Yargı.", "C": "Yargı.", "D": "Sayısal."}, "K17 tanık ayırt"))
S.append(t("Z", ["eşleme"], "\"(1) Sabır, güçlüklere katlanabilme gücüdür. (2) Sabırlı insan, toprağa gömülü bir tohum gibi zamanını bekler. (3) Yapılan bir ankete göre öğrencilerin %60'ı sabrın başarıyı artırdığını düşünüyor. (4) Mevlânâ, 'Sabır acıdır ama meyvesi tatlıdır.' der.\"\n\n<b>Numaralı cümlelerde kullanılan yollar sırasıyla hangisidir?</b>",
  ["tanımlama – benzetme – sayısal veri – tanık gösterme", "benzetme – tanımlama – tanık gösterme – sayısal veri", "tanımlama – örneklendirme – sayısal veri – tanık gösterme", "tanımlama – benzetme – tanık gösterme – sayısal veri"], "Sıra.",
  {"B": "Değil.", "C": "2 benzetme.", "D": "3-4 ters."}, "K18 dörtlü eşleme"))
S.append(t("K", ["seçim"], "<b>\"Düzenli spor yapmak sağlığı korur.\" düşüncesini en inandırıcı biçimde desteklemek isteyen bir yazar hangi cümleyi eklemelidir?</b>",
  ["Dünya Sağlık Örgütüne göre haftada 150 dakika egzersiz yapanlarda kalp hastalığı riski %30 azalır.", "Spor yapmak çok güzel bir duygudur.", "Ben de sporu çok severim.", "Spor ayakkabıları rengârenktir."], "Veri+tanık.",
  {"B": "Öznel.", "C": "Öznel.", "D": "İlgisiz."}, "K19 en inandırıcı destek"))
S.append(t("O", ["uzun şıklı"], "<b>Bilgilendirici bir yazıda düşünceyi geliştirme yollarını en etkili biçimde kullanan plan hangisidir?</b>",
  ["Girişte ana kavramı tanımlamak; gelişmede düşünceyi somut örneklerle açıklamak, konuyu benzer bir durumla karşılaştırmak, güvenilir istatistiklerle ve alanında uzman birinin sözüyle desteklemek; sonuçta düşünceyi toparlamak", "Yazıyı yalnızca kişisel duygularla doldurmak", "Kaynağı belirsiz sayılar uydurmak", "Konu dışı örnekleri art arda sıralamak"], "Çeşitlilik.",
  {"B": "Destek yok.", "C": "Uydurma.", "D": "İlgisiz."}, "K20 yazı planı"))
O = []
O.append(om("K", "V15", [("a", "Dört paragrafın her biri için kullanılabilecek bir düşünceyi geliştirme yolu seçip simge dairelerine yazınız.", "Uygun", 8), ("b", "İçinde grafik bulunan paragrafın hangi yolu kullandığını yazınız.", "Sayısal veri", 4)], "a ve b doğru: 12 puan.", "a 8; b 4."))
O.append(om("O", "V11", [("a", "Dedenin sözünü tanık gösterme yoluyla aktaran bir cümle yazınız.", "Uygun", 6), ("b", "Tanık göstermenin yazıya katkısını açıklayınız.", "İnandırıcılık", 6)], "a ve b doğru: 12 puan.", "a 6; b 6."))
O.append(om("O", "V04", [("a", "Kurt ve köpeği iki yönden karşılaştıran bir cümle yazınız.", "Uygun", 6), ("b", "Kurdu bir benzetme ile anlatan bir cümle yazınız.", "Uygun", 6)], "a ve b doğru: 12 puan.", "a 6; b 6."))
O.append(om("Z", "V12", [("a", "Rize ve Konya'nın en çok yağış aldığı mevsimleri yazınız.", "Rize sonbahar 950; Konya kış 100", 5), ("b", "Grafiğe dayanarak sayısal veri içeren bir karşılaştırma cümlesi yazınız.", "Uygun", 6)], "a ve b doğru: 11 puan.", "a 5; b 6.", tur="grafik"))
O.append(M("Z", "metin", "\"Su tasarrufu\" konusunda bilgilendirici bir yazı yazınız. Yazınızda tanımlama, örneklendirme, karşılaştırma ve sayısal veriden yararlanma yollarının her birini en az bir kez kullanınız. Yazının altına hangi cümlede hangi yolu kullandığınızı belirtiniz.",
  [], "Ölçütlerin tamamı: 53 puan.", "Dört yol doğru (28); eşleştirme (10); bütünlük ve yazım (15).", "Metin yok.",
  puan=53, beklenen="Dört düşünceyi geliştirme yolunu içeren bilgilendirici yazı.", cevap_mm=140))
bitir(8, K, MET, H, "T8_3_34", "Düşünceyi geliştirme yolları", S, O, kok)
