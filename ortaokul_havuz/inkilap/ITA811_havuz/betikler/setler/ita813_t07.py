import sys, os; sys.path.insert(0, "/home/claude/fw/standart/araclar"); sys.path.insert(0, "/mnt/project-files/gorseller/inkilap/8")
from hv import *
import gkit as G
import ink_ortak as I
import importlib.util
spec = importlib.util.spec_from_file_location("v813", "/mnt/project-files/gorseller/inkilap/8/ITA.8.1.3/sahneler.py"); V = importlib.util.module_from_spec(spec); spec.loader.exec_module(V)
KL = "ITA813/T07"; g = KOK / KL / "gorseller"; g.mkdir(parents=True, exist_ok=True)
os.environ["VK_SVG"] = "0"
def kay(s, n): s.kaydet(str(g / str(n)), png_genislik=1600); return f"gorseller/{n}.png"
S = []
KZ = ("İTA.8.1.3", "Mustafa Kemal'in Fikir Hayatını Etkileyen Kişiler ve Olaylar")


# 1 K7 olay kartları sıralama · orta
b, hh = G.olay_kartlari(["Islahat Fermanı ilan edildi.", "I. Meşrutiyet ilan edildi.", "Tanzimat Fermanı ilan edildi.", "II. Meşrutiyet ilan edildi.", "Yeni Osmanlılar hareketi ortaya çıktı."])
G.save(g / "1.svg", b, hh)
S.append(Q(1, "görselli", "orta", "şema",
 "Mustafa Kemal, gençlik yıllarında Osmanlı Devleti'nde yönetimi yenilemek için yapılan çalışmaların tarihini okuyarak öğrenmiştir. Yukarıdaki kartlarda bu çalışmalarla ilgili bazı gelişmeler karışık olarak verilmiştir.\n\n"
 "<b>Bu gelişmelerin oluş sırası aşağıdakilerden hangisidir?</b>",
 ["III - I - V - II - IV", "I - III - V - II - IV", "III - V - I - II - IV", "III - I - II - V - IV"],
 "A", "Tanzimat 1839, Islahat 1856, Yeni Osmanlılar 1865, I. Meşrutiyet 1876, II. Meşrutiyet 1908.", "III (1839) → I (1856) → V (1865) → II (1876) → IV (1908).", "Cevap III - I - V - II - IV.",
 {"B": "Tanzimat ile Islahat ters.", "C": "Islahat ile Yeni Osmanlılar ters.", "D": "I. Meşrutiyet, Yeni Osmanlılardan sonradır."},
 beceri="kronoloji", mantik="K7", gorsel="gorseller/1.svg", cizim=ciz("olay kartları", "Beş olay kartı (I–V).")))

# 2 K2 gizli toplantı V01 · kolay
s = V.V01()
S.append(Q(2, "görselli", "kolay", "resim",
 "Mustafa Kemal ve bazı arkadaşları, Harp Akademisinde okurken İstanbul'da kiraladıkları bir evde gizlice toplanarak ülkenin içinde bulunduğu sorunları ve bu sorunlara çözüm yollarını tartıştılar. "
 "Yukarıdaki görselde bu tür bir toplantı canlandırılmıştır. Toplantılar haber alınınca Mustafa Kemal bir süre tutuklandı.\n\n"
 "<b>Bu bilgiler Mustafa Kemal'in gençlik yıllarındaki hangi özelliğini ön plana çıkarır?</b>",
 ["Ülkesinin sorunlarına duyarlı olup bu sorunlara çözüm arayan bir siyasi bilince sahip olduğunu", "Yalnızca askerî derslerle ilgilenip ülke meselelerine ilgisiz kaldığını",
  "Yönetimin bütün uygulamalarını her koşulda desteklediğini", "Okul yıllarında arkadaşlarıyla hiçbir ortak çalışma yapmadığını"],
 "A", "Ülke sorunlarını tartışmak, siyasi bilincin göstergesidir.", "Gizli toplantı + sorunlar + çözüm yolları → siyasi bilinç.", "Cevap: siyasi bilinç.",
 {"B": "Ülke sorunlarını tartışmıştır.", "C": "Yönetimi eleştirdiği için tutuklanmıştır.", "D": "Arkadaşlarıyla birlikte toplanmıştır."},
 beceri="çıkarım", mantik="K2", gorsel=kay(s, 2), cizim=ciz("sahne", "Gece, kapalı perde, lamba ışığında masada iki kişi; gazete ve kitap.", "Claude (vektorkit)")))

