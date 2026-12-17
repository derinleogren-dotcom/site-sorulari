from arac import *
S = []
SUR = (["Maraş", "Urfa", "Antep"], [22, 62, 314])
SIP = ["Cephe, 1920 (temsilî)"]

# 1 K2 düzenli ordu sırası · kolay
S.append(q("görselli", "kolay", "K2",
 "Görselde 1921'de TBMM ordusuna ait bir birlik canlandırılmıştır.\n\n<b>Görseldeki ordunun Kuvâ-yı Millîye birliklerinden temel farkı aşağıdakilerden hangisidir?</b>",
 ["Merkezî bir komutaya bağlı ve disiplinli olması", "Yurdu savunma amacı taşıması",
  "Türk askerlerinden oluşması", "Halkın desteğini alması"],
 ["Ortak özellik: İkisi de yurdu savunmuştur.", "Ortak özellik: İkisi de Türk milletine aittir.", "Ortak özellik: Halk ikisini de desteklemiştir."],
 "Düzenli ordu merkezî komutaya bağlı ve disiplinlidir; Kuvâ-yı Millîye ise bölgesel ve düzensizdir.", "Fark → merkezî komuta ve disiplin.",
 g=("ust", "V27", ["TBMM ordusu, 1921 (temsilî)"], [], 40), beceri="karşılaştırma"))

# 2 K1 öncüllü · kolay
S.append(q("öncüllü", "kolay", "K1",
 "Kuvâ-yı Millîye'ye karşı farklı tutumlarla ilgili şu bilgiler verilmiştir:\n\n"
 "I. İstanbul hükûmeti Kuvâ-yı Millîye'yi devlete karşı gelen gruplar olarak gördü.\nII. İtilaf devletleri Kuvâ-yı Millîye'ye silah yardımı yaptı.\nIII. Halk Kuvâ-yı Millîye'yi asker, silah ve yiyecek vererek destekledi.\n\n"
 "<b>Bunlardan hangileri doğrudur?</b>",
 ["I ve III", "Yalnız I", "II ve III", "I, II ve III"],
 ["Eksik değerlendirme: Halkın desteği de doğrudur.", "Ters bilgi: İtilaf devletleri Kuvâ-yı Millîye'ye karşıdır.", "Ters bilgi: II yanlıştır."],
 "İstanbul hükûmeti Kuvâ-yı Millîye'ye karşı çıkmış, halk ise onu desteklemiştir; İtilaf devletleri Kuvâ-yı Millîye'nin karşısındadır.", "I ve III.", cevap="A", beceri="değerlendirme"))

# 3 K3 siper · orta
S.append(q("görselli", "orta", "K3",
 "Görselde 1920'de bir cephedeki siper ve nöbet tutan bir asker canlandırılmıştır.\n\n<b>Aşağıdakilerden hangisi Kuvâ-yı Millîye'nin karşılaştığı güçlüklerden biri değildir?</b>",
 ["Halkın desteğinden tamamen yoksun kalması", "Silah ve cephanenin yetersiz olması",
  "Birliklerin düzenli askerî eğitim almamış olması", "Birlikleri tek merkezden yöneten bir komutanın olmaması"],
 ["Gerçek güçlük: Silah ve cephane azdı.", "Gerçek güçlük: Gönüllüler düzenli eğitim almamıştı.", "Gerçek güçlük: Merkezî komuta yoktu."],
 "Kuvâ-yı Millîye halkın büyük desteğini almış; ancak silah eksikliği, eğitimsizlik ve merkezî komuta yokluğu gibi güçlüklerle karşılaşmıştır.", "Halk desteği vardı.",
 g=("ust", "V28", SIP, [], 40), kok_tipi="olumsuz", beceri="çıkarım"))

# 4 K4 bar · orta
S.append(q("grafikli", "orta", "K4",
 "Grafikte Güney'deki bazı şehirlerin Fransızlara karşı savunmalarının yaklaşık süresi gün olarak verilmiştir.\n\n<b>Grafiğe göre Antep savunması, Urfa savunmasından yaklaşık kaç kat uzun sürmüştür?</b>",
 ["3", "4", "5", "6"],
 ["Hesap hatası: Bölme eksik yapılmış.", "Hesap hatası: Sonuç aşağı yuvarlanmış.", "Hesap hatası: Sonuç yukarı yuvarlanmış."],
 "Antep halkı yaklaşık on ay süren bir savunma yapmış ve bu direniş nedeniyle şehre “Gazi” unvanı verilmiştir.", "314 ÷ 62 ≈ 5.", cevap="C",
 g=("bar", "Savunma süreleri (yaklaşık)", SUR[0], SUR[1], "gün"), beceri="hesaplama"))

