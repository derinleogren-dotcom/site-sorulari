from s6_3_4_ortak import *
G = {}; S = []; T = "T06"

G[f"{T}_01"] = v03(["1071", "1075", "?", "1243"], ["Malazgirt Savaşı", "Türkiye Selçuklu Devleti kuruldu", "Miryokefalon Savaşı", "Kösedağ Savaşı"])
S.append(Q("Zaman şeridinde XI-XIII. yüzyıllarda Anadolu'da yaşanan bazı olaylar verilmiştir. Bir olayın yılı soru işaretiyle gösterilmiştir.\n\nSoru işaretli yere aşağıdakilerden hangisi yazılmalıdır?",
           ["1176", "1097", "1207", "1230"], "A", "orta", "Tip5c", "görselli + kronoloji", "şema", f"gorseller/{T}_01.svg", "a",
           "Miryokefalon Savaşı 1176'da yapılmıştır.", "II. Kılıç Arslan, Bizans'ı 1176'da Miryokefalon'da yenmiştir. Cevap A.",
           {"B": "1097'de Haçlılar İznik'i almıştır.", "C": "1207'de Antalya alınmıştır.", "D": "1230'da Yassıçemen Savaşı yapılmıştır."}, cizim=cz("zaman şeridi", "Olaylar (V03)")))

G[f"{T}_02"] = vv("V07")
S.append(Q("Görselde bir kalenin önüne kurulmuş ordugâh gösterilmiştir. XI-XIII. yüzyıllarda Türkler Anadolu'daki pek çok kaleyi bu şekilde kuşatarak almıştır.\n\nKalelerin fethedilmesinin Anadolu'nun Türkleşmesine etkisiyle ilgili hangisi söylenebilir?",
           ["Kalelerin alınması, Türklerin çevresindeki bölgeye kalıcı olarak yerleşmesini kolaylaştırmıştır.", "Kalelerin alınması Türklerin Anadolu'dan çekilmesine yol açmıştır.", "Kaleler alındıktan sonra hiç kullanılmamıştır.", "Kalelerin alınması Haçlı Seferleri'ni başlatmıştır."], "A", "orta", "Tip3b", "görselli + yorum", "resim", f"gorseller/{T}_02.svg", "c",
           "Kaleler bir bölgenin savunma ve yönetim merkezidir.", "Kalesi alınan bölge Türklerin yönetimine geçer; bu da çevreye yerleşmeyi kolaylaştırır ve Türkleşmeyi hızlandırır. Cevap A.",
           {"B": "Fetihler yerleşmeyi artırmıştır.", "C": "Alınan kaleler savunma ve yönetim için kullanılmıştır.", "D": "Haçlı Seferleri'nin amacı Kudüs'tür."}, cizim=cz("sahne", "Ordugâh (V07)")))

G[f"{T}_03"] = vv("V10", bant={0: ""})
S.append(Q("Haritada Türkiye Selçuklu Devleti'nin başkentinin İznik'ten Konya'ya taşınması kesikli okla gösterilmiştir.\n\nBaşkentin Konya'ya taşınmasının Orta Anadolu'ya etkisiyle ilgili hangisi söylenebilir?",
           ["Konya'nın bir Türk-İslam kültür ve yönetim merkezi olarak gelişmesini sağlamıştır.", "Orta Anadolu'nun Bizans'a bırakılmasına yol açmıştır.", "Konya'nın bir liman şehri olmasını sağlamıştır.", "Orta Anadolu'daki Türk nüfusunu azaltmıştır."], "A", "orta", "Tip2c", "görselli + yorum", "harita", f"gorseller/{T}_03.svg", "c",
           "Başkent olan şehirler yönetim ve kültür merkezi olur.", "Başkent olan Konya'da saray, cami ve medreseler yapılmış; şehir Orta Anadolu'nun Türk-İslam kültür ve yönetim merkezi olmuştur. Cevap A.",
           {"B": "Orta Anadolu Türklerin elinde kalmıştır.", "C": "Konya bir iç bölge şehridir.", "D": "Başkentin gelmesi Türk nüfusunu artırmıştır."}, cizim=cz("harita", "Başkent değişimi (V10)")))

