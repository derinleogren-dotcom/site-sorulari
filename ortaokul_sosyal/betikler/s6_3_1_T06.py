from s6_3_1_ortak import *
G = {}; S = []; T = "T06"

G[f"{T}_01"] = v02_adlar(["Selin", "Kaan"])
S.append(Q("Görselde Selin ve Kaan bir gezide yazıtlı bir taş anıtı ilk kez görmüş ve merak etmiştir.\n\nAşağıdakilerden hangisi Selin ve Kaan'ın bu anıt karşısında merak ettiği konuyu en iyi tanımlar?",
           ["Anıttaki yazıların ne anlattığı", "Anıtın arkasındaki tarlada ne yetiştiği", "Anıtın yanında fotoğraf çektirmek", "Gezide öğle yemeğinin nerede yeneceği"], "A", "kolay", "Tip3k", "görselli + merak", "resim", f"gorseller/{T}_01.svg", "a",
           "Merak edilen konu, incelenen kaynakla doğrudan ilgili olmalıdır.", "Selin ve Kaan yazıtlı anıtı merak etmiştir; konu anıttaki yazılar ve anıtı dikenlerdir. Cevap A.",
           {"B": "Tarla görselde vardır ama merak edilen anıttır.", "C": "Fotoğraf çektirmek bir istek; merak edilen bir konu değildir.", "D": "Bu, gezinin planıyla ilgilidir; anıtla ilgili değildir."}, cizim=cz("sahne", "Yazıtlı taş (V02)")))

G[f"{T}_02"] = vv("V04", bant={0: "1", 1: "10", 2: "100"})
S.append(Q("Görselde Mete Han'ın Asya Hun ordusunda kurduğu onlu sistem gösterilmiştir.\n\nAşağıdakilerden hangisi günümüzde onlu sisteme benzeyen bir düzene örnektir?",
           ["Günümüz ordusunun takım, bölük, tabur gibi kademeli birliklere ayrılması", "Okullarda her sınıfın bir başkan seçmesi", "Bir futbol takımında 11 oyuncunun sahaya çıkması", "Bir kitabın bölümlere ayrılması"], "A", "orta", "Tip3h", "görselli + örnek", "şema", f"gorseller/{T}_02.svg", "d",
           "Onlu sistem, günümüz ordularındaki kademeli birlik düzeninin temellerindendir.", "Onlu sistemde ordu kademeli birliklere ayrılmıştır; günümüz ordusundaki takım, bölük, tabur düzeni buna benzer. Cevap A.",
           {"B": "Sınıf başkanlığı bir seçimdir; ordu düzeniyle ilgili değildir.", "C": "Takım oyuncu sayısı onlu sistemle ilgili değildir.", "D": "Kitap bölümleri ordu düzeniyle ilgili değildir."}, cizim=cz("şema", "Onlu sistem (V04)")))

G[f"{T}_03"] = vv("V06", isaret=N(2), bant={0: "Asya Hun", 1: "Uygur"})
S.append(Q("Görseldeki iki panelin altına devlet adları yazılmıştır.\n\nGörseli inceleyen bir öğrencinin yaptığı aşağıdaki yorumlardan hangisi doğrudur?",
           ["1. paneldeki yaşam biçimi Asya Hunlarına, 2. paneldeki yaşam biçimi Uygurlara uygundur.", "2. paneldeki kitap, Asya Hunlarının bastığı eserleri göstermektedir.", "1. panelde geniş tarım alanları görülmektedir.", "2. panelde göçebe yaşama ait çadırlar görülmektedir."], "A", "orta", "Tip4c", "görselli + yorum", "resim", f"gorseller/{T}_03.svg", "d",
           "Asya Hunları göçebe, Uygurlar yerleşik yaşamıştır.", "1. panelde çadır ve koyunlar (göçebe yaşam), 2. panelde kerpiç ev, buğday ve kitap (yerleşik yaşam) vardır. Bu, Asya Hun ve Uygurların yaşamına uygundur. Cevap A.",
           {"B": "Kitap 2. paneldedir ve Uygurları gösterir.", "C": "1. panelde tarım alanı yoktur.", "D": "2. panelde kerpiç ev vardır; çadır yoktur."}, cizim=cz("önce/sonra", "Asya Hun–Uygur (V06)")))

