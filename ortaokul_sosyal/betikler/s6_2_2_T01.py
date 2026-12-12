from s6_2_2_ortak import *
G = {}; S = []; T = "T01"
IKLIM = {0: "Karadeniz iklimi", 1: "Akdeniz iklimi", 2: "Geçiş iklimi", 3: "Karasal iklim"}

G[f"{T}_01"] = vv("V01", bant=IKLIM, isaret=N(4))
S.append(Q("Haritada Türkiye'deki iklim tipleri renklerle, bazı yerler de numaralarla gösterilmiştir.\n\nYazları sıcak ve kurak, kışları ılık ve yağışlı geçen; seracılığın ve turunçgil tarımının yaygın olduğu yer hangi numarayla gösterilmiştir?",
           ["2", "1", "3", "4"], "A", "orta", "Tip2b", "görselli + kodlama", "harita", f"gorseller/{T}_01.svg", "b",
           "Akdeniz ikliminde yazlar sıcak ve kurak, kışlar ılık ve yağışlıdır; bu durum seracılığı ve turunçgil tarımını kolaylaştırır.", "2 numaralı yer turuncu renkli Akdeniz iklimi alanındadır (Antalya). Kışlar ılık geçtiği için seracılık ve turunçgil tarımı yaygındır. Cevap A.",
           {"B": "1 numara Karadeniz iklimindedir; her mevsim yağışlıdır.", "C": "3 numara geçiş iklimindedir.", "D": "4 numara karasal iklimdedir; kışlar soğuktur."}, cizim=cz("harita", "İklim tipleri (V01)")))

G[f"{T}_02"] = vv("V09", isaret=N(8), bant={0: "Doğal çevre", 1: "Beşerî çevre"})
S.append(Q("Görselde bazı çevre ögeleri numaralı kartlarla verilmiştir. Bu kartlar alttaki iki kutuya yerleştirilecektir.\n\nBeşerî çevre kutusuna yerleştirilmesi gereken kartlar hangileridir?",
           ["2, 4, 6 ve 8", "1, 3, 5 ve 7", "1, 2, 3 ve 4", "2, 3, 6 ve 7"], "A", "kolay", "Tip3g", "görselli + sınıflama", "kart", f"gorseller/{T}_02.svg", "a",
           "İnsanların yaptığı ögeler beşerî, kendiliğinden oluşan ögeler doğal çevre ögesidir.", "Fabrika (2), tren (4), apartman (6) ve cami (8) insanlar tarafından yapılmıştır; beşerî çevre ögeleridir. Dağ, akarsu, orman ve bulut doğaldır. Cevap A.",
           {"B": "Bunlar doğal çevre ögeleridir.", "C": "1 ve 3 doğal çevre ögesidir.", "D": "3 (akarsu) ve 7 (bulut) doğal çevre ögesidir."}, cizim=cz("kartlar", "Doğal-beşerî kartları (V09)")))

G[f"{T}_03"] = vv("V03", isaret=N(4), bant={0: "Yoğun", 1: "Orta", 2: "Seyrek"})
S.append(Q("Haritada Türkiye'de nüfusun dağılışı renklerle gösterilmiştir. 1 numaralı yer İstanbul, 2 numaralı yer Tunceli'dir.\n\n1 numaralı yerde nüfusun yoğun, 2 numaralı yerde seyrek olmasının nedenleri aşağıdakilerin hangisinde birlikte verilmiştir?",
           ["1: Sanayi ve ticaretin gelişmiş olması · 2: Yükseltinin fazla, arazinin engebeli olması", "1: Yükseltinin fazla olması · 2: Sanayi ve ticaretin gelişmiş olması", "1: Kışların çok soğuk geçmesi · 2: Ulaşımın kolay olması", "1: Ormanların çok geniş yer kaplaması · 2: Deniz kıyısında bulunması"], "A", "orta", "Tip4b", "görselli + yorum", "harita", f"gorseller/{T}_03.svg", "b",
           "Sanayi, ticaret ve kolay ulaşım nüfusu çeker; yükselti ve engebe nüfusu azaltır.", "İstanbul'da sanayi, ticaret ve ulaşım olanakları gelişmiştir; nüfus yoğundur. Tunceli'de yükselti fazla, arazi engebelidir; nüfus seyrektir. Cevap A.",
           {"B": "Nedenler yer değiştirmiştir.", "C": "İstanbul'da kışlar çok soğuk geçmez; kolay ulaşım nüfusu artırır.", "D": "Tunceli deniz kıyısında değildir; geniş ormanlar nüfus yoğunluğunu açıklamaz."}, cizim=cz("harita", "Nüfus dağılışı (V03)")))

