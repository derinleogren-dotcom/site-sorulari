"""6 · T.O.6.21 · Metinden hareketle söz varlığını geliştirmeye yönelik çözümleme yapabilme · Test 01 (20) + OYSS 01 (5)."""
import sys; sys.path.insert(0, "/mnt/project-files/ortaokul_turkce/_calisma/gen5")
from ortak5 import *
K = "T.O.6.21"; MET = "Metinden hareketle söz varlığını geliştirmeye yönelik çözümleme yapabilme"
H = "1. Tema Dilimizin Zenginliği · 1-6. hafta · deyim, atasözü, gerçek ve mecaz anlam"
GK = "/mnt/project-files/gorseller/turkce/6/T.O.6.21/"
ETIKETLI = {"V07": None, "V08": None, "V09": None, "V10": None, "V11": None}
TARIF = {
 "V01": "Odasında hazır valizin yanında yukarı bakan Defne; duvardaki takvimde bir gün kırmızı işaretli, duvarda uçak resmi.",
 "V02": "Parkta temizlik günü: çocuklar çöp topluyor, fidan dikiyor, bankı boyuyor, ikisi birlikte ağır bir saksı taşıyor.",
 "V03": "Gece şehir üzerinde rengârenk havai fişekler; başları yukarıda, şaşkınlıkla izleyen iki çocuk.",
 "V04": "Salonda raftan düşen seramik vazo havada; Emre son anda yakalamak için eğilmiş; anne arkada endişeyle bakıyor.",
 "V05": "Can satranç tahtasının başında düşünüyor; düşünce balonunda dönen dişliler; masada kum saati; karşısında dede bekliyor.",
 "V06": "Nine açık ve dağınık çekmecenin yanında bir şey arıyor; aradığı anahtar hemen önündeki sehpanın üstünde; Zeynep gülerek anahtarı gösteriyor.",
 "V07": "İki numaralı panel: 1. panelde damlayan musluk altında boş kova ve saat 9; 2. panelde aynı kova dolu, saat 6, akşam.",
 "V08": "İki numaralı panel: 1. panelde kısa yorganın altında ayakları dışarıda kalan, kar taneleriyle üşüyen çocuk; 2. panelde kumbarasının yanında vitrine bakan Ali; vitrinde çok paralık bisiklet ve az paralık top.",
 "V09": "İki numaralı panel: 1. panelde yazın dede ahırın önüne eski tahtaları istifliyor, Can soru işaretiyle bakıyor; 2. panelde kışın, karda, dede tahtalarla yaptığı kızağı Can'a gösteriyor.",
 "V10": "İki numaralı panel: 1. panelde akşam saat 7'de Elif tabletle oyalanıyor, ödev defteri kapalı; 2. panelde sabah 7.50'de Elif telaşla ödev yazıyor, pencereden okul servisi görünüyor.",
 "V11": "Dört numaralı panel: 1'de karda titreyen çocuk; 2'de arkadaşına soğuk davranan kız; 3'te ağır koliyi kaldıramayan Emre; 4'te sakin ve ağır başlı konuşan dede.",
 "G01": "Sütun grafik: Bir öğrencinin okuma günlüğüne günlere göre yazdığı yeni sözcük sayısı: Pazartesi 6, Salı 9, Çarşamba 4, Perşembe 12, Cuma 8.",
}
kok, SET, V, W = kur(6, K, TARIF, ETIKETLI)
bar(GK + "T6_O21_G01.png", ["Pazartesi", "Salı", "Çarşamba", "Perşembe", "Cuma"], [6, 9, 4, 12, 8], "Okuma günlüğüne yazılan yeni sözcük sayısı", 14, "Sözcük sayısı")
R = "Görseli inceleyiniz.\n\n"
G1 = "Grafikte, Defne'nin bir hafta boyunca okuduğu metinlerden okuma günlüğüne yazdığı yeni sözcüklerin günlere göre sayısı verilmiştir."
S = []
S.append(Q("K", ["görselli", "deyim", "durum"], "resim", R + "Defne yarın uçakla ilk kez tatile gidecektir.\n\n<b>Defne'nin bu andaki duygusunu en iyi anlatan deyim hangisidir?</b>",
  ["İçi içine sığmamak", "Gözü yolda kalmak", "Eli kolu bağlı kalmak", "Pireyi deve yapmak"], "A", "Deyim, durumu ve duyguyu karşılamalıdır.", "Hazır valiz ve işaretli takvim, sabırsız bir sevinci gösterir.", "Doğru cevap A'dır.",
  {"B": "Karıştırılan kavram: birini özlemle beklemektir.", "C": "Ters ilişki: çaresizliği anlatır.", "D": "Doğru ama ilgisiz: abartmayı anlatır."}, beceri="durum-deyim eşleştirme", mantik="K2 belirleme", **V("V01")))
