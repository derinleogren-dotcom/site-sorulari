"""7 · T.O.7.21 · Söz varlığı · Test 01 (20) + OYSS 01 (5)."""
import sys; sys.path.insert(0, "/mnt/project-files/ortaokul_turkce/_calisma/gen5")
from ortak5 import *
K = "T.O.7.21"; MET = "Metinden hareketle söz varlığını geliştirmeye yönelik çözümleme yapabilme"
H = "1. Tema · 1-6. hafta · söz varlığı (deyim, atasözü, ikileme)"
ETIKETLI = {}
TARIF = {
 "V01": "Elif kitap okurken kardeşini izliyor.", "V02": "Damlayan su göl oluyor; kumbara bisiklete dönüşüyor.",
 "V03": "Kısa yorgan; Emre dizlerini çekiyor.", "V04": "Zeynep sınav kâğıdıyla zıplıyor.",
 "V05": "Burnundan buhar çıkan öfkeli Ali.", "V06": "Tek başına kalkmayan sıra, birlikte taşınıyor.",
 "V07": "Herkes parmak kaldırmış, Emre ve bülbül sessiz.", "V08": "Fidan doğrultuluyor, yaşlı ağaç kıpırdamıyor.",
 "V09": "Küçük çizik için sedyede yatan Can.", "V10": "Can aralık kapıdan konuşmaları duyuyor.",
 "V11": "Zıt anlam kartları.", "V12": "Kaplumbağa, koşan Ali, merdiven çıkan dede.",
 "G01": "Sütun grafik: bir öyküde söz varlığı ögeleri.",
}
kok, SET, V, W = kur(7, K, TARIF, ETIKETLI)
GK = "/mnt/project-files/gorseller/turkce/7/T.O.7.21/"
bar(GK + "T7_O21_G01.png", ["Deyim", "Atasözü", "İkileme", "Zıt anlamlı"], [9, 3, 6, 4], "Bir öyküde söz varlığı ögeleri", 10, "Sayı")
R = "Görseli inceleyiniz.\n\n"
D = {k: "Görselde " + v + "\n\n" for k, v in {
"V01": "parkta sandalyede kitap okuyan Elif, gözünün ucuyla kaydıraktaki küçük kardeşi Kerem'i izlemektedir.",
"V02": "iki kare vardır: 1. karede musluktan tek tek damlayan sular altta büyük bir havuzu doldurmuştur; 2. karede Can her gün kumbarasına bir bozuk para atmış, kumbara dolmuş ve yanında satın aldığı bisiklet vardır.",
"V03": "iki kare vardır: 1. karede kısa bir yorganın altında yatan Emre'nin ayakları dışarıda kalmış ve üşümektedir; 2. karede Emre dizlerini çekmiş, bütünüyle yorganın altında rahatça uyumaktadır.",
"V04": "Zeynep, üstünde büyük kırmızı bir tik işareti olan sınav kâğıdını havaya kaldırmış, iki ayağı yerden kesilmiş biçimde zıplamaktadır; çevresinde yıldızlar ve konfetiler vardır.",
"V05": "kollarını göğsünde kavuşturmuş, kaşları çatık Ali'nin burnundan iki buhar bulutu çıkmaktadır; yerde kırık bir kalem vardır; arkasında iki arkadaşı gülmektedir.",
"V06": "iki kare vardır: 1. karede Defne ağır bir sırayı tek başına kaldırmaya çalışmakta, sıra kıpırdamamaktadır; 2. karede Defne, Can ve Elif sırayı birlikte kolayca taşımaktadır.",
"V07": "sınıfta öğretmenin sorusuna herkes parmak kaldırmıştır; yalnız Emre başını eğmiş, sessizce oturmaktadır; pencerede de susmuş, başı önde bir bülbül vardır.",
"V08": "iki kare vardır: 1. karede bahçıvan genç ve ince bir fidanı ip ve destek çubuğuyla kolayca doğrultmaktadır; 2. karede yaşlı, kalın gövdeli eğri bir ağacı iple çekmekte, ağaç hiç kıpırdamamaktadır.",
"V09": "Can'ın dizinde küçücük bir çizik vardır; ama Can kendini sedyede, kolu askıda, başı sargılı hayal etmektedir; Defne büyüteçle çiziğe bakıp gülmektedir.",
"V10": "koridorda aralık kalmış bir kapının içinde öğretmenler konuşmaktadır; elinde başka bir sınıfa götürdüğü dosya olan Can, kapının önünden geçerken konuşmaları istemeden duymaktadır.",
"V11": "dört kart vardır; her kartta zıt iki görüntü yan yana verilmiştir: genç Can ve yaşlı dede, dolu ve boş bardak, gündüz ve gece penceresi, ileri ve geri yönü gösteren oklar.",
"V12": "üç kare vardır: 1. karede bir kaplumbağa çok yavaş ilerlemektedir; 2. karede Ali koşarak okula yetişmektedir; 3. karede dede tırabzana tutunarak yavaşça merdiven çıkmaktadır.",
}.items()}
ILKE = "Deyim, atasözü, ikileme ve zıt anlamlı sözcükler metnin bağlamından ve görselden yararlanılarak anlamlandırılır."
def q(z, kal, v, metin, kok_, o, veri, c, mantik, **k):
    return Q(z, ["görselli"] + kal, "resim", R + D[v] + metin + kok_, o, "A", ILKE, veri, "Doğru cevap A'dır.", c, beceri="söz varlığı", mantik=mantik, **k, **V(v))
