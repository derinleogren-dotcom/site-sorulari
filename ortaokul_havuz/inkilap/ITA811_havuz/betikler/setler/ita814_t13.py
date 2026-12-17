import sys, os; sys.path.insert(0, "/home/claude/fw/standart/araclar"); sys.path.insert(0, "/mnt/project-files/gorseller/inkilap/8")
from hv import *
import gkit as G
import ink_ortak as I
import importlib.util
spec = importlib.util.spec_from_file_location("v814", "/mnt/project-files/gorseller/inkilap/8/ITA.8.1.4/sahneler.py"); V = importlib.util.module_from_spec(spec); spec.loader.exec_module(V)
KL = "ITA814/T13"; g = KOK / KL / "gorseller"; g.mkdir(parents=True, exist_ok=True)
os.environ["VK_SVG"] = "0"
def kay(s, n): s.kaydet(str(g / str(n)), png_genislik=1600); return f"gorseller/{n}.png"
S = []
KZ = ("İTA.8.1.4", "Mustafa Kemal'in Askerlik Hayatı ve Kişilik Özellikleri")
import matplotlib; matplotlib.use("Agg"); import matplotlib.pyplot as plt


# 1 K3 Avrupa haritası · orta
h = I.Harita((-1.5, 40.5, 30.0, 54.5), 1600).kara()
for (lo, la), r in (((2.30, 49.89), "1"), ((12.87, 50.23), "2"), ((12.50, 41.90), "3"), ((23.32, 42.70), "4")):
    x, y = h.xy(lo, la); h.ham(I.halka_yazi(x, y, r, r=72, fs=66))
s = h.sahne(0)
S.append(Q(1, "görselli", "orta", "resim",
 "Yukarıdaki haritada Avrupa'daki bazı yerler numaralarla gösterilmiştir. Mustafa Kemal 1910'da bir ülkede yapılan askerî manevraları izlemiş, 1918 yazında ise tedavi için bir kaplıca şehrine gitmiştir.\n\n"
 "<b>Mustafa Kemal'in manevraları izlediği bölge ile tedavi gördüğü şehir haritada sırasıyla hangi numaralarla gösterilmiştir?</b>",
 ["1 – 2", "2 – 1", "3 – 2", "1 – 4"],
 "A", "Pikardi manevraları Fransa'nın kuzeyinde (1), Karlsbad (2) Bohemya'dadır.", "Pikardi = 1, Karlsbad = 2.", "Cevap 1 – 2.",
 {"B": "Sıra ters verilmiştir.", "C": "3 Roma'dır.", "D": "4 Sofya'dır."},
 beceri="harita okuma", mantik="K3", gorsel=kay(s, 1), cizim=ciz("harita", "Avrupa kara haritası; dört numaralı halka.", "Claude (vektorkit harita)")))

# 2 Tip3d Karlsbad sonrası cepheye dönüş · orta
S.append(Q(2, "bağlam", "orta", "metin",
 "Mustafa Kemal, 1918 yazında Karlsbad'daki tedavisi tamamen bitmeden İstanbul'a döndü. Kısa süre sonra yeniden 7. Ordu Komutanlığına atanarak Suriye Cephesi'ne gitti ve savaşın en zor günlerinde birliklerinin başında bulundu.\n\n"
 "<b>Bu bilgiler Mustafa Kemal ile ilgili aşağıdaki yargılardan hangisini destekler?</b>",
 ["Sağlık sorunlarını, vatan savunmasındaki görevinin önüne koymadığı", "Cephede görev almaktan kaçındığı",
  "Tedavisini tamamlamak için savaşın bitmesini beklediği", "Askerî görevler yerine yurt dışında kalmayı tercih ettiği"],
 "A", "Tedavisi bitmeden cepheye dönmek görev bilinci ve fedakârlıktır.", "Tedavi bitmeden → cephe.", "Cevap: sağlığını görevinin önüne koymaması.",
 {"B": "Metnin tersidir.", "C": "Savaş bitmeden dönmüştür.", "D": "Yurda dönüp cepheye gitmiştir."},
 beceri="kanıt-yargı ilişkisi", mantik="Tip3d", baglam=True))

