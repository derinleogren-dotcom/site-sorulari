"""8 · T.8.4.7 · Atasözü, deyim ve özdeyişle zenginleştirme."""
import sys; sys.path.insert(0, "/home/user/repo/ortaokul_turkce/_uretim")
from ortak8s import *
K = "T.8.4.7"; MET = "Yazılarını zenginleştirmek için atasözleri, deyimler ve özdeyişler kullanır."; H = "Yazma · atasözü, deyim, özdeyiş"
TARIF = plan(K); kok, SET, V, W = kur(8, K, TARIF, {}); D = betim(K)
ILKE = "Atasözleri, uzun deneyimlerden süzülmüş, öğüt veren kalıplaşmış sözlerdir ve söyleyeni belli değildir. Deyimler, bir durumu çoğunlukla mecaz anlamla anlatan kalıplaşmış söz öbekleridir. Özdeyişler (vecizeler), söyleyeni belli olan özlü sözlerdir. Bu sözler yazıda anlama ve konuya uygun yerde kullanılarak anlatımı etkili ve zengin kılar; düşünceyi destekler."
q, t = yapici(K, ILKE, "atasözü, deyim, özdeyiş", D, V)
om = lambda z, v, g, tam, kis, tur="resim": M(z, tur, R + D[v].strip(), g, tam, kis, "Yanıt yok.", **W(v))
S = []
S.append(q("K", ["karne"], "V01", "", "<b>Zeynep'in o anki duygusunu anlatmak için kullanılabilecek en uygun deyim hangisidir?</b>",
  ["Etekleri zil çalmak", "Burnu sürtülmek", "İçi kan ağlamak", "Pireyi deve yapmak"], "Sevinç.",
  {"B": "Ders almak.", "C": "Çelişik.", "D": "Abartma."}, "K1 duygu-deyim"))
S.append(q("O", ["kulak misafiri"], "V02", "", "<b>Görseldeki durumu anlatan deyim hangisidir?</b>",
  ["Kulak misafiri olmak", "Kulak asmamak", "Kulağına küpe olmak", "Kulak tıkamak"], "Kapı ardı.",
  {"B": "Önemsememek.", "C": "Ders almak.", "D": "Çelişik."}, "K2 durum-deyim"))
S.append(q("Z", ["dost acı söyler"], "V03", "", "<b>Görseldeki durumu anlatan bir yazıda en uygun atasözü hangisidir?</b>",
  ["Dost acı söyler.", "Damlaya damlaya göl olur.", "Sakla samanı gelir zamanı.", "Ağaç yaşken eğilir."], "Eleştiri.",
  {"B": "Birikim.", "C": "Tutumluluk.", "D": "Eğitim."}, "K3 durum-atasözü"))
S.append(q("K", ["fidan şenliği"], "V04", "", "<b>Görseldeki çalışmayı anlatan bir yazının başlığına en uygun söz hangisidir?</b>",
  ["Bir elin nesi var, iki elin sesi var.", "Keskin sirke küpüne zarar.", "Üzüm üzüme baka baka kararır.", "Sakla samanı gelir zamanı."], "Dayanışma.",
  {"B": "Öfke.", "C": "Etkilenme.", "D": "Bozuk."}, "K4 başlık atasözü"))
S.append(q("O", ["bayram"], "V05", "\"Bayram sabahı dedemin elini öptüm; o da bana harçlığımı verirken ............ dedi: 'Büyüklerine saygı gösteren, küçüklerinden sevgi görür.'\"", "<b>Boşluğa hangisi getirilirse sözün türü doğru belirtilmiş olur?</b>",
  ["her zaman tekrarladığı bir atasözünü", "kendi uydurduğu bir deyimi", "bir şairin özdeyişini", "bir bilmeceyi"], "Öğüt, söyleyeni belirsiz.",
  {"B": "Deyim değil.", "C": "Söyleyen yok.", "D": "Değil."}, "K5 tür belirleme"))
S.append(q("Z", ["pano"], "V06", "", "<b>Elif'in panodaki kum saati simgeli karta yazacağı en uygun söz hangisidir?</b>",
  ["Vakit nakittir.", "Bilgi güçtür.", "Bir elin nesi var, iki elin sesi var.", "Damlaya damlaya göl olur."], "Zaman.",
  {"B": "Kitap/ampul.", "C": "İki el.", "D": "Bozuk."}, "K6 simge-söz"))
S.append(q("K", ["kompozisyon"], "V07", "", "<b>Elif'in düşünce bulutundaki fikri destekleyecek atasözü hangisidir?</b>",
  ["Birlikten kuvvet doğar.", "Ak akçe kara gün içindir.", "Sabır acıdır, meyvesi tatlıdır.", "Dost acı söyler."], "Yardımlaşma.",
  {"B": "Tutumluluk.", "C": "Sabır.", "D": "Eleştiri."}, "K7 fikir-atasözü"))
