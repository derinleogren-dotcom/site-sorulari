"""6 · T.K.6.5 · Konuşmasında uygun tepki verebilme · Test 01 (20) + OYSS 01 (5)."""
import sys; sys.path.insert(0, "/mnt/project-files/ortaokul_turkce/_calisma/gen5")
from ortak5 import *
K = "T.K.6.5"; MET = "Konuşmasında uygun tepki verebilme"
H = "2. Tema Millî Kültürümüz · 7-12. hafta · konuşmada uygun tepki verme"
ETIKETLI = {"V01": None, "V02": None}
TARIF = {
 "V01": "Dört numaralı kare: 1 gözü yaşlı dede anlatıyor, çocuk dinliyor; 2 elinde kâğıt olan üzgün kız ve yanında arkadaşı; 3 madalyalı sevinçli çocuk ve yanında kız; 4 yere düşen kitaplar ve eğilen çocuk.",
 "V02": "İki numaralı panel: 1'de (kırmızı çarpı) anlatım yapan kız takılmış, sıradaki iki çocuk fısıldaşıyor; 2'de (yeşil tik) sıradaki çocuk başparmak işareti yapıyor.",
 "V03": "Altı yüz kartı: üst sıra soldan baş sallama, başparmak, kaş çatma; alt sıra soldan esneme, alkış, göz devirme.",
 "V04": "Solda anne ve Ali, Ali'nin balonunda kalp ve bayrak; sağda telefon ekranında çadır önünde asker.",
 "V05": "Daire grafik: 25 öğrencinin arkadaşı konuşurken verdiği tepkiler: göz teması ve baş sallama 11, soru sorma 6, söz kesme 5, ilgisiz kalma 3.",
}
kok, SET, V, W = kur(6, K, TARIF, ETIKETLI)
R = "Görseli inceleyiniz.\n\n"
DD = "Görselde dört durum numaralandırılmıştır: 1. karede dede, gençliğindeki bir anıyı anlatırken gözleri dolmuştur; Can karşısında dinlemektedir. 2. karede Zeynep sınavdan düşük not aldığı kâğıdı tutmakta ve üzgün görünmektedir; Ali yanındadır. 3. karede Emre okul yarışmasında madalya kazanmış, sevinmektedir; Elif yanındadır. 4. karede Defne'nin kitapları yere düşmüştür; Can onlara doğru eğilmiştir.\n\n"
DY = "Elif sınıfa bir halk oyununu anlatırken bir yerde takılmıştır. 1. panelde (kırmızı çarpı işaretli) sıradaki iki arkadaşı birbirine fısıldayıp gülmektedir. 2. panelde (yeşil onay işaretli) sıradaki Ali ona başparmağını kaldırarak destek vermektedir.\n\n"
TK = "Görselde dinleyici tepkilerini gösteren altı yüz kartı vardır. Üst sırada soldan sağa: başını sallayan yüz, başparmak kaldıran yüz, kaşlarını çatan yüz. Alt sırada soldan sağa: esneyen yüz, alkışlayan yüz, gözlerini deviren yüz.\n\n"
GG = "Görselde Ali, annesinin yanında, askerlik görevini yapan ağabeyiyle görüntülü konuşmaktadır. Telefon ekranında çadırın önünde üniformalı ağabeyi görünmektedir. Ali'nin konuşma balonunda bir kalp ve Türk bayrağı vardır; annesi gülümsemektedir.\n\n"
G1 = "Daire grafikte, bir sınıfta arkadaşları konuşurken 25 öğrencinin verdiği tepkiler gözlenerek gösterilmiştir."
S = []
S.append(Q("K", ["görselli", "durum", "tepki"], "resim", R + DD + "<b>2. karedeki Ali'nin Zeynep'e vereceği en uygun tepki hangisidir?</b>",
  ["\"Üzülme, birlikte çalışırsak bir sonraki sınavda daha iyi olacağına eminim.\"", "\"Ben senden yüksek aldım!\"", "\"Bu kadar kolay sınavdan nasıl düşük aldın?\"", "Hiçbir şey söylemeden yanından uzaklaşmak"], "A", "Tepki, karşıdakinin duygusuna uygun olmalıdır.", "Üzgün arkadaşa destek ve cesaret verilir.", "Doğru cevap A'dır.",
  {"B": "Ters ilişki: kırıcıdır.", "C": "Ters ilişki: kırıcıdır.", "D": "Ters ilişki: duyarsızdır."}, beceri="duruma uygun tepki", mantik="K6 duygu-tepki", **V("V01")))
