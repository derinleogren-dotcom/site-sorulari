import sys, os; sys.path.insert(0, "/home/claude/fw/standart/araclar"); sys.path.insert(0, "/mnt/project-files/gorseller/inkilap/8")
from hv import *
import gkit as G
import ink_ortak as I
import importlib.util
spec = importlib.util.spec_from_file_location("v812", "/mnt/project-files/gorseller/inkilap/8/ITA.8.1.2/sahneler.py"); V = importlib.util.module_from_spec(spec); spec.loader.exec_module(V)
KL = "ITA812/T06"; g = KOK / KL / "gorseller"; g.mkdir(parents=True, exist_ok=True)
os.environ["VK_SVG"] = "0"
def kay(s, n): s.kaydet(str(g / str(n)), png_genislik=1600); return f"gorseller/{n}.png"
S = []

# 1 Tip3c akış · orta
b, hh = G.akis(["Mustafa Kemal, Mülkiye Rüştiyesinde Kaymak Hafız adlı öğretmeninden ağır bir dayak yedi.", "?", "Annesinden habersiz Askerî Rüştiyenin sınavına girerek okulu kazandı."])
G.save(g / "1.svg", b, hh)
S.append(Q(1, "görselli", "orta", "şema",
 "Yukarıdaki akış şemasında Mustafa Kemal'in öğrenim hayatında yaşanan bir gelişme neden-sonuç ilişkisi içinde verilmiş, ortadaki kutu “?” ile boş bırakılmıştır.\n\n"
 "<b>“?” ile gösterilen kutuya aşağıdakilerden hangisi yazılmalıdır?</b>",
 ["Bu olaydan sonra Mülkiye Rüştiyesinden ayrıldı.", "Babasının isteğiyle Şemsi Efendi Mektebine yazıldı.", "Manastır Askerî İdadisine girdi.", "Harbiye'den teğmen rütbesiyle mezun oldu."],
 "A", "Kaymak Hafız olayından sonra Mustafa Kemal Mülkiye Rüştiyesinden ayrılmış ve askerî okula yönelmiştir.", "Neden (dayak) → sonuç (okuldan ayrılma) → yeni yön (askerî okul).", "Cevap A.",
 {"B": "Şemsi Efendi Mektebi bu olaydan öncedir.", "C": "İdadi, Askerî Rüştiyeden sonradır.", "D": "Harbiye çok sonradır."},
 beceri="neden-sonuç", mantik="Tip3c", gorsel="gorseller/1.svg", cizim=ciz("akış şeması", "Üç kutu, ortadaki '?'.")))

# 2 K8 zaman şeridi V04 · kolay
s = V.V04(); I.doldur(s, ["1893\nSelanik Askerî Rüştiyesi", "1896\nManastır Askerî İdadisi", "?", "1899\nHarbiye", "1902\nTeğmen rütbesi"], fs=38)
S.append(Q(2, "görselli", "kolay", "şema",
 "Yukarıdaki zaman şeridinde Mustafa Kemal'in öğrenim hayatından bazı gelişmeler kronolojik olarak sıralanmış, bir gelişme “?” ile boş bırakılmıştır.\n\n"
 "<b>“?” ile gösterilen yere aşağıdakilerden hangisi yazılmalıdır?</b>",
 ["1897 · Osmanlı-Yunan Savaşı'na gönüllü katılmak istemesi", "1905 · Kurmay yüzbaşı olması", "1888 · Babasını kaybetmesi", "1887 · Şemsi Efendi Mektebine başlaması"],
 "A", "Mustafa Kemal 1896-1899 arasında Manastır'da okurken 1897 Osmanlı-Yunan Savaşı çıkmıştır.", "1896 ile 1899 arasındaki tek seçenek 1897'dir.", "Cevap A.",
 {"B": "1902'den sonradır.", "C": "1893'ten öncedir.", "D": "1893'ten öncedir."},
 beceri="kronoloji", mantik="K8", gorsel=kay(s, 2), cizim=ciz("zaman şeridi", "Beş durak, üçüncüsü '?'.", "Claude (vektorkit)")))

