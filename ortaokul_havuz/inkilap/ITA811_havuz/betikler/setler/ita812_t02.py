import sys, os, importlib.util; sys.path.insert(0, "/home/claude/fw/standart/araclar"); sys.path.insert(0, "/mnt/project-files/gorseller/inkilap/8")
from hv import *
import gkit as G
import ink_ortak as I
spec = importlib.util.spec_from_file_location("v812", "/mnt/project-files/gorseller/inkilap/8/ITA.8.1.2/sahneler.py"); V = importlib.util.module_from_spec(spec); spec.loader.exec_module(V)
KL = "ITA812/T02"; g = KOK / KL / "gorseller"; g.mkdir(parents=True, exist_ok=True)
os.environ["VK_SVG"] = "0"
def kay(s, n): s.kaydet(str(g / str(n)), png_genislik=1600); return f"gorseller/{n}.png"
S = []

# 1 Tip3k karar · kolay
s = V.V13(); I.doldur(s, ["Oğlum, mahalle mektebine gidip ilk eğitimini geleneksel usulle almalı.", "Oğlum, yeni usulle eğitim veren Şemsi Efendi Mektebinde okumalı."], fs=40)
S.append(Q(1, "bağlam", "kolay", "resim",
 "Yukarıda Mustafa Kemal okul çağına geldiğinde annesi Zübeyde Hanım ile babası Ali Rıza Efendi'nin görüşleri verilmiştir. Aile bu konuda şöyle bir yol izlemiştir: "
 "Mustafa Kemal önce törenle mahalle mektebine başlamış, birkaç gün sonra da babası onu Şemsi Efendi Mektebine kaydettirmiştir.\n\n"
 "<b>Ailenin izlediği bu yol aşağıdakilerden hangisini gösterir?</b>",
 ["Anne ve babanın isteklerini birlikte gözeten uzlaşmacı bir karar alınmıştır.", "Mustafa Kemal'in okula gitmesinden vazgeçilmiştir.",
  "Annenin isteği tamamen göz ardı edilmiş, tartışma hiç yaşanmamıştır.", "Mustafa Kemal'in eğitimine dedesi karar vermiştir."],
 "A", "Mustafa Kemal'in ailesi, okul seçimindeki farklı görüşleri uzlaşmayla çözmüştür.", "Önce mahalle mektebi (annenin isteği), sonra Şemsi Efendi (babanın isteği).", "Cevap A.",
 {"B": "Metinle çelişir: Okula başlamıştır.", "C": "Metinle çelişir: Önce mahalle mektebine başlamıştır.", "D": "Metinde yok."},
 beceri="karar değerlendirme", mantik="Tip3k", baglam=True, gorsel=kay(s, 1), cizim=ciz("konuşma balonları", "Anne ve baba, balonlarda görüşleri.", "Claude (vektorkit karma)")))

# 2 Tip3d düzeltme · zor (uzun şıklı)
b, hh = G.kartlar([("Elif", "Mustafa Kemal 1881'de Selanik'te doğdu.", 1), ("Can", "Annesi Zübeyde Hanım, babası Ali Rıza Efendi'dir.", 0),
                   ("Defne", "“Kemal” adını Manastır Askerî İdadisindeki matematik öğretmeni verdi.", 3), ("Ali", "Harp Akademisini kurmay yüzbaşı olarak bitirdi.", 2)])
