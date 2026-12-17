import sys, os; sys.path.insert(0, "/home/claude/fw/standart/araclar"); sys.path.insert(0, "/mnt/project-files/gorseller/inkilap/8")
from hv import *
import gkit as G
import ink_ortak as I
import importlib.util
spec = importlib.util.spec_from_file_location("v812", "/mnt/project-files/gorseller/inkilap/8/ITA.8.1.2/sahneler.py"); V = importlib.util.module_from_spec(spec); spec.loader.exec_module(V)
KL = "ITA812/T07"; g = KOK / KL / "gorseller"; g.mkdir(parents=True, exist_ok=True)
os.environ["VK_SVG"] = "0"
def kay(s, n): s.kaydet(str(g / str(n)), png_genislik=1600); return f"gorseller/{n}.png"
S = []

# 1 K2 19 Mayıs · kolay
S.append(Q(1, "bağlam", "kolay", "metin",
 "Mustafa Kemal'in 1881 yılında Selanik'te doğduğu bilinmektedir; ancak hangi gün doğduğu kesin olarak kayıtlara geçmemiştir. "
 "Yıllar sonra bir gazeteci ona doğum gününü sorduğunda Mustafa Kemal, Millî Mücadele'yi başlatmak için Samsun'a çıktığı günü işaret ederek doğum gününün 19 Mayıs 1919 olduğunu söylemiştir.\n\n"
 "<b>Mustafa Kemal'in bu cevabı onun hangi özelliğini en açık biçimde yansıtır?</b>",
 ["Kendini milletinin bağımsızlık mücadelesiyle bütünleştirmesi", "Tarihleri hatırlamakta zorlanması", "Doğum gününü kutlamayı sevmemesi", "Gazetecilerle konuşmaktan kaçınması"],
 "A", "Mustafa Kemal kendi hayatını milletinin bağımsızlık mücadelesiyle özdeşleştirmiştir.", "Doğum günü = Millî Mücadele'nin başladığı gün.", "Cevap A.",
 {"B": "Bilinçli bir seçimdir; unutkanlık değildir.", "C": "Metinde yok.", "D": "Soruyu cevaplamıştır."},
 beceri="çıkarım", mantik="K2", baglam=True))

# 2 H1 olgu · kolay (numaralı)
b, hh = G.numarali("Mustafa Kemal'in öğrenim hayatı", ["Askerî okullarda aldığı eğitim, onu döneminin en iyi yetişmiş subaylarından biri yaptı.",
                   "1899 yılında İstanbul'daki Harbiye'ye girdi.", "Manastır yılları, hayatının en mutlu dönemiydi.", "Selanik'te geçen çocukluğu, onu en çok etkileyen dönemdir."])
G.save(g / "2.svg", b, hh)
S.append(Q(2, "görselli", "kolay", "şema",
 "Yukarıda Mustafa Kemal'in öğrenim hayatıyla ilgili numaralandırılmış dört ifade verilmiştir.\n\n<b>Bu ifadelerden hangisi kişisel yorum içermeyen, belgelerle kanıtlanabilir bir bilgidir?</b>",
 ["1", "2", "3", "4"], "B", "Tarih ve yer bildiren ifadeler belgeyle doğrulanabilir; değerlendirme içeren ifadeler yorumdur.", "2: tarih ve yer → olgu.", "Cevap B.",
 {"A": "“En iyi yetişmiş” → yorum.", "C": "“En mutlu” → yorum.", "D": "“En çok etkileyen” → yorum."},
 beceri="bilgi-yorum ayırt etme", mantik="H1", gorsel="gorseller/2.svg", cizim=ciz("numaralı ifade kartı", "1–4 ifade.")))

# 3 K1 öncüllü liman V11 (2. kullanım) · orta
s = V.V11()
S.append(Q(3, "öncüllü", "orta", "resim",
 "Yukarıdaki görselde Mustafa Kemal'in çocukluğunda Selanik limanı canlandırılmıştır. Rıhtımda esnaf ve tüccarlar, denizde ise yelkenli ve buharlı gemiler görülmektedir.\n\n"
 "Görsel ve bilgileriniz birlikte değerlendirildiğinde Selanik ile ilgili,\nI. Ticaretin canlı olduğu bir şehir olduğu,\nII. Deniz yoluyla başka ülkelere bağlandığı,\nIII. Osmanlı Devleti'nin başkenti olduğu\n\n<b>yargılarından hangilerine ulaşılabilir?</b>",
 ["Yalnız I", "Yalnız III", "I ve II", "II ve III"],
 "C", "Selanik önemli bir liman ve ticaret şehriydi; başkent İstanbul'du.", "Liman, tüccar, gemiler → I ve II. III yanlış.", "Cevap C.",
 {"A": "II de ulaşılabilir.", "B": "III yanlış: başkent İstanbul'dur.", "D": "III yanlış."},
 beceri="görsel yorumlama", mantik="K1", kok_tipi="öncüllü", gorsel=kay(s, 3), cizim=ciz("sahne", "Liman: kıyıda ahşap evler ve cami, denizde yelkenli ile buharlı gemi, rıhtımda esnaf ve kağnı.", "Claude (vektorkit karma)")))

