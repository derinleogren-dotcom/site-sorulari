"""6 · T.D.6.4 · Dinlediğinde/izlediğinde geçen anlamını bilmediği söz varlığı unsurlarının anlamını tahmin edebilme · Test 01 (20) + OYSS 01 (5)."""
import sys; sys.path.insert(0, "/mnt/project-files/ortaokul_turkce/_calisma/gen5")
from ortak5 import *
K = "T.D.6.4"; MET = "Dinlediğinde/izlediğinde geçen anlamını bilmediği söz varlığı unsurlarının anlamını tahmin edebilme"
H = "1. Tema Dilimizin Zenginliği · 1-6. hafta · dinlerken bilinmeyen sözcüğün anlamını tahmin"
GK = "/mnt/project-files/gorseller/turkce/6/T.D.6.4/"
ETIKETLI = {}
TARIF = {
 "V01": "Televizyonda mutfak belgeseli: tezgâhta soldan sağa tahta kaşık, kepçe, delikli kevgir, çay kaşığı.",
 "V02": "Tablette dört bölme: sol üstte mavi zeminde lale desenli ebru, sağ üstte altın yaldızlı süsleme çerçevesi (tezhip), sol altta lale desenli tabak (çini), sağ altta renkli çiçek motifi.",
 "V03": "Televizyonda kilim belgeseli: nine dokuma tezgâhının başında; tezgâhta yarım kalmış desenli kilim; yanda sepette renkli yün yumakları.",
 "V04": "Projeksiyonda müze vitrini: soldan sağa çivi yazılı kil tablet, düzgün sarılmış papirüs rulosu, kurdeleyle bağlı parşömen.",
 "V05": "Televizyonda gece: tepede yarığı açık kubbeli gözlemevi, önünde büyük teleskop, teleskoba bakan önlüklü bilim insanı, gökyüzünde Satürn ve yıldızlar.",
 "V06": "Televizyonda kısa film: köy yolunda dede ve Can, yanlarında öküzlerin çektiği kağnı; altta alt yazı bandında bir sözcük sarı vurgulu.",
 "G01": "Sütun grafik: 6-D sınıfında bilinmeyen sözcüğün anlamını tahmin ederken en çok kullanılan ipucu: görüntü 11, cümlenin gelişi 9, sözcüğün kökü 5, konuşmacının jest ve mimikleri 3.",
}
kok, SET, V, W = kur(6, K, TARIF, ETIKETLI)
bar(GK + "T6_D4_G01.png", ["Görüntü", "Cümlenin\ngelişi", "Sözcüğün\nkökü", "Jest ve\nmimik"], [11, 9, 5, 3], "Anlam tahmininde kullanılan ipucu", 12, "Öğrenci sayısı")
R = "Görseli inceleyiniz.\n\n"
MU = "Belgeselde tezgâhta soldan sağa tahta kaşık, kepçe, delikli bir araç ve çay kaşığı görülmektedir. Anlatıcı şöyle der: \"Haşlanan makarnanın suyunu süzmek için kevgir kullanılır.\"\n\n"
SN = "Tabletteki dört bölmede sol üstte mavi zeminde lale desenli bir ebru, sağ üstte altın yaldızlı bir süsleme çerçevesi, sol altta lale desenli bir tabak, sağ altta renkli bir çiçek motifi vardır. Anlatıcı şöyle der: \"Ebru suyun üzerinde, tezhip altın yaldızla kâğıt üzerinde, çini ise toprağın fırınlanmasıyla yapılan sanatlarımızdandır.\"\n\n"
KL = "Belgeselde nine bir dokuma tezgâhının başında oturmakta, tezgâhta yarım kalmış desenli bir kilim, yanında sepette renkli yün yumakları bulunmaktadır. Anlatıcı şöyle der: \"Nine, tezgâhın başına geçti ve sepetteki yumaklardan kırmızı olanı alıp desene devam etti.\"\n\n"
MZ = "Projeksiyonda bir müze vitrininde soldan sağa üç eser görülmektedir: üzerinde çivi biçimli işaretler olan düz, kahverengi bir levha; tahta çubuklara düzgünce sarılmış bir rulo; kurdeleyle bağlanmış kıvrık bir yaprak. Anlatıcı şöyle der: \"İlk yazılar, kilden yapılan tabletlerin üzerine sivri bir çubukla kazınırdı.\"\n\n"
GZ = "Belgeselde gece bir tepede yarığı açık kubbeli bir yapı, önünde büyük bir teleskop ve teleskoba bakan bir bilim insanı görülmektedir; gökyüzünde Satürn ve yıldızlar vardır. Anlatıcı şöyle der: \"Bilim insanı bütün geceyi rasathanede, dev teleskobun başında Satürn'ü inceleyerek geçirdi.\"\n\n"
KF = "Kısa filmde köy yolunda dede ve Can, öküzlerin çektiği bir kağnının yanında yürümektedir. Alt yazıda şu cümle geçmektedir: \"Dede, yıllarca bu yollarda kendisiyle birlikte yürüyen öküzlerine 'yoldaşlarım' derdi.\" Cümledeki \"yoldaşlarım\" sözcüğü sarıyla vurgulanmıştır.\n\n"
G1 = "Grafikte, 6-D sınıfındaki öğrencilerin izledikleri bir belgeselde bilmedikleri sözcüklerin anlamını tahmin ederken en çok kullandıkları ipucu verilmiştir."
S = []
S.append(Q("K", ["görselli", "sözcük", "eşleştirme"], "resim", R + MU + "<b>\"Kevgir\" sözcüğü tezgâhtaki araçlardan hangisini karşılamaktadır?</b>",
  ["Soldan 3. araç", "Soldan 1. araç", "Soldan 2. araç", "Soldan 4. araç"], "A", "Bilinmeyen sözcük, görüntü ve cümle birlikte değerlendirilerek tahmin edilir.", "Suyu süzmek delik gerektirir; delikli araç soldan 3.'dür.", "Doğru cevap A'dır.",
  {"B": "Karıştırılan kavram: tahta kaşıktır.", "C": "Karıştırılan kavram: kepçedir.", "D": "Karıştırılan kavram: çay kaşığıdır."}, beceri="görselden anlam", mantik="K2 belirleme", sabit_sira=True, **V("V01")))
