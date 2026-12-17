"""7 · T.K.7.17 · Tartışmaya katılma · Test 01 (20) + OYSS 01 (5)."""
import sys; sys.path.insert(0, "/mnt/project-files/ortaokul_turkce/_calisma/gen5")
from ortak5 import *
K = "T.K.7.17"; MET = "Sözlü olarak tartışmaya katılabilme"
H = "1. Tema · tartışmaya katılma"
ETIKETLI = {}
TARIF = {
 "V01": "Yönetici öğretmenli grup tartışması.", "V02": "Panel.", "V03": "Kanıtla tartışma.",
 "V04": "Görüş değiştirme.", "V05": "Tartışma kuralları afişi.", "V06": "Gruplu sütun: tartışma öncesi ve sonrası görüşler.",
}
kok, SET, V, W = kur(7, K, TARIF, ETIKETLI)
R = "Görseli inceleyiniz.\n\n"
D = {k: "Görselde " + v + "\n\n" for k, v in {
"V01": "masa çevresinde dört öğrenci tartışmaktadır; masanın ucundaki öğretmen elinde bir kum saati tutmaktadır; öğrencilerin konuşma balonlarında farklı simgeler (güneş paneli, ağaç, bisiklet, otobüs) vardır; o an yalnızca bir balon renkli, diğerleri soluktur.",
"V02": "sahnede uzun bir masanın arkasında önlerinde mikrofon bulunan üç öğrenci konuşmacı oturmaktadır; ortadaki konuşmaktadır; önde dinleyiciler arkadan görülmektedir.",
"V03": "karşılıklı duran iki öğrenci vardır: Kerem sütun grafiği olan bir kart, Defne elinde açık bir kitap göstermektedir; aralarında bir terazi simgesi bulunur.",
"V04": "iki kare vardır: 1. karede Ece'nin düşünce balonunda bisiklet ve kırmızı çarpı vardır, karşısındaki Can grafikli bir kart göstermektedir; 2. karede Ece'nin balonunda bisiklet ve yeşil tik vardır.",
"V05": "dört kutulu bir tartışma kuralları afişi vardır: kulak (dinle), sıra numarası (söz al), kalp (saygı), saat (süreye uy); her kutunun altında boş bir satır bulunur.",
"V06": "okul bahçesine ağaç dikilmesi önerisi için 24 öğrencinin tartışmadan önce (gri) ve sonra (yeşil) görüşlerini gösteren gruplu sütun grafik vardır: önce katılan 10, kararsız 8, katılmayan 6; sonra katılan 16, kararsız 4, katılmayan 4.",
}.items()}
ILKE = "Tartışmaya katılmak; söz alarak, karşı görüşü saygıyla dinleyerek, görüşünü gerekçe ve kanıtla savunarak, süreye uyarak ve ikna edici kanıt karşısında görüşünü gözden geçirerek ortak konuşmaya katkı sunmaktır."
def q(z, kal, v, metin, kok_, o, veri, c, mantik, **k):
    return Q(z, ["görselli"] + kal, "resim", R + D[v] + metin + kok_, o, "A", ILKE, veri, "Doğru cevap A'dır.", c, beceri="tartışma", mantik=mantik, **k, **V(v))
def gr(z, kal, kok_, o, veri, c, mantik, **k):
    return Q(z, ["grafikli"] + kal, "grafik", R + D["V06"] + kok_, o, "A", ILKE, veri, "Doğru cevap A'dır.", c, beceri="tartışma", mantik=mantik, **k, **V("V06"))
def t(z, kal, kok_, o, veri, c, mantik, **k):
    return Q(z, ["metin"] + kal, "metin", kok_, o, "A", ILKE, veri, "Doğru cevap A'dır.", c, beceri="tartışma", mantik=mantik, **k)
S = []
S.append(q("K", ["sıra"], "V01", "", "<b>Yalnızca bir balonun renkli olması tartışmanın hangi kuralını gösterir?</b>",
  ["Aynı anda tek kişinin söz alıp konuşması", "Herkesin aynı anda konuşması", "Yalnızca öğretmenin konuşması", "Konuşmacıların aynı görüşte olması"], "Sıra.",
  {"B": "Ters.", "C": "Öğretmen konuşmuyor.", "D": "Farklı simgeler."}, "K1 söz sırası"))
