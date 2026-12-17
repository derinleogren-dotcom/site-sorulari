"""6 · T.Y.6.9 · Yazısında karşılaştırma yapabilme · Test 01 (20) + OYSS 01 (5)."""
import sys; sys.path.insert(0, "/mnt/project-files/ortaokul_turkce/_calisma/gen5")
from ortak5 import *
K = "T.Y.6.9"; MET = "Yazısında karşılaştırma yapabilme"
H = "3. Tema Farklı Dünyalar · 13-18. hafta · yazıda karşılaştırma"
ETIKETLI = {}
TARIF = {
 "V01": "Karşılaştırma tablosu, sütunlar piramit ve fiyort; satırlar: güneş-kar, düz damlı ev-dik çatılı ev, kayık-gemi, ince açık giysi-kalın mont, son yeşil satırda (kalp) iki sütunda da okul binası.",
 "V02": "İki plan kâğıdı: solda önce iki turuncu sonra iki mavi paragraf; sağda her satırda turuncu ve mavi yarım şerit yan yana.",
 "V03": "Terazinin kefelerinde iglo ve kerpiç ev; altında iki yeşil kenarlı, iki kırmızı kenarlı boş kart.",
 "V04": "İki sütun grafik: yaz sıcaklığı Mısır 34, Norveç 16 °C; yağışlı gün Mısır 2, Norveç 180.",
 "V05": "Defne masada paragrafını düzeltiyor; kenarda bir satırda ok, bir satırda soru işareti, son satırda yeşil tik.",
}
kok, SET, V, W = kur(6, K, TARIF, ETIKETLI)
R = "Görseli inceleyiniz.\n\n"
TB = "Görselde Zeynep'in Mısır ile Norveç'i karşılaştıran yazısı için hazırladığı tablo vardır. Sütun başlarında piramit (Mısır) ve fiyort (Norveç) bulunur. Satırlar sırasıyla şöyledir: iklim (güneş / kar tanesi), konut (düz damlı kerpiç ev / dik çatılı ev), ulaşım (Nil'de kayık / fiyortta gemi), giyim (ince, açık renk giysi / kalın mont). Yeşil renkli son satırda kalp simgesiyle iki sütunda da okul binası vardır.\n\n"
PL = "Görselde aynı konu için hazırlanmış iki yazı planı vardır. Soldaki planda önce Mısır'la ilgili iki turuncu paragraf, ardından Norveç'le ilgili iki mavi paragraf gelir. Sağdaki planda her paragraf yarı turuncu, yarı mavidir; yani her paragrafta iki ülke yan yana ele alınır.\n\n"
TR = "Görselde bir terazinin kefelerinde iglo ve kerpiç ev vardır. Terazinin altında karşılaştırma ifadeleri yazılacak dört boş kart bulunur: soldaki iki kart yeşil kenarlı (benzerlik ifadeleri), sağdaki iki kart kırmızı kenarlı (farklılık ifadeleri)."
GR = "Grafiklerde Mısır ve Norveç'e ait yuvarlatılmış, temsilî veriler verilmiştir: ortalama yaz sıcaklığı Mısır 34 °C, Norveç 16 °C; yıllık yağışlı gün sayısı Mısır 2, Norveç 180."
DF = "Görselde Defne masasında karşılaştırma paragrafını düzeltmektedir. Öğretmen kenara işaretler koymuştur: \"Norveç'te insanlar gemiyle yolculuk eder.\" satırının yanında ok (yalnız bir ülke anlatılmış, karşılaştırma yok), \"Mısır güzel, Norveç de güzel.\" satırının yanında soru işareti (ölçüt belirsiz), son satırın yanında yeşil tik vardır.\n\n"
S = []
S.append(Q("K", ["görselli", "ölçüt tablosu"], "resim", R + TB + "<b>Tabloya göre iki ülke hangi ölçütte benzerlik göstermektedir?</b>",
  ["Eğitim (okul)", "İklim", "Konut", "Ulaşım"], "A", "Benzerlik, iki sütunda aynı ögenin bulunduğu satırdır.", "Son satırda iki sütunda da okul vardır.", "Doğru cevap A'dır.",
  {"B": "Görsel yanlış okunmuş: güneş ve kar farklıdır.", "C": "Görsel yanlış okunmuş: ev tipleri farklıdır.", "D": "Görsel yanlış okunmuş: kayık ve gemi farklıdır."}, beceri="benzerlik belirleme", mantik="K1 benzerlik", sabit_sira=True, **V("V01")))
