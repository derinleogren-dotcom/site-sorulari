import sys, os; sys.path.insert(0, "/home/claude/fw/standart/araclar"); sys.path.insert(0, "/mnt/project-files/gorseller/inkilap/8")
from hv import *
import gkit as G
import ink_ortak as I
import importlib.util
spec = importlib.util.spec_from_file_location("v814", "/mnt/project-files/gorseller/inkilap/8/ITA.8.1.4/sahneler.py"); V = importlib.util.module_from_spec(spec); spec.loader.exec_module(V)
KL = "ITA814/T12"; g = KOK / KL / "gorseller"; g.mkdir(parents=True, exist_ok=True)
os.environ["VK_SVG"] = "0"
def kay(s, n): s.kaydet(str(g / str(n)), png_genislik=1600); return f"gorseller/{n}.png"
S = []
KZ = ("İTA.8.1.4", "Mustafa Kemal'in Askerlik Hayatı ve Kişilik Özellikleri")
import matplotlib; matplotlib.use("Agg"); import matplotlib.pyplot as plt


# 1 K3 Trakya haritası · orta
h = I.Harita((25.6, 39.9, 29.6, 42.2), 1600).kara()
for (lo, la), r in (((26.56, 41.68), "1"), ((27.51, 40.98), "2"), ((28.98, 41.01), "3"), ((26.75, 40.52), "4")):
    x, y = h.xy(lo, la); h.ham(I.halka_yazi(x, y, r, r=60, fs=56))
s = h.sahne(0)
S.append(Q(1, "görselli", "orta", "resim",
 "Yukarıdaki haritada Trakya'daki bazı yerler numaralarla gösterilmiştir. Mustafa Kemal, 1915 başında komutanı olduğu 19. Tümen'i bir şehirde kurmuş; daha önce I. Balkan Savaşı sırasında ise Gelibolu Yarımadası'nın girişindeki bir yerde kolordu kurmayı olarak görev yapmıştır.\n\n"
 "<b>19. Tümen'in kurulduğu şehir ile Mustafa Kemal'in Balkan Savaşı'nda görev yaptığı yer haritada sırasıyla hangi numaralarla gösterilmiştir?</b>",
 ["2 – 4", "4 – 2", "1 – 4", "3 – 1"],
 "A", "19. Tümen Tekirdağ'da (2) kurulmuş; Balkan Savaşı'nda Bolayır'da (4) görev yapmıştır.", "Tekirdağ = 2, Bolayır = 4.", "Cevap 2 – 4.",
 {"B": "Sıra ters verilmiştir.", "C": "1 Edirne'dir.", "D": "3 İstanbul, 1 Edirne'dir."},
 beceri="harita okuma", mantik="K3", gorsel=kay(s, 1), cizim=ciz("harita", "Trakya kara haritası; dört numaralı halka.", "Claude (vektorkit harita)")))

# 2 K2 1909 kongresi ordu-siyaset · orta
S.append(Q(2, "bağlam", "orta", "metin",
 "Mustafa Kemal, 1909'da Selanik'te yapılan İttihat ve Terakki Cemiyeti kongresinde, subayların siyasetle uğraşmasının orduyu zayıflatacağını söyledi. Ordunun siyasetten uzak durarak yalnızca askerlik göreviyle ilgilenmesi gerektiğini savundu.\n\n"
 "<b>Bu görüş Mustafa Kemal'in hangi özelliğini en açık biçimde yansıtır?</b>",
 ["Ordunun güçlü ve tarafsız olmasını önemseyen ilkeli bir asker olması", "Askerlerin siyasette daha etkili olmasını istemesi",
  "Askerlik mesleğini bırakmayı düşünmesi", "Cemiyetin bütün kararlarını sorgulamadan desteklemesi"],
 "A", "Ordunun siyasetten uzak tutulmasını savunmak, güçlü ve tarafsız ordu anlayışıdır.", "Subay–siyaset ayrımı → ilkeli asker.", "Cevap: ordunun tarafsızlığını önemsemesi.",
 {"B": "Görüşün tersidir.", "C": "Metinde yoktur.", "D": "Görüşünü açıkça savunmuştur."},
 beceri="kişilik özelliği çıkarımı", mantik="K2", baglam=True))

