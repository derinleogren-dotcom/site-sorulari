import sys, os; sys.path.insert(0, "/home/claude/fw/standart/araclar"); sys.path.insert(0, "/mnt/project-files/gorseller/inkilap/8")
from hv import *
import gkit as G
import ink_ortak as I
import importlib.util
spec = importlib.util.spec_from_file_location("v812", "/mnt/project-files/gorseller/inkilap/8/ITA.8.1.2/sahneler.py"); V = importlib.util.module_from_spec(spec); spec.loader.exec_module(V)
KL = "ITA812/T03"; g = KOK / KL / "gorseller"; g.mkdir(parents=True, exist_ok=True)
os.environ["VK_SVG"] = "0"
def kay(s, n): s.kaydet(str(g / str(n)), png_genislik=1600); return f"gorseller/{n}.png"
S = []

# 1 K5 merdiven · kolay
s = I.merdiven(4, isaretli=1); I.doldur(s, ["Askerî Rüştiye\n(Selanik)", "?", "Harbiye\n(İstanbul)", "Harp Akademisi\n(İstanbul)"], fs=40)
S.append(Q(1, "görselli", "kolay", "şema",
 "Yukarıdaki basamak şemasında Mustafa Kemal'in askerî öğrenim aşamaları alttan üste doğru sıralanmış, bir basamak “?” ile boş bırakılmıştır.\n\n"
 "<b>“?” ile gösterilen basamağa aşağıdakilerden hangisi yazılmalıdır?</b>",
 ["Askerî İdadi (Manastır)", "Şemsi Efendi Mektebi (Selanik)", "Mülkiye Rüştiyesi (Selanik)", "Mahalle mektebi (Selanik)"],
 "A", "Mustafa Kemal'in askerî öğrenimi Askerî Rüştiye, Askerî İdadi, Harbiye ve Harp Akademisi sırasıyla ilerlemiştir.", "Rüştiye ile Harbiye arasında idadi vardır.", "Cevap A.",
 {"B": "Askerî okul değildir; ilköğrenim okuludur.", "C": "Askerî okul değildir.", "D": "Askerî okul değildir; rüştiyeden öncedir."},
 beceri="aşama sıralama", mantik="K5", gorsel=kay(s, 1), cizim=ciz("basamak şeması", "Dört basamak, ikincisi '?'.", "Claude (vektorkit)")))

# 2 Tip3k araştırma kararı · zor (uzun şıklı)
S.append(Q(2, "uzun şıklı", "zor", "metin",
 "Zeynep, “Manastır'daki yaşam koşulları Mustafa Kemal'in kişiliğini nasıl etkiledi?” sorusuna cevap arayan bir proje ödevi hazırlayacaktır.\n\n"
 "<b>Zeynep'in bu soruya cevap bulabilmek için öncelikle yapması gereken çalışma aşağıdakilerden hangisidir?</b>",
 ["Manastır'ın 19. yüzyılın sonundaki nüfus yapısını, yaşanan siyasi olayları ve Mustafa Kemal'in bu dönemdeki okul hayatını anlatan kaynakları incelemek",
  "Mustafa Kemal'in Cumhurbaşkanlığı döneminde yaptığı yurt gezilerinin tarihlerini ve gezdiği şehirlerin listesini çıkarmak",
  "Bugün Manastır'da bulunan alışveriş merkezlerini, otelleri ve turistik mekânları tanıtan bir gezi broşürü hazırlamak",
  "Selanik'teki evinin bugünkü görünümünü gösteren fotoğrafları toplayıp bunları tarih sırasına göre bir albümde düzenlemek"],
 "A", "Bir kişiliğin oluştuğu çevreyi anlamak için o dönemin koşullarını anlatan kaynaklar incelenir.", "Soru Manastır dönemi ve koşullarıyla ilgilidir.", "Cevap A.",
 {"B": "Dönem uyuşmuyor: Cumhurbaşkanlığı dönemi sonradır.", "C": "Güncel bilgi, araştırma sorusuyla ilgisiz.", "D": "Şehir uyuşmuyor: Selanik'teki ev."},
 beceri="araştırma planlama", mantik="Tip3k"))

