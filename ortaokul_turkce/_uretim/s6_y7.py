"""6 · T.Y.6.7 · Yaratıcı yazı yazabilme · Test 01 (20) + OYSS 01 (5)."""
import sys; sys.path.insert(0, "/mnt/project-files/ortaokul_turkce/_calisma/gen5")
from ortak5 import *
K = "T.Y.6.7"; MET = "Yaratıcı yazı yazabilme"
H = "3. Tema Farklı Dünyalar · 13-18. hafta · yaratıcı yazı"
ETIKETLI = {"V03": None}
TARIF = {
 "V01": "Kuzey ışıkları altında iglo; kapısından çöl kumu ve palmiye çıkıyor, içeride piramit; önünde soru işaretli şaşkın köpek.",
 "V02": "Üç deste kart (pembe, yeşil, mavi); her desteden çekilen kart: çocuk, fiyort, fırtına bulutu.",
 "V03": "İki numaralı panel: 1'de iglo önünde kuzey ışıklarına bakan çocuk; 2'de yukarıdan bakış, küçücük iglo ve çocuk, ışık şeridinde iki göz.",
 "V04": "Planlama sayfası: ortada boş başlık kutusu; çevresinde göz, kulak, burun, el, dil simgeli satırlar; köşede soru işareti ve ampul.",
 "V05": "Daire grafik, 30 yazı: 1. kişi (ben) anlatıcı 14, 3. kişi anlatıcı 10, nesne/hayvan anlatıcı 6.",
}
kok, SET, V, W = kur(6, K, TARIF, ETIKETLI)
R = "Görseli inceleyiniz.\n\n"
IG = "Görselde kuzey ışıklarının aydınlattığı karlı bir arazide bir iglo vardır. İglonun kapısından dışarıya sıcak çöl kumu akmakta, kapının yanından bir palmiye uzanmakta, içeride ise bir piramit görünmektedir. Kapının önünde başının üstünde soru işareti olan şaşkın bir kutup köpeği durmaktadır.\n\n"
KR = "Görselde yaratıcı yazı için üç kart destesi vardır: pembe kişi destesi, yeşil yer destesi ve mavi sorun destesi. Her desteden birer kart çekilmiştir: kişi kartında bir çocuk, yer kartında karlı dağlar arasında uzanan bir fiyort, sorun kartında koyu bir fırtına bulutu vardır.\n\n"
BA = "Görselde numaralanmış iki panel vardır: 1. panelde bir çocuk iglonun önünde durmuş, gökyüzündeki kuzey ışıklarına bakmaktadır. 2. panelde aynı sahne yukarıdan gösterilmiştir: iglo ve çocuk küçücük görünür, gökyüzündeki ışık şeridinde iki göz vardır.\n\n"
PS = "Görselde bir yaratıcı yazı planlama sayfası vardır: ortada başlık yazılacak boş bir kutu, çevresinde göz, kulak, burun, el ve dil simgeli not satırları, köşede ise soru işareti ve yanan bir ampul bulunmaktadır.\n\n"
GR = "Grafikte bir sınıfta yazılan 30 yaratıcı yazıda kullanılan anlatıcı türleri verilmiştir: 1. kişi (ben) anlatıcı 14, 3. kişi anlatıcı 10, nesne/hayvan anlatıcı 6."
S = []
S.append(Q("K", ["görselli", "uyaran"], "resim", R + IG + "<b>Bu görsel, yaratıcı yazıda en çok hangi düşünme biçimini harekete geçirmeyi amaçlar?</b>",
  ["\"Ya ... olsaydı?\" sorusuyla olağanüstü bir olay kurgulamayı", "Kutup bölgesinin iklimini bilimsel olarak açıklamayı", "İglo yapımının aşamalarını sıralamayı", "Köpek türlerini karşılaştırmayı"], "A", "Yaratıcı yazı uyaranları hayal gücünü tetikler.", "Kutupta çöl ve piramit olağanüstüdür.", "Doğru cevap A'dır.",
  {"B": "Karıştırılan kavram: bilgilendirici yazıdır.", "C": "Karıştırılan kavram: süreç yazısıdır.", "D": "Doğru ama ilgisiz: görselin amacı değildir."}, beceri="uyaranın amacı", mantik="K1 amaç", **V("V01")))
