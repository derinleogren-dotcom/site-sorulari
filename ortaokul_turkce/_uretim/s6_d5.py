"""6 · T.D.6.5 · Dinlediğinin/izlediğinin yüzey anlamını belirleyebilme · Test 01 (20) + OYSS 01 (5)."""
import sys; sys.path.insert(0, "/mnt/project-files/ortaokul_turkce/_calisma/gen5")
from ortak5 import *
K = "T.D.6.5"; MET = "Dinlediğinin/izlediğinin yüzey anlamını belirleyebilme"
H = "1. Tema Dilimizin Zenginliği · 1-6. hafta · dinlediğinin yüzey anlamı"
GK = "/mnt/project-files/gorseller/turkce/6/T.D.6.5/"
ETIKETLI = {"V06": None}
TARIF = {
 "V01": "Film şeridi, soldan sağa dört kare: 1 tahta kaşıkla yemek yiyen çocuk; 2 kesilmiş ağaç kütüğü; 3 usta bıçakla kaşık oyuyor, yerde talaşlar; 4 kaşık zımparalanıyor.",
 "V02": "Televizyonda haber bülteni: masada spiker; arkadaki ekranda bölge haritası, üstünde kar bulutu ve kar taneleri, yanında düşük gösteren termometre.",
 "V03": "Televizyonda canlı yayın: buğday tarlasında muhabir çiftçiye mikrofon uzatıyor; arkada traktör; gökte güneş; köşede kırmızı canlı yayın noktası.",
 "V04": "Film şeridi, soldan sağa dört kare: 1 iglo önünde kızak ve köpek; 2 kızak buzda ilerliyor; 3 gece buzdaki deliğin başında zıpkın; 4 gece iglonun penceresinde ışık, kızak dönmüş.",
 "V05": "Radyo stüdyosu: masada karşılıklı beyaz önlüklü bir bilim insanı ve takım elbiseli bir öğretmen, önlerinde mikrofonlar; duvarda yanık kırmızı yayın lambası.",
 "V06": "Üç numaralı kare: 1 Ali'nin balonunda futbol topu, Elif'in balonunda kitap; 2 Ali'nin balonunda ayak izleri, Elif'in balonunda saat; 3 kütüphanede Ali'nin balonunda tik, Elif'in balonunda kalp.",
 "G01": "Sütun grafik: radyo haberinde verilen kar kalınlığı (cm): Erzurum 40, Kars 35, Ağrı 30, Van 20.",
}
kok, SET, V, W = kur(6, K, TARIF, ETIKETLI)
bar(GK + "T6_D5_G01.png", ["Erzurum", "Kars", "Ağrı", "Van"], [40, 35, 30, 20], "Haberde verilen kar kalınlığı", 45, "Kar kalınlığı (cm)")
R = "Görseli inceleyiniz.\n\n"
KS = "\"Kaşık\" belgeselinin film şeridinde kareler karışık sırada verilmiştir: 1. karede tahta kaşıkla yemek yiyen bir çocuk, 2. karede kesilmiş bir ağaç kütüğü, 3. karede bıçakla kaşığı oyan bir usta ve yerde talaşlar, 4. karede zımparalanan bir kaşık vardır. Anlatıcı şöyle der: \"Usta önce ıhlamur ağacından bir parça keser, sonra bıçağıyla oyarak kaşığa biçim verir, ardından zımparayla pürüzsüz hâle getirir. Kaşık artık sofraya hazırdır.\"\n\n"
HB = "Haber bülteninde spiker şunları söyler: \"Yarın sabahtan itibaren Doğu Anadolu'da yoğun kar yağışı bekleniyor. Hava sıcaklığı sıfırın altında 10 dereceye kadar düşecek. Sürücülerin zincir bulundurması gerekiyor.\" Spikerin arkasındaki ekranda kar bulutlu bir harita ve düşük gösteren bir termometre vardır.\n\n"
RP = "Canlı yayındaki röportajda çiftçi şöyle der: \"Bu yıl yağmurlar zamanında yağdı, buğdayımız bereketli oldu. Traktörümüzü hazırladık; hasada gelecek hafta başlayacağız.\"\n\n"
KU = "Kutup belgeselinin karelerinde soldan sağa 1'de iglonun önünde kızak ve köpek, 2'de buzda ilerleyen kızak, 3'te gece buzdaki deliğin başında zıpkın, 4'te gece ışığı yanan iglo ve geri dönmüş kızak vardır. Anlatıcı şöyle der: \"Avcı sabah köpeklerini kızağa bağladı, buz üzerinde saatlerce ilerledi. Akşam olunca balık avlamak için buzdaki deliğin başında bekledi. Gece yarısı evine, sıcak igloya döndü.\"\n\n"
RS = "Radyo stüdyosunda beyaz önlüklü bilim insanı Prof. Dr. Ahmet Yıldız ile takım elbiseli öğretmen Murat Bey konuşmaktadır. Programda Murat Bey, \"Bugün Türkçenin söz varlığını konuşacağız.\" der. Prof. Dr. Ahmet Yıldız, \"Türkçe sözlükte yüz binden fazla söz bulunuyor.\" der. Murat Bey son olarak dinleyicilere her gün yeni bir sözcük öğrenmelerini önerir.\n\n"
CF = "Çizgi filmin karelerinde 1'de Ali'nin balonunda futbol topu, Elif'in balonunda kitap; 2'de Ali'nin balonunda ayak izleri, Elif'in balonunda saat; 3'te kütüphane kapısında Ali'nin balonunda tik, Elif'in balonunda kalp vardır. Konuşmalar şöyledir: 1. karede Ali \"Maça gidelim.\", Elif \"Önce kütüphaneye gidelim.\" der. 2. karede Elif \"Geç kalıyoruz!\", Ali \"Koşalım!\" der. 3. karede Ali \"Yetiştik!\", Elif \"Burayı çok seviyorum.\" der.\n\n"
G1 = "Radyo haberinde dört ildeki kar kalınlığı söylenmiştir. Dinleyen bir öğrenci bu bilgileri grafiğe dönüştürmüştür."
S = []
S.append(Q("K", ["görselli", "sıralama", "film şeridi"], "resim", R + KS + "<b>Anlatıcının sözlerine göre kareler oluş sırasına dizildiğinde hangisi elde edilir?</b>",
  ["2 - 3 - 4 - 1", "1 - 2 - 3 - 4", "2 - 4 - 3 - 1", "3 - 2 - 4 - 1"], "A", "Dinlenen olaylar sırasıyla belirlenir.", "Kesme, oyma, zımparalama, sofrada kullanma.", "Doğru cevap A'dır.",
  {"B": "Karıştırılan kavram: numara sırasıdır.", "C": "Karıştırılan kavram: oyma zımparadan öncedir.", "D": "Ters ilişki: kesme önce gelir."}, beceri="olay sıralama", mantik="K9 sıralama", sabit_sira=True, **V("V01")))
