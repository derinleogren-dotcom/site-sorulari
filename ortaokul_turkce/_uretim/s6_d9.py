"""6 · T.D.6.9 · Dinlediğini/izlediğini kendi içinde karşılaştırabilme · Test 01 (20) + OYSS 01 (5)."""
import sys; sys.path.insert(0, "/mnt/project-files/ortaokul_turkce/_calisma/gen5")
from ortak5 import *
K = "T.D.6.9"; MET = "Dinlediğini/izlediğini kendi içinde karşılaştırabilme"
H = "2. Tema Bağımsızlık Yolu · 6-12. hafta · dinlediğini kendi içinde karşılaştırma"
GK = "/mnt/project-files/gorseller/turkce/6/T.D.6.9/"
ETIKETLI = {"V04": None}
TARIF = {
 "V01": "Bölünmüş ekran: solda çadır, kale, iki at; sağda siper, top ve asker; iki yarının üstünde aynı bayrak.",
 "V02": "Karşılaştırma tablosu; sütunlar hız (ok), yük (sandık), karlı yol (kar tanesi): at 3 ok, 1 sandık, tik; kağnı 1 ok, 3 sandık, tik; tren 3 ok, 3 sandık, çarpı.",
 "V03": "Venn şeması: sol dairede çadır, at, ok-yay; sağ dairede top, kağnı, siper; ortak alanda bayrak ve asker.",
 "V04": "İki numaralı kare: 1'de karanlık ahırda tek başına soluk renkli at; 2'de cephede sırtında bayrak örtüsü olan at, iki yanında asker.",
 "V05": "Duygu çizelgesi: üst satırda üzgün, kaygılı, kararlı yüz; alt satırda kararlı, gülümseyen, coşkulu yüz; aralarında aşağı doğru ok.",
 "G01": "Sütun grafik: belgeselde 1. ve 2. haftada kağnıyla ve atla taşınan sandık sayısı: kağnı 1. hafta 30, kağnı 2. hafta 45, at 1. hafta 15, at 2. hafta 10.",
}
kok, SET, V, W = kur(6, K, TARIF, ETIKETLI)
bar(GK + "T6_D9_G01.png", ["Kağnı\n1. hafta", "Kağnı\n2. hafta", "At\n1. hafta", "At\n2. hafta"], [30, 45, 15, 10], "Cepheye taşınan sandık sayısı", 50, "Sandık sayısı")
R = "Görseli inceleyiniz.\n\n"
BE = "Bir belgeselin iki bölümü bölünmüş ekranda gösterilmektedir: sol yarıda 1071 Malazgirt (çadır, kale, atlar), sağ yarıda 1922 Büyük Taarruz (siper, top, asker). İki yarının üstünde aynı bayrak bulunmaktadır.\n\n"
TB = "Belgeselde anlatılan taşıma yolları tabloda karşılaştırılmıştır. Ok sayısı hızı, sandık sayısı taşıyabildiği yükü, tik ya da çarpı karlı yolda kullanılıp kullanılamayacağını gösterir. At: 3 ok, 1 sandık, tik. Kağnı: 1 ok, 3 sandık, tik. Tren: 3 ok, 3 sandık, çarpı.\n\n"
VN = "Venn şemasında sol daire 1071'i, sağ daire 1922'yi göstermektedir. Sol dairede yalnızca çadır, at ve ok-yay; sağ dairede yalnızca top, kağnı ve siper; iki dairenin ortak alanında bayrak ve asker vardır.\n\n"
AT = "Videonun başında (1. kare) at karanlık bir ahırda tek başına, soluk renklerle gösterilmiştir. Sonunda (2. kare) at cephededir; sırtında bayrak örtüsü vardır ve iki yanında askerler durmaktadır.\n\n"
DC = "Dinlenen bir şiirin iki kıtasındaki duygular çizelgeye dökülmüştür. 1. kıta için üzgün, kaygılı ve kararlı; 2. kıta için kararlı, umutlu ve coşkulu yüz ifadeleri seçilmiştir. İki satır arasında aşağı doğru bir ok vardır.\n\n"
G1 = "Grafikte, izlenen belgeselde anlatılan bir köyden cepheye 1. ve 2. haftada kağnıyla ve atla taşınan sandık sayıları verilmiştir."
S = []
S.append(Q("K", ["görselli", "bölünmüş ekran", "benzerlik"], "resim", R + BE + "<b>Belgeselin iki bölümünde ortak olan öge ve bu ortaklığın anlamı hangisidir?</b>",
  ["Bayrak; iki dönemde de aynı vatan için mücadele edilmiştir.", "Kale; iki dönemde de kaleler kuşatılmıştır.", "Top; iki dönemde de toplar kullanılmıştır.", "At; iki dönemde de yalnızca atlı birlikler savaşmıştır."], "A", "Karşılaştırmada ortak öge anlamı taşır.", "Bayrak iki yarının üstünde de vardır.", "Doğru cevap A'dır.",
  {"B": "Ters ilişki: kale yalnız soldadır.", "C": "Ters ilişki: top yalnız sağdadır.", "D": "Ters ilişki: at yalnız soldadır."}, beceri="ortak ögeyi bulma", mantik="K5 benzerlik", **V("V01")))