# 3 K1 · kolay
S.append(Q(3, "öncüllü", "orta", "metin",
 "1897 yılında Osmanlı Devleti ile Yunanistan arasında savaş çıktı. O sırada Manastır Askerî İdadisinde okuyan Mustafa Kemal, cepheye gönüllü olarak gitmek istedi; ancak yaşı küçük olduğu için isteği kabul edilmedi.\n\n"
 "Bu bilgilerden hareketle Mustafa Kemal ile ilgili,\nI. Vatanı için genç yaşta fedakârlık göstermeye hazır olduğu,\nII. Askerlik mesleğini ailesinin isteğiyle seçtiği,\nIII. Osmanlı-Yunan Savaşı'nda cephede görev aldığı\n\n"
 "<b>yargılarından hangilerine ulaşılabilir?</b>",
 ["Yalnız I", "Yalnız II", "I ve III", "II ve III"],
 "A", "Mustafa Kemal genç yaşta vatanı için savaşmayı göze alacak kadar vatanseverdi.", "I: gönüllü cepheye gitme isteği → doğru. II: metinde aile isteği yok. III: isteği kabul edilmediği için cepheye gitmedi.", "Yalnız I → Cevap A.",
 {"B": "II metinde yer almaz; üstelik askerî okula annesinden habersiz girmiştir.", "C": "III yanlıştır: yaşı küçük olduğu için cepheye gönderilmemiştir.", "D": "II ve III metinle desteklenmez."}, beceri="çıkarım", mantik="K1", kok_tipi="öncüllü", baglam=True))

# 4 K10 numaralı bilgi · orta
b, hh = G.numarali("Mustafa Kemal'in ailesi", ["Babası önce gümrük memuru, sonra kereste tüccarı oldu.", "Annesi Zübeyde Hanım'dır.",
                                               "Kardeşlerinden yalnızca Makbule yetişkinlik yaşına ulaşabildi.", "Babasını henüz yedi yaşındayken kaybetti."])
G.save(g / "4.svg", b, hh)
S.append(Q(4, "görselli", "orta", "şema",
 "Yukarıda Mustafa Kemal'in ailesiyle ilgili bazı bilgiler numaralandırılarak verilmiştir.\n\n"
 "<b>Bu bilgilerden hangisi, o dönemde sağlık koşullarının yetersiz olduğunu gösteren bir kanıt olarak kullanılabilir?</b>", ["1", "2", "3", "4"],
 "C", "19. yüzyılın sonunda Osmanlı'da çocuk ölümleri yaygındı; Mustafa Kemal'in kardeşlerinin çoğu küçük yaşta ölmüştür.", "Kardeşlerin çoğunun küçük yaşta ölmesi → sağlık koşulları.", "Cevap C.",
 {"A": "Ekonomik durumla ilgilidir.", "B": "Aile bilgisi, sağlıkla ilgisi yok.", "D": "Tek bir kayıp; dönemin genel sağlık koşulunu göstermez."},
 beceri="kanıt seçme", mantik="K10", gorsel="gorseller/4.svg", cizim=ciz("numaralı not kartı", "1–4 aile bilgileri.")))

# 5 K6 eşleştirme · orta
b, hh = G.eslestir([("I", "Askerî okulun sınavına kendi kararıyla girmesi"), ("II", "Ömer Naci ile şiir okuyup hitabet çalışması"), ("III", "Fransızca öğrenerek Avrupa'daki fikirleri tanımaya çalışması")],
                   [("a", "Sanatseverlik"), ("b", "Kararlılık"), ("c", "Yeniliğe ve farklı kültürlere açıklık")], "Davranış", "Kişilik özelliği")
