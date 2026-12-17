"""6 · T.Y.6.22 · Yazma sürecine yönelik öz yansıtma yapabilme/kendini uyarlayabilme · Test 01 (20) + OYSS 01 (5)."""
import sys; sys.path.insert(0, "/mnt/project-files/ortaokul_turkce/_calisma/gen5")
from ortak5 import *
K = "T.Y.6.22"; MET = "Yazma sürecine yönelik öz yansıtma yapabilme/kendini uyarlayabilme"
H = "1-3. Tema · 1-18. hafta · yazma sürecine öz yansıtma"
ETIKETLI = {"V04": None}
TARIF = {
 "V01": "Defne masada mavi klasörde üç yazı: soldan sağa giderek uzayan satırlar; üstte sağa yükselen yeşil ok.",
 "V02": "Çizgi grafik, dört yazı: yazım-noktalama hatası 12, 9, 7, 4; yeni sözcük 2, 4, 5, 8.",
 "V03": "Rubrik: satırlarda başlık bandı, paragraf blokları, kalem, noktalama simgeleri; sütunlarda tohum, fidan, ağaç, meyveli ağaç; işaretli hücreler 3, 2, 4, 1.",
 "V04": "Üç numaralı panel: Ali boş kâğıda bakıyor, başında karalama; Ali'nin yanında buruşuk kâğıtlarla dolu çöp kutusu; Ali duvardaki kümeleme planına bakarak yazıyor.",
 "V05": "Dört haftalık takvim kartı, her birinde kalem ve 1, 2, 2, 3 yıldız; dördüncü kartta hedef bayrağı; yanında Zeynep.",
}
kok, SET, V, W = kur(6, K, TARIF, ETIKETLI)
R = "Görseli inceleyiniz.\n\n"
PF = "Görselde Defne masasında yazı dosyasını (portfolyosunu) açmıştır. Dosyada eylül, ekim ve kasım aylarında yazdığı üç yazı soldan sağa sıralanmıştır; yazılar sağa doğru giderek daha fazla satırdan oluşur. Yazıların üstünde sağa doğru yükselen yeşil bir ok vardır.\n\n"
GR = "Grafikte Can'ın dört yazısındaki yazım-noktalama hatası sayısı (12, 9, 7, 4) ve kullandığı yeni sözcük sayısı (2, 4, 5, 8) verilmiştir."
RB = "Görselde Elif'in kendi yazısı için doldurduğu öz değerlendirme rubriği vardır. Satırlarda dört ölçüt (başlık, paragraf düzeni, sözcük seçimi, noktalama), sütunlarda dört düzey (1 tohum, 2 fidan, 3 ağaç, 4 meyveli ağaç) bulunur. Elif'in işaretlediği düzeyler sırasıyla şöyledir: başlık 3, paragraf düzeni 2, sözcük seçimi 4, noktalama 1.\n\n"
ZA = "Görselde Ali'nin yazma sürecinde yaşadığı üç an numaralı panellerle gösterilmiştir: 1. panelde boş kâğıda bakmaktadır, başında karalama bulutu vardır. 2. panelde yanındaki çöp kutusu buruşturulup atılmış kâğıtlarla doludur. 3. panelde duvardaki kümeleme planına bakarak yazmaktadır.\n\n"
TK = "Görselde Zeynep'in dört haftalık yazma takvimi vardır. Her hafta bir karttır; kartlarda kalem simgesi ve sırasıyla 1, 2, 2 ve 3 yıldız vardır. Dördüncü haftanın kartının üstünde hedef bayrağı bulunmaktadır.\n\n"
S = []
S.append(Q("K", ["görselli", "portfolyo"], "resim", R + PF + "<b>Defne'nin dosyasını incelemesinin yazma sürecine en önemli katkısı hangisidir?</b>",
  ["Zaman içindeki gelişimini görüp güçlü ve geliştirmesi gereken yönlerini fark etmesi", "Yazılarını arkadaşlarına göstermesi", "Klasörünü düzenli tutması", "Eski yazılarını ezberlemesi"], "A", "Öz yansıtma gelişimi izlemeyi gerektirir.", "Aylara göre yazılar ve yükselen ok.", "Doğru cevap A'dır.",
  {"B": "Doğru ama ilgisiz: amaç değildir.", "C": "Doğru ama ilgisiz: biçimseldir.", "D": "Doğru ama ilgisiz: amaç değildir."}, beceri="öz yansıtma amacı", mantik="K1 amaç", **V("V01")))
