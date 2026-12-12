from s6_1_1_ortak import *
G = {}; S = []; T = "T04"

G[f"{T}_01"] = vv("V02", bant={0: "Eylül", 1: "Ekim"})
S.append(Q("Görselde Ali'nin eylül ve ekim aylarında sınıfındaki durumu gösterilmiştir. Ekimde sınıf başkanı seçilen Ali'nin yakasında rozet vardır. Bu okulda sınıf başkanları her yıl yeniden seçilmektedir.\n\nAli gelecek yıl sınıf başkanı seçilmezse aşağıdakilerden hangisi gerçekleşir?",
           ["Ali okuldan ayrılmak zorunda kalır.", "Ali'nin hem başkanlık hem öğrencilik rolü sona erer.", "Başkanlık rolü sona erer, öğrencilik rolü sürer.", "Ali başkanlık rolünü seçim olmadan sürdürür."], "C", "orta", "Tip3c", "görselli + varsayım", "resim", f"gorseller/{T}_01.svg", "a",
           "Seçimle kazanılan roller belli bir süre için üstlenilir.", "Başkanlık seçimle kazanılan ve bir yıl süren bir roldür. Seçilmezse başkanlığı biter ama sınıfın öğrencisi olmayı sürdürür. Cevap C.",
           {"A": "Seçilmemek okuldan ayrılmayı gerektirmez.", "B": "Öğrencilik rolü sürer.", "D": "Başkanlık her yıl seçimle belirlenir."}, cizim=cz("önce/sonra", "Ali öğrenci → başkan (V02)")))

G[f"{T}_02"] = vv("V07", bant={0: "4", 1: "Hayat evrelerine göre dâhil olunan grup sayısı"})
S.append(Q("Grafikte bir insanın hayat evrelerine göre dâhil olduğu grup sayısı gösterilmiştir. Sütunların altındaki figürler soldan sağa çocukluk, okul çağı, yetişkinlik ve yaşlılık evrelerini simgelemektedir.\n\nYetişkinlik evresinde grup sayısının en yüksek olmasının en olası nedeni aşağıdakilerden hangisidir?",
           ["Aile, iş yeri ve komşuluk gibi birçok gruba aynı anda dâhil olunması", "Yetişkinlerin yalnızca aile grubuna dâhil olması", "Yetişkinlikte okul grubuna yeniden dönülmesi", "Yetişkinlerin hiçbir gruptan ayrılmaması"], "A", "orta", "Tip3j", "grafikli + neden", "grafik", f"gorseller/{T}_02.svg", "c",
           "Yetişkinlikte aile, meslek, komşuluk ve sivil toplum gibi gruplar bir arada bulunur.", "Yetişkinler hem kendi ailelerinde, hem iş yerlerinde, hem mahallede, hem de dernek gibi gruplarda yer alır. Bu yüzden grup sayısı en yüksektir. Cevap A.",
           {"B": "Yalnızca aile grubu olsaydı sayı en düşük olurdu.", "C": "Yetişkinler genellikle okul grubundan çıkmıştır.", "D": "Yetişkinler de bazı gruplardan ayrılır; neden bu değildir."}, cizim=cz("sütun grafiği", "Evrelere göre grup sayısı (V07)")))

G[f"{T}_03"] = vv("V09", bant={0: ["Çiftçiydim,", "şimdi emekliyim."], 1: ["Öğretmendim,", "şimdi müdürüm."], 2: ["İzciyim,", "ekip başı olacağım."]})
S.append(Q("Görselde bir ailenin dede, baba ve çocuk olmak üzere üç kuşağının konuşmaları verilmiştir.\n\nKonuşmalarda gelecekte üstlenilebilecek bir rolle ilgili önerme hangi kişiye aittir?",
           ["Dede", "Çocuk", "Baba", "Hiçbiri"], "B", "kolay", "Tip4d", "görselli + önerme", "resim", f"gorseller/{T}_03.svg", "ç",
           "Gelecekle ilgili önerme henüz gerçekleşmemiş bir rolü anlatır.", "Çocuk, gelecek yıl izci ekip başı olmak istediğini söylemektedir; bu gelecekle ilgili bir önermedir. Dede ve baba geçmişten bugüne olan değişimi anlatır. Cevap B.",
           {"A": "Dede geçmişini ve bugününü anlatır.", "C": "Baba geçmişini ve bugününü anlatır.", "D": "Çocuğun konuşması gelecekle ilgilidir."}, cizim=cz("görüş balonları", "Üç kuşak (V09)")))

