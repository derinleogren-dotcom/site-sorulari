"""T.K.5.1 · Konuşma sürecini yönetebilme · Test 01 (20) + OYSS 01 (5)."""
import sys; sys.path.insert(0, "/mnt/project-files/ortaokul_turkce/_calisma/gen5")
from ortak5 import *
K = "T.K.5.1"; MET = "Konuşma sürecini yönetebilme"
H = "2. Tema Atatürk'ü Tanımak · 7-8. hafta · konuşma sürecini yönetme"
GK = "/mnt/project-files/gorseller/turkce/5/T.K.5.1/"
ETIKETLI = {v: None for v in ["V01", "V02", "V04", "V05", "V06"]}
TARIF = {
 "V01": "Dört panel: 1 sınıfta grafikli panoyla sunum yapan çocuk; 2 karşılıklı masalarda konuşma balonlarıyla iki öğrenci (münazara); 3 parkta bankta sohbet eden iki kişi; 4 sokakta mikrofonla bir adama soru soran çocuk (röportaj).",
 "V02": "İki panel: 1 sahnede tek başına konuşan Defne, önünde dinleyiciler; 2 okul bahçesinde konuşma balonlarıyla sohbet eden dört arkadaş.",
 "V03": "Can masada üç not kartını sıralıyor; duvarda 3 dakikayı gösteren kronometre.",
 "V04": "İki panel: 1 Elif küçük öğrencilere kedi resimli kart gösteriyor; 2 Elif öğretmene sütun grafik gösteriyor.",
 "V05": "Üç panel: 1 pasta resimli kermes afişini gösteren çocuk; 2 küreyi gösteren kız; 3 birine fıkra anlatan çocuk, dinleyen gülüyor.",
 "V06": "Dört panel: 1 başının üstünde ampul olan kız; 2 kütüphanede kitaplarla; 3 masada not kartları; 4 ayna karşısında prova.",
 "V07": "Yuvarlak masada tartışma: iki konuşma balonu üst üste binmiş; Zeynep elini kaldırmış söz bekliyor.",
 "V08": "Konuşma değerlendirme formu: göz 3 yıldız, ses 2, süre 3, jest (el) 1, sıra/akış 2.",
 "G01": "Sütun grafik: 5-B sınıfının en çok yapmak istediği konuşma türü: sunum 8, sohbet 7, röportaj 5, münazara 4.",
}
kok, SET, V, W = kur(5, K, TARIF, ETIKETLI)
bar(GK + "T5_K1_G01.png", ["Sunum", "Sohbet", "Röportaj", "Münazara"], [8, 7, 5, 4], "En çok yapılmak istenen konuşma türü", 10, "Öğrenci sayısı")
R = "Resmi inceleyiniz.\n\n"; RR = "Resimleri inceleyiniz.\n\n"
G1 = "5-B sınıfındaki 24 öğrenciye en çok hangi konuşma türünü yapmak istedikleri soruldu; her öğrenci bir tür seçti. Sonuçlar grafikte verilmiştir."
FV = "Resim, Ece'nin sunumundan sonra öğretmeninin doldurduğu değerlendirme formudur. Satırlar sırasıyla göz teması, ses, süreyi kullanma, jest ve mimikler, konuşmanın akışı ölçütlerini gösterir; yıldız sayısı arttıkça başarı artar.\n\n"
S = []
S.append(Q("K", ["görselli", "metin", "tür"], "resim", RR + "<b>Bir konuyu iki karşıt görüşle tartışan öğrencilerin yaptığı konuşma türü hangi resimde gösterilmektedir?</b>",
  ["2", "1", "3", "4"], "A", "Münazarada iki taraf karşıt görüşleri savunur.", "2'de karşılıklı masalarda iki taraf konuşmaktadır.", "Doğru cevap A'dır.",
  {"B": "Karıştırılan kavram: sunumdur.", "C": "Karıştırılan kavram: sohbettir.", "D": "Karıştırılan kavram: röportajdır."}, beceri="konuşma türü", mantik="K2 belirleme", **V("V01")))
