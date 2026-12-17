import sys, os; sys.path.insert(0, "/home/claude/fw/standart/araclar"); sys.path.insert(0, "/mnt/project-files/gorseller/inkilap/8")
from oyss import *
import gkit as G
import ink_ortak as I
import matplotlib; matplotlib.use("Agg"); import matplotlib.pyplot as plt
KL = "8_ITA813_Yazili"; g = KOK / KL / "gorseller"; g.mkdir(parents=True, exist_ok=True)
os.environ["VK_SVG"] = "0"
def kay(s, n): s.kaydet(str(g / str(n)), png_genislik=1600); return f"gorseller/{n}.png"
Y = []
KZ = ("İTA.8.1.3", "Mustafa Kemal'in Fikir Hayatını Etkileyen Kişiler ve Olaylar")

# 1 eşleştir yazarlar · kolay
b, hh = G.eslestir([("I", "Namık Kemal"), ("II", "Tevfik Fikret"), ("III", "Ziya Gökalp"), ("IV", "Mehmet Emin Yurdakul")],
                   [("1", "Türk kültürünü ve millî kimliği öne çıkardı."), ("2", "Şiirlerinde sade Türkçe ve hece ölçüsünü kullandı."),
                    ("3", "Vatan ve hürriyet kavramlarını işledi."), ("4", "Akla, bilime ve çağdaş eğitime önem verdi.")], "Yazar", "Öne çıkan düşüncesi")
G.save(g / "1.svg", b, hh)
Y.append(M(1, "kolay", "şema",
 "Yukarıdaki şemada Mustafa Kemal'in gençlik yıllarında eserlerini okuduğu bazı yazarlar ve eserlerinde öne çıkan düşünceler karışık olarak verilmiştir.\n\nŞemaya ve bilgilerinize göre aşağıdaki soruları yanıtlayınız.",
 [("a", "I, II, III ve IV numaralı yazarları doğru düşüncelerle eşleştiriniz.", 8, "I-3, II-4, III-1, IV-2 (her doğru eşleştirme 2 puan)."),
  ("b", "Bu yazarlardan birinin düşüncesini Mustafa Kemal'in Cumhuriyet döneminde yaptığı bir inkılapla ilişkilendiriniz.", 6, "Örneğin: Tevfik Fikret'in akla ve bilime verdiği önem ile eğitimde birlik ya da çağdaş eğitim; Mehmet Emin'in sade Türkçesi ile Harf İnkılabı ve dilde sadeleşme; Ziya Gökalp'in Türk kültürü vurgusu ile Türk Tarih ve Türk Dil kurumları; Namık Kemal'in hürriyet düşüncesi ile millî egemenlik gibi anlamlı bir ilişki doğru kabul edilir."),
  ("c", "Mustafa Kemal'in farklı düşünceleri savunan yazarları okumasının fikir hayatına bir katkısını yazınız.", 4, "Farklı bakış açılarını tanıması, karşılaştırarak kendi düşüncesini oluşturması, geniş bir fikir dünyası kazanması doğrultusundaki yanıtlar doğru kabul edilir.")],
 "Mustafa Kemal'in fikir hayatı farklı yazarların düşünceleriyle beslenmiştir.", "a) I-3, II-4, III-1, IV-2 b) Yazar-inkılap ilişkisi c) Geniş fikir dünyası",
 gorsel="gorseller/1.svg", cizim=cz("eşleştirme şeması", "Dört yazar, dört düşünce karışık.")))

# 2 zaman şeridi · kolay
b, hh = G.zaman([("1906", "Şam'da arkadaşlarıyla gizli bir cemiyet kurdu."), ("1908", "II. Meşrutiyet ilan edildi."),
                 ("1909", "Selanik'teki bir kongrede ordu ile siyaset ilişkisi hakkında görüş bildirdi."), ("1910", "Fransa'daki askerî tatbikatları izledi.")],
                "Mustafa Kemal'in gençlik yıllarından")
