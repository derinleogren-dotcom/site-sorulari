from arac import *
S = []
GON = (["Haziran 1919", "Ağustos 1919", "Aralık 1919", "Haziran 1920"], [("Gönüllü sayısı", [5, 12, 18, 24], 0)])
KAD = ["Cepheye cephaneyi biz taşıyacağız!"]

# 1 K2 kadınlar kağnı · kolay
S.append(q("görselli", "kolay", "K2",
 "Görselde Millî Mücadele yıllarında kağnıyla cephane taşıyan kadınlar ve söyledikleri söz canlandırılmıştır.\n\n<b>Görsel aşağıdakilerden hangisini en iyi yansıtır?</b>",
 ["Millî Mücadele'ye kadın erkek bütün halkın katıldığını", "Kadınların yalnızca şehirlerde çalıştığını",
  "Cephanenin İtilaf devletlerince taşındığını", "Kuvâ-yı Millîye'nin halktan destek görmediğini"],
 ["Dayanaksız: Görsel kırsalda geçmektedir.", "Ters bilgi: Cephaneyi Türk kadınları taşımaktadır.", "Ters bilgi: Halk Kuvâ-yı Millîye'yi desteklemiştir."],
 "Kadınlar cepheye cephane taşımış, Kuvâ-yı Millîye'ye her türlü desteği vermiştir.", "Kadın + kağnı + cephane → bütün halkın katılımı.",
 g=("ust", "V24", KAD, [], 44), beceri="görsel okuma"))

# 2 K1 öncüllü · zor
S.append(q("öncüllü", "zor", "K1",
 "Güney Cephesi'nde Kuvâ-yı Millîye ile ilgili şu bilgiler verilmiştir:\n\n"
 "I. Maraş'ta Fransızlara karşı ilk kurşunu Sütçü İmam atmıştır.\nII. Antep'in savunmasında Şahin Bey öne çıkmıştır.\n"
 "III. Urfa halkı Fransız işgaline karşı direnerek şehri kurtarmıştır.\nIV. Güney'deki Kuvâ-yı Millîye birlikleri esas olarak Yunanlara karşı savaşmıştır.\n\n"
 "<b>Bunlardan hangileri doğrudur?</b>",
 ["I, II ve III", "I ve II", "II ve IV", "I, III ve IV"],
 ["Eksik değerlendirme: Urfa'nın direnişi de doğrudur.", "Karıştırılan cephe: Güney'de Fransızlara karşı savaşılmıştır.", "Karıştırılan cephe: IV yanlıştır."],
 "Güney'de Kuvâ-yı Millîye Fransızlara ve onların desteklediği Ermeni birliklerine karşı Maraş, Antep ve Urfa'da direnmiştir.", "I, II, III.", cevap="A", beceri="bilgi değerlendirme"))

# 3 K3 Güney haritası · orta
S.append(q("görselli", "orta", "K3",
 "Haritada Güney'deki bazı şehirler numaralarla gösterilmiştir (1 Adana, 2 Antep, 3 Maraş, 4 Urfa, 5 Mersin).\n\n<b>Haritayla ilgili aşağıdakilerden hangisi söylenemez?</b>",
 ["3 numaralı şehir Yunanlara karşı yaptığı direnişle tanınır.", "2 numaralı şehrin savunmasında Şahin Bey öne çıkmıştır.",
  "1 ve 5 numaralı şehirler Fransızlar tarafından işgal edilmiştir.", "4 numaralı şehir halkın direnişiyle Fransızlardan kurtarılmıştır."],
 ["Doğru bilgi: Şahin Bey Antep'i savunmuştur.", "Doğru bilgi: Adana ve Mersin Fransız işgaline uğramıştır.", "Doğru bilgi: Urfa Nisan 1920'de kurtarılmıştır."],
 "Maraş, Fransızlara karşı yaptığı direnişle tanınır ve Şubat 1920'de kurtarılmıştır.", "Maraş → Fransız, Yunan değil.",
 g=("ust", "V02", [], ["1", "2", "3", "4", "5"], 44), kok_tipi="olumsuz", beceri="harita okuma"))

