"""8 · T.8.3.6 · Deyim, atasözü, özdeyişin metne katkısı."""
import sys; sys.path.insert(0, "/home/user/repo/ortaokul_turkce/_uretim")
from ortak8s import *
K = "T.8.3.6"; MET = "Deyim, atasözü ve özdeyişlerin metne katkısını belirler."; H = "1. Tema · deyim, atasözü, özdeyiş"
TARIF = plan(K); kok, SET, V, W = kur(8, K, TARIF, {}); D = betim(K)
ILKE = "Deyimler anlatıma canlılık ve etkileyicilik katar; atasözleri halkın deneyimine dayanan öğütle düşünceyi destekler ve kanıtlar; özdeyişler belli bir kişiye ait özlü sözlerle metne inandırıcılık kazandırır. Üçü de anlatımı kısaltır, akılda kalıcı yapar."
q, t = yapici(K, ILKE, "deyim, atasözü, özdeyiş", D, V)
om = lambda z, v, g, tam, kis, tur="resim": M(z, tur, R + D[v].strip(), g, tam, kis, "Yanıt yok.", **W(v))
S = []
S.append(q("K", ["birikim"], "V01", "", "<b>Görseldeki olaylar dizisini özetlemek için bir metne eklenebilecek en uygun atasözü hangisidir?</b>",
  ["Damlaya damlaya göl olur.", "Sütten ağzı yanan yoğurdu üfleyerek yer.", "Kendi düşen ağlamaz.", "Acele işe şeytan karışır."], "Az az biriktirme.",
  {"B": "İlgisiz.", "C": "İlgisiz.", "D": "İlgisiz."}, "K1 atasözü seçme"))
S.append(q("O", ["eğitim"], "V02", "\"Çocukların iyi alışkanlıkları küçük yaşta kazanması gerekir; çünkü ağaç yaşken eğilir.\"", "<b>Görselle de desteklenen bu cümlede atasözünün metne katkısı hangisidir?</b>",
  ["Yazarın düşüncesini halkın deneyimine dayanan bir kanıtla desteklemek", "Metne mizah katmak", "Bir bilim insanının görüşünü aktarmak", "Konuyu değiştirmek"], "Kanıt.",
  {"B": "Değil.", "C": "Özdeyiş.", "D": "Değil."}, "K2 atasözü kanıt"))
S.append(q("Z", ["iş birliği"], "V03", "", "<b>İki paneldeki durumu anlatan bir paragrafın sonuna \"Bir elin nesi var, iki elin sesi var.\" atasözü eklenirse paragrafa en çok hangi katkı sağlanır?</b>",
  ["Paragrafın ana fikri olan dayanışmanın önemi özlü biçimde vurgulanır.", "Paragrafa yeni bir olay eklenir.", "Ali'nin yorgunluğu ayrıntılı betimlenir.", "Paragrafın konusu taşınmaya dönüşür."], "Ana fikir.",
  {"B": "Değil.", "C": "Değil.", "D": "Değil."}, "K3 ana fikri pekiştirme"))
S.append(q("K", ["deyim"], "V04", "\"Daha gezinin planı bile yapılmadan Can paçalarını dizine kadar sıvamıştı; Elif gülerek 'Dereyi görmeden paçaları sıvadın.' dedi.\"", "<b>Bu metinde kullanılan deyimin anlamı hangisidir?</b>",
  ["Bir işe vakti gelmeden, gereğinden önce hazırlanmak", "Suyu çok sevmek", "Bir işi tam zamanında yapmak", "Yolu uzatmak"], "Erken davranma.",
  {"B": "Gerçek.", "C": "Ters.", "D": "Değil."}, "K4 deyim anlamı"))
S.append(q("O", ["tedbir"], "V05", "", "<b>İki panelde anlatılan durumu en iyi özetleyen atasözü hangisidir?</b>",
  ["Sakla samanı, gelir zamanı.", "Ayağını yorganına göre uzat.", "Gülü seven dikenine katlanır.", "Komşu komşunun külüne muhtaçtır."], "Yaz-kış saman.",
  {"B": "Değil.", "C": "Değil.", "D": "Değil."}, "K5 tedbir atasözü"))