G.save(g / "2.svg", b, hh)
Y.append(M(2, "kolay", "şema",
 "Yukarıdaki zaman şeridinde Mustafa Kemal'in gençlik yıllarında fikir hayatını etkileyen ya da onun düşüncelerini yansıtan bazı gelişmeler verilmiştir.\n\nZaman şeridine ve bilgilerinize göre aşağıdaki soruları yanıtlayınız.",
 [("a", "1906'da Şam'da kurulan cemiyetin adını yazınız.", 4, "Vatan ve Hürriyet Cemiyeti (önceki adı olan Vatan Cemiyeti yanıtı da kabul edilir)."),
  ("b", "1906'da kurulan cemiyetin daha sonra hangi cemiyetle birleştiğini ve bu cemiyetin 1908'deki gelişmedeki rolünü yazınız.", 6, "İttihat ve Terakki Cemiyeti (3 puan); II. Meşrutiyet'in ilan edilmesini sağlaması, padişahı meşrutiyeti yeniden ilan etmeye zorlaması (3 puan)."),
  ("c", "Zaman şeridindeki gelişmelerden hareketle Mustafa Kemal'in gençlik yıllarındaki ilgi alanları hakkında bir çıkarımda bulununuz.", 5, "Yalnızca askerlikle değil, ülkenin yönetimi ve siyasi sorunlarıyla da ilgilendiği; Avrupa'daki gelişmeleri yakından izlemek istediği doğrultusundaki yanıtlar doğru kabul edilir.")],
 "Mustafa Kemal gençlik yıllarında özgürlükçü bir yönetimi savunmuştur.", "a) Vatan ve Hürriyet b) İttihat ve Terakki; II. Meşrutiyet c) Askerlik ve siyasete ilgi",
 gorsel="gorseller/2.svg", cizim=cz("zaman şeridi", "1906, 1908, 1909, 1910.")))

# 3 harita görev yerleri · zor
h = I.Harita((19.0, 29.0, 40.0, 44.5), 1600).kara()
for (lo, la), r in (((36.29, 33.51), "III"), ((22.94, 40.64), "I"), ((22.64, 32.76), "IV"), ((23.32, 42.70), "II")):
    x, y = h.xy(lo, la); h.ham(I.halka_yazi(x, y, r, r=74, fs=58))
s = h.sahne(0)
Y.append(M(3, "zor", "resim",
 "Yukarıdaki haritada Mustafa Kemal'in doğduğu şehir ve 1905-1915 yılları arasında görevli olarak bulunduğu bazı yerler I, II, III ve IV numaralarla gösterilmiştir. Mustafa Kemal bu yerlerin hepsinde görev de yapmıştır.\n\nHaritaya ve bilgilerinize göre aşağıdaki soruları yanıtlayınız.",
 [("a", "Haritada Mustafa Kemal'in doğduğu şehri numarası ve adıyla yazınız.", 3, "I - Selanik."),
  ("b", "Haritadaki yerleri Mustafa Kemal'in görev yaptığı sıraya göre numaralarıyla diziniz.", 6, "III (Şam, 1905) - I (Selanik, 1907) - IV (Derne, 1911) - II (Sofya, 1913)."),
  ("c", "Farklı coğrafyalarda ve farklı toplumlar arasında görev yapmasının Mustafa Kemal'in fikir hayatına katkısını açıklayınız.", 8, "Osmanlı'nın farklı bölgelerindeki sorunları yerinde görmesi, farklı toplumları ve yönetimleri karşılaştırabilmesi, geniş bir bakış açısı ve gerçekçi bir değerlendirme yeteneği kazanması doğrultusundaki yanıtlar doğru kabul edilir.")],
 "Mustafa Kemal'in görev yerlerindeki deneyimleri fikir hayatını zenginleştirmiştir.", "a) I Selanik b) III-I-IV-II c) Farklı bölge ve toplumları tanıma",
 gorsel=kay(s, 3), cizim=cz("harita", "Doğu Akdeniz kara haritası; Selanik I, Sofya II, Şam III, Derne IV halkaları.", "Claude (vektorkit harita)", "Haritada yer adı yazılı değil.")))

