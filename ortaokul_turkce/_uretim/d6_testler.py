"""T.D.5.6 · Basit çıkarımlar yoluyla dinlediğinin/izlediğinin derin anlamını belirleyebilme · Test 01 (20) + OYSS 01 (5)."""
import sys; sys.path.insert(0, "/mnt/project-files/ortaokul_turkce/_calisma/gen5")
from ortak5 import *
K = "T.D.5.6"; MET = "Basit çıkarımlar yoluyla dinlediğinin/izlediğinin derin anlamını belirleyebilme"
H = "3. Tema Duygularımı Tanıyorum · 13-15. hafta · izlediğinden basit çıkarım"
GK = "/mnt/project-files/gorseller/turkce/5/T.D.5.6/"
ETIKETLI = {}
TARIF = {
 "V01": "Evin girişi: kapının yanında ıslak şemsiye, altında su birikintisi; yerde koridora giden çamurlu ayak izleri.",
 "V02": "Mutfak: masada boş tabak ve kırıntılar; masanın yanında köpek.",
 "V03": "Sınıf: duvar saati 12.30; masada açık beslenme kutusu ve sandviç; iki öğrenci karşılıklı oturuyor.",
 "V04": "Okul bahçesi: bayrak dizileri ve balonlar; öğretmen kürsüde; öğrenciler sıra hâlinde.",
 "V05": "Tren istasyonu: valizli adam; karşısında yaşlı kadın ve küçük kız.",
 "V06": "Oda: battaniyeye sarılı çocuk; masada termometre, ilaç kutusu, su bardağı; yanında ayakta anne.",
 "V07": "Kapı önünde yığılmış mektuplar ve gazeteler; pencerede solmuş çiçekler; kapıda örümcek ağı.",
 "G01": "Sütun grafik: 5-C sınıfının kısa filmdeki kahramanın duygusunu çıkarırken yararlandığı ipucu: yüz ifadesi 9, ses tonu 7, ortam 5, nesneler 3.",
}
kok, SET, V, W = kur(5, K, TARIF, ETIKETLI)
bar(GK + "T5_D6_G01.png", ["Yüz ifadesi", "Ses tonu", "Ortam", "Nesneler"], [9, 7, 5, 3], "Kahramanın duygusunu çıkarırken yararlanılan ipucu", 11, "Öğrenci sayısı")
R = "Resmi inceleyiniz.\n\n"
G1 = "5-C sınıfındaki 24 öğrenci kısa bir film izledi ve kahramanın duygusunu çıkarırken en çok hangi ipucundan yararlandığını belirtti; her öğrenci bir ipucu seçti. Sonuçlar grafikte verilmiştir."
S = []
S.append(Q("K", ["görselli", "metin", "çıkarım"], "resim", R + "Resim, bir videonun karesidir.\n\n<b>Bu kareden çıkarılabilecek en uygun sonuç hangisidir?</b>",
  ["Dışarıda yağmur yağmaktadır ve biri az önce eve girmiştir.", "Evde kimse yaşamamaktadır.", "Hava güneşli ve sıcaktır.", "Kapı uzun zamandır açılmamıştır."], "A", "Çıkarım, açıkça söylenmeyeni ipuçlarından bulmaktır.", "Islak şemsiye ve su birikintisi yağmuru; taze çamurlu ayak izleri birinin girdiğini gösterir.", "Doğru cevap A'dır.",
  {"B": "Ters ilişki: ayak izleri vardır.", "C": "Ters ilişki: şemsiye ıslaktır.", "D": "Ters ilişki: biri az önce girmiştir."}, beceri="görüntüden çıkarım", mantik="K4 çıkarım", **V("V01")))