S.append(Q("O", ["görselli", "bölünmüş ekran", "farklılık"], "resim", R + BE + "<b>İki bölüm arasındaki temel farklılık hangisidir?</b>",
  ["Savaşta kullanılan araç ve yöntemlerin değişmesi", "Bayrağın değişmesi", "Mücadele edilen vatanın değişmesi", "İki bölümün de aynı yılı anlatması"], "A", "Farklılıklar karşılaştırılan ögelerden bulunur.", "Ok-yay ve atlar yerini top ve sipere bırakmıştır.", "Doğru cevap A'dır.",
  {"B": "Ters ilişki: bayrak aynıdır.", "C": "Ters ilişki: vatan aynıdır.", "D": "Ters ilişki: yıllar farklıdır."}, beceri="farklılığı bulma", mantik="K2 değişim", **V("V01")))
S.append(Q("K", ["görselli", "tablo", "okuma"], "resim", R + TB + "<b>Tabloya göre hem hızlı hem çok yük taşıyabilen ama karlı yolda kullanılamayan araç hangisidir?</b>",
  ["Tren", "Kağnı", "At", "Kağnı ve at"], "A", "Tablo satır satır karşılaştırılır.", "Tren 3 ok, 3 sandık ve çarpıdır.", "Doğru cevap A'dır.",
  {"B": "Karıştırılan kavram: yavaştır.", "C": "Karıştırılan kavram: az yük taşır.", "D": "Ters ilişki: karlı yolda kullanılır."}, beceri="tablo okuma", mantik="K10 tablo", sabit_sira=True, **V("V02")))
S.append(Q("O", ["görselli", "tablo", "karşılaştırma"], "resim", R + TB + "<b>At ile kağnı karşılaştırıldığında hangi sonuca ulaşılır?</b>",
  ["At daha hızlı, kağnı daha çok yük taşır; ikisi de karlı yolda kullanılabilir.", "Kağnı daha hızlı, at daha çok yük taşır.", "İkisi de aynı hızda ve aynı yükü taşır.", "At karlı yolda kullanılamaz."], "A", "İki öge tüm ölçütlerde karşılaştırılır.", "At 3 ok-1 sandık, kağnı 1 ok-3 sandık; ikisi de tikli.", "Doğru cevap A'dır.",
  {"B": "Ters ilişki: tersi doğrudur.", "C": "Ters ilişki: değerler farklıdır.", "D": "Ters ilişki: at tiklidir."}, beceri="iki ögeyi karşılaştırma", mantik="Tip2 karşılaştırma", **V("V02")))
