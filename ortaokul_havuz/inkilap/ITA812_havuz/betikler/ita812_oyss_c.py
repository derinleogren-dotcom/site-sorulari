import sys, os; sys.path.insert(0, "/home/claude/fw/standart/araclar"); sys.path.insert(0, "/mnt/project-files/gorseller/inkilap/8")
from oyss import *
import gkit as G
import matplotlib; matplotlib.use("Agg"); import matplotlib.pyplot as plt
KL = "8_ITA812_Yazili_C"; g = KOK / KL / "gorseller"; g.mkdir(parents=True, exist_ok=True)
Y = []
KZ = ("İTA.8.1.2", "Mustafa Kemal'in Çocukluk ve Öğrenim Hayatı")

# 1 kartlar olgu-yorum · orta
b, hh = G.kartlar([("Elif", "Mustafa Kemal 1881'de Selanik'te doğdu.", 1),
                   ("Can", "Mustafa Kemal, döneminin en zeki Osmanlı öğrencisiydi.", 0),
                   ("Defne", "Askerî Rüştiyede bir öğretmeni ona “Kemal” adını verdi.", 3)])
G.save(g / "1.svg", b, hh)
Y.append(M(1, "orta", "şema",
 "Öğrenciler, Mustafa Kemal'in çocukluk ve öğrenim hayatıyla ilgili yukarıdaki ifadeleri paylaşmıştır.\n\nKartlara ve bilgilerinize göre aşağıdaki soruları yanıtlayınız.",
 [("a", "Kartlardaki ifadelerden hangisinin kişisel görüş (yorum), hangilerinin kanıtlanabilir bilgi (olgu) olduğunu yazınız.", 5, "Can'ın ifadesi yorumdur (3 puan); Elif'in ve Defne'nin ifadeleri olgudur (2 puan)."),
  ("b", "Olgu ile yorum arasındaki farkı kartlardan bir örnekle açıklayınız.", 5, "Olgunun belge ve kaynaklarla kanıtlanabildiği, yorumun ise kişiden kişiye değişen bir değerlendirme olduğu; örneğin doğum yılının belgelerle kanıtlanabildiği, “en zeki” ifadesinin ölçülemediği doğrultusundaki yanıtlar doğru kabul edilir."),
  ("c", "Can, görüşünü desteklemek için hangi tür kanıtlardan yararlanabilir? Bir örnek veriniz.", 6, "Okul kayıtları ve notları, öğretmenlerinin ya da arkadaşlarının hatıraları, matematikteki başarısı nedeniyle Kemal adını alması gibi bir kanıt örneği doğru kabul edilir.")],
 "Tarihte olgu ile yorum ayırt edilmeli, yorumlar kanıta dayandırılmalıdır.", "a) Can yorum; Elif, Defne olgu b) Kanıtlanabilirlik c) Okul kayıtları, hatıralar",
 gorsel="gorseller/1.svg", cizim=cz("öğrenci kartları", "Üç öğrenci balonu.")))

# 2 zaman şeridi · kolay
b, hh = G.zaman([("1881", "Mustafa Kemal Selanik'te doğdu."), ("1881", "Düyun-ı Umumiye İdaresi kuruldu."), ("1897", "Osmanlı-Yunan Savaşı yapıldı."),
                 ("1908", "II. Meşrutiyet ilan edildi.")], "Mustafa Kemal'in gençliği ve dönemin olayları")