S.append(Q("O", ["görselli", "durum", "eşleştirme"], "resim", R + DD + "I. \"Tebrik ederim, emeğinin karşılığını aldın!\"\nII. \"Dur, toplamana yardım edeyim.\"\nIII. \"Anlattıklarınız beni çok etkiledi, o günleri bize anlattığınız için teşekkür ederim.\"\n\n<b>Tepkiler, verilmeye en uygun oldukları karelerle eşleştirildiğinde hangisi elde edilir?</b>",
  ["I-3, II-4, III-1", "I-1, II-4, III-3", "I-3, II-1, III-4", "I-4, II-3, III-1"], "A", "Tepkiler duruma göre seçilir.", "Kutlama ödül sahnesine, yardım düşen kitaplara, teşekkür anı anlatan dedeye uyar.", "Doğru cevap A'dır.",
  {"B": "Karıştırılan kavram: I ve III yer değiştirmiştir.", "C": "Karıştırılan kavram: II ve III karışmıştır.", "D": "Karıştırılan kavram: I ve II karışmıştır."}, beceri="durum-tepki eşleştirme", mantik="Tip3k eşleştirme", sabit_sira=True, **V("V01")))
S.append(Q("Z", ["görselli", "durum", "olumsuz"], "resim", R + DD + "<b>1. karedeki Can'ın dedesine karşı vermesi <u>uygun olmayan</u> tepki hangisidir?</b>",
  ["Dedesi anlatırken telefonuna bakıp oyun oynamak", "Gözlerine bakarak dikkatle dinlemek", "Merak ettiği yerleri anı bitince sormak", "Dedesinin elini tutarak duygusunu paylaşmak"], "A", "Duygusal bir anı dinlenirken saygılı tepki verilir.", "Telefonla ilgilenmek duyarsızlıktır.", "Doğru cevap A'dır.",
  {"B": "Ters ilişki: uygundur.", "C": "Ters ilişki: uygundur.", "D": "Ters ilişki: uygundur."}, beceri="uygunsuz tepki", mantik="K3 olumsuz", **V("V01")))
S.append(Q("K", ["görselli", "destek", "karşılaştırma"], "resim", R + DY + "<b>İki paneldeki dinleyici tepkileri karşılaştırıldığında hangisi söylenebilir?</b>",
  ["2. paneldeki tepki Elif'in kendini güvende hissedip konuşmasını sürdürmesine yardım eder.", "1. paneldeki tepki Elif'i cesaretlendirir.", "İki tepki de Elif'i aynı biçimde etkiler.", "2. paneldeki tepki konuşmayı bölmüştür."], "A", "Olumlu dinleyici tepkisi konuşmacıyı destekler.", "Başparmak destek, fısıldama alay anlamı taşır.", "Doğru cevap A'dır.",
  {"B": "Ters ilişki: fısıldama ve gülme kırıcıdır.", "C": "Ters ilişki: etkiler farklıdır.", "D": "Ters ilişki: sessiz bir destektir."}, beceri="tepkileri karşılaştırma", mantik="K5 karşılaştırma", **V("V02")))
S.append(Q("O", ["görselli", "destek", "sonuç"], "resim", R + DY + "<b>1. paneldeki arkadaşların tepkisinin Elif üzerindeki en olası etkisi nedir?</b>",
  ["Heyecanının artması ve konuşmasını sürdürmekte zorlanması", "Daha akıcı konuşması", "Konuşmasını daha uzun tutması", "Takıldığı yeri hemen hatırlaması"], "A", "Olumsuz tepki konuşmacıyı olumsuz etkiler.", "Alay edilen konuşmacının heyecanı artar.", "Doğru cevap A'dır.",
  {"B": "Ters ilişki: olumsuz etkiler.", "C": "Doğru ama ilgisiz: süreyle ilgisi yoktur.", "D": "Ters ilişki: kafasını karıştırır."}, beceri="tepkinin etkisi", mantik="K4 sonuç", **V("V02")))
