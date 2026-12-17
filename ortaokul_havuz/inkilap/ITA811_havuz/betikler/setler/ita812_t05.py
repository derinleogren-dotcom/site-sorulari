import sys, os; sys.path.insert(0, "/home/claude/fw/standart/araclar"); sys.path.insert(0, "/mnt/project-files/gorseller/inkilap/8")
from hv import *
import gkit as G
import ink_ortak as I
import importlib.util
spec = importlib.util.spec_from_file_location("v812", "/mnt/project-files/gorseller/inkilap/8/ITA.8.1.2/sahneler.py"); V = importlib.util.module_from_spec(spec); spec.loader.exec_module(V)
KL = "ITA812/T05"; g = KOK / KL / "gorseller"; g.mkdir(parents=True, exist_ok=True)
os.environ["VK_SVG"] = "0"
def kay(s, n): s.kaydet(str(g / str(n)), png_genislik=1600); return f"gorseller/{n}.png"
S = []

# 1 H1 birincil kaynak · kolay
s = V.V01()
S.append(Q(1, "görselli", "kolay", "resim",
 "Can, ailesiyle birlikte Selanik'te Mustafa Kemal'in doğduğu evi gezdi. Yukarıdaki görselde bu eve benzeyen, üç katlı ahşap evlerden oluşan bir sokak canlandırılmıştır. "
 "Can, dönüşünde Mustafa Kemal'in çocukluk yıllarıyla ilgili bir sunum hazırlamaya karar verdi ve sunumunda birinci elden (birincil) bir kaynak kullanmak istedi.\n\n"
 "<b>Can'ın bu amaçla kullanabileceği kaynak aşağıdakilerden hangisidir?</b>",
 ["Mustafa Kemal'in çocukluk yıllarını kendi ağzından anlattığı hatıraları", "Günümüzde çekilmiş bir Atatürk belgeseli", "Bir ansiklopedideki Atatürk maddesi", "Atatürk'ün hayatını anlatan bir çizgi roman"],
 "A", "Birincil kaynak, olayı yaşayan kişinin ya da döneminin doğrudan ürettiği kaynaktır.", "Kendi ağzından hatıra → birinci elden.", "Cevap A.",
 {"B": "Sonradan hazırlanmış ikincil kaynak.", "C": "İkincil kaynak.", "D": "İkincil kaynak."},
 beceri="kaynak türü ayırt etme", mantik="H1", gorsel=kay(s, 1), cizim=ciz("sahne", "Üç katlı ahşap evlerden oluşan sokak, arkada cami silueti; bir evin üstünde işaret halkası.", "Claude (vektorkit karma)")))

# 2 K2 matematik dersi · kolay
s = V.V10()
S.append(Q(2, "görselli", "kolay", "resim",
 "Yukarıdaki görselde Mustafa Kemal'in Selanik Askerî Rüştiyesindeki derslerine benzeyen bir matematik dersi canlandırılmıştır. Mustafa Kemal bu okulda en çok matematik dersini sevdi; "
 "kendisine verilen problemleri sınıf arkadaşlarından önce çözer, zaman zaman öğretmenine yardımcı olurdu. Öğretmeni Mustafa Bey, onun bu başarısı nedeniyle adına “Kemal” adını ekledi.\n\n"
 "<b>Bu bilgiler Mustafa Kemal'in hangi özelliğini en açık biçimde gösterir?</b>",
 ["Derslerinde başarılı ve çalışkan bir öğrenci olduğunu", "Ticarete ilgi duyduğunu", "Sanatla hiç ilgilenmediğini", "Arkadaşlarıyla anlaşamadığını"],
 "A", "Mustafa Kemal derslerinde başarılı, çalışkan bir öğrenciydi.", "Problemleri önce çözer, öğretmenine yardım eder → başarı.", "Cevap A.",
 {"B": "Metinde yok.", "C": "Metinden bu sonuç çıkmaz; edebiyatla da ilgilenmiştir.", "D": "Metinde yok."},
 beceri="çıkarım", mantik="K2", gorsel=kay(s, 2), cizim=ciz("sahne", "Sınıfta kara tahtada geometrik şekiller, tahtayı gösteren öğretmen, boş sıralar, duvar saati.", "Claude (vektorkit karma)")))