S.append(Q("K", ["görselli", "deyim", "ipucu"], "resim", R + "Görselde çocuklar parktaki temizlik gününde gönüllü olarak çalışmaktadır.\n\n<b>Görseldeki çocukların davranışını en iyi anlatan deyim hangisidir?</b>",
  ["El ele vermek", "Kulak asmamak", "Göz yummak", "Ayak diremek"], "A", "Deyim, görseldeki ortak davranışa uymalıdır.", "Çocuklar parkı birlikte temizleyip güzelleştirmektedir; saksıyı iki kişi birlikte taşımaktadır.", "Doğru cevap A'dır.",
  {"B": "Karıştırılan kavram: söyleneni önemsememektir.", "C": "Karıştırılan kavram: görmezden gelmektir.", "D": "Ters ilişki: inat etmektir."}, beceri="görselden deyim", mantik="K4c görsel ipucu", **V("V02")))
S.append(Q("O", ["görselli", "deyim", "boşluk"], "resim", R + "\"Gökyüzü bir anda rengârenk ışıklarla dolunca Ali ile Elif'in ---- .\"\n\n<b>Bu cümlede boş bırakılan yere aşağıdakilerden hangisi getirilmelidir?</b>",
  ["ağzı açık kaldı", "ağzı kulaklarına vardı", "ağzı sıkı davrandı", "ağzına bir parmak bal çalındı"], "A", "Boşluğa durumu en iyi karşılayan deyim getirilir.", "Çocuklar başları yukarıda, şaşkınlıkla bakmaktadır.", "Doğru cevap A'dır.",
  {"B": "Karıştırılan kavram: çok sevinmektir.", "C": "Karıştırılan kavram: sır saklamaktır.", "D": "Karıştırılan kavram: boş umutla oyalanmaktır."}, beceri="deyimle boşluk doldurma", mantik="K8 boşluk", **V("V03")))
S.append(Q("O", ["görselli", "deyim", "anlam"], "resim", R + "Görselde annenin vazo düşerken yaşadığı an \"yüreği ağzına gelmek\" deyimiyle anlatılmak isteniyor.\n\n<b>Bu deyimin anlamı hangisidir?</b>",
  ["Birden çok korkmak, heyecanlanmak", "Çok sevinmek", "Çok yorulmak", "Birine kızıp küsmek"], "A", "Deyimin anlamı bağlamdan çıkarılır.", "Vazo düşmek üzeredir; an korku ve heyecan doludur.", "Doğru cevap A'dır.",
  {"B": "Ters ilişki: durum sevinç değildir.", "C": "Doğru ama ilgisiz: yorgunluk yoktur.", "D": "Karıştırılan kavram: öfke yoktur."}, beceri="deyim anlamı", mantik="K11 kavram", **V("V04")))
S.append(Q("Z", ["görselli", "deyim", "çıkarım"], "resim", R + "<b>Görseldeki hangi iki öge, Can'ın hamlesi için uzun süre \"kafa yorduğunu\" en açık biçimde gösterir?</b>",
  ["Düşünce balonundaki dişliler ve masadaki kum saati", "Duvardaki pencere ve perdeler", "Dedenin şapkası ve yeleği", "Koltuk ve saksıdaki bitki"], "A", "Deyimin anlamı görseldeki ipuçlarıyla desteklenir.", "Dişliler düşünmeyi, kum saati zamanın geçtiğini gösterir.", "Doğru cevap A'dır.",
  {"B": "Doğru ama ilgisiz: ortamı gösterir.", "C": "Doğru ama ilgisiz: karakteri tanıtır.", "D": "Doğru ama ilgisiz: eşyadır."}, beceri="deyimi destekleyen ipucu", mantik="K4b ipucu", **V("V05")))
