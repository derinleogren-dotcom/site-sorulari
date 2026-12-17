import sys, os; sys.path.insert(0, "/home/claude/fw/standart/araclar"); sys.path.insert(0, "/mnt/project-files/gorseller/inkilap/8")
from hv import *
import gkit as G
import ink_ortak as I
import importlib.util
spec = importlib.util.spec_from_file_location("v814", "/mnt/project-files/gorseller/inkilap/8/ITA.8.1.4/sahneler.py"); V = importlib.util.module_from_spec(spec); spec.loader.exec_module(V)
KL = "ITA814/T05"; g = KOK / KL / "gorseller"; g.mkdir(parents=True, exist_ok=True)
os.environ["VK_SVG"] = "0"
def kay(s, n): s.kaydet(str(g / str(n)), png_genislik=1600); return f"gorseller/{n}.png"
S = []
KZ = ("İTA.8.1.4", "Mustafa Kemal'in Askerlik Hayatı ve Kişilik Özellikleri")
import matplotlib; matplotlib.use("Agg"); import matplotlib.pyplot as plt


# 1 K3 cepheler haritası · orta
h = I.Harita((9.0, 28.5, 47.0, 44.5), 1600).kara()
for (lo, la), r in (((23.96, 32.08), "1"), ((26.67, 40.41), "2"), ((23.32, 42.70), "3"), ((41.49, 38.74), "4"), ((37.16, 36.20), "5")): x, y = h.xy(lo, la); h.ham(I.halka_yazi(x, y, r, r=52, fs=50))
s = h.sahne(0)
S.append(Q(1, "görselli", "orta", "resim",
 "Yukarıdaki haritada Mustafa Kemal'in askerlik hayatında görev yaptığı bazı yerler numaralarla gösterilmiştir: 1 Tobruk, 2 Gelibolu, 3 Sofya, 4 Muş, 5 Halep.\n\n"
 "<b>Bu yerlerden hangileri Mustafa Kemal'in I. Dünya Savaşı (1914-1918) sırasında cephede savaştığı yerlerdir?</b>",
 ["2, 4 ve 5", "1, 2 ve 3", "1, 3 ve 4", "3, 4 ve 5"],
 "A", "Gelibolu (Çanakkale 1915), Muş (Kafkas 1916) ve Halep (Suriye 1918) I. Dünya Savaşı'na aittir; Tobruk 1911, Sofya 1913-1914'tür.", "I. Dünya Savaşı → 2, 4, 5.", "Cevap 2, 4 ve 5.",
 {"B": "Tobruk ve Sofya savaştan öncedir.", "C": "Tobruk ve Sofya savaştan öncedir.", "D": "Sofya'daki görev bir cephe görevi değildir."},
 beceri="harita ve kronoloji", mantik="K3", gorsel=kay(s, 1), cizim=ciz("harita", "Akdeniz çevresi kara haritası; beş numaralı halka.", "Claude (vektorkit harita)")))

# 2 K8 zaman şeridi V17 · kolay
s = V.V17(); I.doldur(s, ["1909\nHareket Ordusu", "1911\nTrablusgarp", "1913\nSofya", "1915\nÇanakkale", "?", "1918\nYıldırım Orduları"], fs=54, kalin=True)
S.append(Q(2, "görselli", "kolay", "resim",
 "Yukarıdaki zaman şeridinde Mustafa Kemal'in askerlik hayatındaki bazı görev ve savaşlar sırasıyla verilmiş, bir kutu “?” ile boş bırakılmıştır.\n\n<b>“?” yerine aşağıdakilerden hangisi yazılmalıdır?</b>",
 ["1916 – Kafkas Cephesi'nde Muş ve Bitlis'i geri alması", "1912 – Balkan Savaşları'nda Bolayır'da görev alması",
  "1910 – Pikardi manevralarını izlemesi", "1919 – Samsun'a çıkması"],
 "A", "Çanakkale (1915) ile Yıldırım Orduları (1918) arasında 1916 Kafkas Cephesi gelir.", "1915 ile 1918 arası → 1916 Kafkas.", "Cevap: 1916 Kafkas.",
 {"B": "1912, Trablusgarp ile Sofya arasındadır.", "C": "1910, Hareket Ordusu ile Trablusgarp arasındadır.", "D": "1919, 1918'den sonradır."},
 beceri="kronoloji", mantik="K8", gorsel=kay(s, 2), cizim=ciz("zaman şeridi", "Altı kutulu yatay şerit; beşincisi '?'.", "Claude (vektorkit)")))

