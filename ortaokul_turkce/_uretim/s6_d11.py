"""6 · T.D.6.11 · Dinlediğindeki/izlediğindeki unsurları sınıflandırabilme · Test 01 (20) + OYSS 01 (5)."""
import sys; sys.path.insert(0, "/mnt/project-files/ortaokul_turkce/_calisma/gen5")
from ortak5 import *
K = "T.D.6.11"; MET = "Dinlediğindeki/izlediğindeki unsurları sınıflandırabilme"
H = "2. Tema Bağımsızlık Yolu · 6-12. hafta · dinlediğindeki unsurları sınıflandırma"
ETIKETLI = {}
TARIF = {
 "V01": "On iki kart, üç sıra: üst sıra kağnı, top, mermi, çadır; orta sıra telgraf, gazete, mektup, kale; alt sıra siper, radyo, tren, kamp çadırı.",
 "V02": "Dağınık dokuz nesne: kağnı, tren, at, telgraf, mektup, gazete, top, kalkan, ok-yay; altta başlıklarında tekerlek, zarf ve kalkan simgesi olan üç boş kutu.",
 "V03": "Sekiz yüz kartı, iki sıra: üst sıra coşku, hüzün, öfke, umut; alt sıra korku, gurur, özlem, kararlılık.",
 "V04": "Dokuz görsel kart, üç sıra: üst sıra ova, okul, köy; orta sıra buğday tarlası, çınar, anne; alt sıra uzay roketi, futbol topu, Selanik'teki Atatürk'ün doğduğu ev.",
 "V05": "Daire grafik: 30 öğrencinin videoda en çok etkilendiği bölüm: ahırdan kaçış 6, kar yolculuğu 9, cepheye varış 12, son sahne 3.",
}
kok, SET, V, W = kur(6, K, TARIF, ETIKETLI)
R = "Görseli inceleyiniz.\n\n"
KR = "Kartlar, izlenen bir belgeselde görülen nesnelerdir. Üst sırada soldan sağa kağnı, top, mermi, çadır; orta sırada telgraf, gazete, mektup, kale; alt sırada siper, radyo, tren, kamp çadırı vardır.\n\n"
SP = "Bir dinleme metninde geçen dokuz nesne dağınık olarak verilmiştir: kağnı, tren, at, telgraf, mektup, gazete, top, kalkan, ok-yay. Altta üç kutu vardır: 1. kutunun başlığında tekerlek (taşıma), 2. kutunun başlığında zarf (haberleşme), 3. kutunun başlığında kalkan (savunma) simgesi bulunur.\n\n"
YZ = "Dinlenen bir şiirdeki duygular yüz kartlarıyla gösterilmiştir. Üst sırada soldan sağa coşku, hüzün, öfke, umut; alt sırada korku, gurur, özlem, kararlılık kartları vardır.\n\n"
VT = "Öğrenciler \"Vatan\" konulu bir söyleşiyi dinledikten sonra dokuz kartı incelemiştir. Üst sırada soldan sağa ova, okul, köy; orta sırada buğday tarlası, çınar, anne; alt sırada uzay roketi, futbol topu ve Atatürk'ün Selanik'te doğduğu ev vardır.\n\n"
G1 = "Daire grafikte, \"Cepheye Koşan At\" videosunu izleyen 30 öğrencinin en çok etkilendiği bölüm verilmiştir."
S = []
S.append(Q("K", ["görselli", "kartlar", "gruplama"], "resim", R + KR + "<b>Kartlardaki nesnelerden haberleşme aracı olanlar hangileridir?</b>",
  ["Telgraf, gazete, mektup, radyo", "Kağnı, tren, top, mermi", "Çadır, kale, siper, kamp çadırı", "Telgraf, tren, kale, top"], "A", "Ölçüte göre gruplama yapılır.", "Bilgi ileten araçlar telgraf, gazete, mektup ve radyodur.", "Doğru cevap A'dır.",
  {"B": "Karıştırılan kavram: taşıma ve savaş araçlarıdır.", "C": "Karıştırılan kavram: barınma ve korunma yerleridir.", "D": "Karıştırılan kavram: gruplar karışmıştır."}, beceri="ölçüte göre gruplama", mantik="K10 gruplama", **V("V01")))