# 3 K7 olay kartları 1905-1918 · kolay
b, hh = G.olay_kartlari(["Conkbayırı'nda saldırıyı yönetti.", "Şam'daki 5. Ordu'ya atandı.", "Halep'in kuzeyinde savunma hattı kurdu.",
                         "Sofya'da askerî ataşe oldu.", "Tobruk'ta İtalyanlara karşı başarı kazandı."])
G.save(g / "3.svg", b, hh)
S.append(Q(3, "görselli", "kolay", "şema",
 "Yukarıdaki kartlarda Mustafa Kemal'in askerlik hayatına ait bazı gelişmeler karışık olarak verilmiştir.\n\n<b>Bu gelişmelerin oluş sırası aşağıdakilerden hangisidir?</b>",
 ["II - V - IV - I - III", "II - IV - V - I - III", "V - II - IV - I - III", "II - V - I - IV - III"],
 "A", "Şam 1905, Tobruk 1911, Sofya 1913, Conkbayırı 1915, Halep 1918.", "II → V → IV → I → III.", "Cevap II - V - IV - I - III.",
 {"B": "Tobruk Sofya'dan öncedir.", "C": "Şam ilk görevdir.", "D": "Sofya Conkbayırı'ndan öncedir."},
 beceri="kronoloji", mantik="K7", gorsel="gorseller/3.svg", cizim=ciz("olay kartları", "Beş numaralı kart.")))

# 4 K1 öncüllü Vatan ve Hürriyet · zor
S.append(Q(4, "öncüllü", "zor", "metin",
 "Mustafa Kemal, 1906'da Şam'da görevliyken arkadaşlarıyla birlikte Vatan ve Hürriyet Cemiyeti'ni kurdu. Cemiyet, yönetimdeki baskılara karşı çıkıyor ve meşrutiyet yönetiminin yeniden kurulmasını istiyordu. Mustafa Kemal daha sonra cemiyetin Selanik'te de şubesini açtı.\n\n"
 "<b>Bu bilgilere göre aşağıdaki yargılardan hangilerine ulaşılabilir?</b>\n\n"
 "I. Mustafa Kemal genç yaşta ülke yönetimiyle ilgili düşünceler geliştirmiştir.\n"
 "II. Cemiyet, padişahın yetkilerinin artırılmasını amaçlamıştır.\n"
 "III. Mustafa Kemal fikirlerini yaymak için örgütlenmeye önem vermiştir.",
 ["Yalnız I", "I ve II", "I ve III", "II ve III"],
 "C", "Cemiyet kurmak ve meşrutiyet istemek yönetim düşüncesi (I), şube açmak örgütlenme (III); meşrutiyet padişahın yetkisini sınırlar (II ✗).", "I ✓, II ✗, III ✓.", "Cevap I ve III.",
 {"A": "III de doğrudur.", "B": "II yanlıştır.", "D": "II yanlıştır."},
 beceri="çıkarım", mantik="K1", kok_tipi="öncüllü"))

# 5 S1 1915 görev çizelgesi · orta
fig, ax = plt.subplots(figsize=(6.0, 3.0), dpi=280)
gv = [("19. Tümen'in\nkurulması", 0.65, 2.0), ("19. Tümen\nKomutanlığı", 2.0, 7.25), ("Anafartalar Grubu\nKomutanlığı", 7.25, 11.4)]
for i, (ad, b0, b1) in enumerate(gv):
    ax.barh(len(gv) - 1 - i, b1 - b0, left=b0, color=["#9bbb59", "#5b7db1", "#c0504d"][i], height=0.55)