S.append(Q("O", ["görselli", "metin", "özellik"], "resim", RR + "<b>4 numaralı resimdeki konuşma türünün temel özelliği hangisidir?</b>",
  ["Birinin sorular sorup diğerinden bilgi ve görüş alması", "Tek kişinin hazırladığı konuyu dinleyicilere anlatması", "İki tarafın karşıt görüşleri savunması", "Arkadaşların plansız, günlük bir konuşma yapması"], "A", "Röportaj, soru-cevap biçiminde yapılan bir konuşmadır.", "4'te çocuk mikrofonla bir yetişkine soru soruyor.", "Doğru cevap A'dır.",
  {"B": "Karıştırılan kavram: sunumun özelliğidir.", "C": "Karıştırılan kavram: münazaranın özelliğidir.", "D": "Karıştırılan kavram: sohbetin özelliğidir."}, beceri="tür özelliği", mantik="K5 özellik", **V("V01")))
S.append(Q("K", ["görselli", "metin", "üretim-etkileşim"], "resim", RR + "<b>Resimlerdeki konuşmalarla ilgili hangisi doğrudur?</b>",
  ["1'de tek kişinin konuştuğu sözlü üretim, 2'de karşılıklı konuşulan sözlü etkileşim vardır.", "İkisinde de yalnızca tek kişi konuşmaktadır.", "1'de sözlü etkileşim, 2'de sözlü üretim vardır.", "İkisinde de konuşma yoktur."], "A", "Sözlü üretimde tek kişi konuşur; sözlü etkileşimde konuşma karşılıklıdır.", "1'de Defne sahnede tek başına; 2'de dört arkadaş sohbet ediyor.", "Doğru cevap A'dır.",
  {"B": "Grafik okuma hatası: 2'de birçok kişi konuşur.", "C": "Ters ilişki: kavramlar yer değiştirmiştir.", "D": "Grafik okuma hatası: iki resimde de konuşma vardır."}, beceri="üretim-etkileşim", mantik="K7c karşılaştırma", **V("V02")))
S.append(Q("O", ["görselli", "metin", "süre"], "resim", R + "Can, sınıfta 3 dakikalık bir sunum yapacak.\n\n<b>Can'ın not kartlarını sıralamasının ve kronometre kullanmasının amacı nedir?</b>",
  ["Konuşmasını verilen süreye uygun biçimde planlamak", "Konuşmasını olabildiğince uzatmak", "Konuşma yapmaktan vazgeçmek", "Not kartlarını renklerine göre ayırmak"], "A", "Konuşma, süreye göre planlanır.", "Kronometre 3 dakikayı gösteriyor; kartlar konuşmanın bölümleridir.", "Doğru cevap A'dır.",
  {"B": "Ters ilişki: süre sınırlıdır.", "C": "Ters ilişki: hazırlanıyor.", "D": "Doğru ama ilgisiz: amaç renk değildir."}, beceri="süreye göre plan", mantik="K4c amaç", **V("V03")))
S.append(Q("K", ["görselli", "metin", "dinleyici"], "resim", RR + "Elif aynı konuda iki farklı dinleyici grubuna konuşma yapıyor.\n\n<b>Elif'in iki konuşmada farklı görseller kullanmasının nedeni en çok hangisidir?</b>",
  ["Konuşmasını dinleyicilerin yaşına ve düzeyine uygun hâle getirmek", "Görsellerden birini beğenmemek", "Konuşmasını daha kısa tutmak", "Her konuşmada farklı bir konu anlatmak"], "A", "Konuşma, dinleyicinin özelliklerine göre düzenlenir.", "Küçük öğrencilere resimli kart, öğretmene grafik göstermiştir.", "Doğru cevap A'dır.",
  {"B": "Doğru ama ilgisiz: ipucu yoktur.", "C": "Doğru ama ilgisiz: süreyle ilgisi yoktur.", "D": "Ters ilişki: konu aynıdır."}, beceri="dinleyiciye uygunluk", mantik="K4 çıkarım", **V("V04")))