S.append(q("O", ["öncüllü"], "V01", "I. Tartışmayı bir yönetici yürütmektedir.\nII. Konuşma süresine dikkat edilmektedir.\nIII. Öğrenciler aynı görüşü savunmaktadır.\n\n", "<b>Görsele göre numaralanmış yargılardan hangileri doğrudur?</b>",
  ["I ve II", "Yalnız I", "II ve III", "I, II ve III"], "Öğretmen + kum saati.",
  {"B": "II de.", "C": "III yanlış.", "D": "III yanlış."}, "K2 öncüllü grup tartışması"))
S.append(q("K", ["tür"], "V02", "", "<b>Görselde gösterilen tartışma türü hangisidir?</b>",
  ["Panel", "Münazara", "Röportaj", "Söylev"], "Masa, konuşmacılar, dinleyici.",
  {"B": "Karşılıklı iki grup.", "C": "Soru-cevap.", "D": "Tek kişi."}, "K3 panel türü"))
S.append(q("O", ["dinleyici"], "V02", "", "<b>Paneldeki dinleyicilerin tartışmaya en uygun katılma biçimi hangisidir?</b>",
  ["Konuşmalar bitince söz alıp ilgili soru sormak", "Konuşmacının sözünü kesip itiraz etmek", "Konuşma sırasında yanındakiyle sohbet etmek", "Sahneye çıkıp mikrofonu almak"], "Kural.",
  {"B": "Kural dışı.", "C": "Saygısız.", "D": "Kural dışı."}, "K4 dinleyici katılımı"))
S.append(q("Z", ["kanıt"], "V03", "", "<b>Görseldeki terazi simgesi tartışma açısından neyi anlatmaktadır?</b>",
  ["İki tarafın kanıtlarının tartılıp değerlendirilmesini", "Tartışmanın bir alışveriş olduğunu", "Tarafların sesini eşit yükseltmesini", "Kitabın grafikten her zaman değerli olduğunu"], "Kanıt değerlendirme.",
  {"B": "Değil.", "C": "Değil.", "D": "Dayanaksız."}, "K5 terazi kanıt"))
S.append(q("O", ["kanıt türü"], "V03", "", "<b>Kerem ile Defne'nin görüşlerini desteklemek için kullandıkları kanıtlar sırasıyla hangisidir?</b>",
  ["Sayısal veri – kaynak kitaptan bilgi", "Kişisel duygu – sayısal veri", "Atasözü – fotoğraf", "Kaynak kitap – kişisel anı"], "Grafik/kitap.",
  {"B": "Ters.", "C": "Değil.", "D": "Ters."}, "K6 kanıt türleri"))
S.append(q("K", ["görüş değişimi"], "V04", "", "<b>Ece'nin düşünce balonundaki değişikliğin nedeni en çok hangisidir?</b>",
  ["Can'ın gösterdiği kanıtın onu ikna etmesi", "Can'ın sesini yükseltmesi", "Ece'nin tartışmadan sıkılması", "Ece'nin bisikleti hiç bilmemesi"], "Grafikli kart.",
  {"B": "Görselde yok.", "C": "Dayanaksız.", "D": "Dayanaksız."}, "K7 ikna olma"))
S.append(q("Z", ["tutum"], "V04", "", "<b>Ece'nin tutumu tartışmaya katılan biri için hangi davranışın örneğidir?</b>",
  ["Güçlü bir kanıt karşısında görüşünü yeniden gözden geçirmek", "Ne olursa olsun görüşünden vazgeçmemek", "Karşı tarafı dinlemeden onaylamak", "Tartışmayı yarıda bırakmak"], "Açık fikir.",
  {"B": "Ters.", "C": "Kanıt var.", "D": "Değil."}, "K8 açık fikirlilik"))
S.append(q("O", ["kural"], "V05", "", "<b>Afişteki \"sıra numarası\" kutusunun altına yazılabilecek en uygun kural hangisidir?</b>",
  ["Konuşmak için sıranı bekle, söz alarak konuş.", "Karşındakini dikkatle dinle.", "Herkese saygılı ol.", "Sana verilen süreyi aşma."], "Söz alma.",
  {"B": "Kulak.", "C": "Kalp.", "D": "Saat."}, "K9 kural eşleştirme"))
S.append(q("Z", ["ihlal"], "V05", "Tartışmada Burak, arkadaşı konuşurken sürekli başka yöne bakıp \"Bunlar boş laflar.\" diye söylenmiştir.\n\n", "<b>Burak afişteki hangi iki kuralı çiğnemiştir?</b>",
  ["Dinle – saygı", "Süreye uy – söz al", "Saygı – süreye uy", "Söz al – dinle"], "Dinlemedi, saygısız.",
  {"B": "Süre aşmadı.", "C": "Süre değil.", "D": "Kısmen."}, "K10 kural ihlali"))