S.append(Q("O", ["görselli", "ölçüt tablosu", "bağlam"], "resim", R + TB + "<b>Tablodaki konut satırına dayanarak yazılmış en uygun karşılaştırma cümlesi hangisidir?</b>",
  ["Mısır'da sıcak iklim nedeniyle evler düz damlı yapılırken Norveç'te karın birikmemesi için dik çatılı evler yapılır.", "Mısır'daki evler çok güzeldir.", "Norveç'te insanlar kalın mont giyer.", "Her iki ülkede de çocuklar okula gider."], "A", "Karşılaştırma iki ögeyi aynı ölçütte ele alır.", "Düz dam - dik çatı ve nedenleri.", "Doğru cevap A'dır.",
  {"B": "Eksik adım: tek ülke, ölçütsüz.", "C": "Karıştırılan kavram: giyim satırıdır.", "D": "Karıştırılan kavram: ortak satırdır."}, beceri="karşılaştırma cümlesi", mantik="K2 cümle", **V("V01")))
S.append(Q("Z", ["görselli", "ölçüt tablosu", "öncüllü"], "resim", R + TB + "I. Tablodaki farklılıklar büyük ölçüde iki ülkenin iklimiyle ilişkilendirilebilir.\nII. Zeynep, karşılaştırmasını belirli ölçütlere göre düzenlemiştir.\nIII. Tabloya göre iki ülke arasında hiçbir benzerlik yoktur.\n\n<b>Numaralanmış yargılardan hangileri doğrudur?</b>",
  ["I ve II", "Yalnız III", "I ve III", "I, II ve III"], "A", "Tablo ölçütlü karşılaştırmadır.", "Konut ve giyim iklime bağlıdır; ortak satır vardır.", "Doğru cevap A'dır.",
  {"B": "Görsel yanlış okunmuş: ortak satır vardır.", "C": "Görsel yanlış okunmuş: III yanlıştır.", "D": "Görsel yanlış okunmuş: III yanlıştır."}, beceri="öncül değerlendirme", mantik="K3 öncül", sabit_sira=True, **V("V01")))
S.append(Q("K", ["görselli", "düzen"], "resim", R + PL + "<b>İki planın düzeni hangisinde doğru adlandırılmıştır?</b>",
  ["Soldaki: önce biri sonra öteki (blok) düzen · Sağdaki: ölçüt ölçüt (nokta nokta) düzen", "Soldaki: nokta nokta düzen · Sağdaki: blok düzen", "İkisi de blok düzendedir.", "İkisi de nokta nokta düzendedir."], "A", "Blokta varlıklar ayrı ayrı, nokta noktada birlikte anlatılır.", "Sol: turuncular sonra maviler; sağ: yan yana.", "Doğru cevap A'dır.",
  {"B": "Ters ilişki: adlar ters verilmiştir.", "C": "Görsel yanlış okunmuş: sağdaki yan yanadır.", "D": "Görsel yanlış okunmuş: soldaki ayrıdır."}, beceri="düzen adlandırma", mantik="K5 düzen", sabit_sira=True, **V("V02")))
