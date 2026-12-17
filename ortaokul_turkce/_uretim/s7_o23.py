"""7 · T.O.7.23 · Okuduğunu özetleyebilme · Test 01 (20) + OYSS 01 (5)."""
import sys; sys.path.insert(0, "/mnt/project-files/ortaokul_turkce/_calisma/gen5")
from ortak5 import *
K = "T.O.7.23"; MET = "Okuduğunu özetleyebilme"
H = "1. Tema · 1-6. hafta · özetleme"
ETIKETLI = {}
TARIF = {
 "V01": "Altı kare: model uçak öyküsü.", "V02": "Dört kare: eskici ve oyuncak ayı.", "V03": "Dört kare: cepheye çorap.",
 "V04": "Üç kare: kopya vermeyen Defne.", "V05": "Uzun metin → üç satırlık not kartı.", "V06": "Huni: paragraflar → tek özet cümlesi.",
 "V07": "Film şeridi: üç yıldızlı ana olay.", "V08": "Dört kare: paylaşılan video ve özür.", "V09": "Üç kare: dedenin şemsiye öğüdü.",
 "V10": "Hikâye haritası şablonu.", "G01": "Sütun grafik: özetlerin sözcük sayısı.", "G02": "Sütun grafik: özetlerde yer alan ana olay sayısı.",
}
kok, SET, V, W = kur(7, K, TARIF, ETIKETLI)
GK = "/mnt/project-files/gorseller/turkce/7/T.O.7.23/"
bar(GK + "T7_O23_G01.png", ["Asıl metin", "Ali", "Zeynep", "Can"], [600, 520, 110, 30], "Metin ve özetlerin sözcük sayısı", 650, "Sözcük")
bar(GK + "T7_O23_G02.png", ["Ali", "Zeynep", "Can", "Elif"], [5, 5, 2, 4], "Özette yer alan ana olay sayısı (toplam 5)", 6, "Olay")
R = "Görseli inceleyiniz.\n\n"
D = {k: "Görselde " + v + "\n\n" for k, v in {
"V01": "altı karelik bir öykü vardır: 1 Emre masasında model uçak yapıyor; 2 uçak düşüp kanadı kırılıyor; 3 Emre ve dedesi kanadı yapıştırıyor; 4 yarışma günü uçak havada; 5 Emre kürsünün ikinci basamağında; 6 Emre ve dedesi gülümseyerek madalyaya bakıyor.",
"V02": "dört karelik bir öykü vardır: 1 sokağa el arabasıyla bir eskici geliyor; 2 Can oyuncak ayısını eskiciye veriyor; 3 Can odasında boş rafa bakıp üzülüyor; 4 ertesi gün eskici ayıyı kapıda Can'a geri uzatıyor.",
"V03": "dört karelik bir öykü vardır: 1 nine ve Zeynep lamba ışığında yün çorap örüyor; 2 Ali çorapları sandığa yerleştiriyor; 3 sandıklar kağnıyla karlı yolda gidiyor; 4 cephede bir asker sandığı açmış, çorabı göğsüne bastırıyor.",
"V04": "üç karelik bir öykü vardır: 1 sınavda Can, Defne'den fısıltıyla kâğıdını göstermesini istiyor; 2 Defne başını iki yana sallayıp kâğıdını kapatıyor; 3 teneffüste Defne ve Can birlikte ders çalışıp gülümsüyor.",
"V05": "solda dört paragraflık uzun bir metin, ortada büyük bir ok, sağda üç satırlık bir not kartı vardır; metinde sarıyla vurgulanmış dört cümleden üçü karta bağlanmış, biri bağlanmamıştır.",
"V06": "bir huninin üstünden çok sayıda paragraf kartı dökülmekte, altından tek bir kısa bant (özet cümlesi) çıkıp bir bardağa düşmektedir.",
"V07": "sekiz karelik bir film şeridi vardır: üç karenin üstünde sarı yıldız (ana olay) bulunur: Ali'nin yola çıkışı, köprünün yıkılması, köye varış; öbür karelerde martı, saat, yemek tabağı, yağmur ve köpek gibi ayrıntılar vardır.",
"V08": "dört karelik bir öykü vardır: 1 Emre, Ali'nin düşüşünü telefonla gizlice çekip gülüyor; 2 videoyu paylaşıyor, ekranda kalpler; 3 Ali sınıfta tek başına üzgün, herkes telefonuna bakıp gülüyor; 4 Emre videoyu siliyor, Ali'den özür diliyor ve el sıkışıyorlar.",
"V09": "üç karelik bir öykü vardır: 1 dede kapıda Can'a kara bulutları gösterip şemsiye uzatıyor; 2 Can şemsiyeyi almadan koşuyor ve sağanakta sırılsıklam oluyor; 3 ertesi sabah Can şemsiyesini kendisi alıp dedesine gülümsüyor.",
"V10": "bir hikâye haritası şablonu vardır: ortada başlık kutusu; çevresinde kişi, yer, zaman, olay ve sonuç kutuları bulunmaktadır.",
}.items()}
ILKE = "Özet; metnin ana olaylarını ya da ana düşüncesini, ayrıntılara girmeden, metne sadık kalarak ve kendi cümleleriyle kısaca anlatmaktır."
def q(z, kal, v, metin, kok_, o, veri, c, mantik, **k):
    return Q(z, ["görselli"] + kal, "resim", R + D[v] + metin + kok_, o, "A", ILKE, veri, "Doğru cevap A'dır.", c, beceri="özetleme", mantik=mantik, **k, **V(v))