G.save(g / "2.svg", b, hh)
S.append(Q(2, "uzun şıklı", "zor", "resim",
 "Yukarıda dört öğrencinin Mustafa Kemal hakkında söyledikleri verilmiştir. Öğretmen, öğrencilerden birinin bilgisinde bir yanlışlık olduğunu belirtmiştir.\n\n"
 "<b>Yanlış bilgi veren öğrenci ve bu bilginin doğru biçimi aşağıdakilerin hangisinde birlikte verilmiştir?</b>",
 ["Defne — “Kemal” adını Selanik Askerî Rüştiyesindeki matematik öğretmeni Mustafa Sabri Bey vermiştir.",
  "Elif — Mustafa Kemal 1881'de değil, Askerî Rüştiye'ye girdiği 1893 yılında Selanik'e gelmiştir.",
  "Can — Mustafa Kemal'in babası Ali Rıza Efendi değil, Mustafa Sabri Bey'dir.",
  "Ali — Mustafa Kemal Harp Akademisini kurmay yüzbaşı olarak değil, teğmen rütbesiyle bitirmiştir."],
 "A", "Mustafa Kemal'e 'Kemal' adını Selanik Askerî Rüştiyesindeki matematik öğretmeni Mustafa Sabri Bey vermiştir.", "Defne'nin bilgisinde okul yanlış.", "Cevap A.",
 {"B": "Doğru bilgi yanlış sanılmış: 1881'de Selanik'te doğmuştur.", "C": "Doğru bilgi yanlış sanılmış; kişi adları karıştırılmış.", "D": "Doğru bilgi yanlış sanılmış: Akademiyi kurmay yüzbaşı olarak bitirmiştir."},
 beceri="hata bulma ve düzeltme", mantik="Tip3d", gorsel="gorseller/2.svg", cizim=ciz("konuşma balonları", "Elif, Can, Defne, Ali ve balonlarda bilgiler.")))

# 3 K6 tablo eşleştirme · orta
s = V.V17(); bas = s.etiket_alanlari[:3]; s.etiket_alanlari = [None, None, None] + s.etiket_alanlari[3:]
for (x, y, w, h_), m in zip(bas, ["Okul", "Bulunduğu şehir", "Mustafa Kemal'e katkısı"]): s.ekle(I.yazi(x, y, w, h_, m, 40, renk="#FFFFFF", kalin=True))
I.doldur(s, [None, None, None,
                           "Şemsi Efendi Mektebi", "Selanik", "Yeni usul eğitimle tanıştı.",
                           "Askerî Rüştiye", "Selanik", "Matematikteki başarısıyla “Kemal” adını aldı.",
                           "Askerî İdadi", "a) ……", "b) ……",
                           "Harbiye ve Harp Akademisi", "İstanbul", "c) ……"], fs=38)
S.append(Q(3, "görselli", "orta", "şema",
 "Yukarıdaki tabloda Mustafa Kemal'in okuduğu okullar, bu okulların bulunduğu şehirler ve okulların ona katkıları verilmiş, bazı bölümler boş bırakılmıştır.\n\n"
 "<b>Tablodaki a, b ve c ile gösterilen yerlere aşağıdakilerden hangisi yazılmalıdır?</b>",
 ["a) Manastır — b) Edebiyata ve hitabete ilgi duydu. — c) Kurmay subay olarak yetişti.", "a) Selanik — b) Kurmay subay olarak yetişti. — c) Edebiyata ilgi duydu.",
  "a) İstanbul — b) Yeni usul eğitimle tanıştı. — c) Matematikte başarılı oldu.", "a) Manastır — b) “Kemal” adını aldı. — c) Edebiyata ve hitabete ilgi duydu."],
 "A", "Manastır Askerî İdadisinde Ömer Naci'nin etkisiyle edebiyat ve hitabete ilgi duymuş, İstanbul'da kurmay subay olarak yetişmiştir.", "a Manastır, b edebiyat-hitabet, c kurmay subay.", "Cevap A.",
 {"B": "Şehir ve katkılar karıştırılmış.", "C": "Şehir ve katkılar karıştırılmış.", "D": "'Kemal' adı Askerî Rüştiye'de verilmiştir."},
 beceri="tablo tamamlama", mantik="K6", gorsel=kay(s, 3), cizim=ciz("ikonlu tablo", "Okul–şehir–katkı tablosu; a, b, c boş.", "Claude (vektorkit karma)")))

