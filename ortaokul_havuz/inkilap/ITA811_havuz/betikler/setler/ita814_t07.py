import sys, os; sys.path.insert(0, "/home/claude/fw/standart/araclar"); sys.path.insert(0, "/mnt/project-files/gorseller/inkilap/8")
from hv import *
import gkit as G
import ink_ortak as I
import importlib.util
spec = importlib.util.spec_from_file_location("v814", "/mnt/project-files/gorseller/inkilap/8/ITA.8.1.4/sahneler.py"); V = importlib.util.module_from_spec(spec); spec.loader.exec_module(V)
KL = "ITA814/T07"; g = KOK / KL / "gorseller"; g.mkdir(parents=True, exist_ok=True)
os.environ["VK_SVG"] = "0"
def kay(s, n): s.kaydet(str(g / str(n)), png_genislik=1600); return f"gorseller/{n}.png"
S = []
KZ = ("İTA.8.1.4", "Mustafa Kemal'in Askerlik Hayatı ve Kişilik Özellikleri")
import matplotlib; matplotlib.use("Agg"); import matplotlib.pyplot as plt


# 1 K8 kavram liderlik · kolay
b, hh = G.kavram("Mustafa Kemal'in liderliği", ["Conkbayırı'nda saldırıyı en önde yönetmesi", "Trablusgarp'ta yerel halkı örgütlemesi", "?"])
G.save(g / "1.svg", b, hh)
S.append(Q(1, "görselli", "kolay", "şema",
 "Yukarıdaki kavram haritasında Mustafa Kemal'in askerlik hayatında liderlik özelliğini gösteren bazı olaylar verilmiş, bir dal “?” ile boş bırakılmıştır.\n\n<b>“?” yerine aşağıdakilerden hangisi yazılabilir?</b>",
 ["Dağılma tehlikesi yaşayan kuvvetleri toplayarak Halep'in kuzeyinde savunma hattı kurması", "Savaş sırasında cepheden uzak bir görevi tercih etmesi",
  "Önemli kararları her zaman başkalarına bırakması", "Askerlerinin sorunlarıyla hiç ilgilenmemesi"],
 "A", "Zor anda birlikleri toplayıp yönetmek liderliktir.", "Liderlik örneği → Halep savunma hattı.", "Cevap: Halep savunma hattı.",
 {"B": "Cepheye gitmek istemiştir.", "C": "Sorumluluk üstlenmiştir.", "D": "Liderliğe aykırıdır."},
 beceri="kavram-olay ilişkisi", mantik="K8", gorsel="gorseller/1.svg", cizim=ciz("kavram haritası", "Merkez ve üç dal; biri '?'.")))

# 2 K3 Kafkas haritası · zor
h = I.Harita((38.3, 37.2, 45.2, 41.6), 1600).kara()
for (lo, la), r, (dx, dy) in (((42.59, 40.33), "1", (0, 0)), ((41.27, 39.90), "2", (0, 0)), ((41.49, 38.74), "3", (-150, -60)), ((42.11, 38.40), "4", (60, 150))):
    x, y = h.xy(lo, la)
    if dx or dy: h.ham(f'<line x1="{x:.1f}" y1="{y:.1f}" x2="{x+dx:.1f}" y2="{y+dy:.1f}" stroke="#7a1f3d" stroke-width="5"/><circle cx="{x:.1f}" cy="{y:.1f}" r="12" fill="#7a1f3d"/>')
    h.ham(I.halka_yazi(x + dx, y + dy, r, r=70, fs=66))