S.append(Q("O", ["görselli", "düzen", "uzun şıklı"], "resim", R + PL + "<b>Sağdaki planın soldakine göre üstünlüğü hangisidir?</b>",
  ["Her paragrafta iki ülke aynı ölçütte yan yana ele alındığı için okur farkları ve benzerlikleri kolayca görür.", "Paragraf sayısı daha az olduğu için yazı daha kısa sürede biter.", "Yalnızca bir ülke anlatıldığı için okurun dikkati dağılmaz.", "Renkler daha canlı olduğu için yazı daha ilgi çekici görünür."], "A", "Nokta nokta düzen doğrudan karşılaştırma sağlar.", "Yarım turuncu, yarım mavi paragraflar.", "Doğru cevap A'dır.",
  {"B": "Görsel yanlış okunmuş: dört paragraf vardır.", "C": "Ters ilişki: iki ülke birliktedir.", "D": "Doğru ama ilgisiz: renk plan simgesidir."}, beceri="düzen değerlendirme", mantik="K6 üstünlük", **V("V02")))
S.append(Q("Z", ["görselli", "düzen", "bağlam"], "resim", R + PL + "Ali, yazısında iki ülkeyi ayrı ayrı tanıttıktan sonra okurun farkları kendisinin bulmasını beklemiştir; okurlar ise karşılaştırmayı izleyemediklerini söylemiştir.\n\n<b>Ali'nin hangi planı kullandığı ve ne yapması gerektiği hangisinde doğru verilmiştir?</b>",
  ["Soldaki planı kullanmıştır; yazısını sağdaki plana göre ölçüt ölçüt yeniden düzenlemelidir.", "Sağdaki planı kullanmıştır; soldaki plana geçmelidir.", "Soldaki planı kullanmıştır; paragraf sayısını artırmalıdır.", "Sağdaki planı kullanmıştır; renkleri değiştirmelidir."], "A", "Blok düzen karşılaştırmayı okura bırakır.", "Ayrı ayrı tanıtma soldaki düzendir.", "Doğru cevap A'dır.",
  {"B": "Ters ilişki: plan karışmıştır.", "C": "Eksik adım: sorun düzendedir.", "D": "Doğru ama ilgisiz: renk sorun değildir."}, beceri="düzen önerisi", mantik="K7 öneri", baglam=True, **V("V02")))
S.append(Q("K", ["görselli", "bağlaç"], "resim", R + TR + "\n\n<b>Yeşil kenarlı kartlara yazılabilecek ifadeler hangisinde birlikte verilmiştir?</b>",
  ["\"gibi\", \"her ikisinde de\"", "\"oysa\", \"buna karşın\"", "\"ise\", \"farklı olarak\"", "\"gibi\", \"oysa\""], "A", "Yeşil kartlar benzerlik ifadeleridir.", "Gibi ve her ikisinde de benzerlik bildirir.", "Doğru cevap A'dır.",
  {"B": "Karıştırılan kavram: farklılık ifadeleridir.", "C": "Karıştırılan kavram: farklılık ifadeleridir.", "D": "Eksik adım: oysa farklılık bildirir."}, beceri="bağlaç seçimi", mantik="K8 bağlaç", **V("V03")))
S.append(Q("O", ["görselli", "bağlaç", "bağlam"], "resim", R + TR + "\n\n<b>Kırmızı kenarlı kartlardaki ifadelerden biriyle kurulmuş cümle hangisidir?</b>",
  ["İglo buzdan yapılır; kerpiç ev ise çamur ve samandan yapılır.", "İglo gibi kerpiç ev de ailesini barındırır.", "Her iki ev de yerel malzemeyle yapılır.", "İglo ve kerpiç ev, yaşanılan iklime uygun evlerdir."], "A", "Farklılık ifadeleri zıtlık kurar.", "'ise' farklılık bildirir.", "Doğru cevap A'dır.",
  {"B": "Karıştırılan kavram: benzerliktir.", "C": "Karıştırılan kavram: benzerliktir.", "D": "Karıştırılan kavram: benzerliktir."}, beceri="farklılık cümlesi", mantik="K9 farklılık", **V("V03")))
