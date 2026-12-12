from s7_2_2_ortak import *
G = {}; S = []; T = "T01"

G[f"{T}_01"] = v01()
S.append(Q("Haritada Türkiye'den yardım ulaştırılan bazı ülkeler numaralarla gösterilmiştir. Bu ülkelere kıtlık, sel, deprem ve iç karışıklık gibi sorunlar yaşandığında gıda, ilaç ve barınma yardımı gönderilmiştir.\n\nHaritadaki oklar Türkiye'nin küresel sorunların çözümündeki hangi rolünü en iyi yansıtır?",
           ["Zor durumdaki ülkelere insani yardım ulaştırması", "Yalnızca komşu ülkelerle ilgilenmesi", "Başka ülkelerden yardım beklemesi", "Bu ülkelerle ticareti tamamen kesmesi"], "A", "kolay", "Tip2c", "harita + özellik", "harita", f"gorseller/{T}_01.svg", "a",
           "Türkiye, farklı kıtalardaki ülkelere insani yardım ulaştırmaktadır.", "Oklar Türkiye'den Afrika ve Asya'daki ülkelere uzanmaktadır. Bu ülkelere gıda, ilaç ve barınma yardımı gönderildiği belirtilmiştir. Bu, insani yardım rolünü gösterir. Cevap A.",
           {"B": "Somali, Pakistan ve Afganistan Türkiye'nin komşusu değildir.", "C": "Oklar Türkiye'den diğer ülkelere doğrudur; yardım gönderen Türkiye'dir.", "D": "Haritada ticaretle ilgili bir bilgi yoktur."}, cizim=cz("harita", "Yardım okları (V01)")))

G[f"{T}_02"] = v02()
S.append(Q("Haritada, 2022 yılında Türkiye ve Birleşmiş Milletlerin (BM) arabuluculuğuyla açılan Karadeniz tahıl koridoru gösterilmiştir. 1 numaralı noktadaki limandan çıkan tahıl gemileri 2 numaralı noktadaki boğazdan geçerek dünyaya ulaşmıştır.\n\nBu girişim en çok hangi küresel sorunun çözümüne katkı sağlamıştır?",
           ["Dünyadaki gıda sıkıntısı", "Okyanuslardaki plastik kirliliği", "Kutuplardaki buzulların erimesi", "Ormanların yok olması"], "A", "orta", "Tip2b", "görselli + açıklama", "harita", f"gorseller/{T}_02.svg", "a",
           "Arabuluculuk küresel gıda sorununun hafifletilmesine katkı sağlayabilir.", "Tahıl, ekmek gibi temel gıdaların hammaddesidir. Tahıl gemilerinin dünyaya ulaşması gıda sıkıntısının azalmasına katkı sağlamıştır. Haritadaki ekmek simgesi de bunu gösterir. Cevap A.",
           {"B": "Tahıl taşınması plastik kirliliğiyle ilgili değildir.", "C": "Buzulların erimesi iklim değişikliğiyle ilgilidir.", "D": "Haritada orman ya da ağaçla ilgili bir öğe yoktur."}, cizim=cz("harita", "Tahıl koridoru (V02)")))

G[f"{T}_03"] = v03()
S.append(Q("Görselde, ülkesindeki savaştan kaçan insanlar için kurulmuş bir çadır kent ve yardım kolileri gösterilmiştir. Türkiye, dünyada en çok sığınmacıya ev sahipliği yapan ülkelerden biridir.\n\nBu bilgiyi anlamını değiştirmeden en doğru biçimde ifade eden cümle aşağıdakilerden hangisidir?",
           ["Türkiye, savaş nedeniyle yurdunu terk etmek zorunda kalan çok sayıda insana barınma ve yardım sağlamaktadır.", "Türkiye, dünyadaki bütün sığınmacıları tek başına barındırmaktadır.", "Türkiye'ye gelen sığınmacılar yalnızca çadırlarda yaşamaktadır.", "Türkiye'de hiç sığınmacı bulunmamaktadır."], "A", "orta", "Tip2d", "görselli + yorum", "resim", f"gorseller/{T}_03.svg", "c",
           "Yorum yapılırken bilgi abartılmadan aktarılır.", "Çadır kent ve yardım kolileri barınma ve yardım sağlandığını gösterir. Türkiye'nin çok sayıda sığınmacıya ev sahipliği yaptığı belirtilmiştir. Cevap A.",
           {"B": "\"Bütün sığınmacılar\" ifadesi abartıdır; bilgi \"en çok sığınmacıya ev sahipliği yapan ülkelerden biri\" demektedir.", "C": "\"Yalnızca\" ifadesi bilgide yer almaz.", "D": "Bilgiyle çelişir."}, cizim=cz("sahne", "Çadır kent (V03)")))

