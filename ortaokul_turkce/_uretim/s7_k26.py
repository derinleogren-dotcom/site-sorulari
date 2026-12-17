"""7 · T.K.7.26 · Konuşmada öz yansıtma · Test 01 (20) + OYSS 01 (5)."""
import sys; sys.path.insert(0, "/mnt/project-files/ortaokul_turkce/_calisma/gen5")
from ortak5 import *
K = "T.K.7.26"; MET = "Konuşma sürecine yönelik öz yansıtma yapabilme/kendini uyarlayabilme"
H = "1. Tema · konuşmada öz yansıtma"
ETIKETLI = {}
TARIF = {
 "V01": "Kendi konuşma kaydını izleme.", "V02": "Öz değerlendirme listesi.", "V03": "Önce–sonra sunum.",
 "V04": "Çizgi grafik: dört sunumda öz değerlendirme puanları.", "V05": "İki yıldız bir dilek.", "V06": "Hedef merdiveni.",
}
kok, SET, V, W = kur(7, K, TARIF, ETIKETLI)
R = "Görseli inceleyiniz.\n\n"
D = {k: "Görselde " + v + "\n\n" for k, v in {
"V01": "Ali masadaki ekranda kendi konuşma videosunu izlemektedir (ekranda konuşan Ali vardır); yanında not alacağı bir kâğıt bulunur.",
"V02": "beş satırlık bir öz değerlendirme listesi vardır; satır simgeleri göz (göz teması), ses dalgası (ses), saat (süre), el (jest), kâğıt (plan)dır; her satırda gülen, düşünceli ve üzgün üç yüz simgesinden biri daire içine alınmıştır.",
"V03": "iki kare vardır: 1. karede ilk sunumunda Can titremekte, alnında ter, elinde buruşmuş bir kâğıt, ses ölçerde iki basamak vardır; 2. karede üçüncü sunumunda Can dik durup gülümsemekte, elinde düzenli not kartları, ses ölçerde dört basamak vardır.",
"V04": "bir öğrencinin dört sunumundaki öz değerlendirme puanlarını (5 üzerinden) gösteren çizgi grafik vardır: göz teması (mavi) 2, 3, 4, 5; ses (turuncu) 3, 4, 2, 4.",
"V05": "panoda üç kart vardır: iki kartta yıldız ile göz ve ses simgeleri, üçüncü kartta ampul ve saat simgesi (geliştirilecek yön: süre) bulunur; Yusuf kartlara bakmaktadır.",
"V06": "beş basamaklı bir merdiven vardır; basamaklar aşağıdan yukarıya sırasıyla not kartı, göz teması, ses, jest ve mikrofon kullanımı hedeflerini temsil eder; ilk basamakta tik işareti vardır, Defne ikinci basamakta durmaktadır.",
}.items()}
ILKE = "Öz yansıtma; konuşmacının kendi konuşmasını kayıt, kontrol listesi ve geri bildirimle değerlendirip güçlü ve geliştirilecek yönlerini belirlemesi, yeni hedefler koyarak sonraki konuşmalarına uyarlamasıdır."
def q(z, kal, v, metin, kok_, o, veri, c, mantik, **k):
    return Q(z, ["görselli"] + kal, "resim", R + D[v] + metin + kok_, o, "A", ILKE, veri, "Doğru cevap A'dır.", c, beceri="öz yansıtma", mantik=mantik, **k, **V(v))
def gr(z, kal, kok_, o, veri, c, mantik, **k):
    return Q(z, ["grafikli"] + kal, "grafik", R + D["V04"] + kok_, o, "A", ILKE, veri, "Doğru cevap A'dır.", c, beceri="öz yansıtma", mantik=mantik, **k, **V("V04"))
def t(z, kal, kok_, o, veri, c, mantik, **k):
    return Q(z, ["metin"] + kal, "metin", kok_, o, "A", ILKE, veri, "Doğru cevap A'dır.", c, beceri="öz yansıtma", mantik=mantik, **k)
S = []
S.append(q("K", ["kayıt"], "V01", "", "<b>Ali'nin yaptığı çalışmanın amacı hangisidir?</b>",
  ["Kendi konuşmasını dışarıdan izleyerek güçlü ve zayıf yönlerini belirlemek", "Videoyu arkadaşlarıyla paylaşmak", "Konuşmasını ezberlemek", "Tableti denemek"], "Öz değerlendirme.",
  {"B": "Değil.", "C": "Değil.", "D": "Değil."}, "K1 kayıt amacı"))
