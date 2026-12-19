import json, os, sys, shutil
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from cizim import *
REPO = "/home/user/site-sorulari"
KL = f"{REPO}/ortaokul_havuz/inkilap/ITA82_havuz/ITA821/ornek_v2/T03v2"
KUY = "/mnt/project-files/gemini_kuyruk/inkilap"
GOR = f"{REPO}/gorseller/inkilap/8/ITA.8.2.1/v2"
os.makedirs(KL + "/gorseller", exist_ok=True); os.makedirs(GOR, exist_ok=True)
OC = "İTA.8.2.1 Birinci Dünya Savaşı’nın sebeplerini ve savaşın başlamasına yol açan gelişmeleri kavrar."
ORAN = "Aspect ratio 16:9 (landscape). For an 8th-grade Turkish history test. Generic people only, no real or recognisable persons, no flags with readable symbols. "
ISTEM = {
"ITA821_N01": ORAN + """A busy European harbour around 1910. In the foreground a large steamship is moored at the quay; dock workers unload big bales of raw cotton and stacks of raw rubber sheets with cranes and hand carts. Right behind the harbour, a large brick factory district with many tall smoking chimneys. Railway wagons wait to carry the bales to the factories. Wide, detailed, realistic scene.""",
"ITA821_N02": ORAN + """Two equal panels side by side separated by a thin light-grey vertical gap, Balkans 1912-1913.
LEFT panel: a muddy country road in the Balkans; families of refugees in early-20th-century rural clothing walk beside ox carts loaded with bundles, a cradle and household goods, leaving a burning village far in the background (smoke only, no violence shown).
RIGHT panel: a formal conference room in a European capital; men in dark early-1900s suits sit around a long table on which a large blank map of the Balkan peninsula is spread out (coastlines only, no text); two of them argue, pointing at the map.""",
"ITA821_N03": ORAN + """A large European railway station in August 1914. Young soldiers in early First World War uniforms (grey-green and dark blue, peaked caps, no national insignia) board a long steam train; flowers are tucked into their rifle barrels and caps. A cheering crowd of men, women and children waves hats and handkerchiefs from the platform; some soldiers smile and wave from the open carriage windows. A newspaper seller holds up a newspaper whose front page shows only grey lines. Festive, optimistic mood.""",
"ITA821_N04": ORAN + """A French village classroom around 1900. A male teacher in a dark suit points with a long stick at a large wall map of France. On the map, the north-eastern border region (the area of Alsace and Lorraine) is clearly painted solid black, while the rest of the country is in light colours; the map has no text. Pupils in black school smocks sit at wooden desks and look at the black region. Inkwells, slate boards, a stove in the corner.""",
}
for k, v in ISTEM.items():
    open(f"{KUY}/{k}.txt", "w").write(f"Soru: İTA.8.2.1 örnek Test 03 v2. Dosya adı: {k}.png\nStil: SONUNA gemini_kuyruk/_relay/00_STIL_EKI.txt paragrafını aynen ekle.\n\n{v}\n")
def gem(kod, ad, etiketler=()):
    png = f"{KUY}/{kod}.png"
    if os.path.exists(png): shutil.copy(png, f"{GOR}/{kod}.png"); png = f"{GOR}/{kod}.png"
    bindir(png, f"{KL}/gorseller/{ad}.svg", 1600, 900, list(etiketler), kod); return f"gorseller/{ad}.svg"
def yaz(ad, s): open(f"{KL}/gorseller/{ad}.svg", "w").write(s); return f"gorseller/{ad}.svg"
S = []
def Q(kalip, zorluk, kok, sec, cevap, cozum, celd, gorsel=None, mantik=""):
    S.append(dict(no=len(S)+1, ogrenme_ciktisi=OC, kalip=kalip, mantik=mantik, zorluk=zorluk, kok=kok, secenekler=sec, cevap=cevap,
                  ilke="", veri="", sonuc=cozum, celdiriciler=celd, gorsel=gorsel))
