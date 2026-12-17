import sys, os; sys.path.insert(0, "/home/claude/fw/standart/araclar"); sys.path.insert(0, "/mnt/project-files/gorseller/inkilap/8")
from hv import *
import gkit as G
import ink_ortak as I
import importlib.util
spec = importlib.util.spec_from_file_location("v813", "/mnt/project-files/gorseller/inkilap/8/ITA.8.1.3/sahneler.py"); V = importlib.util.module_from_spec(spec); spec.loader.exec_module(V)
KL = "ITA813/T02"; g = KOK / KL / "gorseller"; g.mkdir(parents=True, exist_ok=True)
os.environ["VK_SVG"] = "0"
def kay(s, n): s.kaydet(str(g / str(n)), png_genislik=1600); return f"gorseller/{n}.png"
S = []
KZ = ("İTA.8.1.3", "Mustafa Kemal'in Fikir Hayatını Etkileyen Kişiler ve Olaylar")

# 1 K2 el yazısı gazete · kolay
s = V.V02(); I.doldur(s, ["Harbiye, öğrenci gazetesi"], fs=44, kalin=True)
S.append(Q(1, "görselli", "kolay", "resim",
 "Mustafa Kemal, Harbiye'de okurken bazı sınıf arkadaşlarıyla birlikte ülkenin yönetimindeki aksaklıkları eleştiren yazılar kaleme aldı ve bunları yukarıdaki görseldekine benzer el yazısı bir gazetede topladı.\n\n"
 "<b>Bu çalışma Mustafa Kemal'in aşağıdakilerden hangisine önem verdiğini gösterir?</b>",
 ["Düşüncelerini yazıyla paylaşarak çevresini bilinçlendirmeye", "Ticaretle uğraşarak zengin olmaya", "Yalnızca askerî derslere çalışmaya", "Yabancı ülkelere yerleşmeye"],
 "A", "Mustafa Kemal gençlik yıllarında fikirlerini yazarak paylaşmış, çevresini bilinçlendirmeye çalışmıştır.", "Gazete hazırlamak → düşünceleri yaymak.", "Cevap A.",
 {"B": "İlgisiz.", "C": "Ders dışı bir faaliyettir.", "D": "İlgisiz."},
 beceri="çıkarım", mantik="K2", gorsel=kay(s, 1), cizim=ciz("sahne", "Masa üstünde el yazılı üç kâğıt, divit ve lamba; altta etiket kutusu.", "Claude (vektorkit karma)")))

# 2 K10 dört kapak · orta
b, hh = G.tablo_svg(["No", "Eser", "Yazar", "İlk yayım yılı"], [["1", "Vatan yahut Silistre", "Namık Kemal", "1873"], ["2", "Rübab-ı Şikeste", "Tevfik Fikret", "1900"],
                    ["3", "Türkçülüğün Esasları", "Ziya Gökalp", "1923"], ["4", "Türkçe Şiirler", "Mehmet Emin Yurdakul", "1899"]], colw=[40, 150, 118, 80])
G.save(g / "2.svg", b, hh)
S.append(Q(2, "görselli", "orta", "tablo",
 "Yukarıdaki tabloda Mustafa Kemal'in fikir hayatını etkileyen yazarlara ait dört eser ve bu eserlerin ilk yayımlandığı yıllar verilmiştir.\n\n"
 "<b>Mustafa Kemal'in Harbiye'de öğrenciyken (1899-1902) okuması mümkün olan eserler hangileridir?</b>",
 ["1, 2 ve 4", "1 ve 3", "2 ve 3", "1, 2, 3 ve 4"],
 "A", "1923'te yayımlanan eser 1899-1902 arasında okunamaz.", "1873, 1900, 1899 ≤ 1902; 1923 > 1902.", "Cevap A.",
 {"B": "3 numaralı eser 1923'te yayımlanmıştır.", "C": "3 numaralı eser 1923'te yayımlanmıştır.", "D": "3 numaralı eser sonradır."},
 beceri="kronolojik akıl yürütme", mantik="K10", gorsel="gorseller/2.svg", cizim=ciz("tablo", "Dört eser, yazar ve yayım yılı.")))