# 4 S1 pasta · kolay
import matplotlib; matplotlib.use("Agg"); import matplotlib.pyplot as plt
fig, ax = plt.subplots(figsize=(6.6, 3.6), dpi=250)
w, _ = ax.pie([6, 12], colors=["#f8e3c4", "#c9dcef"], startangle=90, wedgeprops=dict(edgecolor="#333"))
ax.legend(w, ["Sivil okullarda geçen yıllar (yaklaşık 6 yıl)", "Askerî okullarda geçen yıllar (12 yıl)"], loc="center left", bbox_to_anchor=(1, 0.5), frameon=False)
ax.set_aspect("equal"); fig.savefig(g / "4.png", bbox_inches="tight"); plt.close(fig)
S.append(Q(4, "grafikli", "kolay", "grafik",
 "Yukarıdaki grafikte Mustafa Kemal'in öğrenim hayatının sivil ve askerî okullarda geçen bölümleri yaklaşık olarak gösterilmiştir.\n\n<b>Grafiğe göre aşağıdakilerden hangisi söylenebilir?</b>",
 ["Öğrenim hayatının büyük bölümünü askerî okullarda geçirmiştir.", "Sivil okullarda askerî okullardan daha uzun süre okumuştur.",
  "Sivil ve askerî okullarda eşit süre okumuştur.", "Hiç sivil okulda okumamıştır."],
 "A", "Mustafa Kemal 1893-1905 arasında askerî okullarda okumuştur.", "12 > 6.", "Cevap A.",
 {"B": "Ters okuma.", "C": "Dilimler eşit değil.", "D": "Sivil okul dilimi vardır."},
 beceri="grafik okuma", mantik="S1", gorsel="gorseller/4.png", cizim=ciz("daire grafiği", "Sivil ~6, askerî 12 yıl.", "matplotlib")))

# 5 K13 kartlar · orta
b, hh = G.kartlar([("Elif", "Babası çağdaş eğitime önem verdiği için onu yeni usul bir okula gönderdi.", 1),
                   ("Can", "Annesi onun asker olmasını çok istediği için onu askerî okula yazdırdı.", 0),
                   ("Defne", "Babasını erken kaybetmesi onu küçük yaşta sorumluluk almaya yöneltti.", 3)])
G.save(g / "5.svg", b, hh)
S.append(Q(5, "görselli", "orta", "şema",
 "Elif, Can ve Defne, ailesinin Mustafa Kemal'in hayatına etkisiyle ilgili yukarıdaki yorumları yapmıştır.\n\n<b>Hangi öğrencilerin yorumu doğrudur?</b>",
 ["Yalnız Elif", "Elif ve Can", "Elif ve Defne", "Can ve Defne"],
 "C", "Babası onu Şemsi Efendi Mektebine göndermiş; annesi askerlik mesleğini istememiştir; babasının ölümü ona erken sorumluluk yüklemiştir.", "Can yanlış: askerî okula annesinden habersiz girmiştir.", "Cevap C.",
 {"A": "Defne'nin yorumu da doğrudur.", "B": "Can'ın yorumu yanlıştır.", "D": "Can'ın yorumu yanlıştır."},
 beceri="görüş değerlendirme", mantik="K13", gorsel="gorseller/5.svg", cizim=ciz("öğrenci kartları", "Üç öğrenci yorumu.")))

