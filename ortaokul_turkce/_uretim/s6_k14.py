"""6 · T.K.6.14 · Yorumunu sözlü olarak ifade edebilme · Test 01 (20) + OYSS 01 (5)."""
import sys; sys.path.insert(0, "/mnt/project-files/ortaokul_turkce/_calisma/gen5")
from ortak5 import *
K = "T.K.6.14"; MET = "Yorumunu sözlü olarak ifade edebilme"
H = "3. Tema Farklı Dünyalar · 13-18. hafta · sözlü yorum"
ETIKETLI = {"V04": None}
TARIF = {
 "V01": "Sınıf panosunda ortadan bölünmüş resim: solda iglo önünde aile, sağda şehirde apartman balkonunda aile; ikisinin üstünde ortak gökyüzünde dolunay; önde izleyen öğrenciler.",
 "V02": "Üç basamaklı merdiven: 1. basamakta göz, 2. basamakta ampul, 3. basamakta kalp ve konuşma balonu; tepede Defne.",
 "V03": "Üstte kızakla karlı yolda giden çocuk fotoğrafı; altta üç öğrenci: soldaki balonunda üzgün yüz ve kar tanesi, ortadakinde gülen yüz ve kalp, sağdakinde kitap ve yıldız.",
 "V04": "İki numaralı panel: 1'de (kırmızı çarpı) bir çocuk arkadaşına dönüp küçümser biçimde konuşuyor; 2'de (yeşil tik) kız elini göğsüne koymuş, karşısındaki çocuk başını sallıyor.",
 "V05": "Sütun grafik: 25 öğrencinin sözlü yorumlarında gerekçe kullanımı: gerekçe ve örnekle 9, yalnız gerekçeyle 8, gerekçesiz 8.",
}
kok, SET, V, W = kur(6, K, TARIF, ETIKETLI)
R = "Görseli inceleyiniz.\n\n"
RS = "Görselde sınıf panosunda ortadan ikiye bölünmüş büyük bir resim vardır. Sol yarıda kutupta bir iglonun önünde duran bir aile, sağ yarıda şehirde bir apartmanın balkonunda duran bir aile vardır. İki ailenin üstünde ortak bir gökyüzü ve aynı dolunay bulunmaktadır. Öğrenciler resmi yorumlamak için izlemektedir.\n\n"
MB = "Görselde Defne'nin tepesinde durduğu üç basamaklı bir \"yorum merdiveni\" vardır: 1. basamakta göz simgesi (Ne görüyorum?), 2. basamakta ampul simgesi (Ne düşünüyorum?), 3. basamakta kalp ve konuşma balonu simgesi (Ne hissediyorum, görüşüm ne?).\n\n"
FY = "Görselin üstünde karlı bir yolda kızakla okula giden bir çocuğun fotoğrafı vardır. Altında üç öğrenci fotoğrafı yorumlamaktadır. Soldaki Ali'nin balonunda üzgün yüz ve kar tanesi, ortadaki Zeynep'in balonunda gülen yüz ve kalp, sağdaki Can'ın balonunda kitap ve yıldız vardır.\n\n"
SY = "Görselde iki öğrenci görüşlerini söylemektedir. 1. panelde (kırmızı çarpı) Emre, arkadaşına dönüp onun görüşünü küçümseyerek konuşmakta, arkadaşı üzgün görünmektedir. 2. panelde (yeşil onay) Elif elini göğsüne koyarak \"Bence…\" diye görüşünü söylemekte, karşısındaki arkadaşı başını sallamaktadır.\n\n"
G1 = "Grafikte, \"Okula kızakla giden çocuk\" fotoğrafı üzerine yapılan sınıf tartışmasında 25 öğrencinin sözlü yorumlarında gerekçe gösterme durumu verilmiştir."
S = []
S.append(Q("K", ["görselli", "resim", "yorum"], "resim", R + RS + "<b>Resimdeki ortak dolunay en çok hangi yorumu destekler?</b>",
  ["Yaşam biçimleri farklı olsa da insanlar aynı dünyayı ve gökyüzünü paylaşır.", "Kutupta ay daha büyük görünür.", "Şehirde yaşayanlar aya hiç bakmaz.", "İki aile birbirini tanımaktadır."], "A", "Yorum, görseldeki ipuçlarına dayanmalıdır.", "Farklı evler ama ortak gökyüzü ortaklığı vurgular.", "Doğru cevap A'dır.",
  {"B": "Doğru ama ilgisiz: dayanaksızdır.", "C": "Ters ilişki: aileler aya bakmaktadır.", "D": "Doğru ama ilgisiz: dayanaksızdır."}, beceri="görsel yorumu", mantik="K7 yorum", **V("V01")))
