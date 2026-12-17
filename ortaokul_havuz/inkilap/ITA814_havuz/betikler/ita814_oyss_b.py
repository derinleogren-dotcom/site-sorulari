import sys, os; sys.path.insert(0, "/home/claude/fw/standart/araclar"); sys.path.insert(0, "/mnt/project-files/gorseller/inkilap/8")
from oyss import *
import gkit as G
import ink_ortak as I
import matplotlib; matplotlib.use("Agg"); import matplotlib.pyplot as plt
KL = "8_ITA814_Yazili_B"; g = KOK / KL / "gorseller"; g.mkdir(parents=True, exist_ok=True)
def kay(s, n): s.kaydet(str(g / str(n)), png_genislik=1600); return f"gorseller/{n}.png"
Y = []
KZ = ("İTA.8.1.4", "Mustafa Kemal'in Askerlik Hayatı ve Kişilik Özellikleri")

# 1 numaralı unvanlar · kolay
b, hh = G.numarali("Mustafa Kemal'e verilen bazı unvan ve rütbeler", ["Anafartalar Kahramanı", "Mirliva (Paşa)", "Mareşal", "Gazi"])
G.save(g / "1.svg", b, hh)
Y.append(M(1, "kolay", "şema",
 "Yukarıdaki listede Mustafa Kemal'e askerlik hayatı boyunca verilen bazı unvan ve rütbeler gösterilmiştir.\n\nListeye ve bilgilerinize göre aşağıdaki soruları yanıtlayınız.",
 [("a", "“Anafartalar Kahramanı” unvanının hangi savaştaki başarısı nedeniyle verildiğini yazınız.", 3, "Çanakkale Savaşları (1915)."),
  ("b", "Mareşal ve Gazi unvanlarının hangi zaferden sonra ve hangi kurum tarafından verildiğini yazınız.", 6, "Sakarya Meydan Muharebesi (3 puan); Türkiye Büyük Millet Meclisi (3 puan)."),
  ("c", "“Gazi” unvanının halkın Mustafa Kemal'e bakışı üzerindeki etkisini yorumlayınız.", 6, "Savaşta büyük kahramanlık gösteren bir komutan ve kurtarıcı olarak görülmesi, halkın ona olan güveninin ve sevgisinin artması doğrultusundaki yanıtlar doğru kabul edilir.")],
 "Mustafa Kemal'in unvanları savaş alanındaki başarılarının bir sonucudur.", "a) Çanakkale b) Sakarya; TBMM c) Güven ve sevgi",
 gorsel="gorseller/1.svg", cizim=cz("numaralı liste", "Dört unvan.")))

# 2 akış Sakarya · orta
b, hh = G.akis(["5 Ağustos 1921: TBMM, Mustafa Kemal'i üç ay süreyle Başkomutan seçti.", "?",
                "Ağustos 1921: Mustafa Kemal cephede attan düştü ve kaburga kemiği kırıldı.", "23 Ağustos-13 Eylül 1921: Sakarya Meydan Muharebesi kazanıldı."], "Sakarya'ya giden süreç")