# 5 K5 tablo X · orta
S.append(q("görselli", "orta", "K5",
 "Tabloda bazı bilgilerin Kuvâ-yı Millîye'nin hangi cephesiyle ilgili olduğu (X) ile işaretlenmiştir.\n\n<b>Tablodaki işaretlemelerden hangisi yanlıştır?</b>",
 ["1. satır", "2. satır", "3. satır", "4. satır"],
 ["Doğru işaret: Yunanlara karşı Batı'da savaşılmıştır.", "Doğru işaret: Sütçü İmam Güney'dedir.", "Doğru işaret: Efeler Batı'dadır."],
 "Şahin Bey, Güney'de Antep'in savunmasında öne çıkmıştır.", "4. satır → Güney olmalı.", cevap="D",
 g=("gk", "tablo_svg", ["Bilgi", "Batı", "Güney"],
    [["1. Yunanlara karşı savaşıldı.", "X", ""], ["2. Sütçü İmam ilk kurşunu attı.", "", "X"], ["3. Efeler direnişe önderlik etti.", "X", ""], ["4. Şahin Bey şehrini savundu.", "X", ""]], [244, 72, 72]),
 beceri="tablo okuma"))

# 6 K6 eşleştirme 4+4 · kolay
S.append(q("görselli", "kolay", "K6",
 "Şemanın sol sütununda Kuvâ-yı Millîye dönemine ait bazı olaylar, sağ sütununda tarihler karışık olarak verilmiştir.\n\n<b>Doğru eşleştirme aşağıdakilerden hangisidir?</b>",
 ["1-c, 2-a, 3-d, 4-b", "1-a, 2-c, 3-d, 4-b", "1-c, 2-a, 3-b, 4-d", "1-c, 2-d, 3-a, 4-b"],
 ["Kronoloji: İzmir'in işgali ile Ayvalık direnişi yer değiştirmiş.", "Kronoloji: Maraş ile Urfa'nın kurtuluşu yer değiştirmiş.", "Kronoloji: Ayvalık direnişi ile Maraş'ın kurtuluşu yer değiştirmiş."],
 "İzmir 15 Mayıs 1919'da işgal edilmiş, Ayvalık'ta 29 Mayıs 1919'da direniş başlamış, Maraş 12 Şubat 1920'de, Urfa 11 Nisan 1920'de kurtarılmıştır.", "1-c, 2-a, 3-d, 4-b.",
 g=("ust", "V15", ["İzmir'in işgali", "Ayvalık direnişi", "Maraş'ın kurtuluşu", "Urfa'nın kurtuluşu", "29 Mayıs 1919", "11 Nisan 1920", "15 Mayıs 1919", "12 Şubat 1920"], [], 40, eslestir_ek(4)),
 kok_tipi="eşleştirme", beceri="kronoloji"))

# 7 K7 sıralama · kolay
S.append(q("bağlam", "kolay", "K7",
 "Aşağıda bazı gelişmeler verilmiştir:\n\nI. Antep'e “Gazi” unvanının verilmesi\nII. Maraş'ın kurtuluşu\nIII. TBMM'nin açılması\nIV. Urfa'nın kurtuluşu\n\n"
 "<b>Bu gelişmelerin oluş sırası aşağıdakilerden hangisidir?</b>",
 ["II - IV - III - I", "II - III - IV - I", "IV - II - III - I", "II - IV - I - III"],
 ["Kronoloji: Urfa (11 Nisan) TBMM'den (23 Nisan) önce kurtarılmıştır.", "Kronoloji: Maraş Urfa'dan önce kurtarılmıştır.", "Kronoloji: Antep'e unvan 1921'de verilmiştir."],
 "Maraş (Şubat 1920), Urfa (11 Nisan 1920), TBMM (23 Nisan 1920), Antep'e Gazi unvanı (Şubat 1921).", "II → IV → III → I.", cevap="A", kok_tipi="sıralama", beceri="kronoloji"))