s = h.sahne(0)
S.append(Q(2, "görselli", "zor", "resim",
 "Yukarıdaki haritada Doğu Anadolu'daki bazı şehirler numaralarla gösterilmiştir. Mustafa Kemal, 1916'da Kafkas Cephesi'nde komutasındaki birliklerle Ruslar tarafından işgal edilen iki şehri geri almıştır.\n\n"
 "<b>Mustafa Kemal'in geri aldığı şehirler haritada hangi numaralarla gösterilmiştir?</b>",
 ["3 ve 4", "1 ve 2", "2 ve 3", "1 ve 4"],
 "A", "Muş (3) ve Bitlis (4) Van Gölü'nün batısındadır; 1 Sarıkamış, 2 Erzurum'dur.", "Muş ve Bitlis → güneydeki 3 ve 4.", "Cevap 3 ve 4.",
 {"B": "Sarıkamış ve Erzurum'dur.", "C": "2 Erzurum'dur.", "D": "1 Sarıkamış'tır."},
 beceri="harita okuma", mantik="K3", gorsel=kay(s, 2), cizim=ciz("harita", "Doğu Anadolu kara haritası; dört numaralı halka.", "Claude (vektorkit harita)")))

# 3 K7 olay kartları 1917-1918 · zor
b, hh = G.olay_kartlari(["Mondros Ateşkes Antlaşması imzalandı.", "Veliaht Vahdettin ile Almanya'ya gitti.", "Tedavi için Karlsbad'a gitti.",
                         "İstanbul'a döndü ve Boğaz'daki İtilaf donanmasını gördü.", "Yıldırım Orduları Grubu Komutanı oldu."])
G.save(g / "3.svg", b, hh)
S.append(Q(3, "görselli", "zor", "şema",
 "Yukarıdaki kartlarda 1917 sonu ile 1918 yılı arasında yaşanan ve Mustafa Kemal'in hayatıyla ilgili bazı gelişmeler karışık olarak verilmiştir.\n\n<b>Bu gelişmelerin oluş sırası aşağıdakilerden hangisidir?</b>",
 ["II - III - I - V - IV", "III - II - I - V - IV", "II - III - V - I - IV", "II - I - III - V - IV"],
 "A", "Almanya gezisi (Aralık 1917), Karlsbad (Haziran-Temmuz 1918), Mondros (30 Ekim), Yıldırım (31 Ekim), İstanbul'a dönüş (13 Kasım 1918).", "II → III → I → V → IV.", "Cevap II - III - I - V - IV.",
 {"B": "Almanya gezisi Karlsbad'dan öncedir.", "C": "Yıldırım komutanlığı Mondros'tan sonradır.", "D": "Karlsbad Mondros'tan öncedir."},
 beceri="kronoloji", mantik="K7", gorsel="gorseller/3.svg", cizim=ciz("olay kartları", "Beş olay kartı (I–V).")))

# 4 K1 öncüllü Şam · orta
S.append(Q(4, "öncüllü", "orta", "metin",
 "Mustafa Kemal, 1905-1907 yıllarında Şam'da görev yaparken bazı görevlilerin yetkilerini kötüye kullanarak halka haksızlık yaptığını gördü. Bu davranışları onaylamadı ve rahatsızlığını çevresine açıkça dile getirdi.\n\n"
 "Bu metne göre Mustafa Kemal ile ilgili\nI. Adalete önem vermiştir.\nII. Düşüncelerini açıkça ifade etmiştir.\nIII. Haksızlıklar karşısında kayıtsız kalmıştır.\n\n<b>yargılarından hangilerine ulaşılabilir?</b>",
 ["Yalnız I", "I ve II", "II ve III", "I, II ve III"],
 "B", "Haksızlığı onaylamamak adalete önem vermek, rahatsızlığını dile getirmek açık sözlülüktür; III metnin tersidir.", "I ✓, II ✓, III ✗.", "Cevap I ve II.",
 {"A": "II de metinde vardır.", "C": "III metnin tersidir.", "D": "III metnin tersidir."},
 beceri="çıkarım", mantik="K1", kok_tipi="öncüllü"))

