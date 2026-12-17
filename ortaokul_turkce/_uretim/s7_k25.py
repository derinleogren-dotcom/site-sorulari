"""7 · T.K.7.25 · Beden dili ve mekân · Test 01 (20) + OYSS 01 (5)."""
import sys; sys.path.insert(0, "/mnt/project-files/ortaokul_turkce/_calisma/gen5")
from ortak5 import *
K = "T.K.7.25"; MET = "Konuşmasında beden dilini ve mekânı etkili kullanabilme"
H = "1. Tema · beden dili ve mekân"
ETIKETLI = {}
TARIF = {
 "V01": "Duruş: üç kare.", "V02": "Göz teması dağılımı.", "V03": "El ve jest.",
 "V04": "Mekân planı: U düzeni.", "V05": "Yüz ifadesi uyumu.", "V06": "Sahneyi kullanma.",
 "G01": "Sütun grafik: sunumlarda gözlenen beden dili sorunları.",
}
kok, SET, V, W = kur(7, K, TARIF, ETIKETLI)
GK = "/mnt/project-files/gorseller/turkce/7/T.K.7.25/"
bar(GK + "T7_K25_G01.png", ["Tek yöne bakma", "Sırtını dönme", "Elleri cepte", "Uyumsuz yüz ifadesi"], [11, 6, 4, 3], "Sunumlarda gözlenen beden dili sorunları", 12, "Öğrenci sayısı")
R = "Görseli inceleyiniz.\n\n"
D = {k: "Görselde " + v + "\n\n" for k, v in {
"V01": "aynı konuşmacı Emre üç karede gösterilmiştir: 1. karede öne eğilmiş, başı öndedir; 2. karede dik durmakta, yüzü dinleyicilere dönük, eliyle işaret ederek anlatmaktadır; 3. karede dinleyicilere sırtını dönüp tahtaya konuşmaktadır.",
"V02": "kuşbakışı bir sınıf planı vardır: önde konuşmacı, dinleyiciler solda, ortada ve sağda üç kümede oturmaktadır; konuşmacıdan yalnızca orta kümeye kalın bir ok, sol ve sağ kümelere kesik ince oklar gitmektedir.",
"V03": "konuşmacı Zeynep sağ eliyle yanındaki, üç basamakta artan sütunlardan oluşan büyük bir çizelgeyi göstermektedir; jestin yönü bir okla vurgulanmıştır.",
"V04": "kuşbakışı U düzeninde sıralar vardır; üç olası konuşmacı yeri boş dairelerle gösterilmiştir: biri U'nun açık ucunda ortada, biri köşede sıraların arkasında, biri tahtaya yapışık kenardadır.",
"V05": "iki kare vardır: 1. karede Defne üzgün bir anıyı (balonda kırık oyuncak) anlatırken yanında gülen yüz simgesi; 2. karede aynı anıyı anlatırken yanında üzgün yüz simgesi bulunur.",
"V06": "sahnede Kerem'in soldan sağa kesik çizgili ayak izleri vardır; yerde yıldızla işaretli üç durak noktası (giriş, gelişme, sonuç) bulunur; arkada perde açıktır.",
}.items()}
GT = "Grafikte 24 öğrencinin sunumlarında gözlenen beden dili sorunları gösterilmiştir; her öğrencide yalnızca bir sorun kaydedilmiştir.\n\n"
ILKE = "Etkili konuşmada dik duruş, dinleyicilerin tamamıyla göz teması, söze uygun jest ve yüz ifadesi ile mekânın bilinçli kullanımı iletinin etkisini artırır."
def q(z, kal, v, metin, kok_, o, veri, c, mantik, **k):
    return Q(z, ["görselli"] + kal, "resim", R + D[v] + metin + kok_, o, "A", ILKE, veri, "Doğru cevap A'dır.", c, beceri="beden dili", mantik=mantik, **k, **V(v))
def gr(z, kal, kok_, o, veri, c, mantik, **k):
    return Q(z, ["grafikli"] + kal, "grafik", GT + kok_, o, "A", ILKE, veri, "Doğru cevap A'dır.", c, beceri="beden dili", mantik=mantik, **k, **V("G01"))
def t(z, kal, kok_, o, veri, c, mantik, **k):
    return Q(z, ["metin"] + kal, "metin", kok_, o, "A", ILKE, veri, "Doğru cevap A'dır.", c, beceri="beden dili", mantik=mantik, **k)
S = []
S.append(q("K", ["duruş"], "V01", "", "<b>Emre'nin etkili bir konuşma için doğru duruşu hangi karede gösterilmiştir?</b>",
  ["2. kare", "1. kare", "3. kare", "1. ve 3. kare"], "Dik, dönük.",
  {"B": "Eğik.", "C": "Sırt.", "D": "İkisi hatalı."}, "K1 doğru duruş"))