S.append(Q("Z", ["görselli", "tepki kartları", "sınıflama"], "resim", R + TK + "<b>Kartlardaki tepkiler olumlu ve olumsuz olarak sınıflandırıldığında hangisi doğru olur?</b>",
  ["Olumlu: baş sallama, başparmak, alkış · Olumsuz: kaş çatma, esneme, göz devirme", "Olumlu: baş sallama, esneme, alkış · Olumsuz: başparmak, kaş çatma, göz devirme", "Olumlu: kaş çatma, alkış, göz devirme · Olumsuz: baş sallama, başparmak, esneme", "Olumlu: başparmak, göz devirme, alkış · Olumsuz: baş sallama, kaş çatma, esneme"], "A", "Dinleyici tepkileri olumlu ya da olumsuz olabilir.", "Onay ve takdir olumlu; sıkılma ve küçümseme olumsuzdur.", "Doğru cevap A'dır.",
  {"B": "Karıştırılan kavram: esneme olumsuzdur.", "C": "Ters ilişki: tersidir.", "D": "Karıştırılan kavram: göz devirme olumsuzdur."}, beceri="tepki sınıflama", mantik="K10 sınıflama", sabit_sira=True, **V("V03")))
S.append(Q("K", ["görselli", "tepki kartları", "anlam"], "resim", R + TK + "<b>Bir dinleyicinin üst sıranın en solundaki karttaki tepkiyi vermesi konuşmacıya ne iletir?</b>",
  ["Anlattıklarını anladığını ve onayladığını", "Sıkıldığını", "Konuşmacıya kızdığını", "Konuşmayı küçümsediğini"], "A", "Sözsüz tepkiler de mesaj iletir.", "Baş sallama onay anlamındadır.", "Doğru cevap A'dır.",
  {"B": "Karıştırılan kavram: esnemenin anlamıdır.", "C": "Karıştırılan kavram: kaş çatmanın anlamıdır.", "D": "Karıştırılan kavram: göz devirmenin anlamıdır."}, beceri="sözsüz tepkiyi yorumlama", mantik="K11 anlam", **V("V03")))
S.append(Q("O", ["görselli", "görüntülü görüşme", "uygun söz"], "resim", R + GG + "<b>Ali'nin ağabeyine söyleyebileceği, balonundaki simgelere en uygun söz hangisidir?</b>",
  ["\"Seni çok özledik ağabey; vatanımızı koruduğun için seninle gurur duyuyoruz.\"", "\"Orada sıkılıyor musun, hemen dön!\"", "\"Bugün okulda ne yediğimi tahmin et!\"", "\"Telefonu kapatmam lazım, oyunum başlayacak.\""], "A", "Tepki, durumun duygusuna uygun olmalıdır.", "Kalp sevgi, bayrak gurur ve vatan sevgisi anlatır.", "Doğru cevap A'dır.",
  {"B": "Ters ilişki: duruma uygun değildir.", "C": "Doğru ama ilgisiz: simgelerle ilgisizdir.", "D": "Ters ilişki: duyarsızdır."}, beceri="duyguya uygun söz", mantik="K7 uygulama", **V("V04")))
S.append(Q("Z", ["görselli", "görüntülü görüşme", "çıkarım"], "resim", R + GG + "<b>Annenin gülümsemesi ve Ali'nin balonundaki simgeler birlikte düşünüldüğünde bu görüşmenin havası en çok nasıldır?</b>",
  ["Özlem, sevgi ve gurur dolu", "Öfkeli ve gergin", "Korku dolu ve endişeli", "İlgisiz ve sıkıcı"], "A", "Görsel ipuçları durumun duygusunu gösterir.", "Gülümseme, kalp ve bayrak olumlu duygulardır.", "Doğru cevap A'dır.",
  {"B": "Ters ilişki: gülümseme vardır.", "C": "Ters ilişki: ipucu yoktur.", "D": "Ters ilişki: duygu yoğundur."}, beceri="durumun duygusunu çıkarma", mantik="K4b çıkarım", **V("V04")))