S.append(Q("O", ["görselli", "sözcük", "ipucu"], "resim", R + MU + "<b>\"Kevgir\" sözcüğünün anlamını tahmin etmeyi en çok sağlayan ipuçları hangileridir?</b>",
  ["Cümledeki \"süzmek\" sözcüğü ve aracın delikli olması", "Mutfağın penceresi ve perdeleri", "Araçların tezgâhta yan yana durması", "Anlatıcının sesinin yüksekliği"], "A", "Anlam tahmininde sözel ve görsel ipuçları birlikte kullanılır.", "Süzmek işlemi delikli bir araçla yapılır.", "Doğru cevap A'dır.",
  {"B": "Doğru ama ilgisiz: ortamı gösterir.", "C": "Doğru ama ilgisiz: ayırt edici değildir.", "D": "Doğru ama ilgisiz: anlamla ilgisizdir."}, beceri="ipucu belirleme", mantik="K4c görsel ipucu", **V("V01")))
S.append(Q("K", ["görselli", "sanat", "eşleştirme"], "resim", R + SN + "<b>Anlatıcının sözüne göre ebru, tezhip ve çini sözcükleri tabletteki hangi bölmelerle sırasıyla eşleşir?</b>",
  ["Sol üst - sağ üst - sol alt", "Sağ üst - sol üst - sol alt", "Sol alt - sağ üst - sol üst", "Sol üst - sol alt - sağ üst"], "A", "Tanımdaki ipuçları görsellerle eşleştirilir.", "Mavi zeminli ebru sol üstte, altın yaldızlı süsleme sağ üstte, fırınlanmış tabak sol alttadır.", "Doğru cevap A'dır.",
  {"B": "Karıştırılan kavram: ebru ve tezhip yer değiştirmiştir.", "C": "Karıştırılan kavram: ebru ve çini yer değiştirmiştir.", "D": "Karıştırılan kavram: tezhip ve çini yer değiştirmiştir."}, beceri="sözcük-görsel eşleştirme", mantik="Tip3k eşleştirme", sabit_sira=True, **V("V02")))
