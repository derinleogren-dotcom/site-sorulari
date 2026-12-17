from arac import *
S = []
CEM = [("Yararlı", 40), ("Zararlı (azınlık)", 35), ("Zararlı (Türk)", 25)]

# 1 K2 miting pankartları · kolay
S.append(q("görselli", "kolay", "K2",
 "Görselde Mayıs 1919'da İstanbul'daki bir protesto mitinginde taşınan pankartlar canlandırılmıştır.\n\n<b>Pankartlara göre halk, haklarını savunurken neye dayanmıştır?</b>",
 ["Türklerin çoğunlukta olduğu yerlerin Türklere bırakılmasını öngören ilkeye", "Osmanlı ordusunun güçlü olduğuna",
  "İtilaf devletlerinin Mondros'a tam uyduğuna", "Mondros'un Osmanlı Devleti lehine olduğuna"],
 ["Ters bilgi: Ordu terhis edilmişti.", "Ters bilgi: Halk işgalleri ateşkese aykırı bulmuştur.", "Ters bilgi: Mondros ağır şartlar içermektedir."],
 "Halk, Wilson İlkeleri'nde yer alan Türklerin çoğunlukta olduğu yerlerin Türklere bırakılması esasına dayanarak işgalleri protesto etmiştir.", "Wilson İlkeleri + Türk çoğunluk.",
 g=("ust", "V06", ["WİLSON İLKELERİNE UYULSUN", "İZMİR'DE ÇOĞUNLUK TÜRK'TÜR"], [], 26), beceri="görsel okuma"))

# 2 K1 öncüllü · kolay
S.append(q("öncüllü", "kolay", "K1",
 "Mondros Ateşkes Antlaşması ile ilgili bazı bilgiler şunlardır:\n\n"
 "I. Osmanlı ordusu terhis edilecek.\nII. Osmanlı savaş gemileri İtilaf devletlerine teslim edilecek.\n"
 "III. Hicaz, Yemen, Suriye ve Irak'taki Osmanlı askerleri en yakın İtilaf komutanına teslim olacak.\nIV. Osmanlı ordusunun asker sayısı artırılacak.\n\n"
 "<b>Bunlardan hangileri antlaşmanın maddeleri arasında yer alır?</b>",
 ["I, II ve III", "I ve II", "II ve IV", "I, III ve IV"],
 ["Eksik değerlendirme: Uzak cephelerdeki garnizonların teslimi de maddelerdendir.", "Ters bilgi: Ordunun artırılması söz konusu değildir.", "Ters bilgi: IV, terhis maddesiyle çelişir."],
 "Mondros ile ordu terhis edilmiş, gemiler teslim edilmiş, uzak bölgelerdeki garnizonlar İtilaf'a teslim olmuştur.", "I, II, III.", cevap="A", beceri="bilgi değerlendirme"))

# 3 K3 demiryolu haritası · orta
S.append(q("görselli", "orta", "K3",
 "Haritada İstanbul'dan Halep'e uzanan demiryolu gösterilmiştir (1 İstanbul, 2 Konya, 3 Pozantı, 4 Halep). Mondros ile demiryolları İtilaf devletlerinin denetimine bırakılmış, Toros tünelleri işgal edilmiştir.\n\n"
 "<b>Bu durumla ilgili aşağıdakilerden hangisi söylenemez?</b>",
 ["Osmanlı ordusu bu hat üzerinden serbestçe asker ve cephane taşıyabilmiştir.", "İtilaf devletleri Anadolu ile güney bölgeleri arasındaki ulaşımı denetlemiştir.",
  "Toros tünellerinin işgali 3 numaralı yer çevresinde gerçekleşmiştir.", "Demiryolu denetimi millî direnişin örgütlenmesini zorlaştırmıştır."],
 ["Doğru bilgi: Ulaşım İtilaf denetimindedir.", "Doğru bilgi: Toros tünelleri Pozantı çevresindedir.", "Doğru bilgi: Ulaşım güçleşmiştir."],
 "Demiryollarının İtilaf denetimine girmesiyle Osmanlı ordusunun asker ve cephane taşıması engellenmiştir.", "Serbest taşıma → yanlış.",
 g=("ust", "V22", [], ["1", "2", "3", "4"], 44), kok_tipi="olumsuz", beceri="harita okuma"))