G[f"{T}_04"] = vv("V08", bant={0: "", 1: "Asya Hun", 2: "", 3: "Kök Türk", 4: "", 5: "Uygur"})
S.append(Q("Görseldeki zaman şeridinde ilk Türk devletleri gösterilmiş, kuruluş yılları yazılmamıştır. Bir öğrenci kaynaklardan Kök Türklerin 552'de, Uygurların 744'te kurulduğu bilgisini toplamıştır.\n\nBuna göre Kök Türklerin kuruluşundan Uygurların kuruluşuna kadar kaç yıl geçmiştir?",
           ["192", "182", "292", "1296"], "A", "orta", "Tip5c", "görselli + işlem", "şema", f"gorseller/{T}_04.svg", "c",
           "İki tarih arasındaki süre çıkarma işlemiyle bulunur.", "744 − 552 = 192. Cevap A.",
           {"B": "Çıkarma işleminde hata yapılmıştır.", "C": "Çıkarma işleminde yüzler basamağında hata yapılmıştır.", "D": "İki yıl toplanmıştır."}, cizim=cz("zaman şeridi", "Devletler (V08)")))

G[f"{T}_05"] = vv("V12", bant={0: ""})
S.append(Q("Görselde ilk Türklerin yaşamından bir kesit gösterilmiştir.\n\nGörseldeki gibi yaşayan bir topluluk için aşağıdakilerden hangisi olasıdır?",
           ["Sürüleri için yeni otlak aradıklarında çadırlarını söküp başka bir yere taşımaları", "Kalıcı kerpiç evlerde ömür boyu aynı yerde yaşamaları", "Tahta baskıyla kitap basıp kütüphanelerde saklamaları", "Hiç hayvan beslemeden yalnızca balıkçılıkla geçinmeleri"], "A", "orta", "Tip3b", "görselli + olası durum", "resim", f"gorseller/{T}_05.svg", "d",
           "Göçebe topluluklar sürüleri için otlak arayarak yer değiştirir.", "Görselde taşınabilir çadırlar ve sürüler vardır; bu topluluk otlak aramak için yer değiştirebilir. Cevap A.",
           {"B": "Görselde kalıcı ev yoktur; çadırlar vardır.", "C": "Kitap basma ve kütüphane yerleşik yaşamla ilgilidir.", "D": "Görselde koyunlar ve inek vardır."}, cizim=cz("sahne", "Bozkır (V12)")))

G[f"{T}_06"] = tablo_svg(["Sıra", "Devlet", "Kuruluş"], [["1", "Uygur", "744"], ["2", "Kök Türk", "552"], ["3", "Asya Hun", "MÖ 220"]], genis=[120, 320, 260], ust="Eskiden yeniye kuruluş sırası")
S.append(Q("Selin, ilk Türk devletlerini kuruluş tarihlerine göre eskiden yeniye sıralamak için bir tablo hazırlamış, ancak sıralamada hata yapmıştır.\n\nHangi iki satır yer değiştirirse tablo doğru hâle gelir?",
           ["1 ve 3", "1 ve 2", "2 ve 3", "Hiçbir değişiklik gerekmez"], "A", "orta", "Tip3d", "tablolu + düzeltme", "tablo", f"gorseller/{T}_06.svg", "ç",
           "Kuruluş sırası: Asya Hun (MÖ 220), Kök Türk (552), Uygur (744).", "En eski Asya Hun en üstte, en yeni Uygur en altta olmalıdır. 1 ve 3. satırlar yer değiştirmelidir. Cevap A.",
           {"B": "Bu değişiklikten sonra Asya Hun hâlâ en altta kalır.", "C": "Bu değişiklikten sonra Uygur hâlâ en üstte kalır.", "D": "Tablo yeniden eskiye sıralanmıştır; düzeltme gerekir."}, cizim=cz("tablo", "Kuruluş sırası", "kod (svg)")))

S.append(Q("İlk Türk devletleriyle ilgili şu ifadeler verilmiştir:\n\nI. Orhun Yazıtları Türkçe yazılmış en eski belgelerdendir.\nII. 12 hayvanlı takvimde her ay bir hayvanın adıyla anılır.\nIII. Uygurlar kâğıt ve baskı tekniğini kullanmıştır.\n\nBu ifadelerden hangileri doğrudur?",
           ["Yalnız I", "I ve II", "I ve III", "II ve III"], "C", "orta", "Tip1", "öncüllü + bilgi", "metin", None, "ç",
           "12 hayvanlı takvimde aylar değil yıllar hayvan adlarıyla anılır.", "I ve III doğrudur. Takvimde her yıl bir hayvanın adıyla anılır; II yanlıştır. Cevap C.",
           {"A": "III de doğrudur.", "B": "II yanlıştır.", "D": "II yanlıştır."}))

