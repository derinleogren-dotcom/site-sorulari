"""T.O.5.11 · Metindeki unsurları sınıflandırabilme · Test 01 (20) + OYSS 01 (5).
a) ölçüte karar verir b) metni ölçüte göre inceler c) gruplandırır ç) grupları adlandırır."""
from ortak5 import *
K = "T.O.5.11"; MET = "Metindeki unsurları sınıflandırabilme"
H = "1. Tema Oyun Dünyası · 1-6. hafta · metindeki unsurları sınıflandırma"
GK = "/mnt/project-files/gorseller/turkce/5/T.O.5.11/"
ETIKETLI = {v: None for v in ["V01", "V02", "V03", "V04", "V05", "V06", "V07", "V08", "V11"]}
TARIF = {
 "V01": "Sekiz kart: otobüs, uçak, yük gemisi, tren, bisiklet, kamyon, buharlı gemi, roket.",
 "V02": "Sekiz kart: inek, koyun, tavuk, kedi, ceylan, kurt, leylek, serçe.",
 "V03": "On iki kart: elma, armut, muz, ekmek, süt, salata, pizza, dondurma, çikolata, sandviç, cips ve kutu içecek, meyve suyu.",
 "V04": "Sekiz kart: cetvel, termometre, dijital baskül, kronometre, eşit kollu terazi, duvar saati, dereceli silindir, açıölçer.",
 "V05": "Sekiz kart: Dünya, Mars, Ay, Güneş, yapay uydu, uzay istasyonu, roket, gök taşı.",
 "V06": "Sekiz kart: hastane, okul, cami, itfaiye binası, kütüphane, muhtarlık, apartman, müstakil ev.",
 "V07": "Sekiz kart: gitar, davul ve zurna, boya paleti, şövale, ebru, hat kalemi ve hokka, çini tabak, kilim tezgâhı.",
 "V08": "Sekiz kart: doktor, itfaiyeci, çiftçi, esnaf, belediye çalışanı, bilim insanı, astronot, öğretmen.",
 "V09": "Mutfakta Ali; masada süt, ekmek, konserve, muz; tezgâhta dolu meyve sepeti ve market ürünleriyle alışveriş sepeti.",
 "V10": "Okul bahçesi: mavi (kâğıt simgeli), sarı (metal kutu simgeli), yeşil (şişe simgeli) geri dönüşüm kutuları; yerde gazete, koli, konserve kutusu, su matarası; Elif elinde gazeteyle.",
 "V11": "Sekiz kart: sözlük, atlas, ansiklopedi, çizgi roman, yemek kitabı, şiir kitabı (kalpli kapak), masal kitabı (şatolu kapak), e-kitap okuyucu.",
 "V12": "Venn şeması: sol daire kedi ve inek; kesişimde leylek ve serçe; sağ dairede uçak, uçurtma, balonlar.",
 "G01": "Sütun grafik: 5-C sınıfının oyun kütüphanesindeki oyunlar: kutu oyunu 9, kart oyunu 6, zekâ oyunu 7, bahçe oyunu 4.",
}
kok, SET, V, W = kur(5, K, TARIF, ETIKETLI)
bar(GK + "T5_O11_G01.png", ["Kutu oyunu", "Kart oyunu", "Zekâ oyunu", "Bahçe oyunu"], [9, 6, 7, 4], "Sınıf oyun kütüphanesindeki oyunlar", 11, "Oyun sayısı")

