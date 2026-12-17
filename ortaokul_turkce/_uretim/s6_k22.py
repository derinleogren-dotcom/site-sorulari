"""6 · T.K.6.22 · Konuşmasını zenginleştirecek biçimde söz varlığını kullanabilme · Test 01 (20) + OYSS 01 (5)."""
import sys; sys.path.insert(0, "/mnt/project-files/ortaokul_turkce/_calisma/gen5")
from ortak5 import *
K = "T.K.6.22"; MET = "Konuşmasını zenginleştirecek biçimde söz varlığını kullanabilme"
H = "1. Tema Dilimizin Zenginliği · 1-6. hafta · söz varlığıyla zenginleştirme"
GK = "/mnt/project-files/gorseller/turkce/6/T.K.6.22/"
ETIKETLI = {"V02": None, "V06": None}
TARIF = {
 "V01": "Çarşı tezgâhında kırmızı, mavi, sarı, yeşil desenli kilimler ve altında çini tabaklar; yanda hayranlıkla bakan anne ve kızı.",
 "V02": "İki numaralı panel: 1'de çantası çok ağır, iki büklüm çocuk, çantanın üstünde küçük dağ; 2'de kar taneleri arasında ağzından buhar çıkan çocuk.",
 "V03": "Beş basamaklı merdiven; basamaklarda soldan sağa giderek büyüyen gülümseme (düz yüzden kahkahaya); en üstte çocuk.",
 "V04": "Sınıfta konuşan Elif; balonunda kırılmış tek çubuk ve okla bağlı bağlanmış çubuk demeti; dinleyen iki öğrencinin üstünde onay işareti.",
 "V05": "Açık defter: sol sayfada renkli sözcük bantları ve yanlarında kağnı, kervansaray (yıldızlı), pusula, dokuma tezgâhı resimleri; sağ sayfada boş satırlar.",
 "V06": "İki numaralı panel: gün batımına bakan Emre; 1'de balonda tek gri çizgi; 2'de balonda renkli çizgiler, güneş ve dalga simgesi.",
 "G01": "Sütun grafik: 6-A sınıfındaki konuşmalarda kullanılan söz varlığı ögeleri: deyim 14, benzetme 11, ikileme 9, atasözü 6.",
}
kok, SET, V, W = kur(6, K, TARIF, ETIKETLI)
bar(GK + "T6_K22_G01.png", ["Deyim", "Benzetme", "İkileme", "Atasözü"], [14, 11, 9, 6], "Konuşmalarda kullanılan söz varlığı ögeleri", 16, "Kullanım sayısı")
R = "Görseli inceleyiniz.\n\n"
CR = "Görselde Defne ile annesi bir çarşıda, kırmızı, mavi, sarı ve yeşil desenli kilimlerin ve altında dizili çini tabakların bulunduğu bir tezgâha hayranlıkla bakmaktadır. Defne, akşam babasına bu tezgâhı anlatacaktır.\n\n"
AB = "Görselde Can iki durumdadır. 1. panelde sırtındaki çanta o kadar ağırdır ki Can iki büklüm yürümektedir; çantanın üstünde küçük bir dağ simgesi vardır. 2. panelde kar yağan bir günde Can'ın ağzından buhar çıkmaktadır.\n\n"
MD = "Görselde beş basamaklı bir merdiven vardır. Basamaklardaki yüzler soldan sağa giderek büyüyen bir sevinci gösterir: en alttaki yüz neredeyse ifadesiz, en üstteki yüz kahkaha atmaktadır. En üst basamakta Ali durmaktadır. Basamaklara şu sözcükler sırayla yerleştirilecektir: hoşnut olmak, sevinmek, mutlu olmak, coşmak, havalara uçmak.\n\n"
AT = "Görselde sınıf tartışmasında konuşan Elif'in balonunda tek başına kırılmış bir çubuk ve okla gösterilen, birbirine bağlanmış sağlam bir çubuk demeti vardır. Elif, sınıf projesinde herkesin birlikte çalışması gerektiğini savunmaktadır; dinleyen arkadaşlarının üstünde onay işaretleri vardır.\n\n"
DF = "Görselde Zeynep'in açık \"söz varlığı defteri\" vardır. Sol sayfada renkli sözcük bantları ve yanlarında kağnı, kervansaray, pusula ve dokuma tezgâhı resimleri bulunur. Kervansaray resminin yanında bir yıldız vardır; Zeynep bu sözcüğü konuşmasında kullandığını yıldızla işaretlemiştir. Sağ sayfada örnek cümle yazmak için satırlar vardır.\n\n"
GB = "Görselde Emre aynı gün batımı manzarasını iki farklı biçimde anlatmaktadır. 1. panelde konuşma balonunda yalnızca tek bir gri çizgi vardır. 2. panelde balonunda renkli çizgiler ile küçük bir güneş ve dalga simgesi vardır.\n\n"
G1 = "Grafikte, 6-A sınıfında \"Dilimizin Zenginliği\" temasında yapılan konuşmalarda kullanılan söz varlığı ögelerinin sayısı verilmiştir."
S = []
S.append(Q("K", ["görselli", "çarşı", "zengin anlatım"], "resim", R + CR + "<b>Defne'nin tezgâhı anlatırken kurabileceği en zengin cümle hangisidir?</b>",
  ["\"Rengârenk kilimler ve göz alıcı çinilerle bezeli tezgâhın önünde adeta büyülenmiştik.\"", "\"Çarşıda kilim vardı.\"", "\"Tezgâhta bazı şeyler satılıyordu.\"", "\"Annemle bir yere gittik.\""], "A", "Söz varlığı ögeleri anlatımı zenginleştirir.", "\"Rengârenk, göz alıcı, büyülenmek\" anlatımı canlandırır.", "Doğru cevap A'dır.",
  {"B": "Eksik adım: yalın bir cümledir.", "C": "Eksik adım: belirsizdir.", "D": "Eksik adım: bilgi vermez."}, beceri="zengin anlatım", mantik="K2 sözcük seçimi", **V("V01")))