G[f"{T}_04"] = etiketle(vv("V11", bant={0: "XIII. yüzyılda Moğol saldırıları"}), [(510, 405, 170, 50, "Kösedağ")])
S.append(Q("Haritada XIII. yüzyılda Moğolların Anadolu'ya ilerleyişi oklarla, 1243'teki Kösedağ Savaşı'nın yeri çapraz kılıçla gösterilmiştir.\n\nHaritaya göre Moğollar Anadolu'ya hangi yönden gelmiştir?",
           ["Doğudan", "Batıdan", "Kuzeyden, Karadeniz üzerinden", "Güneyden, Akdeniz üzerinden"], "A", "kolay", "Tip2a", "görselli + harita", "harita", f"gorseller/{T}_04.svg", "a",
           "Haritada oklar doğudan batıya doğrudur.", "Oklar Hazar Denizi'nin doğusundan başlayıp batıya, Anadolu'ya uzanır. Moğollar doğudan gelmiştir. Cevap A.",
           {"B": "Oklar batıdan başlamaz.", "C": "Oklar Karadeniz'den gelmez.", "D": "Oklar Akdeniz'den gelmez."}, cizim=cz("harita", "Moğol saldırıları (V11)")))

G[f"{T}_05"] = kartlar([("I", "Bizans'a elçi gönderilmesi", {}), ("II", "Antalya'nın kuşatılarak alınması", {}), ("III", "Venediklilerle ticaret antlaşması yapılması", {}), ("IV", "Yassıçemen Savaşı", {})], sutun=2, numara=False, baslik="Türkiye Selçuklularının faaliyetleri")
S.append(Q("Kartlarda Türkiye Selçuklularının bazı faaliyetleri verilmiştir.\n\nBu faaliyetler aşağıdakilerin hangisinde doğru sınıflandırılmıştır?",
           ["Siyasi faaliyet: I ve III · Askerî mücadele: II ve IV", "Siyasi faaliyet: I ve II · Askerî mücadele: III ve IV", "Siyasi faaliyet: II ve III · Askerî mücadele: I ve IV", "Siyasi faaliyet: III ve IV · Askerî mücadele: I ve II"], "A", "orta", "Tip4b", "görselli + sınıflama", "kart", f"gorseller/{T}_05.svg", "b",
           "Elçi göndermek ve antlaşma yapmak siyasi; kuşatma ve savaş askerîdir.", "Elçi göndermek (I) ve antlaşma yapmak (III) siyasi faaliyettir; kuşatma (II) ve savaş (IV) askerî mücadeledir. Cevap A.",
           {"B": "Kuşatma (II) askerî, antlaşma (III) siyasidir.", "C": "Elçi göndermek (I) siyasi, kuşatma (II) askerîdir.", "D": "Savaş (IV) askerî, elçi göndermek (I) siyasidir."}, cizim=cz("kartlar", "Faaliyetler", "kod (svg)")))

G[f"{T}_06"] = kartlar([("Danişmentname", "Danişmentname, Danişment Gazi ve arkadaşlarının Anadolu'daki mücadelelerini anlatan bir destandır. Destanda gaziler kaleleri fetheder, fethedilen yerlere camiler yapılır.", {})], sutun=1, baslik="Bir kaynak")
S.append(Q("Kartta bir destan tanıtılmıştır.\n\nBu kaynaktan aşağıdakilerden hangisine ulaşılabilir?",
           ["Anadolu'daki fetihler destanlara konu olmuş ve halkın hafızasında yer etmiştir.", "Danişmentliler Haçlıların yanında savaşmıştır.", "Destanlarda yalnızca deniz savaşları anlatılmıştır.", "Danişment Gazi Bizans'ın hükümdarıdır."], "A", "orta", "Tip3g", "görselli + kaynak", "kart", f"gorseller/{T}_06.svg", "a",
           "Destanlar bir toplumun önemli olaylarını kuşaktan kuşağa aktarır.", "Danişmentname'de Anadolu'daki mücadelelerin anlatılması, fetihlerin halkın hafızasında yer ettiğini gösterir. Cevap A.",
           {"B": "Kartta böyle bir bilgi yoktur; destanda gaziler kaleleri fetheder.", "C": "Destanda kale fetihleri anlatılır.", "D": "Danişment Gazi Danişmentli Beyliği'nin kurucusudur."}, cizim=cz("bilgi kartı", "Danişmentname", "kod (svg)")))

S.append(Q("Anadolu'nun İslamlaşmasıyla ilgili şu ifadeler verilmiştir:\n\nI. Fethedilen şehirlerde camiler yapılmıştır.\nII. Medreselerde eğitim verilmiştir.\nIII. Fethedilen yerlerde vakıflar kurulmuştur.\n\nBu ifadelerden hangileri Anadolu'nun İslamlaşmasına katkı sağlamıştır?",
           ["Yalnız I", "I ve II", "II ve III", "I, II ve III"], "D", "orta", "Tip1", "öncüllü + yorum", "metin", None, "c",
           "Dinî, eğitim ve yardımlaşma kurumları İslamlaşmayı güçlendirmiştir.", "Camiler (I), medreseler (II) ve vakıflar (III) İslam kültürünün Anadolu'da yayılmasını ve yerleşmesini sağlamıştır. Cevap D.",
           {"A": "II ve III de katkı sağlamıştır.", "B": "III de katkı sağlamıştır.", "C": "I de katkı sağlamıştır."}))

