import sys, os; sys.path.insert(0, "/home/claude/fw/standart/araclar"); sys.path.insert(0, "/mnt/project-files/gorseller/inkilap/8")
from hv import *
import gkit as G
import ink_ortak as I
import importlib.util
spec = importlib.util.spec_from_file_location("v814", "/mnt/project-files/gorseller/inkilap/8/ITA.8.1.4/sahneler.py"); V = importlib.util.module_from_spec(spec); spec.loader.exec_module(V)
KL = "ITA814/T04"; g = KOK / KL / "gorseller"; g.mkdir(parents=True, exist_ok=True)
os.environ["VK_SVG"] = "0"
def kay(s, n): s.kaydet(str(g / str(n)), png_genislik=1600); return f"gorseller/{n}.png"
S = []
KZ = ("İTA.8.1.4", "Mustafa Kemal'in Askerlik Hayatı ve Kişilik Özellikleri")
import matplotlib; matplotlib.use("Agg"); import matplotlib.pyplot as plt


# 1 K8 rütbe merdiveni V08 · kolay
s = V.V08(); I.doldur(s, ["Yüzbaşı\n(1905)", "Binbaşı\n(1911)", "?", "Albay\n(1915)", "General\n(1916)"], fs=54, kalin=True)
S.append(Q(1, "görselli", "kolay", "resim",
 "Yukarıdaki basamaklarda Mustafa Kemal'in askerlik hayatında yükseldiği bazı rütbeler sırasıyla verilmiş, 1914 yılında yükseldiği rütbe “?” ile boş bırakılmıştır.\n\n"
 "<b>“?” yerine aşağıdakilerden hangisi yazılmalıdır?</b>",
 ["Yarbay", "Teğmen", "Mareşal", "Üsteğmen"],
 "A", "Binbaşılıktan sonra yarbaylık, ardından albaylık gelir; Mustafa Kemal 1914'te yarbay olmuştur.", "Binbaşı → ? → Albay = Yarbay.", "Cevap Yarbay.",
 {"B": "Teğmenlik 1902'dedir ve yüzbaşılıktan öncedir.", "C": "Mareşallik 1921'dedir ve generallikten sonradır.", "D": "Yüzbaşılıktan önceki bir rütbedir."},
 beceri="sıralama", mantik="K8", gorsel=kay(s, 1), cizim=ciz("basamak şeması", "Beş basamak; üçüncüsü '?'.", "Claude (vektorkit)")))

# 2 K3 Çanakkale haritası (adlı) · zor
h = I.Harita((25.95, 39.9, 26.85, 40.55), 1600).ulkeler(veri="ne_10m_admin_0_countries_tur")
for (lo, la), ad, dx in (((26.28, 40.24), "Arıburnu", -290), ((26.33, 40.255), "Conkbayırı", 50), ((26.36, 40.31), "Anafartalar", 50), ((26.19, 40.05), "Seddülbahir", 50)):
    x, y = h.xy(lo, la); h.ham(I.halka_yazi(x, y, "", r=18, fs=10)); h.ham(I.yazi(x + dx, y - 45, 320, 70, ad, 50, kalin=True, hiza="sol"))
s = h.sahne(0)
S.append(Q(2, "görselli", "zor", "resim",
 "Yukarıdaki haritada Gelibolu Yarımadası'nda 1915 yılında önemli muharebelerin yapıldığı bazı yerler gösterilmiştir. Mustafa Kemal bu muharebelerin bir kısmında birliklerin komutanı olarak görev almıştır.\n\n"
 "<b>Haritada gösterilen yerlerden hangisi Mustafa Kemal'in komuta ettiği birliklerin savaştığı yerler arasında gösterilemez?</b>",
 ["Seddülbahir", "Arıburnu", "Conkbayırı", "Anafartalar"],
 "A", "Mustafa Kemal Arıburnu, Conkbayırı ve Anafartalar'da komuta etmiştir; yarımadanın güney ucundaki Seddülbahir'de görev almamıştır.", "Kuzey kesim → Mustafa Kemal; güney uç Seddülbahir değil.", "Cevap Seddülbahir.",
 {"B": "25 Nisan 1915'te 19. Tümen ile.", "C": "10 Ağustos 1915.", "D": "Anafartalar Grubu Komutanı olarak."},
 beceri="harita okuma ve bilgi", mantik="K3", kok_tipi="olumsuz", gorsel=kay(s, 2), cizim=ciz("harita", "Gelibolu Yarımadası; dört nokta ve yer adları.", "Claude (vektorkit harita)")))

