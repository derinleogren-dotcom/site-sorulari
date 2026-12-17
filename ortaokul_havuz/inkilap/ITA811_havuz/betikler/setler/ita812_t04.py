import sys, os; sys.path.insert(0, "/home/claude/fw/standart/araclar"); sys.path.insert(0, "/mnt/project-files/gorseller/inkilap/8")
from hv import *
import gkit as G
import ink_ortak as I
import importlib.util
spec = importlib.util.spec_from_file_location("v812", "/mnt/project-files/gorseller/inkilap/8/ITA.8.1.2/sahneler.py"); V = importlib.util.module_from_spec(spec); spec.loader.exec_module(V)
KL = "ITA812/T04"; g = KOK / KL / "gorseller"; g.mkdir(parents=True, exist_ok=True)
os.environ["VK_SVG"] = "0"
def kay(s, n): s.kaydet(str(g / str(n)), png_genislik=1600); return f"gorseller/{n}.png"
S = []

# 1 K2 liman · orta
s = V.V11()
S.append(Q(1, "görselli", "orta", "resim",
 "Yukarıdaki görselde 19. yüzyılın sonlarında Selanik limanı canlandırılmıştır. Mustafa Kemal'in doğduğu Selanik; Türklerin yanı sıra Rumların, Yahudilerin ve Bulgarların bir arada yaşadığı, "
 "Avrupa ile ticaret yapılan önemli bir liman şehriydi. Limana gelen gemilerle Avrupa'dan yalnızca mallar değil, gazeteler, kitaplar ve yeni düşünceler de geliyordu.\n\n"
 "<b>Buna göre Selanik'te büyümesinin Mustafa Kemal'e sağladığı en önemli katkı aşağıdakilerden hangisidir?</b>",
 ["Farklı kültürleri ve Avrupa'daki yeni düşünceleri erken yaşta tanıması", "Denizcilik mesleğini seçmeye karar vermesi", "Ailesinin ticaret işini sürdürmesi", "Yalnızca kendi mahallesindeki insanlarla iletişim kurması"],
 "A", "Selanik'in çok kültürlü bir liman şehri olması, Mustafa Kemal'in farklı kültürleri ve yeni fikirleri erken tanımasını sağlamıştır.", "Farklı milletler bir arada; Avrupa'dan kitap, gazete, düşünce geliyor.", "Cevap A.",
 {"B": "Denizci olmadı; asker oldu.", "C": "Ticaretle uğraşmadı.", "D": "Metindeki çok kültürlü ortamla çelişir."},
 beceri="çevre-kişilik ilişkisi", mantik="K2", gorsel=kay(s, 1), cizim=ciz("sahne", "Liman: kıyıda ahşap evler ve cami, denizde yelkenli ile buharlı gemi, rıhtımda esnaf ve kağnı.", "Claude (vektorkit karma)")))

# 2 K5 çok sütunlu harita · orta
h = I.Harita((19.5, 38.8, 30.0, 43.0), 1600).kara()
SEL, MAN, IST = (22.94, 40.64), (21.33, 41.03), (28.97, 41.01)
h.ok([SEL, (22.1, 41.0), MAN]); h.ok([SEL, (24.5, 40.75), (26.6, 40.9), IST])
for (lo, la), r in ((MAN, "I"), (SEL, "II"), (IST, "III")): x, y = h.xy(lo, la); h.ham(I.halka_yazi(x, y, r))
S.append(Q(2, "görselli", "orta", "resim",
 "Yukarıdaki haritada Mustafa Kemal'in askerî öğrenimi sırasında bulunduğu üç şehir I, II ve III ile, bu şehirler arasındaki yolculukları da çizgilerle gösterilmiştir.\n\n"
 "<b>Numaralı şehirlerde Mustafa Kemal'in okuduğu askerî okullar aşağıdakilerin hangisinde doğru verilmiştir?</b>",
 ["I: Askerî İdadi — II: Askerî Rüştiye — III: Harbiye", "I: Askerî Rüştiye — II: Askerî İdadi — III: Harbiye",
  "I: Harbiye — II: Askerî Rüştiye — III: Askerî İdadi", "I: Askerî İdadi — II: Harbiye — III: Askerî Rüştiye"],
 "A", "Askerî Rüştiye Selanik'te, Askerî İdadi Manastır'da, Harbiye İstanbul'dadır.", "I Manastır (iç kesim, batı), II Selanik (körfez kıyısı, okların başladığı yer), III İstanbul (doğu).", "Cevap A.",
 {"B": "Selanik ile Manastır karıştırılmış.", "C": "İstanbul ile Manastır karıştırılmış.", "D": "Selanik ile İstanbul karıştırılmış."},
 beceri="harita okuma", mantik="K5", gorsel=kay(h.sahne(0), 2), cizim=ciz("harita", "Balkanlar ve Marmara kara haritası; ortadaki halkadan batıya ve doğuya iki çizgi, üç numaralı halka (yer adı yazılı değil).", "Claude (vektorkit harita)")))

