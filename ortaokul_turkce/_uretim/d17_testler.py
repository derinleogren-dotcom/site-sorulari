"""T.D.5.17 · Dinlediğinden/izlediğinden hareketle söz varlığını geliştirmeye yönelik çözümleme yapabilme · Test 01 (20) + OYSS 01 (5)."""
import sys; sys.path.insert(0, "/mnt/project-files/ortaokul_turkce/_calisma/gen5")
from ortak5 import *
K = "T.D.5.17"; MET = "Dinlediğinden/izlediğinden hareketle söz varlığını geliştirmeye yönelik çözümleme yapabilme"
H = "2. Tema Atatürk'ü Tanımak · 7-8. hafta · dinlediğinden söz varlığını geliştirme"
GK = "/mnt/project-files/gorseller/turkce/5/T.D.5.17/"
ETIKETLI = {}
TARIF = {
 "V01": "Akşam caddede bayraklı evler; ellerinde fenerlerle yürüyen çocuklar ve öğretmen; gökte havai fişek.",
 "V02": "Tablette karlı köy, kar yağıyor; Ali ile Defne kartopu oynuyor; kardan adam.",
 "V03": "Sahil: martılar, kumdan kale yapan Elif, güneş şemsiyesi, deniz kabukları, uzakta yelkenli.",
 "V04": "Spor salonunda voleybol filesi, havadaki top, oyuncular; duvarda renkli süsler.",
 "V05": "Şehirde cadde: otobüs, korna çalan kamyon, trafik ışığı; arkada binalar.",
 "G01": "Sütun grafik: 5-D sınıfının dört dinleme metninden öğrendiği yeni sözcük sayısı: bayram 6, kış 8, deniz 5, spor 9.",
}
kok, SET, V, W = kur(5, K, TARIF, ETIKETLI)
bar(GK + "T5_D17_G01.png", ["Bayram", "Kış", "Deniz", "Spor"], [6, 8, 5, 9], "Dinleme metinlerinden öğrenilen yeni sözcük sayısı", 11, "Sözcük sayısı")
R = "Resmi inceleyiniz.\n\n"
def D(m): return R + "Resimdeki karenin bulunduğu videoda şu sözler dinlenmektedir:\n\n\"" + m + "\"\n\n"
T1 = "Cumhuriyet Bayramı akşamı bütün şehir bayraklarla donatılmıştı. Çocuklar ellerinde fenerlerle coşkuyla yürüdü. Gökyüzünde rengârenk havai fişekler patladı; herkesin yüzü gülüyordu."
T2 = "Kar lapa lapa yağıyordu. Ali ile Defne karları avuç avuç toplayıp kartopu oynadı. Sonra bahçeye kocaman bir kardan adam yaptılar."
T3 = "Deniz kıyısında martılar çığlık çığlığa uçuşuyordu. Elif, sıcak kumların üstünde kumdan bir kale yaptı. Uzakta bembeyaz bir yelkenli süzülüyordu."
T4 = "Final maçında iki takım da büyük bir azimle oynadı. Seyirciler takımlarını alkışlarla destekledi. Son sayıyı alan takım galibiyeti kazandı."
T5 = "Şehrin ana caddesi sabahları çok kalabalık oluyor. Otobüsler, kamyonlar ve arabalar ağır ağır ilerliyor. Kornaların gürültüsü kulakları tırmalıyor."
G1 = "5-D sınıfı dört farklı temada dinleme metni dinledi ve her metinden öğrendiği yeni sözcükleri sınıf sözlüğüne yazdı. Grafik, her metinden öğrenilen yeni sözcük sayısını göstermektedir."
S = []
S.append(Q("K", ["görselli", "metin", "çağrışım"], "resim", D(T1) + "<b>Dinlenen metinde \"bayram\" kavramını çağrıştıran sözcükler aşağıdakilerin hangisinde birlikte verilmiştir?</b>",
  ["bayrak, fener, havai fişek, coşku", "akşam, şehir, el, yüz", "gökyüzü, bütün, herkes, patlamak", "çocuk, yürümek, gülmek, donatmak"], "A", "Çağrışım, bir kavramın akla getirdiği sözcüklerdir.", "Bayrak, fener alayı, havai fişek ve coşku bayramla ilişkilidir.", "Doğru cevap A'dır.",
  {"B": "Doğru ama ilgisiz: bayrama özgü değildir.", "C": "Doğru ama ilgisiz: bayrama özgü değildir.", "D": "Doğru ama ilgisiz: bayrama özgü değildir."}, beceri="çağrışım", mantik="K2 belirleme", **V("V01")))