# 4 K4 çizgi · orta
S.append(q("grafikli", "orta", "K4",
 "Grafikte Batı Anadolu'daki Kuvâ-yı Millîye birliklerinde bulunan gönüllü sayısı temsilî olarak verilmiştir.\n\n"
 "<b>Grafiğe göre Haziran 1920'deki gönüllü sayısı, Haziran 1919'dakinin kaç katıdır?</b>",
 ["2,4", "3", "4,8", "6"],
 ["Hesap hatası: Ağustos 1919 değeri alınmış.", "Hesap hatası: Aralık 1919'a göre artış alınmış.", "Hesap hatası: Bölme yanlış yapılmış."],
 "İşgaller yayıldıkça Kuvâ-yı Millîye'ye katılım artmıştır.", "24 ÷ 5 = 4,8.", cevap="C",
 g=("cizgi", "Batı Anadolu'da gönüllüler (bin, temsilî)", GON[0], GON[1], "bin kişi"), beceri="hesaplama"))

# 5 K5 tablo · orta
S.append(q("görselli", "orta", "K5",
 "Tabloda Millî Mücadele'nin başlarında farklı bölgelerdeki mücadeleye ait bazı bilgiler verilmiştir.\n\n<b>Tabloya göre aşağıdakilerden hangisine ulaşılabilir?</b>",
 ["Doğu'daki mücadele, Kuvâ-yı Millîye'den çok düzenli birliklerle yürütülmüştür.", "Bütün bölgelerde aynı düşmana karşı savaşılmıştır.",
  "Güney'de mücadeleyi yalnızca düzenli ordu yürütmüştür.", "Batı'da Ermeni birliklerine karşı savaşılmıştır."],
 ["Ters bilgi: Düşmanlar bölgelere göre farklıdır.", "Ters bilgi: Güney'de halk direnişi öne çıkmıştır.", "Karıştırılan düşman: Batı'da Yunanlara karşı savaşılmıştır."],
 "Batı'da Yunanlara, Güney'de Fransızlara karşı Kuvâ-yı Millîye; Doğu'da ise Ermenilere karşı Kâzım Karabekir komutasındaki düzenli ordu savaşmıştır.", "Doğu → 15. Kolordu.",
 g=("gk", "tablo_svg", ["Bölge", "Düşman", "Öne çıkanlar"],
    [["Batı", "Yunanlar", "Efeler, Yüzbaşı Ali Bey"], ["Güney", "Fransızlar ve Ermeni birlikleri", "Sütçü İmam, Şahin Bey"], ["Doğu", "Ermeniler", "15. Kolordu (düzenli birlik)"]], [70, 160, 158]),
 beceri="tablo okuma"))

# 6 K6 eşleştirme · kolay
S.append(q("görselli", "kolay", "K6",
 "Şemada Millî Mücadele'deki kahramanlıkları nedeniyle bazı şehirlere verilen unvanlar karışık olarak verilmiştir.\n\n<b>Doğru eşleştirme aşağıdakilerden hangisidir?</b>",
 ["I-c, II-a, III-b", "I-a, II-c, III-b", "I-b, II-a, III-c", "I-c, II-b, III-a"],
 ["Karıştırılan unvan: Maraş ile Antep yer değiştirmiş.", "Karıştırılan unvan: Maraş ile Urfa yer değiştirmiş.", "Karıştırılan unvan: Antep ile Urfa yer değiştirmiş."],
 "Maraş'a “Kahraman”, Antep'e “Gazi”, Urfa'ya “Şanlı” unvanı verilmiştir.", "I-c, II-a, III-b.",
 g=("gk", "eslestir", [("I", "Maraş"), ("II", "Antep"), ("III", "Urfa")], [("a", "Gazi"), ("b", "Şanlı"), ("c", "Kahraman")], "Şehir", "Unvan"),
 kok_tipi="eşleştirme", beceri="kavram bilgisi"))