G1 = "5-C sınıfı, sınıf kütüphanesindeki oyunları türlerine göre sınıflandırıp saydı. Sonuçlar grafikte verilmiştir."
R = "Resimdeki kartları inceleyiniz.\n\n"
S = []
S.append(Q("K", ["görselli", "metin", "ölçüt"], "resim", R + "Ece kartları \"kara taşıtları, hava taşıtları, deniz taşıtları\" diye üç gruba ayırdı.\n\n<b>Ece'nin kullandığı sınıflandırma ölçütü aşağıdakilerden hangisidir?</b>",
  ["Taşıtın kullanıldığı yer", "Taşıtın rengi", "Taşıtın büyüklüğü", "Taşıtın yolcu sayısı"], "A", "Gruplara verilen ad, kullanılan ölçütü gösterir.", "Kara, hava ve deniz, taşıtın kullanıldığı yeri bildirir.", "Ölçüt A'dır.",
  {"B": "Doğru ama ilgisiz: grup adları renk bildirmez.", "C": "Doğru ama ilgisiz: büyüklük ölçütü kullanılmamıştır.", "D": "Doğru ama ilgisiz: grup adları yolcu sayısıyla ilgili değildir."}, beceri="ölçüt belirleme", mantik="K2 ölçüt", **V("V01")))
S.append(Q("O", ["görselli", "metin", "gruplama"], "resim", R + "<b>Kartlar \"kullanıldığı yer\" ölçütüne göre gruplandırıldığında deniz taşıtları grubunda kaç kart bulunur?</b>",
  ["2", "3", "4", "1"], "A", "Ölçüte uyan bütün unsurlar sayılır.", "Deniz taşıtları yük gemisi ve buharlı gemidir: 2 kart.", "Doğru cevap 2'dir.",
  {"B": "Karıştırılan kavram: bir kara ya da hava taşıtı eklenmiştir.", "C": "Karıştırılan kavram: başka bir grubun sayısıdır.", "D": "Eksik adım: buharlı gemi atlanmıştır."}, beceri="gruplama", mantik="K15 sayma", **V("V01")))
S.append(Q("K", ["görselli", "metin", "olumsuz"], "resim", R + "Kartlar \"evcil hayvanlar\" ve \"yabani hayvanlar\" diye iki gruba ayrılacak.\n\n<b>Aşağıdakilerden hangisi evcil hayvanlar grubunda yer <u>almaz</u>?</b>",
  ["Ceylan", "Koyun", "Tavuk", "Kedi"], "A", "Gruplamada her unsur ölçüte göre tek tek denetlenir.", "Koyun, tavuk ve kedi insanlarla yaşar; ceylan doğada yaşayan yabani bir hayvandır.", "Doğru cevap A'dır.",
  {"B": "Doğru görünen yanlış sanma: koyun evcildir.", "C": "Doğru görünen yanlış sanma: tavuk evcildir.", "D": "Doğru görünen yanlış sanma: kedi evcildir."}, beceri="gruplama", mantik="K3 olumsuz", **V("V02")))
S.append(Q("Z", ["görselli", "metin", "öncüllü"], "resim", R + "Kartlarla ilgili şu yargılar ileri sürülmüştür:\nI. \"Kanatlılar\" grubunda tavuk, leylek ve serçe bulunur.\nII. \"Yabani hayvanlar\" grubunda ceylan, kurt, leylek ve serçe bulunabilir.\nIII. Kartlar hangi ölçüte göre ayrılırsa ayrılsın gruplar hep aynı olur.\n\n<b>Hangileri doğrudur?</b>",
  ["Yalnız I", "I ve II", "II ve III", "I, II ve III"], "B", "Ölçüt değişince grupların üyeleri de değişir.", "Tavuk, leylek, serçe kanatlıdır (I). Ceylan, kurt, leylek ve serçe doğada yaşar (II). Evcil/yabani ile kanatlı/kanatsız ölçütleri farklı gruplar verir; tavuk bir ölçütte evcillerle, diğerinde kuşlarla yer alır (III yanlış).", "Doğru olanlar I ve II'dir.",
  {"A": "Eksik adım: II de doğrudur.", "C": "Aşırı genelleme: III yanlıştır.", "D": "Aşırı genelleme: III yanlıştır."}, beceri="ölçüt-grup ilişkisi", mantik="K1 öncüllü", sabit_sira=True, **V("V02")))
