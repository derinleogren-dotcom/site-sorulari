"""7 · T.O.7.18 · Düşünceyi geliştirme yolları · Test 01 (20) + OYSS 01 (5)."""
import sys; sys.path.insert(0, "/mnt/project-files/ortaokul_turkce/_calisma/gen5")
from ortak5 import *
K = "T.O.7.18"; MET = "Bilgilendirici metinde düşünceyi geliştirme yollarını belirlemeye yönelik çözümleme yapabilme"
H = "1. Tema · 1-6. hafta · düşünceyi geliştirme yolları"
ETIKETLI = {}
TARIF = {
 "V01": "Terazi: kitap ağır basıyor, telefon hafif.", "V02": "Sütun grafik: okuyan 82, okumayan 54 kelime puanı.",
 "V03": "Kürsüde bilim insanı, tırnaklı söz balonu; Can not alıyor.", "V04": "Örnekleme şeması: ana düşünce ve üç örnek.",
 "V05": "Pencereye dönüşen kitap sayfaları; Zeynep bakıyor.", "V06": "Sözlük sayfası maketi; Elif büyüteçle bakıyor.",
 "V07": "Eski oyunlar – dijital oyunlar karşılaştırma tablosu.", "V08": "Çizgi grafik: ödünç kitap 120'den 340'a.",
 "V09": "Kanıt panosu: iddia ve dört kanıt kartı.", "V10": "Defne'nin sunumu: daire grafiği ve martı resmi.",
 "G01": "Sütun grafik: metinlerde düşünceyi geliştirme yollarının kullanım sayısı.", "G02": "Sütun grafik: günlük ekran süresine göre uyku süresi.",
}
kok, SET, V, W = kur(7, K, TARIF, ETIKETLI)
GK = "/mnt/project-files/gorseller/turkce/7/T.O.7.18/"
bar(GK + "T7_O18_G01.png", ["Örnekleme", "Tanımlama", "Karşılaştırma", "Tanık gösterme", "Sayısal veri"], [12, 8, 6, 3, 5], "Dergi yazılarında düşünceyi geliştirme yolları", 14, "Kullanım sayısı")
bar(GK + "T7_O18_G02.png", ["1 saat", "3 saat", "5 saat"], [9, 8, 6.5], "Günlük ekran süresine göre ortalama uyku", 10, "Uyku (saat)")
R = "Görseli inceleyiniz.\n\n"
D = {k: "Görselde " + v + "\n\n" for k, v in {
"V01": "bir terazi vardır: sol kefede açık bir kitap, sağ kefede akıllı telefon bulunmaktadır; terazi kitabın bulunduğu tarafa ağır basmaktadır.",
"V03": "kürsüde konuşan bir bilim insanı ve başının yanında tırnak işaretleri içinde bir konuşma balonu vardır; Can bu sözü defterine yazmaktadır.",
"V04": "bir şema vardır: üstte merdiven çıkan bir figürle gösterilen ana düşünce kutusu; oklarla üç örnek kartına bağlanmıştır: uçmayı deneyen martı, rüzgârda direnen fidan, düşüp yeniden kalkan bisikletli çocuk.",
"V05": "kocaman açılmış bir kitabın sayfaları pencere çerçevesine dönüşmüştür; sayfaların içinden deniz, dağ ve uzaktaki bir şehir görünmektedir; Zeynep kitaba pencereden bakar gibi bakmaktadır.",
"V06": "bir sözlük sayfası vardır: kalın yazılmış madde başı, tür kısaltması, numaralı iki anlam ve bir örnek cümle bulunmaktadır; Elif büyüteçle sayfaya bakmaktadır.",
"V07": "iki sütunlu bir tablo vardır: solda eski oyunlar (ip atlama, misket, saklambaç), sağda bunların karşılığı olan dijital etkinlikler (tablette oyun, dijital puan, çevrim içi sohbet) yer almaktadır.",
"V09": "bir pano vardır: ortada bir iddia kartı; çevresinde iplerle ona bağlanmış dört kanıt kartı (çubuk grafik simgesi, tırnak işareti simgesi, terazi simgesi, büyüteç altında bir martı resmi) bulunmaktadır.",
"V10": "Defne bir sunum yapmaktadır: perdede üç dilimli bir daire grafiği ve yanında küçük bir martı resmi vardır; dinleyicilerden biri elini kaldırmıştır.",
}.items()}
ILKE = "Düşünceyi geliştirme yolları: tanımlama, örnekleme, karşılaştırma, benzetme, tanık gösterme ve sayısal verilerden yararlanma."
def q(z, kal, v, metin, kok_, o, veri, c, mantik, **k):
    return Q(z, ["görselli"] + kal, "resim", R + D[v] + metin + kok_, o, "A", ILKE, veri, "Doğru cevap A'dır.", c, beceri="düşünceyi geliştirme", mantik=mantik, **k, **V(v))
