"""6 · T.O.6.27 · Okuma sürecine yönelik öz yansıtma yapabilme/kendini uyarlayabilme · Test 01 (20) + OYSS 01 (5)."""
import sys; sys.path.insert(0, "/mnt/project-files/ortaokul_turkce/_calisma/gen5")
from ortak5 import *
K = "T.O.6.27"; MET = "Okuma sürecine yönelik öz yansıtma yapabilme/kendini uyarlayabilme"
H = "1-2. Tema Dilimizin Zenginliği / Bağımsızlık Yolu · 6-9. hafta · okumada öz yansıtma"
ETIKETLI = {"V04": None, "V09": None}
TARIF = {
 "V01": "Okuma günlüğü: sol sayfada tarih kutusu, gemi resimli kitap kapağı, sayfa aralığı kutuları; sağ sayfada gülen, düz ve üzgün yüz, gülen yüz daire içinde; altında 'zorlandığım sözcükler' için üç kutu, birinde yazı.",
 "V02": "Öz değerlendirme ölçeği: beş satır, her satırda gülen, düz ve üzgün yüz; seçimler yukarıdan aşağıya gülen, düz, üzgün, gülen, düz.",
 "V03": "Çubuk grafik: Zeynep'in 4 haftalık okuma hedefi ve okunan sayfa: hedef 100, 100, 120, 120; okunan 80, 105, 90, 125.",
 "V04": "İki numaralı panel: 1'de Can gürültülü salonda televizyon açıkken ve kardeşleri koşuşurken okumaya çalışıyor; 2'de kendi odasında kapı kapalı, masa lambası açık, sakin okuyor.",
 "V05": "Kütüphanede yuvarlak masada dört öğrenci; soldan sağa balonlarda kalp, soru işareti, kaplumbağa, ampul simgesi.",
 "V06": "Elif mantar panonun önünde; notlar: büyüteç (tikli), kaplumbağa (tiksiz), dağınık çizgi (tikli), saat (tiksiz).",
 "V07": "Daire grafik: Defne'nin haftalık okuma süresi: ders kitabı %35, roman %30, internet makaleleri %20, dergi %15.",
 "V08": "Kontrol çizelgesi üç sütun: okuma öncesi (kapalı kitap) 3 tik, okuma sırası (açık kitap) 2 tik 1 boş, okuma sonrası (tikli kitap) 1 tik 2 boş.",
 "V09": "Üç numaralı kare: 1'de Ali sesli okuyor, ses dalgası sık ve kırmızı, öğretmen dinliyor; 2'de öğretmen kaplumbağa kartı gösteriyor; 3'te Ali ölçülü dalgayla okuyor, öğretmenin üstünde tik.",
}
kok, SET, V, W = kur(6, K, TARIF, ETIKETLI)
R = "Görseli inceleyiniz.\n\n"
OL = "Ölçekteki ifadeler yukarıdan aşağıya şunlardır: (1) Okumadan önce başlığa ve görsellere bakarak tahmin yaparım. (2) Bilmediğim sözcüklerin anlamını bağlamdan çıkarırım. (3) Okurken dikkatimi uzun süre toplayabilirim. (4) Okuduğumu kendi cümlelerimle anlatabilirim. (5) Okuduğum metindeki bilgileri sorgularım. Gülen yüz \"Başarıyla yapıyorum.\", düz yüz \"Bazen yapıyorum.\", üzgün yüz \"Henüz yapamıyorum.\" anlamındadır. Öğrencinin seçimleri koyu çerçeveyle gösterilmiştir.\n\n"
G3 = "Grafikte Zeynep'in dört haftalık okuma hedefi (taralı) ve okuduğu sayfa sayısı (mavi) verilmiştir."
G7 = "Daire grafikte Defne'nin bir haftalık okuma süresinin okuma türlerine göre dağılımı verilmiştir."
KL = "Kütüphanedeki kitap kulübünde aynı kitabı okuyan Ali, Zeynep, Emre ve Defne soldan sağa oturmaktadır. Balonlarındaki simgeler sırasıyla kalp, soru işareti, kaplumbağa ve ampuldür.\n\n"
PN = "Elif'in panosundaki notlarda büyüteç (bilinmeyen sözcük), kaplumbağa (okuma hızı), dağınık çizgiler (dikkat dağılması) ve saat (okuma süresi) simgeleri vardır. Tik, sorunun çözüldüğünü gösterir: büyüteç ve dağınık çizgi notlarında tik vardır.\n\n"
S = []
S.append(Q("K", ["görselli", "günlük", "ipucu"], "resim", R + "<b>Okuma günlüğünün sağ sayfasında gülen yüzün daire içine alınması neyi gösterir?</b>",
  ["Öğrencinin o günkü okumasından memnun kaldığını", "Kitabın gemi resimli olduğunu", "Öğrencinin hiç zorlanmadığı sözcükleri", "Okumanın kaç sayfa sürdüğünü"], "A", "Öz yansıtmada okur, okuma sürecini değerlendirir.", "Üç yüzden gülen olan seçilmiştir.", "Doğru cevap A'dır.",
  {"B": "Doğru ama ilgisiz: kapak bilgisidir.", "C": "Karıştırılan kavram: zorlanılan sözcükler ayrı kutudadır.", "D": "Karıştırılan kavram: sayfa aralığı kutularıdır."}, beceri="öz değerlendirme simgesi", mantik="K4c görsel ipucu", **V("V01")))