# 3 K13 dört öğrenci · zor (olumsuz)
s = V.V07(); I.doldur(s, ["Çiftlikte yaşaması, köy hayatını tanımasını sağladı.",
                          "Farklı şehirlerde okuması, farklı çevreleri tanımasını sağladı.",
                          "Edebiyatla ilgilenmesi, konuşma becerisini geliştirdi.",
                          "Askerî okulda okuduğu için yalnızca askerlikle ilgilendi."], fs=40)
S.append(Q(3, "görselli", "zor", "resim",
 "Bir sınıfta Mustafa Kemal'in çocukluk ve öğrenim hayatı işlendikten sonra Elif, Can, Defne ve Ali (soldan sağa) yukarıdaki yorumları yapmıştır.\n\n"
 "<b>Bu öğrencilerden hangisinin yorumu Mustafa Kemal'in hayatıyla ilgili bilgilerle desteklenemez?</b>",
 ["Elif", "Can", "Defne", "Ali"],
 "D", "Mustafa Kemal askerî okullarda okurken edebiyat, tarih, yabancı dil ve siyasetle de ilgilenmiştir.", "Ali'nin 'yalnızca askerlik' yargısı yanlıştır.", "Cevap D.",
 {"A": "Doğru: Rapla çiftliğinde yaşadı.", "B": "Doğru: Selanik, Manastır, İstanbul.", "C": "Doğru: Ömer Naci etkisiyle şiir, hitabet."},
 beceri="görüş değerlendirme", mantik="K13", kok_tipi="olumsuz", gorsel=kay(s, 3), cizim=ciz("öğrenciler ve balonlar", "Dört öğrenci, başlarının üstünde konuşma balonlarında yorumlar.", "Claude (vektorkit karma)")))

# 4 K2 askerî okul · kolay
s = V.V08()
S.append(Q(4, "görselli", "kolay", "resim",
 "Yukarıdaki görselde Mustafa Kemal'in okuduğu okullara benzeyen bir askerî okul binası canlandırılmıştır. Bu okullarda öğrenciler belirli saatlerde kalkar, "
 "derslere düzenli girer, kurallara uyar ve yapacakları işleri önceden planlardı.\n\n"
 "<b>Böyle bir okulda okumak Mustafa Kemal'in en çok hangi özelliğinin gelişmesine katkı sağlamıştır?</b>",
 ["Disiplinli ve planlı çalışma alışkanlığı", "Ticarete duyduğu ilgi", "Tarım işlerindeki becerisi", "Denizcilik bilgisi"],
 "A", "Askerî okulların düzeni Mustafa Kemal'de disiplin ve planlı çalışma alışkanlığını geliştirmiştir.", "Kurallar, düzenli ders, plan → disiplin.", "Cevap A.",
 {"B": "Okul ortamıyla ilgisiz.", "C": "Okul ortamıyla ilgisiz.", "D": "Okul ortamıyla ilgisiz."},
 beceri="çıkarım", mantik="K2", gorsel=kay(s, 4), cizim=ciz("sahne", "İki katlı taş okul binası, önünde dönem üniformalı askerler.", "Claude (vektorkit karma)")))