S.append(gr("K", ["gruplu sütun"], "<b>Tartışmadan sonra öneriye katılan öğrenci sayısı kaç artmıştır?</b>",
  ["6", "16", "10", "4"], "16-10.", {"B": "Sonra.", "C": "Önce.", "D": "Yanlış."}, "K11 artış"))
S.append(gr("O", ["hesap"], "<b>Tartışmadan önce kararsız olan öğrencilerin sayısı tartışmadan sonra kaç azalmıştır?</b>",
  ["4", "8", "2", "6"], "8-4.", {"B": "Önce.", "C": "Yanlış.", "D": "Yanlış."}, "K12 azalış"))
S.append(gr("Z", ["yorum"], "<b>Grafikten çıkarılabilecek en doğru yargı hangisidir?</b>",
  ["Tartışma, kararsız ve karşı görüşteki bazı öğrencilerin öneriye katılmasını sağlamıştır.", "Tartışmadan sonra öneriye katılmayan kalmamıştır.", "Tartışma görüşleri hiç değiştirmemiştir.", "Tartışmadan sonra kararsızların sayısı artmıştır."], "Değişim.",
  {"B": "4 kişi.", "C": "Değişti.", "D": "Azaldı."}, "K13 grafik yorumu"))
S.append(t("K", ["gerekçe"], "<b>Tartışmada görüş bildiren bir öğrencinin aşağıdaki cümlelerinden hangisi gerekçeli bir görüştür?</b>",
  ["\"Okul bahçesine ağaç dikilmeli; çünkü ağaçlar gölge yapar ve havayı temizler.\"", "\"Bence ağaç dikilmeli, o kadar.\"", "\"Ağaç dikmek istemeyen bilmiyordur.\"", "\"Herkes ne diyorsa ben de onu diyorum.\""], "Çünkü.",
  {"B": "Gerekçesiz.", "C": "Saldırı.", "D": "Görüşsüz."}, "K14 gerekçeli görüş"))
S.append(t("O", ["hatalı"], "\"Tartışmada Selin'in görüşüne katılmayan Arda, 'Senin fikrin saçma, zaten sen hiçbir şeyi bilmezsin.' dedi.\"\n\n<b>Arda'nın konuşmasındaki temel yanlış hangisidir?</b>",
  ["Görüşü değil kişiyi eleştirmesi", "Selin'in görüşüne katılmaması", "Kısa konuşması", "Kendi görüşünü söylemesi"], "Kişiye saldırı.",
  {"B": "Hak.", "C": "Değil.", "D": "Hak."}, "K15 kişiye saldırı"))
S.append(t("Z", ["öncüllü"], "\"Tartışmada Nazlı: (I) Söz almak için elini kaldırıp bekledi. (II) Karşı görüştekilere 'Haklı olduğunuz bir nokta var.' diyerek cevap verdi. (III) Süresi bittiği hâlde konuşmayı sürdürdü.\"\n\n<b>Nazlı'nın numaralanmış davranışlarından hangileri tartışma kurallarına uygundur?</b>",
  ["I ve II", "Yalnız I", "I ve III", "II ve III"], "III süre ihlali.",
  {"B": "II de.", "C": "III hatalı.", "D": "III hatalı."}, "K16 öncüllü davranış"))
S.append(t("O", ["itiraz"], "<b>Karşı görüşe katılmadığını belirten bir öğrencinin en uygun ifadesi hangisidir?</b>",
  ["\"Görüşüne saygı duyuyorum ama verdiğin örnek her durumda geçerli değil; şu veriye bakalım.\"", "\"Bu konuda konuşmanın anlamı yok.\"", "\"Yanlış düşünüyorsun, susman daha iyi olur.\"", "\"Senin söylediğini kimse dinlemez.\""], "Saygılı itiraz.",
  {"B": "Kaçış.", "C": "Saygısız.", "D": "Saygısız."}, "K17 saygılı itiraz"))
S.append(t("K", ["amaç"], "<b>Bir tartışmaya katılmanın temel amacı hangisidir?</b>",
  ["Farklı görüşleri gerekçeleriyle karşılaştırarak konuyu daha iyi anlamak", "Ne pahasına olursa olsun tartışmayı kazanmak", "Karşı tarafı susturmak", "En uzun konuşan kişi olmak"], "Amaç.",
  {"B": "Ters.", "C": "Ters.", "D": "Ters."}, "K18 tartışma amacı"))