def t(z, kal, kok_, o, veri, c, mantik, **k):
    return Q(z, ["metin"] + kal, "metin", kok_, o, "A", ILKE, veri, "Doğru cevap A'dır.", c, beceri="söz varlığı", mantik=mantik, **k)
S = []
S.append(q("K", ["deyim"], "V01", "", "<b>Görseldeki durumu en iyi anlatan deyim hangisidir?</b>",
  ["Göz kulak olmak", "Gözden düşmek", "Kulak asmamak", "Göz yummak"], "Kardeşini korumak için izliyor.",
  {"B": "Anlam: değer yitirmek.", "C": "Anlam: önemsememek.", "D": "Anlam: görmezden gelmek."}, "K1 deyim-görsel"))
S.append(q("O", ["atasözü"], "V02", "", "<b>İki karenin ortak iletisini en iyi karşılayan atasözü hangisidir?</b>",
  ["Damlaya damlaya göl olur.", "Ağaç yaşken eğilir.", "Bir elin nesi var, iki elin sesi var.", "Sakla samanı, gelir zamanı."], "Küçük birikimler büyür.",
  {"B": "İlgisiz.", "C": "İş birliği.", "D": "Yakın ama farklı: saklama/gerekli zaman."}, "K2 atasözü-birikim"))
S.append(q("O", ["atasözü"], "V03", "", "<b>Görseldeki durum hangi atasözüyle anlatılabilir?</b>",
  ["Ayağını yorganına göre uzat.", "Damlaya damlaya göl olur.", "Üzüm üzüme baka baka kararır.", "İşleyen demir ışıldar."], "Kısa yorgan → dizleri çekmek: imkâna göre davranmak.",
  {"B": "İlgisiz.", "C": "İlgisiz.", "D": "İlgisiz."}, "K3 atasözü-yorgan"))
S.append(q("K", ["deyim"], "V04", "", "<b>Zeynep'in durumu en iyi hangi deyimle anlatılır?</b>",
  ["Sevinçten havalara uçmak", "Yerin dibine geçmek", "Eli ayağına dolaşmak", "Pabucu dama atılmak"], "Sevinçle zıplıyor.",
  {"B": "Utanmak.", "C": "Telaşlanmak.", "D": "Gözden düşmek."}, "K4 deyim-sevinç"))
S.append(q("O", ["deyim"], "V05", "", "<b>Görseldeki Ali'nin durumunu anlatan deyim hangisidir?</b>",
  ["Burnundan soluk almak (çok öfkelenmek)", "Burnu havada olmak (kibirlenmek)", "Burnunun dikine gitmek (inatçı olmak)", "Burun kıvırmak (beğenmemek)"], "Öfke, buhar.",
  {"B": "Burun deyimi ama anlam farklı.", "C": "Burun deyimi ama anlam farklı.", "D": "Burun deyimi ama anlam farklı."}, "K5 deyim ayırt"))
S.append(q("K", ["atasözü"], "V06", "", "<b>Görseldeki iki karenin iletisine uygun atasözü hangisidir?</b>",
  ["Bir elin nesi var, iki elin sesi var.", "Ayağını yorganına göre uzat.", "Damlaya damlaya göl olur.", "Ağaç yaşken eğilir."], "Birlikte başarılıyor.",
  {"B": "İlgisiz.", "C": "İlgisiz.", "D": "İlgisiz."}, "K6 atasözü-dayanışma"))