S.append(Q("O", ["görselli", "çarşı", "ikileme"], "resim", R + CR + "<b>Defne'nin anlatımında tezgâhtaki renk çeşitliliğini en iyi yansıtan ikileme hangisidir?</b>",
  ["renk renk", "yavaş yavaş", "ağır ağır", "sessiz sessiz"], "A", "İkileme anlamı pekiştirir ve anlatımı canlandırır.", "Çeşitli renkleri \"renk renk\" anlatır.", "Doğru cevap A'dır.",
  {"B": "Doğru ama ilgisiz: hız bildirir.", "C": "Doğru ama ilgisiz: hız bildirir.", "D": "Doğru ama ilgisiz: ses bildirir."}, beceri="uygun ikileme", mantik="K11 ikileme", sabit_sira=True, **V("V01")))
S.append(Q("Z", ["görselli", "benzetme", "eşleştirme"], "resim", R + AB + "<b>Panellerdeki durumları anlatan benzetmeler sırasıyla hangisidir?</b>",
  ["1 \"dağ gibi bir çanta\", 2 \"buz gibi bir hava\"", "1 \"tüy gibi bir çanta\", 2 \"fırın gibi bir hava\"", "1 \"buz gibi bir çanta\", 2 \"dağ gibi bir hava\"", "1 \"kuş gibi bir çanta\", 2 \"bahar gibi bir hava\""], "A", "Benzetme durumun özelliğini güçlendirir.", "Dağ ağırlığı, buz soğuğu anlatır.", "Doğru cevap A'dır.",
  {"B": "Ters ilişki: hafiflik ve sıcaklık bildirir.", "C": "Karıştırılan kavram: yer değiştirmiştir.", "D": "Ters ilişki: hafiflik ve ılıklık bildirir."}, beceri="benzetme seçimi", mantik="K10 eşleştirme", sabit_sira=True, **V("V02")))