G.save(g / "2.svg", b, hh)
Y.append(M(2, "orta", "şema",
 "Yukarıdaki akış şemasında Sakarya Meydan Muharebesi'ne giden süreçte yaşanan bazı gelişmeler verilmiş, bir gelişme “?” ile boş bırakılmıştır.\n\nAkış şemasına ve bilgilerinize göre aşağıdaki soruları yanıtlayınız.",
 [("a", "Ordunun ihtiyaçlarını karşılamak için yapılan ve “?” ile gösterilen gelişmeyi yazınız.", 4, "Mustafa Kemal'in Tekâlif-i Milliye emirlerini yayımlaması."),
  ("b", "Mustafa Kemal'in kaburga kemiği kırık olmasına rağmen savaşı yönetmesini iki kişilik özelliğiyle ilişkilendiriniz.", 6, "Fedakârlık, görev bilinci, sorumluluk, kararlılık, vatanseverlik gibi özelliklerden ikisi (her biri 3 puan)."),
  ("c", "Mustafa Kemal'in Başkomutanlığı süreli olarak kabul etmesinin, onun hangi anlayışını gösterdiğini açıklayınız.", 6, "Yetkiyi millet adına meclisten alması ve süreyle sınırlandırması; millî egemenliğe ve meclisin üstünlüğüne saygı, yetkiyi kişisel çıkar için kullanmama doğrultusundaki yanıtlar doğru kabul edilir.")],
 "Mustafa Kemal Sakarya'da hem fedakârlığı hem de millî egemenliğe saygısıyla öne çıkmıştır.", "a) Tekâlif-i Milliye b) Fedakârlık, görev bilinci c) Millî egemenliğe saygı",
 gorsel="gorseller/2.svg", cizim=cz("akış şeması", "Dört adım, ikinci adım '?'.")))

# 3 kartlar · kolay
b, hh = G.kartlar([("Can", "I. Dünya Savaşı başlayınca Mustafa Kemal, Sofya'dan İstanbul'a defalarca yazarak kendisine cephede görev verilmesini istedi.", 0),
                   ("Emre", "Çanakkale'deki kara savaşları başlamadan önce Tekirdağ'da yeni bir tümen kurdu ve askerlerini titizlikle eğitti.", 2)])
G.save(g / "3.svg", b, hh)
Y.append(M(3, "kolay", "şema",
 "Can ve Emre, Mustafa Kemal'in askerlik hayatıyla ilgili araştırma yaparak yukarıdaki bilgileri paylaşmıştır.\n\nKartlara ve bilgilerinize göre aşağıdaki soruları yanıtlayınız.",
 [("a", "Can'ın kartında anlatılan davranışın Mustafa Kemal'in hangi kişilik özelliğini gösterdiğini açıklayınız.", 5, "Vatanseverlik, sorumluluk, görev bilinci, fedakârlık gibi bir özellik; savaş başladığında güvenli bir görevde kalmak yerine cephede savaşmak istemesi açıklanmalıdır."),
  ("b", "Emre'nin kartında anlatılan çalışmayı Mustafa Kemal'in bir kişilik özelliğiyle ilişkilendiriniz.", 4, "Teşkilatçılık, disiplin, çalışkanlık, planlı olma gibi bir özellik."),
  ("c", "Emre'nin kartındaki hazırlığın Çanakkale'deki başarıya katkısını yorumlayınız.", 6, "İyi eğitilmiş ve komutanını tanıyan askerlerin zor anlarda emirleri hızla uygulayabilmesi, 25 Nisan 1915'te düşmanın karşısına hazırlıklı bir birliğin çıkması doğrultusundaki yanıtlar doğru kabul edilir.")],
 "Mustafa Kemal görev bilinci ve teşkilatçılığıyla öne çıkan bir komutandır.", "a) Vatanseverlik, görev bilinci b) Teşkilatçılık c) Hazırlıklı birlik",
 gorsel="gorseller/3.svg", cizim=cz("öğrenci kartları", "İki öğrenci kartı.")))