G[f"{T}_04"] = vv("V10", bant=N4)
S.append(Q("Görseldeki akışta bir insanın hayatındaki dört dönem birer nesneyle simgelenmiştir: okul çantası, kitap yığını, beyaz önlük ve satranç takımı. Bir öğrenci bu dönemlerde dâhil olunan grupları şöyle yazmıştır:\n\n1. İlkokul\n2. Üniversite\n3. Hastane\n4. Okul korosu\n\nÖğrencinin yazdığı gruplardan hangisi akıştaki nesneyle uyumlu değildir?",
           ["1", "2", "3", "4"], "D", "orta", "Tip3d", "görselli + hata bulma", "şema", f"gorseller/{T}_04.svg", "b",
           "Her hayat dönemine uygun gruplar vardır.", "Satranç takımı emeklilik dönemini simgeler; bu dönemde okul korosu yerine emekliler derneği, satranç kulübü ya da torunlar gibi gruplar beklenir. Cevap D.",
           {"A": "Çanta okul dönemini simgeler.", "B": "Kitaplar yükseköğrenimi simgeler.", "C": "Önlük sağlık meslek grubunu simgeler."}, cizim=cz("akış", "Çanta → kitaplar → önlük → satranç (V10)")))

G[f"{T}_05"] = vv("V11", bant={0: "Zeynep", 1: "Emre", 2: "Can", 3: "Elif", 4: "Öğretmen"})
S.append(Q("Görselde 6/B sınıfında sınıf başkanı seçimi yapılmaktadır. Yakalarında rozet bulunan Zeynep ve Emre adaydır; Can ve Elif oylarını kullanmak için sırada beklemektedir.\n\nCan ile Elif'in bu seçimde üstlendiği rol aşağıdakilerden hangisidir?",
           ["Aday", "Gözlemci öğretmen", "Seçmen", "Sınıf başkanı"], "C", "kolay", "Tip4a", "görselli + rol", "resim", f"gorseller/{T}_05.svg", "b",
           "Seçimde adaylar ve seçmenler farklı roller üstlenir.", "Can ve Elif aday değildir; oy kullanacakları için seçmen rolündedir. Cevap C.",
           {"A": "Adaylar rozetli Zeynep ve Emre'dir.", "B": "Seçimi izleyen öğretmendir.", "D": "Başkan henüz seçilmemiştir."}, cizim=cz("sahne", "Seçim (V11)")))

G[f"{T}_06"] = tablo_svg(["Zaman", "Grup", "Rol"], [["5 yıl sonra", "Lise, basketbol takımı", "Öğrenci, oyuncu"], ["10 yıl sonra", "Üniversite, gönüllü kuruluş", "Öğrenci, gönüllü"], ["20 yıl sonra", "Mimarlık bürosu, kendi ailesi", "Mimar, ebeveyn"]], genis=[220, 440, 340], ust="Kerem'in gelecek planı")
S.append(Q("Tabloda Kerem'in gelecekte dâhil olmayı planladığı gruplar ve rolleri verilmiştir.\n\nTablodaki rollerden hangisi Kerem'in aile grubunda kazanmayı planladığı bir roldür?",
           ["Ebeveyn", "Gönüllü", "Mimar", "Oyuncu"], "A", "kolay", "Tip5b", "tablolu + gelecek", "tablo", f"gorseller/{T}_06.svg", "ç",
           "Kişi kendi ailesini kurduğunda eş ve ebeveyn gibi yeni aile rolleri kazanır.", "Kendi ailesini kuran ve çocuk sahibi olan kişi anne ya da baba, yani ebeveyn olur. Cevap A.",
           {"B": "Gönüllülük bir kuruluşla ilgilidir.", "C": "Mimarlık meslekle ilgilidir.", "D": "Oyunculuk basketbol takımıyla ilgilidir."}, cizim=cz("tablo", "Kerem'in gelecek planı", "kod (svg)")))

S.append(Q("Bir gruptaki rolün değişmesine yol açabilecek bazı durumlar şunlardır:\n\nI. Grup üyelerinin yaptığı seçim\nII. Bir yetkilinin görevlendirmesi\nIII. Kişinin yaşının ilerlemesi\n\nBu durumlardan hangileri bir kişinin rolünü değiştirebilir?",
           ["Yalnız I", "I ve II", "II ve III", "I, II ve III"], "D", "orta", "Tip1", "öncüllü + neden", "metin", None, "d",
           "Roller seçimle, görevlendirmeyle ve hayat evrelerine bağlı olarak değişebilir.", "Seçimle başkan olunabilir (I), görevlendirmeyle nöbetçi ya da müdür olunabilir (II), yaş ilerledikçe öğrencilikten çalışmaya, oradan emekliliğe geçilir (III). Cevap D.",
           {"A": "II ve III de rolü değiştirebilir.", "B": "III de rolü değiştirebilir.", "C": "I de rolü değiştirebilir."}))

