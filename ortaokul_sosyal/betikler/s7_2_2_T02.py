from s7_2_2_ortak import *
G = {}; S = []; T = "T02"

G[f"{T}_01"] = v04()
S.append(Q("Görselde, büyük bir depremin yaşandığı bir ülkede çalışan bir arama kurtarma ekibi gösterilmiştir. Ekip, Türkiye'den gönderilmiştir.\n\nGörselden aşağıdakilerden hangisi çıkarılabilir?",
           ["Türkiye, başka ülkelerde yaşanan afetlerde arama kurtarma desteği vermektedir.", "Depremde bölgedeki bütün binalar yıkılmıştır.", "Arama kurtarma çalışmaları yalnızca köpeklerle yapılmaktadır.", "Deprem yalnızca Türkiye'de yaşanan bir afettir."], "A", "kolay", "Tip3b", "görselli + çıkarım", "resim", f"gorseller/{T}_01.svg", "a",
           "Arama kurtarma ekipleri yurt dışındaki afetlere de gönderilir.", "Görselde hasarlı bina önünde arama kurtarma görevlileri, arama köpeği ve Türk bayrağı vardır. Bu, Türkiye'nin başka ülkedeki bir afette destek verdiğini gösterir. Cevap A.",
           {"B": "Görselde arkadaki binalar ayaktadır; yalnızca bir bina hasarlıdır.", "C": "Görselde görevliler de çalışmaktadır; köpek ekibin bir parçasıdır.", "D": "Depremler dünyanın birçok yerinde yaşanır."}, cizim=cz("sahne", "Arama kurtarma (V04)")))

G[f"{T}_02"] = v06()
S.append(Q("Grafikte bir okulda sıfır atık uygulaması kapsamında bir ayda toplanan atıkların miktarı (kg) gösterilmiştir. Mavi kutu kâğıt, sarı kutu plastik, yeşil kutu cam, gri kutu metal atıklar içindir.\n\nGrafiğe göre aşağıdakilerden hangisi söylenebilir?",
           ["Kâğıt ve plastik atıkların toplamı, cam ve metal atıkların toplamının iki katıdır.", "En az toplanan atık türü camdır.", "Plastik atık miktarı kâğıt atık miktarına eşittir.", "Toplanan atıkların toplamı 200 kg'dır."], "A", "orta", "Tip5c", "grafikli + yorum", "grafik", f"gorseller/{T}_02.svg", "b",
           "Grafikteki değerler toplanarak karşılaştırılabilir.", "Kâğıt 120, plastik 80, cam 60, metal 40 kg'dır. Kâğıt + plastik = 200 kg, cam + metal = 100 kg'dır. 200, 100'ün iki katıdır. Cevap A.",
           {"B": "En az toplanan atık 40 kg ile metaldir.", "C": "Plastik 80 kg, kâğıt 120 kg'dır.", "D": "Toplam 120 + 80 + 60 + 40 = 300 kg'dır."}, cizim=cz("sütun grafik", "Okul atıkları (V06)")))

G[f"{T}_03"] = v07()
S.append(Q("Görselde, Türkiye'nin desteğiyle kurak bir bölgede açılan bir su kuyusu gösterilmiştir. Bu tür kuyular sayesinde bölgede yaşayanlar temiz suya kendi yaşadıkları yerde ulaşabilmektedir.\n\nBu bilgiyi anlamını değiştirmeden en doğru biçimde ifade eden cümle aşağıdakilerden hangisidir?",
           ["Türkiye'nin desteğiyle açılan su kuyuları, kurak bölgelerde yaşayan insanların temiz suya yakından ulaşmasını sağlamaktadır.", "Türkiye, kurak bölgelerdeki su sorununu tamamen ortadan kaldırmıştır.", "Kurak bölgelerde yaşayan insanlar suyu yalnızca başka ülkelerden satın almaktadır.", "Su kuyuları yalnızca tarlaları sulamak için açılmaktadır."], "A", "orta", "Tip3h", "görselli + yeniden ifade", "resim", f"gorseller/{T}_03.svg", "c",
           "Yeniden ifade edilirken bilgi abartılmaz ve değiştirilmez.", "Bilgi, kuyular sayesinde insanların temiz suya yaşadıkları yerde ulaştığını söyler. A seçeneği bunu anlamı koruyarak ifade eder. Cevap A.",
           {"B": "\"Tamamen ortadan kaldırmıştır\" ifadesi abartıdır.", "C": "Bilgide su satın almakla ilgili bir ifade yoktur.", "D": "Bilgi, kuyuların insanların temiz suya ulaşması için açıldığını söyler."}, cizim=cz("sahne", "Su kuyusu (V07)")))

