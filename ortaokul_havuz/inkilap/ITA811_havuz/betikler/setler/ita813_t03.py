import sys, os; sys.path.insert(0, "/home/claude/fw/standart/araclar"); sys.path.insert(0, "/mnt/project-files/gorseller/inkilap/8")
from hv import *
import gkit as G
import ink_ortak as I
import importlib.util
spec = importlib.util.spec_from_file_location("v813", "/mnt/project-files/gorseller/inkilap/8/ITA.8.1.3/sahneler.py"); V = importlib.util.module_from_spec(spec); spec.loader.exec_module(V)
KL = "ITA813/T03"; g = KOK / KL / "gorseller"; g.mkdir(parents=True, exist_ok=True)
os.environ["VK_SVG"] = "0"
def kay(s, n): s.kaydet(str(g / str(n)), png_genislik=1600); return f"gorseller/{n}.png"
S = []
KZ = ("İTA.8.1.3", "Mustafa Kemal'in Fikir Hayatını Etkileyen Kişiler ve Olaylar")

# 1 K7 beş kart · orta
b, hh = G.olay_kartlari(["II. Meşrutiyet ilan edildi.", "Vatan ve Hürriyet Cemiyeti kuruldu.", "Balkan Savaşları'nda Selanik kaybedildi.",
                         "Mustafa Kemal Harp Akademisinden mezun oldu.", "31 Mart Olayı yaşandı."])
G.save(g / "1.svg", b, hh)
S.append(Q(1, "görselli", "orta", "şema",
 "Yukarıdaki kartlarda Mustafa Kemal'in fikir hayatını etkileyen bazı olaylar karışık olarak verilmiştir.\n\n<b>Bu olayların oluş sırası aşağıdakilerden hangisidir?</b>",
 ["IV - II - I - V - III", "II - IV - I - V - III", "IV - II - V - I - III", "IV - I - II - V - III"],
 "A", "1905 mezuniyet → 1906 cemiyet → 1908 Meşrutiyet → 1909 31 Mart → 1912 Selanik'in kaybı.", "IV-II-I-V-III.", "Cevap A.",
 {"B": "Mezuniyet cemiyetten öncedir.", "C": "31 Mart, Meşrutiyet'ten sonradır.", "D": "Cemiyet, Meşrutiyet'ten öncedir."},
 beceri="kronoloji", mantik="K7", gorsel="gorseller/1.svg", cizim=ciz("olay kartları", "I–V beş olay kartı.")))

# 2 K12 ağaç · kolay
b, hh = G.agac(["Tevfik Fikret, Han-ı Yağma şiirinde haksız kazanç sağlayanları eleştirmiştir.", "Vatan ve Hürriyet Cemiyeti'nin amacı padişahın yetkilerini artırmaktı.",
                "Selanik, Trablusgarp Savaşı sonucunda Osmanlı Devleti'nden ayrılmıştır."])
G.save(g / "2.svg", b, hh)
S.append(Q(2, "görselli", "kolay", "şema",
 "Yukarıdaki etkinlikte her ifade doğru (D) ya da yanlış (Y) olarak değerlendirilip oklar izlenerek bir çıkışa ulaşılmaktadır.\n\n<b>Bütün ifadeleri doğru değerlendiren bir öğrenci hangi çıkışa ulaşır?</b>",
 ["1", "2", "3", "4"], "D", "Han-ı Yağma eleştiri şiiridir; cemiyet meşrutiyeti istemiştir; Selanik Balkan Savaşları'nda kaybedilmiştir.", "D → Y → Y.", "Cevap D (4. çıkış).",
 {"A": "Y2 ve Y3 doğru sanılmış.", "B": "Y2 doğru sanılmış.", "C": "Y3 doğru sanılmış."},
 beceri="bilgi değerlendirme", mantik="K12", gorsel="gorseller/2.svg", cizim=ciz("D/Y ağacı", "Üç yargı, sekiz çıkış.")))

# 3 K6 dörtlü eşleştirme · zor
b, hh = G.eslestir([("I", "Namık Kemal"), ("II", "Tevfik Fikret"), ("III", "Ziya Gökalp"), ("IV", "Mehmet Emin Yurdakul")],
                   [("a", "Türkleşmek, İslamlaşmak, Muasırlaşmak"), ("b", "Türkçe Şiirler"), ("c", "Vatan yahut Silistre"), ("d", "Haluk'un Defteri")], "Yazar", "Eser")