# 4 grafik gazete · orta
fig, ax = plt.subplots(figsize=(6.4, 3.5), dpi=280)
yl = ["1906", "1907", "1908", "1909"]; vv = [110, 115, 350, 300]
bb = ax.bar(yl, vv, color="#4f6fa5", width=0.6)
for b_, v in zip(bb, vv): ax.text(b_.get_x() + b_.get_width() / 2, v + 6, str(v), ha="center", fontsize=11)
ax.set_yticks([]); ax.set_ylim(0, 400); ax.tick_params(axis="x", labelsize=11); [ax.spines[k].set_visible(False) for k in ("top", "right", "left")]
ax.set_title("Osmanlı'da yayımlanan gazete ve dergi sayısı (temsilî)", fontsize=12)
fig.savefig(g / "4.png", bbox_inches="tight"); plt.close(fig)
Y.append(M(4, "orta", "grafik",
 "Yukarıdaki temsilî grafikte 1906-1909 yılları arasında Osmanlı Devleti'nde yayımlanan gazete ve dergi sayısındaki değişim gösterilmiştir.\n\nGrafiğe ve bilgilerinize göre aşağıdaki soruları yanıtlayınız.",
 [("a", "Grafikte en büyük artışın yaşandığı yılı ve bu artışın nedenini yazınız.", 5, "1908 (2 puan); II. Meşrutiyet'in ilanıyla sansürün kalkması, basın özgürlüğünün genişlemesi (3 puan)."),
  ("b", "Yayın sayısındaki artışın toplumun siyasi hayatına bir etkisini yazınız.", 5, "Farklı görüşlerin tartışılması, kamuoyunun oluşması, halkın siyasete ilgisinin artması doğrultusundaki yanıtlar doğru kabul edilir."),
  ("c", "Bu ortamın genç bir subay olan Mustafa Kemal'in fikir hayatına olası etkisini açıklayınız.", 7, "Farklı fikirleri izleme ve tartışma imkânı bulması, yazılar yazarak ve okuyarak düşüncelerini geliştirmesi, ülke sorunlarına çözüm arayışının güçlenmesi doğrultusundaki yanıtlar doğru kabul edilir.")],
 "II. Meşrutiyet'le gelen basın özgürlüğü fikir hayatını canlandırmıştır.", "a) 1908, sansür kalktı b) Kamuoyu, tartışma c) Fikir alışverişi",
 gorsel="gorseller/4.png", cizim=cz("sütun grafik", "Dört yıl, temsilî yayın sayısı.", "matplotlib")))

# 5 kartlar etkiler · kolay
b, hh = G.kartlar([("Emre", "Mehmet Emin Yurdakul'un sade Türkçeyle yazdığı millî şiirlerinden etkilendi.", 2),
                   ("Elif", "Tevfik Fikret'in eserleri, onun akla ve bilime güvenini güçlendirdi.", 1),
                   ("Can", "Ziya Gökalp'in eserleri, onda padişahlığa bağlılık duygusunu artırdı.", 0)])