S.append(Q("Z", ["görselli", "metin", "eşleştirme"], "resim", RR + "Konuşma amaçları:\nI. Dinleyicileri bir etkinliğe katılmaya ikna etmek\nII. Dinleyicilere bilgi vermek\nIII. Dinleyicileri eğlendirmek\n\n<b>Amaçlar ile resimlerin doğru eşleştirilmesi hangisidir?</b>",
  ["I: 1 · II: 2 · III: 3", "I: 2 · II: 1 · III: 3", "I: 1 · II: 3 · III: 2", "I: 3 · II: 2 · III: 1"], "A", "Konuşmanın amacı, kullanılan materyal ve dinleyici tepkisinden anlaşılır.", "Kermes afişi ikna (1), küre bilgilendirme (2), fıkra ve gülen dinleyici eğlendirme (3).", "Doğru cevap A'dır.",
  {"B": "Karıştırılan kavram: I ile II karışmıştır.", "C": "Karıştırılan kavram: II ile III karışmıştır.", "D": "Karıştırılan kavram: I ile III karışmıştır."}, beceri="amaç eşleştirme", mantik="Tip3k eşleştirme", sabit_sira=True, **V("V05")))
S.append(Q("O", ["görselli", "metin", "durum"], "resim", RR + "Zeynep, sınıf arkadaşlarının okul kermesine kek getirmesini istiyor.\n\n<b>Zeynep'in konuşması hangi resimdeki konuşmayla aynı amacı taşır?</b>",
  ["1", "2", "3", "Hiçbiri"], "A", "Konuşmanın amacı, dinleyicide yaratılmak istenen etkiye göre belirlenir.", "Zeynep arkadaşlarını ikna etmek istiyor; 1'de kermes afişiyle ikna konuşması vardır.", "Doğru cevap A'dır.",
  {"B": "Karıştırılan kavram: bilgilendirmedir.", "C": "Karıştırılan kavram: eğlendirmedir.", "D": "Ters ilişki: 1 ile aynıdır."}, beceri="amaç belirleme", mantik="K8 durum", sabit_sira=True, **V("V05")))
S.append(Q("K", ["görselli", "metin", "aşama"], "resim", RR + "Resimler, bir konuşmaya hazırlık aşamalarını sırasıyla göstermektedir.\n\n<b>4 numaralı resimde hangi hazırlık aşaması gösterilmektedir?</b>",
  ["Konuşmanın provasını yapmak", "Konuyu belirlemek", "Bilgi toplamak", "Konuşmanın planını yapmak"], "A", "Konuşmaya hazırlık; konu, bilgi toplama, plan ve prova aşamalarından oluşur.", "4'te kız ayna karşısında konuşmasını deniyor.", "Doğru cevap A'dır.",
  {"B": "Karıştırılan kavram: 1'dir (ampul).", "C": "Karıştırılan kavram: 2'dir (kütüphane).", "D": "Karıştırılan kavram: 3'tür (not kartları)."}, beceri="hazırlık aşaması", mantik="K12b şema okuma", **V("V06")))