# 3 K8 kavram kendini geliştirme · kolay
b, hh = G.kavram("Mustafa Kemal'in kendini geliştirmesi", ["Selanik'te Fransızca öğrenmesi", "Fransa'daki askerî manevraları izlemesi", "?"])
G.save(g / "3.svg", b, hh)
S.append(Q(3, "görselli", "kolay", "şema",
 "Yukarıdaki kavram haritasında Mustafa Kemal'in kendini geliştirme çabalarına örnekler verilmiş, biri “?” ile boş bırakılmıştır.\n\n<b>“?” yerine aşağıdakilerden hangisi yazılabilir?</b>",
 ["Karlsbad'da tedavi görürken de okumayı ve not tutmayı sürdürmesi", "Conkbayırı'nda saldırıyı askerlerinin önünde yönetmesi",
  "Mondros'tan sonra İskenderun'un teslimine karşı çıkması", "Halep'in kuzeyinde savunma hattı kurması"],
 "A", "Okumak ve not tutmak kendini geliştirmedir.", "Okuma + not → kendini geliştirme.", "Cevap: Karlsbad'da okumayı sürdürmesi.",
 {"B": "Cesarettir.", "C": "Vatanseverliktir.", "D": "Soğukkanlılık ve teşkilatçılıktır."},
 beceri="kavram-olay ilişkisi", mantik="K8", gorsel="gorseller/3.svg", cizim=ciz("kavram haritası", "Merkez ve üç dal; biri '?'.")))

# 4 K1 öncüllü Halep hattı · zor
S.append(Q(4, "öncüllü", "zor", "metin",
 "1918 sonbaharında İngilizler karşısında geri çekilen Osmanlı birlikleri dağılma tehlikesiyle karşı karşıyaydı. Mustafa Kemal bu birlikleri toplayarak Halep'in kuzeyinde bir savunma hattı kurdu. Mondros Ateşkes Antlaşması imzalandığında bu hat Osmanlı ordusunun elindeydi. "
 "Daha sonra Misakımillî'de güney sınırı belirlenirken bu hat esas alındı.\n\n"
 "<b>Bu bilgilere göre aşağıdaki yargılardan hangilerine ulaşılabilir?</b>\n\n"
 "I. Kurulan hat, sonraki dönemde sınırların belirlenmesinde etkili olmuştur.\n"
 "II. Mustafa Kemal düzensiz bir geri çekilmeyi düzenli bir savunmaya dönüştürmüştür.\n"
 "III. Halep şehri İngilizlere karşı korunmuştur.",
 ["Yalnız I", "I ve II", "I ve III", "II ve III"],
 "B", "Hat Misakımillî'ye esas olmuştur (I), dağılan birlikler toplanmıştır (II); hat Halep'in kuzeyindedir, Halep kaybedilmiştir (III ✗).", "I ✓, II ✓, III ✗.", "Cevap I ve II.",
 {"A": "II de doğrudur.", "C": "III yanlıştır.", "D": "III yanlıştır."},
 beceri="çıkarım", mantik="K1", kok_tipi="öncüllü"))