M = "#9b1d3a"; G = "#2f6f8f"

Q("grafikli + öncüllü", "zor",
  "Grafikte 1913 yılında bazı Avrupa devletlerinin çelik üretimi verilmiştir. Çelik; top, tüfek, demir yolu ve savaş gemisi yapımında kullanılan temel maddedir.\n\nI. Almanya'nın çelik üretimi, İngiltere'nin üretiminin iki katından fazladır.\nII. Üçlü İtilaf devletlerinin toplam üretimi, Almanya ile Avusturya-Macaristan'ın toplam üretiminden fazladır.\nIII. Grafikteki devletler arasında en az çelik üreten, Avusturya-Macaristan'dır.\n\n<b>Bu ifadelerden hangilerine grafikteki sayılarla ulaşılabilir?</b>",
  ["Yalnız I", "I ve III", "II ve III", "I, II ve III"], "B",
  "I: 17,6 > 2 × 7,7 = 15,4, doğru. II: İtilaf 7,7 + 4,8 + 4,7 = 17,2; Almanya + Avusturya-Macaristan 17,6 + 2,6 = 20,2; ifade yanlış. III: 2,6 en düşük, doğru.",
  {"A": "III de grafikten okunur.", "C": "II yanlıştır: 17,2 < 20,2.", "D": "II yanlıştır."},
  yaz("01", bar("1913'te çelik üretimi (milyon ton)", ["Almanya", "İngiltere", "Rusya", "Fransa", "Avusturya-\nMacaristan"],
                [[17.6, 7.7, 4.8, 4.7, 2.6]], "Milyon ton", 20, 5, [M])), "grafikten bloklar arası hesap")

Q("grafikli", "orta",
  "Grafikte 1906-1914 yılları arasında İngiltere ve Almanya'nın sahip olduğu dretnot (büyük zırhlı savaş gemisi) sayıları temsilî olarak gösterilmiştir.\n\n<b>Grafikteki eğilim, Birinci Dünya Savaşı'nın sebeplerinden hangisini en doğrudan yansıtır?</b>",
  ["Milliyetçilik akımının yayılması", "Bloklaşma", "Silahlanma yarışı", "Balkan Savaşları"], "C",
  "İki devletin savaş gemisi sayısını birbirine karşı her yıl artırması silahlanma yarışıdır.",
  {"A": "Grafikte ulusların bağımsızlık istekleri yoktur.", "B": "Grafik ittifakları değil, silah artışını gösterir.", "D": "Balkan Savaşları bir bölge savaşıdır; grafikle ilgisi yoktur."},
  yaz("02", cizgi("Dretnot sayısı (temsilî)", ["1906", "1908", "1910", "1912", "1914"], [[1, 6, 10, 16, 22], [0, 2, 8, 13, 15]],
                  ["İngiltere", "Almanya"], [G, M], "Gemi sayısı", 25, 5)), "grafikten sebep çıkarımı")

Q("görselli + bağlam", "orta",
  "Görsel, 1900'lü yılların başında Avrupa'da bir liman şehrini yansıtmaktadır. Uzak ülkelerden gelen pamuk ve kauçuk balyaları gemiden indirilip trenlerle fabrikalara taşınmaktadır.\n\n<b>Görseldeki ekonomik düzen, Avrupalı devletler arasındaki gerginliği hangi yolla artırmıştır?</b>",
  ["Devletlerin ticareti tamamen bırakmasına yol açarak", "Sanayileşen devletleri ham madde ve pazar için sömürge yarışına sokarak",
   "Avrupa'da tarımı sanayinin önüne geçirerek", "Krallıkların yerine cumhuriyetlerin kurulmasını sağlayarak"], "B",
  "Fabrikalar sürekli ham madde ve ürünlerini satacak pazar ister. Bu ihtiyaç sömürge yarışını, yarış da devletler arası çatışmayı doğurmuştur.",
  {"A": "Görselde ticaret yoğundur.", "C": "Görsel sanayinin büyüdüğünü gösterir.", "D": "Görselde yönetim biçimiyle ilgili bilgi yoktur."},
  gem("ITA821_N01", "03"), "sahneden ekonomik sebep")

