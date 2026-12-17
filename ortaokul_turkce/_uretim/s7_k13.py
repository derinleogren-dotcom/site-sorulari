"""7 · T.K.7.13 · Konuşmada sınıflandırma · Test 01 (20) + OYSS 01 (5)."""
import sys; sys.path.insert(0, "/mnt/project-files/ortaokul_turkce/_calisma/gen5")
from ortak5 import *
K = "T.K.7.13"; MET = "Konuşmasında sınıflandırma yapabilme"
H = "1. Tema · 3-4. hafta · konuşmada sınıflandırma"
ETIKETLI = {}
TARIF = {
 "V01": "Besinleri üç sepete ayırma.", "V02": "Canlılar ve cansızlar tablosu.", "V03": "Ulaşım ağaç diyagramı.",
 "V04": "Atık ayrıştırma kutuları.", "V05": "Spor ve sanat kümeleri, kesişimde dans.", "V06": "Sütun grafik: evde beslenen hayvanlar.",
}
kok, SET, V, W = kur(7, K, TARIF, ETIKETLI)
R = "Görseli inceleyiniz.\n\n"
D = {k: "Görselde " + v + "\n\n" for k, v in {
"V01": "masada karışık duran elma, muz, armut, sebze tabağı, ekmek ve süt vardır; önde üç boş sepet bulunur; Defne bir elmayı sepete koymaktadır.",
"V02": "ortasında kalın bir ayırıcı olan iki sütunlu bir tablo vardır: sol sütunda kedi, çınar, kelebek; sağ sütunda futbol topu, kalem, saat bulunur; sütun başlıkları boştur.",
"V03": "bir ağaç diyagramı vardır: tepede boş bir kutu; ondan inen üç dal (kara, deniz, hava); kara altında otobüs ve tren, deniz altında gemi, hava altında uçak bulunur.",
"V04": "Kerem renkli üç kutuyu göstermektedir: mavi kutunun üstünde gazete, sarı kutunun üstünde plastik şişe, yeşil kutunun üstünde cam kavanoz resmi vardır; yerde ayrıştırılmayı bekleyen karışık bir torba bulunur.",
"V05": "iki halka vardır: soldaki spor halkasında futbol topu, ip atlama ipi ve bisiklet; sağdaki sanat halkasında boya paleti, gitar ve tuval; iki halkanın kesiştiği yerde dans eden bir figür bulunur.",
"V06": "bir sınıftaki öğrencilerin evlerinde beslediği hayvanları gösteren sütun grafik vardır: kedi 9, köpek 5, kuş 4, balık 3, hayvanı olmayan 7 öğrenci; her öğrenci tek cevap vermiştir.",
}.items()}
ILKE = "Sınıflandırma; varlık, kavram ve bilgileri ortak özelliklerine göre gruplara ayırarak konuşmayı düzenli ve anlaşılır kılmaktır; doğru bir ölçüt seçilmesini ve tutarlı uygulanmasını gerektirir."
def q(z, kal, v, metin, kok_, o, veri, c, mantik, **k):
    return Q(z, ["görselli"] + kal, "resim", R + D[v] + metin + kok_, o, "A", ILKE, veri, "Doğru cevap A'dır.", c, beceri="sınıflandırma", mantik=mantik, **k, **V(v))
def gr(z, kal, kok_, o, veri, c, mantik, **k):
    return Q(z, ["grafikli"] + kal, "grafik", R + D["V06"] + kok_, o, "A", ILKE, veri, "Doğru cevap A'dır.", c, beceri="sınıflandırma", mantik=mantik, **k, **V("V06"))
def t(z, kal, kok_, o, veri, c, mantik, **k):
    return Q(z, ["metin"] + kal, "metin", kok_, o, "A", ILKE, veri, "Doğru cevap A'dır.", c, beceri="sınıflandırma", mantik=mantik, **k)
S = []
S.append(q("K", ["ölçüt"], "V01", "", "<b>Defne'nin besinleri üç sepete ayırmak için kullanabileceği en uygun ölçüt hangisidir?</b>",
  ["Besin grupları: meyveler, sebzeler, tahıl-süt ürünleri", "Renkler: kırmızı, sarı, yeşil", "Fiyatlar: ucuz, orta, pahalı", "Ağırlıklar: hafif, orta, ağır"], "Anlamlı ölçüt.",
  {"B": "Tutarsız.", "C": "Bilinmiyor.", "D": "Bilinmiyor."}, "K1 ölçüt seçme"))
