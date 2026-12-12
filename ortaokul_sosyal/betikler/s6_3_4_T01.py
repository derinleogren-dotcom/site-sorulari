from s6_3_4_ortak import *
G = {}; S = []; T = "T01"

G[f"{T}_01"] = etiketle(vv("V01", isaret={3: "4", 4: "5"}, bant={0: ""}), [(1344, 478, 60, 50, "1"), (446, 581, 60, 50, "2"), (1064, 383, 60, 50, "3")])
S.append(Q("Haritada XI-XIII. yüzyıllarda Anadolu'da önemli olayların yaşandığı bazı yerler numaralarla gösterilmiştir. Çapraz kılıçlı işaretler savaş yerlerini göstermektedir.\n\n1071'de Büyük Selçuklu Sultanı Alparslan'ın Bizans ordusunu yendiği ve Anadolu'nun kapılarının Türklere açıldığı savaş, hangi numaralı yerde yapılmıştır?",
           ["1", "2", "3", "4"], "A", "orta", "Tip2b", "görselli + harita", "harita", f"gorseller/{T}_01.svg", "a",
           "Malazgirt, Anadolu'nun doğusunda, Van Gölü'nün kuzeyindedir.", "Malazgirt Savaşı Doğu Anadolu'da yapılmıştır; haritada en doğudaki 1 numaralı kılıç işaretiyle gösterilmiştir. Cevap A.",
           {"B": "2 numara batıdaki Miryokefalon'dur.", "C": "3 numara Sivas yakınlarındaki Kösedağ'dır.", "D": "4 numara İznik'tir; savaş yeri değildir."}, cizim=cz("harita", "Olay yerleri (V01)")))

G[f"{T}_02"] = vv("V02", bant={0: "Saltuklular", 1: "Mengücekliler", 2: "Danişmentliler", 3: "Artuklular", 4: "Çaka Beyliği"})
S.append(Q("Haritada Malazgirt Savaşı'ndan sonra Anadolu'da kurulan ilk Türk beyliklerinin yaklaşık yerleri renklerle gösterilmiştir.\n\nHaritaya göre aşağıdakilerden hangisi söylenebilir?",
           ["İlk Türk beyliklerinin çoğu Anadolu'nun doğusunda ve ortasında kurulmuştur.", "İlk Türk beyliklerinin hepsi deniz kıyısında kurulmuştur.", "Danişmentliler Ege kıyısında kurulmuştur.", "Saltuklular Güneydoğu Anadolu'da kurulmuştur."], "A", "orta", "Tip2d", "görselli + çıkarım", "harita", f"gorseller/{T}_02.svg", "a",
           "Haritadaki renkli bölgeler beyliklerin yerlerini gösterir.", "Beş beylikten dördü (Saltuklu, Mengücekli, Danişmentli, Artuklu) Doğu, Güneydoğu ve Orta Anadolu'dadır. Cevap A.",
           {"B": "Yalnızca Çaka Beyliği kıyıdadır.", "C": "Danişmentliler Orta Anadolu'da (sarı) kurulmuştur.", "D": "Saltuklular Erzurum çevresinde (mavi) kurulmuştur."}, cizim=cz("harita", "İlk beylikler (V02)")))

G[f"{T}_03"] = v03(["1071", "1075", "1176", "1243"], ["Malazgirt Savaşı", "Türkiye Selçuklu Devleti kuruldu", "Miryokefalon Savaşı", "?"])
S.append(Q("Zaman şeridinde XI-XIII. yüzyıllarda Anadolu'da yaşanan bazı önemli olaylar verilmiştir. Son olayın adı soru işaretiyle gösterilmiştir. Bu olaydan sonra Türkiye Selçukluları Moğol egemenliğine girmiştir.\n\nSoru işaretli yere aşağıdakilerden hangisi yazılmalıdır?",
           ["Kösedağ Savaşı", "Dandanakan Savaşı", "Pasinler Savaşı", "Talas Savaşı"], "A", "orta", "Tip5c", "görselli + kronoloji", "şema", f"gorseller/{T}_03.svg", "a",
           "Kösedağ Savaşı 1243'te Türkiye Selçukluları ile Moğollar arasında yapılmıştır.", "1243'te yapılan ve Türkiye Selçuklularını Moğol egemenliğine sokan savaş Kösedağ Savaşı'dır. Cevap A.",
           {"B": "Dandanakan Savaşı 1040'ta Horasan'da yapılmıştır.", "C": "Pasinler Savaşı 1048'de yapılmıştır.", "D": "Talas Savaşı 751'de yapılmıştır."}, cizim=cz("zaman şeridi", "Olaylar (V03)")))