S.append(Q("O", ["görselli", "metin", "ipucu"], "resim", R + "<b>Eve giren kişinin evin içine doğru ilerlediğini gösteren ipucu hangisidir?</b>",
  ["Koridora doğru giden çamurlu ayak izleri", "Kapının rengi", "Şemsiyenin rengi", "Kapı kolunun biçimi"], "A", "Çıkarımda doğrudan ilgili ipucu seçilir.", "Ayak izleri kapıdan koridora doğru sıralanmıştır.", "Doğru cevap A'dır.",
  {"B": "Doğru ama ilgisiz: ilerlemeyi göstermez.", "C": "Doğru ama ilgisiz: ilerlemeyi göstermez.", "D": "Doğru ama ilgisiz: ilerlemeyi göstermez."}, beceri="ipucu seçme", mantik="K4b ipucu", **V("V01")))
S.append(Q("K", ["görselli", "metin", "kim"], "resim", R + "Videoda anne mutfağa girince şaşkınlıkla \"Tabaktaki köfteler nereye gitti?\" diye soruyor.\n\n<b>Kareye göre köfteleri en büyük olasılıkla kim yemiştir?</b>",
  ["Köpek", "Anne", "Babası", "Komşu"], "A", "İpuçları birleştirilerek olayın faili çıkarılır.", "Tabak boş, kırıntılar var; mutfakta yalnızca köpek bulunuyor.", "Doğru cevap A'dır.",
  {"B": "Ters ilişki: anne şaşırmıştır.", "C": "Doğru ama ilgisiz: karede yoktur.", "D": "Doğru ama ilgisiz: karede yoktur."}, beceri="fail çıkarımı", mantik="K2 belirleme", **V("V02")))
S.append(Q("O", ["görselli", "metin", "olumsuz"], "resim", R + "Videoda anne mutfağa girince şaşkınlıkla \"Tabaktaki köfteler nereye gitti?\" diye soruyor.\n\n<b>Kareden ve dinlenen sözden aşağıdakilerin hangisi <u>çıkarılamaz</u>?</b>",
  ["Köpeğin adı Pamuk'tur.", "Tabakta daha önce yiyecek vardı.", "Anne köftelerin yendiğini bilmiyordu.", "Mutfakta köpek dışında kimse yoktur."], "A", "Çıkarım, ipuçlarına dayanmalıdır.", "Köpeğin adıyla ilgili hiçbir ipucu yoktur.", "Doğru cevap A'dır.",
  {"B": "Ters ilişki: kırıntılar ve sözler gösterir.", "C": "Ters ilişki: şaşkınlığı gösterir.", "D": "Ters ilişki: karede görülür."}, beceri="dayanaksız çıkarım", mantik="K3 olumsuz", **V("V02")))
S.append(Q("K", ["görselli", "metin", "zaman"], "resim", R + "<b>Karedeki ipuçlarına göre sınıfta hangi zaman dilimi yaşanmaktadır?</b>",
  ["Öğle yemeği arası", "Sabah ilk ders", "Okulun bittiği akşam saati", "Gece"], "A", "Zaman, saat ve etkinlik ipuçlarından çıkarılır.", "Saat 12.30'dur; öğrenciler beslenme kutularını açmış, sandviç yiyor.", "Doğru cevap A'dır.",
  {"B": "Grafik okuma hatası: saat öğleni gösterir.", "C": "Grafik okuma hatası: öğrenciler sınıftadır.", "D": "Grafik okuma hatası: hava aydınlıktır."}, beceri="zaman çıkarımı", mantik="K10 zaman", **V("V03")))
S.append(Q("O", ["görselli", "metin", "durum"], "resim", R + "<b>Karedeki ipuçlarına göre okulda ne yapılmaktadır?</b>",
  ["Bir kutlama ya da tören düzenlenmektedir.", "Sıradan bir ders yapılmaktadır.", "Okul tatile girdiği için boştur.", "Bahçede futbol maçı oynanmaktadır."], "A", "Ortamdaki nesneler yaşanan durumu gösterir.", "Bayrak dizileri, balonlar, kürsü ve sıraya dizilmiş öğrenciler tören ipuçlarıdır.", "Doğru cevap A'dır.",
  {"B": "Ters ilişki: süsleme ve kürsü vardır.", "C": "Ters ilişki: öğrenciler oradadır.", "D": "Grafik okuma hatası: top ve kale yoktur."}, beceri="durum çıkarımı", mantik="K8 durum", **V("V04")))