S.append(Q("O", ["görselli", "uyaran", "uzun şıklı"], "resim", R + IG + "<b>Bu görselden yola çıkarak yazılacak bir hikâye için en yaratıcı başlangıç cümlesi hangisidir?</b>",
  ["Kutup köpeği Buz, o sabah iglonun kapısından burnuna dolan sıcak kum kokusuyla uyandığında dünyanın ters döndüğünü anladı.", "Kutup bölgelerinde yaşayan insanlar evlerini buz bloklarından yaparlar.", "Köpekler insanların en sadık dostlarıdır ve her iklimde yaşayabilirler.", "Mısır'daki piramitler binlerce yıl önce firavunlar için yapılmıştır."], "A", "Yaratıcı başlangıç merak uyandırır ve görselin olağanüstülüğünü kullanır.", "A köpeği kişileştirir, kum ve kutbu birleştirir.", "Doğru cevap A'dır.",
  {"B": "Karıştırılan kavram: bilgi cümlesidir.", "C": "Aşırı genelleme: yaratıcı değildir.", "D": "Karıştırılan kavram: bilgi cümlesidir."}, beceri="yaratıcı başlangıç", mantik="K7 başlangıç", **V("V01")))
S.append(Q("Z", ["görselli", "uyaran", "öncüllü"], "resim", R + IG + "I. Görselde birbirine zıt iki farklı coğrafya bir araya getirilmiştir.\nII. Köpeğin şaşkınlığı, hikâyede olağanüstü durumun fark edilişi olarak kullanılabilir.\nIII. Görsel, yalnızca gerçekçi bir hikâye yazmaya uygundur.\n\n<b>Numaralanmış yargılardan hangileri doğrudur?</b>",
  ["I ve II", "Yalnız III", "I ve III", "I, II ve III"], "A", "Zıtlık ve olağanüstülük yaratıcı yazının kaynağıdır.", "Kar-çöl zıtlığı, soru işaretli köpek.", "Doğru cevap A'dır.",
  {"B": "Ters ilişki: fantastiktir.", "C": "Ters ilişki: III yanlıştır.", "D": "Ters ilişki: III yanlıştır."}, beceri="öncül değerlendirme", mantik="K3 öncül", sabit_sira=True, **V("V01")))
S.append(Q("K", ["görselli", "kurgu ögeleri"], "resim", R + KR + "<b>Çekilen kartlara göre kurgulanacak hikâyenin ögeleri hangisinde doğru verilmiştir?</b>",
  ["Kişi: çocuk · Yer: fiyort · Sorun: fırtına", "Kişi: köpek · Yer: piramit · Sorun: kayıp harita", "Kişi: çocuk · Yer: yel değirmeni · Sorun: eriyen buz", "Kişi: fiyort · Yer: çocuk · Sorun: fırtına"], "A", "Kurgu ögeleri kişi, yer ve sorundur.", "Çekilen kartlar: çocuk, fiyort, bulut.", "Doğru cevap A'dır.",
  {"B": "Görsel yanlış okunmuş: çekilen kartlar değildir.", "C": "Görsel yanlış okunmuş: yer ve sorun yanlıştır.", "D": "Karıştırılan kavram: kişi ve yer karışmıştır."}, beceri="kurgu ögesi", mantik="K2 öge", **V("V02")))