# 4 K2 Venn · orta
b, hh = G.venn("Selanik", "Manastır", ["Mustafa Kemal'in doğduğu şehir"], ["?"], ["Ömer Naci ile tanıştığı şehir"])
G.save(g / "4.svg", b, hh)
S.append(Q(4, "görselli", "orta", "şema",
 "Yukarıdaki şemada Mustafa Kemal'in hayatında önemli yeri olan Selanik ve Manastır şehirleri karşılaştırılmıştır. Ortak alan “?” ile gösterilmiştir.\n\n"
 "<b>“?” ile gösterilen ortak alana aşağıdakilerden hangisi yazılabilir?</b>",
 ["Mustafa Kemal'in askerî okulda okuduğu şehir", "Mustafa Kemal'in Harp Akademisini bitirdiği şehir", "Mustafa Kemal'in Şemsi Efendi Mektebinde okuduğu şehir", "Mustafa Kemal'in Harbiye'ye girdiği şehir"],
 "A", "Mustafa Kemal Selanik'te Askerî Rüştiye'de, Manastır'da Askerî İdadi'de okumuştur.", "İki şehirde de askerî okulda okumuştur.", "Cevap A.",
 {"B": "Yalnız İstanbul'a aittir.", "C": "Yalnız Selanik'e aittir.", "D": "Yalnız İstanbul'a aittir."},
 beceri="karşılaştırma", mantik="K2", gorsel="gorseller/4.svg", cizim=ciz("Venn şeması", "Selanik–Manastır, ortak alan '?'.")))

# 5 K5 aralık · kolay
s = V.V03(); I.doldur(s, ["1881\nSelanik'te doğdu.", "1893\nAskerî Rüştiye'ye girdi.", "1896\nAskerî İdadi'ye girdi.", "1899\nHarbiye'ye girdi.", "1902\nHarp Akademisine geçti.", "1905\nKurmay yüzbaşı oldu."], fs=40)
S.append(Q(5, "görselli", "kolay", "şema",
 "Yukarıdaki zaman şeridinde Mustafa Kemal'in hayatından bazı gelişmeler verilmiştir.\n\n"
 "<b>Mustafa Kemal'in Ömer Naci ile tanışıp onun etkisiyle edebiyata ilgi duyması, zaman şeridinde hangi iki tarih arasına yerleştirilmelidir?</b>",
 ["1881-1893", "1893-1896", "1896-1899", "1902-1905"],
 "C", "Mustafa Kemal Ömer Naci ile Manastır Askerî İdadisinde (1896-1899) tanışmıştır.", "Manastır dönemi 1896-1899.", "Cevap C.",
 {"A": "Çocukluk dönemi.", "B": "Selanik Askerî Rüştiye dönemi.", "D": "İstanbul Harp Akademisi dönemi."},
 beceri="kronoloji", mantik="K5", gorsel=kay(s, 5), cizim=ciz("zaman şeridi", "Altı duraklı yatay şerit.", "Claude (vektorkit)")))

# 6 K8 kavram (olumsuz) · orta
s = V.V16(); I.doldur(s, ["Ailesi", "Öğretmenleri", "Okul arkadaşları", "?", "Okuduğu kitaplar", "Yaşadığı şehirler", "Kişiliğini etkileyenler"], fs=44)
S.append(Q(6, "görselli", "orta", "şema",
 "Yukarıdaki kavram haritasında Mustafa Kemal'in kişiliğinin oluşmasında etkili olan bazı unsurlar verilmiş, bir unsur “?” ile boş bırakılmıştır.\n\n"
 "<b>“?” ile gösterilen yere aşağıdakilerden hangisi yazılamaz?</b>",
 ["Tanık olduğu siyasi olaylar", "Gezip gördüğü yerler", "Cumhurbaşkanıyken yaptığı inkılaplar", "Öğrenim gördüğü okullar"],
 "C", "Mustafa Kemal'in kişiliği çocukluk ve gençlik yıllarındaki aile, okul, şehir, olay ve okumalarla şekillenmiştir.",
 "Cumhurbaşkanlığı dönemi kişiliğin oluşumundan sonradır.", "Cevap C.",
 {"A": "Yazılabilir: Balkanlardaki olaylar etkili olmuştur.", "B": "Yazılabilir.", "D": "Yazılabilir."},
 beceri="kavram ilişkilendirme", mantik="K8", kok_tipi="olumsuz", gorsel=kay(s, 6), cizim=ciz("kavram haritası", "Merkez + altı dal, biri '?'.", "Claude (vektorkit)")))

# 7 K12 D/Y ağaç · zor
b, hh = G.agac(["Mustafa Kemal'in kız kardeşinin adı Makbule'dir.", "Mustafa Kemal, Fransızca öğrenmeye Harp Akademisinde başlamıştır.",
                "Mustafa Kemal, Harp Akademisini bitirdikten sonra Manastır Askerî İdadisine girmiştir."])