S.append(q("O", ["yarışma panosu"], "V08", "", "<b>Panodaki kitap simgeli yazıya en uygun başlık hangisidir?</b>",
  ["\"Okuyan bir halk, özgür bir halktır.\"", "\"Ağaç yaşken eğilir.\"", "\"Bir elin nesi var, iki elin sesi var.\"", "\"Su akarken testiyi doldur.\""], "Okuma.",
  {"B": "Fidan.", "C": "İki el.", "D": "Fırsat."}, "K8 simge-başlık"))
S.append(q("Z", ["mektup"], "V09", "", "<b>Can'ın dedesine yazdığı mektupta özlemini anlatmak için kullanabileceği deyim hangisidir?</b>",
  ["Gözü yollarda kalmak", "Göz boyamak", "Gözden düşmek", "Göz yummak"], "Özlem.",
  {"B": "Aldatma.", "C": "Değer kaybı.", "D": "Hoşgörü."}, "K9 mektup deyim"))
S.append(q("K", ["zincir"], "V10", "", "<b>Panellerde anlatılan olayı özetleyen atasözü hangisidir?</b>",
  ["Sabır acıdır, meyvesi tatlıdır.", "Dost acı söyler.", "Vakit nakittir.", "Damlaya damlaya göl olur."], "Sabır-başarı.",
  {"B": "Eleştiri.", "C": "Zaman.", "D": "Birikim."}, "K10 olay-atasözü"))
S.append(q("O", ["sözlük"], "V11", "", "<b>Defne'nin yaptığı çalışmanın yazılarına en önemli katkısı hangisi olur?</b>",
  ["Deyimleri doğru anlamıyla ve yerinde kullanmasını sağlar.", "Yazılarını kısaltır.", "Yazım kurallarını ortadan kaldırır.", "Yazılarından deyimleri çıkarmasını sağlar."], "Doğru kullanım.",
  {"B": "Değil.", "C": "Değil.", "D": "Ters."}, "K11 sözlük kullanımı"))
S.append(q("Z", ["pasta"], "V12", "", "<b>Grafiğe göre aşağıdakilerden hangisi <u>söylenemez</u>?</b>",
  ["Atasözleri, kullanılan sözlerin yarısından fazlasını oluşturur.", "En çok deyim kullanılmıştır.", "Özdeyiş en az kullanılan türdür.", "Deyim sayısı, atasözü ve özdeyiş toplamından fazladır."], "45/140.",
  {"B": "80.", "C": "15.", "D": "80>60."}, "K12 grafik olumsuz", tur="grafikli"))
S.append(q("K", ["köşe yazısı"], "V13", "", "<b>Fotoğraf alanında çınar ağacı bulunan köşe yazısının başlığına en uygun söz hangisidir?</b>",
  ["Ağaç yaşken eğilir.", "Sakla samanı gelir zamanı.", "Kulak misafiri olmak", "Vakit nakittir."], "Ağaç-eğitim.",
  {"B": "Tutumluluk.", "C": "İlgisiz.", "D": "Zaman."}, "K13 belge-başlık"))
S.append(t("O", ["özdeyiş"], "<b>Aşağıdakilerden hangisi özdeyiştir?</b>",
  ["\"Hayatta en hakiki mürşit ilimdir.\" (Atatürk)", "Damlaya damlaya göl olur.", "Göz boyamak", "Ağaç yaşken eğilir."], "Söyleyeni belli.",
  {"B": "Atasözü.", "C": "Deyim.", "D": "Atasözü."}, "K14 özdeyiş tanıma"))
S.append(t("Z", ["öncüllü"], "\"I. Etekleri zil çalmak\nII. Damlaya damlaya göl olur.\nIII. Gözü yollarda kalmak\nIV. Sakla samanı gelir zamanı.\"\n\n<b>Bunlardan hangileri deyimdir?</b>",
  ["I ve III", "II ve IV", "I ve II", "III ve IV"], "Söz öbeği.",
  {"B": "Atasözü.", "C": "II.", "D": "IV."}, "K15 öncüllü deyim"))
S.append(t("K", ["olumsuz"], "<b>Yazıda atasözü ve deyim kullanırken aşağıdakilerden hangisi <u>yapılmamalıdır</u>?</b>",
  ["Sözün kalıbını değiştirip konuyla ilgisiz yerde kullanmak", "Sözü anlamına uygun yerde kullanmak", "Düşünceyi desteklemek için kullanmak", "Anlamından emin olmak için sözlüğe bakmak"], "Kalıp korunur.",
  {"B": "Yapılır.", "C": "Yapılır.", "D": "Yapılır."}, "K16 olumsuz"))