G[f"{T}_04"] = v05_bos("?", fs=80)
S.append(Q("Şemanın ortasında Malazgirt Savaşı'nı temsil eden çapraz kılıçlar, çevresinde bu savaşın bazı sonuçlarını temsil eden simgeler vardır: çadır Türkmenlerin Anadolu'ya göçünü, cami Anadolu'nun İslamlaşmasını, kervansaray ticaretin gelişmesini göstermektedir. Bir kutu boş bırakılmıştır.\n\nBoş kutuya Malazgirt Savaşı'nın sonuçlarından hangisi yazılabilir?",
           ["Anadolu'da ilk Türk beyliklerinin kurulması", "Haçlı Seferleri'nin sona ermesi", "Moğolların Anadolu'ya girmesi", "Bizans'ın Anadolu'yu tamamen geri alması"], "A", "orta", "Tip3e", "görselli + tamamlama", "şema", f"gorseller/{T}_04.svg", "c",
           "Malazgirt zaferinden sonra Anadolu'da Türk beylikleri kurulmuştur.", "Malazgirt'ten sonra Anadolu'ya gelen Türkler Saltuklu, Mengücekli, Danişmentli, Artuklu gibi beylikler kurmuştur. Cevap A.",
           {"B": "Haçlı Seferleri Malazgirt'ten sonra başlamıştır.", "C": "Moğollar XIII. yüzyılda Anadolu'ya girmiştir; Malazgirt'in sonucu değildir.", "D": "Bizans Anadolu'yu geri alamamıştır."}, cizim=cz("neden-sonuç", "Malazgirt'in sonuçları (V05)")))

G[f"{T}_05"] = tablo_svg(["", "Savaş", "Taraflar", "Sonuç"], [["1", "Pasinler (1048)", "Selçuklular – Bizans", "İlk büyük zafer"], ["2", "Malazgirt (1071)", "Büyük Selçuklu – Bizans", "Anadolu'nun kapıları açıldı"], ["3", "Dandanakan (1040)", "Selçuklular – Haçlılar", "Büyük Selçuklu kuruldu"], ["4", "Yassıçemen (1230)", "Türkiye Selçuklu – Harezmşahlar", "Selçuklular kazandı"]], genis=[50, 230, 330, 320], ust="Ece'nin tablosu")
S.append(Q("Ece, Anadolu'da yapılan bazı savaşlarla ilgili bir tablo hazırlamıştır. Tablonun bir satırında hata vardır.\n\nEce hangi numaralı satırda hata yapmıştır?",
           ["3", "1", "2", "4"], "A", "orta", "Tip5b", "tablolu + hata bulma", "tablo", f"gorseller/{T}_05.svg", "b",
           "Dandanakan Savaşı Selçuklular ile Gazneliler arasında yapılmıştır.", "Dandanakan Savaşı'nda Selçukluların karşısında Haçlılar değil Gazneliler vardı; Haçlı Seferleri 1096'da başlamıştır. 3. satır hatalıdır. Cevap A.",
           {"B": "Pasinler'de Selçuklular Bizans'ı yenmiştir.", "C": "Malazgirt'te Büyük Selçuklular Bizans'ı yenmiştir.", "D": "Yassıçemen'de Türkiye Selçukluları Harezmşahları yenmiştir."}, cizim=cz("tablo", "Ece'nin tablosu", "kod (svg)")))

