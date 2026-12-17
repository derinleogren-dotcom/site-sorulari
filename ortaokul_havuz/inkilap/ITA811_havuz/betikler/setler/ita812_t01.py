import sys, importlib.util; sys.path.insert(0, "/home/claude/fw/standart/araclar"); sys.path.insert(0, "/mnt/project-files/gorseller/inkilap/8")
from hv import *
import gkit as G
import ink_ortak as I
spec = importlib.util.spec_from_file_location("v812", "/mnt/project-files/gorseller/inkilap/8/ITA.8.1.2/sahneler.py"); V = importlib.util.module_from_spec(spec); spec.loader.exec_module(V)
KL = "ITA812/T01"; g = KOK / KL / "gorseller"; g.mkdir(parents=True, exist_ok=True)
def kay(s, n):
    import os; os.environ["VK_SVG"] = "0"; s.kaydet(str(g / str(n)), png_genislik=1600); return f"gorseller/{n}.png"
S = []

# 1 K3 harita · kolay
h = I.Harita((19.0, 38.6, 30.5, 43.6), 1600).kara(); SE = I.SEHIR
h.ok([SE["Selanik"], (22.1, 41.0), (21.62, 41.04)], renk="#D9574F"); h.ok([SE["Selanik"], (24.5, 40.75), (26.6, 40.9), (28.6, 41.0)], renk="#D9574F")
for k, r in (("Selanik", "I"), ("Manastır", "II"), ("İstanbul", "III")): x, y = h.xy(*SE[k]); h.ham(I.halka_yazi(x, y, r))
S.append(Q(1, "görselli", "kolay", "resim",
 "Mustafa Kemal, öğrenim hayatı boyunca farklı şehirlerde okudu. Yukarıdaki haritada onun öğrenim gördüğü üç şehir I, II ve III numaralarla, "
 "bu şehirler arasındaki yolculukları da oklarla gösterilmiştir.\n\n<b>Numaralı şehirlerde Mustafa Kemal'in okuduğu okullar aşağıdakilerin hangisinde doğru verilmiştir?</b>",
 ["I: Askerî Rüştiye — II: Askerî İdadi — III: Harbiye ve Harp Akademisi", "I: Harbiye — II: Askerî Rüştiye — III: Askerî İdadi",
  "I: Askerî İdadi — II: Harp Akademisi — III: Askerî Rüştiye", "I: Harp Akademisi — II: Harbiye — III: Askerî İdadi"],
 "A", "Mustafa Kemal Selanik'te Askerî Rüştiye'yi, Manastır'da Askerî İdadi'yi, İstanbul'da Harbiye ve Harp Akademisi'ni bitirmiştir.",
 "I Selanik, II Manastır, III İstanbul.", "Cevap A.",
 {"B": "Karıştırılan bilgi: Harbiye İstanbul'dadır.", "C": "Karıştırılan bilgi: Selanik'te rüştiye okunmuştur.", "D": "Karıştırılan bilgi: Harp Akademisi İstanbul'dadır."},
 beceri="harita okuma", mantik="K3", gorsel=kay(h.sahne(0), 1), cizim=ciz("harita", "Balkanlar kara haritası; I, II, III numaralı üç şehir halkası ve oklar (şehir adı yazılı değil).", "Claude (vektorkit harita)")))

# 2 K7 sıralama · orta
b, hh = G.olay_kartlari(["Manastır Askerî İdadisine girdi.", "Selanik Askerî Rüştiyesinin sınavını kazandı.",
                         "Harp Akademisinden kurmay yüzbaşı olarak mezun oldu.", "Yeni usulle eğitim veren Şemsi Efendi Mektebine başladı."])
