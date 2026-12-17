"""8 · T.8.2.5 · Kelimeleri anlamlarına uygun kullanma."""
import sys; sys.path.insert(0, "/home/user/repo/ortaokul_turkce/_uretim")
from ortak8s import *
K = "T.8.2.5"; MET = "Kelimeleri anlamlarına uygun kullanır."; H = "1. Tema · kelimeleri anlamına uygun kullanma"
TARIF = plan(K); kok, SET, V, W = kur(8, K, TARIF, {}); D = betim(K)
ILKE = "Kelimeler gerçek, mecaz ve terim anlamlarıyla kullanılabilir; çok anlamlı kelimenin hangi anlamda kullanıldığı bağlamdan anlaşılır. Doğru anlatım için kelime, bağlama ve anlamına uygun seçilmelidir."
q, t = yapici(K, ILKE, "kelime anlamı", D, V)
om = lambda z, v, g, tam, kis, tur="resim": M(z, tur, R + D[v].strip(), g, tam, kis, "Yanıt yok.", **W(v))
S = []
S.append(q("K", ["gerçek-mecaz"], "V01", "", "<b>\"Sıcak\" kelimesi soldaki ve sağdaki panellerde sırasıyla hangi anlamlarda kullanılabilir?</b>",
  ["Gerçek – mecaz", "Mecaz – gerçek", "Gerçek – gerçek", "Terim – mecaz"], "Çorba / samimi karşılama.",
  {"B": "Ters.", "C": "Sağ mecaz.", "D": "Terim değil."}, "K1 gerçek-mecaz sıcak"))
S.append(q("O", ["tatlı"], "V02", "", "<b>Sağdaki panel için kurulabilecek, \"tatlı\" kelimesini mecaz anlamda kullanan cümle hangisidir?</b>",
  ["\"Bu kedi yavruları çok tatlı.\"", "\"Tabaktaki tatlılar şerbetliydi.\"", "\"Bu baklava fazla tatlı olmuş.\"", "\"Tatlı yemeği sonra yiyelim.\""], "Sevimli.",
  {"B": "Gerçek.", "C": "Gerçek.", "D": "Gerçek."}, "K2 mecaz tatlı"))
S.append(q("K", ["tasarruf"], "V03", "", "<b>Soldaki panel için kullanılabilecek en uygun kelime hangisidir?</b>",
  ["İsraf", "Tasarruf", "Cömertlik", "Düzen"], "Boşa akan su.",
  {"B": "Sağ panel.", "C": "Uymaz.", "D": "Uymaz."}, "K3 israf/tasarruf"))
S.append(q("Z", ["çok anlamlı"], "V04", "\"Irmak, denize ulaşmadan önce üç kola ayrılır.\"\n\n", "<b>Bu cümledeki \"kol\" kelimesi görseldeki hangi karenin anlamıyla örtüşür?</b>",
  ["Akarsuyun kollara ayrılması", "Ali'nin kolunu kaldırması", "Gömleğin kolu", "Kapı kolu"], "Akarsu.",
  {"B": "Organ.", "C": "Giysi.", "D": "Tutamak."}, "K4 çok anlamlı kol"))
S.append(q("O", ["anlam farkı"], "V05", "", "<b>Panellerdeki nesnelerin durumunu sırasıyla en doğru anlatan kelimeler hangisidir?</b>",
  ["Kırık – yırtık – çatlak", "Yırtık – kırık – çatlak", "Çatlak – yırtık – kırık", "Kırık – çatlak – yırtık"], "Vazo, kitap, bardak.",
  {"B": "Ters.", "C": "Ters.", "D": "2-3 ters."}, "K5 yakın anlamlı ayrım"))
S.append(q("Z", ["ses"], "V06", "", "<b>Panellerdeki konuşma biçimleri sırasıyla hangi kelimelerle anlatılmalıdır?</b>",
  ["Fısıldamak – bağırmak – sohbet etmek", "Bağırmak – fısıldamak – sohbet etmek", "Sohbet etmek – bağırmak – fısıldamak", "Fısıldamak – sohbet etmek – bağırmak"], "Sıra.",
  {"B": "Ters.", "C": "Bozuk.", "D": "2-3 ters."}, "K6 konuşma fiilleri"))
S.append(q("O", ["derece"], "V07", "", "<b>Üç bardaktaki içeceklerin sıcaklığını en doğru anlatan kelimeler sırasıyla hangisidir?</b>",
  ["Sıcak – ılık – soğuk", "Ilık – sıcak – soğuk", "Soğuk – ılık – sıcak", "Sıcak – soğuk – ılık"], "Termometre.",
  {"B": "Ters.", "C": "Ters.", "D": "Bozuk."}, "K7 derecelendirme"))
