from s6_3_2_ortak import *
G = {}; S = []; T = "T01"
ALAN = {0: "Eğitim", 1: "Bilim", 2: "Hukuk", 3: "Sanat", 4: "Mimari"}

G[f"{T}_01"] = vv("V01", isaret=N(9), bant={0: ""})
S.append(Q("Haritada VII-XIII. yüzyıllar arasında İslam medeniyetinin önemli ilim ve kültür merkezlerinden bazıları numaralarla gösterilmiştir.\n\nEndülüs Emevileri döneminde kütüphaneleri ve medreseleriyle Avrupa'dan da öğrenci çeken, bugünkü İspanya topraklarındaki ilim merkezi hangi numarayla gösterilmiştir?",
           ["6", "5", "3", "8"], "A", "kolay", "Tip2b", "görselli + harita", "harita", f"gorseller/{T}_01.svg", "a",
           "Endülüs'te Kurtuba (Kordoba), İslam medeniyetinin Avrupa'daki en önemli ilim merkeziydi.", "İspanya, haritanın en batısındaki Pireneler Yarımadası'dır. Bu bölgedeki tek işaret 6 numaradır; burası Kurtuba'dır. Cevap A.",
           {"B": "5 numara Mısır'daki Kahire'dir.", "C": "3 numara Suriye'deki Şam'dır.", "D": "8 numara Orta Asya'daki Semerkant'tır."}, cizim=cz("harita", "İlim merkezleri (V01)")))

G[f"{T}_02"] = vv("V03", bant=ALAN, isaret=N(8))
S.append(Q("Görselin üst kısmında beş alan simgelerle ve adlarıyla verilmiştir. Altta ise İslam medeniyetine ait bazı eser ve araçlar numaralı kartlarda gösterilmiştir.\n\nAşağıdaki eşleştirmelerden hangisi doğrudur?",
           ["2 – Sanat", "4 – Eğitim", "6 – Mimari", "8 – Hukuk"], "A", "kolay", "Tip2d", "görselli + eşleştirme", "şema", f"gorseller/{T}_02.svg", "b",
           "Eserler ve araçlar ilgili oldukları alanlarla ilişkilendirilebilir.", "2 numaralı kartta desenli bir çini tabak vardır; çinicilik bir sanat dalıdır. Cevap A.",
           {"B": "4 numara kervansaraydır; mimari bir yapıdır.", "C": "6 numara tezhiptir (kitap süsleme); bir sanat dalıdır.", "D": "8 numara şadırvandır; mimari bir yapıdır."}, cizim=cz("sınıflama", "Eser-alan (V03)")))

G[f"{T}_03"] = vv("V06")
S.append(Q("Görselde ticaret yolu üzerinde yapılmış bir kervansaray görülmektedir. Kervansaraylar, kervanların yaklaşık bir günlük yol aldıktan sonra konaklayabileceği uzaklıklarda yapılırdı. Yolcuların ve hayvanlarının bakımı çoğu zaman ücretsiz karşılanırdı.\n\nBu bilgilerden hangi çıkarım yapılabilir?",
           ["Ticaretin ve yolculuğun güvenle sürdürülmesine önem verilmiştir.", "Kervansaraylar şehir merkezlerinde yapılmıştır.", "Ticaret yalnızca deniz yoluyla yapılmıştır.", "Kervansaraylarda yolculardan yüksek ücret alınmıştır."], "A", "kolay", "Tip3b", "görselli + çıkarım", "resim", f"gorseller/{T}_03.svg", "c",
           "Kervansaraylar ticaret yollarının güvenliğine ve yolculara hizmete yönelik yapılardır.", "Düzenli aralıklarla yapılan ve ücretsiz hizmet veren kervansaraylar, ticaretin ve yolculuğun güvenle sürmesinin önemsendiğini gösterir. Cevap A.",
           {"B": "Kervansaraylar şehirler arasındaki yollar üzerinde yapılmıştır.", "C": "Kervansaraylar kara ticaret yolları üzerindedir.", "D": "Metinde hizmetin çoğu zaman ücretsiz olduğu belirtilmiştir."}, cizim=cz("sahne", "Kervansaray (V06)")))