S.append(Q("O", ["görselli", "metin", "bağlam"], "resim", R + "Okul kantini için yiyecekler \"her gün tüketilebilir\" ve \"az tüketilmeli\" diye ikiye ayrılacak.\n\n<b>Aşağıdaki gruplardan hangisinin tamamı \"az tüketilmeli\" grubuna girer?</b>",
  ["Çikolata, dondurma, cips ve kutu içecek", "Elma, süt, ekmek", "Salata, armut, muz", "Ekmek, pizza, elma"], "A", "Bir grubun bütün üyeleri ölçüte uymalıdır.", "Çikolata, dondurma, cips ve kutu içecek şekerli ya da tuzlu olduğu için az tüketilmelidir.", "Doğru cevap A'dır.",
  {"B": "Ters ilişki: bunlar her gün tüketilebilir.", "C": "Ters ilişki: bunlar her gün tüketilebilir.", "D": "Karıştırılan kavram: ekmek ve elma diğer gruptadır."}, beceri="gruplama", mantik="K2 belirleme", **V("V03")))
S.append(Q("K", ["görselli", "metin", "eşleştirme"], "resim", R + "Ölçme araçları neyi ölçtüklerine göre gruplandırılacak:\na) Uzunluk  b) Kütle  c) Zaman\n\n<b>Gruplar ve araçlar aşağıdakilerin hangisinde doğru eşleştirilmiştir?</b>",
  ["a) cetvel · b) dijital baskül, eşit kollu terazi · c) kronometre, duvar saati", "a) termometre · b) cetvel · c) kronometre", "a) cetvel, açıölçer · b) dereceli silindir · c) duvar saati, termometre", "a) kronometre · b) eşit kollu terazi · c) cetvel"], "A",
  "Araçlar, ölçtükleri niceliğe göre gruplanır.", "Cetvel uzunluk; baskül ve terazi kütle; kronometre ve saat zaman ölçer.", "Doğru eşleştirme A'dadır.",
  {"B": "Karıştırılan kavram: termometre sıcaklık ölçer.", "C": "Karıştırılan kavram: dereceli silindir hacim, termometre sıcaklık ölçer.", "D": "Karıştırılan kavram: kronometre zaman, cetvel uzunluk ölçer."}, beceri="gruplama", mantik="K6 eşleştirme", **V("V04")))
S.append(Q("O", ["görselli", "metin", "dışarıda kalan"], "resim", R + "Kerem kartları \"doğal gök cisimleri\" ve \"insan yapımı araçlar\" olarak iki gruba ayırdı.\n\n<b>Aşağıdakilerden hangisi \"insan yapımı araçlar\" grubunun üyelerini doğru verir?</b>",
  ["Yapay uydu, uzay istasyonu, roket", "Ay, Güneş, gök taşı", "Dünya, yapay uydu, Mars", "Roket, Ay, uzay istasyonu"], "A", "Grubun bütün üyeleri ölçüte uymalıdır.", "Yapay uydu, uzay istasyonu ve roketi insanlar yapmıştır; diğerleri doğaldır.", "Doğru cevap A'dır.",
  {"B": "Ters ilişki: bunlar doğal gök cisimleridir.", "C": "Karıştırılan kavram: Dünya ve Mars doğaldır.", "D": "Karıştırılan kavram: Ay doğaldır."}, beceri="gruplama", mantik="K2 belirleme", **V("V05")))
S.append(Q("Z", ["görselli", "metin", "adlandırma"], "resim", R + "Selin kartlardan şu iki grubu oluşturdu:\n1. grup: hastane, okul, itfaiye binası, kütüphane, muhtarlık\n2. grup: apartman, müstakil ev\n\n<b>Selin'in gruplarına verilebilecek en uygun adlar aşağıdakilerin hangisinde birlikte verilmiştir?</b>",
  ["Herkese hizmet veren binalar · İnsanların oturduğu binalar", "Büyük binalar · Küçük binalar", "Eski binalar · Yeni binalar", "Kırmızı çatılı binalar · Düz çatılı binalar"], "A", "Grup adı, gruptaki bütün üyelerin ortak özelliğini anlatmalıdır.", "1. gruptakiler halka hizmet veren binalardır; 2. gruptakiler konuttur. Apartman büyük olduğu için büyüklük ölçütü olamaz.", "En uygun adlar A'dadır.",
  {"B": "Aşırı genelleme: apartman küçük bina değildir.", "C": "Doğru ama ilgisiz: kartlarda yaş bilgisi yoktur.", "D": "Doğru ama ilgisiz: çatı ortak özellik değildir."}, beceri="grup adlandırma", mantik="K11 adlandırma", **V("V06")))