S.append(q("O", ["not"], "V01", "", "<b>Ali'nin defterine alabileceği en yararlı not hangisidir?</b>",
  ["\"2. dakikada notlarıma bakarken göz temasını kesmişim; kartları daha iyi hazırlamalıyım.\"", "\"Video güzel çekilmiş.\"", "\"Kürsü kahverengiymiş.\"", "\"Konuşmam bitmiş.\""], "Somut + çözüm.",
  {"B": "Yüzeysel.", "C": "İlgisiz.", "D": "Bilgi yok."}, "K2 yararlı not"))
S.append(q("K", ["liste"], "V02", "", "<b>Öz değerlendirme listesindeki ölçütlerden hangisi konuşmanın hazırlık aşamasıyla ilgilidir?</b>",
  ["Plan", "Göz teması", "Ses", "Jest"], "Kâğıt.",
  {"B": "Sunum.", "C": "Sunum.", "D": "Sunum."}, "K3 hazırlık ölçütü"))
S.append(q("Z", ["öncüllü"], "V02", "I. Liste, konuşmacının kendini birden çok yönden değerlendirmesini sağlar.\nII. Her satırda yalnızca bir yüz simgesi seçilmiştir.\nIII. Liste, konuşmanın içeriğini değil yalnızca süresini ölçer.\n\n", "<b>Görsele göre numaralanmış yargılardan hangileri doğrudur?</b>",
  ["I ve II", "Yalnız I", "II ve III", "I, II ve III"], "Beş ölçüt; III yanlış.",
  {"B": "II de.", "C": "III yanlış.", "D": "III yanlış."}, "K4 öncüllü liste"))
S.append(q("O", ["gelişim"], "V03", "", "<b>İki kare karşılaştırıldığında Can'daki değişimi en iyi açıklayan ifade hangisidir?</b>",
  ["Önceki sunumlarını değerlendirip hazırlığını ve sesini geliştirmiştir.", "Sunum yapmaktan vazgeçmiştir.", "İlk sunumunda daha başarılıdır.", "Hiçbir değişiklik olmamıştır."], "Gelişim.",
  {"B": "Ters.", "C": "Ters.", "D": "Değişmiş."}, "K5 önce-sonra"))
S.append(q("Z", ["ipucu"], "V03", "", "<b>Can'ın kendini uyarladığını gösteren en somut ipucu hangisidir?</b>",
  ["Buruşmuş kâğıt yerine düzenli not kartları kullanması", "Alnının terlemesi", "Sahnede titremesi", "İlk sunumda ses ölçerin iki basamakta kalması"], "Değişen araç.",
  {"B": "İlk sunum.", "C": "İlk sunum.", "D": "İlk sunum."}, "K6 uyarlama ipucu"))
S.append(q("O", ["geri bildirim"], "V05", "", "<b>Yusuf'un bir sonraki konuşmasında öncelikle geliştirmesi gereken yön hangisidir?</b>",
  ["Süre kullanımı", "Göz teması", "Ses", "Jest"], "Ampul + saat.",
  {"B": "Yıldız.", "C": "Yıldız.", "D": "Yok."}, "K7 dilek kartı"))
S.append(q("K", ["yöntem"], "V05", "", "<b>\"İki yıldız bir dilek\" yönteminin öz yansıtmaya katkısı hangisidir?</b>",
  ["Konuşmacının hem güçlü yönlerini hem de geliştirmesi gereken bir yönü görmesini sağlaması", "Yalnızca hataları sıralaması", "Yalnızca övgü vermesi", "Konuşmacıyı puanlayıp sıralaması"], "Dengeli.",
  {"B": "Eksik.", "C": "Eksik.", "D": "Değil."}, "K8 yöntem katkısı"))
S.append(q("O", ["hedef"], "V06", "", "<b>Defne'nin şu anda üzerinde çalıştığı hedef hangisidir?</b>",
  ["Göz teması", "Not kartı hazırlama", "Ses", "Mikrofon kullanımı"], "İkinci basamak.",
  {"B": "Tamamlandı.", "C": "Sonraki.", "D": "Son."}, "K9 merdiven konumu"))
S.append(q("Z", ["yorum"], "V06", "", "<b>Hedef merdiveni görseli öz yansıtma sürecinin hangi özelliğini vurgulamaktadır?</b>",
  ["Gelişimin küçük ve sıralı hedeflerle adım adım gerçekleşmesini", "Bütün becerilerin bir anda kazanılmasını", "Hedeflerin rastgele seçilmesini", "Bir hedefe ulaşınca durulmasını"], "Basamak.",
  {"B": "Ters.", "C": "Sıralı.", "D": "Devam."}, "K10 merdiven yorumu"))