S.append(Q("O", ["görselli", "metin", "olumsuz"], "resim", RR + "Resimler, bir konuşmaya hazırlık aşamalarını sırasıyla göstermektedir.\n\n<b>Aşağıdakilerden hangisi bu hazırlık sürecinde yer alan bir aşama <u>değildir</u>?</b>",
  ["Konuşma bittikten sonra konuyu seçmek", "Konuyla ilgili kaynaklardan bilgi toplamak", "Konuşmanın bölümlerini not kartlarına yazmak", "Konuşmayı önceden sesli olarak denemek"], "A", "Konu, hazırlığın ilk aşamasında seçilir.", "Konuşma bittikten sonra konu seçilmez; konu en başta belirlenir.", "Doğru cevap A'dır.",
  {"B": "Ters ilişki: 2. aşamadır.", "C": "Ters ilişki: 3. aşamadır.", "D": "Ters ilişki: 4. aşamadır."}, beceri="aşama dışı", mantik="K3 olumsuz", **V("V06")))
S.append(Q("K", ["görselli", "metin", "kural"], "resim", R + "<b>Resimdeki Zeynep'in davranışı, karşılıklı konuşmanın hangi kuralına uygundur?</b>",
  ["Söz almak için sırasını beklemek", "Başkası konuşurken onun sözünü kesmek", "Herkesten yüksek sesle konuşmak", "Konuşmayı yarıda bırakıp gitmek"], "A", "Sözlü etkileşimde söz sırasına uyulur.", "Zeynep elini kaldırmış, söz bekliyor.", "Doğru cevap A'dır.",
  {"B": "Ters ilişki: Zeynep söz kesmiyor.", "C": "Doğru ama ilgisiz: ipucu yoktur.", "D": "Ters ilişki: masada bekliyor."}, beceri="etkileşim kuralı", mantik="K4b kural", **V("V07")))
S.append(Q("O", ["görselli", "metin", "tedbir"], "resim", R + "Resimde iki öğrencinin konuşma balonları üst üste binmiştir.\n\n<b>Bu sorunu çözmek için yapılabilecek en uygun öneri hangisidir?</b>",
  ["Öğrencilerin sırayla, birbirinin sözünü kesmeden konuşması", "Herkesin aynı anda daha yüksek sesle konuşması", "Tartışmanın hiç yapılmaması", "Yalnızca bir öğrencinin her zaman konuşması"], "A", "Üst üste konuşma, etkileşimi bozar; söz sırası düzenlenmelidir.", "Çakışan balonlar iki kişinin aynı anda konuştuğunu gösterir.", "Doğru cevap A'dır.",
  {"B": "Ters ilişki: sorunu büyütür.", "C": "Ters ilişki: etkileşimi engeller.", "D": "Ters ilişki: herkesin söz hakkı vardır."}, beceri="etkileşim sorunu", mantik="K7 tedbir", **V("V07")))
S.append(Q("K", ["görselli", "metin", "form"], "resim", FV + "<b>Forma göre Ece'nin en çok geliştirmesi gereken yönü hangisidir?</b>",
  ["Jest ve mimiklerini kullanma", "Göz teması kurma", "Süreyi kullanma", "Sesini kullanma"], "A", "En az yıldızlı ölçüt en çok geliştirilmesi gereken yöndür.", "Jest ve mimik satırında 1 yıldız vardır.", "Doğru cevap A'dır.",
  {"B": "Ters ilişki: 3 yıldızdır.", "C": "Ters ilişki: 3 yıldızdır.", "D": "Eksik adım: 2 yıldızdır, en düşük değildir."}, beceri="form okuma", mantik="K11 form", **V("V08")))
S.append(Q("O", ["görselli", "metin", "güçlü yön"], "resim", FV + "<b>Forma göre Ece'nin güçlü yönleri hangileridir?</b>",
  ["Göz teması kurma ve süreyi kullanma", "Ses ve jest kullanımı", "Jest ve akış", "Ses ve akış"], "A", "Tam yıldız alınan ölçütler güçlü yönlerdir.", "Göz teması ve süre satırlarında 3 yıldız vardır.", "Doğru cevap A'dır.",
  {"B": "Grafik okuma hatası: 2 ve 1 yıldızdır.", "C": "Grafik okuma hatası: 1 ve 2 yıldızdır.", "D": "Grafik okuma hatası: 2'şer yıldızdır."}, beceri="güçlü yön", mantik="K6 güçlü yön", **V("V08")))