# 3 K1 öncüllü 57. Alay · orta
S.append(Q(3, "öncüllü", "orta", "metin",
 "25 Nisan 1915'te Arıburnu'nda Mustafa Kemal'in emriyle düşmana saldıran 57. Alay'ın askerlerinin neredeyse tamamı şehit oldu. Ancak bu fedakârlık sayesinde yardımcı kuvvetler bölgeye ulaştı ve düşmanın ilerleyişi durduruldu. "
 "Bugün Gelibolu Yarımadası'nda bu alayın şehitleri için yapılmış bir şehitlik ve anıt bulunmaktadır.\n\n"
 "Bu metne göre\nI. 57. Alay'ın askerleri büyük bir fedakârlık göstermiştir.\nII. 57. Alay'ın anısı günümüzde de yaşatılmaktadır.\nIII. 57. Alay geri çekilerek düşmanın ilerleyişini durdurmuştur.\n\n<b>yargılarından hangilerine ulaşılabilir?</b>",
 ["Yalnız I", "Yalnız II", "I ve II", "I, II ve III"],
 "C", "Şehitlik fedakârlıktır; numaranın kullanılmaması anıyı yaşatmaktır; alay saldırmıştır, geri çekilmemiştir.", "I ✓, II ✓, III ✗.", "Cevap I ve II.",
 {"A": "II de metinde vardır.", "B": "I de metinde vardır.", "D": "III metnin tersidir."},
 beceri="çıkarım", mantik="K1", kok_tipi="öncüllü"))

# 4 K2 Geldikleri gibi giderler V10 · kolay
s = V.V10()
S.append(Q(4, "görselli", "kolay", "resim",
 "Mondros Ateşkes Antlaşması'ndan sonra İtilaf Devletleri'nin savaş gemileri İstanbul'a gelerek Boğaz'da demirledi. Yukarıdaki görselde benzer bir manzara canlandırılmıştır. "
 "13 Kasım 1918'de İstanbul'a dönen Mustafa Kemal, Boğaz'daki düşman donanmasını görünce yanındakilere “Geldikleri gibi giderler.” dedi.\n\n"
 "<b>Bu söz Mustafa Kemal'in hangi kişilik özelliğini en açık biçimde yansıtır?</b>",
 ["Zor şartlarda bile vatanın kurtuluşuna olan inancını ve kararlılığını koruması", "Ülkenin işgal edilmesini kabullenmesi",
  "Düşman donanmasını önemsiz bir gelişme olarak görmesi", "Askerlik görevini bırakmaya karar vermesi"],
 "A", "Kötü tabloya rağmen düşmanın gideceğine inanmak umut, özgüven ve kararlılıktır.", "Donanma + “Geldikleri gibi giderler” → inanç ve kararlılık.", "Cevap: inanç ve kararlılık.",
 {"B": "İşgali kabullenmemiştir.", "C": "Tehlikeyi görmüş, gideceklerine inanmıştır.", "D": "Mücadeleye devam etmiştir."},
 beceri="ilişkilendirme", mantik="K2", gorsel=kay(s, 4), cizim=ciz("sahne", "Kıyı, top ve asker; denizde savaş gemileri.", "Claude (vektorkit)")))