G[f"{T}_04"] = vv("V08")
S.append(Q("Görselde yağışlı bir günde bir köyün yanındaki yamaçta meydana gelen doğal afet gösterilmiştir.\n\nBu afette etkili olan doğal çevre özelliği ve afetten korunmak için alınabilecek önlem aşağıdakilerin hangisinde birlikte verilmiştir?",
           ["Bol yağış ve eğimli arazi · Evleri yamaç eteklerinden uzağa kurmak", "Kurak iklim ve düz arazi · Evleri akarsu yataklarının içine kurmak", "Bol yağış ve eğimli arazi · Yamaçtaki ağaçları kesmek", "Kurak iklim ve düz arazi · Evleri yamacın tam altına kurmak"], "A", "orta", "Tip3b", "görselli + çıkarım", "resim", f"gorseller/{T}_04.svg", "b",
           "Heyelan, eğimli yamaçlarda bol yağışla toprağın kaymasıdır; yerleşme yeri seçiminde dikkate alınır.", "Görselde yağmur bulutu ve eğimli yamaçta toprak kayması (heyelan) vardır. Evleri riskli yamaçlardan uzağa kurmak korunma yoludur. Cevap A.",
           {"B": "Görselde yağış vardır; akarsu yatağına ev kurmak sel tehlikesi yaratır.", "C": "Ağaçlar toprağı tutar; kesmek heyelanı artırır.", "D": "Görselde yağış ve eğim vardır; yamacın altı en riskli yerdir."}, cizim=cz("sahne", "Heyelan (V08)")))

G[f"{T}_05"] = tablo_svg(["No", "Doğal çevre özelliği", "Beşerî çevreye etkisi"], [["1", "Ormanların geniş yer kaplaması", "Evlerde ahşabın kullanılması"], ["2", "Akdeniz kıyılarında kışların ılık geçmesi", "Seracılığın yaygınlaşması"], ["3", "İç Anadolu'da yazların kurak geçmesi", "Çay tarımının yaygınlaşması"], ["4", "Doğu Anadolu'da yükseltinin fazla olması", "Yaylacılığın yapılması"]], genis=[90, 480, 430], ust="Can'ın tablosu")
S.append(Q("Can, doğal çevre özellikleriyle bunların beşerî çevreye etkilerini bir tabloda eşleştirmiştir.\n\nTablodaki eşleştirmelerden hangisi hatalıdır?",
           ["3", "1", "2", "4"], "A", "orta", "Tip5b", "tablolu + hata bulma", "tablo", f"gorseller/{T}_05.svg", "b",
           "Tarım ürünleri iklim koşullarına göre yetişir.", "Çay her mevsim yağışlı Karadeniz ikliminde yetişir. İç Anadolu'nun kurak yazlarında çay yetişmez; burada tahıl tarımı yaygındır. Cevap A.",
           {"B": "Ormanlık alanlarda ahşap ev yapımı yaygındır.", "C": "Ilık kışlar seracılığı kolaylaştırır.", "D": "Yüksek yerlerde yaz otlakları (yaylalar) hayvancılığı geliştirir."}, cizim=cz("tablo", "Doğal-beşerî eşleştirme", "kod (svg)")))