S.append(Q("K", ["grafikli", "tepki", "veri"], "grafik", G1 + "\n\n<b>Grafiğe göre konuşmacıya olumsuz tepki veren öğrenci sayısı kaçtır?</b>",
  ["8", "5", "3", "14"], "A", "Olumsuz tepkiler toplanır.", "Söz kesme 5 + ilgisiz kalma 3 = 8", "Doğru cevap A'dır.",
  {"B": "Eksik adım: yalnız söz kesme alınmıştır.", "C": "Eksik adım: yalnız ilgisiz kalma alınmıştır.", "D": "İşlem hatası: soru sorma eklenmiştir."}, beceri="grafik hesap", mantik="K15 hesap", **V("V05")))
S.append(Q("O", ["grafikli", "tepki", "öncüllü"], "grafik", G1 + "\n\nI. En çok verilen tepki göz teması kurup baş sallamaktır.\nII. Soru soranların sayısı, söz kesenlerden fazladır.\nIII. Olumsuz tepki verenler, olumlu tepki verenlerden fazladır.\n\n<b>Numaralanmış yargılardan hangileri grafikle desteklenir?</b>",
  ["I ve II", "Yalnız I", "II ve III", "I, II ve III"], "A", "Yargılar grafikle sınanır.", "11 en büyük dilim (I); 6 > 5 (II); 8 < 17 (III yanlış).", "Doğru olanlar I ve II'dir.",
  {"B": "Eksik adım: II de doğrudur.", "C": "İşlem hatası: III yanlıştır.", "D": "İşlem hatası: III yanlıştır."}, beceri="grafik yorumu", mantik="K1 öncüllü", sabit_sira=True, **V("V05")))
S.append(Q("Z", ["grafikli", "tepki", "öneri"], "grafik", G1 + "\n\n<b>Öğretmen bu sonuçlara göre sınıfa bir hatırlatma yapacaktır. En uygun hatırlatma hangisidir?</b>",
  ["\"Arkadaşınız konuşurken sözünü kesmeyin; sorunuzu o bitirdikten sonra sorun.\"", "\"Konuşmacıya hiç soru sormayın.\"", "\"Göz teması kurmaya gerek yok.\"", "\"Konuşma sırasında baş sallamayın.\""], "A", "Hatırlatma, verideki soruna yönelik olmalıdır.", "Söz kesme en sık olumsuz tepkidir.", "Doğru cevap A'dır.",
  {"B": "Ters ilişki: soru sormak olumludur.", "C": "Ters ilişki: olumlu tepkidir.", "D": "Ters ilişki: olumlu tepkidir."}, beceri="veriye dayalı öneri", mantik="K12 grafik", **V("V05")))
S.append(Q("K", ["görselli", "tepki kartları", "uygulama"], "resim", R + TK + "Bir arkadaşınız sınıfta şiir okumayı yeni bitirmiştir.\n\n<b>Bu durumda kartlardan hangisindeki tepkiyi vermek en uygundur?</b>",
  ["Alt sıranın ortasındaki", "Üst sıranın en sağındaki", "Alt sıranın en solundaki", "Alt sıranın en sağındaki"], "A", "Konuşma sonunda takdir gösterilir.", "Alt sıranın ortası alkıştır.", "Doğru cevap A'dır.",
  {"B": "Karıştırılan kavram: kaş çatmadır.", "C": "Karıştırılan kavram: esnemedir.", "D": "Karıştırılan kavram: göz devirmedir."}, beceri="duruma uygun sözsüz tepki", mantik="K7b sözsüz", **V("V03")))