# 3 Tip3k analoji · orta (uzun şıklı)
S.append(Q(3, "uzun şıklı", "orta", "metin",
 "Mustafa Kemal, Manastır Askerî İdadisinde okurken Avrupa'daki düşünürlerin eserlerini kendi dillerinden okuyabilmek için Fransızca öğrenmeye karar verdi. Okuldaki derslerin yetmediğini görünce ayrıca özel ders aldı.\n\n"
 "<b>Aşağıdaki öğrencilerden hangisinin davranışı Mustafa Kemal'in bu davranışına en çok benzemektedir?</b>",
 ["Defne'nin, sevdiği bilim kitaplarını kendi dilinden okuyabilmek için okuldaki derslerin yanında İngilizce kelime defteri tutup kurslara katılması",
  "Can'ın, okul takımına seçilebilmek için her gün antrenmana katılarak futbol oynama becerisini geliştirmeye çalışması",
  "Elif'in, sınav haftası geldiğinde ders notlarını arkadaşından alıp yalnızca sınavdan önceki gece çalışmayı tercih etmesi",
  "Emre'nin, yabancı dildeki dizileri yalnızca Türkçe dublajlı izleyip yabancı dil dersine hiç ilgi göstermemesi"],
 "A", "Mustafa Kemal yeni fikirleri kaynağından öğrenmek için yabancı dil öğrenmiş, okul dışında da çaba göstermiştir.", "Amaç (kaynağından okumak) + okul dışı çaba = Defne.", "Cevap A.",
 {"B": "Amaç ve alan farklı: spor becerisi.", "C": "Kendini geliştirme çabası yok.", "D": "Tam tersi bir tutum."},
 beceri="benzerlik kurma", mantik="Tip3k"))

# 4 S1 şehirlere göre okul sayısı · orta
import matplotlib; matplotlib.use("Agg"); import matplotlib.pyplot as plt
fig, ax = plt.subplots(figsize=(6.2, 3.4), dpi=250)
ax.bar(["I", "II", "III"], [1, 4, 2], color=["#d7ebcf", "#c9dcef", "#f2d0d8"], edgecolor="#333", width=0.5)
ax.set_ylabel("Okuduğu okul sayısı"); ax.set_xlabel("Şehir"); ax.set_yticks(range(0, 5)); ax.grid(axis="y", color="#ddd"); ax.set_axisbelow(True); [ax.spines[k].set_visible(False) for k in ("top", "right")]
fig.savefig(g / "4.png", bbox_inches="tight"); plt.close(fig)
S.append(Q(4, "grafikli", "orta", "grafik",
 "Yukarıdaki grafikte Mustafa Kemal'in öğrenim gördüğü üç şehirde okuduğu okul sayıları gösterilmiş, şehirlerin adları I, II ve III ile belirtilmiştir.\n\n"
 "<b>Grafikte I, II ve III ile gösterilen şehirler aşağıdakilerin hangisinde doğru verilmiştir?</b>",
 ["I: Manastır — II: Selanik — III: İstanbul", "I: Selanik — II: Manastır — III: İstanbul", "I: İstanbul — II: Selanik — III: Manastır", "I: Manastır — II: İstanbul — III: Selanik"],
 "A", "Selanik: mahalle mektebi, Şemsi Efendi Mektebi, Mülkiye Rüştiyesi, Askerî Rüştiye (4); Manastır: Askerî İdadi (1); İstanbul: Harbiye ve Harp Akademisi (2).", "4 okul → Selanik, 2 → İstanbul, 1 → Manastır.", "Cevap A.",
 {"B": "Selanik ile Manastır karıştırılmış.", "C": "Üç şehir de yanlış yerde.", "D": "Selanik ile İstanbul karıştırılmış."},
 beceri="grafik okuma ve bilgi", mantik="S1", gorsel="gorseller/4.png", cizim=ciz("sütun grafiği", "Üç şehir (I, II, III), okul sayıları 1, 4, 2.", "matplotlib")))

# 5 K13 V07 · orta
b, hh = G.kartlar([("Elif", "Vatanseverlik → 1897'de cepheye gönüllü gitmek istemesi", 1), ("Can", "Kararlılık → Annesinden habersiz askerî okul sınavına girmesi", 0),
                   ("Defne", "Sanatseverlik → Matematik öğretmeninin ona “Kemal” adını vermesi", 3), ("Ali", "Yeniliğe açıklık → Fransızca öğrenmeye çalışması", 2)])
G.save(g / "5.svg", b, hh)
S.append(Q(5, "görselli", "orta", "şema",
 "Elif, Can, Defne ve Ali, Mustafa Kemal'in bir kişilik özelliğini ve bu özelliği gösteren bir olayı yukarıdaki gibi eşleştirmiştir.\n\n"
 "<b>Hangi öğrencinin eşleştirmesi hatalıdır?</b>",
 ["Elif", "Can", "Defne", "Ali"],
 "C", "Öğretmeninin ona “Kemal” adını vermesi matematikteki başarısıyla ilgilidir; sanatseverliği göstermez.", "Defne'nin olayı özellikle uyuşmuyor.", "Cevap C.",
 {"A": "Doğru eşleştirme.", "B": "Doğru eşleştirme.", "D": "Doğru eşleştirme."},
 beceri="özellik-kanıt eşleştirme", mantik="K13", gorsel="gorseller/5.svg", cizim=ciz("öğrenci kartları", "Dört öğrenci, özellik-olay eşleştirmeleri.")))