S.append(Q("O", ["görselli", "resim", "gözlem-yorum"], "resim", R + RS + "I. \"Resmin solunda bir iglo, sağında bir apartman var.\"\nII. \"Bence ressam, farklılıklarımıza rağmen ortak yanlarımızın çok olduğunu anlatmak istemiş.\"\nIII. \"İki ailenin üstünde aynı dolunay görünüyor.\"\n\n<b>Numaralanmış cümlelerden hangisi gözlem değil, yorumdur?</b>",
  ["II", "I", "III", "I ve III"], "A", "Gözlem görüleni, yorum kişisel anlamlandırmayı bildirir.", "II, \"bence\" ile kişisel çıkarım bildirir.", "Doğru cevap A'dır.",
  {"B": "Karıştırılan kavram: gözlemdir.", "C": "Karıştırılan kavram: gözlemdir.", "D": "Karıştırılan kavram: ikisi de gözlemdir."}, beceri="gözlem-yorum ayrımı", mantik="Tip3d ayırt etme", sabit_sira=True, **V("V01")))
S.append(Q("Z", ["görselli", "resim", "başlık"], "resim", R + RS + "<b>Bu resme verilebilecek, yorumu en iyi yansıtan başlık hangisidir?</b>",
  ["Aynı Ayın Altında", "Kutupta Bir Gece", "Şehrin Işıkları", "Buzdan Evler"], "A", "Başlık, yorumun özünü yansıtmalıdır.", "Ortak ay, resmin anlamının merkezidir.", "Doğru cevap A'dır.",
  {"B": "Aşırı daraltma: yalnız sol yarıdır.", "C": "Aşırı daraltma: yalnız sağ yarıdır.", "D": "Aşırı daraltma: yalnız sol yarıdır."}, beceri="yoruma başlık", mantik="K6 başlık", **V("V01")))
S.append(Q("K", ["görselli", "merdiven", "sıralama"], "resim", R + MB + "I. \"Bu fotoğraf bana, eğitim için her zorluğa katlanılabileceğini hissettirdi.\"\nII. \"Fotoğrafta karlı bir yolda kızakla giden bir çocuk görüyorum.\"\nIII. \"Çocuğun okula gitmek için uzun bir yol kat ettiğini düşünüyorum.\"\n\n<b>Defne'nin yorum merdivenine göre bu cümleleri hangi sırayla söylemesi gerekir?</b>",
  ["II - III - I", "I - II - III", "III - II - I", "II - I - III"], "A", "Yorum gözlemden düşünceye, düşünceden görüşe ilerler.", "Görüyorum, düşünüyorum, hissettim.", "Doğru cevap A'dır.",
  {"B": "Ters ilişki: görüş sondadır.", "C": "Ters ilişki: gözlem önce gelir.", "D": "Karıştırılan kavram: düşünce görüşten önce gelir."}, beceri="yorum basamakları", mantik="K9 sıralama", sabit_sira=True, **V("V02")))
S.append(Q("O", ["görselli", "merdiven", "işlev"], "resim", R + MB + "<b>Merdivenin ilk basamağının göz simgesi olmasının nedeni nedir?</b>",
  ["Yorumun, önce gözlenen ayrıntılara dayanması gerektiği için", "Yorumun yalnızca duygulardan oluşması gerektiği için", "Gözlemin yorumdan sonra yapılması gerektiği için", "Gözlemin yorumla ilgisi olmadığı için"], "A", "Sağlam yorum gözleme dayanır.", "Göz, gözlem basamağıdır.", "Doğru cevap A'dır.",
  {"B": "Aşırı daraltma: düşünce de vardır.", "C": "Ters ilişki: önce gözlem yapılır.", "D": "Ters ilişki: yorumun temelidir."}, beceri="basamağın işlevi", mantik="K2 neden", **V("V02")))
