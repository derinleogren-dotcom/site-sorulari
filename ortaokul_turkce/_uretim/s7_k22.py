"""7 · T.K.7.22 · Söz varlığını kullanma · Test 01 (20) + OYSS 01 (5)."""
import sys; sys.path.insert(0, "/mnt/project-files/ortaokul_turkce/_calisma/gen5")
from ortak5 import *
K = "T.K.7.22"; MET = "Konuşmasını zenginleştirecek biçimde söz varlığını kullanabilme"
H = "1. Tema · söz varlığı"
ETIKETLI = {}
TARIF = {
 "V01": "Atasözü: damlaya damlaya göl olur.", "V02": "Deyim: göz kulak olmak.", "V03": "Deyim: ayağını yorganına göre uzatmak.",
 "V04": "Terim kullanımı: mikroskop.", "V05": "Atasözü: bir elin nesi var.", "V06": "Kelime haznesi kavanozu.",
 "G01": "Sütun grafik: konuşmalarda kullanılan söz varlığı öğeleri.",
}
kok, SET, V, W = kur(7, K, TARIF, ETIKETLI)
GK = "/mnt/project-files/gorseller/turkce/7/T.K.7.22/"
bar(GK + "T7_K22_G01.png", ["Deyim", "Atasözü", "Terim", "Yeni kelime"], [12, 7, 5, 9], "Sınıf konuşmalarında kullanılan söz varlığı öğeleri", 14, "Kullanım sayısı")
R = "Görseli inceleyiniz.\n\n"
D = {k: "Görselde " + v + "\n\n" for k, v in {
"V01": "soldan sağa musluktan damlayan su damlaları, yerde küçük bir birikinti ve kenarında kamışlar olan büyük bir göl vardır; her aşamanın altında kumbaraya düşen bozuk paralar gösterilmiştir.",
"V02": "anne mutfaktadır; salonda Ali, bebek kardeşinin yanında oturmaktadır; Ali'nin başının üstünde büyük bir göz ve kulak simgesi vardır.",
"V03": "yatakta yatan çocuğun yorganı kısadır, ayakları dışarıda kalmıştır; yanda kumbarada az para ve vitrinde pahalı bir oyuncak araba bulunur.",
"V04": "bilim şenliğinde Can, masadaki mikroskobun yanında anlatım yapmaktadır; masada lam ve damlalık vardır; panodaki hücre resminde oklarla gösterilen bölümlerin etiketleri boştur.",
"V05": "Ali ve Yusuf ağır bir koliyi iki yandan birlikte taşımaktadır; yanda Ece tek başına koliyi kaldıramamakta, alnında ter damlası görülmektedir.",
"V06": "Elif'in elindeki kavanoza resimli kelime kartları atılmaktadır: deyim kartında göz ve kulak, atasözü kartında damla, terim kartında mikroskop, yeni kelime kartında pusula vardır; kavanozun yanında dolu ve renkli bir konuşma balonu bulunur.",
}.items()}
GT = "Grafikte bir sınıfta yapılan konuşmalarda kullanılan söz varlığı öğelerinin sayısı gösterilmiştir.\n\n"
ILKE = "Söz varlığı (deyim, atasözü, terim, yeni öğrenilen kelimeler) yerinde ve anlamına uygun kullanıldığında konuşmayı zenginleştirir, anlatımı etkili ve akılda kalıcı kılar."
def q(z, kal, v, metin, kok_, o, veri, c, mantik, **k):
    return Q(z, ["görselli"] + kal, "resim", R + D[v] + metin + kok_, o, "A", ILKE, veri, "Doğru cevap A'dır.", c, beceri="söz varlığı", mantik=mantik, **k, **V(v))
def gr(z, kal, kok_, o, veri, c, mantik, **k):
    return Q(z, ["grafikli"] + kal, "grafik", GT + kok_, o, "A", ILKE, veri, "Doğru cevap A'dır.", c, beceri="söz varlığı", mantik=mantik, **k, **V("G01"))
def t(z, kal, kok_, o, veri, c, mantik, **k):
    return Q(z, ["metin"] + kal, "metin", kok_, o, "A", ILKE, veri, "Doğru cevap A'dır.", c, beceri="söz varlığı", mantik=mantik, **k)
S = []
S.append(q("K", ["atasözü"], "V01", "", "<b>Görselin anlattığı atasözü hangisidir?</b>",
  ["Damlaya damlaya göl olur.", "Bir elin nesi var, iki elin sesi var.", "Sakla samanı, gelir zamanı.", "Ayağını yorganına göre uzat."], "Damla → göl.",
  {"B": "V05.", "C": "Farklı.", "D": "V03."}, "K1 atasözü bulma"))