# 6 K1 öncüllü · zor
S.append(Q(6, "öncüllü", "zor", "metin",
 "Mustafa Kemal okul çağına geldiğinde annesi Zübeyde Hanım onun ilahilerle mahalle mektebine başlamasını, babası Ali Rıza Efendi ise yeni usulle eğitim veren Şemsi Efendi Mektebine gitmesini istedi. "
 "Ali Rıza Efendi önce eşinin isteğine uydu; birkaç gün sonra oğlunu mahalle mektebinden alarak Şemsi Efendi Mektebine yazdırdı.\n\n"
 "Bu bilgilere göre,\nI. Ailede eğitim konusunda farklı görüşler bulunduğu,\nII. Babasının çağdaş eğitime önem verdiği,\nIII. Mustafa Kemal'in ilk öğrenimini tek bir okulda tamamladığı\n\n<b>yargılarından hangilerine ulaşılabilir?</b>",
 ["Yalnız I", "Yalnız II", "I ve II", "I, II ve III"],
 "C", "Anne geleneksel, baba yeni usul eğitimi istemiş; Mustafa Kemal iki okulda okumuştur.", "I ✓, II ✓, III ✗ (mahalle mektebi + Şemsi Efendi).", "Cevap C.",
 {"A": "II de doğrudur.", "B": "I de doğrudur.", "D": "III yanlıştır: iki okulda okumuştur."},
 beceri="çıkarım", mantik="K1", kok_tipi="öncüllü", baglam=True))

# 7 K12 ağaç · zor
b, hh = G.agac(["Mustafa Kemal'in doğduğu şehir Manastır'dır.", "Mustafa Kemal'e “Kemal” adını tarih öğretmeni vermiştir.",
                "Mustafa Kemal, 1897 Osmanlı-Yunan Savaşı sırasında Manastır'da okuyordu."])
G.save(g / "7.svg", b, hh)
S.append(Q(7, "görselli", "zor", "şema",
 "Yukarıdaki etkinlikte her ifade doğru (D) ya da yanlış (Y) olarak değerlendirilip oklar izlenerek bir çıkışa ulaşılmaktadır.\n\n<b>Bütün ifadeleri doğru değerlendiren bir öğrenci hangi çıkışa ulaşır?</b>",
 ["5", "6", "7", "8"], "C", "Selanik'te doğmuştur; Kemal adını matematik öğretmeni vermiştir; 1897'de Manastır Askerî İdadisindeydi.", "Y → Y → D.", "Cevap C (7. çıkış).",
 {"A": "Y2 doğru sanılmış.", "B": "Y2 doğru, Y3 yanlış sanılmış.", "D": "Y3 yanlış sanılmış."},
 beceri="bilgi değerlendirme", mantik="K12", gorsel="gorseller/7.svg", cizim=ciz("D/Y ağacı", "Üç yargı, sekiz çıkış.")))

# 8 K6 eşleştirme · kolay
b, hh = G.eslestir([("I", "Makbule"), ("II", "Hüseyin Ağa"), ("III", "Mustafa Bey")],
                   [("a", "Ona “Kemal” adını veren matematik öğretmeni"), ("b", "Rapla'daki çiftliğin sahibi olan dayısı"), ("c", "Yetişkinlik yaşına ulaşan tek kardeşi")], "Kişi", "Mustafa Kemal ile ilişkisi")
G.save(g / "8.svg", b, hh)
S.append(Q(8, "görselli", "kolay", "şema",
 "Yukarıdaki tabloda Mustafa Kemal'in çocukluk ve öğrenim yıllarında hayatında yer alan bazı kişiler ile onun bu kişilerle ilişkisi karışık olarak verilmiştir.\n\n"
 "<b>Kişiler ile açıklamalar doğru eşleştirildiğinde aşağıdakilerden hangisi elde edilir?</b>",
 ["I-c, II-b, III-a", "I-b, II-c, III-a", "I-a, II-b, III-c", "I-c, II-a, III-b"],
 "A", "Makbule kız kardeşi, Hüseyin Ağa dayısı, Mustafa Bey matematik öğretmenidir.", "I-c, II-b, III-a.", "Cevap A.",
 {"B": "Makbule ile Hüseyin Ağa ters.", "C": "Makbule ile Mustafa Bey ters.", "D": "Hüseyin Ağa ile Mustafa Bey ters."},
 beceri="eşleştirme", mantik="K6", gorsel="gorseller/8.svg", cizim=ciz("eşleştirme tablosu", "Üç kişi, üç açıklama.")))