S.append(Q("Türkiye Selçuklu Devleti 1075'te kurulmuş ve 1308'e kadar varlığını sürdürmüştür.\n\nAşağıdakilerden hangisi Türkiye Selçuklu Devleti ile ilgili söylenemez?",
           ["Kudüs'ü almak için Haçlı Seferleri düzenlemiştir.", "İlk başkenti İznik'tir.", "Kösedağ'da Moğollara yenilmiştir.", "Antalya ve Sinop'u almıştır."], "A", "orta", "Tip3a", "olumsuz + bilgi", "metin", None, "a",
           "Haçlı Seferleri'ni Avrupalılar düzenlemiştir; Türkiye Selçukluları Haçlılara karşı savaşmıştır.", "Haçlı Seferleri Avrupalılar tarafından düzenlenmiştir; Türkiye Selçukluları Haçlılara karşı mücadele etmiştir. Cevap A.",
           {"B": "İlk başkent İznik'tir.", "C": "1243'te Kösedağ'da Moğollara yenilmiştir.", "D": "Antalya 1207'de, Sinop 1214'te alınmıştır."}, kok_tipi="olumsuz"))

G[f"{T}_09"] = balonlar([("Deniz", "Malazgirt Savaşı'nda Türkler Haçlılarla savaştı.", dict(kiz=True, giysi=PAL[1], sac=1))])
S.append(Q("Görselde Deniz'in söyledikleri verilmiştir. Deniz'in bilgisi yanlıştır.\n\nDeniz'in bilgisini düzeltmek için aşağıdakilerden hangisi söylenmelidir?",
           ["Malazgirt Savaşı, Büyük Selçuklular ile Bizans arasında yapılmıştır.", "Malazgirt Savaşı, Türkiye Selçukluları ile Moğollar arasında yapılmıştır.", "Malazgirt Savaşı, Danişmentliler ile Haçlılar arasında yapılmıştır.", "Malazgirt Savaşı, Gazneliler ile Bizans arasında yapılmıştır."], "A", "orta", "Tip3d", "görselli + düzeltme", "konuşma", f"gorseller/{T}_09.svg", "a",
           "Haçlı Seferleri 1096'da, Malazgirt'ten sonra başlamıştır.", "Malazgirt 1071'de Büyük Selçuklular ile Bizans arasında yapılmıştır; Haçlı Seferleri ise 1096'da başlamıştır. Cevap A.",
           {"B": "Kösedağ Savaşı Türkiye Selçukluları ile Moğollar arasındadır.", "C": "Danişmentliler Malazgirt'ten sonra kurulmuştur.", "D": "Gazneliler Anadolu'da Bizans'la savaşmamıştır."}, cizim=cz("konuşma balonu", "Deniz'in yanılgısı", "kod (svg)")))

S.append(Q("Türkiye Selçukluları 1214'te Karadeniz kıyısındaki Sinop'u almıştır. Bu liman, Karadeniz'in kuzeyindeki Kırım ile yapılan ticarette önemli bir kapı olmuştur.\n\nTürkiye Selçukluları Sinop'u almasaydı aşağıdakilerden hangisi beklenirdi?",
           ["Karadeniz üzerinden Kırım'la yapılan ticaret zorlaşırdı.", "Türkiye Selçuklu Devleti hiç kurulmazdı.", "Akdeniz'deki limanlar da alınamazdı.", "Türkler Anadolu'dan çekilirdi."], "A", "orta", "Tip3c", "bağlam + varsayım", "metin", None, "c",
           "Limanlar deniz ticaretinin kapısıdır.", "Metne göre Sinop Kırım ticaretinin kapısıdır. Alınmasaydı bu ticaret zorlaşırdı. Cevap A.",
           {"B": "Devlet 1075'te kurulmuştur.", "C": "Antalya Sinop'tan önce alınmıştır.", "D": "Bu aşırı bir genellemedir."}))