S.append(Q("O", ["görselli", "kartlar", "dışarıda kalan"], "resim", R + KR + "<b>\"Kağnı, tren\" ile aynı gruba girmeyen nesne hangisidir?</b>",
  ["Siper", "Kağnı", "Tren", "Hiçbiri; hepsi aynı gruptadır"], "A", "Gruba uymayan öge, ortak özelliği taşımayandır.", "Kağnı ve tren taşıma aracıdır; siper korunma yeridir.", "Doğru cevap A'dır.",
  {"B": "Ters ilişki: taşıma aracıdır.", "C": "Ters ilişki: taşıma aracıdır.", "D": "Ters ilişki: siper uymaz."}, beceri="dışarıda kalanı bulma", mantik="K10b dışarıda kalan", sabit_sira=True, **V("V01")))
S.append(Q("Z", ["görselli", "kartlar", "ölçüt"], "resim", R + KR + "Bir öğrenci kartları şöyle gruplamıştır: 1. grup çadır, kale, siper, kamp çadırı; 2. grup top, mermi.\n\n<b>Öğrencinin bu gruplamada kullandığı ölçütler sırasıyla hangisidir?</b>",
  ["Barınma ve korunma yerleri - savaş araç gereçleri", "Taşıma araçları - haberleşme araçları", "Haberleşme araçları - barınma yerleri", "Savaş araç gereçleri - taşıma araçları"], "A", "Gruplamadan ölçüt çıkarılır.", "Çadır, kale ve siper korunma yeri; top ve mermi savaş gerecidir.", "Doğru cevap A'dır.",
  {"B": "Karıştırılan kavram: gruplarda bu araçlar yoktur.", "C": "Karıştırılan kavram: haberleşme aracı yoktur.", "D": "Ters ilişki: sıra terstir ve taşıma yoktur."}, beceri="ölçütü belirleme", mantik="K4 çıkarım", **V("V01")))
S.append(Q("O", ["görselli", "kutular", "sınıflama"], "resim", R + SP + "<b>Nesneler kutulara doğru yerleştirildiğinde zarf simgeli kutuya hangileri girer?</b>",
  ["Telgraf, mektup, gazete", "Kağnı, tren, at", "Top, kalkan, ok-yay", "Mektup, at, kalkan"], "A", "Kutu başlığındaki simge ölçüttür.", "Zarf haberleşmeyi simgeler.", "Doğru cevap A'dır.",
  {"B": "Karıştırılan kavram: tekerlekli kutudur.", "C": "Karıştırılan kavram: kalkanlı kutudur.", "D": "Karıştırılan kavram: gruplar karışmıştır."}, beceri="simgeye göre sınıflama", mantik="K5 sınıflama", **V("V02")))
S.append(Q("K", ["görselli", "kutular", "uygulama"], "resim", R + SP + "<b>Kutuların her birine eşit sayıda nesne yerleştirildiğinde tekerlek simgeli kutuya giren nesnelerden biri hangisidir?</b>",
  ["At", "Kalkan", "Gazete", "Ok-yay"], "A", "Ölçüt taşıma olduğunda canlı ögeler de bu gruba girebilir.", "Kağnı, tren ve at taşımada kullanılır.", "Doğru cevap A'dır.",
  {"B": "Karıştırılan kavram: savunma grubudur.", "C": "Karıştırılan kavram: haberleşme grubudur.", "D": "Karıştırılan kavram: savunma grubudur."}, beceri="ölçütü uygulama", mantik="K7 uygulama", **V("V02")))
S.append(Q("O", ["görselli", "duygu", "sınıflama"], "resim", R + YZ + "<b>Kartlardaki duygulardan olumlu olanlar hangileridir?</b>",
  ["Coşku, umut, gurur, kararlılık", "Hüzün, öfke, korku, özlem", "Coşku, hüzün, umut, korku", "Gurur, öfke, özlem, umut"], "A", "Duygular olumlu ve olumsuz olarak sınıflandırılır.", "Coşku, umut, gurur ve kararlılık olumlu duygulardır.", "Doğru cevap A'dır.",
  {"B": "Ters ilişki: olumsuz duygulardır.", "C": "Karıştırılan kavram: hüzün ve korku olumsuzdur.", "D": "Karıştırılan kavram: öfke ve özlem olumsuz kabul edilir."}, beceri="duygu sınıflama", mantik="K6 duygu", **V("V03")))