# 4 grafik yaş · orta
ol = ["Kurmay yüzbaşı oldu", "Trablusgarp Savaşı", "Anafartalar başarısı", "Paşa oldu", "Mareşal oldu", "Büyük Taarruz"]
ya = [24, 30, 34, 35, 40, 41]
fig, ax = plt.subplots(figsize=(6.0, 3.4), dpi=300)
bb = ax.barh(ol[::-1], ya[::-1], color="#4f6fa5", height=0.55)
for b_, v in zip(bb, ya[::-1]): ax.text(v + 0.4, b_.get_y() + b_.get_height() / 2, str(v), va="center", fontsize=11)
ax.set_xlim(0, 46); ax.set_xlabel("Yaklaşık yaşı", fontsize=10); ax.tick_params(axis="y", labelsize=10)
[ax.spines[k].set_visible(False) for k in ("top", "right")]
ax.set_title("Mustafa Kemal'in askerlik hayatındaki bazı olaylar ve yaşı", fontsize=12)
fig.savefig(g / "4.png", bbox_inches="tight"); plt.close(fig)
Y.append(M(4, "orta", "grafik",
 "Yukarıdaki grafikte Mustafa Kemal'in askerlik hayatındaki bazı olaylar ve bu olaylar yaşandığında yaklaşık kaç yaşında olduğu gösterilmiştir.\n\nGrafiğe ve bilgilerinize göre aşağıdaki soruları yanıtlayınız.",
 [("a", "Grafiğe göre Mustafa Kemal'in paşa olduğunda kaç yaşında olduğunu yazınız ve onun 1881'de doğduğunu dikkate alarak bu rütbeyi aldığı yılı bulunuz.", 4, "Yaklaşık 35 yaşında (2 puan); 1916 (2 puan)."),
  ("b", "Mustafa Kemal'in genç yaşta büyük sorumluluklar üstlenmesini iki kişilik özelliğiyle ilişkilendiriniz.", 6, "Liderlik, özgüven, sorumluluk, cesaret, askerî deha, çalışkanlık gibi özelliklerden ikisi (her biri 3 puan)."),
  ("c", "Grafikteki olaylardan hareketle Mustafa Kemal'in askerlik deneyiminin Büyük Taarruz'daki başarısına katkısını yorumlayınız.", 6, "Yıllar boyunca farklı savaşlarda kazandığı deneyim sayesinde orduyu doğru planlarla yönetebilmesi, düşmanı ve savaş koşullarını iyi değerlendirebilmesi doğrultusundaki yanıtlar doğru kabul edilir.")],
 "Mustafa Kemal genç yaşta büyük sorumluluklar üstlenmiş, deneyimini zaferlere dönüştürmüştür.", "a) 35; 1916 b) Liderlik, özgüven c) Deneyimle doğru planlama",
 gorsel="gorseller/4.png", cizim=cz("yatay çubuk grafik", "Altı olay, yaklaşık yaş.", "matplotlib")))

# 5 venn Çanakkale-Sakarya · zor
b, hh = G.venn("Çanakkale", "Sakarya", ["1915", "İtilaf Devletleri'ne", "karşı", "Tümen ve grup", "komutanı"], ["?"], ["1921", "Yunan ordusuna", "karşı", "Başkomutan"])
G.save(g / "5.svg", b, hh)
Y.append(M(5, "zor", "şema",
 "Yukarıdaki şemada Mustafa Kemal'in görev aldığı iki savaş ve bu savaşlardaki görevleri karşılaştırılmış, ortak alan “?” ile boş bırakılmıştır.\n\nŞemaya ve bilgilerinize göre aşağıdaki soruları yanıtlayınız.",
 [("a", "“?” ile gösterilen ortak alana yazılabilecek bir özellik yazınız.", 4, "Savunma savaşı olması, düşmanın ilerleyişinin durdurulması, Türk tarafının kazanması, Mustafa Kemal'in komutan olması gibi yanıtlardan biri."),
  ("b", "Sakarya Meydan Muharebesi'nin Türk tarihi açısından önemini açıklayınız.", 6, "Türklerin 1683 Viyana Kuşatması'ndan beri süren geri çekilişinin sona ermesi, Türk ordusunun savunmadan taarruza geçme gücü kazanması doğrultusundaki yanıtlar doğru kabul edilir."),
  ("c", "Mustafa Kemal'in iki savaştaki görevlerini karşılaştırarak sorumluluğundaki değişimi ve bunun gerektirdiği kişilik özelliklerini yorumlayınız.", 8, "Çanakkale'de belirli birliklerin komutanıyken Sakarya'da bütün ordunun ve ülkenin kaderinden sorumlu Başkomutan olması (4 puan); liderlik, sorumluluk, kararlılık, ileri görüşlülük gibi özellikler (4 puan).")],
 "Mustafa Kemal'in sorumluluğu savaştan savaşa artmış, Sakarya'da Başkomutan olmuştur.", "a) Savunma savaşı, zafer b) 1683'ten beri süren geri çekiliş durdu c) Sorumluluk arttı; liderlik",
 gorsel="gorseller/5.svg", cizim=cz("Venn şeması", "İki savaş, ortak alan '?'.")))