G[f"{T}_06"] = karsilastir(("Rize", ["Her mevsim yağışlı", "Eğimli ve dağlık arazi", "Evler birbirinden uzak"]), ("Konya", ["Yazları kurak", "Düz ve geniş arazi", "Evler bir arada"]))
S.append(Q("Görselde iki ilin bazı doğal ve beşerî özellikleri karşılaştırılmıştır.\n\nBu bilgilere göre aşağıdakilerden hangisi söylenebilir?",
           ["Yerleşmenin biçimi yer şekillerinden etkilenmektedir.", "İki ilde de arazi düz ve yağış fazladır.", "Konya'da evler birbirinden uzak ve dağınıktır.", "Yağış ve arazi yerleşmeyi hiç etkilememektedir."], "A", "orta", "Tip3d", "görselli + karşılaştırma", "tablo", f"gorseller/{T}_06.svg", "b",
           "Engebeli yerlerde dağınık, düz yerlerde toplu yerleşme görülür.", "Eğimli Rize'de evler dağınık, düz Konya'da evler bir aradadır. Yerleşme biçimi yer şekillerine göre değişmiştir. Cevap A.",
           {"B": "Rize dağlık ve yağışlı, Konya düz ve kuraktır.", "C": "Konya'da evler bir aradadır.", "D": "Karşılaştırma, doğal özelliklerin yerleşmeyi etkilediğini gösterir."}, cizim=cz("iki sütun", "Rize-Konya karşılaştırması", "kod (svg)")))

S.append(Q("Bir bölgenin bazı özellikleri şunlardır:\n\nI. Yükseltinin fazla olması\nII. Fabrikaların bulunması\nIII. Kışların uzun ve soğuk geçmesi\nIV. Bölgeden karayolu geçmesi\n\nBu özelliklerden hangileri doğal çevre özelliğidir?",
           ["I ve II", "I ve III", "II ve IV", "III ve IV"], "B", "orta", "Tip1", "öncüllü + sınıflama", "metin", None, "a",
           "Yer şekilleri ve iklim doğal; fabrika ve yol beşerî çevre özelliğidir.", "Yükselti (I) ve iklim (III) insan eliyle oluşmamıştır; doğal çevre özelliğidir. Fabrika (II) ve karayolu (IV) beşerîdir. Cevap B.",
           {"A": "II (fabrika) beşerîdir.", "C": "II ve IV beşerîdir.", "D": "IV (karayolu) beşerîdir."}))

S.append(Q("İnsanlar yaşadıkları yerin doğal koşullarına uyum sağlar ya da doğal çevreyi değiştirir.\n\nAşağıdakilerden hangisi insanların doğal çevreye uyum sağlamasına örnek DEĞİLDİR?",
           ["Ormanların kesilerek yerine fabrika kurulması", "Soğuk yerlerde kalın duvarlı evler yapılması", "Kar yağışı fazla olan yerlerde çatıların dik yapılması", "Sıcak yerlerde açık renkli, ince giysiler giyilmesi"], "A", "kolay", "Tip3a", "olumsuz + kavram", "metin", None, "b",
           "Uyum, doğal koşullara göre yaşamı düzenlemektir; değiştirme doğal çevreye müdahaledir.", "Ormanı kesip fabrika kurmak doğal çevreyi değiştirmektir. Diğerleri iklime uygun yaşam biçimleridir. Cevap A.",
           {"B": "Kalın duvar soğuğa karşı uyumdur.", "C": "Dik çatı karın birikmemesi için yapılan bir uyumdur.", "D": "İnce giysi sıcağa karşı uyumdur."}, kok_tipi="olumsuz"))

