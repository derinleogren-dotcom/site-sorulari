import sys, os; sys.path.insert(0, "/home/claude/fw/standart/araclar")
from oyss import *
import gkit as G
import matplotlib; matplotlib.use("Agg"); import matplotlib.pyplot as plt
KL = "8_ITA813_Yazili_C"; g = KOK / KL / "gorseller"; g.mkdir(parents=True, exist_ok=True)
Y = []
KZ = ("İTA.8.1.3", "Mustafa Kemal'in Fikir Hayatını Etkileyen Kişiler ve Olaylar")

# 1 eşleştir eser-yazar · kolay
b, hh = G.eslestir([("I", "Vatan yahut Silistre"), ("II", "Haluk'un Defteri"), ("III", "Türkleşmek, İslamlaşmak, Muasırlaşmak"), ("IV", "Türkçe Şiirler")],
                   [("1", "Mehmet Emin Yurdakul"), ("2", "Ziya Gökalp"), ("3", "Namık Kemal"), ("4", "Tevfik Fikret")], "Eser", "Yazar")
G.save(g / "1.svg", b, hh)
Y.append(M(1, "kolay", "şema",
 "Yukarıdaki şemada Mustafa Kemal'in fikir hayatını etkileyen yazarlara ait bazı eserler ve yazarlar karışık olarak verilmiştir.\n\nŞemaya ve bilgilerinize göre aşağıdaki soruları yanıtlayınız.",
 [("a", "I, II, III ve IV numaralı eserleri yazarlarıyla eşleştiriniz.", 8, "I-3, II-4, III-2, IV-1 (her doğru eşleştirme 2 puan)."),
  ("b", "Bu eserlerden hangisinin bir tiyatro oyunu olduğunu yazınız.", 3, "Vatan yahut Silistre (I)."),
  ("c", "Bu yazarların eserlerinde ortak olarak işlenen bir düşünceyi yazınız.", 4, "Vatan ve millet sevgisi, devleti ve milleti kurtarma, yenileşme ya da özgürlük gibi yanıtlardan biri.")],
 "Mustafa Kemal'in okuduğu eserler vatan, millet ve yenileşme düşüncelerini işler.", "a) I-3, II-4, III-2, IV-1 b) Vatan yahut Silistre c) Vatan-millet sevgisi",
 gorsel="gorseller/1.svg", cizim=cz("eşleştirme şeması", "Dört eser, dört yazar karışık.")))

# 2 numarali MK eserleri · orta
b, hh = G.numarali("Mustafa Kemal'in gençlik yıllarında yazdığı ve çevirdiği bazı eserler", ["Takımın Muharebe Talimi (Almancadan çeviri, 1908)", "Cumalı Ordugâhı (1909)",
                   "Bölüğün Muharebe Talimi (1912)", "Zabit ve Kumandan ile Hasbıhal (1914'te yazıldı, 1918'de yayımlandı)"])
G.save(g / "2.svg", b, hh)
Y.append(M(2, "orta", "şema",
 "Yukarıdaki listede Mustafa Kemal'in gençlik yıllarında yazdığı ya da çevirdiği bazı eserler verilmiştir.\n\nListeye ve bilgilerinize göre aşağıdaki soruları yanıtlayınız.",
 [("a", "Listedeki eserlerin ortak konusunu yazınız.", 4, "Askerlik (askerî eğitim, ordunun yetiştirilmesi, subaylık)."),
  ("b", "Mustafa Kemal'in yabancı bir dilden askerî eser çevirmesinin, onun hangi yönünü gösterdiğini açıklayınız.", 6, "Yabancı dil bilmesi, askerlikteki yenilikleri takip etmesi, orduyu çağdaş yöntemlerle yetiştirme isteği, araştırmacı ve öğrenmeye açık olması doğrultusundaki yanıtlar doğru kabul edilir."),
  ("c", "Genç bir subayın eser yazmasının, kendi fikirlerinin gelişmesine katkısını yazınız.", 5, "Düşüncelerini düzenleyip yazıya dökmesi, okuduklarını ve deneyimlerini sentezlemesi, fikirlerini başkalarıyla paylaşması doğrultusundaki yanıtlar doğru kabul edilir.")],
 "Mustafa Kemal gençliğinde askerlik alanında eser yazmış ve çeviri yapmıştır.", "a) Askerlik b) Yeniliği takip, yabancı dil c) Düşüncelerini geliştirme",
 gorsel="gorseller/2.svg", cizim=cz("numaralı liste", "Dört eser adı.")))