# 6 kavram merkez ? · orta
b, hh = G.kavram("?", ["Çanakkale'de askerleriyle aynı siperlerde, ateş hattında bulundu.",
                       "Kafkas Cephesi'nde ağır kış koşullarında askerleriyle birlikte savaştı.",
                       "Hastalığı tam iyileşmeden yeniden cepheye döndü."], merkez_q=True)
G.save(g / "6.svg", b, hh)
Y.append(M(6, "orta", "şema",
 "Yukarıdaki kavram haritasında Mustafa Kemal'in askerlik hayatından bazı olaylar verilmiş, bu olaylarda ortak olarak görülen kişilik özelliği “?” ile boş bırakılmıştır.\n\nKavram haritasına ve bilgilerinize göre aşağıdaki soruları yanıtlayınız.",
 [("a", "“?” ile gösterilen kişilik özelliğini yazınız.", 4, "Fedakârlık (görev bilinci, vatanseverlik de kabul edilir)."),
  ("b", "Bu özelliği gösteren, kavram haritasında yer almayan bir olayı Mustafa Kemal'in askerlik hayatından örnek veriniz.", 5, "Trablusgarp'a gönüllü gitmesi, Sakarya'da kaburgası kırıkken savaşı yönetmesi, askerlikten istifa ederek mücadeleye devam etmesi gibi uyumlu bir örnek."),
  ("c", "Bir komutanın askerleriyle aynı zorlukları paylaşmasının ordunun direnişine etkisini yorumlayınız.", 6, "Askerlerin komutanlarına güvenmesi ve onu örnek alması, moral ve direnç gücünün artması, birlik ve beraberliğin güçlenmesi doğrultusundaki yanıtlar doğru kabul edilir.")],
 "Mustafa Kemal fedakârlığıyla askerlerine örnek olmuştur.", "a) Fedakârlık b) Trablusgarp'a gönüllü gitmesi c) Güven ve moral",
 gorsel="gorseller/6.svg", cizim=cz("kavram haritası", "Merkez '?' ve üç olay.")))

# 7 eşleştir savaş-görev · kolay
b, hh = G.eslestir([("I", "Trablusgarp Savaşı"), ("II", "Arıburnu Muharebesi"), ("III", "Kafkas Cephesi"), ("IV", "Sakarya Meydan Muharebesi")],
                   [("1", "Başkomutan"), ("2", "16. Kolordu Komutanı"), ("3", "Gönüllü subay"), ("4", "19. Tümen Komutanı")], "Savaş", "Görevi")
G.save(g / "7.svg", b, hh)
Y.append(M(7, "kolay", "şema",
 "Yukarıdaki şemada Mustafa Kemal'in katıldığı bazı savaşlar ile bu savaşlardaki görevleri karışık olarak verilmiştir.\n\nŞemaya ve bilgilerinize göre aşağıdaki soruları yanıtlayınız.",
 [("a", "I, II, III ve IV numaralı savaşları Mustafa Kemal'in bu savaşlardaki görevleriyle eşleştiriniz.", 8, "I-3, II-4, III-2, IV-1 (her doğru eşleştirme 2 puan)."),
  ("b", "Bu savaşlardan hangisinin I. Dünya Savaşı sırasında Ruslara karşı yapıldığını yazınız.", 3, "Kafkas Cephesi (III)."),
  ("c", "Mustafa Kemal'in görevlerinin zamanla nasıl değiştiğini açıklayınız.", 4, "Gönüllü bir subaylıktan başlayarak tümen, kolordu ve sonunda bütün ordunun komutanlığına yükselmesi; sorumluluğunun giderek artması doğrultusundaki yanıtlar doğru kabul edilir.")],
 "Mustafa Kemal'in askerlik hayatında sorumlulukları giderek artmıştır.", "a) I-3, II-4, III-2, IV-1 b) Kafkas c) Sorumluluk arttı",
 gorsel="gorseller/7.svg", cizim=cz("eşleştirme şeması", "Dört savaş, dört görev karışık.")))

