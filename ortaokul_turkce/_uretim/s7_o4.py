"""7 · T.O.7.4 · Anlamını bilmediği söz varlığı unsurlarının anlamını tahmin edebilme · Test 01 (20) + OYSS 01 (5)."""
import sys; sys.path.insert(0, "/mnt/project-files/ortaokul_turkce/_calisma/gen5")
from ortak5 import *
K = "T.O.7.4"; MET = "Metinde geçen anlamını bilmediği söz varlığı unsurlarının anlamını tahmin edebilme"
H = "1. Tema · 1-6. hafta · bilinmeyen sözcüğün anlamını tahmin"
ETIKETLI = {}
TARIF = {
 "V01": "Denize uzanan ahşap iskele, babalarında martılar; ucunda oltalı Emre, yanında bağlı kayık.",
 "V02": "Kayalığın üstünde kanatlarını açık tutarak süzülen martı; yatay rüzgâr çizgileri.",
 "V03": "Kesik beyaz çizgili uzun asfalt pistte uçak; kenarda ışıklar; telin arkasında Can.",
 "V04": "Sokakta tekerlekli simit tezgâhının yanında simitçi; yerde iki sokak boyunca kesik çizgili iz.",
 "V05": "Gece çadırın önünde tüfeği omzunda yürüyen asker; çadırda uyuyanlar; ay ve yıldızlar.",
 "V06": "Taş duvarda açık pencere; pencerenin önündeki çıkıntıda saksılar ve uyuyan kedi.",
 "V07": "Karanlık odada masadaki gaz lambasının sarı ışık halkası; yanında kitap okuyan dede.",
 "V08": "Okul önünde bayrak direğinin yarısında bayrak; dibinde çelenk; başı eğik öğrenciler.",
 "V09": "Sahnede yüksek ahşap masanın arkasında mikrofonla konuşan Defne; izleyiciler.",
 "V10": "Askıda dirseğinde ve cebinde farklı renk kumaş parçaları dikili ceket; yanında makas ve iğne iplik.",
 "V11": "Masadaki eski makinenin tuşuna basan memur; pencereden direkler arasında uzanan teller.",
 "G01": "Sütun grafik: bilinmeyen sözcük için yol: cümleden tahmin 11, sözlük 8, sorma 6, atlama 5.",
 "V12": "Kağnıda üst üste ağır sandıklar; yerdeki açık sandıkta dizili mermiler; öküzlerin yanında kadın.",
}
kok, SET, V, W = kur(7, K, TARIF, ETIKETLI)
GK = "/mnt/project-files/gorseller/turkce/7/T.O.7.4/"
bar(GK + "T7_O4_G01.png", ["Cümleden tahmin", "Sözlüğe bakma", "Birine sorma", "Atlayıp geçme"], [11, 8, 6, 5], "Bilinmeyen sözcükte kullanılan yol", 12, "Öğrenci sayısı")
R = "Görseli inceleyiniz.\n\n"
D = {
"V01": "Görselde denize doğru uzanan ahşap bir yapının ucunda Emre oltasıyla balık tutmaktadır; yapının direklerinde martılar durmakta, yanına küçük bir kayık bağlanmıştır.",
"V02": "Görselde bir martı kayalığın üstünde kanatlarını hiç çırpmadan, açık tutarak rüzgârla havada ilerlemektedir.",
"V03": "Görselde Can tel örgünün arkasından, kesik beyaz çizgili uzun bir asfalt yolun üzerinde havalanmaya hazırlanan uçağı izlemektedir.",
"V04": "Görselde bir simitçi, tekerlekli tezgâhıyla sokakta durmaktadır; yerdeki kesik çizgili iz, tezgâhın iki sokak boyunca dolaştığını göstermektedir.",
"V05": "Görselde gece, bir çadırın önünde tüfeğini omzuna almış bir asker uyanık beklemektedir; diğer askerler çadırda uyumaktadır.",
"V06": "Görselde taş bir evin açık penceresinin önündeki dar çıkıntının üstünde saksı çiçekleri ve uyuyan bir kedi vardır.",
"V07": "Görselde elektrik olmayan karanlık bir köy odasında, masada yanan bir lambanın çevresine sarı ışık yayıldığı görülmektedir; dede bu ışıkta kitap okumaktadır.",
"V08": "Görselde okul bahçesindeki bayrak direğinde bayrak, direğin yarısında durmaktadır; direğin dibinde çiçek çelengi vardır, öğrenciler başları öne eğik sessizce durmaktadır.",
"V09": "Görselde bir bilgi yarışmasında Defne, sahnedeki yüksek ahşap masanın arkasında durmuş, üstündeki mikrofona konuşmaktadır; izleyiciler onu dinlemektedir.",
"V10": "Görselde askıda eski bir ceket vardır; ceketin dirseğine ve cebine farklı renklerde kumaş parçaları dikilmiştir. Yanında makas ve iğne iplik durmaktadır.",
"V11": "Görselde eski bir postanede bir memur, masadaki makinenin tuşuna basmaktadır; pencereden direkler arasında uzanan teller görünmektedir.",
"V12": "Görselde bir kağnının üstüne ağır tahta sandıklar bağlanmıştır; yere indirilen bir sandığın kapağı açıktır ve içinde dizili mermiler görülmektedir. Kağnıyı çeken öküzlerin yanında bir kadın durmaktadır.",
}
def q(z, v, cumle, sozcuk, o, veri, c, mantik, kal=[], **k):
    return Q(z, ["görselli", "sözcük anlamı"] + kal, "resim", R + D[v] + "\n\n\"" + cumle + "\"\n\n<b>Görsel ve cümleden yararlanıldığında \"" + sozcuk + "\" sözcüğünün anlamı aşağıdakilerden hangisidir?</b>",
      o, "A", "Bilinmeyen sözcüğün anlamı bağlamdan ve görselden tahmin edilir.", veri, "Doğru cevap A'dır.", c, beceri="bağlamdan anlam tahmini", mantik=mantik, **k, **V(v))