S.append(Q("Malazgirt Zaferi her yıl 26 Ağustos'ta Muş'un Malazgirt ilçesinde törenlerle anılmaktadır.\n\nBu durumla ilgili en uygun yorum aşağıdakilerden hangisidir?",
           ["Malazgirt Zaferi, Anadolu'nun Türk yurdu olmasının başlangıcı sayıldığı için toplumun ortak hafızasında önemli bir yer tutar.", "Malazgirt Zaferi yalnızca Muş'ta yaşayanları ilgilendiren, ülkenin geri kalanı için hiçbir anlam taşımayan yerel bir olaydır.", "Malazgirt Zaferi son yıllarda yaşanmış bir olay olduğu için anma törenleri yalnızca savaşı görenler tarafından yapılmaktadır.", "Malazgirt Zaferi'nin anılması, bu savaşın Türklerin Anadolu'dan çekilmesiyle sonuçlandığını hatırlatmak içindir."], "A", "zor", "Tip3f", "uzun şıklı + yorum", "metin", None, "c",
           "Önemli olaylar törenlerle anılarak gelecek kuşaklara aktarılır.", "Malazgirt, Anadolu'nun kapılarını Türklere açtığı için Türkleşmenin başlangıcı sayılır; bu yüzden her yıl anılır. Cevap A.",
           {"B": "Zafer bütün ülke için önemlidir.", "C": "Malazgirt 1071'de, yaklaşık bin yıl önce yaşanmıştır.", "D": "Malazgirt'ten sonra Türkler Anadolu'ya yerleşmiştir."}))

S.append(Q("Türkistan ve İran'dan gelerek Anadolu'nun çeşitli yerlerine yerleşen, kurdukları zaviyelerle İslamiyet'in ve Türk kültürünün yayılmasına katkı sağlayan dervişlere ne ad verilir?",
           ["Horasan erenleri", "Uç beyleri", "Atabeyler", "Kadılar"], "A", "orta", "Tip4a", "bağlam + kavram", "metin", None, "c",
           "Horasan erenleri Anadolu'nun İslamlaşmasında etkili olmuştur.", "Horasan'dan gelip Anadolu'da İslamiyet'i yayan dervişlere Horasan erenleri denir. Cevap A.",
           {"B": "Uç beyleri sınır bölgelerindeki beylerdir.", "C": "Atabeyler şehzadeleri yetiştiren görevlilerdir.", "D": "Kadılar yargılama yapan görevlilerdir."}))

G[f"{T}_13"] = sutun_grafik("Tarih kulübü afiş yarışması", ["Malazgirt", "Miryokefalon", "Kösedağ", "Haçlı Seferleri"], [11, 7, 4, 8], eksen="Afiş sayısı", ymax=12, adim=2, deger_yaz=True)
S.append(Q("Grafikte bir okulun tarih kulübü afiş yarışmasına konularına göre gönderilen afiş sayıları gösterilmiştir.\n\nYarışmaya gönderilen afişlerin toplam sayısı kaçtır?",
           ["30", "26", "18", "34"], "A", "kolay", "Tip5a", "grafikli + işlem", "grafik", f"gorseller/{T}_13.svg", "a",
           "Toplam, bütün değerlerin toplanmasıyla bulunur.", "11 + 7 + 4 + 8 = 30. Cevap A.",
           {"B": "Kösedağ afişleri toplama katılmamıştır.", "C": "Yalnızca Malazgirt ve Miryokefalon toplanmıştır.", "D": "Toplama işleminde hata yapılmıştır."}, cizim=cz("sütun grafik", "Afiş yarışması", "kod (svg)")))

G[f"{T}_14"] = akis([("1", "Antalya'nın alınması (1207)"), ("2", "Akdeniz'e çıkış"), ("3", "?"), ("4", "Ülke ekonomisinin güçlenmesi")], yon='yatay')
S.append(Q("Görseldeki akışta Antalya'nın alınmasının Türkiye Selçuklularına etkisi gösterilmiştir. Üçüncü kutu boş bırakılmıştır.\n\nBoş kutuya aşağıdakilerden hangisi yazılmalıdır?",
           ["Deniz ticaretinin gelişmesi", "Başkentin İznik'e taşınması", "Haçlı Seferleri'nin başlaması", "Moğolların Anadolu'ya girmesi"], "A", "orta", "Tip3i", "görselli + sıralama", "şema", f"gorseller/{T}_14.svg", "a",
           "Liman şehirleri deniz ticaretini geliştirir.", "Antalya'nın alınmasıyla Akdeniz'e çıkılmış, deniz ticareti gelişmiş ve ekonomi güçlenmiştir. Cevap A.",
           {"B": "İznik ilk başkenttir; Antalya'nın alınmasından önce kaybedilmiştir.", "C": "Haçlı Seferleri 1096'da başlamıştır.", "D": "Moğol saldırıları ekonomiyi güçlendirmemiştir."}, cizim=cz("akış", "Antalya", "kod (svg)")))

anahtar_s(S, 3406, {6: "D"})
yaz_set(KAZ, T, BAS + "Test 06", OC, S, G)