# 3 grafik meclis süreleri · orta
fig, ax = plt.subplots(figsize=(5.4, 3.0), dpi=300)
mm = ["I. Meşrutiyet meclisi\n(1877'de açıldı)", "II. Meşrutiyet meclisi\n(1908'de açıldı)"]; vv = [1, 11]
bb = ax.barh(mm, vv, color=["#c0504d", "#4f6fa5"], height=0.5)
for b_, v in zip(bb, vv): ax.text(v + 0.2, b_.get_y() + b_.get_height() / 2, f"yaklaşık {v} yıl", va="center", fontsize=13)
ax.set_xlim(0, 14); ax.set_xticks([]); ax.tick_params(axis="y", labelsize=12); [ax.spines[k].set_visible(False) for k in ("top", "right", "bottom")]
ax.set_title("Osmanlı meclislerinin çalıştığı süre", fontsize=13)
fig.savefig(g / "3.png", bbox_inches="tight"); plt.close(fig)
Y.append(M(3, "orta", "grafik",
 "Yukarıdaki grafikte Osmanlı Devleti'nde iki meşrutiyet döneminde açılan meclislerin çalıştığı yaklaşık süreler gösterilmiştir.\n\nGrafiğe ve bilgilerinize göre aşağıdaki soruları yanıtlayınız.",
 [("a", "I. Meşrutiyet meclisinin çok kısa süre çalışmasının nedenini yazınız.", 5, "II. Abdülhamit'in 1877-1878 Osmanlı-Rus Savaşı'nı gerekçe göstererek meclisi kapatması."),
  ("b", "Mustafa Kemal'in gençlik yıllarında hangi meclisin çalışmasını yakından izleme fırsatı bulduğunu ve bunun nedenini yazınız.", 5, "II. Meşrutiyet meclisi (2 puan); I. Meşrutiyet meclisi o doğmadan kapatılmış, II. Meşrutiyet meclisi ise onun genç subaylık yıllarında açılmıştı (3 puan)."),
  ("c", "Osmanlı meclislerinin padişahın iradesine bağlı kalmasının, Mustafa Kemal'in ileride kurduğu meclis anlayışına etkisini yorumlayınız.", 8, "Meclisin padişah tarafından kapatılabildiğini görmesi, egemenliğin kayıtsız şartsız millete ait olduğu ve hiçbir gücün kapatamayacağı bir meclis (TBMM) anlayışını benimsemesi doğrultusundaki yanıtlar doğru kabul edilir.")],
 "Osmanlı meclislerinin zayıflığı Mustafa Kemal'in millî egemenliğe dayalı meclis anlayışını beslemiştir.", "a) Padişah kapattı b) II. Meşrutiyet meclisi c) Millete dayalı güçlü meclis",
 gorsel="gorseller/3.png", cizim=cz("yatay çubuk grafik", "İki meclis, yaklaşık süreler.", "matplotlib")))

# 4 kartlar okuma alışkanlığı · kolay
b, hh = G.kartlar([("Defne", "Mustafa Kemal gençliğinde yalnızca askerlikle ilgili kitaplar okurdu.", 3),
                   ("Can", "Edebiyat, tarih ve felsefe kitaplarını da büyük bir ilgiyle okurdu.", 0),
                   ("Zeynep", "Okuduğu birçok kitabın kenarına kendi notlarını alırdı.", 1)])