S.append(Q("O", ["görselli", "günlük", "uygulama"], "resim", R + "Günlüğün sağ sayfasının altında \"zorlandığım sözcükler\" için üç kutu vardır.\n\n<b>Öğrenci bu kutulara ne yazarsa günlüğü amacına uygun kullanmış olur?</b>",
  ["Okurken anlamını bilmediği ya da okumakta zorlandığı sözcükleri", "Kitabın yazarının adını", "En sevdiği kahramanın adını", "Okumaya başladığı saati"], "A", "Günlük, okuma sürecindeki güçlükleri fark etmeyi sağlar.", "Kutuların başlığı zorlanılan sözcüklerdir.", "Doğru cevap A'dır.",
  {"B": "Doğru ama ilgisiz: künye bilgisidir.", "C": "Doğru ama ilgisiz: beğeni bilgisidir.", "D": "Karıştırılan kavram: tarih-süre bilgisidir."}, beceri="günlüğü kullanma", mantik="K7 uygulama", **V("V01")))
S.append(Q("O", ["görselli", "ölçek", "belirleme"], "resim", R + OL + "<b>Öğrencinin öncelikle geliştirmesi gereken okuma becerisi hangisidir?</b>",
  ["Okurken dikkatini uzun süre toplama", "Okumadan önce tahmin yapma", "Okuduğunu kendi cümleleriyle anlatma", "Metindeki bilgileri sorgulama"], "A", "En düşük değerlendirme önceliklidir.", "Yalnızca 3. ifadede üzgün yüz seçilmiştir.", "Doğru cevap A'dır.",
  {"B": "Ters ilişki: gülen yüzdür.", "C": "Ters ilişki: gülen yüzdür.", "D": "Karıştırılan kavram: düz yüzdür, öncelikli değildir."}, beceri="geliştirilecek alanı belirleme", mantik="K2 belirleme", **V("V02")))
S.append(Q("Z", ["görselli", "ölçek", "öneri"], "resim", R + OL + "<b>Öğrencinin üzgün yüz seçtiği beceriyi geliştirmek için kendine verebileceği en uygun karar hangisidir?</b>",
  ["Sessiz bir ortamda, kısa bölümler hâlinde okuyup her bölümden sonra ne okuduğunu kendime sormak", "Okumadan önce kitabın kapağına daha uzun bakmak", "Daha çok sözlük kullanmak", "Okuduğum her kitabın yazarını araştırmak"], "A", "Uyarlama, sorunun kaynağına yönelik olmalıdır.", "3. ifade dikkatle ilgilidir; sessiz ortam ve kısa bölümler dikkati destekler.", "Doğru cevap A'dır.",
  {"B": "Karıştırılan kavram: 1. ifadeyle ilgilidir.", "C": "Karıştırılan kavram: 2. ifadeyle ilgilidir.", "D": "Doğru ama ilgisiz: dikkati geliştirmez."}, beceri="kendini uyarlama önerisi", mantik="K13 içerik üretme", **V("V02")))