S.append(Q("O", ["görselli", "deyim", "cümle"], "resim", R + "<b>Görseldeki durumu deyim kullanarak en doğru anlatan cümle hangisidir?</b>",
  ["Ninem anahtarı her yerde aradı, oysa anahtar burnunun dibindeydi.", "Ninem anahtarı bulunca etekleri zil çaldı.", "Ninem anahtarı bana emanet edip gözünü budaktan sakınmadı.", "Ninem anahtarı arayınca kulağına küpe oldu."], "A", "Deyim, sahnedeki duruma uygun ve doğru anlamda kullanılmalıdır.", "Anahtar ninenin hemen önündeki sehpadadır.", "Doğru cevap A'dır.",
  {"B": "Karıştırılan kavram: anahtar henüz bulunmamıştır.", "C": "Karıştırılan kavram: deyim cesareti anlatır.", "D": "Karıştırılan kavram: deyim ders almayı anlatır."}, beceri="deyimle cümle", mantik="K13 içerik üretme", **V("V06")))
S.append(Q("K", ["görselli", "atasözü", "paneller"], "resim", R + "<b>Panellerde anlatılan durum en çok hangi atasözüyle ilişkilidir?</b>",
  ["Damlaya damlaya göl olur.", "Sakla samanı, gelir zamanı.", "Ayağını yorganına göre uzat.", "Bugünün işini yarına bırakma."], "A", "Atasözü, iki panel arasındaki değişimi karşılamalıdır.", "Damlayan su, saatler sonra kovayı doldurmuştur: küçük birikimler büyük sonuç verir.", "Doğru cevap A'dır.",
  {"B": "Karıştırılan kavram: gereksiz görüleni saklamaktır.", "C": "Karıştırılan kavram: imkâna göre harcamaktır.", "D": "Karıştırılan kavram: işi ertelememektir."}, beceri="görselden atasözü", mantik="Tip3k eşleştirme", **V("V07")))
S.append(Q("Z", ["görselli", "atasözü", "öncüllü"], "resim", R + "I. 1. panel, atasözünün gerçek anlamını canlandırır.\nII. 2. panelde Ali, parasının yettiği topu seçerek atasözünün öğüdüne uyar.\nIII. Atasözü, istediğimiz her şeyi hemen almamız gerektiğini anlatır.\n\n<b>Paneller \"Ayağını yorganına göre uzat.\" atasözü için çizilmiştir. Buna göre numaralanmış yargılardan hangileri doğrudur?</b>",
  ["I ve II", "Yalnız I", "II ve III", "I, II ve III"], "A", "Atasözünün gerçek ve mecaz anlamı ayırt edilir.", "Kısa yorgan gerçek anlamı (I), paraya göre seçim mecaz anlamı (II) gösterir. III atasözüne terstir.", "Doğru olanlar I ve II'dir.",
  {"B": "Eksik adım: II de doğrudur.", "C": "Ters ilişki: III yanlıştır.", "D": "Ters ilişki: III yanlıştır."}, beceri="gerçek-mecaz atasözü", mantik="K1 öncüllü", sabit_sira=True, **V("V08")))
S.append(Q("O", ["görselli", "atasözü", "neden"], "resim", R + "<b>Dedenin yazın eski tahtaları atmayıp saklamasının nedeni panellere göre hangisidir?</b>",
  ["Gün gelip işe yarayabilecekleri için", "Ahırın önünü güzelleştirmek için", "Can'ı oyalamak için", "Tahtaları satmak için"], "A", "\"Sakla samanı, gelir zamanı.\" atasözü neden-sonuç ilişkisi kurar.", "Kışın tahtalar kızak yapmakta kullanılmıştır.", "Doğru cevap A'dır.",
  {"B": "Doğru ama ilgisiz: panellerde yoktur.", "C": "Karıştırılan kavram: Can yalnızca merak etmektedir.", "D": "Ters ilişki: tahtalar kullanılmıştır."}, beceri="atasözünde neden", mantik="K6 neden", **V("V09")))