S.append(Q("K", ["görselli", "duygu", "olumsuz"], "resim", R + YZ + "Şiirin ilk kıtasında düşmanın yurda girişi, son kıtasında zaferin sevinci anlatılmaktadır.\n\n<b>Aşağıdaki duygulardan hangisinin şiirin <u>son kıtasında</u> yer alması beklenmez?</b>",
  ["Korku", "Coşku", "Gurur", "Umut"], "A", "Duygular metnin bölümüne göre sınıflandırılır.", "Zafer sevinci coşku, gurur ve umutla ilgilidir; korku ilk kıtaya uyar.", "Doğru cevap A'dır.",
  {"B": "Ters ilişki: zafere uygundur.", "C": "Ters ilişki: zafere uygundur.", "D": "Ters ilişki: zafere uygundur."}, beceri="bölüme göre duygu", mantik="K3 olumsuz", sabit_sira=True, **V("V03")))
S.append(Q("Z", ["görselli", "vatan", "ortak özellik"], "resim", R + VT + "<b>Kartlardan hangisi \"vatan\" kavramını çağrıştıranlar grubunun dışında kalır?</b>",
  ["Uzay roketi", "Çınar", "Buğday tarlası", "Okul"], "A", "Ortak özelliğe göre gruplama yapılır.", "Ova, köy, okul, tarla, çınar, anne ve Atatürk'ün evi vatanla ilişkilidir; roket bu bağlamda yer almaz.", "Doğru cevap A'dır.",
  {"B": "Ters ilişki: kök ve süreklilik simgesidir.", "C": "Ters ilişki: toprak ve bereket simgesidir.", "D": "Ters ilişki: yurdun geleceğini simgeler."}, beceri="dışarıda kalanı bulma", mantik="K2 belirleme", **V("V04")))
S.append(Q("O", ["görselli", "vatan", "alt grup"], "resim", R + VT + "<b>\"Vatan\"ı çağrıştıran kartlar, \"doğa ve toprak\" ile \"insan ve yapılar\" olarak iki gruba ayrıldığında \"doğa ve toprak\" grubunda hangileri yer alır?</b>",
  ["Ova, buğday tarlası, çınar", "Okul, köy, anne", "Futbol topu, roket, ova", "Atatürk'ün doğduğu ev, okul, çınar"], "A", "Bir grup alt gruplara ayrılabilir.", "Ova, tarla ve çınar doğaya ve toprağa aittir.", "Doğru cevap A'dır.",
  {"B": "Karıştırılan kavram: insan ve yapılardır.", "C": "Karıştırılan kavram: dışarıda kalanlar karışmıştır.", "D": "Karıştırılan kavram: gruplar karışmıştır."}, beceri="alt gruplama", mantik="K5b alt grup", **V("V04")))
S.append(Q("K", ["görselli", "vatan", "gerekçe"], "resim", R + VT + "<b>Bir öğrencinin futbol topu kartını \"vatan\" grubuna koymamasının en uygun gerekçesi hangisidir?</b>",
  ["Futbol topunun söyleşide anlatılan vatan kavramıyla doğrudan bir ilişkisinin bulunmaması", "Futbol topunun yuvarlak olması", "Futbol topunun renklerinin az olması", "Futbol topunun en alt sırada yer alması"], "A", "Sınıflama gerekçesi ölçüte dayanmalıdır.", "Ölçüt vatanla ilişkidir.", "Doğru cevap A'dır.",
  {"B": "Doğru ama ilgisiz: biçim ölçüt değildir.", "C": "Doğru ama ilgisiz: renk ölçüt değildir.", "D": "Doğru ama ilgisiz: konum ölçüt değildir."}, beceri="sınıflama gerekçesi", mantik="K6b gerekçe", **V("V04")))
S.append(Q("O", ["grafikli", "etkilenme", "veri"], "grafik", G1 + "\n\n<b>Grafiğe göre öğrencilerin en çok etkilendiği bölüm hangisidir?</b>",
  ["Cepheye varış", "Kar yolculuğu", "Ahırdan kaçış", "Son sahne"], "A", "En büyük dilim okunur.", "Cepheye varış 12 öğrencidir.", "Doğru cevap A'dır.",
  {"B": "Grafik okuma hatası: 9'dur.", "C": "Grafik okuma hatası: 6'dır.", "D": "Ters ilişki: en azdır."}, beceri="grafik okuma", mantik="K12 grafik", **V("V05")))