# 5 S1 müze pasta grafik · orta
fig, ax = plt.subplots(figsize=(5.6, 3.6), dpi=280)
dl = ["Çanakkale", "Suriye-Filistin", "Trablusgarp", "Kafkas", "Balkan Savaşları"]; dv = [45, 20, 15, 12, 8]
w, t, at = ax.pie(dv, labels=dl, autopct="%%%1.0f", startangle=90, colors=["#5b7db1", "#c0504d", "#e3a33b", "#9bbb59", "#8064a2"], textprops={"fontsize": 11.5}, pctdistance=0.72)
for a in at: a.set_color("white"); a.set_fontsize(11.5)
ax.set_title("Hayalî bir müzenin “Askerlik Yılları” bölümündeki\neserlerin dönemlere göre dağılımı", fontsize=12)
fig.savefig(g / "5.png", bbox_inches="tight"); plt.close(fig)
S.append(Q(5, "grafikli", "orta", "grafik",
 "Yukarıdaki grafikte hayalî bir müzenin “Askerlik Yılları” bölümündeki eserlerin dönemlere göre dağılımı verilmiştir. Müze yöneticileri, en az eserin bulunduğu dönemle ilgili yeni bir eser eklemek istemektedir.\n\n"
 "<b>Müzeye eklenecek eser aşağıdakilerden hangisi olmalıdır?</b>",
 ["Mustafa Kemal'in Bolayır'da kolordu kurmayı olarak görev yaptığı döneme ait bir harita", "Muş ve Bitlis'in geri alınmasını anlatan bir belge",
  "Tobruk'taki başarıyı anlatan bir gazete haberi", "Conkbayırı taarruzunu gösteren bir resim"],
 "A", "En küçük dilim Balkan Savaşları'dır (%8); Bolayır görevi bu döneme aittir.", "En küçük dilim: Balkan Savaşları.", "Cevap: Bolayır dönemine ait harita.",
 {"B": "Kafkas'a aittir (%12).", "C": "Trablusgarp'a aittir (%15).", "D": "Çanakkale'ye aittir; en büyük dilimdir."},
 beceri="grafik yorumlama", mantik="S1", gorsel="gorseller/5.png", cizim=ciz("pasta grafik", "Beş dönem, yüzdeler.", "matplotlib")))

# 6 K13 kartlar rütbe-unvan · kolay
b, hh = G.kartlar([("Elif", "Kolağası rütbesi, yüzbaşı ile binbaşı arasında yer alır.", 1),
                   ("Can", "Mustafa Kemal, general rütbesine Çanakkale Savaşları'ndan önce yükselmiştir.", 0),
                   ("Defne", "Mustafa Kemal'e “Paşa” denmeye general olduktan sonra başlanmıştır.", 3)])
G.save(g / "6.svg", b, hh)
S.append(Q(6, "görselli", "kolay", "şema",
 "Öğrenciler, Mustafa Kemal'in rütbeleri ve unvanlarıyla ilgili yukarıdaki bilgileri paylaşmıştır.\n\n<b>Hangi öğrencilerin paylaştığı bilgi doğrudur?</b>",
 ["Yalnız Elif", "Elif ve Can", "Elif ve Defne", "Can ve Defne"],
 "C", "Kolağası yüzbaşı ile binbaşı arasındadır; generallik 1916'dadır, Çanakkale'den sonradır; general olunca “Paşa” unvanı kullanılmıştır.", "Elif ✓, Can ✗, Defne ✓.", "Cevap Elif ve Defne.",
 {"A": "Defne de doğrudur.", "B": "Can yanlıştır.", "D": "Can yanlıştır."},
 beceri="görüş değerlendirme", mantik="K13", gorsel="gorseller/6.svg", cizim=ciz("öğrenci kartları", "Üç öğrenci bilgisi.")))

# 7 Tip3c Trablusgarp iç bölgeler · zor
S.append(Q(7, "bağlam", "zor", "metin",
 "İtalya 1911'de Trablusgarp'a saldırdığında kıyıdaki şehirleri kısa sürede ele geçirdi. Ancak savaş boyunca iç bölgelere ilerlemekte zorlandı. Osmanlı Devleti ise bölgeye deniz yoluyla düzenli ordu gönderememişti.\n\n"
 "<b>İtalyanların iç bölgelere ilerlemekte zorlanmasında aşağıdakilerden hangisinin etkili olduğu söylenebilir?</b>",
 ["Mustafa Kemal gibi gönüllü subayların yerel halkı örgütleyerek direniş başlatması", "İtalyan donanmasının Akdeniz'de Osmanlı donanmasına yenilmesi",
  "İngiltere'nin Mısır üzerinden Osmanlı'ya büyük bir ordu göndermesi", "Balkan devletlerinin İtalya'ya savaş açması"],
 "A", "Düzenli ordu yokken gönüllü subayların örgütlediği yerel direniş İtalyanları durdurmuştur.", "Ordu yok → gönüllü subay + yerel halk.", "Cevap: gönüllü subayların yerel halkı örgütlemesi.",
 {"B": "İtalyan donanması üstündü.", "C": "İngiltere geçişe izin vermemişti.", "D": "Balkan devletleri Osmanlı'ya savaş açmıştır."},
 beceri="neden-sonuç", mantik="Tip3c", baglam=True))

