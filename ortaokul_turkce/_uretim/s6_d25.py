"""6 · T.D.6.25 · Dinleme/izleme sürecine yönelik öz yansıtma yapabilme · Test 01 (20) + OYSS 01 (5)."""
import sys; sys.path.insert(0, "/mnt/project-files/ortaokul_turkce/_calisma/gen5")
from ortak5 import *
K = "T.D.6.25"; MET = "Dinleme/izleme sürecine yönelik öz yansıtma yapabilme"
H = "3. Tema Farklı Dünyalar · 13-18. hafta · dinleme/izleme sürecine öz yansıtma"
ETIKETLI = {"V03": None}
TARIF = {
 "V01": "Çizgi grafik: Defne'nin 20 dakikalık belgesel boyunca dikkat düzeyi (1-10): 0. dk 9, 5. dk 8, 10. dk 5, 12. dk 3, 15. dk 7, 20. dk 8.",
 "V02": "Öz değerlendirme kartı: 5 satır (kulak, kalem, soru işareti, göz, ağız üstünde parmak); sütunlar soldan sağa Evet/Kısmen/Hayır; işaretler: Evet, Hayır, Kısmen, Evet, Hayır.",
 "V03": "İki numaralı panel: 1'de Ali anlamadığı yerde soru işaretiyle donmuş, video akmaya devam ediyor; 2'de Ali videoyu durdurmuş, geri sarma simgesi, yanında not alanı.",
 "V04": "Dört öğrenci yan yana, üstlerinde 5 yıldızlık sıralar: soldan Ali 2, Zeynep 5, Emre 3, Elif 4 dolu yıldız.",
 "V05": "Dinleme hedefi kartı: üstte hedef tahtası; üç adım kutusu (kulaklık ve üstü çizili hoparlör, defter-kalem, kum saati); altta gülen, düz ve üzgün yüz, gülen yüz işaretli.",
}
kok, SET, V, W = kur(6, K, TARIF, ETIKETLI)
R = "Görseli inceleyiniz.\n\n"
G1 = "Grafikte Defne'nin 20 dakikalık bir belgeseli izlerken her birkaç dakikada bir kendi dikkat düzeyini 1-10 arasında puanladığı öz değerlendirmesi verilmiştir. Defne 12. dakikada telefonuna gelen bir bildirime bakmıştır."
KA = "Görselde Elif'in bir dinleme etkinliğinden sonra doldurduğu öz değerlendirme kartı vardır. Satırlar yukarıdan aşağıya şu ifadeleri gösterir: kulak \"Dikkatle dinledim.\", kalem \"Not aldım.\", soru işareti \"Anlamadığım yeri sordum.\", göz \"Konuşmacıya baktım.\", ağız üstünde parmak \"Konuşmacının sözünü kesmedim.\" Sütunlar soldan sağa Evet, Kısmen, Hayır'dır. Elif'in işaretleri sırasıyla: Evet, Hayır, Kısmen, Evet, Hayır.\n\n"
UY = "Ali bilim videosu izlemektedir. 1. panelde anlamadığı bir yerde kafası karışmış, başının üstünde soru işareti belirmiş ama video akmaya devam etmektedir. 2. panelde Ali videoyu durdurmuş, geri sarma düğmesine basmış; ilerleme çubuğu geriye alınmıştır ve önünde not alacağı bir alan vardır.\n\n"
GR = "Görselde bir dinleme etkinliğinden sonra arkadaşlarının değerlendirmesiyle her öğrencinin aldığı yıldız sayısı (5 üzerinden) verilmiştir. Soldan sağa: Ali 2, Zeynep 5, Emre 3, Elif 4 yıldız. Bu öğrencilerin kendilerine verdikleri puanlar ise şöyledir: Ali 5, Zeynep 5, Emre 3, Elif 3.\n\n"
HK = "Görselde Zeynep'in hazırladığı dinleme hedefi kartı vardır. Üstte hedef tahtası; altında üç adım: 1. adımda kulaklık ve üstü çizili hoparlör (sessiz bir ortam seçmek), 2. adımda defter ve kalem (not almak), 3. adımda kum saati (20 dakika kesintisiz dinlemek) vardır. En altta öz değerlendirme yüzlerinden gülen yüz işaretlenmiştir.\n\n"
S = []
S.append(Q("K", ["grafikli", "dikkat", "veri"], "grafik", G1 + "\n\n<b>Grafiğe göre Defne'nin dikkatinin en düşük olduğu an ve puanı hangisidir?</b>",
  ["12. dakika, 3", "10. dakika, 5", "0. dakika, 9", "15. dakika, 7"], "A", "En düşük nokta okunur.", "12. dakikada 3'tür.", "Doğru cevap A'dır.",
  {"B": "Grafik okuma hatası: düşüş sürmektedir.", "C": "Ters ilişki: en yüksek noktadır.", "D": "Grafik okuma hatası: yükseliştir."}, beceri="grafik okuma", mantik="K12 grafik", **V("V01")))