G.save(g / "5.svg", b, hh)
S.append(Q(5, "görselli", "orta", "şema",
 "Yukarıda Mustafa Kemal'in öğrencilik yıllarındaki bazı davranışları ile kişilik özellikleri karışık olarak verilmiştir.\n\n"
 "<b>Davranışlar ile kişilik özelliklerinin doğru eşleştirilmesi aşağıdakilerin hangisinde verilmiştir?</b>",
 ["I-a, II-b, III-c", "I-b, II-a, III-c", "I-c, II-a, III-b", "I-b, II-c, III-a"],
 "B", "Davranışlar kişilik özelliklerini yansıtır.", "I kararlılık, II sanatseverlik, III yeniliğe açıklık.", "Cevap B.",
 {"A": "Sıra eşleştirme hatası.", "C": "I ve III karıştırılmış.", "D": "II ve III karıştırılmış."},
 beceri="eşleştirme", mantik="K6", gorsel="gorseller/5.svg", cizim=ciz("eşleştirme şeması", "Üç davranış, üç özellik.")))

# 6 Tip3c varsayım · zor (uzun şıklı)
S.append(Q(6, "uzun şıklı", "zor", "metin",
 "Mustafa Kemal, Manastır Askerî İdadisinde okurken Fransızca öğrenmeye büyük önem verdi ve zamanla Fransızca kitapları okuyabilecek düzeye geldi. "
 "O dönemde Avrupa'daki pek çok yeni fikir, Osmanlı Türkçesine henüz çevrilmemiş Fransızca kitaplarda yer alıyordu.\n\n"
 "<b>Mustafa Kemal Fransızca öğrenmemiş olsaydı aşağıdakilerden hangisi gerçekleşmiş olabilirdi?</b>",
 ["Avrupa'daki yeni fikirleri ancak çevrildikleri ölçüde ve daha geç tanıyabilir, bu fikirleri kendi kaynaklarından okuyup değerlendirme fırsatı bulamayabilirdi.",
  "Askerî okullarda başarılı olamayacağı için Harbiye'ye giremez ve öğrenimini Manastır'da bırakmak zorunda kalabilirdi.",
  "Ömer Naci ile tanışamayacağı için edebiyatla hiç ilgilenmez ve hiçbir şiir okumazdı.",
  "Selanik'teki ailesinin yanından hiç ayrılmaz ve Manastır'a hiç gitmezdi."],
 "A", "Yabancı dil, Mustafa Kemal'in Batı'daki düşünce hayatını kaynağından tanımasını sağlamıştır.", "Değişen koşul: Fransızca. Etkilenen: Fransızca kaynaklara erişim.", "Cevap A.",
 {"B": "Dayanaksız: Okul başarısı yalnız Fransızcaya bağlı değildir.", "C": "Aşırı genelleme ve ilgisiz koşul.", "D": "Koşulla ilgisiz."},
 beceri="varsayım", mantik="Tip3c"))

# 7 H1 bilgi-yorum · kolay
S.append(Q(7, "bağlam", "kolay", "metin",
 "Bir öğrenci, Mustafa Kemal'in öğrenim hayatıyla ilgili bir sunum hazırlarken kanıta dayanan bilgileri, kişisel yorumlardan ayırmak istiyor.\n\n"
 "<b>Aşağıdakilerden hangisi kanıta dayanan bir bilgi değil, kişisel bir yorumdur?</b>",
 ["Mustafa Kemal, döneminin bütün öğrencileri içinde en yetenekli olanıydı.", "Mustafa Kemal 1896'da Manastır Askerî İdadisine girdi.",
  "Mustafa Kemal 1905'te Harp Akademisinden kurmay yüzbaşı olarak mezun oldu.", "Mustafa Kemal'e “Kemal” adını matematik öğretmeni verdi."],
 "A", "Tarihte belgeye dayanan bilgiler ile kişisel yorumlar birbirinden ayrılmalıdır.", "'En yetenekli' ölçülemeyen bir değerlendirmedir.", "Cevap A.",
 {"B": "Belgeye dayanan bilgi.", "C": "Belgeye dayanan bilgi.", "D": "Belgeye dayanan bilgi."}, beceri="bilgi-yorum ayrımı", mantik="H1"))