G.save(g / "4.svg", b, hh)
Y.append(M(4, "kolay", "şema",
 "Öğrenciler, Mustafa Kemal'in okuma alışkanlığıyla ilgili yukarıdaki bilgileri paylaşmıştır.\n\nKartlara ve bilgilerinize göre aşağıdaki soruları yanıtlayınız.",
 [("a", "Hangi öğrencinin paylaştığı bilginin yanlış olduğunu yazınız ve gerekçesini açıklayınız.", 5, "Defne (2 puan); Mustafa Kemal'in edebiyat, tarih, felsefe ve siyaset gibi farklı alanlarda da okuduğu (3 puan)."),
  ("b", "Okunan kitaplara not almanın okuyucuya sağlayabileceği bir yararı yazınız.", 4, "Okunanı daha iyi anlama ve akılda tutma, eleştirel düşünme, kendi fikirlerini geliştirme gibi yanıtlardan biri."),
  ("c", "Farklı alanlarda okuma yapmanın Mustafa Kemal'in bir lider olarak gelişimine katkısını açıklayınız.", 6, "Olaylara çok yönlü bakabilmesi, siyaset, toplum ve kültür konularında bilgi sahibi olması, ileride yaptığı inkılapları planlayabilmesi doğrultusundaki yanıtlar doğru kabul edilir.")],
 "Mustafa Kemal farklı alanlarda okuyan, okuduklarını sorgulayan bir kişiliğe sahipti.", "a) Defne; farklı alanlarda okudu b) Daha iyi anlama c) Çok yönlü bakış",
 gorsel="gorseller/4.svg", cizim=cz("öğrenci kartları", "Üç öğrenci balonu.")))

# 5 venn Trablusgarp-Balkan · zor
b, hh = G.venn("Trablusgarp Savaşı", "Balkan Savaşları", ["1911-1912", "İtalya'ya karşı", "Kuzey Afrika"], ["?"], ["1912-1913", "Balkan", "devletlerine karşı"])
G.save(g / "5.svg", b, hh)
Y.append(M(5, "zor", "şema",
 "Yukarıdaki şemada Osmanlı Devleti'nin 20. yüzyılın başında yaptığı iki savaş karşılaştırılmış, ortak alan “?” ile boş bırakılmıştır.\n\nŞemaya ve bilgilerinize göre aşağıdaki soruları yanıtlayınız.",
 [("a", "“?” ile gösterilen ortak alana yazılabilecek bir özellik yazınız.", 4, "Osmanlı Devleti'nin toprak kaybetmesi, yenilmesi, Mustafa Kemal'in iki savaşta da görev alması gibi yanıtlardan biri."),
  ("b", "Trablusgarp Savaşı'nda Osmanlı Devleti'nin bölgeye asker göndermekte zorlanmasının nedenini açıklayınız.", 6, "Deniz yolunun İtalya donanmasının, kara yolunun ise İngiltere'nin denetimindeki Mısır'ın kontrolünde olması; Osmanlı donanmasının zayıf olması doğrultusundaki yanıtlar doğru kabul edilir."),
  ("c", "Bu iki savaşın art arda yaşanmasının Mustafa Kemal'in Osmanlı'nın geleceğine ilişkin düşüncelerine olası etkisini yorumlayınız.", 8, "Devletin hızla toprak kaybettiğini görmesi, Osmanlı'nın mevcut yapısıyla korunamayacağı ve yeni, millî bir devletin gerekli olduğu düşüncesinin güçlenmesi doğrultusundaki yanıtlar doğru kabul edilir.")],
 "Art arda yenilgiler Mustafa Kemal'in millî devlet düşüncesini güçlendirmiştir.", "a) Toprak kaybı b) Deniz ve kara yolu düşman denetiminde c) Millî devlet düşüncesi",
 gorsel="gorseller/5.svg", cizim=cz("Venn şeması", "İki savaş, ortak alan '?'.")))