S.append(Q("K", ["grafikli", "metin", "veri"], "grafik", G1 + "\n\n<b>Grafiğe göre en az tercih edilen konuşma türü hangisidir?</b>",
  ["Münazara", "Sunum", "Sohbet", "Röportaj"], "A", "En kısa sütun en az tercihi gösterir.", "Münazara 4 ile en kısadır.", "Doğru cevap A'dır.",
  {"B": "Ters ilişki: en çok tercih edilendir.", "C": "Grafik okuma hatası: 7'dir.", "D": "Grafik okuma hatası: 5'tir."}, beceri="grafik okuma", mantik="K12 grafik", **V("G01")))
S.append(Q("O", ["grafikli", "metin", "hesap"], "grafik", G1 + "\n\n<b>Sözlü etkileşim türlerini (sohbet, röportaj, münazara) seçen öğrenci sayısı toplam kaçtır?</b>",
  ["16", "12", "15", "20"], "A", "İlgili sütunlar toplanır.", "7 + 5 + 4 = 16", "Doğru cevap A'dır.",
  {"B": "Eksik adım: sohbet eklenmemiştir.", "C": "Karıştırılan kavram: sunum ve sohbet toplamıdır.", "D": "Karıştırılan kavram: sunum da eklenmiştir."}, beceri="grafik hesap", mantik="K15 hesap", **V("G01")))
S.append(Q("Z", ["grafikli", "metin", "öncüllü"], "grafik", G1 + "\n\nI. Sunumu seçenler, münazarayı seçenlerin iki katıdır.\nII. Öğrencilerin üçte biri sunumu seçmiştir.\nIII. Röportajı seçenler, sohbeti seçenlerden fazladır.\n\n<b>Hangileri grafikle desteklenir?</b>",
  ["I ve II", "Yalnız I", "II ve III", "I, II ve III"], "A", "Yargılar grafik değerleriyle sınanır.", "8 = 2 × 4 (I doğru). 24'ün üçte biri 8'dir (II doğru). 5 < 7 (III yanlış).", "Doğru olanlar I ve II'dir.",
  {"B": "Eksik adım: II de doğrudur.", "C": "Aşırı genelleme: III yanlıştır.", "D": "Aşırı genelleme: III yanlıştır."}, beceri="grafik yorumu", mantik="K1 öncüllü", sabit_sira=True, **V("G01")))
S.append(Q("Z", ["metin", "bağlam", "uzun şıklı"], "metin", "Ali, 2. sınıf öğrencilerine \"Geri dönüşüm\" konusunda 3 dakikalık bir konuşma yapacak.\n\n<b>Ali'nin konuşma sürecini en iyi yönettiğini gösteren plan hangisidir?</b>",
  ["Konuyu üç kısa bölüme ayırıp not kartlarına yazmak, küçük öğrencilerin anlayacağı resimli kartlar hazırlamak ve konuşmayı 3 dakikayı geçmeyecek biçimde ayna karşısında prova etmek", "Ansiklopediden uzun bir metni olduğu gibi okumak ve süreye dikkat etmemek", "Hazırlık yapmadan aklına geleni anlatmak; küçük öğrenciler nasılsa anlamaz diye düşünmek", "Yetişkinler için hazırlanmış ayrıntılı grafiklerle 15 dakikalık bir sunum yapmak"], "A", "Konuşma süreci; plan, dinleyiciye uygunluk, süre ve prova ile yönetilir.", "A, plan, dinleyiciye uygun materyal, süre ve prova adımlarının hepsini içerir.", "Doğru cevap A'dır.",
  {"B": "Eksik adım: dinleyici ve süre dikkate alınmamıştır.", "C": "Eksik adım: hazırlık yoktur.", "D": "Eksik adım: dinleyici ve süreye uygun değildir."}, beceri="konuşma planı", mantik="K5b gerekçe"))
