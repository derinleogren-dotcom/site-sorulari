"""8 · T.8.3.24 · Gerçek ve kurgusal unsurlar."""
import sys; sys.path.insert(0, "/home/user/repo/ortaokul_turkce/_uretim")
from ortak8s import *
K = "T.8.3.24"; MET = "Metindeki gerçek ve kurgusal unsurları ayırt eder."; H = "2. Tema · gerçek ve kurgusal unsurlar"
TARIF = plan(K); kok, SET, V, W = kur(8, K, TARIF, {}); D = betim(K)
ILKE = "Gerçek unsurlar hayatta var olan ya da olabilecek kişi, yer, olay ve bilgilerdir. Kurgusal unsurlar yazarın hayal gücüyle oluşturduğu, gerçek hayatta bulunmayan olay, kişi ve varlıklardır (konuşan hayvanlar, sihirli eşyalar, zaman yolculuğu vb.). Masal ve fantastik metinlerde kurgu, anı ve gezi yazısında gerçeklik ağır basar; roman ve öyküde ikisi bir arada bulunabilir."
q, t = yapici(K, ILKE, "gerçek ve kurgusal unsurlar", D, V)
om = lambda z, v, g, tam, kis, tur="resim": M(z, tur, R + D[v].strip(), g, tam, kis, "Yanıt yok.", **W(v))
S = []
S.append(q("K", ["kartlar"], "V01", "", "<b>Görseldeki kartlardan çift numaralı olanlarla ilgili hangisi doğrudur?</b>",
  ["Gerçek varlıklara olağanüstü özellikler eklenerek kurgusal unsurlar oluşturulmuştur.", "Hepsi gerçek hayatta görülebilir.", "Tek numaralı kartlardan farkları yoktur.", "Hepsi bilimsel bilgi içerir."], "Konuşan kedi vb.",
  {"B": "Ters.", "C": "Fark var.", "D": "Değil."}, "K1 kart kurgu"))
S.append(q("O", ["iki panel"], "V02", "", "<b>İki panel karşılaştırıldığında sağ paneldeki öyküyü kurgusal yapan unsurlar hangileridir?</b>",
  ["Uçan halı ve konuşan kedi", "Pazar tezgâhı ve anne", "Mahalle ve Ali", "Alışveriş ve sebzeler"], "Olağanüstü.",
  {"B": "Gerçek.", "C": "Gerçek.", "D": "Gerçek."}, "K2 panel karşılaştırma"))
S.append(q("Z", ["sütun"], "V03", "", "<b>Grafiğe göre aşağıdakilerden hangisi <u>söylenemez</u>?</b>",
  ["Kitapta en çok kullanılan kurgusal unsur sihirli eşyadır.", "Zaman yolculuğu en az kullanılan unsurdur.", "Konuşan hayvan sayısı, uçan varlık ile dev/cüce toplamından fazladır.", "Kitapta toplam 28 kurgusal unsur vardır."], "Konuşan hayvan 12.",
  {"B": "1.", "C": "12>8.", "D": "28."}, "K3 grafik olumsuz", tur="grafikli"))
S.append(q("K", ["uzay"], "V04", "\"Astronot, Ay'ın tozlu yüzeyinde gezgin araçla ilerlerken bir kraterin ardından üç gözlü yeşil bir uzaylının el salladığını gördü.\"", "<b>Bu metindeki gerçek ve kurgusal unsurlar sırasıyla hangisidir?</b>",
  ["Ay'ın tozlu yüzeyi ve gezgin araç – üç gözlü uzaylı", "Üç gözlü uzaylı – astronot", "Krater – Ay yüzeyi", "Gezgin araç – astronot"], "Bilgi/hayal.",
  {"B": "Ters.", "C": "İkisi gerçek.", "D": "İkisi gerçek."}, "K4 metinde ayırt"))