Q("grafikli (zaman şeridi)", "orta",
  "Zaman şeridinde Saraybosna suikastından sonraki 38 günde yaşanan gelişmeler verilmiştir.\n\n<b>Bu gelişmeler, bölgesel bir sorunun kısa sürede büyük bir savaşa dönüşmesini en iyi hangi durumla açıklar?</b>",
  ["İttifak bağları nedeniyle devletlerin birbiri ardına savaşa girmesi", "Suikastın Avrupa'nın birçok başkentinde birlikte gerçekleşmesi",
   "Savaşın yalnızca iki devlet arasında kalması", "Devletlerin savaşa girmeden önce barış konferansı toplaması"], "A",
  "Avusturya-Macaristan Sırbistan'a, Almanya Rusya ve Fransa'ya, İngiltere Almanya'ya savaş açmıştır. Her devlet müttefikinin yanında yer aldığı için savaş zincirleme büyümüştür.",
  {"B": "Suikast yalnız Saraybosna'da olmuştur.", "C": "Şeritte en az beş devlet savaşa girmektedir.", "D": "Şeritte barış konferansı yoktur."},
  yaz("04", seritt("Temmuz Krizi: 28 Haziran – 4 Ağustos 1914", [("28 Haziran", "Saraybosna\nsuikastı"), ("23 Temmuz", "Avusturya-Mac.\nSırbistan'a nota\nveriyor"), ("28 Temmuz", "Avusturya-Mac.\nSırbistan'a savaş\naçıyor"), ("1 Ağustos", "Almanya Rusya'ya\nsavaş açıyor"), ("3 Ağustos", "Almanya\nFransa'ya savaş\naçıyor"), ("4 Ağustos", "İngiltere\nAlmanya'ya savaş\naçıyor")])),
  "zincirleme yayılma")

Q("görselli", "zor",
  "Görselin solunda 1912-1913 Balkan Savaşları sırasında yurtlarını bırakan bir göç kafilesi, sağında ise savaşın ardından büyük devletlerin temsilcilerinin Balkan haritası üzerinde yaptığı bir toplantı yer almaktadır.\n\n<b>Görseldeki gelişmelerin Birinci Dünya Savaşı'na giden süreçteki etkisi aşağıdakilerden hangisidir?</b>",
  ["Balkanlarda kalıcı bir barış sağlanmış, büyük devletlerin ilgisi bölgeden çekilmiştir.", "Osmanlı Devleti Balkanlarda topraklarını genişletmiştir.",
   "Balkanlar, Avusturya-Macaristan ile Rusya-Sırbistan arasındaki rekabetin arttığı bir gerilim alanına dönüşmüştür.", "Balkan devletleri tek bir devlet çatısı altında birleşmiştir."], "C",
  "Balkan Savaşları sonunda Sırbistan güçlenmiş; Rusya'nın desteklediği Sırbistan ile Avusturya-Macaristan'ın çıkarları çatışmıştır. Bölge \"Avrupa'nın barut fıçısı\" hâline gelmiştir.",
  {"A": "Sağdaki toplantıda tartışma vardır; büyük devletlerin ilgisi artmıştır.", "B": "Osmanlı Devleti Balkanlarda toprak kaybetmiştir (soldaki göç).", "D": "Balkan devletleri birbiriyle de savaşmıştır."},
  gem("ITA821_N02", "05"), "iki sahneyi birleştirip sonuç çıkarma")