G.save(g / "2.svg", b, hh)
S.append(Q(2, "görselli", "orta", "şema",
 "Bir öğrenci, Mustafa Kemal'in öğrenim hayatıyla ilgili dört gelişmeyi kartlara yazmış, ancak kartları karışık sırayla dizmiştir.\n\n"
 "<b>Kartlardaki gelişmelerin yaşanış sırası aşağıdakilerin hangisinde doğru verilmiştir?</b>",
 ["II - IV - I - III", "IV - II - I - III", "IV - I - II - III", "II - I - IV - III"],
 "B", "Mustafa Kemal'in öğrenim sırası: Şemsi Efendi Mektebi, Askerî Rüştiye (1893), Askerî İdadi (1896), Harbiye ve Harp Akademisi (1905).",
 "IV (ilköğrenim) → II (1893) → I (1896) → III (1905).", "Cevap B.",
 {"A": "Sıralama hatası: İlköğrenim rüştiyeden önce gelir.", "C": "Sıralama hatası: İdadi rüştiyeden sonradır.", "D": "Sıralama hatası: Şemsi Efendi Mektebi ilk okuludur."},
 beceri="kronoloji", mantik="K7", gorsel="gorseller/2.svg", cizim=ciz("olay kartları", "I–IV numaralı dört olay kartı.")))

# 3 K2 karşılaştırma · kolay
s, k = I.iki_panel(1600, 900); V_ = V.V05()  # aynı çizimi tekrar kullan
V_.etiket_alanlari = []; V_.etiket_bandi(30 + 0, 30 + 760 + 15, 735, 80)
s = V.V05(); s.ekle(I.yazi(40, 808, 710, 80, "I", 44, kalin=True), I.yazi(30 + 735 + 70 + 10, 808, 710, 80, "II", 44, kalin=True))
S.append(Q(3, "görselli", "kolay", "resim",
 "Mustafa Kemal okul çağına geldiğinde annesi Zübeyde Hanım onun I numaralı görseldeki gibi eski usulle eğitim veren mahalle mektebine, "
 "babası Ali Rıza Efendi ise II numaralı görseldeki gibi sıraların ve kara tahtanın kullanıldığı yeni usul okula gitmesini istedi. "
 "Sonunda Mustafa Kemal, babasının istediği Şemsi Efendi Mektebinde okudu.\n\n<b>Bu bilgilere göre Ali Rıza Efendi ile ilgili aşağıdakilerden hangisi söylenebilir?</b>",
 ["Çağın gereklerine uygun, yeni yöntemlerle verilen eğitimi önemsemiştir.", "Oğlunun okula gitmesine karşı çıkmış, ticaretle uğraşmasını istemiştir.",
  "Oğlunun yalnız dinî bilgiler öğrenmesi gerektiğini düşünmüştür.", "Eşinin isteğini benimseyerek mahalle mektebini tercih etmiştir."],
 "A", "Ali Rıza Efendi, oğlunun yeni usulle eğitim veren okulda okumasını istemiştir.", "II numaralı okul yeni usul; baba bunu seçti.", "Cevap A.",
 {"B": "Metinde yok: Baba oğlunun okumasını istemiştir.", "C": "Ters bilgi: Bu annenin tercihine yakındır.", "D": "Ters bilgi: Mustafa Kemal Şemsi Efendi Mektebinde okumuştur."},
 beceri="karşılaştırma", mantik="K2", gorsel=kay(s, 3), cizim=ciz("karşılaştırma resmi", "I eski usul mektep (rahle, minder) – II yeni usul okul (tahta, sıra).", "Claude (vektorkit karma)")))

# 4 K13 görüş · orta
s = V.V06(); I.doldur(s, ["Selanik bir liman kenti olduğu için Mustafa Kemal farklı kültürlerden insanları tanıdı.",
                           "Selanik'te gazete ve kitaplar kolayca yayıldığı için Mustafa Kemal yeni fikirlerle erken tanıştı.",
                           "Selanik'te yalnızca Türkler yaşadığı için Mustafa Kemal başka milletleri hiç tanımadı."], fs=38)