# 5 S1 Trablusgarp kuvvetleri pasta (temsilî) · orta
fig, ax = plt.subplots(figsize=(4.6, 3.4), dpi=280)
ax.pie([80, 20], labels=["Yerel gönüllüler", "Osmanlı subay\nve askerleri"], colors=["#e7b85c", "#5b7db1"], autopct="%%%d", startangle=90,
       textprops={"fontsize": 10}, wedgeprops={"edgecolor": "white"})
ax.set_title("Trablusgarp'ta İtalyanlara karşı savaşan\nOsmanlı tarafındaki kuvvetler (temsilî)", fontsize=10.5)
fig.savefig(g / "5.png", bbox_inches="tight"); plt.close(fig)
S.append(Q(5, "grafikli", "orta", "grafik",
 "Yukarıdaki grafikte Trablusgarp Savaşı'nda İtalyanlara karşı savaşan Osmanlı tarafındaki kuvvetlerin dağılımı temsilî olarak gösterilmiştir. Mustafa Kemal ve arkadaşları bölgeye az sayıda subayla gitmişti.\n\n"
 "<b>Grafik ve bu bilgiye göre Mustafa Kemal ve arkadaşlarının Trablusgarp'ta başarı kazanmasında etkili olan durum aşağıdakilerden hangisidir?</b>",
 ["Bölgedeki yerel halkı örgütleyerek savunmaya katmaları", "İstanbul'dan deniz yoluyla büyük bir ordu getirmeleri",
  "İtalya ile savaşmadan antlaşma imzalamaları", "Bölgeyi kısa sürede terk etmeleri"],
 "A", "Kuvvetlerin büyük çoğunluğu yerel gönüllülerdir; bu, halkın örgütlenmesini gösterir.", "%80 yerel gönüllü → halkı örgütleme.", "Cevap: yerel halkı örgütleme.",
 {"B": "Deniz yolu kapalıydı; asker azdı.", "C": "Savaşmışlardır.", "D": "Bölgede savaşmışlardır."},
 beceri="grafik yorumlama", mantik="S1", gorsel="gorseller/5.png", cizim=ciz("pasta grafik", "Yerel gönüllüler %80, Osmanlı askerleri %20 (temsilî).", "matplotlib")))

# 6 K13 öğrenci kartları Karlsbad · orta
b, hh = G.kartlar([("Elif", "Mustafa Kemal, 1918'de hastalığı nedeniyle tedavi için Karlsbad'a gitmiştir.", 1),
                   ("Can", "Mustafa Kemal, Karlsbad'da tuttuğu hatıra defterine okuduklarını ve düşüncelerini yazmıştır.", 0),
                   ("Defne", "Mustafa Kemal, Karlsbad'dan döndükten sonra Çanakkale Cephesi'nde komutan olmuştur.", 3)])
G.save(g / "6.svg", b, hh)
S.append(Q(6, "görselli", "orta", "şema",
 "Öğrenciler, Mustafa Kemal'in 1918 yılında yaşadıklarıyla ilgili yukarıdaki yorumları yapmıştır.\n\n<b>Hangi öğrencilerin yorumu doğrudur?</b>",
 ["Yalnız Elif", "Elif ve Can", "Can ve Defne", "Elif, Can ve Defne"],
 "B", "Mustafa Kemal 1918'de Karlsbad'da tedavi görmüş, hatıra defteri tutmuş; dönüşte Suriye'de 7. Ordu komutanı olmuştur.", "Elif ✓, Can ✓, Defne ✗ (Çanakkale 1915'tedir).", "Cevap Elif ve Can.",
 {"A": "Can da doğrudur.", "C": "Defne yanlıştır.", "D": "Defne yanlıştır."},
 beceri="görüş değerlendirme", mantik="K13", gorsel="gorseller/6.svg", cizim=ciz("öğrenci kartları", "Üç öğrenci yorumu.")))

