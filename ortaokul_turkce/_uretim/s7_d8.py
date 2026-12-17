"""7 · T.D.7.8 · Derin anlama yönelik üst düzey çıkarımlar · Test 01 (20) + OYSS 01 (5)."""
import sys; sys.path.insert(0, "/mnt/project-files/ortaokul_turkce/_calisma/gen5")
from ortak5 import *
K = "T.D.7.8"; MET = "Dinlediğinin/izlediğinin derin anlamını belirlemeye yönelik üst düzey çıkarımlar yapabilme"
H = "1. Tema · 3-4. hafta · üst düzey çıkarım"
ETIKETLI = {}
TARIF = {
 "V01": "Sürüden ayrılıp güneşe yükselen martı.", "V02": "Ali şemsiyesini Yusuf'la paylaşıyor.", "V03": "Elif düşüyor, çalışıyor, madalya kazanıyor.",
 "V04": "Bayrak töreninde saygı duruşu.", "V05": "Telefonlu ve telefonsuz aile sofrası.", "V06": "Eskici dükkânında dede radyo onarıyor.",
 "G01": "Sütun grafik: kısa filmlerden çıkarılan ana mesajlar.",
}
kok, SET, V, W = kur(7, K, TARIF, ETIKETLI)
GK = "/mnt/project-files/gorseller/turkce/7/T.D.7.8/"
bar(GK + "T7_D8_G01.png", ["Azim", "Paylaşma", "Aile bağı", "Değerleri koruma"], [12, 8, 6, 4], "Öğrencilerin kısa filmden çıkardığı ana mesaj", 14, "Öğrenci sayısı")
R = "Görseli inceleyiniz.\n\n"
D = {k: "Görselde " + v + "\n\n" for k, v in {
"V01": "bir animasyon karesi vardır: martı sürüsü denizin üstünde alçakta, kayıkların çevresinde toplanmıştır; tek bir martı ise uzun bir iz bırakarak bulutların üstüne, güneşe doğru yükselmektedir.",
"V02": "bir kısa film karesi vardır: yağmurlu bir günde okul çıkışında Ali, şemsiyesi olmayan Yusuf'la şemsiyesini paylaşmaktadır; ikisi aynı şemsiyenin altında yürümektedir.",
"V03": "kısa filmden üç kare vardır: 1. karede Elif ipe takılıp düşmüştür, yüzü üzgündür; 2. karede akşam karanlığında bahçede tek başına ip atlama çalışmaktadır; 3. karede okul yarışmasında boynuna madalya takılmış, gülümsemektedir.",
"V04": "bir tören videosu vardır: okul bahçesinde bayrak göndere çekilmektedir; beş öğrenci sıra hâlinde bayrağa dönük saygı duruşundadır.",
"V05": "iki kare vardır: 1. karede akşam yemeğinde dört kişilik ailenin her bireyinin elinde telefon vardır, sofradaki yemek soğumuştur. 2. karede telefonlar masadaki bir sepete konmuş, eller boştur, yemekten buhar yükselmektedir.",
"V06": "bir belgesel karesi vardır: eskici dükkânında bir dede eski bir radyoyu tornavidayla onarmaktadır; raflarda eski saat, eski kitap, kum saati ve kırık oyuncak araba vardır; Can dedeyi dikkatle izlemektedir.",
}.items()}
ILKE = "Üst düzey çıkarım; dinlenen/izlenen metnin ana fikrini, temasını, sembollerini, verilmek istenen mesajı ve yazarın/yönetmenin amacını ipuçlarını birleştirerek belirlemektir."
def q(z, kal, v, metin, kok_, o, veri, c, mantik, **k):
    return Q(z, ["görselli"] + kal, "resim", R + D[v] + metin + kok_, o, "A", ILKE, veri, "Doğru cevap A'dır.", c, beceri="üst düzey çıkarım", mantik=mantik, **k, **V(v))
def gr(z, kal, metin, kok_, o, veri, c, mantik, **k):
    return Q(z, ["grafikli"] + kal, "grafik", metin + kok_, o, "A", ILKE, veri, "Doğru cevap A'dır.", c, beceri="üst düzey çıkarım", mantik=mantik, **k, **V("G01"))