# 3 K2 telgraf V09 · orta
s = V.V09()
S.append(Q(3, "görselli", "orta", "resim",
 "Yukarıdaki görselde cepheden haber gönderen bir asker canlandırılmıştır. Ağustos 1915'te düşman Anafartalar'a yeni bir çıkarma yapınca Mustafa Kemal, bölgedeki tehlikeyi üst komutanlığa bildirdi ve bölgedeki bütün kuvvetlerin tek elden yönetilmesi gerektiğini belirtti. "
 "Bu kuvvetlerin komutası kendisine verilince Anafartalar Grubu Komutanı olarak düşmanı durdurdu.\n\n"
 "<b>Bu durum Mustafa Kemal'in hangi kişilik özelliğini en açık biçimde gösterir?</b>",
 ["Kendine güvenmesi ve zor bir durumda sorumluluk üstlenmekten çekinmemesi", "Önemli kararları her zaman başkalarına bırakması",
  "Tehlikeli görevlerden uzak durmayı tercih etmesi", "Cephedeki gelişmeleri önemsememesi"],
 "A", "Komutayı istemek ve başarmak özgüven ve sorumluluk almaktır.", "Komutanın kendisine verilmesini istedi → özgüven.", "Cevap: özgüven ve sorumluluk.",
 {"B": "Kararı üstlenmiştir.", "C": "Tehlikeli görevi üstlenmiştir.", "D": "Tehlikeyi bildirmiştir."},
 beceri="ilişkilendirme", mantik="K2", gorsel=kay(s, 3), cizim=ciz("sahne", "Telgraf başında asker.", "Claude (vektorkit)")))

# 4 Tip3d kanıt · orta
S.append(Q(4, "bağlam", "orta", "metin",
 "Emre, “Mustafa Kemal ileri görüşlü bir komutandı.” yargısını sınıfta bir kanıtla desteklemek istemektedir.\n\n"
 "<b>Emre'nin bu yargıyı desteklemek için kullanabileceği en uygun kanıt aşağıdakilerden hangisidir?</b>",
 ["1917'de Alman cephesini inceledikten sonra Almanya'nın savaşı kaybedeceğini önceden söylemesi", "Trablusgarp'a gazeteci kimliğiyle gitmesi",
  "Hareket Ordusu'nda kurmay başkanı olarak görev yapması", "Sofya'da askerî ataşe olarak görev yapması"],
 "A", "Gelecekte olacakları önceden doğru tahmin etmek ileri görüşlülüktür.", "Almanya'nın yenileceğini önceden görmek → ileri görüş.", "Cevap: Almanya öngörüsü.",
 {"B": "Kararlılığı gösterir.", "C": "Görev bilgisidir, öngörü içermez.", "D": "Görev bilgisidir, öngörü içermez."},
 beceri="kanıt değerlendirme", mantik="Tip3d", baglam=True))