S.append(Q("O", ["görselli", "metin", "çok sütunlu"], "resim", R + "<b>Aşağıdakilerin hangisinde kart ve ait olduğu grup birlikte doğru verilmiştir?</b>",
  ["Ebru · geleneksel el sanatı", "Gitar · görsel sanat", "Şövale · müzik", "Kilim tezgâhı · müzik"], "A", "Her unsur, ölçüte göre tek bir gruba yerleştirilir.", "Ebru, geleneksel bir el sanatıdır. Gitar müzik, şövale görsel sanat aracıdır; kilim dokuma el sanatıdır.", "Doğru eşleşme A'dadır.",
  {"B": "Karıştırılan kavram: gitar müzik aletidir.", "C": "Karıştırılan kavram: şövale resim içindir.", "D": "Karıştırılan kavram: kilim el sanatıdır."}, beceri="gruplama", mantik="K5 çok sütunlu", **V("V07")))
S.append(Q("K", ["görselli", "metin", "ölçüt"], "resim", R + "Ali meslek kartlarını şöyle ayırdı:\nGrup 1: doktor, öğretmen, bilim insanı\nGrup 2: itfaiyeci, belediye çalışanı, çiftçi, esnaf, astronot\n\nÖğretmeni, \"Bu gruplar için bir ölçüt bulamıyorum.\" dedi.\n\n<b>Öğretmenin bu sözünün nedeni aşağıdakilerden hangisidir?</b>",
  ["Grupların üyelerini birleştiren ortak bir özellik söylenmemiş olması", "Grup 1'de daha az kart bulunması", "Kartlarda yetişkinlerin çizilmiş olması", "Meslek kartlarının sınıflandırılamaması"], "A", "Sınıflandırma, önce bir ölçüte karar verilerek yapılır.", "Ali'nin gruplarında üyeleri birleştiren belli bir ölçüt yoktur; örneğin \"önlük giyenler\" denirse itfaiyeci uymaz.", "Neden A'dır.",
  {"B": "Doğru ama ilgisiz: grup büyüklüğü ölçüt sorunu değildir.", "C": "Doğru ama ilgisiz: bütün kartlar yetişkindir.", "D": "Aşırı genelleme: meslekler sınıflandırılabilir."}, beceri="ölçüte karar", mantik="K4 çıkarım", **V("V08")))
S.append(Q("O", ["görselli", "metin", "senaryo"], "resim", "Resmi inceleyiniz.\n\nAli, mutfak masasındaki ürünleri iki sepete yerleştirecek: meyveler meyve sepetine, diğerleri alışveriş sepetine.\n\n<b>Ali'nin alışveriş sepetine koyacağı ürünler aşağıdakilerin hangisinde doğru verilmiştir?</b>",
  ["Süt, ekmek, konserve", "Muz, süt, ekmek", "Muz, konserve", "Süt, muz, ekmek, konserve"], "A", "Ölçüt, hangi unsurun hangi gruba gireceğini belirler.", "Masadaki tek meyve muzdur; süt, ekmek ve konserve alışveriş sepetine konur.", "Doğru cevap A'dır.",
  {"B": "Karıştırılan kavram: muz meyvedir.", "C": "Karıştırılan kavram: muz meyvedir; süt ve ekmek eksiktir.", "D": "Karıştırılan kavram: muz meyve sepetine konur."}, beceri="ayıklama", mantik="K18 senaryo ayıklama", **V("V09")))