# 7 K7 venn · orta
S.append(q("görselli", "orta", "K7",
 "Venn şemasında Batı ve Güney'deki Kuvâ-yı Millîye direnişine ait bazı özellikler verilmiş, ortak alan boş bırakılmıştır.\n\n<b>Ortak alana aşağıdakilerden hangisi yazılabilir?</b>",
 ["Halkın gönüllü katılımıyla oluşması", "Yunanlara karşı savaşılması", "Fransızlara karşı savaşılması", "Kâzım Karabekir komutasında yürütülmesi"],
 ["Farklılık: Yalnız Batı'ya aittir.", "Farklılık: Yalnız Güney'e aittir.", "Karıştırılan cephe: Kâzım Karabekir Doğu'dadır."],
 "Batı'da ve Güney'de Kuvâ-yı Millîye halkın gönüllü katılımıyla oluşmuş, farklı düşmanlara karşı savaşmıştır.", "Ortak → gönüllülük.",
 g=("gk", "venn", "Batı", "Güney", ["Yunanlara karşı", "Efeler"], ["?"], ["Fransızlara karşı", "Maraş, Antep, Urfa"]),
 kok_tipi="karşılaştırma", beceri="karşılaştırma"))

# 8 K8 zaman şeridi 6 · kolay
S.append(q("görselli", "kolay", "K8",
 "Zaman şeridinde Güney'deki bazı gelişmeler tarih sırasıyla verilmiş, kesikli kutu boş bırakılmıştır.\n\n<b>Kesikli kutuya aşağıdakilerden hangisi yazılmalıdır?</b>",
 ["Maraş Fransızlardan kurtarıldı", "İzmir Yunanlarca işgal edildi", "Mondros imzalandı", "TBMM açıldı"],
 ["Kronoloji: İzmir Mayıs 1919'da işgal edilmiştir.", "Kronoloji: Mondros Ekim 1918'dedir.", "Kronoloji: TBMM 23 Nisan 1920'de açılmıştır."],
 "Maraş, halkın direnişiyle 12 Şubat 1920'de Fransızlardan kurtarılmıştır.", "Şubat 1920 + Güney → Maraş.",
 g=("ust", "V31", ["Aralık 1918 · Fransızlar Adana'yı işgal etti", "Kasım 1919 · Maraş, Antep, Urfa Fransızlara bırakıldı", "Şubat 1920 · ?",
                   "Nisan 1920 · Urfa kurtarıldı", "Ağustos 1920 · Pozantı Kongresi", "Şubat 1921 · Antep'e “Gazi” unvanı verildi"], [], 28), beceri="kronoloji"))

# 9 K9 D/Y Türkiye haritası · orta
S.append(q("görselli", "orta", "K9",
 "Haritada Millî Mücadele'nin başlarında direnişin görüldüğü bazı yerler numaralarla gösterilmiştir (1 Ayvalık, 2 İzmir, 3 Adana, 4 Maraş, 5 Urfa, 6 Kars).\n\n"
 "I. 1 numaralı yerde Yunanlara karşı direniş yapılmıştır.\nII. 6 numaralı yer çevresinde Ermenilere karşı düzenli birlikler savaşmıştır.\n"
 "III. 4 numaralı yerde İtalyanlara karşı direniş yapılmıştır.\nIV. 2 numaralı yerde işgalcilere ilk kurşun atılmıştır.\n\n"
 "<b>Yargıların doğru (D) ya da yanlış (Y) olarak işaretlenmesi aşağıdakilerden hangisidir?</b>",
 ["D - D - Y - D", "D - D - D - D", "D - Y - Y - D", "Y - D - Y - D"],
 ["Karıştırılan düşman: Maraş'ta Fransızlara karşı savaşılmıştır.", "Kavram yanılgısı: Doğu'da 15. Kolordu savaşmıştır.", "Bilgi eksikliği: Ayvalık'ta Yunanlara karşı direnilmiştir."],
 "Ayvalık'ta Yunanlara, Maraş'ta Fransızlara karşı direnilmiş; Doğu'da düzenli birlikler savaşmış; İzmir'de Hasan Tahsin ilk kurşunu atmıştır.", "D, D, Y, D.", cevap="A",
 g=("ust", "V19", [], [str(i) for i in range(1, 7)], 44), beceri="harita okuma"))