S.append(Q("O", ["görselli", "portfolyo", "öncüllü"], "resim", R + PF + "I. Defne'nin yazıları zamanla uzamıştır.\nII. Yeşil ok, Defne'nin gelişme gösterdiğini simgeler.\nIII. Defne'nin kasım yazısında hiç yazım yanlışı olmadığı kesindir.\n\n<b>Numaralanmış yargılardan hangileri görselle desteklenir?</b>",
  ["I ve II", "Yalnız III", "I ve III", "I, II ve III"], "A", "Görselde kesin olarak görülenler değerlendirilir.", "Satır artışı ve ok görünür; yanlışlar görünmez.", "Doğru cevap A'dır.",
  {"B": "Aşırı genelleme: görselde yoktur.", "C": "Aşırı genelleme: III kesin değildir.", "D": "Aşırı genelleme: III kesin değildir."}, beceri="öncül değerlendirme", mantik="K3 öncül", sabit_sira=True, **V("V01")))
S.append(Q("Z", ["grafikli", "gelişim"], "grafik", GR + "\n\n<b>Grafiğe göre Can'ın yazılarındaki değişim hangisinde doğru verilmiştir?</b>",
  ["Hataları azalmış, yeni sözcük kullanımı artmıştır.", "Hataları artmış, yeni sözcük kullanımı azalmıştır.", "Her ikisi de artmıştır.", "Her ikisi de azalmıştır."], "A", "İki çizginin yönü karşılaştırılır.", "Hata 12→4, sözcük 2→8.", "Doğru cevap A'dır.",
  {"B": "Ters ilişki: yönler ters.", "C": "Görsel yanlış okunmuş: hata azalmıştır.", "D": "Görsel yanlış okunmuş: sözcük artmıştır."}, beceri="grafik okuma", mantik="K15 değişim", **V("V02")))
S.append(Q("K", ["grafikli", "hesap"], "grafik", GR + "\n\n<b>Can'ın 1. yazıdan 4. yazıya hata sayısı kaç azalmış, yeni sözcük sayısı kaç artmıştır?</b>",
  ["8 azalmış - 6 artmış", "4 azalmış - 8 artmış", "12 azalmış - 2 artmış", "6 azalmış - 8 artmış"], "A", "İlk ve son değerler arasındaki fark bulunur.", "12 − 4 = 8; 8 − 2 = 6.", "Doğru cevap A'dır.",
  {"B": "Görsel yanlış okunmuş: son değerler alınmıştır.", "C": "Görsel yanlış okunmuş: ilk değerler alınmıştır.", "D": "İşlem hatası: farklar karışmıştır."}, beceri="grafik hesap", mantik="K16 hesap", **V("V02")))
S.append(Q("O", ["grafikli", "öncüllü"], "grafik", GR + "\n\nI. 2. yazıdan 3. yazıya hata sayısı 2 azalmıştır.\nII. 4. yazıda yeni sözcük sayısı ilk kez hata sayısını geçmiştir.\nIII. 3. yazıda hata ve yeni sözcük sayıları eşittir.\n\n<b>Numaralanmış yargılardan hangileri doğrudur?</b>",
  ["I ve II", "Yalnız III", "II ve III", "I, II ve III"], "A", "Ardışık farklar karşılaştırılır.", "9 − 7 = 2; 8 > 4 ilk kez; 3. yazıda 7 ve 5.", "Doğru cevap A'dır.",
  {"B": "Görsel yanlış okunmuş: 7 ≠ 5.", "C": "Görsel yanlış okunmuş: III yanlıştır.", "D": "Görsel yanlış okunmuş: III yanlıştır."}, beceri="grafik öncül", mantik="K14 öncül grafik", sabit_sira=True, **V("V02")))
S.append(Q("Z", ["görselli", "rubrik"], "resim", R + RB + "<b>Rubriğe göre Elif'in bir sonraki yazısında öncelikle geliştirmesi gereken ölçüt hangisidir?</b>",
  ["Noktalama", "Sözcük seçimi", "Başlık", "Paragraf düzeni"], "A", "En düşük düzey önceliklidir.", "Noktalama 1 (tohum).", "Doğru cevap A'dır.",
  {"B": "Görsel yanlış okunmuş: en yüksek düzeydir.", "C": "Görsel yanlış okunmuş: 3'tür.", "D": "Görsel yanlış okunmuş: 2'dir, ikinci önceliktir."}, beceri="rubrik yorumu", mantik="K9 rubrik", **V("V03")))