S.append(Q("Z", ["görselli", "metin", "hata bulma"], "resim", "Resmi inceleyiniz.\n\nOkul bahçesindeki geri dönüşüm kutularına şu atıklar atılıyor: mavi kutuya kâğıt; sarı kutuya karton ambalaj ve metal kutu; yeşil kutuya şişe ve matara. Öğrenciler şunları yaptı:\n(1) Elif gazeteyi mavi kutuya attı.\n(2) Kaan koliyi sarı kutuya attı.\n(3) Ece konserve kutusunu sarı kutuya attı.\n(4) Can su matarasını mavi kutuya attı.\n\n<b>Numaralı davranışlardan hangisinde atık yanlış gruba konmuştur?</b>",
  ["1", "2", "3", "4"], "D", "Sınıflandırmada her unsur, ölçütün gösterdiği gruba yerleştirilir.", "Gazete mavi kutuya, koli ve konserve sarı kutuya doğru atılmıştır. Matara yeşil kutuya atılmalıdır; mavi kutuya atılmaz.", "Yanlış olan 4'tür.",
  {"A": "Doğru görünen yanlış sanma: gazete kâğıttır.", "B": "Doğru görünen yanlış sanma: koli karton ambalajdır.", "C": "Doğru görünen yanlış sanma: konserve metal kutudur."}, beceri="ölçüte göre yerleştirme", mantik="K10 hata bulma", sabit_sira=True, **V("V10")))
S.append(Q("K", ["görselli", "metin", "bağlam"], "resim", R + "Sınıf kütüphanesindeki kitaplar \"bilgi aramak için başvurulan kitaplar\" ve \"keyif için okunan kitaplar\" diye ikiye ayrılacak.\n\n<b>Aşağıdakilerin hangisinde yalnızca \"bilgi aramak için başvurulan kitaplar\" vardır?</b>",
  ["Sözlük, atlas, ansiklopedi", "Çizgi roman, şiir kitabı, masal kitabı", "Sözlük, masal kitabı, atlas", "Şiir kitabı, ansiklopedi"], "A", "Kitaplar kullanım amacına göre gruplanabilir.", "Sözlük, atlas ve ansiklopedi bilgiye başvurmak için kullanılır.", "Doğru cevap A'dır.",
  {"B": "Ters ilişki: bunlar keyif için okunur.", "C": "Karıştırılan kavram: masal kitabı keyif içindir.", "D": "Karıştırılan kavram: şiir kitabı keyif içindir."}, beceri="gruplama", mantik="K2 belirleme", **V("V11")))
S.append(Q("O", ["görselli", "metin", "Venn"], "resim", "Şemayı inceleyiniz.\n\nŞemada sol daire \"canlılar\", sağ daire \"uçabilenler\" grubunu göstermektedir.\n\n<b>Şemanın ortak alanında leylek ve serçenin bulunmasının nedeni nedir?</b>",
  ["Hem canlı hem uçabilen varlıklar olmaları", "Yalnızca uçabilen nesneler olmaları", "Evcil hayvanlar olmaları", "İnsan yapımı olmaları"], "A", "Venn şemasında ortak alan, iki ölçüte birden uyan unsurları gösterir.", "Leylek ve serçe canlıdır ve uçabilir.", "Neden A'dır.",
  {"B": "Eksik adım: canlı oldukları da dikkate alınmalıdır.", "C": "Karıştırılan kavram: leylek ve serçe yabanidir.", "D": "Ters ilişki: canlılardır."}, beceri="iki ölçütlü sınıflandırma", mantik="K4 çıkarım", **V("V12")))