S.append(Q("O", ["görselli", "kurgu ögeleri", "bağlam"], "resim", R + KR + "<b>Bu kartlarla yazılacak hikâyenin olay örgüsüne en uygun özet hangisidir?</b>",
  ["Fiyort kıyısında balıkçı babasını bekleyen bir çocuk, yaklaşan fırtınayı fark edip köydekileri zamanında uyarır.", "Çölde kaybolan bir kervan, piramidin gölgesinde su bulur.", "Bir köpek, yel değirmeninin yanında kaybolan haritayı arar.", "Bir çocuk okulda yeni arkadaşlar edinir."], "A", "Olay örgüsü çekilen üç ögeyi birleştirmelidir.", "Çocuk, fiyort, fırtına.", "Doğru cevap A'dır.",
  {"B": "Görsel yanlış okunmuş: ögeler kartlarda yoktur.", "C": "Görsel yanlış okunmuş: ögeler kartlarda yoktur.", "D": "Eksik adım: yer ve sorun yoktur."}, beceri="olay örgüsü kurma", mantik="K8 örgü", baglam=True, **V("V02")))
S.append(Q("Z", ["görselli", "bakış açısı"], "resim", R + BA + "<b>2. paneldeki sahneye göre yazılacak hikâyenin anlatıcısı kimdir?</b>",
  ["Kuzey ışıkları", "Çocuk", "İglo", "Gözlemci bir yolcu"], "A", "Gözler anlatıcıyı gösterir.", "Işık şeridindeki gözler ve yukarıdan bakış.", "Doğru cevap A'dır.",
  {"B": "Karıştırılan kavram: 1. paneldir.", "C": "Görsel yanlış okunmuş: iglonun gözü yoktur.", "D": "Doğru ama ilgisiz: görselde yoktur."}, beceri="anlatıcı belirleme", mantik="K9 anlatıcı", sabit_sira=True, **V("V03")))
S.append(Q("K", ["görselli", "bakış açısı", "uzun şıklı"], "resim", R + BA + "<b>2. panele uygun olarak yazılmış cümle hangisidir?</b>",
  ["Gökyüzünden aşağı baktığımda, beyaz örtünün üstünde karınca kadar küçük bir çocuğun bana el salladığını gördüm.", "Başımı kaldırdığımda gökyüzünde yeşil ve mor ışıkların dans ettiğini gördüm.", "Çocuk, iglonun önünde durup saatlerce gökyüzünü izledi.", "Kuzey ışıkları, güneşten gelen parçacıkların atmosferle etkileşimiyle oluşur."], "A", "Bakış açısı anlatıcının konumuna göre belirlenir.", "Yukarıdan, ışıkların gözünden bakış.", "Doğru cevap A'dır.",
  {"B": "Karıştırılan kavram: 1. paneldir.", "C": "Karıştırılan kavram: 3. kişi anlatımdır.", "D": "Karıştırılan kavram: bilgi cümlesidir."}, beceri="bakış açısına uygun yazma", mantik="K10 bakış", **V("V03")))
S.append(Q("O", ["görselli", "bakış açısı", "öncüllü"], "resim", R + BA + "I. 1. panel bir insanın gözünden anlatıma uygundur.\nII. 2. panelde kişileştirme kullanılmıştır.\nIII. İki panel aynı sahneyi farklı bakış açılarından gösterir.\n\n<b>Numaralanmış yargılardan hangileri doğrudur?</b>",
  ["I, II ve III", "Yalnız I", "I ve II", "II ve III"], "A", "Bakış açısı değişince anlatım da değişir.", "Çocuk, gözlü ışıklar, aynı sahne.", "Doğru cevap A'dır.",
  {"B": "Eksik adım: II ve III de doğrudur.", "C": "Eksik adım: III de doğrudur.", "D": "Eksik adım: I de doğrudur."}, beceri="öncül değerlendirme", mantik="K3b bakış öncül", sabit_sira=True, **V("V03")))