S.append(Q("O", ["görselli", "metin", "eş anlam"], "resim", D(T1) + "<b>Metindeki \"coşku\" sözcüğünün yerine anlamı bozulmadan hangisi getirilebilir?</b>",
  ["Heyecan", "Korku", "Sessizlik", "Yorgunluk"], "A", "Eş anlamlı sözcük, cümlede yerine konulduğunda anlamı bozmaz.", "Coşku, büyük sevinç ve heyecandır; \"heyecanla yürüdü\" anlamı korur.", "Doğru cevap A'dır.",
  {"B": "Ters ilişki: olumsuz duygudur.", "C": "Ters ilişki: karşıt durumdur.", "D": "Ters ilişki: karşıt durumdur."}, beceri="eş anlam", mantik="K8 eş anlam", **V("V01")))
S.append(Q("K", ["görselli", "metin", "ikileme"], "resim", D(T2) + "<b>Metindeki \"lapa lapa\" ikilemesi karın nasıl yağdığını anlatmaktadır?</b>",
  ["İri taneler hâlinde ve yoğun", "Çok az ve seyrek", "Yağmurla karışık", "Rüzgârsız ve durgun"], "A", "İkilemeler anlatımı güçlendirir; anlamı bağlam ve görüntüyle bulunur.", "Karede yoğun kar yağışı vardır; \"lapa lapa\" iri ve bol taneyi anlatır.", "Doğru cevap A'dır.",
  {"B": "Ters ilişki: yoğun yağış vardır.", "C": "Doğru ama ilgisiz: yağmur yoktur.", "D": "Doğru ama ilgisiz: anlatılan rüzgâr değildir."}, beceri="ikileme anlamı", mantik="K9 ikileme", **V("V02")))
S.append(Q("O", ["görselli", "metin", "tür bulma"], "resim", D(T2) + "<b>Metinde \"lapa lapa\" dışında kullanılan ikileme hangisidir?</b>",
  ["avuç avuç", "kartopu", "kardan adam", "kocaman"], "A", "İkileme, aynı ya da yakın anlamlı sözcüklerin yan yana tekrarıdır.", "\"Avuç avuç\" sözcüğün tekrarıyla oluşmuştur.", "Doğru cevap A'dır.",
  {"B": "Karıştırılan kavram: birleşik sözcüktür.", "C": "Karıştırılan kavram: sözcük grubudur.", "D": "Karıştırılan kavram: tek sözcüktür."}, beceri="ikileme bulma", mantik="K11 tür bulma", **V("V02")))
S.append(Q("K", ["görselli", "metin", "pekiştirme"], "resim", D(T3) + "<b>Metindeki \"bembeyaz\" sözcüğünün anlamı hangisidir?</b>",
  ["Çok beyaz, tertemiz beyaz", "Biraz beyaz, kirli beyaz", "Beyazla mavi karışık", "Beyaz olmayan"], "A", "Pekiştirmeli sözcükler anlamı kuvvetlendirir.", "\"Bem-\" eki, beyaz sözcüğünün anlamını güçlendirmiştir.", "Doğru cevap A'dır.",
  {"B": "Ters ilişki: anlam güçlenmiştir.", "C": "Doğru ama ilgisiz: renk karışımı yoktur.", "D": "Ters ilişki: beyazdır."}, beceri="pekiştirme", mantik="K5 özellik", **V("V03")))
S.append(Q("O", ["görselli", "metin", "tema sözcükleri"], "resim", D(T3) + "<b>Bu metinden \"deniz kıyısı\" temasına ait sözcük dağarcığına eklenebilecek sözcükler hangileridir?</b>",
  ["martı, kum, kale, yelkenli", "uzak, sıcak, süzülmek, üst", "Elif, çığlık, yapmak, bir", "uçuşmak, beyaz, kenar, deniz feneri"], "A", "Tema sözcükleri, konuyla doğrudan ilişkili adlardır.", "Martı, kum, kumdan kale ve yelkenli kıyı ortamına özgüdür.", "Doğru cevap A'dır.",
  {"B": "Doğru ama ilgisiz: temaya özgü değildir.", "C": "Doğru ama ilgisiz: temaya özgü değildir.", "D": "Eksik adım: deniz feneri metinde geçmez."}, beceri="tema sözcükleri", mantik="K4b çağrışım grubu", **V("V03")))