# 8 K12 ağaç D-Y-D · orta
b, hh = G.agac(["Mustafa Kemal, 1905'te Harp Akademisi'ni kurmay yüzbaşı olarak bitirmiştir.", "Mustafa Kemal, 1917'de Alman ordusunda komutan olarak görev yapmıştır.",
                "Mustafa Kemal, Çanakkale'de Anafartalar Grubu Komutanlığı yapmıştır."])
G.save(g / "8.svg", b, hh)
S.append(Q(8, "görselli", "orta", "şema",
 "Yukarıdaki etkinlikte her ifade doğru (D) ya da yanlış (Y) olarak değerlendirilip oklar izlenerek bir çıkışa ulaşılmaktadır.\n\n<b>Bütün ifadeleri doğru değerlendiren bir öğrenci hangi çıkışa ulaşır?</b>",
 ["1", "3", "5", "7"], "B", "1905'te kurmay yüzbaşı olmuştur; Almanya'ya yalnızca gezi için gitmiştir; Anafartalar Grubu Komutanlığı doğrudur.", "D → Y → D.", "Cevap 3. çıkış.",
 {"A": "Y2 doğru sanılmış.", "C": "Y1 yanlış, Y2 doğru sanılmış.", "D": "Y1 ve Y2 yanlış sanılmış."},
 beceri="bilgi değerlendirme", mantik="K12", gorsel="gorseller/8.svg", cizim=ciz("D/Y ağacı", "Üç yargı, sekiz çıkış.")))

# 9 K10 hata bulma Sofya-Çanakkale · kolay
b, hh = G.numarali("Ali'nin notları: Sofya'dan Çanakkale'ye", ["Osmanlı savaşa girince cepheye gitmek için başvurdu.", "19. Tümen'i Tekirdağ'da kurdu.",
                   "19. Tümen ile Gelibolu Yarımadası'na geçti.", "25 Nisan 1915'te Seddülbahir'de düşmanı karşıladı."])
G.save(g / "9.svg", b, hh)
S.append(Q(9, "görselli", "kolay", "şema",
 "Ali, Mustafa Kemal'in 1914–1915 yıllarındaki görevleriyle ilgili yukarıdaki notları almıştır.\n\n<b>Ali'nin notlarındaki bilgi hatası hangi numaralı cümlededir?</b>",
 ["1", "2", "3", "4"], "D", "25 Nisan'da 19. Tümen Arıburnu'nda düşmanı karşılamıştır; Seddülbahir'de değil.", "4 yanlış.", "Cevap 4.",
 {"A": "Doğru bilgi.", "B": "Doğru bilgi.", "C": "Doğru bilgi."},
 beceri="hata bulma", mantik="K10", gorsel="gorseller/9.svg", cizim=ciz("numaralı not kartı", "1–4 not.")))