G[f"{T}_04"] = vv("V10", isaret={0: "K", 1: "L", 2: "M"})
S.append(Q("Görselde bir rafın üzerinde K, L ve M ile gösterilen öğeler yer almaktadır. İslam medeniyetinde bu öğelerle ilgili alanda pek çok kitap yazılmış, bu kitaplar Avrupa'da yüzyıllar boyunca okutulmuştur.\n\nGörseldeki öğeler birlikte hangi alanı temsil etmektedir?",
           ["Tıp ve eczacılık", "Mimari", "Hukuk", "Hat sanatı"], "A", "kolay", "Tip3h", "görselli + kavram", "resim", f"gorseller/{T}_04.svg", "b",
           "Şifalı otlar ve ilaç hazırlamada kullanılan havan tıp ve eczacılıkla ilgilidir.", "Kitap (K), şifalı otlar (L) ve havan (M) birlikte ilaç hazırlamayı, yani tıp ve eczacılığı temsil eder. Cevap A.",
           {"B": "Görselde bir yapı yoktur.", "C": "Hukuku temsil eden terazi gibi bir öğe yoktur.", "D": "Görselde yazı süslemesi yoktur."}, cizim=cz("kompozisyon", "Tıp (V10)")))

G[f"{T}_05"] = tablo_svg(["No", "Bilgin", "Alan", "Katkı"], [["1", "Ömer Hayyam", "Astronomi", "Celali Takvimi'nin hazırlanmasında çalışmıştır."], ["2", "İbn Sina", "Tıp", "El-Kanun adlı tıp kitabını yazmıştır."], ["3", "Biruni", "Astronomi, coğrafya", "Dünya'nın büyüklüğünü hesaplamıştır."], ["4", "Farabi", "Mimari", "Kubbeli camiler tasarlamıştır."]], genis=[70, 190, 200, 540], ust="Deniz'in tablosu")
S.append(Q("Deniz, İslam medeniyetinde yetişen bazı bilginleri ve katkılarını bir tabloya yazmıştır.\n\nDeniz bilgilerin doğruluğunu kontrol ettiğinde hangi satırı düzeltmelidir?",
           ["4", "1", "2", "3"], "A", "orta", "Tip5b", "tablolu + hata bulma", "tablo", f"gorseller/{T}_05.svg", "a",
           "Farabi felsefe ve müzik alanlarındaki çalışmalarıyla tanınır.", "Farabi bir mimar değildir; felsefe ve müzik alanlarında eserler vermiştir. 4. satır düzeltilmelidir. Cevap A.",
           {"B": "Ömer Hayyam, Selçuklu döneminde hazırlanan Celali Takvimi çalışmalarına katılmıştır.", "C": "İbn Sina El-Kanun fi't-Tıb'ı yazmıştır.", "D": "Biruni Dünya'nın yarıçapını hesaplamıştır."}, cizim=cz("tablo", "Bilginler", "kod (svg)")))

G[f"{T}_06"] = kartlar([("Beytülhikme", "IX. yüzyılda Bağdat'ta kurulan bilim ve çeviri merkezi", {}), ("Çevrilen eserler", "Eski Yunan, Hint ve İran bilginlerinin matematik, tıp, astronomi ve felsefe kitapları", {}), ("Sonuç", "Bu eserler Arapçaya çevrildi, İslam bilginlerince incelenip geliştirildi.", {})], sutun=1)
S.append(Q("Kartlarda Bağdat'taki Beytülhikme ile ilgili bilgiler verilmiştir.\n\nBeytülhikme'de farklı dillerdeki eserlerin Arapçaya çevrilmesinin temel nedeni aşağıdakilerden hangisidir?",
           ["Farklı medeniyetlerin bilgi birikiminden yararlanmak", "Öteki dillerdeki eserleri ortadan kaldırmak", "Yalnızca hukuk kurallarını yazıya geçirmek", "Ticaret yollarındaki vergileri belirlemek"], "A", "orta", "Tip3j", "görselli + neden", "kart", f"gorseller/{T}_06.svg", "c",
           "Çeviri faaliyetleri, farklı medeniyetlerin bilgilerini bir araya getirerek bilimin gelişmesini sağlamıştır.", "Çevrilen eserler matematik, tıp, astronomi gibi farklı alanlardandır ve çevrildikten sonra geliştirilmiştir. Amaç bu bilgi birikiminden yararlanmaktır. Cevap A.",
           {"B": "Eserler çevrilip korunmuş, geliştirilmiştir; ortadan kaldırılmamıştır.", "C": "Çevrilen eserler matematik, tıp gibi pek çok alandandır.", "D": "Kartlarda ticaretle ilgili bir bilgi yoktur."}, cizim=cz("bilgi kartları", "Beytülhikme", "kod (svg)")))