S.append(Q("Z", ["görselli", "metin", "görüş"], "resim", "Şemayı inceleyiniz.\n\nSol daire \"canlılar\", sağ daire \"uçabilenler\" grubunu göstermektedir. Öğrenciler şunları söyledi:\nBerk: \"Tavuk şemaya eklenecek olsaydı sol dairenin yalnız kendine ait alanına yazılırdı.\"\nDefne: \"Şemaya arı eklenecek olsaydı ortak alana yazılırdı.\"\nKaan: \"Uçurtma ortak alana alınmalıdır, çünkü uçar.\"\n\n<b>Hangi öğrencilerin söyledikleri doğrudur?</b>",
  ["Berk ve Defne", "Yalnız Defne", "Defne ve Kaan", "Berk, Defne ve Kaan"], "A", "Bir unsur, uyduğu ölçütlerin hepsini gösteren alana yazılır.", "Tavuk canlıdır ama uçamaz; yalnızca sol alana yazılır (Berk). Arı canlıdır ve uçar (Defne). Uçurtma canlı değildir; yalnızca sağ alandadır (Kaan yanlış).", "Doğru söyleyenler Berk ve Defne'dir.",
  {"B": "Eksik adım: Berk de doğrudur.", "C": "Karıştırılan kavram: uçurtma canlı değildir.", "D": "Karıştırılan kavram: Kaan yanlıştır."}, beceri="iki ölçütlü sınıflandırma", mantik="K13 görüş", sabit_sira=True, **V("V12")))
S.append(Q("O", ["grafikli", "metin"], "grafik", G1 + "\n\n<b>Grafiğe göre sınıf kütüphanesinde masada oynanan (kutu, kart ve zekâ oyunu) kaç oyun vardır?</b>",
  ["22", "26", "13", "16"], "A", "Grafikte istenen gruplar seçilip toplanır.", "Kutu 9 + kart 6 + zekâ 7 = 22.", "Doğru cevap 22'dir.",
  {"B": "Karıştırılan kavram: bahçe oyunları da eklenmiştir.", "C": "Eksik adım: zekâ oyunları eklenmemiştir.", "D": "Eksik adım: kart oyunları eklenmemiştir."}, beceri="grafik okuma", mantik="K15 grafik hesap", **V("G01")))
S.append(Q("K", ["grafikli", "metin", "öncüllü"], "grafik", G1 + "\n\nI. En kalabalık grup kutu oyunlarıdır.\nII. Bahçe oyunları, kart oyunlarından fazladır.\nIII. Oyunlar türlerine göre dört gruba ayrılmıştır.\n\n<b>Hangileri grafikle desteklenir?</b>",
  ["I ve III", "Yalnız II", "II ve III", "I, II ve III"], "A", "Grafik verisi öncüllerle tek tek karşılaştırılır.", "Kutu oyunu 9 ile en kalabalıktır (I). Bahçe 4, kart 6'dır (II yanlış). Grafikte dört tür vardır (III).", "Doğru olanlar I ve III'tür.",
  {"B": "Grafik okuma hatası: II yanlıştır.", "C": "Grafik okuma hatası: II yanlıştır.", "D": "Grafik okuma hatası: II yanlıştır."}, beceri="grafik okuma", mantik="K1 öncüllü grafik", sabit_sira=True, **V("G01")))
S.append(Q("O", ["metin", "paragraf", "gruplama"], "metin", "Defne, köy gezisinde gördüklerini şöyle anlattı:\n\"Sabah dedemle bahçeye çıktık. Önce elma ve armut ağaçlarını suladık. Ardından kümesteki tavukları ve ahırdaki inekleri besledik. Domates ve biber fidelerinin arasındaki otları temizledik. Akşamüstü koyunları otlaktan getiren çobanı izledik.\"\n\n<b>Metindeki unsurlar \"bitkiler\" ve \"hayvanlar\" diye gruplandırıldığında hayvanlar grubunda kaç unsur yer alır?</b>",
  ["3", "4", "5", "2"], "A", "Metin ölçüte göre incelenir, ölçüte uyan unsurlar ayıklanır.", "Hayvanlar: tavuk, inek, koyun (3). Elma, armut, domates, biber bitkidir; çoban insandır.", "Doğru cevap 3'tür.",
  {"B": "Karıştırılan kavram: çoban da sayılmıştır.", "C": "Karıştırılan kavram: başka gruptan unsur eklenmiştir.", "D": "Eksik adım: bir hayvan atlanmıştır."}, beceri="metinden gruplama", mantik="K16 metinden ayıklama", baglam=False))
