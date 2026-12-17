"""7 · T.D.7.18 · Söz sanatlarını belirleme · Test 01 (20) + OYSS 01 (5)."""
import sys; sys.path.insert(0, "/mnt/project-files/ortaokul_turkce/_calisma/gen5")
from ortak5 import *
K = "T.D.7.18"; MET = "Dinlediğindeki/izlediğindeki söz sanatlarını belirlemeye yönelik çözümleme yapabilme"
H = "1. Tema · 3-4. hafta · söz sanatları"
ETIKETLI = {}
TARIF = {
 "V01": "Gülümseyen güneş, esneyen bulut.", "V02": "Kedi ≈ kar.", "V03": "Emre'nin bulutlara değen kitap yığını.",
 "V04": "Kedi ve köpek konuşuyor.", "V05": "Uyuyan köy ve gülümseyen ay.", "V06": "Dört panel: gözyaşı deresi, kurt-Kerem, yüzlü ağaç, konuşan kedi.",
 "G01": "Sütun grafik: bir şiir dinletisinde söz sanatlarının sayısı.",
}
kok, SET, V, W = kur(7, K, TARIF, ETIKETLI)
GK = "/mnt/project-files/gorseller/turkce/7/T.D.7.18/"
bar(GK + "T7_D18_G01.png", ["Benzetme", "Kişileştirme", "Konuşturma", "Abartma"], [9, 6, 2, 4], "Şiir dinletisinde kullanılan söz sanatları", 10, "Kullanım sayısı")
R = "Görseli inceleyiniz.\n\n"
D = {k: "Görselde " + v + "\n\n" for k, v in {
"V01": "bir animasyon karesi vardır: yüzü olan, gülümseyen bir güneş ve ağzı açık esneyen bir bulut; ortada bir çınar ağacı bulunur.",
"V02": "sunum perdesinde solda beyaz bir kedi, sağda kar tanesi ve kar yığını vardır; aralarında yaklaşık eşittir işareti bulunur.",
"V03": "bir çizgi filmde Emre'nin sırtındaki kitap yığını apartman boyunu aşmış, bulutlara değmektedir; Emre'nin alnından iri ter damlaları akmaktadır. Yanda kesik çizgili bir kutuda gerçek boyuttaki küçük kitap yığını gösterilmiştir.",
"V04": "bir animasyonda bahçede kedi ile köpek karşılıklı oturmaktadır; ikisinin de üstünde konuşma balonu vardır; aralarında bir top bulunur.",
"V05": "bir gece animasyonu vardır: uyuyan bir köyün üstünde yüzü olan, gözleri kapalı ve gülümseyen bir dolunay; evlerin pencereleri karanlıktır. Ekranın altında radyo dinletisi simgesi vardır.",
"V06": "numaralı dört panel vardır: 1. gözyaşlarından oluşmuş bir dere; 2. bir kurt ve yanında dik duran Kerem, aralarında yaklaşık eşittir işareti; 3. gövdesinde göz ve gülümseyen ağız çizilmiş bir ağaç; 4. konuşma balonlu bir kedi.",
}.items()}
ILKE = "Söz sanatları (benzetme, kişileştirme, konuşturma, abartma) anlatımı güçlendirir ve dinleyicinin zihninde canlı imgeler oluşturur."
def q(z, kal, v, metin, kok_, o, veri, c, mantik, **k):
    return Q(z, ["görselli"] + kal, "resim", R + D[v] + metin + kok_, o, "A", ILKE, veri, "Doğru cevap A'dır.", c, beceri="söz sanatları", mantik=mantik, **k, **V(v))
def gr(z, kal, kok_, o, veri, c, mantik, **k):
    return Q(z, ["grafikli"] + kal, "grafik", GT + kok_, o, "A", ILKE, veri, "Doğru cevap A'dır.", c, beceri="söz sanatları", mantik=mantik, **k, **V("G01"))
def t(z, kal, kok_, o, veri, c, mantik, **k):
    return Q(z, ["metin"] + kal, "metin", kok_, o, "A", ILKE, veri, "Doğru cevap A'dır.", c, beceri="söz sanatları", mantik=mantik, **k)
GT = "Grafikte okulda yapılan bir şiir dinletisinde öğrencilerin belirlediği söz sanatlarının kullanım sayıları verilmiştir.\n\n"
S = []
S.append(q("K", ["kişileştirme"], "V01", "", "<b>Animasyonda güneş ve bulut gösterilirken hangi söz sanatından yararlanılmıştır?</b>",
  ["Kişileştirme", "Benzetme", "Abartma", "Konuşturma"], "İnsan özellikleri.", {"B": "Benzetilen yok.", "C": "Abartı yok.", "D": "Konuşma yok."}, "K1 kişileştirme"))