G[f"{T}_04"] = v05()
S.append(Q("Görselde aralarında anlaşmazlık bulunan iki ülkenin temsilcileri ile Türkiye'nin temsilcisi bir masa etrafında gösterilmiştir. Turuncu bayrakçık Türkiye'yi temsil etmektedir.\n\nGörsele göre Türkiye'nin temsilcisi hangi harfle gösterilmiştir ve bu görüşmede nasıl bir rol üstlenmiştir?",
           ["B; taraflar arasında arabuluculuk yaparak barışa katkı sağlamak", "A; anlaşmazlığın taraflarından biri olmak", "C; görüşmeyi yalnızca izlemek", "B; taraflardan birinin yanında savaşa katılmak"], "A", "orta", "Tip2a", "görselli + rol", "resim", f"gorseller/{T}_04.svg", "a",
           "Arabulucu, anlaşmazlıktaki taraflar arasında uzlaşma arar.", "Turuncu bayrakçık ortadaki B kişisinin önündedir. Taraflar iki yanda, Türkiye ortada oturmaktadır. Bu, arabuluculuk rolünü gösterir. Cevap A.",
           {"B": "A'nın önünde mavi bayrakçık vardır; A taraflardan birinin temsilcisidir.", "C": "C'nin önünde yeşil bayrakçık vardır; C de taraflardan biridir.", "D": "Görselde masa etrafında bir görüşme vardır; savaşa katılma söz konusu değildir."}, cizim=cz("sahne", "Barış görüşmesi (V05)")))

G[f"{T}_05"] = tablo_svg(["", "Sorun", "Türkiye'nin katkısı"], [["1", "Bir ülkede deprem", "Arama kurtarma ekibi gönderilmesi"], ["2", "Kuraklık ve susuzluk", "Su kuyuları açılması"], ["3", "Savaştan kaçan insanlar", "Sınırların bütün insanlara kapatılması"], ["4", "Gıda sıkıntısı", "Tahıl gemilerinin geçişine arabuluculuk"]], genis=[50, 330, 520], ust="Deniz'in tablosu")
S.append(Q("Deniz, bazı sorunları ve Türkiye'nin bu sorunların çözümüne katkısını tabloda göstermiştir. Ancak bir satırda hata yapmıştır.\n\nDeniz hangi numaralı satırda hata yapmıştır?",
           ["3", "1", "2", "4"], "A", "kolay", "Tip5b", "tablolu + hata bulma", "tablo", f"gorseller/{T}_05.svg", "b",
           "Türkiye savaştan kaçan insanlara kapılarını açmış ve onlara barınma sağlamıştır.", "Türkiye savaştan kaçan milyonlarca insana ev sahipliği yapmaktadır. Sınırların kapatılması bir çözüm katkısı değildir. 3. satır hatalıdır. Cevap A.",
           {"B": "Türkiye depremlerde başka ülkelere arama kurtarma ekipleri göndermektedir.", "C": "Türkiye, Afrika'daki bazı ülkelerde su kuyuları açmıştır.", "D": "Türkiye, tahıl gemilerinin geçişi için arabuluculuk yapmıştır."}, cizim=cz("tablo", "Deniz'in tablosu", "kod (svg)")))