G.save(g / "3.svg", b, hh)
S.append(Q(3, "görselli", "zor", "şema",
 "Yukarıdaki tabloda Mustafa Kemal'in fikir hayatını etkileyen bazı yazarlar ile eserleri karışık olarak verilmiştir.\n\n<b>Yazarlar ile eserler doğru eşleştirildiğinde aşağıdakilerden hangisi elde edilir?</b>",
 ["I-c, II-d, III-a, IV-b", "I-d, II-c, III-a, IV-b", "I-c, II-a, III-d, IV-b", "I-c, II-d, III-b, IV-a"],
 "A", "Vatan yahut Silistre → Namık Kemal; Haluk'un Defteri → Tevfik Fikret; Türkleşmek, İslamlaşmak, Muasırlaşmak → Ziya Gökalp; Türkçe Şiirler → Mehmet Emin Yurdakul.", "I-c, II-d, III-a, IV-b.", "Cevap A.",
 {"B": "Namık Kemal ile Tevfik Fikret ters.", "C": "Tevfik Fikret ile Ziya Gökalp ters.", "D": "Ziya Gökalp ile Mehmet Emin ters."},
 beceri="eşleştirme", mantik="K6", gorsel="gorseller/3.svg", cizim=ciz("eşleştirme tablosu", "Dört yazar, dört eser.")))

# 4 S1 Balkan toprakları · zor
import matplotlib; matplotlib.use("Agg"); import matplotlib.pyplot as plt
fig, ax = plt.subplots(figsize=(6.0, 3.4), dpi=250)
ax.bar(["1911", "1913"], [100, 17], color=["#c9dcef", "#f2d0d8"], edgecolor="#333", width=0.45)
ax.set_ylabel("Osmanlı Devleti'nin Avrupa'daki\ntoprakları (1911 = 100, temsilî)"); ax.set_ylim(0, 110); ax.grid(axis="y", color="#ddd"); ax.set_axisbelow(True); [ax.spines[k].set_visible(False) for k in ("top", "right")]
fig.savefig(g / "4.png", bbox_inches="tight"); plt.close(fig)
S.append(Q(4, "grafikli", "zor", "grafik",
 "Yukarıdaki grafikte Osmanlı Devleti'nin Avrupa'daki topraklarının 1911 ve 1913 yıllarındaki durumu temsilî olarak karşılaştırılmıştır.\n\n"
 "<b>Grafikteki değişime yol açan savaşlar ve bu savaşların Mustafa Kemal'e etkisi aşağıdakilerin hangisinde birlikte doğru verilmiştir?</b>",
 ["Balkan Savaşları — Doğduğu şehir Selanik'in kaybedilmesi onu derinden etkiledi.", "Trablusgarp Savaşı — Selanik'in kaybedilmesi onu derinden etkiledi.",
  "Balkan Savaşları — Ailesi Şam'a göç etmek zorunda kaldı.", "Kırım Savaşı — Manastır'da okurken savaşa gönüllü katıldı."],
 "A", "1912-1913 Balkan Savaşları'nda Rumeli'nin büyük kısmı ve Selanik kaybedilmiştir.", "1911 → 1913 büyük kayıp → Balkan Savaşları; Selanik.", "Cevap A.",
 {"B": "Trablusgarp Kuzey Afrika'dadır.", "C": "Ailesi Şam'a göç etmemiştir.", "D": "Kırım Savaşı 1853-1856'dır."},
 beceri="grafik yorumlama", mantik="S1", gorsel="gorseller/4.png", cizim=ciz("sütun grafiği", "1911 = 100, 1913 ≈ 17 (temsilî).", "matplotlib")))

# 5 K3 harita V03 · orta
s = V.V03()
S.append(Q(5, "görselli", "orta", "resim",
 "Yukarıdaki haritada Mustafa Kemal'in gençlik yıllarında görevli olarak bulunduğu bazı şehirler halkalarla, bu şehirler arasındaki yolculukları da çizgilerle gösterilmiştir. "
 "Çizgilerden biri doğudaki şehirden güneydoğudaki şehre, diğeri güneydoğudaki şehirden batıdaki körfez kıyısında bulunan şehre uzanmaktadır.\n\n"
 "<b>Haritadaki yolculuklar Mustafa Kemal'in hangi gelişmeleriyle ilgilidir?</b>",
 ["Harp Akademisinden sonra Şam'a atanması ve ardından Selanik'e tayin edilmesi", "Selanik'ten Manastır'a Askerî İdadiye gitmesi ve sonra Harbiye'ye girmesi",
  "Manastır'dan İstanbul'a giderek Harbiye'ye başlaması", "Selanik'ten Rapla'daki çiftliğe taşınması"],
 "A", "Mustafa Kemal 1905'te İstanbul'dan Şam'a atanmış, 1907'de Selanik'e tayin edilmiştir.", "İstanbul → Şam → Selanik.", "Cevap A.",
 {"B": "Manastır'a giden çizgi yok; Şam'a uzanan çizgi var.", "C": "Şam'a uzanan çizgiyi açıklamaz.", "D": "Haritadaki çizgilerle ilgisiz."},
 beceri="harita okuma", mantik="K3", gorsel=kay(s, 5), cizim=ciz("harita", "Balkanlar ve Doğu Akdeniz kara haritası; dört halka, iki çizgi (yer adı yazılı değil).", "Claude (vektorkit harita)")))