# 6 K5 çok sütunlu · orta
S.append(Q(6, "bağlam", "orta", "metin",
 "Mustafa Kemal'in okuduğu okullarda yaşadığı bazı gelişmeler onun kişiliğinin oluşmasında etkili olmuştur.\n\n<b>Aşağıdaki okul ve gelişme eşleştirmelerinden hangisi doğrudur?</b>",
 ["Askerî Rüştiye — “Kemal” adını alması", "Şemsi Efendi Mektebi — Ömer Naci ile tanışması", "Harbiye — Osmanlı-Yunan Savaşı'na gönüllü olmak istemesi", "Askerî İdadi — Kurmay yüzbaşı olması"],
 "A", "Kemal adını Selanik Askerî Rüştiyesinde matematik öğretmeninden almıştır.", "Diğer eşleştirmelerde okul yanlıştır.", "Cevap A.",
 {"B": "Ömer Naci → Manastır Askerî İdadisi.", "C": "1897'de Askerî İdadideydi.", "D": "Kurmay yüzbaşılık → Harp Akademisi."},
 beceri="eşleştirme", mantik="K5", baglam=True))

# 7 K8 kavram · orta
b, hh = G.kavram("?", ["Annesinden habersiz askerî okul sınavına girip kazanması", "Okul dersleri yetmeyince Fransızca için ayrıca ders alması",
                        "Rapla'dan döndükten sonra yarıda kalan öğrenimini sürdürmesi"], merkez_q=True)
G.save(g / "7.svg", b, hh)
S.append(Q(7, "görselli", "orta", "şema",
 "Yukarıdaki kavram haritasında Mustafa Kemal'in öğrencilik yıllarındaki bazı davranışları verilmiş, bu davranışların ortak olarak gösterdiği kişilik özelliği “?” ile boş bırakılmıştır.\n\n"
 "<b>“?” yerine aşağıdakilerden hangisi yazılmalıdır?</b>",
 ["Azim ve kararlılık", "Sanatseverlik", "Tutumluluk", "Alçak gönüllülük"],
 "A", "Mustafa Kemal hedeflerine ulaşmak için engellere rağmen çaba gösteren, kararlı bir kişiydi.", "Engel → yılmadan devam etme.", "Cevap A.",
 {"B": "Davranışlarla ilgisi yok.", "C": "İlgisiz.", "D": "İlgisiz."},
 beceri="kavram ilişkilendirme", mantik="K8", gorsel="gorseller/7.svg", cizim=ciz("kavram haritası", "Merkez '?', üç dal.")))

# 8 K12 ağaç · kolay
b, hh = G.agac(["Mustafa Kemal, Harbiye'ye 1899 yılında girmiştir.", "Mustafa Kemal, Askerî İdadide okurken Fransızca öğrenmeye çalışmıştır.",
                "Mustafa Kemal, Mülkiye Rüştiyesinden kurmay yüzbaşı olarak mezun olmuştur."])
G.save(g / "8.svg", b, hh)
S.append(Q(8, "görselli", "kolay", "şema",
 "Yukarıdaki etkinlikte her ifade doğru (D) ya da yanlış (Y) olarak değerlendirilip oklar izlenerek bir çıkışa ulaşılmaktadır.\n\n<b>Bütün ifadeleri doğru değerlendiren bir öğrenci hangi çıkışa ulaşır?</b>",
 ["1", "2", "3", "4"], "B", "Harbiye 1899, Fransızca İdadi yıllarında; kurmay yüzbaşılık Harp Akademisi mezuniyetidir.", "D → D → Y.", "Cevap B (2. çıkış).",
 {"A": "Y3 doğru sanılmış.", "C": "Y2 yanlış, Y3 doğru sanılmış.", "D": "Y2 yanlış sanılmış."},
 beceri="bilgi değerlendirme", mantik="K12", gorsel="gorseller/8.svg", cizim=ciz("D/Y ağacı", "Üç yargı, sekiz çıkış.")))

# 9 Tip3d tablo · zor
b, hh = G.tablo_svg(["Satır", "Yıl", "Gelişme"], [["1", "1881", "Selanik'te doğdu."], ["2", "1893", "Selanik Askerî Rüştiyesine girdi."],
                    ["3", "1896", "İstanbul'daki Harbiye'ye girdi."], ["4", "1905", "Kurmay yüzbaşı oldu."]], colw=[60, 70, 258], title="Zeynep'in kronoloji tablosu")