S.append(Q("O", ["grafikli", "dikkat", "neden"], "grafik", G1 + "\n\n<b>Defne'nin dikkatindeki en büyük düşüşün nedeni hakkında hangi öz yansıtma doğrudur?</b>",
  ["\"Telefon bildirimine baktığımda dikkatim dağıldı.\"", "\"Belgeselin başında hiç dinlemedim.\"", "\"Belgeselin sonunda dikkatim tamamen kayboldu.\"", "\"Dikkatim belgesel boyunca hiç değişmedi.\""], "A", "Öz yansıtma, dikkati etkileyen nedeni belirler.", "12. dakikada bildirim ve en düşük puan çakışır.", "Doğru cevap A'dır.",
  {"B": "Ters ilişki: başta 9'dur.", "C": "Ters ilişki: sonda 8'dir.", "D": "Ters ilişki: dalgalanma vardır."}, beceri="dikkat dağıtıcıyı belirleme", mantik="K2 neden", **V("V01")))
S.append(Q("Z", ["grafikli", "dikkat", "öncüllü"], "grafik", G1 + "\n\nI. Defne'nin dikkati 0. dakikadan 12. dakikaya kadar sürekli azalmıştır.\nII. 12. dakikadan sonra Defne dikkatini yeniden toplamıştır.\nIII. Defne'nin belgesel sonundaki dikkati başlangıçtakinden yüksektir.\n\n<b>Numaralanmış yargılardan hangileri grafikle desteklenir?</b>",
  ["I ve II", "Yalnız II", "II ve III", "I, II ve III"], "A", "Yargılar grafikle sınanır.", "9-8-5-3 azalış (I); 7, 8 artış (II); 8 < 9 (III yanlış).", "Doğru olanlar I ve II'dir.",
  {"B": "Eksik adım: I de doğrudur.", "C": "İşlem hatası: 8 < 9'dur.", "D": "İşlem hatası: III yanlıştır."}, beceri="grafik yorumu", mantik="K1 öncüllü", sabit_sira=True, **V("V01")))
S.append(Q("K", ["grafikli", "dikkat", "uyarlama"], "grafik", G1 + "\n\n<b>Defne bir sonraki belgeseli izlerken grafikteki sorunu yaşamamak için kendini nasıl uyarlamalıdır?</b>",
  ["Telefonunu sessize alıp uzağa koymalıdır.", "Belgeseli daha yüksek sesle açmalıdır.", "Belgeselin yalnızca ilk beş dakikasını izlemelidir.", "Dikkatini puanlamayı bırakmalıdır."], "A", "Öz yansıtmanın sonucu, davranışı uyarlamaktır.", "Sorun telefon bildirimidir.", "Doğru cevap A'dır.",
  {"B": "Doğru ama ilgisiz: ses sorun değildir.", "C": "Ters ilişki: dinleme yarım kalır.", "D": "Ters ilişki: öz değerlendirme yararlıdır."}, beceri="kendini uyarlama", mantik="K7 uyarlama", **V("V01")))