S.append(q("O", ["bağlam"], "V01", "", "<b>Bu atasözü aşağıdaki konuşmaların hangisinde en yerinde kullanılmıştır?</b>",
  ["Her gün harçlığından biraz biriktirerek bisiklet alan bir öğrenciyi anlatırken", "Bir maçta son dakikada gol atan oyuncuyu anlatırken", "Yağmurlu bir günde ıslanan arkadaşını anlatırken", "Tek başına ağır bir yükü taşıyan birini anlatırken"], "Birikim.",
  {"B": "İlgisiz.", "C": "Gerçek anlam.", "D": "Ters."}, "K2 atasözü bağlamı"))
S.append(q("K", ["deyim"], "V02", "", "<b>Ali'nin durumunu anlatan deyim hangisidir?</b>",
  ["Göz kulak olmak", "Kulak asmamak", "Göz yummak", "Kulağına küpe olmak"], "Kollamak.",
  {"B": "Dinlememek.", "C": "Görmezden gelmek.", "D": "Ders almak."}, "K3 deyim bulma"))
S.append(q("Z", ["öncüllü"], "V02", "I. \"Annem işini bitirene kadar kardeşime göz kulak oldum.\"\nII. \"Öğretmenin uyarılarına göz kulak oldum, hiç dinlemedim.\"\nIII. \"Komşumuz tatildeyken evine göz kulak olduk.\"\n\n", "<b>Numaralanmış cümlelerin hangilerinde deyim doğru anlamda kullanılmıştır?</b>",
  ["I ve III", "Yalnız I", "I ve II", "II ve III"], "II yanlış anlam.",
  {"B": "III de.", "C": "II yanlış.", "D": "II yanlış."}, "K4 öncüllü deyim"))
S.append(q("O", ["deyim"], "V03", "", "<b>Görselde anlatılan deyimin anlamı hangisidir?</b>",
  ["Harcamalarını gelirine göre ayarlamak", "Uykusunu iyi almak", "Çok kısa boylu olmak", "İstediği her şeyi satın almak"], "Mecaz.",
  {"B": "Gerçek.", "C": "Gerçek.", "D": "Ters."}, "K5 deyim anlamı"))
S.append(q("Z", ["uygulama"], "V03", "", "<b>Görseldeki çocuğa söylenebilecek, deyimi doğru kullanan cümle hangisidir?</b>",
  ["\"Ayağını yorganına göre uzat; paran yetene kadar daha ucuz bir oyuncak seç.\"", "\"Ayağını yorganına göre uzat; hemen o pahalı arabayı al.\"", "\"Ayağını yorganına göre uzat; yorganın çok güzel.\"", "\"Ayağını yorganına göre uzat; erken uyu.\""], "Uygun bağlam.",
  {"B": "Ters.", "C": "Gerçek anlam.", "D": "Gerçek anlam."}, "K6 deyim uygulama"))
S.append(q("O", ["terim"], "V04", "", "<b>Can'ın anlatımında kullanması gereken terimlerin hepsi hangi seçenekte verilmiştir?</b>",
  ["Hücre, lam, mikroskop", "Kalem, defter, silgi", "Gol, faul, ofsayt", "Nota, ritim, melodi"], "Bilim.",
  {"B": "Okul.", "C": "Spor.", "D": "Müzik."}, "K7 alan terimleri"))
S.append(q("K", ["katkı"], "V04", "", "<b>Can'ın anlatımında alanın terimlerini doğru kullanmasının katkısı hangisidir?</b>",
  ["Anlatımını açık, doğru ve bilimsel kılması", "Konuşmasını anlaşılmaz hâle getirmesi", "Dinleyicileri sıkması", "Konuşmasını uzatması"], "Netlik.",
  {"B": "Ters.", "C": "Ters.", "D": "Değil."}, "K8 terim katkısı"))
S.append(q("O", ["atasözü"], "V05", "", "<b>Görselin anlattığı atasözü ve anlamı hangisidir?</b>",
  ["Bir elin nesi var, iki elin sesi var: Dayanışma işleri kolaylaştırır.", "Damlaya damlaya göl olur: Küçük birikimler büyür.", "Sakla samanı, gelir zamanı: Gereksiz görülen şey bir gün işe yarar.", "Ak akçe kara gün içindir: Para zor günler için saklanır."], "Birlikte taşıma.",
  {"B": "V01.", "C": "İlgisiz.", "D": "İlgisiz."}, "K9 atasözü ve anlamı"))