S = []
S.append(q("K", "V01", "Emre her sabah iskelenin ucuna gidip oltasını denize sarkıtırdı.", "iskele",
  ["Kıyıdan denize doğru uzanan, gemilerin yanaştığı yapı", "Denizin ortasındaki küçük ada", "Balık satılan pazar yeri", "Kayıkların yapıldığı atölye"], "Denize uzanan, kayık bağlanan ahşap yapı.",
  {"B": "Bağlama uymayan anlam: kıyıya bağlıdır.", "C": "Bağlama uymayan anlam: satış yok.", "D": "Bağlama uymayan anlam: yapım yeri değil."}, "K1 iskele"))
S.append(q("O", "V02", "Martı, kanatlarını hiç oynatmadan rüzgârın üstünde süzülüyordu.", "süzülmek",
  ["Kanat çırpmadan, kayar gibi yavaşça uçmak", "Hızla kanat çırparak yükselmek", "Suya dalmak", "Yere konmak"], "Açık ve hareketsiz kanatlar.",
  {"B": "Ters anlam: kanat çırpmıyor.", "C": "Bağlama uymayan anlam: havadadır.", "D": "Bağlama uymayan anlam: uçuyor."}, "K2 süzülmek"))
S.append(q("Z", "V03", "Uçak piste çıktı ve kalkış için işaret bekledi.", "pist",
  ["Uçakların kalkıp indiği, özel olarak düzenlenmiş uzun yol", "Uçakların bakım yapıldığı kapalı alan", "Yolcuların beklediği salon", "Uçağın kanadı"], "Kesik çizgili uzun asfalt yol.",
  {"B": "Bağlama uymayan anlam: kapalı değil.", "C": "Bağlama uymayan anlam: salon değil.", "D": "Bağlama uymayan anlam: uçağın parçası değil."}, "K3 pist"))
S.append(q("K", "V04", "Seyyar simitçi, tezgâhını iterek mahalleyi sokak sokak dolaşırdı.", "seyyar",
  ["Bir yerde durmayıp dolaşarak iş yapan", "Dükkânı olan", "Çok yaşlı", "Simit yapan usta"], "Tekerlekli tezgâh ve iki sokak boyunca iz.",
  {"B": "Ters anlam: sabit yeri yok.", "C": "Bağlama uymayan anlam: yaş belirtilmez.", "D": "Bağlama uymayan anlam: satıcıdır."}, "K4 seyyar"))