S.append(Q("K", ["görselli", "metin", "tahmin"], "resim", R + "<b>Kürsüdeki öğretmenin bu sırada en çok ne yapıyor olması beklenir?</b>",
  ["Törende öğrencilere bir konuşma yapıyordur.", "Öğrencilere sınav kâğıdı dağıtıyordur.", "Bahçeyi süpürüyordur.", "Balonları patlatıyordur."], "A", "Kişinin konumu ve ortam, yaptığı işi çıkarmayı sağlar.", "Kürsü konuşma yapılan yerdir; öğrenciler karşısında sıradadır.", "Doğru cevap A'dır.",
  {"B": "Doğru ama ilgisiz: ipucu yoktur.", "C": "Doğru ama ilgisiz: ipucu yoktur.", "D": "Doğru ama ilgisiz: ipucu yoktur."}, beceri="davranış çıkarımı", mantik="K7 tahmin", **V("V04")))
S.append(Q("O", ["görselli", "metin", "duygu"], "resim", R + "Videoda küçük kız şöyle diyor: \"Babaanne bak, sonunda geldi! Bir aydır her gün takvime bakıyordum.\"\n\n<b>Kızın bu andaki duygusu en çok hangisidir?</b>",
  ["Sevinç ve kavuşma heyecanı", "Korku", "Kıskançlık", "Pişmanlık"], "A", "Duygu, sözlerden ve durumdan çıkarılır.", "\"Sonunda geldi\" ve bir ay takvime bakması, özlemle beklediğini ve sevindiğini gösterir.", "Doğru cevap A'dır.",
  {"B": "Ters ilişki: kavuşma anıdır.", "C": "Doğru ama ilgisiz: ipucu yoktur.", "D": "Doğru ama ilgisiz: ipucu yoktur."}, beceri="duygu çıkarımı", mantik="K6 duygu", **V("V05")))
S.append(Q("K", ["görselli", "metin", "durum"], "resim", R + "<b>Kareye göre battaniyeye sarılı çocukla ilgili en uygun çıkarım hangisidir?</b>",
  ["Hastadır ve dinlenmektedir.", "Okula gitmek için hazırlanmaktadır.", "Arkadaşlarıyla oyun oynamaktadır.", "Kitap okumaktan sıkılmıştır."], "A", "Nesneler kişinin durumunu gösterir.", "Battaniye, termometre, ilaç kutusu ve su bardağı hastalığı gösterir.", "Doğru cevap A'dır.",
  {"B": "Ters ilişki: battaniyeye sarılıdır.", "C": "Ters ilişki: tek başına oturuyor.", "D": "Doğru ama ilgisiz: ipucu yoktur."}, beceri="durum çıkarımı", mantik="K11 durum", **V("V06")))
S.append(Q("O", ["görselli", "metin", "duygu"], "resim", R + "Videoda anne, termometreye bakıp \"Ateşin hâlâ düşmedi, yarın sabah doktora gidelim.\" diyor.\n\n<b>Annenin bu sözlerinden çıkarılabilecek duygu hangisidir?</b>",
  ["Endişe", "Öfke", "Neşe", "Şaşkınlık"], "A", "Konuşmacının duygusu, söyledikleri ve durum birlikte düşünülerek çıkarılır.", "Ateşin düşmemesi ve doktora gitme kararı annenin endişelendiğini gösterir.", "Doğru cevap A'dır.",
  {"B": "Doğru ama ilgisiz: ipucu yoktur.", "C": "Ters ilişki: hastalık durumu vardır.", "D": "Doğru ama ilgisiz: ateşi zaten biliyordu."}, beceri="duygu çıkarımı", mantik="K6b konuşmacı duygusu", **V("V06")))