# 3 K8 kavram Ziya Gökalp · kolay
b, hh = G.kavram("Ziya Gökalp'in ilkeleri", ["Türkleşmek", "İslamlaşmak", "?"])
G.save(g / "3.svg", b, hh)
S.append(Q(3, "görselli", "kolay", "şema",
 "Mustafa Kemal'in Selanik yıllarında tanıdığı Ziya Gökalp, Türk milletinin yükselmesi için üç ilke ileri sürmüştür. Yukarıdaki kavram haritasında bu ilkelerden biri “?” ile boş bırakılmıştır.\n\n"
 "<b>“?” yerine aşağıdakilerden hangisi yazılmalıdır?</b>",
 ["Muasırlaşmak (çağdaşlaşmak)", "Osmanlılaşmak", "Doğu'ya kapanmak", "Padişahlığı güçlendirmek"],
 "A", "Ziya Gökalp'in üç ilkesi Türkleşmek, İslamlaşmak, Muasırlaşmaktır.", "Eksik ilke: Muasırlaşmak.", "Cevap Muasırlaşmak.",
 {"B": "Osmanlıcılık ayrı bir akımdır.", "C": "Gökalp çağdaşlaşmayı savunmuştur.", "D": "Gökalp'in ilkelerinden değildir."},
 beceri="kavram bilgisi", mantik="K8", gorsel="gorseller/3.svg", cizim=ciz("kavram haritası", "Merkez ve üç dal; biri '?'.")))

# 4 K1 öncüllü Montesquieu · orta
S.append(Q(4, "öncüllü", "orta", "metin",
 "Fransız düşünür Montesquieu, Kanunların Ruhu adlı eserinde yasama, yürütme ve yargı güçlerinin tek bir kişide ya da kurumda toplanmasının özgürlükleri tehlikeye atacağını savundu. "
 "Ona göre bu güçler birbirinden ayrılmalı ve birbirini denetlemeliydi. Mustafa Kemal de gençlik yıllarında Montesquieu'nün eserlerini okumuştur.\n\n"
 "Bu metne göre\nI. Montesquieu, bütün yetkilerin tek bir yöneticide toplandığı mutlak yönetime karşıdır.\nII. Montesquieu, güçlerin tek elde toplanmasını özgürlüğün güvencesi olarak görmüştür.\nIII. Montesquieu'nün düşünceleri Osmanlı aydınlarınca hiç bilinmiyordu.\n\n<b>yargılarından hangilerine ulaşılabilir?</b>",
 ["Yalnız I", "Yalnız II", "I ve III", "II ve III"],
 "A", "Güçlerin ayrılması mutlak yönetime karşı çıkmaktır.", "I ✓; II metnin tersi; III Mustafa Kemal okumuştur.", "Cevap Yalnız I.",
 {"B": "Metnin tersidir.", "C": "Mustafa Kemal'in okuması III'ü çürütür.", "D": "İkisi de yanlış."},
 beceri="çıkarım", mantik="K1", kok_tipi="öncüllü"))

# 5 S1 eğitim-görev çubuk grafiği · zor
import matplotlib; matplotlib.use("Agg"); import matplotlib.pyplot as plt
fig, ax = plt.subplots(figsize=(5.6, 3.0), dpi=280)
satir = [("Manastır Askerî İdadisi", 1896, 1899, "#5b7db1"), ("Harbiye (İstanbul)", 1899, 1902, "#5b7db1"), ("Harp Akademisi (İstanbul)", 1902, 1905, "#5b7db1"),
         ("Görev: Şam", 1905, 1907, "#b5523b"), ("Görev: Selanik", 1907, 1909, "#b5523b")]