S.append(q("Z", ["uyarı"], "V07", "\"Uyarı levhasını görmezden gelip bariyerin içine giren Emre, düşünce kimseyi suçlayamadı; ne de olsa kendi düşen ağlamaz.\"", "<b>Bu metinde atasözü hangi amaçla kullanılmıştır?</b>",
  ["Olayın sonucunu, kişinin kendi hatasının bedelini üstlenmesi gerektiği yargısıyla bağlamak", "İşçinin üzüntüsünü betimlemek", "İnşaat alanını tanıtmak", "Emre'nin ağladığını bildirmek"], "Sonuç yargısı.",
  {"B": "Değil.", "C": "Değil.", "D": "Gerçek anlam tuzağı."}, "K6 sonuç bağlama"))
S.append(q("K", ["karşılaştırma"], "V08", "", "<b>Görseldeki iki çekici karşılaştıran bir yazıya en uygun başlık olacak atasözü hangisidir?</b>",
  ["İşleyen demir ışıldar.", "Damlaya damlaya göl olur.", "Dereyi görmeden paçaları sıvama.", "Bir elin nesi var, iki elin sesi var."], "Kullanılan parlak.",
  {"B": "Değil.", "C": "Değil.", "D": "Değil."}, "K7 başlık atasözü"))
S.append(q("O", ["yığılmış"], "V09", "", "<b>Grafiğe göre hangi köşe yazısı başka kişilerin özlü sözlerinden en çok yararlanarak inandırıcılık kazanmaya çalışmıştır?</b>",
  ["C", "A", "B", "A ve B eşit"], "Özdeyiş 4.",
  {"B": "0.", "C": "2.", "D": "Değil."}, "K8 grafik özdeyiş", tur="grafikli"))
S.append(q("Z", ["yığılmış toplam"], "V09", "", "<b>Grafiğe göre aşağıdakilerden hangisi <u>söylenemez</u>?</b>",
  ["B yazısında atasözü sayısı deyim sayısından azdır.", "A yazısı anlatımını en çok deyimlerle canlandırmıştır.", "Üç yazıda toplam 18 kalıp söz kullanılmıştır.", "Hiç özdeyiş kullanılmayan tek yazı A'dır."], "B: atasözü 3, deyim 2.",
  {"B": "5 deyim.", "C": "6+7+5=18.", "D": "Doğru."}, "K9 grafik yorum olumsuz", tur="grafikli"))
S.append(q("K", ["ihtiyat"], "V10", "", "<b>Can'ın sağ paneldeki davranışını anlatan bir metinde kullanılabilecek en uygun atasözü hangisidir?</b>",
  ["Sütten ağzı yanan yoğurdu üfleyerek yer.", "İşleyen demir ışıldar.", "Sakla samanı, gelir zamanı.", "Kendi düşen ağlamaz."], "Aşırı dikkat.",
  {"B": "Değil.", "C": "Değil.", "D": "Değil."}, "K10 ihtiyat atasözü"))
S.append(q("O", ["komşuluk"], "V11", "\"Apartmanımızda herkes birbirine destek olur. Annem, unu biten nineye hemen bir kâse un verdi.\"", "<b>Bu metnin sonuna aşağıdakilerden hangisi eklenirse metindeki düşünce bir atasözüyle desteklenmiş olur?</b>",
  ["Ne de olsa komşu komşunun külüne muhtaçtır.", "Nine, kâseyi alınca kapıyı kapattı.", "Un çuvalı mutfakta duruyordu.", "Elif de annesinin yanındaydı."], "Komşuluk.",
  {"B": "Olay.", "C": "Ayrıntı.", "D": "Ayrıntı."}, "K11 ekleme ile destek"))