S.append(Q("K", ["görselli", "metin", "zıt anlam"], "resim", D(T4) + "<b>Metindeki \"galibiyet\" sözcüğünün zıt anlamlısı hangisidir?</b>",
  ["Yenilgi", "Zafer", "Başarı", "Kazanç"], "A", "Zıt anlamlı sözcükler karşıt anlam taşır.", "Galibiyet kazanmak, yenilgi kaybetmektir.", "Doğru cevap A'dır.",
  {"B": "Karıştırılan kavram: eş anlamlıdır.", "C": "Karıştırılan kavram: yakın anlamlıdır.", "D": "Karıştırılan kavram: yakın anlamlıdır."}, beceri="zıt anlam", mantik="K7 zıt anlam", **V("V04")))
S.append(Q("O", ["görselli", "metin", "bağlamdan anlam"], "resim", D(T4) + "<b>Metindeki \"azim\" sözcüğünün anlamı hangisidir?</b>",
  ["Bir işi başarmak için gösterilen kararlılık", "Oyun sırasında duyulan korku", "Maç bittikten sonraki yorgunluk", "Seyircilerin sessizliği"], "A", "Sözcüğün anlamı, kullanıldığı bağlamdan çıkarılır.", "İki takım final maçında \"büyük bir azimle\" oynamış, yani kararlılıkla.", "Doğru cevap A'dır.",
  {"B": "Ters ilişki: olumlu bir tutumdur.", "C": "Doğru ama ilgisiz: maç sırasındadır.", "D": "Ters ilişki: seyirciler alkışlamıştır."}, beceri="bağlamdan anlam", mantik="K4 bağlam", **V("V04")))
S.append(Q("K", ["görselli", "metin", "ikileme"], "resim", D(T5) + "<b>Metindeki \"ağır ağır\" ikilemesinin anlamı hangisidir?</b>",
  ["Yavaş yavaş", "Hızlı hızlı", "Yüklü yüklü", "Sessiz sessiz"], "A", "İkilemenin anlamı bağlamla belirlenir.", "Kalabalık caddede araçlar yavaş ilerliyor.", "Doğru cevap A'dır.",
  {"B": "Ters ilişki: kalabalıkta hızlı gidilmez.", "C": "Karıştırılan kavram: ağırlık anlamı değildir.", "D": "Ters ilişki: kornalar gürültülüdür."}, beceri="ikileme anlamı", mantik="K9b ikileme anlamı", **V("V05")))
S.append(Q("O", ["görselli", "metin", "deyim"], "resim", D(T5) + "<b>Metindeki \"kulakları tırmalamak\" deyimi hangi anlamda kullanılmıştır?</b>",
  ["Sesin çok rahatsız edici olması", "Kulakların kaşınması", "Sesin hoşa gitmesi", "Sesin hiç duyulmaması"], "A", "Deyimler gerçek anlamlarından farklı bir anlamda kullanılır.", "Korna gürültüsü insanı rahatsız ediyor; karede kamyondan çıkan ses dalgaları var.", "Doğru cevap A'dır.",
  {"B": "Karıştırılan kavram: gerçek anlamdır.", "C": "Ters ilişki: rahatsızlık vardır.", "D": "Ters ilişki: ses yüksektir."}, beceri="deyim anlamı", mantik="K10 deyim", **V("V05")))
S.append(Q("K", ["görselli", "metin", "olumsuz"], "resim", D(T5) + "<b>Aşağıdaki sözcüklerden hangisi \"şehir trafiği\" kavramını <u>çağrıştırmaz</u>?</b>",
  ["Martı", "Korna", "Trafik ışığı", "Otobüs"], "A", "Çağrışım, kavramla ilişkili sözcüklerdir.", "Martı deniz kıyısını çağrıştırır.", "Doğru cevap A'dır.",
  {"B": "Ters ilişki: trafiği çağrıştırır.", "C": "Ters ilişki: trafiği çağrıştırır.", "D": "Ters ilişki: trafiği çağrıştırır."}, beceri="çağrışım dışı", mantik="K3 olumsuz", **V("V05")))