# 7 Tip3c Uşi · zor
S.append(Q(7, "bağlam", "zor", "metin",
 "1912 yılının sonbaharında Balkan devletleri Osmanlı Devleti'ne saldırmaya hazırlanıyordu. Bunun üzerine Osmanlı Devleti, İtalya ile Uşi Antlaşması'nı imzalayarak Trablusgarp'ı bıraktı. "
 "Mustafa Kemal de Trablusgarp'tan ayrılarak Balkan Cephesi'ne geçti.\n\n<b>Osmanlı Devleti'nin bu kararı almasının temel nedeni aşağıdakilerden hangisidir?</b>",
 ["Balkanlardaki tehlikenin başkente daha yakın ve daha büyük olması", "Trablusgarp'ta İtalyanlara karşı hiçbir başarı kazanılmamış olması",
  "İtalya'nın Balkan devletleriyle savaşa girmesi", "Mustafa Kemal'in Trablusgarp'a gitmeyi reddetmesi"],
 "A", "İki cephede birden savaşamayan devlet, başkente yakın tehlikeye öncelik vermiştir.", "Balkan saldırısı → Trablusgarp'tan vazgeçme.", "Cevap: Balkan tehlikesi.",
 {"B": "Tobruk ve Derne'de başarılar kazanılmıştır.", "C": "Metinde böyle bir bilgi yoktur.", "D": "Mustafa Kemal Trablusgarp'a gitmiştir."},
 beceri="neden-sonuç", mantik="Tip3c", baglam=True))

# 8 K12 ağaç Y-D-Y · kolay
b, hh = G.agac(["Mustafa Kemal, Çanakkale'de İtalyanlara karşı savaşmıştır.", "Liman von Sanders, Çanakkale'de 5. Ordu'nun komutanıydı.",
                "Mustafa Kemal, Kafkas Cephesi'nde Sarıkamış Harekâtı'nı yönetmiştir."])
G.save(g / "8.svg", b, hh)
S.append(Q(8, "görselli", "kolay", "şema",
 "Yukarıdaki etkinlikte her ifade doğru (D) ya da yanlış (Y) olarak değerlendirilip oklar izlenerek bir çıkışa ulaşılmaktadır.\n\n<b>Bütün ifadeleri doğru değerlendiren bir öğrenci hangi çıkışa ulaşır?</b>",
 ["2", "4", "6", "8"], "C", "Çanakkale'de İtilaf Devletleri'ne karşı savaşılmıştır; Liman von Sanders 5. Ordu komutanıdır; Sarıkamış Harekâtı'nı Enver Paşa yönetmiştir.", "Y → D → Y.", "Cevap 6. çıkış.",
 {"A": "Y1 doğru sanılmış.", "B": "Y1 doğru, Y2 yanlış sanılmış.", "D": "Y2 yanlış sanılmış."},
 beceri="bilgi değerlendirme", mantik="K12", gorsel="gorseller/8.svg", cizim=ciz("D/Y ağacı", "Üç yargı, sekiz çıkış.")))

# 9 K10 hata bulma · kolay
b, hh = G.numarali("Emre'nin notları: 1911-1912", ["Mustafa Kemal, Trablusgarp'a Mısır üzerinden gitti.", "Tobruk'ta İtalyanlara karşı başarı kazandı.",
                   "Uşi Antlaşması ile Trablusgarp İtalya'ya bırakıldı.", "Trablusgarp'tan döndükten sonra Çanakkale Cephesi'ne gitti."])
G.save(g / "9.svg", b, hh)
S.append(Q(9, "görselli", "kolay", "şema",
 "Emre, Mustafa Kemal'in 1911-1912 yıllarındaki askerlik hayatıyla ilgili yukarıdaki notları almıştır.\n\n<b>Emre'nin notlarındaki bilgi hatası hangi numaralı cümlededir?</b>",
 ["1", "2", "3", "4"], "D", "Trablusgarp'tan sonra Balkan Savaşları'na katılmıştır; Çanakkale 1915'tedir.", "4 yanlış.", "Cevap 4.",
 {"A": "Doğru bilgi.", "B": "Doğru bilgi.", "C": "Doğru bilgi."},
 beceri="hata bulma", mantik="K10", gorsel="gorseller/9.svg", cizim=ciz("numaralı not kartı", "1–4 not.")))