S.append(q("Z", ["öncüllü"], "V12", "\"Harçlığını aşan pahalı bir telefon almak isteyen Ali'ye babası, 'Ayağını yorganına göre uzat.' dedi.\"\n\nI. Atasözü, babanın öğüdünü kısa ve etkili biçimde anlatmıştır.\nII. Atasözü, metne bilimsel bir kanıt eklemiştir.\nIII. Görseldeki durum atasözünün gerçek anlamını somutlaştırır.", "<b>Yargılardan hangileri doğrudur?</b>",
  ["I ve III", "Yalnız I", "I ve II", "II ve III"], "II yanlış.",
  {"B": "III de doğru.", "C": "II yanlış.", "D": "II yanlış."}, "K12 öncüllü katkı"))
S.append(q("K", ["katlanma"], "V13", "", "<b>Zeynep'in durumunu anlatan bir metinde \"Gülü seven dikenine katlanır.\" atasözünün kullanılması metne hangi anlamı katar?</b>",
  ["Sevilen bir şeyin zorluklarına da razı olunması gerektiğini", "Gül yetiştirmenin kolay olduğunu", "Dikenlerin tehlikesiz olduğunu", "Bahçe işinin dedeye ait olduğunu"], "Mecaz.",
  {"B": "Ters.", "C": "Değil.", "D": "Değil."}, "K13 mecaz anlam katkısı"))
S.append(q("O", ["acele"], "V14", "\"Emre o sabah her şeyi yarım yamalak yaptı: Bağcığını bağlamadı, sütünü devirdi, kapıda neredeyse yere kapaklandı.\"", "<b>Bu metnin ana fikrini en iyi özetleyen atasözü hangisidir?</b>",
  ["Acele işe şeytan karışır.", "Damlaya damlaya göl olur.", "İşleyen demir ışıldar.", "Gülü seven dikenine katlanır."], "Acele.",
  {"B": "Değil.", "C": "Değil.", "D": "Değil."}, "K14 ana fikir atasözü"))
S.append(t("Z", ["özdeyiş"], "\"Bilgiye ulaşmak için çok okumak gerekir. Mevlânâ'nın dediği gibi 'Ya olduğun gibi görün ya göründüğün gibi ol.'\"\n\n<b>Bu metindeki sorun hangisidir?</b>",
  ["Kullanılan özdeyiş, metnin düşüncesini desteklemediği için yerinde değildir.", "Özdeyişin sahibi belirtilmemiştir.", "Metinde deyim kullanılmamıştır.", "Metin çok kısadır."], "Uyumsuzluk.",
  {"B": "Belirtilmiş.", "C": "Zorunlu değil.", "D": "Sorun değil."}, "K15 yersiz özdeyiş"))
S.append(t("K", ["ayırt"], "<b>Aşağıdakilerin hangisinde bir özdeyiş kullanılmıştır?</b>",
  ["Atatürk'ün 'Hayatta en hakiki mürşit ilimdir.' sözü, bilimin yol gösterici olduğunu anlatır.", "Bu işte onun eli kolu bağlıydı.", "Az veren candan, çok veren maldan.", "Sınavdan önce gözüne uyku girmedi."], "Söyleyeni belli.",
  {"B": "Deyim.", "C": "Atasözü.", "D": "Deyim."}, "K16 özdeyiş ayırt"))
S.append(t("O", ["deyim katkı"], "\"Yarışmayı kazandığını duyunca Defne'nin <i>ayakları yerden kesildi</i>.\"\n\n<b>Eğik yazılmış deyim yerine \"çok sevindi\" yazılsaydı cümlede ne kaybolurdu?</b>",
  ["Anlatımın canlılığı ve etkileyiciliği", "Cümlenin öznesi", "Olayın zamanı", "Cümlenin yüklemi"], "Canlılık.",
  {"B": "Kalır.", "C": "Kalır.", "D": "Kalır."}, "K17 deyimin canlılık katkısı"))
S.append(t("Z", ["işlev"], "<b>Deyim, atasözü ve özdeyişin metne katkısıyla ilgili aşağıdakilerden hangisi <u>yanlıştır</u>?</b>",
  ["Metne her zaman kesin bilimsel kanıt sağlarlar.", "Anlatımı kısaltıp akılda kalıcı kılarlar.", "Düşünceyi desteklemekte kullanılabilirler.", "Anlatıma canlılık katabilirler."], "Bilimsel kanıt değil.",
  {"B": "Doğru.", "C": "Doğru.", "D": "Doğru."}, "K18 olumsuz genel"))