ax.set_yticks(range(len(gv))); ax.set_yticklabels([x[0] for x in gv][::-1], fontsize=12.5)
ay = ["Oca", "Şub", "Mar", "Nis", "May", "Haz", "Tem", "Ağu", "Eyl", "Eki", "Kas", "Ara"]
ax.set_xticks([i + 0.5 for i in range(12)]); ax.set_xticklabels(ay, fontsize=11.5); ax.set_xlim(0, 12); ax.grid(axis="x", color="#ddd", lw=.8); ax.set_axisbelow(True)
[ax.spines[k].set_visible(False) for k in ("top", "right")]
ax.set_title("Mustafa Kemal'in 1915 yılındaki görevleri (yaklaşık)", fontsize=12)
fig.savefig(g / "5.png", bbox_inches="tight"); plt.close(fig)
S.append(Q(5, "grafikli", "orta", "grafik",
 "Yukarıdaki grafikte Mustafa Kemal'in 1915 yılındaki görevleri aylara göre yaklaşık olarak gösterilmiştir. Mustafa Kemal, 1 Haziran 1915'te albay rütbesine yükselmiştir.\n\n"
 "<b>Grafiğe göre Mustafa Kemal albay rütbesine yükseldiğinde hangi görevi yürütmektedir?</b>",
 ["Arıburnu'nda 19. Tümen Komutanlığı", "Anafartalar Grubu Komutanlığı", "Tekirdağ'da 19. Tümen'in kuruluş çalışmaları", "Sofya'da askerî ataşelik"],
 "A", "Haziran ayı 19. Tümen Komutanlığı (Arıburnu) çubuğunun içindedir.", "Haziran → mavi çubuk.", "Cevap: 19. Tümen Komutanlığı.",
 {"B": "Ağustos'ta başlamıştır.", "C": "Mart başında bitmiştir.", "D": "1915 başında sona ermiştir; grafikte yoktur."},
 beceri="grafik yorumlama", mantik="S1", gorsel="gorseller/5.png", cizim=ciz("yatay zaman çubukları", "1915'teki üç görev, aylar.", "matplotlib")))

# 6 K13 kartlar Almanya gezisi · kolay
b, hh = G.kartlar([("Elif", "Mustafa Kemal, 1917'de Veliaht Vahdettin'in Almanya gezisine katılmıştır.", 1),
                   ("Can", "Mustafa Kemal, gezi sırasında Alman cephesini yerinde görmek istemiştir.", 0),
                   ("Defne", "Mustafa Kemal, gezinin sonunda Almanya'nın savaşı kesin olarak kazanacağını söylemiştir.", 3)])
G.save(g / "6.svg", b, hh)
S.append(Q(6, "görselli", "kolay", "şema",
 "Öğrenciler, Mustafa Kemal'in 1917'deki Almanya gezisiyle ilgili yukarıdaki bilgileri paylaşmıştır.\n\n<b>Hangi öğrencilerin paylaştığı bilgi doğrudur?</b>",
 ["Yalnız Elif", "Elif ve Can", "Elif ve Defne", "Can ve Defne"],
 "B", "Geziye katılmış, cepheyi görmek istemiş; Almanya'nın savaşı kaybedeceği kanısına varmıştır.", "Elif ✓, Can ✓, Defne ✗.", "Cevap Elif ve Can.",
 {"A": "Can da doğrudur.", "C": "Defne yanlıştır.", "D": "Defne yanlıştır."},
 beceri="görüş değerlendirme", mantik="K13", gorsel="gorseller/6.svg", cizim=ciz("öğrenci kartları", "Üç öğrenci bilgisi.")))

# 7 Tip3c Çanakkale sonrası tanınma · zor
S.append(Q(7, "bağlam", "zor", "metin",
 "Mustafa Kemal'in Arıburnu, Conkbayırı ve Anafartalar'da kazandığı başarılar dönemin gazetelerinde yer aldı. Cepheden dönen askerler de onun cesaretini ve yönetim becerisini anlattı. Mustafa Kemal, kısa sürede “Anafartalar Kahramanı” olarak anılmaya başlandı.\n\n"
 "<b>Bu gelişmelerin Mustafa Kemal açısından en önemli sonucu aşağıdakilerden hangisidir?</b>",
 ["Ordu ve halk arasında tanınarak güven duyulan bir komutan hâline gelmesi", "Askerlikten ayrılarak hemen siyasete atılması",
  "Savaşın geri kalanında hiçbir cephede görev almaması", "Yabancı bir ülkeye askerî ataşe olarak gönderilmesi"],
 "A", "Başarıların duyulması ona ordu ve halk nezdinde itibar ve güven kazandırmıştır.", "Gazete + askerler + unvan → tanınma ve güven.", "Cevap: tanınan ve güvenilen komutan olması.",
 {"B": "Askerliği sürdürmüştür.", "C": "1916'da Kafkas Cephesi'ne gitmiştir.", "D": "Ataşelik Çanakkale'den öncedir."},
 beceri="neden-sonuç", mantik="Tip3c", baglam=True))