S.append(Q("K", ["görselli", "rubrik", "uzun şıklı"], "resim", R + RB + "<b>Elif'in rubriğe dayanarak yazdığı en uygun öz yansıtma notu hangisidir?</b>",
  ["Sözcük seçimimde çok iyiyim; ancak noktalamada zorlanıyorum. Bir sonraki yazımda her cümleyi bitirince noktalamayı kontrol edeceğim.", "Yazım her yönüyle mükemmel, hiçbir şeyi değiştirmeme gerek yok.", "Yazım çok kötü, hiçbir konuda başarılı değilim; yazmayı bırakmalıyım.", "Başlığım en zayıf yönüm, bu yüzden bir dahaki sefere başlık yazmayacağım."], "A", "Öz yansıtma güçlü-zayıf yön ve uyarlama planı içerir.", "Sözcük 4, noktalama 1.", "Doğru cevap A'dır.",
  {"B": "Ters ilişki: düşük düzeyler vardır.", "C": "Aşırı genelleme: güçlü yönler vardır.", "D": "Görsel yanlış okunmuş: başlık 3'tür."}, beceri="öz yansıtma notu", mantik="K10 not", **V("V03")))
S.append(Q("O", ["görselli", "rubrik", "olumsuz"], "resim", R + RB + "<b>Rubriğe göre aşağıdakilerden hangisi söylenemez?</b>",
  ["Elif paragraf düzeninde en üst düzeye ulaşmıştır.", "Elif sözcük seçiminde en üst düzeydedir.", "Elif'in başlık düzeyi noktalama düzeyinden yüksektir.", "Elif dört ölçütü de kendisi değerlendirmiştir."], "A", "Paragraf düzeni 2'dir.", "En üst düzey 4'tür.", "Doğru cevap A'dır.",
  {"B": "Görsel yanlış okunmuş: doğrudur.", "C": "Görsel yanlış okunmuş: 3 > 1.", "D": "Görsel yanlış okunmuş: doğrudur."}, beceri="olumsuz yargı", mantik="K4 olumsuz", **V("V03")))
S.append(Q("Z", ["görselli", "sorun-çözüm"], "resim", R + ZA + "<b>Ali'nin 1. ve 2. panellerde yaşadığı sorunlar sırasıyla hangisidir?</b>",
  ["Yazmaya başlayamamak - yazdığını beğenmeyip vazgeçmek", "Konuyu bilmemek - kâğıdın bitmesi", "Kalemini kaybetmek - masasını düzenlemek", "Sıkılmak - çok hızlı yazmak"], "A", "Sorunlar panellerdeki ipuçlarından belirlenir.", "Boş kâğıt ve karalama; buruşuk kâğıtlar.", "Doğru cevap A'dır.",
  {"B": "Görsel yanlış okunmuş: dayanaksızdır.", "C": "Görsel yanlış okunmuş: dayanaksızdır.", "D": "Görsel yanlış okunmuş: dayanaksızdır."}, beceri="sorun belirleme", mantik="K2 sorun", **V("V04")))
S.append(Q("K", ["görselli", "sorun-çözüm", "bağlam"], "resim", R + ZA + "<b>3. panelde Ali'nin sorununu çözmek için kendini nasıl uyarladığı hangisinde doğru verilmiştir?</b>",
  ["Yazmadan önce kümeleme yaparak düşüncelerini planlamıştır.", "Yazmayı tamamen bırakmıştır.", "Arkadaşının yazısını kopyalamıştır.", "Daha çok kâğıt almıştır."], "A", "Uyarlama, stratejiyi değiştirmektir.", "Duvardaki kümeleme planı.", "Doğru cevap A'dır.",
  {"B": "Ters ilişki: yazmaya devam etmektedir.", "C": "Doğru ama ilgisiz: dayanaksızdır.", "D": "Doğru ama ilgisiz: çözüm değildir."}, beceri="uyarlama", mantik="K7 uyarlama", baglam=True, **V("V04")))
S.append(Q("O", ["görselli", "sorun-çözüm", "uzun şıklı"], "resim", R + ZA + "<b>Ali'nin 2. paneldeki sorunu bir daha yaşamaması için en uygun öz yansıtma kararı hangisidir?</b>",
  ["Taslağın ilk denemede kusursuz olmak zorunda olmadığını kabul edip yazdıklarımı atmak yerine sonradan düzelteceğim.", "Beğenmediğim her kâğıdı hemen atarak daha hızlı ilerleyeceğim.", "Yazı yazarken hiç düşünmeden, aklıma ne gelirse onu yazıp hemen teslim edeceğim.", "Bir dahaki sefere yazı ödevini yapmayacağım."], "A", "Taslak düzeltilerek gelişir.", "Buruşuk kâğıtlar vazgeçmeyi gösterir.", "Doğru cevap A'dır.",
  {"B": "Ters ilişki: sorunu sürdürür.", "C": "Eksik adım: gözden geçirme yoktur.", "D": "Ters ilişki: kaçınmadır."}, beceri="öz yansıtma kararı", mantik="K11 karar", **V("V04")))