S.append(Q("Z", ["görselli", "farklı yorumlar", "eşleştirme"], "resim", R + FY + "I. \"Bu çocuk okula gidebilmek için çok zorlu bir hayat yaşıyor.\"\nII. \"Bence çocuk her sabah kızakla eğlenceli bir yolculuk yapıyor.\"\nIII. \"Bu fotoğraf, eğitime verilen değeri gösteriyor.\"\n\n<b>Yorumlar öğrencilerle doğru eşleştirildiğinde hangisi elde edilir?</b>",
  ["I-Ali, II-Zeynep, III-Can", "I-Zeynep, II-Ali, III-Can", "I-Can, II-Zeynep, III-Ali", "I-Ali, II-Can, III-Zeynep"], "A", "Yorum simgelerle ilişkilendirilir.", "Üzgün yüz-kar zorluk, gülen yüz-kalp eğlence, kitap-yıldız eğitim.", "Doğru cevap A'dır.",
  {"B": "Karıştırılan kavram: I ve II yer değiştirmiştir.", "C": "Karıştırılan kavram: I ve III karışmıştır.", "D": "Karıştırılan kavram: II ve III karışmıştır."}, beceri="yorum-kişi eşleştirme", mantik="K10 eşleştirme", sabit_sira=True, **V("V03")))
S.append(Q("K", ["görselli", "farklı yorumlar", "sonuç"], "resim", R + FY + "<b>Üç öğrencinin aynı fotoğrafa farklı yorumlar getirmesinden çıkarılabilecek en doğru sonuç hangisidir?</b>",
  ["Aynı görüntü, kişilerin bakış açısına ve deneyimlerine göre farklı yorumlanabilir.", "Yorumlardan yalnızca biri doğrudur.", "Ali'nin yorumu yanlıştır çünkü üzgündür.", "Fotoğraflar yorumlanamaz."], "A", "Yorumlar kişiden kişiye değişebilir.", "Üç farklı ama gerekçeli yorum vardır.", "Doğru cevap A'dır.",
  {"B": "Aşırı genelleme: gerekçeli yorumlar kabul edilebilir.", "C": "Aşırı genelleme: duygu yorumu geçersiz kılmaz.", "D": "Ters ilişki: yorumlanmıştır."}, beceri="farklı yorumlar", mantik="K5 sonuç", **V("V03")))
S.append(Q("O", ["görselli", "farklı yorumlar", "gerekçe"], "resim", R + FY + "<b>Ali'nin yorumunu gerekçelendirmek için fotoğraftan yararlanarak söyleyebileceği en uygun cümle hangisidir?</b>",
  ["\"Çünkü fotoğrafta çocuğun yağan karın altında, soğukta yol aldığı görülüyor.\"", "\"Çünkü ben kızağı sevmem.\"", "\"Çünkü Zeynep'in yorumu yanlış.\"", "\"Çünkü herkes böyle düşünür.\""], "A", "Yorum, görseldeki kanıtla gerekçelendirilir.", "Kar ve soğuk görselde vardır.", "Doğru cevap A'dır.",
  {"B": "Karıştırılan kavram: kişisel beğenidir.", "C": "Ters ilişki: başka görüşü küçümser.", "D": "Aşırı genelleme: dayanaksızdır."}, beceri="yorumu gerekçelendirme", mantik="K4 gerekçe", **V("V03")))