# 5 S1 Çanakkale zaman grafiği · kolay
fig, ax = plt.subplots(figsize=(6.0, 2.8), dpi=280)
ev = [(3.6, "18 Mart\nDeniz savaşları", 1), (4.8, "25 Nisan\nKara çıkarmaları", 2), (8.25, "6-10 Ağustos\nAnafartalar ve\nConkbayırı", 1), (12.6, "Aralık 1915 -\nOcak 1916\nÇekilme", 2)]
ax.hlines(0, 2.5, 13.5, color="#555", lw=2)
for x, t, k in ev: ax.plot(x, 0, "o", color="#9b1d3a", ms=9); ax.text(x, 0.35 if k == 1 else -0.35, t, ha="center", va="bottom" if k == 1 else "top", fontsize=8.5)
ax.set_xticks(range(3, 14)); ax.set_xticklabels(["Mart", "Nis", "May", "Haz", "Tem", "Ağu", "Eyl", "Eki", "Kas", "Ara", "Oca"], fontsize=8)
ax.set_ylim(-1.4, 1.4); ax.set_yticks([]); [ax.spines[k].set_visible(False) for k in ("top", "right", "left")]
ax.set_title("Çanakkale Savaşları'nın seyri (1915)", fontsize=11)
fig.savefig(g / "5.png", bbox_inches="tight"); plt.close(fig)
S.append(Q(5, "grafikli", "kolay", "grafik",
 "Yukarıdaki zaman grafiğinde Çanakkale Savaşları'nın bazı önemli aşamaları gösterilmiştir.\n\n<b>Grafiğe göre aşağıdakilerden hangisi söylenebilir?</b>",
 ["Düşman, denizden geçemeyince yaklaşık bir ay sonra karaya çıkarma yapmıştır.", "Kara savaşları deniz savaşlarından önce başlamıştır.",
  "Anafartalar ve Conkbayırı muharebeleri Nisan ayında yapılmıştır.", "Çanakkale'de savaşlar yalnızca bir ay sürmüştür."],
 "A", "18 Mart'tan sonra 25 Nisan'da kara çıkarmaları başlamıştır.", "18 Mart → 25 Nisan.", "Cevap: deniz yenilgisinden sonra karaya çıkarma.",
 {"B": "Deniz savaşları önce (Mart).", "C": "Ağustos'tadır.", "D": "Mart'tan Ocak'a kadar sürmüştür."},
 beceri="grafik okuma", mantik="S1", gorsel="gorseller/5.png", cizim=ciz("zaman grafiği", "18 Mart, 25 Nisan, 6-10 Ağustos, Aralık-Ocak çekilme.", "matplotlib")))

# 6 K13 öğrenci kartları Suriye · orta
b, hh = G.kartlar([("Elif", "Mustafa Kemal, Suriye-Filistin Cephesi'nde İtalyanlara karşı savaşmıştır.", 1),
                   ("Can", "Mustafa Kemal, Suriye'de 7. Ordu komutanı olarak görev yapmıştır.", 0),
                   ("Defne", "Mustafa Kemal, Suriye Cephesi'nde Ruslara karşı savaşmıştır.", 3)])
G.save(g / "6.svg", b, hh)
S.append(Q(6, "görselli", "orta", "şema",
 "Öğrenciler, Mustafa Kemal'in Suriye-Filistin Cephesi'ndeki görevi ile ilgili yukarıdaki yorumları yapmıştır.\n\n<b>Hangi öğrencilerin yorumu doğrudur?</b>",
 ["Yalnız Can", "Elif ve Can", "Can ve Defne", "Elif, Can ve Defne"],
 "A", "Suriye-Filistin Cephesi'nde İngilizlere karşı savaşılmış, Mustafa Kemal 7. Ordu komutanı olmuştur.", "Elif ✗, Can ✓, Defne ✗.", "Cevap Yalnız Can.",
 {"B": "Elif yanlıştır (İngilizler).", "C": "Defne yanlıştır (Ruslar Kafkas'tadır).", "D": "Elif ve Defne yanlıştır."},
 beceri="görüş değerlendirme", mantik="K13", gorsel="gorseller/6.svg", cizim=ciz("öğrenci kartları", "Üç öğrenci yorumu.")))

