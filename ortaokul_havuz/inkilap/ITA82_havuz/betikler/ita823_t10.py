from arac import *
S = []
GEMI = (["Kasım 1918", "Aralık 1918", "Mart 1919", "Mayıs 1919"], [("Gemi sayısı", [60, 45, 30, 40], 0)])
TES = ["TESLİM TUTANAĞI (Kasım 1918): 40 top, 2.000 tüfek ve 300 sandık cephane teslim edildi."]

# 1 K2 silah deposu · kolay
S.append(q("görselli", "kolay", "K2",
 "Görselde Kasım 1918'de bir cephanelik önünde asılan tutanak temsilî olarak canlandırılmıştır.\n\n<b>Bu tutanak Mondros Ateşkes Antlaşması'nın hangi maddesinin uygulandığını gösterir?</b>",
 ["Silah ve cephanenin İtilaf devletlerine teslim edilmesi", "Boğazların İtilaf gemilerine açılması",
  "Telgraf ve telsizin İtilaf denetimine verilmesi", "Altı vilayette karışıklık çıkarsa işgal yapılabilmesi"],
 ["İlgisiz madde: Tutanakta gemi geçişi yoktur.", "İlgisiz madde: Tutanakta haberleşmeden söz edilmez.", "İlgisiz madde: Tutanak işgalle değil silah teslimiyle ilgilidir."],
 "Mondros ile Osmanlı ordusunun silah ve cephanesinin İtilaf devletlerine teslim edilmesi kararlaştırılmıştır.", "Top + tüfek + cephane teslimi.",
 g=("ust", "V26", TES, [], 36), beceri="görsel okuma"))

# 2 K1 öncüllü · orta
S.append(q("öncüllü", "orta", "K1",
 "Mondros Ateşkes Antlaşması'nın Osmanlı Devleti açısından sonuçları ile ilgili şu yargılar ileri sürülmüştür:\n\n"
 "I. Osmanlı Devleti fiilen sona ermiştir.\nII. Devletin kendini savunacak gücü kalmamıştır.\nIII. Osmanlı Devleti tam bağımsızlığını güvenceye almıştır.\nIV. Anadolu'da işgallerin yolu açılmıştır.\n\n"
 "<b>Bu yargılardan hangileri doğrudur?</b>",
 ["I, II ve IV", "I ve II", "II ve III", "I, III ve IV"],
 ["Eksik değerlendirme: İşgallerin yolu da açılmıştır.", "Ters bilgi: III yanlıştır.", "Ters bilgi: Bağımsızlık tehlikeye girmiştir."],
 "Mondros ile Osmanlı Devleti fiilen sona ermiş, savunma gücünü yitirmiş ve işgallerin önü açılmıştır.", "I, II, IV.", cevap="A", beceri="değerlendirme"))

# 3 K3 Vilayet-i Sitte haritası · kolay
S.append(q("görselli", "kolay", "K3",
 "Haritada Doğu Anadolu'daki bazı şehirler numaralarla gösterilmiştir (1 Erzurum, 2 Van, 3 Bitlis, 4 Diyarbakır, 5 Harput, 6 Sivas, 7 Kars).\n\n"
 "<b>Numaralı yerlerden hangisi Mondros'un 24. maddesinde sözü edilen altı vilayetten biri değildir?</b>",
 ["1", "3", "6", "7"],
 ["Altı vilayetten biri: Erzurum.", "Altı vilayetten biri: Bitlis.", "Altı vilayetten biri: Sivas."],
 "Vilayet-i Sitte Erzurum, Van, Bitlis, Diyarbakır, Harput (Mamuretülaziz) ve Sivas'tır; Kars bunların arasında yoktur.", "7 Kars → değil.", cevap="D",
 g=("ust", "V19", [], [str(i) for i in range(1, 8)], 44), kok_tipi="olumsuz", beceri="harita okuma"))

# 4 K4 çizgi · orta
S.append(q("grafikli", "orta", "K4",
 "Grafikte İstanbul'da demirli bulunan İtilaf savaş gemilerinin sayısı temsilî olarak verilmiştir.\n\n<b>Grafiğe göre Kasım 1918'den Mart 1919'a kadar gemi sayısı yüzde kaç azalmıştır?</b>",
 ["%25", "%30", "%50", "%60"],
 ["Hesap hatası: Kasım-Aralık azalması alınmış.", "Hesap hatası: Fark yüzde gibi okunmuş.", "Hesap hatası: Oran yanlış kurulmuş."],
 "İtilaf donanması 13 Kasım 1918'de İstanbul'a gelmiş, şehir fiilen İtilaf denetimine girmiştir.", "(60 − 30) ÷ 60 = %50.", cevap="C",
 g=("cizgi", "İstanbul'daki İtilaf gemileri (temsilî)", GEMI[0], GEMI[1], "gemi"), beceri="hesaplama"))