for x, ad in ((267, "Ali"), (800, "Zeynep"), (1333, "Emre")): s.ekle(I.yazi(x - 150, 950, 300, 50, ad, 36, kalin=True))
S.append(Q(4, "bağlam", "orta", "resim",
 "Mustafa Kemal'in doğup büyüdüğü Selanik, 19. yüzyılın sonunda Osmanlı Devleti'nin önemli liman ve ticaret kentlerinden biriydi. Şehirde Türkler, Rumlar, "
 "Bulgarlar ve Yahudiler gibi farklı topluluklar birlikte yaşıyordu. Avrupa ile ticaret sayesinde gazeteler, kitaplar ve yeni fikirler şehre kolayca ulaşıyordu. "
 "Öğretmen, öğrencilerinden Selanik'in Mustafa Kemal'e etkisini yorumlamalarını istemiştir.\n\n<b>Buna göre hangi öğrencinin yorumu yanlıştır?</b>",
 ["Ali", "Zeynep", "Emre", "Ali ve Zeynep"],
 "C", "Selanik'in kozmopolit ve canlı yapısı, Mustafa Kemal'in farklı kültürleri ve yeni fikirleri tanımasını sağlamıştır.",
 "Metin: farklı topluluklar birlikte yaşıyordu → Emre'nin 'yalnızca Türkler' yorumu yanlış.", "Cevap C.",
 {"A": "Doğru yorum: Liman kenti, farklı kültürler.", "B": "Doğru yorum: Yeni fikirler şehre kolayca ulaşıyordu.", "D": "İki doğru yorum yanlış sayılmıştır."},
 beceri="görüş değerlendirme", mantik="K13", baglam=True, gorsel=kay(s, 4), cizim=ciz("konuşma balonları", "Ali, Zeynep, Emre ve balonlarda yorumlar.", "Claude (vektorkit karma)")))

# 5 S1 grafik · kolay
import matplotlib; matplotlib.use("Agg"); import matplotlib.pyplot as plt
fig, ax = plt.subplots(figsize=(6.4, 3.6), dpi=250)
ok_ = ["Askerî\nRüştiye", "Askerî\nİdadi", "Harbiye", "Harp\nAkademisi"]; yas = [12, 15, 18, 21]
ax.bar(ok_, yas, color=["#9b1d3a", "#2f6496", "#4d7d2a", "#b0640f"], edgecolor="#5e0f22", width=0.6)
ax.set_ylabel("Okula başladığı yaş (yaklaşık)"); ax.set_ylim(0, 24); ax.set_yticks(range(0, 25, 3)); ax.grid(axis="y", color="#ddd"); ax.set_axisbelow(True)
for sp in ("top", "right"): ax.spines[sp].set_visible(False)
fig.tight_layout(); fig.savefig(g / "5.svg"); plt.close(fig)
S.append(Q(5, "grafikli", "kolay", "grafik",
 "1881 yılında doğan Mustafa Kemal'in askerî okullara başladığı yaşlar yukarıdaki grafikte gösterilmiştir.\n\n"
 "<b>Grafiğe göre aşağıdakilerden hangisi söylenebilir?</b>",
 ["Askerî öğrenimine 12 yaşında başlamış, sonraki okullara üçer yıl arayla geçmiştir.", "Harbiye'ye Askerî Rüştiye'den hemen bir yıl sonra başlamıştır.",
  "Askerî İdadi'ye Harp Akademisi'nden sonra başlamıştır.", "Askerî okulların hepsine aynı yaşta başlamıştır."],
 "A", "Mustafa Kemal 1893'te Askerî Rüştiye'ye başlamış, öğrenimini 1905'te Harp Akademisi'nde tamamlamıştır.", "12, 15, 18, 21 → üçer yıl ara.", "Cevap A.",
 {"B": "Veri okuma: Aradaki fark 6 yıldır.", "C": "Veri okuma: İdadi 15, Akademi 21 yaşındadır.", "D": "Veri okuma: Yaşlar farklıdır."},
 beceri="grafik okuma", mantik="S1", gorsel="gorseller/5.svg", cizim=ciz("sütun grafiği", "Okula başlama yaşı: 12, 15, 18, 21.", "matplotlib")))

