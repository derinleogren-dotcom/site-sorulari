import sys, os; sys.path.insert(0, "/home/claude/fw/standart/araclar"); sys.path.insert(0, "/mnt/project-files/gorseller/inkilap/8")
from hv import *
import gkit as G
import ink_ortak as I
import importlib.util
spec = importlib.util.spec_from_file_location("v812", "/mnt/project-files/gorseller/inkilap/8/ITA.8.1.2/sahneler.py"); V = importlib.util.module_from_spec(spec); spec.loader.exec_module(V)
KL = "ITA812/T08"; g = KOK / KL / "gorseller"; g.mkdir(parents=True, exist_ok=True)
os.environ["VK_SVG"] = "0"
def kay(s, n): s.kaydet(str(g / str(n)), png_genislik=1600); return f"gorseller/{n}.png"
S = []
import matplotlib; matplotlib.use("Agg"); import matplotlib.pyplot as plt

# 1 K3 harita öğrenim-ilk görev · orta
h = I.Harita((19.5, 31.5, 38.5, 43.5), 1600).kara()
for (lo, la), r in (((22.94, 40.64), "1"), ((21.33, 41.03), "2"), ((28.98, 41.01), "3"), ((36.29, 33.51), "4")):
    x, y = h.xy(lo, la); dx, dy = {"1": (70, 80), "2": (-60, -70)}.get(r, (0, 0))
    if dx or dy: h.ham(f'<line x1="{x:.1f}" y1="{y:.1f}" x2="{x+dx:.1f}" y2="{y+dy:.1f}" stroke="#7a1f3d" stroke-width="5"/><circle cx="{x:.1f}" cy="{y:.1f}" r="10" fill="#7a1f3d"/>')
    h.ham(I.halka_yazi(x + dx, y + dy, r, r=62, fs=58))
s = h.sahne(0)
S.append(Q(1, "görselli", "orta", "resim",
 "Yukarıdaki haritada bazı şehirler numaralarla gösterilmiştir. Mustafa Kemal 1902'de bir şehirdeki Harbiye'yi teğmen olarak bitirmiş, 1905'te Harp Akademisi'nden kurmay yüzbaşı olarak mezun olduktan sonra ise ilk görev yeri olan başka bir şehre atanmıştır.\n\n"
 "<b>Harbiye'nin bulunduğu şehir ile Mustafa Kemal'in ilk görev yeri haritada sırasıyla hangi numaralarla gösterilmiştir?</b>",
 ["3 – 4", "1 – 4", "4 – 3", "2 – 3"],
 "A", "Harbiye İstanbul'dadır (3); ilk görev yeri Şam'dır (4).", "İstanbul = 3, Şam = 4.", "Cevap 3 – 4.",
 {"B": "1 Selanik'tir.", "C": "Sıra ters verilmiştir.", "D": "2 Manastır'dır."},
 beceri="harita okuma", mantik="K3", gorsel=kay(s, 1), cizim=ciz("harita", "Balkanlar–Orta Doğu kara haritası; dört numaralı halka.", "Claude (vektorkit harita)")))

# 2 K2 Fransızca dersleri V09 · kolay
s = V.V09()
S.append(Q(2, "görselli", "kolay", "resim",
 "Mustafa Kemal, Manastır Askerî İdadisinde okurken yaz tatillerinde Selanik'e döner, Fransızcasını geliştirmek için özel dersler alırdı. Fransızca öğrenerek Avrupa'daki yazarların eserlerini kendi dillerinden okumaya başladı.\n\n"
 "<b>Bu bilgiler Mustafa Kemal'in hangi özelliğini en açık biçimde yansıtır?</b>",
 ["Kendini geliştirmeye önem verip zamanını verimli kullanması", "Askerî derslere ilgi duymaması",
  "Tatillerini yalnızca dinlenerek geçirmesi", "Yalnızca kendi dilindeki eserleri okuması"],
 "A", "Tatilde dil öğrenmek kendini geliştirme ve zamanı verimli kullanmadır.", "Tatil + özel ders → kendini geliştirme.", "Cevap: kendini geliştirmeye önem vermesi.",
 {"B": "Metinde yoktur.", "C": "Metnin tersidir.", "D": "Fransızca eserler okumuştur."},
 beceri="kişilik özelliği çıkarımı", mantik="K2", gorsel=kay(s, 2), cizim=ciz("sahne", "Okuma masası (V09).", "Claude (sahneler V09)")))