S.append(Q("Z", ["görselli", "metin", "eşleştirme"], "resim", R + "Resim, kış temalı bir videonun karesidir. Sınıf, dinledikleri metinlerdeki sözcükleri temalara ayırıyor.\n\nI. kartopu, kardan adam\nII. fener, havai fişek\nIII. yelkenli, martı\n\n<b>Sözcük grupları ile temaların doğru eşleştirilmesi hangisidir?</b>",
  ["I: kış · II: bayram · III: deniz kıyısı", "I: bayram · II: kış · III: deniz kıyısı", "I: kış · II: deniz kıyısı · III: bayram", "I: deniz kıyısı · II: bayram · III: kış"], "A", "Sözcükler çağrıştırdıkları temaya göre gruplandırılır.", "Kartopu-kardan adam kış; fener-havai fişek bayram; yelkenli-martı deniz kıyısı.", "Doğru cevap A'dır.",
  {"B": "Karıştırılan kavram: I ile II karışmıştır.", "C": "Karıştırılan kavram: II ile III karışmıştır.", "D": "Karıştırılan kavram: I ile III karışmıştır."}, beceri="tema-sözcük eşleştirme", mantik="Tip3k eşleştirme", sabit_sira=True, **V("V02")))
S.append(Q("K", ["grafikli", "metin", "veri"], "grafik", G1 + "\n\n<b>Grafiğe göre en çok yeni sözcük hangi temadaki metinden öğrenilmiştir?</b>",
  ["Spor", "Bayram", "Kış", "Deniz"], "A", "En yüksek sütun en çok sözcüğü gösterir.", "Spor 9 ile en yüksektir.", "Doğru cevap A'dır.",
  {"B": "Grafik okuma hatası: 6'dır.", "C": "Grafik okuma hatası: 8'dir.", "D": "Grafik okuma hatası: en azdır."}, beceri="grafik okuma", mantik="K12 grafik", **V("G01")))
S.append(Q("O", ["grafikli", "metin", "hesap"], "grafik", G1 + "\n\n<b>Sınıf sözlüğüne dört metinden toplam kaç yeni sözcük eklenmiştir?</b>",
  ["28", "23", "26", "30"], "A", "Tüm sütunların değerleri toplanır.", "6 + 8 + 5 + 9 = 28", "Doğru cevap A'dır.",
  {"B": "Eksik adım: spor eklenmemiştir.", "C": "Eksik adım: işlem hatası.", "D": "Eksik adım: işlem hatası."}, beceri="grafik hesap", mantik="K15 hesap", **V("G01")))
S.append(Q("Z", ["grafikli", "metin", "öncüllü"], "grafik", G1 + "\n\nI. Kış metninden öğrenilen sözcük sayısı, deniz metninden öğrenilenden 3 fazladır.\nII. Bayram ve deniz metinlerinden öğrenilenlerin toplamı, spor metninden öğrenilenden fazladır.\nIII. Her metinden en az 6 yeni sözcük öğrenilmiştir.\n\n<b>Hangileri grafikle desteklenir?</b>",
  ["I ve II", "Yalnız I", "II ve III", "I, II ve III"], "A", "Yargılar grafik değerleriyle sınanır.", "8 − 5 = 3 (I doğru). 6 + 5 = 11 > 9 (II doğru). Denizden 5 sözcük öğrenilmiştir (III yanlış).", "Doğru olanlar I ve II'dir.",
  {"B": "Eksik adım: II de doğrudur.", "C": "Aşırı genelleme: III yanlıştır.", "D": "Aşırı genelleme: III yanlıştır."}, beceri="grafik yorumu", mantik="K1 öncüllü", sabit_sira=True, **V("G01")))
S.append(Q("Z", ["metin", "bağlam", "uzun şıklı"], "metin", "Selin, dinlediği bir radyo programında \"vatan\", \"bağımsızlık\" ve \"fedakârlık\" sözcüklerini duydu. \"Fedakârlık\" sözcüğünün anlamını bilmiyordu.\n\n<b>Selin'in söz varlığını geliştirmek için yapabileceği en etkili çalışma hangisidir?</b>",
  ["Sözcüğün anlamını cümleden tahmin edip sözlükten doğrulamak, sözlük defterine anlamını, eş anlamlısını ve bir örnek cümleyi yazmak, sonra sözcüğü konuşmalarında kullanmak", "Sözcüğü bir kez duyduğu için bir daha üzerinde durmamak", "Sözcüğü yalnızca deftere yazıp anlamına hiç bakmamak", "Anlamını bilmediği sözcükleri duyunca programı kapatmak"], "A", "Söz varlığı; anlamı öğrenme, kaydetme ve kullanma ile gelişir.", "A, tahmin, doğrulama, kaydetme ve kullanma adımlarının hepsini içerir.", "Doğru cevap A'dır.",
  {"B": "Ters ilişki: sözcük öğrenilmez.", "C": "Eksik adım: anlam öğrenilmez.", "D": "Ters ilişki: dinleme yarıda kalır."}, beceri="söz varlığı stratejisi", mantik="K5b gerekçe"))