S.append(Q("O", ["görselli", "sanat", "anlam"], "resim", R + SN + "<b>Anlatıcının sözü ve görsel birlikte düşünüldüğünde \"çini\" sözcüğünün anlamı en çok hangisidir?</b>",
  ["Desen işlenip fırınlanarak yapılan toprak süsleme ürünü", "Su üzerinde boyalarla yapılan desen", "Kâğıt üzerine altın yaldızla yapılan süsleme", "Yünden dokunan yer yaygısı"], "A", "Sözcüğün anlamı tanım ve görselle tahmin edilir.", "\"Toprağın fırınlanması\" ve lale desenli tabak çiniyi tanımlar.", "Doğru cevap A'dır.",
  {"B": "Karıştırılan kavram: ebrudur.", "C": "Karıştırılan kavram: tezhiptir.", "D": "Karıştırılan kavram: kilimdir."}, beceri="sözcüğün anlamı", mantik="K11 kavram", **V("V02")))
S.append(Q("O", ["görselli", "kilim", "anlam"], "resim", R + KL + "<b>Bu bağlamda \"yumak\" sözcüğünün anlamı hangisidir?</b>",
  ["Top biçiminde sarılmış ip", "Dokuma yapılan çerçeve", "Kilimin üzerindeki süs", "Yün koyan sepet"], "A", "Sözcük, cümle ve görüntüdeki karşılığıyla tahmin edilir.", "Sepetteki renkli yuvarlak yünler yumaktır.", "Doğru cevap A'dır.",
  {"B": "Karıştırılan kavram: tezgâhtır.", "C": "Karıştırılan kavram: desendir.", "D": "Karıştırılan kavram: sepettir."}, beceri="bağlamdan anlam", mantik="K7 uygulama", **V("V03")))
S.append(Q("Z", ["görselli", "kilim", "olumsuz"], "resim", R + KL + "<b>\"Desen\" sözcüğünün bu bağlamdaki anlamını tahmin etmek isteyen bir izleyicinin kullanabileceği ipuçlarından biri <u>değildir</u>?</b>",
  ["Ninenin saçlarının beyaz olması", "Tezgâhtaki kilimin üzerindeki renkli şekiller", "Ninenin kırmızı ipi alıp işe devam etmesi", "Cümlede \"desene devam etti\" denmesi"], "A", "İpucu, sözcüğün anlamıyla ilişkili olmalıdır.", "Saç rengi desenle ilgili değildir.", "Doğru cevap A'dır.",
  {"B": "Ters ilişki: ipucudur.", "C": "Ters ilişki: ipucudur.", "D": "Ters ilişki: ipucudur."}, beceri="ipucunu ayırt etme", mantik="K3 olumsuz", **V("V03")))
S.append(Q("K", ["görselli", "müze", "ipucu"], "resim", R + MZ + "<b>Anlatıcının sözünü ettiği \"kil tablet\" vitrindeki hangi eserdir?</b>",
  ["Soldaki çivi işaretli düz levha", "Ortadaki rulo", "Sağdaki kurdeleli yaprak", "Ortadaki ve sağdaki eserler"], "A", "Sözcük, tanımındaki özelliklerle görselde aranır.", "Kil, düz levha ve kazınmış işaretler soldaki esere uyar.", "Doğru cevap A'dır.",
  {"B": "Karıştırılan kavram: rulodur.", "C": "Karıştırılan kavram: kazıma izi yoktur.", "D": "Aşırı genelleme: kil değildir."}, beceri="tanımdan görsel", mantik="K4b ipucu", sabit_sira=True, **V("V04")))
S.append(Q("Z", ["görselli", "müze", "çok anlamlılık"], "resim", R + MZ + "<b>\"Tablet\" sözcüğünün bu belgeseldeki anlamı ile günlük hayatta sıkça kullanılan anlamı karşılaştırıldığında hangi sonuca ulaşılır?</b>",
  ["Aynı sözcük farklı bağlamlarda farklı nesneleri karşılayabilir; anlamı bağlam belirler.", "Sözcüğün iki anlamı da aynı nesneyi karşılar.", "Belgeseldeki kullanım yanlıştır.", "Sözcüğün yalnızca bir anlamı vardır."], "A", "Çok anlamlı sözcüklerde anlam bağlamdan çıkarılır.", "Belgeselde kil levha; günlük hayatta dokunmatik bilgisayardır.", "Doğru cevap A'dır.",
  {"B": "Ters ilişki: farklı nesnelerdir.", "C": "Ters ilişki: kullanım doğrudur.", "D": "Ters ilişki: çok anlamlıdır."}, beceri="bağlamda çok anlamlılık", mantik="Tip2 karşılaştırma", **V("V04")))