S.append(q("O", "V05", "Arkadaşları uyurken o, sabaha kadar çadırın önünde nöbet tuttu.", "nöbet tutmak",
  ["Başkaları dinlenirken bir yeri beklemek ve korumak", "Uyumak", "Yemek pişirmek", "Yolculuğa çıkmak"], "Uyanık bekleyen asker, uyuyan diğerleri.",
  {"B": "Ters anlam: uyanıktır.", "C": "Bağlama uymayan anlam: görselde yok.", "D": "Bağlama uymayan anlam: bekliyor."}, "K5 nöbet"))
S.append(q("Z", "V06", "Kedi, güneşte ısınan pervazın üstünde mışıl mışıl uyuyordu.", "pervaz",
  ["Pencerenin önündeki dar çıkıntı", "Evin çatısı", "Bahçe kapısı", "Odanın tavanı"], "Saksıların ve kedinin durduğu çıkıntı.",
  {"B": "Bağlama uymayan anlam: çatı görünmüyor.", "C": "Bağlama uymayan anlam: kapı yok.", "D": "Bağlama uymayan anlam: içeride değil."}, "K6 pervaz"))
S.append(q("K", "V07", "Elektrik gelmeyen köyde dedem, geceleri kandilin titrek ışığında kitap okurdu.", "kandil",
  ["Yağ ya da gazla yanarak ışık veren küçük lamba", "Elektrikli avize", "Kitap ayracı", "Gözlük"], "Elektriksiz oda, yanan lamba ve ışık halkası.",
  {"B": "Ters anlam: elektrik yoktur.", "C": "Bağlama uymayan anlam: ışık vermez.", "D": "Bağlama uymayan anlam: ışık vermez."}, "K7 kandil"))
S.append(q("O", "V08", "Öğretmenimizin vefatı üzerine okulda bayrak yarıya indirildi ve herkes derin bir matem içinde sessizce bekledi.", "matem",
  ["Ölüm nedeniyle duyulan derin üzüntü, yas", "Büyük bir sevinç", "Heyecanlı bir bekleyiş", "Bayram kutlaması"], "Yarıya inmiş bayrak, çelenk, eğik başlar.",
  {"B": "Ters anlam: üzüntü vardır.", "C": "Bağlama uymayan anlam: yas vardır.", "D": "Ters anlam: kutlama değildir."}, "K8 matem"))
S.append(q("Z", "V09", "Defne kürsüye çıkınca salon sessizliğe büründü.", "kürsü",
  ["Konuşmacının arkasında durduğu yüksekçe masa", "Seyirci koltuğu", "Sahne perdesi", "Mikrofon kablosu"], "Defne'nin arkasında durduğu ahşap masa.",
  {"B": "Bağlama uymayan anlam: seyirciler ayaktadır.", "C": "Bağlama uymayan anlam: perde ayrıdır.", "D": "Dar kapsam: mikrofon ayrıdır."}, "K9 kürsü"))
S.append(q("K", "V10", "Babaannem dedemin eski ceketinin yırtık dirseğine renkli bir yama dikti.", "yama",
  ["Yırtık ya da delik yerin üstüne dikilen kumaş parçası", "Yeni bir ceket", "Ceketin düğmesi", "Ceketin astarı"], "Dirsekte ve cepte farklı renkli parçalar.",
  {"B": "Bağlama uymayan anlam: eski ceket.", "C": "Bağlama uymayan anlam: düğme değil.", "D": "Bağlama uymayan anlam: içte değil."}, "K10 yama"))
S.append(q("O", "V11", "Cepheden gelen haber, postaneye telgrafla ulaştı.", "telgraf",
  ["Tellerle uzak yerlere haber ileten araç ya da bu yolla gönderilen haber", "Mektup zarfı", "Posta pulu", "Gazete"], "Tuşlu makine ve direkler arasındaki teller.",
  {"B": "Bağlama uymayan anlam: tel yoktur.", "C": "Bağlama uymayan anlam: pul değil.", "D": "Bağlama uymayan anlam: basılı değil."}, "K11 telgraf"))
S.append(q("Z", "V12", "Kadınlar, kağnılarla cepheye cephane taşıdı.", "cephane",
  ["Savaşta kullanılan mermi, barut gibi malzemeler", "Yiyecek", "Giysi", "Tarım aleti"], "Açık sandıkta dizili mermiler.",
  {"B": "Bağlama uymayan anlam: mermi görünür.", "C": "Bağlama uymayan anlam: mermi görünür.", "D": "Bağlama uymayan anlam: mermi görünür."}, "K12 cephane"))