S.append(Q("Z", ["görselli", "bağlaç", "olumsuz"], "resim", R + TR + "\n\n<b>Aşağıdaki cümlelerin hangisinde iki ev arasında karşılaştırma yapılmamıştır?</b>",
  ["İglonun girişi alçak ve dar bir tünel biçimindedir.", "İglo soğuğu dışarıda tutarken kerpiç ev sıcağı dışarıda tutar.", "Kerpiç ev gibi iglo da içindekileri dış havadan korur.", "İglo birkaç saatte yapılabilir, kerpiç ev ise günler alır."], "A", "Karşılaştırma iki varlığı birlikte ele alır.", "A yalnız igloyu anlatır.", "Doğru cevap A'dır.",
  {"B": "Ters ilişki: farklılık karşılaştırmasıdır.", "C": "Ters ilişki: benzerlik karşılaştırmasıdır.", "D": "Ters ilişki: farklılık karşılaştırmasıdır."}, beceri="olumsuz yargı", mantik="K4 olumsuz", **V("V03")))
S.append(Q("K", ["grafikli", "veri"], "grafik", GR + "\n\n<b>Grafiklere göre iki ülkenin ortalama yaz sıcaklıkları arasındaki fark kaç °C'dir?</b>",
  ["18", "16", "50", "178"], "A", "Büyük değerden küçük çıkarılır.", "34 − 16 = 18.", "Doğru cevap A'dır.",
  {"B": "Görsel yanlış okunmuş: Norveç değeridir.", "C": "İşlem hatası: toplanmıştır.", "D": "Görsel yanlış okunmuş: yağışlı gün farkıdır."}, beceri="grafik hesap", mantik="K15 hesap", sabit_sira=True, **V("V04")))
S.append(Q("O", ["grafikli", "veri", "uzun şıklı"], "grafik", GR + "\n\n<b>Grafiklerdeki verileri kullanarak yazılmış en doğru karşılaştırma cümlesi hangisidir?</b>",
  ["Mısır'da yaz ortalaması Norveç'tekinin iki katından fazladır; Norveç'te ise yağışlı gün sayısı Mısır'dakinin doksan katıdır.", "Norveç'te yaz sıcaklığı Mısır'dakinden yüksektir; buna karşın Mısır'da daha çok yağış görülür.", "İki ülkede de yaz sıcaklıkları birbirine yakın, yağışlı gün sayıları ise eşittir.", "Mısır'da yılın yarısı yağışlı geçer; Norveç'te ise neredeyse hiç yağış görülmez."], "A", "Karşılaştırma verilerle tutarlı olmalıdır.", "34 > 32; 180 = 2 × 90.", "Doğru cevap A'dır.",
  {"B": "Ters ilişki: değerler terstir.", "C": "Görsel yanlış okunmuş: farklar büyüktür.", "D": "Ters ilişki: ülkeler karışmıştır."}, beceri="veriye dayalı karşılaştırma", mantik="K16 veri cümlesi", **V("V04")))
S.append(Q("Z", ["grafikli", "öncüllü"], "grafik", GR + "\n\nI. Norveç'te yıllık yağışlı gün sayısı 200'ün altındadır.\nII. Mısır'ın yaz sıcaklığı Norveç'inkinin iki katıdır.\nIII. Grafikler, iki ülkenin giyim alışkanlıklarındaki farkı açıklamaya yardım edebilir.\n\n<b>Numaralanmış yargılardan hangileri doğrudur?</b>",
  ["I ve III", "Yalnız II", "I ve II", "II ve III"], "A", "Veriler hesapla denetlenir.", "180 < 200; 34 ≠ 32; sıcaklık ve yağış giyimi etkiler.", "Doğru cevap A'dır.",
  {"B": "İşlem hatası: 34, 32 değildir.", "C": "İşlem hatası: II yanlıştır.", "D": "İşlem hatası: II yanlıştır."}, beceri="grafik öncül", mantik="K14 öncül grafik", sabit_sira=True, **V("V04")))