def t(z, kal, kok_, o, veri, c, mantik, **k):
    return Q(z, ["metin"] + kal, "metin", kok_, o, "A", ILKE, veri, "Doğru cevap A'dır.", c, beceri="özetleme", mantik=mantik, **k)
S = []
S.append(q("O", ["özet seçme", "uzun şıklı"], "V01", "", "<b>Karelerde anlatılan öykünün en iyi özeti hangisidir?</b>",
  ["Emre'nin yaptığı model uçak düşüp kırılır; dedesiyle onarır ve yarışmada ikinci olur.", "Emre masasında uçak yapar. Uçağın rengi kırmızıdır, kanatları uzundur ve dedesi ona yapıştırıcı getirir.", "Emre yarışmada ikinci olur ve madalyasını alır; kürsüde başka çocuklar da vardır.", "Dedesi Emre'ye uçak yapmayı öğretir ve ona eski fotoğraflarını gösterir."], "Başlangıç–sorun–çözüm–sonuç.",
  {"B": "Ayrıntıya boğulma.", "C": "Eksik: sorun ve çözüm yok.", "D": "Metne sadık değil."}, "K1 özet seçme"))
S.append(q("K", ["sıra"], "V02", "", "<b>Öykünün özetinde yer alması gereken olayların doğru sırası hangisidir?</b>",
  ["Eskici gelir – Can ayısını verir – üzülür – eskici ayıyı geri getirir", "Can üzülür – eskici gelir – ayıyı verir – ayı geri gelir", "Eskici ayıyı getirir – Can ayıyı verir – eskici gelir – Can üzülür", "Can ayıyı verir – eskici gelir – ayı geri gelir – Can üzülür"], "Kare sırası.",
  {"B": "Sıra hatası.", "C": "Ters sıra.", "D": "Sıra hatası."}, "K2 olay sırası"))
S.append(q("O", ["tek cümle"], "V03", "", "<b>Öykü tek cümleyle özetlenmek istenirse en uygun cümle hangisidir?</b>",
  ["Ninenin ve çocukların ördüğü çoraplar kağnılarla cepheye ulaşır ve askeri sevindirir.", "Nine lamba ışığında örgü örmeyi çok sever.", "Kağnılar karlı yollarda yavaş ilerler.", "Ali sandıkları düzenli bir biçimde doldurur."], "Bütün kareleri kapsayan cümle.",
  {"B": "Tek kare ayrıntısı.", "C": "Tek kare ayrıntısı.", "D": "Tek kare ayrıntısı."}, "K3 tek cümle"))
S.append(q("O", ["ana fikir"], "V04", "", "<b>Öykünün özetine eklenecek ana düşünce cümlesi hangisidir?</b>",
  ["Doğru olanı yapmak ve gerçek yardım etmek, dostluğu güçlendirir.", "Sınavlar her zaman zordur.", "Teneffüste ders çalışılmalıdır.", "Fısıldayarak konuşmak kibarlıktır."], "Kopya vermeme → birlikte çalışma.",
  {"B": "Dayanaksız.", "C": "Dar kapsam.", "D": "Dayanaksız."}, "K4 ana düşünce"))