# 3 K13 kartlar Harp Akademisi · kolay
b, hh = G.kartlar([("Elif", "Mustafa Kemal, Harp Akademisi'ni 1905'te kurmay yüzbaşı olarak bitirmiştir.", 1),
                   ("Can", "Mustafa Kemal, Harp Akademisi'nden mezun olur olmaz Selanik'te öğretmen olmuştur.", 0),
                   ("Defne", "Mustafa Kemal, Harp Akademisi'nden sonra öğrenimini Avrupa'da bir üniversitede sürdürmüştür.", 3)])
G.save(g / "3.svg", b, hh)
S.append(Q(3, "görselli", "kolay", "şema",
 "Öğrenciler, Mustafa Kemal'in Harp Akademisi'nden mezuniyetiyle ilgili yukarıdaki bilgileri paylaşmıştır.\n\n<b>Hangi öğrencilerin paylaştığı bilgi doğrudur?</b>",
 ["Yalnız Elif", "Elif ve Can", "Elif ve Defne", "Can ve Defne"],
 "A", "1905'te kurmay yüzbaşı olmuş, ardından Şam'a atanmıştır; öğretmenlik yapmamış, Avrupa'da üniversiteye gitmemiştir.", "Elif ✓, Can ✗, Defne ✗.", "Cevap Yalnız Elif.",
 {"B": "Can yanlıştır.", "C": "Defne yanlıştır.", "D": "İkisi de yanlıştır."},
 beceri="görüş değerlendirme", mantik="K13", gorsel="gorseller/3.svg", cizim=ciz("öğrenci kartları", "Üç öğrenci bilgisi.")))

# 4 K1 öncüllü Harbiye okumaları · zor
S.append(Q(4, "öncüllü", "zor", "metin",
 "Mustafa Kemal, Harbiye'de okurken Namık Kemal'in vatan ve hürriyet konulu eserlerini arkadaşlarıyla birlikte gizlice okudu. Akşamları ülkenin içinde bulunduğu durumu arkadaşlarıyla tartıştı.\n\n"
 "<b>Bu bilgilere göre aşağıdaki yargılardan hangilerine ulaşılabilir?</b>\n\n"
 "I. Okuduğu eserler Mustafa Kemal'in fikir dünyasının gelişiminde etkili olmuştur.\n"
 "II. Dönemin yönetimi bu tür eserlerin okunmasına serbestçe izin vermiştir.\n"
 "III. Mustafa Kemal arkadaşlarıyla fikir alışverişinde bulunmuştur.",
 ["Yalnız I", "I ve II", "I ve III", "II ve III"],
 "C", "Vatan ve hürriyet konulu okumalar fikir dünyasını etkilemiş (I), arkadaşlarıyla tartışmıştır (III); eserler gizlice okunduğu için serbest değildir (II ✗).", "I ✓, II ✗, III ✓.", "Cevap I ve III.",
 {"A": "III de doğrudur.", "B": "II yanlıştır; eserler gizlice okunmuştur.", "D": "II yanlıştır."},
 beceri="çıkarım", mantik="K1", kok_tipi="öncüllü"))