S.append(Q("Z", ["grafikli", "etkilenme", "hesap"], "grafik", G1 + "\n\n<b>Cepheye varış bölümünden etkilenen öğrenciler sınıfın yüzde kaçıdır?</b>",
  ["%40", "%12", "%30", "%50"], "A", "Değer toplama oranlanır.", "12 ÷ 30 = 0,4 → %40", "Doğru cevap A'dır.",
  {"B": "Karıştırılan kavram: öğrenci sayısıdır.", "C": "Karıştırılan kavram: kar yolculuğunun yüzdesidir.", "D": "İşlem hatası: oran yanlıştır."}, beceri="yüzde hesabı", mantik="K15 hesap", **V("V05")))
S.append(Q("K", ["grafikli", "etkilenme", "öncüllü"], "grafik", G1 + "\n\nI. Yolculukla ilgili bölümlerden (ahırdan kaçış ve kar yolculuğu) etkilenenler 15 kişidir.\nII. Son sahneden etkilenen öğrenci sayısı en azdır.\nIII. Öğrencilerin yarısından fazlası kar yolculuğundan etkilenmiştir.\n\n<b>Numaralanmış yargılardan hangileri grafikle desteklenir?</b>",
  ["I ve II", "Yalnız I", "II ve III", "I, II ve III"], "A", "Yargılar grafik değerleriyle sınanır.", "6 + 9 = 15 (I); son sahne 3 (II); 9 < 15 (III yanlış).", "Doğru olanlar I ve II'dir.",
  {"B": "Eksik adım: II de doğrudur.", "C": "Aşırı genelleme: III yanlıştır.", "D": "Aşırı genelleme: III yanlıştır."}, beceri="grafik yorumu", mantik="K1 öncüllü", sabit_sira=True, **V("V05")))
S.append(Q("Z", ["metin", "bağlam", "uzun şıklı"], "metin", "Bir radyo programında Kurtuluş Savaşı'nda cepheye yardım eden kişiler anlatılmıştır: Şerife Bacı kağnıyla cephane taşımış, Halide Edib konuşmalarıyla halkı mücadeleye çağırmış, Kara Fatma cephede savaşmış, bir köy öğretmeni ise köylülere gazeteden cepheden gelen haberleri okumuştur.\n\n<b>Programdaki kişiler cepheye katkılarının türüne göre sınıflandırıldığında hangisi doğru olur?</b>",
  ["Cephede doğrudan savaşan: Kara Fatma · Taşımayla destek olan: Şerife Bacı · Söz ve haberle destek olanlar: Halide Edib, köy öğretmeni", "Cephede doğrudan savaşanlar: Şerife Bacı, Halide Edib · Taşımayla destek olan: köy öğretmeni · Söz ve haberle destek olan: Kara Fatma", "Hepsi cephede doğrudan savaşmıştır; aralarında bir fark yoktur.", "Taşımayla destek olanlar: Kara Fatma, Halide Edib · Söz ve haberle destek olanlar: Şerife Bacı, köy öğretmeni"], "A", "Kişiler ortak özelliklerine göre gruplanır.", "Savaşma, taşıma ve haber/söz katkıları farklı türlerdir.", "Doğru cevap A'dır.",
  {"B": "Karıştırılan kavram: kişiler yanlış gruplanmıştır.", "C": "Aşırı genelleme: katkılar farklıdır.", "D": "Karıştırılan kavram: kişiler yanlış gruplanmıştır."}, beceri="kişileri sınıflama", mantik="K14 uzun şıklı", baglam=True))
S.append(Q("O", ["metin", "bağlam", "boşluk"], "metin", "\"Dinlediğim belgeselde geçen hayvanları sınıflandırdım: deve, at ve öküzü ---- grubuna; kartal, güvercin ve şahini ise kuşlar grubuna yerleştirdim.\"\n\n<b>Bu cümlede boş bırakılan yere hangisi getirilmelidir?</b>",
  ["yük taşıyan hayvanlar", "uçan hayvanlar", "suda yaşayan hayvanlar", "evcil kuşlar"], "A", "Grubun adı, ögelerin ortak özelliğidir.", "Deve, at ve öküz yük taşımada kullanılır.", "Doğru cevap A'dır.",
  {"B": "Ters ilişki: uçmazlar.", "C": "Ters ilişki: karada yaşarlar.", "D": "Ters ilişki: kuş değildir."}, beceri="grup adını belirleme", mantik="K8 boşluk", baglam=True))