S.append(Q("İlk Türk devletlerinde ekonomi büyük ölçüde bozkır koşullarına göre şekillenmiştir.\n\nAsya Hun ve Kök Türklerin ekonomik yaşamıyla ilgili aşağıdakilerden hangisi söylenemez?",
           ["Geçimlerini büyük ölçüde tarımla sağlamışlardır.", "Hayvancılık önemli bir geçim kaynağıdır.", "At, yaşamlarında önemli bir yere sahiptir.", "Sürüleri için otlak aramışlardır."], "A", "orta", "Tip3a", "olumsuz + bilgi", "metin", None, "d",
           "Bozkırda yaşayan göçebe Türklerin temel geçim kaynağı hayvancılıktır.", "Asya Hunları ve Kök Türkler göçebe yaşamış, büyük ölçüde hayvancılıkla geçinmiştir; tarım yerleşik Uygurlarda gelişmiştir. Cevap A.",
           {"B": "Hayvancılık temel geçim kaynağıdır.", "C": "At ulaşımda ve savaşta önemlidir.", "D": "Göçebeler sürüleri için otlak arar."}, kok_tipi="olumsuz"))

G[f"{T}_09"] = balonlar([("Ece", "Kök Türk Devleti 552 yılında kurulmuştur.", dict(kiz=True, giysi=PAL[3], sac=1)), ("Ali", "Bence Kök Türkler en ilginç Türk devletidir.", dict(kiz=False, giysi=PAL[2], sac=0))])
S.append(Q("Görselde Ece ve Ali'nin Kök Türkler hakkındaki ifadeleri verilmiştir. Doğruluğu kaynaklarla kanıtlanabilen ifadelere \"bilgi\", kişiden kişiye değişebilen ifadelere \"görüş\" denir.\n\nÖğrencilerin ifadeleri hangi seçenekte doğru sınıflandırılmıştır?\n\n(Seçenekler Ece / Ali sırasıyla verilmiştir.)",
           ["Bilgi / Görüş", "Görüş / Bilgi", "Bilgi / Bilgi", "Görüş / Görüş"], "A", "orta", "Tip3l", "görselli + sınıflandırma", "konuşma", f"gorseller/{T}_09.svg", "ç",
           "Bilgi kanıtlanabilir; görüş kişiden kişiye değişir.", "Ece'nin ifadesi kaynaklarla doğrulanabilir; bilgidir. Ali'nin ifadesi \"bence\" ile başlayan kişisel bir değerlendirmedir; görüştür. Cevap A.",
           {"B": "Sınıflandırma ters yapılmıştır.", "C": "Ali'nin ifadesi kişisel değerlendirmedir.", "D": "Ece'nin ifadesi kaynaklarla kanıtlanabilir."}, cizim=cz("konuşma balonları", "Bilgi ve görüş", "kod (svg)")))

S.append(Q("Uygurlar yerleşik hayata geçtikten sonra şehirlerinde kütüphaneler kurmuş, kitaplar basmıştır.\n\nUygurlar kütüphane kurmasaydı aşağıdakilerden hangisi beklenirdi?",
           ["Basılan eserlerin bir arada korunmasının ve okunmasının zorlaşması", "Uygurların kâğıt üretmeyi hiç öğrenmemesi", "Kök Türklerin yazıtlarını kâğıda yazması", "Asya Hunlarının onlu sistemi bırakması"], "A", "orta", "Tip3c", "bağlam + varsayım", "metin", None, "d",
           "Kütüphaneler eserlerin korunmasını ve okunmasını sağlar.", "Kütüphaneler kitapları bir arada saklar; olmasaydı eserleri korumak ve okumak zorlaşırdı. Cevap A.",
           {"B": "Kâğıt üretimi kütüphaneden bağımsızdır.", "C": "Kök Türklerin yazıtları Uygur kütüphanelerine bağlı değildir.", "D": "Onlu sistem başka bir devletin ordu düzenidir."}))

