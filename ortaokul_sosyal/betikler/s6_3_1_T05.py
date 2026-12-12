from s6_3_1_ortak import *
G = {}; S = []; T = "T05"

G[f"{T}_01"] = vv("V01", isaret=N(3), bant={0: ""})
S.append(Q("Haritada Türklerin anayurdu Türkistan ve göç yönleri gösterilmiştir. Kök Türklerin yazıtları bugünkü Moğolistan topraklarındaki Orhun Vadisi'ndedir.\n\nKök Türklerin diktiği yazıtları yerinde incelemek isteyen bir araştırmacı haritada hangi yere gitmelidir?",
           ["Kırmızı nokta", "1", "2", "3"], "A", "kolay", "Tip2a", "görselli + harita", "harita", f"gorseller/{T}_01.svg", "c",
           "Kök Türklerin yazıtları Orhun Vadisi'ndedir.", "Orhun Yazıtları Orhun Vadisi'ndedir; haritada kırmızı noktayla gösterilmiştir. Cevap A.",
           {"B": "1 numara Türkistan'ın batı kesimindedir.", "C": "2 numara Anadolu'dur.", "D": "3 numara Türkistan'ın güneybatısındadır."}, cizim=cz("harita", "Orhun Vadisi (V01)")))

G[f"{T}_02"] = vv("V03", bant={0: ""})
S.append(Q("Görselde, öğrencilerin hazırladığı bir canlandırmada ilk Türk devletlerinin kurultay geleneği gösterilmiştir. Kurultayda boy beyleri bir araya gelerek devlet işlerini görüşürdü.\n\nAşağıdakilerden hangisi bu geleneğe günümüzden benzer bir örnektir?",
           ["Türkiye Büyük Millet Meclisi'nde yasaların görüşülmesi", "Bir okulda yazılı sınav yapılması", "Bir müzede tarihî eserlerin sergilenmesi", "Bir matbaada gazete basılması"], "A", "orta", "Tip3h", "görselli + örnek", "resim", f"gorseller/{T}_02.svg", "d",
           "Kurultay, devlet işlerinin danışılarak görüşüldüğü meclistir.", "Mecliste temsilcilerin bir araya gelip devlet işlerini görüşmesi kurultay geleneğine benzer. Cevap A.",
           {"B": "Sınav bir ölçme etkinliğidir; devlet işleri görüşülmez.", "C": "Müze sergisi geçmişi tanıtır; karar alınan bir meclis değildir.", "D": "Gazete basılması matbaayla ilgilidir; danışma geleneğiyle ilgili değildir."}, cizim=cz("sahne", "Kurultay (V03)")))

G[f"{T}_03"] = vv("V07", bant={0: "", 1: "", 2: ""})
S.append(Q("Görselde Uygurların kullandığı tahta baskı yönteminin aşamaları gösterilmiştir.\n\nBu yöntemle ilgili aşağıdakilerden hangisi doğrudur?",
           ["Aynı metin bir kalıpla birçok kez basılabilir.", "Yazılar taşlara kazınarak bastırılır.", "Her kitabın her sayfası tek tek elle yazılır.", "Bu yöntemi ilk kez Asya Hunları kullanmıştır."], "A", "orta", "Tip3e", "görselli + bilgi", "şema", f"gorseller/{T}_03.svg", "c",
           "Tahta baskıda hazırlanan kalıpla aynı metin tekrar tekrar basılabilir.", "Tahta kalıp bir kez hazırlanır ve aynı sayfa birçok kez basılabilir. Cevap A.",
           {"B": "Yazılar tahta kalıba oyulur; taşa kazımak Kök Türklerin yazıt yöntemidir.", "C": "Kalıp sayesinde sayfalar elle yazılmaz, basılır.", "D": "Tahta baskıyı Uygurlar kullanmıştır."}, cizim=cz("akış", "Tahta baskı (V07)")))

