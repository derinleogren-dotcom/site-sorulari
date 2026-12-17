import sys, os; sys.path.insert(0, "/home/claude/fw/standart/araclar"); sys.path.insert(0, "/mnt/project-files/gorseller/inkilap/8")
from hv import *
import gkit as G
import ink_ortak as I
import importlib.util
spec = importlib.util.spec_from_file_location("v814", "/mnt/project-files/gorseller/inkilap/8/ITA.8.1.4/sahneler.py"); V = importlib.util.module_from_spec(spec); spec.loader.exec_module(V)
KL = "ITA814/T11"; g = KOK / KL / "gorseller"; g.mkdir(parents=True, exist_ok=True)
os.environ["VK_SVG"] = "0"
def kay(s, n): s.kaydet(str(g / str(n)), png_genislik=1600); return f"gorseller/{n}.png"
S = []
KZ = ("İTA.8.1.4", "Mustafa Kemal'in Askerlik Hayatı ve Kişilik Özellikleri")
import matplotlib; matplotlib.use("Agg"); import matplotlib.pyplot as plt


# 1 K3 Trablusgarp haritası · orta
h = I.Harita((11.5, 29.8, 25.5, 34.6), 1600).kara()
for (lo, la), r, (dx, dy) in (((13.19, 32.89), "1", (0, 0)), ((20.07, 32.12), "2", (0, 0)), ((22.64, 32.77), "3", (-40, -110)), ((23.96, 32.08), "4", (60, 110))):
    x, y = h.xy(lo, la)
    if dx or dy: h.ham(f'<line x1="{x:.1f}" y1="{y:.1f}" x2="{x+dx:.1f}" y2="{y+dy:.1f}" stroke="#7a1f3d" stroke-width="5"/><circle cx="{x:.1f}" cy="{y:.1f}" r="10" fill="#7a1f3d"/>')
    h.ham(I.halka_yazi(x + dx, y + dy, r, r=60, fs=56))
s = h.sahne(0)
S.append(Q(1, "görselli", "orta", "resim",
 "Yukarıdaki haritada Trablusgarp'taki bazı şehirler numaralarla gösterilmiştir. Mustafa Kemal, Trablusgarp Savaşı sırasında bir şehirde Doğu Komutanı olarak görev yapmış, 22 Aralık 1911'de ise başka bir şehirde İtalyanlara karşı başarı kazanmıştır.\n\n"
 "<b>Mustafa Kemal'in komutanlık yaptığı şehir ile başarı kazandığı şehir haritada sırasıyla hangi numaralarla gösterilmiştir?</b>",
 ["3 – 4", "4 – 3", "1 – 4", "2 – 3"],
 "A", "Derne (3) Doğu Komutanlığının merkezidir; Tobruk (4) 22 Aralık 1911 başarısının yeridir.", "Derne = 3, Tobruk = 4.", "Cevap 3 – 4.",
 {"B": "Sıra ters verilmiştir.", "C": "1 Trablus'tur.", "D": "2 Bingazi'dir."},
 beceri="harita okuma", mantik="K3", gorsel=kay(s, 1), cizim=ciz("harita", "Libya kıyısı kara haritası; dört numaralı halka.", "Claude (vektorkit harita)")))

# 2 Tip3d Sofya kıyafet balosu · orta
S.append(Q(2, "bağlam", "orta", "metin",
 "Mustafa Kemal, Sofya'da askerî ataşe olarak bulunduğu 1914 yılında katıldığı bir kıyafet balosuna, Osmanlı tarihinin önemli askerî ocaklarından birini simgeleyen bir yeniçeri kıyafetiyle gitti. Balodaki yabancı konuklar bu kıyafete büyük ilgi gösterdi.\n\n"
 "<b>Bu davranış Mustafa Kemal'in hangi özelliğine kanıt olarak gösterilebilir?</b>",
 ["Yabancı bir ülkede bile kendi millî kültürünü ve tarihini tanıtmaktan gurur duyması", "Askerî görevlerini ihmal ederek eğlenceye önem vermesi",
  "Bulgar kültürünü benimseyerek kendi kültürünü bırakması", "Yalnızca askerî konulara ilgi duyması"],
 "A", "Tarihî bir kıyafetle yabancılara kendi tarihini tanıtmak millî kültüre bağlılıktır.", "Yeniçeri kıyafeti → millî tarih ve kültüre bağlılık.", "Cevap: millî kültürünü tanıtmaktan gurur duyması.",
 {"B": "Metinde görevin ihmali yoktur.", "C": "Metnin tersidir.", "D": "Kültürel bir etkinliğe katılmıştır."},
 beceri="kanıt-yargı ilişkisi", mantik="Tip3d", baglam=True))

