from arac import *
S = []
YRD = [("Gıda", 50), ("Giyecek", 30), ("Cephane", 20)]
SEH = ("gk", "tablo_svg", ["Şehir", "İşgalci", "Unvanı", "Kurtuluşu"],
       [["Maraş", "Fransızlar", "Kahraman", "Şubat 1920"], ["Urfa", "Fransızlar", "Şanlı", "Nisan 1920"], ["Antep", "Fransızlar", "Gazi", "Aralık 1921"]],
       [80, 100, 100, 108])
DAG = ["“Düşman çok, biz az; ama bu dağları en iyi biz biliriz. Gece baskınla vurur, gündüz dağlara çekiliriz.” (temsilî)"]
KHV = ["“Maraş halkı Fransızlara karşı ayaklandı; günlerce süren çarpışmalardan sonra şehir düşmandan temizlendi.” (temsilî)"]

# 1 K2 kongre salonu · kolay
S.append(q("görselli", "kolay", "K2",
 "Görselde 1919'da Batı Anadolu'da toplanan bölgesel bir kongre canlandırılmıştır.\n\n<b>Batı Anadolu'daki bölgesel kongrelerin temel amacı aşağıdakilerden hangisidir?</b>",
 ["Yunan işgaline karşı Kuvâ-yı Millîye'yi örgütlemek", "Padişahı tahttan indirmek",
  "Yeni bir anayasa hazırlamak", "Fransızlarla barış antlaşması imzalamak"],
 ["Dönem hatası: Böyle bir karar bölgesel kongrelerin konusu değildir.", "Dönem hatası: Anayasa çalışmaları TBMM dönemindedir.", "Karıştırılan cephe: Batı'da Yunanlara karşı mücadele edilmiştir."],
 "Balıkesir, Alaşehir ve Nazilli gibi kongreler Yunan işgaline karşı Kuvâ-yı Millîye'yi örgütlemek, asker ve para toplamak için yapılmıştır.", "Bölgesel kongre → direnişi örgütleme.", cevap="A",
 g=("ust", "V05", [], [], 40), beceri="görsel okuma"))

# 2 K1 öncüllü · orta
S.append(q("öncüllü", "orta", "K1",
 "Kuvâ-yı Millîye birlikleriyle ilgili şu yargılar verilmiştir:\n\n"
 "I. Birlikler arasında disiplin ve eşgüdüm eksikti.\nII. Bazı birlikler zamanla başına buyruk davranmaya başladı.\nIII. Birlikler halktan hiçbir destek görmedi.\n\n"
 "<b>Bunlardan hangileri Kuvâ-yı Millîye'nin olumsuz yönleri arasında gösterilebilir?</b>",
 ["Yalnız I", "I ve II", "II ve III", "I, II ve III"],
 ["Eksik değerlendirme: Başına buyrukluk da olumsuz yöndür.", "Ters bilgi: Halk birlikleri desteklemiştir.", "Ters bilgi: III yanlıştır."],
 "Disiplinsizlik ve bazı birliklerin başına buyruk davranması olumsuz yönlerdir; ancak halk Kuvâ-yı Millîye'yi güçlü biçimde desteklemiştir.", "I ve II.", cevap="B",
 beceri="değerlendirme"))

# 3 K3 ıraksak sonuçlar · orta
S.append(q("görselli", "orta", "K3",
 "Şemada İzmir'in işgalinin bazı sonuçları verilmiştir.\n\n<b>Aşağıdakilerden hangisi bu şemaya bir sonuç olarak eklenemez?</b>",
 ["Batı Anadolu'da direniş cemiyetleri kuruldu.", "Ayvalık'ta silahlı direniş başladı.",
  "Mondros Ateşkes Antlaşması imzalandı.", "Halkın millî bilinci güçlendi."],
 ["Gerçek sonuç: Redd-i İlhak gibi cemiyetler kuruldu.", "Gerçek sonuç: Ayvalık'ta direniş başladı.", "Gerçek sonuç: İşgal millî bilinci güçlendirdi."],
 "Mondros Ateşkes Antlaşması 30 Ekim 1918'de, yani İzmir'in işgalinden önce imzalanmıştır; bu nedenle onun sonucu olamaz.", "Mondros işgalden önce.", cevap="C",
 g=("ust", "V08", ["İzmir'in işgali (15 Mayıs 1919)", "Hasan Tahsin ilk kurşunu attı.", "Kuvâ-yı Millîye kurulmaya başladı.", "Protesto mitingleri yapıldı."], [], 34),
 kok_tipi="olumsuz", beceri="neden-sonuç"))