S.append(Q("K", ["görselli", "metin", "sonuç"], "resim", R + "<b>Bu kareden ev hakkında çıkarılabilecek en uygun sonuç hangisidir?</b>",
  ["Evde uzun süredir kimse bulunmamaktadır.", "Ev sahipleri az önce dışarı çıkmıştır.", "Evde bir kutlama yapılmaktadır.", "Evin bahçesi yeni düzenlenmiştir."], "A", "Birikmiş ipuçları geçen süreyi gösterir.", "Yığılmış mektuplar, solmuş çiçekler ve örümcek ağı uzun süreli yokluğu gösterir.", "Doğru cevap A'dır.",
  {"B": "Ters ilişki: mektuplar birikmiştir.", "C": "Ters ilişki: terk edilmişlik vardır.", "D": "Grafik okuma hatası: bahçe yoktur."}, beceri="sonuç çıkarımı", mantik="K13 sonuç", **V("V07")))
S.append(Q("O", ["görselli", "metin", "öncüllü"], "resim", R + "I. Kapının önünde yığılmış mektuplar ve gazeteler\nII. Penceredeki solmuş çiçekler\nIII. Kapının kahverengi olması\n\n<b>\"Evde uzun süredir kimse yok.\" çıkarımını destekleyen ipuçları hangileridir?</b>",
  ["I ve II", "Yalnız I", "I ve III", "II ve III"], "A", "Çıkarımı destekleyen ipuçları seçilir.", "Mektuplar alınmamış, çiçekler sulanmamıştır; kapının rengi bilgi vermez.", "Doğru olanlar I ve II'dir.",
  {"B": "Eksik adım: II de destekler.", "C": "Doğru ama ilgisiz: III bilgi vermez.", "D": "Doğru ama ilgisiz: III bilgi vermez."}, beceri="ipucu değerlendirme", mantik="K1c öncüllü", sabit_sira=True, **V("V07")))
S.append(Q("K", ["grafikli", "metin", "veri"], "grafik", G1 + "\n\n<b>Grafiğe göre en çok yararlanılan ipucu hangisidir?</b>",
  ["Yüz ifadesi", "Ses tonu", "Ortam", "Nesneler"], "A", "En yüksek sütun en çok tercihi gösterir.", "Yüz ifadesi 9 ile en yüksektir.", "Doğru cevap A'dır.",
  {"B": "Grafik okuma hatası: 7'dir.", "C": "Grafik okuma hatası: 5'tir.", "D": "Grafik okuma hatası: en azdır."}, beceri="grafik okuma", mantik="K12 grafik", **V("G01")))
S.append(Q("O", ["grafikli", "metin", "hesap"], "grafik", G1 + "\n\n<b>Ortamdan ve nesnelerden yararlanan öğrencilerin toplamı, yüz ifadesinden yararlananlarla karşılaştırıldığında aşağıdakilerden hangisi doğrudur?</b>",
  ["Toplam 1 eksiktir.", "Toplam 2 fazladır.", "İkisi eşittir.", "Toplam 4 fazladır."], "A", "Önce toplam bulunur, sonra karşılaştırılır.", "5 + 3 = 8; 9 − 8 = 1, yani toplam 1 eksiktir.", "Doğru cevap A'dır.",
  {"B": "Karıştırılan kavram: yüz-ses farkıdır.", "C": "Eksik adım: işlem hatası.", "D": "Karıştırılan kavram: ses-nesne farkıdır."}, beceri="grafik hesap", mantik="K15 hesap", sabit_sira=True, **V("G01")))
S.append(Q("Z", ["grafikli", "metin", "öncüllü"], "grafik", G1 + "\n\nI. Ses tonundan yararlananlar, nesnelerden yararlananların iki katından fazladır.\nII. Öğrencilerin üçte biri yüz ifadesinden yararlanmıştır.\nIII. Ortamdan yararlananlar, ses tonundan yararlananlardan fazladır.\n\n<b>Hangileri grafikle desteklenir?</b>",
  ["Yalnız I", "I ve II", "I ve III", "II ve III"], "A", "Yargılar grafik değerleriyle sınanır.", "7 > 6 (I doğru). 24'ün üçte biri 8'dir; 9 değildir (II yanlış). 5 < 7 (III yanlış).", "Doğru olan yalnız I'dir.",
  {"B": "Karıştırılan kavram: 9, 24'ün üçte biri değildir.", "C": "Grafik okuma hatası: III yanlıştır.", "D": "Grafik okuma hatası: II ve III yanlıştır."}, beceri="grafik yorumu", mantik="K1 öncüllü", sabit_sira=True, **V("G01")))