S.append(q("Z", ["bağlam", "uzun şıklı"], "V07", "\"Öğretmen soruyu sorunca bütün sınıf parmak kaldırdı; Emre ise dut yemiş bülbül gibi sustu.\"\n\n", "<b>Altı çizili deyimin anlamı ve görseldeki karşılığı hangisinde doğru verilmiştir?</b>".replace("Altı çizili deyimin", "\"Dut yemiş bülbül gibi\" deyiminin"),
  ["Çok konuşması beklenen birinin hiç sesini çıkarmaması; başı önde susan Emre ve bülbül", "Çok güzel şarkı söylemek; pencerede şakıyan bülbül ve ona eşlik eden Emre", "Bir şeyi çok sevmek; dut yemeyi seven bülbül ve meyve yiyen öğrenciler", "Herkesle aynı anda konuşmak; parmak kaldıran öğrenciler ve sesli bülbül"], "Susmak; başı önde.",
  {"B": "Ters anlam.", "C": "Sözcük anlamına takılma.", "D": "Ters anlam."}, "K7 deyim-bağlam"))
S.append(q("O", ["atasözü"], "V08", "", "<b>Görselin iletisini en iyi karşılayan atasözü ve anlamı hangisidir?</b>",
  ["Ağaç yaşken eğilir: eğitim küçük yaşta daha kolay verilir.", "Damlaya damlaya göl olur: küçük birikimler büyür.", "Bir elin nesi var, iki elin sesi var: iş birliği başarı getirir.", "Ayağını yorganına göre uzat: imkânına göre davran."], "Genç fidan doğrulur, yaşlı ağaç doğrulmaz.",
  {"B": "İlgisiz.", "C": "İlgisiz.", "D": "İlgisiz."}, "K8 atasözü-eğitim"))
S.append(q("O", ["deyim"], "V09", "", "<b>Can'ın davranışı en iyi hangi deyimle anlatılır?</b>",
  ["Pireyi deve yapmak", "Gözü kara olmak", "Dili tutulmak", "Kulak kabartmak"], "Küçük çiziği büyütüyor.",
  {"B": "Cesur olmak.", "C": "Konuşamamak.", "D": "Gizlice dinlemek."}, "K9 deyim-abartma"))
S.append(q("Z", ["öncüllü"], "V10", "I. Can'ın durumu \"kulak misafiri olmak\" deyimiyle anlatılabilir.\nII. Bu deyim, istemeden başkalarının konuşmasını duymak anlamındadır.\nIII. Can'ın durumu \"kulak asmamak\" deyimiyle de anlatılabilir.\n\n", "<b>Numaralanmış yargılardan hangileri doğrudur?</b>",
  ["I ve II", "Yalnız III", "II ve III", "I, II ve III"], "Kulak asmamak = önemsememek.",
  {"B": "Deyim karıştırma.", "C": "III yanlış.", "D": "III yanlış."}, "K10 deyim öncül", sabit_sira=True))
S.append(q("K", ["zıt anlam"], "V11", "", "<b>Kartlardaki zıt anlamlı sözcük çiftlerinden hangisi görselde yer almaz?</b>",
  ["uzun – kısa", "genç – yaşlı", "dolu – boş", "ileri – geri"], "Kartlar: genç-yaşlı, dolu-boş, aydınlık-karanlık, ileri-geri.",
  {"B": "Kartta var.", "C": "Kartta var.", "D": "Kartta var."}, "K11 zıt anlam"))
S.append(q("O", ["ikileme"], "V12", "", "<b>Karelerdeki hareketler sırasıyla hangi ikilemelerle anlatılabilir?</b>",
  ["ağır ağır – koşa koşa – yavaş yavaş", "koşa koşa – ağır ağır – yavaş yavaş", "yavaş yavaş – ağır ağır – koşa koşa", "koşa koşa – yavaş yavaş – ağır ağır"], "Kaplumbağa yavaş; Ali koşuyor; dede yavaş.",
  {"B": "Sıra hatası.", "C": "Sıra hatası.", "D": "Sıra hatası."}, "K12 ikileme"))