S.append(q("O", ["pasta"], "V05", "", "<b>Grafiğe göre tarihî romanla ilgili en doğru yorum hangisidir?</b>",
  ["Roman gerçek tarihî olaylardan yararlanmakla birlikte olayların büyük kısmı yazarın kurgusudur.", "Romandaki her olay gerçektir.", "Romanda hiç gerçek olay yoktur.", "Romandaki kişilerin tamamı gerçektir."], "%40/%45.",
  {"B": "Değil.", "C": "Ters.", "D": "%15 kurgu."}, "K5 pasta yorum", tur="grafikli"))
S.append(q("Z", ["pano"], "V06", "\"(1) Güneş doğudan doğar. (2) Bir sincap, ormanın kralı seçildi. (3) Ankara, Türkiye'nin başkentidir. (4) Ayakkabılar kendi kendine dans etti.\"", "<b>Emre bu cümleleri panoya yerleştirirse sihirli değnek sütununa hangileri gelir?</b>",
  ["2 ve 4", "1 ve 3", "1 ve 2", "3 ve 4"], "Olağanüstü.",
  {"B": "Gerçek.", "C": "1 gerçek.", "D": "3 gerçek."}, "K6 sınıflandırma"))
S.append(q("K", ["dev"], "V07", "", "<b>Görseldeki sahne bir masalda anlatılırsa hangi unsur kurgusal olur?</b>",
  ["Evden büyük elma ve devasa ağaç", "Normal boyda ev", "Can ve Elif'in bahçede olması", "Bahçede ağaç bulunması"], "Abartılı boy.",
  {"B": "Gerçek.", "C": "Gerçek.", "D": "Gerçek."}, "K7 görsel kurgu"))
S.append(q("O", ["gruplu"], "V09", "", "<b>Grafiğe göre aşağıdakilerden hangisi doğrudur?</b>",
  ["Anı türünde kurgusal unsur yoktur; masalda kurgu ağır basar.", "Masalda gerçek unsurlar kurgusallardan fazladır.", "Öyküde hiç gerçek unsur yoktur.", "Üç türde de kurgu ağır basar."], "Anı 0, masal 9.",
  {"B": "Ters.", "C": "7.", "D": "Değil."}, "K8 gruplu tür", tur="grafikli"))
S.append(q("Z", ["zaman makinesi"], "V10", "\"Bilimci ışıklı halkanın düğmesine bastı; Defne bir anda kendini beş yüz yıl önceki bir kalenin surlarında buldu. Surlar, tarih kitaplarında okuduğu gibi kalın taşlardan örülmüştü.\"\n\nI. Zaman yolculuğu kurgusaldır.\nII. Eski kalelerin kalın taşlardan örülmesi gerçek bir bilgidir.\nIII. Metinde hiç gerçek unsur yoktur.", "<b>Yargılardan hangileri doğrudur?</b>",
  ["I ve II", "Yalnız I", "I ve III", "II ve III"], "III yanlış.",
  {"B": "II de.", "C": "III yanlış.", "D": "III yanlış."}, "K9 öncüllü"))
S.append(q("K", ["kapaklar"], "V11", "", "<b>Kapaklara göre gerçekliğin en ağır bastığı iki tür hangisidir?</b>",
  ["Gezi yazısı ve anı", "Fantastik ve bilimkurgu", "Fantastik ve anı", "Bilimkurgu ve gezi yazısı"], "1 ve 3.",
  {"B": "Kurgu.", "C": "Fantastik.", "D": "Bilimkurgu."}, "K10 tür-gerçeklik"))
S.append(q("O", ["çizgi"], "V12", "", "<b>Grafiğe göre öyküde kurgusal unsurların yoğunlaştığı bölüm ve öykünün yapısıyla ilgili hangisi söylenebilir?</b>",
  ["Kurgu, 41-50. sayfalarda en yoğundur; öykü gerçekçi başlamış, olağanüstü olaylar sona doğru yoğunlaşmıştır.", "Öykü baştan sona aynı oranda kurgusaldır.", "En çok kurgu ilk 10 sayfadadır.", "Öyküde hiç kurgusal unsur yoktur."], "0→6.",
  {"B": "Değil.", "C": "0.", "D": "Var."}, "K11 çizgi yoğunluk", tur="grafikli"))