def t(z, kal, kok_, o, veri, c, mantik, **k):
    return Q(z, ["metin"] + kal, "metin", kok_, o, "A", ILKE, veri, "Doğru cevap A'dır.", c, beceri="üst düzey çıkarım", mantik=mantik, **k)
GT = "Sınıfta Elif'in ip atlama yarışmasını anlatan kısa film izlenmiş; öğrencilere filmin ana mesajı sorulmuştur. Grafikte öğrencilerin verdiği cevaplar gösterilmiştir.\n\n"
S = []
S.append(q("K", ["sembol"], "V01", "", "<b>Yükselen martı bu animasyonda neyi simgeliyor olabilir?</b>",
  ["Sınırlarını aşmak için kalabalıktan ayrılmayı göze alan bireyi", "Yiyecek arayan bir kuşu", "Yolunu kaybetmiş bir kuşu", "Fırtınadan kaçan bir kuşu"], "Güneşe yükselme.",
  {"B": "Yüzey; sürü öyle.", "C": "İz kararlı.", "D": "Fırtına yok."}, "K1 sembol"))
S.append(q("O", ["karşıtlık"], "V01", "", "<b>Animasyonda sürü ile yükselen martı arasındaki karşıtlıkla verilmek istenen mesaj hangisidir?</b>",
  ["Sıradan olanla yetinmek yerine hayallerin peşinden gitmek gerekir.", "Kuşlar denizden uzaklaşmamalıdır.", "Topluluk hâlinde yaşamak her zaman daha güvenlidir.", "Martılar kayıklardan yiyecek almamalıdır."], "Tema.",
  {"B": "Ters.", "C": "Yükselen övülüyor.", "D": "Yüzey."}, "K2 karşıtlıktan mesaj"))
S.append(q("K", ["değer"], "V02", "", "<b>Bu kısa filmde öne çıkarılan değer hangisidir?</b>",
  ["Yardımlaşma ve paylaşma", "Dakiklik", "Temizlik", "Çalışkanlık"], "Şemsiye paylaşımı.",
  {"B": "Yok.", "C": "Yok.", "D": "Yok."}, "K3 değer çıkarımı"))
S.append(q("Z", ["başlık"], "V02", "", "<b>Bu kısa film için en uygun başlık hangisidir?</b>",
  ["Bir Şemsiye, İki Gönül", "Yağmurlu Bir Gün", "Okul Çıkışı", "Islak Ayakkabılar"], "Mesajı yansıtan.",
  {"B": "Yüzey.", "C": "Yüzey.", "D": "Ayrıntı."}, "K4 mesaja uygun başlık"))
S.append(q("K", ["ana fikir"], "V03", "", "<b>Kısa filmin ana fikri hangisidir?</b>",
  ["Başarısızlıktan yılmadan çalışan kişi başarıya ulaşır.", "İp atlamak tehlikeli bir oyundur.", "Yarışmalar çocukları üzer.", "Akşamları dışarıda oynanmamalıdır."], "Düşme→çalışma→madalya.",
  {"B": "Yüzey.", "C": "Ters.", "D": "Ayrıntı."}, "K5 ana fikir"))
S.append(q("O", ["işlev"], "V03", "", "<b>2. karede sahnenin akşam karanlığında geçmesinin filmin mesajına katkısı hangisidir?</b>",
  ["Elif'in kararlılığını ve gösterdiği fazladan emeği vurgulaması", "Havanın soğuk olduğunu göstermesi", "Elif'in eve geç kaldığını anlatması", "Bahçenin aydınlatılmadığını belirtmesi"], "Emeğin vurgusu.",
  {"B": "Yüzey.", "C": "Yüzey.", "D": "Ayrıntı."}, "K6 ayrıntının işlevi"))