# 8 zaman Büyük Taarruz · orta
b, hh = G.zaman([("26 Ağustos 1922", "Büyük Taarruz başladı; Mustafa Kemal taarruzu Kocatepe'den yönetti."), ("30 Ağustos 1922", "Başkomutanlık Meydan Muharebesi kazanıldı."),
                 ("1 Eylül 1922", "?"), ("9 Eylül 1922", "İzmir düşman işgalinden kurtarıldı.")], "Büyük Taarruz", yil_w=140)
G.save(g / "8.svg", b, hh)
Y.append(M(8, "orta", "şema",
 "Yukarıdaki zaman şeridinde Büyük Taarruz sürecindeki bazı gelişmeler verilmiş, bir gelişme “?” ile boş bırakılmıştır.\n\nZaman şeridine ve bilgilerinize göre aşağıdaki soruları yanıtlayınız.",
 [("a", "“?” ile gösterilen tarihte Mustafa Kemal'in orduya verdiği ünlü emri yazınız.", 4, "“Ordular! İlk hedefiniz Akdeniz'dir. İleri!”"),
  ("b", "Mustafa Kemal'in Başkomutan olmasına rağmen taarruzu cepheden bizzat yönetmesini bir kişilik özelliğiyle ilişkilendiriniz.", 5, "Liderlik, cesaret, sorumluluk, örnek olma gibi bir özellik ve kısa açıklaması."),
  ("c", "Bu emirdeki hedef belirleme anlayışının ordunun moraline ve savaşın sonucuna etkisini yorumlayınız.", 6, "Açık ve kesin bir hedef göstermesi, ordunun zafere olan inancını ve kararlılığını artırması, düşmanın hızla Anadolu'dan çıkarılmasını sağlaması doğrultusundaki yanıtlar doğru kabul edilir.")],
 "Mustafa Kemal Büyük Taarruz'u cepheden yönetmiş ve orduya açık bir hedef göstermiştir.", "a) Ordular! İlk hedefiniz Akdeniz'dir. İleri! b) Liderlik c) Moral ve kararlılık",
 gorsel="gorseller/8.svg", cizim=cz("zaman şeridi", "Dört tarih, üçüncüsü '?'.")))

# 9 harita Trablusgarp yolculuğu · zor
h = I.Harita((19.5, 29.5, 33.0, 42.0), 1600).kara()
h.ok([(28.97, 41.0), (26.3, 39.6), (26.0, 36.5), (29.92, 31.2)], renk="#D9574F"); h.ok([(29.92, 31.2), (27.5, 30.9), (25.2, 31.3), (23.96, 32.08)], renk="#D9574F")
for (lo, la), r in (((29.92, 31.2), "I"), ((23.96, 32.08), "II"), ((22.64, 32.76), "III")):
    x, y = h.xy(lo, la); h.ham(I.halka_yazi(x, y, r, r=66, fs=52))