# 4 K4 pasta · orta
S.append(q("grafikli", "orta", "K4",
 "Grafikte Mondros'tan sonra bir bölgede faaliyet gösteren 40 cemiyetin türlerine göre dağılımı temsilî olarak verilmiştir.\n\n<b>Grafiğe göre bu bölgedeki zararlı cemiyetlerin toplam sayısı kaçtır?</b>",
 ["10", "14", "16", "24"],
 ["Hesap hatası: Yalnız Türklerin kurduğu zararlı cemiyetler alınmış.", "Hesap hatası: Yalnız azınlık cemiyetleri alınmış.", "Hesap hatası: Yararlı cemiyetler hesaplanmış."],
 "Mondros'tan sonra hem millî hem zararlı cemiyetler kurulmuştur; zararlı cemiyetler azınlıklar ve bazı Türkler tarafından kurulmuştur.", "40 × (%35 + %25) = 24.", cevap="D",
 g=("pasta", "Cemiyetlerin türlerine göre dağılımı (temsilî)", CEM), beceri="hesaplama"))

# 5 K5 tablo · orta
S.append(q("görselli", "orta", "K5",
 "Tabloda Mondros'tan sonra faaliyet gösteren bazı cemiyetler, kurucuları ve amaçları verilmiştir.\n\n<b>Tablodaki cemiyetlerin ortak özelliği aşağıdakilerden hangisidir?</b>",
 ["Azınlıklarca kurulup Türk yurdunun bölünmesine yönelik amaçlar taşımaları", "Türk milletinin bağımsızlığını savunmaları",
  "Yalnızca İstanbul'da faaliyet göstermeleri", "Manda yönetimini savunan Türk aydınlarınca kurulmaları"],
 ["Ters bilgi: Bu cemiyetler zararlıdır.", "Ters bilgi: Farklı bölgelerde faaliyet göstermişlerdir.", "Karıştırılan cemiyet: Manda yanlıları Türklerin kurduğu cemiyetlerdir."],
 "Azınlıkların kurduğu cemiyetler, Osmanlı topraklarında kendi devletlerini kurmayı amaçlamıştır.", "Kurucular azınlık + bölücü amaç.",
 g=("gk", "tablo_svg", ["Cemiyet", "Kurucu", "Amacı"],
    [["Mavri Mira", "Rumlar", "Bizans'ı yeniden kurmak"], ["Pontus", "Rumlar", "Karadeniz'de Rum devleti"],
     ["Taşnak ve Hınçak", "Ermeniler", "Doğu'da Ermeni devleti"], ["Etnik-i Eterya", "Rumlar", "Megali İdea'yı gerçekleştirmek"]], [120, 92, 176]),
 beceri="tablo okuma"))

# 6 K6 kavram eşleştirme · kolay
S.append(q("görselli", "kolay", "K6",
 "Şemada Mondros dönemiyle ilgili bazı kavramlar ve açıklamaları verilmiştir.\n\n<b>Doğru eşleştirme aşağıdakilerden hangisidir?</b>",
 ["I-c, II-a, III-d, IV-b", "I-a, II-c, III-d, IV-b", "I-c, II-a, III-b, IV-d", "I-d, II-a, III-c, IV-b"],
 ["Karıştırılan kavram: Manda ile himaye yer değiştirmiş.", "Karıştırılan kavram: Terhis ile ilhak yer değiştirmiş.", "Karıştırılan kavram: Manda ile terhis yer değiştirmiş."],
 "Manda: bir milletin yönetiminin başka bir devlete bırakılması; himaye: bir devletin başka devletin korumasına girmesi; terhis: askerlerin ordudan ayrılması; ilhak: bir toprağın başka devlete katılması.", "I-c, II-a, III-d, IV-b.",
 g=("gk", "eslestir", [("I", "Manda"), ("II", "Himaye"), ("III", "Terhis"), ("IV", "İlhak")],
    [("a", "Bir devletin başka bir devletin korumasına girmesi"), ("b", "Bir toprağın başka bir devlete katılması"),
     ("c", "Bir milletin yönetiminin bir süre başka bir devlete bırakılması"), ("d", "Askerlerin ordudan ayrılarak evlerine gönderilmesi")], "Kavram", "Açıklama"),
 kok_tipi="eşleştirme", beceri="kavram bilgisi"))