G.save(g / "2.svg", b, hh)
Y.append(M(2, "kolay", "şema",
 "Yukarıdaki zaman şeridinde Mustafa Kemal'in doğumu ile Osmanlı Devleti'nde aynı dönemde yaşanan bazı olaylar verilmiştir.\n\nZaman şeridine ve bilgilerinize göre aşağıdaki soruları yanıtlayınız.",
 [("a", "Osmanlı-Yunan Savaşı yapıldığında Mustafa Kemal'in kaç yaşında olduğunu hesaplayınız ve o sırada hangi okulda okuduğunu yazınız.", 5, "16 yaşında (2 puan); Manastır Askerî İdadisi (3 puan)."),
  ("b", "Mustafa Kemal'in doğduğu yıl kurulan Düyun-ı Umumiye İdaresi'nden hareketle o dönemde Osmanlı ekonomisinin durumu hakkında bir çıkarımda bulununuz.", 5, "Osmanlı'nın borçlarını ödeyemeyecek kadar zayıf bir ekonomiye sahip olduğu, ekonomik bağımsızlığının zedelendiği doğrultusundaki yanıtlar doğru kabul edilir."),
  ("c", "Mustafa Kemal'in, devletin bu tür sorunlar yaşadığı bir dönemde büyümesinin onun düşüncelerine olası etkisini yazınız.", 5, "Devletin sorunlarını erken yaşta fark etmesi, ülkeyi kurtarma ve güçlendirme düşüncesinin gelişmesi doğrultusundaki yanıtlar doğru kabul edilir.")],
 "Mustafa Kemal Osmanlı'nın sorunlarla boğuştuğu bir dönemde büyümüştür.", "a) 16, Manastır Askerî İdadisi b) Ekonomi zayıf c) Kurtuluş düşüncesi",
 gorsel="gorseller/2.svg", cizim=cz("zaman şeridi", "1881, 1881, 1897, 1908.")))

# 3 anket grafik · orta
fig, ax = plt.subplots(figsize=(6.4, 3.5), dpi=280)
et = ["Aile", "Okul ve\nöğretmenler", "Yaşadığı\nşehir", "Okuduğu\nkitaplar"]; vv = [9, 7, 5, 3]
bb = ax.bar(et, vv, color="#5b7db1", width=0.6)
for b_, v in zip(bb, vv): ax.text(b_.get_x() + b_.get_width() / 2, v + 0.2, str(v), ha="center", fontsize=12)
ax.set_ylabel("Öğrenci sayısı", fontsize=10); ax.set_ylim(0, 11); ax.tick_params(axis="x", labelsize=11); [ax.spines[k].set_visible(False) for k in ("top", "right")]
ax.set_title("“Mustafa Kemal'in kişiliğini en çok ne etkiledi?” anketi", fontsize=12)
fig.savefig(g / "3.png", bbox_inches="tight"); plt.close(fig)
Y.append(M(3, "orta", "grafik",
 "Bir sınıfta yapılan anketin sonuçları yukarıdaki grafikte gösterilmiştir. Her öğrenci yalnızca bir seçeneği işaretlemiştir.\n\nGrafiğe ve bilgilerinize göre aşağıdaki soruları yanıtlayınız.",
 [("a", "Ankete katılan öğrenci sayısını ve en çok oy alan seçeneği yazınız.", 4, "24 öğrenci (2 puan); Aile (2 puan)."),
  ("b", "En az oy alan seçeneğin de Mustafa Kemal'in kişiliğinde önemli olduğunu gösteren bir örnek yazınız.", 6, "Namık Kemal'in vatan ve hürriyet şiirlerini, Tevfik Fikret'in eserlerini ya da Fransız düşünürlerin kitaplarını okuması ve bunlardan etkilenmesi gibi bir örnek doğru kabul edilir."),
  ("c", "Anketin her öğrenciden yalnızca bir seçenek istemesini, kişiliğin oluşumu açısından değerlendiriniz.", 7, "Kişiliğin tek bir etkenle değil, aile, okul, çevre ve okumalar gibi birçok etkenin birlikte etkisiyle oluştuğu; bu nedenle tek seçenekli anketin eksik kalacağı doğrultusundaki yanıtlar doğru kabul edilir.")],
 "Kişilik birden çok etkenin birlikte etkisiyle oluşur.", "a) 24, Aile b) Namık Kemal okumaları c) Kişilik çok etkenli",
 gorsel="gorseller/3.png", cizim=cz("sütun grafik", "Dört etken, öğrenci sayıları.", "matplotlib")))