G[f"{T}_04"] = v10()
S.append(Q("Görselde ortadaki termometre küresel ısınmayı, çevresindeki kutular ise küresel ısınmanın bazı sonuçlarını göstermektedir: sel, kuraklık ve insanların yaşadıkları yeri terk etmek zorunda kalması. Dördüncü kutu boş bırakılmıştır.\n\nBoş kutuya küresel ısınmanın sonuçlarından hangisi yazılabilir?",
           ["Buzulların erimesiyle deniz seviyesinin yükselmesi", "Gece ile gündüzün oluşması", "Depremlerin meydana gelmesi", "Ay'ın evrelerinin oluşması"], "A", "orta", "Tip2b", "görselli + sonuç", "şema", f"gorseller/{T}_04.svg", "a",
           "Küresel ısınma dünyanın birçok yerini etkileyen bir küresel sorundur.", "Sıcaklıkların artması buzulların erimesine ve deniz seviyesinin yükselmesine yol açar. Cevap A.",
           {"B": "Gece ile gündüz Dünya'nın kendi ekseni etrafında dönmesiyle oluşur.", "C": "Depremler yer kabuğundaki hareketlerle oluşur.", "D": "Ay'ın evreleri Ay'ın Dünya etrafında dolanmasıyla oluşur."}, cizim=cz("neden-sonuç", "Küresel ısınma (V10)")))

G[f"{T}_05"] = tablo_svg(["Rol", "Örnek"], [["I. Arabuluculuk", "a) Kuraklık yaşanan bir ülkede kalıcı su kuyuları açılması"], ["II. Acil insani yardım", "b) Deprem bölgesine çadır ve battaniye gönderilmesi"], ["III. Kalkınma desteği", "c) Anlaşmazlık içindeki iki ülkenin temsilcilerinin bir araya getirilmesi"]], genis=[260, 640], ust="Roller ve örnekler")
S.append(Q("Tabloda Türkiye'nin sorunların çözümündeki bazı rolleri ve örnekler karışık olarak verilmiştir.\n\nRoller ile örnekler aşağıdakilerin hangisinde doğru eşleştirilmiştir?",
           ["I-c, II-b, III-a", "I-a, II-b, III-c", "I-b, II-a, III-c", "I-c, II-a, III-b"], "A", "orta", "Tip4c", "tablolu + eşleştirme", "tablo", f"gorseller/{T}_05.svg", "b",
           "Acil yardım hemen ihtiyacı karşılar; kalkınma desteği kalıcı çözüm üretir.", "Tarafları bir araya getirmek arabuluculuktur (I-c). Depremden hemen sonra çadır göndermek acil insani yardımdır (II-b). Kalıcı su kuyusu açmak kalkınma desteğidir (III-a). Cevap A.",
           {"B": "Su kuyusu açmak arabuluculuk değildir.", "C": "Çadır göndermek arabuluculuk değildir.", "D": "Kalıcı su kuyusu acil yardım değil kalkınma desteğidir."}, cizim=cz("tablo", "Roller", "kod (svg)")))

G[f"{T}_06"] = karsilastir(("Bölgesel sorun", ["Belirli bir bölgeyi ya da birkaç ülkeyi etkiler.", "Örnek: Bir ülkede yaşanan sel felaketi", "Örnek: İki komşu ülke arasındaki anlaşmazlık"]), ("Küresel sorun", ["Dünyadaki pek çok ülkeyi etkiler.", "Örnek: İklim değişikliği", "Örnek: Salgın hastalıklar"]))
S.append(Q("Görselde bölgesel ve küresel sorunlar karşılaştırılmıştır.\n\nBu karşılaştırmaya göre aşağıdakilerden hangisi söylenebilir?",
           ["Küresel sorunların çözümü, bölgesel sorunlara göre daha fazla ülkenin iş birliğini gerektirir.", "Bölgesel sorunlar dünyadaki bütün ülkeleri aynı anda etkiler.", "İklim değişikliği bölgesel bir sorundur.", "Sel felaketi her zaman küresel bir sorundur."], "A", "orta", "Tip3g", "görselli + karşılaştırma", "şema", f"gorseller/{T}_06.svg", "b",
           "Bir sorunun etki alanı genişledikçe çözümü için gereken iş birliği de artar.", "Küresel sorunlar pek çok ülkeyi etkilediği için çözümleri de pek çok ülkenin birlikte çalışmasını gerektirir. Cevap A.",
           {"B": "Bölgesel sorunlar belirli bir bölgeyi etkiler.", "C": "İklim değişikliği küresel sorun örneği olarak verilmiştir.", "D": "Sel, bölgesel sorun örneği olarak verilmiştir."}, cizim=cz("karşılaştırma", "Bölgesel ve küresel", "kod (svg)")))