S.append(Q("O", ["metin", "olumsuz", "yanlış seçim"], "metin", "Dört öğrenci konuşmalarını şöyle planladı:\n\nEge: Birinci sınıflara masal anlatırken resimli kitap kullanacak.\nNil: 5 dakikalık sunumu için konuşmasını üç bölüme ayırıp prova yapacak.\nBerk: 2 dakikalık tanıtım konuşmasında 20 maddelik bir listeyi tek tek okuyacak.\nAda: Röportaj için soracağı soruları önceden yazacak.\n\n<b>Hangi öğrencinin planı konuşma sürecine <u>uygun değildir</u>?</b>",
  ["Berk", "Ege", "Nil", "Ada"], "A", "Konuşma, verilen süreye uygun planlanmalıdır.", "2 dakikada 20 madde okunamaz; süre dikkate alınmamıştır.", "Doğru cevap A'dır.",
  {"B": "Ters ilişki: dinleyiciye uygundur.", "C": "Ters ilişki: plan ve prova vardır.", "D": "Ters ilişki: hazırlık doğrudur."}, beceri="uygun olmayan plan", mantik="K3b yanlış seçim", baglam=False))
S.append(Q("O", ["metin", "sıralama", "süreç"], "metin", "Deniz, sınıfta bir konuşma yapacak. Adımlar karışık verilmiştir:\n1. Konuşmasını yapıp sonra kendini değerlendirir.\n2. Konuşmanın konusunu ve amacını belirler.\n3. Konuşmasının provasını yapar.\n4. Konuyla ilgili bilgi toplayıp konuşmasını planlar.\n\n<b>Doğru sıralama hangisidir?</b>",
  ["2 - 4 - 3 - 1", "4 - 2 - 3 - 1", "2 - 3 - 4 - 1", "2 - 4 - 1 - 3"], "A", "Konu-amaç, plan, prova, konuşma ve değerlendirme sırası izlenir.", "Konu (2), plan (4), prova (3), konuşma-değerlendirme (1).", "Doğru cevap A'dır.",
  {"B": "Eksik adım: önce konu belirlenir.", "C": "Eksik adım: prova plandan sonradır.", "D": "Ters ilişki: prova konuşmadan öncedir."}, beceri="konuşma süreci", mantik="K14 sıralama", baglam=False))
S.append(Q("K", ["metin", "düzeltme", "yanlış düşünce"], "metin", "Kaan şöyle diyor: \"Konuşma yapmadan önce hazırlanmama gerek yok; aklıma geleni söylerim.\"\n\n<b>Kaan'ın düşüncesi hangi biçimde düzeltilirse doğru olur?</b>",
  ["\"Konuşmadan önce konumu, amacımı ve dinleyicilerimi düşünüp konuşmamı planlarım.\"", "\"Konuşmadan önce yalnızca kıyafetimi seçerim.\"", "\"Konuşmamı olabildiğince uzun tutarım.\"", "\"Konuşmamı yalnızca kâğıttan okurum.\""], "A", "Konuşma süreci planlama ile başlar.", "A, konu, amaç ve dinleyici analizini içerir.", "Doğru cevap A'dır.",
  {"B": "Doğru ama ilgisiz: içerik hazırlığı değildir.", "C": "Ters ilişki: süre dikkate alınmaz.", "D": "Eksik adım: etkileşim kurulmaz."}, beceri="hazırlık tutumu", mantik="Tip3d düzeltme", baglam=False))