S.append(q("Z", ["kelime haznesi"], "V06", "", "<b>Görselde kavanozun dolmasıyla konuşma balonunun renkli olması arasında nasıl bir ilişki kurulmuştur?</b>",
  ["Söz varlığı zenginleştikçe konuşma da zenginleşir.", "Kavanoz dolunca konuşmak gereksizleşir.", "Yeni kelimeler konuşmayı zorlaştırır.", "Yalnızca terimler konuşmayı zenginleştirir."], "Hazne.",
  {"B": "Ters.", "C": "Ters.", "D": "Hepsi."}, "K10 hazne ilişkisi"))
S.append(gr("K", ["sütun"], "<b>Grafiğe göre konuşmalarda en az kullanılan söz varlığı öğesi hangisidir?</b>",
  ["Terim", "Atasözü", "Deyim", "Yeni kelime"], "5.", {"B": "7.", "C": "12.", "D": "9."}, "K11 en az"))
S.append(gr("O", ["hesap"], "<b>Konuşmalarda deyimler atasözlerinden kaç kez fazla kullanılmıştır?</b>",
  ["5", "7", "12", "19"], "12-7.", {"B": "Atasözü.", "C": "Deyim.", "D": "Toplam."}, "K12 fark"))
S.append(gr("Z", ["yorum"], "<b>Grafiğe göre öğretmenin sınıfa vereceği en uygun öneri hangisidir?</b>",
  ["\"Konuşmalarınızda konuyla ilgili terimlere daha çok yer verin.\"", "\"Deyim kullanmayı bırakın.\"", "\"Yeni kelime kullanmayın.\"", "\"Atasözlerini en çok kullanılan öğe olarak koruyun.\""], "En az terim.",
  {"B": "Dayanaksız.", "C": "Ters.", "D": "En çok deyim."}, "K13 grafikten öneri"))
S.append(t("K", ["hatalı"], "\"Kerem sınıfa şöyle dedi: 'Arkadaşım sınavda başarılı olunca etekleri zil çaldı, çok üzüldü.'\"\n\n<b>Kerem'in konuşmasındaki yanlışlık hangisidir?</b>",
  ["Deyimi anlamına aykırı bir bağlamda kullanması", "Arkadaşını övmesi", "Kısa bir cümle kurması", "Bir deyim kullanması"], "Sevinç ≠ üzüntü.",
  {"B": "Değil.", "C": "Değil.", "D": "Kullanmak sorun değil."}, "K14 yanlış deyim"))
S.append(t("O", ["zenginleştirme"], "\"Sınav haftası çok yoğundu, çok çalıştım.\"\n\n<b>Bu cümle bir deyim kullanılarak zenginleştirilmek istenirse hangisi en uygun olur?</b>",
  ["\"Sınav haftası göz açıp kapayıncaya kadar geçti; gece gündüz demeden çalıştım.\"", "\"Sınav haftası yoğundu, çok çok çalıştım.\"", "\"Sınav haftası bitti.\"", "\"Sınav haftası, haftanın bir türüdür.\""], "Deyim.",
  {"B": "Tekrar.", "C": "Kısaltma.", "D": "Tanım."}, "K15 deyimle zenginleştirme"))
S.append(t("Z", ["öncüllü"], "\"Selin konuşmasında: (I) 'fotosentez' terimini yerinde kullandı. (II) Aynı atasözünü her cümlede tekrarladı. (III) Yeni öğrendiği 'sürdürülebilir' kelimesini anlamına uygun kullandı.\"\n\n<b>Selin'in hangi davranışları konuşmasını zenginleştirmiştir?</b>",
  ["I ve III", "Yalnız I", "I ve II", "II ve III"], "II aşırı tekrar.",
  {"B": "III de.", "C": "II hatalı.", "D": "II hatalı."}, "K16 öncüllü zenginleştirme"))
S.append(t("O", ["tür"], "\"Dedem, 'Ağaç yaşken eğilir.' diyerek küçük yaşta kitap okuma alışkanlığı kazanmamı istedi.\"\n\n<b>Bu cümlede kullanılan söz varlığı öğesi ve anlamı hangisidir?</b>",
  ["Atasözü: İyi alışkanlıklar küçük yaşta kazanılır.", "Deyim: Ağaçlar rüzgârda eğilir.", "Terim: Ağacın büyüme dönemidir.", "Atasözü: Yaşlı ağaçlar kırılır."], "Atasözü.",
  {"B": "Tür ve anlam yanlış.", "C": "Değil.", "D": "Anlam yanlış."}, "K17 tür ve anlam"))
S.append(t("K", ["ayırt"], "<b>Aşağıdakilerden hangisi bir terimdir?</b>",
  ["Mıknatıs", "Kulak vermek", "Sabreden derviş muradına ermiş.", "Gözden düşmek"], "Bilim terimi.",
  {"B": "Deyim.", "C": "Atasözü.", "D": "Deyim."}, "K18 terim ayırt etme"))