# 5 K1 öncüllü okuma masası · kolay
s = V.V09()
S.append(Q(5, "öncüllü", "kolay", "resim",
 "Mustafa Kemal öğrencilik yıllarından başlayarak çok kitap okudu. Tarih, edebiyat ve felsefe kitaplarını okurken önemli gördüğü yerlerin altını çizer, sayfa kenarlarına kendi düşüncelerini not ederdi. "
 "Yukarıdaki görselde böyle bir okuma masası canlandırılmıştır.\n\n"
 "Bu bilgilere göre Mustafa Kemal ile ilgili,\nI. Okumayı bir alışkanlık hâline getirdiği,\nII. Okuduklarını üzerinde düşünerek incelediği,\nIII. Yalnızca ders kitaplarını okuduğu\n\n<b>yargılarından hangilerine ulaşılabilir?</b>",
 ["Yalnız I", "Yalnız III", "I ve II", "II ve III"],
 "C", "Mustafa Kemal farklı alanlarda okuyan ve okuduğunu sorgulayan bir kişiydi.", "I: çok kitap okudu. II: not alır, altını çizerdi. III: tarih, edebiyat, felsefe → yanlış.", "I ve II → Cevap C.",
 {"A": "II de metinde vardır.", "B": "III metinle çelişir.", "D": "III metinle çelişir."},
 beceri="çıkarım", mantik="K1", kok_tipi="öncüllü", gorsel=kay(s, 5), cizim=ciz("sahne", "Masada kitap yığını, açık kitap, gazete, kalem; arkada kitaplık.", "Claude (vektorkit karma)")))

# 6 K10 hata bulma · orta
S.append(Q(6, "bağlam", "orta", "metin",
 "Emre, Mustafa Kemal'in Selanik'teki askerî öğrenimiyle ilgili şu notları almıştır:\n"
 "(1) Mustafa Kemal 1893 yılında Selanik Askerî Rüştiyesine girdi.\n(2) Bu okulda en çok ilgi duyduğu ders matematikti.\n"
 "(3) Matematik öğretmeni Mustafa Bey, ona “Kemal” adını verdi.\n(4) Askerî Rüştiyeyi bitirince öğrenimine İstanbul'daki Harbiye'de devam etti.\n\n"
 "<b>Emre'nin notlarındaki bilgi hatası hangi numaralı cümlededir?</b>",
 ["1", "2", "3", "4"],
 "D", "Mustafa Kemal Askerî Rüştiyeden sonra Manastır Askerî İdadisine gitmiş, Harbiye'ye ondan sonra girmiştir.", "Rüştiye → İdadi (Manastır) → Harbiye.", "Cevap D.",
 {"A": "Doğru bilgi.", "B": "Doğru bilgi.", "C": "Doğru bilgi."},
 beceri="hata bulma", mantik="K10", baglam=True))

# 7 S1 Gantt · kolay
import matplotlib; matplotlib.use("Agg"); import matplotlib.pyplot as plt
fig, ax = plt.subplots(figsize=(7.2, 3.4), dpi=250)
ok = [("Askerî Rüştiye", 1893, 1896), ("Askerî İdadi", 1896, 1899), ("Harbiye", 1899, 1902), ("Harp Akademisi", 1902, 1905)]
for i, (ad, b0, b1) in enumerate(ok): ax.barh(len(ok) - 1 - i, b1 - b0, left=b0, color=["#c9dcef", "#d7ebcf", "#f8e3c4", "#f2d0d8"][i], edgecolor="#333", height=0.6)
ax.set_yticks(range(len(ok))); ax.set_yticklabels([o[0] for o in ok][::-1]); ax.set_xticks(range(1893, 1906)); ax.tick_params(axis="x", labelsize=8)
ax.set_xlabel("Yıl"); ax.grid(axis="x", color="#ddd"); ax.set_axisbelow(True); [ax.spines[k].set_visible(False) for k in ("top", "right")]
fig.savefig(g / "7.png", bbox_inches="tight"); plt.close(fig)
S.append(Q(7, "grafikli", "kolay", "grafik",
 "Yukarıdaki grafikte Mustafa Kemal'in askerî öğrenim hayatında okuduğu okullar ve bu okullarda bulunduğu yıllar gösterilmiştir.\n\n"
 "<b>Grafiğe göre Mustafa Kemal'in askerî öğrenimi toplam kaç yıl sürmüştür?</b>",
 ["6", "9", "12", "15"],
 "C", "Mustafa Kemal 1893'te Askerî Rüştiyeye girmiş, 1905'te Harp Akademisini bitirmiştir.", "1905 − 1893 = 12.", "Cevap C.",
 {"A": "Yalnız iki okul sayılmış.", "B": "Bir okul eksik sayılmış.", "D": "Grafikte olmayan yıllar eklenmiş."},
 beceri="grafik okuma", mantik="S1", gorsel="gorseller/7.png", cizim=ciz("yatay çubuk (zaman) grafiği", "Dört okul, yıllara göre çubuklar.", "matplotlib")))