S.append(Q("K", ["metin", "sınıflama", "ayırt etme"], "metin", "Dinlenen bir şiirde geçen sözcükler: bayrak, toprak, şehit, vatan, ezan, futbol\n\n<b>Bu sözcüklerden hangisi diğerleriyle aynı anlam alanında (millî değerler) <u>değildir</u>?</b>",
  ["Futbol", "Bayrak", "Şehit", "Ezan"], "A", "Ortak anlam alanına uymayan öge bulunur.", "Bayrak, toprak, şehit, vatan ve ezan millî-manevi değerlerdir; futbol bir spordur.", "Doğru cevap A'dır.",
  {"B": "Ters ilişki: millî değerdir.", "C": "Ters ilişki: millî değerdir.", "D": "Ters ilişki: manevi değerdir."}, beceri="anlam alanı", mantik="Tip3d ayırt etme", sabit_sira=True))
S.append(Q("O", ["metin", "sınıflama", "eşleştirme"], "metin", "Bir belgeselde geçen ögeler: harita, pusula, dürbün, kağnı, telgraf, mektup\n\nI. Yön bulma   a) Kağnı\nII. Haber iletme   b) Pusula, harita\nIII. Yük taşıma   c) Telgraf, mektup\n\n<b>Gruplar ve ögeler doğru eşleştirildiğinde hangisi elde edilir?</b>",
  ["I-b, II-c, III-a", "I-a, II-b, III-c", "I-c, II-a, III-b", "I-b, II-a, III-c"], "A", "Ögeler işlevlerine göre gruplanır.", "Pusula ve harita yön bulmak, telgraf ve mektup haber iletmek, kağnı yük taşımak içindir.", "Doğru cevap A'dır.",
  {"B": "Karıştırılan kavram: sıra eşleştirilmiştir.", "C": "Karıştırılan kavram: işlevler karışmıştır.", "D": "Karıştırılan kavram: II ve III karışmıştır."}, beceri="işleve göre eşleştirme", mantik="Tip3k eşleştirme", sabit_sira=True))
S.append(Q("Z", ["metin", "ölçüt", "kavram"], "metin", "<b>Dinlenen bir metindeki ögeleri sınıflandırırken yapılması gereken ilk iş hangisidir?</b>",
  ["Gruplamanın hangi ölçüte göre yapılacağını belirlemek", "Ögeleri alfabetik sıraya koymak", "Ögelerin sayısını tahmin etmek", "En sevilen ögeyi seçmek"], "A", "Sınıflama, bir ölçüte göre yapılır.", "Ölçüt belirlenmeden doğru gruplama yapılamaz.", "Doğru cevap A'dır.",
  {"B": "Doğru ama ilgisiz: sıralama sınıflama değildir.", "C": "Doğru ama ilgisiz: sayma sınıflama değildir.", "D": "Doğru ama ilgisiz: beğeni ölçüt değildir."}, beceri="sınıflama ilkesi", mantik="K11 kavram"))
S.append(Q("O", ["metin", "sınıflama", "çapraz"], "metin", "Dinlenen bir hikâyedeki kişiler: Ali (öğrenci, köyde yaşıyor), Zeynep (öğrenci, şehirde yaşıyor), Hasan Usta (marangoz, köyde yaşıyor), Elif Hanım (öğretmen, şehirde yaşıyor).\n\n<b>Kişiler hem \"öğrenci olma\" hem de \"köyde yaşama\" ölçütüne göre sınıflandırıldığında her iki ölçüte de uyan kişi kimdir?</b>",
  ["Ali", "Zeynep", "Hasan Usta", "Elif Hanım"], "A", "İki ölçüt birlikte uygulandığında ikisini de taşıyan öge bulunur.", "Ali hem öğrenci hem köyde yaşamaktadır.", "Doğru cevap A'dır.",
  {"B": "Eksik adım: şehirde yaşamaktadır.", "C": "Eksik adım: öğrenci değildir.", "D": "Ters ilişki: iki ölçüte de uymaz."}, beceri="iki ölçütle sınıflama", mantik="K4b ölçüt", sabit_sira=True, baglam=True))