# 6 K13 V10 (2. kullanım) · orta
s = V.V10(); I.doldur(s, ["Doğduğu şehrin kaybedilmesi onu derinden üzdü.", "Bu savaşlar ona Rumeli'deki Türklerin zor durumunu gösterdi.",
                          "Bu savaşlar sonunda Osmanlı Devleti toprak kazandı."], fs=40)
S.append(Q(6, "görselli", "orta", "resim",
 "Zeynep, Can ve Defne (soldan sağa), Balkan Savaşları'nın Mustafa Kemal'in fikir hayatına etkisiyle ilgili yukarıdaki yorumları yapmıştır.\n\n<b>Hangi öğrencilerin yorumu doğrudur?</b>",
 ["Yalnız Zeynep", "Zeynep ve Can", "Can ve Defne", "Zeynep, Can ve Defne"],
 "B", "Balkan Savaşları'nda Selanik dahil Rumeli kaybedilmiş, Türkler göç etmek zorunda kalmıştır.", "Defne yanlış: toprak kaybedilmiştir.", "Cevap B.",
 {"A": "Can'ın yorumu da doğrudur.", "C": "Defne'nin yorumu yanlıştır.", "D": "Defne'nin yorumu yanlıştır."},
 beceri="görüş değerlendirme", mantik="K13", gorsel=kay(s, 6), cizim=ciz("öğrenciler ve balonlar", "Üç öğrenci, balonlarda yorumlar.", "Claude (vektorkit karma)")))

# 7 Tip3c ordu-siyaset · orta
S.append(Q(7, "bağlam", "orta", "metin",
 "Mustafa Kemal, 1909'da İttihat ve Terakki Cemiyeti'nin Selanik'te yapılan kongresinde subayların siyasetle uğraşmayı bırakmaları gerektiğini savundu. Ona göre siyasete karışan subaylar ordunun disiplinini bozuyor ve orduyu zayıflatıyordu.\n\n"
 "<b>Mustafa Kemal'in bu önerisinin temel amacı aşağıdakilerden hangisidir?</b>",
 ["Ordunun güçlü ve disiplinli kalarak asıl görevi olan vatan savunmasına odaklanması", "Subayların siyasette daha fazla söz sahibi olması",
  "İttihat ve Terakki Cemiyeti'nin kapatılması", "Selanik'in başkent yapılması"],
 "A", "Mustafa Kemal ordunun siyasetten uzak durarak görevine odaklanmasını istemiştir.", "Siyaset → disiplin bozulur → ordu zayıflar.", "Cevap A.",
 {"B": "Tersi.", "C": "Metinde yok.", "D": "İlgisiz."},
 beceri="neden-sonuç", mantik="Tip3c", baglam=True))

# 8 K1 öncüllü · kolay
S.append(Q(8, "öncüllü", "kolay", "metin",
 "Mehmet Emin Yurdakul'un şiirlerinden:\n“Ben bir Türk'üm; dinim, cinsim uludur.\nSinem, özüm ateş ile doludur.”\n\n"
 "Mehmet Emin bu şiirleri, halkın kolayca anlayabileceği sade bir Türkçeyle yazmıştır. Mustafa Kemal de gençlik yıllarında onun şiirlerinden etkilenmiştir.\n\n"
 "Bu bilgilere göre Mehmet Emin Yurdakul ile ilgili,\nI. Türk kimliğini öne çıkardığı,\nII. Sade bir dil kullandığı,\nIII. Ağır Arapça ve Farsça sözcüklerle yazmayı savunduğu\n\n<b>yargılarından hangilerine ulaşılabilir?</b>",
 ["Yalnız I", "Yalnız III", "I ve II", "II ve III"],
 "C", "Mehmet Emin Yurdakul millî ve sade Türkçe şiirin öncülerindendir.", "I ✓ (Ben bir Türk'üm), II ✓ (sade Türkçe), III ✗.", "Cevap C.",
 {"A": "II de ulaşılabilir.", "B": "III metinle çelişir.", "D": "III metinle çelişir."},
 beceri="belge yorumlama", mantik="K1", kok_tipi="öncüllü", baglam=True))