S.append(Q("Z", ["görselli", "tablo", "çıkarım"], "resim", R + TB + "Belgeselde, kışın demir yollarının karla kapandığı dağlık bölgelerde cepheye cephanenin en çok kağnılarla taşındığı anlatılmaktadır.\n\n<b>Tabloya göre bunun en önemli nedeni nedir?</b>",
  ["Kağnının hem karlı yolda kullanılabilmesi hem de çok yük taşıyabilmesi", "Kağnının en hızlı araç olması", "Atın hiç yük taşıyamaması", "Trenin az yük taşıması"], "A", "Tablodaki birden çok ölçüt birlikte değerlendirilir.", "Tren karlı yolda kullanılamaz; at az yük taşır; kağnı ikisini de karşılar.", "Doğru cevap A'dır.",
  {"B": "Ters ilişki: kağnı en yavaştır.", "C": "Aşırı genelleme: at 1 sandık taşır.", "D": "Ters ilişki: tren 3 sandık taşır."}, beceri="tablodan neden", mantik="K6 neden", **V("V02")))
S.append(Q("O", ["görselli", "Venn", "sınıflama"], "resim", R + VN + "<b>Venn şemasına göre yalnızca 1922'ye ait ögeler hangileridir?</b>",
  ["Top, kağnı ve siper", "Çadır, at ve ok-yay", "Bayrak ve asker", "At, kağnı ve bayrak"], "A", "Venn şemasında yalnız bir daireye ait ögeler ayrı alanda yer alır.", "Sağ dairenin ortak olmayan kısmında top, kağnı ve siper vardır.", "Doğru cevap A'dır.",
  {"B": "Karıştırılan kavram: 1071'e aittir.", "C": "Karıştırılan kavram: ortak alandır.", "D": "Karıştırılan kavram: alanlar karışmıştır."}, beceri="Venn okuma", mantik="K5b Venn", **V("V03")))
S.append(Q("Z", ["görselli", "Venn", "olumsuz"], "resim", R + VN + "<b>Venn şemasına göre aşağıdaki yargılardan hangisi <u>yanlıştır</u>?</b>",
  ["Kağnı iki dönemde de ortak bir ögedir.", "Bayrak iki dönemde de ortaktır.", "Ok-yay yalnızca 1071'e aittir.", "Siper yalnızca 1922'ye aittir."], "A", "Olumsuz soruda şemayla çelişen yargı bulunur.", "Kağnı yalnızca sağ dairededir.", "Doğru cevap A'dır.",
  {"B": "Ters ilişki: doğrudur.", "C": "Ters ilişki: doğrudur.", "D": "Ters ilişki: doğrudur."}, beceri="şemaya aykırı yargı", mantik="K3 olumsuz", **V("V03")))
S.append(Q("K", ["görselli", "değişim", "karakter"], "resim", R + AT + "<b>Videonun başı ve sonu karşılaştırıldığında atın durumundaki değişim en iyi hangisiyle açıklanır?</b>",
  ["Yalnızlık ve kederden, amacına ulaşmanın verdiği değere ve sevgiye", "Mutluluktan üzüntüye", "Cepheden ahıra dönüşe", "Özgürlükten esarete"], "A", "Değişim, başlangıç ve bitiş durumları karşılaştırılarak bulunur.", "Karanlık ve soluk renk yalnızlığı; bayrak örtüsü ve askerler değeri gösterir.", "Doğru cevap A'dır.",
  {"B": "Ters ilişki: değişim olumludur.", "C": "Ters ilişki: ahırdan cepheye gitmiştir.", "D": "Ters ilişki: değişim olumludur."}, beceri="karakter değişimi", mantik="K7 değişim", **V("V04")))
S.append(Q("O", ["görselli", "değişim", "ipucu"], "resim", R + AT + "<b>İki karedeki hangi görsel öge değişimi, atın durumunun değiştiğini en çok vurgular?</b>",
  ["Karanlık ve soluk renklerin yerini aydınlık ve canlı renklerin alması", "Atın boyunun uzaması", "Ahırın kapısının açılması", "Atın renginin beyazdan siyaha dönmesi"], "A", "Renk ve ışık değişimi duygu değişimini yansıtır.", "1. kare karanlık ve soluk, 2. kare aydınlık ve renklidir.", "Doğru cevap A'dır.",
  {"B": "Doğru ama ilgisiz: boy değişmemiştir.", "C": "Doğru ama ilgisiz: kapı gösterilmemiştir.", "D": "Ters ilişki: renk koyulaşmamıştır."}, beceri="görsel ipucu", mantik="K4c görsel ipucu", **V("V04")))