# 3 K2 kütüphane · kolay
s = V.V09()
S.append(Q(3, "görselli", "kolay", "resim",
 "Mustafa Kemal, gençlik yıllarında boş zamanlarının çoğunu yukarıdaki görseldekine benzer ortamlarda kitap okuyarak geçirdi. Tarih, edebiyat, siyaset ve felsefe kitapları okudu; okuduklarını arkadaşlarıyla tartıştı.\n\n"
 "<b>Bu bilgilere göre Mustafa Kemal'in fikir hayatının gelişmesinde en etkili olan alışkanlık aşağıdakilerden hangisidir?</b>",
 ["Farklı alanlarda düzenli olarak okuma yapması", "Sık sık yolculuğa çıkması", "Ticaret yapması", "Spor yapması"],
 "A", "Okuma alışkanlığı Mustafa Kemal'in fikir dünyasını zenginleştirmiştir.", "Tarih, edebiyat, siyaset, felsefe okuması.", "Cevap A.",
 {"B": "Metinde yok.", "C": "Metinde yok.", "D": "Metinde yok."},
 beceri="çıkarım", mantik="K2", gorsel=kay(s, 3), cizim=ciz("sahne", "Kütüphanede masada okuyan yetişkin, kitaplıklar.", "Claude (vektorkit karma)")))

# 4 Tip3d V11 · orta
s = V.V11(); I.doldur(s, ["Mustafa Kemal'in fikir hayatını yalnızca Osmanlı yazarları etkilemiştir.", "Bu bilgi eksik. Onu Avrupalı düşünürler de etkilemiştir."], fs=40)
S.append(Q(4, "görselli", "orta", "resim",
 "Emre ve Elif (soldan sağa), Mustafa Kemal'in fikir hayatıyla ilgili yukarıdaki konuşmayı yapmıştır.\n\n<b>Aşağıdakilerden hangisi Elif'in düzeltmesini destekleyen bir bilgidir?</b>",
 ["Mustafa Kemal'in Fransızca öğrenerek Rousseau, Voltaire ve Montesquieu'nün eserlerini okuması", "Mustafa Kemal'in Namık Kemal'in şiirlerini ezberlemesi",
  "Mustafa Kemal'in Ziya Gökalp'in Türkçülük düşüncesinden etkilenmesi", "Mustafa Kemal'in Tevfik Fikret'in şiirlerini okuması"],
 "A", "Mustafa Kemal Fransız aydınlanma düşünürlerinin eserlerini de okumuştur.", "Elif: Avrupalı düşünürler → Rousseau, Voltaire, Montesquieu.", "Cevap A.",
 {"B": "Osmanlı yazarı; Emre'yi destekler.", "C": "Osmanlı yazarı.", "D": "Osmanlı yazarı."},
 beceri="kanıt seçme", mantik="Tip3d", gorsel=kay(s, 4), cizim=ciz("öğrenciler ve balonlar", "İki öğrenci, balonlarda konuşma.", "Claude (vektorkit karma)")))

# 5 K5 zaman şeridi V17 · kolay
s = V.V17(); I.doldur(s, ["1899\nHarbiye'ye girdi", "1902\nTeğmen oldu", "1905\nŞam'a atandı", "?", "1908\nII. Meşrutiyet ilan edildi"], fs=38)
S.append(Q(5, "görselli", "kolay", "şema",
 "Yukarıdaki zaman şeridinde Mustafa Kemal'in gençlik yıllarından bazı gelişmeler kronolojik olarak verilmiş, bir gelişme “?” ile boş bırakılmıştır.\n\n<b>“?” ile gösterilen yere aşağıdakilerden hangisi yazılmalıdır?</b>",
 ["1906 · Şam'da Vatan ve Hürriyet Cemiyeti'ni kurdu.", "1909 · Hareket Ordusu'nda görev aldı.", "1893 · Askerî Rüştiyeye girdi.", "1896 · Manastır Askerî İdadisine girdi."],
 "A", "Mustafa Kemal 1906'da Şam'da Vatan ve Hürriyet Cemiyeti'ni kurmuştur.", "1905 ile 1908 arasındaki tek seçenek 1906.", "Cevap A.",
 {"B": "1908'den sonradır.", "C": "1899'dan öncedir.", "D": "1899'dan öncedir."},
 beceri="kronoloji", mantik="K5", gorsel=kay(s, 5), cizim=ciz("zaman şeridi", "Beş durak, dördüncüsü '?'.", "Claude (vektorkit)")))