S.append(Q("Kişi aile grubunda zaman içinde yeni roller kazanabilir.\n\nAşağıdakilerden hangisi aile grubunda zamanla kazanılan bir rol DEĞİLDİR?",
           ["Dede", "Okul müdürü", "Ebeveyn", "Kayınvalide"], "B", "kolay", "Tip3a", "olumsuz + sınıflama", "metin", None, "b",
           "Aile rolleri aile üyeleri arasındaki ilişkiyle belirlenir.", "Dede, ebeveyn ve kayınvalide aileye yeni üyelerin katılmasıyla kazanılan aile rolleridir. Okul müdürlüğü meslek grubundaki bir roldür. Cevap B.",
           {"A": "Torun sahibi olunca kazanılır.", "C": "Çocuk sahibi olunca kazanılır.", "D": "Çocuğun evlenmesiyle kazanılır."}, kok_tipi="olumsuz"))

G[f"{T}_09"] = kavram("Elif (bugün)", [("Aile", "kız evlat, abla"), ("Okul", "6. sınıf öğrencisi"), ("Satranç kulübü", "üye"), ("Mahalle", "komşu")])
S.append(Q("Şemada Elif'in bugün dâhil olduğu gruplar ve bu gruplardaki rolleri verilmiştir.\n\nOn yıl sonra şemadaki rollerden hangisinin değişmiş olması en olasıdır?",
           ["Kız evlat", "Abla", "6. sınıf öğrencisi", "Komşu"], "C", "orta", "Tip3e", "görselli + olasılık", "şema", f"gorseller/{T}_09.svg", "a",
           "Okuldaki sınıf rolü her yıl değişir; aile rolleri sürer.", "On yıl sonra Elif 6. sınıfta olmayacaktır; lise ya da üniversite öğrencisi olur veya okulu bitirir. Kız evlat ve abla rolleri sürer; komşuluk da devam edebilir. Cevap C.",
           {"A": "Evlatlık hayat boyu sürer.", "B": "Ablalık hayat boyu sürer.", "D": "Taşınmazsa komşuluk sürebilir; değişmesi kesin değildir."}, cizim=cz("kavram haritası", "Elif'in rolleri", "kod (svg)")))

G[f"{T}_10"] = kartlar([("1", "Başhemşire oldu.", {}), ("2", "Emekli oldu.", {}), ("3", "Hemşirelik okuluna girdi.", {}), ("4", "Hastanede çalışmaya başladı.", {})], sutun=2, numara=False, baslik="Nermin Hanım'ın hayatı")
S.append(Q("Görseldeki kartlarda Nermin Hanım'ın hayatından dört olay karışık sırayla verilmiştir.\n\nBu olayların yaşanma sırası aşağıdakilerden hangisidir?",
           ["3 - 4 - 1 - 2", "4 - 3 - 1 - 2", "3 - 1 - 4 - 2", "3 - 4 - 2 - 1"], "A", "orta", "Tip3i", "görselli + sıralama", "kart", f"gorseller/{T}_10.svg", "c",
           "Meslek grubundaki roller de zamanla değişir.", "Önce hemşirelik okuluna girer (3), hastanede çalışmaya başlar (4), başhemşire olur (1) ve emekli olur (2). Cevap A.",
           {"B": "Okul, çalışmaya başlamaktan önce gelir.", "C": "Başhemşire olmak için önce hastanede çalışılır.", "D": "Emeklilik en sondadır."}, cizim=cz("kartlar", "Dört olay", "kod (svg)")))

G[f"{T}_11"] = karsilastir(("Ayşe 10 yaşında", ["Kız kardeş", "İlkokul öğrencisi", "Halk oyunları ekibi üyesi"]), ("Ayşe 35 yaşında", ["Kız kardeş", "Anne", "Avukat"]))
S.append(Q("Görselde Ayşe'nin 10 ve 35 yaşındaki rolleri karşılaştırılmıştır.\n\nKarşılaştırmaya göre Ayşe'nin iki dönemde de sürdürdüğü rol aşağıdakilerden hangisidir?",
           ["Anne", "Avukat", "İlkokul öğrencisi", "Kız kardeş"], "D", "kolay", "Tip5d", "görselli + karşılaştırma", "kart", f"gorseller/{T}_11.svg", "c",
           "Bazı aile rolleri hayat boyu sürer.", "Kız kardeşlik iki listede de vardır. Öğrencilik ve halk oyunları ekibi geride kalmış, annelik ve avukatlık yeni eklenmiştir. Cevap D.",
           {"A": "Annelik sonradan kazanılmıştır.", "B": "Avukatlık sonradan kazanılmıştır.", "C": "Öğrencilik sona ermiştir."}, cizim=cz("karşılaştırma", "10 ve 35 yaş", "kod (svg)")))