S.append(Q("O", ["görselli", "gözlem", "çıkarım"], "resim", R + GZ + "<b>Görüntü ve cümle birlikte düşünüldüğünde \"rasathane\" sözcüğünün anlamı en çok hangisidir?</b>",
  ["Gök cisimlerinin gözlendiği yer, gözlemevi", "Bilim insanlarının yaşadığı ev", "Teleskopların satıldığı dükkân", "Gezegenlerin adı"], "A", "Bilinmeyen sözcüğün anlamı yer, araç ve eylem ipuçlarından çıkarılır.", "Kubbeli yapı, teleskop ve Satürn'ü inceleme gözlemevini gösterir.", "Doğru cevap A'dır.",
  {"B": "Doğru ama ilgisiz: ipucu yoktur.", "C": "Doğru ama ilgisiz: ipucu yoktur.", "D": "Karıştırılan kavram: Satürn gezegendir."}, beceri="bağlamdan anlam", mantik="K4 çıkarım", **V("V05")))
S.append(Q("Z", ["görselli", "gözlem", "üretme"], "resim", R + GZ + "<b>\"Rasathane\" sözcüğünün anlamını doğru tahmin eden bir öğrencinin kurduğu cümle hangisi olabilir?</b>",
  ["Okulumuzla rasathaneye gidip teleskopla Ay'ın kraterlerini inceledik.", "Rasathanede taze ekmek ve simit aldık.", "Annem rasathaneden yeni bir elbise aldı.", "Rasathanede futbol maçı izledik."], "A", "Sözcüğü doğru bağlamda kullanmak anlamın kavrandığını gösterir.", "Gözlemevinde teleskopla gök cismi incelenir.", "Doğru cevap A'dır.",
  {"B": "Karıştırılan kavram: fırın anlamında kullanılmıştır.", "C": "Karıştırılan kavram: mağaza anlamında kullanılmıştır.", "D": "Karıştırılan kavram: stadyum anlamında kullanılmıştır."}, beceri="sözcüğü kullanma", mantik="K13 içerik üretme", **V("V05")))
S.append(Q("K", ["görselli", "alt yazı", "bağlam"], "resim", R + KF + "<b>Bu bağlamda \"yoldaş\" sözcüğünün anlamı hangisidir?</b>",
  ["Yolda birlikte giden, yol arkadaşı", "Yolu yapan işçi", "Yolun kenarındaki taş", "Yolda kaybolan kişi"], "A", "Sözcüğün yapısı ve cümle birlikte değerlendirilir.", "\"Kendisiyle birlikte yürüyen\" ifadesi ve \"yol\" kökü yol arkadaşını gösterir.", "Doğru cevap A'dır.",
  {"B": "Doğru ama ilgisiz: yalnızca köke dayanır.", "C": "Doğru ama ilgisiz: canlı değildir.", "D": "Ters ilişki: birlikte yürümektedir."}, beceri="bağlamdan anlam", mantik="K6 bağlam", **V("V06")))
S.append(Q("O", ["görselli", "alt yazı", "öncüllü"], "resim", R + KF + "I. Sözcüğün içindeki \"yol\" kökü anlamı tahmin etmeye yardımcı olur.\nII. Dede ile öküzlerin birlikte yürüdüğünü gösteren görüntü bir ipucudur.\nIII. Alt yazı bandının sarı renkte olması sözcüğün anlamını gösterir.\n\n<b>Numaralanmış yargılardan hangileri doğrudur?</b>",
  ["I ve II", "Yalnız I", "II ve III", "I, II ve III"], "A", "Kök ve görüntü anlam ipucudur; vurgu rengi anlam taşımaz.", "Sarı renk yalnızca sözcüğü dikkat çekici yapar.", "Doğru olanlar I ve II'dir.",
  {"B": "Eksik adım: II de doğrudur.", "C": "Karıştırılan kavram: III yanlıştır.", "D": "Karıştırılan kavram: III yanlıştır."}, beceri="ipuçlarını değerlendirme", mantik="K1 öncüllü", sabit_sira=True, **V("V06")))