# 4 eşleştir kişiler · kolay
b, hh = G.eslestir([("I", "Ali Rıza Efendi"), ("II", "Zübeyde Hanım"), ("III", "Mustafa Bey"), ("IV", "Ömer Naci")],
                   [("1", "Askerî Rüştiyedeki matematik öğretmeni"), ("2", "Manastır'daki şiir ve hitabet arkadaşı"),
                    ("3", "Oğlunun modern bir okulda okumasını isteyen babası"), ("4", "Oğlunun askerî okula gitmesini başta istemeyen annesi")], "Kişi", "Hayatındaki yeri")
G.save(g / "4.svg", b, hh)
Y.append(M(4, "kolay", "şema",
 "Yukarıdaki şemada Mustafa Kemal'in çocukluk ve öğrenim hayatında etkili olan bazı kişiler ile bu kişilerin onun hayatındaki yeri karışık olarak verilmiştir.\n\nŞemaya ve bilgilerinize göre aşağıdaki soruları yanıtlayınız.",
 [("a", "I, II, III ve IV numaralı kişileri doğru açıklamalarla eşleştiriniz.", 8, "I-3, II-4, III-1, IV-2 (her doğru eşleştirme 2 puan)."),
  ("b", "I numaralı kişinin ölümünden sonra ailenin bir süre yaşadığı yeri yazınız.", 4, "Rapla'daki çiftlik (Zübeyde Hanım'ın kardeşi Hüseyin Ağa'nın çiftliği); dayısının çiftliği yanıtı da kabul edilir."),
  ("c", "II numaralı kişinin oğlunun askerî okula gitmesini başta istememesinin olası bir nedenini yazınız.", 3, "Askerliğin tehlikeli bir meslek olması, savaşa gidebileceği kaygısı, babasız kalan oğlundan ayrılmak istememesi ya da onun farklı bir eğitim almasını istemesi gibi yanıtlardan biri.")],
 "Aile, öğretmen ve arkadaşlar Mustafa Kemal'in kişiliğinde iz bırakmıştır.", "a) I-3, II-4, III-1, IV-2 b) Rapla çiftliği c) Askerliğin tehlikesi, ayrılık kaygısı",
 gorsel="gorseller/4.svg", cizim=cz("eşleştirme şeması", "Dört kişi, dört açıklama karışık.")))

# 5 venn rüştiyeler · orta
b, hh = G.venn("Mülkiye Rüştiyesi", "Askerî Rüştiye", ["Sivil memur", "yetiştirir"], ["?"], ["Subay adayı", "yetiştirir"])
G.save(g / "5.svg", b, hh)
Y.append(M(5, "orta", "şema",
 "Yukarıdaki şemada Mustafa Kemal'in Selanik'te okuduğu iki okul karşılaştırılmış, ortak alan “?” ile boş bırakılmıştır.\n\nŞemaya ve bilgilerinize göre aşağıdaki soruları yanıtlayınız.",
 [("a", "“?” ile gösterilen ortak alana yazılabilecek bir özellik yazınız.", 4, "İkisinin de rüştiye (bugünkü ortaokul düzeyinde) okul olması; ikisinin de Selanik'te bulunması; Batı tarzı derslerin okutulması gibi yanıtlardan biri."),
  ("b", "Mustafa Kemal'in bu okullardan birinden ayrılıp diğerine geçmesinin, onun gelecekteki mesleğini nasıl belirlediğini açıklayınız.", 6, "Askerî Rüştiyeye geçmesiyle askerî öğrenim yoluna girdiği, bu yolun onu idadi, Harbiye ve Harp Akademisi ile subaylığa götürdüğü doğrultusundaki yanıtlar doğru kabul edilir."),
  ("c", "Okul seçiminin bir öğrencinin geleceğine etkisini, Mustafa Kemal örneğinden ve günümüzden birer örnekle değerlendiriniz.", 7, "Mustafa Kemal örneği (askerî okul tercihinin onu asker ve komutan yapması) (3 puan); günümüzden uygun bir örnek, ör. meslek lisesi, fen lisesi tercihinin meslek seçimine etkisi (4 puan).")],
 "Okul tercihi Mustafa Kemal'in askerlik mesleğine yönelmesini belirlemiştir.", "a) Rüştiye düzeyi, Selanik b) Askerî yola girdi c) Okul tercihi geleceği belirler",
 gorsel="gorseller/5.svg", cizim=cz("Venn şeması", "İki okul, ortak alan '?'.")))