S.append(Q("K", ["grafikli", "hedef", "veri"], "grafik", G3 + "\n\n<b>Zeynep okuma hedefine hangi haftalarda ulaşmıştır?</b>",
  ["2 ve 4", "1 ve 3", "1 ve 2", "3 ve 4"], "A", "Okunan değer hedefle karşılaştırılır.", "105 > 100 ve 125 > 120; 80 < 100 ve 90 < 120.", "Doğru cevap A'dır.",
  {"B": "Ters ilişki: hedefin altında kaldığı haftalardır.", "C": "Grafik okuma hatası: 1. haftada 80 okunmuştur.", "D": "Grafik okuma hatası: 3. haftada 90 okunmuştur."}, beceri="grafik okuma", mantik="K12 grafik", sabit_sira=True, **V("V03")))
S.append(Q("O", ["grafikli", "hedef", "hesap"], "grafik", G3 + "\n\n<b>Dört haftanın sonunda Zeynep'in okuduğu toplam sayfa sayısı, toplam hedefin kaç sayfa gerisinde kalmıştır?</b>",
  ["40", "30", "10", "50"], "A", "Toplamlar karşılaştırılır.", "Hedef 440, okunan 400; fark 40.", "Doğru cevap A'dır.",
  {"B": "Karıştırılan kavram: yalnız 3. haftanın farkıdır.", "C": "İşlem hatası: fazlalar yanlış eklenmiştir.", "D": "İşlem hatası: fazlalar hesaba katılmamıştır."}, beceri="grafik hesap", mantik="K15 hesap", **V("V03")))
S.append(Q("Z", ["grafikli", "hedef", "öncüllü"], "grafik", G3 + "\n\nI. Hedefin 120 sayfaya yükseldiği ilk hafta Zeynep hedefin gerisinde kalmış, bir sonraki hafta hedefi aşmıştır.\nII. Zeynep'in en çok okuduğu hafta 4. haftadır.\nIII. Zeynep her hafta bir önceki haftadan daha çok okumuştur.\n\n<b>Numaralanmış yargılardan hangileri grafikle desteklenir?</b>",
  ["I ve II", "Yalnız I", "II ve III", "I, II ve III"], "A", "Yargılar grafik değerleriyle sınanır.", "3. hafta 90 < 120, 4. hafta 125 > 120 (I doğru); en çok 125 (II doğru); 105'ten 90'a düşmüştür (III yanlış).", "Doğru olanlar I ve II'dir.",
  {"B": "Eksik adım: II de doğrudur.", "C": "Aşırı genelleme: III yanlıştır.", "D": "Aşırı genelleme: III yanlıştır."}, beceri="grafik yorumu", mantik="K1 öncüllü", sabit_sira=True, **V("V03")))
S.append(Q("K", ["görselli", "uyarlama", "neden"], "resim", R + "<b>Can'ın 2. panelde kendi odasına geçip kapıyı kapatmasının nedeni nedir?</b>",
  ["Salondaki gürültü okumasını engellediği için sessiz bir ortam aramıştır.", "Kardeşleriyle oyun oynamak istemediği için saklanmıştır.", "Televizyonu kendi odasında izlemek istemiştir.", "Kitabını bitirdiği için dinlenmeye gitmiştir."], "A", "Kendini uyarlama, okumayı zorlaştıran durumu fark edip değiştirmektir.", "1. panelde televizyon açık, kardeşler koşuşuyor; Can'ın başında karalama bulutu vardır.", "Doğru cevap A'dır.",
  {"B": "Doğru ama ilgisiz: panelde böyle bir ipucu yoktur.", "C": "Ters ilişki: 2. panelde televizyon yoktur.", "D": "Ters ilişki: 2. panelde okumaktadır."}, beceri="uyarlamanın nedeni", mantik="K6 neden", **V("V04")))