S.append(t("O", ["yanlış kullanım"], "<b>Hangi cümlede deyim anlamına uygun kullanılmamıştır?</b>",
  ["Sınavı kazandığını öğrenince burnundan soluyordu.", "Haberi duyunca etekleri zil çaldı.", "Yıllardır görmediği oğlunu beklerken gözü yollarda kaldı.", "Öğretmenin söylediklerini kulağına küpe etti."], "Öfke-sevinç çelişkisi.",
  {"B": "Uygun.", "C": "Uygun.", "D": "Uygun."}, "K17 anlam uyumsuzluğu"))
S.append(t("Z", ["paragraf"], "\"Ayşe her hafta harçlığının bir kısmını kumbarasına atıyordu. Yıl sonunda biriktirdiği parayla istediği bisikleti aldı.\"\n\n<b>Bu paragrafın sonuna eklenecek en uygun atasözü hangisidir?</b>",
  ["Damlaya damlaya göl olur.", "Dost acı söyler.", "Kulak misafiri olmak", "Bir elin nesi var, iki elin sesi var."], "Birikim.",
  {"B": "Eleştiri.", "C": "Deyim.", "D": "Dayanışma."}, "K18 paragrafa atasözü"))
S.append(t("K", ["karınca"], "<b>Kışa hazırlık için yaz boyunca tahıl taşıyan karıncaları anlatan bir dede, torunlarına hangi atasözüyle öğüt vermiş olur?</b>",
  ["Ak akçe kara gün içindir.", "Göz boyamak", "Üzüm üzüme baka baka kararır.", "Keskin sirke küpüne zarar."], "Hazırlık.",
  {"B": "Deyim.", "C": "Etkilenme.", "D": "Öfke."}, "K19 hikâye-atasözü"))
S.append(t("O", ["uzun şıklı"], "<b>Yazısını atasözü, deyim ve özdeyişle zenginleştirmek isteyen öğrencinin izlemesi gereken en uygun yol hangisidir?</b>",
  ["Sözlerin anlamını sözlükten doğrular; konuya ve ana düşünceye uygun olanları seçer; kalıplarını bozmadan, düşüncesini destekleyecek yerlerde ve aşırıya kaçmadan kullanır; özdeyişlerde söyleyenin adını belirtir.", "Bildiği bütün atasözlerini tek paragrafa sıralar.", "Sözlerin kalıbını kendi isteğine göre değiştirir.", "Özdeyişleri kendi sözüymüş gibi kullanır."], "Süreç.",
  {"B": "Aşırı.", "C": "Kalıp.", "D": "İntihal."}, "K20 kullanım süreci"))
O = []
O.append(om("K", "V14", [("a", "Dedenin anlattığı karınca örneğine uygun bir atasözü yazınız.", "Ak akçe kara gün içindir vb.", 4), ("b", "Bu atasözünü kullanarak tutumluluk üzerine üç cümlelik bir paragraf yazınız.", "Uygun", 8)], "a ve b doğru: 12 puan.", "a 4; b 8."))
O.append(om("O", "V15", [("a", "Afişin slogan bandına uygun bir atasözü yazınız.", "Damlaya damlaya göl olur", 4), ("b", "Alttaki satırlara bu sözü destekleyen iki cümle yazınız.", "Uygun", 8)], "a ve b doğru: 12 puan.", "a 4; b 8."))
O.append(om("O", "V04", [("a", "Görseldeki çalışmayı anlatan iki cümle yazınız; birinde deyim kullanınız.", "El ele vermek vb.", 8), ("b", "Kullandığınız deyimin anlamını yazınız.", "Uygun", 4)], "a ve b doğru: 12 puan.", "a 8; b 4."))
O.append(om("Z", "V12", [("a", "Grafikteki üç türü sayılarıyla yazınız.", "Deyim 80, atasözü 45, özdeyiş 15", 5), ("b", "Özdeyişin neden az kullanılmış olabileceğini açıklayınız.", "Söyleyeni bilinmeli, daha az bilinir", 6)], "a ve b doğru: 11 puan.", "a 5; b 6.", tur="grafik"))
O.append(M("Z", "metin", "\"Okumanın insana kazandırdıkları\" konulu bir kompozisyon yazınız. Yazınızda en az bir atasözü, iki deyim ve söyleyenini belirttiğiniz bir özdeyiş kullanınız; sözleri anlamına uygun yerde kullanınız.",
  [], "Ölçütlerin tamamı: 53 puan.", "Atasözü (8); iki deyim (12); özdeyiş ve kaynağı (8); yerinde kullanım (12); yazım ve akıcılık (13).", "Metin yok.",
  puan=53, beklenen="Atasözü, deyim, özdeyişle zenginleşmiş kompozisyon.", cevap_mm=140))
bitir(8, K, MET, H, "T8_4_7", "Atasözü, deyim, özdeyiş", S, O, kok)
