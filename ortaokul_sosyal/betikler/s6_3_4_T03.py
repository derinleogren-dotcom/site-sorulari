from s6_3_4_ortak import *
G = {}; S = []; T = "T03"

G[f"{T}_01"] = vv("V09", isaret={0: "1"}, bant={0: "Türkmen göçleri"})
S.append(Q("Haritada XI. yüzyılda Türkmenlerin Anadolu'ya göç yolları oklarla gösterilmiştir. Okların başladığı yer 1 numarayla, Malazgirt kırmızı noktayla işaretlenmiştir.\n\nTürkmenlerin Anadolu'ya göç etmeden önce yaşadığı, 1 numarayla gösterilen bölge aşağıdakilerden hangisidir?",
           ["Horasan", "Balkanlar", "Mısır", "Kırım"], "A", "orta", "Tip2a", "görselli + harita", "harita", f"gorseller/{T}_01.svg", "a",
           "Türkmenler Horasan ve İran üzerinden Anadolu'ya gelmiştir.", "Oklar Hazar Denizi'nin doğusundaki Horasan bölgesinden başlayıp batıya, Anadolu'ya uzanır. Cevap A.",
           {"B": "Balkanlar Anadolu'nun batısındadır.", "C": "Mısır Anadolu'nun güneyindedir.", "D": "Kırım Karadeniz'in kuzeyindedir."}, cizim=cz("harita", "Türkmen göçü (V09)")))

G[f"{T}_02"] = etiketle(vv("V11", bant={0: "XIII. yüzyılda Moğol saldırıları"}), [(510, 405, 170, 50, "Kösedağ")])
S.append(Q("Haritada XIII. yüzyılda Moğolların doğudan Anadolu'ya ilerleyişi oklarla, 1243'te yapılan Kösedağ Savaşı'nın yeri çapraz kılıçla gösterilmiştir. Moğollar ilerlerken önlerindeki pek çok Türkmen topluluğu batıya doğru yer değiştirmiştir.\n\nMoğol saldırılarının Anadolu'nun Türkleşmesine etkisiyle ilgili aşağıdakilerden hangisi söylenebilir?",
           ["Moğollardan kaçan Türkmenlerin Anadolu'ya gelmesi, Anadolu'daki Türk nüfusunu artırmıştır.", "Moğol saldırıları Anadolu'daki Türk nüfusunu tamamen ortadan kaldırmıştır.", "Moğol saldırıları Haçlıların Anadolu'ya yerleşmesini sağlamıştır.", "Moğol saldırıları Bizans'ın Orta Anadolu'yu geri almasını sağlamıştır."], "A", "orta", "Tip3b", "görselli + yorum", "harita", f"gorseller/{T}_02.svg", "c",
           "Doğudan gelen baskılar Türkmenleri Anadolu'ya yöneltmiştir.", "Metne göre Türkmen toplulukları Moğollardan kaçarak batıya, Anadolu'ya gelmiştir. Bu da Anadolu'daki Türk nüfusunu artırmıştır. Cevap A.",
           {"B": "Türk nüfusu Anadolu'da artarak sürmüştür.", "C": "Haçlılar Anadolu'ya yerleşmemiştir.", "D": "Bizans Orta Anadolu'yu geri alamamıştır."}, cizim=cz("harita", "Moğol saldırıları (V11)")))

G[f"{T}_03"] = vv("V07")
S.append(Q("Görselde bir kalenin önünde kurulmuş ordugâh, çadırlar ve sancaklar gösterilmiştir.\n\nGörseldeki durumu tanımlamak için aşağıdaki kavramlardan hangisi en uygundur?",
           ["Askerî mücadele", "Siyasi antlaşma", "Ticari faaliyet", "Kültürel etkinlik"], "A", "kolay", "Tip4d", "görselli + kavram", "resim", f"gorseller/{T}_03.svg", "b",
           "Ordugâh ve kale önündeki sancaklar kuşatma ve savaşı gösterir.", "Kale önüne kurulan ordugâh, bir şehri ya da kaleyi ele geçirmek için yapılan askerî bir harekâtı gösterir. Cevap A.",
           {"B": "Antlaşma görüşme ve belgeyle yapılır.", "C": "Ticaret kervan ve pazarla ilgilidir.", "D": "Görselde kültürel bir etkinlik yoktur."}, cizim=cz("sahne", "Ordugâh (V07)")))