G[f"{T}_06"] = kartlar([("1. haber", "Türk arama kurtarma ekipleri depremin vurduğu bir ülkede enkaz altındaki insanları kurtardı.", {}), ("2. haber", "Bir okulda öğrenciler atıkları türlerine göre ayırarak geri dönüşüme gönderdi.", {}), ("3. haber", "Türkiye, iki ülke arasındaki anlaşmazlığın çözümü için tarafları İstanbul'da bir araya getirdi.", {})], sutun=1, baslik="Haber kartları")
S.append(Q("Kartlarda üç haber verilmiştir.\n\nBu haberlerden hangisi Türkiye'nin barışın korunmasına yönelik bir katkısını gösterir?",
           ["3. haber", "1. haber", "2. haber", "1. ve 2. haber"], "A", "kolay", "Tip3k", "görselli + seçme", "kart", f"gorseller/{T}_06.svg", "b",
           "Arabuluculuk barışa katkı sağlar.", "Anlaşmazlık içindeki tarafları bir araya getirmek arabuluculuktur ve barışın korunmasına katkı sağlar. Cevap A.",
           {"B": "Arama kurtarma afetlere yönelik insani yardımdır.", "C": "Atıkları ayırmak çevre sorununa yönelik bir katkıdır.", "D": "Bu iki haber barışla ilgili değildir."}, cizim=cz("kartlar", "Haberler", "kod (svg)")))

S.append(Q("Türkiye'nin bölgesel ve küresel sorunlarla ilgili şu bilgiler verilmiştir:\n\nI. Türkiye, Birleşmiş Milletlerin kurucu üyelerindendir.\nII. Türkiye, yalnızca kendi sınırları içindeki sorunlarla ilgilenir.\nIII. Türkiye, afetlerden etkilenen ülkelere insani yardım ulaştırır.\n\nBu bilgilerden hangileri doğrudur?",
           ["Yalnız I", "Yalnız II", "II ve III", "I ve III"], "D", "orta", "Tip1", "öncüllü + bilgi", "metin", None, "a",
           "Türkiye uluslararası kuruluşlarda yer alır ve insani yardım yapar.", "Türkiye 1945'te BM'nin kurucu üyeleri arasında yer almıştır (I). Afetlerden etkilenen ülkelere yardım ulaştırır (III). Bu nedenle yalnızca kendi sınırlarıyla ilgilendiği söylenemez; II yanlıştır. Cevap D.",
           {"A": "III de doğrudur.", "B": "II yanlıştır.", "C": "II yanlıştır."}))

S.append(Q("Aşağıdakilerden hangisi Türkiye'nin küresel sorunların çözümüne yaptığı katkılardan biri değildir?",
           ["Afet yaşayan ülkelerle bütün ilişkilerini kesmesi", "Afet bölgelerine arama kurtarma ekipleri göndermesi", "Ülkeler arasındaki anlaşmazlıklarda arabuluculuk yapması", "Kuraklık yaşanan bölgelerde su kuyuları açması"], "A", "kolay", "Tip3a", "olumsuz + bilgi", "metin", None, "a",
           "Afet yaşayan ülkelere destek olmak, sorunların çözümüne katkıdır.", "Türkiye afetlerde yardım ulaştırır. İlişkileri kesmek bir katkı değildir. Cevap A.",
           {"B": "Arama kurtarma ekipleri göndermek bir katkıdır.", "C": "Arabuluculuk barışa katkıdır.", "D": "Su kuyuları susuzluk sorununa çözümdür."}, kok_tipi="olumsuz"))