# 8 K12 ağaç D-Y-Y · orta
b, hh = G.agac(["Hareket Ordusu, 31 Mart Olayı'nı bastırmıştır.", "Mustafa Kemal, Sofya'ya general rütbesiyle atanmıştır.",
                "Mustafa Kemal, Karlsbad'a cephede görev yapmak için gitmiştir."])
G.save(g / "8.svg", b, hh)
S.append(Q(8, "görselli", "orta", "şema",
 "Yukarıdaki etkinlikte her ifade doğru (D) ya da yanlış (Y) olarak değerlendirilip oklar izlenerek bir çıkışa ulaşılmaktadır.\n\n<b>Bütün ifadeleri doğru değerlendiren bir öğrenci hangi çıkışa ulaşır?</b>",
 ["2", "4", "5", "6"], "B", "Hareket Ordusu 31 Mart'ı bastırmıştır; Sofya'ya binbaşı rütbesiyle atanmış, orada yarbay olmuştur; Karlsbad'a tedavi için gitmiştir.", "D → Y → Y.", "Cevap 4. çıkış.",
 {"A": "Y3 doğru sanılmış.", "C": "Y1 yanlış sanılmış.", "D": "Y1 yanlış, Y2 doğru sanılmış."},
 beceri="bilgi değerlendirme", mantik="K12", gorsel="gorseller/8.svg", cizim=ciz("D/Y ağacı", "Üç yargı, sekiz çıkış.")))

# 9 K9 D/Y Halep notları · kolay
b, hh = G.numarali("Zeynep'in notları: 1918 sonbaharı", ["7. Ordu Komutanı olarak Filistin'den geri çekilen birliklerle Halep'e ulaştı.", "Halep'i İngilizlere karşı sonuna kadar elde tuttu.",
                   "Halep'in kuzeyinde yeni bir savunma hattı kurdu.", "Mondros'tan sonra Yıldırım Orduları Grubu Komutanı oldu."])
G.save(g / "9.svg", b, hh)
S.append(Q(9, "görselli", "kolay", "şema",
 "Zeynep, Mustafa Kemal'in 1918 sonbaharındaki görevleriyle ilgili yukarıdaki notları almıştır.\n\n<b>Notlar sırasıyla doğru (D) ya da yanlış (Y) olarak değerlendirildiğinde aşağıdakilerden hangisi elde edilir?</b>",
 ["D, Y, D, D", "D, D, D, D", "D, Y, Y, D", "Y, Y, D, D"],
 "A", "Halep Ekim 1918'de İngilizlerin eline geçmiş, Mustafa Kemal şehrin kuzeyinde hat kurmuştur; diğerleri doğrudur.", "D, Y, D, D.", "Cevap D, Y, D, D.",
 {"B": "2. not yanlıştır.", "C": "3. not doğrudur.", "D": "1. not doğrudur."},
 beceri="bilgi değerlendirme", mantik="K9", gorsel="gorseller/9.svg", cizim=ciz("numaralı not kartı", "1–4 not.")))

# 10 K4 olumsuz uzun şıklı ileri görüşlülük · zor
S.append(Q(10, "uzun şıklı", "zor", "metin",
 "İleri görüşlülük, olayların gelecekte nasıl gelişeceğini önceden kestirebilmektir.\n\n"
 "<b>Aşağıdakilerden hangisi Mustafa Kemal'in ileri görüşlülüğüne örnek gösterilemez?</b>",
 ["Conkbayırı'nda göğsüne şarapnel parçası isabet etmesine rağmen saldırıyı yönetmeyi sürdürerek askerlerine cesaret vermesi",
  "1917'de Alman cephesini inceledikten sonra Almanya'nın savaşı kaybedeceğini önceden kestirmesi",
  "Osmanlı Devleti'nin I. Dünya Savaşı'na Almanya'nın yanında girmesinin ağır sonuçlar doğurabileceğini önceden belirtmesi",
  "Gelibolu Yarımadası'nda düşmanın çıkarma yapabileceği yerleri önceden tahmin ederek birliklerini buna göre hazırlaması"],
 "A", "Conkbayırı olayı cesaret ve soğukkanlılıktır; diğerleri geleceği kestirme örnekleridir.", "A cesaret.", "Cevap: Conkbayırı'nda saldırıyı sürdürmesi.",
 {"B": "Öngörüdür.", "C": "Öngörüdür.", "D": "Öngörüdür."},
 beceri="kavram-olay ilişkisi", mantik="K4", kok_tipi="olumsuz"))