S.append(q("O", ["cümle"], "V01", "", "<b>Bu animasyona en uygun anlatım cümlesi hangisidir?</b>",
  ["\"Güneş gülümsedi, bulut uykulu uykulu esnedi.\"", "\"Güneş bulutun arkasından çıktı.\"", "\"Bugün hava parçalı bulutlu olacak.\"", "\"Çınar ağacı yüz yaşındaydı.\""], "Kişileştirme cümlesi.",
  {"B": "Gerçek.", "C": "Bilgi.", "D": "Gerçek."}, "K2 kişileştirme cümlesi"))
S.append(q("K", ["benzetme"], "V02", "", "<b>Görselde anlatılan söz sanatı ve benzetme yönü hangisidir?</b>",
  ["Benzetme; kedi beyazlık yönüyle kara benzetilmiştir.", "Kişileştirme; kar konuşturulmuştur.", "Abartma; kedi kar kadar büyük gösterilmiştir.", "Benzetme; kedi soğukluk yönüyle kara benzetilmiştir."], "Beyaz.",
  {"B": "Yok.", "C": "Yok.", "D": "Yön yanlış."}, "K3 benzetme yönü"))
S.append(q("O", ["cümle"], "V02", "", "<b>Görsele uygun benzetme cümlesi hangisidir?</b>",
  ["\"Kedimin tüyleri kar gibi bembeyazdı.\"", "\"Kedim karda oynamayı severdi.\"", "\"Kar yağınca kedim içeri girdi.\"", "\"Kedim kardan korkardı.\""], "\"gibi\".",
  {"B": "Gerçek.", "C": "Gerçek.", "D": "Gerçek."}, "K4 benzetme cümlesi"))
S.append(q("K", ["abartma"], "V03", "", "<b>Çizgi filmde Emre'nin kitap yığınının gösterilişinde kullanılan söz sanatı hangisidir?</b>",
  ["Abartma", "Kişileştirme", "Konuşturma", "Benzetme"], "Bulutlara değen.", {"B": "Yok.", "C": "Yok.", "D": "Yok."}, "K5 abartma"))
S.append(q("Z", ["öncüllü"], "V03", "I. Kesik çizgili kutu, kitapların gerçek miktarını göstererek abartmayı fark ettirir.\nII. Abartma, Emre'nin ne kadar yorulduğunu etkili biçimde anlatır.\nIII. Görselde Emre bir hayvana benzetilmiştir.\n\n", "<b>Numaralanmış yargılardan hangileri doğrudur?</b>",
  ["I ve II", "Yalnız I", "II ve III", "I, II ve III"], "III yok.", {"B": "II de.", "C": "III yok.", "D": "III yok."}, "K6 öncüllü abartma"))
S.append(q("O", ["konuşturma"], "V04", "", "<b>Animasyonda kedi ve köpeğin konuşma balonlarıyla gösterilmesi hangi söz sanatıdır?</b>",
  ["Konuşturma", "Abartma", "Benzetme", "Tanık gösterme"], "Hayvan konuşuyor.", {"B": "Yok.", "C": "Yok.", "D": "Düşünce yolu."}, "K7 konuşturma"))
S.append(q("Z", ["fark"], "V04", "", "<b>Bu animasyondaki söz sanatını kişileştirmeden ayıran özellik hangisidir?</b>",
  ["Varlıklara yalnızca insan özelliği verilmekle kalmayıp onların konuşturulması", "Varlıkların renkli çizilmesi", "Varlıkların birbirine benzetilmesi", "Varlıkların olduğundan büyük gösterilmesi"], "Konuşma.",
  {"B": "İlgisiz.", "C": "Benzetme.", "D": "Abartma."}, "K8 konuşturma-kişileştirme farkı"))
S.append(q("K", ["dinleti"], "V05", "", "<b>Bu animasyonla birlikte dinletilen şiirde aşağıdaki dizelerden hangisinin yer alması en uygundur?</b>",
  ["\"Ay, uyuyan köyün üstünde gülümseyerek uyukluyor.\"", "\"Köyde on iki ev vardır.\"", "\"Gece saat on ikiydi.\"", "\"Ay, Dünya'nın uydusudur.\""], "Kişileştirme.",
  {"B": "Bilgi.", "C": "Bilgi.", "D": "Bilgi."}, "K9 görsele uygun dize"))