S.append(Q("K", ["görselli", "benzetme", "işlev"], "resim", R + AB + "<b>Can'ın \"Çantam çok ağır.\" yerine \"Çantam dağ gibi ağır.\" demesinin konuşmasına katkısı nedir?</b>",
  ["Ağırlığı dinleyicinin zihninde daha canlı ve etkili biçimde canlandırması", "Konuşmayı anlaşılmaz hâle getirmesi", "Çantanın gerçekten dağ büyüklüğünde olduğunu bildirmesi", "Konuşmayı gereksiz yere uzatması"], "A", "Benzetme anlatımı güçlendirir.", "Dağ benzetmesi ağırlığı vurgular.", "Doğru cevap A'dır.",
  {"B": "Ters ilişki: anlatım güçlenir.", "C": "Aşırı genelleme: mecazdır.", "D": "Doğru ama ilgisiz: amaç uzatmak değildir."}, beceri="benzetmenin işlevi", mantik="K6 işlev", **V("V02")))
S.append(Q("O", ["görselli", "derece", "sıralama"], "resim", R + MD + "Ali, sınıf birinciliğini kazandığını öğrendiğinde yaşadığı sevinci anlatacaktır.\n\n<b>Merdivenin en üst basamağına göre Ali'nin kullanması en uygun ifade hangisidir?</b>",
  ["havalara uçmak", "hoşnut olmak", "sevinmek", "mutlu olmak"], "A", "Sözcükler anlam şiddetine göre seçilir.", "En üst basamak en yoğun sevinçtir.", "Doğru cevap A'dır.",
  {"B": "Ters ilişki: en hafif sevinçtir.", "C": "Eksik adım: orta şiddettedir.", "D": "Eksik adım: üst basamakta değildir."}, beceri="anlam derecesi", mantik="K7 derece", sabit_sira=True, **V("V03")))
S.append(Q("Z", ["görselli", "derece", "sıra"], "resim", R + MD + "<b>Merdivenle ilgili hangisi söylenebilir?</b>",
  ["Benzer anlamlı sözcükler arasında anlam şiddeti farkı vardır; konuşmacı duruma en uygun olanı seçmelidir.", "Bu sözcüklerin hepsi aynı şiddette duyguyu anlatır.", "\"Hoşnut olmak\" en yoğun sevinci anlatır.", "Bu sözcükler birbirinin karşıt anlamlısıdır."], "A", "Yakın anlamlı sözcükler arasında ince farklar vardır.", "Yüzler giderek büyüyen sevinci gösterir.", "Doğru cevap A'dır.",
  {"B": "Ters ilişki: şiddet farklıdır.", "C": "Ters ilişki: en hafiftir.", "D": "Karıştırılan kavram: yakın anlamlıdır."}, beceri="anlam farkı", mantik="K5 fark", **V("V03")))
S.append(Q("K", ["görselli", "atasözü", "seçim"], "resim", R + AT + "<b>Elif'in balonundaki görsel, konuşmasını hangi atasözüyle desteklediğini gösterir?</b>",
  ["Birlikten kuvvet doğar.", "Damlaya damlaya göl olur.", "Ağaç yaşken eğilir.", "Sakla samanı, gelir zamanı."], "A", "Atasözü konuşmanın ana düşüncesini destekler.", "Tek çubuk kırılır, demet sağlam kalır.", "Doğru cevap A'dır.",
  {"B": "Doğru ama ilgisiz: birikim anlatır.", "C": "Doğru ama ilgisiz: eğitimin zamanını anlatır.", "D": "Doğru ama ilgisiz: tutumluluğu anlatır."}, beceri="atasözü-durum", mantik="K4 atasözü", **V("V04")))
S.append(Q("O", ["görselli", "atasözü", "etki"], "resim", R + AT + "<b>Elif'in görüşünü atasözüyle desteklemesinin dinleyicilere etkisi en çok nedir?</b>",
  ["Toplumun ortak deneyimini yansıtan bir sözle görüşünü daha ikna edici kılması", "Konuşmasını anlaşılmaz kılması", "Dinleyicilerin konuyu unutmasına yol açması", "Konuşmanın konusunu değiştirmesi"], "A", "Atasözleri ortak bilgelik taşır ve ikna gücünü artırır.", "Arkadaşları onaylamaktadır.", "Doğru cevap A'dır.",
  {"B": "Ters ilişki: anlaşılırdır.", "C": "Ters ilişki: akılda kalıcıdır.", "D": "Ters ilişki: konuyu destekler."}, beceri="atasözünün etkisi", mantik="K4b etki", **V("V04")))