S.append(Q("O", ["görselli", "uyarlama", "kavram"], "resim", R + "<b>Panellerde Can'ın yaptığı davranış aşağıdaki kavramlardan hangisiyle en iyi açıklanır?</b>",
  ["Okuma sürecinde kendini uyarlama", "Metni özetleme", "Sesli okuma", "Metindeki bilgileri sorgulama"], "A", "Kendini uyarlama, okuma koşullarını ve yöntemini ihtiyaca göre değiştirmektir.", "Can, okuyamadığını fark edip ortamını değiştirmiştir.", "Doğru cevap A'dır.",
  {"B": "Karıştırılan kavram: metnin içeriğiyle ilgilidir.", "C": "Ters ilişki: sessiz okumaktadır.", "D": "Karıştırılan kavram: eleştirel okumadır."}, beceri="kavramı belirleme", mantik="K11 kavram", **V("V04")))
S.append(Q("O", ["görselli", "kitap kulübü", "eşleştirme"], "resim", R + KL + "<b>Öğrenciler ve balonlarındaki simgelerin anlamı hangisinde doğru eşleştirilmiştir?</b>",
  ["Zeynep: Anlamadığım bir yer vardı. / Emre: Yavaş okudum.", "Ali: Yeni bir şey öğrendim. / Defne: Kitabı beğendim.", "Zeynep: Yavaş okudum. / Emre: Anlamadığım bir yer vardı.", "Ali: Anlamadığım bir yer vardı. / Defne: Yavaş okudum."], "A", "Simgeler okuma sürecine ilişkin değerlendirmeyi gösterir.", "Soru işareti anlaşılmayan yeri, kaplumbağa yavaşlığı gösterir.", "Doğru cevap A'dır.",
  {"B": "Karıştırılan kavram: kalp ve ampul yer değiştirmiştir.", "C": "Karıştırılan kavram: simgeler yer değiştirmiştir.", "D": "Karıştırılan kavram: simgeler yanlış eşleşmiştir."}, beceri="simge-anlam eşleştirme", mantik="Tip3k eşleştirme", **V("V05")))
S.append(Q("Z", ["görselli", "kitap kulübü", "çıkarım"], "resim", R + KL + "<b>Bir sonraki okumada okuma hızını kendine göre ayarlaması gereken öğrenci kimdir?</b>",
  ["Emre", "Zeynep", "Ali", "Defne"], "A", "Değerlendirmeden uyarlama kararı çıkarılır.", "Kaplumbağa simgesi Emre'nin balonundadır.", "Doğru cevap A'dır.",
  {"B": "Karıştırılan kavram: anlamadığı yeri belirtmiştir.", "C": "Karıştırılan kavram: beğenisini belirtmiştir.", "D": "Karıştırılan kavram: öğrendiğini belirtmiştir."}, beceri="uyarlama kararı", mantik="K4 çıkarım", **V("V05")))
S.append(Q("K", ["görselli", "pano", "olumsuz"], "resim", R + PN + "<b>Panoya göre aşağıdakilerden hangisi <u>söylenemez</u>?</b>",
  ["Elif okuma hızıyla ilgili sorununu çözmüştür.", "Elif bilinmeyen sözcüklerle ilgili sorununu çözmüştür.", "Elif dikkat dağınıklığı sorununu çözmüştür.", "Elif'in okuma süresiyle ilgili sorunu devam etmektedir."], "A", "Olumsuz soruda panoyla çelişen yargı bulunur.", "Kaplumbağa notunda tik yoktur.", "Doğru cevap A'dır.",
  {"B": "Ters ilişki: büyüteçte tik vardır.", "C": "Ters ilişki: dağınık çizgide tik vardır.", "D": "Ters ilişki: saatte tik yoktur."}, beceri="panoyu yorumlama", mantik="K3 olumsuz", **V("V06")))
S.append(Q("O", ["görselli", "pano", "sınıflama"], "resim", R + PN + "<b>Elif'in hâlâ üzerinde çalışması gereken okuma güçlükleri hangileridir?</b>",
  ["Okuma hızı ve okuma süresi", "Bilinmeyen sözcük ve dikkat dağılması", "Bilinmeyen sözcük ve okuma hızı", "Dikkat dağılması ve okuma süresi"], "A", "Çözülmüş ve çözülmemiş güçlükler ayrılır.", "Tiksiz notlar kaplumbağa ve saattir.", "Doğru cevap A'dır.",
  {"B": "Ters ilişki: çözülenlerdir.", "C": "Karıştırılan kavram: sözcük sorunu çözülmüştür.", "D": "Karıştırılan kavram: dikkat sorunu çözülmüştür."}, beceri="güçlükleri sınıflama", mantik="K5 sınıflama", **V("V06")))