S.append(Q("Harezmi ile ilgili şu ifadeler verilmiştir:\n\nI. Cebir alanında eser yazmıştır.\nII. Hint rakamlarının ve sıfırın kullanımının yayılmasına katkı sağlamıştır.\nIII. El-Kanun fi't-Tıb adlı tıp kitabını yazmıştır.\n\nBu ifadelerden hangileri doğrudur?",
           ["Yalnız I", "Yalnız III", "I ve II", "II ve III"], "C", "orta", "Tip1", "öncüllü + bilgi", "metin", None, "a",
           "Harezmi matematik alanındaki çalışmalarıyla tanınır.", "Harezmi cebir alanında eser yazmış (I) ve Hint rakamlarıyla sıfırın kullanımının yayılmasına katkı sağlamıştır (II). El-Kanun fi't-Tıb ise İbn Sina'nın eseridir (III yanlış). Cevap C.",
           {"A": "II de doğrudur.", "B": "III İbn Sina'ya aittir.", "D": "III yanlıştır; I doğrudur."}))

S.append(Q("XI. yüzyılda Büyük Selçuklu veziri Nizamülmülk, Bağdat başta olmak üzere pek çok şehirde Nizamiye Medreselerini kurdurmuştur.\n\nNizamiye Medreseleri ile ilgili aşağıdakilerden hangisi söylenemez?",
           ["Yalnızca hükümdar ailesinin çocuklarına eğitim vermiştir.", "Öğrencilere burs ve barınma imkânı sağlamıştır.", "Düzenli eğitim veren kurumlar olarak sonraki medreselere örnek olmuştur.", "Eğitime devlet desteği verildiğini göstermektedir."], "A", "orta", "Tip3a", "olumsuz + bilgi", "metin", None, "a",
           "Nizamiye Medreseleri devlet desteğiyle düzenli eğitim veren kurumlardır.", "Nizamiye Medreselerinde yetenekli öğrenciler burs ve barınma imkânıyla okumuştur; eğitim yalnızca hükümdar ailesine yönelik değildir. Cevap A.",
           {"B": "Öğrencilere burs ve barınma imkânı sağlanmıştır.", "C": "Nizamiye Medreseleri sonraki medreselere örnek olmuştur.", "D": "Bu medreseler devlet desteğiyle kurulmuştur."}, kok_tipi="olumsuz"))

G[f"{T}_09"] = balonlar([("Ayşe", "Müze gezisinde gördüğüm usturlabı hangi alanın panosuna asacağıma karar veremedim.", dict(kiz=True, giysi=PAL[4], sac=1))])
S.append(Q("Görselde Ayşe, sınıf panosu için bir karar vermeye çalışmaktadır. Panoda eğitim, bilim, hukuk, sanat ve mimari alanları vardır.\n\nAyşe için en uygun karar ve gerekçesi aşağıdakilerden hangisidir?",
           ["Bilim; çünkü usturlap yıldızların konumunu ve zamanı belirlemek için kullanılır.", "Hukuk; çünkü usturlap mahkemelerde karar vermek için kullanılır.", "Eğitim; çünkü usturlabın kullanımı medreselerde öğretilmiştir.", "Mimari; çünkü usturlap camilerin süslemesinde kullanılır."], "A", "orta", "Tip3k", "görselli + karar", "konuşma", f"gorseller/{T}_09.svg", "b",
           "Usturlap, astronomi çalışmalarında kullanılan bir bilim aracıdır.", "İslam bilginlerinin geliştirdiği usturlap; yıldızların konumunu, zamanı ve yönü belirlemede kullanılmıştır. Bu nedenle bilim alanına aittir. Cevap A.",
           {"B": "Usturlabın hukukla ilgili bir kullanımı yoktur.", "C": "Usturlap medreselerde öğretilse de bir gözlem ve ölçüm aracıdır; en uygun alan bilimdir.", "D": "Usturlap bir süsleme öğesi değildir."}, cizim=cz("konuşma balonu", "Ayşe'nin kararı", "kod (svg)")))