# 8 S1 rütbe grafiği · kolay
import matplotlib; matplotlib.use("Agg"); import matplotlib.pyplot as plt
fig, ax = plt.subplots(figsize=(6.4, 3.6), dpi=250)
ax.step([1902, 1903, 1905, 1906], [1, 2, 3, 3], where="post", color="#9b1d3a", lw=3); ax.scatter([1902, 1903, 1905], [1, 2, 3], s=60, color="#9b1d3a", zorder=3)
ax.set_yticks([1, 2, 3]); ax.set_yticklabels(["Teğmen", "Üsteğmen", "Kurmay yüzbaşı"]); ax.set_xticks([1902, 1903, 1904, 1905]); ax.set_xlim(1901.6, 1905.6); ax.set_ylim(0.5, 3.5)
ax.set_xlabel("Yıl"); ax.grid(color="#ddd"); [ax.spines[k].set_visible(False) for k in ("top", "right")]
fig.tight_layout(); fig.savefig(g / "8.svg"); plt.close(fig)
S.append(Q(8, "grafikli", "kolay", "grafik",
 "Yukarıdaki grafikte Mustafa Kemal'in Harbiye'den mezun olduktan sonra Harp Akademisinde okuduğu yıllarda aldığı rütbeler gösterilmiştir.\n\n<b>Grafiğe göre aşağıdakilerden hangisi söylenebilir?</b>",
 ["Mustafa Kemal 1902-1905 yılları arasında iki kez rütbe yükselmiştir.", "Mustafa Kemal 1904 yılında kurmay yüzbaşı olmuştur.",
  "Mustafa Kemal'in rütbesi 1903'ten sonra hiç değişmemiştir.", "Mustafa Kemal Harp Akademisine kurmay yüzbaşı rütbesiyle başlamıştır."],
 "A", "Mustafa Kemal 1902'de teğmen, 1903'te üsteğmen, 1905'te kurmay yüzbaşı olmuştur.", "Teğmen → üsteğmen → kurmay yüzbaşı: iki yükselme.", "Cevap A.",
 {"B": "Veri okuma: 1905'tir.", "C": "Veri okuma: 1905'te değişmiştir.", "D": "Veri okuma: Teğmen olarak başlamıştır."},
 beceri="grafik okuma", mantik="S1", gorsel="gorseller/8.svg", cizim=ciz("basamak grafiği", "1902 teğmen, 1903 üsteğmen, 1905 kurmay yüzbaşı.", "matplotlib")))

# 9 K3 harita · orta
h = I.Harita((19.0, 37.8, 27.0, 43.2), 1600).kara()
for (lo, la), r in (((22.94, 40.64), "I"), ((21.33, 41.03), "II"), ((22.42, 39.64), "III"), ((23.32, 42.70), "IV")): x, y = h.xy(lo, la); h.ham(I.halka_yazi(x, y, r))
S.append(Q(9, "görselli", "orta", "resim",
 "1897 yılında Osmanlı Devleti ile Yunanistan arasında çıkan savaşın en önemli çarpışmaları, Yunanistan sınırına yakın Teselya bölgesinde yaşandı. "
 "Manastır'da okuyan Mustafa Kemal bu savaşa gönüllü katılmak istemişti.\n\n"
 "<b>Haritada numaralarla gösterilen yerlerden hangisi Teselya bölgesini, hangisi Mustafa Kemal'in o sırada okuduğu şehri gösterir?</b>",
 ["Teselya: III — Okuduğu şehir: II", "Teselya: I — Okuduğu şehir: IV", "Teselya: IV — Okuduğu şehir: I", "Teselya: II — Okuduğu şehir: III"],
 "A", "1897 Osmanlı-Yunan Savaşı Teselya'da geçmiş; Mustafa Kemal o sırada Manastır'da okuyordu.", "III Teselya (güneyde, Yunanistan'a yakın), II Manastır.", "Cevap A.",
 {"B": "I Selanik, IV Sofya.", "C": "IV Sofya, I Selanik.", "D": "II Manastır, III Teselya ters."},
 beceri="harita okuma", mantik="K3", gorsel=kay(h.sahne(0), 9), cizim=ciz("harita", "Balkanlar kara haritası; I–IV numaralı dört halka (yer adı yazılı değil).", "Claude (vektorkit harita)")))