S.append(q("Z", ["öncüllü"], "V05", "I. Özet, asıl metinden daha kısadır.\nII. Vurgulanan dört cümleden biri özete alınmamıştır.\nIII. Özet, metnin bütün cümlelerini aynen içerir.\n\n", "<b>Görsele göre numaralanmış yargılardan hangileri doğrudur?</b>",
  ["I ve II", "Yalnız III", "II ve III", "I, II ve III"], "Dört paragraf → üç satır; bir vurgu karta gitmemiş.",
  {"B": "Ters yorum.", "C": "III yanlış.", "D": "III yanlış."}, "K5 strateji öncül", sabit_sira=True))
S.append(q("K", ["benzetme"], "V06", "", "<b>Huni görseliyle özetlemenin hangi özelliği anlatılmaktadır?</b>",
  ["Uzun bir metnin özüne indirgenerek kısaltılması", "Metnin olduğu gibi kopyalanması", "Metne yeni bilgiler eklenmesi", "Metnin daha da uzatılması"], "Çok giriş → tek kısa çıkış.",
  {"B": "Ters yorum.", "C": "Ters yorum.", "D": "Ters yorum."}, "K6 huni"))
S.append(q("O", ["ana olay"], "V07", "", "<b>Film şeridindeki öykünün özetinde hangi bilgilere yer verilmelidir?</b>",
  ["Ali'nin yola çıkması, köprünün yıkılması ve köye varması", "Martı, saat ve yemek tabağı", "Yağmur ve köpek", "Bütün karelerdeki her ayrıntı"], "Yıldızlı kareler ana olay.",
  {"B": "Ayrıntı.", "C": "Ayrıntı.", "D": "Özetin tanımına aykırı."}, "K7 ana-ayrıntı"))
S.append(q("Z", ["uzun şıklı"], "V08", "", "<b>Öykünün özetinde yapılan hangi değişiklik özeti metne sadık olmaktan çıkarır?</b>",
  ["Emre'nin sonunda videoyu silmeyip daha çok kişiyle paylaştığını yazmak", "Emre'nin videoyu gizlice çektiğini \"izinsiz çekti\" diye kendi sözcükleriyle anlatmak", "Ekrandaki kalplerin sayısı gibi ayrıntıları özete almamak", "Ali'nin üzüntüsünü ve Emre'nin özrünü kısa bir cümlede birleştirmek"], "Sonu değiştirmek = sadakatsizlik.",
  {"B": "Kendi cümlesiyle anlatma doğru.", "C": "Ayrıntıyı atma doğru.", "D": "Birleştirme doğru."}, "K8 sadakat"))
S.append(q("O", ["ileti"], "V09", "", "<b>Öykünün özetiyle birlikte verilecek en uygun ders hangisidir?</b>",
  ["Büyüklerin deneyime dayalı öğütlerini dinlemek, bizi zor durumlardan korur.", "Yağmurlu havada dışarı çıkılmaz.", "Şemsiyeler kapının yanında durmalıdır.", "Dedeler her zaman erken kalkar."], "Öğüt → yaşantı → ders.",
  {"B": "Aşırı genelleme.", "C": "Ayrıntı.", "D": "Dayanaksız."}, "K9 ders çıkarma"))
S.append(q("K", ["hikâye haritası"], "V10", "\"Bir kış sabahı köy okulunda Ayşe öğretmen, sobası bozulan sınıfta öğrencileriyle birlikte odun toplayıp sobayı yaktı ve ders sıcak bir sınıfta başladı.\"\n\n", "<b>Bu metin hikâye haritasına aktarıldığında \"zaman\" kutusuna ne yazılmalıdır?</b>",
  ["Bir kış sabahı", "Köy okulu", "Ayşe öğretmen", "Ders sıcak sınıfta başladı"], "Zaman ögesi.",
  {"B": "Yer.", "C": "Kişi.", "D": "Sonuç."}, "K10 harita"))