# 5 S1 okul anketi · orta
fig, ax = plt.subplots(figsize=(6.4, 3.4), dpi=280)
ok = ["Şemsi Efendi\nOkulu", "Selanik Askerî\nRüştiyesi", "Manastır Askerî\nİdadisi", "Harbiye"]; ov = [5, 12, 8, 7]
bars = ax.bar(ok, ov, color="#5b7db1", width=0.6)
for bb, v in zip(bars, ov): ax.text(bb.get_x() + bb.get_width() / 2, v + 0.25, str(v), ha="center", fontsize=12)
ax.set_ylabel("Öğrenci sayısı", fontsize=11); ax.set_ylim(0, 14); ax.tick_params(axis="x", labelsize=11); [ax.spines[k].set_visible(False) for k in ("top", "right")]
ax.set_title("“Mustafa Kemal'in en ilginç bulduğunuz okulu hangisi?” anketi", fontsize=12)
fig.savefig(g / "5.png", bbox_inches="tight"); plt.close(fig)
S.append(Q(5, "grafikli", "orta", "grafik",
 "Öğretmen, sınıfta yaptığı anketin sonuçlarını yukarıdaki grafikte göstermiştir. Öğretmen, en çok oy alan okulla ilgili kısa bir bilgi paylaşacaktır.\n\n<b>Öğretmenin paylaşacağı bilgi aşağıdakilerden hangisi olmalıdır?</b>",
 ["Matematik öğretmeninin Mustafa'ya “Kemal” adını verdiği okuldur.", "Ömer Naci'nin etkisiyle edebiyata ilgi duyduğu okuldur.",
  "Yeni usulle eğitim veren ilk öğrenim okuludur.", "Teğmen rütbesiyle mezun olduğu okuldur."],
 "A", "En çok oy Selanik Askerî Rüştiyesindedir; “Kemal” adı burada verilmiştir.", "En uzun çubuk: Askerî Rüştiye (12).", "Cevap: “Kemal” adının verildiği okul.",
 {"B": "Manastır Askerî İdadisine aittir.", "C": "Şemsi Efendi Okulu'na aittir.", "D": "Harbiye'ye aittir."},
 beceri="grafik yorumlama", mantik="S1", gorsel="gorseller/5.png", cizim=ciz("sütun grafik", "Dört okul, öğrenci sayıları.", "matplotlib")))

# 6 K12 ağaç Y-D-Y · orta
b, hh = G.agac(["Mustafa Kemal'in babası Ali Rıza Efendi askerî okulda öğretmendi.", "Mustafa Kemal, Manastır Askerî İdadisinde okumuştur.",
                "Mustafa Kemal, Harbiye'den kurmay yüzbaşı olarak mezun olmuştur."])
G.save(g / "6.svg", b, hh)
S.append(Q(6, "görselli", "orta", "şema",
 "Yukarıdaki etkinlikte her ifade doğru (D) ya da yanlış (Y) olarak değerlendirilip oklar izlenerek bir çıkışa ulaşılmaktadır.\n\n<b>Bütün ifadeleri doğru değerlendiren bir öğrenci hangi çıkışa ulaşır?</b>",
 ["2", "4", "6", "8"], "C", "Ali Rıza Efendi gümrük memurluğu ve kereste ticareti yapmıştır; Manastır doğrudur; Harbiye'den teğmen olarak mezun olmuş, kurmay yüzbaşılık Harp Akademisi'ndedir.", "Y → D → Y.", "Cevap 6. çıkış.",
 {"A": "Y1 ve Y3 doğru sanılmış.", "B": "Y1 doğru sanılmış.", "D": "Y2 yanlış sanılmış."},
 beceri="bilgi değerlendirme", mantik="K12", gorsel="gorseller/6.svg", cizim=ciz("D/Y ağacı", "Üç yargı, sekiz çıkış.")))