def g(z, kal, v, kok_, o, veri, c, mantik, **k):
    return Q(z, ["grafikli"] + kal, "grafik", kok_, o, "A", ILKE, veri, "Doğru cevap A'dır.", c, beceri="düşünceyi geliştirme", mantik=mantik, **k, **V(v))
def t(z, kal, kok_, o, veri, c, mantik, **k):
    return Q(z, ["metin"] + kal, "metin", kok_, o, "A", ILKE, veri, "Doğru cevap A'dır.", c, beceri="düşünceyi geliştirme", mantik=mantik, **k)
YL = ["Tanımlama", "Örnekleme", "Karşılaştırma", "Benzetme", "Tanık gösterme", "Sayısal verilerden yararlanma"]
def s4(dogru, *yanlis): return [dogru] + list(yanlis)
S = []
S.append(q("K", ["yol"], "V01", "\"Kitap, sayfaları çevrildikçe derinleşen bir dünyadır; ekran ise parmak kaydırdıkça hızla akıp giden görüntülerden ibarettir.\"\n\n", "<b>Görsel ve cümlede kullanılan düşünceyi geliştirme yolu hangisidir?</b>",
  s4("Karşılaştırma", "Tanık gösterme", "Sayısal verilerden yararlanma", "Tanımlama"), "İki öge kıyaslanıyor.",
  {"B": "Yol karıştırma.", "C": "Yol karıştırma.", "D": "Yol karıştırma."}, "K1 karşılaştırma"))
S.append(Q("O", ["grafikli", "bağlam"], "grafik", "Grafikte bir araştırmada kitap okuyan ve okumayan öğrencilerin kelime dağarcığı puanları verilmiştir: kitap okuyan 82, okumayan 54.\n\n\"Düzenli kitap okuyan öğrencilerin kelime dağarcığı puanı, okumayanlardan 28 puan yüksektir.\"\n\n<b>Bu cümlede düşünceyi desteklemek için hangi yollardan yararlanılmıştır?</b>",
  ["Sayısal verilerden yararlanma ve karşılaştırma", "Benzetme ve tanımlama", "Tanık gösterme ve örnekleme", "Tanımlama ve tanık gösterme"], "A", ILKE, "82-54 = 28; iki grup kıyaslanıyor.", "Doğru cevap A'dır.",
  {"B": "Yol karıştırma.", "C": "Yol karıştırma.", "D": "Yol karıştırma."}, beceri="düşünceyi geliştirme", mantik="K2 sayısal-karşılaştırma", **V("V02")))
S.append(q("K", ["tanık"], "V03", "", "<b>Can'ın yazısına bilim insanının sözünü eklemesi hangi düşünceyi geliştirme yoluna örnektir?</b>",
  s4("Tanık gösterme", "Benzetme", "Tanımlama", "Karşılaştırma"), "Uzman sözü alıntısı.",
  {"B": "Yol karıştırma.", "C": "Yol karıştırma.", "D": "Yol karıştırma."}, "K3 tanık"))
S.append(q("O", ["örnekleme"], "V04", "", "<b>Şemadaki ana düşünce ve kullanılan yol hangisinde doğru verilmiştir?</b>",
  ["Başarı vazgeçmeden denemekle gelir – örnekleme", "Hayvanlar bitkilerden güçlüdür – karşılaştırma", "Bisiklet tehlikeli bir araçtır – tanık gösterme", "Martılar rüzgârı sever – tanımlama"], "Üç örnek: deneyen martı, direnen fidan, kalkan çocuk.",
  {"B": "Dayanaksız.", "C": "Ters yorum.", "D": "Dar kapsam."}, "K4 örnekleme"))