S.append(Q("O", ["görselli", "öz değerlendirme kartı", "okuma"], "resim", R + KA + "<b>Kartta Elif'in \"Hayır\" olarak işaretlediği davranışlar hangileridir?</b>",
  ["Not almak ve konuşmacının sözünü kesmemek", "Dikkatle dinlemek ve konuşmacıya bakmak", "Soru sormak ve not almak", "Dikkatle dinlemek ve soru sormak"], "A", "Kart satır ve sütunlarla okunur.", "2. ve 5. satır Hayır'dır.", "Doğru cevap A'dır.",
  {"B": "Ters ilişki: Evet işaretlenmiştir.", "C": "Karıştırılan kavram: soru sormak Kısmen'dir.", "D": "Ters ilişki: Evet ve Kısmen'dir."}, beceri="kartı okuma", mantik="K10 kart okuma", **V("V02")))
S.append(Q("Z", ["görselli", "öz değerlendirme kartı", "hedef"], "resim", R + KA + "<b>Elif'in kartına göre kendine koyacağı en uygun gelişim hedefi hangisidir?</b>",
  ["\"Dinlerken not alacağım ve konuşmacı bitirmeden söz almayacağım.\"", "\"Konuşmacıya daha çok bakacağım.\"", "\"Daha dikkatli dinleyeceğim.\"", "\"Hiç soru sormayacağım.\""], "A", "Hedef, eksik görülen davranışlardan çıkarılır.", "Hayır işaretli davranışlar not almak ve söz kesmemektir.", "Doğru cevap A'dır.",
  {"B": "Ters ilişki: zaten Evet'tir.", "C": "Ters ilişki: zaten Evet'tir.", "D": "Ters ilişki: soru sormak olumludur."}, beceri="hedef belirleme", mantik="K13 hedef", **V("V02")))
S.append(Q("K", ["görselli", "öz değerlendirme kartı", "olumsuz"], "resim", R + KA + "<b>Kartla ilgili hangisi söylenemez?</b>",
  ["Elif dinleme sürecindeki bütün davranışları eksiksiz yerine getirmiştir.", "Elif konuşmacıya bakmıştır.", "Elif anlamadığı yerleri kısmen sormuştur.", "Kart, Elif'in güçlü ve geliştirmesi gereken yönlerini gösterir."], "A", "Öz değerlendirme kartı güçlü ve zayıf yönleri gösterir.", "İki Hayır ve bir Kısmen vardır.", "Doğru cevap A'dır.",
  {"B": "Ters ilişki: Evet'tir.", "C": "Ters ilişki: Kısmen'dir.", "D": "Ters ilişki: kartın amacıdır."}, beceri="kartı yorumlama", mantik="K3 olumsuz", **V("V02")))
S.append(Q("O", ["görselli", "uyarlama", "karşılaştırma"], "resim", R + UY + "<b>İki panel karşılaştırıldığında Ali'nin 2. paneldeki davranışı neyi gösterir?</b>",
  ["Anlamadığını fark edip dinleme biçimini uyarladığını", "Videodan sıkılıp izlemeyi bıraktığını", "Videoyu hızlandırarak çabuk bitirmek istediğini", "Anlamadığı yeri önemsemediğini"], "A", "Öz yansıtma, anlamadığını fark edip strateji değiştirmektir.", "Durdurup geri sarmış, not almaya hazırlanmıştır.", "Doğru cevap A'dır.",
  {"B": "Ters ilişki: tekrar izlemektedir.", "C": "Ters ilişki: geri sarmıştır.", "D": "Ters ilişki: o yere dönmüştür."}, beceri="uyarlamayı tanıma", mantik="K5 karşılaştırma", **V("V03")))