S.append(Q("Z", ["görselli", "hedef takvimi"], "resim", R + TK + "<b>Takvime göre Zeynep'in yıldız sayısı hangi haftalar arasında değişmemiştir?</b>",
  ["2. ve 3. hafta", "1. ve 2. hafta", "3. ve 4. hafta", "1. ve 4. hafta"], "A", "Ardışık değerler karşılaştırılır.", "2 ve 2.", "Doğru cevap A'dır.",
  {"B": "Görsel yanlış okunmuş: 1→2.", "C": "Görsel yanlış okunmuş: 2→3.", "D": "Görsel yanlış okunmuş: 1 ve 3."}, beceri="takvim okuma", mantik="K5 takvim", sabit_sira=True, **V("V05")))
S.append(Q("K", ["görselli", "hedef takvimi", "bağlam"], "resim", R + TK + "Zeynep, 3. haftanın sonunda yıldız sayısının artmadığını fark etmiş ve 4. hafta yazmadan önce bir plan hazırlamaya karar vermiştir.\n\n<b>Zeynep'in bu davranışı hangi beceriyi gösterir?</b>",
  ["Öz yansıtma yaparak çalışma biçimini uyarlama", "Hedefinden vazgeçme", "Başkalarıyla yarışma", "Yazılarını ezberleme"], "A", "Durumu fark edip yöntemi değiştirmek uyarlamadır.", "4. haftada 3 yıldız ve hedef bayrağı.", "Doğru cevap A'dır.",
  {"B": "Ters ilişki: hedefe ulaşmıştır.", "C": "Doğru ama ilgisiz: dayanaksızdır.", "D": "Doğru ama ilgisiz: dayanaksızdır."}, beceri="uyarlama", mantik="K12 hedef", baglam=True, **V("V05")))
T1 = "Can, yazısını bitirdikten sonra kendine şu soruları sormuştur: \"Yazımda en çok neyi beğendim? Nerede zorlandım? Bir dahaki sefere neyi farklı yapacağım?\""
S.append(Q("O", ["metin", "bağlam"], "metin", T1 + "\n\n<b>Can'ın bu sorularla yaptığı çalışma hangisidir?</b>",
  ["Yazma sürecine yönelik öz yansıtma", "Yazısını paylaşma", "Yazısı için kaynak tarama", "Yazısının başlığını belirleme"], "A", "Kendini sorgulamak öz yansıtmadır.", "Beğendim, zorlandım, farklı yapacağım.", "Doğru cevap A'dır.",
  {"B": "Sıra hatası: yayımlamadır.", "C": "Sıra hatası: hazırlıktır.", "D": "Doğru ama ilgisiz: başlık değildir."}, beceri="öz yansıtma tanıma", mantik="K6 tanıma", sabit_sira=True, baglam=True))
T2 = "(I) Bu yazımda girişi çok iyi yazdığımı düşünüyorum. (II) Gelişme bölümünde örnek kullanmayı unuttum. (III) Arkadaşım Elif benden daha güzel yazıyor. (IV) Bir sonraki yazımda her paragrafa en az bir örnek ekleyeceğim."
S.append(Q("Z", ["metin", "öncüllü"], "metin", T2 + "\n\n<b>Numaralanmış cümlelerden hangisi öz yansıtma notuna uygun değildir?</b>",
  ["III", "I", "II", "IV"], "A", "Öz yansıtma kendi sürecine odaklanır.", "III başkasıyla kıyaslamadır.", "Doğru cevap A'dır.",
  {"B": "Ters ilişki: güçlü yöndür.", "C": "Ters ilişki: zayıf yöndür.", "D": "Ters ilişki: uyarlama planıdır."}, beceri="uygun olmayan not", mantik="K17 uygunsuz"))