# 6 zaman Edirne · orta
b, hh = G.zaman([("Ekim 1912", "I. Balkan Savaşı başladı."), ("Mart 1913", "Edirne, Bulgarların eline geçti."), ("Temmuz 1913", "?"), ("Ekim 1913", "Mustafa Kemal, Sofya'ya askerî ataşe olarak atandı.")], "Balkan Savaşları ve sonrası", yil_w=110)
G.save(g / "6.svg", b, hh)
Y.append(M(6, "orta", "şema",
 "Yukarıdaki zaman şeridinde Balkan Savaşları ve sonrasıyla ilgili bazı gelişmeler verilmiş, bir gelişme “?” ile boş bırakılmıştır.\n\nZaman şeridine ve bilgilerinize göre aşağıdaki soruları yanıtlayınız.",
 [("a", "“?” ile gösterilen gelişmeyi yazınız.", 4, "II. Balkan Savaşı sırasında Edirne'nin Osmanlı Devleti tarafından geri alınması."),
  ("b", "Edirne'nin geri alınmasının Osmanlı toplumunda büyük sevinç yaratmasının nedenini açıklayınız.", 6, "Edirne'nin Osmanlı'nın eski başkentlerinden biri olması, Rumeli'nin kapısı ve İstanbul'un savunması için önemli olması, art arda gelen yenilgilerden sonra moral kaynağı olması doğrultusundaki yanıtlar doğru kabul edilir."),
  ("c", "Savaştan hemen sonra Mustafa Kemal'in Sofya'ya askerî ataşe olarak atanmasının, onun fikir hayatı açısından önemini yazınız.", 6, "Yakın zamanda savaşılan bir devleti yakından tanıma, onun yönetimini, ordusunu ve toplumunu gözlemleme fırsatı bulması doğrultusundaki yanıtlar doğru kabul edilir.")],
 "Edirne'nin geri alınması moral kaynağı olmuş; Sofya görevi Mustafa Kemal'e yeni gözlemler kazandırmıştır.", "a) Edirne geri alındı b) Eski başkent, moral c) Bulgaristan'ı yakından tanıma",
 gorsel="gorseller/6.svg", cizim=cz("zaman şeridi", "Ekim 1912, Mart 1913, Temmuz 1913 '?', Ekim 1913.")))

# 7 akış Trablusgarp'tan dönüş · orta
b, hh = G.akis(["1911: İtalya Trablusgarp'a saldırdı.", "Mustafa Kemal gönüllü olarak Trablusgarp'a gitti, Derne'de savaştı.", "?", "Mustafa Kemal Trablusgarp'tan ayrılarak İstanbul'a döndü."])
G.save(g / "7.svg", b, hh)
Y.append(M(7, "orta", "şema",
 "Yukarıdaki akış şemasında Mustafa Kemal'in Trablusgarp'taki görevine ilişkin bir süreç gösterilmiş, bir adım “?” ile boş bırakılmıştır.\n\nŞemaya ve bilgilerinize göre aşağıdaki soruları yanıtlayınız.",
 [("a", "“?” ile gösterilen kutuya yazılabilecek gelişmeyi yazınız.", 5, "Balkan Savaşı'nın başlaması (1912) ya da Osmanlı'nın İtalya ile Uşi Antlaşması'nı imzalaması gibi yanıtlardan biri."),
  ("b", "Mustafa Kemal'in Derne'de yerel halkla birlikte savaşmasının ona kazandırdığı bir deneyimi yazınız.", 6, "Düzenli ordu yetersizken halkı örgütleyerek direniş kurmayı, farklı topluluklarla birlikte çalışmayı ya da zor koşullarda komuta etmeyi öğrenmesi doğrultusundaki yanıtlar doğru kabul edilir."),
  ("c", "Bir askerin, gönüllü olarak savaştığı bir yeri bırakmak zorunda kalmasının onun duygu ve düşüncelerine olası etkisini yorumlayınız.", 6, "Üzüntü ve hayal kırıklığı yaşaması; devletin içinde bulunduğu zor durumu daha iyi kavraması; vatanın geri kalanını koruma kararlılığının artması doğrultusundaki yanıtlar doğru kabul edilir.")],
 "Balkan Savaşı'nın başlaması Trablusgarp'ın bırakılmasına yol açmıştır.", "a) Balkan Savaşı / Uşi b) Halkı örgütleme deneyimi c) Üzüntü, kararlılık",
 gorsel="gorseller/7.svg", cizim=cz("akış şeması", "Dört kutu, biri '?'.")))