G[f"{T}_09"] = balonlar([("Elif", "Köyümüz Doğu Karadeniz'de. Evlerimiz yamaçlara dağınık kurulmuş, bahçelerimizde çay yetişiyor.", dict(kiz=True, giysi=PAL[1], sac=2))])
S.append(Q("Görselde Elif'in köyünü anlattığı konuşma verilmiştir.\n\nElif'in anlattıklarında aşağıdaki doğal çevre özelliklerinden hangisinin etkisi görülmektedir?",
           ["Eğimli arazi ve bol yağış", "Düz arazi ve kurak yazlar", "Geniş kumsallar ve ılık kışlar", "Bozkır ve uzun süren kar örtüsü"], "A", "orta", "Tip3k", "görselli + çıkarım", "konuşma", f"gorseller/{T}_09.svg", "b",
           "Engebeli arazi dağınık yerleşmeye, bol yağış çay tarımına yol açar.", "Evlerin yamaçlara dağınık kurulması eğimli araziden, çay yetişmesi her mevsim yağışlı iklimden kaynaklanır. Cevap A.",
           {"B": "Düz arazide evler bir arada olur; çay kurak yerde yetişmez.", "C": "Elif kumsaldan söz etmemiştir; çay ılık kıştan çok yağışla ilgilidir.", "D": "Bozkırda çay yetişmez."}, cizim=cz("konuşma balonu", "Elif'in köyü", "kod (svg)")))

S.append(Q("Doğu Anadolu'nun büyük bölümü yüksek plato ve dağlardan oluşur. Bu nedenle kışlar uzun ve soğuk geçer, kar yerde uzun süre kalır.\n\nDoğu Anadolu'nun yükseltisi az olsaydı aşağıdakilerden hangisinin gerçekleşmesi beklenirdi?",
           ["Kışların daha ılık geçmesi", "Yaylacılığın daha da yaygınlaşması", "Karla kaplı gün sayısının artması", "Nüfusun daha da seyrekleşmesi"], "A", "orta", "Tip3c", "bağlam + varsayım", "metin", None, "b",
           "Yükselti arttıkça sıcaklık düşer; yükselti azalınca iklim ılımanlaşır.", "Yükseltinin azalması sıcaklığın artmasını sağlar; kışlar daha ılık geçer. Diğerleri yükseltinin fazla olmasının sonuçlarıdır. Cevap A.",
           {"B": "Yaylacılık yüksek yerlerin yaz otlaklarına bağlıdır.", "C": "Yükselti azalınca kar süresi kısalır.", "D": "Ilıman koşullar nüfusu artırabilir."}))

S.append(Q("Antalya'ya her yıl yurt içinden ve yurt dışından çok sayıda turist gelmektedir.\n\nBu durumu en iyi açıklayan ifade aşağıdakilerden hangisidir?",
           ["Yazların sıcak ve güneşli geçmesi, uzun kumsalları ve havalimanı gibi ulaşım olanakları turizmi geliştirmiştir.", "Kışların uzun ve karlı geçmesi nedeniyle dağlarda kayak merkezleri kurulmuş, bu durum turizmin tek nedeni olmuştur.", "Yazların sıcak ve güneşli geçmesi turizmi geliştirmiştir; havalimanı ve otellerin ise turizme hiçbir etkisi olmamıştır.", "Uzun kumsalları olmasına rağmen havalimanı ve otel bulunmadığı için turistler yalnızca tarihî yerleri gezer."], "A", "zor", "Tip3f", "uzun şıklı + bağlam", "metin", None, "b",
           "Turizm hem doğal (iklim, kıyı) hem beşerî (ulaşım, konaklama) özelliklere bağlıdır.", "Antalya'da Akdeniz iklimi sayesinde yazlar sıcak ve güneşlidir, kumsallar uzundur; havalimanı ve oteller de turizmi destekler. Cevap A.",
           {"B": "Antalya kıyılarında kışlar ılıktır; turizmin tek nedeni kayak değildir.", "C": "İklim önemlidir ama havalimanı ve oteller gibi beşerî etkenler de turizmi geliştirir.", "D": "Antalya'da havalimanı ve çok sayıda otel vardır."}))