# 8 K6 eşleştirme · orta
b, hh = G.eslestir([("I", "Ali Rıza Efendi"), ("II", "Zübeyde Hanım"), ("III", "Ömer Naci")],
                   [("a", "Edebiyata ve hitabete ilgi duymasında etkili oldu."), ("b", "Çağdaş eğitim alması için onu yeni usul okula yazdırdı."), ("c", "Dinî eğitim alması için onu mahalle mektebine gönderdi.")], "Kişi", "Mustafa Kemal'e etkisi")
G.save(g / "8.svg", b, hh)
S.append(Q(8, "görselli", "orta", "şema",
 "Yukarıdaki tabloda Mustafa Kemal'in çocukluk ve gençlik yıllarında hayatına dokunan bazı kişiler ile bu kişilerin ona etkileri karışık olarak verilmiştir.\n\n"
 "<b>Kişiler ile etkileri doğru eşleştirildiğinde aşağıdakilerden hangisi elde edilir?</b>",
 ["I-b, II-c, III-a", "I-c, II-b, III-a", "I-a, II-c, III-b", "I-b, II-a, III-c"],
 "A", "Babası yeni usul okulu, annesi mahalle mektebini istemiş; Ömer Naci Manastır'daki arkadaşıdır.", "Baba → Şemsi Efendi; anne → mahalle mektebi; Ömer Naci → edebiyat.", "Cevap A.",
 {"B": "Anne ile baba ters.", "C": "Baba ile Ömer Naci ters.", "D": "Anne ile Ömer Naci ters."},
 beceri="eşleştirme", mantik="K6", gorsel="gorseller/8.svg", cizim=ciz("eşleştirme tablosu", "Üç kişi, üç etki.")))

# 9 K7 sıralama · kolay
S.append(Q(9, "bağlam", "kolay", "metin",
 "Mustafa Kemal'in hayatından bazı olaylar aşağıda karışık olarak verilmiştir:\n"
 "I. Harp Akademisinden kurmay yüzbaşı olarak mezun oldu.\nII. Babasını kaybetti ve bir süre Rapla'daki çiftlikte yaşadı.\n"
 "III. Yeni usulle eğitim veren Şemsi Efendi Mektebine başladı.\nIV. Manastır Askerî İdadisine girdi.\n\n"
 "<b>Bu olayların oluş sırası aşağıdakilerden hangisidir?</b>",
 ["III - II - IV - I", "II - III - IV - I", "III - IV - II - I", "II - III - I - IV"],
 "A", "Şemsi Efendi Mektebi → babasının ölümü ve Rapla → Manastır (1896) → Harp Akademisi (1905).", "İlk öğrenim, aile olayı, idadi, akademi.", "Cevap A.",
 {"B": "Babasının ölümü Şemsi Efendi Mektebinden sonradır.", "C": "Rapla dönemi idadiden öncedir.", "D": "Akademi en son olaydır."},
 beceri="kronoloji", mantik="K7", baglam=True))

# 10 K9 D/Y tablosu · zor
b, hh = G.tablo_svg(["İfade", "Ali'nin cevabı"], [
    ["1. Mustafa Kemal 1881'de Selanik'te doğmuştur.", "D"],
    ["2. Mustafa Kemal ilk öğrenimine Askerî Rüştiyede başlamıştır.", "D"],
    ["3. Babasının ölümünden sonra bir süre Rapla'daki çiftlikte yaşamıştır.", "Y"],
    ["4. Harp Akademisinden kurmay yüzbaşı olarak mezun olmuştur.", "D"]], colw=[300, 88], title="Doğru (D) / Yanlış (Y) etkinliği")