# 8 kavram Balkan etkileri · zor
b, hh = G.kavram("Balkan Savaşları'nın Mustafa Kemal'e etkileri", ["Doğduğu şehri kaybetti.", "Ordunun siyasete bölünmesinin zararını gördü.", "Göç eden insanların acılarına tanık oldu.", "?"])
G.save(g / "8.svg", b, hh)
Y.append(M(8, "zor", "şema",
 "Yukarıdaki kavram haritasında Balkan Savaşları'nın Mustafa Kemal üzerindeki bazı etkileri verilmiş, bir dal “?” ile boş bırakılmıştır.\n\nKavram haritasına ve bilgilerinize göre aşağıdaki soruları yanıtlayınız.",
 [("a", "“?” ile gösterilen dala yazılabilecek bir etki yazınız.", 4, "Millî devlet ve millî kimlik düşüncesinin güçlenmesi, Osmanlıcılığın geçersizliğini görmesi, Anadolu'nun son yurt olduğu bilinci gibi yanıtlardan biri."),
  ("b", "“Ordunun siyasete bölünmesinin zararını gördü.” dalını savaştaki bir durumla açıklayınız.", 6, "Subayların farklı siyasi gruplara ayrılmasıyla ordunun disiplininin ve birliğinin bozulması, bunun yenilgide etkili olması doğrultusundaki yanıtlar doğru kabul edilir."),
  ("c", "Kavram haritasındaki etkilerden birini Mustafa Kemal'in Kurtuluş Savaşı ya da Cumhuriyet döneminde aldığı bir kararla ilişkilendiriniz.", 8, "Örneğin: ordunun siyasetten ayrılması kararı; millî sınırlar içinde bağımsız bir Türk devleti kurma (Misak-ı Millî) anlayışı; millî birlik ve beraberliğe önem vermesi gibi anlamlı bir ilişki.")],
 "Balkan Savaşları Mustafa Kemal'in millî devlet ve ordu-siyaset anlayışını derinleştirmiştir.", "a) Millî devlet düşüncesi b) Ordunun bölünmesi c) Ordu-siyaset ayrımı, Misak-ı Millî",
 gorsel="gorseller/8.svg", cizim=cz("kavram haritası", "Merkez bilgi, üç dal dolu bir dal '?'.")))

# 9 numarali Tevfik Fikret · kolay
b, hh = G.numarali("Emre'nin notları: Tevfik Fikret", ["Haluk'un Defteri'nde gençlere bilimi ve çalışmayı öğütledi.", "Sis şiirinde baskıcı yönetimi eleştirdi.",
                   "Bir dönem Galatasaray Lisesi'nde müdürlük yaptı.", "Batı'nın bilimini ve tekniğini tamamen reddetti."])
G.save(g / "9.svg", b, hh)
Y.append(M(9, "kolay", "şema",
 "Emre, Mustafa Kemal'in fikir hayatını etkileyen şair Tevfik Fikret hakkında yukarıdaki notları almıştır.\n\nNotlara ve bilgilerinize göre aşağıdaki soruları yanıtlayınız.",
 [("a", "Emre'nin notlarındaki yanlış bilgiyi bulunuz ve doğru biçimde yeniden yazınız.", 5, "4. not yanlıştır (1 puan). Tevfik Fikret akla, bilime ve çağdaş eğitime önem vermiş, Batı'nın bilim ve tekniğinden yararlanılmasını savunmuştur (4 puan)."),
  ("b", "Tevfik Fikret'in eğitimci yönünü gösteren iki bilgiyi notlardan bulunuz.", 4, "1. not (gençlere bilimi öğütlemesi) ve 3. not (Galatasaray Lisesi'nde müdürlük yapması)."),
  ("c", "Tevfik Fikret'in düşüncelerinin Mustafa Kemal'in eğitim alanındaki bir uygulamasına yansımasını yazınız.", 6, "Eğitimde birlik (Tevhid-i Tedrisat), çağdaş ve bilimsel eğitim, Harf İnkılabı ve Millet Mektepleri ya da “Hayatta en hakiki mürşit ilimdir.” sözü gibi uygun bir yansıma.")],
 "Tevfik Fikret akıl, bilim ve eğitim düşüncesiyle Mustafa Kemal'i etkilemiştir.", "a) 4. not; bilimi savundu b) 1 ve 3 c) Bilimsel, çağdaş eğitim",
 gorsel="gorseller/9.svg", cizim=cz("numaralı not kartı", "Dört not.")))