G[f"{T}_09"] = balonlar([("Burak", "Bir ülkede yaşanan sel ya da deprem yalnızca o ülkenin sorunudur; diğer ülkelerin yardım etmesine gerek yoktur.", dict(kiz=False, giysi=PAL[0], sac=1))])
S.append(Q("Görselde Burak'ın düşüncesi verilmiştir. Burak'ın düşüncesi yanlıştır.\n\nBurak'ın düşüncesini düzeltmek için aşağıdakilerden hangisi söylenmelidir?",
           ["Büyük afetlerde ülkelerin dayanışması, can kayıplarını azaltır ve yaraların daha hızlı sarılmasını sağlar.", "Afetler yalnızca zengin ülkelerde yaşanır.", "Afetlere karşı hiçbir şey yapılamaz.", "Yardım yalnızca aynı dili konuşan ülkelere yapılmalıdır."], "A", "orta", "Tip3d", "görselli + düzeltme", "konuşma", f"gorseller/{T}_09.svg", "c",
           "Afetlerde uluslararası dayanışma önemlidir.", "Büyük afetlerde etkilenen ülkenin imkânları yetmeyebilir. Diğer ülkelerin yardımı can kayıplarını azaltır ve iyileşmeyi hızlandırır. Cevap A.",
           {"B": "Afetler her ülkede yaşanabilir.", "C": "Arama kurtarma ve yardımlarla afetlerin zararı azaltılabilir.", "D": "İnsani yardım dil ayrımı gözetmeden yapılır."}, cizim=cz("konuşma balonu", "Burak'ın düşüncesi", "kod (svg)")))

S.append(Q("Türkiye, Avrupa ile Asya arasında bulunur ve Karadeniz'i Akdeniz'e bağlayan boğazlara sahiptir. Bu konumu sayesinde birçok bölgesel sorunda taraflarla kolayca iletişim kurabilmektedir.\n\nTürkiye böyle bir konuma sahip olmasaydı aşağıdakilerden hangisinin gerçekleşmesi daha zor olurdu?",
           ["Karadeniz'den çıkan tahıl gemilerinin geçişi için arabuluculuk yapması", "Kendi şehirlerinde parklar yapması", "Okullarında sıfır atık uygulaması başlatması", "Ülke içinde ağaç dikme kampanyası düzenlemesi"], "A", "orta", "Tip3c", "bağlam + varsayım", "metin", None, "c",
           "Coğrafi konum, ülkenin bölgesel sorunlardaki rolünü etkiler.", "Tahıl gemileri Karadeniz'den boğazlar yoluyla dünyaya ulaşmıştır. Türkiye'nin boğazlara sahip olması bu arabuluculukta etkili olmuştur. Diğer seçenekler ülke içi uygulamalardır ve konuma bağlı değildir. Cevap A.",
           {"B": "Park yapmak ülke içi bir uygulamadır.", "C": "Sıfır atık uygulaması konumdan bağımsızdır.", "D": "Ağaç dikme kampanyası konumdan bağımsızdır."}))

S.append(Q("\"2023 yılında Libya'da büyük bir sel felaketi yaşandı. Türkiye, bölgeye arama kurtarma ekipleri, sağlık personeli ve yardım malzemesi taşıyan gemiler gönderdi. Kurulan sahra hastanelerinde yaralılar tedavi edildi.\"\n\nBu metinden çıkarılabilecek en uygun sonuç aşağıdakilerden hangisidir?",
           ["Türkiye, başka ülkelerde yaşanan afetlerde farklı türlerde yardım ulaştırarak sorunun çözümüne katkı sağlamaktadır.", "Selden sonra Libya'nın bütün ihtiyaçları yalnızca Türkiye tarafından karşılanmış ve başka hiçbir ülke yardım göndermemiştir.", "Türkiye'den gönderilen gemiler aynı zamanda ticari ürün taşımış olabilir; çünkü gemiler büyük yük kapasitesine sahiptir.", "Türkiye, Libya'ya yalnızca para yardımı yapmış, sağlık ve arama kurtarma desteği sağlamamıştır."], "A", "zor", "Tip3f", "uzun şıklı + çıkarım", "metin", None, "c",
           "Afetlerde insani yardım farklı biçimlerde yapılır.", "Metinde arama kurtarma, sağlık ve malzeme yardımı birlikte anlatılmaktadır. Bu, Türkiye'nin farklı türlerde yardımla soruna katkı sağladığını gösterir. Cevap A.",
           {"B": "Metinde başka ülkelerle ilgili bilgi yoktur; \"yalnızca\" ifadesi metne dayanmaz.", "C": "Metinde gemilerin ticari ürün taşıdığına dair bilgi yoktur; bu ihtimal metne dayanmaz.", "D": "Metinde sağlık ve arama kurtarma desteği verildiği açıkça yazmaktadır."}))