S.append(q("O", ["yerleştirme"], "V01", "", "<b>Defne meyve sepetine aşağıdaki gruplardan hangisini koymalıdır?</b>",
  ["Elma, muz, armut", "Elma, ekmek, süt", "Muz, sebze tabağı, süt", "Armut, ekmek, sebze tabağı"], "Meyveler.",
  {"B": "Karışık.", "C": "Karışık.", "D": "Karışık."}, "K2 doğru gruplama"))
S.append(q("K", ["başlık"], "V02", "", "<b>Tablonun sütun başlıkları sırasıyla hangisi olmalıdır?</b>",
  ["Canlılar – Cansızlar", "Hayvanlar – Bitkiler", "Doğal – Yapay renkler", "Büyük – Küçük"], "Kedi, çınar, kelebek / top, kalem, saat.",
  {"B": "Çınar bitki; sağ sütun yok.", "C": "İlgisiz.", "D": "Tutarsız."}, "K3 başlık bulma"))
S.append(q("O", ["ekleme"], "V02", "", "<b>Tablonun sol sütununa aşağıdakilerden hangisi eklenebilir?</b>",
  ["Arı", "Masa", "Taş", "Kitap"], "Canlı.", {"B": "Cansız.", "C": "Cansız.", "D": "Cansız."}, "K4 sütuna ekleme"))
S.append(q("K", ["ağaç"], "V03", "", "<b>Diyagramın tepesindeki boş kutuya yazılması gereken kavram hangisidir?</b>",
  ["Ulaşım araçları", "Kara taşıtları", "Hava yolu", "Deniz canlıları"], "Üst kavram.",
  {"B": "Alt dal.", "C": "Alt dal.", "D": "İlgisiz."}, "K5 üst kavram"))
S.append(q("Z", ["öncüllü"], "V03", "I. Otobüs ve tren aynı alt grupta yer alır.\nII. Diyagram genelden özele doğru düzenlenmiştir.\nIII. Gemi ile uçak aynı alt gruptadır.\n\n", "<b>Numaralanmış yargılardan hangileri doğrudur?</b>",
  ["I ve II", "Yalnız I", "II ve III", "I, II ve III"], "III yanlış.", {"B": "II de.", "C": "III yanlış.", "D": "III yanlış."}, "K6 öncüllü ağaç"))
S.append(q("O", ["atık"], "V04", "", "<b>Kerem'in sunumunda atıkları sınıflandırırken kullandığı ölçüt hangisidir?</b>",
  ["Atığın yapıldığı malzeme (kâğıt, plastik, cam)", "Atığın rengi", "Atığın büyüklüğü", "Atığın kime ait olduğu"], "Malzeme.",
  {"B": "Değil.", "C": "Değil.", "D": "Değil."}, "K7 atık ölçütü"))
S.append(q("Z", ["uygulama"], "V04", "Torbadan bir dergi, bir su şişesi kapağı ve bir reçel kavanozu çıkmıştır.\n\n", "<b>Bu atıklar sırasıyla hangi kutulara atılmalıdır?</b>",
  ["Mavi – Sarı – Yeşil", "Sarı – Mavi – Yeşil", "Yeşil – Sarı – Mavi", "Mavi – Yeşil – Sarı"], "Kâğıt, plastik, cam.",
  {"B": "Ters.", "C": "Ters.", "D": "2-3 ters."}, "K8 atık yerleştirme"))
S.append(q("K", ["kesişim"], "V05", "", "<b>Dans eden figürün iki halkanın kesişiminde yer almasının nedeni hangisidir?</b>",
  ["Dansın hem spor hem sanat özelliği taşıması", "Dansın sporla hiç ilgisi olmaması", "Dansın yalnızca sanat olması", "Dansın her iki gruba da uymaması"], "Ortak özellik.",
  {"B": "Ters.", "C": "Eksik.", "D": "Ters."}, "K9 kesişim"))
S.append(q("O", ["yerleştirme"], "V05", "", "<b>Aşağıdakilerden hangisi yalnızca sanat halkasına yerleştirilmelidir?</b>",
  ["Heykel yapma", "Yüzme", "Ritmik cimnastik", "Koşu"], "Sanat.", {"B": "Spor.", "C": "Kesişim.", "D": "Spor."}, "K10 halkaya yerleştirme"))
S.append(gr("K", ["sütun"], "<b>Grafiğe göre en çok beslenen evcil hayvan hangisidir?</b>",
  ["Kedi", "Köpek", "Kuş", "Balık"], "9.", {"B": "5.", "C": "4.", "D": "3."}, "K11 grafik en çok"))