# 10 tarih öğretmeni · kolay
Y.append(M(10, "kolay", "metin",
 "Mustafa Kemal, Manastır Askerî İdadisinde okurken tarih öğretmeni Mehmet Tevfik Bey'in derslerinden çok etkilendi. Öğretmeninin anlattıklarıyla tarihe ve özellikle Türk tarihine ilgi duymaya başladı. İleriki yıllarda da tarih kitapları okumayı sürdürdü.\n\nMetne göre aşağıdaki soruları yanıtlayınız.",
 [("a", "Mustafa Kemal'in tarih öğretmeninin etkisiyle ilgi duymaya başladığı alanı yazınız.", 4, "Tarih, özellikle Türk tarihi."),
  ("b", "Bir öğretmenin öğrencisinin fikir hayatı üzerindeki etkisini metinden hareketle açıklayınız.", 5, "Öğretmenin bir derse ilgi uyandırarak öğrencinin ömür boyu sürecek ilgi alanlarını ve düşüncelerini şekillendirebileceği doğrultusundaki yanıtlar doğru kabul edilir."),
  ("c", "Mustafa Kemal'in tarihe olan ilgisinin Cumhuriyet döneminde kurulan bir kuruma yansımasını yazınız.", 5, "Türk Tarih Kurumu'nun kurulması.")],
 "Öğretmenler Mustafa Kemal'in fikir hayatında iz bırakmıştır.", "a) Türk tarihi b) Öğretmenin ilgi uyandırması c) Türk Tarih Kurumu"))

# 11 Arnavut isyanları · orta
Y.append(M(11, "orta", "metin",
 "1910-1912 yıllarında Osmanlı Devleti'ne bağlı Arnavutlar arasında isyanlar çıktı. Arnavutların büyük bölümü Müslüman olmasına rağmen milliyetçi düşüncelerin etkisiyle ayrı bir devlet kurmak istediler. Arnavutluk, 1912'de bağımsızlığını ilan etti.\n\nMetne göre aşağıdaki soruları yanıtlayınız.",
 [("a", "Arnavut isyanlarında etkili olan fikir akımını yazınız.", 4, "Milliyetçilik."),
  ("b", "Müslüman bir topluluğun Osmanlı'dan ayrılmasının hangi fikir akımının etkisini zayıflattığını gerekçesiyle açıklayınız.", 6, "İslamcılık (3 puan); din birliğinin farklı milletleri bir arada tutmaya yetmediğini göstermesi (3 puan)."),
  ("c", "Bu gelişmenin Mustafa Kemal'in yeni devletin temelini oluştururken neyi esas almasına katkı sağladığını yorumlayınız.", 7, "Din birliği yerine millî kimliği ve millî birliği (Türk milletini) temel alması, millî devlet anlayışını benimsemesi doğrultusundaki yanıtlar doğru kabul edilir.")],
 "Arnavut isyanları din birliğinin yetmediğini göstermiş, millî devlet fikrini güçlendirmiştir.", "a) Milliyetçilik b) İslamcılık zayıfladı c) Millî kimlik esas alındı"))