# 9 K2 V07 (2. kullanım) · kolay
s = V.V07()
S.append(Q(9, "görselli", "kolay", "resim",
 "Yukarıdaki haritada Fransız İhtilali'yle yayılan fikirlerin Paris'ten Osmanlı Devleti'ne ulaşması oklarla gösterilmiştir.\n\n"
 "<b>Aşağıdakilerden hangisi bu fikirlerin Osmanlı aydınlarına ulaşmasını sağlayan yollardan biridir?</b>",
 ["Avrupa'da eğitim gören öğrencilerin ve çeviri kitapların bu fikirleri taşıması", "Osmanlı Devleti'nin Fransa'yı fethetmesi", "Fransa'nın Osmanlı Devleti'ne kapitülasyon vermesi", "Fikirlerin yalnızca halk masallarıyla yayılması"],
 "A", "Yeni fikirler öğrenciler, çeviri kitaplar, gazeteler ve yabancı okullar aracılığıyla Osmanlı'ya ulaşmıştır.", "Fikirlerin taşıyıcısı: insanlar ve yayınlar.", "Cevap A.",
 {"B": "Böyle bir fetih yoktur.", "C": "Kapitülasyonları Osmanlı vermiştir.", "D": "Gerçekçi değil."},
 beceri="neden-sonuç", mantik="K2", gorsel=kay(s, 9), cizim=ciz("harita", "Avrupa kara haritası; batıdaki halkadan güneydoğudaki iki halkaya oklar.", "Claude (vektorkit harita)")))

# 10 K5 V01 (2. kullanım) · kolay
s = V.V01()
S.append(Q(10, "görselli", "kolay", "resim",
 "Yukarıdaki görselde gece gizlice toplanan iki kişi canlandırılmıştır. Mustafa Kemal ve arkadaşlarının kurduğu Vatan ve Hürriyet Cemiyeti de çalışmalarını bu şekilde yürütmüştür.\n\n"
 "<b>Vatan ve Hürriyet Cemiyeti'nin amacı ve çalışma yöntemi aşağıdakilerin hangisinde birlikte doğru verilmiştir?</b>",
 ["Amaç: Meşrutiyeti yeniden kurmak — Yöntem: Gizli örgütlenme", "Amaç: Padişahın yetkilerini artırmak — Yöntem: Gizli örgütlenme",
  "Amaç: Meşrutiyeti yeniden kurmak — Yöntem: Açık mitingler", "Amaç: Saltanatı güçlendirmek — Yöntem: Açık mitingler"],
 "A", "Cemiyet baskıcı yönetime karşı meşrutiyeti kurmak için gizli çalışmıştır.", "Gece, gizli toplantı → gizli örgüt; hürriyet → meşrutiyet.", "Cevap A.",
 {"B": "Amaç yanlış.", "C": "Yöntem yanlış: gizli çalışmıştır.", "D": "İkisi de yanlış."},
 beceri="bilgi", mantik="K5", gorsel=kay(s, 10), cizim=ciz("sahne", "Gece, perdesi kapalı odada masa başında iki kişi, lamba.", "Claude (vektorkit karma)")))

# 11 H1 kaynak · orta
S.append(Q(11, "bağlam", "orta", "metin",
 "Bir tarihçi, 20. yüzyılın başında Osmanlı aydınlarının yönetime bakışını araştırmaktadır. Bunun için Tevfik Fikret'in 1901'de yazdığı ve dönemin haksız kazanç sağlayanlarını eleştirdiği Han-ı Yağma şiirini incelemiştir.\n\n"
 "<b>Bu şiir tarihçi için aşağıdakilerden hangisi niteliğindedir?</b>",
 ["Araştırdığı dönemde üretilmiş birinci elden bir kaynak", "Günümüzde yazılmış bir ders kitabı", "Dönemden çok sonra yazılmış bir ansiklopedi maddesi", "Dönemle ilgisi olmayan bir kaynak"],
 "A", "İncelenen dönemde, o dönemi yaşayan biri tarafından üretilen eser birincil kaynaktır.", "1901 şiir → dönemin kendi ürünü.", "Cevap A.",
 {"B": "Şiir ders kitabı değildir.", "C": "Dönemde yazılmıştır.", "D": "Dönemle doğrudan ilgilidir."},
 beceri="kaynak türü", mantik="H1", baglam=True))