S.append(t("K", ["tamamlama"], "\"Ödevini son geceye bırakan Kaan, sabaha kadar uğraştı ama yetiştiremedi. Öğretmeni ona, '...' dedi.\"\n\n<b>Boş bırakılan yere hangisi getirilirse metnin iletisi en güçlü biçimde verilir?</b>",
  ["Bugünün işini yarına bırakma.", "Damlaya damlaya göl olur.", "Bir elin nesi var, iki elin sesi var.", "Komşu komşunun külüne muhtaçtır."], "Erteleme.",
  {"B": "Yakın ama değil.", "C": "Değil.", "D": "Değil."}, "K19 boşluk tamamlama"))
S.append(t("O", ["uzun şıklı"], "<b>\"Emek\" konulu bir yazıda kalıp sözlerin en etkili kullanıldığı plan hangisidir?</b>",
  ["Girişte okurun ilgisini çekmek için 'Emek olmadan yemek olmaz.' atasözüyle konuyu açmak, gelişmede örneklerle düşünceyi açıklarken 'alın teri dökmek' deyimiyle anlatımı canlandırmak, sonuçta da konuya uygun bir özdeyişi sahibiyle birlikte vererek görüşü güçlendirmek", "Yazıyı yalnızca ardı ardına sıralanmış atasözlerinden oluşturmak", "Konuyla ilgisi olmayan ünlü sözleri rastgele yerleştirmek", "Kalıp sözleri sahibini belirtmeden ve konudan bağımsız kullanmak"], "Yerinde kullanım.",
  {"B": "Düşünce yok.", "C": "İlgisiz.", "D": "Yersiz."}, "K20 yazı planı"))
O = []
O.append(om("K", "V06", [("a", "Görseldeki durumu anlatan bir atasözü ya da deyim yazınız.", "Örn. Ağaç yaprağıyla gürler / örnek olmak", 6), ("b", "Bu sözün bir metne katkısını açıklayınız.", "Ana fikri vurgular", 6)], "a ve b doğru: 12 puan.", "a 6; b 6."))
O.append(om("O", "V15", [("a", "Görseldeki durumu anlatan bir deyim yazınız (örneğin 'hâlden anlamak').", "Uygun deyim", 6), ("b", "Bu deyimi kullanarak iki cümlelik bir anlatım yazınız.", "Uygun anlatım", 6)], "a ve b doğru: 12 puan.", "a 6; b 6."))
O.append(om("O", "V03", [("a", "Sol paneli anlatan bir cümle ve sağ paneli anlatan bir cümle yazınız.", "Uygun cümleler", 6), ("b", "Bu iki cümleyi uygun bir atasözüyle bağlayınız.", "Bir elin nesi var...", 6)], "a ve b doğru: 12 puan.", "a 6; b 6."))
O.append(om("Z", "V09", [("a", "Her yazıda en çok kullanılan kalıp söz türünü yazınız.", "A deyim, B atasözü, C özdeyiş", 6), ("b", "C yazısının hangi yolla inandırıcılık kazandığını açıklayınız.", "Özdeyişlerle", 5)], "a ve b doğru: 11 puan.", "a 6; b 5.", tur="grafik"))
O.append(M("Z", "metin", "\"Sabır\" konulu kısa bir yazı yazınız. Yazınızda en az bir deyim, bir atasözü ve sahibini belirttiğiniz bir özdeyiş kullanınız. Yazınızın sonunda her kalıp sözün yazınıza ne kattığını birer cümleyle açıklayınız.",
  [], "Ölçütlerin tamamı: 53 puan.", "Konuya uygun yazı (15); üç kalıp söz yerinde (18); katkı açıklamaları (13); yazım (7).", "Metin yok.",
  puan=53, beklenen="Deyim, atasözü ve özdeyiş içeren gerekçeli kısa yazı.", cevap_mm=140))
bitir(8, K, MET, H, "T8_3_6", "Deyim, atasözü ve özdeyiş", S, O, kok)