S.append(Q("Z", ["metin", "uzun şıklı", "sıralama"], "metin", "Kaan, okuduğu \"Dünyanın Oyunları\" metnindeki oyunları sınıflandıracak.\n\n<b>Kaan'ın izlemesi gereken adımların doğru sırası aşağıdakilerin hangisinde verilmiştir?</b>",
  ["Önce \"oyunun oynandığı yer\" gibi bir ölçüte karar verir; metni bu ölçüte göre okuyup oyunları işaretler; oyunları gruplara ayırır; son olarak her gruba \"bahçe oyunları\", \"masa oyunları\" gibi bir ad verir.", "Önce oyunları rastgele gruplara ayırır; sonra gruplara ad verir; en sonunda bu grupları açıklayacak bir ölçüt arar ve metni okumadan işini bitirir.", "Önce gruplara ad verir; sonra metni okumadan oyunları bu adlara dağıtır; ölçüt belirlemeyi gereksiz bulur ve grupları sayarak çalışmayı tamamlar.", "Önce metni okur ve en sevdiği oyunu seçer; sonra bu oyunu arkadaşlarıyla oynar; gruplama yapmadan oyunların adlarını alfabetik olarak sıralar."], "A",
  "Sınıflandırma; ölçüte karar verme, metni ölçüte göre inceleme, gruplandırma ve adlandırma adımlarıyla yapılır.", "A'daki sıra kazanımdaki adımlarla birebir uyumludur.", "Doğru sıra A'dadır.",
  {"B": "Eksik adım: ölçüt en başta belirlenmelidir.", "C": "Eksik adım: metin incelenmemiştir.", "D": "Doğru ama ilgisiz: sıralama gruplama değildir."}, beceri="sınıflandırma süreci", mantik="K14 süreç", baglam=False))
S.append(Q("K", ["görselli", "metin", "dışarıda kalan"], "resim", R + "Zeynep bu kartlardan \"yolcu taşıyan taşıtlar\" grubunu oluşturdu: otobüs, uçak, tren, buharlı gemi.\n\n<b>Aşağıdakilerden hangisi Zeynep'in grubuna alınmamasının nedeniyle birlikte doğru verilmiştir?</b>",
  ["Kamyon · yük taşımak için kullanılır.", "Otobüs · karada gider.", "Bisiklet · iki tekerleklidir.", "Roket · beyaz renklidir."], "A", "Bir unsurun gruba alınmaması, ölçüte uymamasıyla açıklanır.", "Kamyon yük taşıtıdır; ölçüte uymaz. Otobüs gruptadır. Bisikletin ve roketin dışarıda kalma nedeni tekerlek ya da renk değil, yolcu taşıtı olmamalarıdır.", "Doğru cevap A'dır.",
  {"B": "Karıştırılan kavram: otobüs gruptadır.", "C": "Doğru ama ilgisiz: neden ölçütle ilgili değildir.", "D": "Doğru ama ilgisiz: renk ölçüt değildir."}, beceri="ölçüte uymayan", mantik="K5 neden-gerekçe", **V("V01")))

R2 = "Resmi inceleyiniz.\n\n"
O = []
O.append(M("K", "resim", R + "Ece hayvan kartlarını iki farklı ölçütle sınıflandıracak.",
  [("a", "Kartları \"evcil-yabani\" ölçütüne göre iki gruba ayırarak yazınız.", "Evcil: inek, koyun, tavuk, kedi · Yabani: ceylan, kurt, leylek, serçe", 6),
   ("b", "Kartları ayırabileceğiniz başka bir ölçüt yazınız ve bu ölçüte göre oluşan grupların adlarını veriniz.", "Örnek: Kanatlı olup olmama · Kanatlılar (tavuk, leylek, serçe) / Kanatsızlar (diğerleri)", 6)],
  "a ve b doğru: 12 puan.", "a'da her grup 3; b'de ölçüt 3, grup adları 3 puan.", "Ölçüte göre gruplama yapılamamış.", **W("V02")))