# 7 Tip3c Muş-Bitlis · orta
S.append(Q(7, "bağlam", "orta", "metin",
 "Kafkas Cephesi'nde Osmanlı ordusu, Ruslar karşısında ağır kayıplar vermiş ve bazı şehirler kaybedilmişti. 1916'da Mustafa Kemal komutasındaki birlikler Muş ve Bitlis'i Ruslardan geri aldı. "
 "Bu başarının haberi cepheden ülkenin dört bir yanına ulaştı.\n\n<b>Bu başarının en önemli sonucu aşağıdakilerden hangisi olmuştur?</b>",
 ["Art arda gelen kayıplardan sonra ordunun ve halkın moralinin yükselmesi", "Kafkas Cephesi'nde savaşın tamamen sona ermesi",
  "Osmanlı Devleti'nin I. Dünya Savaşı'ndan galip çıkması", "Rusya ile ittifak antlaşması imzalanması"],
 "A", "Kayıplardan sonra gelen zafer moral kaynağı olmuştur.", "Ağır kayıplar + geri alma → moral.", "Cevap: moral yükselmesi.",
 {"B": "Savaş sürmüştür.", "C": "Osmanlı yenik sayılmıştır.", "D": "Rusya ile savaş sürmüştür."},
 beceri="neden-sonuç", mantik="Tip3c", baglam=True))

# 8 K12 ağaç D-Y-Y · kolay
b, hh = G.agac(["Mustafa Kemal, Trablusgarp'ta Derne'de görev yapmıştır.", "Balkan Savaşları sonunda Osmanlı Devleti toprak kazanmıştır.",
                "Mustafa Kemal, Sofya'da tümen komutanı olarak görev yapmıştır."])
G.save(g / "8.svg", b, hh)
S.append(Q(8, "görselli", "kolay", "şema",
 "Yukarıdaki etkinlikte her ifade doğru (D) ya da yanlış (Y) olarak değerlendirilip oklar izlenerek bir çıkışa ulaşılmaktadır.\n\n<b>Bütün ifadeleri doğru değerlendiren bir öğrenci hangi çıkışa ulaşır?</b>",
 ["2", "4", "6", "8"], "B", "Derne doğru; Balkan Savaşları'nda toprak kaybedilmiş; Sofya'da askerî ataşedir.", "D → Y → Y.", "Cevap 4. çıkış.",
 {"A": "Y2 doğru sanılmış.", "C": "Y1 yanlış, Y2 doğru sanılmış.", "D": "Y1 yanlış sanılmış."},
 beceri="bilgi değerlendirme", mantik="K12", gorsel="gorseller/8.svg", cizim=ciz("D/Y ağacı", "Üç yargı, sekiz çıkış.")))

# 9 K9 D/Y dizisi · zor
b, hh = G.numarali("Ali'nin notları: 1909-1913", ["Hareket Ordusu, İstanbul'dan Selanik'e gönderilmiştir.", "Mustafa Kemal, Pikardi manevralarını izlemek için Fransa'ya gitmiştir.",
                   "Mustafa Kemal, Trablusgarp'a Yunanistan üzerinden kara yoluyla gitmiştir.", "Mustafa Kemal, 1913'te Sofya'ya askerî ataşe olarak atanmıştır."])
G.save(g / "9.svg", b, hh)
S.append(Q(9, "görselli", "zor", "şema",
 "Ali, Mustafa Kemal'in 1909-1913 yılları arasındaki askerlik hayatıyla ilgili yukarıdaki notları almıştır.\n\n<b>Notları sırasıyla doğru (D) ya da yanlış (Y) olarak değerlendiren bir öğrenci aşağıdakilerden hangisine ulaşır?</b>",
 ["Y, D, Y, D", "D, D, Y, D", "Y, D, D, Y", "D, Y, Y, D"],
 "A", "Hareket Ordusu Selanik'ten İstanbul'a gelmiştir; Trablusgarp'a Mısır üzerinden gidilmiştir; Pikardi ve Sofya doğrudur.", "1 Y, 2 D, 3 Y, 4 D.", "Cevap Y, D, Y, D.",
 {"B": "1 doğru sanılmış.", "C": "3 ve 4 ters değerlendirilmiş.", "D": "1 ve 2 ters değerlendirilmiş."},
 beceri="bilgi değerlendirme", mantik="K9", gorsel="gorseller/9.svg", cizim=ciz("numaralı not kartı", "1–4 not.")))