for i, (ad, a, e, r) in enumerate(satir): ax.barh(len(satir) - 1 - i, e - a, left=a, color=r, height=0.55)
ax.set_yticks(range(len(satir))); ax.set_yticklabels([s[0] for s in satir][::-1], fontsize=10)
ax.set_xticks(range(1896, 1910, 1)); ax.tick_params(axis="x", labelsize=8, rotation=45); ax.set_xlim(1895.5, 1909.5); ax.grid(axis="x", color="#ddd"); ax.set_axisbelow(True)
ax.set_title("Mustafa Kemal'in öğrenim ve görev yerleri", fontsize=11); [ax.spines[k].set_visible(False) for k in ("top", "right")]
fig.savefig(g / "5.png", bbox_inches="tight"); plt.close(fig)
S.append(Q(5, "grafikli", "zor", "grafik",
 "Yukarıdaki grafikte Mustafa Kemal'in 1896-1909 yılları arasında öğrenim gördüğü okullar ve görev yaptığı yerler gösterilmiştir.\n\n"
 "<b>Grafik ve bilgilerinize göre aşağıdakilerden hangisi söylenebilir?</b>",
 ["II. Meşrutiyet ilan edildiğinde Mustafa Kemal, Selanik'te görev yapmaktaydı.", "Vatan ve Hürriyet Cemiyeti kurulduğunda Mustafa Kemal, Harp Akademisinde öğrenciydi.",
  "Fransız İhtilali başladığında Mustafa Kemal, Manastır'da öğrenciydi.", "Mustafa Kemal'in Harbiyedeki öğrenimi beş yıl sürmüştür."],
 "A", "II. Meşrutiyet 1908'de ilan edilmiştir; grafikte 1907-1909 Selanik'tir.", "1908 → Selanik.", "Cevap: Selanik'te görev yapmaktaydı.",
 {"B": "Cemiyet 1906'da kuruldu; o yıl Şam'dadır.", "C": "Fransız İhtilali 1789'dadır.", "D": "Grafikte üç yıldır."},
 beceri="grafik yorumlama", mantik="S1", gorsel="gorseller/5.png", cizim=ciz("yatay çubuk grafik", "Okul ve görev yerleri, yıllar.", "matplotlib")))

# 6 K13 öğrenci kartları · orta
b, hh = G.kartlar([("Elif", "Şinasi, Tercüman-ı Ahval adıyla ilk özel Türkçe gazeteyi çıkaran aydınlardandır.", 1),
                   ("Can", "Yeni Osmanlılar, padişahın yetkilerini artırmayı amaçlamıştır.", 0),
                   ("Defne", "Kanun-i Esasi, Osmanlı Devleti'nin ilk anayasasıdır.", 3)])
G.save(g / "6.svg", b, hh)
S.append(Q(6, "görselli", "orta", "şema",
 "Öğrenciler, Mustafa Kemal'in gençlik yıllarından önce yaşanan ve onun fikir hayatını hazırlayan gelişmelerle ilgili yukarıdaki yorumları yapmıştır.\n\n<b>Hangi öğrencilerin yorumu doğrudur?</b>",
 ["Yalnız Elif", "Elif ve Defne", "Can ve Defne", "Elif, Can ve Defne"],
 "B", "Tercüman-ı Ahval ilk özel Türkçe gazetedir; Kanun-i Esasi ilk anayasadır; Yeni Osmanlılar padişahın yetkilerini sınırlamak istemiştir.", "Elif ✓, Can ✗, Defne ✓.", "Cevap Elif ve Defne.",
 {"A": "Defne'nin yorumu da doğrudur.", "C": "Can'ın yorumu yanlıştır.", "D": "Can'ın yorumu yanlıştır."},
 beceri="görüş değerlendirme", mantik="K13", gorsel="gorseller/6.svg", cizim=ciz("öğrenci kartları", "Üç öğrenci yorumu.")))