T3 = "Yazar, her yazısını bitirdiğinde kısa bir mola verir ve yazdıklarına bir yabancının gözüyle bakar. Böylece hatalarını daha kolay görür, bir sonraki yazısında aynı hataya düşmez. Kendi yazısını sorgulamayan yazar, hep aynı yerde kalır."
S.append(Q("K", ["metin", "ana fikir"], "metin", T3 + "\n\n<b>Bu metnin ana fikri hangisidir?</b>",
  ["Yazar, yazısını sorgulayıp değerlendirdiğinde gelişir.", "Yazarlar sık sık mola vermelidir.", "Yabancılar yazıları daha iyi değerlendirir.", "Hatasız yazı yazmak imkânsızdır."], "A", "Metin öz değerlendirmenin gelişime katkısını anlatır.", "'Sorgulamayan yazar hep aynı yerde kalır.'", "Doğru cevap A'dır.",
  {"B": "Dar kapsam: yardımcı fikirdir.", "C": "Doğru ama ilgisiz: benzetmedir.", "D": "Doğru ama ilgisiz: dayanaksızdır."}, beceri="ana fikir", mantik="K13 ana fikir", sabit_sira=True))
T4 = "Deniz, son üç yazısında öğretmeninin \"paragraflar arası geçiş zayıf\" notunu almıştır."
S.append(Q("O", ["metin", "bağlam", "uzun şıklı"], "metin", T4 + "\n\n<b>Deniz'in kendini uyarlaması için en uygun plan hangisidir?</b>",
  ["Bağlantı ifadelerinden (bunun yanında, ayrıca, sonuç olarak) bir liste hazırlayıp yeni yazısında paragraf başlarında kullanmak ve yazıyı bitirince geçişleri yeniden okumak", "Paragraf sayısını azaltıp bütün yazıyı tek paragraf hâline getirmek", "Öğretmenin notunu görmezden gelip aynı biçimde yazmaya devam etmek", "Yazılarını daha kısa tutarak öğretmenin daha az not almasını sağlamak"], "A", "Uyarlama tespit edilen soruna yönelik somut adımdır.", "Geçiş sorunu için bağlantı ifadeleri.", "Doğru cevap A'dır.",
  {"B": "Ters ilişki: düzen bozulur.", "C": "Ters ilişki: uyarlama yoktur.", "D": "Doğru ama ilgisiz: sorun çözülmez."}, beceri="uyarlama planı", mantik="K18 plan", baglam=True))
T5 = "Öz yansıtma sorusu: \"Bu yazıyı yazarken hangi aşamada en çok zaman harcadım ve neden?\""
S.append(Q("Z", ["metin", "bağlam"], "metin", T5 + "\n\n<b>Bu soruya verilmiş en uygun yanıt hangisidir?</b>",
  ["Planlamada çok zaman harcadım; çünkü konuyla ilgili fikirlerimi sıralamakta zorlandım.", "Yazım çok güzel oldu.", "Öğretmenim yazımı beğendi.", "Yazmayı hiç sevmem."], "A", "Yanıt soruya doğrudan karşılık vermelidir.", "Aşama ve neden birlikte.", "Doğru cevap A'dır.",
  {"B": "Doğru ama ilgisiz: soruyu yanıtlamaz.", "C": "Doğru ama ilgisiz: başkasının görüşüdür.", "D": "Doğru ama ilgisiz: soruyu yanıtlamaz."}, beceri="soruya uygun yanıt", mantik="K19 yanıt", baglam=True))
T6 = "Ece, öz yansıtma defterine her yazısından sonra üç sütunlu bir tablo doldurmaktadır: \"Başardım\", \"Zorlandım\", \"Deneyeceğim\"."
S.append(Q("K", ["metin", "çıkarım"], "metin", T6 + "\n\n<b>\"Deneyeceğim\" sütununa yazılabilecek en uygun not hangisidir?</b>",
  ["Bir sonraki yazımda betimleme yaparken beş duyuyu da kullanacağım.", "Yazımın başlığı çok güzeldi.", "Sonuç paragrafını yazarken zorlandım.", "Yazımı zamanında bitirdim."], "A", "'Deneyeceğim' gelecek için plandır.", "Gelecekte yapılacak somut eylem.", "Doğru cevap A'dır.",
  {"B": "Karıştırılan kavram: Başardım sütunudur.", "C": "Karıştırılan kavram: Zorlandım sütunudur.", "D": "Karıştırılan kavram: Başardım sütunudur."}, beceri="sütuna uygun not", mantik="K20 sütun"))