# 3 K8 venn · orta
b, hh = G.venn("Askerî Rüştiye", "Askerî İdadi", ["Selanik'te", "“Kemal” adını aldığı okul"], ["?"], ["Manastır'da", "Ömer Naci ile tanıştığı okul"])
G.save(g / "3.svg", b, hh)
S.append(Q(3, "görselli", "orta", "şema",
 "Yukarıdaki şemada Mustafa Kemal'in okuduğu iki okulun kendine özgü yönleri ayrı alanlara yazılmış, ortak alan “?” ile boş bırakılmıştır.\n\n"
 "<b>“?” ile gösterilen ortak alana aşağıdakilerden hangisi yazılmalıdır?</b>",
 ["Mustafa Kemal'in askerî öğrenim gördüğü okullardandır.", "Mustafa Kemal'in ilk öğrenimine başladığı okuldur.", "Mustafa Kemal'in teğmen rütbesi aldığı okuldur.", "İstanbul'da bulunan bir okuldur."],
 "A", "Askerî Rüştiye ve Askerî İdadi, Mustafa Kemal'in askerî öğreniminin ilk iki basamağıdır.", "İkisi de askerî okul.", "Cevap A.",
 {"B": "İlk öğrenim mahalle mektebi ve Şemsi Efendi Mektebidir.", "C": "Teğmenlik Harbiye mezuniyetiyle alınmıştır.", "D": "Biri Selanik'te, diğeri Manastır'dadır."},
 beceri="karşılaştırma", mantik="K8", gorsel="gorseller/3.svg", cizim=ciz("venn şeması", "İki küme, ortak alan '?'.")))

# 4 Tip3d kartlar · orta
b, hh = G.kartlar([("Elif", "Mustafa Kemal, Harbiye'yi 1902'de teğmen rütbesiyle bitirdi.", 1),
                   ("Can", "Mustafa Kemal, Harp Akademisinden 1905'te kurmay yüzbaşı olarak mezun oldu.", 0),
                   ("Defne", "Mustafa Kemal, Harbiye'ye Selanik'teki Askerî İdadiden mezun olduktan sonra girdi.", 3),
                   ("Ali", "Mustafa Kemal, İstanbul'da okurken ülkenin siyasi sorunlarıyla ilgilenmeye başladı.", 2)])
G.save(g / "4.svg", b, hh)
S.append(Q(4, "görselli", "orta", "şema",
 "Öğretmen, öğrencilerinden Mustafa Kemal'in İstanbul'daki öğrenim yıllarıyla ilgili birer bilgi yazmalarını istemiştir. Öğrencilerin yazdıkları yukarıda verilmiştir.\n\n"
 "<b>Hangi öğrencinin yazdığı bilgide hata vardır?</b>",
 ["Elif", "Can", "Defne", "Ali"],
 "C", "Mustafa Kemal Askerî İdadiyi Manastır'da okumuştur.", "Defne idadinin yerini Selanik yazmıştır.", "Cevap C.",
 {"A": "Doğru: 1902 teğmen.", "B": "Doğru: 1905 kurmay yüzbaşı.", "D": "Doğru."},
 beceri="hata bulma", mantik="Tip3d", gorsel="gorseller/4.svg", cizim=ciz("öğrenci kartları", "Dört öğrencinin bilgi kartı.")))