S.append(Q("O", ["görselli", "5N1K", "film şeridi"], "resim", R + KS + "<b>Anlatıcıya göre kaşık hangi malzemeden yapılmaktadır?</b>",
  ["Ihlamur ağacından", "Çam ağacından", "Metalden", "Kilden"], "A", "Yüzey anlam, açıkça söylenen bilgidir.", "Anlatıcı \"ıhlamur ağacından\" der.", "Doğru cevap A'dır.",
  {"B": "Karıştırılan kavram: söylenmemiştir.", "C": "Ters ilişki: tahta kaşıktır.", "D": "Ters ilişki: tahta kaşıktır."}, beceri="açık bilgiyi bulma", mantik="K2 belirleme", **V("V01")))
S.append(Q("K", ["görselli", "5N1K", "haber"], "resim", R + HB + "<b>Habere göre kar yağışı ne zaman başlayacaktır?</b>",
  ["Yarın sabahtan itibaren", "Bu akşam", "Gelecek hafta", "Bu gece yarısı"], "A", "\"Ne zaman?\" sorusunun cevabı dinlenenden bulunur.", "Spiker \"Yarın sabahtan itibaren\" der.", "Doğru cevap A'dır.",
  {"B": "Karıştırılan kavram: söylenmemiştir.", "C": "Karıştırılan kavram: röportajdaki hasat zamanıdır.", "D": "Karıştırılan kavram: söylenmemiştir."}, beceri="ne zaman", mantik="Tip2 5N1K", **V("V02")))