# 7 Tip3c Kanun-i Esasi ve padişah yetkisi · zor
S.append(Q(7, "bağlam", "zor", "metin",
 "1876'da hazırlanan Kanun-i Esasi ile meclis açılmış, ancak padişah meclisi açma ve kapatma gibi geniş yetkilerini korumuştu. II. Abdülhamit, Osmanlı-Rus Savaşı'nı gerekçe göstererek 1878'de meclisi kapattı ve otuz yıl boyunca açmadı. "
 "Mustafa Kemal, gençlik yıllarında bu gelişmeleri okuyarak meşrutiyetin neden kalıcı olamadığını sorgulamıştır.\n\n"
 "<b>Bu gelişmeden çıkarılabilecek en doğru sonuç aşağıdakilerden hangisidir?</b>",
 ["Egemenlik millete ait olmadıkça halkın yönetime katılması güvence altına alınamaz.", "Meclis, devlet yönetiminde gereksiz bir kurumdur.",
  "Padişahın yetkileri artırıldıkça meşrutiyet güçlenir.", "Anayasası olan devletlerde meclis hiçbir zaman kapatılamaz."],
 "A", "Yetkinin padişahta kalması meclisi onun iradesine bağımlı kılmıştır; kalıcı katılım için egemenliğin millete geçmesi gerekir.", "Padişah meclisi kapatabildi → güvence yok.", "Cevap: egemenlik millete ait olmalıdır.",
 {"B": "Metin meclisin önemini gösterir.", "C": "Tersine, yetkiler meşrutiyeti zayıflatmıştır.", "D": "Kanun-i Esasi'ye rağmen meclis kapatılmıştır."},
 beceri="sonuç çıkarma", mantik="Tip3c", baglam=True))

# 8 K12 ağaç Y-D-D · orta
b, hh = G.agac(["Rousseau, mutlak monarşiyi en iyi yönetim biçimi olarak görmüştür.", "Voltaire, düşünce ve inanç özgürlüğünü savunmuştur.",
                "Mustafa Kemal, bu düşünürlerin eserlerini Fransızca bilgisi sayesinde okuyabilmiştir."])
G.save(g / "8.svg", b, hh)
S.append(Q(8, "görselli", "orta", "şema",
 "Yukarıdaki etkinlikte her ifade doğru (D) ya da yanlış (Y) olarak değerlendirilip oklar izlenerek bir çıkışa ulaşılmaktadır.\n\n<b>Bütün ifadeleri doğru değerlendiren bir öğrenci hangi çıkışa ulaşır?</b>",
 ["2", "3", "5", "8"], "C", "Rousseau egemenliğin halka ait olduğunu savunmuş, mutlak monarşiye karşı çıkmıştır; Voltaire düşünce özgürlüğünü savunmuştur; Mustafa Kemal Fransızca bildiği için bu eserleri okumuştur.", "Y → D → D.", "Cevap 5. çıkış.",
 {"A": "Y1 doğru, Y3 yanlış sanılmış.", "B": "Y1 doğru, Y2 yanlış sanılmış.", "D": "Y2 ve Y3 yanlış sanılmış."},
 beceri="bilgi değerlendirme", mantik="K12", gorsel="gorseller/8.svg", cizim=ciz("D/Y ağacı", "Üç yargı, sekiz çıkış.")))

# 9 K10 hata bulma Fransız İhtilali · kolay
b, hh = G.numarali("Emre'nin notları: Fransız İhtilali", ["1789 yılında Fransa'da başladı.", "Krallığın baskıcı yönetimine karşı bir halk hareketiydi.",
                   "Ümmetçilik ve mutlak monarşi gibi fikirleri yaydı.", "Yaydığı fikirler zamanla Osmanlı aydınlarını da etkiledi."])
G.save(g / "9.svg", b, hh)
S.append(Q(9, "görselli", "kolay", "şema",
 "Emre, Mustafa Kemal'in fikir hayatını etkileyen Fransız İhtilali ile ilgili yukarıdaki notları almıştır.\n\n<b>Emre'nin notlarındaki bilgi hatası hangi numaralı cümlededir?</b>",
 ["1", "2", "3", "4"], "C", "Fransız İhtilali milliyetçilik, özgürlük, eşitlik ve adalet fikirlerini yaymıştır.", "3 yanlış.", "Cevap 3.",
 {"A": "Doğru bilgi.", "B": "Doğru bilgi.", "D": "Doğru bilgi."},
 beceri="hata bulma", mantik="K10", gorsel="gorseller/9.svg", cizim=ciz("numaralı not kartı", "1–4 not.")))