S.append(q("O", ["öncüllü"], "V04", "I. Öğrenciler bayrağa saygı göstermektedir.\nII. Video, millî değerlere bağlılığı vurgulamaktadır.\nIII. Öğrenciler törenden sıkılmıştır.\n\n", "<b>Numaralanmış yargılardan hangileri videodan çıkarılabilir?</b>",
  ["I ve II", "Yalnız I", "I ve III", "II ve III"], "III dayanaksız.", {"B": "II de.", "C": "III yok.", "D": "III yok."}, "K7 öncüllü değer"))
S.append(q("K", ["mesaj"], "V05", "", "<b>İki kare karşılaştırıldığında verilmek istenen mesaj hangisidir?</b>",
  ["Teknolojiyi bir kenara bırakmak, aile içi iletişimi ve birlikteliği güçlendirir.", "Yemekler sıcakken yenmelidir.", "Telefonlar sepette saklanmalıdır.", "Aileler her akşam birlikte yemek pişirmelidir."], "Karşıtlık.",
  {"B": "Yüzey.", "C": "Yüzey.", "D": "Yok."}, "K8 karşılaştırmalı mesaj"))
S.append(q("Z", ["sembol"], "V05", "", "<b>1. karede yemeğin soğumuş olması neyi simgelemektedir?</b>",
  ["Aile bireylerinin birbirine ve ana ilgisizliğini", "Yemeğin lezzetsiz olduğunu", "Mutfağın soğuk olduğunu", "Annenin yemeği erken pişirdiğini"], "İlgisizlik simgesi.",
  {"B": "Yüzey.", "C": "Yüzey.", "D": "Yüzey."}, "K9 ayrıntı sembolü"))
S.append(q("O", ["tema"], "V06", "", "<b>Belgeselin işlediği tema ile ilgili en güçlü çıkarım hangisidir?</b>",
  ["Geçmişe ait değerlerin ve ustalığın yeni kuşaklara aktarılması", "Eski eşyaların satılması", "Radyonun nasıl çalıştığı", "Dükkânın düzensizliği"], "Dede-Can.",
  {"B": "Yüzey.", "C": "Teknik.", "D": "İlgisiz."}, "K10 tema"))
S.append(q("Z", ["sembol"], "V06", "", "<b>Raflardaki kum saati ve eski saat belgeselin hangi anlamını destekler?</b>",
  ["Zamanın geçiciliği ve geçmişin hatırlanması", "Dükkânın saat sattığı", "Dedenin dakik biri olduğu", "Can'ın acele ettiği"], "Zaman simgeleri.",
  {"B": "Yüzey.", "C": "Dayanaksız.", "D": "Dikkatle izliyor."}, "K11 sembol desteği"))
S.append(gr("K", ["sütun"], GT, "<b>Grafiğe göre öğrencilerin çoğunluğu filmin ana mesajını hangisi olarak belirlemiştir?</b>",
  ["Azim", "Paylaşma", "Aile bağı", "Değerleri koruma"], "12.", {"B": "8.", "C": "6.", "D": "4."}, "K12 grafik en çok"))
S.append(gr("O", ["hesaplama"], GT, "<b>Ana mesajı \"azim\" olarak belirleyen öğrenciler, diğer cevapları verenlerin toplamından kaç eksiktir?</b>",
  ["6", "4", "12", "18"], "18-12.", {"B": "12-8.", "C": "Değer.", "D": "Toplam."}, "K13 grafik fark"))
S.append(gr("Z", ["değerlendirme"], GT, "<b>Filmin içeriği dikkate alındığında grafikle ilgili en doğru değerlendirme hangisidir?</b>",
  ["Filmin mesajını en doğru belirleyenler \"azim\" cevabını verenlerdir.", "\"Paylaşma\" cevabı filmin mesajına en uygun cevaptır.", "Öğrencilerin hepsi mesajı doğru belirlemiştir.", "Filmde hiçbir mesaj verilmemiştir."], "Düşme-çalışma-başarı.",
  {"B": "Filmde yok.", "C": "18 farklı cevap.", "D": "Yanlış."}, "K14 grafik + içerik"))