# 5 S1 askerî eserler zaman grafiği · orta
fig, ax = plt.subplots(figsize=(7.4, 2.9), dpi=280)
es = [(1908, "Takımın Muharebe\nTalimi", 1), (1909, "Cumalı Ordugâhı", -1), (1912, "Bölüğün Muharebe\nTalimi", 1), (1918, "Zabit ve Kumandan\nile Hasbıhal", -1)]
ax.hlines(0, 1906.5, 1919.5, color="#555", lw=2)
for x, t, k in es: ax.plot(x, 0, "s", color="#5b7db1", ms=10); ax.text(x, 0.3 * k, t, ha="center", va="bottom" if k > 0 else "top", fontsize=11)
ax.axvspan(1911.7, 1913.6, color="#f3d1d1", alpha=.6); ax.axvspan(1914.8, 1918.9, color="#f3d1d1", alpha=.6)
ax.text(1912.65, -1.15, "Trablusgarp ve\nBalkan Savaşları", ha="center", fontsize=10, color="#9b1d3a"); ax.text(1916.85, 1.0, "I. Dünya Savaşı", ha="center", fontsize=10.5, color="#9b1d3a")
ax.set_xticks(range(1907, 1920)); ax.tick_params(axis="x", labelsize=9.5); ax.set_ylim(-1.5, 1.4); ax.set_yticks([]); [ax.spines[k].set_visible(False) for k in ("top", "right", "left")]
ax.set_title("Mustafa Kemal'in askerî konulardaki bazı eserleri (yayın yılı)", fontsize=12)
fig.savefig(g / "5.png", bbox_inches="tight"); plt.close(fig)
S.append(Q(5, "grafikli", "orta", "grafik",
 "Yukarıdaki grafikte Mustafa Kemal'in askerî konularda hazırladığı bazı eserlerin yayımlandığı yıllar gösterilmiş, savaş dönemleri renkli alanlarla belirtilmiştir.\n\n<b>Grafiğe göre aşağıdakilerden hangisi söylenebilir?</b>",
 ["Mustafa Kemal savaş yıllarında da askerî konularda eser hazırlamayı sürdürmüştür.", "Mustafa Kemal bütün eserlerini 1910'dan önce yayımlamıştır.",
  "Mustafa Kemal 1912'den sonra hiç eser yayımlamamıştır.", "Mustafa Kemal en çok eseri 1918 yılında yayımlamıştır."],
 "A", "1912 ve 1918 yayınları savaş dönemlerine denk gelir; bu, kendini ve orduyu geliştirme çabasının savaşta da sürdüğünü gösterir.", "1912 ve 1918 renkli alanlarda.", "Cevap: savaş yıllarında da eser hazırladı.",
 {"B": "1912 ve 1918 yayınları vardır.", "C": "1918'de eser yayımlamıştır.", "D": "Her yıl birer eser vardır."},
 beceri="grafik yorumlama", mantik="S1", gorsel="gorseller/5.png", cizim=ciz("zaman grafiği", "1908, 1909, 1912, 1918 eserleri; savaş dönemleri renkli.", "matplotlib")))

# 6 K13 öğrenci kartları Hareket Ordusu · kolay
b, hh = G.kartlar([("Elif", "Hareket Ordusu adını orduya Mustafa Kemal vermiştir.", 1),
                   ("Can", "Hareket Ordusu, İstanbul'dan Selanik'e gitmiştir.", 0),
                   ("Defne", "Hareket Ordusu, 31 Mart Olayı'nı bastırmıştır.", 3)])
G.save(g / "6.svg", b, hh)
S.append(Q(6, "görselli", "kolay", "şema",
 "Öğrenciler, Mustafa Kemal'in kurmay başkanı olduğu Hareket Ordusu ile ilgili yukarıdaki yorumları yapmıştır.\n\n<b>Hangi öğrencilerin yorumu doğrudur?</b>",
 ["Yalnız Elif", "Elif ve Can", "Elif ve Defne", "Elif, Can ve Defne"],
 "C", "Orduya adı Mustafa Kemal vermiş; ordu Selanik'ten İstanbul'a gelerek 31 Mart Olayı'nı bastırmıştır.", "Elif ✓, Can ✗, Defne ✓.", "Cevap Elif ve Defne.",
 {"A": "Defne de doğrudur.", "B": "Can yanlıştır.", "D": "Can yanlıştır."},
 beceri="görüş değerlendirme", mantik="K13", gorsel="gorseller/6.svg", cizim=ciz("öğrenci kartları", "Üç öğrenci yorumu.")))