# 5 K5 tablo · orta
S.append(q("görselli", "orta", "K5",
 "Tabloda Mondros'tan sonraki bazı işgallerin tarihi, yeri ve işgalci devleti verilmiştir.\n\n<b>Tabloya göre aşağıdakilerden hangisine ulaşılabilir?</b>",
 ["İşgaller, ateşkesten sonraki yedi ay içinde farklı devletlerce Anadolu'nun farklı bölgelerine yayılmıştır.",
  "İşgallerin tamamı tek bir devlet tarafından yapılmıştır.", "İşgaller yalnızca kıyı şehirleriyle sınırlı kalmıştır.", "İşgaller ateşkesten önce başlamıştır."],
 ["Ters bilgi: Dört farklı devlet vardır.", "Ters bilgi: Musul bir iç bölge şehridir.", "Ters bilgi: Bütün tarihler ateşkesten sonradır."],
 "Mondros'tan sonra İngiliz, Fransız, İtalyan ve Yunan işgalleri Anadolu'nun farklı bölgelerine yayılmıştır.", "4 devlet + farklı bölgeler + Kasım-Mayıs.",
 g=("gk", "tablo_svg", ["Tarih", "Yer", "İşgalci"],
    [["Kasım 1918", "Musul", "İngiltere"], ["Aralık 1918", "Adana", "Fransa"], ["Mart 1919", "Antalya", "İtalya"],
     ["Mart 1919", "Samsun", "İngiltere"], ["Mayıs 1919", "İzmir", "Yunanistan"]], [130, 120, 138]),
 beceri="tablo okuma"))

# 6 K6 eşleştirme · kolay
S.append(q("görselli", "kolay", "K6",
 "Şemada Mondros döneminde öne çıkan bazı kişiler ve ilgili oldukları gelişmeler verilmiştir.\n\n<b>Doğru eşleştirme aşağıdakilerden hangisidir?</b>",
 ["I-c, II-a, III-d, IV-b", "I-a, II-c, III-d, IV-b", "I-c, II-a, III-b, IV-d", "I-c, II-d, III-a, IV-b"],
 ["Karıştırılan kişi: Rauf Bey ile Hasan Tahsin yer değiştirmiş.", "Karıştırılan kişi: Halide Edip ile Mustafa Kemal yer değiştirmiş.", "Karıştırılan kişi: Rauf Bey ile Halide Edip yer değiştirmiş."],
 "Hasan Tahsin ilk kurşunu atmış, Rauf Bey Mondros'u imzalamış, Halide Edip Sultanahmet'te konuşmuş, Mustafa Kemal İskenderun çıkarmasına karşı çıkmıştır.", "I-c, II-a, III-d, IV-b.",
 g=("gk", "eslestir", [("I", "Hasan Tahsin"), ("II", "Rauf Bey"), ("III", "Halide Edip"), ("IV", "Mustafa Kemal")],
    [("a", "Mondros'u Osmanlı adına imzaladı."), ("b", "İskenderun çıkarmasına karşı çıktı."), ("c", "İzmir'de işgalcilere ilk kurşunu attı."), ("d", "Sultanahmet mitinginde konuştu.")], "Kişi", "Gelişme"),
 kok_tipi="eşleştirme", beceri="sınıflama"))

# 7 K8 gazete boşluk · kolay
S.append(q("görselli", "kolay", "K8",
 "Görselde 16 Mayıs 1919 tarihli temsilî bir gazete sayfası verilmiştir. Manşetteki bir sözcük silinmiştir.\n\n<b>Manşetteki boşluğa aşağıdakilerden hangisi yazılmalıdır?</b>",
 ["YUNAN", "İTALYAN", "FRANSIZ", "İNGİLİZ"],
 ["Karıştırılan devlet: İtalyanlar Antalya'yı işgal etmiştir.", "Karıştırılan devlet: Fransızlar Adana'yı işgal etmiştir.", "Karıştırılan devlet: İngilizler Musul'u ve İstanbul'u işgal etmiştir."],
 "15 Mayıs 1919'da İzmir'e Yunan askerleri çıkmıştır.", "İzmir → Yunan.",
 g=("ust", "V28", ["İZMİR'E ……… ASKERİ ÇIKTI", "16 Mayıs 1919 (temsilî)", ""], [], 38), beceri="kavram bilgisi"))