S.append(Q("O", ["metin", "olumsuz", "yanlış ilişki"], "metin", "Dört öğrenci, dinledikleri metinlerdeki sözcükler arasındaki anlam ilişkilerini şöyle belirledi:\n\nEge: \"coşku\" ile \"heyecan\" eş anlamlıdır.\nNil: \"galibiyet\" ile \"yenilgi\" zıt anlamlıdır.\nBerk: \"kalabalık\" ile \"tenha\" eş anlamlıdır.\nAda: \"azim\" ile \"kararlılık\" eş anlamlıdır.\n\n<b>Hangi öğrencinin belirlemesi <u>yanlıştır</u>?</b>",
  ["Berk", "Ege", "Nil", "Ada"], "A", "Eş anlamlılar aynı, zıt anlamlılar karşıt anlam taşır.", "\"Kalabalık\" ile \"tenha\" zıt anlamlıdır.", "Doğru cevap A'dır.",
  {"B": "Ters ilişki: doğrudur.", "C": "Ters ilişki: doğrudur.", "D": "Ters ilişki: doğrudur."}, beceri="anlam ilişkisi", mantik="K3b yanlış seçim", baglam=False))
S.append(Q("O", ["metin", "sıralama", "süreç"], "metin", "Kaan, dinlediği bir belgeselde yeni bir sözcük öğrenirken şu adımları izleyecek; adımlar karışık verilmiştir:\n1. Sözcüğü kendi kurduğu bir cümlede kullanır.\n2. Bilmediği sözcüğü fark eder.\n3. Tahminini sözlükten doğrular.\n4. Sözcüğün anlamını geçtiği cümleden tahmin eder.\n\n<b>Doğru sıralama hangisidir?</b>",
  ["2 - 4 - 3 - 1", "4 - 2 - 3 - 1", "2 - 3 - 4 - 1", "2 - 4 - 1 - 3"], "A", "Fark etme, tahmin, doğrulama ve kullanma sırası izlenir.", "Fark et (2), tahmin et (4), doğrula (3), kullan (1).", "Doğru cevap A'dır.",
  {"B": "Eksik adım: önce sözcük fark edilir.", "C": "Eksik adım: doğrulama tahminden sonradır.", "D": "Ters ilişki: kullanmadan önce doğrulanır."}, beceri="sözcük öğrenme süreci", mantik="K14 sıralama", baglam=False))
S.append(Q("K", ["metin", "düzeltme", "yanlış düşünce"], "metin", "Deniz şöyle diyor: \"Dinlediğim bir metinde yeni bir sözcüğün anlamını öğrendim; artık onu kullanmama gerek yok.\"\n\n<b>Deniz'in düşüncesi hangi biçimde düzeltilirse doğru olur?</b>",
  ["\"Öğrendiğim yeni sözcüğü konuşmalarımda ve yazılarımda kullanırsam kalıcı olur.\"", "\"Öğrendiğim sözcüğü unutmak doğaldır, bir şey yapmama gerek yok.\"", "\"Yeni sözcükleri yalnızca sınavlarda kullanırım.\"", "\"Yeni sözcük öğrenmek gereksizdir.\""], "A", "Söz varlığı, öğrenilen sözcüklerin kullanılmasıyla gelişir.", "Kullanılan sözcük akılda kalır ve anlatımı zenginleştirir.", "Doğru cevap A'dır.",
  {"B": "Ters ilişki: gelişimi durdurur.", "C": "Eksik adım: kullanım sınırlıdır.", "D": "Ters ilişki: söz varlığı gelişmez."}, beceri="sözcüğü kullanma", mantik="Tip3d düzeltme", baglam=False))
S.append(Q("O", ["metin", "öncüllü", "kural"], "metin", "I. İkilemeler anlatımı güçlendirir.\nII. Eş anlamlı sözcükler aynı ya da çok yakın anlam taşır.\nIII. Zıt anlamlı sözcükler aynı anlamı taşır.\n\n<b>Hangileri doğrudur?</b>",
  ["I ve II", "Yalnız I", "I ve III", "II ve III"], "A", "Sözcükler arasındaki anlam ilişkileri bilinmelidir.", "I ve II doğrudur; zıt anlamlılar karşıt anlam taşır (III yanlış).", "Doğru olanlar I ve II'dir.",
  {"B": "Eksik adım: II de doğrudur.", "C": "Karıştırılan kavram: III yanlıştır.", "D": "Karıştırılan kavram: III yanlıştır."}, beceri="anlam ilişkileri", mantik="K1b öncüllü", sabit_sira=True, baglam=False))

