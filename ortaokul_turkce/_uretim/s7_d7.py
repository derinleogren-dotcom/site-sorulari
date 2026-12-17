"""7 · T.D.7.7 · Derin anlama yönelik basit çıkarımlar · Test 01 (20) + OYSS 01 (5)."""
import sys; sys.path.insert(0, "/mnt/project-files/ortaokul_turkce/_calisma/gen5")
from ortak5 import *
K = "T.D.7.7"; MET = "Dinlediğinin/izlediğinin derin anlamını belirlemeye yönelik basit çıkarımlar yapabilme"
H = "1. Tema · 3-4. hafta · basit çıkarım"
ETIKETLI = {}
TARIF = {
 "V01": "Emre çamurlu ayakkabılarla içeri giriyor.", "V02": "Can servisi kaçırıyor.", "V03": "Aile deprem çantası hazırlıyor.",
 "V04": "Defne'nin yırtık resmi onarılıp çerçeveleniyor.", "V05": "Ayşe ıslak kediyi şemsiyesiyle koruyor.", "V06": "Parkta yeni dikilmiş fidanlar.",
 "G01": "Sütun grafik: parka dikilen fidan sayısı yıllara göre.",
}
kok, SET, V, W = kur(7, K, TARIF, ETIKETLI)
GK = "/mnt/project-files/gorseller/turkce/7/T.D.7.7/"
bar(GK + "T7_D7_G01.png", ["2023", "2024", "2025", "2026"], [40, 65, 90, 150], "Mahalle parkına dikilen fidan sayısı", 160, "Fidan sayısı")
R = "Görseli inceleyiniz.\n\n"
D = {k: "Görselde " + v + "\n\n" for k, v in {
"V01": "Emre kapıdan salona yeni girmiştir; ayakkabıları ve paçaları çamurludur, yerde çamurlu ayak izleri vardır. Pencereden yağmur yağdığı görülmektedir; annesi karşıdan ona bakmaktadır.",
"V02": "bir çizgi film karesi vardır: duvar saati sekizi geçmektedir; Can çantası omzunda koşmaktadır; ileride bir servis aracı egzoz dumanı bırakarak uzaklaşmaktadır.",
"V03": "bir belgesel karesi vardır: bir aile salonda deprem çantası hazırlamaktadır; masada su şişesi, el feneri, ilk yardım kutusu ve düdük vardır; baba eliyle çantayı göstermekte, Elif ona bakmaktadır.",
"V04": "iki kare vardır: 1. karede Defne telefonla konuşmaktadır, yanında üzgün yüz simgesi, elinde yırtık bir resim kâğıdı vardır. 2. karede aynı günün akşamı, yanında gülen yüz simgesi vardır; duvarda yapıştırılıp çerçevelenmiş aynı resim asılıdır.",
"V05": "yağmurlu bir akşam apartman kapısının önünde karton kutu içinde ıslak bir kedi yavrusu vardır; kutunun yanına eğilmiş Ayşe şemsiyesini kutunun üstüne tutmaktadır, kendisi yağmurda ıslanmaktadır.",
"V06": "bir röportaj videosu vardır: parkta yeni dikilmiş sıra sıra fidanlar; iki yanda Kerem ve Zeynep fidanlara bakmaktadır.",
}.items()}
ILKE = "Basit çıkarım; dinlenen/izlenen metinde açıkça söylenmeyen neden, sonuç, duygu ve amacı metindeki ipuçlarına dayanarak belirlemektir."
def q(z, kal, v, metin, kok_, o, veri, c, mantik, **k):
    return Q(z, ["görselli"] + kal, "resim", R + D[v] + metin + kok_, o, "A", ILKE, veri, "Doğru cevap A'dır.", c, beceri="çıkarım", mantik=mantik, **k, **V(v))
def gr(z, kal, metin, kok_, o, veri, c, mantik, **k):
    return Q(z, ["grafikli"] + kal, "grafik", metin + kok_, o, "A", ILKE, veri, "Doğru cevap A'dır.", c, beceri="çıkarım", mantik=mantik, **k, **V("G01"))