G.save(g / "5.svg", b, hh)
Y.append(M(5, "kolay", "şema",
 "Öğrenciler, Mustafa Kemal'in fikir hayatını etkileyen yazarlarla ilgili yukarıdaki görüşleri paylaşmıştır.\n\nKartlara ve bilgilerinize göre aşağıdaki soruları yanıtlayınız.",
 [("a", "Hangi öğrencinin paylaştığı bilginin yanlış olduğunu yazınız.", 3, "Can."),
  ("b", "Yanlış bilgiyi, yazarın Mustafa Kemal'e gerçek etkisini yansıtacak biçimde düzeltiniz.", 6, "Ziya Gökalp'in eserleri Mustafa Kemal'de Türk milletinin dil, tarih ve kültürüne verilen önemi, millî kimlik bilincini güçlendirmiştir."),
  ("c", "Emre'nin kartındaki etkinin Mustafa Kemal'in Cumhuriyet döneminde dil alanında yaptığı çalışmalara yansımasını yazınız.", 6, "Harf İnkılabı, Türkçenin sadeleştirilmesi, Türk Dil Kurumu'nun kurulması gibi yanıtlardan biri.")],
 "Mehmet Emin, Tevfik Fikret ve Ziya Gökalp Mustafa Kemal'in fikir hayatını farklı yönlerden etkilemiştir.", "a) Can b) Türk kültürü, millî kimlik c) Dilde sadeleşme, TDK",
 gorsel="gorseller/5.svg", cizim=cz("öğrenci kartları", "Üç öğrenci balonu.")))

# 6 venn NK-TF · orta
b, hh = G.venn("Namık Kemal", "Tevfik Fikret", ["Vatan yahut", "Silistre", "Hürriyet Kasidesi"], ["?"], ["Haluk'un", "Defteri", "Sis"])
G.save(g / "6.svg", b, hh)
Y.append(M(6, "orta", "şema",
 "Yukarıdaki şemada Mustafa Kemal'in fikir hayatını etkileyen iki şairin bazı eserleri verilmiş, ortak alan “?” ile boş bırakılmıştır.\n\nŞemaya ve bilgilerinize göre aşağıdaki soruları yanıtlayınız.",
 [("a", "“?” ile gösterilen ortak alana yazılabilecek bir özellik yazınız.", 5, "Baskıcı yönetime karşı çıkmaları, özgürlüğü savunmaları, eserleriyle gençleri etkilemeleri, yaşadıkları dönemin yönetimini eleştirmeleri gibi yanıtlardan biri."),
  ("b", "Namık Kemal'in “vatan” kavramına yüklediği anlamın Mustafa Kemal'in kişiliğine yansımasını açıklayınız.", 6, "Vatanı kutsal sayıp her şeyin üstünde tutması, vatanseverlik ve fedakârlık duygusunun gelişmesi, vatanın kurtuluşu için mücadele etmesi doğrultusundaki yanıtlar doğru kabul edilir."),
  ("c", "Bu şairlerin eserlerinin dönemin yönetimince sakıncalı görülmesine rağmen genç subaylar arasında gizlice okunmasının nedenini açıklayınız.", 6, "Eserlerin özgürlük, vatan ve yenilik düşüncelerini işlemesi; gençlerin baskıcı yönetimden hoşnut olmayıp bu fikirlere ilgi duyması doğrultusundaki yanıtlar doğru kabul edilir.")],
 "Namık Kemal vatan ve hürriyet, Tevfik Fikret akıl ve bilim düşüncesiyle Mustafa Kemal'i etkilemiştir.", "a) Özgürlük, baskıya karşı b) Vatanseverlik c) Özgürlük isteği",
 gorsel="gorseller/6.svg", cizim=cz("Venn şeması", "İki şair, ortak alan '?'.")))