S.append(Q("Z", ["görselli", "duygu", "karşılaştırma"], "resim", R + DC + "<b>Şiirin iki kıtasındaki duygular karşılaştırıldığında hangi sonuca ulaşılır?</b>",
  ["Şiirde duygu, üzüntü ve kaygıdan umut ve coşkuya doğru değişmektedir.", "Şiirin iki kıtasında da aynı duygular vardır.", "Şiir coşkuyla başlayıp üzüntüyle bitmektedir.", "Şiirde hiçbir duygu yoktur."], "A", "Duygu karşılaştırmasında başlangıç ve bitiş duyguları incelenir.", "1. kıtada üzüntü ve kaygı, 2. kıtada umut ve coşku vardır.", "Doğru cevap A'dır.",
  {"B": "Ters ilişki: duygular değişmiştir.", "C": "Ters ilişki: sıra terstir.", "D": "Ters ilişki: duygular vardır."}, beceri="duygu değişimi", mantik="K6b duygu", **V("V05")))
S.append(Q("K", ["görselli", "duygu", "ortak"], "resim", R + DC + "<b>İki kıtada da ortak olan duygu hangisidir ve bu ortaklık neyi gösterir?</b>",
  ["Kararlılık; şair zor durumda da umutlu durumda da mücadeleden vazgeçmemektedir.", "Üzüntü; şair hiç umutlanmamıştır.", "Coşku; şair baştan sona coşkuludur.", "Kaygı; şair sürekli kaygılıdır."], "A", "Ortak duygu, metindeki değişmeyen tutumu gösterir.", "Kararlı yüz iki satırda da vardır.", "Doğru cevap A'dır.",
  {"B": "Ters ilişki: yalnız 1. kıtadadır.", "C": "Ters ilişki: yalnız 2. kıtadadır.", "D": "Ters ilişki: yalnız 1. kıtadadır."}, beceri="ortak duygu", mantik="K4b ortak öge", **V("V05")))
S.append(Q("O", ["grafikli", "taşıma", "veri"], "grafik", G1 + "\n\n<b>Grafiğe göre 1. haftadan 2. haftaya hangi araçla taşınan sandık sayısı artmıştır?</b>",
  ["Kağnı", "At", "İkisi de", "Hiçbiri"], "A", "Aynı aracın iki haftası karşılaştırılır.", "Kağnı 30'dan 45'e çıkmış, at 15'ten 10'a düşmüştür.", "Doğru cevap A'dır.",
  {"B": "Ters ilişki: azalmıştır.", "C": "Aşırı genelleme: at azalmıştır.", "D": "Ters ilişki: kağnı artmıştır."}, beceri="grafik okuma", mantik="K12 grafik", sabit_sira=True, **V("G01")))
S.append(Q("Z", ["grafikli", "taşıma", "hesap"], "grafik", G1 + "\n\n<b>2. haftada kağnıyla taşınan sandık sayısı, atla taşınanın kaç katıdır?</b>",
  ["4,5", "3", "2", "35"], "A", "Aynı haftanın değerleri oranlanır.", "45 ÷ 10 = 4,5", "Doğru cevap A'dır.",
  {"B": "Karıştırılan kavram: 1. hafta oranıdır.", "C": "İşlem hatası: oran yanlıştır.", "D": "Karıştırılan kavram: farktır."}, beceri="grafik hesap", mantik="K15 hesap", **V("G01")))