Q("bağlam + uzun şıklı", "zor",
  "Almanya, 1903'te Osmanlı Devleti'nden Konya'dan Bağdat'a uzanacak demir yolu hattının yapım iznini almıştır. Hattın Berlin'den başlayıp İstanbul üzerinden Basra Körfezi'ne ulaşması planlanmaktadır. İngiltere bu projeye karşı çıkmıştır.\n\n<b>İngiltere'nin projeye karşı çıkmasının nedeni ve bunun sonucu birlikte hangisinde doğru verilmiştir?</b>",
  ["Neden: Hattın Hindistan'a giden yolları ve Basra Körfezi'ndeki çıkarlarını tehdit etmesi. Sonuç: İngiltere ile Almanya arasındaki rekabetin derinleşmesi.",
   "Neden: Demir yolunun İngiltere'nin topraklarından geçmesi. Sonuç: İngiltere'nin Üçlü İttifak'a katılması.",
   "Neden: Osmanlı Devleti'nin İngiltere'ye savaş açması. Sonuç: Hattın hiç yapılmaması.",
   "Neden: Almanya'nın sömürgesi olmayan bir devlet olması. Sonuç: İngiltere'nin Almanya'yla ittifak kurması."], "A",
  "Berlin-Bağdat hattı Almanya'yı Basra Körfezi'ne, yani İngiltere'nin Hindistan yoluna ulaştıracaktı. Bu, İngiliz-Alman rekabetini artırdı.",
  {"B": "Hat İngiltere'den geçmez; İngiltere İtilaf'tadır.", "C": "Osmanlı İngiltere'ye savaş açmamıştı; hattın bölümleri yapılmıştır.", "D": "Almanya'nın sömürgeleri vardı; İngiltere Almanya'yla ittifak kurmamıştır."},
  None, "neden-sonuç birlikte")

Q("öncüllü", "orta",
  "Aşağıda Birinci Dünya Savaşı öncesinde yaşanan bazı gelişmeler verilmiştir.\n\nI. Sırbistan'ın, Avusturya-Macaristan'daki Slavlarla birleşerek \"Büyük Sırbistan\"ı kurmak istemesi\nII. Rusya'nın Balkanlardaki Slav halklarını kendi önderliğinde birleştirme politikası izlemesi\nIII. İngiltere'nin donanmasını güçlendirmek için savaş gemisi sayısını artırması\n\n<b>Bu gelişmelerden hangileri milliyetçilik akımının savaşa etkisine örnek gösterilebilir?</b>",
  ["Yalnız I", "Yalnız III", "I ve III", "I ve II"], "D",
  "I ve II, ulusları ve aynı soydan halkları birleştirme düşüncesidir (milliyetçilik, Panslavizm). III silahlanmadır.",
  {"A": "II de milliyetçilik (Panslavizm) örneğidir.", "B": "III silahlanma yarışıdır.", "C": "III milliyetçilik değildir."},
  None, "sebepleri sınıflama")

Q("görselli", "orta",
  "Görsel, Ağustos 1914'te bir Avrupa başkentindeki tren istasyonunu yansıtmaktadır. O günlerde birçok kişi, savaşın \"yapraklar dökülmeden\" biteceğini düşünmektedir.\n\n<b>Görsel ve açıklamaya göre savaşın başında Avrupa halkları ile ilgili hangi çıkarım yapılabilir?</b>",
  ["Savaşın uzun ve yıkıcı olacağını öngörmüşlerdir.", "Savaşı kısa sürecek ve kazanılacak bir mücadele olarak görmüşlerdir.",
   "Askerlerin cepheye gitmesine karşı çıkmışlardır.", "Savaşın yalnız sömürgelerde yapılacağını düşünmüşlerdir."], "B",
  "Çiçekli tüfekler, alkışlayan kalabalık ve \"yapraklar dökülmeden biter\" düşüncesi, savaşın kısa ve kolay sanıldığını gösterir.",
  {"A": "Kalabalık neşelidir; uzun savaş beklentisi yoktur.", "C": "Halk askerleri coşkuyla uğurlamaktadır.", "D": "Askerler Avrupa'daki cephelere gitmektedir."},
  gem("ITA821_N03", "08"), "sahneden toplum psikolojisi")