S.append(Q("O", ["metin", "bağlam", "uzun şıklı"], "metin", "Sınıfta \"Bayram gelenekleri\" konusunda sohbet edilirken Hande, bayramda ninesinin evine gidemediği için çok üzüldüğünü anlatmıştır. Arkadaşlarından Okan \"Bu ne ki, ben hiç gitmedim!\" demiş, Ece \"Bir dahaki bayram mutlaka gidersin, istersen ninene birlikte bir mektup yazalım.\" demiş, Ufuk ise konuyu hemen kendi tatiline getirmiştir.\n\n<b>Arkadaşların tepkileriyle ilgili en doğru değerlendirme hangisidir?</b>",
  ["Ece, Hande'nin duygusunu anlayıp onu teselli eden ve çözüm öneren uygun bir tepki vermiş; Okan duyguyu küçümsemiş, Ufuk ise konuyu kendine çekmiştir.", "Okan'ın tepkisi en uygundur çünkü Hande'ye kendi durumunu karşılaştırma fırsatı vermiştir; Ece ise gereksiz bir öneride bulunmuştur.", "Ufuk'un tepkisi en uygundur çünkü konuyu değiştirerek Hande'nin üzüntüsünü unutturmuştur; Ece ise duyguyu büyütmüştür.", "Üç arkadaşın tepkisi de aynı derecede uygundur, çünkü üçü de sohbete katılmış ve bir şey söylemiştir."], "A", "Uygun tepki, karşıdakinin duygusunu anlamayı ve saygı göstermeyi gerektirir.", "Ece empati kurmuş; Okan ve Ufuk duyarsız kalmıştır.", "Doğru cevap A'dır.",
  {"B": "Ters ilişki: Okan duyguyu küçümsemiştir.", "C": "Ters ilişki: Ufuk konuyu kendine çekmiştir.", "D": "Aşırı genelleme: tepkilerin niteliği farklıdır."}, beceri="tepkileri değerlendirme", mantik="K14 uzun şıklı", baglam=True))
S.append(Q("Z", ["metin", "bağlam", "boşluk"], "metin", "\"Karşımızdaki kişinin duygularını anlayıp ona göre tepki vermeye ---- denir; örneğin üzgün bir arkadaşı teselli etmek bunun göstergesidir.\"\n\n<b>Bu cümlede boş bırakılan yere hangisi getirilmelidir?</b>",
  ["empati kurmak", "eleştirmek", "söz kesmek", "özetlemek"], "A", "Empati, karşıdakinin duygusunu anlamaktır.", "Teselli, empatinin göstergesidir.", "Doğru cevap A'dır.",
  {"B": "Karıştırılan kavram: değerlendirmedir.", "C": "Ters ilişki: uygunsuz tepkidir.", "D": "Karıştırılan kavram: kısaltmadır."}, beceri="kavram", mantik="K8b boşluk", baglam=True))
S.append(Q("K", ["metin", "tepki", "durum"], "metin", "Öğretmen, sınıfta yaptığı bir açıklamada bir tarihi yanlışlıkla \"1920\" yerine \"1919\" olarak söylemiştir. Barış bu yanlışı fark etmiştir.\n\n<b>Barış'ın vermesi en uygun tepki hangisidir?</b>",
  ["Söz alıp nazik bir dille \"Öğretmenim, bu tarih 1920 olabilir mi?\" diye sormak", "Yüksek sesle gülerek \"Yanlış söylediniz!\" demek", "Arkadaşlarına fısıldayarak yanlışı alay konusu yapmak", "Hiç umursamayıp yanlışın deftere geçmesine izin vermek"], "A", "Yanlış düzeltilirken saygılı bir dil kullanılır.", "Nazik soru, saygılı ve yapıcı bir tepkidir.", "Doğru cevap A'dır.",
  {"B": "Ters ilişki: saygısızdır.", "C": "Ters ilişki: saygısızdır.", "D": "Ters ilişki: yanlış sürer."}, beceri="saygılı düzeltme", mantik="K13 durum", baglam=True))