S.append(q("O", ["öncüllü"], "V01", "I. 1. karedeki duruş özgüven eksikliği izlenimi verir.\nII. 3. karede dinleyicilerle bağ kopar.\nIII. 2. karedeki el hareketi anlatımı destekler.\n\n", "<b>Görsele göre numaralanmış yargılardan hangileri doğrudur?</b>",
  ["I, II ve III", "Yalnız II", "I ve II", "II ve III"], "Hepsi.",
  {"B": "Eksik.", "C": "III de.", "D": "I de."}, "K2 öncüllü duruş"))
S.append(q("K", ["göz teması"], "V02", "", "<b>Görseldeki konuşmacının göz temasıyla ilgili yanlışı hangisidir?</b>",
  ["Yalnızca ortadaki dinleyicilere bakıp yanları ihmal etmesi", "Dinleyicilerin hepsine eşit bakması", "Hiç kimseye bakmaması", "Yalnızca sağdakilere bakması"], "Orta kalın ok.",
  {"B": "Ters.", "C": "Ortaya bakıyor.", "D": "Ters."}, "K3 göz teması yanlışı"))
S.append(q("Z", ["öneri"], "V02", "", "<b>Konuşmacıya göz temasıyla ilgili yapılabilecek en uygun öneri hangisidir?</b>",
  ["Bakışlarını sırayla sol, orta ve sağdaki dinleyicilere çevirmesi", "Gözlerini notlarından hiç ayırmaması", "Yalnızca tavana bakması", "Bakışını en ön sıradaki bir kişiye sabitlemesi"], "Dağıtma.",
  {"B": "Temas yok.", "C": "Temas yok.", "D": "Tek kişi."}, "K4 göz teması önerisi"))
S.append(q("O", ["jest"], "V03", "", "<b>Zeynep'in el hareketinin konuşmasına en önemli katkısı hangisidir?</b>",
  ["Dinleyicilerin dikkatini anlattığı veriye yöneltmesi", "Konuşmasını gereksiz yere uzatması", "Dinleyicilerin dikkatini dağıtması", "Çizelgeyi dinleyicilerden saklaması"], "Yönlendirme.",
  {"B": "Değil.", "C": "Ters.", "D": "Ters."}, "K5 jest katkısı"))
S.append(q("Z", ["uygun söz"], "V03", "", "<b>Zeynep'in jestiyle en uyumlu cümle hangisidir?</b>",
  ["\"Gördüğünüz gibi kitap okuma süremiz her aşamada düzenli olarak artmış.\"", "\"Bu konuda söyleyecek pek bir şeyim yok.\"", "\"Lütfen tahtanın arkasına bakmayın.\"", "\"Okuma süremiz her ay azalmış.\""], "Artış + gösterme.",
  {"B": "Uyumsuz.", "C": "İlgisiz.", "D": "Veri ters."}, "K6 jest-söz uyumu"))
S.append(q("O", ["mekân"], "V04", "", "<b>U düzenindeki sınıfta konuşmacı için en uygun yer hangisidir?</b>",
  ["U'nun açık ucunda ortadaki yer", "Köşede sıraların arkasındaki yer", "Tahtaya yapışık kenardaki yer", "Herhangi biri, fark etmez"], "Herkesi görür.",
  {"B": "Görünmez.", "C": "Kenar.", "D": "Fark eder."}, "K7 mekân seçimi"))
S.append(q("K", ["gerekçe"], "V04", "", "<b>Konuşmacının köşede sıraların arkasında durmasının en önemli sakıncası hangisidir?</b>",
  ["Dinleyicilerin bir kısmının konuşmacıyı görmek için arkasına dönmek zorunda kalması", "Konuşmacının sesinin daha iyi duyulması", "Tahtanın daha iyi görülmesi", "Konuşmacının daha rahat yürümesi"], "Görüş açısı.",
  {"B": "Değil.", "C": "Değil.", "D": "Değil."}, "K8 yanlış yer sakıncası"))
S.append(q("O", ["yüz ifadesi"], "V05", "", "<b>Defne'nin hangi karedeki yüz ifadesi anlattığı anıyla uyumludur?</b>",
  ["2. kare, çünkü üzgün anı üzgün bir ifadeyle anlatılmıştır", "1. kare, çünkü gülen yüz dinleyiciyi rahatlatır", "İki kare de uyumludur", "İki kare de uyumsuzdur"], "Uyum.",
  {"B": "Uyumsuz.", "C": "1 uyumsuz.", "D": "2 uyumlu."}, "K9 yüz ifadesi uyumu"))