S.append(Q("O", ["grafikli", "öncüllü"], "grafik", "Grafikte 600 sözcüklük bir metin ile öğrencilerin bu metne yazdığı özetlerin sözcük sayıları verilmiştir: asıl metin 600, Ali 520, Zeynep 110, Can 30.\n\nI. Ali'nin yazısı özet olmaktan çok metnin yeniden yazılmasına yakındır.\nII. Can'ın özeti ana olayları kapsayamayacak kadar kısa olabilir.\nIII. Özetin uzunluğu ne kadar az olursa özet o kadar iyidir.\n\n<b>Numaralanmış yargılardan hangileri doğrudur?</b>",
  ["I ve II", "Yalnız III", "II ve III", "I, II ve III"], "A", ILKE, "520 neredeyse metin kadar; 30 çok kısa; uzunluk tek ölçüt değil.", "Doğru cevap A'dır.",
  {"B": "Aşırı genelleme.", "C": "III yanlış.", "D": "III yanlış."}, beceri="özet-grafik", mantik="K11 grafik-uzunluk", sabit_sira=True, **V("G01")))
S.append(Q("Z", ["grafikli", "bağlam"], "grafik", "Bir öyküde 5 ana olay vardır. Grafikte öğrencilerin özetlerinde bu ana olaylardan kaçına yer verdiği verilmiştir: Ali 5, Zeynep 5, Can 2, Elif 4. Ali'nin özeti 300, Zeynep'in özeti 80 sözcüktür.\n\n<b>Grafik ve verilen bilgilere göre en başarılı özeti kim yazmıştır?</b>",
  ["Zeynep", "Ali", "Elif", "Can"], "A", ILKE, "Tüm ana olaylar + kısa.", "Doğru cevap A'dır.",
  {"B": "Tüm olaylar ama çok uzun.", "C": "Eksik olay.", "D": "Çok eksik."}, beceri="özet-grafik", mantik="K12 grafik-değerlendirme", **V("G02")))
S.append(t("K", ["özet seçme"], "\"Karıncalar yaz boyunca durmadan çalışıp yuvalarına yiyecek taşıdı. Ağustosböceği ise bütün yaz şarkı söyleyip eğlendi. Kış gelince karıncaların yuvası doluydu; ağustosböceği ise aç kaldı ve karıncalardan yardım istedi.\"\n\n<b>Bu metnin en uygun özeti hangisidir?</b>",
  ["Yazın çalışan karıncalar kışa hazırlıklı girer; eğlenen ağustosböceği ise aç kalıp yardım ister.", "Ağustosböceği çok güzel şarkı söyler.", "Karıncalar yuvalarına yiyecek taşır.", "Kış mevsimi çok soğuktur."], "Bütün olayları kapsayan kısa anlatım.",
  {"B": "Tek ayrıntı.", "C": "Eksik.", "D": "Metinde yok."}, "K13 fabl özeti"))
S.append(t("O", ["öncüllü"], "\"Özet yazarken (I) metni dikkatle okuyup ana olayları belirleriz, (II) ayrıntıları ve tekrarları çıkarırız, (III) kendi yorumlarımızı ve duygularımızı ekleriz, (IV) metnin olay sırasına sadık kalırız.\"\n\n<b>Numaralanmış adımlardan hangisi özetleme kurallarına uymaz?</b>",
  ["III", "I", "II", "IV"], "Özete yorum eklenmez.",
  {"B": "Doğru adım.", "C": "Doğru adım.", "D": "Doğru adım."}, "K14 kural ihlali"))
S.append(t("Z", ["bilgilendirici"], "\"Arılar, çiçeklerden topladıkları nektarı kovana taşır. Kovandaki işçi arılar nektarı ağızlarında işleyerek peteklere koyar. Kanat çırparak nektarın suyunu buharlaştırırlar. Su oranı düşen nektar, bala dönüşür ve petek balmumuyla kapatılır.\"\n\n<b>Bu bilgilendirici metnin en uygun özeti hangisidir?</b>",
  ["Arılar nektarı kovana taşıyıp işler ve suyunu buharlaştırarak bala dönüştürür.", "Arıların kanatları çok hızlı çırpar.", "Petekler balmumundan yapılır.", "Nektar çiçeklerde bulunan tatlı bir sıvıdır."], "Sürecin ana adımları.",
  {"B": "Ayrıntı.", "C": "Ayrıntı.", "D": "Metinde tanım yok."}, "K15 süreç özeti"))