S.append(Q("Z", ["grafikli", "öncüllü"], "grafik", "Grafikte bir öyküde kullanılan söz varlığı ögelerinin sayısı verilmiştir: deyim 9, atasözü 3, ikileme 6, zıt anlamlı sözcük çifti 4.\n\nI. Öyküde en çok deyim kullanılmıştır.\nII. İkilemeler, atasözlerinin iki katıdır.\nIII. Öyküde toplam 20 söz varlığı ögesi vardır.\n\n<b>Numaralanmış yargılardan hangileri doğrudur?</b>",
  ["I ve II", "Yalnız III", "II ve III", "I, II ve III"], "A", ILKE, "9 en çok; 6 = 2×3; toplam 22.", "Doğru cevap A'dır.",
  {"B": "Hesap hatası: 22.", "C": "Hesap hatası: III.", "D": "Hesap hatası: III."}, beceri="söz varlığı-grafik", mantik="K13 grafik", sabit_sira=True, **V("G01")))
S.append(t("K", ["deyim"], "\"Yeni gelen öğretmenimiz, ilk gün bütün öğrencilerin gönlünü kazandı.\"\n\n<b>Altı çizili sözün anlamı hangisidir?</b>".replace("Altı çizili sözün", "Cümledeki \"gönlünü kazanmak\" deyiminin"),
  ["Sevgisini ve güvenini elde etmek", "Yarışmada ödül almak", "Kalbini kırmak", "Çok kızmak"], "Bağlam: olumlu ilişki.",
  {"B": "Sözcük anlamına takılma.", "C": "Ters anlam.", "D": "İlgisiz."}, "K14 deyim anlamı"))
S.append(t("O", ["atasözü"], "\"Ali, her gün yalnızca on dakika İngilizce kelime çalıştı. Bir yılın sonunda üç bine yakın kelime öğrenmişti.\"\n\n<b>Bu metnin iletisine en uygun atasözü hangisidir?</b>",
  ["Damlaya damlaya göl olur.", "Ayağını yorganına göre uzat.", "Bir elin nesi var, iki elin sesi var.", "Dost kara günde belli olur."], "Küçük düzenli birikim.",
  {"B": "İlgisiz.", "C": "İlgisiz.", "D": "İlgisiz."}, "K15 atasözü-metin"))
S.append(t("Z", ["öncüllü"], "\"Emre, kardeşinin doğum günü hediyesini almak için harçlıklarını biriktirdi. Hediyeyi verdiğinde kardeşinin gözleri parladı; Emre de sevinçten ne yapacağını bilemedi, odada bir aşağı bir yukarı dolaştı.\"\n\nI. Metinde ikileme vardır.\nII. Metinde zıt anlamlı sözcükler vardır.\nIII. Metinde atasözü vardır.\n\n<b>Numaralanmış yargılardan hangileri doğrudur?</b>",
  ["I ve II", "Yalnız III", "II ve III", "I, II ve III"], "\"bir aşağı bir yukarı\": ikileme ve zıt anlam; atasözü yok.",
  {"B": "Atasözü yok.", "C": "III yanlış.", "D": "III yanlış."}, "K16 öge tarama", sabit_sira=True))
S.append(t("O", ["bağlam"], "\"Kütüphanede sınav için çalışıyordum; yan masadakilerin gürültüsü yüzünden ________.\"\n\n<b>Boşluğa anlam bakımından en uygun deyim hangisidir?</b>",
  ["aklım başımdan gitti", "gözüm doydu", "elim ayağım tuttu", "kulağım çınladı"], "Gürültü → dikkat dağılması/şaşkınlık.",
  {"B": "Doymak: anlam uymuyor.", "C": "Güçlü olmak.", "D": "Biri anıyor."}, "K17 boşluk-deyim"))
S.append(t("K", ["ikileme"], "<b>Aşağıdaki cümlelerin hangisinde ikileme kullanılmamıştır?</b>",
  ["Çocuklar bahçede neşeyle oynuyordu.", "Kapıyı yavaş yavaş açtı.", "Eşyalarını bir bir topladı.", "Konuşa konuşa yürüdüler."], "A'da tekrar yok.",
  {"B": "İkileme var.", "C": "İkileme var.", "D": "İkileme var."}, "K18 ikileme ayırt"))