S.append(q("Z", ["belgesel"], "V13", "", "<b>İki panel arasındaki farkla ilgili hangisi doğrudur?</b>",
  ["Soldaki belgesel gerçeği yansıtır; sağdaki çizgi film gerçek bir aracı olağanüstü özellikle kurgulamıştır.", "İkisi de tamamen kurgusaldır.", "Soldaki kurgusal, sağdaki gerçektir.", "İkisi de aynı türdedir."], "Kanatlı traktör.",
  {"B": "Sol gerçek.", "C": "Ters.", "D": "Farklı."}, "K12 belgesel-çizgi film"))
S.append(q("K", ["müze"], "V14", "", "<b>Rehberin iki vitrini karşılaştırırken vurgulaması gereken fark hangisidir?</b>",
  ["Birinci vitrin gerçek bir tarihî olayı, ikinci vitrin hayal ürünü bir varlığı canlandırır.", "İki vitrin de gerçek olayları gösterir.", "İki vitrin de masal kahramanlarını gösterir.", "Birinci vitrin hayal ürünüdür."], "Savaş/canavar.",
  {"B": "Değil.", "C": "Değil.", "D": "Ters."}, "K13 müze karşılaştırma"))
S.append(t("O", ["olumsuz"], "<b>Aşağıdaki cümlelerin hangisinde kurgusal bir unsur <u>yoktur</u>?</b>",
  ["Kardeşim her sabah okula bisikletiyle gider.", "Ayı, ormandaki hayvanlara bir mektup yazdı.", "Bulutların üstündeki şatoda bir dev yaşıyordu.", "Sihirli kalem, çizdiği her şeyi gerçeğe dönüştürüyordu."], "Gerçek.",
  {"B": "Kurgu.", "C": "Kurgu.", "D": "Kurgu."}, "K14 olumsuz kurgu yok"))
S.append(t("Z", ["anı"], "\"1999 depreminde İzmit'teydim. O gece evimizin duvarları çatladı; sabah olunca mahallece parka toplandık.\"\n\n<b>Bu metinle ilgili hangisi doğrudur?</b>",
  ["Yaşanmış olayları aktaran bir anıdır; gerçek unsurlar ağır basar.", "Masal türündedir.", "Tamamen kurgusaldır.", "Bilimkurgu öğeleri içerir."], "Anı.",
  {"B": "Değil.", "C": "Ters.", "D": "Değil."}, "K15 anı gerçeklik"))
S.append(t("K", ["karma"], "\"Galata Kulesi'nin tepesine çıkan Hezarfen Ahmet Çelebi, kanatlarını takıp Üsküdar'a uçtu ve yolda martılarla sohbet etti.\"\n\n<b>Bu cümlede kurgusal olduğu kesin olan unsur hangisidir?</b>",
  ["Martılarla sohbet etmesi", "Galata Kulesi", "Üsküdar", "Hezarfen Ahmet Çelebi"], "Konuşan kuş.",
  {"B": "Gerçek.", "C": "Gerçek.", "D": "Tarihî kişi."}, "K16 kesin kurgu"))
S.append(t("O", ["katkı"], "<b>Bir yazarın tarihî bir romanda gerçek olaylara kurgusal kişiler eklemesinin amacı en çok hangisidir?</b>",
  ["Tarihi daha canlı ve ilgi çekici kılmak", "Okuru tarihî gerçekler konusunda yanıltmak", "Romanı kısaltmak", "Tarih kitabı yazmak"], "Canlılık.",
  {"B": "Değil.", "C": "Değil.", "D": "Değil."}, "K17 kurgunun işlevi"))