S.append(Q("Z", ["görselli", "saygılı yorum", "karşılaştırma"], "resim", R + SY + "<b>İki panel karşılaştırıldığında 2. paneldeki davranışın doğru olmasının nedeni nedir?</b>",
  ["Elif'in görüşünü kendi düşüncesi olarak saygılı bir dille ifade etmesi", "Elif'in arkadaşının görüşüne hiç katılmaması", "Elif'in daha yüksek sesle konuşması", "Elif'in konuşmayı kısa kesmesi"], "A", "Yorum, saygılı ve kişisel bir dille ifade edilir.", "\"Bence\" ve el göğüste, kişisel görüşü saygıyla bildirir.", "Doğru cevap A'dır.",
  {"B": "Doğru ama ilgisiz: katılmama sorun değildir.", "C": "Doğru ama ilgisiz: ses bilgisi yoktur.", "D": "Doğru ama ilgisiz: süre bilgisi yoktur."}, beceri="saygılı yorum", mantik="K13b değerlendirme", **V("V04")))
S.append(Q("K", ["görselli", "saygılı yorum", "olumsuz"], "resim", R + SY + "<b>1. paneldeki Emre'nin yorumunu ifade ederken yapmaması gereken davranış hangisidir?</b>",
  ["Arkadaşının görüşünü küçümseyerek kendi görüşünü üstün göstermek", "\"Bence\" diyerek görüşünü söylemek", "Görüşünü gerekçelendirmek", "Arkadaşının görüşünü dinlemek"], "A", "Farklı görüşlere saygı gösterilir.", "Emre arkadaşını küçümsemiştir.", "Doğru cevap A'dır.",
  {"B": "Ters ilişki: doğru davranıştır.", "C": "Ters ilişki: doğru davranıştır.", "D": "Ters ilişki: doğru davranıştır."}, beceri="saygısız davranış", mantik="K3 olumsuz", **V("V04")))
S.append(Q("O", ["grafikli", "gerekçe", "veri"], "grafik", G1 + "\n\n<b>Grafiğe göre yorumlarında gerekçe gösteren öğrenci sayısı kaçtır?</b>",
  ["17", "9", "8", "25"], "A", "Gerekçe gösteren gruplar toplanır.", "9 + 8 = 17", "Doğru cevap A'dır.",
  {"B": "Eksik adım: yalnız örnekliler alınmıştır.", "C": "Karıştırılan kavram: gerekçesizlerin sayısıdır.", "D": "İşlem hatası: hepsi alınmıştır."}, beceri="grafik hesap", mantik="K15 hesap", sabit_sira=True, **V("V05")))
S.append(Q("Z", ["grafikli", "gerekçe", "öncüllü"], "grafik", G1 + "\n\nI. Yorumunu hem gerekçe hem örnekle destekleyen öğrenci sayısı en fazladır.\nII. Gerekçesiz yorum yapan öğrenci sayısı, yalnız gerekçeyle yorum yapanlara eşittir.\nIII. Öğrencilerin yarısından fazlası gerekçesiz yorum yapmıştır.\n\n<b>Numaralanmış yargılardan hangileri grafikle desteklenir?</b>",
  ["I ve II", "Yalnız I", "II ve III", "I, II ve III"], "A", "Yargılar grafikle sınanır.", "9 en büyük (I); 8 = 8 (II); 8 < 12,5 (III yanlış).", "Doğru olanlar I ve II'dir.",
  {"B": "Eksik adım: II de doğrudur.", "C": "İşlem hatası: III yanlıştır.", "D": "İşlem hatası: III yanlıştır."}, beceri="grafik yorumu", mantik="K1 öncüllü", sabit_sira=True, **V("V05")))
S.append(Q("K", ["grafikli", "gerekçe", "öneri"], "grafik", G1 + "\n\n<b>Grafiğe göre öğretmenin sınıfa vereceği en uygun hatırlatma hangisidir?</b>",
  ["\"Yorumunuzu söylerken 'çünkü' diyerek bir gerekçe ve mümkünse bir örnek ekleyin.\"", "\"Yorum yaparken gerekçe göstermeyin.\"", "\"Yalnızca örnek verin, görüş bildirmeyin.\"", "\"Yorum yapmaktan kaçının.\""], "A", "Öneri, verideki eksikliğe yönelir.", "8 öğrenci gerekçesiz yorum yapmıştır.", "Doğru cevap A'dır.",
  {"B": "Ters ilişki: sorunu artırır.", "C": "Aşırı daraltma: görüş gereklidir.", "D": "Ters ilişki: kazanımla çelişir."}, beceri="veriye dayalı öneri", mantik="K12 grafik", **V("V05")))