S.append(q("Z", ["sahne"], "V06", "", "<b>Kerem'in sahnedeki üç durak noktasını kullanmasının amacı hangisidir?</b>",
  ["Konuşmasının bölümlerini mekânda da ayırarak dinleyicinin akışı izlemesini kolaylaştırmak", "Sahnede sürekli koşarak heyecan yaratmak", "Perdenin arkasına saklanmak", "Konuşmayı tek noktadan yapmak"], "Bölüm-mekân.",
  {"B": "Değil.", "C": "Değil.", "D": "Ters."}, "K10 sahne kullanımı"))
S.append(gr("K", ["sütun"], "<b>Grafiğe göre sunumlarda en sık gözlenen beden dili sorunu hangisidir?</b>",
  ["Tek yöne bakma", "Sırtını dönme", "Elleri cepte", "Uyumsuz yüz ifadesi"], "11.",
  {"B": "6.", "C": "4.", "D": "3."}, "K11 en sık sorun"))
S.append(gr("O", ["hesap"], "<b>Göz temasıyla doğrudan ilgili iki sorunu (tek yöne bakma ve sırtını dönme) yaşayan öğrenci sayısı toplam kaçtır?</b>",
  ["17", "11", "15", "7"], "11+6.", {"B": "Tek.", "C": "Yanlış.", "D": "Diğer."}, "K12 toplam"))
S.append(gr("Z", ["yorum"], "<b>Grafiğe göre öğretmenin bir sonraki derste öncelikle çalıştırması gereken beceri hangisidir?</b>",
  ["Bakışları bütün dinleyicilere dağıtma", "Yüz ifadesini konuya uydurma", "Elleri doğru kullanma", "Sahnede yürüme"], "En sık.",
  {"B": "En az.", "C": "Az.", "D": "Grafikte yok."}, "K13 grafikten öncelik"))
S.append(t("K", ["tanım"], "<b>Aşağıdakilerden hangisi konuşmada beden dilinin öğelerinden biri değildir?</b>",
  ["Konuşmanın konusunun seçilmesi", "Jest ve mimikler", "Göz teması", "Duruş"], "İçerik.",
  {"B": "Öge.", "C": "Öge.", "D": "Öge."}, "K14 beden dili öğeleri"))
S.append(t("O", ["hatalı"], "\"Sunum yapan Arda, konuşması boyunca elindeki kâğıdı katlayıp açtı ve sürekli ayağını salladı.\"\n\n<b>Arda'nın davranışlarının dinleyiciler üzerindeki olası etkisi hangisidir?</b>",
  ["Dinleyicilerin dikkatinin konuşmadan uzaklaşması", "Konuşmanın daha anlaşılır olması", "Dinleyicilerin konuya odaklanması", "Arda'nın daha güvenilir görünmesi"], "Dikkat dağıtıcı.",
  {"B": "Ters.", "C": "Ters.", "D": "Ters."}, "K15 dikkat dağıtıcı hareket"))
S.append(t("Z", ["öncüllü"], "\"Sınıfta konuşma yapan Duru: (I) Önemli bir noktayı söylerken dinleyicilere doğru bir adım attı. (II) Komik bir anıyı anlatırken kaşlarını çatıp sert bir ifade takındı. (III) Sayıları sayarken parmaklarıyla gösterdi.\"\n\n<b>Duru'nun hangi davranışları beden dilini etkili kullandığını gösterir?</b>",
  ["I ve III", "Yalnız I", "I ve II", "II ve III"], "II uyumsuz.",
  {"B": "III de.", "C": "II hatalı.", "D": "II hatalı."}, "K16 öncüllü etkili davranış"))
S.append(t("O", ["mekân-ses"], "\"Okul bahçesinde açık havada konuşma yapacak olan Batu'nun önünde geniş bir dinleyici topluluğu vardır.\"\n\n<b>Batu'nun mekânı dikkate alarak yapması gereken en uygun davranış hangisidir?</b>",
  ["Topluluğun herkes tarafından görülebileceği bir noktada durup sesini ve hareketlerini mekânın genişliğine göre ayarlaması", "Dinleyicilere arkasını dönerek binaya bakması", "Bir ağacın arkasında durup konuşması", "Fısıltıyla konuşup hareketsiz durması"], "Mekâna uyum.",
  {"B": "Ters.", "C": "Görünmez.", "D": "Duyulmaz."}, "K17 açık mekân"))