s = h.sahne(0)
Y.append(M(9, "zor", "resim",
 "Yukarıdaki haritada Mustafa Kemal'in 1911'de İstanbul'dan Trablusgarp'a gitmek için izlediği yol oklarla, bu yol üzerindeki ve bölgedeki bazı yerler I, II ve III numaralarla gösterilmiştir.\n\nHaritaya ve bilgilerinize göre aşağıdaki soruları yanıtlayınız.",
 [("a", "Mustafa Kemal'in Trablusgarp'a doğrudan deniz yoluyla gitmek yerine I numaralı yerin bulunduğu ülke üzerinden gitmesinin nedenini açıklayınız.", 6, "Osmanlı donanmasının zayıf olması ve deniz yolunun İtalyan donanmasının denetiminde bulunması; bu nedenle Mısır üzerinden kara yoluyla, kimliğini gizleyerek gitmek zorunda kalması doğrultusundaki yanıtlar doğru kabul edilir."),
  ("b", "II numaralı yerde Mustafa Kemal'in yönettiği ve İtalyanlara karşı kazanılan muharebeyi yazınız.", 4, "Tobruk Muharebesi (1911)."),
  ("c", "Mustafa Kemal'in bu zorlu yolculuğu göze alarak Trablusgarp'a gitmesini iki kişilik özelliğiyle ilişkilendiriniz.", 6, "Vatanseverlik, cesaret, fedakârlık, kararlılık gibi özelliklerden ikisi (her biri 3 puan).")],
 "Mustafa Kemal zorluklara rağmen gönüllü olarak Trablusgarp'a gitmiştir.", "a) Deniz yolu İtalyan denetiminde b) Tobruk c) Vatanseverlik, cesaret",
 gorsel=kay(s, 9), cizim=cz("harita", "Doğu Akdeniz kara haritası; İstanbul-İskenderiye-Tobruk okları; İskenderiye I, Tobruk II, Derne III halkaları.", "Claude (vektorkit harita)", "Haritada yer adı yazılı değil.")))

# 10 olay kartları sıralama · orta
b, hh = G.olay_kartlari(["Muş ve Bitlis'i Ruslardan geri aldı.", "Bolayır'daki kolorduda kurmay olarak görev yaptı.",
                         "Fransa'daki Picardie manevralarını izledi.", "Yıldırım Orduları Grubu Komutanı oldu."])
G.save(g / "10.svg", b, hh)
Y.append(M(10, "orta", "şema",
 "Yukarıdaki kartlarda Mustafa Kemal'in askerlik hayatından bazı olaylar karışık olarak verilmiştir.\n\nKartlara ve bilgilerinize göre aşağıdaki soruları yanıtlayınız.",
 [("a", "Kartlardaki olayları yaşandığı sıraya göre numaralarıyla diziniz.", 6, "III (1910) - II (1912-1913) - I (1916) - IV (1918)."),
  ("b", "Mustafa Kemal'in yabancı bir ülkenin askerî tatbikatını izlemesinin, onun hangi kişilik özelliğini gösterdiğini açıklayınız.", 5, "Yeniliklere açık olma, araştırmacılık, öğrenme isteği, gelişmeleri takip etme gibi bir özellik ve kısa açıklaması."),
  ("c", "IV numaralı karttaki görevin Mustafa Kemal'e duyulan güven hakkında ne gösterdiğini yorumlayınız.", 5, "Birden fazla ordudan oluşan büyük bir ordu grubunun komutanlığına getirilmesinin, onun en güvenilen ve başarılı komutanlardan biri olarak görüldüğünü gösterdiği doğrultusundaki yanıtlar doğru kabul edilir.")],
 "Mustafa Kemal'in askerlik hayatı onun öğrenmeye açık ve güvenilir bir komutan olduğunu gösterir.", "a) III-II-I-IV b) Yeniliklere açıklık c) Güvenilen komutan",
 gorsel="gorseller/10.svg", cizim=cz("olay kartları", "Dört karışık olay.")))