G.save(g / "7.svg", b, hh)
S.append(Q(7, "görselli", "zor", "şema",
 "Yukarıdaki etkinlikte her ifade doğru (D) ya da yanlış (Y) olarak değerlendirilip oklar izlenerek bir çıkışa ulaşılmaktadır.\n\n"
 "<b>Bütün ifadeleri doğru değerlendiren bir öğrenci hangi çıkışa ulaşır?</b>", ["1", "2", "3", "4"],
 "D", "Makbule Mustafa Kemal'in kız kardeşidir; Fransızcayı Manastır yıllarında öğrenmeye başlamıştır; İdadi, Harp Akademisinden öncedir.",
 "D → Y → Y.", "Cevap D (4. çıkış).",
 {"A": "D-D-D sanılmış.", "B": "Y2 doğru sanılmış (D-D-Y).", "C": "Y3 doğru sanılmış (D-Y-D)."},
 beceri="bilgi değerlendirme", mantik="K12", gorsel="gorseller/7.svg", cizim=ciz("D/Y ağacı", "Üç yargı, sekiz çıkış.")))

# 8 S1 pasta · kolay
import matplotlib; matplotlib.use("Agg"); import matplotlib.pyplot as plt
fig, ax = plt.subplots(figsize=(7.6, 3.8), dpi=250)
dil = [("Yahudiler", 48), ("Türkler ve diğer Müslümanlar", 26), ("Rumlar", 16), ("Bulgarlar", 6), ("Diğer", 4)]
w, _ = ax.pie([v for _, v in dil], colors=["#2f6496", "#9b1d3a", "#4d7d2a", "#b0640f", "#9a9a9a"], startangle=90, counterclock=False, wedgeprops=dict(edgecolor="white", linewidth=2))
ax.legend(w, [f"{a} (%{v})" for a, v in dil], loc="center left", bbox_to_anchor=(1, 0.5), frameon=False, fontsize=10); ax.set_aspect("equal")
fig.savefig(g / "8.svg", bbox_inches="tight"); plt.close(fig)
S.append(Q(8, "grafikli", "kolay", "grafik",
 "Yukarıdaki temsilî grafikte 19. yüzyılın sonunda Selanik'te yaşayan toplulukların şehir nüfusu içindeki yaklaşık payları gösterilmiştir.\n\n"
 "<b>Grafiğe göre Mustafa Kemal'in çocukluğunu geçirdiği Selanik ile ilgili aşağıdakilerden hangisi söylenebilir?</b>",
 ["Farklı dinlerden ve milletlerden toplulukların bir arada yaşadığı bir şehirdir.", "Nüfusun büyük çoğunluğunu Bulgarlar oluşturmaktadır.",
  "Şehirde yalnızca Müslümanlar yaşamaktadır.", "Rumların nüfus payı Türklerden fazladır."],
 "A", "Selanik, farklı toplulukların birlikte yaşadığı kozmopolit bir şehirdir.", "Beş farklı topluluk; hiçbiri tek başına tamamı değil.", "Cevap A.",
 {"B": "Veri okuma: Bulgarlar %6.", "C": "Veri okuma: Müslümanlar %26.", "D": "Veri okuma: Rumlar %16, Türkler %26."},
 beceri="grafik okuma", mantik="S1", gorsel="gorseller/8.svg", cizim=ciz("daire grafiği", "Temsilî Selanik nüfus payları.", "matplotlib")))

# 9 K9 neden-sonuç · kolay
S.append(Q(9, "bağlam", "kolay", "metin",
 "Mustafa Kemal, Manastır Askerî İdadisinde okurken Fransızca öğrenmeye büyük önem verdi. Okuldaki derslerle yetinmeyip tatillerde Selanik'te özel dersler aldı. "
 "Zamanla Fransızca kitapları okuyabilecek düzeye geldi.\n\n<b>Bu durumun Mustafa Kemal'e sağladığı katkı aşağıdakilerden hangisi olabilir?</b>",
 ["Avrupa'daki düşünürlerin eserlerini kendi dillerinden okuyup yeni fikirleri tanıyabilmesi", "Askerî İdadiden ayrılıp ticaretle uğraşmaya başlaması",
  "Selanik'teki ailesinin yanına dönerek öğrenimini bırakması", "Manastır'daki çete faaliyetlerine katılması"],
 "A", "Yabancı dil bilgisi, Mustafa Kemal'in Batı'daki fikir akımlarını kaynağından tanımasını sağlamıştır.", "Fransızca → Fransızca kitaplar → yeni fikirler.", "Cevap A.",
 {"B": "Metinde yok.", "C": "Metinle çelişir: Öğrenimine devam etmiştir.", "D": "Tarihsel olarak yanlış ve metinde yok."},
 beceri="neden-sonuç", mantik="K9", baglam=True))