# 10 K4 olumsuz uzun şıklı Balkan · orta
S.append(Q(10, "uzun şıklı", "orta", "metin",
 "Balkan Savaşları (1912-1913), Mustafa Kemal'in hem askerlik hayatında hem de duygu dünyasında derin izler bırakmıştır.\n\n"
 "<b>Aşağıdakilerden hangisi Mustafa Kemal'in Balkan Savaşları sırasında yaşadığı ya da tanık olduğu gelişmeler arasında gösterilemez?</b>",
 ["Doğduğu şehir Selanik'in kaybedilmesi ve annesinin İstanbul'a göç etmek zorunda kalması",
  "Gelibolu Yarımadası'nın savunmasında Bolayır bölgesinde görev alması",
  "II. Balkan Savaşı sırasında Edirne'nin yeniden Osmanlı Devleti'ne katılmasına tanık olması",
  "Arıburnu'nda karaya çıkan İtilaf kuvvetlerine karşı 19. Tümen ile savaşması"],
 "D", "Arıburnu çıkarması 1915'te, I. Dünya Savaşı'nda olmuştur.", "Arıburnu → 1915.", "Cevap: Arıburnu.",
 {"A": "Selanik 1912'de kaybedildi.", "B": "Bolayır, Balkan Savaşları'ndadır.", "C": "Edirne 1913'te geri alındı."},
 beceri="kronolojik akıl yürütme", mantik="K4", kok_tipi="olumsuz"))

# 11 H1 yorum · kolay
S.append(Q(11, "bağlam", "kolay", "metin",
 "Defne, Mustafa Kemal'in askerlik hayatıyla ilgili bir sunum hazırlarken olgularla yorumları ayrı başlıklar altında toplamak istemektedir.\n\n"
 "<b>Aşağıdaki ifadelerden hangisini “yorum” başlığı altına yazmalıdır?</b>",
 ["Mustafa Kemal, 1915'te albaylığa yükseldi.", "Mustafa Kemal, 1911'de Trablusgarp'a gitti.",
  "Mustafa Kemal, zor anlarda soğukkanlılığını koruyabilen bir liderdi.", "Mustafa Kemal, 1918'de Yıldırım Orduları Grubu Komutanı oldu."],
 "C", "Kişilik değerlendirmesi kanıtlanabilir bir bilgi değil, yorumdur.", "C yorum; diğerleri tarih ve görev bildiren olgular.", "Cevap: soğukkanlı lider.",
 {"A": "Olgu.", "B": "Olgu.", "D": "Olgu."},
 beceri="bilgi-yorum ayırt etme", mantik="H1", baglam=True))

# 12 Tip3k analoji Arıburnu raporu · zor
S.append(Q(12, "uzun şıklı", "zor", "metin",
 "Mustafa Kemal, Arıburnu'nda yaşanan muharebeleri sonradan ayrıntılı bir rapor hâlinde yazdı. Bu raporda yapılan doğru hamleleri, karşılaşılan güçlükleri ve çıkarılması gereken dersleri kayda geçirdi.\n\n"
 "<b>Aşağıdakilerden hangisi Mustafa Kemal'in bu tutumuna en çok benzemektedir?</b>",
 ["Bir takım kaptanının, oynadıkları maçın kaydını izleyip iyi ve hatalı hareketleri not alarak sonraki maçlara bu notlarla hazırlanması",
  "Bir öğrencinin, sınav kâğıdı geri verildiğinde yanlışlarına hiç bakmadan kâğıdı çantasına koyması",
  "Bir takımın, kaybettiği maçtan sonra hiçbir değerlendirme yapmadan aynı şekilde çalışmaya devam etmesi",
  "Bir öğrencinin, proje sunumundan sonra öğretmeninin önerilerini dinlemeden sınıftan ayrılması"],
 "A", "Yaşananları kayda geçirip ders çıkarmak ve geleceğe hazırlanmak.", "Rapor + ders çıkarma = maç kaydını inceleyen kaptan.", "Cevap: kaptan örneği.",
 {"B": "Hatalardan ders çıkarılmıyor.", "C": "Değerlendirme yok.", "D": "Geri bildirim dinlenmiyor."},
 beceri="benzerlik kurma", mantik="Tip3k"))