# 11 H1 yüzyıl-çeyrek şeridi · kolay
fig, ax = plt.subplots(figsize=(6.0, 2.0), dpi=280)
renk = ["#dfe8f5", "#c7d6ee", "#f5e3d6", "#eecdb6"]
for i, b0 in enumerate([1876, 1901, 1926, 1951][:0] or []): pass
dil = [(1851, 1875, "19. yy\n3. çeyrek"), (1876, 1900, "19. yy\n4. çeyrek"), (1901, 1925, "20. yy\n1. çeyrek"), (1926, 1950, "20. yy\n2. çeyrek")]
for i, (b0, b1, t) in enumerate(dil):
    ax.add_patch(plt.Rectangle((b0, 0), b1 - b0 + 1, 1, color=renk[i])); ax.text((b0 + b1 + 1) / 2, 0.5, t, ha="center", va="center", fontsize=13)
ax.set_xlim(1851, 1951); ax.set_ylim(0, 1); ax.set_yticks([]); ax.set_xticks([1851, 1876, 1901, 1926, 1951]); ax.tick_params(axis="x", labelsize=10.5)
[ax.spines[k].set_visible(False) for k in ("top", "right", "left")]
ax.set_title("Yüzyıl ve çeyrek şeridi", fontsize=12)
fig.savefig(g / "11.png", bbox_inches="tight"); plt.close(fig)
S.append(Q(11, "görselli", "kolay", "grafik",
 "Yukarıdaki şeritte bazı yüzyılların çeyrekleri gösterilmiştir. Mustafa Kemal, İtalya'nın saldırısı üzerine 1911 yılında Trablusgarp'a gitmiştir.\n\n<b>Mustafa Kemal'in Trablusgarp'a gittiği yıl şeritteki hangi dilimde yer alır?</b>",
 ["20. yüzyılın 1. çeyreği", "19. yüzyılın 4. çeyreği", "20. yüzyılın 2. çeyreği", "19. yüzyılın 3. çeyreği"],
 "A", "1901–1925 arası 20. yüzyılın ilk çeyreğidir; 1911 bu aralıktadır.", "1911 ∈ 1901–1925.", "Cevap: 20. yüzyılın 1. çeyreği.",
 {"B": "1876–1900'dür.", "C": "1926–1950'dir.", "D": "1851–1875'tir."},
 beceri="zaman kavramları", mantik="H1", gorsel="gorseller/11.png", cizim=ciz("zaman şeridi", "Dört çeyrek dilimi.", "matplotlib")))

# 12 Tip3k analoji göz yarası · zor
S.append(Q(12, "uzun şıklı", "zor", "metin",
 "Mustafa Kemal, Trablusgarp'ta görev yaparken gözünden rahatsızlanarak bir süre hastanede tedavi gördü. Tedavisi biter bitmez cepheye dönerek görevini sürdürdü.\n\n"
 "<b>Aşağıdakilerden hangisi Mustafa Kemal'in bu davranışına en çok benzemektedir?</b>",
 ["Maçta sakatlanan bir takım kaptanının, kısa bir tedavinin ardından takımını yalnız bırakmamak için yeniden sahaya dönmesi",
  "Hafif bir sakatlık geçiren bir oyuncunun, sezonun geri kalanında takımından tamamen ayrılması",
  "Bir oyuncunun, takımı kaybetmeye başlayınca sakatlık bahanesiyle oyundan çıkması",
  "Bir antrenörün, sakat oyuncularını tedavi ettirmeden maça çıkarması"],
 "A", "Engel ortadan kalkar kalkmaz görevine dönmek görev bağlılığıdır.", "Tedavi → hemen cepheye dönüş ↔ tedavi → sahaya dönüş.", "Cevap: sahaya dönen kaptan.",
 {"B": "Görev bırakılmaktadır.", "C": "Sorumluluktan kaçmadır.", "D": "Benzerlik yoktur."},
 beceri="benzerlik kurma", mantik="Tip3k"))