S.append(Q("K", ["metin", "bağlam", "uzun şıklı"], "metin", "Bir radyo programında anlatıcı önce şöyle der: \"Savaşın ilk yılında köylerde erkek kalmamıştı; tarlalar ekilmemiş, evlerde ocaklar sönmeye yüz tutmuştu.\" Programın sonunda ise şöyle der: \"Zaferden sonraki ilk baharda tarlalar yeniden ekildi; okulların bahçesinde çocuk sesleri yükseldi.\"\n\n<b>Programın başı ile sonu karşılaştırıldığında ulaşılan en kapsamlı yargı hangisidir?</b>",
  ["Savaşın yarattığı yoksulluk ve sessizliğin yerini, zaferle birlikte üretim, eğitim ve yaşam sevinci almıştır.", "Programın başında da sonunda da köylerin aynı biçimde boş ve sessiz olduğu anlatılmıştır.", "Programın başında köylerdeki okullar anlatılmış, sonunda ise tarlalarda çalışan askerlerden söz edilmiştir.", "Programın başında zaferden önceki bahar, sonunda ise savaşın ilk yılı anlatılmıştır."], "A", "Bir metnin bölümleri karşılaştırılarak değişim belirlenir.", "Başta ekilmeyen tarlalar ve sönen ocaklar; sonda ekilen tarlalar ve çocuk sesleri vardır.", "Doğru cevap A'dır.",
  {"B": "Ters ilişki: durum değişmiştir.", "C": "Karıştırılan kavram: bölümler karıştırılmıştır.", "D": "Ters ilişki: sıra terstir."}, beceri="bölümleri karşılaştırma", mantik="K14 uzun şıklı", baglam=True))
S.append(Q("O", ["metin", "bağlam", "boşluk"], "metin", "\"Dinlediğim hikâyenin başında Ali, arkadaşlarıyla konuşmaktan çekinen biriydi. Hikâyenin sonunda ise okul törenini sunacak kadar ---- .\"\n\n<b>Bu cümlede boş bırakılan yere aşağıdakilerden hangisi getirilmelidir?</b>",
  ["kendine güvenen biri olmuştu", "çekingen kalmaya devam etmişti", "konuşmayı tamamen bırakmıştı", "törene katılmak istemiyordu"], "A", "Karakterin başı ve sonu karşılaştırılarak değişim bulunur.", "Çekingenlikten tören sunuculuğuna geçiş özgüveni gösterir.", "Doğru cevap A'dır.",
  {"B": "Ters ilişki: değişim vardır.", "C": "Ters ilişki: tören sunmuştur.", "D": "Ters ilişki: tören sunmuştur."}, beceri="değişimi tamamlama", mantik="K8 boşluk", baglam=True))
S.append(Q("Z", ["metin", "karşılaştırma", "ayırt etme"], "metin", "Dinlenen belgeselde iki kahraman anlatılmaktadır: Kara Fatma ve Şerife Bacı. Kara Fatma cephede savaşmış, Şerife Bacı ise karlı yollarda kağnıyla cephane taşımıştır. İkisi de vatanını kurtarmak için büyük fedakârlık göstermiştir.\nI. İkisi de vatanı için fedakârlık göstermiştir.\nII. İkisi de cephede silahla savaşmıştır.\nIII. İkisi de Kurtuluş Savaşı'na katkı sunmuştur.\n\n<b>Numaralanmış yargılardan hangisi iki kahraman için ortak <u>değildir</u>?</b>",
  ["II", "I", "III", "I ve III"], "A", "Karşılaştırmada ortak ve farklı yönler ayrılır.", "Silahla savaşmak yalnızca Kara Fatma'ya aittir.", "Doğru cevap A'dır.",
  {"B": "Ters ilişki: ortaktır.", "C": "Ters ilişki: ortaktır.", "D": "Ters ilişki: ikisi de ortaktır."}, beceri="ortak olmayanı bulma", mantik="Tip3d ayırt etme", sabit_sira=True))
S.append(Q("O", ["metin", "karşılaştırma", "kavram"], "metin", "<b>Dinlenen bir metnin kendi içinde karşılaştırılmasında aşağıdakilerden hangisi yapılır?</b>",
  ["Metnin farklı bölümlerindeki kişi, olay ya da duyguların benzer ve farklı yönleri ortaya konur.", "Metin başka bir metinle karşılaştırılır.", "Metnin yazarının hayatı anlatılır.", "Metnin kaç dakika sürdüğü hesaplanır."], "A", "Kendi içinde karşılaştırma, tek metnin bölümleri arasında yapılır.", "Bölümler, kişiler ve duygular birbiriyle karşılaştırılır.", "Doğru cevap A'dır.",
  {"B": "Karıştırılan kavram: metinler arası karşılaştırmadır.", "C": "Doğru ama ilgisiz: karşılaştırma değildir.", "D": "Doğru ama ilgisiz: karşılaştırma değildir."}, beceri="kavramı tanımlama", mantik="K11 kavram"))