# 5 S1 çubuk · kolay
import matplotlib; matplotlib.use("Agg"); import matplotlib.pyplot as plt
fig, ax = plt.subplots(figsize=(6.4, 3.4), dpi=250)
ax.bar(["Selanik ve çevresi\n(1881-1896)", "Manastır\n(1896-1899)", "İstanbul\n(1899-1905)"], [15, 3, 6], color=["#c9dcef", "#d7ebcf", "#f2d0d8"], edgecolor="#333", width=0.55)
ax.set_ylabel("Geçirdiği süre (yıl, yaklaşık)"); ax.set_yticks(range(0, 17, 3)); ax.grid(axis="y", color="#ddd"); ax.set_axisbelow(True); [ax.spines[k].set_visible(False) for k in ("top", "right")]
fig.savefig(g / "5.png", bbox_inches="tight"); plt.close(fig)
S.append(Q(5, "grafikli", "kolay", "grafik",
 "Yukarıdaki grafikte Mustafa Kemal'in doğumundan Harp Akademisini bitirdiği yıla kadar yaşadığı şehirlerde geçirdiği yaklaşık süreler gösterilmiştir.\n\n"
 "<b>Grafiğe göre aşağıdakilerden hangisi söylenebilir?</b>",
 ["Çocukluk ve ilk gençlik yıllarının büyük bölümünü doğduğu şehir ve çevresinde geçirmiştir.", "Manastır'da İstanbul'dan daha uzun süre kalmıştır.",
  "En kısa süre bulunduğu şehir İstanbul'dur.", "Üç şehirde de eşit süre kalmıştır."],
 "A", "Mustafa Kemal 1881-1896 arasında Selanik ve çevresinde yaşamıştır.", "Selanik 15 > İstanbul 6 > Manastır 3.", "Cevap A.",
 {"B": "Manastır 3, İstanbul 6.", "C": "En kısa Manastır'dır.", "D": "Süreler farklıdır."},
 beceri="grafik okuma", mantik="S1", gorsel="gorseller/5.png", cizim=ciz("sütun grafiği", "Üç şehir, yaklaşık yıllar.", "matplotlib")))

# 6 K1 öncüllü · zor
S.append(Q(6, "öncüllü", "zor", "metin",
 "Mustafa Kemal, Harbiye'de okurken İstanbul'daki gazeteleri ve dönemin yasaklanmış bazı kitaplarını okudu. Okuduklarını sorgulayarak ülkenin yönetimindeki aksaklıkları sınıf arkadaşlarıyla tartıştı, "
 "bu konulardaki düşüncelerini onlarla paylaştı.\n\n"
 "Bu bilgilere göre Mustafa Kemal ile ilgili,\nI. Ülkesinin siyasi sorunlarıyla ilgilendiği,\nII. Okuduklarını sorgulayarak değerlendirdiği,\nIII. Düşüncelerini çevresindekilerle paylaştığı\n\n<b>yargılarından hangilerine ulaşılabilir?</b>",
 ["Yalnız I", "I ve II", "II ve III", "I, II ve III"],
 "D", "Mustafa Kemal Harbiye yıllarında siyasi konulara ilgi duymuş, okuduklarını tartışmış, düşüncelerini arkadaşlarıyla paylaşmıştır.", "I: yönetimdeki aksaklıklar. II: tartışma, değerlendirme. III: paylaştı.", "Üçü de → Cevap D.",
 {"A": "II ve III de metinde vardır.", "B": "III de metinde vardır.", "C": "I de metinde vardır."},
 beceri="çıkarım", mantik="K1", kok_tipi="öncüllü", baglam=True))

# 7 K13 V06 · orta
s = V.V06(); I.doldur(s, ["Çiftlik hayatı ona sorumluluk almayı öğretti.",
                          "Rapla'da öğrenimine hiç ara vermedi.",
                          "Annesinin isteğiyle Selanik'e dönüp okula devam etti."], fs=46)