S.append(Q("K", ["görselli", "taslak düzeltme"], "resim", R + DF + "<b>Ok işaretli satır için yapılması gereken düzeltme hangisidir?</b>",
  ["Mısır'daki ulaşımı da ekleyerek iki ülkeyi aynı ölçütte karşılaştırmak", "Cümleyi tamamen silmek", "Cümleyi ünlem işaretiyle bitirmek", "Cümlenin yerine Norveç'in başkentini yazmak"], "A", "Karşılaştırmada iki taraf birlikte verilir.", "Ok: yalnız bir ülke anlatılmış.", "Doğru cevap A'dır.",
  {"B": "Aşırı genelleme: bilgi değerlidir.", "C": "Doğru ama ilgisiz: noktalama sorunu yoktur.", "D": "Doğru ama ilgisiz: karşılaştırma değildir."}, beceri="taslak düzeltme", mantik="K10 düzeltme", **V("V05")))
S.append(Q("O", ["görselli", "taslak düzeltme", "bağlam"], "resim", R + DF + "<b>Soru işaretli satırın düzeltilmiş hâli hangisidir?</b>",
  ["Mısır, piramitleriyle tarihî bir güzellik sunarken Norveç, fiyortlarıyla doğal bir güzellik sunar.", "Mısır ve Norveç çok güzel ülkelerdir.", "Mısır güzel, Norveç de güzel, ikisi de çok güzel.", "Norveç'e gitmek istiyorum."], "A", "Karşılaştırma ölçütü açıkça belirtilmelidir.", "Tarihî - doğal güzellik ölçütü.", "Doğru cevap A'dır.",
  {"B": "Eksik adım: ölçüt yine yoktur.", "C": "Eksik adım: tekrar edilmiştir.", "D": "Doğru ama ilgisiz: karşılaştırma değildir."}, beceri="ölçüt ekleme", mantik="K11 ölçüt", baglam=True, **V("V05")))
T1 = "Eskimo çocukları uzun kış gecelerinde iglolarda masal dinler. Ova çocukları ise yaz akşamlarında avluda dedelerinin anlattıklarını dinler. Her iki çocuk da büyüklerinin sözlerinden geçmişi öğrenir."
S.append(Q("Z", ["metin", "çıkarım"], "metin", T1 + "\n\n<b>Bu metinde iki çocuk hangi bakımdan benzer gösterilmiştir?</b>",
  ["Büyüklerinden dinleyerek öğrenmeleri", "Yaşadıkları iklim", "Masal dinledikleri mevsim", "Masal dinledikleri mekân"], "A", "Benzerlik 'her iki' ifadesiyle verilmiştir.", "Büyüklerinin sözlerinden geçmişi öğrenirler.", "Doğru cevap A'dır.",
  {"B": "Ters ilişki: farklıdır.", "C": "Ters ilişki: kış-yaz farklıdır.", "D": "Ters ilişki: iglo-avlu farklıdır."}, beceri="benzerlik bulma", mantik="K12 metin benzerlik", sabit_sira=True))
T2 = "(I) İspanya'da öğle sıcağında dükkânlar kapanır, insanlar dinlenir. (II) Norveç'te ise kışın günler çok kısa olduğundan insanlar ışığı en iyi biçimde kullanmaya çalışır. (III) İspanyol mutfağında zeytinyağı çok kullanılır. (IV) Her iki ülkede de günlük yaşam, iklime göre biçimlenmiştir."
S.append(Q("K", ["metin", "öncüllü"], "metin", T2 + "\n\n<b>Numaralanmış cümlelerden hangisi paragraftaki karşılaştırmanın akışını bozmaktadır?</b>",
  ["III", "I", "II", "IV"], "A", "Karşılaştırma ölçütü (iklim-yaşam) korunmalıdır.", "III yemekle ilgilidir, Norveç karşılığı yoktur.", "Doğru cevap A'dır.",
  {"B": "Ters ilişki: ölçüte uygundur.", "C": "Ters ilişki: ölçüte uygundur.", "D": "Ters ilişki: sonuç cümlesidir."}, beceri="akışı bozan cümle", mantik="K17 akış"))