S.append(Q("İnsanların yaşamak ve çalışmak için doğal çevreye eklediği evler, yollar, köprüler ve fabrikalar gibi ögelerin tümü bir kavramla ifade edilir.\n\nBu kavram aşağıdakilerden hangisidir?",
           ["Beşerî çevre", "Doğal çevre", "Bitki örtüsü", "Yer şekilleri"], "A", "kolay", "Tip4a", "bağlam + kavram", "metin", None, "a",
           "Beşerî çevre insanların oluşturduğu çevredir.", "Ev, yol, köprü ve fabrika insan yapımıdır; bunların oluşturduğu çevreye beşerî çevre denir. Cevap A.",
           {"B": "Doğal çevre insan etkisi olmadan oluşur.", "C": "Bitki örtüsü doğal çevre ögesidir.", "D": "Yer şekilleri doğal çevre ögesidir."}))

G[f"{T}_13"] = yatay_grafik("Bazı illerde yaklaşık nüfus yoğunluğu", ["İstanbul", "Kocaeli", "Ardahan", "Tunceli"], [2970, 570, 17, 12], eksen="Kilometrekareye düşen kişi sayısı", xmax=3000, adim=500)
S.append(Q("Grafikte bazı illerde bir kilometrekareye düşen yaklaşık kişi sayısı verilmiştir.\n\nNüfus yoğunluğu en az olan iki ilin ortak doğal özelliği aşağıdakilerden hangisi olabilir?",
           ["Yükseltinin fazla, kışların uzun ve soğuk olması", "Deniz kıyısında ve düz ovalarda bulunmaları", "Sanayi kuruluşlarının çok olması", "İklimlerinin her mevsim ılık olması"], "A", "orta", "Tip5a", "grafikli + yorum", "grafik", f"gorseller/{T}_13.svg", "b",
           "Yükseltinin fazla ve iklimin sert olduğu yerlerde nüfus seyrektir.", "En az yoğunluk Tunceli (12) ve Ardahan'dadır (17). İki il de yüksek ve engebelidir; kışları uzun ve soğuktur. Cevap A.",
           {"B": "Bu iller kıyıda değildir; kıyı ve ovalar nüfusu artırır.", "C": "Sanayi beşerî bir özelliktir ve nüfusu artırır.", "D": "Bu illerde kışlar soğuktur."}, cizim=cz("çubuk grafik", "Nüfus yoğunluğu", "kod (svg)")))

G[f"{T}_14"] = akis([("1", "Bol yağış"), ("2", "Geniş ormanlar"), ("3", "?"), ("4", "Ahşap evler")], yon='yatay')
S.append(Q("Görseldeki akışta Doğu Karadeniz'de doğal çevrenin konutları nasıl etkilediği gösterilmiştir. Üçüncü kutu boş bırakılmıştır.\n\nBoş kutuya aşağıdakilerden hangisi yazılmalıdır?",
           ["Ağaç malzemenin kolay bulunması", "Taş malzemenin bol olması", "Yazların kurak geçmesi", "Arazinin düz olması"], "A", "kolay", "Tip3i", "görselli + tamamlama", "şema", f"gorseller/{T}_14.svg", "b",
           "Konut yapımında çevrede kolay bulunan malzeme kullanılır.", "Bol yağış ormanları, ormanlar da ağaç malzemenin kolay bulunmasını sağlar; bu yüzden ahşap ev yapılır. Cevap A.",
           {"B": "Taş malzeme taş evlerin nedenidir.", "C": "Akışın başında bol yağış vardır.", "D": "Doğu Karadeniz'de arazi eğimlidir."}, cizim=cz("akış", "Yağış-orman-ahşap ev", "kod (svg)")))

anahtar(S, oto_anahtar(2201, {6: "B"}))
yaz_set(KAZ, T, BAS + "Test 01", OC, S, G)