# 7 kavram Sofya · zor
b, hh = G.kavram("Sofya'da askerî ataşelik (1913-1915)", ["Bulgar meclisindeki tartışmaları izledi.", "Opera, tiyatro ve balolara katıldı.", "Bulgaristan'daki kalkınmayı inceledi.", "?"])
G.save(g / "7.svg", b, hh)
Y.append(M(7, "zor", "şema",
 "Yukarıdaki kavram haritasında Mustafa Kemal'in Sofya'da askerî ataşe olarak bulunduğu yıllarda yaptığı bazı gözlemler verilmiş, bir dal “?” ile boş bırakılmıştır.\n\nKavram haritasına ve bilgilerinize göre aşağıdaki soruları yanıtlayınız.",
 [("a", "“?” ile gösterilen dala yazılabilecek bir gözlem yazınız.", 4, "Kadınların toplumsal hayatta erkeklerle birlikte yer aldığını görmesi, Bulgar ordusunun düzenini incelemesi, halkın giyim ve yaşam biçimini gözlemlemesi gibi yanıtlardan biri."),
  ("b", "Bulgar meclisindeki tartışmaları izlemesinin Mustafa Kemal'in yönetim anlayışına olası etkisini açıklayınız.", 7, "Halkın seçtiği temsilcilerin ülke sorunlarını tartıştığı bir meclisin işleyişini görmesi, millî egemenliğe ve meclise dayalı yönetim düşüncesinin güçlenmesi doğrultusundaki yanıtlar doğru kabul edilir."),
  ("c", "Sofya'daki gözlemlerinden birini Cumhuriyet döneminde yapılan bir yenilikle ilişkilendiriniz.", 7, "Sanata ve tiyatroya, operaya verilen önem; kadınlara siyasi ve toplumsal haklar tanınması; çağdaş yaşamın benimsenmesi gibi uygun bir ilişkilendirme.")],
 "Sofya gözlemleri Mustafa Kemal'in çağdaş toplum ve meclis anlayışını beslemiştir.", "a) Kadının toplumsal hayattaki yeri b) Meclis, millî egemenlik c) Sanat, kadın hakları",
 gorsel="gorseller/7.svg", cizim=cz("kavram haritası", "Merkez bilgi, üç dal dolu bir dal '?'.")))

# 8 akış Fransız İhtilali fikirleri · orta
b, hh = G.akis(["1789 Fransız İhtilali özgürlük, eşitlik ve millî egemenlik fikirlerini yaydı.", "Bu fikirler Osmanlı aydınlarını etkiledi.", "?", "Mustafa Kemal bu fikirleri okuduğu eserlerle tanıdı."])
G.save(g / "8.svg", b, hh)
Y.append(M(8, "orta", "şema",
 "Yukarıdaki akış şemasında Fransız İhtilali ile yayılan fikirlerin Mustafa Kemal'e ulaşma süreci gösterilmiş, bir adım “?” ile boş bırakılmıştır.\n\nŞemaya ve bilgilerinize göre aşağıdaki soruları yanıtlayınız.",
 [("a", "“?” ile gösterilen kutuya yazılabilecek bir gelişme yazınız.", 5, "Osmanlı aydınlarının (Yeni Osmanlılar, Jön Türkler) meşrutiyet ve anayasa istemesi; Kanun-ı Esasi'nin ilanı ve I. Meşrutiyet'e geçilmesi; bu fikirleri yayan eserler yazılması gibi yanıtlardan biri."),
  ("b", "Mustafa Kemal'in Avrupa'daki fikirleri kaynağından öğrenmesini kolaylaştıran becerisini yazınız.", 4, "Fransızca bilmesi."),
  ("c", "Fransız İhtilali'nin yaydığı “millî egemenlik” fikrinin Mustafa Kemal'in sonraki çalışmalarındaki yansımasını açıklayınız.", 7, "Egemenliğin kayıtsız şartsız millete ait olduğu ilkesi, TBMM'nin açılması, saltanatın kaldırılması, Cumhuriyet'in ilanı gibi yansımalarla açıklayan yanıtlar doğru kabul edilir.")],
 "Fransız İhtilali fikirleri Osmanlı aydınları ve kitaplar aracılığıyla Mustafa Kemal'e ulaşmıştır.", "a) Meşrutiyet talebi b) Fransızca c) Egemenlik milletindir",
 gorsel="gorseller/8.svg", cizim=cz("akış şeması", "Dört kutu, biri '?'.")))

# 9 numarali Ziya Gökalp · orta
b, hh = G.numarali("Defne'nin notları: Ziya Gökalp", ["Türkçülük akımının öncülerindendir.", "Kültür (hars) ile medeniyeti birbirinden ayırdı.",
                   "Batı'nın bilim ve tekniğinin alınmasına karşı çıktı.", "Türk milletinin dilini ve tarihini araştırmayı önemsedi."])