# 8 K8 kavram haritası · orta
S.append(q("görselli", "orta", "K8",
 "Kavram haritasının merkezine “Kuvâ-yı Millîye'nin olumsuz yönleri” yazılmış, dallardan biri boş bırakılmıştır.\n\n<b>Boş dala aşağıdakilerden hangisi yazılabilir?</b>",
 ["Merkezî bir komutaya bağlı olmaması", "Düşmanı yavaşlatması", "Halkın desteğini alması", "Millî bilinci güçlendirmesi"],
 ["Olumlu yön: Düşmanı yavaşlatması bir katkıdır.", "Olumlu yön: Halk desteği güçlü yanıdır.", "Olumlu yön: Millî bilinci güçlendirmiştir."],
 "Kuvâ-yı Millîye'nin olumsuz yönleri disiplinsizlik, bölgesellik, başına buyrukluk ve merkezî komutanın olmamasıdır.", "Olumsuz → merkezî komuta yok.",
 g=("ust", "V33", ["Disiplin eksikliği", "Bölgesel kalması", "Başına buyrukluk", "Eğitim eksikliği", "?", "Kuvâ-yı Millîye'nin olumsuz yönleri"], [], 30), beceri="sınıflama"))

# 9 K9 D/Y harita · zor
S.append(q("görselli", "zor", "K9",
 "Haritada İzmir'den iç bölgelere uzanan kesik oklar ve bazı yerler gösterilmiştir (1 İzmir, 2 Manisa, 3 Ayvalık, 4 Aydın, 5 Ödemiş).\n\n"
 "I. 1 numaralı şehirde işgalcilere ilk kurşun atılmıştır.\nII. 2 numaralı şehir Yunanların ilerleyişi sırasında işgal edilmiştir.\n"
 "III. 3 numaralı yerde Fransızlara karşı direnilmiştir.\nIV. Oklar, Kuvâ-yı Millîye'nin İzmir'i geri almak için yaptığı harekâtı gösterir.\n\n"
 "<b>Yargıların doğru (D) ya da yanlış (Y) olarak işaretlenmesi aşağıdakilerden hangisidir?</b>",
 ["D - D - Y - Y", "D - D - D - Y", "D - Y - Y - D", "D - D - Y - D"],
 ["Karıştırılan düşman: Ayvalık'ta Yunanlara karşı direnilmiştir.", "Bilgi eksikliği: Manisa Yunanlarca işgal edilmiştir.", "Harita okuma: Oklar İzmir'den dışa doğrudur; Yunan ilerleyişini gösterir."],
 "İzmir'de Hasan Tahsin ilk kurşunu atmış, Manisa Yunan ilerleyişinde işgal edilmiş, Ayvalık'ta Yunanlara karşı direnilmiştir; oklar Yunan ilerleyişidir.", "D, D, Y, Y.", cevap="A",
 g=("ust", "V20", [], ["1", "2", "3", "4", "5"], 44), beceri="harita okuma"))

# 10 K10 kartlar · orta
S.append(q("görselli", "orta", "K10",
 "Numaralı kartlara Güney'deki direnişle ilgili bilgiler yazılmıştır.\n\n<b>Hangi numaralı karttaki bilgi yanlıştır?</b>",
 ["1", "2", "3", "5"],
 ["Doğru kart: Maraş'a Kahraman unvanı verilmiştir.", "Doğru kart: Şahin Bey Antep'te savaşmıştır.", "Doğru kart: Güney'de Fransızlara karşı savaşılmıştır."],
 "Urfa'ya “Şanlı” unvanı verilmiştir; “Gazi” unvanı Antep'e verilmiştir.", "3. kart yanlış.", cevap="C",
 g=("ust", "V11", ["Maraş'a “Kahraman” unvanı verildi.", "Şahin Bey Antep'i savundu.", "Urfa'ya “Gazi” unvanı verildi.",
                   "Sütçü İmam Maraş'ta ilk kurşunu attı.", "Güney'de Fransızlara karşı savaşıldı."], [], 32, kart_ek(5)), beceri="hata bulma"))

# 11 K12 ağaç taban · zor
S.append(q("görselli", "zor", "K12",
 "Yukarıdaki ağaçta en üstteki kutudan başlanarak her kutudaki yargı doğru ise “D”, yanlış ise “Y” yolundan ilerlenecektir.\n\n<b>Bütün yargıları doğru değerlendiren öğrenci hangi çıkışa ulaşır?</b>",
 ["3", "5", "7", "8"],
 ["Kavram yanılgısı: Antep'e “Gazi” unvanı verilmiştir.", "Kavram yanılgısı: Maraş'ta Sütçü İmam öncülük etmiştir.", "Kavram yanılgısı: Urfa Nisan 1920'de kurtarılmıştır."],
 "Antep'e “Şanlı” değil “Gazi” unvanı verilmiştir (Y). Maraş'ta direnişe Şahin Bey değil Sütçü İmam öncülük etmiştir (Y). Urfa Nisan 1920'de kurtarılmıştır (D).", "Y → Y → D = 7.", cevap="C",
 g=("ust", "V13", ["Antep'e “Şanlı” unvanı verildi.", "Antep Fransızlara karşı savunuldu.", "Maraş'ta direnişe Şahin Bey öncülük etti.",
                   "Güney'de Yunanlara karşı savaşıldı.", "Maraş Şubat 1920'de kurtarıldı.", "Adana Fransız işgaline uğradı.", "Urfa Nisan 1920'de kurtarıldı."], [], 30, agac_ek()),
 beceri="değerlendirme"))