# 6 pasta şehirler · zor
fig, ax = plt.subplots(figsize=(5.2, 3.6), dpi=280)
ax.pie([15, 3, 6], labels=["Selanik ve çevresi\n(15 yıl)", "Manastır\n(3 yıl)", "İstanbul\n(6 yıl)"], colors=["#4f6fa5", "#d08b3e", "#8aa86a"],
       startangle=90, textprops=dict(fontsize=11), wedgeprops=dict(edgecolor="white", linewidth=2))
ax.set_title("Mustafa Kemal'in 1881-1905 yıllarını geçirdiği yerler (yaklaşık)", fontsize=11)
fig.savefig(g / "6.png", bbox_inches="tight"); plt.close(fig)
Y.append(M(6, "zor", "grafik",
 "Yukarıdaki grafikte Mustafa Kemal'in doğumundan Harp Akademisini bitirdiği 1905 yılına kadar yaşadığı yerler ve bu yerlerde geçirdiği yaklaşık süreler gösterilmiştir.\n\nGrafiğe ve bilgilerinize göre aşağıdaki soruları yanıtlayınız.",
 [("a", "Manastır'da geçirdiği sürenin toplam süre içindeki yüzdesini işlemiyle birlikte hesaplayınız.", 5, "Toplam 15 + 3 + 6 = 24 yıl; 3 / 24 = %12,5 (işlem 3 puan, sonuç 2 puan)."),
  ("b", "İstanbul'da geçirdiği yıllarda okuduğu iki okulu yazınız.", 4, "Harbiye (Harp Okulu) ve Harp Akademisi (her biri 2 puan)."),
  ("c", "Grafikte en kısa süre Manastır'da geçmesine rağmen bu şehrin Mustafa Kemal'in kişiliğinde önemli bir yeri olduğunu gerekçeleriyle açıklayınız.", 8, "Manastır'da edebiyata, şiire ve hitabete ilgi duyması, tarih ve Fransızca çalışması, Balkanlardaki milliyetçi karışıklıkları yakından görüp vatanseverlik duygusunun güçlenmesi gibi gerekçelerden ikisi (her biri 4 puan).")],
 "Bir yerin kişiliğe etkisi orada geçirilen süreyle değil yaşanan deneyimlerle ölçülür.", "a) 3/24 = %12,5 b) Harbiye, Harp Akademisi c) Edebiyat, tarih, vatanseverlik",
 gorsel="gorseller/6.png", cizim=cz("daire grafik", "Üç yer, yaklaşık yıllar.", "matplotlib")))

# 7 olay kartları sıralama · kolay
b, hh = G.olay_kartlari(["Harbiye'ye girdi.", "Şemsi Efendi Okuluna başladı.", "Askerî Rüştiyeye girdi.", "Manastır Askerî İdadisine girdi.", "Harp Akademisini bitirdi."])
G.save(g / "7.svg", b, hh)
Y.append(M(7, "kolay", "şema",
 "Yukarıdaki kartlarda Mustafa Kemal'in öğrenim hayatıyla ilgili bazı gelişmeler karışık olarak verilmiştir.\n\nKartlara ve bilgilerinize göre aşağıdaki soruları yanıtlayınız.",
 [("a", "Kartlardaki gelişmeleri oluş sırasına göre numaralarıyla yazınız.", 5, "II - III - IV - I - V."),
  ("b", "Kartlardaki gelişmelerden hangisinin sivil, hangilerinin askerî öğrenimle ilgili olduğunu yazınız.", 4, "II sivil (Şemsi Efendi Okulu) (2 puan); I, III, IV ve V askerî öğrenimle ilgilidir (2 puan)."),
  ("c", "V numaralı kartta Mustafa Kemal'in aldığı rütbeyi ve bu rütbenin ona kazandırdığı unvanı yazınız.", 5, "Yüzbaşı (2 puan); kurmay (kurmay yüzbaşı) unvanı (3 puan).")],
 "Mustafa Kemal'in öğrenimi sivil okulla başlamış, askerî okullarla sürmüştür.", "a) II-III-IV-I-V b) II sivil; diğerleri askerî c) Kurmay yüzbaşı",
 gorsel="gorseller/7.svg", cizim=cz("olay kartları", "Beş numaralı kart.")))