G.save(g / "9.svg", b, hh)
Y.append(M(9, "orta", "şema",
 "Defne, Mustafa Kemal'in fikir hayatını etkileyen Ziya Gökalp hakkında yukarıdaki notları almıştır.\n\nNotlara ve bilgilerinize göre aşağıdaki soruları yanıtlayınız.",
 [("a", "Defne'nin notlarındaki yanlış bilgiyi bulunuz ve doğru biçimde yeniden yazınız.", 5, "3. not yanlıştır (1 puan). Ziya Gökalp, Batı'nın bilim ve tekniğinin (medeniyetin) alınmasını savunmuştur (4 puan)."),
  ("b", "Ziya Gökalp'in kültür (hars) ile medeniyet arasında yaptığı ayrımı açıklayınız.", 6, "Kültürün (hars) bir millete özgü dil, din, gelenek gibi değerler; medeniyetin ise milletler arasında ortak olan bilim ve teknik olduğu; kültürün korunup medeniyetin Batı'dan alınabileceği doğrultusundaki yanıtlar doğru kabul edilir."),
  ("c", "Ziya Gökalp'in medeniyet konusundaki görüşünü Mustafa Kemal'in “çağdaş medeniyet seviyesine ulaşma” hedefiyle ilişkilendiriniz.", 5, "Bilim ve tekniğin milletler arasında ortak olduğu, Türk milletinin kendi kültürünü koruyarak bu ortak medeniyete katılabileceği düşüncesinin Mustafa Kemal'in çağdaşlaşma hedefine temel oluşturduğu doğrultusundaki yanıtlar doğru kabul edilir.")],
 "Ziya Gökalp millî kültürü koruyup çağdaş medeniyete katılmayı savunmuştur.", "a) 3. not; bilim ve tekniğin alınmasını savundu b) Hars millî, medeniyet ortak c) Kültürü koruyup çağdaş medeniyete katılmak",
 gorsel="gorseller/9.svg", cizim=cz("numaralı not kartı", "Dört not.")))

# 10 31 Mart · kolay
Y.append(M(10, "kolay", "metin",
 "Nisan 1909'da İstanbul'da bazı askerler ve meşrutiyet karşıtı çevreler, “şeriat isteriz” diyerek ayaklandı. Bu ayaklanma, Selanik'ten yola çıkan Hareket Ordusu tarafından bastırıldı. Mustafa Kemal bu ordunun kurmay başkanlığını yaptı. Ayaklanmadan sonra II. Abdülhamit tahttan indirildi.\n\nMetne göre aşağıdaki soruları yanıtlayınız.",
 [("a", "Metinde anlatılan ayaklanmanın adını yazınız.", 4, "31 Mart Olayı."),
  ("b", "Ayaklanmayı başlatanların neye karşı çıktığını yazınız.", 5, "Meşrutiyet yönetimine, yeniliklere ve meclise karşı çıktıkları doğrultusundaki yanıtlar doğru kabul edilir."),
  ("c", "Mustafa Kemal'in Hareket Ordusunda görev almasının, onun hangi yönetim anlayışını desteklediğini gösterdiğini açıklayınız.", 6, "Meşrutiyeti, anayasal düzeni ve halkın yönetime katılmasını desteklediğini; gericiliğe karşı olduğunu gösterdiği doğrultusundaki yanıtlar doğru kabul edilir.")],
 "31 Mart Olayı Mustafa Kemal'in meşrutiyeti savunduğunu gösterir.", "a) 31 Mart Olayı b) Meşrutiyete karşı c) Meşrutiyet, anayasal düzen"))