S.append(Q("Mahallemizde iki yıl önce bir gençlik merkezi açıldı. Ömer, merkezin ilk yılında bilgisayar kursuna kursiyer olarak katıldı. Kursu başarıyla bitirdikten sonra ikinci yılda merkezde gönüllü eğitmen oldu ve şimdi kendisinden küçük öğrencilere bilgisayar öğretiyor.\n\nBu metinden çıkarılabilecek en doğru sonuç aşağıdakilerden hangisidir?",
           ["Kursiyerler kursu bitirince merkezden ayrılmak zorundadır.", "Bir grupta öğrenen konumundan öğreten konumuna geçilebilir.", "Gönüllü eğitmenler merkeze doğuştan dâhil olmuştur.", "Gençlik merkezindeki roller zaman içinde hiçbir biçimde değişmemektedir."], "B", "orta", "Tip3f", "uzun şıklı + bağlam", "metin", None, "d",
           "Aynı grupta kazanılan deneyim, yeni ve farklı rollerin önünü açar.", "Ömer aynı gençlik merkezinde önce kursiyerdi, sonra eğitmen oldu. Bu, bir grupta öğrenen konumundan öğreten konumuna geçilebileceğini gösterir. Cevap B.",
           {"A": "Ömer kursu bitirince merkezde kalmıştır.", "C": "Ömer merkeze sonradan katılmıştır.", "D": "Ömer'in rolü değişmiştir."}))

S.append(Q("Zeynep, \"Gelecekte doktor olarak bir hastanede çalışmak istiyorum.\" demiştir.\n\nZeynep'in bu amacına ulaşmak için şimdiden atabileceği en uygun adım aşağıdakilerden hangisidir?",
           ["Derslerine düzenli çalışıp okulun bilim kulübüne katılmak", "Okuldaki tüm gruplardan ayrılıp yalnız çalışmak", "Amacını yetişkin olana kadar hiç düşünmemek", "Mesleklerle ilgili hiçbir kişiyle konuşmamak"], "A", "kolay", "Tip3k", "bağlam + karar", "metin", None, "ç",
           "Bugünkü gruplar ve sorumluluklar, gelecekte dâhil olunacak grupları hazırlar.", "Derslerine düzenli çalışmak ve bilim kulübüne katılmak, Zeynep'i gelecekte tıp eğitimine ve sağlık meslek grubuna hazırlar. Cevap A.",
           {"B": "Gruplardan ayrılmak deneyim kazanmayı engeller.", "C": "Hazırlığa şimdiden başlanabilir.", "D": "Meslek sahipleriyle konuşmak yol gösterir."}))

S.append(Q("Can ilkokulda en çok mahallesindeki çocuklarla oynardı. Ortaokula başlayınca sınıfından yeni arkadaşlar edindi ve okulun satranç kulübündeki öğrencilerle de arkadaş oldu. Mahalledeki eski arkadaşlarından bazılarıyla görüşmeyi sürdürmektedir.\n\nBu bilgilerden ulaşılabilecek en kapsamlı yargı aşağıdakilerden hangisidir?",
           ["Ortaokula geçen çocukların hiç arkadaşı kalmaz.", "Arkadaşlıklar yalnızca okulda kurulabilir.", "Arkadaş grupları zaman içinde değişip genişleyebilir.", "Eski arkadaşlarla görüşmek yeni arkadaş edinmeyi engeller."], "C", "zor", "Tip3l", "bağlam + genelleme", "metin", None, "d",
           "Okul değiştirmek ve yeni kulüplere katılmak arkadaş gruplarını değiştirir.", "Can yeni arkadaşlar edinmiş, bazı eski arkadaşlıklarını da sürdürmüştür. Arkadaş grubu hem değişmiş hem genişlemiştir. Cevap C.",
           {"A": "Can'ın yeni ve eski arkadaşları vardır.", "B": "Mahallede de arkadaşları vardır.", "D": "Can ikisini birlikte sürdürmektedir."}))

yaz_set(KAZ, T, BAS + "Test 04", OC, S, G)