O = []
O.append(M("K", "resim", D(T2),
  [("a", "Metindeki iki ikilemeyi ve anlamlarını yazınız.", "lapa lapa: iri ve yoğun taneler hâlinde · avuç avuç: avuçlar dolusu, bol bol", 6),
   ("b", "\"Kış\" temasıyla ilgili metinde geçen üç sözcüğü ve sizin ekleyeceğiniz bir sözcüğü yazınız.", "kar, kartopu, kardan adam · Ek: kızak, atkı, buz (uygun herhangi biri)", 6)],
  "a ve b doğru: 12 puan.", "a'da her ikileme 3; b'de üç sözcük 3, ek sözcük 3 puan.", "Sözcükler belirlenememiş.", **W("V02")))
O.append(M("O", "resim", D(T4),
  [("a", "\"Galibiyet\" sözcüğünün eş ve zıt anlamlısını yazınız.", "Eş: zafer · Zıt: yenilgi (mağlubiyet)", 6),
   ("b", "\"Azim\" sözcüğünü kendi kurduğunuz bir cümlede kullanınız.", "Örnek: Azimle çalışan Ece, sonunda hedefine ulaştı.", 6)],
  "a ve b doğru: 12 puan.", "a'da her sözcük 3; b'de anlama uygun cümle 6 puan.", "Anlam ilişkileri kurulamamış.", **W("V04")))
O.append(M("O", "grafik", G1,
  [("a", "En çok ve en az yeni sözcük öğrenilen metni sayılarıyla yazınız.", "En çok: spor (9) · En az: deniz (5)", 6),
   ("b", "Sınıf sözlüğüne yazılan sözcüklerin unutulmaması için iki öneri yazınız.", "Sözcükleri konuşma ve yazılarda kullanmak; her gün birkaç sözcüğü tekrar etmek; sözcüklerle cümle kurmak (herhangi ikisi)", 6)],
  "a ve b doğru: 12 puan.", "a'da her bilgi 3; b'de her öneri 3 puan.", "Grafik okunamamış.", **W("G01")))
O.append(M("Z", "resim", D(T5),
  [("a", "Metindeki ikilemeyi ve deyimi bulup anlamlarını yazınız.", "ağır ağır: yavaş yavaş · kulakları tırmalamak: çok rahatsız etmek", 5),
   ("b", "\"Kalabalık\" sözcüğünün zıt anlamlısıyla bir cümle yazınız.", "Örnek: Sabahın erken saatinde cadde tenhaydı.", 6)],
  "a ve b doğru: 11 puan.", "a 5; b'de zıt anlamlı 3, cümle 3 puan.", "Sözcükler belirlenememiş.", **W("V05")))
O.append(M("Z", "metin", "Dinlediğiniz ya da izlediğiniz bir bayram kutlamasını, bir maçı veya bir doğa belgeselini düşününüz. Bu içerikten öğrendiğiniz sözcükleri kullanarak en az 8 cümlelik bir yazı yazınız. Yazınızda konuyla ilgili en az beş tema sözcüğü, en az bir ikileme, bir eş anlamlı sözcük çifti ve bir zıt anlamlı sözcük çifti kullanınız; bunların altını çiziniz. Yazınıza bir başlık koyunuz.",
  [], "Ölçütlerin tamamı: 53 puan.", "Başlık 3; beş tema sözcüğü 15; ikileme 6; eş anlamlı çift 6; zıt anlamlı çift 6; sözcüklerin anlamına uygun kullanımı 9; en az 8 cümle 4; yazım-noktalama 4.", "Yazı yazılmamış.",
  puan=53, beklenen="Seçtiği içerikle ilgili en az beş tema sözcüğünü, bir ikilemeyi, bir eş anlamlı ve bir zıt anlamlı sözcük çiftini anlamlarına uygun kullanıp altlarını çizen, başlıklı, en az 8 cümlelik yazı.", cevap_mm=130))

bitir(5, K, MET, H, "T5_D17", "Dinlediğinden Söz Varlığını Geliştirme", S, O, kok)