S.append(q("K", ["karşıt"], "V08", "", "<b>İki paneldeki yolları anlatan karşıt anlamlı kelimeler hangisidir?</b>",
  ["Dar – geniş", "Uzun – kısa", "Eski – yeni", "Kalabalık – tenha"], "Genişlik.",
  {"B": "Değil.", "C": "Değil.", "D": "Asıl değil."}, "K8 karşıt anlam"))
S.append(q("Z", ["ateş"], "V09", "\"Can'ın ateşi gece boyunca düşmedi.\"\n\n", "<b>Bu cümledeki \"ateş\" kelimesi hangi panelle örtüşür ve hangi anlamdadır?</b>",
  ["Sağdaki panel; vücut sıcaklığının yükselmesi", "Soldaki panel; yanan odun", "Soldaki panel; öfke", "Sağdaki panel; kamp ateşi"], "Hastalık.",
  {"B": "Değil.", "C": "Değil.", "D": "Karışık."}, "K9 ateş anlamı"))
S.append(q("O", ["düşmek"], "V10", "\"Son haftalarda okuldaki devamsızlık oranı düştü.\"\n\n", "<b>Bu cümledeki \"düşmek\" kelimesinin anlamı görseldeki hangi kareyle örtüşür?</b>",
  ["Tahtada aşağı inen çizgi grafik", "Daldan süzülen yaprak", "Masadan düşen bardak", "Termometredeki düşük düzey ve kar"], "Azalmak.",
  {"B": "Gerçek.", "C": "Gerçek.", "D": "Hava sıcaklığı."}, "K10 düşmek anlamı"))
S.append(q("K", ["tutmak"], "V11", "", "<b>Görseldeki karelerden hangisinde \"tutmak\" kelimesi \"bir yeri birisi için ayırmak\" anlamında kullanılabilir?</b>",
  ["Zeynep'in arkadaşına yer tutması", "Elif'in balon tutması", "Dedenin balık tutması", "Ali'nin taksi tutması"], "Yer ayırma.",
  {"B": "Elde tutma.", "C": "Avlama.", "D": "Kiralama."}, "K11 tutmak anlamı"))
S.append(q("O", ["açmak"], "V12", "\"Öğleden sonra hava açtı, çocuklar bahçeye çıktı.\"\n\n", "<b>Bu cümledeki \"açmak\" kelimesi görseldeki hangi kareyle örtüşür?</b>",
  ["Bulutların dağıldığı güneşli gökyüzü", "Kapının açılması", "Çiçeğin açması", "Lambanın yakılması"], "Hava.",
  {"B": "Değil.", "C": "Değil.", "D": "Değil."}, "K12 açmak anlamı"))
S.append(q("Z", ["sütun"], "V13", "", "<b>Grafiğe göre en sık karıştırılan sözcük çifti ve doğru kullanımı hangi seçenekte birlikte verilmiştir?</b>",
  ["Kar–kâr; \"Esnaf bu ay iyi kâr etti.\"", "Hala–hâlâ; \"Hâlâ ödevini bitirmedin mi?\"", "Adet–âdet; \"Bayramda el öpmek bir âdettir.\"", "Kadir–kader; \"Kader, kıymet bilmektir.\""], "14.",
  {"B": "11.", "C": "7.", "D": "En az ve yanlış."}, "K13 sütun sesteş", tur="grafikli"))
S.append(t("K", ["mecaz"], "<b>Aşağıdaki cümlelerin hangisinde altı çizili kelime mecaz anlamda kullanılmıştır?</b>",
  ["\"Bu haberi duyunca <u>yüreği</u> burkuldu.\"", "\"Kalp, <u>yürek</u> olarak da adlandırılır.\"", "\"Doktor hastanın <u>yüreğini</u> dinledi.\"", "\"Kuşun küçük <u>yüreği</u> hızlı atıyordu.\""], "Duygu.",
  {"B": "Gerçek.", "C": "Gerçek.", "D": "Gerçek."}, "K14 mecaz tespiti"))
S.append(t("O", ["hatalı"], "\"Kerem sunumunda şöyle dedi: 'Bu kitap, okuyucuyu çok sıkıcı bir biçimde heyecanlandırıyor.'\"\n\n<b>Kerem'in cümlesindeki anlatım sorunu hangisidir?</b>",
  ["Birbiriyle çelişen anlamdaki kelimeleri bir arada kullanması", "Cümlenin çok kısa olması", "Kitaptan söz etmesi", "Yüklemin başta olması"], "Sıkıcı-heyecan.",
  {"B": "Değil.", "C": "Değil.", "D": "Değil."}, "K15 çelişen kelimeler"))
S.append(t("Z", ["öncüllü"], "\"I. Babam bu yıl tarlasından iyi bir ürün aldı.\nII. Sınavda çok başarılı olduğu için yüzü kara çıktı.\nIII. Annem bana hep tatlı dille öğüt verir.\"\n\n<b>Numaralanmış cümlelerin hangilerinde kelimeler anlamına uygun kullanılmıştır?</b>",
  ["I ve III", "Yalnız II", "I ve II", "II ve III"], "Yüzü kara = utanç.",
  {"B": "Yanlış.", "C": "II.", "D": "II."}, "K16 öncüllü anlam uygunluğu"))