G.save(g / "9.svg", b, hh)
S.append(Q(9, "görselli", "zor", "tablo",
 "Zeynep, Mustafa Kemal'in hayatıyla ilgili yukarıdaki kronoloji tablosunu hazırlamış; ancak tablonun bir satırında hata yapmıştır.\n\n"
 "<b>Hatalı satır ve bu satırın doğru hâli aşağıdakilerin hangisinde birlikte verilmiştir?</b>",
 ["3. satır — 1896: Manastır Askerî İdadisine girdi.", "2. satır — 1893: Manastır Askerî İdadisine girdi.", "4. satır — 1905: Teğmen rütbesini aldı.", "1. satır — 1881: Manastır'da doğdu."],
 "A", "Mustafa Kemal 1896'da Manastır Askerî İdadisine, 1899'da Harbiye'ye girmiştir.", "3. satır hatalı.", "Cevap A.",
 {"B": "2. satır doğrudur.", "C": "4. satır doğrudur; teğmenlik 1902'dir.", "D": "1. satır doğrudur."},
 beceri="hata bulma", mantik="Tip3d", gorsel="gorseller/9.svg", cizim=ciz("tablo", "Dört satırlık kronoloji tablosu.")))

# 10 Tip3c V02 harita · orta
s = V.V02()
S.append(Q(10, "görselli", "orta", "resim",
 "Yukarıdaki haritada Mustafa Kemal'in öğrenim hayatı boyunca yaptığı yolculuklar çizgilerle gösterilmiştir. Mustafa Kemal, 1896 yılında Selanik Askerî Rüştiyesini bitirdiğinde Selanik'te askerî idadi bulunmuyordu.\n\n"
 "<b>Buna göre Mustafa Kemal'in Selanik'ten Manastır'a gitmesinin temel nedeni aşağıdakilerden hangisidir?</b>",
 ["Askerî öğrenimini bir üst basamakta, Askerî İdadide sürdürmek istemesi", "Ailesinin Manastır'da ticaret yapmaya başlaması", "Osmanlı-Yunan Savaşı'na katılmak istemesi", "Harp Akademisine girmek istemesi"],
 "A", "Askerî öğrenimin rüştiyeden sonraki basamağı idadidir; Selanik'te olmadığı için Manastır'a gitmiştir.", "Rüştiye bitti → idadi yok → Manastır.", "Cevap A.",
 {"B": "Metinde yok.", "C": "Savaş 1897'dedir, gidiş nedeni değildir.", "D": "Harp Akademisi İstanbul'dadır."},
 beceri="neden-sonuç", mantik="Tip3c", gorsel=kay(s, 10), cizim=ciz("harita", "Balkanlar kara haritası; ortadaki halkadan batıya ve doğuya iki çizgi, üç boş halka (yer adı yazılı değil).", "Claude (vektorkit harita)")))

# 11 K4 olumsuz uzun şıklı · zor
S.append(Q(11, "uzun şıklı", "zor", "metin",
 "Mustafa Kemal'in çocukluk ve öğrenim hayatı incelendiğinde ailesinin, öğretmenlerinin, arkadaşlarının ve yaşadığı şehirlerin onun kişiliğinin oluşmasında önemli rol oynadığı görülür.\n\n"
 "<b>Aşağıdakilerden hangisi Mustafa Kemal'in çocukluk ve öğrenim hayatından çıkarılabilecek sonuçlardan biri değildir?</b>",
 ["Yeni usul bir okulda eğitime başlaması, onun çağdaş eğitim yöntemleriyle erken yaşta tanışmasını sağlamıştır.",
  "Farklı şehirlerde öğrenim görmesi, onun farklı çevreleri ve toplulukları tanımasına imkân vermiştir.",
  "Askerî okullarda okuması, onun disiplinli ve planlı çalışma alışkanlığı kazanmasına katkı sağlamıştır.",
  "Öğrenim hayatı boyunca hep aynı şehirde kalması, onun yalnızca tek bir kültürü tanımasına yol açmıştır."],
 "D", "Mustafa Kemal Selanik, Manastır ve İstanbul'da okumuştur.", "D'deki 'hep aynı şehir' yanlıştır.", "Cevap D.",
 {"A": "Şemsi Efendi Mektebi → çıkarılabilir.", "B": "Üç şehir → çıkarılabilir.", "C": "Askerî okullar → çıkarılabilir."},
 beceri="çıkarım", mantik="K4", kok_tipi="olumsuz"))