S.append(Q("O", ["görselli", "haber", "ipucu"], "resim", R + HB + "<b>Ekrandaki termometrenin düşük göstermesi, haberdeki hangi bilgiyi desteklemektedir?</b>",
  ["Sıcaklığın sıfırın altında 10 dereceye düşeceği", "Sürücülerin zincir bulundurması gerektiği", "Yağışın Doğu Anadolu'da olacağı", "Yağışın yarın sabah başlayacağı"], "A", "Görsel ögeler sözlü bilgiyi destekler.", "Termometre sıcaklığı gösterir.", "Doğru cevap A'dır.",
  {"B": "Doğru ama ilgisiz: termometreyle ilgili değildir.", "C": "Karıştırılan kavram: haritayla ilgilidir.", "D": "Karıştırılan kavram: zaman bilgisidir."}, beceri="görsel-sözel ilişki", mantik="K4c görsel ipucu", **V("V02")))
S.append(Q("O", ["görselli", "röportaj", "bilgi"], "resim", R + RP + "<b>Röportaja göre çiftçi hasada ne zaman başlayacaktır?</b>",
  ["Gelecek hafta", "Bugün", "Yarın sabah", "Gelecek ay"], "A", "Yüzey anlam, konuşmacının açıkça söylediği bilgidir.", "Çiftçi \"hasada gelecek hafta başlayacağız\" der.", "Doğru cevap A'dır.",
  {"B": "Ters ilişki: henüz başlamamıştır.", "C": "Karıştırılan kavram: haberdeki zamandır.", "D": "Karıştırılan kavram: söylenmemiştir."}, beceri="açık bilgiyi bulma", mantik="K7 uygulama", **V("V03")))
S.append(Q("Z", ["görselli", "röportaj", "olumsuz"], "resim", R + RP + "<b>Röportajda dinlenenlere göre aşağıdakilerden hangisi <u>söylenemez</u>?</b>",
  ["Hasat tamamlanmıştır.", "Yağmurlar zamanında yağmıştır.", "Buğday bereketlidir.", "Traktör hasada hazırlanmıştır."], "A", "Olumsuz soruda dinlenenle çelişen yargı bulunur.", "Hasada gelecek hafta başlanacaktır.", "Doğru cevap A'dır.",
  {"B": "Ters ilişki: söylenmiştir.", "C": "Ters ilişki: söylenmiştir.", "D": "Ters ilişki: söylenmiştir."}, beceri="dinlenene aykırı yargı", mantik="K3 olumsuz", **V("V03")))
S.append(Q("K", ["görselli", "belgesel", "zaman"], "resim", R + KU + "<b>Anlatıcının sözlerine göre gece ya da akşam yaşanan olaylar hangi karelerde gösterilmiştir?</b>",
  ["3 ve 4", "1 ve 2", "2 ve 3", "1 ve 4"], "A", "Dinlenen zaman bilgileri karelerle eşleştirilir.", "Akşam bekleme (3), gece yarısı dönüş (4).", "Doğru cevap A'dır.",
  {"B": "Ters ilişki: sabah ve gündüzdür.", "C": "Karıştırılan kavram: 2 gündüzdür.", "D": "Karıştırılan kavram: 1 sabahtır."}, beceri="zamanı belirleme", mantik="K5 sınıflama", sabit_sira=True, **V("V04")))
S.append(Q("O", ["görselli", "belgesel", "neden"], "resim", R + KU + "<b>Anlatıcıya göre avcı buzdaki deliğin başında neden beklemiştir?</b>",
  ["Balık avlamak için", "Köpeklerini dinlendirmek için", "Ay ışığını izlemek için", "Kızağını onarmak için"], "A", "\"Neden?\" sorusunun cevabı açıkça söylenmiştir.", "Anlatıcı \"balık avlamak için\" der.", "Doğru cevap A'dır.",
  {"B": "Doğru ama ilgisiz: söylenmemiştir.", "C": "Doğru ama ilgisiz: söylenmemiştir.", "D": "Doğru ama ilgisiz: söylenmemiştir."}, beceri="neden bilgisi", mantik="K6 neden", **V("V04")))