# 12 K4 olumsuz uzun şıklı · zor
S.append(Q(12, "uzun şıklı", "zor", "metin",
 "Ziya Gökalp, Türk milletinin hem kendi kültürünü korumasını hem de çağdaş medeniyete ulaşmasını savunmuştur. Onun fikirleri Mustafa Kemal'i ve Cumhuriyet'in kuruluş yıllarını etkilemiştir.\n\n"
 "<b>Aşağıdakilerden hangisi Ziya Gökalp'in savunduğu fikirler arasında gösterilemez?</b>",
 ["Türk milletinin dilini, tarihini ve kültürünü araştırıp korumanın gerekli olduğu",
  "Batı'nın bilim ve tekniğinin alınarak çağdaş medeniyet seviyesine ulaşılması gerektiği",
  "Dilde yabancı kuralların bırakılarak halkın anlayacağı sade bir Türkçenin kullanılması gerektiği",
  "Devletteki bütün milletlerin kendi kimliklerini bırakıp yalnızca tek bir Osmanlı kimliğinde birleşmesi gerektiği"],
 "D", "Ziya Gökalp Türkçülük akımının öncüsüdür; D Osmanlıcılık düşüncesidir.", "Türkleşmek, İslamlaşmak, Muasırlaşmak; D bu düşünceye uymaz.", "Cevap D.",
 {"A": "Türkleşmek.", "B": "Muasırlaşmak.", "C": "Dilde sadeleşme."},
 beceri="ilişkilendirme", mantik="K4", kok_tipi="olumsuz"))

# 13 Tip3k analoji · zor
S.append(Q(13, "uzun şıklı", "zor", "metin",
 "Mustafa Kemal, 1910 yılında Fransa'da yapılan büyük askerî tatbikatları izlemek üzere gönderildi. Avrupa ordularının eğitimini ve teknolojisini yakından inceledi, gözlemlerini not ederek dönüşünde raporlarla paylaştı.\n\n"
 "<b>Aşağıdaki öğrencilerden hangisinin davranışı Mustafa Kemal'in bu davranışına en çok benzemektedir?</b>",
 ["Defne'nin, şehrindeki bilim fuarında başka okulların projelerini inceleyip notlar alması ve okulundaki bilim kulübüne bu gözlemleri sunması",
  "Can'ın, hafta sonu arkadaşlarıyla sinemaya gidip izlediği filmi kimseyle konuşmadan unutması",
  "Elif'in, okul gezisinde gördüğü müzede hiçbir şey not almadan yalnızca fotoğraf çekip eve dönmesi",
  "Emre'nin, okulunun futbol takımına seçilmek için her gün yalnız başına antrenman yapması"],
 "A", "Başkalarının deneyimlerini yerinde gözlemleyip öğrendiklerini kendi kurumuna aktarmak.", "Gözlem + not + paylaşım = Defne.", "Cevap A.",
 {"B": "Gözlem ve paylaşım yok.", "C": "Not ve paylaşım yok.", "D": "Gözlem ve aktarım yok."},
 beceri="benzerlik kurma", mantik="Tip3k"))

# 14 K10 hata bulma · kolay
b, hh = G.numarali("Elif'in notları: Vatan ve Hürriyet Cemiyeti", ["1906 yılında Şam'da kuruldu.", "Kurucuları arasında Mustafa Kemal de vardı.",
                   "Amacı meşrutiyeti yeniden ilan ettirmekti.", "Padişahın desteğiyle açıkça çalışmalarını yürüttü."])
G.save(g / "14.svg", b, hh)
S.append(Q(14, "görselli", "kolay", "şema",
 "Elif, Vatan ve Hürriyet Cemiyeti ile ilgili yukarıdaki notları almıştır.\n\n<b>Elif'in notlarındaki bilgi hatası hangi numaralı cümlededir?</b>",
 ["1", "2", "3", "4"], "D", "Cemiyet baskıcı yönetime karşı gizli kurulmuştur.", "4 yanlış: gizli çalıştı.", "Cevap D.",
 {"A": "Doğru bilgi.", "B": "Doğru bilgi.", "C": "Doğru bilgi."},
 beceri="hata bulma", mantik="K10", gorsel="gorseller/14.svg", cizim=ciz("numaralı not kartı", "1–4 not.")))

for n, hd in [(1, "B"), (3, "C"), (4, "B"), (5, "C"), (7, "D"), (10, "C"), (12, "A"), (13, "D")]: tasi(S[n - 1], hd)
set_yaz(KL, KZ[0], KZ[1], 3, S, eski=True)