# 8 kavram dönemin sorunları · orta
b, hh = G.kavram("Mustafa Kemal'in gençliğinde Osmanlı", ["Balkanlarda milliyetçi ayaklanmalar", "Dış borçlar ve Düyun-ı Umumiye", "Meclisin kapalı olması ve baskıcı yönetim", "?"])
G.save(g / "8.svg", b, hh)
Y.append(M(8, "orta", "şema",
 "Yukarıdaki kavram haritasında Mustafa Kemal'in çocukluk ve gençlik yıllarında Osmanlı Devleti'nin yaşadığı bazı sorunlar verilmiş, bir dal “?” ile boş bırakılmıştır.\n\nKavram haritasına ve bilgilerinize göre aşağıdaki soruları yanıtlayınız.",
 [("a", "“?” ile gösterilen dala yazılabilecek bir sorun yazınız.", 4, "Kapitülasyonlar, toprak kayıpları, sanayinin gerilemesi, Avrupa devletlerinin iç işlere karışması gibi yanıtlardan biri."),
  ("b", "Haritadaki sorunlardan birinin Mustafa Kemal'in yaşadığı bölgede nasıl hissedildiğini açıklayınız.", 6, "Makedonya'daki çete çatışmaları, Balkan topluluklarının ayaklanmaları ya da göçler gibi milliyetçi ayaklanmaların Selanik ve Manastır çevresinde yakından yaşanması doğrultusundaki yanıtlar doğru kabul edilir."),
  ("c", "Bu sorunların, Mustafa Kemal ve arkadaşları gibi askerî öğrencileri hangi arayışa yönelttiğini yazınız.", 6, "Devleti kurtarmanın yollarını aramaya, yönetimin değişmesi ve özgürlük (meşrutiyet) için gizli çalışmalar yapmaya yöneltmesi doğrultusundaki yanıtlar doğru kabul edilir.")],
 "Osmanlı'nın sorunları Mustafa Kemal kuşağını kurtuluş arayışına yöneltmiştir.", "a) Kapitülasyonlar, toprak kaybı b) Makedonya çete çatışmaları c) Kurtuluş ve özgürlük arayışı",
 gorsel="gorseller/8.svg", cizim=cz("kavram haritası", "Merkez bilgi, üç dal dolu bir dal '?'.")))

# 9 zaman şeridi Selanik · zor
b, hh = G.zaman([("1430", "Selanik Osmanlı topraklarına katıldı."), ("1881", "Mustafa Kemal Selanik'te doğdu."),
                 ("1908", "Selanik, II. Meşrutiyet'i ilan ettiren İttihat ve Terakki Cemiyetinin önemli merkezlerinden biriydi."), ("1912", "?")], "Selanik'in tarihinden")
G.save(g / "9.svg", b, hh)
Y.append(M(9, "zor", "şema",
 "Yukarıdaki zaman şeridinde Mustafa Kemal'in doğduğu şehirle ilgili bazı gelişmeler verilmiş, 1912 yılındaki gelişme “?” ile boş bırakılmıştır.\n\nZaman şeridine ve bilgilerinize göre aşağıdaki soruları yanıtlayınız.",
 [("a", "1912 yılında Selanik'le ilgili yaşanan gelişmeyi yazınız.", 4, "Selanik'in Balkan Savaşı sırasında Osmanlı Devleti'nin elinden çıkması (Yunanistan'a geçmesi)."),
  ("b", "Selanik'in 1908'deki durumundan hareketle bu şehrin Osmanlı siyasi hayatındaki önemini açıklayınız.", 6, "Yeni fikirlerin yayıldığı, meşrutiyet hareketinin ve İttihat ve Terakki'nin güçlü olduğu bir siyasi merkez olması doğrultusundaki yanıtlar doğru kabul edilir."),
  ("c", "1912'deki bu gelişmenin Mustafa Kemal'in ailesine ve onun duygularına olası etkisini yorumlayınız.", 8, "Annesinin ve kız kardeşinin Selanik'i terk edip İstanbul'a göç etmek zorunda kalması (4 puan); doğduğu şehri kaybetmenin acısını yaşaması, vatanın daha fazla parçalanmasına izin vermeme kararlılığının artması (4 puan).")],
 "Selanik'in kaybı Mustafa Kemal için kişisel ve millî bir acıdır.", "a) Balkan Savaşı'nda kaybedildi b) Meşrutiyet ve İTC merkezi c) Ailenin göçü, vatan kaybının acısı",
 gorsel="gorseller/9.svg", cizim=cz("zaman şeridi", "1430, 1881, 1908, 1912 '?'.")))