S.append(Q("Z", ["görselli", "radyo", "öncüllü"], "resim", R + RS + "I. Programın konusu Türkçenin söz varlığıdır.\nII. Türkçe sözlükte yüz binden fazla söz olduğunu öğretmen söylemiştir.\nIII. Dinleyicilere her gün yeni bir sözcük öğrenmeleri önerilmiştir.\n\n<b>Numaralanmış yargılardan hangileri dinlenenlere göre doğrudur?</b>",
  ["I ve III", "Yalnız I", "I ve II", "I, II ve III"], "A", "Kim ne dedi bilgisi dikkatle ayırt edilir.", "Konu söz varlığıdır (I); sayıyı bilim insanı söylemiştir (II yanlış); öneri yapılmıştır (III).", "Doğru olanlar I ve III'tür.",
  {"B": "Eksik adım: III de doğrudur.", "C": "Karıştırılan kavram: sayıyı bilim insanı söylemiştir.", "D": "Karıştırılan kavram: II yanlıştır."}, beceri="kim ne dedi", mantik="K1 öncüllü", sabit_sira=True, **V("V05")))
S.append(Q("K", ["görselli", "radyo", "eşleştirme"], "resim", R + RS + "<b>Konuşmacılar ve söyledikleri hangisinde doğru eşleştirilmiştir?</b>",
  ["Takım elbiseli öğretmen: programın konusunu duyurdu. / Beyaz önlüklü bilim insanı: söz sayısını verdi.", "Takım elbiseli öğretmen: söz sayısını verdi. / Beyaz önlüklü bilim insanı: konuyu duyurdu.", "Beyaz önlüklü bilim insanı: her gün yeni sözcük öğrenmeyi önerdi. / Takım elbiseli öğretmen: söz sayısını verdi.", "İkisi de yalnızca söz sayısını konuştu."], "A", "Konuşmacılar söyledikleriyle eşleştirilir.", "Murat Bey konuyu duyurmuş, Prof. Dr. Ahmet Yıldız sayıyı vermiştir.", "Doğru cevap A'dır.",
  {"B": "Karıştırılan kavram: konuşmacılar yer değiştirmiştir.", "C": "Karıştırılan kavram: öneriyi öğretmen yapmıştır.", "D": "Aşırı genelleme: farklı şeyler söylemişlerdir."}, beceri="konuşmacı-söz eşleştirme", mantik="Tip3k eşleştirme", **V("V05")))
S.append(Q("O", ["görselli", "çizgi film", "kim ne dedi"], "resim", R + CF + "<b>Kütüphaneye gitmeyi öneren ve 3. karede orayı çok sevdiğini söyleyen kişi kimdir?</b>",
  ["Elif", "Ali", "İkisi de", "Hiçbiri"], "A", "Konuşma balonları ve sözler kişilerle eşleştirilir.", "Elif'in balonunda 1. karede kitap, 3. karede kalp vardır.", "Doğru cevap A'dır.",
  {"B": "Ters ilişki: Ali maça gitmek istemiştir.", "C": "Aşırı genelleme: Ali önermemiştir.", "D": "Ters ilişki: Elif önermiştir."}, beceri="kim ne dedi", mantik="K4b ipucu", sabit_sira=True, **V("V06")))
S.append(Q("Z", ["görselli", "çizgi film", "sıra"], "resim", R + CF + "<b>\"Geç kalıyoruz!\" sözü hangi karede ve kim tarafından söylenmiştir?</b>",
  ["2. karede, Elif", "2. karede, Ali", "1. karede, Elif", "3. karede, Ali"], "A", "Söz, kare ve konuşmacıyla birlikte belirlenir.", "2. karede Elif'in balonunda saat vardır.", "Doğru cevap A'dır.",
  {"B": "Karıştırılan kavram: Ali \"Koşalım!\" demiştir.", "C": "Karıştırılan kavram: 1. karede kütüphane önerisi vardır.", "D": "Karıştırılan kavram: Ali \"Yetiştik!\" demiştir."}, beceri="söz-kare-kişi", mantik="K10 kim ne dedi", sabit_sira=True, **V("V06")))