# 12 Tip3k analoji · zor
S.append(Q(12, "uzun şıklı", "zor", "metin",
 "Mustafa Kemal, Manastır Askerî İdadisinde şiire meraklı arkadaşı Ömer Naci ile tanıştıktan sonra şiir okumaya, edebiyatla ilgilenmeye ve güzel konuşma çalışmaları yapmaya başladı.\n\n"
 "<b>Aşağıdaki durumlardan hangisi Mustafa Kemal'in bu deneyimine en çok benzemektedir?</b>",
 ["Can'ın, okulda tanıştığı ve şiir yazan bir arkadaşı sayesinde edebiyat kulübüne katılıp düzenli olarak kitap okumaya başlaması",
  "Elif'in, ailesinin isteğiyle hafta sonları piyano kursuna gitmesi ve kursu bitirince piyano çalmayı tamamen bırakması",
  "Emre'nin, yaz tatilinde dedesinin köyüne gidip orada hayvanlara bakmayı ve bahçe işlerini öğrenmesi",
  "Defne'nin, sınıf başkanlığı seçiminde arkadaşlarının oylarıyla seçilerek sınıfı temsil etme görevini üstlenmesi"],
 "A", "Arkadaş çevresi yeni ilgi alanlarının gelişmesinde etkilidir.", "Arkadaş etkisi + edebiyat ilgisi = Can.", "Cevap A.",
 {"B": "Aile isteği; kalıcı ilgi yok.", "C": "Arkadaş etkisi değil, çevre/aile.", "D": "Liderlik; arkadaş etkisiyle yeni ilgi alanı değil."},
 beceri="benzerlik kurma", mantik="Tip3k"))

# 13 K2 matematik dersi V10 (2. kullanım) · kolay
s = V.V10()
S.append(Q(13, "görselli", "kolay", "resim",
 "Yukarıdaki görselde bir matematik dersi canlandırılmıştır. Mustafa Kemal, Askerî Rüştiyedeki matematik derslerinde gösterdiği başarı sayesinde öğretmeninin takdirini kazandı; "
 "öğretmeni zaman zaman ona sınıfta görev verdi ve adına “Kemal” adını ekledi.\n\n<b>Öğretmeninin bu tutumunun Mustafa Kemal'e en önemli katkısı aşağıdakilerden hangisi olmuştur?</b>",
 ["Kendine olan güveninin artması", "Ticarete ilgi duymaya başlaması", "Askerî okuldan ayrılmaya karar vermesi", "Matematik dersinden uzaklaşması"],
 "A", "Öğretmenin takdiri ve verdiği görevler öğrencinin özgüvenini artırır.", "Takdir + görev → özgüven.", "Cevap A.",
 {"B": "İlgisiz.", "C": "Askerî okulda devam etti.", "D": "Tam tersi."},
 beceri="çıkarım", mantik="K2", gorsel=kay(s, 13), cizim=ciz("sahne", "Sınıfta kara tahtada geometrik şekiller, tahtayı gösteren öğretmen, boş sıralar, duvar saati.", "Claude (vektorkit karma)")))

# 14 K9 sayım · zor
b, hh = G.numarali("İfadeler", ["Mustafa Kemal'in ilk öğrenimine başladığı okul mahalle mektebidir.", "Mustafa Kemal, Mülkiye Rüştiyesinden mezun olmuştur.",
                   "Mustafa Kemal, Askerî İdadiyi Manastır'da okumuştur.", "Mustafa Kemal, Harbiye'den kurmay yüzbaşı olarak mezun olmuştur.",
                   "Mustafa Kemal'in yetişkinlik yaşına ulaşan tek kardeşi Makbule'dir."])
G.save(g / "14.svg", b, hh)
S.append(Q(14, "görselli", "zor", "şema",
 "Yukarıda Mustafa Kemal'in çocukluk ve öğrenim hayatıyla ilgili numaralandırılmış beş ifade verilmiştir.\n\n<b>Bu ifadelerden kaç tanesi doğrudur?</b>",
 ["2", "3", "4", "5"], "B", "1, 3 ve 5 doğrudur; Mülkiye Rüştiyesinden ayrılmıştır, Harbiye'den teğmen olarak mezun olmuştur.", "Doğru: 1, 3, 5.", "Cevap B (3).",
 {"A": "Bir doğru ifade eksik sayılmış.", "C": "Bir yanlış ifade doğru sanılmış.", "D": "Bütün ifadeler doğru sanılmış."},
 beceri="bilgi değerlendirme", mantik="K9", gorsel="gorseller/14.svg", cizim=ciz("numaralı ifade kartı", "1–5 ifade.")))

for n, hd in [(1, "C"), (5, "D"), (6, "B"), (9, "D"), (10, "C"), (11, "A"), (12, "D")]: tasi(S[n - 1], hd)
set_yaz(KL, "İTA.8.1.2", "Mustafa Kemal'in Çocukluk ve Öğrenim Hayatı", 7, S, eski=True)