# 3 K8 kavram soğukkanlılık · kolay
b, hh = G.kavram("Mustafa Kemal'in soğukkanlılığı", ["1918'de geri çekilen kuvvetleri toplayarak Halep'in kuzeyinde savunma hattı kurması", "Conkbayırı'nda saatine şarapnel isabet etmesine rağmen saldırıyı yönetmeyi sürdürmesi", "?"])
G.save(g / "3.svg", b, hh)
S.append(Q(3, "görselli", "kolay", "şema",
 "Yukarıdaki kavram haritasında Mustafa Kemal'in soğukkanlılığını gösteren bazı davranışlar verilmiş, biri “?” ile boş bırakılmıştır.\n\n<b>“?” yerine aşağıdakilerden hangisi yazılabilir?</b>",
 ["Arıburnu'nda düşmanın hızla ilerlediği bir anda paniğe kapılmadan birliklerini yerleştirmesi", "Selanik'te Fransızca öğrenmesi",
  "Zabit ve Kumandan ile Hasbıhal'i yazması", "Şam'da arkadaşlarıyla bir cemiyet kurması"],
 "A", "Tehlike anında paniğe kapılmadan karar vermek soğukkanlılıktır.", "Panik yok → soğukkanlılık.", "Cevap: Arıburnu'nda paniğe kapılmaması.",
 {"B": "Kendini geliştirmedir.", "C": "Bilgi aktarmadır.", "D": "Vatanseverliktir."},
 beceri="kavram-olay ilişkisi", mantik="K8", gorsel="gorseller/3.svg", cizim=ciz("kavram haritası", "Merkez ve üç dal; biri '?'.")))

# 4 K1 öncüllü Karlsbad · zor
S.append(Q(4, "öncüllü", "zor", "metin",
 "Mustafa Kemal, 1918 yazında hastalığı nedeniyle tedavi için Karlsbad'a gitti. Burada tuttuğu hatıra defterine okuduğu kitapları, öğrendiği Fransızca kelimeleri ve ülkenin geleceğine ilişkin düşüncelerini yazdı.\n\n"
 "<b>Bu bilgilere göre aşağıdaki yargılardan hangilerine ulaşılabilir?</b>\n\n"
 "I. Mustafa Kemal Karlsbad'a askerî bir göreve atanmıştır.\n"
 "II. Mustafa Kemal tedavi sürecinde de kendini geliştirmeye önem vermiştir.\n"
 "III. Mustafa Kemal ülkesinden uzaktayken de ülkesinin geleceğini düşünmüştür.",
 ["Yalnız I", "I ve II", "II ve III", "I, II ve III"],
 "C", "Karlsbad'a tedavi için gitmiştir (I ✗); okuma ve dil öğrenme kendini geliştirme (II ✓), ülkenin geleceği üzerine düşünceler (III ✓).", "I ✗, II ✓, III ✓.", "Cevap II ve III.",
 {"A": "I yanlıştır.", "B": "I yanlıştır.", "D": "I yanlıştır."},
 beceri="çıkarım", mantik="K1", kok_tipi="öncüllü"))