def t(z, kal, kok_, o, veri, c, mantik, **k):
    return Q(z, ["metin"] + kal, "metin", kok_, o, "A", ILKE, veri, "Doğru cevap A'dır.", c, beceri="çıkarım", mantik=mantik, **k)
GT = "Kerem ve Zeynep'in röportajında gösterilen grafikte, mahalle parkına yıllara göre dikilen fidan sayısı verilmiştir.\n\n"
S = []
S.append(q("K", ["neden"], "V01", "", "<b>Emre'nin ayakkabılarının çamurlu olmasının en olası nedeni hangisidir?</b>",
  ["Yağmurda ıslanmış topraklı bir yerden yürüyerek gelmesi", "Ayakkabılarını boyamış olması", "Evde bahçe işleri yapması", "Ayakkabılarının eski olması"], "Yağmur ipucu.",
  {"B": "Dayanaksız.", "C": "Yeni girmiş.", "D": "İlgisiz."}, "K1 neden çıkarımı"))
S.append(q("O", ["duygu"], "V01", "", "<b>Annenin bu sahneden sonra söylemesi en olası söz hangisidir?</b>",
  ["\"Emre, ayakkabılarını kapının önünde çıkar lütfen!\"", "\"Ne güzel, hava çok güneşli!\"", "\"Bugün ayakkabıların ne kadar temiz.\"", "\"Hadi, birlikte dışarı çıkıp kar topu oynayalım.\""], "Çamurlu iz.",
  {"B": "Yağmurlu.", "C": "Ters.", "D": "Yağmur, kar değil."}, "K2 olası tepki"))
S.append(q("K", ["sonuç"], "V02", "", "<b>Bu sahneden çıkarılabilecek en doğru sonuç hangisidir?</b>",
  ["Can geç kaldığı için servisi kaçırmıştır.", "Can servise yetişmiştir.", "Servis erken gelmiştir.", "Can okula gitmek istememektedir."], "Saat + uzaklaşan servis.",
  {"B": "Uzaklaşıyor.", "C": "Saat geç.", "D": "Koşuyor."}, "K3 sonuç çıkarımı"))
S.append(q("Z", ["öncüllü"], "V02", "I. Can servise yetişememiştir.\nII. Servis, Can gelmeden yola çıkmıştır.\nIII. Can'ın evi okula çok uzaktır.\n\n", "<b>Numaralanmış yargılardan hangileri görseldeki ipuçlarından çıkarılabilir?</b>",
  ["I ve II", "Yalnız I", "I ve III", "II ve III"], "III dayanaksız.", {"B": "II de.", "C": "III yok.", "D": "III yok."}, "K4 öncüllü çıkarım"))
S.append(q("K", ["amaç"], "V03", "", "<b>Ailenin bu çalışmayı yapma amacı hangisidir?</b>",
  ["Olası bir depreme önceden hazırlıklı olmak", "Kamp gezisine çıkmak", "Evi temizlemek", "Komşulara hediye hazırlamak"], "Deprem çantası.",
  {"B": "Bağlam deprem.", "C": "Yok.", "D": "Yok."}, "K5 amaç çıkarımı"))
S.append(q("O", ["işlev"], "V03", "", "<b>Çantadaki düdüğün konmasının en olası nedeni hangisidir?</b>",
  ["Enkaz altında kalındığında sesle yardım çağırabilmek", "Çocukların oyun oynaması için", "Çantanın ağırlığını artırmak için", "Sabah uyanmak için"], "Deprem bağlamı.",
  {"B": "Yanlış.", "C": "Saçma.", "D": "Yanlış."}, "K6 nesne işlevi"))
S.append(q("O", ["duygu değişimi"], "V04", "", "<b>Defne'nin duygusundaki değişimin en olası nedeni hangisidir?</b>",
  ["Yırtılan resminin onarılıp çerçevelenerek duvara asılması", "Telefonla konuşmayı bitirmesi", "Akşam olması", "Yeni bir resim alması"], "Aynı resim.",
  {"B": "Neden değil.", "C": "Zaman, neden değil.", "D": "Aynı resim."}, "K7 duygu değişimi nedeni"))