S.append(Q(7, "görselli", "orta", "resim",
 "Babasının ölümünden sonra Mustafa Kemal, annesi ve kız kardeşiyle birlikte bir süre dayısının Rapla'daki çiftliğinde yaşamıştır. Ali, Zeynep ve Emre (soldan sağa) bu dönemle ilgili yukarıdaki yorumları yapmıştır.\n\n"
 "<b>Hangi öğrencilerin yorumu doğrudur?</b>",
 ["Yalnız Ali", "Ali ve Zeynep", "Ali ve Emre", "Zeynep ve Emre"],
 "C", "Rapla'da Mustafa Kemal çiftlik işleriyle uğraşıp sorumluluk almış, okuldan uzak kalmış; annesi onu öğrenimine devam etmesi için Selanik'e göndermiştir.", "Zeynep yanlış: öğrenimine ara vermiştir.", "Cevap C.",
 {"A": "Emre'nin yorumu da doğrudur.", "B": "Zeynep'in yorumu yanlıştır.", "D": "Zeynep'in yorumu yanlıştır."},
 beceri="görüş değerlendirme", mantik="K13", gorsel=kay(s, 7), cizim=ciz("öğrenciler ve balonlar", "Üç öğrenci, üstlerinde konuşma balonları.", "Claude (vektorkit karma)")))

# 8 K7 olay kartları · orta
b, hh = G.olay_kartlari(["Osmanlı-Yunan Savaşı'na gönüllü katılmak istedi.", "Harbiye'den teğmen rütbesiyle mezun oldu.",
                         "Selanik Askerî Rüştiyesinin sınavını kazandı.", "Manastır Askerî İdadisine girdi."])
G.save(g / "8.svg", b, hh)
S.append(Q(8, "görselli", "orta", "şema",
 "Yukarıdaki kartlarda Mustafa Kemal'in öğrenim hayatından bazı olaylar karışık olarak verilmiştir.\n\n<b>Bu olayların oluş sırası aşağıdakilerden hangisidir?</b>",
 ["III - IV - I - II", "III - I - IV - II", "IV - III - I - II", "III - IV - II - I"],
 "A", "Askerî Rüştiye (1893) → Askerî İdadi (1896) → Osmanlı-Yunan Savaşı (1897) → Harbiye mezuniyeti (1902).", "Savaş idadi yıllarındadır.", "Cevap A.",
 {"B": "Savaş idadiye girişten sonradır.", "C": "Rüştiye idadiden öncedir.", "D": "Savaş Harbiye mezuniyetinden öncedir."},
 beceri="kronoloji", mantik="K7", gorsel="gorseller/8.svg", cizim=ciz("olay kartları", "I–IV dört olay kartı.")))

# 9 K4 olumsuz uzun şıklı · zor
S.append(Q(9, "uzun şıklı", "zor", "metin",
 "Bir insanın kişiliği; ailesi, okulu, arkadaşları ve yaşadığı çevre gibi pek çok etkenle şekillenir. Mustafa Kemal'in kişiliği de çocukluk ve öğrenim yıllarındaki deneyimlerle oluşmuştur.\n\n"
 "<b>Aşağıdakilerden hangisi Mustafa Kemal'in kişiliğinin oluşmasında etkili olan deneyimlerden biri değildir?</b>",
 ["Babasının isteğiyle yeni usulle eğitim veren Şemsi Efendi Mektebine yazdırılarak çağdaş eğitimle erken yaşta tanışması",
  "Manastır Askerî İdadisinde arkadaşı Ömer Naci ile birlikte şiir okuyup hitabet çalışmaları yaparak kendini geliştirmesi",
  "Çok kültürlü bir liman şehri olan Selanik'te büyüyerek farklı dil ve dinlerden insanları küçük yaşta tanıması",
  "Gençlik yıllarında Avrupa'da bir üniversiteye giderek orada uzun yıllar boyunca hukuk eğitimi alması"],
 "D", "Mustafa Kemal öğrenimini Osmanlı askerî okullarında tamamlamıştır; Avrupa'da üniversite eğitimi almamıştır.", "A, B, C gerçek deneyimlerdir.", "Cevap D.",
 {"A": "Gerçek deneyim: Şemsi Efendi Mektebi.", "B": "Gerçek deneyim: Ömer Naci.", "C": "Gerçek deneyim: Selanik."},
 beceri="bilgi değerlendirme", mantik="K4", kok_tipi="olumsuz"))

# 10 K12 ağaç · kolay
b, hh = G.agac(["Mustafa Kemal'in annesinin adı Zübeyde Hanım'dır.", "Mustafa Kemal, Askerî Rüştiyeyi Manastır'da okumuştur.",
                "Mustafa Kemal, Harp Akademisini Selanik'te okumuştur."])