S.append(q("O", ["benzetme"], "V05", "\"Kitaplar, bizi hiç gitmediğimiz denizlere, dağlara ve şehirlere açan pencereler gibidir.\"\n\n", "<b>Görsel ve cümlede kullanılan düşünceyi geliştirme yolu hangisidir?</b>",
  s4("Benzetme", "Sayısal verilerden yararlanma", "Tanık gösterme", "Örnekleme"), "\"gibidir\": kitap → pencere.",
  {"B": "Yol karıştırma.", "C": "Yol karıştırma.", "D": "Yol karıştırma."}, "K5 benzetme"))
S.append(q("K", ["tanımlama"], "V06", "", "<b>Sözlükteki madde başının anlamını açıklayan satırlar, bir metinde hangi düşünceyi geliştirme yoluna karşılık gelir?</b>",
  s4("Tanımlama", "Benzetme", "Karşılaştırma", "Tanık gösterme"), "\"... nedir\" sorusunun yanıtı.",
  {"B": "Yol karıştırma.", "C": "Yol karıştırma.", "D": "Yol karıştırma."}, "K6 tanımlama"))
S.append(q("Z", ["öncüllü"], "V07", "I. Tablo karşılaştırma yoluyla oluşturulmuştur.\nII. Tabloda her eski oyun, dijital bir etkinlikle eşleştirilmiştir.\nIII. Tablo, dijital oyunların daha zararlı olduğunu sayısal verilerle kanıtlar.\n\n", "<b>Numaralanmış yargılardan hangileri doğrudur?</b>",
  ["I ve II", "Yalnız III", "II ve III", "I, II ve III"], "Tabloda sayı yok.",
  {"B": "Görsel yanlış okunmuş: sayı yok.", "C": "Görsel yanlış okunmuş: III.", "D": "Görsel yanlış okunmuş: III."}, "K7 tablo öncül", sabit_sira=True))
S.append(Q("O", ["grafikli", "uzun şıklı"], "grafik", "Grafikte bir okul kütüphanesinden ödünç alınan kitap sayısının altı yıllık değişimi verilmiştir: ilk yıl 120 olan sayı her yıl artarak son yıl 340'a ulaşmıştır.\n\n<b>Bu grafikten yararlanarak düşüncesini sayısal verilerle destekleyen cümle hangisidir?</b>",
  ["Okulumuzda okuma alışkanlığı güçlenmiş; ödünç alınan kitap sayısı altı yılda 120'den 340'a çıkmıştır.", "Okulumuzun kütüphanesi, öğrencilerin bilgiye açılan kapısı gibidir ve her yıl daha da genişlemektedir.", "Kütüphane görevlimiz, öğrencilerin her geçen yıl daha çok kitap okuduğunu söylemektedir.", "Kütüphane, kitapların düzenli biçimde saklandığı ve ödünç verildiği yerdir."], "A", ILKE, "Yalnızca A sayı kullanıyor.", "Doğru cevap A'dır.",
  {"B": "Benzetme.", "C": "Tanık gösterme.", "D": "Tanımlama."}, beceri="düşünceyi geliştirme", mantik="K8 sayısal cümle", **V("V08")))
S.append(q("Z", ["bağlam"], "V09", "", "<b>Panodaki dört kanıt kartı sırasıyla hangi düşünceyi geliştirme yollarını temsil etmektedir?</b>",
  ["Sayısal veri – tanık gösterme – karşılaştırma – örnekleme", "Tanımlama – benzetme – örnekleme – tanık gösterme", "Örnekleme – karşılaştırma – tanık gösterme – sayısal veri", "Karşılaştırma – tanımlama – sayısal veri – benzetme"], "Grafik, tırnak, terazi, büyüteçli örnek.",
  {"B": "Simge karıştırma.", "C": "Sıra hatası.", "D": "Simge karıştırma."}, "K9 simge-yol"))