S.append(Q("K", ["metin", "sınıflama", "üretme"], "metin", "Dinlenen bir belgeselde şu yiyecekler geçmektedir: elma, peynir, armut, yoğurt, üzüm, süt.\n\n<b>Bu yiyecekler iki gruba ayrılırken kullanılabilecek en uygun ölçüt ve gruplar hangisidir?</b>",
  ["Kaynağı: meyveler (elma, armut, üzüm) - süt ürünleri (peynir, yoğurt, süt)", "Rengi: kırmızılar - sarılar", "Fiyatı: ucuzlar - pahalılar", "Harf sayısı: kısalar - uzunlar"], "A", "Ölçüt, ögelerin anlamlı bir ortak özelliği olmalıdır.", "Meyveler ve süt ürünleri açık bir ayrım oluşturur.", "Doğru cevap A'dır.",
  {"B": "Doğru ama ilgisiz: renkler belirsizdir.", "C": "Doğru ama ilgisiz: belgeselde fiyat yoktur.", "D": "Doğru ama ilgisiz: anlamsız bir ölçüttür."}, beceri="ölçüt ve grup üretme", mantik="K13 içerik üretme", baglam=True))
O = []
O.append(M("K", "resim", R + KR.strip(),
  [("a", "Kartlardaki nesneleri taşıma ve haberleşme gruplarına ayırınız.", "Taşıma: kağnı, tren · Haberleşme: telgraf, gazete, mektup, radyo", 6),
   ("b", "Kalan nesneleri sizin belirleyeceğiniz bir ölçüte göre gruplayıp ölçütü yazınız.", "Örnek: Korunma-barınma: çadır, kale, siper, kamp çadırı · Savaş gereci: top, mermi", 6)],
  "a ve b doğru: 12 puan.", "a 6; b'de ölçüt 2, gruplar 4 puan.", "Gruplama yapılamamış.", **W("V01")))
O.append(M("O", "resim", R + YZ.strip(),
  [("a", "Kartlardaki duyguları olumlu ve olumsuz olarak sınıflandırınız.", "Olumlu: coşku, umut, gurur, kararlılık · Olumsuz: hüzün, öfke, korku, özlem", 6),
   ("b", "Zafer anlatan bir şiirde hangi duyguların ağır basacağını gerekçesiyle yazınız.", "Coşku, gurur ve umut; zafer sevinç ve gelecek umudu verir.", 6)],
  "a ve b doğru: 12 puan.", "a 6; b 6 puan.", "Sınıflama yapılamamış.", **W("V03")))
O.append(M("O", "grafik", G1,
  [("a", "Bölümleri en çok etkilenilenden en aza doğru sıralayınız.", "Cepheye varış (12), kar yolculuğu (9), ahırdan kaçış (6), son sahne (3)", 6),
   ("b", "Bölümleri \"yolculuk öncesi-yolculuk\" ve \"varış-son\" olarak iki gruba ayırıp her grubun toplamını yazınız.", "Kaçış + yolculuk = 15 · Varış + son sahne = 15", 6)],
  "a ve b doğru: 12 puan.", "a 6; b 6 puan.", "Grafik okunamamış.", **W("V05")))
O.append(M("Z", "resim", R + VT.strip(),
  [("a", "\"Vatan\" kavramını çağrıştırmayan kartları yazınız.", "Uzay roketi, futbol topu", 5),
   ("b", "Vatanı çağrıştıran kartları iki alt gruba ayırıp ölçütünüzü yazınız.", "Doğa ve toprak: ova, buğday tarlası, çınar · İnsan ve yapılar: okul, köy, anne, Atatürk'ün doğduğu ev", 6)],
  "a ve b doğru: 11 puan.", "a 5; b'de ölçüt 2, gruplar 4 puan.", "Sınıflama yapılamamış.", **W("V04")))
O.append(M("Z", "metin", "\"Bağımsızlık Yolu\" temasında izlediğiniz ya da dinlediğiniz bir belgesel, film veya hikâyeyi düşününüz. İçerikte geçen kişileri, nesneleri ve duyguları belirleyip sınıflandıran bir yazı yazınız. Yazınızda en az iki ölçüt belirleyiniz, her ölçüte göre oluşturduğunuz grupları ve gruplara giren ögeleri açıklayınız. Yazınız en az 8 cümle olsun.",
  [], "Ölçütlerin tamamı: 53 puan.", "İçeriğin tanıtılması 6; en az iki ölçüt (her biri 6) 12; grupların doğru oluşturulması 15; ögelerin açıklanması 10; en az 8 cümle 4; yazım-noktalama 6.", "Yazı yazılmamış.",
  puan=53, beklenen="Dinlenen/izlenen içerikteki ögeleri en az iki ölçüte göre gruplandırıp açıklayan en az 8 cümlelik yazı.", cevap_mm=120))
bitir(6, K, MET, H, "T6_D11", "Dinlediğindeki Unsurları Sınıflandırma", S, O, kok)