S.append(t("K", ["atasözü"], "\"Dinlenen hikâye: 'Köyün en yaşlı çınarını kesmek isteyenlere, çocukken o ağacın gölgesinde ders çalışan muhtar karşı çıktı. Yıllar sonra aynı çınarın altında torunları oyun oynuyordu.'\"\n\n<b>Bu hikâyenin vermek istediği mesaj hangisidir?</b>",
  ["Geçmişten kalan değerleri korumak, gelecek kuşaklara bir armağan bırakmaktır.", "Yaşlı ağaçlar yerine yenileri dikilmelidir.", "Muhtarlar köyün her işine karışmamalıdır.", "Çocuklar ağaç altında ders çalışmalıdır."], "Koruma + torunlar.",
  {"B": "Ters.", "C": "Yüzey.", "D": "Ayrıntı."}, "K15 hikâye mesajı"))
S.append(t("O", ["amaç"], "\"Bir kamu spotu: Ekranda musluktan damlayan su gösteriliyor; damlalar bir bardağı, sonra bir kovayı, en sonunda bir küveti dolduruyor. Spot, 'Bir damla da önemlidir.' sözüyle bitiyor.\"\n\n<b>Spotu hazırlayanların asıl amacı hangisidir?</b>",
  ["Küçük su israflarının büyük kayıplara yol açtığına dikkat çekmek", "Küvetin nasıl doldurulduğunu göstermek", "Yeni bir musluk tanıtmak", "Su içmenin önemini anlatmak"], "Büyüme sırası + söz.",
  {"B": "Yüzey.", "C": "Reklam değil.", "D": "İlgisiz."}, "K16 yapımcının amacı"))
S.append(t("Z", ["öncüllü"], "\"Dinlenen şiirden: 'Bir ağaç olsam dallarımda kuşlar, / Gölgemde yorgun yolcular dinlense.'\"\n\nI. Şair başkalarına yararlı olmak istemektedir.\nII. Şair ağaç olmak istediği için üzgündür.\nIII. Ağaç, fedakârlığın sembolü olarak kullanılmıştır.\n\n<b>Numaralanmış yargılardan hangileri şiirden çıkarılabilir?</b>",
  ["I ve III", "Yalnız I", "I ve II", "II ve III"], "Üzüntü yok.", {"B": "III de.", "C": "II yok.", "D": "II yok."}, "K17 öncüllü şiir"))
S.append(t("O", ["uzun şıklı"], "\"Bir masalda tavşan, yarış boyunca kaplumbağayla alay eder, yolda uyur; kaplumbağa ise hiç durmadan yürür ve yarışı kazanır.\"\n\n<b>Masalın günümüz yaşamına en uygun yorumu hangisidir?</b>",
  ["Yeteneğine güvenip çalışmayı bırakan kişi, istikrarla çalışan birinin gerisinde kalabilir.", "Hızlı koşan hayvanlar yarışmalarda her zaman kaybeder.", "Yarışmalarda uyumak kurallara aykırıdır ve cezası vardır.", "Kaplumbağalar tavşanlardan daha güçlü hayvanlardır."], "Ders.",
  {"B": "Genelleme.", "C": "Yüzey.", "D": "Yanlış."}, "K18 masaldan ders"))
S.append(t("K", ["bakış açısı"], "\"Röportajda yaşlı bir balıkçı: 'Eskiden ağımı attığım yerde balık kaynardı; şimdi saatlerce bekliyorum, ağ boş geliyor.'\"\n\n<b>Balıkçının sözlerinden çıkarılabilecek en kapsamlı sonuç hangisidir?</b>",
  ["Denizdeki balık türlerinin azaldığı ve doğal dengenin bozulduğu", "Balıkçının ağının yırtık olduğu", "Balıkçının artık balık tutmayı sevmediği", "Balıkların derin sulara gittiği"], "Genel sorun.",
  {"B": "Dayanaksız.", "C": "Dayanaksız.", "D": "Dar, kanıtsız."}, "K19 kapsamlı sonuç"))