S.append(t("Z", ["uzun şıklı"], "<b>Aşağıdaki konuşmacılardan hangisi söz varlığını konuşmasını zenginleştirecek biçimde en iyi kullanmıştır?</b>",
  ["Nehir, deprem konusunu anlatırken \"fay hattı\" terimini açıkladı, hazırlığın önemini \"Sakla samanı, gelir zamanı.\" atasözüyle pekiştirdi ve dinleyicilerin \"kulak kesilmesini\" isteyerek dikkati çekti.", "Batu, konuşmasının her cümlesinde \"yani\" ve \"işte\" kelimelerini kullandı.", "Derin, deprem konusunu anlatırken hiçbir terim kullanmadan \"o şey\" ve \"şu olay\" dedi.", "Arda, konuyla ilgisi olmayan beş atasözünü art arda sıraladı."], "Yerinde çeşitlilik.",
  {"B": "Dolgu.", "C": "Belirsiz.", "D": "İlgisiz."}, "K19 en zengin kullanım"))
S.append(t("O", ["yeni kelime"], "\"Ece, okuduğu kitapta 'mütevazı' kelimesini öğrendi ve sınıfta kullanmak istedi.\"\n\n<b>Ece'nin bu kelimeyi doğru kullandığı cümle hangisidir?</b>",
  ["\"Takımımızın kaptanı çok başarılı olmasına rağmen mütevazı biridir, hiç övünmez.\"", "\"Mütevazı bir sesle bağırarak herkesi çağırdı.\"", "\"Bu mütevazı bina şehrin en gösterişli yapısıdır.\"", "\"Kendini sürekli öven mütevazı arkadaşım geldi.\""], "Alçakgönüllü.",
  {"B": "Çelişki.", "C": "Çelişki.", "D": "Çelişki."}, "K20 yeni kelime"))
O = []
O.append(M("K", "resim", R + D["V01"].strip(),
  [("a", "Görselin anlattığı atasözünü yazınız.", "Damlaya damlaya göl olur", 4),
   ("b", "Bu atasözünü kullandığınız bir konuşma cümlesi kurunuz.", "Uygun bağlam", 8)],
  "a ve b doğru: 12 puan.", "a 4; b 8.", "Yanıt yok.", **W("V01")))
O.append(M("O", "resim", R + D["V02"].strip(),
  [("a", "Görselin anlattığı deyimi ve anlamını yazınız.", "Göz kulak olmak: gözetmek, korumak", 6),
   ("b", "Deyimi farklı bir bağlamda kullanan bir cümle kurunuz.", "Uygun cümle", 6)],
  "a ve b doğru: 12 puan.", "a 6; b 6.", "Yanıt yok.", **W("V02")))
O.append(M("O", "resim", R + D["V04"].strip(),
  [("a", "Can'ın anlatımında kullanabileceği üç terim yazınız.", "Hücre, lam, mikroskop, çekirdek vb.", 6),
   ("b", "Bu terimlerden ikisini kullanarak bir anlatım cümlesi kurunuz.", "Uygun cümle", 6)],
  "a ve b doğru: 12 puan.", "a 6; b 6.", "Yanıt yok.", **W("V04")))
O.append(M("Z", "grafik", GT.strip(),
  [("a", "En çok ve en az kullanılan öğeleri sayılarıyla yazınız.", "Deyim 12; terim 5", 5),
   ("b", "Grafiğe göre sınıfa bir öneri yazınız ve gerekçelendiriniz.", "Terim kullanımı artırılmalı", 6)],
  "a ve b doğru: 11 puan.", "a 5; b 6.", "Grafik okunamamış.", **W("G01")))
O.append(M("Z", "metin", "Sınıfta \"Dayanışmanın önemi\" konulu kısa bir konuşma yapacaksınız. Konuşmanızın metnini yazınız. Metninizde en az bir atasözü, iki deyim, bir terim ve yeni öğrendiğiniz bir kelimeyi anlamına uygun biçimde kullanınız ve kullandığınız bu öğelerin altını çiziniz.",
  [], "Ölçütlerin tamamı: 53 puan.", "Atasözü (10); iki deyim (14); terim (8); yeni kelime (8); konuya bağlılık ve akış (6); yazım (7).", "Metin yok.",
  puan=53, beklenen="Söz varlığı öğelerini yerinde kullanan dayanışma konulu konuşma metni.", cevap_mm=140))
bitir(7, K, MET, H, "T7_K22", "Söz varlığı", S, O, kok)