# 6 K8 kavram olumsuz · orta
s = V.V14(); I.doldur(s, ["Namık Kemal", "Tevfik Fikret", "Ziya Gökalp", "?", "Rousseau", "Mustafa Kemal'in fikir hayatını etkileyen kişiler"], fs=44, kalin=True)
S.append(Q(6, "görselli", "orta", "şema",
 "Yukarıdaki kavram haritasında Mustafa Kemal'in fikir hayatını etkileyen bazı kişiler verilmiş, bir kutu “?” ile boş bırakılmıştır.\n\n<b>“?” ile gösterilen kutuya aşağıdakilerden hangisi yazılamaz?</b>",
 ["Mehmet Emin Yurdakul", "Montesquieu", "Voltaire", "II. Abdülhamit"],
 "D", "II. Abdülhamit, Mustafa Kemal ve arkadaşlarının karşı çıktığı baskıcı yönetimin padişahıdır.", "Diğerleri fikirlerinden etkilendiği yazar ve düşünürlerdir.", "Cevap D.",
 {"A": "Millî şiirleriyle etkilemiştir.", "B": "Kuvvetler ayrılığı fikriyle etkilemiştir.", "C": "Özgür düşünce fikriyle etkilemiştir."},
 beceri="kavram ilişkilendirme", mantik="K8", kok_tipi="olumsuz", gorsel=kay(s, 6), cizim=ciz("kavram haritası", "Merkez ve beş dal; biri '?'.", "Claude (vektorkit)")))

# 7 K6 eşleştirme · zor
b, hh = G.eslestir([("I", "Montesquieu"), ("II", "Rousseau"), ("III", "Voltaire")],
                   [("a", "Egemenliğin halka ait olması gerektiğini savunmuştur."), ("b", "Düşünce ve inanç özgürlüğünü savunmuştur."), ("c", "Devlette yasama, yürütme ve yargı güçlerinin ayrılmasını savunmuştur.")], "Düşünür", "Savunduğu fikir")
G.save(g / "7.svg", b, hh)
S.append(Q(7, "görselli", "zor", "şema",
 "Mustafa Kemal'in gençlik yıllarında eserlerini okuduğu bazı Fransız düşünürler ve savundukları fikirler yukarıdaki tabloda karışık olarak verilmiştir.\n\n<b>Düşünürler ile fikirler doğru eşleştirildiğinde aşağıdakilerden hangisi elde edilir?</b>",
 ["I-c, II-a, III-b", "I-a, II-c, III-b", "I-b, II-a, III-c", "I-c, II-b, III-a"],
 "A", "Montesquieu kuvvetler ayrılığını, Rousseau halk egemenliğini, Voltaire düşünce özgürlüğünü savunmuştur.", "I-c, II-a, III-b.", "Cevap A.",
 {"B": "Montesquieu ile Rousseau ters.", "C": "Montesquieu ile Voltaire ters.", "D": "Rousseau ile Voltaire ters."},
 beceri="eşleştirme", mantik="K6", gorsel="gorseller/7.svg", cizim=ciz("eşleştirme tablosu", "Üç düşünür, üç fikir.")))

# 8 S1 gazete sayısı · orta
import matplotlib; matplotlib.use("Agg"); import matplotlib.pyplot as plt
fig, ax = plt.subplots(figsize=(6.0, 3.4), dpi=250)
ax.bar(["1907", "1908"], [40, 300], color=["#c9dcef", "#f2d0d8"], edgecolor="#333", width=0.45)
ax.set_ylabel("Yayımlanan gazete ve dergi sayısı\n(temsilî)"); ax.grid(axis="y", color="#ddd"); ax.set_axisbelow(True); [ax.spines[k].set_visible(False) for k in ("top", "right")]
fig.savefig(g / "8.png", bbox_inches="tight"); plt.close(fig)
S.append(Q(8, "grafikli", "orta", "grafik",
 "Yukarıdaki grafikte Osmanlı Devleti'nde 1907 ve 1908 yıllarında yayımlanan gazete ve dergi sayıları temsilî olarak gösterilmiştir.\n\n<b>Grafikteki değişime yol açan gelişme aşağıdakilerden hangisidir?</b>",
 ["II. Meşrutiyet'in ilanıyla basın üzerindeki sansürün kalkması", "Osmanlı Devleti'nin Balkan Savaşları'na girmesi", "Cumhuriyet'in ilan edilmesi", "Matbaanın Osmanlı Devleti'ne ilk kez getirilmesi"],
 "A", "1908'de II. Meşrutiyet ilan edilince sansür kalkmış, çok sayıda gazete ve dergi yayımlanmaya başlamıştır.", "1907 → 1908 ani artış → Meşrutiyet ve basın özgürlüğü.", "Cevap A.",
 {"B": "1912'de başlamıştır.", "C": "1923.", "D": "Matbaa 18. yüzyılda gelmiştir."},
 beceri="grafik yorumlama", mantik="S1", gorsel="gorseller/8.png", cizim=ciz("sütun grafiği", "1907 az, 1908 çok (temsilî).", "matplotlib")))