S.append(Q("O", ["grafikli", "ipucu", "veri"], "grafik", G1 + "\n\n<b>Grafiğe göre öğrencilerin en az kullandığı ipucu hangisidir?</b>",
  ["Jest ve mimik", "Sözcüğün kökü", "Cümlenin gelişi", "Görüntü"], "A", "En kısa sütun okunur.", "Jest ve mimik 3'tür.", "Doğru cevap A'dır.",
  {"B": "Grafik okuma hatası: 5'tir.", "C": "Grafik okuma hatası: 9'dur.", "D": "Ters ilişki: en çok kullanılandır."}, beceri="grafik okuma", mantik="K12 grafik", **V("G01")))
S.append(Q("Z", ["grafikli", "ipucu", "hesap"], "grafik", G1 + "\n\n<b>Görüntü ya da cümlenin gelişi ipucunu kullanan öğrenci sayısı, diğer ipuçlarını kullananların kaç katıdır?</b>",
  ["2,5", "2", "3", "4"], "A", "Gruplar toplanıp oranlanır.", "11 + 9 = 20; 5 + 3 = 8; 20 ÷ 8 = 2,5.", "Doğru cevap A'dır.",
  {"B": "İşlem hatası: yuvarlanmıştır.", "C": "İşlem hatası: oran yanlıştır.", "D": "Karıştırılan kavram: yalnız görüntü ile kök oranlanmıştır."}, beceri="grafik hesap", mantik="K15 hesap", **V("G01")))
S.append(Q("Z", ["metin", "bağlam", "uzun şıklı"], "metin", "Bir radyo programında şu cümle geçer: \"Yaşlı ozan, sazını eline alınca meydandaki kalabalık bir anda sustu; herkes onun dizelerine kulak kesildi.\"\n\n<b>Programı dinleyen ve \"kulak kesilmek\" deyimini bilmeyen bir öğrencinin anlamı tahmin etmek için izleyeceği en doğru yol hangisidir?</b>",
  ["Kalabalığın sustuğunu ve ozanın dizelerine yöneldiğini fark ederek deyimin \"dikkatle dinlemek\" anlamına geldiğini tahmin etmek, sonra sözlükten doğrulamak", "Deyimdeki \"kesilmek\" sözcüğünden yola çıkarak birinin kulağının yaralandığını düşünmek ve tahminini kontrol etmemek", "Deyimi anlamadığı için programın geri kalanını dinlememek ve başka bir kanala geçmek", "Deyimin anlamını tahmin etmeden yalnızca ezberlemek ve cümlenin geri kalanını önemsememek"], "A", "Bilinmeyen sözün anlamı bağlamdan tahmin edilip doğrulanır.", "\"Sustu\" ve \"dizelerine\" ipuçları dikkatle dinlemeyi gösterir.", "Doğru cevap A'dır.",
  {"B": "Karıştırılan kavram: gerçek anlama takılmıştır.", "C": "Ters ilişki: dinlemeyi bırakmaktır.", "D": "Eksik adım: bağlam kullanılmamıştır."}, beceri="deyimin anlamını tahmin", mantik="K14 uzun şıklı", baglam=True))
S.append(Q("O", ["metin", "bağlam", "boşluk"], "metin", "\"Belgeselde 'imece' sözcüğünü duydum. Köylülerin hep birlikte birinin tarlasını sürdüğünü görünce sözcüğün ---- anlamına geldiğini tahmin ettim.\"\n\n<b>Bu cümlede boş bırakılan yere aşağıdakilerden hangisi getirilmelidir?</b>",
  ["bir işi topluca, yardımlaşarak yapmak", "tarlada tek başına çalışmak", "tarlayı satmak", "hasat bayramı kutlamak"], "A", "Görüntüdeki eylem sözcüğün anlamını tahmin ettirir.", "Köylüler birlikte çalışmaktadır.", "Doğru cevap A'dır.",
  {"B": "Ters ilişki: birlikte çalışmaktadırlar.", "C": "Doğru ama ilgisiz: görüntüde yoktur.", "D": "Doğru ama ilgisiz: görüntüde yoktur."}, beceri="görüntüden anlam", mantik="K8 boşluk", baglam=True))