# 4 K4 pasta · orta
S.append(q("grafikli", "orta", "K4",
 "Grafikte bir ilçeden cepheye gönderilen yardım paketlerinin türlerine göre dağılımı verilmiştir (temsilî).\n\n<b>Toplam 400 paket gönderildiğine göre gıda paketlerinin sayısı kaçtır?</b>",
 ["80", "120", "160", "200"],
 ["Hesap hatası: Cephane oranı alınmış.", "Hesap hatası: Giyecek oranı alınmış.", "Hesap hatası: Giyecek ve cephane toplamının yarısı alınmış."],
 "Kuvâ-yı Millîye'nin ihtiyaçları büyük ölçüde halkın yardımlarıyla karşılanmıştır.", "400 × %50 = 200.", cevap="D",
 g=("pasta", "Yardım paketleri", YRD), beceri="hesaplama"))

# 5 K5 tablo şehirler · kolay
S.append(q("görselli", "kolay", "K5",
 "Tabloda Güney'deki bazı şehirlerle ilgili bilgiler verilmiştir.\n\n<b>Tablodaki bilgilere göre aşağıdakilerden hangisi söylenebilir?</b>",
 ["Üç şehir de aynı işgalci devlete karşı direnmiştir.", "Antep, en önce kurtulan şehirdir.",
  "Urfa'ya “Gazi” unvanı verilmiştir.", "Maraş, Yunanlara karşı direnmiştir."],
 ["Tablo okuma hatası: En önce Maraş kurtulmuştur.", "Tablo okuma hatası: Urfa'nın unvanı Şanlı'dır.", "Tablo okuma hatası: Maraş'ta işgalci Fransızlardır."],
 "Maraş, Urfa ve Antep Fransız işgaline karşı direnmiş; bu direnişler nedeniyle şehirlere Kahraman, Şanlı ve Gazi unvanları verilmiştir.", "Üçünde de Fransızlar.", cevap="A",
 g=SEH, beceri="tablo okuma"))

# 6 K6 eşleştirme kavram · kolay
S.append(q("görselli", "kolay", "K6",
 "Şemanın sol sütununda bazı kavramlar, sağ sütununda açıklamaları karışık olarak verilmiştir.\n\n<b>Doğru eşleştirme aşağıdakilerden hangisidir?</b>",
 ["1-b, 2-c, 3-d, 4-a", "1-b, 2-d, 3-c, 4-a", "1-d, 2-b, 3-c, 4-a", "1-a, 2-d, 3-c, 4-b"],
 ["Karıştırılan kavram: Kuvâ-yı Millîye ile düzenli ordu yer değiştirmiş.", "Karıştırılan kavram: Efe ile Kuvâ-yı Millîye yer değiştirmiş.", "Karıştırılan kavram: Efe ile kağnı yer değiştirmiş."],
 "Efe Batı Anadolu'da halk önderidir; Kuvâ-yı Millîye gönüllü millî birliklerdir; düzenli ordu merkezî komutalıdır; kağnı cephane taşımada kullanılmıştır.", "1-b, 2-d, 3-c, 4-a.", cevap="B",
 g=("ust", "V15", ["Efe", "Kuvâ-yı Millîye", "Düzenli ordu", "Kağnı", "Cephane taşıma aracı", "Halk önderi", "Merkezî komutalı ordu", "Gönüllü millî birlikler"], [], 40, eslestir_ek(4)),
 kok_tipi="eşleştirme", beceri="kavram bilgisi"))

# 7 K7 venn · orta
S.append(q("görselli", "orta", "K7",
 "Venn şemasında Kuvâ-yı Millîye ile düzenli ordunun bazı özellikleri verilmiş, yalnızca Kuvâ-yı Millîye'ye ait alandaki bir kutu boş bırakılmıştır.\n\n<b>Boş kutuya aşağıdakilerden hangisi yazılabilir?</b>",
 ["Disiplinli yapı", "Vatanı koruma amacı", "Gönüllülük esası", "Cephe komutanlığına bağlılık"],
 ["Yanlış alan: Disiplin düzenli orduya aittir.", "Yanlış alan: Vatanı korumak ortak amaçtır.", "Yanlış alan: Cephe komutanlığına bağlılık düzenli orduya aittir."],
 "Gönüllülük yalnızca Kuvâ-yı Millîye'nin özelliğidir; düzenli orduda merkezî komuta ve disiplin vardır.", "Yalnız Kuvâ-yı Millîye → gönüllülük.", cevap="C",
 g=("gk", "venn", "Kuvâ-yı Millîye", "Düzenli ordu", ["?", "Bölgesel yapı"], ["Yurdu savunma"], ["Merkezî komuta", "Düzenli eğitim"]),
 kok_tipi="karşılaştırma", beceri="karşılaştırma"))