# 5 S1 sınıf testi cephe bilgisi · orta
fig, ax = plt.subplots(figsize=(6.4, 3.4), dpi=280)
cp = ["Çanakkale", "Trablusgarp", "Kafkas", "Suriye-Filistin"]; yz = [90, 65, 45, 30]
bars = ax.bar(cp, yz, color="#5b7db1", width=0.6)
for bb, v in zip(bars, yz): ax.text(bb.get_x() + bb.get_width() / 2, v + 1.5, f"%{v}", ha="center", fontsize=12)
ax.set_ylabel("Doğru cevap oranı (%)", fontsize=11); ax.set_ylim(0, 100); ax.tick_params(axis="x", labelsize=11.5); [ax.spines[k].set_visible(False) for k in ("top", "right")]
ax.set_title("Sınıfın cephelerle ilgili sorulardaki doğru cevap oranı", fontsize=12)
fig.savefig(g / "5.png", bbox_inches="tight"); plt.close(fig)
S.append(Q(5, "grafikli", "orta", "grafik",
 "Öğretmen, Mustafa Kemal'in görev yaptığı cephelerle ilgili bir test uygulamış ve sınıfın doğru cevap oranlarını yukarıdaki grafikte göstermiştir. Öğretmen, öğrencilerin en az bildiği cepheyle ilgili bir etkinlik hazırlayacaktır.\n\n"
 "<b>Bu etkinlikte aşağıdaki bilgilerden hangisinin yer alması uygun olur?</b>",
 ["Mustafa Kemal'in 1918'de Halep'in kuzeyinde bir savunma hattı kurması", "Mustafa Kemal'in Ağustos 1916'da Muş ve Bitlis'i geri alması",
  "Mustafa Kemal'in Tobruk'ta İtalyanlara karşı başarı kazanması", "Mustafa Kemal'in Anafartalar Grubu Komutanı olması"],
 "A", "En düşük oran Suriye-Filistin'dedir; Halep savunma hattı bu cepheye aittir.", "En kısa çubuk: Suriye-Filistin (%30).", "Cevap: Halep savunma hattı.",
 {"B": "Kafkas Cephesi'ne aittir.", "C": "Trablusgarp'a aittir.", "D": "Çanakkale'ye aittir; en iyi bilinen cephedir."},
 beceri="grafik yorumlama", mantik="S1", gorsel="gorseller/5.png", cizim=ciz("sütun grafik", "Dört cephe, doğru cevap oranları.", "matplotlib")))

# 6 K13 kartlar Trablusgarp · kolay
b, hh = G.kartlar([("Elif", "Mustafa Kemal Trablusgarp'a Mısır üzerinden geçerek ulaşmıştır.", 1),
                   ("Can", "Mustafa Kemal Trablusgarp'a İtalyan donanmasını aşarak deniz yoluyla gitmiştir.", 0),
                   ("Defne", "Savaşın sonunda Trablusgarp, Uşi Antlaşması ile İtalya'ya bırakılmıştır.", 3)])
G.save(g / "6.svg", b, hh)
S.append(Q(6, "görselli", "kolay", "şema",
 "Öğrenciler, Trablusgarp Savaşı ve Mustafa Kemal ile ilgili yukarıdaki bilgileri paylaşmıştır.\n\n<b>Hangi öğrencilerin paylaştığı bilgi doğrudur?</b>",
 ["Yalnız Elif", "Elif ve Can", "Elif ve Defne", "Can ve Defne"],
 "C", "Mısır üzerinden karadan gitmiştir; deniz yolu İtalyan donanması nedeniyle kapalıydı; Uşi Antlaşması (1912) ile Trablusgarp İtalya'ya bırakılmıştır.", "Elif ✓, Can ✗, Defne ✓.", "Cevap Elif ve Defne.",
 {"A": "Defne de doğrudur.", "B": "Can yanlıştır.", "D": "Can yanlıştır."},
 beceri="görüş değerlendirme", mantik="K13", gorsel="gorseller/6.svg", cizim=ciz("öğrenci kartları", "Üç öğrenci bilgisi.")))