S.append(Q("O", ["metin", "bağlam", "uzun şıklı"], "metin", "Sınıfta Afrika'da kuyudan su taşıyan çocukları gösteren bir belgesel izlenmiştir. Ardından Barış şöyle konuşmuştur: \"Belgeselde çocukların kilometrelerce yürüyüp ağır su kaplarını taşıdığını gördüm. Bu bana, bizim için sıradan olan musluk suyunun aslında ne büyük bir nimet olduğunu düşündürdü. Bence hepimiz suyu daha dikkatli kullanmalıyız; örneğin dişimizi fırçalarken musluğu kapatabiliriz. Elbette arkadaşlarımın farklı düşünceleri olabilir, onları da dinlemek isterim.\"\n\n<b>Barış'ın sözlü yorumuyla ilgili en kapsamlı değerlendirme hangisidir?</b>",
  ["Gözlemden yola çıkmış, düşüncesini ve görüşünü \"bence\" ile kişisel olarak bildirmiş, örnekle desteklemiş ve farklı görüşlere saygı göstermiştir.", "Belgeselde gördüklerini yalnızca sıralamış, kendi görüşünü hiç belirtmemiş ve konuşmasını aniden bitirmiştir.", "Görüşünü herkesin kabul etmesi gereken tek doğru olarak sunmuş, başka görüşlere yer olmadığını söylemiştir.", "Belgeselle hiç ilgisi olmayan bir konuda görüş bildirmiş ve görüşünü hiçbir örnekle desteklememiştir."], "A", "İyi yorum; gözlem, görüş, gerekçe/örnek ve saygı içerir.", "Barış bunların hepsini kullanmıştır.", "Doğru cevap A'dır.",
  {"B": "Ters ilişki: görüş bildirmiştir.", "C": "Ters ilişki: farklı görüşlere açıktır.", "D": "Ters ilişki: konuyla ilgilidir ve örnek vardır."}, beceri="yorumu değerlendirme", mantik="K14 uzun şıklı", baglam=True))
S.append(Q("Z", ["metin", "bağlam", "boşluk"], "metin", "\"Bir konudaki yorumumuzu söylerken '----' gibi ifadeler kullanırız; böylece söylediğimizin kesin bir bilgi değil, kendi görüşümüz olduğunu belirtmiş oluruz.\"\n\n<b>Bu cümlede boş bırakılan yere hangisi getirilmelidir?</b>",
  ["bence, bana göre, kanımca", "kesinlikle, her zaman, asla", "dün, bugün, yarın", "birinci, ikinci, üçüncü"], "A", "Kişisel görüş bildiren ifadeler kullanılır.", "\"Bence\" görüş bildirir.", "Doğru cevap A'dır.",
  {"B": "Ters ilişki: kesinlik bildirir.", "C": "Karıştırılan kavram: zaman bildirir.", "D": "Karıştırılan kavram: sıra bildirir."}, beceri="yorum ifadeleri", mantik="K8b boşluk", baglam=True))
S.append(Q("K", ["metin", "yorum", "ayırt etme"], "metin", "<b>Aşağıdaki cümlelerden hangisi bir yorum bildirir?</b>",
  ["\"Bence Japonların ayakkabılarını kapıda çıkarması, evin temizliğine verdikleri önemi gösteriyor.\"", "\"Japonya, Asya kıtasında bir ada ülkesidir.\"", "\"Japonya'nın başkenti Tokyo'dur.\"", "\"Japonca, Japonya'nın resmî dilidir.\""], "A", "Yorum kişisel anlamlandırma içerir.", "A, bir davranışı anlamlandırır.", "Doğru cevap A'dır.",
  {"B": "Karıştırılan kavram: bilgidir.", "C": "Karıştırılan kavram: bilgidir.", "D": "Karıştırılan kavram: bilgidir."}, beceri="yorumu ayırt etme", mantik="K11 yorum seçme"))