# 6 K1 çıkarım · kolay (metin)
S.append(Q(6, "bağlam", "kolay", "metin",
 "Mustafa Kemal küçükken mahallelerindeki bir binbaşının oğlunun askerî rüştiyenin üniformasıyla gezdiğini görür ve bu okulda okumak ister. "
 "Annesi oğlunun asker olmasını istemediği için buna karşı çıkar. Mustafa Kemal, annesine haber vermeden okulun giriş sınavına girer ve kazanır. "
 "Annesi de sonunda onun bu kararına razı olur.\n\n<b>Bu olay, Mustafa Kemal'in hangi kişilik özelliğini en açık biçimde yansıtır?</b>",
 ["Kendi geleceğiyle ilgili kararlı davranabilmesi", "Sanatın her dalıyla ilgilenmesi", "Yabancı dil öğrenmeye önem vermesi", "Matematik derslerinde başarılı olması"],
 "A", "Mustafa Kemal küçük yaşta kendi kararlarını verebilen, kararlı bir kişiliğe sahiptir.", "Annesine rağmen sınava girip kazanması → kararlılık.", "Cevap A.",
 {"B": "Metinde yok.", "C": "Başka olay: Fransızca öğrenmesi Manastır döneminidir.", "D": "Başka olay: 'Kemal' adı matematikteki başarısıyla ilgilidir."},
 beceri="çıkarım", mantik="K1", baglam=True))

# 7 K12 D/Y ağaç · zor
b, hh = G.agac(["Mustafa Kemal'in babası Ali Rıza Efendi, bir dönem kereste ticareti yapmıştır.",
                "Mustafa Kemal, Askerî Rüştiye'ye annesinin isteği ve teşvikiyle girmiştir.",
                "Mustafa Kemal'e 'Kemal' adını Askerî Rüştiye'deki matematik öğretmeni vermiştir."])
G.save(g / "7.svg", b, hh)
S.append(Q(7, "görselli", "zor", "şema",
 "Yukarıdaki etkinlikte her ifade doğru (D) ya da yanlış (Y) olarak değerlendirilip oklar izlenerek bir çıkışa ulaşılmaktadır.\n\n"
 "<b>Bütün ifadeleri doğru değerlendiren bir öğrenci hangi çıkışa ulaşır?</b>", ["1", "2", "3", "4"],
 "C", "Ali Rıza Efendi kereste ticareti yapmış; Mustafa Kemal Askerî Rüştiye'ye annesine rağmen girmiş; 'Kemal' adını matematik öğretmeni vermiştir.",
 "D → Y → D.", "Cevap C (3. çıkış).",
 {"A": "Y2 doğru sanılmış (D-D-D).", "B": "Y3 yanlış sanılmış (D-Y... değil, D-D-Y).", "D": "Y2 ve Y3 karıştırılmış (D-Y-Y)."},
 beceri="bilgi değerlendirme", mantik="K12", gorsel="gorseller/7.svg", cizim=ciz("D/Y ağacı", "Üç yargı, sekiz çıkış.")))

# 8 K8 kavram · orta
b, hh = G.kavram("?", ["Manastır'da Balkan milletlerinin Osmanlı'ya karşı çete faaliyetlerine tanık olması", "Namık Kemal'in vatan ve hürriyet konulu şiirlerini okuması",
                       "Okul arkadaşlarıyla devletin geleceğini kurtarmanın yollarını konuşması"], merkez_q=True)