S.append(Q("Z", ["görselli", "defter", "işlev"], "resim", R + DF + "<b>Zeynep'in defterindeki sözcüklerin yanına resim koyması ve kullandığını yıldızla işaretlemesi neyi gösterir?</b>",
  ["Yeni öğrendiği sözcükleri anlamlarıyla ilişkilendirip konuşmasında kullanarak söz varlığını geliştirdiğini", "Sözcükleri yalnızca ezberlediğini", "Resim çizmeyi sevdiğini", "Sözcükleri hiç kullanmadığını"], "A", "Söz varlığı, öğrenilen sözcükleri kullanarak gelişir.", "Resim anlamı, yıldız kullanımı gösterir.", "Doğru cevap A'dır.",
  {"B": "Ters ilişki: kullanmıştır.", "C": "Doğru ama ilgisiz: amaç değildir.", "D": "Ters ilişki: yıldız kullanımı gösterir."}, beceri="defterin işlevi", mantik="K13 strateji", **V("V05")))
S.append(Q("K", ["görselli", "defter", "uygulama"], "resim", R + DF + "<b>Zeynep'in yıldızla işaretlediği sözcüğü konuşmasında doğru kullandığı cümle hangisidir?</b>",
  ["\"İpek Yolu üzerindeki kervansaraylar, uzun yoldan gelen tüccarların konakladığı yapılardı.\"", "\"Dedem tarlasını kervansarayla sürdü.\"", "\"Yolumuzu kervansaraya bakarak bulduk.\"", "\"Ninem kervansarayda kilim dokudu.\""], "A", "Sözcük anlamına uygun bağlamda kullanılır.", "Kervansaray yolcuların konakladığı yapıdır.", "Doğru cevap A'dır.",
  {"B": "Karıştırılan kavram: kağnının işlevidir.", "C": "Karıştırılan kavram: pusulanın işlevidir.", "D": "Karıştırılan kavram: dokuma tezgâhının işlevidir."}, beceri="sözcüğü yerinde kullanma", mantik="K7b kullanım", **V("V05")))
S.append(Q("O", ["görselli", "anlatım", "karşılaştırma"], "resim", R + GB + "<b>İki panel karşılaştırıldığında Emre'nin 2. paneldeki anlatımına en uygun cümle hangisidir?</b>",
  ["\"Turuncunun bin bir tonuna bürünen güneş, ağır ağır denizin koynuna gömülüyordu.\"", "\"Güneş battı.\"", "\"Akşam oldu.\"", "\"Deniz vardı.\""], "A", "Zengin anlatım betimleyici sözcükler içerir.", "2. panelde renkli çizgiler, güneş ve dalga vardır.", "Doğru cevap A'dır.",
  {"B": "Karıştırılan kavram: 1. panelin yalın anlatımıdır.", "C": "Karıştırılan kavram: yalındır.", "D": "Karıştırılan kavram: yalındır."}, beceri="zengin betimleme", mantik="K5b betimleme", **V("V06")))
S.append(Q("Z", ["grafikli", "söz varlığı", "veri"], "grafik", G1 + "\n\n<b>Grafiğe göre konuşmalarda en çok ve en az kullanılan söz varlığı ögeleri arasındaki fark kaçtır?</b>",
  ["8", "3", "5", "14"], "A", "En büyük ve en küçük değer çıkarılır.", "14 − 6 = 8", "Doğru cevap A'dır.",
  {"B": "İşlem hatası: 14 − 11 alınmıştır.", "C": "İşlem hatası: 14 − 9 alınmıştır.", "D": "Karıştırılan kavram: en büyük değerdir."}, beceri="grafik hesap", mantik="K15 hesap", sabit_sira=True, **V("G01")))