S.append(gr("O", ["sınıflandırma-hesap"], "<b>Öğrenciler \"memeli hayvan besleyenler\" ve \"memeli olmayan hayvan besleyenler\" olarak iki gruba ayrılırsa grupların sayısı sırasıyla kaç olur?</b>",
  ["14 – 7", "9 – 12", "14 – 14", "21 – 7"], "Kedi+köpek / kuş+balık.",
  {"B": "Yanlış.", "C": "Yok dahil.", "D": "Toplam."}, "K12 grafikle sınıflandırma"))
S.append(gr("Z", ["yorum"], "<b>Grafikteki \"hayvanı olmayan\" sütunu için en doğru yorum hangisidir?</b>",
  ["Sınıflandırmanın tüm öğrencileri kapsaması için gereken bir gruptur.", "Bu sütun grafikte gereksizdir.", "Bu öğrenciler kuş besliyordur.", "Bu sütun en kalabalık gruptur."], "Kapsayıcılık.",
  {"B": "Ters.", "C": "Dayanaksız.", "D": "7<9."}, "K13 kapsayıcı grup"))
S.append(t("K", ["hatalı"], "\"Ece konuşmasında müzik aletlerini şöyle sınıflandırmıştır: 'Telli çalgılar: bağlama, keman. Vurmalı çalgılar: davul, def, gitar.'\"\n\n<b>Ece'nin sınıflandırmasındaki yanlış hangisidir?</b>",
  ["Gitarın vurmalı çalgılar arasında sayılması", "Kemanın telli çalgılar arasında sayılması", "Davulun vurmalı çalgılar arasında sayılması", "Bağlamanın telli çalgılar arasında sayılması"], "Gitar telli.",
  {"B": "Doğru.", "C": "Doğru.", "D": "Doğru."}, "K14 hatalı sınıflandırma"))
S.append(t("O", ["ifade"], "<b>Aşağıdaki cümlelerden hangisi konuşmada sınıflandırma yapıldığını gösterir?</b>",
  ["\"Enerji kaynaklarını yenilenebilir ve yenilenemez olarak ikiye ayırabiliriz.\"", "\"Güneş enerjisi çok önemlidir.\"", "\"Dün rüzgâr çok sert esti.\"", "\"Kömür siyah renklidir.\""], "Gruplara ayırma.",
  {"B": "Yargı.", "C": "Olay.", "D": "Betimleme."}, "K15 sınıflandırma ifadesi"))
S.append(t("Z", ["öncüllü"], "\"Burak, 'Türkiye'nin bölgeleri' konulu konuşmasında şunları yapmıştır: (I) Bölgeleri iklimlerine göre gruplandırdı. (II) Aynı grupta hem iklimi hem nüfusu ölçüt olarak karıştırdı. (III) Her grubu bir örnekle açıkladı.\"\n\n<b>Numaralanmış davranışlardan hangileri doğru sınıflandırmaya uygundur?</b>",
  ["I ve III", "Yalnız I", "I ve II", "II ve III"], "II tutarsız ölçüt.", {"B": "III de.", "C": "II hatalı.", "D": "II hatalı."}, "K16 öncüllü tutarlı ölçüt"))
S.append(t("O", ["uzun şıklı"], "<b>Aşağıdaki konuşmacılardan hangisi sınıflandırmayı en doğru biçimde yapmıştır?</b>",
  ["Selin, edebî türleri \"şiir, hikâye, roman, tiyatro\" olarak sıraladıktan sonra bunları \"manzum\" ve \"mensur\" olarak ikiye ayırıp her birine örnek verdi.", "Okan, sporları \"futbol, kırmızı formalılar, takım sporları, yüzme\" diye gruplandırdı.", "Deniz, hayvanları sınıflandırırken bazılarını yaşadığı yere, bazılarını rengine göre ayırdı.", "Arda, meyveleri \"sevdiklerim ve kırmızılar\" olarak iki gruba ayırdı."], "Tutarlı.",
  {"B": "Karışık.", "C": "Karışık ölçüt.", "D": "Karışık ölçüt."}, "K17 doğru sınıflandırma örneği"))
S.append(t("K", ["katkı"], "<b>Konuşmada sınıflandırma yapmanın dinleyiciye en önemli katkısı hangisidir?</b>",
  ["Bilgileri düzenli gruplar hâlinde sunarak anlamayı ve hatırlamayı kolaylaştırması", "Konuşmayı uzatması", "Dinleyicinin soru sormasını engellemesi", "Konuşmacının hazırlık yapmasını gereksiz kılması"], "Düzen.",
  {"B": "Değil.", "C": "Ters.", "D": "Ters."}, "K18 sınıflandırma katkısı"))