# 10 K12 D/Y · zor
b, hh = G.agac(["Mustafa Kemal, 1897 Osmanlı-Yunan Savaşı'na gönüllü katılmak istemiştir.", "Mustafa Kemal'in kardeşlerinin çoğu küçük yaşta hayatını kaybetmiştir.",
                "Mustafa Kemal, Askerî İdadiyi İstanbul'da okumuştur."])
G.save(g / "10.svg", b, hh)
S.append(Q(10, "görselli", "zor", "şema",
 "Yukarıdaki etkinlikte her ifade doğru (D) ya da yanlış (Y) olarak değerlendirilip oklar izlenerek bir çıkışa ulaşılmaktadır.\n\n<b>Bütün ifadeleri doğru değerlendiren bir öğrenci hangi çıkışa ulaşır?</b>",
 ["1", "2", "3", "4"], "B", "Gönüllülük isteği ve kardeş kayıpları doğrudur; İdadi Manastır'dadır.", "D → D → Y.", "Cevap B (2. çıkış).",
 {"A": "Y3 doğru sanılmış.", "C": "Y2 yanlış sanılmış.", "D": "Y2 ve Y3 yanlış değerlendirilmiş."},
 beceri="bilgi değerlendirme", mantik="K12", gorsel="gorseller/10.svg", cizim=ciz("D/Y ağacı", "Üç yargı, sekiz çıkış.")))

# 11 K13 · orta
b, hh = G.kartlar([("Ali", "Fransızca öğrenmesi, onun farklı kültürleri tanımaya açık olduğunu gösterir.", 0),
                   ("Elif", "Askerî okullarda başarılı olması, onun disiplinli çalıştığını gösterir.", 1),
                   ("Emre", "Matematikte başarılı olması, onun sanatla hiç ilgilenmediğini gösterir.", 2)])
G.save(g / "11.svg", b, hh)
S.append(Q(11, "bağlam", "orta", "şema",
 "Öğretmen, Mustafa Kemal'in öğrencilik yıllarından hareketle onun kişiliği hakkında çıkarım yapmalarını istemiştir. Öğrencilerin çıkarımları yukarıda verilmiştir.\n\n"
 "<b>Hangi öğrencilerin çıkarımı doğrudur?</b>", ["Yalnız Ali", "Yalnız Emre", "Ali ve Elif", "Elif ve Emre"],
 "C", "Mustafa Kemal hem bilime hem sanata ilgi duyan çok yönlü bir kişiliğe sahipti.", "Emre'nin çıkarımı yanlış: Mustafa Kemal edebiyat ve şiirle de ilgilenmiştir.", "Cevap C.",
 {"A": "Eksik: Elif de doğrudur.", "B": "Emre'nin çıkarımı yanlıştır.", "D": "Emre'nin çıkarımı yanlıştır."},
 beceri="görüş değerlendirme", mantik="K13", baglam=True, gorsel="gorseller/11.svg", cizim=ciz("konuşma balonları", "Ali, Elif, Emre ve balonlarda çıkarımlar.")))

# 12 K8 kavram · orta
b, hh = G.kavram("?", ["Matematik derslerinde başarılı olması", "Ömer Naci ile edebiyat ve şiirle ilgilenmesi", "Tarih derslerine ilgi duyması", "Fransızca öğrenmesi"], merkez_q=True)
G.save(g / "12.svg", b, hh)
S.append(Q(12, "görselli", "orta", "şema",
 "Yukarıdaki kavram haritasında Mustafa Kemal'in öğrencilik yıllarındaki ilgi alanları verilmiş, bunların ortak olarak gösterdiği kişilik özelliği “?” ile boş bırakılmıştır.\n\n"
 "<b>“?” yerine aşağıdakilerden hangisi yazılmalıdır?</b>", ["Çok yönlülük", "Tutumluluk", "Sabırlılık", "Alçak gönüllülük"],
 "A", "Mustafa Kemal bilimden sanata, tarihten yabancı dile kadar pek çok alanla ilgilenen çok yönlü bir kişiydi.", "Farklı alanlarda ilgi → çok yönlülük.", "Cevap A.",
 {"B": "İlgisiz.", "C": "İlgisiz.", "D": "İlgisiz."}, beceri="kavram ilişkilendirme", mantik="K8", gorsel="gorseller/12.svg", cizim=ciz("kavram haritası", "Merkez '?', dört dal.")))