S.append(q("Z", ["boşluk doldurma"], "V04", "", "<b>İki kare arasında yaşanmış olması en olası olay hangisidir?</b>",
  ["Birinin Defne'ye yardım edip resmi bantla onarması", "Defne'nin resmi çöpe atması", "Defne'nin telefonunun bozulması", "Defne'nin resim yapmayı bırakması"], "Onarılmış resim.",
  {"B": "Resim duvarda.", "C": "İlgisiz.", "D": "Ters."}, "K8 ara olay"))
S.append(q("K", ["karakter"], "V05", "", "<b>Ayşe'nin davranışından onun hangi özelliği çıkarılabilir?</b>",
  ["Merhametli olduğu", "Korkak olduğu", "Dalgın olduğu", "Bencil olduğu"], "Kendisi ıslanıyor.",
  {"B": "Ters.", "C": "İpucu yok.", "D": "Ters."}, "K9 karakter çıkarımı"))
S.append(q("O", ["sonraki olay"], "V05", "", "<b>Bu sahneden sonra en olası gelişme hangisidir?</b>",
  ["Ayşe'nin kedi yavrusunu kuru ve sıcak bir yere götürmesi", "Ayşe'nin kediyi yağmurda bırakıp gitmesi", "Kedinin Ayşe'den korkup kaçması", "Ayşe'nin şemsiyesini kapatması"], "Koruyucu tutum.",
  {"B": "Tutumla çelişir.", "C": "İpucu yok.", "D": "Tutumla çelişir."}, "K10 sonraki olay"))
S.append(q("K", ["amaç"], "V06", "Röportajda Zeynep \"Bunları geçen hafta okul olarak diktik; her ay sulamaya geleceğiz.\" demektedir.\n\n", "<b>Zeynep'in sözlerinden çıkarılabilecek en doğru yargı hangisidir?</b>",
  ["Öğrenciler fidanların bakımını üstlenmiştir.", "Fidanlar okul bahçesine dikilmiştir.", "Fidanları belediye görevlileri dikmiştir.", "Fidanlar hiç sulanmayacaktır."], "Her ay sulama.",
  {"B": "Parkta.", "C": "Okul dikti.", "D": "Ters."}, "K11 sözden çıkarım"))
S.append(gr("K", ["sütun"], GT, "<b>Grafiğe göre fidan dikimi ile ilgili en doğru çıkarım hangisidir?</b>",
  ["Mahallede ağaçlandırmaya olan ilgi her yıl artmıştır.", "Fidan dikimi her yıl azalmıştır.", "2025'te hiç fidan dikilmemiştir.", "Dört yılda dikilen fidan sayısı aynıdır."], "40→150.",
  {"B": "Ters.", "C": "90.", "D": "Farklı."}, "K12 grafik eğilim"))
S.append(gr("O", ["hesaplama"], GT, "<b>En büyük artış hangi iki yıl arasında olmuştur?</b>",
  ["2025 ile 2026", "2023 ile 2024", "2024 ile 2025", "2023 ile 2026"], "60 artış.",
  {"B": "25.", "C": "25.", "D": "Ardışık değil."}, "K13 grafik artış"))
S.append(gr("Z", ["neden"], GT + "Röportajda Kerem \"2026'da okulumuz da kampanyaya katıldı.\" demektedir.\n\n" , "<b>Grafik ve Kerem'in sözü birlikte düşünüldüğünde hangi çıkarım yapılabilir?</b>",
  ["2026'daki büyük artışta okulun kampanyaya katılması etkili olmuştur.", "Okul 2023'ten beri kampanyadadır.", "Okulun katılımı fidan sayısını azaltmıştır.", "Kampanyanın fidan sayısıyla ilgisi yoktur."], "60 artış + katılım.",
  {"B": "2026'da katıldı.", "C": "Ters.", "D": "Dayanaksız."}, "K14 grafik + söz"))