# 7 Tip3c Harp Akademisi sonucu · zor
S.append(Q(7, "bağlam", "zor", "metin",
 "Osmanlı ordusunda Harbiye'yi başarıyla bitiren bazı subaylar, kurmay subay olarak yetiştirilmek üzere Harp Akademisi'ne alınırdı. Kurmay subaylar, ordunun savaş planlarını hazırlar ve büyük birliklerin yönetiminde görev alırdı. Mustafa Kemal de Harbiye'den sonra bu okula alınarak 1905'te kurmay yüzbaşı oldu.\n\n"
 "<b>Harp Akademisi'ni bitirmesinin Mustafa Kemal'e en önemli katkısı aşağıdakilerden hangisidir?</b>",
 ["Orduda plan hazırlama ve yönetim görevleri üstlenebilecek bir kurmay subay olarak yetişmesi", "Askerlikten ayrılıp devlet memuru olabilmesi",
  "Öğrenimini tamamlayıp hemen general rütbesine yükselmesi", "Yalnızca okulda öğretmenlik yapabilecek bir eğitim alması"],
 "A", "Kurmaylık eğitimi ona plan ve yönetim yeteneği kazandırmıştır.", "Harp Akademisi → kurmay subay → plan ve yönetim.", "Cevap: kurmay subay olarak yetişmesi.",
 {"B": "Askerliğe devam etmiştir.", "C": "General 1916'da olmuştur.", "D": "Görevi öğretmenlik değildir."},
 beceri="neden-sonuç", mantik="Tip3c", baglam=True))

# 8 K9 D/Y aile notları · kolay
b, hh = G.numarali("Can'ın notları: Mustafa Kemal'in ailesi", ["Babası Ali Rıza Efendi bir süre gümrük memurluğu yaptı.", "Annesi Zübeyde Hanım, öğrenimine mahalle mektebinde başlamasını istedi.",
                   "Babası, oğlunun yeni usulle eğitim veren Şemsi Efendi Okulu'nda okumasını istedi.", "Babası, Mustafa Kemal Harbiye'de okurken vefat etti."])
G.save(g / "8.svg", b, hh)
S.append(Q(8, "görselli", "kolay", "şema",
 "Can, Mustafa Kemal'in ailesiyle ilgili yukarıdaki notları almıştır.\n\n<b>Notlar sırasıyla doğru (D) ya da yanlış (Y) olarak değerlendirildiğinde aşağıdakilerden hangisi elde edilir?</b>",
 ["D, D, D, Y", "D, Y, D, Y", "Y, D, D, Y", "D, D, Y, D"],
 "A", "Gümrük memurluğu, annenin mahalle mektebi isteği ve babanın Şemsi Efendi isteği doğrudur; babası Mustafa Kemal küçükken vefat etmiştir.", "D, D, D, Y.", "Cevap D, D, D, Y.",
 {"B": "2. not doğrudur.", "C": "1. not doğrudur.", "D": "3. not doğru, 4. not yanlıştır."},
 beceri="bilgi değerlendirme", mantik="K9", gorsel="gorseller/8.svg", cizim=ciz("numaralı not kartı", "1–4 not.")))

# 9 K10 hata bulma Manastır · kolay
b, hh = G.numarali("Zeynep'in notları: Manastır yılları", ["1896'da Manastır Askerî İdadisine girdi.", "Ömer Naci'nin etkisiyle edebiyata ilgi duydu.",
                   "1897 Osmanlı-Yunan Savaşı'na gönüllü katılmak istedi.", "Manastır'dan sonra doğrudan Harp Akademisi'ne girdi."])
G.save(g / "9.svg", b, hh)
S.append(Q(9, "görselli", "kolay", "şema",
 "Zeynep, Mustafa Kemal'in Manastır'daki öğrenim yıllarıyla ilgili yukarıdaki notları almıştır.\n\n<b>Zeynep'in notlarındaki bilgi hatası hangi numaralı cümlededir?</b>",
 ["1", "2", "3", "4"], "D", "Manastır'dan sonra 1899'da Harbiye'ye girmiş, Harp Akademisi'ne Harbiye'den sonra geçmiştir.", "4 yanlış.", "Cevap 4.",
 {"A": "Doğru bilgi.", "B": "Doğru bilgi.", "C": "Doğru bilgi."},
 beceri="hata bulma", mantik="K10", gorsel="gorseller/9.svg", cizim=ciz("numaralı not kartı", "1–4 not.")))