G.save(g / "10.svg", b, hh)
S.append(Q(10, "görselli", "zor", "tablo",
 "Ali, yukarıdaki etkinlikte her ifadenin doğru (D) ya da yanlış (Y) olduğunu işaretlemiştir. Etkinlikte her doğru işaret 5 puan değerindedir; yanlış işaret puan kazandırmaz.\n\n"
 "<b>Buna göre Ali bu etkinlikten kaç puan almıştır?</b>",
 ["5", "10", "15", "20"],
 "B", "1 ve 4 doğrudur; ilk öğrenimine mahalle mektebinde başlamıştır (2 yanlış); Rapla bilgisi doğrudur (3 doğru).", "Ali 1 ve 4'ü doğru işaretlemiş, 2 ve 3'ü yanlış işaretlemiştir: 2 × 5 = 10.", "Cevap B.",
 {"A": "Yalnız bir doğru sayılmış.", "C": "2 ya da 3 doğru işaretlenmiş sanılmış.", "D": "Bütün işaretler doğru sanılmış."},
 beceri="bilgi değerlendirme", mantik="K9", gorsel="gorseller/10.svg", cizim=ciz("tablo", "Dört ifade ve öğrencinin D/Y işaretleri.")))

# 11 Tip3c kereste · orta
s = V.V12()
S.append(Q(11, "görselli", "orta", "resim",
 "Yukarıdaki görselde kereste ticaretinde istiflenen tomruklar ve yük taşıyan bir kağnı canlandırılmıştır. Mustafa Kemal'in babası Ali Rıza Efendi de bir dönem kereste ticareti yapmıştı. Ali Rıza Efendi'nin ölümünden sonra aile geçim sıkıntısı yaşadı "
 "ve Rapla'daki çiftliğe taşındı. Mustafa Kemal burada kız kardeşiyle birlikte tarlada kargaları kovalamak gibi işler yaptı. Annesi, oğlunun günlerini böyle geçirmesinden üzüntü duydu ve onu Selanik'e, teyzesinin yanına gönderdi.\n\n"
 "<b>Zübeyde Hanım'ın oğlunu Selanik'e göndermesinin temel nedeni aşağıdakilerden hangisidir?</b>",
 ["Oğlunun öğreniminin yarıda kalmasını istememesi", "Çiftlikte yeterince iş bulunmaması", "Kereste ticaretini oğluna devretmek istemesi", "Selanik'teki evlerini satmak istemesi"],
 "A", "Zübeyde Hanım, oğlunun okuldan uzak kalmasını istemediği için onu öğrenimine devam etmesi amacıyla Selanik'e göndermiştir.", "Okula gitmeden geçen günler → anne üzülür → Selanik'e (okula) gönderir.", "Cevap A.",
 {"B": "Metinde çiftlikte iş yapıldığı anlatılır.", "C": "Ticaret babanın işiydi; metinde yok.", "D": "Metinde yok."},
 beceri="neden-sonuç", mantik="Tip3c", baglam=True, gorsel=kay(s, 11), cizim=ciz("sahne", "Yüklü kağnı, istif edilmiş tomruklar ve yanında bir adam.", "Claude (vektorkit karma)")))

# 12 K4 olumsuz · zor
S.append(Q(12, "uzun şıklı", "zor", "metin",
 "Mustafa Kemal, Manastır Askerî İdadisinde okuduğu yıllarda Namık Kemal'in vatan ve hürriyet konulu şiirlerini okudu. Fransızca öğrenmek için ayrıca ders aldı. "
 "1897'de Osmanlı Devleti ile Yunanistan arasında savaş çıkınca cepheye gönüllü gitmek istedi; ancak yaşı küçük olduğu için bu isteği kabul edilmedi.\n\n"
 "<b>Bu bilgilere göre Mustafa Kemal ile ilgili aşağıdakilerden hangisi söylenemez?</b>",
 ["Okuduğu şiirler aracılığıyla vatan ve hürriyet düşüncelerine ilgi duymaya başladığı",
  "Yabancı dil öğrenmeye önem vererek bunun için okul derslerinin dışında da çaba gösterdiği",
  "Genç yaşına rağmen vatanı için cephede savaşmayı göze alabilecek kadar fedakâr olduğu",
  "Manastır'da okuduğu yıllarda ülkesindeki siyasi ve askerî gelişmelere ilgisiz kaldığı"],
 "D", "Mustafa Kemal Manastır yıllarında vatan, hürriyet ve ülke sorunlarıyla yakından ilgilenmiştir.", "Savaşa gönüllü olmak, siyasi-askerî gelişmelere ilgisizlikle çelişir.", "Cevap D.",
 {"A": "Namık Kemal'in şiirleri → söylenebilir.", "B": "Ayrıca ders aldı → söylenebilir.", "C": "Gönüllü olmak istedi → söylenebilir."},
 beceri="çıkarım", mantik="K4", kok_tipi="olumsuz", baglam=True))