S.append(gr("K", ["çizgi"], "<b>Grafiğe göre öğrencinin dört sunum boyunca sürekli geliştirdiği beceri hangisidir?</b>",
  ["Göz teması", "Ses", "İkisi de", "Hiçbiri"], "2→5.",
  {"B": "Düştü.", "C": "Ses düştü.", "D": "Göz arttı."}, "K11 sürekli artış"))
S.append(gr("O", ["okuma"], "<b>Öğrencinin ses puanı hangi sunumda düşmüştür?</b>",
  ["3. sunum", "2. sunum", "4. sunum", "1. sunum"], "4→2.",
  {"B": "Arttı.", "C": "Arttı.", "D": "Başlangıç."}, "K12 düşüş noktası"))
S.append(gr("Z", ["uyarlama"], "<b>Grafikteki 4. sunum verisi öğrencinin öz yansıtması hakkında en çok neyi gösterir?</b>",
  ["3. sunumdaki ses sorununu fark edip bir sonraki sunumda düzelttiğini", "Ses becerisini tamamen bıraktığını", "Göz temasında gerilediğini", "Hiçbir değerlendirme yapmadığını"], "2→4.",
  {"B": "Ters.", "C": "Arttı.", "D": "Düzeltmiş."}, "K13 grafikte uyarlama"))
S.append(t("K", ["tanım"], "<b>Aşağıdakilerden hangisi konuşmada öz yansıtmaya örnektir?</b>",
  ["Sunumdan sonra \"Hangi bölümde dinleyicilerin ilgisi dağıldı, neden?\" diye kendine sormak", "Sunumu bitirip hiç düşünmemek", "Başarısızlığı yalnızca dinleyicilere bağlamak", "Aynı konuşmayı hiç değiştirmeden tekrar yapmak"], "Kendini sorgulama.",
  {"B": "Değil.", "C": "Dış neden.", "D": "Uyarlama yok."}, "K14 öz yansıtma örneği"))
S.append(t("O", ["hatalı"], "\"Sunumunda süreyi aştığı söylenen Burak, 'Süre zaten çok kısaydı, benim suçum yok.' dedi ve bir sonraki sunumunu da aynı biçimde hazırladı.\"\n\n<b>Burak'ın tutumundaki temel yanlış hangisidir?</b>",
  ["Geri bildirimi değerlendirip kendini uyarlamaması", "Sunum hazırlaması", "Süre hakkında görüş bildirmesi", "Bir sonraki sunuma katılması"], "Uyarlama yok.",
  {"B": "Değil.", "C": "Değil.", "D": "Değil."}, "K15 uyarlamama"))
S.append(t("Z", ["öncüllü"], "\"Konuşmasını değerlendiren Elif: (I) Arkadaşlarından yazılı geri bildirim istedi. (II) Olumsuz yorumları görmezden gelip yalnızca övgüleri not etti. (III) Bir sonraki konuşması için 'daha yavaş konuşmak' hedefini belirledi.\"\n\n<b>Elif'in hangi davranışları öz yansıtmaya uygundur?</b>",
  ["I ve III", "Yalnız I", "I ve II", "II ve III"], "II seçici.",
  {"B": "III de.", "C": "II hatalı.", "D": "II hatalı."}, "K16 öncüllü öz yansıtma"))
S.append(t("O", ["anında uyarlama"], "\"Konuşma yaparken arka sıradaki dinleyicilerin kulaklarını uzattığını fark eden Ömer...\"\n\n<b>Ömer'in o anda kendini uyarlamak için yapması gereken en uygun davranış hangisidir?</b>",
  ["Sesini yükseltip daha net konuşması", "Konuşmasını hemen bitirmesi", "Arka sıradakileri görmezden gelmesi", "Daha hızlı konuşması"], "Ses.",
  {"B": "Kaçış.", "C": "İhmal.", "D": "Kötüleştirir."}, "K17 anlık uyarlama"))
S.append(t("K", ["araç"], "<b>Aşağıdakilerden hangisi konuşma sonrası öz yansıtma için kullanılan bir araç değildir?</b>",
  ["Konuşma metnini başka bir konuyla değiştirmek", "Kontrol listesi", "Video kaydı", "Akran geri bildirimi"], "Araç değil.",
  {"B": "Araç.", "C": "Araç.", "D": "Araç."}, "K18 öz yansıtma araçları"))