T3 = "Karşılaştırmalı bir yazıda yazar, ele aldığı iki varlığı rastgele değil, aynı ölçütler üzerinden inceler. Böylece okur hem benzerlikleri hem farklılıkları açıkça görür ve kendi sonucunu çıkarabilir."
S.append(Q("O", ["metin", "ana fikir"], "metin", T3 + "\n\n<b>Bu metnin ana fikri hangisidir?</b>",
  ["Karşılaştırma, aynı ölçütler üzerinden yapıldığında okur için anlamlı olur.", "Karşılaştırmalı yazılarda yalnızca farklılıklar anlatılır.", "Okurlar karşılaştırmalı yazıları sevmez.", "Karşılaştırmada ölçüt seçimi rastgele yapılmalıdır."], "A", "Ana fikir ölçüt birliğidir.", "'Aynı ölçütler üzerinden'.", "Doğru cevap A'dır.",
  {"B": "Eksik adım: benzerlikler de vardır.", "C": "Doğru ama ilgisiz: dayanaksızdır.", "D": "Ters ilişki: rastgele değildir."}, beceri="ana fikir", mantik="K13 ana fikir", sabit_sira=True))
T4 = "Ece, \"Kitap okumak mı, film izlemek mi?\" konulu bir karşılaştırma yazısı yazacaktır."
S.append(Q("Z", ["metin", "bağlam"], "metin", T4 + "\n\n<b>Ece'nin yazısında kullanabileceği en uygun ölçütler hangisinde verilmiştir?</b>",
  ["Hayal gücüne etkisi, harcanan süre, ayrıntı zenginliği", "Kitabın rengi, sinema koltuğunun rahatlığı, patlamış mısır", "Yalnızca kitapların fiyatı", "Film yönetmenlerinin doğum yerleri"], "A", "Ölçütler iki tarafa da uygulanabilmeli ve konuyla ilgili olmalıdır.", "A'daki ölçütler iki etkinliğe de uygulanır.", "Doğru cevap A'dır.",
  {"B": "Doğru ama ilgisiz: önemsiz ölçütlerdir.", "C": "Eksik adım: tek ölçüt, tek taraf.", "D": "Doğru ama ilgisiz: konu dışıdır."}, beceri="ölçüt belirleme", mantik="K18 ölçüt seçimi", baglam=True))
T5 = "Norveç'teki çocuklar kışın kayakla okula gidebilir. Mısır'daki çocuklar ise ..."
S.append(Q("K", ["metin", "bağlam", "tamamlama"], "metin", T5 + "\n\n<b>Karşılaştırmanın ölçütünü koruyarak cümleyi tamamlayan seçenek hangisidir?</b>",
  ["okula çoğunlukla yürüyerek ya da otobüsle gider.", "piramitleri çok sever.", "yazın Nil'de yüzer.", "okulda Arapça öğrenir."], "A", "Ölçüt okula ulaşımdır.", "Kayakla gitme - yürüyerek/otobüsle gitme.", "Doğru cevap A'dır.",
  {"B": "Doğru ama ilgisiz: ölçüt değişmiştir.", "C": "Doğru ama ilgisiz: ölçüt değişmiştir.", "D": "Doğru ama ilgisiz: ölçüt değişmiştir."}, beceri="ölçüt koruma", mantik="K19 tamamlama", baglam=True))
T6 = "Fiyortlar, buzulların aşındırdığı derin vadilere denizin dolmasıyla oluşur. Nil ise Afrika'nın içlerinden doğup çölü boydan boya geçerek Akdeniz'e dökülür."
S.append(Q("O", ["metin", "çıkarım"], "metin", T6 + "\n\n<b>Bu iki cümlenin karşılaştırmalı bir yazıya dönüşmesi için hangisinin eklenmesi en uygundur?</b>",
  ["İkisi de su ile ilgili doğal oluşumlar olsa da fiyort denizin karaya, Nil ise tatlı suyun denize ulaşmasıyla şekillenir.", "Fiyortlar turistlerin ilgisini çeker.", "Nil'in uzunluğu yaklaşık 6650 kilometredir.", "Norveç'te balıkçılık çok yaygındır."], "A", "Karşılaştırma iki ögeyi ilişkilendiren bir cümle gerektirir.", "A benzerlik ve farkı birlikte verir.", "Doğru cevap A'dır.",
  {"B": "Eksik adım: tek ögeyi anlatır.", "C": "Eksik adım: tek ögeyi anlatır.", "D": "Doğru ama ilgisiz: konu dışıdır."}, beceri="karşılaştırma cümlesi ekleme", mantik="K20 ilişkilendirme"))