# 13 Tip3k uzun şıklı · zor
S.append(Q(13, "uzun şıklı", "zor", "metin",
 "Öğretmen sınıfa “Bir insanın kişiliği yalnızca ailesinden değil, okulda karşılaştığı kişilerden de etkilenir.” görüşünü yazmış ve öğrencilerden bu görüşü Mustafa Kemal'in hayatından bir örnekle desteklemelerini istemiştir.\n\n"
 "<b>Aşağıdaki örneklerden hangisi bu görüşü en iyi şekilde destekler?</b>",
 ["Manastır Askerî İdadisindeki tarih öğretmeni Mehmet Tevfik Bey'in derslerinden etkilenerek tarihe ve vatan meselelerine ilgi duyması",
  "Annesi Zübeyde Hanım'ın isteğiyle öğrenimine geleneksel usulde öğretim yapılan mahalle mektebinde başlamış olması",
  "Babası Ali Rıza Efendi'nin isteğiyle mahalle mektebinden alınarak yeni usulle eğitim veren Şemsi Efendi Mektebine yazdırılması",
  "Babasını kaybettikten sonra annesi ve kız kardeşiyle birlikte dayısının Rapla'daki çiftliğine taşınarak bir süre orada yaşaması"],
 "A", "Görüş, aile dışındaki okul çevresinin etkisini vurgular; okuldaki bir öğretmenin etkisi bunu en iyi destekler.", "B, C, D aileyle ilgili örneklerdir.", "Cevap A.",
 {"B": "Aile etkisi; okul çevresi değil.", "C": "Aile (baba) etkisi.", "D": "Aile olayı; okulla ilgisi yok."},
 beceri="kanıt seçme", mantik="Tip3k"))

# 14 K12 ağaç · kolay
b, hh = G.agac(["Mustafa Kemal'in babasının adı Ali Rıza Efendi'dir.", "Mustafa Kemal, Mülkiye Rüştiyesinden mezun olmuştur.",
                "Mustafa Kemal, Harbiyeyi İstanbul'da okumuştur."])
G.save(g / "14.svg", b, hh)
S.append(Q(14, "görselli", "kolay", "şema",
 "Yukarıdaki etkinlikte her ifade doğru (D) ya da yanlış (Y) olarak değerlendirilip oklar izlenerek bir çıkışa ulaşılmaktadır.\n\n<b>Bütün ifadeleri doğru değerlendiren bir öğrenci hangi çıkışa ulaşır?</b>",
 ["1", "2", "3", "4"], "C", "Babası Ali Rıza Efendi'dir; Mülkiye Rüştiyesinden bir öğretmenle yaşadığı olay sonrası ayrılmıştır; Harbiye İstanbul'dadır.", "D → Y → D.", "Cevap C (3. çıkış).",
 {"A": "Y2 doğru sanılmış.", "B": "Y2 doğru, Y3 yanlış sanılmış.", "D": "Y3 yanlış sanılmış."},
 beceri="bilgi değerlendirme", mantik="K12", gorsel="gorseller/14.svg", cizim=ciz("D/Y ağacı", "Üç yargı, sekiz çıkış.")))

for n, hd in [(2, "C"), (4, "D"), (8, "B"), (11, "B")]: tasi(S[n - 1], hd)
set_yaz(KL, "İTA.8.1.2", "Mustafa Kemal'in Çocukluk ve Öğrenim Hayatı", 4, S, eski=True)