# 7 Tip3c İskenderun · zor
S.append(Q(7, "bağlam", "zor", "metin",
 "Mondros Ateşkes Antlaşması'ndan sonra İngilizler İskenderun'a asker çıkarmak istedi. Yıldırım Orduları Grubu Komutanı Mustafa Kemal, ateşkes metninde İskenderun'un teslimiyle ilgili açık bir madde bulunmadığını belirtti ve İngiliz askerlerinin karaya çıkması durumunda karşılık verileceğini İstanbul'a bildirdi.\n\n"
 "<b>Mustafa Kemal'in bu tutumunun temel nedeni aşağıdakilerden hangisidir?</b>",
 ["Ateşkes maddelerinin yurdun işgaline yol açacak biçimde geniş yorumlanmasını önlemek istemesi", "Savaşı yeniden başlatarak İngiltere'yi tek başına yenmeyi amaçlaması",
  "İstanbul hükûmetinin kendisine bu yönde kesin bir emir vermiş olması", "Almanya'nın askerî yardım göndereceğine güvenmesi"],
 "A", "Metinde olmayan bir teslimi reddederek ateşkesin işgale araç edilmesine karşı çıkmıştır.", "Açık madde yok → teslim edilmez.", "Cevap: maddelerin geniş yorumlanmasını önlemek.",
 {"B": "Amaç savaşı yeniden başlatmak değil, toprağı korumaktır.", "C": "İstanbul hükûmeti teslimden yanaydı.", "D": "Almanya da yenilmişti."},
 beceri="neden-sonuç", mantik="Tip3c", baglam=True))

# 8 K12 ağaç Y-Y-D · orta
b, hh = G.agac(["25 Nisan 1915 çıkarması sırasında Mustafa Kemal, 16. Kolordu Komutanıydı.", "Mustafa Kemal, Trablusgarp Savaşı sırasında general rütbesine yükselmiştir.",
                "Mustafa Kemal, 1918'de Yıldırım Orduları Grubu Komutanı olmuştur."])
G.save(g / "8.svg", b, hh)
S.append(Q(8, "görselli", "orta", "şema",
 "Yukarıdaki etkinlikte her ifade doğru (D) ya da yanlış (Y) olarak değerlendirilip oklar izlenerek bir çıkışa ulaşılmaktadır.\n\n<b>Bütün ifadeleri doğru değerlendiren bir öğrenci hangi çıkışa ulaşır?</b>",
 ["3", "5", "7", "8"], "C", "Arıburnu'nda 19. Tümen Komutanıdır; generallik 1916'dadır; Yıldırım Orduları Grubu Komutanlığı 1918'dir.", "Y → Y → D.", "Cevap 7. çıkış.",
 {"A": "Y1 doğru sanılmış.", "B": "Y2 doğru sanılmış.", "D": "Y3 yanlış sanılmış."},
 beceri="bilgi değerlendirme", mantik="K12", gorsel="gorseller/8.svg", cizim=ciz("D/Y ağacı", "Üç yargı, sekiz çıkış.")))

# 9 K10 hata bulma Kafkas · kolay
b, hh = G.numarali("Emre'nin notları: Kafkas Cephesi", ["1916'da 16. Kolordu Komutanı olarak bu cepheye geldi.", "Ağustos 1916'da Muş ve Bitlis'i geri aldı.",
                   "Bu cephede Sarıkamış Harekâtı'nı yönetti.", "1917'de 2. Ordu Komutan Vekili oldu."])
G.save(g / "9.svg", b, hh)
S.append(Q(9, "görselli", "kolay", "şema",
 "Emre, Mustafa Kemal'in Kafkas Cephesi'ndeki görevleriyle ilgili yukarıdaki notları almıştır.\n\n<b>Emre'nin notlarındaki bilgi hatası hangi numaralı cümlededir?</b>",
 ["1", "2", "3", "4"], "C", "Sarıkamış Harekâtı'nı 1914–1915 kışında Enver Paşa yönetmiştir; Mustafa Kemal o sırada Sofya'dadır.", "3 yanlış.", "Cevap 3.",
 {"A": "Doğru bilgi.", "B": "Doğru bilgi.", "D": "Doğru bilgi."},
 beceri="hata bulma", mantik="K10", gorsel="gorseller/9.svg", cizim=ciz("numaralı not kartı", "1–4 not.")))