# 7 Tip3c Yıldırım'ın kaldırılması · zor
S.append(Q(7, "bağlam", "zor", "metin",
 "Mondros Ateşkes Antlaşması'nın ardından Yıldırım Orduları Grubu Komutanlığına getirilen Mustafa Kemal, Adana'dan ateşkesin bazı maddelerine karşı çıkan telgraflar gönderdi. "
 "İstanbul hükûmeti 7 Kasım 1918'de Yıldırım Orduları Grubu'nu lağvetti. Mustafa Kemal ise 13 Kasım 1918'de İstanbul'a geldi.\n\n<b>Mustafa Kemal'in bu tarihte İstanbul'a gelmesinin doğrudan nedeni aşağıdakilerden hangisidir?</b>",
 ["Komuta ettiği birliğin ortadan kaldırılmasıyla Adana'daki görevinin sona ermesi", "Ateşkesin ardından Çanakkale Cephesi'nde yeniden komutan olarak görevlendirilmesi",
  "Tedavisini tamamlamak için Karlsbad'a gitmek üzere yola çıkması", "Mondros Ateşkes Antlaşması'nı Osmanlı Devleti adına imzalamak istemesi"],
 "A", "Görevi sona erince İstanbul'a dönmüştür.", "Yıldırım kaldırıldı → görev bitti → İstanbul.", "Cevap: görevinin sona ermesi.",
 {"B": "Çanakkale savaşları 1915'te bitmişti.", "C": "Karlsbad tedavisi 1918 yazındadır.", "D": "Mondros İstanbul'a gelişinden önce imzalanmıştı."},
 beceri="neden-sonuç", mantik="Tip3c", baglam=True))

# 8 K12 ağaç D-Y-D · orta
b, hh = G.agac(["Mustafa Kemal, 1918'de Karlsbad'da tedavi görmüştür.", "Mondros Ateşkes Antlaşması'nı Mustafa Kemal imzalamıştır.",
                "Mustafa Kemal, Trablusgarp'a 1911'de gitmiştir."])
G.save(g / "8.svg", b, hh)
S.append(Q(8, "görselli", "orta", "şema",
 "Yukarıdaki etkinlikte her ifade doğru (D) ya da yanlış (Y) olarak değerlendirilip oklar izlenerek bir çıkışa ulaşılmaktadır.\n\n<b>Bütün ifadeleri doğru değerlendiren bir öğrenci hangi çıkışa ulaşır?</b>",
 ["1", "3", "5", "7"], "B", "Karlsbad 1918 doğrudur; Mondros'u Osmanlı adına Rauf Bey (Orbay) imzalamıştır; Trablusgarp 1911 doğrudur.", "D → Y → D.", "Cevap 3. çıkış.",
 {"A": "Y2 doğru sanılmış.", "C": "Y1 yanlış, Y2 doğru sanılmış.", "D": "Y1 yanlış sanılmış."},
 beceri="bilgi değerlendirme", mantik="K12", gorsel="gorseller/8.svg", cizim=ciz("D/Y ağacı", "Üç yargı, sekiz çıkış.")))

# 9 K10 hata bulma Sofya · kolay
b, hh = G.numarali("Zeynep'in notları: Sofya yılları", ["1913'te Sofya'ya askerî ataşe olarak atandı.", "Bulgar meclisinin çalışmalarını izledi.",
                   "Sofya'da görevliyken yarbaylığa yükseldi.", "Sofya'dan doğrudan Kafkas Cephesi'ne gitti."])
G.save(g / "9.svg", b, hh)
S.append(Q(9, "görselli", "kolay", "şema",
 "Zeynep, Mustafa Kemal'in Sofya'daki görevi ile ilgili yukarıdaki notları almıştır.\n\n<b>Zeynep'in notlarındaki bilgi hatası hangi numaralı cümlededir?</b>",
 ["1", "2", "3", "4"], "D", "Mustafa Kemal Sofya'dan sonra Çanakkale'de 19. Tümen komutanı olmuştur; Kafkas Cephesi'ne 1916'da gitmiştir.", "4 yanlış.", "Cevap 4.",
 {"A": "Doğru bilgi.", "B": "Doğru bilgi.", "C": "Doğru bilgi."},
 beceri="hata bulma", mantik="K10", gorsel="gorseller/9.svg", cizim=ciz("numaralı not kartı", "1–4 not.")))

