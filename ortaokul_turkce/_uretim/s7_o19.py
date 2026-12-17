"""7 · T.O.7.19 · Söz sanatları · Test 01 (20) + OYSS 01 (5)."""
import sys; sys.path.insert(0, "/mnt/project-files/ortaokul_turkce/_calisma/gen5")
from ortak5 import *
K = "T.O.7.19"; MET = "Metindeki söz sanatlarını belirlemeye yönelik çözümleme yapabilme"
H = "1. Tema · 1-6. hafta · söz sanatları"
ETIKETLI = {}
TARIF = {
 "V01": "Gülen güneş, kol açan ağaçlar, el sallayan çiçek.", "V02": "Martı ile dalga konuşuyor.",
 "V03": "Can'ın dağ gibi çantası.", "V04": "Bulutlar ve pamuk şekeri.", "V05": "Üfleyen rüzgâr yüzü.",
 "V06": "Emre'nin gözyaşları odayı doldurmuş.", "V07": "Radyo ile oyuncak ayı konuşuyor.",
 "V08": "Dağ gibi dede.", "V09": "Ağlayan kalem, teselli eden silgi.", "V10": "Dört söz sanatı kartı.",
 "G01": "Sütun grafik: bir şiirde söz sanatlarının sayısı.", "G02": "Sütun grafik: öğrencilerin söz sanatı sorularındaki doğru sayısı.",
}
kok, SET, V, W = kur(7, K, TARIF, ETIKETLI)
GK = "/mnt/project-files/gorseller/turkce/7/T.O.7.19/"
bar(GK + "T7_O19_G01.png", ["Kişileştirme", "Benzetme", "Abartma", "Konuşturma"], [7, 5, 3, 2], "Bir şiirde söz sanatlarının kullanım sayısı", 8, "Sayı")
bar(GK + "T7_O19_G02.png", ["Benzetme", "Kişileştirme", "Konuşturma", "Abartma"], [24, 18, 20, 12], "Sınıfta söz sanatını doğru bulan öğrenci sayısı", 30, "Öğrenci")
R = "Görseli inceleyiniz.\n\n"
D = {k: "Görselde " + v + "\n\n" for k, v in {
"V01": "yüzü gülümseyen bir güneş, dallarını kollarını açar gibi yana uzatmış iki ağaç ve okula yürüyen Ali ile Elif'e yaprağıyla el sallayan bir çiçek vardır.",
"V02": "kayalıktaki bir martı ile kıyıya vuran gözlü bir dalga karşılıklı konuşmaktadır; ikisinin de ağzından konuşma balonları çıkmaktadır.",
"V03": "Can, sırtında kendisinden üç kat büyük, tepesinde kar ve bayrak bulunan dağ gibi bir okul çantasıyla eğilerek yürümektedir; yanından geçen Zeynep'in çantası normal boyuttadır.",
"V04": "iki kare vardır: 1. karede mavi gökte kabarık beyaz bulutlar, 2. karede bir tabak pamuk şekeri ve pamuk yumakları bulunmaktadır.",
"V05": "rüzgâr, bulutun içinde yanakları şişmiş, üfleyen bir yüz olarak çizilmiştir; üflediği yönde bir şapka uçmakta, ağaçlar eğilmekte, bir nine şemsiyesini tutmaya çalışmaktadır.",
"V06": "Emre ağlamaktadır; gözyaşları iki çeşme gibi akmakta, oda bileğe kadar suyla dolmuş, terlik ve kâğıt gemi suda yüzmektedir; annesi kapı aralığından şaşkın bakmaktadır.",
"V07": "eskici arabasında yüzleri olan eski bir radyo ile kolu kopuk bir oyuncak ayı birbirine bakmakta, aralarında iki konuşma balonu bulunmaktadır.",
"V08": "iri yapılı bir dede, arkasındaki dağ silueti ile aynı biçimde ve aynı renk tonunda çizilmiştir; Can dedesine sarılmaktadır.",
"V09": "masada gözlü, gözyaşları akan kırık uçlu bir kurşun kalem ve ona teselli eder gibi yaslanmış bir silgi vardır.",
"V10": "dört kart vardır: 1 gülen güneş, 2 konuşma balonlarıyla birbiriyle konuşan iki ağaç, 3 yan yana bulut ve pamuk, 4 ev kadar büyük bir karpuz taşıyan çocuk.",
}.items()}
ILKE = "Benzetme (benzerlik ilişkisi), kişileştirme (insan özelliği verme), konuşturma (insan dışı varlıkları konuşturma) ve abartma (olduğundan çok büyük/küçük gösterme) söz sanatlarıdır."
def q(z, kal, v, metin, kok_, o, veri, c, mantik, **k):
    return Q(z, ["görselli"] + kal, "resim", R + D[v] + metin + kok_, o, "A", ILKE, veri, "Doğru cevap A'dır.", c, beceri="söz sanatı", mantik=mantik, **k, **V(v))