# 13 K5 Venn Hareket Ordusu – Yıldırım · orta
b, hh = G.venn("Hareket Ordusu", "Yıldırım Orduları", ["1909", "Kurmay başkanlığı"], ["?"], ["1918", "Komutanlık"])
G.save(g / "13.svg", b, hh)
S.append(Q(13, "görselli", "orta", "şema",
 "Yukarıdaki şemada Mustafa Kemal'in görev aldığı iki askerî birlikle ilgili bazı bilgiler verilmiş, iki birliğin ortak özelliği “?” ile boş bırakılmıştır.\n\n<b>“?” yerine aşağıdakilerden hangisi yazılabilir?</b>",
 ["Mustafa Kemal'in üst düzey görev üstlendiği birlikler olması", "I. Dünya Savaşı sırasında kurulmuş olması",
  "Mustafa Kemal'in komutan olarak yönettiği birlikler olması", "İngilizlere karşı savaşmak için kurulmuş olması"],
 "A", "Hareket Ordusu'nda kurmay başkanı, Yıldırım Orduları Grubu'nda komutan olarak üst düzey görev almıştır.", "Ortak: üst düzey görev.", "Cevap: üst düzey görev üstlendiği birlikler.",
 {"B": "Hareket Ordusu 1909'dadır.", "C": "Hareket Ordusu'nda kurmay başkanıdır.", "D": "Hareket Ordusu 31 Mart için kurulmuştur."},
 beceri="karşılaştırma", mantik="K5", gorsel="gorseller/13.svg", cizim=ciz("Venn şeması", "İki küme, ortak alan '?'.")))

# 14 K6 kişi-ilişki eşleştirme · kolay
b, hh = G.eslestir([("I", "Liman von Sanders"), ("II", "Falkenhayn"), ("III", "Enver Paşa"), ("IV", "Vahdettin")],
                   [("a", "1917 Almanya gezisindeki veliaht"), ("b", "1918'de Yıldırım komutanlığını devreden"),
                    ("c", "Planları raporla eleştirilen Alman general"), ("d", "Sarıkamış Harekâtı'nı yöneten komutan")], "Kişi", "Açıklama")
G.save(g / "14.svg", b, hh)
S.append(Q(14, "görselli", "kolay", "şema",
 "Yukarıda bazı kişiler ile bu kişilerin Mustafa Kemal'in askerlik hayatıyla ilişkileri karışık olarak verilmiştir.\n\n<b>Kişiler ile açıklamalar doğru eşleştirildiğinde aşağıdakilerden hangisi elde edilir?</b>",
 ["I-b, II-c, III-d, IV-a", "I-c, II-b, III-d, IV-a", "I-b, II-d, III-c, IV-a", "I-a, II-c, III-d, IV-b"],
 "A", "Liman von Sanders Yıldırım'ı devretti, Falkenhayn eleştirilen Alman general, Enver Sarıkamış, Vahdettin Almanya gezisi.", "I-b, II-c, III-d, IV-a.", "Cevap I-b, II-c, III-d, IV-a.",
 {"B": "İki Alman general karıştırılmış.", "C": "Falkenhayn ile Enver karıştırılmış.", "D": "Liman von Sanders ile Vahdettin karıştırılmış."},
 beceri="eşleştirme", mantik="K6", gorsel="gorseller/14.svg", cizim=ciz("eşleştirme tablosu", "Dört kişi, dört açıklama.")))

for n, hd in [(3, "B"), (9, "B"), (1, "C"), (5, "C"), (10, "D"), (12, "D"), (14, "D")]: tasi(S[n - 1], hd)
set_yaz(KL, KZ[0], KZ[1], 12, S, eski=True)