S.append(t("O", ["bağlam"], "\"Elif'in özeti: 'Öyküde Kerem adlı çocuk, kaybolan köpeğini üç gün boyunca arar. Bence Kerem çok sabırlı biri, ben olsam pes ederdim. Sonunda köpeğini komşunun bahçesinde bulur.'\"\n\n<b>Elif'in özetindeki sorun hangisidir?</b>",
  ["Özete kişisel görüş eklenmiştir.", "Ana olaylar sırasız verilmiştir.", "Özet metinden uzundur.", "Kişi adları yanlış yazılmıştır."], "\"Bence ..., ben olsam ...\".",
  {"B": "Sıra doğru.", "C": "Dayanaksız.", "D": "Dayanaksız."}, "K16 özet hatası"))
S.append(t("K", ["tanım"], "<b>Aşağıdakilerden hangisi iyi bir özetin özelliği değildir?</b>",
  ["Metindeki bütün ayrıntıları içermesi", "Ana düşünceyi ya da ana olayları içermesi", "Metne sadık kalması", "Kısa ve anlaşılır olması"], "Ayrıntı özete alınmaz.",
  {"B": "Özellik.", "C": "Özellik.", "D": "Özellik."}, "K17 özellik"))
S.append(t("Z", ["uzun şıklı"], "\"Kasabanın tek kütüphanesi taşınma nedeniyle kapanacaktı. Kütüphaneci Hasan Bey, kitapların depoda çürümesine gönlü razı olmadı. Öğrencilerle birlikte her eve birkaç kitap bıraktılar ve kasabada 'kapı kütüphanesi' dönemi başladı. Bir yıl sonra yeni bina açıldığında kitapların neredeyse hepsi geri geldi; üstelik kasabada okuyan sayısı ikiye katlanmıştı.\"\n\n<b>Bu metnin en iyi özeti hangisidir?</b>",
  ["Kütüphane kapanınca Hasan Bey ve öğrenciler kitapları evlere dağıtır; yeni bina açıldığında kitaplar geri döner ve okur sayısı artar.", "Hasan Bey kasabanın en çok kitap okuyan kişisidir ve öğrencilerle birlikte yeni bir kütüphane binası yaptırmaya karar verir.", "Kasabanın kütüphanesi kapanır, kitaplar depoya kaldırılır ve bir yıl boyunca kimse kitap okuyamaz.", "Kasabada yeni bir kütüphane binası açılır ve kasabalılar kitap bağışlayarak rafları doldurmaya başlar."], "Sorun–çözüm–sonuç.",
  {"B": "Metne sadık değil.", "C": "Ters olay.", "D": "Eksik ve yanlış."}, "K18 öykü özeti"))
S.append(t("O", ["anahtar"], "\"Özet yazmadan önce Can, metindeki her paragrafın yanına o paragrafın ana düşüncesini bir iki sözcükle not etti.\"\n\n<b>Can'ın bu çalışması özetlemeye en çok nasıl katkı sağlar?</b>",
  ["Metnin ana düşüncelerini sırasıyla belirleyerek kısa ve tutarlı bir özet yazmasını kolaylaştırır.", "Metindeki bütün ayrıntıları ezberlemesini sağlar.", "Metne yeni bölümler eklemesini sağlar.", "Metnin yazarını tanımasını sağlar."], "Paragraf notları → özetin iskeleti.",
  {"B": "Özetin amacına ters.", "C": "Dayanaksız.", "D": "İlgisiz."}, "K19 strateji-not"))
S.append(t("K", ["ana olay"], "\"Ali sabah kalktı, dişlerini fırçaladı, kahvaltısını yaptı. Okul yolunda yaralı bir kedi gördü. Kediyi kucağına alıp veterinere götürdü; bu yüzden okula geç kaldı. Öğretmeni nedenini öğrenince onu tebrik etti.\"\n\n<b>Bu metin özetlenirken özete ALINMAMASI gereken ayrıntı hangisidir?</b>",
  ["Ali'nin dişlerini fırçalayıp kahvaltı yapması", "Ali'nin yaralı bir kedi görmesi", "Ali'nin kediyi veterinere götürmesi", "Öğretmenin Ali'yi tebrik etmesi"], "Sabah rutini ayrıntıdır.",
  {"B": "Ana olay.", "C": "Ana olay.", "D": "Sonuç."}, "K20 ayrıntı ayıklama"))