def g(z, kal, v, kok_, o, veri, c, mantik, **k):
    return Q(z, ["grafikli"] + kal, "grafik", kok_, o, "A", ILKE, veri, "Doğru cevap A'dır.", c, beceri="söz sanatı-grafik", mantik=mantik, **k, **V(v))
def t(z, kal, kok_, o, veri, c, mantik, **k):
    return Q(z, ["metin"] + kal, "metin", kok_, o, "A", ILKE, veri, "Doğru cevap A'dır.", c, beceri="söz sanatı", mantik=mantik, **k)
SS = lambda a, b, c, d: [a, b, c, d]
S = []
S.append(q("K", ["kişileştirme"], "V01", "", "<b>Görseldeki güneş, ağaçlar ve çiçek hangi söz sanatıyla çizilmiştir?</b>",
  SS("Kişileştirme", "Benzetme", "Abartma", "Konuşturma"), "Gülme, kol açma, el sallama: insan davranışı; konuşma yok.",
  {"B": "Sanat karıştırma.", "C": "Sanat karıştırma.", "D": "Konuşma balonu yok."}, "K1 kişileştirme-görsel"))
S.append(q("K", ["konuşturma"], "V02", "", "<b>Görselde öne çıkan söz sanatı hangisidir?</b>",
  SS("Konuşturma", "Abartma", "Benzetme", "Tanık gösterme"), "Martı ve dalga konuşuyor.",
  {"B": "Sanat karıştırma.", "C": "Sanat karıştırma.", "D": "Söz sanatı değil."}, "K2 konuşturma-görsel"))
S.append(q("O", ["abartma"], "V03", "\"Can'ın çantası öyle ağırdı ki sırtında koca bir dağ taşıyordu sanki.\"\n\n", "<b>Görselde ve cümlede çantayla ilgili kullanılan söz sanatları hangileridir?</b>",
  ["Abartma ve benzetme", "Kişileştirme ve konuşturma", "Yalnız konuşturma", "Yalnız kişileştirme"], "Üç kat büyük + dağa benzetme.",
  {"B": "Sanat karıştırma.", "C": "Sanat karıştırma.", "D": "Sanat karıştırma."}, "K3 abartma-benzetme"))
S.append(q("O", ["benzetme"], "V04", "\"Gökteki bulutlar pamuk gibi beyaz ve yumuşaktı.\"\n\n", "<b>Bu benzetmede benzeyen, kendisine benzetilen ve benzetme edatı hangisinde doğru verilmiştir?</b>",
  ["bulutlar – pamuk – gibi", "pamuk – bulutlar – gibi", "bulutlar – beyaz – yumuşak", "gök – bulut – gibi"], "Bulut pamuğa benzetiliyor.",
  {"B": "Ters eşleme.", "C": "Ögeler karıştırılmış.", "D": "Ögeler karıştırılmış."}, "K4 benzetme ögeleri"))
S.append(q("O", ["kişileştirme"], "V05", "\"Rüzgâr yanaklarını şişirdi, ninenin şemsiyesini kapmak için var gücüyle üfledi.\"\n\n", "<b>Bu cümlede rüzgâra verilen insana özgü özellikler hangileridir?</b>",
  ["Yanaklarını şişirmek, bir şeyi kapmak istemek", "Esmek, ağaçları eğmek", "Bulutun içinde olmak", "Şapkayı uçurmak"], "İnsana özgü eylem ve istek.",
  {"B": "Rüzgârın doğal özelliği.", "C": "Doğal konum.", "D": "Doğal etki."}, "K5 insan özelliği"))
S.append(q("Z", ["abartma", "uzun şıklı"], "V06", "\"Emre öyle ağladı ki gözyaşlarından odada sel oldu.\"\n\n", "<b>Bu cümle ve görselle ilgili hangisi doğrudur?</b>",
  ["Emre'nin ağlaması olduğundan çok daha büyük gösterildiği için abartma sanatı yapılmıştır.", "Gözyaşları insan gibi konuşturulduğu için cümlede konuşturma sanatı yapılmıştır.", "Oda, gözyaşlarına benzetildiği için cümlede yalnızca benzetme sanatı yapılmıştır.", "Annenin şaşkınlığı insana özgü bir özellik olduğu için cümlede kişileştirme vardır."], "Sel olacak kadar gözyaşı.",
  {"B": "Konuşma yok.", "C": "Benzetme ilişkisi yok.", "D": "Anne zaten insan."}, "K6 abartma-görsel"))