# 9 K10 hata bulma numaralı · kolay
b, hh = G.numarali("Can'ın notları: Mustafa Kemal'in ailesi", ["Babası Ali Rıza Efendi bir dönem kereste ticareti yaptı.", "Annesi Zübeyde Hanım dindar ve geleneklerine bağlı bir kadındı.",
                   "Babasını çocuk yaşta kaybetti.", "Kardeşlerinin hepsi yetişkinlik yaşına ulaştı."])
G.save(g / "9.svg", b, hh)
S.append(Q(9, "görselli", "kolay", "şema",
 "Can, Mustafa Kemal'in ailesiyle ilgili yukarıdaki notları almıştır.\n\n<b>Can'ın notlarındaki bilgi hatası hangi numaralı cümlededir?</b>",
 ["1", "2", "3", "4"], "D", "Mustafa Kemal'in kardeşlerinden yalnızca Makbule yetişkinlik yaşına ulaşabilmiştir.", "4 yanlış: kardeşlerinin çoğu küçük yaşta öldü.", "Cevap D.",
 {"A": "Doğru bilgi.", "B": "Doğru bilgi.", "C": "Doğru bilgi."},
 beceri="hata bulma", mantik="K10", gorsel="gorseller/9.svg", cizim=ciz("numaralı not kartı", "1–4 aile bilgileri.")))

# 10 K7 kartlar V14 · orta
s = V.V14(); I.doldur(s, ["Babasını kaybetti.", "Şemsi Efendi Mektebine başladı.", "Mülkiye Rüştiyesine girdi.", "Ailesiyle Rapla'daki çiftliğe taşındı."], fs=46)
cw, chh = (1600 - 180) / 2, (900 - 150) / 2
for i, r in enumerate(["I", "II", "III", "IV"]):
    rr, c = divmod(i, 2); s.ekle(I.yazi(60 + c * (cw + 60) + 26, 50 + rr * (chh + 50) + chh / 2 - 40, 88, 80, r, 44, kalin=True))
S.append(Q(10, "görselli", "orta", "şema",
 "Yukarıdaki kartlarda Mustafa Kemal'in çocukluk yıllarına ait bazı olaylar karışık olarak verilmiştir.\n\n<b>Bu olayların oluş sırası aşağıdakilerden hangisidir?</b>",
 ["II - I - IV - III", "I - II - IV - III", "II - IV - I - III", "II - I - III - IV"],
 "A", "Şemsi Efendi Mektebi → babasının ölümü → Rapla → Selanik'e dönüş ve Mülkiye Rüştiyesi.", "Rapla'dan sonra Selanik'e dönüp Mülkiye Rüştiyesine girdi.", "Cevap A.",
 {"B": "Okula başlama babasının ölümünden öncedir.", "C": "Rapla'ya taşınma babasının ölümünden sonradır.", "D": "Mülkiye Rüştiyesi Rapla döneminden sonradır."},
 beceri="kronoloji", mantik="K7", gorsel=kay(s, 10), cizim=ciz("olay kartları", "Dört renkli kart, numaralar I–IV.", "Claude (vektorkit)")))

# 11 K4 olumsuz uzun şıklı · zor
S.append(Q(11, "uzun şıklı", "zor", "metin",
 "Şemsi Efendi Mektebi, Selanik'te yeni usulle eğitim veren bir okuldu. Bu okulda öğrenciler sıralarda oturur, kara tahta, harita ve yerküre gibi araçlarla ders işlenirdi. "
 "Harfler heceleme yöntemiyle öğretilir, derslerin arasında öğrencilere oyun ve beden hareketleri için zaman ayrılırdı.\n\n"
 "<b>Bu bilgilere göre Şemsi Efendi Mektebi ile ilgili aşağıdakilerden hangisi söylenemez?</b>",
 ["Derslerde öğrencilerin konuları somut araçlarla görerek öğrenmesine önem verildiği",
  "Okuma öğretiminde eski usulden farklı olarak heceleme yönteminin kullanıldığı",
  "Öğrencilerin bedensel gelişimine ve dinlenmesine de önem verilen bir program uygulandığı",
  "Öğretimin yere serilmiş minderlerde oturularak ezber yöntemiyle yapıldığı geleneksel bir okul olduğu"],
 "D", "Şemsi Efendi Mektebi çağdaş araç ve yöntemler kullanan yeni usul bir okuldu.", "Minder ve ezber mahalle mektebinin özelliğidir.", "Cevap D.",
 {"A": "Harita, yerküre, tahta → söylenebilir.", "B": "Heceleme → söylenebilir.", "C": "Oyun ve beden hareketleri → söylenebilir."},
 beceri="çıkarım", mantik="K4", kok_tipi="olumsuz", baglam=True))