S.append(Q("Z", ["metin", "bağlam", "uzun şıklı"], "metin", "Bir radyo öyküsünde şöyle deniyor: \"Can, öğretmeninden sınav kâğıdını alınca hemen katlayıp çantasının en dibine koydu. Akşam yemeğinde annesi okulu sorduğunda gözlerini tabağından kaldırmadı ve hiç konuşmadı.\"\n\n<b>Aşağıdakilerden hangisi, Can'la ilgili çıkarımı ve dayandığı ipuçlarını en doğru biçimde birlikte vermektedir?</b>",
  ["Can sınav sonucundan memnun değildir ve üzgündür; çünkü kâğıdı saklamış, okul sorulunca konuşmamış ve gözlerini kaldırmamıştır.", "Can sınavdan yüksek not almıştır; çünkü kâğıdını hemen katlamıştır.", "Can çok acıkmıştır; çünkü akşam yemeğinde sürekli tabağına bakmıştır.", "Can annesine kızgındır; çünkü annesi ona hep aynı soruyu sorar."], "A", "Çıkarım, birden çok ipucu birlikte değerlendirilerek yapılır.", "Kâğıdı saklamak ve konuşmamak, sonucu paylaşmak istemediğini gösterir.", "Doğru cevap A'dır.",
  {"B": "Ters ilişki: saklamak memnuniyeti göstermez.", "C": "Aşırı genelleme: tek ipucuna dayanır.", "D": "Doğru ama ilgisiz: metinde öyle bir bilgi yoktur."}, beceri="ipuçlarıyla gerekçeli çıkarım", mantik="K5b gerekçe"))
S.append(Q("O", ["metin", "olumsuz", "dayanaksız çıkarım"], "metin", "Bir videoda şöyle anlatılıyor: \"Elif, bahçedeki kuru yaprakları tırmıkla topladı. Ağaçların dalları neredeyse çıplaktı ve rüzgâr serin esiyordu.\" Dört öğrenci şu çıkarımları yaptı:\n\nEge: Mevsim sonbahardır.\nNil: Hava biraz soğumuştur.\nBerk: Elif bahçeyi temizlemiştir.\nAda: Elif'in en sevdiği mevsim sonbahardır.\n\n<b>Hangi öğrencinin çıkarımı dinlenen metindeki ipuçlarıyla <u>desteklenmez</u>?</b>",
  ["Ada", "Ege", "Nil", "Berk"], "A", "Çıkarım, metindeki ipuçlarına dayanmalıdır.", "Metinde Elif'in hangi mevsimi sevdiğine dair ipucu yoktur.", "Doğru cevap A'dır.",
  {"B": "Ters ilişki: kuru yaprak ve çıplak dallar sonbaharı gösterir.", "C": "Ters ilişki: serin rüzgâr gösterir.", "D": "Ters ilişki: yaprakları toplamıştır."}, beceri="dayanaksız çıkarım", mantik="K3b yanlış seçim", baglam=False))