# 9 K12 ağaç · kolay
b, hh = G.agac(["Tevfik Fikret, eserlerinde akla ve bilime önem vermiştir.", "Ziya Gökalp, Osmanlıcılık akımının öncüsüdür.", "II. Meşrutiyet 1876 yılında ilan edilmiştir."])
G.save(g / "9.svg", b, hh)
S.append(Q(9, "görselli", "kolay", "şema",
 "Yukarıdaki etkinlikte her ifade doğru (D) ya da yanlış (Y) olarak değerlendirilip oklar izlenerek bir çıkışa ulaşılmaktadır.\n\n<b>Bütün ifadeleri doğru değerlendiren bir öğrenci hangi çıkışa ulaşır?</b>",
 ["1", "2", "3", "4"], "D", "Tevfik Fikret akıl ve bilimi savunmuştur; Ziya Gökalp Türkçülüğün öncüsüdür; II. Meşrutiyet 1908'de ilan edilmiştir.", "D → Y → Y.", "Cevap D (4. çıkış).",
 {"A": "Y2 ve Y3 doğru sanılmış.", "B": "Y2 doğru sanılmış.", "C": "Y3 doğru sanılmış."},
 beceri="bilgi değerlendirme", mantik="K12", gorsel="gorseller/9.svg", cizim=ciz("D/Y ağacı", "Üç yargı, sekiz çıkış.")))

# 10 K1 öncüllü · zor
S.append(Q(10, "öncüllü", "zor", "metin",
 "20. yüzyılın başında Selanik, meşrutiyet yönetimini yeniden kurmak isteyen İttihat ve Terakki Cemiyeti'nin en güçlü olduğu şehirlerden biriydi. Mustafa Kemal 1907'de Selanik'e atandığında bu cemiyete katıldı. "
 "1908'de Rumeli'deki subayların baskısı sonucunda padişah meşrutiyeti yeniden ilan etmek zorunda kaldı.\n\n"
 "Bu bilgilere göre,\nI. Selanik dönemin önemli siyasi merkezlerinden biridir.\nII. Mustafa Kemal meşrutiyet yanlılarıyla birlikte hareket etmiştir.\nIII. II. Meşrutiyet padişahın kendi isteğiyle ilan edilmiştir.\n\n<b>yargılarından hangilerine ulaşılabilir?</b>",
 ["Yalnız I", "Yalnız III", "I ve II", "II ve III"],
 "C", "Selanik İttihat ve Terakki'nin merkeziydi; Mustafa Kemal cemiyete katıldı; Meşrutiyet baskıyla ilan edildi.", "I ✓, II ✓, III ✗ (baskı sonucu).", "Cevap C.",
 {"A": "II de ulaşılabilir.", "B": "III metinle çelişir.", "D": "III metinle çelişir."},
 beceri="çıkarım", mantik="K1", kok_tipi="öncüllü", baglam=True))

# 11 Tip3c Hareket Ordusu · orta
S.append(Q(11, "bağlam", "orta", "metin",
 "1909'da İstanbul'da meşrutiyet yönetimine karşı 31 Mart Olayı adıyla bilinen bir ayaklanma çıktı. Ayaklanmayı bastırmak için Selanik'ten İstanbul'a bir ordu gönderildi. "
 "Bu ordunun kurmay başkanı olan Mustafa Kemal, ordunun adını “Hareket Ordusu” olarak belirledi.\n\n<b>Mustafa Kemal'in bu orduda görev alması onun hangi düşüncesini en açık biçimde gösterir?</b>",
 ["Meşrutiyet yönetimini ve anayasal düzeni savunduğu", "Padişahın yetkilerinin artırılmasını istediği", "Askerlik mesleğinden ayrılmak istediği", "Selanik'ten hiç ayrılmak istemediği"],
 "A", "Hareket Ordusu meşrutiyeti korumak için kurulmuştur; Mustafa Kemal bu düzeni savunmuştur.", "Meşrutiyete karşı ayaklanmayı bastıran ordu → meşrutiyetin savunusu.", "Cevap A.",
 {"B": "Tersi.", "C": "Kurmay başkanı olarak görev almıştır.", "D": "Ordu İstanbul'a gitmiştir."},
 beceri="neden-sonuç", mantik="Tip3c", baglam=True))