S.append(Q("Çin'de bulunan kâğıdın üretimi VIII. yüzyılda İslam dünyasında başlamış ve hızla yaygınlaşmıştır. Kâğıt, parşömene göre çok daha ucuz ve kolay üretilen bir yazı malzemesiydi.\n\nKâğıt üretimi bu şekilde yayılmasaydı aşağıdakilerden hangisi beklenirdi?",
           ["Kitapların çoğaltılması ve bilginin yayılması daha yavaş olurdu.", "Bilginler eserlerini yazmayı tamamen bırakırdı.", "Avrupa'da hiçbir zaman yazı kullanılmazdı.", "Ticaret yolları tamamen kapanırdı."], "A", "orta", "Tip3c", "bağlam + varsayım", "metin", None, "c",
           "Ucuz ve kolay üretilen kâğıt, kitapların çoğalmasını ve bilginin yayılmasını kolaylaştırmıştır.", "Kâğıt olmasaydı pahalı parşömen kullanılmaya devam edilir, kitaplar daha az çoğaltılır ve bilgi daha yavaş yayılırdı. Cevap A.",
           {"B": "Bilginler parşömen gibi başka malzemeleri de kullanabilirdi.", "C": "Avrupa'da kâğıttan önce de yazı kullanılıyordu.", "D": "Ticaret yolları kâğıda bağlı değildi."}))

S.append(Q("XII. yüzyılda İspanya'daki Tuleytula (Toledo) şehrinde, İslam bilginlerinin Arapça yazdığı pek çok bilim kitabı Latinceye çevrilmiştir.\n\nBu çevirilerin insanlığın ortak mirasına katkısını en iyi açıklayan ifade aşağıdakilerden hangisidir?",
           ["Eski Yunan'dan gelen ve İslam bilginlerince geliştirilen bilgiler Avrupa'ya ulaşmış, oradaki bilimsel gelişmelere katkı sağlamıştır.", "Çeviriler sonucunda Avrupa'da Latince tamamen unutulmuş, bütün bilim kitapları bundan sonra yalnızca Arapça dilinde yazılmaya başlanmıştır.", "Çeviriler sayesinde Avrupalılar Arapçayı öğrenmiş, ancak çevrilen kitaplar daha çok dil eğitiminde kullanıldığı için bilime katkısı sınırlı kalmıştır.", "Çeviriler sayesinde Avrupa'da ilk kez kâğıt üretilmiş, ancak bilim kitaplarına olan ilgi azalmıştır."], "A", "zor", "Tip3f", "uzun şıklı + bağlam", "metin", None, "c",
           "Endülüs ve Sicilya gibi bölgeler, İslam medeniyetindeki bilgilerin Avrupa'ya aktarıldığı köprülerdir.", "Arapça bilim kitaplarının Latinceye çevrilmesiyle İslam bilginlerinin geliştirdiği matematik, tıp ve astronomi bilgileri Avrupa'ya ulaşmış ve oradaki bilimsel gelişmeleri etkilemiştir. Cevap A.",
           {"B": "Latince Avrupa'da bilim dili olarak kullanılmaya devam etmiştir.", "C": "Çevrilen kitaplar matematik, tıp ve astronomi kitaplarıdır; Avrupa'da bilim eğitiminde okutulmuştur.", "D": "Çeviriler bilime olan ilgiyi artırmıştır; kâğıt üretimi ayrıca yayılmıştır."}))