S.append(q("O", ["sunum"], "V10", "\"Defne sunumunda: 'Sahillerdeki çöplerin yüzde 60'ı plastiktir' dedi ve plastik poşete dolanmış bir martının fotoğrafını gösterdi.\"\n\n", "<b>Defne düşüncesini hangi iki yolla desteklemiştir?</b>",
  ["Sayısal verilerden yararlanma ve örnekleme", "Benzetme ve tanımlama", "Tanık gösterme ve benzetme", "Karşılaştırma ve tanımlama"], "Yüzde 60 + somut örnek.",
  {"B": "Yol karıştırma.", "C": "Yol karıştırma.", "D": "Yol karıştırma."}, "K10 iki yol"))
S.append(g("O", ["öncüllü"], "G01", "Grafikte bir dergideki yazılarda düşünceyi geliştirme yollarının kaç kez kullanıldığı verilmiştir: örnekleme 12, tanımlama 8, karşılaştırma 6, tanık gösterme 3, sayısal veri 5.\n\nI. En çok kullanılan yol örneklemedir.\nII. Tanık gösterme en az kullanılan yoldur.\nIII. Sayısal veri, karşılaştırmadan daha çok kullanılmıştır.\n\n<b>Numaralanmış yargılardan hangileri doğrudur?</b>",
  ["I ve II", "Yalnız III", "II ve III", "I, II ve III"], "12 en çok; 3 en az; 5 < 6.",
  {"B": "Grafik yanlış okunmuş.", "C": "Grafik yanlış okunmuş: III.", "D": "Grafik yanlış okunmuş: III."}, "K11 grafik-yol", sabit_sira=True))
S.append(g("Z", ["bağlam"], "G02", "Grafikte günlük ekran süresine göre öğrencilerin ortalama uyku süresi verilmiştir: 1 saat ekran 9 saat uyku, 3 saat ekran 8 saat uyku, 5 saat ekran 6,5 saat uyku.\n\n<b>Bir yazar \"Ekran süresi arttıkça uyku süresi kısalır.\" düşüncesini bu grafikle desteklemek isterse hangi cümleyi kullanmalıdır?</b>",
  ["Günde 5 saat ekrana bakan öğrenciler, 1 saat bakanlardan ortalama 2,5 saat daha az uyumaktadır.", "Uyku, vücudun dinlendiği bir süreçtir.", "Ekran, uykunun gizli bir hırsızı gibidir.", "Bir doktor, ekranın uykuyu etkilediğini söylemiştir."], "9 - 6,5 = 2,5.",
  {"B": "Tanımlama: veri yok.", "C": "Benzetme.", "D": "Tanık gösterme: grafik yok."}, "K12 grafik-cümle"))
S.append(t("K", ["tanımlama"], "\"Göç, hayvanların beslenme ve üreme gibi nedenlerle bir bölgeden başka bir bölgeye topluca yer değiştirmesidir.\"\n\n<b>Bu cümlede hangi düşünceyi geliştirme yolu kullanılmıştır?</b>",
  s4("Tanımlama", "Örnekleme", "Benzetme", "Tanık gösterme"), "\"... -mesidir\" kalıbı.",
  {"B": "Yol karıştırma.", "C": "Yol karıştırma.", "D": "Yol karıştırma."}, "K13 tanım cümlesi"))
S.append(t("O", ["tanık"], "\"Mustafa Kemal Atatürk, 'Kitapsız yaşamak, kör, sağır, dilsiz yaşamaktır.' diyerek okumanın önemini vurgulamıştır.\"\n\n<b>Bu cümlede düşünce hangi yolla desteklenmiştir?</b>",
  s4("Tanık gösterme", "Sayısal verilerden yararlanma", "Karşılaştırma", "Tanımlama"), "Ünlü bir kişinin sözü.",
  {"B": "Yol karıştırma.", "C": "Yol karıştırma.", "D": "Yol karıştırma."}, "K14 alıntı"))