# 10 K13 görüş · orta
S.append(q("görselli", "orta", "K13",
 "Görselde soldan sağa Can, Zeynep ve Ali, Güney'deki Kuvâ-yı Millîye direnişi hakkında konuşmaktadır.\n\n<b>Hangi öğrencilerin söyledikleri doğrudur?</b>",
 ["Zeynep ve Ali", "Yalnız Zeynep", "Can ve Ali", "Can, Zeynep ve Ali"],
 ["Eksik değerlendirme: Ali'nin sözü de doğrudur.", "Karıştırılan düşman: Can'ın sözü yanlıştır.", "Karıştırılan düşman: Güney'de Yunanlara karşı savaşılmamıştır."],
 "Güney'de Kuvâ-yı Millîye Fransızlara karşı savaşmış; Maraş ve Antep halkı büyük fedakârlık göstermiştir.", "Can Y, Zeynep D, Ali D.",
 g=("ust", "V10", ["Güney'deki birlikler Yunanlara karşı savaştı.", "Maraş halkı şehrini kendi gücüyle kurtardı.", "Antep'in savunmasında Şahin Bey öne çıktı."], [], 36),
 kok_tipi="görüş", beceri="değerlendirme"))

# 11 K11 hipotez-kanıt kale · zor
S.append(q("görselli", "zor", "K11",
 "Görselde 1920'de bir Güney şehrinin kalesi önünde savunmaya hazırlanan halk canlandırılmıştır. Bir öğrenci şu hipotezi kurmuştur: "
 "“Güney'de halk, düzenli ordu gelmeden Fransızlara karşı kendi gücüyle direnmiştir.”\n\n<b>Aşağıdakilerden hangisi bu hipotezi en güçlü biçimde destekler?</b>",
 ["Antep'in aylarca süren savunmasının çoğunlukla şehir halkı tarafından yürütülmesi", "Fransızların Adana ve Mersin'i işgal etmesi",
  "Mondros'un Alman askerlerinin ülkeyi terk etmesini öngörmesi", "Doğu'da Ermenilere karşı 15. Kolordunun savaşması"],
 ["İlgisiz kanıt: İşgal, direnişi göstermez.", "İlgisiz kanıt: Bu, Mondros maddesidir.", "İlgisiz kanıt: Bu, Doğu'daki düzenli birliklerle ilgilidir."],
 "Antep, Maraş ve Urfa'da direniş, düzenli ordu olmadan halkın kendi gücüyle yürütülmüştür.", "Halkın yürüttüğü savunma → hipotez desteklenir.",
 g=("ust", "V23", ["Güney'de bir şehir, 1920 (temsilî)"], [], 40), kok_tipi="hipotez", beceri="kanıt değerlendirme"))

# 12 Tip3k karar · zor
S.append(q("bağlam + uzun şıklı", "zor", "Tip3k",
 "1919 yazında Batı Anadolu'da bir efenin birliği yalnızca birkaç yüz gönüllüden oluşmaktadır. Düzenli bir ordu yoktur ve karşılarında çok daha kalabalık, iyi donanımlı bir Yunan kuvveti ilerlemektedir.\n\n"
 "<b>Bu efenin alacağı en uygun karar aşağıdakilerden hangisidir?</b>",
 ["Dağlık araziyi kullanarak baskınlarla düşmanı yıpratmak ve ilerleyişini yavaşlatmak",
  "Birliğini açık arazide toplayıp düşmanla tek bir meydan savaşına girmek",
  "Birliğini dağıtıp gönüllüleri evlerine göndermek",
  "Düşmanla anlaşarak bölgenin yönetimini ona bırakmak"],
 ["Gerçekçi değil: Kalabalık ve donanımlı orduyla açık savaş ağır kayba yol açar.", "Ters tutum: Direniş bırakılmış olur.", "Ters tutum: İşgal kabul edilmiş olur."],
 "Kuvâ-yı Millîye, sayıca az olduğu için baskın ve vur-kaç yöntemleriyle düşmanı yıpratmış, ilerleyişini yavaşlatmıştır.", "Az kuvvet + güçlü düşman → baskınla yıpratma.",
 kok_tipi="karar", beceri="karar verme"))