# 11 metin istifa 1919 · orta
Y.append(M(11, "orta", "metin",
 "Mustafa Kemal'in Anadolu'daki çalışmalarından rahatsız olan İstanbul Hükûmeti onu görevden alarak İstanbul'a dönmesini istedi. Mustafa Kemal, 8 Temmuz 1919'u 9 Temmuz'a bağlayan gece Erzurum'da hem görevinden hem de askerlikten istifa etti. Bundan sonra mücadeleye milletin bir ferdi olarak devam edeceğini açıkladı. 15. Kolordu Komutanı Kâzım Karabekir de ona bağlı kalacağını bildirdi.\n\nMetne ve bilgilerinize göre aşağıdaki soruları yanıtlayınız.",
 [("a", "Mustafa Kemal'in askerlikten istifa etmesinin nedenini metinden hareketle açıklayınız.", 4, "İstanbul Hükûmeti'nin onu görevden alıp geri çağırması; hükûmete bağlı kalmadan Millî Mücadele'yi sürdürmek istemesi doğrultusundaki yanıtlar doğru kabul edilir."),
  ("b", "Mustafa Kemal'in yıllarca emek verdiği askerlik mesleğinden ve rütbesinden vazgeçmesini bir kişilik özelliğiyle ilişkilendiriniz.", 5, "Fedakârlık, vatanseverlik, kararlılık gibi bir özellik; kişisel kariyerini vatan için feda etmesi açıklanmalıdır."),
  ("c", "Kâzım Karabekir'in Mustafa Kemal'e bağlı kalacağını bildirmesinin Millî Mücadele açısından önemini yorumlayınız.", 6, "Mustafa Kemal'in resmî yetkisi olmadan da güçlü bir askerî desteğe sahip olması, doğudaki ordunun Millî Mücadele'nin yanında yer alması, Erzurum Kongresi'nin güvenle toplanabilmesi doğrultusundaki yanıtlar doğru kabul edilir.")],
 "Mustafa Kemal vatanın kurtuluşu için askerlik mesleğinden vazgeçmiştir.", "a) Hükûmetin görevden alması b) Fedakârlık c) Askerî destek"))

# 12 metin Büyük Taarruz gizliliği · zor
Y.append(M(12, "zor", "metin",
 "Büyük Taarruz'dan önce Mustafa Kemal, hazırlıkların düşman tarafından öğrenilmemesi için çeşitli önlemler aldı. Birlikler yerlerini gece yürüyüşleriyle değiştirdi, gündüzleri gizlendi. Cephe bölgesinden dışarıya yapılan haberleşme sınırlandırıldı. Mustafa Kemal'in Ankara'da bir çay daveti vereceği duyurulurken o, gizlice cepheye gitti.\n\nMetne ve bilgilerinize göre aşağıdaki soruları yanıtlayınız.",
 [("a", "Metinde anlatılan önlemlerin amacını açıklayınız.", 5, "Taarruzun düşman tarafından önceden öğrenilmemesi, düşmanın hazırlıksız yakalanması ve baskın etkisi yaratılması doğrultusundaki yanıtlar doğru kabul edilir."),
  ("b", "Bu önlemleri Mustafa Kemal'in iki kişilik özelliğiyle ilişkilendiriniz.", 6, "Planlı olma, ileri görüşlülük, tedbirlilik, sır saklama, akılcılık gibi özelliklerden ikisi (her biri 3 puan)."),
  ("c", "Gizli ve planlı yapılan hazırlıkların Büyük Taarruz'un sonucuna etkisini yorumlayınız.", 7, "Düşmanın hazırlıksız yakalanarak kısa sürede yenilmesi, zaferin az kayıpla ve hızla kazanılması doğrultusundaki yanıtlar doğru kabul edilir.")],
 "Mustafa Kemal Büyük Taarruz'u gizlilik içinde ve titizlikle planlamıştır.", "a) Baskın etkisi b) Planlı, tedbirli c) Hızlı ve kesin zafer"))