S.append(Q("Z", ["metin", "eşleştirme", "ipucu-çıkarım"], "metin", "İpuçları:\nI. Kapı yanında damlayan ıslak şemsiye\nII. Masada termometre ve ilaç kutusu\nIII. Bahçede bayrak dizileri ve balonlar\n\nÇıkarımlar: kutlama yapılıyor, dışarıda yağmur yağıyor, evde hasta biri var\n\n<b>İpuçları ile çıkarımların doğru eşleştirilmesi hangisidir?</b>",
  ["I: dışarıda yağmur yağıyor · II: evde hasta biri var · III: kutlama yapılıyor", "I: evde hasta biri var · II: dışarıda yağmur yağıyor · III: kutlama yapılıyor", "I: dışarıda yağmur yağıyor · II: kutlama yapılıyor · III: evde hasta biri var", "I: kutlama yapılıyor · II: evde hasta biri var · III: dışarıda yağmur yağıyor"], "A", "Her ipucu, onunla mantıksal olarak ilişkili çıkarımla eşleştirilir.", "Islak şemsiye: yağmur; termometre-ilaç: hastalık; bayrak-balon: kutlama.", "Doğru cevap A'dır.",
  {"B": "Karıştırılan kavram: I ile II karışmıştır.", "C": "Karıştırılan kavram: II ile III karışmıştır.", "D": "Karıştırılan kavram: I ile III karışmıştır."}, beceri="ipucu-çıkarım eşleştirme", mantik="Tip3k eşleştirme", sabit_sira=True, baglam=False))
S.append(Q("K", ["metin", "düzeltme", "yanlış düşünce"], "metin", "Kaan şöyle diyor: \"Bir video izlerken çıkarım yaparken ipuçlarına bakmam, aklıma ilk geleni söylerim.\"\n\n<b>Kaan'ın düşüncesi hangi biçimde düzeltilirse doğru olur?</b>",
  ["\"Çıkarım yaparken görüntüdeki ve sözlerdeki ipuçlarını birlikte değerlendiririm.\"", "\"Çıkarım yaparken yalnızca videonun adına bakarım.\"", "\"Çıkarım yapmak gereksizdir, yalnızca söyleneni dinlerim.\"", "\"Çıkarım yaparken arkadaşımın ne düşündüğünü sorar, onu söylerim.\""], "A", "Çıkarım, ipuçlarına dayanarak yapılır.", "A, görüntü ve söz ipuçlarının birlikte kullanılmasını içerir.", "Doğru cevap A'dır.",
  {"B": "Eksik adım: tek bir ipucudur.", "C": "Ters ilişki: derin anlam kaçırılır.", "D": "Eksik adım: kendi değerlendirmesi yoktur."}, beceri="çıkarım tutumu", mantik="Tip3d düzeltme", baglam=False))
S.append(Q("K", ["metin", "yüzey-derin", "ayırt etme"], "metin", "Dinlenen bir öyküde şöyle deniyor: \"Zeynep okuldan gelince çantasını yere fırlattı. Hiç kimseyle konuşmadan odasına koştu ve kapıyı sertçe kapattı.\"\n\n<b>Aşağıdakilerden hangisi metinde açıkça söylenmeyip çıkarım yoluyla bulunan bir bilgidir?</b>",
  ["Zeynep bir şeye kızmış ya da üzülmüştür.", "Zeynep okuldan gelmiştir.", "Zeynep çantasını yere fırlatmıştır.", "Zeynep odasına koşmuştur."], "A", "Yüzey anlam açıkça söylenendir; çıkarım ise söylenmeyeni bulmaktır.", "B, C ve D metinde açıkça vardır; Zeynep'in duygusu davranışlarından çıkarılır.", "Doğru cevap A'dır.",
  {"B": "Karıştırılan kavram: açıkça söylenmiştir.", "C": "Karıştırılan kavram: açıkça söylenmiştir.", "D": "Karıştırılan kavram: açıkça söylenmiştir."}, beceri="yüzey-derin anlam ayrımı", mantik="K9 ayırt etme", baglam=False))

O = []
O.append(M("K", "resim", R + "Resimde bir videonun karesi görülmektedir: kapının yanında ıslak şemsiye ve su birikintisi, yerde çamurlu ayak izleri.",
  [("a", "Bu kareden iki çıkarım yazınız.", "Dışarıda yağmur yağıyor; biri az önce eve girdi (eve giren kişi içeri ilerledi).", 6),
   ("b", "Her çıkarımınızın dayandığı ipucunu yazınız.", "Yağmur: ıslak şemsiye ve su birikintisi · Eve giren: çamurlu ayak izleri", 6)],
  "a ve b doğru: 12 puan.", "a'da her çıkarım 3; b'de her ipucu 3 puan.", "Çıkarım yapılamamış.", **W("V01")))