S.append(q("O", ["eşleştirme"], "V06", "", "<b>Panellerin söz sanatlarıyla eşleştirilmesi hangisinde doğru verilmiştir?</b>",
  ["1 abartma – 2 benzetme – 3 kişileştirme – 4 konuşturma", "1 benzetme – 2 abartma – 3 konuşturma – 4 kişileştirme", "1 kişileştirme – 2 benzetme – 3 abartma – 4 konuşturma", "1 abartma – 2 kişileştirme – 3 benzetme – 4 konuşturma"], "Panel ipuçları.",
  {"B": "Ters.", "C": "Ters.", "D": "2-3 ters."}, "K10 panel eşleme"))
S.append(q("Z", ["cümle-panel"], "V06", "\"Kerem, savaş meydanında bir kurt gibi cesurdu.\"\n\n", "<b>Bu cümle hangi panelle ilişkilidir ve cümlede hangi söz sanatı vardır?</b>",
  ["2. panel; benzetme", "3. panel; kişileştirme", "1. panel; abartma", "4. panel; konuşturma"], "Kurt + gibi.",
  {"B": "Ağaç.", "C": "Dere.", "D": "Kedi."}, "K11 cümle-panel eşleme"))
S.append(gr("K", ["sütun"], "<b>Grafiğe göre dinletide en çok kullanılan söz sanatı hangisidir?</b>",
  ["Benzetme", "Kişileştirme", "Konuşturma", "Abartma"], "9.", {"B": "6.", "C": "2.", "D": "4."}, "K12 grafik en çok"))
S.append(gr("O", ["hesaplama"], "<b>Dinletide toplam kaç söz sanatı belirlenmiştir?</b>",
  ["21", "19", "15", "9"], "9+6+2+4.", {"B": "Yanlış.", "C": "Yanlış.", "D": "Tek değer."}, "K13 grafik toplam"))
S.append(gr("Z", ["oran"], "<b>Grafiğe göre aşağıdakilerden hangisi doğrudur?</b>",
  ["Kişileştirme sayısı, konuşturma sayısının üç katıdır.", "Abartma, benzetmeden daha çok kullanılmıştır.", "Konuşturma en çok kullanılan sanattır.", "Benzetme ile kişileştirme eşit sayıdadır."], "6=3×2.",
  {"B": "4<9.", "C": "En az.", "D": "9≠6."}, "K14 grafik oran"))
S.append(t("K", ["abartma"], "\"Dinlenen hikâyeden: 'O kadar acıkmıştım ki bir fili bile yiyebilirdim.'\"\n\n<b>Bu cümlede hangi söz sanatı vardır?</b>",
  ["Abartma", "Benzetme", "Kişileştirme", "Konuşturma"], "Fil yemek.", {"B": "Gibi yok.", "C": "Yok.", "D": "Yok."}, "K15 abartma cümlesi"))
S.append(t("O", ["benzetme öğeleri"], "\"Dinlenen şiirden: 'Annemin sesi bir ninni gibi yumuşacıktı.'\"\n\n<b>Bu dizedeki benzetmenin öğeleri hangisinde doğru verilmiştir?</b>",
  ["Benzeyen: annenin sesi – Benzetilen: ninni – Yön: yumuşaklık", "Benzeyen: ninni – Benzetilen: annenin sesi – Yön: yumuşaklık", "Benzeyen: anne – Benzetilen: ses – Yön: güzellik", "Benzeyen: annenin sesi – Benzetilen: ninni – Yön: yükseklik"], "Öğeler.",
  {"B": "Ters.", "C": "Yanlış.", "D": "Yön yanlış."}, "K16 benzetme öğeleri"))
S.append(t("Z", ["öncüllü"], "I. \"Rüzgâr, pencereme vurup beni dışarı çağırdı.\"\nII. \"Kardeşim aslan gibi güçlüdür.\"\nIII. \"Bu yolu bin kere anlattım sana!\"\nIV. \"Sokak lambası bütün gece nöbet tuttu.\"\n\n<b>Numaralanmış cümlelerden hangilerinde kişileştirme vardır?</b>",
  ["I ve IV", "I ve II", "II ve III", "III ve IV"], "Rüzgâr çağırıyor, lamba nöbet.",
  {"B": "II benzetme.", "C": "Benzetme, abartma.", "D": "III abartma."}, "K17 öncüllü kişileştirme"))
S.append(t("O", ["uzun şıklı"], "<b>Aşağıdaki cümlelerin hangisinde konuşturma sanatı vardır?</b>",
  ["\"Yaşlı çınar, yanındaki fidana 'Sabırlı ol, bir gün sen de büyüyeceksin.' dedi.\"", "\"Yaşlı çınarın dalları rüzgârda yavaşça sallanıyordu ve yapraklar hışırdıyordu.\"", "\"Çınarın gövdesi o kadar kalındı ki onu yüz kişi bile saramazdı.\"", "\"Çınar, ormanın bilge bir dedesi gibi tepede yalnız başına duruyordu.\""], "Konuşma.",
  {"B": "Betimleme.", "C": "Abartma.", "D": "Benzetme."}, "K18 konuşturma seçme"))