S.append(Q("K", ["grafikli", "söz varlığı", "öncüllü"], "grafik", G1 + "\n\nI. Deyimler en çok kullanılan söz varlığı ögesidir.\nII. Benzetme ve ikilemelerin toplamı deyimlerden fazladır.\nIII. Atasözleri deyimlerden daha çok kullanılmıştır.\n\n<b>Numaralanmış yargılardan hangileri grafikle desteklenir?</b>",
  ["I ve II", "Yalnız I", "II ve III", "I, II ve III"], "A", "Yargılar grafikle sınanır.", "14 en büyük (I); 11 + 9 = 20 > 14 (II); 6 < 14 (III yanlış).", "Doğru olanlar I ve II'dir.",
  {"B": "Eksik adım: II de doğrudur.", "C": "Grafik okuma hatası: III yanlıştır.", "D": "Grafik okuma hatası: III yanlıştır."}, beceri="grafik yorumu", mantik="K1 öncüllü", sabit_sira=True, **V("G01")))
S.append(Q("O", ["grafikli", "söz varlığı", "öneri"], "grafik", G1 + "\n\n<b>Grafiğe göre öğretmenin sınıfa yapacağı en uygun öneri hangisidir?</b>",
  ["\"Görüşlerinizi desteklemek için atasözlerinden daha çok yararlanın.\"", "\"Deyim kullanmayı bırakın.\"", "\"Konuşmalarınızda hiç benzetme yapmayın.\"", "\"Söz varlığı ögesi kullanmayın.\""], "A", "Öneri, az kullanılan ögeye yöneliktir.", "Atasözü en az kullanılan ögedir.", "Doğru cevap A'dır.",
  {"B": "Ters ilişki: yararlı ögedir.", "C": "Ters ilişki: yararlı ögedir.", "D": "Ters ilişki: kazanımla çelişir."}, beceri="veriye dayalı öneri", mantik="K12 grafik", **V("G01")))
S.append(Q("Z", ["metin", "bağlam", "uzun şıklı"], "metin", "\"Dilimizin Zenginliği\" temasında konuşma yapan Nehir, konuşmasına \"Türkçe, bin yıllık bir çınar gibi kökleri derinlere uzanan bir dildir.\" diye başlamış; ardından \"göz alıcı, gönül okşayan\" gibi sıfatlarla Türkçenin güzelliğini anlatmış, \"Dil, kılıçtan keskindir.\" atasözüyle sözün gücüne dikkat çekmiş ve \"Hepimiz dilimize göz bebeğimiz gibi bakmalıyız.\" diyerek konuşmasını bitirmiştir.\n\n<b>Nehir'in konuşmasıyla ilgili en kapsamlı değerlendirme hangisidir?</b>",
  ["Benzetme, sıfat, atasözü ve deyim gibi söz varlığı ögelerini konuya uygun biçimde kullanarak konuşmasını etkili ve zengin kılmıştır.", "Konuşmasında yalnızca yalın cümleler kullanmış, hiçbir deyim, atasözü ya da benzetmeye yer vermemiştir.", "Kullandığı atasözü ve deyimler konuyla ilgisiz olduğu için konuşmasını anlaşılmaz hâle getirmiştir.", "Konuşmasını yalnızca yabancı kökenli sözcüklerle süslemiş, Türkçe karşılıklarını kullanmamıştır."], "A", "Söz varlığı ögeleri konuya uygun kullanılmalıdır.", "Nehir bütün ögeleri yerinde kullanmıştır.", "Doğru cevap A'dır.",
  {"B": "Ters ilişki: çok sayıda öge kullanmıştır.", "C": "Ters ilişki: ögeler konuyla ilgilidir.", "D": "Ters ilişki: Türkçe sözcükler kullanmıştır."}, beceri="zengin konuşmayı değerlendirme", mantik="K14 uzun şıklı", baglam=True))
S.append(Q("K", ["metin", "bağlam", "boşluk"], "metin", "\"Sınav sonuçlarını bekleyen Ece'nin ---- ; sonuçlar açıklanınca derin bir nefes aldı.\"\n\n<b>Bu cümlede boş bırakılan yere anlatımı en çok zenginleştirecek deyim hangisidir?</b>",
  ["yüreği ağzına gelmişti", "gözü açılmıştı", "eli kolu bağlanmıştı", "ağzı kulaklarına varmıştı"], "A", "Deyim, bağlamdaki duyguya uygun seçilir.", "Bekleme heyecanı ve korkuyu anlatır.", "Doğru cevap A'dır.",
  {"B": "Karıştırılan kavram: uyanıklık bildirir.", "C": "Karıştırılan kavram: çaresizlik bildirir.", "D": "Karıştırılan kavram: büyük sevinç bildirir."}, beceri="bağlama uygun deyim", mantik="K8b boşluk", baglam=True))