# 8 K8 zaman şeridi · kolay
S.append(q("görselli", "kolay", "K8",
 "Zaman şeridinde Batı'daki gelişmeler sıralanmış, bir kutu boş bırakılmıştır.\n\n<b>Boş kutuya aşağıdakilerden hangisi yazılmalıdır?</b>",
 ["Mondros Ateşkes Antlaşması imzalandı.", "Maraş Fransızlardan kurtarıldı.", "Antep'e “Gazi” unvanı verildi.", "Balıkesir ve Alaşehir kongreleri toplandı."],
 ["Kronoloji: Mondros 1918'dedir.", "Karıştırılan cephe: Maraş Güney'dedir ve Şubat 1920'de kurtarılmıştır.", "Kronoloji: Antep'e unvan 1921'de verilmiştir."],
 "Ayvalık direnişinden sonra 1919 yazında Balıkesir ve Alaşehir kongreleri toplanmış, Batı'daki direniş örgütlenmiştir.", "1919 yazı → Batı kongreleri.", cevap="D",
 g=("ust", "V31", ["15 Mayıs 1919 · İzmir işgal edildi", "29 Mayıs 1919 · Ayvalık'ta direniş başladı", "1919 yazı · ?",
                   "23 Nisan 1920 · TBMM açıldı", "1920 sonu · Düzenli orduya geçildi", "Ocak 1921 · I. İnönü Muharebesi"], [], 28), beceri="kronoloji"))

# 9 K9 D/Y kongre haritası · zor
S.append(q("görselli", "zor", "K9",
 "Haritada Batı Anadolu'da bölgesel kongrelerin toplandığı bazı yerler gösterilmiştir (1 Balıkesir, 2 Alaşehir, 3 Nazilli; nokta İzmir).\n\n"
 "I. Numaralı yerlerde toplanan kongreler Yunan işgaline karşı yapılmıştır.\nII. Bu kongreler Mustafa Kemal'in başkanlığında toplanmıştır.\n"
 "III. Kongreler bölgesel nitelikte olmuştur.\nIV. 3 numaralı yerdeki kongre Fransız işgaline karşı toplanmıştır.\n\n"
 "<b>Yargıların doğru (D) ya da yanlış (Y) olarak işaretlenmesi aşağıdakilerden hangisidir?</b>",
 ["D - D - D - Y", "D - Y - D - Y", "D - Y - Y - Y", "D - Y - D - D"],
 ["Bilgi eksikliği: Mustafa Kemal bu kongrelere başkanlık etmemiştir.", "Bilgi eksikliği: Kongreler bölgeseldir.", "Karıştırılan düşman: Nazilli'de Yunanlara karşı toplanılmıştır."],
 "Balıkesir, Alaşehir ve Nazilli kongreleri Yunan işgaline karşı yerel önderlerce toplanmış bölgesel kongrelerdir; Mustafa Kemal bu kongrelere katılmamıştır.", "D, Y, D, Y.", cevap="B",
 g=("ust", "V21", [], ["1", "2", "3"], 44), beceri="harita okuma"))

# 10 K11 hipotez-kanıt dağ · orta
S.append(q("görselli", "orta", "K11",
 "Görselde bir Kuvâ-yı Millîye birliği ve bir gönüllünün sözleri canlandırılmıştır. Bir öğrenci “Kuvâ-yı Millîye düşmana karşı baskın yöntemini kullanmıştır.” hipotezini kurmuştur.\n\n<b>Sözlerdeki hangi ifade bu hipotezi destekler?</b>",
 ["“Gece baskınla vurur”", "“Düşman çok, biz az”", "“bu dağları en iyi biz biliriz”", "“(temsilî)”"],
 ["İlgisiz kanıt: Sayı farkını gösterir.", "Kısmi kanıt: Araziyi bilmeyi gösterir, yöntemi göstermez.", "İlgisiz kanıt: Yalnızca canlandırma olduğunu belirtir."],
 "Kuvâ-yı Millîye, sayıca üstün düşmana karşı araziyi iyi bilmenin avantajıyla baskın ve vur-kaç yöntemini kullanmıştır.", "Baskın → hipotezin kanıtı.", cevap="A",
 g=("ust", "V22", DAG, [], 38), kok_tipi="hipotez", beceri="kanıt değerlendirme"))