S.append(Q("Z", ["metin", "karşılaştırma", "eşleştirme"], "metin", "Dinlenen hikâyede iki kardeş anlatılmaktadır: Ahmet sabırlı ve planlı, Mehmet aceleci ve dağınıktır. Bir gün ikisine de aynı tarla verilir.\nI. Ahmet   a) Tarlayı aceleyle eker, sulamayı unutur.\nII. Mehmet   b) Toprağı hazırlar, tohumu zamanında eker.\n\n<b>Kardeşler, kişilik özelliklerine uygun davranışlarla eşleştirildiğinde ve sonuçlar karşılaştırıldığında hangisi elde edilir?</b>",
  ["I-b, II-a; Ahmet'in tarlası daha verimli olur.", "I-a, II-b; Mehmet'in tarlası daha verimli olur.", "I-b, II-a; iki tarla da aynı verimi verir.", "I-a, II-b; iki tarla da kurur."], "A", "Kişilik ve davranış eşleştirilip sonuçlar karşılaştırılır.", "Sabırlı Ahmet planlı eker; aceleci Mehmet sulamayı unutur.", "Doğru cevap A'dır.",
  {"B": "Ters ilişki: eşleştirme terstir.", "C": "Eksik adım: sonuçlar farklıdır.", "D": "Ters ilişki: eşleştirme terstir."}, beceri="kişi-davranış eşleştirme", mantik="Tip3k eşleştirme", sabit_sira=True))
S.append(Q("K", ["metin", "karşılaştırma", "öncüllü"], "metin", "Dinlenen söyleşide konuşmacı önce çocukluğunda köyünde okul olmadığını, okumak için her gün iki saat yürüdüğünü anlatır. Konuşmasının sonunda ise bugün aynı köyde iki okul, bir kütüphane ve bilgisayar sınıfı bulunduğunu söyler.\nI. Köydeki eğitim olanakları zamanla artmıştır.\nII. Konuşmacının çocukluğunda okula ulaşmak zordu.\nIII. Köyde bugün okul yoktur.\n\n<b>Numaralanmış yargılardan hangileri söyleşinin başı ile sonu karşılaştırıldığında doğrudur?</b>",
  ["I ve II", "Yalnız I", "II ve III", "I, II ve III"], "A", "Bölümler karşılaştırılarak yargılar sınanır.", "Okulsuzluktan iki okula geçilmiştir (I); iki saat yürümüştür (II); bugün iki okul vardır (III yanlış).", "Doğru olanlar I ve II'dir.",
  {"B": "Eksik adım: II de doğrudur.", "C": "Ters ilişki: III yanlıştır.", "D": "Ters ilişki: III yanlıştır."}, beceri="başı-sonu karşılaştırma", mantik="K1 öncüllü", sabit_sira=True))
S.append(Q("O", ["metin", "karşılaştırma", "üretme"], "metin", "Dinlenen bir masalda iki köy anlatılmaktadır: Birinci köyde herkes kendi işini düşünür, kimse komşusuna yardım etmez. İkinci köyde ise herkes birbirine yardım eder.\n\n<b>Masalın sonunda kıtlık geldiğinde iki köyün durumunu karşılaştıran en uygun cümle hangisidir?</b>",
  ["Yardımlaşan köy kıtlığı birlikte atlatırken, yardımlaşmayan köy zor durumda kalır.", "İki köy de kıtlıktan aynı biçimde etkilenir.", "Yardımlaşmayan köy kıtlığı daha kolay atlatır.", "İki köy de kıtlıktan hiç etkilenmez."], "A", "Karşılaştırma cümlesi, iki ögenin farkını sonuca bağlar.", "Masalın ana fikri dayanışmanın zorlukları aşmayı sağlamasıdır.", "Doğru cevap A'dır.",
  {"B": "Eksik adım: fark göz ardı edilmiştir.", "C": "Ters ilişki: tersi doğrudur.", "D": "Doğru ama ilgisiz: kıtlık etkiler."}, beceri="karşılaştırma cümlesi", mantik="K13 içerik üretme", baglam=True))