G[f"{T}_06"] = kartlar([("Türkiye Selçuklu Devleti", "Kutalmışoğlu Süleyman Şah, 1075'te Türkiye Selçuklu Devleti'ni kurdu. Başkent olarak, Bizans'ın merkezi İstanbul'a çok yakın olan İznik'i seçti.", {})], sutun=1, baslik="Bilgi kartı")
S.append(Q("Kartta Türkiye Selçuklu Devleti'nin kuruluşuyla ilgili bilgi verilmiştir.\n\nBu bilgilere göre aşağıdakilerden hangisine ulaşılabilir?",
           ["Türkler Malazgirt'ten sonraki birkaç yıl içinde Batı Anadolu'ya kadar ilerlemiştir.", "Türkiye Selçuklu Devleti Doğu Anadolu'da kurulmuştur.", "Bizans, Türkiye Selçuklu Devleti'nin kurulmasına yardım etmiştir.", "Türkiye Selçuklu Devleti'nin başkenti hiç değişmemiştir."], "A", "orta", "Tip3b", "görselli + çıkarım", "kart", f"gorseller/{T}_06.svg", "c",
           "Başkentin yeri, Türklerin ne kadar ilerlediğini gösterir.", "Malazgirt'ten (1071) yalnızca dört yıl sonra İstanbul'a yakın İznik'in başkent olması, Türklerin kısa sürede Batı Anadolu'ya ulaştığını gösterir. Cevap A.",
           {"B": "İznik Batı Anadolu'dadır.", "C": "Kartta böyle bir bilgi yoktur.", "D": "Kartta başkentin daha sonra değişip değişmediği anlatılmamıştır."}, cizim=cz("bilgi kartı", "Kuruluş", "kod (svg)")))

S.append(Q("Miryokefalon Savaşı ile ilgili şu ifadeler verilmiştir:\n\nI. Türkiye Selçuklu Sultanı II. Kılıç Arslan ile Bizans arasında yapılmıştır.\nII. Bu savaştan sonra Bizans, Türkleri Anadolu'dan çıkarma umudunu kaybetmiştir.\nIII. Bu savaştan sonra Türkler Anadolu'dan çekilmiştir.\n\nBu ifadelerden hangileri doğrudur?",
           ["Yalnız I", "I ve II", "I ve III", "II ve III"], "B", "orta", "Tip1", "öncüllü + bilgi", "metin", None, "a",
           "Miryokefalon Savaşı (1176) Anadolu'nun Türk yurdu olduğunu kesinleştirmiştir.", "Savaş II. Kılıç Arslan ile Bizans arasında yapılmış (I) ve Bizans Anadolu'yu geri alma umudunu kaybetmiştir (II). Türkler Anadolu'dan çekilmemiş, tersine yerleşmeyi sürdürmüştür (III yanlış). Cevap B.",
           {"A": "II de doğrudur.", "C": "III yanlıştır.", "D": "III yanlış, I doğrudur."}))

S.append(Q("Malazgirt Savaşı'ndan sonra Anadolu'da ilk Türk beylikleri kurulmuştur.\n\nİlk Türk beylikleri ile ilgili aşağıdakilerden hangisi söylenemez?",
           ["Hepsi Konya'yı merkez yapmıştır.", "Danişmentliler Haçlılara karşı mücadele etmiştir.", "Çaka Beyliği İzmir çevresinde kurulmuştur.", "Artuklular Güneydoğu Anadolu'da kurulmuştur."], "A", "orta", "Tip3a", "olumsuz + bilgi", "metin", None, "a",
           "İlk beylikler Anadolu'nun farklı bölgelerinde kurulmuştur.", "Beyliklerin merkezleri farklıdır: Saltuklular Erzurum, Mengücekliler Erzincan, Danişmentliler Sivas, Artuklular Diyarbakır-Mardin, Çaka Beyliği İzmir. Cevap A.",
           {"B": "Danişmentliler Haçlılara karşı Türkiye Selçuklularıyla birlikte savaşmıştır.", "C": "Çaka Bey İzmir'de beylik kurmuş ve donanma oluşturmuştur.", "D": "Artuklular Diyarbakır, Mardin ve Hasankeyf çevresinde kurulmuştur."}, kok_tipi="olumsuz"))