G.save(g / "8.svg", b, hh)
S.append(Q(8, "görselli", "orta", "şema",
 "Yukarıdaki kavram haritasında Mustafa Kemal'in öğrencilik yıllarına ait üç durum verilmiş, bu durumların ortak olarak beslediği kişilik özelliği "
 "“?” ile gösterilmiştir.\n\n<b>Buna göre “?” yerine aşağıdakilerden hangisi yazılmalıdır?</b>",
 ["Vatanseverlik", "Sanatseverlik", "Tutumluluk", "Sabırlılık"],
 "A", "Öğrencilik yıllarında yaşadıkları Mustafa Kemal'in vatanseverliğini güçlendirmiştir.", "Çete faaliyetleri, vatan şiirleri, devleti kurtarma konuşmaları → vatanseverlik.", "Cevap A.",
 {"B": "Kısmen ilgili: Şiir okuma sanatla ilgili olsa da diğer iki durumu kapsamaz.", "C": "İlgisiz özellik.", "D": "İlgisiz özellik."},
 beceri="kavram ilişkilendirme", mantik="K8", gorsel="gorseller/8.svg", cizim=ciz("kavram haritası", "Merkez '?', üç dal.")))

# 9 K10 numaralı bilgi · orta (öncüllü)
b, hh = G.numarali("Mustafa Kemal'in hayatından", ["Askerî Rüştiye'yi bitirdi.", "Ömer Naci ile tanışıp edebiyata ilgi duydu.", "Babası Ali Rıza Efendi'yi kaybetti.", "Kurmay yüzbaşı rütbesiyle okulu bitirdi."])
G.save(g / "9.svg", b, hh)
S.append(Q(9, "öncüllü", "zor", "şema",
 "Yukarıda Mustafa Kemal'in çocukluk ve gençlik yıllarına ait bazı bilgiler numaralandırılarak verilmiştir.\n\n"
 "<b>Bu bilgilerden hangileri Selanik'te yaşanmıştır?</b>", ["1 ve 2", "1 ve 3", "2 ve 4", "3 ve 4"],
 "B", "Mustafa Kemal'in çocukluğu ve rüştiye yılları Selanik'te, idadi yılları Manastır'da, Harbiye ve Akademi yılları İstanbul'da geçmiştir.",
 "1 Selanik, 2 Manastır, 3 Selanik, 4 İstanbul.", "Cevap B.",
 {"A": "Karıştırılan şehir: Ömer Naci ile Manastır'da tanışmıştır.", "C": "Karıştırılan şehirler: 2 Manastır, 4 İstanbul.", "D": "Karıştırılan şehir: Harp Akademisi İstanbul'dadır."},
 beceri="bilgi sınıflandırma", mantik="K10", kok_tipi="öncüllü", gorsel="gorseller/9.svg", cizim=ciz("numaralı not kartı", "I–IV bilgiler.")))

# 10 K6 eşleştirme · orta (metin)
S.append(Q(10, "öncüllü", "orta", "metin",
 "Mustafa Kemal'in öğrencilik yıllarında etkilendiği bazı kişiler ve bu kişilerin ona etkileri aşağıda karışık olarak verilmiştir.\n\n"
 "Kişiler\nI. Mustafa Sabri Bey\nII. Ömer Naci\nIII. Mehmet Tevfik Bey\n\n"
 "Etkileri\na. Edebiyata ve güzel konuşmaya (hitabet) ilgi duymasını sağladı.\nb. Tarih dersleriyle onun tarihe ilgisini artırdı.\nc. Matematik derslerindeki başarısı nedeniyle ona “Kemal” adını verdi.\n\n"
 "<b>Kişiler ile etkilerinin doğru eşleştirilmesi aşağıdakilerin hangisinde verilmiştir?</b>",
 ["I-a, II-b, III-c", "I-b, II-c, III-a", "I-c, II-a, III-b", "I-c, II-b, III-a"],
 "C", "Mustafa Sabri Bey 'Kemal' adını vermiş; Ömer Naci edebiyat ve hitabet, Mehmet Tevfik Bey tarih ilgisini beslemiştir.", "I-c, II-a, III-b.", "Cevap C.",
 {"A": "Sıra eşleştirme hatası.", "B": "Karıştırılan kişiler.", "D": "Ömer Naci ile Mehmet Tevfik Bey karıştırılmış."},
 beceri="eşleştirme", mantik="K6"))