O = []
O.append(M("K", "resim", R + BE.strip(),
  [("a", "İki bölümdeki ortak ögeyi ve iki farklı ögeyi yazınız.", "Ortak: bayrak · Farklı: ok-yay/at (1071) ile top/siper (1922)", 6),
   ("b", "İki bölümün karşılaştırılmasından çıkan sonucu bir cümleyle yazınız.", "Silahlar ve yöntemler değişse de aynı vatan için mücadele edilmiştir.", 6)],
  "a ve b doğru: 12 puan.", "a'da ortak 2, farklılar 4; b 6 puan.", "Karşılaştırma yapılamamış.", **W("V01")))
O.append(M("O", "resim", R + TB.strip(),
  [("a", "At, kağnı ve treni hız ve yük açısından karşılaştırınız.", "Hız: at ve tren hızlı, kağnı yavaş · Yük: kağnı ve tren çok, at az", 6),
   ("b", "Karlı dağ yollarında cephane taşımak için en uygun aracı gerekçesiyle yazınız.", "Kağnı; hem karlı yolda kullanılabilir hem çok yük taşır.", 6)],
  "a ve b doğru: 12 puan.", "a 6; b'de araç 2, gerekçe 4 puan.", "Tablo karşılaştırılamamış.", **W("V02")))
O.append(M("O", "grafik", G1,
  [("a", "İki araçla taşınan sandık sayısındaki değişimi yazınız.", "Kağnı 30'dan 45'e arttı; at 15'ten 10'a azaldı.", 6),
   ("b", "Bu değişimin olası bir nedenini yazınız.", "Örnek: Kar yağışı arttıkça daha çok yük taşıyan kağnılara yönelinmiştir.", 6)],
  "a ve b doğru: 12 puan.", "a'da her değişim 3; b 6 puan.", "Grafik okunamamış.", **W("G01")))
O.append(M("Z", "resim", R + DC.strip(),
  [("a", "İki kıtadaki duyguları karşılaştırarak değişimi yazınız.", "1. kıta: üzüntü, kaygı, kararlılık → 2. kıta: kararlılık, umut, coşku; duygu olumsuzdan olumluya değişmiştir.", 5),
   ("b", "İki kıtada değişmeyen duyguyu ve bunun şiirin iletisine katkısını yazınız.", "Kararlılık; zorlukta da umutta da mücadele sürmektedir.", 6)],
  "a ve b doğru: 11 puan.", "a 5; b'de duygu 2, katkı 4 puan.", "Karşılaştırma yapılamamış.", **W("V05")))
O.append(M("Z", "metin", "İzlediğiniz ya da dinlediğiniz bir film, belgesel veya hikâyeyi düşününüz. Bu eserin başı ile sonunu karşılaştıran bir yazı yazınız. Yazınızda kahramanın, olayların geçtiği ortamın ve duyguların baştan sona nasıl değiştiğini; değişmeyen yönleri ve bu değişimin nedenlerini açıklayınız. Yazınız en az 8 cümle olsun.",
  [], "Ölçütlerin tamamı: 53 puan.", "Kahramandaki değişim 10; ortamdaki değişim 8; duygudaki değişim 8; değişmeyen yönler 8; değişimin nedenleri 9; en az 8 cümle 3; yazım-noktalama 7.", "Yazı yazılmamış.",
  puan=53, beklenen="Bir eserin başı ve sonunu kahraman, ortam ve duygu açısından karşılaştıran, değişmeyen yönleri ve değişimin nedenlerini açıklayan en az 8 cümlelik yazı.", cevap_mm=120))
bitir(6, K, MET, H, "T6_D9", "Dinlediğini Kendi İçinde Karşılaştırma", S, O, kok)