G[f"{T}_09"] = balonlar([("Kerem", "Malazgirt Savaşı'ndan hemen sonra Anadolu'nun tamamı Türklerin eline geçti.", dict(kiz=False, giysi=PAL[0], sac=1))])
S.append(Q("Görselde Kerem'in söyledikleri verilmiştir. Kerem'in bilgisi yanlıştır.\n\nKerem'in bilgisini düzeltmek için aşağıdakilerden hangisi söylenmelidir?",
           ["Malazgirt'ten sonra Türkler Anadolu'ya yayılmaya başlamış; Türkleşme, beyliklerin kurulması ve yeni savaşlarla uzun bir süreçte gerçekleşmiştir.", "Malazgirt Savaşı'nı Bizans kazanmıştır.", "Türkler Anadolu'ya hiç gelmemiştir.", "Anadolu, Malazgirt'ten önce Türklerin eline geçmişti."], "A", "orta", "Tip3d", "görselli + düzeltme", "konuşma", f"gorseller/{T}_09.svg", "c",
           "Anadolu'nun Türkleşmesi bir süreçtir.", "Malazgirt Anadolu'nun kapılarını açmıştır. Anadolu'nun Türk yurdu olması beyliklerin kurulması, Miryokefalon gibi savaşlar ve göçlerle zaman içinde gerçekleşmiştir. Cevap A.",
           {"B": "Malazgirt'i Selçuklular kazanmıştır.", "C": "Türkler Malazgirt'ten sonra Anadolu'ya yoğun biçimde gelmiştir.", "D": "Anadolu Malazgirt'ten önce Bizans egemenliğindeydi."}, cizim=cz("konuşma balonu", "Kerem'in yanılgısı", "kod (svg)")))

S.append(Q("1176'da yapılan Miryokefalon Savaşı'nı Türkiye Selçukluları kazanmıştır. Bizans bu savaşla Türkleri Anadolu'dan çıkarmayı amaçlıyordu.\n\nMiryokefalon Savaşı'nı Bizans kazansaydı aşağıdakilerden hangisi beklenirdi?",
           ["Bizans Anadolu'yu geri alma çabasını sürdürür, Anadolu'nun Türkleşmesi yavaşlardı.", "Malazgirt Savaşı hiç yapılmazdı.", "Türkler Orta Asya'ya geri dönerdi.", "Haçlı Seferleri hiç düzenlenmezdi."], "A", "orta", "Tip3c", "bağlam + varsayım", "metin", None, "c",
           "Savaşların sonuçları Türkleşmenin hızını etkilemiştir.", "Bizans'ın amacı Türkleri Anadolu'dan çıkarmaktı. Bizans kazansaydı bu çabalar sürer, Türkleşme yavaşlardı. Cevap A.",
           {"B": "Malazgirt 1071'de, Miryokefalon'dan önce yapılmıştır.", "C": "Bu aşırı bir genellemedir.", "D": "Haçlı Seferleri 1096'da, Miryokefalon'dan önce başlamıştır."}))

S.append(Q("Türkler Anadolu'da fethettikleri şehirlerde cami, medrese ve kervansaray gibi yapılar yaptırmıştır.\n\nBu yapıların Anadolu'nun Türkleşmesi ve İslamlaşmasına etkisiyle ilgili en uygun yorum aşağıdakilerden hangisidir?",
           ["Bu yapılar Türklerin Anadolu'ya kalıcı olarak yerleşmesini sağlamış, Türk-İslam kültürünün Anadolu'da kök salmasına katkıda bulunmuştur.", "Bu yapılar yalnızca ticaretin gelişmesine katkı sağlamış, halkın dinî ve kültürel hayatını ise hiçbir şekilde etkilememiştir.", "Bu yapılar yalnızca savaş zamanlarında askerlerin barınması için yapılmış, savaşlar bittikten sonra tamamen boş bırakılmıştır.", "Bu yapılar Bizans tarafından yapılmış, Türkler Anadolu'ya geldikten sonra bunları yalnızca adlarını değiştirerek kullanmıştır."], "A", "zor", "Tip3f", "uzun şıklı + yorum", "metin", None, "c",
           "Kalıcı yapılar yerleşmeyi ve kültürün yayılmasını sağlar.", "Cami ve medreseler İslamlaşmayı, kervansaraylar ticareti ve yerleşmeyi güçlendirmiş; böylece Türk-İslam kültürü Anadolu'da kök salmıştır. Cevap A.",
           {"B": "Kervansaraylar ticareti geliştirmiştir ama cami ve medreseler dinî ve kültürel hayatı da etkilemiştir.", "C": "Bu yapılar savaş için değil, toplumun ihtiyaçları için yapılmıştır.", "D": "Bu yapıları Türkler yaptırmıştır."}))