S.append(t("Z", ["metinler arası"], "\"Birinci film: Bir kız, kardeşine kitabını okuyup ona okumayı sevdiriyor.\nİkinci film: Bir dede, torununa ağaç dikmeyi öğretiyor.\"\n\n<b>İki filmin ortak mesajı hangisidir?</b>",
  ["Bilgi ve değerler, sevgiyle yeni kuşaklara aktarılır.", "Kitap okumak ağaç dikmekten önemlidir.", "Çocuklar yalnız oynamalıdır.", "Doğa korunmalıdır."], "Aktarım.",
  {"B": "Karşılaştırma yok.", "C": "Ters.", "D": "Yalnız ikinci."}, "K20 ortak mesaj"))
O = []
O.append(M("K", "resim", R + D["V01"].strip(),
  [("a", "Yükselen martının neyi simgelediğini yazınız.", "Hayallerinin peşinden giden, sınırlarını aşan birey", 6),
   ("b", "Sürü ile tek martı arasındaki karşıtlığın verdiği mesajı açıklayınız.", "Sıradanlıkla yetinmemek", 6)],
  "a ve b doğru: 12 puan.", "a 6; b 6.", "Yanıt yok.", **W("V01")))
O.append(M("O", "resim", R + D["V03"].strip(),
  [("a", "Filmin ana fikrini yazınız.", "Azimle çalışan başarır", 6),
   ("b", "Ana fikri destekleyen iki ayrıntıyı belirtiniz.", "Düşmesi, akşam çalışması, madalya", 6)],
  "a ve b doğru: 12 puan.", "a 6; b 6.", "Yanıt yok.", **W("V03")))
O.append(M("O", "resim", R + D["V05"].strip(),
  [("a", "İki kare arasındaki karşıtlığı açıklayınız.", "Telefonla ilgisizlik / telefonsuz birliktelik", 6),
   ("b", "Soğuk ve buharı tüten yemeğin simgesel anlamını yazınız.", "İlgisizlik / sıcak aile ilişkisi", 6)],
  "a ve b doğru: 12 puan.", "a 6; b 6.", "Yanıt yok.", **W("V05")))
O.append(M("Z", "grafik", GT + "Değerler: azim 12, paylaşma 8, aile bağı 6, değerleri koruma 4.",
  [("a", "Kaç öğrencinin cevabı filmin mesajıyla örtüşmektedir? Gerekçelendiriniz.", "12; düşme, çalışma, başarı", 5),
   ("b", "Diğer öğrencilerin mesajı doğru bulmaları için bir öneri yazınız.", "Ayrıntıları ve karelerin sırasını birleştirmek", 6)],
  "a ve b doğru: 11 puan.", "a 5; b 6.", "Grafik okunamamış.", **W("G01")))
O.append(M("Z", "metin", "Aşağıdaki kısa filmin izlendiğini düşününüz:\n\"Bir çocuk, sahilde dalgaların kıyıya attığı deniz yıldızlarını tek tek denize geri atmaktadır. Yanından geçen bir adam, 'Kıyıda binlerce deniz yıldızı var, hepsini kurtaramazsın; ne fark eder ki?' der. Çocuk eğilir, bir deniz yıldızını daha suya bırakır ve 'Bunun için fark etti.' der. Film, adamın da eğilip bir deniz yıldızını denize atmasıyla biter.\"\nBu filmin derin anlamını yorumlayan bir yazı yazınız. Yazınızda filmin ana mesajını, deniz yıldızlarının ve adamın son davranışının simgesel anlamını, yönetmenin izleyiciye ulaşmak istediği amacı açıklayınız ve mesajı günlük hayattan bir örnekle ilişkilendiriniz.",
  [], "Ölçütlerin tamamı: 53 puan.", "Ana mesaj (12); semboller (12); adamın davranışı (8); yönetmenin amacı (8); günlük hayat örneği (8); yazım (5).", "Yazı yok.",
  puan=53, beklenen="Küçük iyiliklerin değerini ve örnek davranışın yayılmasını açıklayan, sembolleri yorumlayan yazı.", cevap_mm=140))
bitir(7, K, MET, H, "T7_D8", "Üst Düzey Çıkarım", S, O, kok)