S.append(t("Z", ["alt grup"], "\"Ağaçları 'yaprak döken' ve 'her dem yeşil' olarak ikiye ayıran Tuba'ya, çam ağacının hangi grupta olduğu sorulmuştur.\"\n\n<b>Tuba'nın vermesi gereken doğru cevap hangisidir?</b>",
  ["Her dem yeşil", "Yaprak döken", "İki gruba da girer", "Hiçbir gruba girmez"], "Çam.",
  {"B": "Yanlış.", "C": "Yanlış.", "D": "Yanlış."}, "K19 gruba yerleştirme"))
S.append(t("O", ["ölçüt değişimi"], "\"Kalem, defter, silgi, cetvel ve hesap makinesi aynı ölçüte göre iki gruba ayrılmak istenmektedir: 'Pille çalışanlar' ve 'pille çalışmayanlar'.\"\n\n<b>Bu ölçüte göre gruplar hangisinde doğru verilmiştir?</b>",
  ["Hesap makinesi / kalem, defter, silgi, cetvel", "Kalem, silgi / defter, cetvel, hesap makinesi", "Defter / kalem, silgi, cetvel, hesap makinesi", "Cetvel, hesap makinesi / kalem, defter, silgi"], "Pil.",
  {"B": "Yanlış.", "C": "Yanlış.", "D": "Yanlış."}, "K20 ölçüte göre gruplama"))
O = []
O.append(M("K", "resim", R + D["V01"].strip(),
  [("a", "Besinleri üç gruba ayırıp sepetlerin etiketlerini yazınız.", "Meyveler: elma, muz, armut; sebzeler: sebze tabağı; tahıl-süt: ekmek, süt", 6),
   ("b", "Kullandığınız ölçütü ve neden seçtiğinizi açıklayınız.", "Besin grubu; anlamlı ve tutarlı", 6)],
  "a ve b doğru: 12 puan.", "a 6; b 6.", "Yanıt yok.", **W("V01")))
O.append(M("O", "resim", R + D["V03"].strip(),
  [("a", "Diyagramdaki tüm boş kutuları doldurunuz.", "Ulaşım araçları; kara, deniz, hava", 6),
   ("b", "Her dala bir yeni örnek ekleyiniz.", "Bisiklet; feribot; helikopter", 6)],
  "a ve b doğru: 12 puan.", "a 6; b 6.", "Yanıt yok.", **W("V03")))
O.append(M("O", "resim", R + D["V05"].strip(),
  [("a", "Kesişimdeki figürün neden orada olduğunu açıklayınız.", "Dans hem spor hem sanat", 6),
   ("b", "Kesişime eklenebilecek başka bir etkinlik yazınız.", "Buz pateni / artistik cimnastik", 6)],
  "a ve b doğru: 12 puan.", "a 6; b 6.", "Yanıt yok.", **W("V05")))
O.append(M("Z", "grafik", R + D["V06"].strip(),
  [("a", "Grafikteki verileri \"kara hayvanları\" ve \"suda/havada yaşayanlar\" olarak iki gruba ayırıp sayılarını yazınız.", "Kara: kedi+köpek 14; diğer: kuş+balık 7", 5),
   ("b", "Grafik için farklı bir sınıflandırma ölçütü önerip açıklayınız.", "Bakımı kolay/zor vb.", 6)],
  "a ve b doğru: 11 puan.", "a 5; b 6.", "Grafik okunamamış.", **W("V06")))
O.append(M("Z", "metin", "Sınıfta \"Enerji kaynakları\" konulu kısa bir bilgilendirici konuşma yapacaksınız. Konuşmanızın metnini sınıflandırma yaparak yazınız. Metninizde enerji kaynaklarını en az bir ölçüte göre gruplara ayırınız, her gruba en az iki örnek veriniz, kullandığınız ölçütü açıkça belirtiniz ve sınıflandırmanın dinleyiciye katkısını bir cümleyle vurgulayınız.",
  [], "Ölçütlerin tamamı: 53 puan.", "Ölçütün belirtilmesi (10); doğru gruplar (14); her gruba iki örnek (14); tutarlılık (8); yazım (7).", "Metin yok.",
  puan=53, beklenen="Enerji kaynaklarını tutarlı bir ölçütle gruplayıp örnekleyen konuşma metni.", cevap_mm=140))
bitir(7, K, MET, H, "T7_K13", "Sınıflandırma", S, O, kok)