G.save(g / "10.svg", b, hh)
S.append(Q(10, "görselli", "kolay", "şema",
 "Yukarıdaki etkinlikte her ifade doğru (D) ya da yanlış (Y) olarak değerlendirilip oklar izlenerek bir çıkışa ulaşılmaktadır.\n\n<b>Bütün ifadeleri doğru değerlendiren bir öğrenci hangi çıkışa ulaşır?</b>",
 ["1", "2", "3", "4"], "D", "Annesi Zübeyde Hanım'dır; Askerî Rüştiye Selanik'te, Harp Akademisi İstanbul'dadır.", "D → Y → Y.", "Cevap D (4. çıkış).",
 {"A": "Y2 ve Y3 doğru sanılmış.", "B": "Y2 doğru sanılmış.", "C": "Y3 doğru sanılmış."},
 beceri="bilgi değerlendirme", mantik="K12", gorsel="gorseller/10.svg", cizim=ciz("D/Y ağacı", "Üç yargı, sekiz çıkış.")))

# 11 K5 tablo boşluk · zor
b, hh = G.tablo_svg(["Dönem ve şehir", "Okul", "Kişiliğine etkisi"], [
    ["Çocukluk · Selanik", "I", "Çağdaş yöntemlerle eğitim aldı."],
    ["İlk gençlik · Manastır", "Askerî İdadi", "II"],
    ["Gençlik · İstanbul", "Harbiye ve Harp Akademisi", "Ülkenin siyasi sorunlarıyla ilgilendi."]], colw=[110, 120, 158], title="Mustafa Kemal'in öğrenim yolculuğu")
G.save(g / "11.svg", b, hh)
S.append(Q(11, "görselli", "zor", "tablo",
 "Yukarıdaki tabloda Mustafa Kemal'in öğrenim hayatıyla ilgili bazı bilgiler verilmiş, iki hücre I ve II ile boş bırakılmıştır.\n\n"
 "<b>I ve II ile gösterilen hücrelere aşağıdakilerden hangisi yazılmalıdır?</b>",
 ["I: Şemsi Efendi Mektebi — II: Ömer Naci'nin etkisiyle edebiyata ilgi duydu.", "I: Harbiye — II: Ömer Naci'nin etkisiyle edebiyata ilgi duydu.",
  "I: Şemsi Efendi Mektebi — II: Kurmay yüzbaşı rütbesini aldı.", "I: Mülkiye Rüştiyesi — II: Teğmen rütbesini aldı."],
 "A", "Selanik'te çağdaş eğitimi Şemsi Efendi Mektebinde aldı; Manastır'da Ömer Naci'nin etkisiyle edebiyata yöneldi.", "I: yeni usul okul. II: Manastır dönemi etkisi.", "Cevap A.",
 {"B": "Harbiye İstanbul'dadır.", "C": "Kurmay yüzbaşılık İstanbul'da (1905).", "D": "Mülkiye Rüştiyesi yeni usul ilk öğrenim okulu değildir; teğmenlik İstanbul'da."},
 beceri="tablo tamamlama", mantik="K5", gorsel="gorseller/11.svg", cizim=ciz("tablo", "Üç satırlık öğrenim tablosu, iki boş hücre (I, II).")))