# 10 K4 olumsuz uzun şıklı I. Dünya Savaşı görevleri · zor
S.append(Q(10, "uzun şıklı", "zor", "metin",
 "Mustafa Kemal, I. Dünya Savaşı (1914–1918) yıllarında farklı cephelerde giderek daha büyük sorumluluklar üstlenmiştir.\n\n"
 "<b>Aşağıdakilerden hangisi Mustafa Kemal'in I. Dünya Savaşı sırasında üstlendiği görevler arasında gösterilemez?</b>",
 ["Tekirdağ'da kurulan 19. Tümen'in komutanı olarak Gelibolu Yarımadası'nda İtilaf kuvvetlerine karşı savaşması",
  "16. Kolordu Komutanı olarak Doğu Anadolu'da Rus kuvvetlerine karşı mücadele etmesi",
  "7. Ordu Komutanı olarak Suriye-Filistin Cephesi'nde İngiliz kuvvetlerine karşı görev yapması",
  "Hareket Ordusu'nun kurmay başkanı olarak 31 Mart Olayı'nı bastırmak üzere Selanik'ten İstanbul'a gelmesi"],
 "D", "Hareket Ordusu 1909'dadır; I. Dünya Savaşı'ndan öncedir.", "D 1909.", "Cevap: Hareket Ordusu.",
 {"A": "1915'tir.", "B": "1916'dır.", "C": "1917–1918'dir."},
 beceri="kronolojik düşünme", mantik="K4", kok_tipi="olumsuz"))

# 11 H1 rütbe-görev belge V18 · kolay
s = V.V18(); r0, r1 = s.etiket_alanlari[0], s.etiket_alanlari[1]
s.ekle(I.yazi(*r0, "Atama bildirimi (Ağustos 1915)", 34, kalin=True))
s.ekle(I.yazi(*r1, "Albay Mustafa Kemal Bey, Anafartalar Grubu Komutanlığına atanmıştır.\n\n(Canlandırma)", 52))
S.append(Q(11, "görselli", "kolay", "resim",
 "Askerlikte “rütbe”, askerin hiyerarşideki derecesini; “görev” ise ona verilen sorumluluğu ifade eder. Yukarıda Mustafa Kemal'le ilgili canlandırılmış bir atama bildirimi verilmiştir.\n\n"
 "<b>Bu bildirime göre Mustafa Kemal'in rütbesi ve görevi aşağıdakilerin hangisinde doğru verilmiştir?</b>",
 ["Rütbe: Albay – Görev: Anafartalar Grubu Komutanlığı", "Rütbe: Anafartalar Grubu Komutanlığı – Görev: Albay",
  "Rütbe: General – Görev: Anafartalar Grubu Komutanlığı", "Rütbe: Albay – Görev: 19. Tümen Komutanlığı"],
 "A", "Albay rütbe, Anafartalar Grubu Komutanlığı görevdir.", "Rütbe = albay, görev = grup komutanlığı.", "Cevap: Albay – Anafartalar Grubu Komutanlığı.",
 {"B": "Kavramlar yer değiştirmiştir.", "C": "Generallik 1916'dadır.", "D": "Belgedeki görev Anafartalar Grubu'dur."},
 beceri="kavram ayırt etme", mantik="H1", gorsel=kay(s, 11), cizim=ciz("belge", "Atama bildirimi kâğıdı (V18).", "Claude (sahneler V18)")))