O.append(M("O", "resim", R + "Kartlardaki ölçme araçları neyi ölçtüklerine göre gruplanacaktır.",
  [("a", "Kütle ölçen ve zaman ölçen araçları ayrı ayrı yazınız.", "Kütle: dijital baskül, eşit kollu terazi · Zaman: kronometre, duvar saati", 6),
   ("b", "Bu iki gruba girmeyen bir aracı yazınız ve onun için uygun bir grup adı veriniz.", "Örnek: Termometre · sıcaklık ölçen araçlar (ya da cetvel/açıölçer · uzunluk-açı; dereceli silindir · hacim)", 6)],
  "a ve b doğru: 12 puan.", "a'da her grup 3; b'de araç 2, grup adı 4 puan.", "Gruplama yapılamamış.", **W("V04")))
O.append(M("O", "resim", R2 + "Okul bahçesindeki geri dönüşüm kutularının üzerinde, atılacak atığı gösteren simgeler vardır: mavi kutuda kâğıt, sarı kutuda karton kutu, yeşil kutuda şişe.",
  [("a", "Yerdeki dört atığın hangi kutuya atılacağını yazınız.", "Gazete: mavi · Koli: sarı · Su matarası: yeşil · Konserve: sarı ya da yeşil (simgeye dayalı gerekçeli cevap kabul)", 8),
   ("b", "Kutuların ayrılmasında kullanılan sınıflandırma ölçütünü yazınız.", "Atığın türü/yapıldığı madde (kâğıt, karton ambalaj, şişe)", 4)],
  "a ve b doğru: 12 puan.", "a'da her atık 2; b 4 puan.", "Ölçüt belirlenememiş.", **W("V10")))
O.append(M("Z", "grafik", G1,
  [("a", "Grafikteki oyunları \"sınıfta oynanan\" ve \"bahçede oynanan\" diye iki gruba ayırınız; her gruptaki oyun sayısını yazınız.", "Sınıfta: kutu, kart, zekâ oyunu = 22 · Bahçede: bahçe oyunu = 4", 6),
   ("b", "Sınıfa yeni alınacak 4 oyun için bir öneride bulununuz ve önerinizi grafikten yararlanarak açıklayınız.", "Örnek: Bahçe oyunu alınmalı; en az oyun bu türdedir (4).", 6)],
  "a ve b doğru: 12 puan.", "a'da her grup 3; b'de öneri 2, grafik dayanağı 4 puan.", "Grafik yorumlanamamış.", **W("G01")))
O.append(M("Z", "metin", "Aşağıdaki metni okuyunuz.\n\n\"Bayram sabahı mahallemiz bambaşkaydı. Fırından mis gibi simit ve poğaça kokuları geliyordu. Çocuklar parkta saklambaç, seksek ve ip atlama oynuyordu. Büyükler kahvaltı için çay, peynir ve zeytin hazırlamıştı. Kemal Amca'nın radyosundan neşeli bir türkü yükseliyor, uzaktan davul ve zurna sesleri duyuluyordu.\"\n\nMetindeki unsurları sınıflandırınız. Önce bir ölçüte karar veriniz; metindeki unsurları bu ölçüte göre en az üç gruba ayırınız; her gruba uygun bir ad veriniz. Son olarak sınıflandırmanızın metni anlamanıza nasıl yardım ettiğini iki cümleyle açıklayınız.",
  [], "Ölçütlerin tamamı: 52 puan.", "Ölçütün açıkça belirtilmesi 8; en az üç grup 12; unsurların doğru gruba yerleştirilmesi 12; grup adları 10; açıklama (iki cümle) 6; yazım-noktalama 4.", "Sınıflandırma yapılmamış.",
  puan=52, beklenen="Örnek: Ölçüt: unsurun türü · Yiyecekler (simit, poğaça, çay, peynir, zeytin) · Oyunlar (saklambaç, seksek, ip atlama) · Sesler/müzik (türkü, davul, zurna). Açıklama: Gruplar, metinde bayramın tat, oyun ve ses yönlerinden anlatıldığını gösterir.", cevap_mm=110))

bitir(5, K, MET, H, "T5_O11", "Metindeki Unsurları Sınıflandırma", S, O, kok)