S.append(Q("Aralarında anlaşmazlık bulunan tarafları bir araya getirerek sorunun barışçıl yollarla çözülmesine yardımcı olmaya ne ad verilir?",
           ["Arabuluculuk", "Göç", "Kıtlık", "Sanayileşme"], "A", "kolay", "Tip4a", "kavram", "metin", None, "a",
           "Arabulucu taraflar arasında uzlaşma arar.", "Tarafları bir araya getirip barışçıl çözüm aramak arabuluculuktur. Cevap A.",
           {"B": "Göç, insanların yaşadıkları yeri değiştirmesidir.", "C": "Kıtlık, yiyecek sıkıntısıdır.", "D": "Sanayileşme, üretimde makinelerin yaygınlaşmasıdır."}))

G[f"{T}_13"] = sutun_grafik("Bir okulun deprem bölgesi için topladığı yardım kolisi", ["5-A", "5-B", "6-A", "6-B"], [24, 18, 30, 16], eksen="Koli sayısı", ymax=35, adim=5, deger_yaz=True)
S.append(Q("Grafikte bir okulun sınıflarının deprem bölgesine göndermek için topladığı yardım kolisi sayıları gösterilmiştir.\n\nEn çok koli toplayan sınıf ile en az koli toplayan sınıf arasındaki fark kaçtır?",
           ["14", "30", "12", "6"], "A", "kolay", "Tip5a", "grafikli + işlem", "grafik", f"gorseller/{T}_13.svg", "b",
           "Fark, en büyük değerden en küçük değerin çıkarılmasıyla bulunur.", "En çok koli 6-A sınıfında (30), en az koli 6-B sınıfındadır (16). 30 − 16 = 14. Cevap A.",
           {"B": "En çok koli toplayan sınıfın değeridir.", "C": "6-A ile 5-B arasındaki farktır.", "D": "6-A ile 5-A arasındaki farktır."}, cizim=cz("sütun grafik", "Yardım kolileri", "kod (svg)")))

G[f"{T}_14"] = akis([("1", "Afet haberi alınır"), ("2", "?"), ("3", "Ekip uçakla bölgeye gider"), ("4", "Enkazda arama yapılır")], yon='yatay')
S.append(Q("Görseldeki akışta, yurt dışında yaşanan bir depremde Türk arama kurtarma ekibinin çalışma adımları gösterilmiştir. İkinci kutu boş bırakılmıştır.\n\nBoş kutuya aşağıdakilerden hangisi yazılmalıdır?",
           ["Ekip ve araç gereçler hazırlanır", "Ekip Türkiye'ye geri döner", "Enkazdan çıkarılanlar tedavi edilir", "Bölgedeki binalar yeniden yapılır"], "A", "kolay", "Tip3i", "görselli + sıralama", "şema", f"gorseller/{T}_14.svg", "a",
           "Yola çıkmadan önce ekip ve malzeme hazırlanmalıdır.", "Haber alındıktan sonra ekip ve araç gereç hazırlanmalı, ardından uçakla bölgeye gidilmelidir. Cevap A.",
           {"B": "Dönüş çalışmalar bittikten sonradır.", "C": "Tedavi, aramadan sonra yapılır.", "D": "Yeniden yapılanma çok daha sonraki bir aşamadır."}, cizim=cz("akış", "Arama kurtarma", "kod (svg)")))

anahtar_s(S, 3731, {6: "D"})
yaz_set(KAZ, T, BAS + "Test 01", OC, S, G)