# 10 K4 olumsuz uzun şıklı · kolay
S.append(Q(10, "uzun şıklı", "kolay", "metin",
 "Mustafa Kemal, 1916-1917 yıllarında Kafkas Cephesi'nde görev yapmıştır.\n\n<b>Aşağıdakilerden hangisi Mustafa Kemal'in Kafkas Cephesi'ndeki görevine ait bir bilgi değildir?</b>",
 ["Halep'in kuzeyinde İngilizlere karşı bir savunma hattı kurarak geri çekilen ordunun dağılmasını önlemesi",
  "Rus kuvvetlerine karşı savaşarak Muş ve Bitlis'in yeniden Osmanlı yönetimine geçmesini sağlaması",
  "Çok ağır kış şartlarına ve yokluklara rağmen birliklerinin savaşma gücünü korumaya çalışması",
  "Bu cephede gösterdiği başarılarla ordunun ve halkın moralinin yükselmesine katkıda bulunması"],
 "A", "Halep'in kuzeyindeki savunma hattı 1918'de Suriye Cephesi'ndedir.", "Halep → Suriye.", "Cevap: Halep savunma hattı.",
 {"B": "Kafkas, 1916.", "C": "Kafkas koşulları.", "D": "Kafkas başarısının sonucu."},
 beceri="bilgi değerlendirme", mantik="K4", kok_tipi="olumsuz"))

# 11 H1 olgu+yorum · orta
S.append(Q(11, "bağlam", "orta", "metin",
 "Bir tarih metninde bazı ifadeler yalnızca kanıtlanabilir bilgi (olgu), bazıları yalnızca kişisel görüş (yorum) içerirken bazı ifadelerde olgu ve yorum bir arada kullanılır.\n\n"
 "<b>Aşağıdaki ifadelerden hangisinde olgu ve yorum bir arada kullanılmıştır?</b>",
 ["Mustafa Kemal 1916'da generalliğe yükseldi ve bu, onun hak ettiği en büyük ödüldü.", "Mustafa Kemal 1916'da generalliğe yükseldi.",
  "Muş ve Bitlis 1916'da Ruslardan geri alındı.", "Mustafa Kemal'in en büyük başarısı Kafkas Cephesi'ndedir."],
 "A", "İlk bölüm kanıtlanabilir bilgi, ikinci bölüm kişisel değerlendirmedir.", "Generallik (olgu) + en büyük ödül (yorum).", "Cevap: generallik ve en büyük ödül.",
 {"B": "Yalnız olgu.", "C": "Yalnız olgu.", "D": "Yalnız yorum."},
 beceri="bilgi-yorum ayırt etme", mantik="H1", baglam=True))

# 12 Tip3k analoji Sofya · zor
S.append(Q(12, "uzun şıklı", "zor", "metin",
 "Mustafa Kemal, Sofya'daki görevi sırasında Bulgaristan'ın kalkınma çabalarını, meclis çalışmalarını ve toplumsal hayatını dikkatle gözlemledi. Bu gözlemlerinden, ileride kendi ülkesi için yapacağı çalışmalarda yararlandı.\n\n"
 "<b>Aşağıdakilerden hangisi Mustafa Kemal'in bu tutumuna en çok benzemektedir?</b>",
 ["Bir okul müdürünün, başka ülkelerdeki okulları ziyaret edip başarılı uygulamaları inceleyerek uygun olanları kendi okulunda hayata geçirmesi",
  "Bir öğretmenin, yıllardır aynı yöntemleri kullanmayı sürdürüp başka okullardaki uygulamalarla hiç ilgilenmemesi",
  "Bir öğrencinin, gittiği bilim fuarında hiçbir standı incelemeden yalnızca arkadaşlarıyla sohbet etmesi",
  "Bir kulüp başkanının, başka kulüplerin etkinliklerini kopyalayıp kendi kulübünün ihtiyaçlarını hiç dikkate almaması"],
 "A", "Farklı toplumları gözlemleyip uygun olanı kendi ülkesine uyarlamak.", "Gözlem + uyarlama = okul müdürü.", "Cevap: okul müdürü.",
 {"B": "Gözlem yok.", "C": "Gözlem yok.", "D": "Uyarlamadan kopyalama."},
 beceri="benzerlik kurma", mantik="Tip3k"))