S.append(t("Z", ["öncüllü"], "\"(I) Arılar, doğanın küçük mühendisleridir. (II) Bir arı kovanında yaklaşık 50 bin arı yaşar. (III) Örneğin bal arıları, petekleri altıgen biçiminde örerek en az balmumuyla en çok bal saklayabilir.\"\n\n<b>Numaralanmış cümlelerde sırasıyla hangi düşünceyi geliştirme yolları kullanılmıştır?</b>",
  ["Benzetme – sayısal veri – örnekleme", "Tanımlama – karşılaştırma – tanık gösterme", "Benzetme – tanık gösterme – tanımlama", "Örnekleme – sayısal veri – benzetme"], "Mühendis = benzetme; 50 bin; \"örneğin\".",
  {"B": "Yol karıştırma.", "C": "Yol karıştırma.", "D": "Sıra hatası."}, "K15 üç cümle"))
S.append(t("O", ["karşılaştırma"], "\"Kara kaplumbağaları kalın ve kubbemsi kabuklarıyla karada yavaş hareket eder; deniz kaplumbağaları ise yassı kabukları ve yüzgece benzeyen ayaklarıyla suda hızla yüzer.\"\n\n<b>Bu cümlede hangi düşünceyi geliştirme yolu kullanılmıştır?</b>",
  s4("Karşılaştırma", "Tanık gösterme", "Sayısal verilerden yararlanma", "Tanımlama"), "İki tür farklılıklarıyla.",
  {"B": "Yol karıştırma.", "C": "Yol karıştırma.", "D": "Yol karıştırma."}, "K16 karşıtlık"))
S.append(t("K", ["örnekleme"], "\"Ülkemizde pek çok doğal güzellik vardır. ________\"\n\n<b>Bu düşünceyi örnekleme yoluyla geliştirmek için boşluğa hangi cümle getirilmelidir?</b>",
  ["Kapadokya'nın peri bacaları, Pamukkale'nin travertenleri ve Uzungöl bunlardan yalnızca birkaçıdır.", "Doğal güzellik, insan eliyle yapılmamış güzelliktir.", "Doğa, bizim ikinci evimiz gibidir.", "Turizm uzmanları ülkemizin çok güzel olduğunu söylüyor."], "Somut örnekler.",
  {"B": "Tanımlama.", "C": "Benzetme.", "D": "Tanık gösterme."}, "K17 örnek ekleme"))
S.append(t("Z", ["uzun şıklı"], "\"Okul bahçesine ağaç dikmenin birçok yararı vardır.\"\n\n<b>Bu düşünceyi tanık gösterme yoluyla destekleyen cümle hangisidir?</b>",
  ["Orman mühendisi Ayşe Kaya, 'Bir yetişkin ağaç, yılda on kişinin ihtiyacı kadar oksijen üretir.' demektedir.", "Bir yetişkin ağaç yılda yaklaşık yüz kilogram oksijen üretir ve bu da on kişinin ihtiyacını karşılar.", "Ağaçlar, okul bahçemizi yazın serinleten ve kuşlara yuva olan doğal birer şemsiye gibidir.", "Çınar, meşe ve ıhlamur gibi ağaçlar okul bahçeleri için en uygun ağaç türleri arasında yer alır."], "Uzman sözü alıntısı.",
  {"B": "Sayısal veri.", "C": "Benzetme.", "D": "Örnekleme."}, "K18 tanık seçme"))
S.append(t("O", ["amaç"], "\"Yazar, 'Su bir hayat kaynağıdır.' düşüncesini, 'Vücudumuzun yaklaşık yüzde 60'ı sudan oluşur.' cümlesiyle desteklemiştir.\"\n\n<b>Yazarın bu yolu seçmesinin okura etkisi en çok hangisidir?</b>",
  ["Düşüncenin somut ve ölçülebilir bir kanıtla daha inandırıcı olması", "Metnin daha şiirsel bir dile kavuşması", "Okurun bir benzetmeyle konuyu hayal etmesi", "Konunun ünlü bir kişinin sözüyle desteklenmesi"], "Sayısal veri = inandırıcılık.",
  {"B": "Benzetmenin etkisi.", "C": "Benzetme.", "D": "Tanık gösterme."}, "K19 etki"))