S.append(Q("K", ["grafikli", "haber", "veri"], "grafik", G1 + "\n\n<b>Habere göre kar kalınlığının en az olduğu il hangisidir?</b>",
  ["Van", "Ağrı", "Kars", "Erzurum"], "A", "En kısa sütun okunur.", "Van 20 cm'dir.", "Doğru cevap A'dır.",
  {"B": "Grafik okuma hatası: 30 cm'dir.", "C": "Grafik okuma hatası: 35 cm'dir.", "D": "Ters ilişki: en fazladır."}, beceri="grafik okuma", mantik="K12 grafik", **V("G01")))
S.append(Q("O", ["grafikli", "haber", "hesap"], "grafik", G1 + "\n\n<b>Erzurum'daki kar kalınlığı, Van'dakinin kaç katıdır?</b>",
  ["2", "4", "20", "3"], "A", "Değerler oranlanır.", "40 ÷ 20 = 2", "Doğru cevap A'dır.",
  {"B": "İşlem hatası: oran yanlıştır.", "C": "Karıştırılan kavram: farktır.", "D": "İşlem hatası: oran yanlıştır."}, beceri="grafik hesap", mantik="K15 hesap", **V("G01")))
S.append(Q("Z", ["metin", "bağlam", "uzun şıklı"], "metin", "Bir radyo programında sunucu şöyle der: \"Değerli dinleyiciler, bugün Ankara'daki Türk Dil Kurumunda yapılan 'Türkçe Bilgi Yarışması'nın sonuçlarını açıklıyoruz. Yarışmaya 81 ilden öğrenciler katıldı. Birinci olan Kayseri'deki okulun öğrencilerine ödüllerini kurum başkanı verdi.\"\n\n<b>Bu programı dinleyen bir öğrencinin dinlediklerine dayanarak verdiği cevaplardan hangisi en eksiksiz ve doğrudur?</b>",
  ["Yarışma Ankara'da, Türk Dil Kurumunda yapılmış; 81 ilden öğrenciler katılmış ve Kayseri'deki okul birinci olarak ödülünü kurum başkanından almıştır.", "Yarışma Kayseri'de yapılmış; Ankara'daki okul birinci olmuş ve ödülü sunucu vermiştir.", "Yarışmaya yalnızca Ankara'daki okullar katılmış ve kazanan okul açıklanmamıştır.", "Yarışma bir şiir yarışmasıdır ve sonuçları gelecek hafta açıklanacaktır."], "A", "Yüzey anlam, açıkça söylenen bilgilerin eksiksiz ve doğru aktarılmasıdır.", "A seçeneği yer, katılım, birinci ve ödülü verenle ilgili bilgileri doğru verir.", "Doğru cevap A'dır.",
  {"B": "Karıştırılan kavram: yerler ve kişiler karıştırılmıştır.", "C": "Ters ilişki: 81 ilden katılım vardır.", "D": "Doğru ama ilgisiz: söylenmemiştir."}, beceri="eksiksiz bilgi aktarma", mantik="K14 uzun şıklı", baglam=True))
S.append(Q("O", ["metin", "bağlam", "boşluk"], "metin", "Dinlenen haber: \"Okulumuzun kitap kampanyasında 500 kitap toplandı. Kitaplar cuma günü köy okullarına gönderilecek.\"\n\nHaberi dinleyen Can arkadaşına şöyle anlatır: \"Kampanyada ---- .\"\n\n<b>Can'ın haberi doğru aktarması için boş bırakılan yere hangisi getirilmelidir?</b>",
  ["500 kitap toplandı ve cuma günü köy okullarına gönderilecek", "500 kitap toplandı ve kitaplar okul kütüphanesine kondu", "5000 kitap toplandı ve cuma günü köy okullarına gönderildi", "kitap toplanamadı, kampanya cumaya ertelendi"], "A", "Dinlenen bilgi değiştirilmeden aktarılır.", "Sayı, zaman ve yer bilgisi korunmalıdır.", "Doğru cevap A'dır.",
  {"B": "Ters ilişki: yer değiştirilmiştir.", "C": "Karıştırılan kavram: sayı ve zaman değiştirilmiştir.", "D": "Ters ilişki: kitap toplanmıştır."}, beceri="doğru aktarma", mantik="K8 boşluk", baglam=True))