S.append(Q("K", ["grafikli", "öncüllü"], "grafik", "Grafikte 7/B sınıfındaki öğrencilerin bilmedikleri bir sözcüğün anlamını bulmak için en çok kullandıkları yollar verilmiştir: cümleden tahmin 11, sözlüğe bakma 8, birine sorma 6, atlayıp geçme 5.\n\nI. Grafikte toplam 30 öğrencinin yanıtı gösterilmiştir.\nII. Bağlamdan tahmin etmek en çok kullanılan yoldur.\nIII. Sözcüğü atlayıp geçenler, birine soranlardan fazladır.\n\n<b>Numaralanmış yargılardan hangileri doğrudur?</b>",
  ["I ve II", "Yalnız III", "II ve III", "I, II ve III"], "A", "Değerler karşılaştırılır.", "11+8+6+5 = 30; 11 en büyük; 5 < 6.", "Doğru cevap A'dır.",
  {"B": "Görsel yanlış okunmuş: 5 < 6.", "C": "Görsel yanlış okunmuş: III yanlıştır.", "D": "Görsel yanlış okunmuş: III yanlıştır."}, beceri="grafik öncül", mantik="K15 grafik", sabit_sira=True, **V("G01")))
T1 = "Kurtuluş Savaşı yıllarında Anadolu'nun dört bir yanından gelen gönüllüler, yokluk içinde bile azimlerini yitirmediler; açlığa, soğuğa, yorgunluğa rağmen hedeflerinden vazgeçmediler."
S.append(Q("O", ["metin", "bağlam"], "metin", T1 + "\n\n<b>Bu metinde geçen \"azim\" sözcüğünün anlamı hangisidir?</b>",
  ["Zorluklara rağmen bir işi başarmak için gösterilen kararlılık", "Yorgunluk", "Korku", "Açlık"], "A", "Bağlamdaki ipuçları ('rağmen vazgeçmediler') anlamı gösterir.", "Zorluklara rağmen vazgeçmeme.", "Doğru cevap A'dır.",
  {"B": "Ters anlam: zorluktur.", "C": "Ters anlam: kararlılığın zıttıdır.", "D": "Ters anlam: zorluktur."}, beceri="bağlamdan anlam", mantik="K13 azim"))
T2 = "Dedem çok cömert bir insandı; kapısını çalan kimseyi eli boş göndermez, elindekini herkesle paylaşırdı."
S.append(Q("Z", ["metin", "açıklama ipucu"], "metin", T2 + "\n\n<b>\"cömert\" sözcüğünün anlamını tahmin etmeye yardım eden ipucu hangisidir?</b>",
  ["Noktalı virgülden sonra gelen açıklama", "Cümlenin başındaki \"dedem\" sözcüğü", "\"kapı\" sözcüğü", "Cümlenin uzunluğu"], "A", "Açıklama yapılan bölüm anlam ipucu verir.", "'Eli boş göndermez, paylaşırdı.'", "Doğru cevap A'dır.",
  {"B": "Doğru ama ilgisiz: anlam ipucu değil.", "C": "Dar kapsam: tek başına yetmez.", "D": "Doğru ama ilgisiz: ipucu değil."}, beceri="ipucu belirleme", mantik="K14 ipucu"))
T3 = "Kardeşim çok çekingen bir çocuktur. Misafir gelince odasına kaçar, kimseyle konuşmaya cesaret edemez. Oysa ablam tam tersine çok girişkendir."
S.append(Q("K", ["metin", "zıtlık ipucu"], "metin", T3 + "\n\n<b>Metne göre \"girişken\" sözcüğünün anlamı hangisidir?</b>",
  ["İnsanlarla kolayca iletişim kuran, atılgan", "Utangaç, sıkılgan", "Sessiz ve yalnızlığı seven", "Kolay korkan"], "A", "'Tam tersine' zıtlık ipucudur.", "Çekingenin zıttı.", "Doğru cevap A'dır.",
  {"B": "Ters anlam: çekingen anlamıdır.", "C": "Ters anlam: kardeşin özelliğidir.", "D": "Ters anlam: kardeşin özelliğidir."}, beceri="zıtlıktan anlam", mantik="K16 zıtlık"))