# 13 K5 Venn Çanakkale – Kafkas · kolay
b, hh = G.venn("Çanakkale", "Kafkas", ["1915", "İtilaf Devletleri'ne karşı"], ["?"], ["1916", "Ruslara karşı"])
G.save(g / "13.svg", b, hh)
S.append(Q(13, "görselli", "kolay", "şema",
 "Yukarıdaki şemada Mustafa Kemal'in görev yaptığı iki cepheye ait bazı bilgiler verilmiş, iki cephenin ortak özelliği “?” ile boş bırakılmıştır.\n\n<b>“?” yerine aşağıdakilerden hangisi yazılabilir?</b>",
 ["I. Dünya Savaşı sırasında Mustafa Kemal'in başarı kazandığı cepheler olması", "Osmanlı Devleti'nin Balkan devletleriyle savaştığı cepheler olması",
  "Mustafa Kemal'in gazeteci kimliğiyle gittiği cepheler olması", "Kuzey Afrika'da açılan cepheler olması"],
 "A", "Çanakkale ve Kafkas I. Dünya Savaşı cepheleridir; Mustafa Kemal ikisinde de başarı kazanmıştır.", "Ortak: I. Dünya Savaşı + başarı.", "Cevap: I. Dünya Savaşı başarıları.",
 {"B": "Balkan Savaşları ayrıdır.", "C": "Trablusgarp'a aittir.", "D": "Trablusgarp'a aittir."},
 beceri="karşılaştırma", mantik="K5", gorsel="gorseller/13.svg", cizim=ciz("Venn şeması", "İki küme, ortak alan '?'.")))

# 14 K6 görev-yer eşleştirme · zor
b, hh = G.eslestir([("I", "19. Tümen komutanlığı"), ("II", "7. Ordu komutanlığı"), ("III", "Askerî ataşelik"), ("IV", "Hareket Ordusu kurmay başkanlığı")],
                   [("a", "Sofya"), ("b", "Arıburnu"), ("c", "Suriye-Filistin"), ("d", "Selanik ile İstanbul arası")], "Görev", "Görev yeri")
G.save(g / "14.svg", b, hh)
S.append(Q(14, "görselli", "zor", "şema",
 "Yukarıda Mustafa Kemal'in askerlik hayatındaki bazı görevleri ile bu görevleri yürüttüğü yerler karışık olarak verilmiştir.\n\n<b>Görevler ile yerler doğru eşleştirildiğinde aşağıdakilerden hangisi elde edilir?</b>",
 ["I-b, II-c, III-a, IV-d", "I-c, II-b, III-a, IV-d", "I-b, II-a, III-c, IV-d", "I-b, II-c, III-d, IV-a"],
 "A", "19. Tümen Arıburnu'nda, 7. Ordu Suriye-Filistin'de, ataşelik Sofya'da, Hareket Ordusu Selanik'ten İstanbul'a.", "I-b, II-c, III-a, IV-d.", "Cevap I-b, II-c, III-a, IV-d.",
 {"B": "19. Tümen ile 7. Ordu karıştırılmış.", "C": "7. Ordu ile ataşelik karıştırılmış.", "D": "Ataşelik ile Hareket Ordusu karıştırılmış."},
 beceri="eşleştirme", mantik="K6", gorsel="gorseller/14.svg", cizim=ciz("eşleştirme tablosu", "Dört görev, dört yer.")))

for n, hd in [(3, "B"), (4, "B"), (9, "B"), (2, "C"), (7, "C"), (12, "C"), (10, "D"), (13, "D"), (14, "D")]: tasi(S[n - 1], hd)
set_yaz(KL, KZ[0], KZ[1], 4, S, eski=True)