S.append(q("K", ["konuşturma"], "V07", "\"Radyo, ayıya döndü: 'Biz de bir zamanlar çok sevilirdik, değil mi?' dedi.\"\n\n", "<b>Bu cümlede hangi söz sanatları birlikte kullanılmıştır?</b>",
  ["Konuşturma ve kişileştirme", "Abartma ve benzetme", "Yalnız benzetme", "Yalnız abartma"], "Konuşma + insan duygusu (hatırlama, özlem).",
  {"B": "Sanat karıştırma.", "C": "Sanat karıştırma.", "D": "Sanat karıştırma."}, "K7 konuşturma+kişileştirme"))
S.append(q("O", ["benzetme"], "V08", "", "<b>Görselde dede ile dağın aynı biçim ve renkte çizilmesiyle hangi söz sanatı yansıtılmaktadır?</b>",
  SS("Benzetme", "Konuşturma", "Abartma", "Kişileştirme"), "Dede dağa benzetiliyor (dağ gibi dede).",
  {"B": "Konuşma yok.", "C": "Büyütme ölçüsüz değil.", "D": "Dağa insan özelliği verilmiyor."}, "K8 benzetme-görsel"))
S.append(q("Z", ["öncüllü"], "V09", "I. Kalemin ağlaması kişileştirmedir.\nII. Silginin kalemi teselli etmesi kişileştirmedir.\nIII. Görselde konuşturma sanatı vardır.\n\n", "<b>Numaralanmış yargılardan hangileri doğrudur?</b>",
  ["I ve II", "Yalnız III", "II ve III", "I, II ve III"], "Konuşma balonu yok.",
  {"B": "Konuşma yok.", "C": "III yanlış.", "D": "III yanlış."}, "K9 öncül-kişileştirme", sabit_sira=True))
S.append(q("Z", ["eşleştirme"], "V10", "", "<b>Kartlar 1'den 4'e sırasıyla hangi söz sanatlarıyla eşleşir?</b>",
  ["Kişileştirme – konuşturma – benzetme – abartma", "Konuşturma – kişileştirme – abartma – benzetme", "Benzetme – abartma – kişileştirme – konuşturma", "Abartma – benzetme – konuşturma – kişileştirme"], "Gülen güneş, konuşan ağaç, bulut-pamuk, dev karpuz.",
  {"B": "Sıra hatası.", "C": "Sıra hatası.", "D": "Sıra hatası."}, "K10 dört kart"))
S.append(g("O", ["öncüllü"], "G01", "Grafikte bir şiirde söz sanatlarının kaç kez kullanıldığı verilmiştir: kişileştirme 7, benzetme 5, abartma 3, konuşturma 2.\n\nI. Şiirde en çok kişileştirme kullanılmıştır.\nII. Benzetme ve abartmanın toplamı kişileştirmeden fazladır.\nIII. Konuşturma, abartmadan daha çok kullanılmıştır.\n\n<b>Numaralanmış yargılardan hangileri doğrudur?</b>",
  ["I ve II", "Yalnız III", "II ve III", "I, II ve III"], "7 en çok; 8 > 7; 2 < 3.",
  {"B": "Grafik yanlış okunmuş.", "C": "Grafik yanlış okunmuş: III.", "D": "Grafik yanlış okunmuş: III."}, "K11 grafik-sanat", sabit_sira=True))
S.append(g("Z", ["bağlam"], "G02", "Bir sınıfta 30 öğrenciye her söz sanatından birer örnek sorulmuştur. Grafikte doğru bulan öğrenci sayıları verilmiştir: benzetme 24, kişileştirme 18, konuşturma 20, abartma 12.\n\n<b>Öğretmen, en çok zorlanılan sanat için ek etkinlik yapmak isterse hangi sanatı seçmelidir?</b>",
  ["Abartma", "Kişileştirme", "Benzetme", "Konuşturma"], "12 en az doğru.",
  {"B": "Grafik yanlış okunmuş: 18.", "C": "Ters okuma: en çok doğru.", "D": "Grafik yanlış okunmuş: 20."}, "K12 grafik-karar"))