# 12 H1 kanıt · orta (uzun şıklı)
S.append(Q(12, "uzun şıklı", "zor", "metin",
 "Öğretmen, “Mustafa Kemal, öğrencilik yıllarında arkadaşlarına yol gösteren, sorumluluk alan bir öğrenciydi.” yargısını tahtaya yazmış ve öğrencilerden bu yargıyı destekleyen bir kanıt bulmalarını istemiştir.\n\n"
 "<b>Aşağıdakilerden hangisi bu yargıyı destekleyen bir kanıt olarak kullanılabilir?</b>",
 ["Askerî Rüştiyede matematik öğretmeninin yardımcılığını üstlenerek sınıf arkadaşlarına derslerinde yardım etmesi",
  "1881 yılında Selanik'te, Koca Kasım Paşa Mahallesi'ndeki üç katlı bir evde dünyaya gelmiş olması",
  "Babası Ali Rıza Efendi'nin bir dönem gümrük memurluğu yaptıktan sonra kereste ticaretine başlaması",
  "Annesi Zübeyde Hanım'ın onun ilahilerle mahalle mektebine başlamasını istemiş olması"],
 "A", "Öğretmen yardımcılığı ve arkadaşlarına yardım, sorumluluk alma ve yol göstermeyi gösterir.", "B, C, D Mustafa Kemal'in kendi davranışı değildir.", "Cevap A.",
 {"B": "Doğum bilgisi; davranış değil.", "C": "Babasıyla ilgili.", "D": "Annesiyle ilgili."},
 beceri="kanıt seçme", mantik="H1"))

# 13 K2 okuma masası V09 (2. kullanım) · kolay
s = V.V09()
S.append(Q(13, "görselli", "kolay", "resim",
 "Yukarıdaki görselde bir okuma masası canlandırılmıştır. Mustafa Kemal'in öğrencilik yıllarında başlayan okuma alışkanlığı hayatı boyunca sürdü. Ölümünden sonra kütüphanesinde binlerce kitap bulundu; "
 "bu kitapların birçoğunda onun aldığı notlar ve altını çizdiği satırlar vardı.\n\n<b>Bu bilgiler Mustafa Kemal'in hangi özelliğini en açık biçimde gösterir?</b>",
 ["Kendini sürekli geliştirmeye önem vermesi", "Ticarete ilgi duyması", "Yalnızca askerî konularla ilgilenmesi", "Kitap toplamayı süs için yapması"],
 "A", "Mustafa Kemal hayatı boyunca okuyarak kendini geliştirmiştir.", "Binlerce kitap + notlar → sürekli öğrenme.", "Cevap A.",
 {"B": "İlgisiz.", "C": "Metinle desteklenmez.", "D": "Notlar ve çizilmiş satırlar bununla çelişir."},
 beceri="çıkarım", mantik="K2", gorsel=kay(s, 13), cizim=ciz("sahne", "Masada kitap yığını, açık kitap, gazete, kalem; arkada kitaplık.", "Claude (vektorkit karma)")))

# 14 K2 olumsuz · kolay
S.append(Q(14, "bağlam", "kolay", "metin",
 "Mustafa Kemal çocukluk ve ilk gençlik yıllarını doğduğu şehir olan Selanik'te geçirdi ve öğrenimine bu şehirde başladı.\n\n"
 "<b>Aşağıdakilerden hangisi Mustafa Kemal'in Selanik'te okuduğu okullardan biri değildir?</b>",
 ["Mahalle mektebi", "Şemsi Efendi Mektebi", "Mülkiye Rüştiyesi", "Harbiye"],
 "D", "Harbiye İstanbul'dadır.", "Selanik: mahalle mektebi, Şemsi Efendi, Mülkiye Rüştiyesi, Askerî Rüştiye.", "Cevap D.",
 {"A": "Selanik'te okudu.", "B": "Selanik'te okudu.", "C": "Selanik'te okudu."},
 beceri="bilgi", mantik="K2", kok_tipi="olumsuz", baglam=True))

for n, hd in [(1, "B"), (2, "C"), (3, "D"), (4, "B"), (12, "B")]: tasi(S[n - 1], hd)
set_yaz(KL, "İTA.8.1.2", "Mustafa Kemal'in Çocukluk ve Öğrenim Hayatı", 6, S, eski=True)