# 7 K7 sıralama · kolay
S.append(q("bağlam", "kolay", "K7",
 "Mondros'tan sonra gerçekleşen bazı işgaller şunlardır:\n\nI. Antalya'nın İtalyanlarca işgali\nII. Musul'un İngilizlerce işgali\nIII. İzmir'in Yunanlarca işgali\nIV. Adana'nın Fransızlarca işgali\n\n"
 "<b>Bu işgallerin oluş sırası aşağıdakilerden hangisidir?</b>",
 ["II - IV - I - III", "II - I - IV - III", "IV - II - I - III", "II - IV - III - I"],
 ["Kronoloji: Adana Antalya'dan önce işgal edilmiştir.", "Kronoloji: Musul ilk işgal edilen yerdir.", "Kronoloji: İzmir Antalya'dan sonra işgal edilmiştir."],
 "Musul (Kasım 1918), Adana (Aralık 1918), Antalya (Mart 1919), İzmir (Mayıs 1919).", "II → IV → I → III.", cevap="A", kok_tipi="sıralama", beceri="kronoloji"))

# 8 K8 merdiven · orta
S.append(q("görselli", "orta", "K8",
 "Basamak şemasında Mustafa Kemal'in Mondros'tan sonraki bazı adımları tarih sırasıyla verilmiş, bir basamak boş bırakılmıştır.\n\n<b>Boş basamağa aşağıdakilerden hangisi yazılmalıdır?</b>",
 ["Dokuzuncu Ordu Müfettişi olarak atandı", "Sivas Kongresi'ni topladı", "Yıldırım Orduları Grubu Komutanı oldu", "TBMM Başkanı seçildi"],
 ["Kronoloji: Sivas Kongresi Eylül 1919'dadır.", "Kronoloji: Bu görev ilk basamaktadır.", "Kronoloji: TBMM Nisan 1920'de açılmıştır."],
 "Mustafa Kemal 30 Nisan 1919'da Dokuzuncu Ordu Müfettişi olarak atanmış, 19 Mayıs 1919'da Samsun'a çıkmıştır.", "İstanbul (Kasım 1918) ile Samsun (Mayıs 1919) arası → müfettişlik.",
 g=("ust", "V30", ["Ekim 1918 · Yıldırım Orduları Grubu Komutanı", "Kasım 1918 · İskenderun için telgraf", "13 Kasım 1918 · İstanbul'a geldi", "?",
                   "19 Mayıs 1919 · Samsun'a çıktı"], [], 32), beceri="kronoloji"))

# 9 K9 kartlar D/Y · zor
S.append(q("görselli", "zor", "K9",
 "Kartlarda Mondros'tan sonra kurulan bazı cemiyetlerle ilgili bilgiler verilmiştir.\n\n<b>Kartlardaki bilgilerin doğru (D) ya da yanlış (Y) olarak işaretlenmesi aşağıdakilerden hangisidir?</b>",
 ["D - Y - D - Y", "D - D - D - Y", "Y - Y - D - Y", "D - Y - Y - D"],
 ["Kavram yanılgısı: Teali-i İslam zararlı bir cemiyettir.", "Kavram yanılgısı: Kilikyalılar millî bir cemiyettir.", "Kavram yanılgısı: İngiliz Muhipleri manda yanlısıdır, millî değildir."],
 "Kilikyalılar Adana çevresinde kurulmuş millî bir cemiyettir; Teali-i İslam zararlıdır; Redd-i İlhak İzmir'in Yunanistan'a katılmasına karşıdır; İngiliz Muhipleri İngiliz himayesini savunmuştur.", "D, Y, D, Y.", cevap="A",
 g=("ust", "V13", ["Kilikyalılar Cemiyeti Adana çevresinde kurulan millî bir cemiyettir.", "Teali-i İslam Cemiyeti millî direnişi destekledi.",
                   "Redd-i İlhak, İzmir'in Yunanistan'a katılmasına karşı çıktı.", "İngiliz Muhipleri Cemiyeti tam bağımsızlığı savundu."], [], 32, kart_ek(4)),
 beceri="bilgi değerlendirme"))