S.append(Q("İslam medeniyetinde hastaların tedavi edildiği, aynı zamanda tıp eğitiminin de verildiği hastanelere verilen ad aşağıdakilerden hangisidir?",
           ["Darüşşifa", "Kervansaray", "Rasathane", "Kütüphane"], "A", "kolay", "Tip4a", "bağlam + kavram", "metin", None, "a",
           "Darüşşifa (bimarhane), İslam medeniyetinde hastane olarak kullanılan yapıdır.", "Hastaların tedavi edildiği ve tıp eğitiminin verildiği yapılara darüşşifa ya da bimarhane denir. Cevap A.",
           {"B": "Kervansaray yolcuların konakladığı yapıdır.", "C": "Rasathane gök cisimlerinin gözlendiği yerdir.", "D": "Kütüphane kitapların korunduğu ve okunduğu yerdir."}))

G[f"{T}_13"] = sutun_grafik("Bir kütüphanedeki çeviri eserlerin dilleri (temsilî)", ["Yunanca", "Farsça", "Sanskritçe", "Süryanice"], [18, 9, 6, 8], eksen="Eser sayısı", ymax=20, adim=2, deger_yaz=True)
S.append(Q("Grafikte bir kütüphanedeki çeviri eserlerin hangi dillerden Arapçaya çevrildiği gösterilmiştir.\n\nGrafiğe göre aşağıdakilerden hangisi söylenebilir?",
           ["Yunancadan çevrilen eser sayısı, Farsçadan çevrilenlerin iki katıdır.", "En az eser Süryaniceden çevrilmiştir.", "Kütüphanede toplam 40 çeviri eser vardır.", "Sanskritçeden çevrilen eserler Süryaniceden çevrilenlerden fazladır."], "A", "orta", "Tip5a", "grafikli + yorum", "grafik", f"gorseller/{T}_13.svg", "c",
           "Grafikteki değerler karşılaştırılarak doğru yorum yapılır.", "Yunancadan 18, Farsçadan 9 eser çevrilmiştir; 18, 9'un iki katıdır. Cevap A.",
           {"B": "En az eser 6 ile Sanskritçeden çevrilmiştir.", "C": "Toplam 18 + 9 + 6 + 8 = 41'dir.", "D": "Sanskritçe 6, Süryanice 8'dir."}, cizim=cz("sütun grafik", "Çeviri dilleri", "kod (svg)")))

G[f"{T}_14"] = akis([("1", "Semerkant"), ("2", "Bağdat"), ("3", "?"), ("4", "Endülüs (İspanya)")], yon='yatay')
S.append(Q("Görseldeki akışta kâğıt üretiminin İslam dünyasında batıya doğru yayıldığı merkezlerden bazıları sırayla gösterilmiştir. Üçüncü kutu boş bırakılmıştır.\n\nBoş kutuya aşağıdakilerden hangisi yazılmalıdır?",
           ["Kahire (Mısır)", "Paris (Fransa)", "Buhara (Orta Asya)", "Şam (Suriye)"], "A", "orta", "Tip3i", "görselli + sıralama", "şema", f"gorseller/{T}_14.svg", "b",
           "Kâğıt Semerkant'tan Bağdat'a, oradan Mısır ve Kuzey Afrika üzerinden Endülüs'e ulaşmıştır.", "Kâğıt Bağdat'tan sonra Mısır'a (Kahire), oradan Kuzey Afrika üzerinden Endülüs'e geçmiştir. Paris, Endülüs'ten sonra gelir. Cevap A.",
           {"B": "Paris, kâğıdın Endülüs'ten sonra ulaştığı Avrupa şehirlerindendir.", "C": "Buhara Orta Asya'dadır; Semerkant'ın yakınındadır, batıya giden yolun sonraki durağı değildir.", "D": "Şam da kâğıt üretilen bir merkezdir, ancak Endülüs'e giden yol Mısır ve Kuzey Afrika üzerinden geçer; akışta Bağdat ile Endülüs arasındaki durak Kahire'dir."}, cizim=cz("akış", "Kâğıdın yolu", "kod (svg)")))

anahtar_s(S, 3201, {6: "C"})
yaz_set(KAZ, T, BAS + "Test 01", OC, S, G)