Q("tablolu", "zor",
  "Tabloda Birinci Dünya Savaşı öncesinde kurulan blokların üyeleri ve bu devletlerin başlıca hedefleri verilmiştir.\n\n<b>Tabloya göre hedefleri aynı bölgede kesişen ve farklı bloklarda yer alan iki devlet hangisidir?</b>",
  ["Almanya ve İtalya", "İngiltere ve Fransa", "Fransa ve İtalya", "Rusya ve Avusturya-Macaristan"], "D",
  "Rusya'nın hedefi Balkanlar ve Boğazlar, Avusturya-Macaristan'ın hedefi Balkanlardır; biri İtilaf, diğeri İttifak bloğundadır.",
  {"A": "İkisi de İttifak bloğundadır.", "B": "İkisi de İtilaf bloğundadır.", "C": "Farklı bloklardadırlar, ancak hedefleri farklı bölgelerdedir (Alsas-Loren / Trablusgarp)."},
  yaz("09", tablo("1914 öncesi bloklar ve hedefler", ["Devlet", "Blok", "Başlıca hedefi"],
       [["Almanya", "Üçlü İttifak", "Sömürge ve pazar edinmek"], ["Avusturya-Macaristan", "Üçlü İttifak", "Balkanlarda yayılmak"], ["İtalya", "Üçlü İttifak", "Trablusgarp'ı almak"],
        ["İngiltere", "Üçlü İtilaf", "Denizlerdeki üstünlüğünü korumak"], ["Fransa", "Üçlü İtilaf", "Alsas-Loren'i geri almak"], ["Rusya", "Üçlü İtilaf", "Balkanlar ve Boğazlara inmek"]],
       [330, 260, 600])), "tablodan çıkar çatışması")

Q("bağlam", "orta",
  "Bir tarihçi şöyle yazmıştır: \"Saraybosna'daki suikast olmasaydı da Avrupa büyük olasılıkla başka bir kıvılcımla savaşa girecekti.\"\n\n<b>Tarihçinin bu görüşünü destekleyen en güçlü kanıt hangisidir?</b>",
  ["Suikastın Avrupa gazetelerinde geniş yer bulması", "Suikastçının Bosnalı bir genç olması",
   "Savaştan önce Avrupa'da bloklaşmanın, silahlanmanın ve sömürge rekabetinin uzun süredir sürmesi", "Avusturya-Macaristan'ın Sırbistan'a nota vermesi"], "C",
  "Savaşın asıl sebepleri yıllardır biriken rekabet ve gerilimlerdir; suikast yalnızca bahane (kıvılcım) olmuştur.",
  {"A": "Gazetelerdeki yer, savaşın kaçınılmazlığını göstermez.", "B": "Suikastçının kimliği asıl sebepleri açıklamaz.", "D": "Nota da suikastın doğrudan sonucudur; kıvılcıma bağlıdır."},
  None, "görüşü destekleyen kanıt")

Q("görselli", "orta",
  "Görselde 1900'lü yılların başında Fransa'daki bir köy okulunda ders işlenmektedir. Öğretmen, duvardaki Fransa haritasında siyaha boyanmış bölgeyi göstermektedir.\n\n<b>Öğretmenin bu bölgeyi öğrencilere bu şekilde göstermesi, Fransa'nın hangi amacını yansıtmaktadır?</b>",
  ["Sömürgelerinden çekilmek", "1871'de Almanya'ya bıraktığı Alsas-Loren'i geri almak", "Boğazlar üzerinde söz sahibi olmak", "Balkanlarda yeni devletler kurmak"], "B",
  "Fransa, 1870-1871 savaşında Alsas-Loren'i Almanya'ya kaptırmıştı. Bölgenin haritada siyaha boyanması, kaybın yasını ve geri alma isteğini (öç alma düşüncesi) gösterir.",
  {"A": "Fransa sömürgelerini genişletmek istiyordu.", "C": "Boğazlar Rusya'nın hedefidir.", "D": "Balkanlar Fransa'nın doğrudan hedefi değildir."},
  gem("ITA821_N04", "11"), "sahnedeki sembolü yorumlama")