# 10 göçmenler · kolay
Y.append(M(10, "kolay", "metin",
 "1877-1878 Osmanlı-Rus Savaşı'ndan sonra Balkanlarda topraklarını kaybeden binlerce Müslüman aile, yurtlarını bırakarak Selanik gibi Osmanlı şehirlerine sığındı. Mustafa Kemal çocukluğunda bu göçmenlerin yaşadığı zorlukları ve anlattıklarını dinleyerek büyüdü.\n\nMetne göre aşağıdaki soruları yanıtlayınız.",
 [("a", "Metne göre Müslüman ailelerin göç etmesinin nedenini yazınız.", 4, "Osmanlı-Rus Savaşı sonrasında Balkanlardaki toprakların kaybedilmesi, yurtlarında güvenliklerinin kalmaması."),
  ("b", "Göçmenlerin yeni yerleştikleri şehirlerde karşılaşabileceği iki sorunu yazınız.", 6, "Barınma, iş bulma, geçim sıkıntısı, salgın hastalıklar, yeni çevreye uyum gibi yanıtlardan herhangi ikisi (her biri 3 puan)."),
  ("c", "Göçmenlerin anlattıklarını dinleyerek büyümenin Mustafa Kemal üzerindeki olası etkisini yazınız.", 5, "Vatan kaybının acısını erken yaşta anlaması, vatanseverlik ve millî bilincinin güçlenmesi doğrultusundaki yanıtlar doğru kabul edilir.")],
 "Balkan göçleri Mustafa Kemal'in vatan bilincini erken yaşta beslemiştir.", "a) Toprak kaybı b) Barınma, geçim c) Vatanseverlik"))

# 11 askerî okul yaşamı · orta
Y.append(M(11, "orta", "metin",
 "Mustafa Kemal'in okuduğu askerî okullarda öğrenciler sabah erken kalkar, içtimada (toplanma) hazır bulunur, gün boyunca derslere ve askerî eğitimlere katılırdı. Akşamları etüt saatlerinde ders çalışılır, belirlenen saatte yatılırdı. Kıyafet, düzen ve zamana uyma konusunda kurallar çok sıkıydı.\n\nMetne göre aşağıdaki soruları yanıtlayınız.",
 [("a", "Bu okul yaşamının öğrencilere kazandırdığı iki alışkanlığı yazınız.", 6, "Disiplin, düzenli çalışma, zamanı iyi kullanma, kurallara uyma, sorumluluk gibi yanıtlardan herhangi ikisi (her biri 3 puan)."),
  ("b", "Bu alışkanlıkların bir komutan ya da devlet adamı için neden önemli olduğunu açıklayınız.", 5, "Planlı hareket etmeyi, zor koşullarda düzeni korumayı ve sorumluluk almayı kolaylaştırdığı doğrultusundaki yanıtlar doğru kabul edilir."),
  ("c", "Metindeki okul yaşamını kendi okul yaşamınızla bir benzerlik ve bir farklılık yönünden karşılaştırınız.", 6, "Uygun bir benzerlik (ör. ders programı, kurallar) (3 puan) ve uygun bir farklılık (ör. yatılılık, askerî eğitim, daha sıkı disiplin) (3 puan).")],
 "Askerî okul yaşamı Mustafa Kemal'e disiplin ve düzen kazandırmıştır.", "a) Disiplin, zaman yönetimi b) Planlama, sorumluluk c) Benzerlik ve farklılık"))