# 10 K4 olumsuz uzun şıklı yurt dışı gözlemler · zor
S.append(Q(10, "uzun şıklı", "zor", "metin",
 "Mustafa Kemal, askerlik hayatı boyunca bulunduğu yabancı ülkelerde edindiği gözlemleri ülkesinin yararına kullanmaya çalışmıştır.\n\n"
 "<b>Aşağıdakilerden hangisi Mustafa Kemal'in yabancı ülkelerde bulunduğu sırada yaptığı çalışmalar arasında gösterilemez?</b>",
 ["Sofya'da askerî ataşe olarak bulunduğu sırada Bulgar meclisinin çalışmalarını ve ülkenin siyasi hayatını izlemesi",
  "1910'da Fransa'da yapılan Pikardi manevralarını izleyerek Avrupa ordularının eğitim yöntemlerini tanıması",
  "1917'deki Almanya gezisinde Alman cephesini yerinde inceleyerek savaşın gidişatı hakkında değerlendirme yapması",
  "Londra'da İngiliz donanmasının çalışmalarını inceleyerek Osmanlı donanması için ayrıntılı bir rapor hazırlaması"],
 "D", "Mustafa Kemal'in Londra'da donanma incelemesi yoktur.", "D gerçek değil.", "Cevap: Londra'da donanma incelemesi.",
 {"A": "Sofya'da yapmıştır.", "B": "1910'da yapmıştır.", "C": "1917'de yapmıştır."},
 beceri="bilgi değerlendirme", mantik="K4", kok_tipi="olumsuz"))

# 11 H1 iki kaynak bakış açısı · kolay
b, hh = G.numarali("İki kaynak: 25 Nisan 1915", ["Türk kaynağı: “19. Tümen, düşmanın tepelere ulaşmasını engelledi.”", "Avustralya kaynağı: “Çıkarma yapan birliklerimiz beklenmedik bir direnişle karşılaşarak ilerleyemedi.”"])
G.save(g / "11.svg", b, hh)
S.append(Q(11, "görselli", "kolay", "şema",
 "Yukarıda Arıburnu çıkarmasını anlatan iki farklı kaynaktan alınmış canlandırma ifadeler verilmiştir.\n\n<b>Bu iki kaynakla ilgili aşağıdakilerden hangisi söylenebilir?</b>",
 ["Aynı olayı farklı tarafların bakış açısıyla anlatmaktadır.", "Birbiriyle ilgisi olmayan iki farklı olayı anlatmaktadır.",
  "Olayın tarihini birbirinden farklı vermektedir.", "Olayın sonucunu birbirine zıt biçimde aktarmaktadır."],
 "A", "İki kaynak da düşmanın ilerleyemediğini anlatır; biri savunan, diğeri çıkarma yapan tarafın gözünden.", "Aynı olay, iki taraf.", "Cevap: farklı bakış açıları.",
 {"B": "İkisi de 25 Nisan çıkarmasıdır.", "C": "Tarih aynıdır.", "D": "Sonuç aynıdır: ilerleme durmuştur."},
 beceri="kaynak karşılaştırma", mantik="H1", gorsel="gorseller/11.svg", cizim=ciz("numaralı kaynak kartı", "İki kaynak ifadesi.")))

# 12 Tip3k analoji çeviri · zor
S.append(Q(12, "uzun şıklı", "zor", "metin",
 "Mustafa Kemal, askerî eğitim konusunda yararlı bulduğu Almanca bir eseri Türkçeye çevirerek Türk subaylarının da bu bilgilerden yararlanmasını sağlamıştır.\n\n"
 "<b>Aşağıdakilerden hangisi Mustafa Kemal'in bu davranışına en çok benzemektedir?</b>",
 ["Bir öğretmenin, yabancı dildeki yararlı bir kaynağı öğrencilerinin de okuyabilmesi için Türkçeye çevirip sınıfıyla paylaşması",
  "Bir öğretmenin, yabancı dildeki bir kaynağı yalnızca kendi bilgisini artırmak için okuyup kimseyle paylaşmaması",
  "Bir öğrencinin, anlamadığı yabancı dildeki bir kitabı okumayı bırakması",
  "Bir kütüphanecinin, yabancı dildeki kitapları rafından kaldırması"],
 "A", "Yararlı bilgiyi çevirip başkalarının yararına sunmak.", "Çeviri + paylaşım ↔ çeviri + sınıfla paylaşım.", "Cevap: kaynağı çevirip paylaşan öğretmen.",
 {"B": "Paylaşım yoktur.", "C": "Çeviri ve paylaşım yoktur.", "D": "Bilgiye erişim engellenmiştir."},
 beceri="benzerlik kurma", mantik="Tip3k"))