# 11 K12 ağaç yatay · zor
S.append(q("görselli", "zor", "K12",
 "Yukarıdaki etkinlikte Y1'den başlanarak her yargı doğru (D) ya da yanlış (Y) olarak değerlendirilip ilerlenecektir.\n\n<b>Bütün değerlendirmeleri doğru yapan öğrenci hangi çıkışa ulaşır?</b>",
 ["1", "2", "3", "4"],
 ["Kavram yanılgısı: Pozantı Kongresi Güney'de toplanmıştır.", "Kavram yanılgısı: Pozantı Kongresi Batı'da sanılmış.", "Kavram yanılgısı: Maraş'ta Fransızlara karşı direnilmiştir."],
 "Urfa'ya “Şanlı” unvanı verilmiştir (D). Pozantı Kongresi Güney'de toplanmıştır (Y). Maraş direnişi Fransızlara karşıdır (Y).", "D → Y → Y = 4.", cevap="D",
 g=("gk", "agac", ["Urfa'ya direnişi nedeniyle “Şanlı” unvanı verildi.", "Pozantı Kongresi Batı Anadolu'da toplandı.",
                   "Maraş direnişi İtalyanlara karşı yapıldı."]), beceri="değerlendirme"))

# 12 H1 kaynak kahvehane · zor
S.append(q("bağlam + uzun şıklı", "zor", "H1",
 "1920'de bir gazetede şu haber yayımlanmıştır:\n\n“Maraş halkı Fransızlara karşı ayaklandı; günlerce süren çarpışmalardan sonra şehir düşmandan temizlendi.”\n\n<b>Bu habere dayanarak aşağıdaki yargılardan hangisine ulaşılabilir?</b>",
 ["Maraş'ın kurtuluşundan sonra Fransızların bütün Anadolu'dan çekildiğine",
  "Güney'deki direnişin düzenli ordu birliklerince yürütüldüğüne",
  "Güney'deki işgallere karşı şehir halkının kendi gücüyle direndiğine",
  "Maraş halkının direnişinde İstanbul hükûmetinin yardımının belirleyici olduğuna"],
 ["Aşırı genelleme: Haber bütün Anadolu'dan söz etmez.", "Kanıtsız yargı: Habere göre halk ayaklanmıştır.", "Kanıtsız yargı: Haberde İstanbul hükûmetinden söz edilmez."],
 "Haber, Maraş halkının Fransızlara karşı ayaklanıp şehri kurtardığını gösterir; bu, Güney'de halkın kendi gücüyle direndiğinin kanıtıdır.", "Halk ayaklandı → halkın direnişi.", cevap="C",
 kok_tipi="kaynak", beceri="kaynak yorumlama"))

O = [
 oy("Görselde 1919'da Batı Anadolu'da toplanan bölgesel bir kongre canlandırılmıştır.",
    [("Batı Anadolu'da toplanan bölgesel kongrelerden ikisini yazınız.", 5, "Balıkesir, Alaşehir, Nazilli (ikisi)."),
     ("Bu kongrelerin Kuvâ-yı Millîye'ye katkısını açıklayınız.", 10, "Dağınık birlikleri örgütledi; asker, para ve erzak toplanmasını sağladı; direnişin daha düzenli yürütülmesine yardım etti.")],
    g=("ust", "V05", [], [], 40)),
 oy("Grafikte bir ilçeden cepheye gönderilen yardım paketlerinin türlerine göre dağılımı verilmiştir (temsilî).",
    [("Toplam 400 paketten kaçının cephane olduğunu hesaplayınız.", 5, "400 × %20 = 80."),
     ("Halkın bu yardımlarının Kuvâ-yı Millîye için önemini açıklayınız.", 10, "Ordu terhis edilmiş, devlet desteği yoktu; birliklerin yiyecek, giyecek ve cephane ihtiyacı halkın yardımıyla karşılandı.")],
    g=("pasta", "Yardım paketleri", YRD)),
 oy("Tabloda Güney'deki bazı şehirlerle ilgili bilgiler verilmiştir.",
    [("Tablodaki şehirlerden ilk kurtulanı yazınız.", 5, "Maraş."),
     ("Bu şehirlere unvan verilmesinin anlamını açıklayınız.", 10, "Halkın düzenli ordu olmadan işgalciye karşı gösterdiği kahramanlık ve fedakârlık onurlandırılmış, gelecek kuşaklara örnek gösterilmiştir.")],
    g=SEH),
 oy("15 Mayıs 1919'da İzmir işgal edilirken gazeteci Hasan Tahsin işgalcilere ilk kurşunu attı.",
    [("Hasan Tahsin'in davranışının adlandırıldığı olayı yazınız.", 5, "İlk kurşun (işgale ilk silahlı karşılık)."),
     ("Bu olayın Kuvâ-yı Millîye'nin doğuşuyla ilişkisini açıklayınız.", 10, "İşgale karşı silahlı direnişin sembolü oldu; halkın direnme iradesini gösterdi ve Batı'da Kuvâ-yı Millîye birliklerinin kurulmasına öncülük etti.")]),
]
if __name__ == "__main__": set_kaydet("4", 9, S, O, tohum=4)