S.append(t("K", ["işlev"], "\"Bir radyo programında sunucu 'Deniz bugün öfkeli, dalgalar kıyıyı yumrukluyor.' demiştir.\"\n\n<b>Sunucunun bu söz sanatını kullanmasının dinleyiciye etkisi hangisidir?</b>",
  ["Denizin ne kadar dalgalı olduğunu zihinde canlı bir görüntüyle canlandırması", "Denizin sıcaklığını öğrenmesi", "Dalgaların sayısını bilmesi", "Denizin tuzlu olduğunu anlaması"], "İmge.",
  {"B": "Yok.", "C": "Yok.", "D": "Yok."}, "K19 sanatın etkisi"))
S.append(t("Z", ["dönüştürme"], "\"Yağmur yağıyordu.\"\n\n<b>Bu cümle kişileştirme sanatı kullanılarak hangi biçimde yeniden yazılabilir?</b>",
  ["\"Yağmur, pencereyi parmaklarıyla tıklatıp içeri girmek istiyordu.\"", "\"Yağmur, inci taneleri gibi yağıyordu.\"", "\"Yağmur öyle yağdı ki şehir bir okyanusa döndü.\"", "\"Sağanak yağmur bütün gün sürdü.\""], "İnsan davranışı.",
  {"B": "Benzetme.", "C": "Abartma.", "D": "Gerçek."}, "K20 sanata dönüştürme"))
O = []
O.append(M("K", "resim", R + D["V01"].strip(),
  [("a", "Animasyondaki söz sanatını adlandırınız.", "Kişileştirme", 6),
   ("b", "Görsele uygun, bu sanatı içeren iki cümle yazınız.", "Güneş gülümsedi. Bulut esnedi.", 6)],
  "a ve b doğru: 12 puan.", "a 6; b 6.", "Yanıt yok.", **W("V01")))
O.append(M("O", "resim", R + D["V03"].strip(),
  [("a", "Görseldeki söz sanatını ve kesik çizgili kutunun işlevini yazınız.", "Abartma; gerçek miktarı gösterir", 6),
   ("b", "Görsele uygun abartmalı bir cümle yazınız.", "Sırtımdaki kitaplar dağ kadardı.", 6)],
  "a ve b doğru: 12 puan.", "a 6; b 6.", "Yanıt yok.", **W("V03")))
O.append(M("O", "resim", R + D["V06"].strip(),
  [("a", "Dört paneli söz sanatlarıyla eşleştiriniz.", "1 abartma, 2 benzetme, 3 kişileştirme, 4 konuşturma", 6),
   ("b", "4. panel için uygun bir konuşma cümlesi yazınız.", "Kedi: 'Bugün bana süt verecek misin?'", 6)],
  "a ve b doğru: 12 puan.", "a 6; b 6.", "Yanıt yok.", **W("V06")))
O.append(M("Z", "grafik", GT + "Değerler: benzetme 9, kişileştirme 6, konuşturma 2, abartma 4.",
  [("a", "En çok ve en az kullanılan sanatları ve farklarını yazınız.", "Benzetme 9, konuşturma 2; fark 7", 5),
   ("b", "Konuşturmanın şiirde az kullanılmasının olası nedenini yazınız.", "Daha çok fabl/hikâyede kullanılır vb.", 6)],
  "a ve b doğru: 11 puan.", "a 5; b 6.", "Grafik okunamamış.", **W("G01")))
O.append(M("Z", "metin", "\"Okulumuzun bahçesindeki yaşlı çınar\" konulu, sınıfta sesli okunacak kısa bir metin yazınız. Metninizde benzetme, kişileştirme, konuşturma ve abartma sanatlarının her birinden en az bir örnek kullanınız ve kullandığınız sanatların adını ilgili cümlenin sonunda ayraç içinde belirtiniz.",
  [], "Ölçütlerin tamamı: 53 puan.", "Dört sanatın doğru kullanımı (her biri 10) 40; doğru adlandırma (6); bütünlük ve yazım (7).", "Metin yok.",
  puan=53, beklenen="Dört söz sanatını doğru kullanan ve adlandıran metin.", cevap_mm=140))
bitir(7, K, MET, H, "T7_D18", "Söz Sanatları", S, O, kok)