S.append(Q("O", ["metin", "yorum", "düzeltme"], "metin", "Bir öğrenci görüşünü şöyle söylemiştir: \"Hindistan'daki renk bayramı saçma bir şey, böyle şeylerle uğraşılmaz.\"\n\n<b>Bu yorumun saygılı ve gerekçeli biçimde yeniden ifade edilmiş hâli hangisidir?</b>",
  ["\"Bana göre renk bayramı ilginç bir gelenek; çünkü insanlar renklerle baharın gelişini kutluyor, bizim Hıdırellez'e de benziyor.\"", "\"Renk bayramı çok saçma.\"", "\"Hindistan'daki her şey tuhaf.\"", "\"Böyle bayramlar yasaklanmalı.\""], "A", "Yorum saygılı dille ve gerekçeyle ifade edilir.", "A, \"bana göre\" ve \"çünkü\" içerir, saygılıdır.", "Doğru cevap A'dır.",
  {"B": "Ters ilişki: yine küçümseyicidir.", "C": "Aşırı genelleme: saygısızdır.", "D": "Ters ilişki: saygısızdır."}, beceri="yorumu düzeltme", mantik="K9b düzeltme"))
S.append(Q("Z", ["metin", "yorum", "durum"], "metin", "Sınıf tartışmasında Nehir'in yorumu, arkadaşı Oğuz'un yorumundan çok farklıdır.\n\n<b>Nehir'in bu durumda yapması en uygun olan hangisidir?</b>",
  ["Oğuz'u dinleyip kendi görüşünü gerekçeleriyle ve saygılı bir dille söylemek", "Oğuz'un sözünü kesip onun yanıldığını söylemek", "Kendi görüşünü söylemekten vazgeçmek", "Oğuz'un görüşüne gülmek"], "A", "Farklı yorumlar saygıyla dile getirilir.", "Dinlemek ve gerekçeli konuşmak uygundur.", "Doğru cevap A'dır.",
  {"B": "Ters ilişki: saygısızdır.", "C": "Ters ilişki: görüş bildirmek gerekir.", "D": "Ters ilişki: saygısızdır."}, beceri="farklı yoruma tepki", mantik="K7b durum", baglam=True))
S.append(Q("K", ["metin", "yorum", "eksik"], "metin", "Ozan, bir şiiri yorumlarken \"Bu şiir bence çok güzel.\" demiş ve sözünü bitirmiştir.\n\n<b>Ozan'ın yorumundaki en önemli eksik hangisidir?</b>",
  ["Şiiri neden güzel bulduğunu açıklayan bir gerekçe ve örnek vermemesi", "\"Bence\" ifadesini kullanması", "Şiirle ilgili konuşması", "Kısa bir cümle kurması"], "A", "Yorum gerekçeyle desteklenmelidir.", "Gerekçe ve örnek yoktur.", "Doğru cevap A'dır.",
  {"B": "Ters ilişki: doğru kullanımdır.", "C": "Ters ilişki: konu şiirdir.", "D": "Eksik adım: asıl sorun gerekçesizliktir."}, beceri="eksik belirleme", mantik="K3b eksik"))
S.append(Q("O", ["metin", "yorum", "çıkarım"], "metin", "\"Yorum yapmak, gördüğümüz ya da dinlediğimiz şeyi kendi düşünce süzgecimizden geçirmektir.\"\n\n<b>Bu cümleden çıkarılabilecek en doğru sonuç hangisidir?</b>",
  ["Yorum, kişinin kendi bilgi, deneyim ve bakış açısıyla şekillenir.", "Herkesin yorumu birbirinin aynısıdır.", "Yorumda kişisel düşünceye yer yoktur.", "Yorum yalnızca görülenleri aynen aktarmaktır."], "A", "Yorum kişiseldir.", "\"Kendi düşünce süzgecimiz\" kişisel bakışı anlatır.", "Doğru cevap A'dır.",
  {"B": "Ters ilişki: kişiden kişiye değişir.", "C": "Ters ilişki: kişiseldir.", "D": "Karıştırılan kavram: gözlemdir."}, beceri="kavramdan çıkarım", mantik="K4b çıkarım"))