S.append(t("Z", ["uzun şıklı"], "<b>Aşağıdaki öğrencilerden hangisi öz yansıtma sürecini en eksiksiz biçimde yürütmüştür?</b>",
  ["Nehir, konuşmasını kaydedip kontrol listesiyle değerlendirdi, arkadaşlarından görüş aldı, iki geliştirme hedefi belirledi ve bir sonraki konuşmasında bu hedeflere göre prova yaptı.", "Kaan, konuşmasından sonra \"Fena değildim.\" deyip konuyu kapattı.", "Selin, kaydını izledi ama hiçbir not almadan sildi.", "Mustafa, arkadaşlarının önerilerini dinledi ama bir sonraki konuşmasında hiçbirini uygulamadı."], "Tam döngü.",
  {"B": "Yok.", "C": "Eksik.", "D": "Uyarlama yok."}, "K19 tam süreç"))
S.append(t("O", ["hedef yazma"], "\"Öz değerlendirmesinde 'jest kullanımı' satırında üzgün yüzü işaretleyen Arda, bir hedef yazacaktır.\"\n\n<b>Arda'nın yazabileceği en uygun hedef hangisidir?</b>",
  ["\"Bir sonraki konuşmamda önemli noktaları vurgulamak için en az üç uygun el hareketi kullanacağım.\"", "\"Daha iyi olacağım.\"", "\"Jest kullanmayı tamamen bırakacağım.\"", "\"Bir sonraki konuşmamda göz teması kuracağım.\""], "Somut, ilgili.",
  {"B": "Belirsiz.", "C": "Ters.", "D": "Farklı ölçüt."}, "K20 hedef yazma"))
O = []
O.append(M("K", "resim", R + D["V01"].strip(),
  [("a", "Ali'nin yaptığı çalışmanın öz yansıtmaya katkısını yazınız.", "Kendini dışarıdan görür", 6),
   ("b", "Ali'nin videoyu izlerken dikkat etmesi gereken iki ölçüt yazınız.", "Göz teması, ses, süre vb.", 6)],
  "a ve b doğru: 12 puan.", "a 6; b 6.", "Yanıt yok.", **W("V01")))
O.append(M("O", "resim", R + D["V03"].strip(),
  [("a", "Can'daki iki değişikliği yazınız.", "Not kartları; ses; duruş", 6),
   ("b", "Bu değişikliklerin öz yansıtmayla ilişkisini açıklayınız.", "Önceki sunumu değerlendirip uyarladı", 6)],
  "a ve b doğru: 12 puan.", "a 6; b 6.", "Yanıt yok.", **W("V03")))
O.append(M("O", "resim", R + D["V05"].strip(),
  [("a", "Yusuf'un güçlü yönlerini ve geliştirilecek yönünü yazınız.", "Göz teması, ses; süre", 6),
   ("b", "Süre için bir hedef cümlesi yazınız.", "Somut hedef", 6)],
  "a ve b doğru: 12 puan.", "a 6; b 6.", "Yanıt yok.", **W("V05")))
O.append(M("Z", "grafik", R + D["V04"].strip(),
  [("a", "Göz teması ve ses puanlarındaki değişimi sunum sunum yazınız.", "Göz: 2-3-4-5; ses: 3-4-2-4", 5),
   ("b", "3. sunumdan sonra öğrencinin ne yaptığını tahmin edip açıklayınız.", "Ses sorununu fark edip çalıştı", 6)],
  "a ve b doğru: 11 puan.", "a 5; b 6.", "Grafik okunamamış.", **W("V04")))
O.append(M("Z", "metin", "Sınıfta yaptığınız son konuşmayı düşünerek bir öz yansıtma yazısı yazınız. Yazınızda konuşmanızın güçlü iki yönünü, geliştirmeniz gereken iki yönünü belirtiniz; bunları nereden anladığınızı (kayıt, kontrol listesi ya da geri bildirim) açıklayınız ve bir sonraki konuşmanız için somut iki hedef belirleyiniz.",
  [], "Ölçütlerin tamamı: 53 puan.", "İki güçlü yön (10); iki geliştirilecek yön (12); dayanak (10); somut iki hedef (14); yazım (7).", "Metin yok.",
  puan=53, beklenen="Dayanaklı değerlendirme ve somut hedefler içeren öz yansıtma yazısı.", cevap_mm=140))
bitir(7, K, MET, H, "T7_K26", "Öz yansıtma", S, O, kok)