# 11 İTC kongresi · orta
Y.append(M(11, "orta", "metin",
 "1909'da Selanik'te toplanan İttihat ve Terakki Cemiyeti kongresinde Mustafa Kemal, “Ordunun siyasetle uğraşması hem orduyu zayıflatır hem de siyaseti bozar. Siyasetle uğraşmak isteyen subay ordudan ayrılmalıdır.” anlamına gelen görüşler dile getirdi. Bu görüşleri kongrede kabul görmedi.\n\nMetne göre aşağıdaki soruları yanıtlayınız.",
 [("a", "Mustafa Kemal'in ordu ile siyaset ilişkisi konusundaki görüşünü kendi cümlelerinizle yazınız.", 4, "Askerlerin siyasetle uğraşmaması, ordunun siyasetten uzak tutulması gerektiği."),
  ("b", "Ordunun siyasetle uğraşmasının orduyu nasıl zayıflatabileceğini açıklayınız.", 6, "Subayların farklı siyasi gruplara bölünmesi, disiplinin bozulması, askerlik görevine yeterince önem verilmemesi doğrultusundaki yanıtlar doğru kabul edilir. Balkan Savaşları'ndaki yenilgi örnek verilirse de kabul edilir."),
  ("c", "Bu görüşün Cumhuriyet döneminde nasıl uygulamaya konulduğunu yazınız.", 6, "Askerlerin aynı anda milletvekili olamaması, siyasete girmek isteyen komutanların ordudan ayrılması gibi düzenlemelerle ordunun siyasetten ayrılması doğrultusundaki yanıtlar doğru kabul edilir.")],
 "Mustafa Kemal ordunun siyasetten uzak durmasını savunmuştur.", "a) Ordu siyasetten uzak durmalı b) Bölünme, disiplin kaybı c) Asker-milletvekili ayrımı"))

# 12 Balkan Savaşları · zor
Y.append(M(12, "zor", "metin",
 "Balkan Savaşları'nda Osmanlı Devleti, aralarında Mustafa Kemal'in doğduğu Selanik'in de bulunduğu Rumeli topraklarının büyük bölümünü kaybetti. Savaş öncesinde subayların bir kısmı siyasi gruplara ayrılmıştı. Yüz binlerce Türk, Balkanlardan Anadolu'ya göç etmek zorunda kaldı. Bu yenilgiden sonra Osmanlı aydınları arasında Türkçülük düşüncesi güç kazandı.\n\nMetne göre aşağıdaki soruları yanıtlayınız.",
 [("a", "Metne göre Osmanlı ordusunun yenilmesinde etkili olan bir nedeni yazınız ve bu nedenin Mustafa Kemal'in daha önce savunduğu bir görüşle ilişkisini açıklayınız.", 7, "Subayların siyasi gruplara ayrılması (3 puan); Mustafa Kemal'in ordunun siyasetten uzak durması gerektiğini savunması ve bu görüşünün haklı çıkması (4 puan)."),
  ("b", "Balkan Savaşları'ndan sonra Türkçülüğün güç kazanmasının nedenini açıklayınız.", 6, "Balkan milletlerinin ayrılmasıyla farklı milletleri bir arada tutma düşüncesinin (Osmanlıcılığın) geçerliliğini yitirmesi, Türklerin kendi millî kimliklerine yönelmesi doğrultusundaki yanıtlar doğru kabul edilir."),
  ("c", "Bu savaşların Mustafa Kemal'in fikir hayatına etkisini yorumlayınız.", 8, "Millî devlet ve millî kimlik düşüncesinin güçlenmesi, Anadolu'nun Türk milletinin son yurdu olduğu bilinci, vatanı kurtarma kararlılığının artması doğrultusundaki yanıtlar doğru kabul edilir.")],
 "Balkan Savaşları Mustafa Kemal'in millî devlet düşüncesini güçlendirmiştir.", "a) Siyasete bölünmüş ordu; görüşü haklı çıktı b) Osmanlıcılık çöktü c) Millî devlet fikri"))