# 10 K4 olumsuz uzun şıklı Mehmet Emin Yurdakul · zor
S.append(Q(10, "uzun şıklı", "zor", "metin",
 "Mustafa Kemal'in gençlik yıllarında eserlerini okuduğu şairlerden biri de “Türk Şairi” olarak anılan Mehmet Emin Yurdakul'dur.\n\n"
 "<b>Aşağıdakilerden hangisi Mehmet Emin Yurdakul'un şiirlerinin özellikleri arasında gösterilemez?</b>",
 ["Halkın kolayca anlayabileceği, yabancı sözcüklerden olabildiğince arındırılmış sade bir Türkçeyle yazılmış olması",
  "Halk şiirimizin geleneksel ölçüsü olan hece ölçüsüyle yazılmış dizelere geniş yer verilmiş olması",
  "Türk milletinin kimliğini ve vatan sevgisini öne çıkaran, millî duyguları güçlendiren konuları işlemesi",
  "Yalnızca sarayda yaşayan dar bir çevrenin anlayabileceği ağır Arapça ve Farsça sözcüklerle süslenmiş olması"],
 "D", "Mehmet Emin Yurdakul sade Türkçe ve hece ölçüsüyle millî şiirler yazmıştır.", "Ağır Arapça-Farsça → onun özelliği değil.", "Cevap: ağır Arapça ve Farsça.",
 {"A": "Sade dil onun özelliğidir.", "B": "Hece ölçüsü onun özelliğidir.", "C": "Millî konular onun özelliğidir."},
 beceri="bilgi değerlendirme", mantik="K4", kok_tipi="olumsuz"))

# 11 H1 numaralı cümleler · kolay
S.append(Q(11, "bağlam", "kolay", "metin",
 "Defne'nin Mustafa Kemal'in doğduğu şehirle ilgili hazırladığı tanıtım yazısı şöyledir:\n"
 "(I) Mustafa Kemal 1881'de Selanik'te doğdu. (II) Selanik, Avrupa ile ticaret yapılan bir liman şehriydi. (III) Bence Selanik, o dönemin en yaşanılır Osmanlı şehriydi. "
 "(IV) Şehirde Türklerin yanında Rum, Yahudi ve Bulgar topluluklar da yaşıyordu.\n\n"
 "<b>Bu yazıdaki numaralanmış cümlelerden hangisi kişisel yorum içermektedir?</b>",
 ["I", "II", "III", "IV"],
 "C", "“Bence” ve “en yaşanılır” ifadeleri kişisel değerlendirmedir.", "III yorum; diğerleri kanıtlanabilir bilgi.", "Cevap III.",
 {"A": "Doğum yeri ve yılı belgelenebilir.", "B": "Liman şehri olduğu belgelenebilir.", "D": "Nüfus yapısı belgelenebilir."},
 beceri="bilgi-yorum ayırt etme", mantik="H1", baglam=True))

# 12 Tip3k analoji Şinasi · kolay
S.append(Q(12, "uzun şıklı", "kolay", "metin",
 "Şinasi, 1860'ta Tercüman-ı Ahval gazetesini çıkararak halkı ülke sorunları hakkında bilgilendirmeyi ve yeni fikirleri geniş kitlelere ulaştırmayı amaçladı. Gazeteler daha sonra Mustafa Kemal'in de yararlandığı önemli fikir kaynakları arasına girdi.\n\n"
 "<b>Aşağıdakilerden hangisi Şinasi'nin bu amacına en çok benzemektedir?</b>",
 ["Bir belediyenin, deprem bilincini artırmak için hazırladığı bilgilendirici bültenleri bütün mahallelere dağıtması",
  "Bir öğrencinin, tuttuğu günlüğü yalnızca kendisi okumak için kilitli bir çekmecede saklaması",
  "Bir şirketin, yeni ürünlerinin fiyatlarını yalnızca kendi yöneticilerine bildirip kimseyle paylaşmaması",
  "Bir kulübün, toplantılarında aldığı kararları üyelerinden ve kamuoyundan özenle gizlemesi"],
 "A", "Bilgiyi geniş kitlelere ulaştırarak toplumu bilinçlendirmek.", "Gazete → halkı bilgilendirme = bülten dağıtma.", "Cevap: belediye bülteni.",
 {"B": "Bilgi paylaşılmıyor.", "C": "Bilgi dar çevrede kalıyor.", "D": "Bilgi gizleniyor."},
 beceri="benzerlik kurma", mantik="Tip3k"))