S.append(Q("K", ["grafikli", "daire", "veri"], "grafik", G7 + "\n\n<b>Defne'nin haftalık okuma süresinde en az pay hangi türe aittir?</b>",
  ["Dergi", "İnternet makaleleri", "Roman", "Ders kitabı"], "A", "En küçük dilim okunur.", "Dergi %15'tir.", "Doğru cevap A'dır.",
  {"B": "Grafik okuma hatası: %20'dir.", "C": "Grafik okuma hatası: %30'dur.", "D": "Ters ilişki: en büyük paydır."}, beceri="daire grafik okuma", mantik="K12b daire grafik", **V("V07")))
S.append(Q("Z", ["grafikli", "daire", "değerlendirme"], "grafik", G7 + "\n\nDefne öz yansıtma defterine \"Haftalık okumamın yarısından fazlasını ders kitabı dışındaki türlere ayırıyorum.\" yazmıştır.\n\n<b>Defne'nin bu yansıtmasıyla ilgili en doğru değerlendirme hangisidir?</b>",
  ["Doğrudur; ders kitabı dışındaki türlerin toplamı %65'tir.", "Yanlıştır; ders kitabının payı %50'den fazladır.", "Doğrudur; roman tek başına %50'dir.", "Yanlıştır; ders kitabı dışındaki türlerin toplamı %35'tir."], "A", "Öz yansıtma verilerle sınanır.", "%30 + %20 + %15 = %65.", "Doğru cevap A'dır.",
  {"B": "Grafik okuma hatası: %35'tir.", "C": "Grafik okuma hatası: roman %30'dur.", "D": "Karıştırılan kavram: %35 ders kitabının payıdır."}, beceri="yansıtmayı veriyle sınama", mantik="K13b değerlendirme", **V("V07")))
S.append(Q("O", ["görselli", "çizelge", "aşama"], "resim", R + "Çizelgede soldan sağa okuma öncesi, okuma sırası ve okuma sonrası sütunları vardır. Her sütunda üç kontrol maddesi bulunmaktadır. Okuma öncesi sütununda 3, okuma sırası sütununda 2, okuma sonrası sütununda 1 madde işaretlenmiştir.\n\n<b>Öğrenci hangi okuma aşamasında kendine daha çok dikkat etmelidir?</b>",
  ["Okuma sonrası", "Okuma öncesi", "Okuma sırası", "Üç aşamada da aynı ölçüde"], "A", "En az tamamlanan aşama önceliklidir.", "Okuma sonrası sütununda yalnız 1 tik vardır.", "Doğru cevap A'dır.",
  {"B": "Ters ilişki: tamamı işaretlidir.", "C": "Karıştırılan kavram: 2 maddedir.", "D": "Ters ilişki: sayılar farklıdır."}, beceri="çizelgeden karar", mantik="K10 tablo", **V("V08")))
S.append(Q("Z", ["görselli", "geri bildirim", "sıralama"], "resim", R + "Karelerde Ali'nin sesli okuması, öğretmeninin geri bildirimi ve sonrası gösterilmiştir. 1. karede ses dalgası sık, 2. karede öğretmen kaplumbağa kartı göstermekte, 3. karede ses dalgası ölçülü ve öğretmenin üstünde tik bulunmaktadır.\n\n<b>Karelerdeki süreç en doğru biçimde hangisinde özetlenmiştir?</b>",
  ["Ali çok hızlı okur, öğretmeninden yavaşlaması gerektiği geri bildirimini alır ve okuma hızını uyarlar.", "Ali yavaş okur, öğretmeni hızlanmasını ister ve Ali hızlanır.", "Ali çok hızlı okur, öğretmeni onu dinlemeyi bırakır.", "Ali sesli okumayı bırakıp sessiz okumaya geçer."], "A", "Geri bildirim, kendini uyarlamaya yol açar.", "Sık dalga hızlı okumayı, kaplumbağa yavaşlamayı, tik başarıyı gösterir.", "Doğru cevap A'dır.",
  {"B": "Ters ilişki: Ali hızlı okumaktadır.", "C": "Ters ilişki: öğretmen tik vermektedir.", "D": "Ters ilişki: 3. karede de sesli okumaktadır."}, beceri="süreci sıralama", mantik="K9 sıralama", **V("V09")))