O = []
O.append(M("K", "resim", R + TB.strip(),
  [("a", "Tablodaki farklılık ve benzerlik satırlarını yazınız.", "Farklılık: iklim, konut, ulaşım, giyim · Benzerlik: okul (eğitim)", 6),
   ("b", "Giyim satırına dayanan bir karşılaştırma cümlesi yazınız.", "Örnek: Mısır'da sıcaktan korunmak için ince, açık renk giysiler giyilirken Norveç'te soğuktan korunmak için kalın montlar giyilir.", 6)],
  "a ve b doğru: 12 puan.", "a 6; b 6.", "Tablo okunamamış.", **W("V01")))
O.append(M("O", "resim", R + PL.strip(),
  [("a", "İki planın düzenini adlandırıp farkını yazınız.", "Sol: blok (önce biri, sonra öteki) · Sağ: nokta nokta (her paragrafta ikisi birlikte)", 6),
   ("b", "Sağdaki plana göre ilk paragrafın konusunu ve ilk cümlesini yazınız.", "Örnek: İklim · Mısır'da yazlar kavurucu sıcak geçerken Norveç'te serin geçer.", 6)],
  "a ve b doğru: 12 puan.", "a 6; b 6.", "Düzenler ayırt edilememiş.", **W("V02")))
O.append(M("O", "grafik", GR,
  [("a", "Grafiklerdeki iki farkı sayılarla yazınız.", "Sıcaklık farkı 18 °C · yağışlı gün farkı 178", 6),
   ("b", "Bu verilerden yararlanarak iki cümlelik bir karşılaştırma paragrafı yazınız.", "Verileri doğru kullanan, karşılaştırma ifadeli iki cümle", 6)],
  "a ve b doğru: 12 puan.", "a her fark 3; b 6.", "Grafik okunamamış.", **W("V04")))
O.append(M("Z", "resim", R + DF.strip(),
  [("a", "Ok ve soru işaretinin gösterdiği iki sorunu yazınız.", "Ok: yalnız bir ülke anlatılmış · Soru işareti: ölçüt belirsiz", 5),
   ("b", "İki satırın düzeltilmiş hâlini yazınız.", "İki ülkeyi aynı ölçütte karşılaştıran iki cümle", 6)],
  "a ve b doğru: 11 puan.", "a 5; b her cümle 3.", "Sorunlar belirlenememiş.", **W("V05")))
O.append(M("Z", "metin", "Yaşadığınız yer ile Norveç ya da Mısır'dan birini karşılaştıran bir yazı yazınız. Yazmadan önce en az üç ölçüt belirleyiniz (iklim, konut, ulaşım, giyim, yemek vb.). Yazınızda nokta nokta düzeni kullanınız, en az bir benzerlik ve iki farklılık belirtiniz, benzerlik ve farklılık bildiren ifadeler (gibi, her ikisinde de, oysa, ise vb.) kullanınız. Yazınız en az 8 cümle olsun.",
  [], "Ölçütlerin tamamı: 53 puan.", "Üç ölçüt 9; nokta nokta düzen 10; bir benzerlik 6; iki farklılık 10; karşılaştırma ifadeleri 7; en az 8 cümle 3; yazım-noktalama 8.", "Yazı yazılmamış.",
  puan=53, beklenen="En az üç ölçütle, nokta nokta düzende, benzerlik ve farklılık ifadeleri kullanılarak yazılmış en az 8 cümlelik karşılaştırma yazısı.", cevap_mm=120))
bitir(6, K, MET, H, "T6_Y9", "Yazıda Karşılaştırma", S, O, kok)