# 13 K2 · kolay (görselli)
s = V.V05(); s.ekle(I.yazi(40, 808, 710, 80, "I", 44, kalin=True), I.yazi(30 + 735 + 70 + 10, 808, 710, 80, "II", 44, kalin=True))
S.append(Q(13, "görselli", "kolay", "resim",
 "Yukarıdaki görsellerde ve aşağıdaki metinde Mustafa Kemal'in okul çağında Selanik'te bulunan iki okul türü (I: mahalle mektebi, II: yeni usul okul) tanıtılmıştır.\n\nMustafa Kemal'in okul çağında Selanik'te iki tür okul vardı. Mahalle mekteplerinde öğrenciler yere minderlere oturur, okumayı ezberleyerek öğrenirdi. "
 "Şemsi Efendi Mektebi gibi yeni usul okullarda ise sıra, kara tahta ve harita kullanılır, harfler hecelerle öğretilirdi.\n\n"
 "<b>Metne göre yeni usul okulları mahalle mekteplerinden ayıran özellik aşağıdakilerden hangisidir?</b>",
 ["Derslerde sıra, kara tahta ve harita gibi araçların kullanılması", "Öğrencilerin yere minderlere oturması", "Okumanın ezberlenerek öğretilmesi", "Okulların Selanik'te bulunması"],
 "A", "Yeni usul okullar çağdaş öğretim araç ve yöntemleri kullanmıştır.", "Sıra, tahta, harita → yeni usul.", "Cevap A.",
 {"B": "Mahalle mektebi özelliği.", "C": "Mahalle mektebi özelliği.", "D": "Ortak özellik; ayırt edici değildir."}, beceri="karşılaştırma", mantik="K2", baglam=True,
 gorsel=kay(s, 13), cizim=ciz("iki panel sahne", "Solda yerde minderli eski usul sınıf, sağda sıralı ve kara tahtalı sınıf; altlarında I ve II yazıları.", "Claude (vektorkit karma)")))

# 14 K9 belge · zor
s = V.V19(); I.doldur(s, ["Mahallemizde bir binbaşı vardı. Oğlu askerî rüştiyeye gidiyordu ve okulun üniformasını giyiyordu. Onu böyle gördükçe ben de aynı elbiseyi giymek istiyordum. Sokakta gördüğüm subaylar da bana örnek oluyordu. Askerî rüştiyeye girmek için annemden habersiz sınava girdim."], fs=40)
S.append(Q(14, "görselli", "zor", "belge",
 "Yukarıdaki belgede Mustafa Kemal'in askerî okula girişiyle ilgili anlattıklarından derlenen bir bölüm verilmiştir.\n\n"
 "<b>Bu belgeye göre Mustafa Kemal'in askerî okula yönelmesinde aşağıdakilerden hangisi etkili olmuştur?</b>",
 ["Çevresinde gördüğü askerî öğrenci ve subayların ona örnek olması", "Annesinin onu askerî okula gitmesi için teşvik etmesi",
  "Babasının askerî okulda öğretmenlik yapması", "Mahalle mektebinde askerlik dersleri alması"],
 "A", "Mustafa Kemal'in askerlik mesleğini seçmesinde çevresindeki örnekler etkili olmuştur.", "'Onu gördükçe… subaylar örnek oluyordu' → çevre etkisi.", "Cevap A.",
 {"B": "Belgeyle çelişir: Annesinden habersiz girdi.", "C": "Belgede yok; babası gümrük memuru ve tüccardı.", "D": "Belgede yok."},
 beceri="kaynak yorumlama", mantik="K9", gorsel=kay(s, 14), cizim=ciz("belge", "Eski kâğıt üzerinde hatıra metni.", "Claude (vektorkit karma)")))

for n, hd in [(2, "D"), (6, "C"), (7, "D"), (8, "B"), (9, "D"), (12, "C"), (14, "D")]: tasi(S[n - 1], hd)
set_yaz(KL, "İTA.8.1.2", "Mustafa Kemal'in Çocukluk ve Öğrenim Hayatı", 3, S, eski=True)
