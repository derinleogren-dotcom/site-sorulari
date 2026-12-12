from s7_1_3_ortak import *
G = {}; S = []; T = "T01"

G[f"{T}_01"] = vv("V01")
S.append(Q("Görselde Kurtuluş Savaşı yıllarında Anadolu'da cepheye cephane taşıyan kağnılar temsilî olarak gösterilmiştir.\n\nBu görsel, Türk toplumunun millî mücadele karşısındaki hangi tutumunu en iyi yansıtır?",
           ["Halkın, elindeki imkânlarla orduya destek olması", "Halkın, savaşın sonucuna ilgisiz kalması", "Mücadeleye yalnızca askerlerin katılması", "Halkın, ticaret yollarını genişletmeye çalışması"], "A", "kolay", "Tip2c", "görselli + tutum", "resim", f"gorseller/{T}_01.svg", "b",
           "Kurtuluş Savaşı'nda halk cephe gerisinden orduyu desteklemiştir.", "Kağnılarla cephane taşınması, halkın kendi imkânlarını kullanarak orduya destek verdiğini gösterir. Cevap A.",
           {"B": "Halk savaşa ilgisiz kalmamış, cepheye malzeme taşımıştır.", "C": "Cephane taşıyan halk da mücadeleye katılmıştır.", "D": "Kağnılar ticaret için değil cephane taşımak için kullanılmıştır."}, cizim=cz("sahne", "Kağnılar (V01)")))

G[f"{T}_02"] = vv("V02")
S.append(Q("Görselde bir kumbarada biriken paralardan bir uçağa doğru uzanan bir ok çizilmiştir. Görsel, bir bağış kampanyasını simgelemektedir.\n\nBu görselle anlatılmak istenen düşünce aşağıdakilerden hangisidir?",
           ["Küçük katkılar bir araya geldiğinde büyük bir ortak ihtiyaç karşılanabilir.", "Uçak yolculuğu için para biriktirmek gerekir.", "Para biriktirmek yalnızca kişinin kendisine yarar sağlar.", "Bağış yalnızca çok zengin kişilerin işidir."], "A", "orta", "Tip2b", "görselli + simge yorumu", "resim", f"gorseller/{T}_02.svg", "d",
           "Bireysel bağışlar birleşince toplumsal bir güç oluşur.", "Kumbaradaki küçük paraların bir uçağa dönüşmesi, herkesin küçük katkısının birleşerek büyük bir ihtiyacı karşılayabileceğini anlatır. Cevap A.",
           {"B": "Görseldeki kumbara ve bayrak, kişisel bir yolculuğu değil ortak bir kampanyayı anlatır.", "C": "Görsel, bağışların ortak bir amaca hizmet ettiğini vurgular.", "D": "Kumbaradaki küçük paralar herkesin katkı sağlayabileceğini gösterir."}, cizim=cz("kompozisyon", "Bağış kampanyası (V02)")))

G[f"{T}_03"] = v03()
S.append(Q("Görselde deprem bölgesine gönderilecek yardım kolilerini getiren Ali, Zeynep ve babası gösterilmiştir.\n\nAşağıdakilerden hangileri bu ailenin davranışıyla aynı tutumun örneğidir?\n\nI. Kurtuluş Savaşı'nda halkın orduya yiyecek ve giyecek vermesi\nII. Orman yangınlarından sonra fidan dikme kampanyalarına katılınması\nIII. Bir apartmanda herkesin yalnızca kendi işini düşünmesi",
           ["I ve II", "Yalnız III", "I ve III", "II ve III"], "A", "orta", "Tip2d", "görselli + karşılaştırma", "resim", f"gorseller/{T}_03.svg", "c",
           "Ortak bir sorun karşısında yardıma koşmak farklı dönemlerde benzer biçimlerde görülür.", "Aile, ortak bir sorun karşısında imkânlarını paylaşmaktadır. I ve II'de de insanlar ortak bir sorun için katkı sağlamıştır. III ise bunun tersidir. Cevap A.",
           {"B": "III, yardımlaşmanın tersidir.", "C": "III yardımlaşma örneği değildir.", "D": "III yardımlaşma örneği değildir; I ise örnektir."}, cizim=cz("sahne", "Deprem yardımı (V03)")))