S.append(Q("Z", ["görselli", "uyarlama", "çıkarım"], "resim", R + UY + "<b>1. paneldeki durum sürseydi en olası sonuç ne olurdu?</b>",
  ["Ali videonun devamını da anlamakta zorlanırdı.", "Ali videoyu daha iyi anlardı.", "Video kendiliğinden geri sarılırdı.", "Ali bütün bilgileri not ederdi."], "A", "Anlaşılmayan yer, sonraki bilgileri de etkiler.", "Bilgiler birbirine bağlıdır.", "Doğru cevap A'dır.",
  {"B": "Ters ilişki: anlamamaktadır.", "C": "Doğru ama ilgisiz: mümkün değildir.", "D": "Ters ilişki: not almamaktadır."}, beceri="sonuç çıkarımı", mantik="K4 çıkarım", **V("V03")))
S.append(Q("K", ["görselli", "akran", "karşılaştırma"], "resim", R + GR + "<b>Kendi dinleme performansını arkadaşlarından en farklı değerlendiren öğrenci kimdir?</b>",
  ["Ali", "Elif", "Emre", "Zeynep"], "A", "Öz ve akran puanı arasındaki fark bulunur.", "Ali: 5 − 2 = 3.", "Doğru cevap A'dır.",
  {"B": "İşlem hatası: fark 1'dir.", "C": "İşlem hatası: fark 0'dır.", "D": "İşlem hatası: fark 0'dır."}, beceri="öz-akran karşılaştırması", mantik="K15 hesap", **V("V04")))
S.append(Q("O", ["görselli", "akran", "yorum"], "resim", R + GR + "<b>Elif'in durumu ile ilgili en doğru yorum hangisidir?</b>",
  ["Kendini arkadaşlarının gördüğünden biraz daha düşük değerlendirmiştir; dinleme becerisine daha çok güvenebilir.", "Kendini olduğundan çok yüksek görmüştür.", "Arkadaşlarıyla aynı puanı vermiştir.", "En düşük akran puanını almıştır."], "A", "Öz değerlendirme akran görüşüyle sınanabilir.", "Elif 3, akranlar 4.", "Doğru cevap A'dır.",
  {"B": "Ters ilişki: düşük vermiştir.", "C": "İşlem hatası: 3 ≠ 4.", "D": "Karıştırılan kavram: en düşük Ali'dir."}, beceri="öz değerlendirme yorumu", mantik="K13b yorum", **V("V04")))
S.append(Q("Z", ["görselli", "hedef kartı", "işlev"], "resim", R + HK + "<b>Zeynep'in hedef kartındaki üstü çizili hoparlör simgesinin dinleme sürecine katkısı nedir?</b>",
  ["Dikkat dağıtıcı sesleri ortadan kaldırarak odaklanmayı kolaylaştırır.", "Dinleme süresini kısaltır.", "Not almayı gereksiz kılar.", "Konuşmacının sesini kapatır."], "A", "Dinlemeye uygun ortam hazırlanır.", "Sessiz ortam odaklanmayı sağlar.", "Doğru cevap A'dır.",
  {"B": "Karıştırılan kavram: süre kum saatindedir.", "C": "Ters ilişki: not alma ayrı adımdır.", "D": "Aşırı genelleme: yalnız ortam sesi kapatılır."}, beceri="hazırlık adımı", mantik="K6 işlev", **V("V05")))
S.append(Q("K", ["görselli", "hedef kartı", "sonuç"], "resim", R + HK + "<b>Kartın altındaki gülen yüzün işaretlenmiş olması neyi gösterir?</b>",
  ["Zeynep'in dinleme sonrasında hedeflerine ulaştığını düşündüğünü", "Zeynep'in dinlemeye hiç başlamadığını", "Belgeselin komik olduğunu", "Zeynep'in hedeflerini değiştirmek istediğini"], "A", "Öz değerlendirme simgeleri sonucu gösterir.", "Gülen yüz başarıyı ifade eder.", "Doğru cevap A'dır.",
  {"B": "Ters ilişki: değerlendirme yapılmıştır.", "C": "Doğru ama ilgisiz: içerik hakkında değildir.", "D": "Ters ilişki: memnuniyet vardır."}, beceri="öz değerlendirme simgesi", mantik="K8 simge", **V("V05")))