# 13 metin Balkan dersleri · zor
Y.append(M(13, "zor", "metin",
 "Balkan Savaşları'nda Osmanlı ordusu kısa sürede ağır yenilgiler aldı ve Rumeli'deki toprakların büyük bölümü kaybedildi. Bu savaşlarda Bolayır'da görev yapan Mustafa Kemal, Temmuz 1913'te Edirne'nin geri alınması sırasında da görev aldı. Mustafa Kemal yaşanan yenilgilerin nedenlerini inceledi ve ordunun eğitim eksikliklerine dikkat çekti.\n\nMetne ve bilgilerinize göre aşağıdaki soruları yanıtlayınız.",
 [("a", "Edirne'nin Temmuz 1913'te geri alınabilmesini sağlayan gelişmeyi açıklayınız.", 6, "II. Balkan Savaşı'nda Balkan devletlerinin Bulgaristan'a karşı savaşması, Bulgaristan'ın zor durumda kalması; Osmanlı'nın bu fırsatı değerlendirmesi doğrultusundaki yanıtlar doğru kabul edilir."),
  ("b", "Mustafa Kemal'in yenilgilerin nedenlerini incelemesini bir kişilik özelliğiyle ilişkilendiriniz.", 5, "Eleştirel düşünme, gerçekçilik, akılcılık, araştırmacılık, ders çıkarma gibi bir özellik ve kısa açıklaması."),
  ("c", "Balkan Savaşları'nın Osmanlı Devleti için sonuçlarından ikisini yazınız.", 6, "Rumeli'nin büyük bölümünün kaybedilmesi, Balkanlardan Anadolu'ya büyük göçler yaşanması, Osmanlıcılık düşüncesinin zayıflaması, Ege adalarının kaybedilmesi gibi sonuçlardan ikisi (her biri 3 puan).")],
 "Mustafa Kemal yenilgilerden ders çıkaran gerçekçi bir komutandır.", "a) II. Balkan Savaşı'nda Bulgaristan'ın zor durumu b) Eleştirel düşünme c) Rumeli kaybı, göç"))

# 14 metin diyalog planlı çalışma · kolay
Y.append(M(14, "kolay", "metin",
 "Elif ve Ali, Mustafa Kemal'in komutanlığı üzerine bir sunum hazırlamaktadır.\n\nElif: Mustafa Kemal savaşlardan önce haritalar üzerinde uzun süre çalışır, olası bütün durumları hesaba katarak plan yapardı.\nAli: Planlarını uygularken askerlerinin durumunu da yakından izler, koşullar değişince planlarını değiştirmekten çekinmezdi.\n\nDiyaloğa göre aşağıdaki soruları yanıtlayınız.",
 [("a", "Elif'in anlattıklarından Mustafa Kemal'in hangi kişilik özelliğinin çıkarılabileceğini yazınız.", 4, "Planlı olma, çalışkanlık, ileri görüşlülük gibi bir özellik."),
  ("b", "Ali'nin anlattıklarından çıkarılabilecek kişilik özelliğini yazınız ve bu özelliğin savaşta neden önemli olduğunu açıklayınız.", 6, "Akılcılık, gerçekçilik, esneklik, gözlem gücü gibi bir özellik (2 puan); değişen koşullara uygun karar verilmesinin başarıyı ve askerlerin güvenliğini sağlaması (4 puan)."),
  ("c", "Mustafa Kemal'in planlı çalışma özelliğini kendi okul hayatınızda nasıl uygulayabileceğinizi bir örnekle açıklayınız.", 5, "Ders çalışma programı hazırlama, sınavlara önceden plan yaparak hazırlanma, ödevleri zamanında planlama gibi uygun bir örnek.")],
 "Mustafa Kemal'in planlı ve akılcı çalışması örnek alınabilecek bir özelliktir.", "a) Planlı olma b) Akılcılık; koşullara uygun karar c) Çalışma programı"))

oyss_yaz(KL, *KZ, "B", Y)