G[f"{T}_04"] = vv("V05", bant={0: "Kırmızı: depremlerden etkilenen iller · Oklar: yardım gönderilen yönler"})
S.append(Q("Haritada 6 Şubat 2023'te yaşanan Kahramanmaraş merkezli depremlerden etkilenen iller kırmızıyla, farklı illerden bu bölgeye gönderilen yardımlar oklarla gösterilmiştir.\n\nHaritadan çıkarılabilecek en uygun sonuç aşağıdakilerden hangisidir?",
           ["Afet bölgesine ülkenin farklı yerlerinden yardım ulaştırılmıştır.", "Depremlerden yalnızca bir il etkilenmiştir.", "Yardımlar yalnızca deprem bölgesine komşu illerden gönderilmiştir.", "Yardımların hepsi deniz yoluyla taşınmıştır."], "A", "orta", "Tip2a", "harita + çıkarım", "harita", f"gorseller/{T}_04.svg", "b",
           "Büyük afetlerde dayanışma ülke geneline yayılır.", "Oklar ülkenin batısından, kuzeyinden, doğusundan ve ortasından deprem bölgesine uzanmaktadır. Yardım ülkenin farklı yerlerinden gelmiştir. Cevap A.",
           {"B": "Haritada çok sayıda il kırmızıyla gösterilmiştir.", "C": "Okların bir kısmı bölgeye uzak illerden çıkmaktadır.", "D": "Haritada yardımların hangi yolla taşındığı gösterilmemiştir."}, cizim=cz("harita", "2023 depremleri (V05)")))

G[f"{T}_05"] = tablo_svg(["", "Millî mesele", "Toplumun tutumu"], [["1", "Kurtuluş Savaşı", "Halk cepheye cephane ve yiyecek taşıdı."], ["2", "1999 Marmara Depremi", "Gönüllüler arama kurtarma çalışmalarına katıldı."], ["3", "2021 orman yangınları", "Halk fidan bağışı kampanyalarına katıldı."], ["4", "1974 Kıbrıs meselesi", "Toplum, Kıbrıs Türklerinin durumuna ilgisiz kaldı."]], genis=[50, 300, 520], ust="Berk'in tablosu")
S.append(Q("Berk, bazı millî meseleleri ve Türk toplumunun bu meseleler karşısındaki tutumunu tabloda göstermiştir. Ancak bir satırda hata yapmıştır.\n\nBerk hangi numaralı satırda hata yapmıştır?",
           ["4", "1", "2", "3"], "A", "orta", "Tip5b", "tablolu + hata bulma", "tablo", f"gorseller/{T}_05.svg", "b",
           "Türk toplumu Kıbrıs Türklerinin güvenliğini millî bir mesele olarak görmüştür.", "Türk toplumu Kıbrıs Türklerinin can güvenliğine sahip çıkmıştır; ilgisiz kaldığı söylenemez. 4. satır hatalıdır. Cevap A.",
           {"B": "Kurtuluş Savaşı'nda halk cepheye malzeme taşımıştır.", "C": "1999 depreminde gönüllüler arama kurtarmaya katılmıştır.", "D": "Orman yangınlarından sonra fidan kampanyaları düzenlenmiştir."}, cizim=cz("tablo", "Berk'in tablosu", "kod (svg)")))

G[f"{T}_06"] = kartlar([("1. örnek", "Halk, elindeki yiyecek ve giyeceğin bir kısmını orduya verdi.", {}), ("2. örnek", "Depremden sonra ülkenin her yerinden bölgeye yardım kolileri gönderildi.", {}), ("3. örnek", "Millî bayramlarda evlere ve iş yerlerine bayraklar asıldı.", {})], sutun=1, baslik="Türk toplumunun tutumlarından örnekler")
S.append(Q("Kartlarda Türk toplumunun farklı durumlarda gösterdiği bazı tutumlar verilmiştir.\n\nBu örneklerden hangisi bir doğal afet karşısında gösterilen tutumdur?",
           ["2. örnek", "1. örnek", "3. örnek", "Hiçbiri"], "A", "kolay", "Tip3k", "görselli + seçme", "kart", f"gorseller/{T}_06.svg", "b",
           "Deprem bir doğal afettir.", "Deprem bir doğal afettir; 2. örnekte depremden sonra gösterilen yardımlaşma anlatılmıştır. Cevap A.",
           {"B": "1. örnek savaş dönemindeki desteği anlatır.", "C": "3. örnek millî bayramlardaki tutumu anlatır.", "D": "2. örnek doğal afetle ilgilidir."}, cizim=cz("kartlar", "Tutum örnekleri", "kod (svg)")))

S.append(Q("Türk toplumunun millî meseleler karşısındaki tutumlarıyla ilgili şu ifadeler verilmiştir:\n\nI. Zor zamanlarda yardımlaşma ve dayanışma gösterir.\nII. Bu tutumlar toplumsal birlikteliği güçlendirir.\nIII. Bu tutumlar yalnızca savaş dönemlerinde görülür.\n\nBu ifadelerden hangileri doğrudur?",
           ["Yalnız I", "Yalnız III", "II ve III", "I ve II"], "D", "orta", "Tip1", "öncüllü + genelleme", "metin", None, "d",
           "Dayanışma savaşta da afette de görülür.", "Türk toplumu zor zamanlarda dayanışma gösterir (I) ve bu tutum birlikteliği güçlendirir (II). Depremler, yangınlar ve salgınlarda da görüldüğü için III yanlıştır. Cevap D.",
           {"A": "II de doğrudur.", "B": "III yanlıştır; afetlerde de dayanışma görülür.", "C": "III yanlıştır."}))