S.append(Q("Z", ["görselli", "atasözü", "olumsuz"], "resim", R + "Paneller \"Bugünün işini yarına bırakma.\" atasözünü anlatmaktadır.\n\n<b>Panellere göre aşağıdakilerden hangisi <u>söylenemez</u>?</b>",
  ["Elif ödevini akşam bitirdiği için sabah rahattı.", "Elif akşam ödevi yerine tabletle oyalandı.", "Ertelenen ödev sabah telaşa yol açtı.", "Elif okul servisine yetişmek için acele etmektedir."], "A", "Olumsuz soruda panellerle çelişen yargı bulunur.", "Elif ödevi akşam yapmamış, sabah telaşla yazmaktadır.", "Doğru cevap A'dır.",
  {"B": "Ters ilişki: 1. panelde görülür.", "C": "Ters ilişki: 2. panelde görülür.", "D": "Ters ilişki: servis pencereden görünmektedir."}, beceri="atasözü ve görsel tutarlılık", mantik="K3 olumsuz", **V("V10")))
S.append(Q("O", ["görselli", "gerçek-mecaz", "sınıflama"], "resim", R + "Panellerde \"soğuk\" ve \"ağır\" sözcükleri gerçek ve mecaz anlamlarıyla canlandırılmıştır.\n\n<b>Hangi panellerde sözcükler mecaz anlamıyla canlandırılmıştır?</b>",
  ["2 ve 4", "1 ve 3", "1 ve 4", "2 ve 3"], "A", "Mecaz anlam, sözcüğün gerçek anlamından uzaklaşmasıdır.", "2'de soğuk davranış, 4'te ağır başlılık mecazdır; 1'de hava soğuğu, 3'te koli ağırlığı gerçektir.", "Doğru cevap A'dır.",
  {"B": "Ters ilişki: gerçek anlamlı panellerdir.", "C": "Karıştırılan kavram: 1 gerçektir.", "D": "Karıştırılan kavram: 3 gerçektir."}, beceri="gerçek-mecaz ayırma", mantik="K5 sınıflama", sabit_sira=True, **V("V11")))
S.append(Q("Z", ["görselli", "gerçek-mecaz", "cümle"], "resim", R + "<b>4. paneldeki durumu anlatmak için \"ağır\" sözcüğünü aynı anlamda kullanan cümle hangisidir?</b>",
  ["Dedem ağır başlı, sözünü tartarak konuşan biridir.", "Bu koli taşıyamayacağım kadar ağır.", "Çantamdaki kitaplar çok ağırdı.", "Ağır bir yemekten sonra uykum geldi."], "A", "Sözcüğün mecaz anlamı bağlamla belirlenir.", "4. panelde dedenin sakin ve ciddi tavrı anlatılmaktadır.", "Doğru cevap A'dır.",
  {"B": "Karıştırılan kavram: 3. paneldeki gerçek anlamdır.", "C": "Karıştırılan kavram: gerçek anlamdır.", "D": "Karıştırılan kavram: sindirimi zor anlamındadır."}, beceri="mecaz anlamı kullanma", mantik="K7 uygulama", **V("V11")))
S.append(Q("O", ["görselli", "deyim-atasözü", "ayırt etme"], "resim", R + "<b>Panellerdeki durumu anlatmak için seçilen \"Damlaya damlaya göl olur.\" sözü ile \"el ele vermek\" sözü arasındaki fark hangisidir?</b>",
  ["İlki öğüt veren bir atasözü, ikincisi bir durumu anlatan deyimdir.", "İkisi de atasözüdür.", "İlki deyim, ikincisi atasözüdür.", "İkisi de gerçek anlamlı birer cümledir."], "A", "Atasözü yargı bildirir ve öğüt verir; deyim çoğunlukla mastarla biter ve bir durumu anlatır.", "\"Damlaya damlaya göl olur.\" bir yargıdır; \"el ele vermek\" mastarlı bir kalıptır.", "Doğru cevap A'dır.",
  {"B": "Karıştırılan kavram: ikincisi deyimdir.", "C": "Ters ilişki: tersi doğrudur.", "D": "Karıştırılan kavram: ikisi de mecazlıdır."}, beceri="deyim-atasözü ayrımı", mantik="Tip2 karşılaştırma", **V("V07")))