S.append(Q("O", ["metin", "söz varlığı", "ayırt etme"], "metin", "<b>Aşağıdaki cümlelerin hangisinde söz varlığını zenginleştiren bir öge (deyim, ikileme, benzetme, atasözü) <u>kullanılmamıştır</u>?</b>",
  ["\"Okulumuzun kütüphanesi ikinci kattadır.\"", "\"Bahçedeki çiçekler mis gibi kokuyordu.\"", "\"Misafirler yavaş yavaş salona geçti.\"", "\"Bu haberi duyunca küplere bindi.\""], "A", "Söz varlığı ögeleri anlatımı süsler.", "A yalın bir bilgi cümlesidir.", "Doğru cevap A'dır.",
  {"B": "Ters ilişki: benzetme vardır.", "C": "Ters ilişki: ikileme vardır.", "D": "Ters ilişki: deyim vardır."}, beceri="ögesiz cümleyi ayırt etme", mantik="Tip3d ayırt etme"))
S.append(Q("Z", ["metin", "söz varlığı", "uygunsuz"], "metin", "Sınıf başkanı Tuna, öğretmenler gününde öğretmenine teşekkür konuşması yapmaktadır.\n\n<b>Tuna'nın konuşmasında kullanması <u>uygun olmayan</u> ifade hangisidir?</b>",
  ["\"Hocam, bu yıl bize çok kafa ütülediniz ama yine de sağ olun.\"", "\"Bizim için emek veren, yol gösteren öğretmenimize gönülden teşekkür ederiz.\"", "\"Siz bizim için karanlıkta yanan bir fener gibisiniz.\"", "\"Ağaç yaşken eğilir; bize küçük yaşta kazandırdığınız değerler için minnettarız.\""], "A", "Söz varlığı ögeleri ortama ve dinleyiciye uygun seçilir.", "\"Kafa ütülemek\" bu ortamda kaba ve saygısızdır.", "Doğru cevap A'dır.",
  {"B": "Ters ilişki: uygun bir ifadedir.", "C": "Ters ilişki: uygun bir benzetmedir.", "D": "Ters ilişki: uygun bir atasözüdür."}, beceri="ortama aykırı ifade", mantik="K3 olumsuz", baglam=True))
S.append(Q("K", ["metin", "söz varlığı", "dönüştürme"], "metin", "Yalın cümle: \"Kar çok yağdı ve her yer beyaz oldu.\"\n\n<b>Bu cümlenin söz varlığıyla en çok zenginleştirilmiş hâli hangisidir?</b>",
  ["\"Lapa lapa yağan kar, bütün kasabayı pamuk gibi beyaz bir yorganla örttü.\"", "\"Kar yağdı.\"", "\"Kar çok fazla yağdı, her yer beyazdı.\"", "\"Dün kar vardı.\""], "A", "İkileme ve benzetme anlatımı zenginleştirir.", "\"Lapa lapa\" ikileme, \"pamuk gibi\" benzetmedir.", "Doğru cevap A'dır.",
  {"B": "Ters ilişki: daha yalındır.", "C": "Eksik adım: zenginleştirme yoktur.", "D": "Ters ilişki: daha yalındır."}, beceri="zenginleştirme", mantik="K9 dönüştürme"))
S.append(Q("O", ["metin", "söz varlığı", "ölçülülük"], "metin", "Kaan, iki dakikalık konuşmasında art arda on beş deyim ve atasözü kullanmış; dinleyiciler ne anlatmak istediğini anlamakta zorlanmıştır.\n\n<b>Bu durumdan çıkarılabilecek en doğru sonuç hangisidir?</b>",
  ["Söz varlığı ögeleri konuşmayı zenginleştirir ama yerinde ve ölçülü kullanılmalıdır.", "Deyim ve atasözü hiç kullanılmamalıdır.", "Ne kadar çok deyim kullanılırsa konuşma o kadar iyi olur.", "Dinleyicilerin deyimleri bilmesine gerek yoktur."], "A", "Söz varlığı ölçülü kullanılmalıdır.", "Aşırı kullanım anlamayı zorlaştırmıştır.", "Doğru cevap A'dır.",
  {"B": "Aşırı genelleme: yerinde kullanım yararlıdır.", "C": "Ters ilişki: anlaşılmazlık doğmuştur.", "D": "Doğru ama ilgisiz: dayanaksızdır."}, beceri="ölçülü kullanım", mantik="K2b sonuç"))