# 13 Trablusgarp · zor
Y.append(M(13, "zor", "metin",
 "1911'de İtalya Trablusgarp'a saldırınca Mustafa Kemal ve bazı genç subaylar bölgeye gönüllü olarak gitti. Deniz yolu İtalya'nın, kara yolu ise İngiltere'nin denetimindeki Mısır'dan geçtiği için Mustafa Kemal gazeteci kimliğiyle gizlice yolculuk etti. Bölgeye vardığında yerel halkı örgütleyerek İtalyanlara karşı direniş düzenledi; Tobruk ve Derne'de başarılar kazandı.\n\nMetne göre aşağıdaki soruları yanıtlayınız.",
 [("a", "Mustafa Kemal'in Trablusgarp'a gizlice gitmek zorunda kalmasının nedenini metinden hareketle açıklayınız.", 5, "Deniz yolunun İtalya'nın, kara yolunun İngiltere'nin denetiminde olması, açıkça asker geçişinin engellenmesi."),
  ("b", "Mustafa Kemal'in gönüllü olarak bu savaşa katılmasının onun hangi kişilik özelliğini gösterdiğini yazınız.", 4, "Vatanseverlik, fedakârlık, cesaret, sorumluluk gibi yanıtlardan biri."),
  ("c", "Trablusgarp'ta yerel halkı örgütleyerek direniş düzenlemesinin, onun ilerideki millî mücadele anlayışına nasıl yansıdığını yorumlayınız.", 9, "Düzenli ordu yetersiz kaldığında halkın örgütlenerek bağımsızlık için savaşabileceğini görmesi; Kurtuluş Savaşı'nda halkı örgütleme, millî direniş ve kongreler yoluyla millî iradeye dayanma anlayışına yansıması doğrultusundaki yanıtlar doğru kabul edilir.")],
 "Trablusgarp deneyimi Mustafa Kemal'e halka dayalı direniş tecrübesi kazandırmıştır.", "a) Yollar düşman denetiminde b) Vatanseverlik, fedakârlık c) Halkı örgütleme, millî direniş"))

# 14 Pikardi · orta
Y.append(M(14, "orta", "metin",
 "Mustafa Kemal 1910'da Fransa'nın Pikardi bölgesinde yapılan büyük askerî tatbikatları izlemek üzere Osmanlı heyetiyle birlikte Fransa'ya gitti. Bu yolculuk sırasında Avrupa ordularının düzenini, kullandıkları yeni silah ve yöntemleri yakından inceleme imkânı buldu.\n\nMetne göre aşağıdaki soruları yanıtlayınız.",
 [("a", "Osmanlı Devleti'nin bu tatbikata subay göndermesinin amacını yazınız.", 4, "Avrupa ordularının yeni savaş yöntemlerini ve teknolojisini yakından tanımak, orduyu buna göre geliştirmek doğrultusundaki yanıtlar doğru kabul edilir."),
  ("b", "Avrupa'yı yerinde görmenin, kitaplardan okumaya göre Mustafa Kemal'e sağlayabileceği bir üstünlüğü yazınız.", 5, "Gelişmeleri doğrudan gözlemleyerek daha gerçekçi bir karşılaştırma yapabilmesi, edindiği bilgiyi uygulamayla birlikte görmesi doğrultusundaki yanıtlar doğru kabul edilir."),
  ("c", "Bu tür yurt dışı deneyimlerin, Osmanlı ordusunun ve toplumunun durumunu değerlendirmesinde Mustafa Kemal'e nasıl katkı sağlamış olabileceğini açıklayınız.", 7, "Osmanlı ordusunun eksiklerini ve Avrupa ile aradaki farkı görmesi, çağdaşlaşmanın gerekliliğine inancının artması, yenilik önerileri geliştirmesi doğrultusundaki yanıtlar doğru kabul edilir.")],
 "Yurt dışı gözlemleri Mustafa Kemal'in çağdaşlaşma düşüncesini beslemiştir.", "a) Yeni savaş yöntemlerini öğrenmek b) Doğrudan gözlem c) Eksikleri görüp çağdaşlaşma"))

oyss_yaz(KL, *KZ, "A", Y)