S.append(Q("O", ["metin", "tepki", "ayırt etme"], "metin", "I. \"Ne güzel anlattın, özellikle sonu çok etkileyiciydi.\"\n II. \"Anlattığın yerde bir şeyi merak ettim: Bu gelenek hangi yörede yaşatılıyor?\"\nIII. \"Off, bu konu çok sıkıcı.\"\nIV. \"Bir örnek daha verebilir misin?\"\n\n<b>Numaralanmış tepkilerden hangisi konuşmacıya karşı uygun <u>değildir</u>?</b>",
  ["III", "I", "II", "IV"], "A", "Uygun tepki saygılı ve yapıcıdır.", "III kırıcı ve küçümseyicidir.", "Doğru cevap A'dır.",
  {"B": "Ters ilişki: takdirdir.", "C": "Ters ilişki: merak sorusudur.", "D": "Ters ilişki: yapıcı istektir."}, beceri="uygunsuz tepkiyi ayırt etme", mantik="Tip3d ayırt etme", sabit_sira=True))
S.append(Q("Z", ["metin", "tepki", "zamanlama"], "metin", "Bir sunumda konuşmacı, sunumunun sonunda sorulara cevap vereceğini söylemiştir. Sunum ortasında Taylan'ın aklına bir soru gelmiştir.\n\n<b>Taylan'ın yapması gereken en uygun davranış hangisidir?</b>",
  ["Sorusunu not edip sunum bitince söz alarak sormak", "Hemen ayağa kalkıp sorusunu sormak", "Yanındaki arkadaşına sorup onunla konuşmaya başlamak", "Sorusunu unutmak için sunumu dinlemeyi bırakmak"], "A", "Tepki, uygun zamanda verilmelidir.", "Konuşmacı soruları sona bırakmıştır.", "Doğru cevap A'dır.",
  {"B": "Ters ilişki: akışı böler.", "C": "Ters ilişki: dinlemeyi bozar.", "D": "Ters ilişki: dinleme bırakılmaz."}, beceri="tepkinin zamanlaması", mantik="K2 zamanlama", baglam=True))
S.append(Q("K", ["metin", "tepki", "değerlendirme"], "metin", "Melis'in arkadaşı, yöresinin yemeğini tanıtırken \"Bizim oralarda bu yemek çok sevilir.\" demiştir. Melis de \"Ben öyle yemekleri hiç sevmem, kokusu bile kötüdür.\" diye karşılık vermiştir.\n\n<b>Melis'in tepkisiyle ilgili en doğru değerlendirme hangisidir?</b>",
  ["Farklı kültürlere saygı göstermeyen, arkadaşını kırabilecek uygunsuz bir tepkidir.", "Dürüst olduğu için en uygun tepkidir.", "Arkadaşını cesaretlendiren bir tepkidir.", "Konuyu zenginleştiren bir sorudur."], "A", "Tepkiler farklılıklara saygılı olmalıdır.", "Yöresel kültürü küçümsemek kırıcıdır.", "Doğru cevap A'dır.",
  {"B": "Ters ilişki: kırıcıdır.", "C": "Ters ilişki: cesaret kırıcıdır.", "D": "Karıştırılan kavram: soru değildir."}, beceri="tepkiyi değerlendirme", mantik="K13b değerlendirme"))
S.append(Q("O", ["metin", "tepki", "düzeltme"], "metin", "Bir öğrencinin arkadaşının anlattığı fıkraya verdiği tepki: \"Bunu zaten biliyordum, hiç komik değil.\"\n\n<b>Bu tepkinin daha uygun hâle getirilmiş biçimi hangisidir?</b>",
  ["\"Bu fıkrayı daha önce duymuştum ama senin anlatışın çok hoştu.\"", "\"Bir daha fıkra anlatma.\"", "\"Sen anlatamıyorsun, ben anlatayım.\"", "\"Kimse gülmedi, fark ettin mi?\""], "A", "Olumsuz tepki nazik ve yapıcı biçime dönüştürülür.", "A dürüst ama kırıcı değildir.", "Doğru cevap A'dır.",
  {"B": "Ters ilişki: daha kırıcıdır.", "C": "Ters ilişki: küçümseyicidir.", "D": "Ters ilişki: kırıcıdır."}, beceri="tepkiyi düzeltme", mantik="K9 düzeltme"))