S.append(Q("Aşağıdakilerden hangisi Türk toplumunun millî meseleler karşısında gösterdiği dayanışmaya örnek değildir?",
           ["Bir satıcının depremden sonra çadır fiyatlarını aşırı artırması", "Kurtuluş Savaşı'nda halkın orduya yiyecek ve giyecek vermesi", "Depremlerden sonra kan bağışı için uzun kuyrukların oluşması", "Depremden sonra komşuların birlikte çadır kurması"], "A", "kolay", "Tip3a", "olumsuz + bilgi", "metin", None, "b",
           "Zor durumu fırsata çevirmek dayanışmaya aykırıdır.", "Afetten sonra fiyatları aşırı artırmak, insanların zor durumundan çıkar sağlamaktır; dayanışma değildir. Cevap A.",
           {"B": "Halkın orduya destek vermesi dayanışmadır.", "C": "Kan bağışı afetzedelere yardımdır.", "D": "Birlikte çadır kurmak dayanışmadır."}, kok_tipi="olumsuz"))

G[f"{T}_09"] = balonlar([("Selin", "Millî meseleler yalnızca devleti ilgilendirir; biz vatandaşların bu konularda yapabileceği hiçbir şey yoktur.", dict(kiz=True, giysi=PAL[1], sac=0))])
S.append(Q("Görselde Selin'in millî meselelerle ilgili düşüncesi verilmiştir. Selin'in düşüncesi yanlıştır.\n\nSelin'in düşüncesini düzeltmek için aşağıdakilerden hangisi söylenmelidir?",
           ["Tarih boyunca vatandaşlar da sorumluluk almıştır; savaşta orduya destek olmuş, afetlerde gönüllü çalışmışlardır.", "Millî meselelerde yalnızca yetişkinler görev alabilir.", "Vatandaşların görevi yalnızca haberleri izlemektir.", "Millî meseleler yalnızca bir bölgedeki insanları ilgilendirir."], "A", "orta", "Tip3d", "görselli + düzeltme", "konuşma", f"gorseller/{T}_09.svg", "d",
           "Millî meselelerin çözümünde vatandaşların da payı vardır.", "Kurtuluş Savaşı'nda halkın orduya destek olması, afetlerde gönüllülerin çalışması vatandaşların da sorumluluk aldığını gösterir. Cevap A.",
           {"B": "Çocuklar da kampanyalara katılarak katkı sağlayabilir.", "C": "Vatandaşlar etkin biçimde katkı sağlayabilir.", "D": "Millî meseleler bütün toplumu ilgilendirir."}, cizim=cz("konuşma balonu", "Selin'in düşüncesi", "kod (svg)")))

S.append(Q("Kurtuluş Savaşı yıllarında yayımlanan Tekâlif-i Milliye Emirleri ile halktan yiyecek, giyecek ve taşıma araçları gibi malların bir bölümünü orduya vermesi istenmiş, halk da bu çağrıya uymuştur.\n\nHalk bu desteği vermeseydi aşağıdakilerden hangisinin olması beklenirdi?",
           ["Ordunun ihtiyaçları karşılanamaz, mücadele zorlaşırdı.", "Ordunun silah ve cephane sayısı artardı.", "Savaş daha kısa sürede ve kolayca kazanılırdı.", "Halkın orduya güveni artardı."], "A", "orta", "Tip3c", "bağlam + varsayım", "metin", None, "a",
           "Halkın desteği ordunun ihtiyaçlarını karşılamada belirleyiciydi.", "Ordunun yiyecek, giyecek ve taşıma ihtiyacı büyük ölçüde halkın desteğiyle karşılanmıştır. Bu destek olmasaydı ordu zor durumda kalırdı. Cevap A.",
           {"B": "Destek olmasaydı ordunun malzemesi azalırdı.", "C": "Malzeme eksikliği savaşı zorlaştırırdı.", "D": "Varsayımla ilgisi olmayan bir sonuçtur."}))