S.append(t("K", ["bağlam"], "\"Dinlenen hikâye: 'Elif kapıyı açtığında herkes \"Sürpriz!\" diye bağırdı. Masada mumlu bir pasta vardı.'\"\n\n<b>Hikâyeden çıkarılabilecek en olası durum hangisidir?</b>",
  ["Elif için bir doğum günü kutlaması düzenlenmiştir.", "Elif eve geç kalmıştır.", "Elif pasta yapmayı öğrenmiştir.", "Elif'in arkadaşları ona kırgındır."], "Sürpriz + mumlu pasta.",
  {"B": "Dayanaksız.", "C": "Yok.", "D": "Ters."}, "K15 durum çıkarımı"))
S.append(t("O", ["duygu"], "\"Dinlenen hikâye: 'Ali sınav kâğıdını aldı, notuna baktı; başını öne eğdi ve kâğıdı sessizce çantasına koydu.'\"\n\n<b>Ali'nin duygusu ile ilgili en olası çıkarım hangisidir?</b>",
  ["Sonuçtan memnun olmadığı için üzgündür.", "Çok sevinçlidir.", "Öfkelidir.", "Şaşkındır ve meraklıdır."], "Beden dili.",
  {"B": "Ters.", "C": "Öfke ipucu yok.", "D": "İpucu yok."}, "K16 beden dilinden duygu"))
S.append(t("Z", ["öncüllü"], "\"Bir röportaj: 'Kırk yıldır bu köyde öğretmenlik yaptım. Emekli olduğumda öğrencilerim kapımı hiç boş bırakmadı; bayramlarda hâlâ el öpmeye geliyorlar.'\"\n\nI. Öğretmen öğrencilerinin sevgisini kazanmıştır.\nII. Öğretmen köyde uzun süre görev yapmıştır.\nIII. Öğretmen başka bir köye taşınmak istemektedir.\n\n<b>Numaralanmış yargılardan hangileri sözlerden çıkarılabilir?</b>",
  ["I ve II", "Yalnız I", "II ve III", "I, II ve III"], "III dayanaksız.", {"B": "II de.", "C": "III yok.", "D": "III yok."}, "K17 öncüllü röportaj"))
S.append(t("O", ["uzun şıklı"], "\"Dinlenen anı: 'Sabah pencereden baktığımda her yer bembeyazdı. Annem radyoyu açtı, spiker bir şeyler söyledi; ben de sevinçle kardeşimi uyandırıp kızağımızı çıkardık.'\"\n\n<b>Anıdan çıkarılabilecek en olası durum hangisidir?</b>",
  ["Kar yağışı nedeniyle okulların tatil edildiği haberinin verilmiş olması", "Radyoda kızak yarışının duyurulmuş olması", "Kardeşinin hasta olduğu için okula gitmemesi", "Annesinin radyoda müzik dinlemek istemesi"], "Kar + sevinç + kızak.",
  {"B": "İpucu yok.", "C": "İpucu yok.", "D": "Sevinçle ilgisiz."}, "K18 olay çıkarımı"))
S.append(t("K", ["mecaz"], "\"Bir programda dede: 'Torunlarım gelince evimiz yeniden <u>güneş doğmuş gibi</u> aydınlandı.'\"\n\n<b>Dedenin bu sözle anlatmak istediği hangisidir?</b>",
  ["Torunlarının gelişinin onu çok mutlu ettiği", "Evin pencerelerinin büyük olduğu", "Torunlarının sabah erken geldiği", "Evin ışıklarının yandığı"], "Mecaz.",
  {"B": "Gerçek anlam.", "C": "Gerçek anlam.", "D": "Gerçek anlam."}, "K19 mecazdan çıkarım"))