S.append(Q("O", ["metin", "bağlam", "uzun şıklı"], "metin", "Kerem, sınıfta dinlediği \"Sahra'da Yaşam\" sunumundan sonra şu öz değerlendirmeyi yazmıştır: \"Sunumun başında arkadaşımla konuştuğum için giriş bölümünü kaçırdım. Ortalarda develerle ilgili bölümü çok ilgi çekici buldum ve not aldım. Vahalarla ilgili bir kavramı anlamadım ama sormaya çekindim.\"\n\n<b>Kerem'in bu öz değerlendirmesine dayanarak yapabileceği en kapsamlı uyarlama hangisidir?</b>",
  ["Dinlemenin başından itibaren konuşmamak, ilgisini çeken bölümlerde yaptığı gibi her bölümde not almak ve anlamadığı kavramları dinleme sonunda sormak", "Bir dahaki sunumda yalnızca develerle ilgili bölümü dinlemek, öteki bölümlerde arkadaşıyla konuşmaya devam etmek", "Anlamadığı kavramları hiç sormamak, not almayı da bütünüyle bırakmak", "Sunumların yalnızca giriş bölümünü dinleyip geri kalanını önemsememek"], "A", "Öz yansıtma, tespit edilen her soruna uygun uyarlamayı gerektirir.", "Üç sorun: konuşma, seçici not, sormama.", "Doğru cevap A'dır.",
  {"B": "Ters ilişki: sorunu sürdürür.", "C": "Ters ilişki: olumlu davranışı da bırakır.", "D": "Aşırı daraltma: sunumun çoğu kaçırılır."}, beceri="kapsamlı uyarlama", mantik="K14 uzun şıklı", baglam=True))
S.append(Q("Z", ["metin", "bağlam", "boşluk"], "metin", "\"Dinleme sürecinde ne kadar iyi dinlediğimizi kendimize sorgulamamız ve eksiklerimize göre ---- öz yansıtma denir.\"\n\n<b>Bu cümlede boş bırakılan yere hangisi getirilmelidir?</b>",
  ["kendimizi geliştirmemize", "konuşmacıyı eleştirmemize", "metni ezberlememize", "başkalarını puanlamamıza"], "A", "Öz yansıtma kişinin kendini değerlendirip geliştirmesidir.", "Odak kişinin kendisidir.", "Doğru cevap A'dır.",
  {"B": "Karıştırılan kavram: başkasını değerlendirmedir.", "C": "Doğru ama ilgisiz: ezberdir.", "D": "Karıştırılan kavram: akran değerlendirmesidir."}, beceri="kavram", mantik="K8b boşluk", baglam=True))
S.append(Q("K", ["metin", "öz yansıtma", "ayırt etme"], "metin", "<b>Aşağıdaki cümlelerden hangisi bir dinleyicinin öz yansıtmasıdır?</b>",
  ["\"Sunumun ortasında dikkatim dağıldı, bir dahaki sefere ön sıraya oturacağım.\"", "\"Konuşmacının sesi çok güzeldi.\"", "\"Sunum yarım saat sürdü.\"", "\"Sunumda Japonya anlatıldı.\""], "A", "Öz yansıtma, kişinin kendi dinleme davranışını değerlendirir.", "A kendi davranışını ve çözümünü içerir.", "Doğru cevap A'dır.",
  {"B": "Karıştırılan kavram: konuşmacıyı değerlendirir.", "C": "Doğru ama ilgisiz: bilgi cümlesidir.", "D": "Doğru ama ilgisiz: içerik bilgisidir."}, beceri="öz yansıtmayı ayırt etme", mantik="Tip3d ayırt etme"))