S.append(Q("Z", ["metin", "bağlam", "uzun şıklı"], "metin", "Emre okuma defterine şunları yazmıştır: \"Bu hafta okuduğum bilim kitabında çok fazla yeni terim vardı. İlk bölümleri hızlı okuyunca hiçbir şey aklımda kalmadı. Sonra bilmediğim terimleri not etmeye ve her bölümün sonunda kısa bir özet yazmaya başladım. Son bölümleri çok daha iyi anladım.\"\n\n<b>Emre'nin bu yansıtmasından çıkarılabilecek en kapsamlı yargı hangisidir?</b>",
  ["Emre okuma sürecindeki güçlüğü fark etmiş, yöntemini değiştirmiş ve bu değişikliğin anlamasını kolaylaştırdığını gözlemlemiştir.", "Emre bilim kitaplarını sevmediği için kitabı yarıda bırakmaya karar vermiş ve başka bir kitap seçmiştir.", "Emre kitaptaki terimlerin hepsini ezberlemiş, bu yüzden özet yazmaya gerek duymamış ve hızlı okumayı sürdürmüştür.", "Emre ilk bölümleri çok iyi anlamış, son bölümlerde ise yeni terimler yüzünden zorlanmaya başlamıştır."], "A", "Öz yansıtma; fark etme, uyarlama ve sonucu değerlendirme adımlarını kapsar.", "Emre güçlüğü fark etmiş, not ve özetle yöntemini uyarlamış, sonucu gözlemlemiştir.", "Doğru cevap A'dır.",
  {"B": "Doğru ama ilgisiz: metinde yoktur.", "C": "Ters ilişki: özet yazmaya başlamıştır.", "D": "Ters ilişki: sıra terstir."}, beceri="yansıtmayı yorumlama", mantik="K14 uzun şıklı", baglam=True))
S.append(Q("O", ["metin", "bağlam", "boşluk"], "metin", "\"Okurken bir paragrafı anlamadığımı fark ettiğimde ---- .\"\n\n<b>Bu cümle, okuma sürecinde kendini uyarlayan bir öğrencinin ağzından yazılmak istenirse boş bırakılan yere aşağıdakilerden hangisi getirilmelidir?</b>",
  ["durup paragrafı yeniden ve daha yavaş okurum", "hemen bir sonraki kitaba geçerim", "okumayı bırakıp televizyon izlerim", "anlamasam da hızımı artırırım"], "A", "Kendini uyarlama, sorunu çözmeye yönelik bir davranıştır.", "Yeniden ve yavaş okumak anlama sorununa yöneliktir.", "Doğru cevap A'dır.",
  {"B": "Ters ilişki: sorundan kaçmaktır.", "C": "Ters ilişki: okumayı bırakmaktır.", "D": "Ters ilişki: sorunu artırır."}, beceri="uyarlama cümlesi", mantik="K8 boşluk", baglam=True))
S.append(Q("K", ["metin", "öz yansıtma", "ayırt etme"], "metin", "I. Bu metni okurken en çok nerede zorlandım?\nII. Bir dahaki okumamda neyi farklı yapacağım?\nIII. Kitabın kaç baskı yaptığını biliyor muyum?\nIV. Okuma hızım metnin türüne uygun muydu?\n\n<b>Numaralanmış sorulardan hangisi okuma sürecine yönelik bir öz yansıtma sorusu <u>değildir</u>?</b>",
  ["III", "I", "II", "IV"], "A", "Öz yansıtma soruları okurun kendi okuma sürecine yöneliktir.", "III kitabın baskı bilgisini sorar.", "Doğru cevap A'dır.",
  {"B": "Ters ilişki: öz yansıtma sorusudur.", "C": "Ters ilişki: uyarlama sorusudur.", "D": "Ters ilişki: öz yansıtma sorusudur."}, beceri="öz yansıtma sorusunu ayırt etme", mantik="Tip3d ayırt etme", sabit_sira=True))