# 10 K4 olumsuz uzun şıklı açık sözlülük · orta
S.append(Q(10, "uzun şıklı", "orta", "metin",
 "Açık sözlülük; düşüncelerini, karşısındaki kim olursa olsun dürüstçe ve çekinmeden ifade etmektir.\n\n"
 "<b>Aşağıdakilerden hangisi Mustafa Kemal'in açık sözlü kişiliğini gösteren olaylar arasında gösterilemez?</b>",
 ["Alman komutan Falkenhayn'ın Türk kuvvetlerini kullanma biçimini raporlarında açıkça eleştirmesi",
  "Alman cephesini inceledikten sonra Almanya'nın savaşı kazanamayacağını Alman komutanlara açıkça söylemesi",
  "İskenderun'un İngilizlere teslim edilmesine karşı çıkarak itirazını hükûmete telgrafla bildirmesi",
  "Tekirdağ'da farklı yerlerden gelen birliklerle 19. Tümen'i kısa sürede kurup savaşa hazırlaması"],
 "D", "Tümeni kurup hazırlamak teşkilatçılıktır; düşüncenin çekinmeden ifadesi değildir.", "D teşkilatçılık, diğerleri açık sözlülük.", "Cevap: 19. Tümen'i kurması.",
 {"A": "Açık eleştiri.", "B": "Açıkça söyleme.", "C": "Açık itiraz."},
 beceri="kavram-olay ilişkisi", mantik="K4", kok_tipi="olumsuz"))

# 11 H1 cümle bölümü · kolay
S.append(Q(11, "bağlam", "kolay", "metin",
 "Elif, ödevinde şu cümleyi yazmıştır:\n“Mustafa Kemal 1915'te Anafartalar Grubu Komutanı oldu ve bu görev onun hayatındaki en önemli dönüm noktasıydı.”\n\n"
 "<b>Bu cümlenin “ve” bağlacından sonraki bölümü için aşağıdakilerden hangisi söylenebilir?</b>",
 ["Kişisel bir yorum içerir.", "Belgelerle kanıtlanabilen bir olgudur.", "Bir tarih bilgisini yanlış verir.", "Bir kaynağın adını belirtir."],
 "A", "“En önemli dönüm noktası” bir değerlendirmedir.", "İkinci bölüm yorum.", "Cevap: yorum içerir.",
 {"B": "Değerlendirme kanıtlanamaz.", "C": "Tarih bilgisi içermez.", "D": "Kaynak adı yoktur."},
 beceri="bilgi-yorum ayırt etme", mantik="H1", baglam=True))

# 12 Tip3k analoji Hasbıhal · zor
S.append(Q(12, "uzun şıklı", "zor", "metin",
 "Mustafa Kemal, savaşlarda ve görevlerinde edindiği tecrübeleri genç subaylara aktarmak amacıyla komutanlığın nasıl olması gerektiğini anlatan Zabit ve Kumandan ile Hasbıhal adlı eserini yazdı.\n\n"
 "<b>Aşağıdakilerden hangisi Mustafa Kemal'in bu davranışına en çok benzemektedir?</b>",
 ["Deneyimli bir öğretmenin, yıllar içinde edindiği tecrübeleri mesleğe yeni başlayan öğretmenler için bir rehber kitapta toplaması",
  "Deneyimli bir ustanın, bildiklerini kimseye öğretmeden işini tek başına sürdürmesi",
  "Bir öğrencinin, sınavda başarılı olduğu konulardaki notlarını arkadaşlarından saklaması",
  "Bir antrenörün, takımın yeni oyuncularına hiçbir açıklama yapmadan antrenmanı izlemesi"],
 "A", "Tecrübeyi yazıya dökerek yeni kuşaklara aktarmak.", "Tecrübe + yazı + genç subaylar = rehber kitap + yeni öğretmenler.", "Cevap: öğretmen rehberi.",
 {"B": "Bilgi aktarılmıyor.", "C": "Bilgi saklanıyor.", "D": "Bilgi aktarılmıyor."},
 beceri="benzerlik kurma", mantik="Tip3k"))