S.append(Q("O", ["metin", "öz yansıtma", "sıralama"], "metin", "I. Dinleme sırasında dikkatimi ve anlayışımı gözlemlemek\nII. Dinlemeden önce hedef belirlemek\nIII. Bir sonraki dinleme için yeni bir yol denemek\nIV. Dinlemeden sonra güçlü ve zayıf yönlerimi değerlendirmek\n\n<b>Öz yansıtma sürecinin adımları doğru sırayla hangisidir?</b>",
  ["II - I - IV - III", "I - II - III - IV", "IV - III - II - I", "II - IV - I - III"], "A", "Öz yansıtma; planlama, izleme, değerlendirme, uyarlamadır.", "Hedef, gözlem, değerlendirme, uyarlama.", "Doğru cevap A'dır.",
  {"B": "Ters ilişki: hedef önce belirlenir.", "C": "Ters ilişki: sıra terstir.", "D": "Karıştırılan kavram: gözlem değerlendirmeden önce gelir."}, beceri="süreç adımları", mantik="K9 sıralama", sabit_sira=True))
S.append(Q("Z", ["metin", "öz yansıtma", "uygulama"], "metin", "Nehir, dinlediği uzun bir radyo programında hep son bölümlerde yorulup dikkatini kaybettiğini fark etmiştir.\n\n<b>Nehir'in kendini uyarlamak için yapabileceği en uygun şey hangisidir?</b>",
  ["Programı bölümlere ayırıp aralarda kısa molalar vermek", "Programın son bölümlerini hiç dinlememek", "Radyonun sesini sonuna kadar açmak", "Programı dinlerken başka bir iş yapmak"], "A", "Uyarlama, sorunu çözmeye yönelik olmalıdır.", "Yorgunluk mola ile giderilir.", "Doğru cevap A'dır.",
  {"B": "Ters ilişki: bilgi kaçırılır.", "C": "Doğru ama ilgisiz: ses sorun değildir.", "D": "Ters ilişki: dikkati daha da dağıtır."}, beceri="uyarlama önerisi", mantik="K7b öneri"))
S.append(Q("K", ["metin", "öz yansıtma", "olumsuz"], "metin", "<b>Bir öğrencinin dinleme sürecine yönelik öz yansıtma yaparken kendine sorabileceği sorulardan hangisi uygun <u>değildir</u>?</b>",
  ["\"Arkadaşım benden daha mı iyi dinledi?\"", "\"Dikkatimi en çok ne dağıttı?\"", "\"Hangi bölümü anlamadım?\"", "\"Bir dahaki sefere neyi farklı yapacağım?\""], "A", "Öz yansıtma kişinin kendi sürecine odaklanır.", "A başkasıyla yarışa odaklanır.", "Doğru cevap A'dır.",
  {"B": "Ters ilişki: uygun bir sorudur.", "C": "Ters ilişki: uygun bir sorudur.", "D": "Ters ilişki: uygun bir sorudur."}, beceri="uygun soruyu seçme", mantik="K3b soru seçme"))
S.append(Q("O", ["metin", "öz yansıtma", "çıkarım"], "metin", "Damla: \"Haritalı videolarda konuyu çok daha kolay anlıyorum; yalnızca sesli anlatımlarda ise aklımda pek bir şey kalmıyor. Bu yüzden sesli anlatımları dinlerken küçük çizimler yapmaya başladım.\"\n\n<b>Damla'nın sözlerinden hangisi çıkarılabilir?</b>",
  ["Kendi öğrenme biçimini tanıyarak dinleme stratejisini ona göre uyarlamıştır.", "Sesli anlatımları hiç dinlememeye karar vermiştir.", "Haritalı videoları sevmemektedir.", "Çizim yapmak dinlemesini zorlaştırmıştır."], "A", "Öz yansıtma, kişinin kendini tanıyıp uyarlamasıdır.", "Görsel öğrendiğini fark edip çizim yapmaktadır.", "Doğru cevap A'dır.",
  {"B": "Ters ilişki: dinlemeye devam etmektedir.", "C": "Ters ilişki: kolay anlamaktadır.", "D": "Doğru ama ilgisiz: böyle bir bilgi yoktur."}, beceri="öz yansıtma çıkarımı", mantik="K11 çıkarım", baglam=True))