S.append(Q("K", ["grafikli", "söz varlığı", "veri"], "grafik", G1 + "\n\n<b>Grafiğe göre Defne en çok yeni sözcüğü hangi gün yazmıştır?</b>",
  ["Perşembe", "Salı", "Cuma", "Pazartesi"], "A", "En yüksek sütun okunur.", "Perşembe 12'dir.", "Doğru cevap A'dır.",
  {"B": "Grafik okuma hatası: 9'dur.", "C": "Grafik okuma hatası: 8'dir.", "D": "Grafik okuma hatası: 6'dır."}, beceri="grafik okuma", mantik="K12 grafik", **V("G01")))
S.append(Q("O", ["grafikli", "söz varlığı", "hesap"], "grafik", G1 + "\n\n<b>Defne'nin bu hafta okuma günlüğüne yazdığı yeni sözcüklerin toplamı kaçtır?</b>",
  ["39", "35", "12", "43"], "A", "Değerler toplanır.", "6 + 9 + 4 + 12 + 8 = 39", "Doğru cevap A'dır.",
  {"B": "İşlem hatası: bir değer eksik toplanmıştır.", "C": "Karıştırılan kavram: en yüksek değerdir.", "D": "İşlem hatası: fazla toplanmıştır."}, beceri="grafik hesap", mantik="K15 hesap", **V("G01")))
S.append(Q("Z", ["metin", "bağlam", "uzun şıklı"], "metin", "Defne okuma günlüğüne şu notu yazmıştır: \"Bugün okuduğum hikâyede 'gözden düşmek' deyimini gördüm. Önce anlamını bilmiyordum. Cümlenin öncesine ve sonrasına baktım: Kahraman yalan söylediği için arkadaşları artık ona güvenmiyordu. Sonra sözlükten anlamını kontrol ettim ve deyimi kendi cümlemde kullandım.\"\n\n<b>Defne'nin bu notuna göre bilmediği bir sözün anlamını öğrenirken izlediği yol en doğru biçimde hangisinde verilmiştir?</b>",
  ["Önce bağlamdan anlam tahmini yapmış, sonra sözlükle doğrulamış ve sözü kendi cümlesinde kullanmıştır.", "Önce sözlüğe bakmış, sonra hikâyeyi okumayı bırakmış ve sözü ezberlemiştir.", "Sözün anlamını arkadaşlarına sormuş, hikâyenin geri kalanını okumamış ve deyimi unutmuştur.", "Sözü bilmediği için atlamış, hikâyenin sonunda anlamını tahmin etmiş ve hiç kontrol etmemiştir."], "A", "Söz varlığı bağlam, sözlük ve kullanma adımlarıyla gelişir.", "Defne önce cümlenin öncesine ve sonrasına bakmış, sonra sözlüğe başvurmuş, en son kendi cümlesini kurmuştur.", "Doğru cevap A'dır.",
  {"B": "Ters ilişki: sıra yanlıştır.", "C": "Doğru ama ilgisiz: metinde yoktur.", "D": "Ters ilişki: sözlükle kontrol etmiştir."}, beceri="söz varlığı stratejisi", mantik="K9 sıralama", baglam=True))