Q("uzun şıklı", "zor",
  "Almanya ve İtalya, siyasi birliklerini 1870'li yıllarda tamamlayabilmiştir. Bu sırada İngiltere ve Fransa, dünyanın birçok bölgesinde geniş sömürgelere sahip olmuştur.\n\n<b>Bu durumun Birinci Dünya Savaşı'na giden süreci nasıl etkilediği aşağıdakilerin hangisinde doğru açıklanmıştır?</b>",
  ["Almanya ve İtalya sömürge yarışına geç katıldıkları için var olan dengeyi değiştirmek istemiş, bu da eski sömürgeci devletlerle çatışmalarına yol açmıştır.",
   "Almanya ve İtalya, sömürge edinmekle ilgilenmeyip yalnızca kendi iç sorunlarıyla uğraşmıştır.",
   "İngiltere ve Fransa, sömürgelerinin bir bölümünü kendi istekleriyle Almanya ve İtalya'ya bırakmıştır.",
   "Siyasi birliğin geç kurulması, Almanya ve İtalya'nın sanayileşmesini tamamen durdurmuştur."], "A",
  "Geç birleşen devletler, sömürgelerin büyük ölçüde paylaşıldığı bir dünyada pay istemiş; bu, İngiltere ve Fransa ile rekabeti artırmıştır.",
  {"B": "Almanya ve İtalya sömürge edinmeye çalışmıştır.", "C": "Hiçbir devlet sömürgesini isteyerek bırakmamıştır.", "D": "Almanya hızla sanayileşmiştir (1. sorudaki çelik üretimi)."},
  None, "geç birlik - sömürge dengesi")

Q("bağlam", "kolay",
  "Bir öğrenci, \"Birinci Dünya Savaşı öncesinde Avrupa'daki gerginlikler\" başlıklı sunumuna dört gelişme koymayı düşünmektedir.\n\n<b>Aşağıdakilerden hangisi bu başlık altında yer alamaz?</b>",
  ["Avusturya-Macaristan'ın 1908'de Bosna-Hersek'i kendi topraklarına katması", "Fas üzerinde Fransa ile Almanya arasında yaşanan bunalımlar",
   "1912-1913 Balkan Savaşları", "Rusya'da 1917'de Çarlık yönetiminin yıkılması"], "D",
  "Rusya'daki 1917 devrimi savaş başladıktan sonra yaşanmıştır; savaş öncesi gerginlikler arasında yer alamaz.",
  {"A": "Bosna-Hersek'in ilhakı Sırbistan ve Rusya'yı kızdırmıştır.", "B": "Fas bunalımları Fransa-Almanya rekabetini artırmıştır.", "C": "Balkan Savaşları bölgeyi gerginleştirmiştir."},
  None, "kronolojik eleme")

kur = {"kademe": "ortaokul", "ders": "İnkılap Tarihi", "ders_kod": "inkilap", "sinif": 8, "program": "maarif",
       "baslik": "İnkılap Tarihi 8 · İTA.8.2.1 Birinci Dünya Savaşı'nın Sebepleri · Site Testi 03 (yeni örnek)", "sinav_profili": "LGS",
       "kazanim": "İTA.8.2.1", "set_no": "3", "surum_notu": "19.12.2026 yeni kurallar: her görsel tek soruda, veri taşıyan görsel, tekrarsız soru dili.", "sorular": S}
json.dump(kur, open(KL + "/sorular.json", "w"), ensure_ascii=False, indent=1)
print(KL, len(S), sum(1 for q in S if q["gorsel"]), "".join(q["cevap"] for q in S))