# 8 K9 D/Y Karadeniz · orta
S.append(q("görselli", "orta", "K9",
 "Haritada Doğu Karadeniz ve çevresindeki bazı yerler gösterilmiştir (1 Samsun, 2 Trabzon, 3 Batum, 4 Kars, 5 Erzurum).\n\n"
 "I. 2 numaralı yerde, bölgenin Rumlara verilmesine karşı millî bir cemiyet kurulmuştur.\nII. 4 numaralı yer, 24. maddede sözü edilen altı vilayetten biridir.\n"
 "III. 3 numaralı yer Mondros'tan sonra İngilizlerce işgal edilmiştir.\nIV. 5 numaralı yerde Şark Vilayetleri Müdafaa-i Hukuk Cemiyeti faaliyet göstermiştir.\n\n"
 "<b>Yargıların doğru (D) ya da yanlış (Y) olarak işaretlenmesi aşağıdakilerden hangisidir?</b>",
 ["D - Y - D - D", "D - D - D - D", "Y - Y - D - D", "D - Y - Y - D"],
 ["Kavram yanılgısı: Kars altı vilayetten biri değildir.", "Bilgi eksikliği: Trabzon'da Muhafaza-i Hukuk-ı Milliye kurulmuştur.", "Kavram yanılgısı: Batum İngilizlerce işgal edilmiştir."],
 "Trabzon'da Muhafaza-i Hukuk-ı Milliye kurulmuş; Kars altı vilayetten değildir; Batum İngiliz işgaline uğramış; Erzurum'da Şark Vilayetleri Müdafaa-i Hukuk çalışmıştır.", "D, Y, D, D.", cevap="A",
 g=("ust", "V23", [], ["1", "2", "3", "4", "5"], 44), beceri="harita okuma"))

# 9 K13 görüş · orta
S.append(q("bağlam", "orta", "K13",
 "Mondros Ateşkes Antlaşması hakkında üç öğrenci şunları söylemiştir:\n\n"
 "Ece: “Antlaşmanın bazı maddeleri belirsiz bırakıldığı için işgallere dayanak oluşturdu.”\nKaan: “Antlaşma ile Osmanlı Devleti savaşı kazanmış sayıldı.”\n"
 "Duru: “Antlaşma ile ulaşım ve haberleşme İtilaf devletlerinin denetimine girdi.”\n\n<b>Hangi öğrencilerin söyledikleri doğrudur?</b>",
 ["Ece ve Duru", "Yalnız Ece", "Kaan ve Duru", "Ece, Kaan ve Duru"],
 ["Eksik değerlendirme: Duru'nun sözü de doğrudur.", "Ters bilgi: Kaan'ın sözü yanlıştır.", "Ters bilgi: Osmanlı Devleti yenik sayılmıştır."],
 "Mondros, yenilgiyi kabul eden ağır bir ateşkestir; belirsiz maddeleri işgallere dayanak olmuş, ulaşım ve haberleşme İtilaf'a bırakılmıştır.", "Ece D, Kaan Y, Duru D.",
 kok_tipi="görüş", beceri="değerlendirme"))

# 10 K12 ağaç · zor
S.append(q("görselli", "zor", "K12",
 "Yukarıdaki etkinlikte Y1'den başlanarak her yargı doğru (D) ya da yanlış (Y) olarak değerlendirilip ilerlenecektir.\n\n<b>Bütün değerlendirmeleri doğru yapan öğrenci hangi çıkışa ulaşır?</b>",
 ["2", "5", "6", "7"],
 ["Kavram yanılgısı: İngiliz Muhipleri manda yanlısıdır, millî değildir.", "Kavram yanılgısı: Kilikyalılar Adana çevresinde kurulmuştur.", "Kavram yanılgısı: Ordu terhis edilmiştir; Kilikyalılar Trakya'da kurulmamıştır."],
 "İngiliz Muhipleri millî bir cemiyet değildir (Y). Ordu terhis edilmiştir (D). Kilikyalılar Adana çevresinde kurulmuştur (Y; Trakya'da değil).", "Y → D → Y = 6.", cevap="C",
 g=("gk", "agac", ["İngiliz Muhipleri Cemiyeti millî bir cemiyettir.", "Mondros ile Osmanlı ordusu terhis edildi.",
                   "Kilikyalılar Cemiyeti Trakya'da kuruldu."]), beceri="değerlendirme"))