G[f"{T}_04"] = v12(["Olay", "Tarih", "Sonuç"], {(0, 0): "Malazgirt Savaşı", (0, 1): "1071", (0, 2): "Türkmen göçleri hızlandı", (1, 0): "Türkiye Selçuklu Devleti'nin kurulması", (1, 1): "1075", (1, 2): "?", (2, 0): "Miryokefalon Savaşı", (2, 1): "1176", (2, 2): "Bizans'ın umudu kalmadı", (3, 0): "Kösedağ Savaşı", (3, 1): "1243", (3, 2): "Moğol egemenliği başladı"}, fs=40)
S.append(Q("Tabloda XI-XIII. yüzyıllarda Anadolu'da yaşanan bazı olaylar ve sonuçları verilmiştir. Bir sonuç soru işaretiyle gösterilmiştir.\n\nSoru işaretli yere aşağıdakilerden hangisi yazılmalıdır?",
           ["Anadolu'da kurulan Türk devleti İznik'i başkent yaptı", "Haçlı Seferleri sona erdi", "Bizans Anadolu'yu geri aldı", "Moğollar Anadolu'dan çekildi"], "A", "orta", "Tip5d", "tablolu + tamamlama", "tablo", f"gorseller/{T}_04.svg", "a",
           "Türkiye Selçuklu Devleti 1075'te İznik merkezli kurulmuştur.", "Süleyman Şah 1075'te Türkiye Selçuklu Devleti'ni kurmuş ve İznik'i başkent yapmıştır. Cevap A.",
           {"B": "Haçlı Seferleri 1096'da başlamıştır.", "C": "Bizans Anadolu'yu geri alamamıştır.", "D": "Moğollar XIII. yüzyılda gelmiştir."}, cizim=cz("tablo", "Olaylar (V12)")))

G[f"{T}_05"] = karsilastir(("Siyasi faaliyetler", ["Elçi göndermek", "Antlaşma yapmak", "Başkent belirlemek"]), ("Askerî mücadeleler", ["Kale kuşatmak", "Sefer düzenlemek", "?"]))
S.append(Q("Görselde XI-XIII. yüzyıllarda Türk devletlerinin bazı faaliyetleri iki grupta sınıflandırılmıştır. Bir yer soru işaretiyle boş bırakılmıştır.\n\nSoru işaretli yere aşağıdakilerden hangisi yazılmalıdır?",
           ["Miryokefalon Savaşı'nı yapmak", "Bizans'la antlaşma imzalamak", "Komşu devletten elçi kabul etmek", "Halkın vergisini hafifletmek"], "A", "orta", "Tip3e", "görselli + tamamlama", "kart", f"gorseller/{T}_05.svg", "b",
           "Savaşlar askerî mücadeledir.", "Miryokefalon bir savaştır; askerî mücadeleler grubuna girer. Cevap A.",
           {"B": "Antlaşma siyasi faaliyettir.", "C": "Elçi kabul etmek siyasi faaliyettir.", "D": "Vergiyle ilgili düzenleme yönetim ve ekonomiyle ilgilidir."}, cizim=cz("karşılaştırma", "Sınıflama", "kod (svg)")))

G[f"{T}_06"] = kartlar([("Çaka Bey", "Çaka Bey, XI. yüzyılın sonunda İzmir'de bir beylik kurdu. Gemiler yaptırarak donanma oluşturdu ve Ege'deki bazı adaları aldı.", {})], sutun=1, baslik="Bilgi kartı")
S.append(Q("Kartta İzmir'de kurulan bir Türk beyliği ile ilgili bilgi verilmiştir.\n\nBu bilgilerden aşağıdaki sonuçlardan hangisine ulaşılabilir?",
           ["Türkler Anadolu'da denizcilik faaliyetlerine de girişmiştir.", "Türkler Anadolu'da yalnızca karada mücadele etmiştir.", "Çaka Beyliği Doğu Anadolu'da kurulmuştur.", "Çaka Bey Haçlı ordularıyla birlikte hareket etmiştir."], "A", "orta", "Tip3g", "görselli + kaynak", "kart", f"gorseller/{T}_06.svg", "a",
           "Çaka Bey ilk Türk donanmasını kurmuştur.", "Donanma kurulması ve adaların alınması, Türklerin denizde de faaliyet gösterdiğini gösterir. Cevap A.",
           {"B": "Çaka Bey denizde de mücadele etmiştir.", "C": "İzmir Batı Anadolu'dadır.", "D": "Kartta böyle bir bilgi yoktur."}, cizim=cz("bilgi kartı", "Çaka Bey", "kod (svg)")))

S.append(Q("Haçlı Seferleri ile ilgili şu ifadeler verilmiştir:\n\nI. I. Haçlı Seferi sonrasında Türkiye Selçukluları başkentlerini Konya'ya taşımıştır.\nII. Haçlılar Anadolu'dan geçerken Türklerle savaşmıştır.\nIII. Haçlılar Anadolu'yu tamamen ele geçirmiştir.\n\nBu ifadelerden hangileri doğrudur?",
           ["I ve II", "I ve III", "II ve III", "I, II ve III"], "A", "orta", "Tip1", "öncüllü + bilgi", "metin", None, "a",
           "Haçlı Seferleri Anadolu'daki Türk devletlerini etkilemiştir.", "Başkent İznik'in kaybedilmesiyle Konya'ya taşınmış (I), Haçlılar Anadolu'dan geçerken Türklerle savaşmıştır (II). Haçlılar Anadolu'yu ele geçirememiştir (III yanlış). Cevap A.",
           {"B": "III yanlıştır.", "C": "III yanlıştır.", "D": "III yanlıştır."}))