# 13 K5 Venn Tobruk – Arıburnu · orta
b, hh = G.venn("Tobruk", "Arıburnu", ["1911", "İtalyanlara karşı"], ["?"], ["1915", "İtilaf kuvvetlerine karşı"])
G.save(g / "13.svg", b, hh)
S.append(Q(13, "görselli", "orta", "şema",
 "Yukarıdaki şemada Mustafa Kemal'in görev aldığı iki muharebeye ait bazı bilgiler verilmiş, iki muharebenin ortak özelliği “?” ile boş bırakılmıştır.\n\n<b>“?” yerine aşağıdakilerden hangisi yazılabilir?</b>",
 ["Mustafa Kemal'in sayıca ve teknik olarak üstün bir düşmana karşı başarı kazandığı muharebeler olması", "Ruslara karşı yapılan muharebeler olması",
  "I. Dünya Savaşı içinde yapılan muharebeler olması", "Mustafa Kemal'in general rütbesindeyken yönettiği muharebeler olması"],
 "A", "Tobruk'ta İtalyanlara, Arıburnu'nda İtilaf kuvvetlerine karşı, sayıca ve teknik olarak üstün düşmana karşı başarı kazanılmıştır.", "Ortak: üstün düşmana karşı başarı.", "Cevap: üstün düşmana karşı başarı.",
 {"B": "İtalyanlar ve İtilaf kuvvetleri.", "C": "Tobruk 1911'dedir.", "D": "Generallik 1916'dadır."},
 beceri="karşılaştırma", mantik="K5", gorsel="gorseller/13.svg", cizim=ciz("Venn şeması", "İki küme, ortak alan '?'.")))

# 14 K6 yıl-olay eşleştirme · kolay
b, hh = G.eslestir([("I", "1909"), ("II", "1911"), ("III", "1913"), ("IV", "1916")],
                   [("a", "Sofya'ya askerî ataşe olarak atanma"), ("b", "Muş ve Bitlis'in geri alınması"),
                    ("c", "Hareket Ordusu'nun kurmay başkanlığı"), ("d", "Tobruk'ta İtalyanlara karşı başarı")], "Yıl", "Olay")
G.save(g / "14.svg", b, hh)
S.append(Q(14, "görselli", "kolay", "şema",
 "Yukarıda bazı yıllar ile Mustafa Kemal'in askerlik hayatındaki bazı olaylar karışık olarak verilmiştir.\n\n<b>Yıllar ile olaylar doğru eşleştirildiğinde aşağıdakilerden hangisi elde edilir?</b>",
 ["I-c, II-d, III-a, IV-b", "I-d, II-c, III-a, IV-b", "I-c, II-a, III-d, IV-b", "I-c, II-d, III-b, IV-a"],
 "A", "1909 Hareket Ordusu, 1911 Tobruk, 1913 Sofya, 1916 Muş ve Bitlis.", "I-c, II-d, III-a, IV-b.", "Cevap I-c, II-d, III-a, IV-b.",
 {"B": "1909 ile 1911 karıştırılmış.", "C": "1911 ile 1913 karıştırılmış.", "D": "1913 ile 1916 karıştırılmış."},
 beceri="kronoloji", mantik="K6", gorsel="gorseller/14.svg", cizim=ciz("eşleştirme tablosu", "Dört yıl, dört olay.")))

for n, hd in [(2, "B"), (3, "B"), (7, "C"), (12, "C"), (14, "D")]: tasi(S[n - 1], hd)
set_yaz(KL, KZ[0], KZ[1], 7, S, eski=True)