G[f"{T}_04"] = v10_adlar(["Defne", "Emre"])
S.append(Q("Görselde Defne ve Emre kütüphanede araştırma yapmaktadır. Defne, internette gördüğü \"Orhun Yazıtları Uygurlara aittir.\" bilgisini not etmiştir. Emre ise kitapta bu yazıtların Kök Türklere ait olduğunu okumuştur.\n\nDefne'nin notunun doğruluğunu değerlendirmek için yapması gereken en uygun davranış aşağıdakilerden hangisidir?",
           ["Notunu birkaç güvenilir kaynakla karşılaştırmak", "Yalnızca Emre'nin kitabına bakıp notunu değiştirmek", "Sınıftaki arkadaşlarının çoğunluğunun ne düşündüğünü sormak", "Notunu hiç değiştirmeden ödevine yazmak"], "A", "orta", "Tip3k", "görselli + değerlendirme", "resim", f"gorseller/{T}_04.svg", "ç",
           "Bilginin doğruluğu güvenilir kaynaklarla karşılaştırılarak değerlendirilir.", "Defne notunu güvenilir kaynaklarla karşılaştırırsa bilginin yanlış olduğunu görür. Cevap A.",
           {"B": "Tek bir kaynağa bakmak yeterli değildir; birkaç güvenilir kaynak karşılaştırılmalıdır.", "C": "Çoğunluğun düşüncesi bilgiyi doğrulamaz; kaynakla karşılaştırma gerekir.", "D": "Kontrol edilmeyen bilgi yanlış olabilir."}, cizim=cz("sahne", "Kütüphane (V10)")))

G[f"{T}_05"] = vv("V11", bant={0: "Merak", 1: "Soru", 2: "Kaynak", 3: "Çıkarım"})
S.append(Q("Görseldeki akışta bir araştırmanın aşamaları gösterilmiştir.\n\nAli, ansiklopedide Uygurlarla ilgili bölümü okuyup önemli bilgileri not almaktadır. Ali'nin yaptığı iş, şemadaki aşamalardan hangisini tanımlar?",
           ["Kaynak: kaynaklardan bilgi toplama", "Merak: konuyu belirleme", "Soru: araştırma sorusu sorma", "Çıkarım: sonuç çıkarma"], "A", "kolay", "Tip4d", "görselli + kavram", "şema", f"gorseller/{T}_05.svg", "c",
           "Kaynakları okuyup not almak bilgi toplama aşamasıdır.", "Ali ansiklopediyi okuyup not almaktadır; bu, kaynaklardan bilgi toplama aşamasıdır. Cevap A.",
           {"B": "Ali konusunu belirlemiş ve okumaya başlamıştır.", "C": "Ali soru sormamakta, kaynağı okumaktadır.", "D": "Ali henüz çıkarım yapmamaktadır; bilgi toplamaktadır."}, cizim=cz("akış", "Sorgulama (V11)")))

G[f"{T}_06"] = tablo_svg(["Yıl", "Hayvan"], [["2020", "Sıçan"], ["2021", "Sığır"], ["2022", "Pars"], ["2023", "Tavşan"], ["2024", "?"]], genis=[220, 360], ust="12 hayvanlı takvim")
S.append(Q("Tabloda 12 hayvanlı Türk takvimine göre bazı yılların hangi hayvanın adıyla anıldığı verilmiştir. Takvimdeki sıra şöyledir:\n\nsıçan, sığır, pars, tavşan, ejderha, yılan, at, koyun, maymun, tavuk, köpek, domuz\n\nTabloda soru işaretiyle gösterilen 2024 yılı hangi hayvanın yılıdır?",
           ["Ejderha", "Yılan", "Tavşan", "Sıçan"], "A", "kolay", "Tip5a", "tablolu + örüntü", "tablo", f"gorseller/{T}_06.svg", "c",
           "12 hayvanlı takvimde yıllar sırayla bir hayvanın adını alır.", "2023 tavşan yılıdır; sırada tavşandan sonra ejderha gelir. 2024 ejderha yılıdır. Cevap A.",
           {"B": "Yılan ejderhadan sonra gelir; 2025'tir.", "C": "Tavşan 2023'tür.", "D": "Sıçan 12 yılda bir gelir; 2020'den sonra 2032'dir."}, cizim=cz("tablo", "Takvim yılları", "kod (svg)")))

S.append(Q("İlk Türk devletleriyle ilgili şu ifadeler verilmiştir:\n\nI. Asya Hun ordusunda onlu sistem kullanılmıştır.\nII. Kök Türkler Orhun Yazıtlarını dikmiştir.\nIII. Uygurlar tahta baskı yöntemini kullanmıştır.\n\nBu ifadelerden hangileri doğrudur?",
           ["Yalnız II", "I ve II", "II ve III", "I, II ve III"], "D", "orta", "Tip1", "öncüllü + bilgi", "metin", None, "c",
           "Her üç devletin de medeniyetimize önemli katkıları vardır.", "Üç ifade de doğrudur. Cevap D.",
           {"A": "I ve III de doğrudur.", "B": "III de doğrudur.", "C": "I de doğrudur."}))