S.append(Q("Z", ["görselli", "duyu"], "resim", R + PS + "<b>Planlama sayfasındaki duyu simgelerinin yaratıcı yazıya katkısı hangisidir?</b>",
  ["Okurun anlatılan dünyayı görüp duyup hissetmesini sağlayan canlı ayrıntılar üretmek", "Yazının başlığını belirlemek", "Yazıyı kısa tutmak", "Yazım yanlışlarını bulmak"], "A", "Duyu ayrıntısı betimlemeyi canlandırır.", "Beş duyu simgesi.", "Doğru cevap A'dır.",
  {"B": "Karıştırılan kavram: ortadaki kutudur.", "C": "Doğru ama ilgisiz: amaç değildir.", "D": "Karıştırılan kavram: gözden geçirmedir."}, beceri="duyu ayrıntısı", mantik="K11 duyu", **V("V04")))
S.append(Q("K", ["görselli", "duyu", "bağlam"], "resim", R + PS + "Ece, \"Fiyortta bir gece\" hikâyesi için planlama sayfasının kulak satırına bir not yazacaktır.\n\n<b>Ece'nin yazması en uygun not hangisidir?</b>",
  ["Kayalara çarpan dalgaların uğultusu", "Gökyüzündeki yeşil ışıklar", "Tuzlu deniz kokusu", "Buz gibi rüzgârın yüzü kesmesi"], "A", "Her satır kendi duyusuna ait olmalıdır.", "Uğultu işitmeye aittir.", "Doğru cevap A'dır.",
  {"B": "Karıştırılan kavram: göz satırıdır.", "C": "Karıştırılan kavram: burun satırıdır.", "D": "Karıştırılan kavram: el (dokunma) satırıdır."}, beceri="duyu eşleme", mantik="K12 duyu eşleme", baglam=True, **V("V04")))
S.append(Q("O", ["görselli", "duyu"], "resim", R + PS + "<b>Sayfanın köşesindeki soru işareti ve ampul, yazara hangi yaratıcı yazma yolunu hatırlatır?</b>",
  ["Olağan bir durumu \"Ya ... olsaydı?\" sorusuyla değiştirip yeni bir fikir üretmeyi", "Yazının sonunda okura soru sormayı", "Metindeki soru cümlelerini saymayı", "Yazıyı elektrik konusunda yazmayı"], "A", "Soru ve ampul hayal gücünü uyarır.", "Soru → fikir.", "Doğru cevap A'dır.",
  {"B": "Doğru ama ilgisiz: simgenin anlamı değildir.", "C": "Doğru ama ilgisiz: amaçsızdır.", "D": "Aşırı genelleme: simge gerçek anlamda değildir."}, beceri="simge yorumlama", mantik="K13 simge", **V("V04")))
S.append(Q("Z", ["grafikli", "anlatıcı"], "grafik", GR + "\n\n<b>Grafiğe göre yazıların yüzde kaçında kişileştirme yoluyla anlatıcı seçilmiştir?</b>",
  ["%20", "%30", "%33", "%47"], "A", "Nesne/hayvan anlatıcı kişileştirmedir.", "6/30 = %20.", "Doğru cevap A'dır.",
  {"B": "İşlem hatası: 6/20 alınmıştır.", "C": "Görsel yanlış okunmuş: 10/30'dur.", "D": "Görsel yanlış okunmuş: 14/30'dur."}, beceri="grafik hesap", mantik="K15 hesap", **V("V05")))
S.append(Q("K", ["grafikli", "öncüllü"], "grafik", GR + "\n\nI. Yazıların yarısından azında 1. kişi anlatıcı kullanılmıştır.\nII. 3. kişi anlatıcılı yazılar, nesne/hayvan anlatıcılı yazılardan 4 fazladır.\nIII. Kişileştirmeli anlatıcı en az tercih edilen türdür.\n\n<b>Numaralanmış yargılardan hangileri doğrudur?</b>",
  ["I, II ve III", "Yalnız II", "I ve III", "II ve III"], "A", "Değerler karşılaştırılır.", "14 < 15; 10 − 6 = 4; 6 en küçük.", "Doğru cevap A'dır.",
  {"B": "Eksik adım: I ve III de doğrudur.", "C": "Eksik adım: II de doğrudur.", "D": "İşlem hatası: 14, 15'ten azdır."}, beceri="grafik öncül", mantik="K16 öncül grafik", sabit_sira=True, **V("V05")))