# 11 Tip3c varsayım · zor (uzun şıklı)
S.append(Q(11, "uzun şıklı", "zor", "metin",
 "Mustafa Kemal'in öğrenim gördüğü Manastır, Osmanlı Devleti'nin Balkanlar'daki sınır şehirlerinden biriydi. Burada Bulgar, Sırp ve Yunan çeteleri bağımsızlık "
 "için Osmanlı yönetimine karşı silahlı faaliyetler yürütüyordu. Askerî İdadi öğrencileri bu olayları yakından izliyor, devletin bu topraklarda nasıl tutunabileceğini tartışıyordu.\n\n"
 "<b>Mustafa Kemal idadi öğrenimini bu olayların yaşanmadığı, sakin bir şehirde görseydi aşağıdakilerden hangisi gerçekleşmiş olabilirdi?</b>",
 ["Balkan milletlerinin bağımsızlık mücadelelerinin Osmanlı Devleti için oluşturduğu tehlikeyi bu kadar erken ve yakından görme fırsatı bulamayabilirdi.",
  "Askerî okul yerine ticaretle uğraşmaya karar verip babasının kereste işini Selanik'te sürdürmek zorunda kalabilirdi.",
  "Fransızca öğrenemeyeceği için Avrupa'daki fikir akımlarını hiçbir zaman tanıyamaz ve hiçbir kitap okuyamazdı.",
  "Harbiye'ye girmesi yasaklanacağı için öğrenimini idadide bırakıp İstanbul'a hiç gidemeyebilirdi."],
 "A", "Manastır'daki çete faaliyetleri Mustafa Kemal'in vatanseverliğini ve devletin geleceğine dair duyarlılığını güçlendirmiştir.",
 "Değişen koşul: çete faaliyetlerine tanıklık. Etkilenen: tehlikeyi yakından görme.", "Cevap A.",
 {"B": "İlgisiz sonuç: Okulun yeri meslek seçimini belirlemez.", "C": "Aşırı genelleme: 'hiçbir zaman', 'hiçbir kitap'.", "D": "Dayanaksız: Harbiye'ye giriş şehirle ilgili değildir."},
 beceri="varsayım", mantik="Tip3c"))

# 12 H1 kaynak · orta
s = V.V19(); I.doldur(s, ["Babam öldükten sonra annemle birlikte Rapla'daki dayımın çiftliğine gittik. Orada tarlada çalıştım, ekinleri yiyen kargaları kovalamakla görevlendirildim. Bir süre sonra okulumdan uzak kaldığımı düşünen annem, beni Selanik'e, okula geri gönderdi."], fs=40)
S.append(Q(12, "görselli", "orta", "belge",
 "Yukarıdaki belgede Mustafa Kemal'in çocukluğuyla ilgili anlattıklarından derlenen bir bölüm verilmiştir.\n\n<b>Bu belgeye göre aşağıdakilerden hangisi söylenebilir?</b>",
 ["Mustafa Kemal'in annesi, oğlunun öğrenimini sürdürmesini önemsemiştir.", "Mustafa Kemal, çiftlik hayatını sevmediği için okula dönmek istemiştir.",
  "Mustafa Kemal, babasını kaybettikten sonra okula hiç dönmemiştir.", "Mustafa Kemal'in dayısı, onun askerî okula girmesini sağlamıştır."],
 "A", "Babasını kaybeden Mustafa Kemal bir süre çiftlikte yaşamış, annesi öğrenimini sürdürmesi için onu Selanik'e göndermiştir.",
 "'Okulumdan uzak kaldığımı düşünen annem beni okula geri gönderdi' → anne eğitimi önemsedi.", "Cevap A.",
 {"B": "Belgede yok: Çiftliği sevmediği söylenmez.", "C": "Ters bilgi: Okula geri gönderilmiştir.", "D": "Belgede yok."},
 beceri="kaynak yorumlama", mantik="H1", gorsel=kay(s, 12), cizim=ciz("belge", "Eski kâğıt üzerinde hatıra metni.", "Claude (vektorkit karma)")))