# 12 Babıali Baskını · zor
Y.append(M(12, "zor", "metin",
 "Ocak 1913'te I. Balkan Savaşı sürerken hükümetin Edirne'yi Bulgarlara bırakacağı söylentisi yayıldı. Bunun üzerine İttihat ve Terakki Cemiyeti'ne bağlı bazı subaylar, hükümetin bulunduğu Babıali'yi basarak hükümeti istifaya zorladı. Bu olay Babıali Baskını olarak bilinir.\n\nMetne göre aşağıdaki soruları yanıtlayınız.",
 [("a", "Babıali Baskını'nın gerekçesini metinden hareketle yazınız.", 4, "Hükümetin Edirne'yi Bulgarlara bırakacağı söylentisi (Edirne'nin verilmesine karşı çıkılması)."),
  ("b", "Bu olayın ordu ile siyaset ilişkisi açısından ne gösterdiğini açıklayınız.", 6, "Subayların silah zoruyla hükümeti değiştirerek siyasete doğrudan müdahale ettiğini, ordunun siyasete iyice karıştığını gösterdiği doğrultusundaki yanıtlar doğru kabul edilir."),
  ("c", "Mustafa Kemal'in ordu ile siyaset konusundaki görüşünü dikkate alarak bu olayı değerlendiriniz.", 9, "Mustafa Kemal'in ordunun siyasetten uzak durması gerektiğini savunduğu (3 puan); bu tür müdahalelerin ordunun birliğini ve disiplinini bozduğu, savaş sürerken devleti daha da zayıflattığı yönünde gerekçeli bir değerlendirme (6 puan).")],
 "Babıali Baskını ordunun siyasete karışmasının örneğidir; Mustafa Kemal buna karşıydı.", "a) Edirne'nin verileceği söylentisi b) Ordu siyasete müdahale etti c) Ordu siyasetten ayrılmalı"))

# 13 Gökalp ve laiklik · zor
Y.append(M(13, "zor", "metin",
 "Ziya Gökalp, Türk milletinin yükselmesi için “Türkleşmek, İslamlaşmak, Muasırlaşmak” düşüncesini savundu. Ona göre Türkler kendi millî kültürlerini korumalı, dinî değerlerine bağlı kalmalı ve Batı'nın bilim ve tekniğini alarak çağdaşlaşmalıydı. Mustafa Kemal, Gökalp'in bazı düşüncelerinden etkilenmiş ancak devlet yönetiminde farklı bir yol izlemiştir.\n\nMetne göre aşağıdaki soruları yanıtlayınız.",
 [("a", "“Muasırlaşmak” kavramının anlamını yazınız.", 3, "Çağdaşlaşmak (Batı'nın bilim ve tekniğini alarak çağın gereklerine uymak)."),
  ("b", "Mustafa Kemal'in Ziya Gökalp'in düşüncelerinden benimsediği iki unsuru, Cumhuriyet dönemindeki birer uygulamayla açıklayınız.", 8, "Türkleşmek: millî kültüre, Türk dili ve tarihine önem (TTK, TDK) (4 puan). Muasırlaşmak: çağdaşlaşma inkılapları, eğitim ve hukuk alanındaki yenilikler (4 puan)."),
  ("c", "Mustafa Kemal'in devlet yönetiminde Gökalp'ten farklı bir yol izlemesini laiklik ilkesiyle ilişkilendirerek açıklayınız.", 8, "Mustafa Kemal'in din işlerini devlet işlerinden ayırması, devleti dinî kurallara göre değil akıl ve bilime göre yönetmesi; bu nedenle “İslamlaşmak” düşüncesini devlet yönetiminin temeli yapmaması doğrultusundaki yanıtlar doğru kabul edilir.")],
 "Mustafa Kemal Gökalp'in millî kültür ve çağdaşlaşma fikirlerini benimsemiş, yönetimde laikliği esas almıştır.", "a) Çağdaşlaşmak b) TTK-TDK; çağdaşlaşma inkılapları c) Laiklik"))

oyss_yaz(KL, *KZ, "C", Y)