S.append(Q("K", ["metin", "yüzey-derin", "ayırt etme"], "metin", "Bir hikâye dinlendikten sonra şu sorular sorulmuştur:\nI. Hikâyedeki olay nerede geçmektedir?\nII. Kahramanın adı nedir?\nIII. Yazar bu hikâyeyle bize hangi mesajı vermek istemiştir?\nIV. Olay hangi mevsimde geçmektedir?\n\n<b>Numaralanmış sorulardan hangisi dinlenen metnin yüzey anlamına yönelik bir soru <u>değildir</u>?</b>",
  ["III", "I", "II", "IV"], "A", "Yüzey anlam açıkça söylenen bilgidir; mesaj derin anlamdır.", "Mesaj çıkarım gerektirir.", "Doğru cevap A'dır.",
  {"B": "Ters ilişki: yüzey anlam sorusudur.", "C": "Ters ilişki: yüzey anlam sorusudur.", "D": "Ters ilişki: yüzey anlam sorusudur."}, beceri="yüzey-derin ayrımı", mantik="Tip3d ayırt etme", sabit_sira=True))
S.append(Q("O", ["metin", "kavram", "yüzey anlam"], "metin", "<b>Dinlenen bir metnin \"yüzey anlamı\" en doğru biçimde nasıl tanımlanır?</b>",
  ["Metinde açıkça söylenen, kim, ne, nerede, ne zaman gibi sorulara verilen cevaplardır.", "Metnin satır aralarında gizlenen mesajdır.", "Dinleyicinin metinle ilgili kişisel görüşüdür.", "Metnin hangi araçla yayımlandığıdır."], "A", "Yüzey anlam doğrudan verilen bilgidir.", "Açık bilgi 5N1K sorularıyla bulunur.", "Doğru cevap A'dır.",
  {"B": "Karıştırılan kavram: derin anlamdır.", "C": "Karıştırılan kavram: değerlendirmedir.", "D": "Doğru ama ilgisiz: yayın aracıdır."}, beceri="kavramı tanımlama", mantik="K11 kavram"))
S.append(Q("Z", ["metin", "5N1K", "üretme"], "metin", "Dinlenen metin: \"Defne, hafta sonu dedesiyle birlikte Kapadokya'ya gitti. Orada sıcak hava balonuna binerek peri bacalarını yukarıdan izledi.\"\n\n<b>Bu metnin yüzey anlamına yönelik olarak sorulabilecek ve cevabı metinde bulunan soru hangisidir?</b>",
  ["Defne peri bacalarını neyle izledi?", "Defne balona binerken ne hissetti?", "Dedesi neden Kapadokya'yı seçti?", "Defne bir daha balona binmek ister mi?"], "A", "Yüzey anlam sorusunun cevabı metinde açıkça bulunur.", "\"Sıcak hava balonuna binerek\" bilgisi metinde vardır.", "Doğru cevap A'dır.",
  {"B": "Karıştırılan kavram: duygu söylenmemiştir.", "C": "Karıştırılan kavram: neden söylenmemiştir.", "D": "Karıştırılan kavram: tahmin gerektirir."}, beceri="yüzey anlam sorusu üretme", mantik="K13 içerik üretme", baglam=True))
S.append(Q("K", ["metin", "nasıl", "bilgi"], "metin", "Bir sesli kitapta şu bölüm okunur: \"Kırk yıllık usta, ayakkabıyı önce çirişle yapıştırdı, sonra kalın iğnesiyle tek tek dikti, en son da cilayla parlattı.\"\n\n<b>Dinlenen bölüme göre usta ayakkabıyı en son ne yapmıştır?</b>",
  ["Cilayla parlatmıştır.", "Çirişle yapıştırmıştır.", "İğneyle dikmiştir.", "Müşteriye teslim etmiştir."], "A", "Sıra bildiren sözcükler dikkatle dinlenir.", "\"En son da cilayla parlattı\" denmiştir.", "Doğru cevap A'dır.",
  {"B": "Karıştırılan kavram: ilk adımdır.", "C": "Karıştırılan kavram: ikinci adımdır.", "D": "Doğru ama ilgisiz: söylenmemiştir."}, beceri="sıra bilgisini bulma", mantik="K6b sıra bilgisi", baglam=True))