S.append(Q("Bölgesel ve küresel sorunlarla ilgili şu ifadeler verilmiştir:\n\nI. İklim değişikliği küresel bir sorundur.\nII. Küresel sorunlar tek bir ülkenin çabasıyla kolayca çözülebilir.\nIII. Bölgesel sorunlar hiçbir zaman başka ülkeleri etkilemez.\n\nBu ifadelerden hangileri doğrudur?",
           ["Yalnız I", "Yalnız II", "I ve III", "II ve III"], "A", "orta", "Tip1", "öncüllü + bilgi", "metin", None, "b",
           "Küresel sorunlar ülkelerin iş birliğini gerektirir.", "İklim değişikliği bütün dünyayı etkiler (I doğru). Küresel sorunlar ülkelerin birlikte çalışmasını gerektirir (II yanlış). Bölgesel bir savaş göç yoluyla komşu ülkeleri de etkileyebilir (III yanlış). Cevap A.",
           {"B": "II yanlıştır.", "C": "III yanlıştır.", "D": "II ve III yanlıştır."}))

S.append(Q("Aşağıdakilerden hangisi küresel sorunlardan biri değildir?",
           ["Bir mahalledeki parkın bakımsız kalması", "İklim değişikliği", "Salgın hastalıkların yayılması", "Okyanuslarda plastik atıkların birikmesi"], "A", "kolay", "Tip3a", "olumsuz + sınıflama", "metin", None, "b",
           "Küresel sorunlar dünyadaki pek çok ülkeyi etkiler.", "Bir mahalledeki parkın bakımsız kalması yalnızca o mahalleyi ilgilendiren yerel bir sorundur. Cevap A.",
           {"B": "İklim değişikliği bütün dünyayı etkiler.", "C": "Salgınlar ülkeler arasında hızla yayılabilir.", "D": "Okyanus kirliliği birçok ülkenin kıyılarını etkiler."}, kok_tipi="olumsuz"))

G[f"{T}_09"] = balonlar([("Selin", "Türkiye, Birleşmiş Milletlerin barışı koruma görevlerine katılarak dünya barışına katkı sağlamaktadır.", dict(kiz=True, giysi=PAL[1], sac=0)), ("Emir", "Türkiye yalnızca kendi ülkesinde yaşanan afetlerle ilgilenir.", dict(kiz=False, giysi=PAL[2], sac=1)), ("Ece", "Küresel sorunlar yalnızca büyük ve zengin ülkeleri ilgilendirir.", dict(kiz=True, giysi=PAL[3], sac=2))])
S.append(Q("Görselde üç öğrencinin Türkiye'nin rolüyle ilgili düşünceleri verilmiştir.\n\nHangi öğrencinin söylediği doğrudur?",
           ["Selin", "Emir", "Ece", "Emir ve Ece"], "A", "kolay", "Tip3k", "görselli + seçme", "konuşma", f"gorseller/{T}_09.svg", "a",
           "Türkiye uluslararası barış görevlerine katılır.", "Türkiye, BM'nin barışı koruma görevlerinde yer almıştır. Selin'in söylediği doğrudur. Cevap A.",
           {"B": "Türkiye başka ülkelerdeki afetlere de yardım gönderir.", "C": "Küresel sorunlar bütün ülkeleri ilgilendirir.", "D": "İkisinin de söylediği yanlıştır."}, cizim=cz("konuşma balonu", "Üç öğrenci", "kod (svg)")))

S.append(Q("Küresel ısınmanın en önemli nedenlerinden biri, fosil yakıtların kullanılmasıyla havaya salınan sera gazlarıdır. Ülkeler bu gazları azaltmak için uluslararası anlaşmalar imzalamaktadır.\n\nÜlkeler bu konuda hiç iş birliği yapmasaydı aşağıdakilerden hangisi beklenirdi?",
           ["Sera gazlarını azaltmak ve küresel ısınmayı yavaşlatmak daha zor olurdu.", "Küresel ısınma kendiliğinden sona ererdi.", "Fosil yakıt kullanımı bütün dünyada hemen biterdi.", "Buzulların erimesi tamamen dururdu."], "A", "orta", "Tip3c", "bağlam + varsayım", "metin", None, "c",
           "Küresel sorunların çözümü ortak çaba gerektirir.", "Sera gazları bütün dünyanın havasına karışır. Ülkeler birlikte hareket etmezse gazları azaltmak ve ısınmayı yavaşlatmak zorlaşır. Cevap A.",
           {"B": "İş birliği olmadan sorun büyüme eğilimindedir.", "C": "İş birliği olmadan fosil yakıt kullanımı azalmaz.", "D": "Isınma sürerse buzulların erimesi de sürer."}))