S.append(t("K", ["benzetme"], "\"Beyin, ne kadar çalıştırılırsa o kadar güçlenen bir kas gibidir.\"\n\n<b>Bu cümlede hangi düşünceyi geliştirme yolu kullanılmıştır?</b>",
  s4("Benzetme", "Tanımlama", "Örnekleme", "Sayısal verilerden yararlanma"), "\"gibidir\".",
  {"B": "Yol karıştırma.", "C": "Yol karıştırma.", "D": "Yol karıştırma."}, "K20 benzetme cümlesi"))
O = []
O.append(M("K", "resim", R + D["V09"].strip(),
  [("a", "Panodaki dört kanıt kartının hangi düşünceyi geliştirme yolunu temsil ettiğini yazınız.", "Sayısal veri, tanık gösterme, karşılaştırma, örnekleme", 6),
   ("b", "İddia kartına \"Kitap okumak gelişimi destekler\" yazılsa kartlardan birine uygun bir kanıt cümlesi yazınız.", "Seçilen yola uygun cümle", 6)],
  "a ve b doğru: 12 puan.", "a her kart 1,5; b 6.", "Eşleştirme yapılmamış.", **W("V09")))
O.append(M("O", "metin", "\"(I) Arılar, doğanın küçük mühendisleridir. (II) Bir arı kovanında yaklaşık 50 bin arı yaşar. (III) Örneğin bal arıları, petekleri altıgen biçiminde örerek en az balmumuyla en çok bal saklayabilir.\"",
  [("a", "Her cümlede kullanılan düşünceyi geliştirme yolunu yazınız.", "I benzetme, II sayısal veri, III örnekleme", 6),
   ("b", "Metne tanık gösterme yoluyla bir cümle ekleyiniz.", "Bir uzmanın sözüne yer veren cümle", 6)],
  "a ve b doğru: 12 puan.", "a 6; b 6.", "Yollar belirlenmemiş."))
O.append(M("O", "grafik", "Grafikte günlük ekran süresine göre öğrencilerin ortalama uyku süresi verilmiştir: 1 saat ekran 9 saat uyku, 3 saat ekran 8 saat uyku, 5 saat ekran 6,5 saat uyku.",
  [("a", "Grafikteki verilerle bir düşünceyi destekleyen cümle yazınız.", "Ekran süresi 5 saate çıkınca uyku 6,5 saate düşüyor vb.", 6),
   ("b", "Aynı düşünceyi bir benzetmeyle destekleyen cümle yazınız.", "Ekran, uykuyu çalan bir hırsız gibidir vb.", 6)],
  "a ve b doğru: 12 puan.", "a 6; b 6.", "Cümle yazılmamış.", **W("G02")))
O.append(M("Z", "resim", R + D["V07"].strip(),
  [("a", "Tablodaki bir eşleşmeyi karşılaştırma yoluyla bir cümleye dönüştürünüz.", "İp atlama hareket ettirir; tablette oyun ise oturarak oynanır vb.", 5),
   ("b", "Tablodan yola çıkarak bir yargı cümlesi yazınız.", "Eski oyunlar bedeni, dijital oyunlar parmakları çalıştırır vb.", 6)],
  "a ve b doğru: 11 puan.", "a 5; b 6.", "Karşılaştırma yapılmamış.", **W("V07")))
O.append(M("Z", "metin", "\"Okulda geçirilen her gün, geleceğe atılan bir adımdır.\" düşüncesini savunan bilgilendirici bir paragraf yazınız. Paragrafınızda en az dört farklı düşünceyi geliştirme yolu (tanımlama, örnekleme, karşılaştırma, benzetme, tanık gösterme, sayısal veri) kullanınız. Paragrafın altına hangi cümlede hangi yolu kullandığınızı yazınız. Paragrafınız en az 8 cümle olsun.",
  [], "Ölçütlerin tamamı: 53 puan.", "Dört yolun doğru kullanımı (her biri 8) 32; yolların gösterilmesi 6; tutarlılık 4; en az 8 cümle 3; yazım-noktalama 8.", "Paragraf yazılmamış.",
  puan=53, beklenen="En az dört düşünceyi geliştirme yolunun kullanıldığı ve gösterildiği en az 8 cümlelik paragraf.", cevap_mm=120))
bitir(7, K, MET, H, "T7_O18", "Düşünceyi Geliştirme Yolları", S, O, kok)