S.append(Q("Kök Türkler, Türkistan'da kurulan ilk Türk devletlerindendir.\n\nKök Türklerle ilgili aşağıdakilerden hangisi söylenemez?",
           ["Tahta kalıplarla kitap basmışlardır.", "Orhun Yazıtlarını dikmişlerdir.", "\"Türk\" adını devlet adı olarak kullanmışlardır.", "552 yılında kurulmuşlardır."], "A", "orta", "Tip3a", "olumsuz + bilgi", "metin", None, "ç",
           "Tahta baskı Uygurlara aittir.", "Tahta kalıplarla kitap basan Uygurlardır. Cevap A.",
           {"B": "Orhun Yazıtları Kök Türklere aittir.", "C": "Kök Türkler Türk adını devlet adı olarak kullanmıştır.", "D": "Kök Türkler 552'de kurulmuştur."}, kok_tipi="olumsuz"))

G[f"{T}_09"] = balonlar([("Kerem", "Orhun Yazıtları neden kâğıda değil de büyük taşlara yazılmış olabilir?", dict(kiz=False, giysi=PAL[1], sac=0))])
S.append(Q("Görselde Kerem'in Orhun Yazıtları hakkında sorduğu soru verilmiştir.\n\nKerem'in sorusuna verilebilecek en uygun açıklama aşağıdakilerden hangisidir?",
           ["Taş uzun süre dayanıklı kalır; yazıların gelecek kuşaklara ulaşmasını sağlar.", "Kök Türkler kâğıdı Uygurlardan daha çok kullanmıştır.", "Büyük taşlar kolayca taşınabildiği için tercih edilmiştir.", "Taşa yazmak kâğıda yazmaktan çok daha hızlıdır."], "A", "orta", "Tip3j", "görselli + neden", "konuşma", f"gorseller/{T}_09.svg", "d",
           "Taşa kazınan yazılar yüzyıllarca dayanır.", "Taş, yağmur ve zamana karşı dayanıklıdır; yazıtlar bu sayede günümüze kadar ulaşmıştır. Cevap A.",
           {"B": "Kâğıdı yaygın olarak kullanan Uygurlardır.", "C": "Büyük taşlar ağırdır; kolay taşınmaz.", "D": "Taşa kazımak uzun ve zahmetli bir iştir."}, cizim=cz("konuşma balonu", "Kerem'in sorusu", "kod (svg)")))

S.append(Q("Türkler 12 hayvanlı takvimle yılları adlandırmış, böylece olayların hangi yılda olduğunu kaydedebilmiştir.\n\nBöyle bir takvim kullanılmasaydı aşağıdakilerden hangisi beklenirdi?",
           ["Olayların hangi yılda yaşandığını kaydetmenin zorlaşması", "Türklerin hayvan beslemeyi bırakması", "Orhun Yazıtlarının kâğıda yazılması", "Kurultayın her gün toplanması"], "A", "orta", "Tip3c", "bağlam + varsayım", "metin", None, "d",
           "Takvim zamanı ölçmeyi ve olayları sıralamayı sağlar.", "Takvim yılları adlandırır; olmasaydı olayların zamanını kaydetmek zorlaşırdı. Cevap A.",
           {"B": "Hayvancılık takvime bağlı değildir.", "C": "Yazı malzemesi takvime bağlı değildir.", "D": "Kurultayın toplanma sıklığı takvimin varlığıyla açıklanamaz."}))