S.append(Q("\"Türkiye'de 2017 yılında Sıfır Atık Projesi başlatıldı. Bu projeyle atıkların kaynağında türlerine göre ayrılması ve geri kazanılması amaçlandı. 2022 yılında Birleşmiş Milletler Genel Kurulu, Türkiye'nin de öncülük ettiği bir kararla 30 Mart'ı Uluslararası Sıfır Atık Günü ilan etti.\"\n\nBu metinden çıkarılabilecek en uygun sonuç aşağıdakilerden hangisidir?",
           ["Türkiye'nin ülke içinde başlattığı bir çevre uygulaması, uluslararası düzeyde de karşılık bulmuştur.", "Sıfır Atık Projesi sayesinde Türkiye'de hiç atık kalmamış ve bütün atıklar geri kazanılmıştır.", "30 Mart'ın seçilmesinin nedeni, projenin o gün başlatılmış olması olabilir; çünkü özel günler genellikle başlangıç tarihlerine göre belirlenir.", "Birleşmiş Milletler, atık sorununun yalnızca Türkiye'yi ilgilendirdiğini kabul etmiştir."], "A", "zor", "Tip3f", "uzun şıklı + çıkarım", "metin", None, "c",
           "Bir ülkenin çevre girişimi küresel ölçekte örnek alınabilir.", "Metinde Türkiye'de başlatılan projenin, Türkiye'nin öncülük ettiği bir BM kararıyla dünyada özel bir güne dönüştüğü anlatılır. Cevap A.",
           {"B": "\"Hiç atık kalmamış\" ifadesi metne dayanmayan bir abartıdır.", "C": "Metinde 30 Mart'ın neden seçildiğine dair bilgi yoktur; bu ihtimal metne dayanmaz.", "D": "Uluslararası gün ilan edilmesi sorunun bütün dünyayı ilgilendirdiğini gösterir."}))

S.append(Q("Ülkelerin ortak bir sorunu çözmek ya da ortak bir amaca ulaşmak için birlikte çalışmasına ne ad verilir?",
           ["İş birliği", "Rekabet", "Göç", "Kıtlık"], "A", "kolay", "Tip4a", "kavram", "metin", None, "b",
           "Küresel sorunlar ülkelerin iş birliğini gerektirir.", "Ortak amaç için birlikte çalışmak iş birliğidir. Cevap A.",
           {"B": "Rekabet, tarafların birbirini geçmeye çalışmasıdır.", "C": "Göç, yaşanılan yerin değiştirilmesidir.", "D": "Kıtlık, yiyecek sıkıntısıdır."}))

G[f"{T}_13"] = sutun_grafik("Bir sınıfın geri dönüşüme gönderdiği atık", ["1. hafta", "2. hafta", "3. hafta", "4. hafta"], [6, 9, 12, 15], eksen="Atık (kg)", ymax=20, adim=5, deger_yaz=True)
S.append(Q("Grafikte bir sınıfın dört hafta boyunca geri dönüşüme gönderdiği atık miktarı gösterilmiştir.\n\nSınıf dört haftada toplam kaç kilogram atığı geri dönüşüme göndermiştir?",
           ["42", "15", "36", "27"], "A", "kolay", "Tip5a", "grafikli + işlem", "grafik", f"gorseller/{T}_13.svg", "b",
           "Toplam, bütün değerlerin toplanmasıyla bulunur.", "6 + 9 + 12 + 15 = 42 kg. Cevap A.",
           {"B": "4. haftanın değeridir.", "C": "Son üç haftanın toplamıdır.", "D": "İlk üç haftanın toplamıdır."}, cizim=cz("sütun grafik", "Geri dönüşüm", "kod (svg)")))

G[f"{T}_14"] = akis([("1", "Atık oluşur"), ("2", "?"), ("3", "Geri dönüşüm tesisine gönderilir"), ("4", "Yeni ürün yapılır")], yon='yatay')
S.append(Q("Görseldeki akışta, sıfır atık uygulamasında bir atığın geri kazanılma adımları gösterilmiştir. İkinci kutu boş bırakılmıştır.\n\nBoş kutuya aşağıdakilerden hangisi yazılmalıdır?",
           ["Atıklar türlerine göre ayrı kutulara atılır", "Atıklar toprağa gömülür", "Yeni ürün mağazada satılır", "Atıklar yakılarak yok edilir"], "A", "kolay", "Tip3i", "görselli + sıralama", "şema", f"gorseller/{T}_14.svg", "a",
           "Geri dönüşüm için atıklar kaynağında ayrılmalıdır.", "Atıklar önce türlerine göre ayrılmalı, ardından tesise gönderilmelidir. Cevap A.",
           {"B": "Gömülen atık geri kazanılamaz.", "C": "Satış, ürün yapıldıktan sonradır.", "D": "Yakılan atık geri dönüşüme gönderilemez."}, cizim=cz("akış", "Sıfır atık", "kod (svg)")))

anahtar_s(S, 3732, {6: "A"})
yaz_set(KAZ, T, BAS + "Test 02", OC, S, G)