S.append(Q("O", ["metin", "bağlam", "anlam"], "metin", "\"Kahraman yalan söylediği için arkadaşlarının gözünden düştü; artık kimse onun sözüne güvenmiyordu.\"\n\n<b>Bu cümlede \"gözünden düşmek\" deyiminin anlamı bağlama göre hangisidir?</b>",
  ["Değerini ve güvenilirliğini yitirmek", "Gözüne bir şey kaçmak", "Çok uykusu gelmek", "Birini özlemek"], "A", "Deyimin anlamı cümledeki ipuçlarından çıkarılır.", "\"Artık kimse onun sözüne güvenmiyordu\" ipucudur.", "Doğru cevap A'dır.",
  {"B": "Karıştırılan kavram: gerçek anlam çağrışımıdır.", "C": "Doğru ama ilgisiz: bağlamda yoktur.", "D": "Ters ilişki: olumlu duygudur."}, beceri="bağlamdan deyim anlamı", mantik="K4 çıkarım", baglam=True))
S.append(Q("Z", ["metin", "öncüllü", "atasözü"], "metin", "I. Sakla samanı, gelir zamanı.\nII. Dili tatlı olmak\nIII. Ayağını yorganına göre uzat.\nIV. Gözü tok olmak\n\n<b>Numaralanmış sözlerden hangileri atasözüdür?</b>",
  ["I ve III", "II ve IV", "I ve II", "III ve IV"], "A", "Atasözü kalıplaşmış bir yargı ve öğüt bildirir; deyim çoğunlukla mastarla biter.", "I ve III öğüt veren yargılardır; II ve IV mastarlı deyimlerdir.", "Doğru cevap A'dır.",
  {"B": "Ters ilişki: bunlar deyimdir.", "C": "Karıştırılan kavram: II deyimdir.", "D": "Karıştırılan kavram: IV deyimdir."}, beceri="atasözü-deyim ayırma", mantik="Tip3d ayırt etme", sabit_sira=True))
S.append(Q("K", ["metin", "gerçek-mecaz", "olumsuz"], "metin", "<b>Aşağıdaki cümlelerin hangisinde \"tatlı\" sözcüğü <u>gerçek anlamıyla</u> kullanılmıştır?</b>",
  ["Annemin yaptığı irmik tatlısı çok şekerliydi.", "Öğretmenimiz bize tatlı bir dille öğüt verdi.", "Bebek, tatlı tatlı gülümsüyordu.", "Akşamüstü tatlı bir rüzgâr esiyordu."], "A", "Gerçek anlam, sözcüğün ilk ve temel anlamıdır.", "Şekerli tat, \"tatlı\"nın gerçek anlamıdır.", "Doğru cevap A'dır.",
  {"B": "Karıştırılan kavram: yumuşak, kırıcı olmayan anlamında mecazdır.", "C": "Karıştırılan kavram: sevimli anlamında mecazdır.", "D": "Karıştırılan kavram: hoş, ılık anlamında mecazdır."}, beceri="gerçek anlamı bulma", mantik="K5b gerçek anlam"))
S.append(Q("Z", ["görselli", "görüş", "değerlendirme"], "resim", R + "Öğretmen, bu görseli gösterip öğrencilerinden deyim kullanarak bir cümle kurmalarını istemiştir.\n\n<b>Aşağıdaki öğrenci cümlelerinden hangisinde deyim görsele <u>uygun olarak</u> kullanılmıştır?</b>",
  ["Defne, yarınki yolculuğu için öyle heyecanlıydı ki içi içine sığmıyordu.", "Defne, valizini kaybedince eli ayağı buz kesti.", "Defne, tatile gitmeyi hiç istemediği için burun kıvırdı.", "Defne, uçağı kaçırdığı için dövünüp saçını başını yoldu."], "A", "Deyim, görseldeki durum ve duyguyla örtüşmelidir.", "Valiz hazır, takvim işaretli; Defne sevinçli bir bekleyiş içindedir.", "Doğru cevap A'dır.",
  {"B": "Ters ilişki: valiz yanındadır.", "C": "Ters ilişki: Defne isteklidir.", "D": "Ters ilişki: uçak kaçırılmamıştır."}, beceri="deyim kullanımını değerlendirme", mantik="K13b değerlendirme", **V("V01")))