O = []
O.append(M("K", "resim", R + CR.strip(),
  [("a", "Tezgâhı anlatmak için iki sıfat ve bir ikileme yazınız.", "Örnek: göz alıcı, rengârenk · renk renk", 6),
   ("b", "Bu sözcükleri kullanarak tezgâhı anlatan bir cümle kurunuz.", "Örnek: \"Renk renk kilimler ve göz alıcı çinilerle dolu tezgâh, çarşının en güzel köşesiydi.\"", 6)],
  "a ve b doğru: 12 puan.", "a'da her öge 2; b 6 puan.", "Sözcükler yazılmamış.", **W("V01")))
O.append(M("O", "resim", R + AB.strip(),
  [("a", "Panellerdeki durumları birer benzetmeyle anlatınız.", "1: dağ gibi ağır bir çanta · 2: buz gibi soğuk bir hava", 6),
   ("b", "Benzetme kullanmanın konuşmaya katkısını açıklayınız.", "Anlatılanı dinleyicinin zihninde canlandırır, anlatımı etkili ve akılda kalıcı kılar.", 6)],
  "a ve b doğru: 12 puan.", "a'da her benzetme 3; b 6 puan.", "Benzetmeler yazılmamış.", **W("V02")))
O.append(M("O", "grafik", G1,
  [("a", "En çok ve en az kullanılan ögeleri sayılarıyla yazınız.", "En çok: deyim (14) · En az: atasözü (6)", 6),
   ("b", "\"Dilimizin zenginliği\" konusunda bir atasözü kullanan bir konuşma cümlesi yazınız.", "Örnek: \"Tatlı dil yılanı deliğinden çıkarır; güzel Türkçemizi özenle kullanmalıyız.\"", 6)],
  "a ve b doğru: 12 puan.", "a'da her bilgi 3; b 6 puan.", "Grafik okunamamış.", **W("G01")))
O.append(M("Z", "resim", R + GB.strip(),
  [("a", "İki paneldeki anlatımların farkını yazınız.", "1: yalın, kısa, betimlemesiz · 2: betimleyici, renkli, zengin sözcüklerle", 5),
   ("b", "Gün batımını en az bir benzetme ve bir ikileme kullanarak anlatan bir cümle yazınız.", "Örnek: \"Ateş topu gibi kızaran güneş, yavaş yavaş denizin ardına gizlendi.\"", 6)],
  "a ve b doğru: 11 puan.", "a 5; b'de benzetme 3, ikileme 3.", "Fark belirlenememiş.", **W("V06")))
O.append(M("Z", "metin", "\"Türkçemiz, duygularımızın en güzel tercümanıdır.\" konulu kısa bir konuşma metni yazınız. Metninizde en az iki deyim, bir atasözü, bir ikileme ve bir benzetme kullanınız; bunları konuya ve dinleyiciye uygun, ölçülü biçimde yerleştiriniz. Metnin altına kullandığınız ögeleri türleriyle birlikte yazınız. Yazınız en az 8 cümle olsun.",
  [], "Ölçütlerin tamamı: 53 puan.", "İki deyim (her biri 6) 12; atasözü 8; ikileme 6; benzetme 6; ögelerin yerinde ve ölçülü kullanımı 8; ögelerin türleriyle listelenmesi 5; en az 8 cümle 3; yazım-noktalama 5.", "Metin yazılmamış.",
  puan=53, beklenen="Deyim, atasözü, ikileme ve benzetmeyi konuya uygun ve ölçülü kullanan, ögeleri türleriyle listeleyen en az 8 cümlelik konuşma metni.", cevap_mm=120))
bitir(6, K, MET, H, "T6_K22", "Söz Varlığıyla Zenginleştirme", S, O, kok)