# 13 K5 eksik halka · kolay
b, hh = G.zaman([("1881", "Selanik'te doğdu."), ("1893", "Selanik Askerî Rüştiyesine girdi."), ("?", "?"), ("1899", "İstanbul'da Harbiye'ye girdi."), ("1905", "Harp Akademisinden kurmay yüzbaşı olarak mezun oldu.")])
G.save(g / "13.svg", b, hh)
S.append(Q(13, "görselli", "kolay", "şema",
 "Yukarıdaki zaman şeridinde Mustafa Kemal'in hayatından bazı gelişmeler verilmiş, bir gelişme “?” ile boş bırakılmıştır.\n\n"
 "<b>“?” ile gösterilen yere aşağıdakilerden hangisi yazılmalıdır?</b>",
 ["1896: Manastır Askerî İdadisine girdi.", "1888: Şemsi Efendi Mektebine başladı.", "1902: Harp Akademisine girdi.", "1907: Şam'daki görevine başladı."],
 "A", "Mustafa Kemal 1896'da Manastır Askerî İdadisine girmiştir.", "Boşluk 1893 ile 1899 arasında: 1896 Manastır.", "Cevap A.",
 {"B": "Kronoloji: 1893'ten önceye düşer.", "C": "Kronoloji: 1899'dan sonradır.", "D": "Kronoloji: 1905'ten sonradır."},
 beceri="kronoloji", mantik="K5", gorsel="gorseller/13.svg", cizim=ciz("zaman şeridi", "Beş duraklı dikey şerit, üçüncüsü '?'.")))

# 14 K4 çok yönlü · zor (uzun şıklı, olumsuz kök)
S.append(Q(14, "uzun şıklı", "zor", "metin",
 "Mustafa Kemal'in çocukluk ve öğrenim yıllarında yaşadığı bazı olaylar ile bu olayların kişiliğine yansımaları eşleştirilmek isteniyor.\n\n"
 "<b>Aşağıdaki eşleştirmelerden hangisi yanlıştır?</b>",
 ["Askerî Rüştiye'de matematik derslerinde gösterdiği başarı nedeniyle öğretmeninin ona “Kemal” adını vermesi — akılcı ve bilimsel düşünmeye yatkınlık",
  "Annesine rağmen askerî okulun sınavına girip kazanması — kendi geleceği hakkında kararlı davranabilme",
  "Manastır'da Fransızca öğrenmeye çalışması ve edebiyatla ilgilenmesi — farklı kültürlere ve sanata açık olma",
  "Babası öldükten sonra dayısının çiftliğinde tarlada çalışması — askerî disiplini ve rütbe sistemini ilk kez orada öğrenme"],
 "D", "Mustafa Kemal'in kişiliği; ailesinden, okullarından, öğretmen ve arkadaşlarından, yaşadığı şehirlerden etkilenerek şekillenmiştir.",
 "Çiftlik hayatı askerî disiplinle değil, çalışma ve sorumlulukla ilişkilidir.", "Cevap D.",
 {"A": "Doğru eşleştirme.", "B": "Doğru eşleştirme.", "C": "Doğru eşleştirme."},
 beceri="ilişkilendirme", mantik="K4", kok_tipi="olumsuz"))

for n, hd in [(3, "D"), (5, "B"), (6, "D"), (13, "D"), (11, "C"), (14, "B")]: tasi(S[n - 1], hd)
set_yaz(KL, "İTA.8.1.2", "Mustafa Kemal'in Çocukluk ve Öğrenim Hayatı", 1, S, eski=True)