# 12 Tip3k uzun şıklı · zor
S.append(Q(12, "uzun şıklı", "zor", "metin",
 "Zeynep, “Mustafa Kemal'in okuduğu okullar onun kişiliğini nasıl etkiledi?” konulu bir araştırma ödevi hazırlayacak ve önce araştırmasını yönlendirecek alt sorular belirleyecektir.\n\n"
 "<b>Aşağıdaki alt sorulardan hangisi Zeynep'in araştırma konusuyla en az ilgilidir?</b>",
 ["Şemsi Efendi Mektebinde uygulanan yeni öğretim yöntemleri Mustafa Kemal'in düşünce yapısını nasıl etkilemiş olabilir?",
  "Askerî okullardaki düzen ve kurallar Mustafa Kemal'in çalışma alışkanlıklarına nasıl yansımış olabilir?",
  "Manastır'daki okul arkadaşları Mustafa Kemal'in edebiyata ve hitabete ilgisini nasıl artırmış olabilir?",
  "Mustafa Kemal'in doğduğu evin bugün kaç ziyaretçi tarafından gezildiği ve evin hangi renkte boyandığı nedir?"],
 "D", "Araştırma konusu okulların kişiliğe etkisidir; evin bugünkü ziyaretçi sayısı ve rengi bu konuyla ilgisizdir.", "A, B, C okul-kişilik ilişkisini sorar.", "Cevap D.",
 {"A": "Okul-kişilik ilişkisi.", "B": "Okul-kişilik ilişkisi.", "C": "Okul çevresi-kişilik ilişkisi."},
 beceri="araştırma planlama", mantik="Tip3k", kok_tipi="olumsuz"))

# 13 K10 hata bulma · orta
S.append(Q(13, "bağlam", "orta", "metin",
 "Elif, Mustafa Kemal'in Manastır yıllarıyla ilgili şu notları almıştır:\n"
 "(1) Mustafa Kemal 1896 yılında Manastır Askerî İdadisine girdi.\n(2) Burada şiire ve edebiyata ilgi duyan Ömer Naci ile arkadaş oldu.\n"
 "(3) Bu yıllarda Fransızca öğrenmek için çaba gösterdi.\n(4) 1898 yılında Manastır'dan ayrılarak Harp Akademisine girdi.\n\n"
 "<b>Elif'in notlarındaki bilgi hatası hangi numaralı cümlededir?</b>",
 ["1", "2", "3", "4"],
 "D", "Mustafa Kemal 1899'da İstanbul'daki Harbiye'ye girmiş, Harp Akademisine 1902'de geçmiştir.", "İdadiden sonra Harbiye gelir.", "Cevap D.",
 {"A": "Doğru bilgi.", "B": "Doğru bilgi.", "C": "Doğru bilgi."},
 beceri="hata bulma", mantik="K10", baglam=True))

# 14 K9 D/Y dizisi · kolay
b, hh = G.numarali("Değerlendirilecek ifadeler", ["Mustafa Kemal'in babası Ali Rıza Efendi bir dönem kereste ticareti yapmıştır.", "Mustafa Kemal'in ilk okulu Harbiye'dir.",
                   "Mustafa Kemal'e “Kemal” adını matematik öğretmeni vermiştir.", "Mustafa Kemal Askerî İdadiyi İstanbul'da okumuştur."])
G.save(g / "14.svg", b, hh)
S.append(Q(14, "görselli", "kolay", "şema",
 "Defne, yukarıda numaralandırılarak verilen ifadeleri doğru (D) ya da yanlış (Y) olarak değerlendirecektir.\n\n"
 "<b>Defne'nin bütün ifadeleri doğru değerlendirmesi için 1'den 4'e kadar hangi sırayla işaretleme yapması gerekir?</b>",
 ["D, Y, D, Y", "D, D, Y, Y", "Y, Y, D, D", "D, Y, Y, D"],
 "A", "Kereste ticareti ve Kemal adı doğrudur; ilk okulu mahalle mektebidir, idadi Manastır'dadır.", "D, Y, D, Y.", "Cevap A.",
 {"B": "İkinci ve üçüncü ifade ters.", "C": "Birinci ve dördüncü ifade ters.", "D": "Üçüncü ve dördüncü ifade ters."},
 beceri="bilgi değerlendirme", mantik="K9", gorsel="gorseller/14.svg", cizim=ciz("numaralı ifade kartı", "1–4 dört ifade.")))

for n, hd in [(1, "B"), (3, "C"), (5, "B"), (9, "A"), (11, "B"), (12, "B")]: tasi(S[n - 1], hd)
set_yaz(KL, "İTA.8.1.2", "Mustafa Kemal'in Çocukluk ve Öğrenim Hayatı", 5, S, eski=True)