S.append(t("K", ["benzetme"], "\"Annemin sesi, bahar sabahı gibi yumuşacıktı.\"\n\n<b>Bu cümlede hangi söz sanatı vardır?</b>",
  SS("Benzetme", "Abartma", "Konuşturma", "Kişileştirme"), "\"gibi\" + benzerlik.",
  {"B": "Abartma yok.", "C": "Konuşma yok.", "D": "İnsan özelliği verilmiyor."}, "K13 benzetme-metin"))
S.append(t("O", ["kişileştirme"], "\"Yaşlı çınar, mahallenin bütün çocuklarını gölgesinde şefkatle büyüttü.\"\n\n<b>Bu cümlede çınara insana özgü hangi özellik verilmiştir?</b>",
  ["Şefkat göstermek ve çocuk büyütmek", "Yaşlı olmak", "Gölge yapmak", "Mahallede bulunmak"], "Şefkat insana özgüdür.",
  {"B": "Ağaç da yaşlanır.", "C": "Ağacın doğal özelliği.", "D": "Doğal konum."}, "K14 özellik ayırt"))
S.append(t("Z", ["öncüllü"], "\"(I) Deniz, kıyıya fısıldadı: 'Yarın fırtına var, hazırlan.' (II) Babamın kolları demir gibi sağlamdı. (III) Bu kadar çok ödevle bin yıl uğraşsam bitiremem. (IV) Sokak lambası, geç kalan yolcuları sabırla bekliyordu.\"\n\n<b>Numaralanmış cümlelerde sırasıyla hangi söz sanatları kullanılmıştır?</b>",
  ["Konuşturma – benzetme – abartma – kişileştirme", "Kişileştirme – abartma – benzetme – konuşturma", "Benzetme – konuşturma – kişileştirme – abartma", "Konuşturma – abartma – benzetme – kişileştirme"], "Konuşan deniz; demir gibi; bin yıl; bekleyen lamba.",
  {"B": "Sıra hatası.", "C": "Sıra hatası.", "D": "II ve III karıştırılmış."}, "K15 dört cümle"))
S.append(t("O", ["abartma"], "<b>Aşağıdaki cümlelerin hangisinde abartma sanatı vardır?</b>",
  ["Öyle acıkmıştım ki bir fili bütün olarak yiyebilirdim.", "Kardeşim kuş gibi hafif adımlarla yürüdü.", "Saat, odadaki sessizliği tik taklarıyla bozuyordu.", "Kedi bana dönüp 'Mamam nerede?' diye sordu."], "Fili yemek: aşırı büyütme.",
  {"B": "Benzetme.", "C": "Kişileştirme.", "D": "Konuşturma."}, "K16 abartma bulma"))
S.append(t("K", ["konuşturma"], "<b>Aşağıdaki cümlelerin hangisinde konuşturma sanatı vardır?</b>",
  ["Karınca, ağustosböceğine 'Yazın neden kışa hazırlanmadın?' dedi.", "Ağaçlar rüzgârda dans ediyordu.", "Gözleri yıldızlar gibi parlıyordu.", "Sevinçten havalara uçtum."], "İnsan dışı varlık konuşuyor.",
  {"B": "Kişileştirme.", "C": "Benzetme.", "D": "Abartma."}, "K17 konuşturma bulma"))
S.append(t("Z", ["uzun şıklı"], "\"Eski ev, yıllardır kimse uğramadığı için küsmüş gibi kapılarını sımsıkı kapatmıştı.\"\n\n<b>Bu cümleyle ilgili hangisi doğrudur?</b>",
  ["Eve insana özgü küsme duygusu verildiği için kişileştirme sanatı yapılmıştır.", "Ev konuşturulduğu için cümlede konuşturma sanatı yapılmış, kapılar da insana benzetilmiştir.", "Evin kapıları olduğundan çok büyük gösterildiği için cümlede abartma sanatı vardır.", "Cümlede hiçbir söz sanatı yoktur; yalnızca evin eski olduğu bilgisi verilmiştir."], "Küsmek insana özgü.",
  {"B": "Konuşma yok.", "C": "Büyütme yok.", "D": "Ters yorum."}, "K18 küsen ev"))
S.append(t("O", ["bağlam"], "\"Kar, kasabanın üstüne ________ yağıyordu.\"\n\n<b>Boşluğa hangisi getirilirse cümlede benzetme sanatı oluşur?</b>",
  ["beyaz bir yorgan gibi", "sessizce ve yavaş yavaş", "bütün gece boyunca", "kasabayı yerle bir edercesine"], "\"gibi\" ile benzerlik.",
  {"B": "Sanat yok.", "C": "Sanat yok.", "D": "Abartma."}, "K19 boşluk-benzetme"))