S.append(Q("K", ["metin", "strateji", "ayırt etme"], "metin", "I. Sözcüğün geçtiği cümlenin anlamına bakmak\nII. Ekrandaki görüntüyü incelemek\nIII. Sözcüğün kaç harften oluştuğunu saymak\nIV. Sözcüğün kökünü bulmak\n\n<b>Numaralanmış maddelerden hangisi dinlerken bilinmeyen bir sözcüğün anlamını tahmin etmede işe yarayan bir yol <u>değildir</u>?</b>",
  ["III", "I", "II", "IV"], "A", "Anlam tahmini bağlam, görüntü ve sözcük yapısıyla yapılır.", "Harf sayısı anlam hakkında bilgi vermez.", "Doğru cevap A'dır.",
  {"B": "Ters ilişki: işe yarar.", "C": "Ters ilişki: işe yarar.", "D": "Ters ilişki: işe yarar."}, beceri="yolları ayırt etme", mantik="Tip3d ayırt etme", sabit_sira=True))
S.append(Q("Z", ["metin", "süreç", "sıralama"], "metin", "I. Tahmini, dinlemenin devamındaki cümlelerle kontrol etmek\nII. Bilinmeyen sözcüğü fark edip not etmek\nIII. Dinleme bitince sözlükten anlamını doğrulamak\nIV. Cümle ve görüntüden yararlanarak bir anlam tahmin etmek\n\n<b>Dinlerken bilinmeyen bir sözcükle karşılaşan öğrencinin izleyeceği adımlar doğru sırayla hangisidir?</b>",
  ["II - IV - I - III", "IV - II - I - III", "II - I - IV - III", "III - II - IV - I"], "A", "Fark etme, tahmin, kontrol ve doğrulama sırası izlenir.", "Önce sözcük fark edilir, tahmin yapılır, dinlerken kontrol edilir, sonra sözlükten doğrulanır.", "Doğru cevap A'dır.",
  {"B": "Ters ilişki: fark etmeden tahmin yapılamaz.", "C": "Karıştırılan kavram: tahmin kontrolden önce gelir.", "D": "Ters ilişki: sözlük en sonda kullanılır."}, beceri="adımları sıralama", mantik="K9 sıralama", sabit_sira=True))
S.append(Q("O", ["metin", "bağlam", "anlam"], "metin", "Bir sesli kitapta şu cümle okunur: \"Bayram sabahı köye dönemeyen asker, cephede mahzun mahzun memleketini düşündü.\"\n\n<b>Bu cümleye göre \"mahzun\" sözcüğünün anlamı en çok hangisidir?</b>",
  ["Üzgün, boynu bükük", "Neşeli, coşkulu", "Öfkeli, sinirli", "Yorgun, uykulu"], "A", "Sözcüğün anlamı cümlenin duygusundan tahmin edilir.", "Bayramda memleketine dönememek hüzün verir.", "Doğru cevap A'dır.",
  {"B": "Ters ilişki: durum hüzünlüdür.", "C": "Karıştırılan kavram: öfke ipucu yoktur.", "D": "Doğru ama ilgisiz: yorgunluk ipucu yoktur."}, beceri="duygudan anlam", mantik="K7b duygu ipucu", baglam=True))
S.append(Q("K", ["metin", "tahmin", "değerlendirme"], "metin", "Bir belgeselde \"Göçmen kuşlar, sonbaharda sıcak ülkelere göç eder.\" cümlesini duyan Emre, \"göç\" sözcüğünün anlamını \"bir yerden başka bir yere yerleşmek için gitmek\" diye tahmin etmiştir.\n\n<b>Emre'nin tahminiyle ilgili en doğru değerlendirme hangisidir?</b>",
  ["Doğrudur; \"sonbaharda sıcak ülkelere\" ifadesi yer değiştirmeyi göstermektedir.", "Yanlıştır; göç, kuşların yuva yapmasıdır.", "Doğrudur; çünkü kuşlar her zaman aynı yerde yaşar.", "Yanlıştır; cümlede tahmin için hiçbir ipucu yoktur."], "A", "Tahmin, bağlamdaki ipucuyla değerlendirilir.", "\"Sıcak ülkelere\" ifadesi bir yerden başka yere gitmeyi anlatır.", "Doğru cevap A'dır.",
  {"B": "Karıştırılan kavram: yuva yapma değildir.", "C": "Ters ilişki: gerekçe yanlıştır.", "D": "Ters ilişki: ipucu vardır."}, beceri="tahmini değerlendirme", mantik="K13b değerlendirme", baglam=True))