# 10 K10 iraksak · orta
S.append(q("görselli", "orta", "K10",
 "Şemada İzmir'in işgalinin bazı sonuçları numaralarla verilmiştir.\n\n<b>Hangi numaralı sonuç yanlıştır?</b>",
 ["1", "2", "3", "4"],
 ["Doğru sonuç: Yurdun pek çok yerinde mitingler yapılmıştır.", "Doğru sonuç: Batı Anadolu'da Kuvâ-yı Millîye birlikleri oluşmuştur.", "Doğru sonuç: Hasan Tahsin ilk kurşunu atmıştır."],
 "İstanbul hükûmeti İzmir'in işgaline karşı savaş ilan etmemiş, halkı sakin olmaya çağırmıştır.", "4. sonuç yanlış.", cevap="D",
 g=("ust", "V10", ["İzmir'in işgali (15 Mayıs 1919)", "1 · Yurdun birçok yerinde mitingler yapıldı.", "2 · Batı Anadolu'da Kuvâ-yı Millîye birlikleri oluştu.",
                   "3 · Hasan Tahsin işgalcilere ilk kurşunu attı.", "4 · İstanbul hükûmeti Yunanistan'a savaş ilan etti."], [], 32), beceri="hata bulma"))

# 11 K12 ağaç taban · zor
S.append(q("görselli", "zor", "K12",
 "Yukarıdaki ağaçta en üstteki kutudan başlanarak her kutudaki yargı doğru ise “D”, yanlış ise “Y” yolundan ilerlenecektir.\n\n<b>Bütün yargıları doğru değerlendiren öğrenci hangi çıkışa ulaşır?</b>",
 ["1", "2", "3", "5"],
 ["Kavram yanılgısı: Paris'te Wilson İlkeleri'ne uyulmamıştır.", "Kronoloji: Paris Barış Konferansı Ocak 1919'da toplanmıştır.", "Kavram yanılgısı: Wilson İlkeleri ABD Başkanı tarafından ilan edilmiştir."],
 "Wilson İlkeleri ABD Başkanı Wilson'ın ilkeleridir (D). Paris Barış Konferansı Ocak 1919'da toplanmıştır (D). Konferansta Wilson İlkeleri'ne uyulmamıştır (Y).", "D → D → Y = 2.", cevap="B",
 g=("ust", "V14", ["Wilson İlkeleri ABD Başkanı tarafından ilan edildi.", "Paris Barış Konferansı Ocak 1919'da toplandı.", "Wilson İlkeleri Osmanlı padişahının ilkeleridir.",
                   "Konferansta Wilson İlkeleri'ne tam olarak uyuldu.", "Konferans Mondros'tan önce toplandı.", "Konferansa yalnız ABD katıldı.", "İlkeler yalnız Avrupa'yı kapsıyordu."], [], 30, agac_ek()),
 beceri="değerlendirme"))