# 10 K4 olumsuz uzun şıklı Harbiye yılları · zor
S.append(Q(10, "uzun şıklı", "zor", "metin",
 "Mustafa Kemal, 1899–1905 yılları arasında İstanbul'da Harbiye ve Harp Akademisi'nde öğrenim gördü.\n\n"
 "<b>Aşağıdakilerden hangisi Mustafa Kemal'in bu yıllarda yaşadıkları arasında gösterilemez?</b>",
 ["Arkadaşlarıyla birlikte ülkenin durumunu eleştiren el yazısıyla bir gazete hazırlaması",
  "Namık Kemal'in vatan ve hürriyet konulu eserlerini arkadaşlarıyla birlikte gizlice okuması",
  "1902'de Harbiye'yi teğmen olarak bitirip öğrenimini Harp Akademisi'nde sürdürmesi",
  "Harbiye'yi bıraktıktan sonra devlet memuru olmak için Mülkiye Mektebi'ne kaydolarak orada okuması"],
 "D", "Mustafa Kemal Harbiye'yi bırakmamış, Mülkiye'de okumamıştır.", "D yaşanmamıştır.", "Cevap: Mülkiye'ye geçmesi.",
 {"A": "Harbiye'de el yazısı gazete çıkarmıştır.", "B": "Gizlice okumuştur.", "C": "Doğrudur."},
 beceri="bilgi değerlendirme", mantik="K4", kok_tipi="olumsuz"))

# 11 H1 şehirlerin bugünkü ülkeleri · orta
S.append(Q(11, "bağlam", "orta", "metin",
 "Mustafa Kemal'in doğduğu ve öğrenim gördüğü bazı şehirler, Balkan Savaşları'ndan sonra Osmanlı Devleti'nin sınırları dışında kalmıştır. Bu şehirler bugün farklı devletlerin topraklarında bulunmaktadır.\n\n"
 "<b>Aşağıdakilerden hangisinde Selanik ve Manastır'ın bugün bulunduğu ülkeler doğru verilmiştir?</b>",
 ["Selanik: Yunanistan – Manastır: Kuzey Makedonya", "Selanik: Bulgaristan – Manastır: Yunanistan",
  "Selanik: Kuzey Makedonya – Manastır: Arnavutluk", "Selanik: Yunanistan – Manastır: Bulgaristan"],
 "A", "Selanik Yunanistan'da, Manastır (Bitola) Kuzey Makedonya'dadır.", "Selanik → Yunanistan, Manastır → Kuzey Makedonya.", "Cevap: Yunanistan – Kuzey Makedonya.",
 {"B": "İkisi de yanlıştır.", "C": "İkisi de yanlıştır.", "D": "Manastır Bulgaristan'da değildir."},
 beceri="geçmiş-bugün ilişkisi", mantik="H1", baglam=True))

# 12 Tip3k analoji el yazması gazete · zor
S.append(Q(12, "uzun şıklı", "zor", "metin",
 "Mustafa Kemal ve arkadaşları Harbiye'de okurken, ülkenin sorunlarını ve bu sorunlara ilişkin görüşlerini yazdıkları el yazısıyla bir gazete hazırlayıp okulda birbirlerine okudular.\n\n"
 "<b>Aşağıdakilerden hangisi Mustafa Kemal ve arkadaşlarının bu davranışına en çok benzemektedir?</b>",
 ["Bir grup öğrencinin, okullarının ve çevrelerinin sorunlarını ele alıp çözüm önerilerini yazdıkları bir okul dergisi hazırlaması",
  "Bir öğrencinin, okulda yaşanan sorunlardan habersiz olarak yalnızca kendi derslerine çalışması",
  "Bir grup öğrencinin, okul dergisine yalnızca bulmaca ve fıkralar koyması",
  "Bir öğrencinin, beğendiği bir dergiyi okuyup kimseyle paylaşmaması"],
 "A", "Sorunlara duyarlılık ve görüşleri yazılı olarak paylaşma.", "El yazısı gazete + sorunlar ↔ okul dergisi + sorunlar.", "Cevap: sorunları ele alan okul dergisi.",
 {"B": "Sorunlara duyarsızlıktır.", "C": "Sorun ele alınmamaktadır.", "D": "Paylaşım yoktur."},
 beceri="benzerlik kurma", mantik="Tip3k"))