O = []
O.append(M("K", "grafik", G1,
  [("a", "Defne'nin dikkatinin en yüksek ve en düşük olduğu dakikaları puanlarıyla yazınız.", "En yüksek: 0. dk, 9 · En düşük: 12. dk, 3", 6),
   ("b", "Defne'nin bu grafiğe bakarak kendine koyabileceği bir hedef yazınız.", "Örnek: İzlerken telefonumu başka odada bırakacağım.", 6)],
  "a ve b doğru: 12 puan.", "a'da her bilgi 3; b 6 puan.", "Grafik okunamamış.", **W("V01")))
O.append(M("O", "resim", R + KA.strip(),
  [("a", "Elif'in güçlü yönlerini yazınız.", "Dikkatle dinlemiş ve konuşmacıya bakmıştır.", 6),
   ("b", "Elif'in geliştirmesi gereken iki davranış için birer öneri yazınız.", "Not almak için yanında defter bulundurmalı · Konuşmacı bitirene kadar beklemeli, sorusunu sonra sormalı.", 6)],
  "a ve b doğru: 12 puan.", "a 6; b'de her öneri 3.", "Kart yorumlanamamış.", **W("V02")))
O.append(M("Z", "resim", R + UY.strip(),
  [("a", "Ali'nin 1. ve 2. paneldeki davranışlarını karşılaştırınız.", "1'de anlamadığı yerde durmadan izlemeyi sürdürmüş; 2'de videoyu durdurup geri sarmış ve not almaya hazırlanmıştır.", 6),
   ("b", "Ali'nin uyguladığı stratejinin dinlemeye katkısını açıklayınız.", "Anlamadığı yeri tekrar izleyerek konuyu kavrar, sonraki bölümleri de daha iyi anlar.", 6)],
  "a ve b doğru: 12 puan.", "a 6; b 6 puan.", "Karşılaştırma yapılamamış.", **W("V03")))
O.append(M("O", "resim", R + GR.strip(),
  [("a", "Öz ve akran puanı aynı olan öğrencileri yazınız.", "Zeynep (5-5) ve Emre (3-3)", 5),
   ("b", "Ali'nin kendini arkadaşlarından yüksek değerlendirmesi üzerine ne yapması gerektiğini yazınız.", "Arkadaşlarına dinlerken hangi davranışlarının eksik görüldüğünü sormalı ve bunları geliştirmelidir.", 6)],
  "a ve b doğru: 11 puan.", "a 5; b 6 puan.", "Karşılaştırma yapılamamış.", **W("V04")))
O.append(M("Z", "metin", "\"Farklı Dünyalar\" temasında izlediğiniz ya da dinlediğiniz bir belgesel, sunum veya programı düşününüz. Bu dinleme/izleme sürecinize yönelik bir öz yansıtma yazısı yazınız. Yazınızda dinlemeden önce nasıl hazırlandığınızı, dinlerken dikkatinizi neyin etkilediğini, güçlü ve zayıf yönlerinizi ve bir dahaki sefere kendinizi nasıl uyarlayacağınızı açıklayınız. Yazınız en az 8 cümle olsun.",
  [], "Ölçütlerin tamamı: 53 puan.", "Hazırlık 8; dikkati etkileyen etkenler 10; güçlü yönler 8; zayıf yönler 8; uyarlama önerileri 12; en az 8 cümle 2; yazım-noktalama 5.", "Yazı yazılmamış.",
  puan=53, beklenen="Hazırlık, dikkat etkenleri, güçlü ve zayıf yönler ile uyarlama önerilerini içeren en az 8 cümlelik öz yansıtma yazısı.", cevap_mm=120))
bitir(6, K, MET, H, "T6_D25", "Dinleme Sürecine Öz Yansıtma", S, O, kok)