S.append(t("Z", ["tür"], "<b>Aşağıdaki türlerin hangisinde kurgusal unsurlara yer verilmesi <u>beklenmez</u>?</b>",
  ["Haber", "Masal", "Fabl", "Bilimkurgu öyküsü"], "Gerçek.",
  {"B": "Beklenir.", "C": "Beklenir.", "D": "Beklenir."}, "K18 türde kurgu"))
S.append(t("K", ["olabilirlik"], "\"Can, okul yolunda bir kedi yavrusu buldu ve onu eve götürüp bakmaya başladı.\"\n\n<b>Bu cümleyle ilgili hangisi doğrudur?</b>",
  ["Hayatta olabilecek bir olay anlattığı için gerçekçi bir unsurdur.", "Olağanüstü bir olay anlatır.", "Konuşan hayvan içerir.", "Sihirli bir eşyadan söz eder."], "Olabilir.",
  {"B": "Değil.", "C": "Değil.", "D": "Değil."}, "K19 gerçekçi olay"))
S.append(t("O", ["uzun şıklı"], "<b>Okuduğu bir metindeki gerçek ve kurgusal unsurları ayırt edecek öğrencinin izlemesi gereken en uygun yol hangisidir?</b>",
  ["Metindeki kişi, yer, olay ve varlıkları listeler; her birinin gerçek hayatta var olup olmadığını ya da olup olamayacağını kendi bilgisi ve güvenilir kaynaklarla sınar; olağanüstü özellikleri kurgusal, gerçekle örtüşenleri gerçek olarak işaretler.", "Metindeki her şeyi gerçek kabul eder.", "Yalnızca kahramanın adına bakar.", "Metnin türünü dikkate almadan rastgele seçer."], "Süreç.",
  {"B": "Eleştirisiz.", "C": "Eksik.", "D": "Rastgele."}, "K20 ayırt etme yolu"))
O = []
O.append(om("K", "V08", [("a", "Tabloya iki gerçek ve iki kurgusal cümle yazınız.", "Uygun", 8), ("b", "Bir kurgusal cümleyi gerçekçi hâle getiriniz.", "Uygun", 4)], "a ve b doğru: 12 puan.", "a 8; b 4."))
O.append(om("O", "V15", [("a", "Can'ın kitabında birleştirdiği iki kaynağı açıklayınız.", "Gerçek olay ve hayal", 6), ("b", "Bu birleşimin hangi metin türlerinde görülebileceğini yazınız.", "Roman, öykü", 6)], "a ve b doğru: 12 puan.", "a 6; b 6."))
O.append(om("O", "V13", [("a", "İki paneldeki gerçek ve kurgusal unsurları yazınız.", "Traktör/kanatlı traktör", 6), ("b", "Sağ panelin hangi tür bir metinde kullanılabileceğini belirtiniz.", "Masal, fantastik", 6)], "a ve b doğru: 12 puan.", "a 6; b 6."))
O.append(om("Z", "V09", [("a", "Her türün gerçek ve kurgusal unsur sayılarını karşılaştırınız.", "Masal kurgu, öykü gerçek ağırlıklı, anı gerçek", 6), ("b", "Anıda neden kurgusal unsur bulunmadığını açıklayınız.", "Yaşanmış olay", 5)], "a ve b doğru: 11 puan.", "a 6; b 5.", tur="grafik"))
O.append(M("Z", "metin", "Okulunuzda geçen gerçekçi bir olayla başlayan, ardından en az iki kurgusal unsur eklenen kısa bir öykü yazınız. Öykünün altına kullandığınız gerçek ve kurgusal unsurları iki ayrı liste hâlinde yazınız ve kurgusal unsurları neden eklediğinizi açıklayınız.",
  [], "Ölçütlerin tamamı: 53 puan.", "Gerçekçi başlangıç (10); iki kurgusal unsur (14); listeler (14); açıklama ve yazım (15).", "Metin yok.",
  puan=53, beklenen="Gerçek ve kurgusal unsurları ayrılmış öykü.", cevap_mm=140))
bitir(8, K, MET, H, "T8_3_24", "Gerçek ve kurgusal unsurlar", S, O, kok)