# 10 K1 öncüllü · orta
S.append(Q(10, "öncüllü", "orta", "metin",
 "Askerî okullarda öğrenciler her gün belirli saatlerde kalkar, üniforma giyer, toplu hâlde derslere girerdi. Matematik, tarih, coğrafya ve Fransızca gibi derslerin yanında "
 "askerlik dersleri de okutulurdu. Mustafa Kemal, öğrenimi boyunca bu okulların düzenine uyum sağlamış ve derslerinde başarılı olmuştur.\n\n"
 "Bu metne göre,\nI. Askerî okullarda düzenli ve disiplinli bir yaşam vardır.\nII. Mustafa Kemal'in disiplinli kişiliğinin oluşmasında askerî okullar etkili olmuştur.\n"
 "III. Askerî okullarda yalnızca askerlik dersleri okutulmaktadır.\n\n<b>yargılarından hangilerine ulaşılabilir?</b>",
 ["Yalnız I", "Yalnız III", "I ve II", "II ve III"],
 "C", "Askerî okulların düzenli yaşamı Mustafa Kemal'in disiplinli kişiliğini beslemiştir.", "I metinde; II çıkarım; III metinle çelişir.", "Cevap C.",
 {"A": "Eksik: II de çıkarılabilir.", "B": "Metinle çelişir.", "D": "III metinle çelişir."},
 beceri="çıkarım", mantik="K1", kok_tipi="öncüllü"))

# 11 K7 sıralama · orta
S.append(Q(11, "öncüllü", "orta", "metin",
 "Mustafa Kemal'in çocukluk yıllarına ait bazı olaylar aşağıda karışık olarak verilmiştir.\n\n"
 "I. Mülkiye Rüştiyesinde bir öğretmeninden dayak yiyince bu okuldan ayrıldı.\nII. Babası Ali Rıza Efendi'yi kaybetti.\nIII. Selanik Askerî Rüştiyesinin sınavını kazandı.\nIV. Şemsi Efendi Mektebinde okumaya başladı.\n\n"
 "<b>Bu olayların yaşanış sırası aşağıdakilerin hangisinde doğru verilmiştir?</b>",
 ["IV - II - I - III", "II - IV - III - I", "IV - I - III - II", "I - IV - II - III"],
 "A", "Şemsi Efendi Mektebi → babasının ölümü → Mülkiye Rüştiyesi → Askerî Rüştiye (1893).", "IV, II, I, III.", "Cevap A.",
 {"B": "Askerî Rüştiye Mülkiye'den sonradır.", "C": "Babasının ölümü rüştiye yıllarından öncedir.", "D": "İlk okulu Şemsi Efendi Mektebidir."},
 beceri="kronoloji", mantik="K7"))

# 12 H1 kaynak · kolay
S.append(Q(12, "bağlam", "kolay", "metin",
 "Bir öğrenci, Mustafa Kemal'in çocukluk yıllarını araştıran bir ödev hazırlıyor ve olaylara tanıklık etmiş kişilerin ya da Mustafa Kemal'in kendisinin anlattıklarına dayanan kaynakları kullanmak istiyor.\n\n"
 "<b>Bu öğrencinin amacına en uygun kaynak aşağıdakilerden hangisidir?</b>",
 ["Mustafa Kemal'in çocukluğunu kendi ağzından anlattığı hatıraları", "Mustafa Kemal'in hayatını konu alan, bugün yazılmış bir çizgi roman",
  "Selanik'i tanıtan güncel bir gezi rehberi", "Bir televizyon dizisinde canlandırılan Mustafa Kemal karakterinin konuşmaları"],
 "A", "Olayı yaşayan kişinin anlatımı birinci elden kaynaktır.", "Kendi anlattığı hatıra → birinci el.", "Cevap A.",
 {"B": "Sonradan yazılmış kurgu eser.", "C": "Güncel ve konuyla ilgisiz.", "D": "Kurgu eser."},
 beceri="kaynak değerlendirme", mantik="H1"))