T4 = "(I) Yazar eserinde \"Ihlamurların gölgesinde serinledik.\" diyor. (II) Yazar \"Gökyüzü lacivert, deniz ise masmaviydi.\" diyor. (III) Yazar \"Dağın eteğinde, yani alt kısmında bir köy vardı.\" diyor. (IV) Yazar \"Mahalleye yeni bir bakkal açıldı.\" diyor."
S.append(Q("O", ["metin", "öncüllü"], "metin", T4 + "\n\n<b>Numaralanmış cümlelerin hangisinde bir sözcüğün anlamı \"yani\" ile açıklanarak okura ipucu verilmiştir?</b>",
  ["III", "I", "II", "IV"], "A", "'Yani' açıklama ipucudur.", "'Eteğinde, yani alt kısmında.'", "Doğru cevap A'dır.",
  {"B": "Açıklama yok.", "C": "Açıklama yok.", "D": "Açıklama yok."}, beceri="açıklama ipucu", mantik="K17 yani"))
T5 = "Can, okuduğu kitapta \"Köyde herkes imeceye katıldı; kimi tarlada çalıştı, kimi yemek taşıdı, kimi de çocuklara baktı.\" cümlesini görmüş ancak \"imece\" sözcüğünün anlamını bilmemektedir."
S.append(Q("Z", ["metin", "bağlam", "uzun şıklı"], "metin", T5 + "\n\n<b>Can'ın bu sözcüğün anlamını tahmin etmek için izlemesi gereken en uygun yol hangisidir?</b>",
  ["Cümlenin devamındaki herkesin bir iş yaptığını gösteren açıklamaya bakarak \"birlikte, yardımlaşarak iş yapma\" anlamını tahmin etmek, sonra sözlükten doğrulamak", "Sözcüğü atlayıp kitabın bir sonraki bölümüne geçmek", "Sözcüğün yalnızca ilk harfine bakarak anlamını tahmin etmek", "Sözcüğün sesine bakarak kötü bir anlamı olduğunu düşünmek"], "A", "Tahmin bağlamdan yapılır, sözlükle doğrulanır.", "'Herkes', 'kimi... kimi...'.", "Doğru cevap A'dır.",
  {"B": "Ters ilişki: anlam kaybolur.", "C": "Dayanaksız tahmin.", "D": "Dayanaksız tahmin."}, beceri="tahmin stratejisi", mantik="K18 strateji", baglam=True))
T6 = "\"Yağmurdan sonra her yer zümrüt yeşiline büründü; ağaçların yaprakları ışıl ışıl parlıyordu.\""
S.append(Q("K", ["metin", "bağlam"], "metin", "Bir öğrenci şu cümlede geçen \"zümrüt\" sözcüğünün anlamını bilmemektedir: " + T6 + "\n\n<b>Öğrenci cümleden yola çıkarak bu sözcük için hangi tahmini yapabilir?</b>",
  ["Parlak, canlı bir yeşil rengi olan değerli bir taş", "Bir yağmur türü", "Bir ağaç adı", "Kuru, solgun bir renk"], "A", "Renk ve parlaklık ipuçları birlikte değerlendirilir.", "'Yeşiline büründü', 'ışıl ışıl'.", "Doğru cevap A'dır.",
  {"B": "Bağlama uymayan anlam: renk sıfatıdır.", "C": "Bağlama uymayan anlam: renk belirtir.", "D": "Ters anlam: parlak ve canlıdır."}, beceri="renk sözcüğü tahmini", mantik="K19 zümrüt", baglam=True))
T7 = "Bilinmeyen bir sözcükle karşılaşan okur, hemen sözlüğe koşmak yerine önce cümleye ve çevresindeki sözcüklere bakarak bir tahmin yapmalıdır. Bu alışkanlık hem okumayı kesintiye uğratmaz hem de okurun dil sezgisini güçlendirir."
S.append(Q("O", ["metin", "ana fikir"], "metin", T7 + "\n\n<b>Bu metnin ana fikri hangisidir?</b>",
  ["Bilinmeyen sözcüğün anlamını önce bağlamdan tahmin etmek okumayı ve dil gelişimini destekler.", "Sözlük kullanmak gereksizdir.", "Okurlar bilinmeyen sözcükleri atlamalıdır.", "Dil sezgisi doğuştan gelir."], "A", "Metin bağlamdan tahminin yararını anlatır.", "'Okumayı kesintiye uğratmaz, dil sezgisini güçlendirir.'", "Doğru cevap A'dır.",
  {"B": "Aşırı genelleme: önce tahmin denir.", "C": "Ters ilişki: tahmin yapılmalıdır.", "D": "Doğru ama ilgisiz: dayanaksızdır."}, beceri="ana fikir", mantik="K20 ana fikir"))