O = []
O.append(M("K", "resim", R + D["V02"].strip(),
  [("a", "Öyküyü hikâye haritasının kişi, olay ve sonuç ögelerine göre yazınız.", "Kişi: Can, eskici · Olay: ayıyı verir, üzülür · Sonuç: eskici ayıyı geri getirir", 6),
   ("b", "Öyküyü en fazla üç cümleyle özetleyiniz.", "Sıralı, ayrıntısız, sadık özet", 6)],
  "a ve b doğru: 12 puan.", "a 6; b 6.", "Özet yazılmamış.", **W("V02")))
O.append(M("O", "resim", R + D["V08"].strip(),
  [("a", "Öyküyü iki cümleyle özetleyiniz.", "Emre, Ali'nin düşüşünü çekip paylaşır ve Ali üzülür. Emre videoyu silip özür diler.", 6),
   ("b", "Öykünün iletisini bir cümleyle yazınız.", "İzinsiz paylaşım incitir; hatayı kabul etmek erdemdir", 6)],
  "a ve b doğru: 12 puan.", "a 6; b 6.", "Özet yazılmamış.", **W("V08")))
O.append(M("O", "metin", "\"Kasabanın tek kütüphanesi taşınma nedeniyle kapanacaktı. Kütüphaneci Hasan Bey, kitapların depoda çürümesine gönlü razı olmadı. Öğrencilerle birlikte her eve birkaç kitap bıraktılar ve kasabada 'kapı kütüphanesi' dönemi başladı. Bir yıl sonra yeni bina açıldığında kitapların neredeyse hepsi geri geldi; üstelik kasabada okuyan sayısı ikiye katlanmıştı.\"",
  [("a", "Metnin ana olaylarını üç madde hâlinde yazınız.", "Kütüphane kapanır · Kitaplar evlere dağıtılır · Kitaplar döner, okur artar", 6),
   ("b", "Metni en fazla iki cümleyle özetleyiniz.", "Sadık, kısa özet", 6)],
  "a ve b doğru: 12 puan.", "a 6; b 6.", "Ana olaylar belirlenmemiş."))
O.append(M("Z", "grafik", "Bir öyküde 5 ana olay vardır. Grafikte öğrencilerin özetlerinde bu ana olaylardan kaçına yer verdiği verilmiştir: Ali 5, Zeynep 5, Can 2, Elif 4.",
  [("a", "Hangi öğrencilerin özetinin eksik olduğunu yazınız.", "Can ve Elif", 5),
   ("b", "Can'a özetini geliştirmesi için bir öneri yazınız.", "Ana olayları belirleyip sırayla yazması vb.", 6)],
  "a ve b doğru: 11 puan.", "a 5; b 6.", "Grafik okunamamış.", **W("G02")))
O.append(M("Z", "resim", R + D["V01"].strip() + "\n\nBu karelerdeki öyküyü önce ayrıntılı bir metin olarak yazınız (en az 8 cümle). Ardından yazdığınız metnin özetini en fazla üç cümleyle yazınız. Son olarak metninizden özete almadığınız iki ayrıntıyı yazıp neden almadığınızı açıklayınız.",
  [], "Ölçütlerin tamamı: 53 puan.", "Ayrıntılı metin (en az 8 cümle, kare sırası) 15; özet (ana olaylar, sadakat, kısalık) 20; çıkarılan ayrıntılar ve gerekçe 10; yazım-noktalama 8.", "Metin ve özet yazılmamış.",
  puan=53, beklenen="Kare sırasına uygun en az 8 cümlelik metin, en fazla üç cümlelik özet ve çıkarılan ayrıntıların gerekçesi.", cevap_mm=120, **W("V01")))
bitir(7, K, MET, H, "T7_O23", "Özetleme", S, O, kok)