O = []
O.append(M("K", "resim", RR + "Resimlerde dört konuşma türü görülmektedir: 1 sunum, 2 münazara, 3 sohbet, 4 röportaj.",
  [("a", "Bu türlerden sözlü üretime ve sözlü etkileşime birer örnek yazınız.", "Sözlü üretim: sunum · Sözlü etkileşim: sohbet, münazara veya röportaj", 6),
   ("b", "Röportaj yapmadan önce yapılması gereken iki hazırlığı yazınız.", "Konuşulacak kişiyi ve konuyu belirlemek; soruları önceden yazmak (uygun herhangi ikisi)", 6)],
  "a ve b doğru: 12 puan.", "a'da her örnek 3; b'de her hazırlık 3 puan.", "Türler ayırt edilememiş.", **W("V01")))
O.append(M("O", "resim", RR + "Elif aynı konuyu 1 numaralı resimde küçük öğrencilere resimli kartla, 2 numaralı resimde öğretmenine grafikle anlatıyor.",
  [("a", "Elif'in konuşmasını dinleyiciye göre nasıl değiştirdiğini yazınız.", "Küçüklere resimli kart ve basit anlatım; öğretmene grafik ve ayrıntılı bilgi", 6),
   ("b", "Küçük öğrencilere konuşurken dikkat edilmesi gereken iki noktayı yazınız.", "Kısa ve basit cümleler kullanmak; görsellerle desteklemek; süreyi kısa tutmak (herhangi ikisi)", 6)],
  "a ve b doğru: 12 puan.", "a 6; b'de her nokta 3 puan.", "Dinleyiciye uyum açıklanamamış.", **W("V04")))
O.append(M("O", "grafik", G1,
  [("a", "En çok ve en az tercih edilen konuşma türünü sayılarıyla yazınız.", "En çok: sunum (8) · En az: münazara (4)", 6),
   ("b", "Münazaranın sözlü etkileşim olmasının nedenini açıklayınız.", "İki taraf karşılıklı konuşur, birbirinin görüşlerine cevap verir.", 6)],
  "a ve b doğru: 12 puan.", "a'da her bilgi 3; b 6 puan.", "Grafik okunamamış.", **W("G01")))
O.append(M("Z", "resim", FV,
  [("a", "Ece'nin güçlü ve geliştirmesi gereken yönlerini forma dayanarak yazınız.", "Güçlü: göz teması, süre · Geliştirmeli: jest ve mimikler (ses ve akış orta)", 5),
   ("b", "Ece'nin en zayıf yönü için iki öneri yazınız.", "Ayna karşısında el hareketleriyle prova yapmak; anlattığı yere uygun mimik kullanmak (uygun herhangi ikisi)", 6)],
  "a ve b doğru: 11 puan.", "a 5; b'de her öneri 3 puan.", "Form okunamamış.", **W("V08")))
O.append(M("Z", "metin", "Okulunuzda \"Kitap okumanın önemi\" konulu 3 dakikalık bir konuşma yapacağınızı düşününüz. Konuşma sürecinizi nasıl yöneteceğinizi anlatan en az 8 cümlelik bir yazı yazınız. Yazınızda konuşmanızın amacını, dinleyicilerinizi, süreyi nasıl kullanacağınızı, hazırlık aşamalarını (bilgi toplama, plan, prova) ve konuşmadan sonra kendinizi hangi ölçütlerle değerlendireceğinizi belirtiniz. Yazınıza bir başlık koyunuz.",
  [], "Ölçütlerin tamamı: 53 puan.", "Başlık 3; amaç 6; dinleyici analizi 6; süre planı 6; hazırlık aşamaları 12; değerlendirme ölçütleri 10; en az 8 cümle 5; yazım-noktalama 5.", "Yazı yazılmamış.",
  puan=53, beklenen="Konuşmanın amacını ve dinleyicisini belirleyen; süreyi bölümlere ayıran; bilgi toplama, plan ve prova aşamalarını anlatan; göz teması, ses, süre, jest gibi değerlendirme ölçütlerini belirten, başlıklı, en az 8 cümlelik yazı.", cevap_mm=130))

bitir(5, K, MET, H, "T5_K1", "Konuşma Sürecini Yönetme", S, O, kok)