S.append(t("K", ["amaç"], "\"Şair, şiirinde 'Dağlar yaslanmış göğe, uyuyor derin derin' dizesini kullanmıştır.\"\n\n<b>Şairin bu dizede kişileştirmeye başvurmasının şiire en önemli katkısı hangisidir?</b>",
  ["Doğayı canlı ve duygulu göstererek anlatımı etkileyici kılması", "Dağların yüksekliğini sayıyla vermesi", "Dağların adlarını sıralaması", "Okura bilimsel bilgi vermesi"], "Kişileştirme anlatımı canlandırır.",
  {"B": "Sayı yok.", "C": "Ad yok.", "D": "Şiirsel dil."}, "K20 işlev"))
O = []
O.append(M("K", "resim", R + D["V10"].strip(),
  [("a", "Dört kartın her birinin hangi söz sanatını gösterdiğini yazınız.", "1 kişileştirme, 2 konuşturma, 3 benzetme, 4 abartma", 6),
   ("b", "Kartlardan birine uygun bir cümle yazınız.", "Seçilen sanata uygun cümle", 6)],
  "a ve b doğru: 12 puan.", "a her kart 1,5; b 6.", "Eşleştirme yapılmamış.", **W("V10")))
O.append(M("O", "metin", "\"(I) Deniz, kıyıya fısıldadı: 'Yarın fırtına var, hazırlan.' (II) Babamın kolları demir gibi sağlamdı. (III) Bu kadar çok ödevle bin yıl uğraşsam bitiremem. (IV) Sokak lambası, geç kalan yolcuları sabırla bekliyordu.\"",
  [("a", "Her cümledeki söz sanatını yazınız.", "I konuşturma, II benzetme, III abartma, IV kişileştirme", 6),
   ("b", "II. cümledeki benzetmenin ögelerini yazınız.", "Benzeyen: kollar; benzetilen: demir; edat: gibi; yön: sağlamlık", 6)],
  "a ve b doğru: 12 puan.", "a her cümle 1,5; b 6.", "Sanatlar belirlenmemiş."))
O.append(M("O", "resim", R + D["V07"].strip(),
  [("a", "Radyo ile ayı arasında geçen iki cümlelik bir konuşma yazınız.", "Konuşturma içeren iki cümle", 6),
   ("b", "Yazdığınız konuşmada hangi söz sanatlarını kullandığınızı açıklayınız.", "Konuşturma; duygu verildiyse kişileştirme", 6)],
  "a ve b doğru: 12 puan.", "a 6; b 6.", "Konuşma yazılmamış.", **W("V07")))
O.append(M("Z", "grafik", "Grafikte bir şiirde söz sanatlarının kaç kez kullanıldığı verilmiştir: kişileştirme 7, benzetme 5, abartma 3, konuşturma 2.",
  [("a", "Şiirde toplam kaç söz sanatı kullanıldığını ve en az kullanılanı yazınız.", "17; konuşturma", 5),
   ("b", "Şiirin kişileştirmeyi çok kullanmasının anlatıma etkisini yazınız.", "Doğa/varlıklar canlı ve duygulu görünür", 6)],
  "a ve b doğru: 11 puan.", "a 5; b 6.", "Grafik okunamamış.", **W("G01")))
O.append(M("Z", "metin", "Okulunuzun bahçesini ya da bir mevsimi anlatan kısa bir metin yazınız. Metninizde benzetme, kişileştirme, konuşturma ve abartma sanatlarının her birini en az bir kez kullanınız. Metnin altına her sanatı kullandığınız cümleyi yazıp hangi sanat olduğunu gerekçesiyle belirtiniz. Metniniz en az 8 cümle olsun.",
  [], "Ölçütlerin tamamı: 53 puan.", "Dört sanatın doğru kullanımı (her biri 7) 28; gerekçeler (her biri 2) 8; tutarlılık ve akıcılık 6; en az 8 cümle 3; yazım-noktalama 8.", "Metin yazılmamış.",
  puan=53, beklenen="Dört söz sanatının kullanıldığı ve gerekçelendirildiği en az 8 cümlelik metin.", cevap_mm=120))
bitir(7, K, MET, H, "T7_O19", "Söz Sanatları", S, O, kok)