O = []
O.append(M("K", "resim", R + RS.strip(),
  [("a", "Resimde gözlemlediğiniz iki ayrıntıyı yazınız.", "Solda iglo önünde aile, sağda apartman balkonunda aile · ikisinin üstünde aynı dolunay", 6),
   ("b", "Bu resmi \"bence\" ile başlayan ve gerekçe içeren bir cümleyle yorumlayınız.", "Örnek: \"Bence ressam farklı yaşamların aynı gökyüzü altında birleştiğini anlatmak istemiş; çünkü iki ailenin üstünde aynı ay var.\"", 6)],
  "a ve b doğru: 12 puan.", "a'da her ayrıntı 3; b 6 puan.", "Gözlem ve yorum yapılamamış.", **W("V01")))
O.append(M("O", "resim", R + MB.strip(),
  [("a", "Yorum merdiveninin üç basamağını açıklayınız.", "Göz: gördüğüm · Ampul: düşündüğüm · Kalp ve balon: hissettiğim ve görüşüm", 6),
   ("b", "Yorumun neden gözlemle başlaması gerektiğini açıklayınız.", "Yorumun sağlam ve inandırıcı olması için gözlenen ayrıntılara dayanması gerekir.", 6)],
  "a ve b doğru: 12 puan.", "a'da her basamak 2; b 6 puan.", "Basamaklar açıklanamamış.", **W("V02")))
O.append(M("O", "resim", R + FY.strip(),
  [("a", "Üç öğrencinin yorumlarını simgelere göre yazınız.", "Ali: zorlu bir hayat · Zeynep: eğlenceli bir yolculuk · Can: eğitime verilen önem", 6),
   ("b", "Bu fotoğrafla ilgili kendi yorumunuzu gerekçesiyle yazınız.", "Örnek: \"Bence bu fotoğraf kararlılığı anlatıyor; çünkü çocuk kara rağmen okuluna gidiyor.\"", 6)],
  "a ve b doğru: 12 puan.", "a'da her yorum 2; b 6 puan.", "Yorumlar belirlenememiş.", **W("V03")))
O.append(M("Z", "grafik", G1,
  [("a", "Gerekçe gösteren ve göstermeyen öğrenci sayılarını yazınız.", "Gösteren: 17 · Göstermeyen: 8", 5),
   ("b", "Gerekçesiz bir yorumun dinleyiciler üzerindeki etkisini açıklayınız.", "Dinleyici yorumun neye dayandığını anlamaz, yorum inandırıcı ve ikna edici olmaz.", 6)],
  "a ve b doğru: 11 puan.", "a 5; b 6 puan.", "Grafik okunamamış.", **W("V05")))
O.append(M("Z", "metin", "\"Farklı Dünyalar\" temasında izlediğiniz bir belgeseldeki ya da gördüğünüz bir fotoğraftaki bir yaşam biçimini düşününüz (örneğin çölde göçebe yaşam, kutupta yaşam, su üstündeki köyler). Bu yaşam biçimi hakkındaki sözlü yorumunuzu yazınız. Yazınızda önce gözlemlerinizi, sonra düşüncelerinizi, en son da görüşünüzü \"bence, bana göre\" gibi ifadelerle belirtiniz; görüşünüzü en az bir gerekçe ve bir örnekle destekleyiniz ve farklı görüşlere saygınızı gösteren bir cümle ekleyiniz. Yazınız en az 8 cümle olsun.",
  [], "Ölçütlerin tamamı: 53 puan.", "Gözlem 8; düşünce 8; görüş (yorum ifadeleriyle) 10; gerekçe 8; örnek 6; farklı görüşlere saygı 5; en az 8 cümle 3; yazım-noktalama 5.", "Yorum yazılmamış.",
  puan=53, beklenen="Gözlem, düşünce ve görüş basamaklarını izleyen, gerekçe ve örnekle desteklenen, farklı görüşlere saygı içeren en az 8 cümlelik yorum.", cevap_mm=120))
bitir(6, K, MET, H, "T6_K14", "Sözlü Yorum", S, O, kok)