# 12 Tip3k karar · zor
S.append(q("bağlam + uzun şıklı", "zor", "Tip3k",
 "TBMM, Kuvâ-yı Millîye birliklerinin düzenli ordu içine alınmasına karar vermiştir. Batı Anadolu'da birçok başarı kazanmış bir Kuvâ-yı Millîye komutanı, millî iradeye bağlı kalmayı ilke edinmiştir.\n\n"
 "<b>Bu komutanın alacağı karar aşağıdakilerden hangisi olur?</b>",
 ["Birliğini düzenli ordunun emrine vererek merkezî komutaya bağlanmak",
  "Birliğini kendi yönetiminde tutup TBMM'nin kararını tanımamak",
  "Birliğini dağıtarak gönüllüleri evlerine göndermek",
  "Düşmanla ayrı bir anlaşma yaparak bölgesini korumak"],
 ["Ters tutum: Millî iradeye aykırıdır.", "Ters tutum: Mücadele zayıflar.", "Ters tutum: Bu, ihanet anlamına gelir."],
 "Millî iradeye bağlı Kuvâ-yı Millîye komutanları birliklerini düzenli orduya katmıştır.", "Millî irade → TBMM kararına uyma.", kok_tipi="karar", beceri="karar verme"))

O = [
 oy("Grafikte Güney'deki bazı şehirlerin Fransızlara karşı savunmalarının yaklaşık süresi gün olarak verilmiştir.",
    [("Grafiğe göre en kısa süren savunmayı ve süresini yazınız.", 5, "Maraş, yaklaşık 22 gün."),
     ("Güney'deki şehir savunmalarının Millî Mücadele'ye katkısını açıklayınız.", 10, "Fransızlar ağır kayıplar verdi ve bölgede tutunamadı; halkın direnişi millî morali yükseltti; Fransızların sonradan Ankara ile anlaşmasına zemin hazırlandı.")],
    g=("bar", "Savunma süreleri (yaklaşık)", SUR[0], SUR[1], "gün")),
 oy("Kavram haritasının merkezine “Kuvâ-yı Millîye'nin olumsuz yönleri” yazılmıştır.",
    [("Haritadaki boş dala yazılabilecek bir olumsuz yön yazınız.", 5, "Merkezî bir komutaya bağlı olmaması."),
     ("Bu olumsuz yönlerin nasıl giderildiğini açıklayınız.", 10, "TBMM düzenli orduya geçti; birlikler cephe komutanlıklarına bağlandı, disiplin ve eğitim sağlandı.")],
    g=("ust", "V33", ["Disiplin eksikliği", "Bölgesel kalması", "Başına buyrukluk", "Eğitim eksikliği", "?", "Kuvâ-yı Millîye'nin olumsuz yönleri"], [], 30)),
 oy("Görselde 1920'de bir cephedeki siper ve nöbet tutan bir asker canlandırılmıştır.",
    [("Kuvâ-yı Millîye'nin karşılaştığı bir güçlüğü yazınız.", 5, "Silah ve cephane eksikliği, eğitimsizlik, merkezî komutanın olmaması (biri)."),
     ("Bu güçlüklere rağmen Kuvâ-yı Millîye'nin başarılı olmasını sağlayan etkenleri açıklayınız.", 10, "Halkın desteği, vatan sevgisi ve kararlılık, araziyi iyi bilmesi ve baskın yöntemini kullanması.")],
    g=("ust", "V28", SIP, [], 40)),
 oy("Antep halkı yaklaşık on ay boyunca Fransızlara karşı direndi. Bu savunmada Şahin Bey öne çıktı.",
    [("Antep'e verilen unvanı yazınız.", 5, "Gazi."),
     ("Antep savunmasının uzun sürmesinin halkın tutumu hakkında ne gösterdiğini açıklayınız.", 10, "Halk açlık ve kayıplara rağmen teslim olmadı; vatan sevgisi ve bağımsızlık kararlılığı çok güçlüydü.")]),
]
if __name__ == "__main__": set_kaydet("4", 6, S, O, tohum=1)