# 12 H1 bilgi-yorum · kolay
b, hh = G.numarali("Zeynep'in Namık Kemal notları", ["Namık Kemal, Vatan yahut Silistre adlı tiyatro eserini yazmıştır.", "Namık Kemal, döneminin en etkileyici şairidir.",
                   "Namık Kemal 1888 yılında ölmüştür.", "Namık Kemal eserlerinde vatan ve hürriyet kavramlarını işlemiştir."])
G.save(g / "12.svg", b, hh)
S.append(Q(12, "görselli", "kolay", "şema",
 "Zeynep, Namık Kemal hakkında yukarıdaki notları almıştır.\n\n<b>Zeynep'in notlarından hangisi kişisel yorum içermektedir?</b>",
 ["1", "2", "3", "4"],
 "B", "“En etkileyici” ifadesi kişiden kişiye değişen bir değerlendirmedir.", "2 → yorum; diğerleri kanıtlanabilir bilgi.", "Cevap B.",
 {"A": "Kanıtlanabilir bilgi.", "C": "Kanıtlanabilir bilgi.", "D": "Kanıtlanabilir bilgi."},
 beceri="bilgi-yorum ayırt etme", mantik="H1", gorsel="gorseller/12.svg", cizim=ciz("numaralı not kartı", "1–4 not.")))

# 13 K4 olumsuz uzun şıklı · zor
S.append(Q(13, "uzun şıklı", "zor", "metin",
 "Fransız İhtilali'yle Avrupa'ya yayılan fikirler, 19. yüzyılın sonunda Osmanlı aydınlarını ve genç subayları derinden etkilemiştir. Mustafa Kemal de bu fikirleri gençlik yıllarında tanımıştır.\n\n"
 "<b>Aşağıdakilerden hangisi Fransız İhtilali'yle yayılan fikirlerin Mustafa Kemal'e etkileri arasında gösterilemez?</b>",
 ["Egemenliğin kayıtsız şartsız millete ait olması gerektiği düşüncesini benimsemesi",
  "Bir milletin kendi geleceğini kendisinin belirlemesi gerektiğine inanması",
  "Kanun önünde bütün vatandaşların eşit olması gerektiğini savunması",
  "Ülkenin yönetiminde padişahın yetkilerinin sınırsız olması gerektiğini düşünmesi"],
 "D", "Fransız İhtilali mutlakiyete karşı millî egemenlik, özgürlük ve eşitliği savunmuştur.", "D, ihtilalin karşı çıktığı düşüncedir.", "Cevap D.",
 {"A": "Millî egemenlik → ihtilal fikri.", "B": "Milliyetçilik → ihtilal fikri.", "C": "Eşitlik → ihtilal fikri."},
 beceri="ilişkilendirme", mantik="K4", kok_tipi="olumsuz"))

# 14 Tip3k · zor
S.append(Q(14, "uzun şıklı", "zor", "metin",
 "Tevfik Fikret, şiirlerinde ve yazılarında akla, bilime ve çağdaş eğitime büyük önem vermiş; gençlerin hurafelerden uzak, sorgulayan bireyler olarak yetişmesini istemiştir.\n\n"
 "<b>Aşağıdakilerden hangisi Tevfik Fikret'in bu düşüncelerinin Cumhuriyet dönemindeki yansımalarından biri olarak gösterilebilir?</b>",
 ["Eğitimin bilimsel ve çağdaş esaslara dayandırılması için bütün okulların tek bir çatı altında toplanması",
  "Ülke genelinde yeni fabrikalar kurularak sanayinin geliştirilmesi için devlet desteğinin artırılması",
  "Yabancı devletlere tanınan ekonomik ayrıcalıkların kaldırılarak ekonomik bağımsızlığın sağlanması",
  "Ölçü ve tartı birimlerinde uluslararası sistemle uyumlu olan metre ve kilogramın kabul edilmesi"],
 "A", "Tevhid-i Tedrisat Kanunu ile eğitim birleştirilmiş, bilimsel ve çağdaş temellere dayandırılmıştır.", "Akıl, bilim, çağdaş eğitim → eğitim alanındaki inkılap.", "Cevap A.",
 {"B": "Sanayi alanı.", "C": "Ekonomik bağımsızlık alanı.", "D": "Ölçü birliği; eğitim değil."},
 beceri="ilişkilendirme", mantik="Tip3k"))

for n, hd in [(1, "B"), (2, "C"), (4, "B"), (5, "C"), (7, "D"), (13, "C"), (14, "B")]: tasi(S[n - 1], hd)
set_yaz(KL, KZ[0], KZ[1], 2, S, eski=True)