O.append(M("O", "resim", R + "Videoda anne termometreye bakıp \"Ateşin hâlâ düşmedi, yarın sabah doktora gidelim.\" diyor.",
  [("a", "Çocuğun durumunu ve annenin duygusunu yazınız.", "Çocuk hastadır; anne endişelidir.", 6),
   ("b", "Bu çıkarımları destekleyen biri görüntüden, biri sözlerden iki ipucu yazınız.", "Görüntü: battaniye, termometre, ilaç · Söz: \"Ateşin hâlâ düşmedi\", \"doktora gidelim\"", 6)],
  "a ve b doğru: 12 puan.", "a'da her çıkarım 3; b'de her ipucu 3 puan.", "Çıkarım yapılamamış.", **W("V06")))
O.append(M("O", "grafik", G1,
  [("a", "En çok ve en az yararlanılan ipucunu sayılarıyla yazınız.", "En çok: yüz ifadesi (9) · En az: nesneler (3)", 6),
   ("b", "Bir film kahramanının duygusunu ses tonundan nasıl çıkarabileceğinizi bir örnekle açıklayınız.", "Örnek: Titrek ve alçak sesle konuşuyorsa korkmuş ya da üzgündür.", 6)],
  "a ve b doğru: 12 puan.", "a'da her bilgi 3; b'de açıklama 3, örnek 3 puan.", "Grafik okunamamış.", **W("G01")))
O.append(M("Z", "resim", R + "Resimde bir evin önü görülmektedir: kapıda yığılmış mektuplar ve gazeteler, pencerede solmuş çiçekler, kapıda örümcek ağı.",
  [("a", "Ev hakkında bir çıkarım yazınız ve en az iki ipucuyla destekleyiniz.", "Evde uzun süredir kimse yok; mektuplar alınmamış, çiçekler sulanmamış, örümcek ağı var.", 5),
   ("b", "Ev sahiplerinin neden uzun süredir evde olmadığına dair iki olası açıklama yazınız.", "Uzun bir yolculuğa çıkmış olabilirler; başka bir şehre taşınmış olabilirler (uygun herhangi ikisi).", 6)],
  "a ve b doğru: 11 puan.", "a'da çıkarım 1, ipuçları 4; b'de her açıklama 3 puan.", "Çıkarım yapılamamış.", **W("V07")))
O.append(M("Z", "metin", "Son zamanlarda izlediğiniz bir film, çizgi film ya da video sahnesini düşününüz. Bu sahnede açıkça söylenmeyen ama ipuçlarından anladığınız bilgileri anlatan, en az 8 cümlelik bir yazı yazınız. Yazınızda sahneyi kısaca tanıtınız; bir kahramanın duygusuyla ilgili bir çıkarımınızı ve sahnedeki olayla ilgili bir çıkarımınızı yazınız. Her çıkarımınızı görüntü ve sözlerdeki ipuçlarıyla destekleyiniz. Yazınıza bir başlık koyunuz.",
  [], "Ölçütlerin tamamı: 53 puan.", "Başlık 3; sahneyi tanıtma 6; duygu çıkarımı 8 ve ipuçları 8; olay çıkarımı 8 ve ipuçları 8; görüntü ve söz ipuçlarını birlikte kullanma 4; en az 8 cümle 4; yazım-noktalama 4.", "Yazı yazılmamış.",
  puan=53, beklenen="İzlediği bir sahneyi tanıtan; bir kahramanın duygusunu ve olayla ilgili açıkça söylenmeyen bir bilgiyi, görüntü (yüz ifadesi, nesneler, ortam) ve söz (ses tonu, sözcükler) ipuçlarıyla destekleyerek çıkaran, başlıklı, en az 8 cümlelik yazı.", cevap_mm=130))

bitir(5, K, MET, H, "T5_D6", "İzlediğinden Basit Çıkarım", S, O, kok)