S.append(Q("Bir öğrenci, ilk Türk devletlerinin katkılarını araştırırken aynı bilgiyi üç farklı kaynakta karşılaştırmıştır.\n\nÖğrencinin bu davranışını en iyi açıklayan ifade aşağıdakilerden hangisidir?",
           ["Topladığı bilginin doğruluğunu değerlendirmiş ve yanlış bilgi kullanma olasılığını azaltmıştır.", "Merak ettiği konuyu belirlemek için farklı kaynaklara göz atmış ve konusunu seçmiştir.", "Kaynaklara dayanarak araştırma sorusunu oluşturmak için farklı yazarların görüşlerini incelemiştir.", "Topladığı bilgilerden yeni bir sonuç çıkarmak için bilgileri birbirleriyle ilişkilendirmiştir."], "A", "zor", "Tip3f", "uzun şıklı + değerlendirme", "metin", None, "ç",
           "Bilginin doğruluğu farklı kaynaklar karşılaştırılarak değerlendirilir.", "Aynı bilgiyi farklı kaynaklarda karşılaştırmak, bilginin doğruluğunu değerlendirmenin yoludur. Cevap A.",
           {"B": "Konu zaten belirlenmiştir; öğrenci aynı bilgiyi karşılaştırmaktadır.", "C": "Soru oluşturma bilgi toplamadan önce gelir; burada aynı bilgi karşılaştırılmaktadır.", "D": "Çıkarım farklı bilgileri ilişkilendirir; burada aynı bilginin doğruluğu kontrol edilmektedir."}))

S.append(Q("Bir bilginin gerçeğe uygun olup olmadığını farklı kaynaklarla karşılaştırarak kontrol etmeye ne ad verilir?",
           ["Doğrulama", "Sınıflandırma", "Çıkarım yapma", "Merak etme"], "A", "kolay", "Tip4a", "bağlam + kavram", "metin", None, "ç",
           "Bilginin doğruluğunu kontrol etmeye doğrulama denir.", "Kaynakları karşılaştırarak bilginin doğruluğunu kontrol etmek doğrulamadır. Cevap A.",
           {"B": "Sınıflandırma bilgileri gruplara ayırmaktır.", "C": "Çıkarım bilgilerden yeni bir sonuç elde etmektir.", "D": "Merak araştırmanın başlangıcıdır."}))

G[f"{T}_13"] = yatay_grafik("Müzede incelenen eserler", ["Halı", "Ok ve yay", "Yazıt kopyası", "Takı"], [7, 12, 3, 8], eksen="Eser sayısı", xmax=14, adim=2)
S.append(Q("Bir sınıf müze gezisinde ilk Türk devletlerine ait eserleri incelemiş ve sayılarını grafiğe aktarmıştır.\n\nOk ve yay sayısı, yazıt kopyası sayısının kaç katıdır?",
           ["4", "3", "9", "12"], "A", "orta", "Tip5a", "grafikli + işlem", "grafik", f"gorseller/{T}_13.svg", "c",
           "Kat sayısı bölme işlemiyle bulunur.", "Ok ve yay 12, yazıt kopyası 3'tür. 12 ÷ 3 = 4. Cevap A.",
           {"B": "Yazıt kopyası sayısıdır.", "C": "Aradaki farktır.", "D": "Ok ve yay sayısıdır."}, cizim=cz("yatay çubuk grafik", "Müze eserleri", "kod (svg)")))

G[f"{T}_14"] = akis([("MÖ 220", "Asya Hun"), ("552", "?"), ("744", "Uygur")], yon='yatay')
S.append(Q("Görseldeki akışta Türkistan'da kurulan ilk Türk devletleri kuruluş yıllarıyla sıralanmıştır. Ortadaki kutu boş bırakılmıştır.\n\nBoş kutuya aşağıdakilerden hangisi yazılmalıdır?",
           ["Kök Türk", "Avar", "Hazar", "Karahanlı"], "A", "kolay", "Tip3i", "görselli + tamamlama", "şema", f"gorseller/{T}_14.svg", "c",
           "552'de kurulan devlet Kök Türk Devleti'dir.", "Asya Hun'dan sonra 552'de Kök Türkler, 744'te Uygurlar kurulmuştur. Cevap A.",
           {"B": "Avarlar bu sırada yer almaz; 552'de kurulan devlet Kök Türklerdir.", "C": "Hazarlar 552'de kurulmamıştır.", "D": "Karahanlılar Uygurlardan sonra kurulmuştur."}, cizim=cz("akış", "Kronoloji", "kod (svg)")))

anahtar_s(S, 3106, {6: "C"})
yaz_set(KAZ, T, BAS + "Test 06", OC, S, G)