S.append(Q("O", ["grafikli", "uzun şıklı"], "grafik", GR + "\n\n<b>Öğretmenin bu sonuçlara göre vereceği en uygun ödev hangisidir?</b>",
  ["Bir nesnenin ya da hayvanın gözünden, onu kişileştirerek kısa bir hikâye yazmak", "Yalnızca 1. kişi anlatıcıyla bir anı yazmak", "Anlatıcısız bir bilgi metni hazırlamak", "Var olan hikâyeleri aynen kopyalamak"], "A", "Ödev, az kullanılan becerinin geliştirilmesine yönelir.", "Nesne/hayvan anlatıcı en az kullanılmıştır (6).", "Doğru cevap A'dır.",
  {"B": "Ters ilişki: zaten en çok kullanılandır.", "C": "Doğru ama ilgisiz: yaratıcı yazı değildir.", "D": "Ters ilişki: yaratıcılığa aykırıdır."}, beceri="veriye dayalı karar", mantik="K14 karar", **V("V05")))
T1 = "Kalemim masanın üstünden bana bakıp iç çekti: \"Bütün gün yazı yazdın, beni hiç dinlendirmedin. Bari şimdi beni kalemliğe koy da biraz uyuyayım.\""
S.append(Q("Z", ["metin", "söz sanatı"], "metin", T1 + "\n\n<b>Bu metinde yaratıcı yazıda kullanılan hangi anlatım yolundan yararlanılmıştır?</b>",
  ["Kişileştirme", "Karşılaştırma", "Tanımlama", "Sayısal verilerden yararlanma"], "A", "İnsana özgü özellikleri varlıklara aktarmak kişileştirmedir.", "Kalem bakıyor, iç çekiyor, konuşuyor.", "Doğru cevap A'dır.",
  {"B": "Karıştırılan kavram: iki varlık karşılaştırılmaz.", "C": "Karıştırılan kavram: tanım yoktur.", "D": "Karıştırılan kavram: sayı yoktur."}, beceri="anlatım yolu", mantik="K4 kişileştirme", sabit_sira=True))
T2 = "Sınıfta \"Bir gün okulumuzun bütün kapıları farklı ülkelere açılsaydı...\" konulu bir yaratıcı yazı etkinliği yapılacaktır."
S.append(Q("K", ["metin", "bağlam"], "metin", T2 + "\n\n<b>Bu konuya uygun yazılmış en yaratıcı paragraf başlangıcı hangisidir?</b>",
  ["Sabah Türkçe sınıfının kapısını açtığımda karşıma Norveç'in buz gibi rüzgârı ve bir fiyortun mavi suları çıktı.", "Okulumuzda yirmi dört sınıf ve bir kütüphane bulunmaktadır.", "Dünyada iki yüze yakın ülke vardır.", "Okul kapıları sabah sekizde açılır, akşam beşte kapanır."], "A", "Yaratıcı yazı, olağanüstü durumu somut ayrıntıyla canlandırır.", "Sınıf kapısı - Norveç fiyortu.", "Doğru cevap A'dır.",
  {"B": "Karıştırılan kavram: bilgi cümlesidir.", "C": "Karıştırılan kavram: bilgi cümlesidir.", "D": "Karıştırılan kavram: gerçek bilgidir."}, beceri="yaratıcı paragraf", mantik="K17 paragraf", baglam=True))
T3 = "(I) Ay avcısı Eskimo çocuğu Aput, bir gece gökyüzündeki ayı oltasıyla yakalamaya karar verdi. (II) Eskimolar kutup bölgesinde yaşayan bir halktır. (III) Oltasını fırlattığında ay, bir balık gibi çırpınarak iglosunun önüne düştü. (IV) Aput, ayın ışığıyla bütün köyü aydınlattı."
S.append(Q("O", ["metin", "öncüllü"], "metin", T3 + "\n\n<b>Numaralanmış cümlelerden hangisi yaratıcı anlatımın akışını bozmaktadır?</b>",
  ["II", "I", "III", "IV"], "A", "Bilgi cümlesi kurgusal akışı keser.", "II ansiklopedik bilgidir.", "Doğru cevap A'dır.",
  {"B": "Ters ilişki: kurgunun başlangıcıdır.", "C": "Ters ilişki: olağanüstü olaydır.", "D": "Ters ilişki: sonuçtur."}, beceri="akışı bozan cümle", mantik="K18 akış"))