S.append(Q("I. Alaaddin Keykubat, Türkiye Selçuklu Devleti'nin en güçlü dönemini yaşatan hükümdarlardandır.\n\nAşağıdakilerden hangisi I. Alaaddin Keykubat ile ilgili söylenemez?",
           ["Malazgirt Savaşı'nı kazanmıştır.", "Alanya'yı almıştır.", "Ticaret yolları üzerinde kervansaraylar yaptırmıştır.", "Yassıçemen Savaşı'nda Harezmşahları yenmiştir."], "A", "orta", "Tip3a", "olumsuz + bilgi", "metin", None, "a",
           "Alaaddin Keykubat XIII. yüzyılda hüküm sürmüştür.", "Malazgirt Savaşı'nı 1071'de Büyük Selçuklu Sultanı Alparslan kazanmıştır. Cevap A.",
           {"B": "Alanya 1221'de Alaaddin Keykubat döneminde alınmıştır.", "C": "Alaaddin Keykubat pek çok kervansaray yaptırmıştır (ör. Sultanhanı).", "D": "Yassıçemen Savaşı 1230'da kazanılmıştır."}, kok_tipi="olumsuz"))

G[f"{T}_09"] = balonlar([("Melis", "Danişmentliler, Haçlılarla birlikte Türkiye Selçuklularına karşı savaştı.", dict(kiz=True, giysi=PAL[5], sac=0))])
S.append(Q("Görselde Melis'in söyledikleri verilmiştir. Melis'in bilgisi yanlıştır.\n\nMelis'in bilgisini düzeltmek için aşağıdakilerden hangisi söylenmelidir?",
           ["Danişmentliler, Türkiye Selçuklularıyla birlikte Haçlılara karşı savaşmıştır.", "Danişmentliler Haçlı Seferleri'ni başlatmıştır.", "Danişmentliler Anadolu'ya hiç gelmemiştir.", "Danişmentliler Moğollarla birlikte Haçlılara karşı savaşmıştır."], "A", "orta", "Tip3d", "görselli + düzeltme", "konuşma", f"gorseller/{T}_09.svg", "b",
           "Anadolu'daki Türk devletleri Haçlılara karşı iş birliği yapmıştır.", "Danişmentliler ile Türkiye Selçukluları ortak düşman Haçlılara karşı birlikte savaşmıştır. Cevap A.",
           {"B": "Haçlı Seferleri'ni Avrupalılar başlatmıştır.", "C": "Danişmentliler Orta Anadolu'da beylik kurmuştur.", "D": "Moğollar XIII. yüzyılda gelmiştir; Haçlılara karşı iş birliği Selçuklularladır."}, cizim=cz("konuşma balonu", "Melis'in yanılgısı", "kod (svg)")))

S.append(Q("Türkiye Selçukluları 1207'de Akdeniz kıyısındaki Antalya'yı almıştır. Böylece Avrupalı tüccarlarla deniz yoluyla ticaret yapma imkânı doğmuştur.\n\nTürkiye Selçukluları Antalya'yı almasaydı aşağıdakilerden hangisi beklenirdi?",
           ["Akdeniz üzerinden yapılan ticaretten yararlanmaları zorlaşırdı.", "Türkiye Selçuklu Devleti hiç kurulmazdı.", "Malazgirt Savaşı yapılmazdı.", "Türkler Anadolu'dan çekilirdi."], "A", "orta", "Tip3c", "bağlam + varsayım", "metin", None, "c",
           "Liman şehirleri deniz ticaretinin kapısıdır.", "Metne göre Antalya'nın alınması deniz ticaretine imkân vermiştir. Alınmasaydı Akdeniz ticaretinden yararlanmak zorlaşırdı. Cevap A.",
           {"B": "Devlet 1075'te, Antalya'nın alınmasından önce kurulmuştur.", "C": "Malazgirt 1071'de yapılmıştır.", "D": "Bu aşırı bir genellemedir."}))