O = []
O.append(M("K", "resim", R + OL.strip(),
  [("a", "Öğrencinin başarıyla yaptığı iki beceriyi yazınız.", "Okumadan önce tahmin yapma; okuduğunu kendi cümleleriyle anlatma", 6),
   ("b", "Henüz yapamadığı beceri için kendine bir hedef cümlesi yazınız.", "Örnek: Bu ay sessiz bir ortamda her gün 20 dakika dikkatimi dağıtmadan okuyacağım.", 6)],
  "a ve b doğru: 12 puan.", "a'da her beceri 3; b 6 puan.", "Ölçek okunamamış.", **W("V02")))
O.append(M("O", "grafik", G3,
  [("a", "Zeynep'in hedefin gerisinde kaldığı haftaları ve eksik sayfa sayılarını yazınız.", "1. hafta 20 sayfa; 3. hafta 30 sayfa", 6),
   ("b", "3. haftadaki düşüş için Zeynep'in kendine soracağı bir öz yansıtma sorusu ve bir uyarlama önerisi yazınız.", "Örnek: Bu hafta neden daha az okudum? / Okuma saatimi günlük plana yazarım.", 6)],
  "a ve b doğru: 12 puan.", "a'da her bilgi 3; b'de soru 3, öneri 3 puan.", "Grafik okunamamış.", **W("V03")))
O.append(M("O", "resim", R + "Panellerde Can, 1'de gürültülü salonda okuyamamakta; 2'de kendi odasına geçip kapıyı kapatarak masa lambasıyla sakin okumaktadır.",
  [("a", "Can'ın fark ettiği sorunu ve yaptığı uyarlamayı yazınız.", "Sorun: Gürültü dikkatini dağıtıyor · Uyarlama: Sessiz odasına geçip kapıyı kapattı", 6),
   ("b", "Kendi okuma ortamınızla ilgili benzer bir uyarlama örneği yazınız.", "Örnek: Telefonumu başka odaya bırakarak okurum.", 6)],
  "a ve b doğru: 12 puan.", "a'da her bilgi 3; b 6 puan.", "Sorun belirlenememiş.", **W("V04")))
O.append(M("Z", "resim", R + PN.strip(),
  [("a", "Elif'in çözdüğü ve henüz çözemediği güçlükleri yazınız.", "Çözdüğü: bilinmeyen sözcük, dikkat dağılması · Çözemediği: okuma hızı, okuma süresi", 5),
   ("b", "Çözülmemiş güçlüklerden biri için Elif'e bir öneri yazınız.", "Örnek: Her gün aynı saatte, süre tutarak okuma yapmalı.", 6)],
  "a ve b doğru: 11 puan.", "a'da her grup 2,5; b 6 puan.", "Pano yorumlanamamış.", **W("V06")))
O.append(M("Z", "metin", "Son okuduğunuz kitabı ya da metni düşünerek okuma sürecinize yönelik bir öz yansıtma yazısı yazınız. Yazınız en az 8 cümle olsun. Okumada güçlü yanlarınıza, zorlandığınız yerlere, bu güçlüklerle nasıl başa çıktığınıza ve bir sonraki okumanızda neyi farklı yapacağınıza yer veriniz.",
  [], "Ölçütlerin tamamı: 53 puan.", "Güçlü yanların belirtilmesi 8; zorlanılan yerlerin somut belirtilmesi 10; başa çıkma yollarının anlatılması 10; sonraki okuma için uyarlama kararı 12; düzenli anlatım 6; en az 8 cümle 3; yazım-noktalama 4.", "Yazı yazılmamış.",
  puan=53, beklenen="Okuma sürecindeki güçlü yanları, güçlükleri, başa çıkma yollarını ve sonraki okuma için uyarlama kararlarını içeren en az 8 cümlelik öz yansıtma yazısı.", cevap_mm=120))
bitir(6, K, MET, H, "T6_O27", "Okumada Öz Yansıtma", S, O, kok)