T4 = "Yaratıcı yazı, sıradan bir nesneye ya da olaya başka bir gözle bakmakla başlar. Bir yaprağın düşüşü, bir çaydanlığın sesi bile hayal gücüyle bir hikâyeye dönüşebilir. Önemli olan, okura daha önce düşünmediği bir dünyanın kapısını aralamaktır."
S.append(Q("Z", ["metin", "ana fikir"], "metin", T4 + "\n\n<b>Bu metnin ana fikri hangisidir?</b>",
  ["Yaratıcı yazı, sıradan olanı hayal gücüyle yeni ve farklı bir bakışla anlatmaktır.", "Yaratıcı yazı yalnızca olağanüstü olaylarla yazılır.", "Yaprak ve çaydanlık en iyi hikâye konularıdır.", "Okurlar yalnızca bildikleri dünyayı okumak ister."], "A", "Metin bakış açısı ve hayal gücünü vurgular.", "'Başka bir gözle bakmak'.", "Doğru cevap A'dır.",
  {"B": "Ters ilişki: sıradan olandan başlar.", "C": "Aşırı genelleme: örnektir.", "D": "Ters ilişki: yeni dünya vurgulanır."}, beceri="ana fikir", mantik="K5 ana fikir", sabit_sira=True))
T5 = "Berk, yaratıcı yazısında olağanüstü bir olay kurgulamış; ancak hikâyesi \"Sonra uyandım, hepsi bir rüyaymış.\" cümlesiyle bitmiştir. Öğretmeni bu sonun okuru hayal kırıklığına uğratabileceğini söylemiştir."
S.append(Q("K", ["metin", "bağlam", "uzun şıklı"], "metin", T5 + "\n\n<b>Berk'in hikâyesinin sonunu daha yaratıcı hâle getirmek için hangisini yapması uygun olur?</b>",
  ["Olağanüstü olayın kahramanda bıraktığı bir iz ya da değişiklikle, okuru düşündüren beklenmedik bir son yazmak", "Hikâyeyi hiç bitirmeden yarım bırakmak ve okurdan sonunu tahmin etmesini istemeden teslim etmek", "Sonu aynı bırakıp hikâyenin başına bir bilgi paragrafı eklemek", "Hikâyedeki olağanüstü olayları silerek gerçekçi bir anıya dönüştürmek"], "A", "Etkileyici son, kurguyu anlamlı biçimde tamamlar.", "Rüya sonu kalıplaşmıştır.", "Doğru cevap A'dır.",
  {"B": "Eksik adım: son yoktur.", "C": "Doğru ama ilgisiz: sorun sondadır.", "D": "Ters ilişki: yaratıcılık kaybolur."}, beceri="son yazma", mantik="K19 son", baglam=True))
T6 = "Fiyortun kıyısındaki eski yel değirmeni, rüzgâr her estiğinde kanatlarını çevirip köyün çocuklarına uzak denizlerin masallarını fısıldardı."
S.append(Q("O", ["metin", "duyu"], "metin", T6 + "\n\n<b>Bu cümleyle ilgili aşağıdakilerden hangisi söylenemez?</b>",
  ["Olaylar bilimsel verilerle açıklanmıştır.", "Cansız bir varlık kişileştirilmiştir.", "İşitme duyusuna seslenen bir ayrıntı vardır.", "Yer, belirgin bir mekân olarak verilmiştir."], "A", "Yaratıcı cümlede bilimsel açıklama yoktur.", "Değirmen fısıldar; fiyort kıyısı.", "Doğru cevap A'dır.",
  {"B": "Metin yanlış okunmuş: fısıldamak kişileştirmedir.", "C": "Metin yanlış okunmuş: fısıltı işitseldir.", "D": "Metin yanlış okunmuş: fiyort kıyısı vardır."}, beceri="olumsuz yargı", mantik="K20 olumsuz"))