S.append(Q("Türkiye Selçuklu döneminde yapılan pek çok kervansaray, cami ve medrese bugün de Anadolu'nun farklı şehirlerinde ayakta durmaktadır.\n\nBu durumla ilgili en uygun yorum aşağıdakilerden hangisidir?",
           ["Bu eserler Anadolu'nun Türk-İslam yurdu hâline geldiğinin somut kanıtlarıdır ve ortak kültürel mirasımızın parçasıdır.", "Bu eserler yalnızca turistlerin ilgisini çekmek amacıyla son yıllarda yeniden yapılmış ve eski hâlleriyle ilgisi kalmamıştır.", "Bu eserler Bizans döneminde yapılmış olup Türkler Anadolu'ya geldikten sonra yalnızca adlarını değiştirmiştir.", "Bu eserlerin hepsi bugün de yapıldıkları dönemdeki işlevleriyle, hiçbir değişiklik olmadan kullanılmaya devam etmektedir."], "A", "zor", "Tip3f", "uzun şıklı + yorum", "metin", None, "c",
           "Tarihî eserler bir bölgenin geçmişine tanıklık eder.", "Selçuklu eserleri, Türklerin Anadolu'ya yerleşip burayı yurt edindiğini gösterir ve ortak mirasımızdır. Cevap A.",
           {"B": "Bu eserler Selçuklu döneminden kalmıştır; bazıları onarılmış olsa da özgün yapılardır.", "C": "Bu eserleri Türkler yaptırmıştır.", "D": "Bazıları hâlâ kullanılsa da kervansarayların çoğu bugün müze ya da kültür merkezi olarak kullanılmaktadır."}))

S.append(Q("Türkiye Selçuklu Devleti'nde sınırların korunması ve fetihlerin sürdürülmesi için Türkmen topluluklarının yerleştirildiği sınır bölgelerine ne ad verilir?",
           ["Uç", "İkta", "Kurultay", "Divan"], "A", "orta", "Tip4a", "bağlam + kavram", "metin", None, "a",
           "Uçlar, Türkleşmenin batıya doğru ilerlediği bölgelerdir.", "Sınır bölgelerine uç denir; uçlardaki Türkmenler fetihleri sürdürmüştür. Cevap A.",
           {"B": "İkta, geliri asker yetiştirmek için verilen topraktır.", "C": "Kurultay eski Türklerde devlet meclisidir.", "D": "Divan devlet işlerinin görüşüldüğü kuruldur."}))

G[f"{T}_13"] = sutun_grafik("Anadolu'nun Türkleşmesinde en etkili olay anketi", ["Malazgirt", "Miryokefalon", "Türkmen göçleri", "Beylikler"], [14, 7, 9, 5], eksen="Öğrenci sayısı", ymax=16, adim=2, deger_yaz=True)
S.append(Q("Grafikte bir sınıfta yapılan ankette öğrencilerin, Anadolu'nun Türkleşmesinde en etkili gördüğü olaylar gösterilmiştir.\n\nMalazgirt'i seçen öğrenci sayısı, Miryokefalon'u seçenlerden kaç fazladır?",
           ["7", "2", "21", "5"], "A", "kolay", "Tip5a", "grafikli + işlem", "grafik", f"gorseller/{T}_13.svg", "a",
           "Fark çıkarma işlemiyle bulunur.", "Malazgirt 14, Miryokefalon 7; 14 − 7 = 7. Cevap A.",
           {"B": "İki değerin oranıdır.", "C": "İki değerin toplamıdır.", "D": "Malazgirt ile Türkmen göçleri arasındaki farktır."}, cizim=cz("sütun grafik", "Anket", "kod (svg)")))

G[f"{T}_14"] = akis([("1", "Kösedağ yenilgisi (1243)"), ("2", "Moğol egemenliğinin başlaması"), ("3", "?"), ("4", "Anadolu'da yeni beyliklerin kurulması")], yon='yatay')
S.append(Q("Görseldeki akışta Kösedağ Savaşı'ndan sonra Anadolu'da yaşanan gelişmeler gösterilmiştir. Üçüncü kutu boş bırakılmıştır.\n\nBoş kutuya aşağıdakilerden hangisi yazılmalıdır?",
           ["Türkiye Selçuklu Devleti'nin zayıflaması", "Malazgirt Savaşı'nın kazanılması", "Başkentin İznik'e taşınması", "Haçlı Seferleri'nin başlaması"], "A", "orta", "Tip3i", "görselli + sıralama", "şema", f"gorseller/{T}_14.svg", "a",
           "Merkezî otorite zayıflayınca beylikler güçlenir.", "Moğol egemenliği Türkiye Selçuklu Devleti'ni zayıflatmış, bunun üzerine Anadolu'da yeni beylikler kurulmuştur. Cevap A.",
           {"B": "Malazgirt 1071'de yapılmıştır.", "C": "İznik 1075'te başkent olmuştur; Kösedağ'dan çok öncedir.", "D": "Haçlı Seferleri 1096'da başlamıştır."}, cizim=cz("akış", "Kösedağ'dan sonra", "kod (svg)")))

anahtar_s(S, 3403, {6: "A"})
yaz_set(KAZ, T, BAS + "Test 03", OC, S, G)