O = []
O.append(M("K", "resim", R + "Görselde parkta temizlik günü vardır: çocuklar çöp topluyor, fidan dikiyor, bankı boyuyor; ikisi ağır bir saksıyı birlikte taşıyor.",
  [("a", "Görseldeki durumu anlatan bir deyim yazınız ve anlamını açıklayınız.", "El ele vermek: Bir işi birlikte, yardımlaşarak yapmak.", 6),
   ("b", "Bu deyimi görsele uygun bir cümlede kullanınız.", "Örnek: Sınıfça el ele verip parkı tertemiz yaptık.", 6)],
  "a ve b doğru: 12 puan.", "a'da deyim 3, anlam 3; b 6 puan.", "Deyim belirlenememiş.", **W("V02")))
O.append(M("O", "resim", R + "Panellerde \"Sakla samanı, gelir zamanı.\" atasözü anlatılmaktadır: yazın dede eski tahtaları saklıyor; kışın bu tahtalarla kızak yapılıyor.",
  [("a", "Atasözünün anlamını kendi cümlelerinizle yazınız.", "Gereksiz gibi görünen bir şey bir gün işe yarayabilir; bu yüzden saklanmalıdır.", 6),
   ("b", "Atasözünü kendi yaşamınızdan bir örnekle açıklayınız.", "Örnek: Eski kutuları sakladım, taşınırken işimize yaradı.", 6)],
  "a ve b doğru: 12 puan.", "a 6; b 6 puan.", "Anlam açıklanamamış.", **W("V09")))
O.append(M("O", "grafik", G1,
  [("a", "Defne'nin en az ve en çok yeni sözcük yazdığı günleri değerleriyle yazınız.", "En az: Çarşamba (4) · En çok: Perşembe (12)", 6),
   ("b", "Defne'ye söz varlığını geliştirmesi için grafiğe dayanan bir öneri yazınız.", "Örnek: Çarşamba günleri de Perşembe kadar okuma yaparsa yeni sözcük sayısı artar.", 6)],
  "a ve b doğru: 12 puan.", "a'da her bilgi 3; b 6 puan.", "Grafik okunamamış.", **W("G01")))
O.append(M("Z", "resim", R + "Panellerde \"soğuk\" ve \"ağır\" sözcükleri canlandırılmıştır: 1'de karda titreyen çocuk, 2'de arkadaşına soğuk davranan kız, 3'te ağır koliyi kaldıramayan Emre, 4'te ağır başlı konuşan dede.",
  [("a", "\"Soğuk\" sözcüğünü önce gerçek, sonra mecaz anlamıyla birer cümlede kullanınız.", "Örnek: Bugün hava çok soğuk. / Bana neden bu kadar soğuk davranıyorsun?", 5),
   ("b", "Gerçek anlam ile mecaz anlam arasındaki farkı açıklayınız.", "Gerçek anlam sözcüğün ilk, temel anlamıdır; mecaz anlam gerçek anlamdan uzaklaşarak kazanılan anlamdır.", 6)],
  "a ve b doğru: 11 puan.", "a'da her cümle 2,5; b 6 puan.", "Ayrım yapılamamış.", **W("V11")))
O.append(M("Z", "metin", "\"Bugünün işini yarına bırakma.\" ya da \"Damlaya damlaya göl olur.\" atasözlerinden birini seçerek onu anlatan bir hikâye yazınız. Hikâyeniz en az 8 cümleden oluşsun ve giriş, gelişme, sonuç bölümleri bulunsun. Hikâyenizde en az iki deyim ve mecaz anlamlı en az bir sözcük kullanınız; bunların altını çiziniz.",
  [], "Ölçütlerin tamamı: 53 puan.", "Atasözüne uygun olay 12; giriş-gelişme-sonuç 8; iki deyimin doğru kullanımı (her biri 8) 16; mecaz anlamlı sözcük 6; en az 8 cümle 4; yazım-noktalama 7.", "Hikâye yazılmamış.",
  puan=53, beklenen="Seçilen atasözünün öğüdünü olaylarla gösteren, giriş-gelişme-sonuç düzeninde, en az iki deyim ve bir mecaz anlamlı sözcük içeren en az 8 cümlelik hikâye.", cevap_mm=130))
bitir(6, K, MET, H, "T6_O21", "Söz Varlığı: Deyim, Atasözü, Gerçek ve Mecaz Anlam", S, O, kok)