O = []
O.append(M("K", "resim", R + IG.strip(),
  [("a", "Görseldeki olağanüstü durumu ve bunu oluşturan zıt ögeleri yazınız.", "Kutuptaki iglodan çöl çıkıyor · kar-kum, iglo-piramit, kutup-palmiye", 6),
   ("b", "Görselden yola çıkan hikâye için \"Ya ... olsaydı?\" sorusu ve bir başlık yazınız.", "Örnek: Ya iglonun kapısı Mısır'a açılsaydı? · Buz ile Kum", 6)],
  "a ve b doğru: 12 puan.", "a 6; b soru 3, başlık 3.", "Görsel yorumlanamamış.", **W("V01")))
O.append(M("O", "resim", R + KR.strip(),
  [("a", "Çekilen kartlara göre hikâyenin kişi, yer ve sorununu yazınız.", "Çocuk · fiyort · fırtına", 6),
   ("b", "Bu ögelerle hikâyenin giriş paragrafını yazınız (3-4 cümle).", "Üç ögeyi içeren, merak uyandıran giriş", 6)],
  "a ve b doğru: 12 puan.", "a her öge 2; b 6.", "Kartlar okunamamış.", **W("V02")))
O.append(M("O", "resim", R + BA.strip(),
  [("a", "İki paneldeki anlatıcıları ve bakış açılarını yazınız.", "1: çocuk, yerden yukarı · 2: kuzey ışıkları, yukarıdan aşağı", 6),
   ("b", "2. panelin anlatıcısının ağzından iki cümle yazınız.", "Kişileştirilmiş ışıkların ağzından 1. kişi iki cümle", 6)],
  "a ve b doğru: 12 puan.", "a 6; b her cümle 3.", "Anlatıcılar belirlenememiş.", **W("V03")))
O.append(M("Z", "grafik", GR,
  [("a", "Her anlatıcı türünün yüzdesini yazınız.", "1. kişi %47 (yaklaşık), 3. kişi %33 (yaklaşık), nesne/hayvan %20", 5),
   ("b", "Nesne/hayvan anlatıcı kullanmanın yaratıcı yazıya bir katkısını yazınız.", "Örnek: Okura alışılmadık bir bakış açısı sunar.", 6)],
  "a ve b doğru: 11 puan.", "a 5; b 6.", "Grafik okunamamış.", **W("V05")))
O.append(M("Z", "metin", "\"Bir sabah uyandığınızda pencerenizden bambaşka bir ülkenin manzarası görünseydi...\" durumunu düşününüz. Bu durumu anlatan yaratıcı bir hikâye yazınız. Hikâyenizde kişi, yer ve sorun ögelerine yer veriniz; en az üç duyuya ait ayrıntı kullanınız; olağanüstü olayı okuru şaşırtacak, rüya ile bitmeyen bir sonla tamamlayınız. Hikâyenize ilgi çekici bir başlık koyunuz. Hikâyeniz en az 8 cümle olsun.",
  [], "Ölçütlerin tamamı: 53 puan.", "Özgün başlık 4; kişi-yer-sorun 12; üç duyu ayrıntısı 9; olağanüstü kurgunun tutarlılığı 10; yaratıcı, rüyayla bitmeyen son 7; en az 8 cümle 3; yazım-noktalama 8.", "Hikâye yazılmamış.",
  puan=53, beklenen="Başlıklı; kişi, yer ve sorunu olan; üç duyuya yer veren; özgün sonlu en az 8 cümlelik yaratıcı hikâye.", cevap_mm=120))
bitir(6, K, MET, H, "T6_Y7", "Yaratıcı Yazı", S, O, kok)