O = []
O.append(M("K", "resim", R + KS.strip(),
  [("a", "Kareleri oluş sırasına göre numaralarıyla yazınız.", "2 - 3 - 4 - 1", 6),
   ("b", "Anlatıcının söylediği kaşık yapım adımlarını sırasıyla yazınız.", "Ihlamur ağacından parça kesme, bıçakla oyma, zımparalama", 6)],
  "a ve b doğru: 12 puan.", "a 6; b'de her adım 2 puan.", "Sıralama yapılamamış.", **W("V01")))
O.append(M("O", "resim", R + HB.strip(),
  [("a", "Haberdeki \"nerede\", \"ne zaman\" ve \"ne\" sorularının cevaplarını yazınız.", "Nerede: Doğu Anadolu · Ne zaman: yarın sabahtan itibaren · Ne: yoğun kar yağışı", 6),
   ("b", "Haberde sürücülere yapılan uyarıyı ve sıcaklık bilgisini yazınız.", "Zincir bulundurmaları gerekiyor · Sıfırın altında 10 derece", 6)],
  "a ve b doğru: 12 puan.", "a'da her cevap 2; b'de her bilgi 3 puan.", "Bilgiler bulunamamış.", **W("V02")))
O.append(M("O", "grafik", G1,
  [("a", "Kar kalınlığının en fazla ve en az olduğu illeri değerleriyle yazınız.", "En fazla: Erzurum (40 cm) · En az: Van (20 cm)", 6),
   ("b", "Kars ile Ağrı arasındaki farkı işlemle gösteriniz.", "35 - 30 = 5 cm", 6)],
  "a ve b doğru: 12 puan.", "a'da her bilgi 3; b 6 puan.", "Grafik okunamamış.", **W("G01")))
O.append(M("Z", "resim", R + CF.strip(),
  [("a", "Her karede Ali ve Elif'in söylediklerini yazınız.", "1: Ali \"Maça gidelim.\", Elif \"Önce kütüphaneye gidelim.\" · 2: Elif \"Geç kalıyoruz!\", Ali \"Koşalım!\" · 3: Ali \"Yetiştik!\", Elif \"Burayı çok seviyorum.\"", 5),
   ("b", "Çizgi filmin olayını \"kim, nereye, neden\" bilgilerini içeren bir cümleyle anlatınız.", "Örnek: Ali ve Elif, Elif'in isteğiyle kapanmadan yetişmek için koşarak kütüphaneye gittiler.", 6)],
  "a ve b doğru: 11 puan.", "a'da her kare yaklaşık 1,5; b 6 puan.", "Konuşmalar eşleştirilememiş.", **W("V06")))
O.append(M("Z", "metin", "Son izlediğiniz bir haber, belgesel ya da çizgi filmi düşününüz. Bu içeriğin yüzey anlamını aktaran bir yazı yazınız. Yazınızda kim, ne, nerede, ne zaman, nasıl ve neden sorularının cevaplarını açıkça veriniz; olayları oluş sırasına göre anlatınız; kendi yorumlarınızı eklemeyiniz. Yazınız en az 8 cümle olsun.",
  [], "Ölçütlerin tamamı: 53 puan.", "5N1K cevapları (her biri 4) 24; olayların doğru sırası 10; yorum eklenmemesi 6; düzenli anlatım 4; en az 8 cümle 3; yazım-noktalama 6.", "Yazı yazılmamış.",
  puan=53, beklenen="Dinlenen/izlenen içeriğin 5N1K bilgilerini doğru sırayla ve yorumsuz aktaran en az 8 cümlelik yazı.", cevap_mm=120))
bitir(6, K, MET, H, "T6_D5", "Dinlediğinin Yüzey Anlamı", S, O, kok)