# 12 Tip3k analoji keşif · zor
S.append(Q(12, "uzun şıklı", "zor", "metin",
 "Mustafa Kemal, 1915'te İtilaf kuvvetlerinin karaya çıkmasından önce Gelibolu Yarımadası'ndaki araziyi bizzat gezerek incelemiş, düşmanın nereden çıkarma yapabileceğini bu gözlemlerine dayanarak değerlendirmiş ve birliklerini buna göre hazırlamıştır.\n\n"
 "<b>Aşağıdakilerden hangisi Mustafa Kemal'in bu davranışına en çok benzemektedir?</b>",
 ["Bir dağcının, zirveye tırmanmadan önce rotayı yerinde inceleyip hava ve arazi koşullarına göre tırmanış planını hazırlaması",
  "Bir dağcının, rotayı hiç incelemeden ilk gördüğü yoldan tırmanışa başlaması",
  "Bir dağcının, başka bir ekibin yıllar önce hazırladığı planı hiç değiştirmeden uygulaması",
  "Bir dağcının, tırmanış bittikten sonra yaşadıklarını bir dergiye yazması"],
 "A", "Önce gözlem, sonra gözleme dayalı plan.", "Keşif + plan ↔ rota incelemesi + plan.", "Cevap: rotayı inceleyip plan yapan dağcı.",
 {"B": "Gözlem yoktur.", "C": "Yerinde gözlem yoktur.", "D": "Olay sonrası anlatımdır."},
 beceri="benzerlik kurma", mantik="Tip3k"))

# 13 K5 Venn Sofya – Selanik · orta
b, hh = G.venn("Sofya", "Selanik", ["Askerî ataşelik", "Bulgar meclisini izledi"], ["?"], ["3. Ordu'da görev", "Fransızca öğrendi"])
G.save(g / "13.svg", b, hh)
S.append(Q(13, "görselli", "orta", "şema",
 "Yukarıdaki şemada Mustafa Kemal'in görev yaptığı iki şehirle ilgili bazı bilgiler verilmiş, iki şehrin ortak özelliği “?” ile boş bırakılmıştır.\n\n<b>“?” yerine aşağıdakilerden hangisi yazılabilir?</b>",
 ["Bugün Türkiye sınırları dışında kalan şehirler olması", "Osmanlı Devleti'nin başkenti olması",
  "I. Dünya Savaşı sırasında cephe olması", "Mustafa Kemal'in general rütbesindeyken görev yaptığı şehirler olması"],
 "A", "Sofya Bulgaristan'da, Selanik Yunanistan'dadır.", "Ortak: Türkiye dışında.", "Cevap: Türkiye sınırları dışında.",
 {"B": "Başkent İstanbul'dur.", "C": "İkisi de cephe olmamıştır.", "D": "Generallik 1916'dadır."},
 beceri="karşılaştırma", mantik="K5", gorsel="gorseller/13.svg", cizim=ciz("Venn şeması", "İki küme, ortak alan '?'.")))

# 14 K6 rütbe-yıl eşleştirme · kolay
b, hh = G.eslestir([("I", "Binbaşı"), ("II", "Yarbay"), ("III", "Albay"), ("IV", "General")],
                   [("a", "1916"), ("b", "1915"), ("c", "1914"), ("d", "1911")], "Rütbe", "Yıl")
G.save(g / "14.svg", b, hh)
S.append(Q(14, "görselli", "kolay", "şema",
 "Yukarıda Mustafa Kemal'in bazı rütbeleri ile bu rütbelere yükseldiği yıllar karışık olarak verilmiştir.\n\n<b>Rütbeler ile yıllar doğru eşleştirildiğinde aşağıdakilerden hangisi elde edilir?</b>",
 ["I-d, II-c, III-b, IV-a", "I-c, II-d, III-b, IV-a", "I-d, II-b, III-c, IV-a", "I-d, II-c, III-a, IV-b"],
 "A", "Binbaşı 1911, yarbay 1914, albay 1915, general 1916.", "I-d, II-c, III-b, IV-a.", "Cevap I-d, II-c, III-b, IV-a.",
 {"B": "Binbaşı ile yarbay karıştırılmış.", "C": "Yarbay ile albay karıştırılmış.", "D": "Albay ile general karıştırılmış."},
 beceri="kronoloji", mantik="K6", gorsel="gorseller/14.svg", cizim=ciz("eşleştirme tablosu", "Dört rütbe, dört yıl.")))

for n, hd in [(1, "B"), (3, "B"), (5, "B"), (11, "B"), (10, "D"), (12, "D"), (14, "D")]: tasi(S[n - 1], hd)
set_yaz(KL, KZ[0], KZ[1], 11, S, eski=True)