# 13 Tip3c varsayım · zor (uzun şıklı)
S.append(Q(13, "uzun şıklı", "zor", "metin",
 "Mustafa Kemal, babasının ölümünden sonra Selanik'te devlet memuru yetiştiren Mülkiye Rüştiyesine kaydedilmişti. Ancak burada yaşadığı kötü bir olay yüzünden okuldan ayrıldı ve "
 "bir süre sonra kendi isteğiyle Askerî Rüştiye'nin sınavına girdi.\n\n<b>Mustafa Kemal Mülkiye Rüştiyesinde okumaya devam etseydi aşağıdakilerden hangisi gerçekleşmiş olabilirdi?</b>",
 ["Askerî okullar yerine devlet memurluğuna yönelik bir eğitim alarak subay olarak değil, sivil bir devlet görevlisi olarak yetişebilirdi.",
  "Selanik'te hiçbir okula gidemeyeceği için okuma yazma öğrenemeden çiftlikte çalışmak zorunda kalabilirdi.",
  "Mülkiye Rüştiyesi Manastır'da olduğu için ailesinden ayrılıp Manastır'a taşınması gerekebilirdi.",
  "Babası yaşasaydı onu mutlaka askerî okula göndereceği için öğrenim hayatında hiçbir değişiklik olmayabilirdi."],
 "A", "Mülkiye okulları devlet memuru, askerî okullar subay yetiştirirdi; Mustafa Kemal'in askerî okulu seçmesi onun hayatının yönünü belirlemiştir.",
 "Değişen koşul: okul türü → yetiştiği meslek.", "Cevap A.",
 {"B": "Dayanaksız: Mülkiye Rüştiyesi de bir okuldur.", "C": "Metinle çelişir: Okul Selanik'tedir.", "D": "Dayanaksız ve koşulla ilgisiz."},
 beceri="varsayım", mantik="Tip3c"))

# 14 K4 sınıflandırma · zor (uzun şıklı)
S.append(Q(14, "uzun şıklı", "zor", "metin",
 "Mustafa Kemal'in kişiliğinin oluşmasında ailesi, öğretmenleri, arkadaşları ve yaşadığı şehirler etkili olmuştur.\n\n"
 "<b>Aşağıdakilerden hangisi Mustafa Kemal'in kişiliğine yaşadığı şehrin etkisine örnektir?</b>",
 ["Manastır'da Balkan milletlerinin Osmanlı yönetimine karşı silahlı faaliyetlerine tanık olması, onun vatanseverlik duygusunu güçlendirmiştir.",
  "Babası Ali Rıza Efendi'nin yeni usulle eğitim veren bir okulu seçmesi, onun çağdaş eğitimle erken tanışmasını sağlamıştır.",
  "Matematik öğretmeni Mustafa Sabri Bey'in ona “Kemal” adını vermesi, derslerinde daha da hevesli olmasına katkı sağlamıştır.",
  "Arkadaşı Ömer Naci'nin etkisiyle şiir ve edebiyatla ilgilenmesi, güzel ve etkili konuşma becerisini geliştirmiştir."],
 "A", "Mustafa Kemal'in kişiliği aile, öğretmen, arkadaş ve şehir gibi farklı çevrelerin etkisiyle oluşmuştur.", "B aile, C öğretmen, D arkadaş, A şehir.", "Cevap A.",
 {"B": "Aile etkisi.", "C": "Öğretmen etkisi.", "D": "Arkadaş etkisi."},
 beceri="sınıflandırma", mantik="K4"))

for n, hd in [(1, "B"), (3, "D"), (4, "B"), (6, "B"), (8, "D"), (9, "C"), (12, "B"), (14, "C")]: tasi(S[n - 1], hd)
set_yaz(KL, "İTA.8.1.2", "Mustafa Kemal'in Çocukluk ve Öğrenim Hayatı", 2, S, eski=True)