# 11 H1 telgraf · zor
S.append(q("uzun şıklı + görselli", "zor", "H1",
 "Görselde 1919 başında Erzurum'daki bir millî cemiyetin İstanbul hükûmetine çektiği telgraf temsilî olarak verilmiştir.\n\n<b>Bu telgrafa göre aşağıdakilerden hangisi söylenebilir?</b>",
 ["Halk, hükûmetin kendisini koruyamayacağını düşünmeye başlamış ve kendi örgütlenmesine yönelmiştir.",
  "Halk, Doğu Anadolu'da bir Ermeni devleti kurulmasını desteklemektedir.",
  "Cemiyet, bölgenin İtilaf devletlerince yönetilmesini istemektedir.",
  "Hükûmet, cemiyete bölgeyi savunma görevi vermiştir."],
 ["Ters bilgi: Halk bu girişime karşıdır.", "Ters bilgi: Telgraf İtilaf yönetimine karşı çıkar.", "Dayanaksız: Telgrafta hükûmetin görevlendirmesi yoktur."],
 "Doğu Anadolu halkı, Ermeni devleti kurulması tehlikesine karşı Şark Vilayetleri Müdafaa-i Hukuk Cemiyeti'ni kurarak örgütlenmiştir.", "Hükûmet tavır almazsa → kendi çaresine bakma.",
 g=("ust", "V35", ["SADARETE", "", "Doğu illerinin Ermenilere verileceği haberi halkı üzmüştür.", "Hükûmet bu konuda açık bir tavır almalıdır.",
                   "Aksi hâlde halk kendi başının çaresine bakacaktır.", "", "Erzurum, millî cemiyet (temsilî)"], [], 34), beceri="kaynak yorumlama"))

# 12 Tip3k gazeteci · zor
S.append(q("bağlam", "zor", "Tip3k",
 "1919 baharında İstanbul'da İtilaf devletleri gazeteler üzerinde sansür uygulamaktadır. İşgallerin haksızlığını halka duyurmak isteyen bir gazeteci, millî direnişi desteklemektedir.\n\n"
 "<b>Bu gazetecinin alacağı en uygun karar aşağıdakilerden hangisidir?</b>",
 ["İşgallerin haksızlığını anlatan yazıları sansürden kaçırmanın yollarını arayarak halka ulaştırmak", "Gazetesinde yalnızca İtilaf devletlerini öven yazılara yer vermek",
  "Sansür nedeniyle gazetesini kapatıp mesleğini bırakmak", "Okurlarına manda yönetimini kabul etmelerini önermek"],
 ["Ters tutum: Bu, millî direnişe aykırıdır.", "Edilgen tutum: Haksızlık duyurulmamış olur.", "Ters tutum: Manda bağımsızlığa aykırıdır."],
 "Millî basın, sansüre rağmen işgallerin haksızlığını duyurarak halkın bilinçlenmesine katkı sağlamıştır.", "Millî direniş + basın → duyurma.", kok_tipi="karar", beceri="karar verme"))

O = [
 oy("Grafikte İstanbul'da demirli bulunan İtilaf savaş gemilerinin sayısı temsilî olarak verilmiştir.",
    [("Grafiğe göre Mart ile Mayıs 1919 arasındaki değişimi yazınız.", 5, "10 gemi artmıştır (30'dan 40'a)."),
     ("İtilaf donanmasının İstanbul'da bulunmasının Osmanlı yönetiminin tutumunu nasıl etkilediğini açıklayınız.", 10, "Yönetim İtilaf'ın baskısı altında kaldı; işgallere karşı çıkamadı ve İtilaf ile iyi geçinmeyi seçti.")],
    g=("cizgi", "İstanbul'daki İtilaf gemileri (temsilî)", GEMI[0], GEMI[1], "gemi")),
 oy("Görselde Kasım 1918'de bir cephanelik önünde asılan tutanak canlandırılmıştır.",
    [("Tutanağın Mondros'un hangi uygulamasını gösterdiğini yazınız.", 5, "Silah ve cephanenin İtilaf devletlerine teslim edilmesi."),
     ("Bazı komutanların silahların bir bölümünü Anadolu'ya kaçırmasının önemini açıklayınız.", 10, "Bu silahlar daha sonra işgallere karşı başlayan direnişte kullanıldı; millî direnişin silah ihtiyacının bir bölümü karşılandı.")],
    g=("ust", "V26", TES, [], 36)),
 oy("1919 başında Erzurum'daki bir millî cemiyet İstanbul hükûmetine “Hükûmet açık bir tavır almazsa halk kendi başının çaresine bakacaktır.” anlamında bir telgraf çekti.",
    [("Bu cemiyetin karşı çıktığı tehlikeyi yazınız.", 5, "Doğu Anadolu'da bir Ermeni devleti kurulması."),
     ("Telgraftaki ifadenin halkın Osmanlı yönetimine bakışındaki değişimi nasıl gösterdiğini açıklayınız.", 10, "Halk hükûmetin kendisini koruyamayacağını düşünmeye başladı; kurtuluşu kendi örgütlenmesinde ve millî iradede aramaya yöneldi.")]),
]
if __name__ == "__main__": set_kaydet("3", 10, S, O, tohum=3)