S.append(t("O", ["terim"], "<b>Aşağıdaki cümlelerin hangisinde \"kök\" kelimesi terim anlamıyla kullanılmıştır?</b>",
  ["\"'Gözlük' kelimesinin kökü 'göz'dür.\"", "\"Ağacın kökleri toprağın derinine uzanmış.\"", "\"Bu sorunu kökünden çözmeliyiz.\"", "\"Saksıdaki çiçeğin kökü çürümüş.\""], "Dil bilgisi.",
  {"B": "Gerçek.", "C": "Mecaz.", "D": "Gerçek."}, "K17 terim anlam"))
S.append(t("K", ["seçim"], "\"Yaşlı adam, yolun karşısına geçerken çok ___ adımlarla yürüyordu.\"\n\n<b>Boşluğa anlamca en uygun kelime hangisidir?</b>",
  ["ağır", "hızlı", "sert", "keskin"], "Yaşlı, dikkatli.",
  {"B": "Uymaz.", "C": "Uymaz.", "D": "Uymaz."}, "K18 boşluk doldurma"))
S.append(t("Z", ["uzun şıklı"], "<b>Aşağıdaki konuşmacılardan hangisi kelimeleri anlamlarına en uygun biçimde kullanmıştır?</b>",
  ["Nehir: \"Bu kitabın dili çok akıcı; okurken zamanın nasıl geçtiğini anlamadım.\"", "Kaan: \"Hava çok soğuktu, bu yüzden tişörtle dışarı çıkıp terledim.\"", "Ece: \"Arkadaşım sınavı kazanınca çok üzüldüm, çünkü ona çok sevindim.\"", "Umut: \"Yemek o kadar tuzsuzdu ki ağzım yandı.\""], "Uygun.",
  {"B": "Çelişki.", "C": "Çelişki.", "D": "Çelişki."}, "K19 doğru kullanım"))
S.append(t("O", ["kibarlık"], "<b>Otobüste yerini yaşlı birine vermek isteyen bir öğrencinin kullanabileceği en uygun söz hangisidir?</b>",
  ["\"Buyurun, lütfen oturun.\"", "\"Kalk da otur işte.\"", "\"Geç şuraya.\"", "\"İstiyorsan otur.\""], "Kibar söz.",
  {"B": "Kaba.", "C": "Kaba.", "D": "Kaba."}, "K20 duruma uygun söz"))
O = []
O.append(om("K", "V15", [("a", "Üç paneldeki davranışları kibar ya da kaba olarak sınıflandırınız.", "Ali ve Elif kibar; Can kaba", 6), ("b", "Can'ın söz isterken kullanabileceği kibar bir cümle yazınız.", "Uygun cümle", 6)], "a ve b doğru: 12 puan.", "a 6; b 6."))
O.append(om("O", "V14", [("a", "İki paneli 'kıtlık' ve 'bolluk' kelimeleriyle eşleştiriniz.", "Sol kıtlık, sağ bolluk", 4), ("b", "Bu kelimelerden birini mecaz anlamda kullanan bir cümle kurunuz.", "Uygun cümle", 8)], "a ve b doğru: 12 puan.", "a 4; b 8."))
O.append(om("O", "V04", [("a", "'Kol' kelimesinin görseldeki dört anlamını birer cümleyle kullanınız.", "Dört uygun cümle", 8), ("b", "Bu anlamlardan hangisinin gerçek anlam olduğunu yazınız.", "Organ", 4)], "a ve b doğru: 12 puan.", "a 8; b 4."))
O.append(om("Z", "V13", [("a", "Grafikteki sözcük çiftlerinin toplam hata sayısını yazınız.", "36", 5), ("b", "'Hala' ve 'hâlâ' kelimelerini anlamlarına uygun birer cümlede kullanınız.", "Akraba; henüz", 6)], "a ve b doğru: 11 puan.", "a 5; b 6.", tur="grafik"))
O.append(M("Z", "metin", "\"Göz\", \"el\" ve \"ağır\" kelimelerinin her birini hem gerçek hem mecaz anlamda kullanarak bir arkadaşınıza okul gününüzü anlatan kısa bir konuşma metni yazınız. Metninizde kullandığınız her kelimenin anlamını ayraç içinde belirtiniz ve kelimeleri bağlama uygun seçmeye özen gösteriniz.",
  [], "Ölçütlerin tamamı: 53 puan.", "Altı doğru kullanım (36); anlam açıklamaları (10); yazım (7).", "Metin yok.",
  puan=53, beklenen="Üç kelimeyi gerçek ve mecaz anlamlarıyla doğru kullanan konuşma metni.", cevap_mm=140))
bitir(8, K, MET, H, "T8_2_5", "Kelimeleri anlamına uygun kullanma", S, O, kok)