# 13 K5 Venn Sofya – Pikardi · zor
b, hh = G.venn("Sofya", "Pikardi", ["1913-1914", "Askerî ataşelik"], ["?"], ["1910", "Manevraları izleme"])
G.save(g / "13.svg", b, hh)
S.append(Q(13, "görselli", "zor", "şema",
 "Yukarıdaki şemada Mustafa Kemal'in yurt dışında bulunduğu iki göreve ait bazı bilgiler verilmiş, iki görevin ortak özelliği “?” ile boş bırakılmıştır.\n\n<b>“?” yerine aşağıdakilerden hangisi yazılabilir?</b>",
 ["Yabancı bir ülkede gözlem yaparak tecrübe kazandığı görevler olması", "Savaş sırasında cephede bulunduğu görevler olması",
  "General rütbesindeyken üstlendiği görevler olması", "Osmanlı toprakları içinde yürüttüğü görevler olması"],
 "A", "Sofya'da Bulgaristan'ı, Pikardi'de Fransız ordusunu gözlemlemiştir.", "Ortak: yurt dışında gözlem.", "Cevap: gözlem ve tecrübe.",
 {"B": "İkisi de cephe görevi değildir.", "C": "Generallik 1916'dadır.", "D": "İkisi de yurt dışındadır."},
 beceri="karşılaştırma", mantik="K5", gorsel="gorseller/13.svg", cizim=ciz("Venn şeması", "İki küme, ortak alan '?'.")))

# 14 K6 unvan-olay eşleştirme · zor
b, hh = G.eslestir([("I", "Kurmay yüzbaşı"), ("II", "Anafartalar Kahramanı"), ("III", "Paşa"), ("IV", "Yıldırım Orduları Grubu Komutanı")],
                   [("a", "1916'da generalliğe yükselmesi"), ("b", "1905'te Harp Akademisini bitirmesi"),
                    ("c", "1918'de Suriye'de, Mondros'tan sonra"), ("d", "1915'te Çanakkale'deki başarıları")], "Rütbe / Unvan", "Kazanıldığı durum")
G.save(g / "14.svg", b, hh)
S.append(Q(14, "görselli", "zor", "şema",
 "Yukarıda Mustafa Kemal'in askerlik hayatında aldığı bazı rütbe ve unvanlar ile bunları kazandığı durumlar karışık olarak verilmiştir.\n\n<b>Rütbe ve unvanlar ile durumlar doğru eşleştirildiğinde aşağıdakilerden hangisi elde edilir?</b>",
 ["I-b, II-d, III-a, IV-c", "I-d, II-b, III-a, IV-c", "I-b, II-a, III-d, IV-c", "I-b, II-d, III-c, IV-a"],
 "A", "Harp Akademisi mezuniyeti kurmay yüzbaşılık, Çanakkale Anafartalar Kahramanı unvanı, generallik paşalık, 1918 Yıldırım Orduları komutanlığıdır.", "I-b, II-d, III-a, IV-c.", "Cevap I-b, II-d, III-a, IV-c.",
 {"B": "Kurmay yüzbaşı ile Anafartalar karıştırılmış.", "C": "Anafartalar ile paşalık karıştırılmış.", "D": "Paşalık ile Yıldırım Orduları karıştırılmış."},
 beceri="eşleştirme", mantik="K6", gorsel="gorseller/14.svg", cizim=ciz("eşleştirme tablosu", "Dört rütbe/unvan, dört durum.")))

for n, hd in [(7, "B"), (12, "B"), (13, "B"), (14, "D")]: tasi(S[n - 1], hd)
set_yaz(KL, KZ[0], KZ[1], 5, S, eski=True)