S.append(Q("XI. yüzyılın sonlarından itibaren Avrupalıların Kudüs'ü almak amacıyla düzenlediği seferlere ne ad verilir?",
           ["Haçlı Seferleri", "Kavimler Göçü", "Coğrafi Keşifler", "Moğol İstilası"], "A", "kolay", "Tip4a", "bağlam + kavram", "metin", None, "a",
           "Haçlı Seferleri Anadolu'yu da etkilemiştir.", "Avrupalıların Kudüs'ü almak için düzenlediği seferlere Haçlı Seferleri denir; ilki 1096'da başlamıştır. Cevap A.",
           {"B": "Kavimler Göçü IV. yüzyılda yaşanmıştır.", "C": "Coğrafi Keşifler XV. yüzyılda başlamıştır.", "D": "Moğol İstilası doğudan gelen bir saldırıdır."}))

G[f"{T}_13"] = sutun_grafik("Proje ödevi için seçilen savaşlar", ["Malazgirt", "Miryokefalon", "Kösedağ", "Yassıçemen"], [12, 8, 5, 3], eksen="Öğrenci sayısı", ymax=14, adim=2, deger_yaz=True)
S.append(Q("Grafikte bir sınıftaki öğrencilerin proje ödevi için seçtiği savaşlar gösterilmiştir.\n\nMalazgirt Savaşı'nı seçen öğrenci sayısı, Yassıçemen Savaşı'nı seçenlerin kaç katıdır?",
           ["4", "3", "9", "15"], "A", "kolay", "Tip5a", "grafikli + işlem", "grafik", f"gorseller/{T}_13.svg", "a",
           "İki değer bölme işlemiyle karşılaştırılır.", "Malazgirt 12, Yassıçemen 3 öğrenci. 12 ÷ 3 = 4. Cevap A.",
           {"B": "Yassıçemen'i seçenlerin sayısıdır.", "C": "İki değerin farkıdır.", "D": "İki değerin toplamıdır."}, cizim=cz("sütun grafik", "Proje seçimi", "kod (svg)")))

G[f"{T}_14"] = akis([("1", "I. Haçlı Seferi"), ("2", "İznik'in kaybedilmesi (1097)"), ("3", "?"), ("4", "Selçukluların Orta Anadolu'da güçlenmesi")], yon='yatay')
S.append(Q("Görseldeki akışta Haçlı Seferleri'nin Türkiye Selçuklu Devleti'ne etkisi gösterilmiştir. Üçüncü kutu boş bırakılmıştır.\n\nBoş kutuya aşağıdakilerden hangisi yazılmalıdır?",
           ["Başkentin Konya'ya taşınması", "Malazgirt Savaşı'nın yapılması", "Kösedağ Savaşı'nın yapılması", "Moğol egemenliğinin başlaması"], "A", "orta", "Tip3i", "görselli + sıralama", "şema", f"gorseller/{T}_14.svg", "a",
           "İznik'in kaybedilmesi üzerine başkent Konya'ya taşınmıştır.", "Haçlılar 1097'de İznik'i alınca Türkiye Selçukluları başkenti Konya'ya taşımış ve Orta Anadolu'da güçlenmiştir. Cevap A.",
           {"B": "Malazgirt 1071'de, Haçlı Seferleri'nden önce yapılmıştır.", "C": "Kösedağ 1243'te yapılmış ve Selçukluları zayıflatmıştır.", "D": "Moğol egemenliği Selçukluları zayıflatmıştır; güçlenmeye yol açmamıştır."}, cizim=cz("akış", "Haçlı Seferleri'nin etkisi", "kod (svg)")))

anahtar_s(S, 3401, {6: "B"})
yaz_set(KAZ, T, BAS + "Test 01", OC, S, G)