O = []
O.append(M("K", "resim", R + MU.strip(),
  [("a", "\"Kevgir\" sözcüğünün anlamını tahmin ederek yazınız.", "Delikli, sıvıyı süzmeye yarayan mutfak aracı", 6),
   ("b", "Tahmininizde kullandığınız iki ipucunu yazınız.", "\"Süzmek\" sözcüğü; aracın delikli olması", 6)],
  "a ve b doğru: 12 puan.", "a 6; b'de her ipucu 3 puan.", "Anlam tahmin edilememiş.", **W("V01")))
O.append(M("O", "resim", R + KL.strip(),
  [("a", "\"Tezgâh\" ve \"yumak\" sözcüklerinin bu bağlamdaki anlamlarını yazınız.", "Tezgâh: dokuma yapılan çerçeve · Yumak: top biçiminde sarılmış ip", 6),
   ("b", "\"Tezgâh\" sözcüğünü farklı bir anlamda kullanarak bir cümle yazınız.", "Örnek: Manav, domatesleri tezgâhın üzerine dizdi.", 6)],
  "a ve b doğru: 12 puan.", "a'da her anlam 3; b 6 puan.", "Anlamlar tahmin edilememiş.", **W("V03")))
O.append(M("O", "grafik", G1,
  [("a", "En çok ve en az kullanılan ipuçlarını öğrenci sayılarıyla yazınız.", "En çok: Görüntü (11) · En az: Jest ve mimik (3)", 6),
   ("b", "Radyoda dinlenen bir programda görüntü ipucunun neden kullanılamayacağını ve yerine hangi ipucunun kullanılacağını yazınız.", "Radyoda görüntü yoktur; cümlenin gelişi ya da sözcüğün kökü kullanılır.", 6)],
  "a ve b doğru: 12 puan.", "a'da her bilgi 3; b 6 puan.", "Grafik okunamamış.", **W("G01")))
O.append(M("Z", "resim", R + KF.strip(),
  [("a", "\"Yoldaş\" sözcüğünün anlamını yazınız ve tahmininizde kullandığınız ipucunu belirtiniz.", "Yol arkadaşı · \"yol\" kökü ve birlikte yürüme", 5),
   ("b", "\"Yoldaş\" sözcüğünü kendi kurduğunuz bir cümlede kullanınız.", "Örnek: Kitaplar, yalnız kaldığım günlerde en iyi yoldaşımdı.", 6)],
  "a ve b doğru: 11 puan.", "a'da anlam 3, ipucu 2; b 6 puan.", "Anlam tahmin edilememiş.", **W("V06")))
O.append(M("Z", "metin", "Son izlediğiniz ya da dinlediğiniz bir belgesel, film veya programda anlamını bilmediğiniz bir sözcükle karşılaştığınızı düşününüz. Bu sözcüğün anlamını nasıl tahmin ettiğinizi anlatan bir yazı yazınız. Yazınızda sözcüğü, geçtiği cümleyi, kullandığınız ipuçlarını (görüntü, cümlenin gelişi, sözcüğün kökü vb.), yaptığınız tahmini ve tahmininizi nasıl doğruladığınızı açıklayınız. Yazınız en az 8 cümle olsun.",
  [], "Ölçütlerin tamamı: 53 puan.", "Sözcük ve geçtiği cümle 8; en az iki ipucu (her biri 7) 14; tahminin anlatımı 10; doğrulama yolu 10; en az 8 cümle 4; yazım-noktalama 7.", "Yazı yazılmamış.",
  puan=53, beklenen="Bilinmeyen sözcüğü, geçtiği cümleyi, kullanılan ipuçlarını, tahmini ve doğrulama yolunu anlatan en az 8 cümlelik yazı.", cevap_mm=120))
bitir(6, K, MET, H, "T6_D4", "Bilinmeyen Sözcüğün Anlamını Tahmin", S, O, kok)