O = []
O.append(M("K", "resim", R + DD.strip(),
  [("a", "Dört karedeki kişilerin duygularını yazınız.", "1 dede: hüzün/duygulanma · 2 Zeynep: üzüntü · 3 Emre: sevinç · 4 Defne: şaşkınlık/telaş", 6),
   ("b", "3. karedeki Elif'in Emre'ye söyleyebileceği uygun bir söz yazınız.", "Örnek: \"Tebrikler Emre, bu başarıyı çok hak ettin!\"", 6)],
  "a ve b doğru: 12 puan.", "a'da her duygu 1,5; b 6 puan.", "Duygular belirlenememiş.", **W("V01")))
O.append(M("O", "resim", R + DY.strip(),
  [("a", "İki paneldeki dinleyici tepkilerini ve Elif'e etkilerini yazınız.", "1: fısıldayıp gülme, Elif'in heyecanını artırır · 2: başparmak, Elif'i cesaretlendirir", 6),
   ("b", "Konuşmacı takıldığında dinleyicinin verebileceği iki uygun tepkiyi yazınız.", "Sabırla beklemek · gülümseyip baş sallamak · \"Devam et, çok güzel gidiyorsun.\" demek", 6)],
  "a ve b doğru: 12 puan.", "a 6; b'de her tepki 3.", "Tepkiler yorumlanamamış.", **W("V02")))
O.append(M("O", "grafik", G1,
  [("a", "Olumlu ve olumsuz tepki veren öğrenci sayılarını yazınız.", "Olumlu: 11 + 6 = 17 · Olumsuz: 5 + 3 = 8", 6),
   ("b", "Söz kesme davranışının konuşmacıya etkisini açıklayınız.", "Konuşmacının düşünce akışı bozulur, kendini değersiz hisseder, konuşma dağılır.", 6)],
  "a ve b doğru: 12 puan.", "a'da her toplam 3; b 6 puan.", "Grafik okunamamış.", **W("V05")))
O.append(M("Z", "resim", R + GG.strip(),
  [("a", "Görüşmedeki duyguları belirten iki ipucunu yazınız.", "Ali'nin balonundaki kalp ve bayrak · annenin gülümsemesi", 5),
   ("b", "Ali'nin ağabeyine söyleyebileceği duruma uygun iki cümle yazınız.", "Örnek: \"Seni çok özledik.\" · \"Vatanımızı koruduğun için seninle gurur duyuyoruz.\"", 6)],
  "a ve b doğru: 11 puan.", "a 5; b'de her cümle 3.", "İpuçları belirlenememiş.", **W("V04")))
O.append(M("Z", "metin", "Bir arkadaşınızın sınıfta ailesinden öğrendiği bir geleneği (örneğin bayram, düğün, kına gecesi ya da hıdırellez) anlattığını düşününüz. Bu konuşma sırasında ve sonrasında arkadaşınıza vereceğiniz tepkileri anlatan bir yazı yazınız. Yazınızda en az iki sözsüz tepkiye (beden dili), en az iki sözlü tepkiye (takdir, soru vb.) ve bu tepkileri hangi anda, neden vereceğinize yer veriniz. Yazınız en az 8 cümle olsun.",
  [], "Ölçütlerin tamamı: 53 puan.", "Durumun tanıtılması 5; iki sözsüz tepki (her biri 6) 12; iki sözlü tepki (her biri 6) 12; tepkilerin zamanlaması 8; gerekçeler 6; en az 8 cümle 5; yazım-noktalama 5.", "Yazı yazılmamış.",
  puan=53, beklenen="Bir konuşmaya verilecek sözsüz ve sözlü tepkileri zamanlama ve gerekçeleriyle açıklayan en az 8 cümlelik yazı.", cevap_mm=120))
bitir(6, K, MET, H, "T6_K5", "Konuşmada Uygun Tepki Verme", S, O, kok)