# 13 K5 Venn Tanzimat – Kanun-i Esasi · zor
b, hh = G.venn("Tanzimat Fermanı", "Kanun-i Esasi", ["1839", "Can ve mal güvenliği"], ["?"], ["1876", "Meclisin açılması"])
G.save(g / "13.svg", b, hh)
S.append(Q(13, "görselli", "zor", "şema",
 "Yukarıdaki şemada Mustafa Kemal'in doğumundan önce Osmanlı Devleti'nde ilan edilen iki belgeye ait bazı bilgiler verilmiş, iki belgenin ortak özelliği “?” ile boş bırakılmıştır.\n\n<b>“?” yerine aşağıdakilerden hangisi yazılabilir?</b>",
 ["Padişahın yetkilerinin kanunlarla sınırlandırılması yönünde atılmış bir adım olması", "Halkın seçtiği temsilcilerden oluşan bir meclisin açılmasını sağlaması",
  "Saltanatın kaldırılarak yeni bir devlet kurulmasını sağlaması", "Mustafa Kemal'in bizzat hazırlanmasında görev aldığı belgeler olması"],
 "A", "İki belgede de padişah, yetkilerinin kanunla sınırlanmasını kabul etmiştir.", "Ortak: kanun üstünlüğü.", "Cevap: padişahın yetkilerinin sınırlanması.",
 {"B": "Yalnızca Kanun-i Esasi'ye aittir.", "C": "Saltanat 1922'de kaldırılmıştır.", "D": "İkisi de Mustafa Kemal doğmadan önce ilan edilmiştir."},
 beceri="karşılaştırma", mantik="K5", gorsel="gorseller/13.svg", cizim=ciz("Venn şeması", "İki küme, ortak alan '?'.")))

# 14 K6 kavram-açıklama eşleştirme · orta
b, hh = G.eslestir([("I", "Meşrutiyet"), ("II", "Anayasa"), ("III", "Millî egemenlik"), ("IV", "Milliyetçilik")],
                   [("a", "Yönetme yetkisinin millete ait olması"), ("b", "Aynı kültürü paylaşan topluluğun kendi devletini kurma isteği"),
                    ("c", "Padişahın yanında seçilmiş bir meclisin de yönetimde yer alması"), ("d", "Devletin yönetimini ve temel hakları düzenleyen en üstün kanun")], "Kavram", "Açıklama")
G.save(g / "14.svg", b, hh)
S.append(Q(14, "görselli", "orta", "şema",
 "Mustafa Kemal'in gençlik yıllarında okuduğu eserlerde sıkça karşılaştığı bazı kavramlar ve açıklamaları yukarıda karışık olarak verilmiştir.\n\n<b>Kavramlar ile açıklamalar doğru eşleştirildiğinde aşağıdakilerden hangisi elde edilir?</b>",
 ["I-c, II-d, III-a, IV-b", "I-d, II-c, III-a, IV-b", "I-c, II-d, III-b, IV-a", "I-a, II-d, III-c, IV-b"],
 "A", "Meşrutiyet seçilmiş meclis; anayasa en üstün kanun; millî egemenlik yetkinin millete ait olması; milliyetçilik kendi devletini kurma isteği.", "I-c, II-d, III-a, IV-b.", "Cevap I-c, II-d, III-a, IV-b.",
 {"B": "Meşrutiyet ile anayasa karıştırılmış.", "C": "Millî egemenlik ile milliyetçilik karıştırılmış.", "D": "Meşrutiyet ile millî egemenlik karıştırılmış."},
 beceri="eşleştirme", mantik="K6", gorsel="gorseller/14.svg", cizim=ciz("eşleştirme tablosu", "Dört kavram, dört açıklama.")))

for n, hd in [(2, "B"), (5, "B"), (7, "D"), (12, "D"), (14, "B")]: tasi(S[n - 1], hd)
set_yaz(KL, KZ[0], KZ[1], 7, S, eski=True)