# 13 K10 notlar · kolay
S.append(q("bağlam", "kolay", "K10",
 "Merve'nin Kuvâ-yı Millîye'ye halkın desteği ile ilgili notları şunlardır:\n\n"
 "1. Kadınlar cepheye kağnılarla cephane taşıdı.\n2. Kara Fatma gibi kadınlar Kuvâ-yı Millîye birliklerinde savaştı.\n"
 "3. Halk birliklere yiyecek ve giyecek yardımı yaptı.\n4. Kuvâ-yı Millîye'nin bütün giderlerini İstanbul hükûmeti karşıladı.\n\n<b>Merve'nin hangi numaralı notu yanlıştır?</b>",
 ["1", "2", "3", "4"],
 ["Doğru not: Kadınlar cephane taşımıştır.", "Doğru not: Kara Fatma Kuvâ-yı Millîye'de savaşmıştır.", "Doğru not: Halk yardım etmiştir."],
 "Kuvâ-yı Millîye'nin ihtiyaçları halkın bağışlarıyla karşılanmış; İstanbul hükûmeti Kuvâ-yı Millîye'ye karşı çıkmıştır.", "4. not yanlış.", cevap="D", beceri="hata bulma"))

O = [
 oy("Haritada Güney'deki bazı şehirler numaralarla gösterilmiştir (1 Adana, 2 Antep, 3 Maraş, 4 Urfa, 5 Mersin).",
    [("2, 3 ve 4 numaralı şehirlere verilen unvanları yazınız.", 6, "Antep: Gazi, Maraş: Kahraman, Urfa: Şanlı (her biri 2 puan)."),
     ("Bu şehirlerin direnişinin Millî Mücadele açısından önemini açıklayınız.", 9, "Düzenli ordu olmadan halkın kendi gücüyle işgalciye karşı başarı kazanılabileceğini gösterdi; Fransızların Güney'de ilerlemesini engelledi ve millî moral sağladı.")],
    g=("ust", "V02", [], ["1", "2", "3", "4", "5"], 44)),
 oy("Grafikte Batı Anadolu'daki Kuvâ-yı Millîye birliklerinde bulunan gönüllü sayısı temsilî olarak verilmiştir.",
    [("Grafiğe göre en büyük artışın yaşandığı dönemi yazınız.", 5, "Haziran-Ağustos 1919 (7 bin)."),
     ("Gönüllü sayısının artmasının nedenlerini açıklayınız.", 10, "Yunan ilerleyişi ve işgalcilerin halka kötü davranması tepkiyi büyüttü; kongreler ve cemiyetler halkı örgütledi.")],
    g=("cizgi", "Batı Anadolu'da gönüllüler (bin, temsilî)", GON[0], GON[1], "bin kişi")),
 oy("Görselde Millî Mücadele yıllarında kağnıyla cephane taşıyan kadınlar canlandırılmıştır.",
    [("Kuvâ-yı Millîye'de savaşan bir kadın kahramanın adını yazınız.", 5, "Kara Fatma, Halime Çavuş, Tayyar Rahmiye gibi (biri)."),
     ("Kadınların Millî Mücadele'ye katılmasının önemini açıklayınız.", 10, "Cepheye cephane ve yiyecek ulaştırıldı; direnişin bütün milletin mücadelesi olduğu ortaya çıktı; millî birlik güçlendi.")],
    g=("ust", "V24", KAD, [], 44)),
 oy("Maraş'ta Fransız askerlerinin halka kötü davranması üzerine Sütçü İmam ilk kurşunu attı ve halk ayaklanarak Şubat 1920'de şehri kurtardı.",
    [("Maraş'ın kurtuluşunda öne çıkan kişiyi yazınız.", 5, "Sütçü İmam."),
     ("Maraş'ın kurtuluşunun Güney'deki diğer şehirlere etkisini açıklayınız.", 10, "Diğer şehirlerin halkını cesaretlendirdi; Urfa ve Antep'te direniş güçlendi; Fransızların bölgede tutunamayacağını gösterdi.")]),
]
if __name__ == "__main__": set_kaydet("4", 2, S, O, tohum=1)