S.append(t("Z", ["ipucu"], "\"Dinlenen hikâye: 'Kemal elindeki şemsiyeyi kapattı, montunun fermuarını açtı ve güneş gözlüğünü taktı.'\"\n\n<b>Bu davranışlardan hava durumu ile ilgili hangi çıkarım yapılabilir?</b>",
  ["Yağmur dinmiş, güneş açmıştır.", "Kar yağmaya başlamıştır.", "Hava giderek soğumaktadır.", "Fırtına çıkmak üzeredir."], "Ardışık ipuçları.",
  {"B": "Ters.", "C": "Fermuar açıyor.", "D": "Gözlük."}, "K20 ipuçlarını birleştirme"))
O = []
O.append(M("K", "resim", R + D["V01"].strip(),
  [("a", "Emre'nin nereden ve nasıl geldiğine ilişkin bir çıkarım yazınız.", "Yağmurda topraklı yoldan yürüyerek", 6),
   ("b", "Çıkarımınızı destekleyen iki ipucunu yazınız.", "Çamurlu ayakkabı, iz, pencerede yağmur", 6)],
  "a ve b doğru: 12 puan.", "a 6; b 6.", "Yanıt yok.", **W("V01")))
O.append(M("O", "resim", R + D["V04"].strip(),
  [("a", "Defne'nin duygusundaki değişimi ve nedenini açıklayınız.", "Üzgünken mutlu oldu; resmi onarılıp asıldı", 6),
   ("b", "İki kare arasında yaşanmış olabilecek olayı yazınız.", "Biri resmi bantlayıp çerçeveledi", 6)],
  "a ve b doğru: 12 puan.", "a 6; b 6.", "Yanıt yok.", **W("V04")))
O.append(M("O", "resim", R + D["V05"].strip(),
  [("a", "Ayşe'nin kişiliğiyle ilgili iki çıkarım yazınız.", "Merhametli, fedakâr", 6),
   ("b", "Sahnenin devamında ne olabileceğini ipucuna dayanarak yazınız.", "Kediyi eve götürür", 6)],
  "a ve b doğru: 12 puan.", "a 6; b 6.", "Yanıt yok.", **W("V05")))
O.append(M("Z", "grafik", GT + "Değerler: 2023'te 40, 2024'te 65, 2025'te 90, 2026'da 150.",
  [("a", "Dört yılda toplam kaç fidan dikilmiştir?", "345", 5),
   ("b", "Grafikten mahalle halkı hakkında bir çıkarım yazıp gerekçelendiriniz.", "Doğaya duyarlılık artmıştır; fidan sayısı her yıl artmıştır", 6)],
  "a ve b doğru: 11 puan.", "a 5; b 6.", "Grafik okunamamış.", **W("G01")))
O.append(M("Z", "metin", "Aşağıdaki hikâyenin dinlendiğini düşününüz:\n\"Burak, maç bitince sahanın kenarına oturdu. Formasının numarası çamura bulanmıştı. Takım arkadaşları birbirine sarılıp sevinirken o, gözlerini penaltı noktasından ayıramıyordu. Antrenörü yanına gelip omzuna dokundu ve 'Bir sonraki maçta da sen atacaksın.' dedi. Burak'ın yüzünde hafif bir gülümseme belirdi.\"\nBu hikâyeye ilişkin çıkarımlarınızı açıklayan bir yazı yazınız. Yazınızda maçta ne olduğu, Burak'ın duyguları ve bu duyguların değişimi, antrenörün sözünün amacı hakkında çıkarımlarınızı hikâyedeki ipuçlarına dayandırınız.",
  [], "Ölçütlerin tamamı: 53 puan.", "Maç olayı çıkarımı (12); Burak'ın duyguları (12); duygu değişimi (10); antrenörün amacı (10); ipuçlarına dayandırma ve yazım (9).", "Yazı yok.",
  puan=53, beklenen="Burak'ın penaltı kaçırdığını, takımın yine kazandığını, üzüntüsünün antrenörün güven veren sözüyle hafiflediğini ipuçlarıyla açıklayan yazı.", cevap_mm=140))
bitir(7, K, MET, H, "T7_D7", "Basit Çıkarım", S, O, kok)