S.append(Q("Bir öğrenci ilk Türk devletleri hakkında topladığı bilgilerden çıkarım yapmaktadır.\n\nAşağıdakilerden hangisi topladığı bilgilere dayanan doğru bir çıkarımdır?",
           ["Onlu sistem, kurultay ve yazı gibi katkılar düzenli bir devlet ve toplum yapısı kurulduğunu gösterir.", "İlk Türk devletlerinin katkıları daha çok askerlik alanındadır; yazı ve takvim gibi katkıları sonradan başka milletlerden almışlardır.", "İlk Türk devletleri göçebe yaşadığı için hiçbiri şehir kurmamış, Uygurlar da bu yaşamı aynen sürdürmüştür.", "İlk Türk devletlerinin katkıları birbirinden bağımsızdır; bir devletin katkısı sonraki devletleri hiç etkilememiştir."], "A", "zor", "Tip3f", "uzun şıklı + çıkarım", "metin", None, "d",
           "Çıkarım, toplanan bilgilerin birlikte değerlendirilmesiyle yapılır.", "Ordu düzeni, danışma meclisi ve yazı, düzenli bir devlet ve toplum yapısını gösterir. Cevap A.",
           {"B": "Kök Türk alfabesi ve 12 hayvanlı takvim Türklerin kendi katkılarıdır.", "C": "Uygurlar yerleşik hayata geçip şehirler kurmuştur.", "D": "Kurultay ve töre gibi gelenekler devletten devlete aktarılmıştır."}))

S.append(Q("Orhun Yazıtlarının yazıldığı alfabeye ne ad verilir?",
           ["Kök Türk alfabesi", "Uygur alfabesi", "Arap alfabesi", "Latin alfabesi"], "A", "kolay", "Tip4a", "bağlam + kavram", "metin", None, "c",
           "Orhun Yazıtları Kök Türk alfabesiyle yazılmıştır.", "Kök Türkler kendi alfabeleriyle yazmıştır; buna Kök Türk (Orhun) alfabesi denir. Cevap A.",
           {"B": "Uygur alfabesi Uygurların daha sonra yaygın olarak kullandığı alfabedir.", "C": "Arap alfabesi Türkler tarafından daha sonraki dönemlerde kullanılmıştır.", "D": "Latin alfabesi bugün Türkiye'de kullanılan alfabedir."}))

G[f"{T}_13"] = sutun_grafik("Sınıftaki öğrencilerin doğum yılı hayvanları", ["At", "Koyun", "Maymun", "Tavuk"], [6, 9, 4, 5], eksen="Öğrenci sayısı", ymax=10, adim=2, deger_yaz=True)
S.append(Q("Bir sınıftaki öğrenciler doğdukları yılın 12 hayvanlı takvimde hangi hayvanın yılı olduğunu araştırmış ve sonuçları grafiğe dönüştürmüştür.\n\nKoyun yılında doğan öğrencilerin sayısı, maymun yılında doğanların sayısından kaç fazladır?",
           ["5", "3", "4", "9"], "A", "kolay", "Tip5d", "grafikli + işlem", "grafik", f"gorseller/{T}_13.svg", "c",
           "Grafikteki iki değer arasındaki fark bulunur.", "Koyun 9, maymun 4 öğrencidir. 9 − 4 = 5. Cevap A.",
           {"B": "Koyun ile at arasındaki farktır.", "C": "Maymun yılında doğanların sayısıdır.", "D": "Koyun yılında doğanların sayısıdır."}, cizim=cz("sütun grafik", "Doğum yılı hayvanları", "kod (svg)")))

G[f"{T}_14"] = akis([("1", "Konuyu merak eder"), ("2", "Soru sorar"), ("3", "Bilgi toplar"), ("4", "?")], yon='yatay')
S.append(Q("Görseldeki akışta bir öğrencinin ilk Türk devletlerini araştırırken izlediği adımlar gösterilmiştir. Son kutu boş bırakılmıştır.\n\nBoş kutuya aşağıdakilerden hangisi yazılmalıdır?",
           ["Bilgilerin doğruluğunu değerlendirir", "Konuyu merak etmeye başlar", "Araştırma sorusunu belirler", "Bilgileri kontrol etmeden sunar"], "A", "kolay", "Tip3i", "görselli + tamamlama", "şema", f"gorseller/{T}_14.svg", "ç",
           "Toplanan bilgilerin doğruluğu değerlendirilir.", "Bilgi toplandıktan sonra bu bilgilerin doğruluğu değerlendirilir. Cevap A.",
           {"B": "Merak ilk adımdır.", "C": "Soru ikinci adımdadır.", "D": "Bilgiler sunulmadan önce doğruluğu kontrol edilmelidir."}, cizim=cz("akış", "Araştırma", "kod (svg)")))

anahtar_s(S, 3105, {6: "D"})
yaz_set(KAZ, T, BAS + "Test 05", OC, S, G)