S.append(Q("\"1999 Marmara Depremi'nden sonra pek çok gönüllü bölgeye giderek yardım etti. Bu depremden edinilen deneyimlerle afetlere hazırlık eğitimleri artırıldı, gönüllü arama kurtarma ekipleri yaygınlaştı. 2023 depremlerinde bu ekiplerin pek çoğu kısa sürede bölgeye ulaştı.\"\n\nBu metinden çıkarılabilecek en uygun sonuç aşağıdakilerden hangisidir?",
           ["Geçmişteki afetlerden edinilen deneyimler, toplumun sonraki afetlerde daha örgütlü dayanışma göstermesine katkı sağlamıştır.", "2023 depremlerindeki bütün kurtarma çalışmalarını yalnızca gönüllü ekipler yapmış, devlet kurumları bu çalışmalara katılmamıştır.", "Gönüllü arama kurtarma ekiplerinin sayısı 2023'ten sonra azalmış olabilir; çünkü toplum art arda yaşanan afetlerden yorulmuştur.", "Afetlere hazırlık eğitimleri yalnızca okullarda verilmiş, yetişkinler bu eğitimlere hiç katılmamıştır."], "A", "zor", "Tip3f", "uzun şıklı + çıkarım", "metin", None, "c",
           "Deneyimler dayanışmayı daha örgütlü hâle getirir.", "Metin, 1999'dan sonra eğitimlerin arttığını ve gönüllü ekiplerin yaygınlaştığını, bu ekiplerin 2023'te hızla bölgeye ulaştığını söyler. Deneyimin dayanışmayı güçlendirdiği sonucu çıkar. Cevap A.",
           {"B": "Metinde devlet kurumlarının katılmadığına dair bilgi yoktur.", "C": "Metinde 2023 sonrasına ait bir bilgi yoktur; bu ihtimal metne dayanmaz.", "D": "Metinde eğitimlerin kimlere verildiği belirtilmemiştir."}))

S.append(Q("İnsanların zor durumda birbirine yardım etmesine, sorunları ve sorumlulukları birlikte paylaşmasına ne ad verilir?",
           ["Dayanışma", "Rekabet", "Bağımsızlık", "Kentleşme"], "A", "kolay", "Tip4a", "kavram", "metin", None, "b",
           "Dayanışma toplumsal birlikteliğin temelidir.", "Zor zamanlarda birbirine yardım etmek ve sorumlulukları paylaşmak dayanışmadır. Cevap A.",
           {"B": "Rekabet, bir amaca ulaşmak için yarışmaktır.", "C": "Bağımsızlık, bir devletin ya da kişinin başkasına bağlı olmamasıdır.", "D": "Kentleşme, kent nüfusunun artmasıdır."}))

G[f"{T}_13"] = sutun_grafik("Bir okulda deprem bölgesi için toplanan koliler", ["5. sınıflar", "6. sınıflar", "7. sınıflar", "8. sınıflar"], [40, 55, 70, 35], eksen="Koli sayısı", ymax=80, adim=10, deger_yaz=True)
S.append(Q("Grafikte bir okulda deprem bölgesine gönderilmek üzere sınıf seviyelerine göre toplanan koli sayıları gösterilmiştir.\n\nBu okulda toplam kaç koli toplanmıştır?",
           ["200", "165", "130", "70"], "A", "kolay", "Tip5a", "grafikli + işlem", "grafik", f"gorseller/{T}_13.svg", "b",
           "Toplam, bütün değerlerin toplanmasıyla bulunur.", "40 + 55 + 70 + 35 = 200 koli toplanmıştır. Cevap A.",
           {"B": "8. sınıfların kolileri eklenmemiştir (40 + 55 + 70).", "C": "5. ve 8. sınıflar eklenmemiştir; hesap eksiktir.", "D": "Yalnızca 7. sınıfların koli sayısıdır."}, cizim=cz("sütun grafik", "Koliler", "kod (svg)")))

G[f"{T}_14"] = akis([("1", "İhtiyacı belirlemek"), ("2", "Duyuru yapmak"), ("3", "?"), ("4", "Yardımları ulaştırmak")], yon='yatay')
S.append(Q("Görseldeki akışta, bir okulun afetten etkilenen bölge için düzenlediği yardım kampanyasının adımları gösterilmiştir. Üçüncü kutu boş bırakılmıştır.\n\nBoş kutuya aşağıdakilerden hangisi yazılmalıdır?",
           ["Bağışları toplayıp düzenlemek", "Kampanyayı sona erdirmek", "İhtiyaç listesini hiç dikkate almamak", "Duyuruyu geri çekmek"], "A", "kolay", "Tip3i", "görselli + sıralama", "şema", f"gorseller/{T}_14.svg", "b",
           "Duyurudan sonra bağışlar toplanır, ardından ulaştırılır.", "İhtiyaç belirlenip duyuru yapıldıktan sonra bağışlar toplanıp düzenlenmeli, ardından bölgeye ulaştırılmalıdır. Cevap A.",
           {"B": "Kampanya bitmeden yardımlar ulaştırılamaz.", "C": "İhtiyaç listesi yardımın doğru yere gitmesini sağlar.", "D": "Duyuru geri çekilirse bağış toplanamaz."}, cizim=cz("akış", "Kampanya adımları", "kod (svg)")))

anahtar_s(S, 3711, {6: "D"})
yaz_set(KAZ, T, BAS + "Test 01", OC, S, G)