S.append(t("K", ["mimik"], "<b>Aşağıdaki durumların hangisinde konuşmacının gülümsemesi en uygun olur?</b>",
  ["Sınıfı selamlayıp konuşmaya başlarken", "Bir deprem felaketini anlatırken", "Kaybettiği evcil hayvanını anlatırken", "Bir arkadaşının hastalığından söz ederken"], "Uyum.",
  {"B": "Uyumsuz.", "C": "Uyumsuz.", "D": "Uyumsuz."}, "K18 mimik uyumu"))
S.append(t("Z", ["uzun şıklı"], "<b>Aşağıdaki konuşmacılardan hangisi beden dilini ve mekânı en etkili biçimde kullanmıştır?</b>",
  ["Nil, dinleyicilerin hepsini görebileceği bir yerde dik durdu, bakışlarını salonun her yanına çevirdi, konuşmasının bölümlerine geçerken sahnede birkaç adım atıp söylediklerini uygun jestlerle destekledi.", "Emir, kürsünün arkasına saklanarak gözünü notlarından hiç ayırmadan konuştu.", "Asya, konuşması boyunca sahnede durmadan bir uçtan öbür uca yürüdü.", "Ozan, ciddi bir konuyu anlatırken sürekli gülerek ellerini cebinde tuttu."], "Bütün öğeler.",
  {"B": "Temas yok.", "C": "Aşırı.", "D": "Uyumsuz."}, "K19 en etkili kullanım"))
S.append(t("O", ["öz denetim"], "\"Konuşmasını video ile kaydedip izleyen Ece, sunum boyunca hep yere baktığını fark etti.\"\n\n<b>Ece'nin bir sonraki konuşmasında yapması gereken değişiklik hangisidir?</b>",
  ["Başını kaldırıp dinleyicilerle göz teması kurması", "Daha hızlı konuşması", "Konuşmasını kısaltması", "Sesini kısması"], "Göz teması.",
  {"B": "İlgisiz.", "C": "İlgisiz.", "D": "İlgisiz."}, "K20 düzeltme"))
O = []
O.append(M("K", "resim", R + D["V01"].strip(),
  [("a", "Emre'nin doğru duruşunun hangi karede olduğunu yazınız.", "2. kare", 4),
   ("b", "Diğer iki karedeki duruş hatalarını açıklayınız.", "1: eğik, özgüvensiz; 3: sırtı dönük", 8)],
  "a ve b doğru: 12 puan.", "a 4; b 8.", "Yanıt yok.", **W("V01")))
O.append(M("O", "resim", R + D["V02"].strip(),
  [("a", "Konuşmacının göz temasındaki yanlışı yazınız.", "Yalnız ortaya bakıyor", 6),
   ("b", "Bu yanlışın dinleyicilere etkisini açıklayınız.", "Yandakiler ilgisini kaybeder", 6)],
  "a ve b doğru: 12 puan.", "a 6; b 6.", "Yanıt yok.", **W("V02")))
O.append(M("O", "resim", R + D["V04"].strip(),
  [("a", "Konuşmacı için en uygun yeri belirtiniz.", "U'nun açık ucunda orta", 6),
   ("b", "Seçiminizi iki gerekçeyle açıklayınız.", "Herkes görür; göz teması kolay", 6)],
  "a ve b doğru: 12 puan.", "a 6; b 6.", "Yanıt yok.", **W("V04")))
O.append(M("Z", "grafik", GT.strip(),
  [("a", "En sık ve en az gözlenen sorunları sayılarıyla yazınız.", "Tek yöne bakma 11; uyumsuz yüz ifadesi 3", 5),
   ("b", "En sık gözlenen sorun için iki çözüm önerisi yazınız.", "Bakışları dağıtma, prova", 6)],
  "a ve b doğru: 11 puan.", "a 5; b 6.", "Grafik okunamamış.", **W("G01")))
O.append(M("Z", "metin", "Okulunuzun konferans salonunda \"Teknoloji bağımlılığı\" konulu bir konuşma yapacaksınız. Konuşmanız sırasında beden dilini ve mekânı nasıl kullanacağınızı anlatan bir hazırlık planı yazınız. Planınızda duruşunuzu, göz temasını, en az iki jest ve yüz ifadesi kullanımını, sahnedeki yerinizi ve hareketlerinizi konuşmanızın giriş, gelişme ve sonuç bölümleriyle ilişkilendirerek açıklayınız.",
  [], "Ölçütlerin tamamı: 53 puan.", "Duruş (8); göz teması (10); jest-mimik (12); mekân kullanımı (10); bölümlerle ilişki (6); yazım (7).", "Metin yok.",
  puan=53, beklenen="Beden dili ve mekân kullanımını bölümlerle ilişkilendiren hazırlık planı.", cevap_mm=140))
bitir(7, K, MET, H, "T7_K25", "Beden dili ve mekân", S, O, kok)