# 13 K5 Venn Edirne – Selanik · orta
b, hh = G.venn("Edirne", "Selanik", ["II. Balkan Savaşı'nda geri alındı", "Bugün Türkiye'de"], ["?"], ["Geri alınamadı", "Mustafa Kemal'in doğduğu şehir"])
G.save(g / "13.svg", b, hh)
S.append(Q(13, "görselli", "orta", "şema",
 "Yukarıdaki şemada iki şehirle ilgili bazı bilgiler verilmiş, iki şehrin ortak özelliği “?” ile boş bırakılmıştır.\n\n<b>“?” yerine aşağıdakilerden hangisi yazılabilir?</b>",
 ["I. Balkan Savaşı sırasında Osmanlı Devleti'nin elinden çıkan şehirler olması", "Bugün Türkiye sınırları dışında kalan şehirler olması",
  "Savaştan sonra geri alınan şehirler olması", "I. Dünya Savaşı sırasında kaybedilen şehirler olması"],
 "A", "Selanik Kasım 1912'de, Edirne Mart 1913'te I. Balkan Savaşı sırasında kaybedilmiştir.", "Ortak: I. Balkan Savaşı'nda kaybedilme.", "Cevap: I. Balkan Savaşı'nda elden çıkma.",
 {"B": "Edirne Türkiye'dedir.", "C": "Selanik geri alınamamıştır.", "D": "Balkan Savaşları'nda kaybedilmişlerdir."},
 beceri="karşılaştırma", mantik="K5", gorsel="gorseller/13.svg", cizim=ciz("Venn şeması", "İki küme, ortak alan '?'.")))

# 14 K6 eser-özellik eşleştirme · kolay
b, hh = G.eslestir([("I", "Takımın Muharebe Talimi"), ("II", "Cumalı Ordugâhı"), ("III", "Bölüğün Muharebe Talimi"), ("IV", "Zabit ve Kumandan ile Hasbıhal")],
                   [("a", "1918'de yayımlanan, komutanlığa dair öğütler"), ("b", "1908'de Almancadan çevrilen eser"),
                    ("c", "1909'da süvari tatbikatlarını anlatan eser"), ("d", "1912'de yayımlanan bölük eğitimi eseri")], "Eser", "Özellik")
G.save(g / "14.svg", b, hh)
S.append(Q(14, "görselli", "kolay", "şema",
 "Yukarıda Mustafa Kemal'in askerî konulardaki bazı eserleri ile bu eserlerin özellikleri karışık olarak verilmiştir.\n\n<b>Eserler ile özellikler doğru eşleştirildiğinde aşağıdakilerden hangisi elde edilir?</b>",
 ["I-b, II-c, III-d, IV-a", "I-c, II-b, III-d, IV-a", "I-b, II-d, III-c, IV-a", "I-a, II-c, III-d, IV-b"],
 "A", "Takımın Muharebe Talimi 1908 çeviri, Cumalı Ordugâhı 1909 süvari, Bölüğün Muharebe Talimi 1912, Hasbıhal 1918.", "I-b, II-c, III-d, IV-a.", "Cevap I-b, II-c, III-d, IV-a.",
 {"B": "I ile II karıştırılmış.", "C": "II ile III karıştırılmış.", "D": "I ile IV karıştırılmış."},
 beceri="eşleştirme", mantik="K6", gorsel="gorseller/14.svg", cizim=ciz("eşleştirme tablosu", "Dört eser, dört özellik.")))

for n, hd in [(3, "B"), (5, "B"), (1, "C"), (12, "C"), (10, "D"), (14, "D")]: tasi(S[n - 1], hd)
set_yaz(KL, KZ[0], KZ[1], 13, S, eski=True)