# 13 K5 Venn Manastır İdadisi – Harbiye · orta
b, hh = G.venn("Manastır Askerî İdadisi", "Harbiye", ["1896–1899", "Ömer Naci"], ["?"], ["1899–1902", "İstanbul"])
G.save(g / "13.svg", b, hh)
S.append(Q(13, "görselli", "orta", "şema",
 "Yukarıdaki şemada Mustafa Kemal'in okuduğu iki okulla ilgili bazı bilgiler verilmiş, iki okulun ortak özelliği “?” ile boş bırakılmıştır.\n\n<b>“?” yerine aşağıdakilerden hangisi yazılabilir?</b>",
 ["Mustafa Kemal'in Selanik dışında okuduğu askerî okullar olması", "İstanbul'da bulunması",
  "Mustafa Kemal'e “Kemal” adının verildiği okullar olması", "Mustafa Kemal'in ilk öğrenimini gördüğü okullar olması"],
 "A", "Manastır İdadisi Manastır'da, Harbiye İstanbul'dadır; ikisi de askerî okuldur.", "Ortak: Selanik dışı askerî okul.", "Cevap: Selanik dışındaki askerî okullar.",
 {"B": "Manastır İdadisi Manastır'dadır.", "C": "“Kemal” adı Selanik Askerî Rüştiyesinde verilmiştir.", "D": "İlk öğrenim Selanik'tedir."},
 beceri="karşılaştırma", mantik="K5", gorsel="gorseller/13.svg", cizim=ciz("Venn şeması", "İki küme, ortak alan '?'.")))

# 14 K6 kişi-etki eşleştirme · kolay
b, hh = G.eslestir([("I", "Ömer Naci"), ("II", "Mehmet Tevfik Bey"), ("III", "Matematik öğretmeni Mustafa Efendi"), ("IV", "Ali Rıza Efendi")],
                   [("a", "Oğlunu yeni usul okula yazdırması"), ("b", "Edebiyata ve hitabete ilgi"),
                    ("c", "Tarihe ilgi"), ("d", "“Kemal” adının verilmesi")], "Kişi", "Etkisi")
G.save(g / "14.svg", b, hh)
S.append(Q(14, "görselli", "kolay", "şema",
 "Yukarıda Mustafa Kemal'in çocukluk ve öğrenim hayatında etkili olan bazı kişiler ile bu kişilerin ona etkileri karışık olarak verilmiştir.\n\n<b>Kişiler ile etkiler doğru eşleştirildiğinde aşağıdakilerden hangisi elde edilir?</b>",
 ["I-b, II-c, III-d, IV-a", "I-c, II-b, III-d, IV-a", "I-b, II-d, III-c, IV-a", "I-a, II-c, III-d, IV-b"],
 "A", "Ömer Naci edebiyat, Mehmet Tevfik Bey tarih, Mustafa Efendi “Kemal” adı, Ali Rıza Efendi yeni usul okul.", "I-b, II-c, III-d, IV-a.", "Cevap I-b, II-c, III-d, IV-a.",
 {"B": "Ömer Naci ile Tevfik Bey karıştırılmış.", "C": "Tevfik Bey ile Mustafa Efendi karıştırılmış.", "D": "Ömer Naci ile Ali Rıza Efendi karıştırılmış."},
 beceri="eşleştirme", mantik="K6", gorsel="gorseller/14.svg", cizim=ciz("eşleştirme tablosu", "Dört kişi, dört etki.")))

for n, hd in [(1, "B"), (5, "B"), (11, "B"), (12, "B"), (14, "C"), (8, "D"), (10, "D")]: tasi(S[n - 1], hd)
set_yaz(KL, "İTA.8.1.2", "Mustafa Kemal'in Çocukluk ve Öğrenim Hayatı", 8, S, eski=True)