S.append(t("Z", ["uzun şıklı"], "<b>Aşağıdaki öğrencilerden hangisi tartışmaya en etkili biçimde katılmıştır?</b>",
  ["Efe, önce karşı görüştekileri dinleyip notlar aldı; sırası gelince onların bir noktasına katıldığını söyledi, ardından kendi görüşünü bir araştırma sonucuyla destekledi.", "Sena, tartışma boyunca hiç konuşmadı ama sonunda herkesin haklı olduğunu söyledi.", "Batu, ilk sözü alıp süresinin iki katı kadar konuştu ve kimseye söz bırakmadı.", "İpek, karşı görüşü savunan arkadaşına gülerek kendi görüşünü tekrar tekrar söyledi."], "Dinle, katıl, kanıtla.",
  {"B": "Katkı yok.", "C": "Süre.", "D": "Saygısız, kanıtsız."}, "K19 etkili katılım"))
S.append(t("O", ["sonuç"], "\"Tartışmanın sonunda yönetici, 'Konuşmalardan çıkan ortak noktaları özetleyelim.' dedi.\"\n\n<b>Yöneticinin bu davranışının amacı hangisidir?</b>",
  ["Tartışmayı ortak bir sonuca bağlamak", "Tartışmayı yeniden başlatmak", "Bir tarafı kazanan ilan etmek", "Dinleyicileri sahneye çağırmak"], "Sonuç.",
  {"B": "Ters.", "C": "Değil.", "D": "Değil."}, "K20 sonuca bağlama"))
O = []
O.append(M("K", "resim", R + D["V05"].strip(),
  [("a", "Afişteki dört kutunun altına birer kural cümlesi yazınız.", "Dinle; söz al; saygılı ol; süreye uy", 8),
   ("b", "Sizce en önemli kuralı gerekçesiyle belirtiniz.", "Gerekçeli seçim", 4)],
  "a ve b doğru: 12 puan.", "a 8; b 4.", "Yanıt yok.", **W("V05")))
O.append(M("O", "resim", R + D["V03"].strip(),
  [("a", "Kerem ve Defne'nin kullandığı kanıt türlerini yazınız.", "Sayısal veri; kaynak kitap", 6),
   ("b", "Tartışmada kanıt kullanmanın önemini açıklayınız.", "Görüşü güçlendirir, ikna eder", 6)],
  "a ve b doğru: 12 puan.", "a 6; b 6.", "Yanıt yok.", **W("V03")))
O.append(M("O", "resim", R + D["V04"].strip(),
  [("a", "Ece'nin görüşünün neden değiştiğini açıklayınız.", "Can'ın kanıtı ikna etti", 6),
   ("b", "Görüş değiştirmenin tartışmadaki değerini yazınız.", "Açık fikirlilik, doğruya ulaşma", 6)],
  "a ve b doğru: 12 puan.", "a 6; b 6.", "Yanıt yok.", **W("V04")))
O.append(M("Z", "grafik", R + D["V06"].strip(),
  [("a", "Tartışmadan sonra katılan, kararsız ve katılmayan sayılarındaki değişimleri yazınız.", "+6; -4; -2", 5),
   ("b", "Bu değişimin tartışmanın etkisi hakkında ne gösterdiğini açıklayınız.", "Gerekçeler ikna etti", 6)],
  "a ve b doğru: 11 puan.", "a 5; b 6.", "Grafik okunamamış.", **W("V06")))
O.append(M("Z", "metin", "Sınıfınızda \"Okullarda cep telefonu kullanımı sınırlandırılmalı mı?\" konulu bir tartışma yapılacaktır. Bu tartışmada söyleyeceklerinizi yazınız. Metninizde görüşünüzü açıkça belirtiniz, en az iki gerekçe ve bir kanıt kullanınız, karşı görüşe saygılı bir cevap veriniz ve sözünüzü kısa bir sonuçla bağlayınız.",
  [], "Ölçütlerin tamamı: 53 puan.", "Görüş (8); iki gerekçe (14); kanıt (10); karşı görüşe saygılı cevap (12); sonuç ve yazım (9).", "Metin yok.",
  puan=53, beklenen="Gerekçeli, kanıtlı ve karşı görüşe saygılı tartışma konuşması.", cevap_mm=140))
bitir(7, K, MET, H, "T7_K17", "Tartışmaya katılma", S, O, kok)