S.append(t("Z", ["uzun şıklı"], "\"Dedem 'Komşu komşunun külüne muhtaçtır.' der; bu yüzden mahallede kim yardım isterse koşa koşa giderdi.\"\n\n<b>Bu cümledeki söz varlığı ögeleriyle ilgili hangisi doğrudur?</b>",
  ["Cümlede bir atasözü ve bir ikileme vardır; atasözü, insanların en küçük şey için bile birbirine ihtiyaç duyduğunu anlatır.", "Cümlede bir deyim ve bir zıt anlamlı sözcük çifti vardır; deyim, komşuların kül toplamayı sevdiğini anlatır.", "Cümlede iki ayrı atasözü vardır; ikisi de komşuluğun gereksiz olduğunu ve insanın yalnız yaşaması gerektiğini anlatır.", "Cümlede yalnızca bir ikileme vardır; dedenin söylediği söz bir atasözü değil, sıradan bir cümledir."], "Atasözü + koşa koşa.",
  {"B": "Deyim yok; ters anlam.", "C": "Tek atasözü; ters anlam.", "D": "Atasözünü görmeme."}, "K19 çoklu öge"))
S.append(t("O", ["zıt anlam"], "\"Sabah erkenden yola çıktık, akşam ________ eve döndük.\"\n\n<b>Boşluğa \"erkenden\" sözcüğünün zıt anlamlısı olacak biçimde hangisi getirilmelidir?</b>",
  ["geç vakit", "hızlıca", "yorgun", "yavaşça"], "Erken × geç.",
  {"B": "Zıt değil.", "C": "Zıt değil.", "D": "Zıt değil."}, "K20 zıt tamamlama"))
O = []
O.append(M("K", "resim", R + D["V09"].strip(),
  [("a", "Can'ın davranışını anlatan deyimi ve anlamını yazınız.", "Pireyi deve yapmak: küçük şeyi büyütmek", 6),
   ("b", "Bu deyimi kullanarak kendi cümlenizi kurunuz.", "Bağlama uygun cümle", 6)],
  "a ve b doğru: 12 puan.", "a 6; b 6.", "Deyim yazılmamış.", **W("V09")))
O.append(M("O", "resim", R + D["V08"].strip(),
  [("a", "Görsele uygun atasözünü yazınız.", "Ağaç yaşken eğilir", 6),
   ("b", "Atasözünün anlamını günlük hayattan bir örnekle açıklayınız.", "Alışkanlıkların küçükken kazandırılması vb.", 6)],
  "a ve b doğru: 12 puan.", "a 6; b 6.", "Atasözü yazılmamış.", **W("V08")))
O.append(M("O", "metin", "\"Emre, kardeşinin doğum günü hediyesini almak için harçlıklarını biriktirdi. Hediyeyi verdiğinde kardeşinin gözleri parladı; Emre de sevinçten ne yapacağını bilemedi, odada bir aşağı bir yukarı dolaştı.\"",
  [("a", "Metindeki ikilemeyi ve içindeki zıt anlamlı sözcükleri yazınız.", "bir aşağı bir yukarı; aşağı–yukarı", 6),
   ("b", "Metne uygun bir atasözü yazıp nedenini açıklayınız.", "Damlaya damlaya göl olur (birikim) vb.", 6)],
  "a ve b doğru: 12 puan.", "a 6; b 6.", "Öge belirlenmemiş."))
O.append(M("Z", "resim", R + D["V12"].strip(),
  [("a", "Her kareye uygun bir ikileme yazınız.", "Ağır ağır / koşa koşa / yavaş yavaş", 5),
   ("b", "İkilemelerden ikisini aynı cümlede kullanınız.", "Uygun cümle", 6)],
  "a ve b doğru: 11 puan.", "a 5; b 6.", "İkileme yazılmamış.", **W("V12")))
O.append(M("Z", "metin", "Okulda ya da evde yaşadığınız bir olayı anlatan kısa bir metin yazınız. Metninizde en az iki deyim, bir atasözü, iki ikileme ve bir zıt anlamlı sözcük çifti kullanınız. Metnin altına kullandığınız söz varlığı ögelerini türleriyle birlikte listeleyip deyimlerin anlamını yazınız. Metniniz en az 8 cümle olsun.",
  [], "Ölçütlerin tamamı: 53 puan.", "İki deyim (her biri 6) 12; atasözü 8; iki ikileme (her biri 4) 8; zıt anlam 5; listeleme ve deyim anlamları 6; en az 8 cümle 6; yazım-noktalama 8.", "Metin yazılmamış.",
  puan=53, beklenen="İstenen söz varlığı ögelerinin bağlama uygun kullanıldığı en az 8 cümlelik metin ve listesi.", cevap_mm=120))
bitir(7, K, MET, H, "T7_O21", "Söz Varlığı", S, O, kok)