# 12 Tip3c varsayım · zor
S.append(q("bağlam + uzun şıklı", "zor", "Tip3c",
 "Mondros'un 24. maddesine göre Doğu Anadolu'daki altı vilayette karışıklık çıkarsa İtilaf devletleri bu vilayetleri işgal edebilecekti. Bu maddenin ardından bölgede Ermeni cemiyetleri faaliyetlerini artırdı.\n\n"
 "<b>Antlaşmada bu madde bulunmasaydı aşağıdakilerden hangisi beklenirdi?</b>",
 ["İtilaf devletlerinin Doğu Anadolu'da bir Ermeni devleti kurma girişimi hukuki dayanaktan yoksun kalırdı.",
  "Osmanlı Devleti'nin Birinci Dünya Savaşı'ndaki bütün kayıpları geri verilirdi.",
  "İzmir'in Yunanlar tarafından işgal edilmesi önlenirdi.",
  "Boğazlar İtilaf devletlerine kapalı kalırdı."],
 ["Dayanaksız: Madde savaş kayıplarıyla ilgili değildir.", "İlgisiz çıkarım: İzmir'in işgali bu maddeye bağlı değildir.", "İlgisiz çıkarım: Boğazlar ayrı bir maddeyle açılmıştır."],
 "24. madde, Doğu Anadolu'da bir Ermeni devleti kurulmasına zemin hazırlamak amacıyla konmuştur.", "Madde yok → Ermeni devleti girişimine dayanak yok.", kok_tipi="varsayım", beceri="varsayım"))

O = [
 oy("Grafikte Mondros'tan sonra bir bölgede faaliyet gösteren 40 cemiyetin türlerine göre dağılımı temsilî olarak verilmiştir.",
    [("Grafiğe göre bu bölgedeki yararlı (millî) cemiyet sayısını hesaplayınız.", 5, "40 × %40 = 16."),
     ("Bazı Türklerin de zararlı cemiyetler kurmasının nedenlerini açıklayınız.", 10, "Kurtuluşun büyük bir devletin mandasında olduğu düşüncesi, saltanatı ve kişisel çıkarları koruma isteği, İngiliz desteğiyle ayrılıkçı hedefler.")],
    g=("pasta", "Cemiyetlerin türlerine göre dağılımı (temsilî)", CEM)),
 oy("Haritada İstanbul'dan Halep'e uzanan demiryolu gösterilmiştir (1 İstanbul, 2 Konya, 3 Pozantı, 4 Halep).",
    [("Mondros'a göre bu demiryolunun kimin denetimine bırakıldığını yazınız.", 5, "İtilaf devletlerinin."),
     ("Ulaşım ve haberleşmenin İtilaf denetimine girmesinin millî direnişe etkisini açıklayınız.", 10, "Asker ve cephane taşımak zorlaştı; haberleşme denetlendiği için direnişin örgütlenmesi ve haberlerin yayılması güçleşti.")],
    g=("ust", "V22", [], ["1", "2", "3", "4"], 44)),
 oy("Mavri Mira, Pontus, Taşnak ve Hınçak gibi cemiyetler Mondros'tan sonra azınlıklar tarafından kuruldu.",
    [("Pontus Rum Cemiyeti'nin amacını yazınız.", 5, "Karadeniz kıyılarında bir Rum devleti kurmak."),
     ("Azınlık cemiyetlerinin faaliyetlerinin halkın tutumunu nasıl etkilediğini açıklayınız.", 10, "Türk halkı yurdunun bölüneceği tehlikesini gördü; bu cemiyetlere karşı bölgesel millî cemiyetler kurarak örgütlendi.")]),
 oy("Mondros'a göre Osmanlı ordusu terhis edildi, savaş gemileri teslim edildi; Hicaz, Yemen, Suriye ve Irak'taki garnizonlar İtilaf'a teslim oldu.",
    [("Bu maddelerin Osmanlı Devleti'ne etkisini bir cümleyle yazınız.", 5, "Osmanlı Devleti'nin savunma gücü ortadan kalktı."),
     ("Mustafa Kemal'in bu maddelerin uygulanmasına karşı tutumunu açıklayınız.", 10, "Terhisin ve silah tesliminin geciktirilmesini istedi; ordunun ve silahların korunmasının işgallere karşı direniş için zorunlu olduğunu savundu.")]),
]
if __name__ == "__main__": set_kaydet("3", 9, S, O, tohum=2)