# 12 Selanikli gençler · zor
Y.append(M(12, "zor", "metin",
 "19. yüzyılın sonunda Selanik'te aynı mahallelerde büyüyen gençler farklı yollar seçiyordu. Bazı Rum ve Bulgar gençler, kendi milletlerinin Osmanlı'dan ayrılmasını savunan örgütlere katıldı. Ticaretle uğraşan ailelerin bazı çocukları Avrupa'daki okullara gönderildi. Mustafa Kemal ise askerî okula girerek Osmanlı ordusunda subay olmayı seçti.\n\nMetne göre aşağıdaki soruları yanıtlayınız.",
 [("a", "Bazı Rum ve Bulgar gençlerin ayrılıkçı örgütlere katılmasında etkili olan fikir akımını yazınız.", 4, "Milliyetçilik."),
  ("b", "Mustafa Kemal'in askerî okulu seçmesinde etkili olan kişisel ve çevresel birer etkeni yazınız.", 6, "Kişisel: kararlılığı, askerliğe duyduğu ilgi ya da istek (3 puan). Çevresel: mahallesindeki askerî öğrencilerin üniformaları, Kaymak Hafız olayı, dönemin savaşları ya da vatanın tehlikede olması (3 puan)."),
  ("c", "Aynı şehirde büyüyen gençlerin farklı yollar seçmesinden hareketle, çevrenin kişilik üzerindeki etkisi hakkında bir değerlendirme yapınız.", 9, "Çevrenin önemli bir etken olduğu ancak tek başına belirleyici olmadığı; kişinin ailesi, kimliği, değerleri ve kendi tercihlerinin de yolunu belirlediği doğrultusundaki gerekçeli değerlendirmeler doğru kabul edilir.")],
 "Çevre kişiliği etkiler; ancak bireysel tercih ve değerler de belirleyicidir.", "a) Milliyetçilik b) Kararlılık; üniforma, savaşlar c) Çevre tek başına belirleyici değil"))

# 13 Fransız düşünürleri · zor
Y.append(M(13, "zor", "metin",
 "Mustafa Kemal, Harbiye ve Harp Akademisi yıllarında Fransızcasını geliştirerek Fransız düşünürlerin eserlerini okudu. Bu düşünürler; insanların doğuştan özgür ve eşit olduğunu, yönetme yetkisinin halktan geldiğini ve devlette yasama, yürütme ve yargı güçlerinin birbirinden ayrılması gerektiğini savunuyordu.\n\nMetne göre aşağıdaki soruları yanıtlayınız.",
 [("a", "Metinde sözü edilen fikirlerden ikisini yazınız.", 4, "Özgürlük, eşitlik, halk egemenliği (millî egemenlik), kuvvetler ayrılığı gibi yanıtlardan herhangi ikisi (her biri 2 puan)."),
  ("b", "Yönetme yetkisinin halktan gelmesi fikrinin, Mustafa Kemal'in ileride kurduğu yönetim anlayışına yansımasını açıklayınız.", 7, "Millî egemenliğe dayalı TBMM'nin açılması, saltanatın kaldırılması ve Cumhuriyet'in ilanı gibi gelişmelerle ilişkilendiren yanıtlar doğru kabul edilir."),
  ("c", "Yabancı dil bilmenin ve farklı düşünürleri okumanın bir liderin fikir dünyasına katkısını değerlendiriniz.", 7, "Farklı düşünceleri kaynağından öğrenmesi, dünyadaki gelişmeleri izleyebilmesi, karşılaştırma yaparak kendi düşüncesini geliştirmesi doğrultusundaki yanıtlar doğru kabul edilir.")],
 "Fransız düşünürlerinin fikirleri Mustafa Kemal'in millî egemenlik anlayışını beslemiştir.", "a) Özgürlük, halk egemenliği b) TBMM, Cumhuriyet c) Geniş fikir dünyası"))

oyss_yaz(KL, *KZ, "C", Y)