S.append(Q("K", ["görselli", "portfolyo", "bağlam"], "resim", R + PF + "Defne, kasım yazısını eylül yazısıyla karşılaştırınca yazılarının uzadığını ama bazı paragraflarda aynı düşünceyi tekrar ettiğini fark etmiştir.\n\n<b>Defne'nin bu fark edişten sonra yapması en uygun olan hangisidir?</b>",
  ["Bir sonraki yazısında her paragrafa yeni bir düşünce ayırmayı hedeflemek", "Yazılarını yeniden kısaltıp eylüldeki gibi yazmak", "Dosyasını kapatıp bir daha bakmamak", "Uzun yazmanın her zaman daha iyi olduğunu düşünmek"], "A", "Fark edilen soruna yönelik hedef belirlenir.", "Uzunluk arttı ama tekrar var.", "Doğru cevap A'dır.",
  {"B": "Ters ilişki: gelişme geri alınır.", "C": "Ters ilişki: yansıtma bırakılır.", "D": "Aşırı genelleme: tekrar sorunu yok sayılır."}, beceri="hedef belirleme", mantik="K8 hedef", baglam=True, **V("V01")))
O = []
O.append(M("K", "grafik", GR,
  [("a", "Can'ın yazılarındaki iki değişimi sayılarla yazınız.", "Hata 12'den 4'e azalmış · yeni sözcük 2'den 8'e artmış", 6),
   ("b", "Can'ın gelişimini sürdürmesi için bir öz yansıtma hedefi yazınız.", "Örnek: Bir sonraki yazımda hatayı 2'ye indirip en az 10 yeni sözcük kullanacağım.", 6)],
  "a ve b doğru: 12 puan.", "a her değişim 3; b 6.", "Grafik okunamamış.", **W("V02")))
O.append(M("O", "resim", R + RB.strip(),
  [("a", "Elif'in en güçlü ve en zayıf ölçütünü düzeyleriyle yazınız.", "En güçlü: sözcük seçimi (4) · en zayıf: noktalama (1)", 6),
   ("b", "Elif'in en zayıf ölçütü için iki adımlı bir uyarlama planı yazınız.", "Örnek: Noktalama kurallarını tekrar etmek; yazıyı bitirince yalnız noktalamaya odaklanarak okumak", 6)],
  "a ve b doğru: 12 puan.", "a 6; b her adım 3.", "Rubrik okunamamış.", **W("V03")))
O.append(M("O", "resim", R + ZA.strip(),
  [("a", "Ali'nin yaşadığı iki sorunu ve bulduğu çözümü yazınız.", "Başlayamama, vazgeçme · çözüm: kümeleme ile planlama", 6),
   ("b", "Yazarken sizin de zorlandığınız bir anı ve bunu nasıl aştığınızı yazınız.", "Kişisel sorun ve çözüm", 6)],
  "a ve b doğru: 12 puan.", "a 6; b sorun 3, çözüm 3.", "Sorunlar belirlenememiş.", **W("V04")))
O.append(M("Z", "resim", R + TK.strip(),
  [("a", "Zeynep'in haftalara göre yıldız sayılarını ve değişmeyen haftaları yazınız.", "1, 2, 2, 3 · 2. ve 3. hafta", 5),
   ("b", "Kendiniz için dört haftalık bir yazma hedefi ve ölçütünü yazınız.", "Somut hedef ve ölçülebilir ölçüt", 6)],
  "a ve b doğru: 11 puan.", "a 5; b hedef 3, ölçüt 3.", "Takvim okunamamış.", **W("V05")))
O.append(M("Z", "metin", "Bu dönem yazdığınız yazılardan birini düşününüz. Bu yazının yazma sürecine yönelik bir öz yansıtma metni yazınız. Metninizde yazının konusunu, hangi aşamada zorlandığınızı ve nedenini, yazınızın iki güçlü yönünü, bir geliştirmeniz gereken yönünü ve bir sonraki yazınızda kendinizi nasıl uyarlayacağınızı somut adımlarla açıklayınız. Metniniz en az 8 cümle olsun.",
  [], "Ölçütlerin tamamı: 53 puan.", "Konu 4; zorlanılan aşama ve neden 10; iki güçlü yön 10; geliştirilecek yön 7; somut uyarlama adımları 11; en az 8 cümle 3; yazım-noktalama 8.", "Metin yazılmamış.",
  puan=53, beklenen="Zorlanılan aşama, güçlü ve geliştirilecek yönler ile somut uyarlama planı içeren en az 8 cümlelik öz yansıtma metni.", cevap_mm=120))
bitir(6, K, MET, H, "T6_Y22", "Yazmaya Öz Yansıtma", S, O, kok)