O = []
O.append(M("K", "resim", R + D["V12"],
  [("a", "\"Cephane\" sözcüğünün anlamını görseldeki ipucuyla birlikte yazınız.", "Savaş malzemesi (mermi, barut); ipucu: sandıktaki mermiler", 6),
   ("b", "\"Cephane\" sözcüğünü Millî Mücadele ile ilgili kendi cümlenizde kullanınız.", "Anlamına uygun özgün cümle", 6)],
  "a ve b doğru: 12 puan.", "a anlam 3, ipucu 3; b 6.", "Anlam tahmin edilmemiş.", **W("V12")))
O.append(M("O", "resim", R + D["V05"],
  [("a", "\"Nöbet\" sözcüğünün anlamını görsele dayanarak yazınız.", "Başkaları dinlenirken bir yeri sırayla bekleyip koruma", 6),
   ("b", "\"Nöbetçi öğretmen\" ve \"nöbetçi eczane\" ifadelerinde sözcüğün ortak anlamını açıklayınız.", "Belirli bir sürede sırayla görev yapan", 6)],
  "a ve b doğru: 12 puan.", "a 6; b 6.", "Anlam yazılmamış.", **W("V05")))
O.append(M("O", "resim", R + D["V07"],
  [("a", "\"Kandil\" sözcüğünün anlamını ve tahmininizi destekleyen iki ipucunu yazınız.", "Yağ/gazla yanan lamba; ipuçları: elektrik yok, sarı ışık halkası", 6),
   ("b", "\"Kandil\" sözcüğünü mecaz anlamda kullanan bir cümle yazınız.", "Örnek: Öğretmenim, karanlık günlerimde yolumu aydınlatan bir kandil gibiydi.", 6)],
  "a ve b doğru: 12 puan.", "a anlam 2, ipuçları 4; b 6.", "Anlam yazılmamış.", **W("V07")))
O.append(M("Z", "resim", R + D["V10"],
  [("a", "\"Yama\" sözcüğünün anlamını yazınız.", "Yırtık yerin üstüne dikilen kumaş parçası", 5),
   ("b", "Görsele bakarak \"yamalı\" sözcüğünü bir benzetme içinde kullanınız.", "Örnek: Tarlalar yamalı bir yorgan gibi uzanıyordu.", 6)],
  "a ve b doğru: 11 puan.", "a 5; b 6.", "Anlam yazılmamış.", **W("V10")))
O.append(M("Z", "metin", "Aşağıdaki paragrafı okuyunuz: \"Köyün yaşlı demircisi, örsünün başında bütün gün çekiç sallardı. Kızgın demir, çekicin her darbesinde biraz daha biçimlenir; sonunda bir saban demirine dönüşürdü. Köylüler onun bu maharetine hayrandı.\" Paragrafta anlamını bilmediğiniz ya da daha önce duymadığınız üç sözcüğü (örneğin örs, saban, maharet) seçiniz. Her sözcüğün anlamını bağlamdaki ipuçlarına dayanarak tahmin ediniz, tahmininizi hangi ipucuna dayandırdığınızı açıklayınız ve her sözcüğü kendi cümlenizde kullanınız. Yazınız en az 8 cümle olsun.",
  [], "Ölçütlerin tamamı: 53 puan.", "Üç sözcüğün anlam tahmini (her biri 6) 18; ipucunun açıklanması (her biri 4) 12; sözcüklerin özgün cümlede kullanımı (her biri 4) 12; en az 8 cümle 3; yazım-noktalama 8.", "Yazı yazılmamış.",
  puan=53, beklenen="Üç sözcüğün bağlam ipucuna dayalı anlam tahmini, ipucu açıklaması ve özgün cümle kullanımı (en az 8 cümle).", cevap_mm=120))
bitir(7, K, MET, H, "T7_O4", "Bilinmeyen Sözcüğün Anlamı", S, O, kok)
