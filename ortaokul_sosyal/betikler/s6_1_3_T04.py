from s6_1_3_ortak import *
G = {}; S = []; T = "T04"

G[f"{T}_01"] = vv("V02")
S.append(Q("Görselde bir şehirde yaşanan trafik sıkışıklığı gösterilmiştir. Bu sorunun nedeni hakkında iki öğrenci şunları söylemiştir:\n\nSelin: \"Otobüs seferleri az olduğu için insanlar kendi araçlarını kullanıyor.\"\nKaan: \"İnsanlar kısa mesafelere bile yürümek yerine araçla gidiyor.\"\n\nBu iki görüşle ilgili aşağıdakilerden hangisi söylenebilir?",
           ["İki öğrenci aynı sorunun farklı nedenlerini öne çıkarmıştır.", "İki öğrenci de trafik sıkışıklığının olmadığını düşünmektedir.", "Selin sorunun nedenini insanların yürümemesine bağlamıştır.", "Kaan sorunun nedenini otobüs seferlerinin azlığına bağlamıştır."], "A", "orta", "Tip3h", "görselli + bakış açısı", "resim", f"gorseller/{T}_01.svg", "b",
           "Aynı toplumsal sorunun nedenlerine farklı bakış açılarından bakılabilir.", "Selin toplu taşımanın yetersizliğini, Kaan insanların kısa mesafede araç kullanmasını neden olarak göstermiştir. Aynı sorunun farklı nedenleri öne çıkarılmıştır. Cevap A.",
           {"B": "İkisi de sorunun nedenini açıklamaktadır.", "C": "Bu görüş Kaan'a aittir.", "D": "Bu görüş Selin'e aittir."}, cizim=cz("sahne", "Trafik sıkışıklığı (V02)")))

G[f"{T}_02"] = v06()
S.append(Q("Grafikte bir mahallede yapılan ankette sakinlerin belirttiği sorunlar gösterilmiştir. Simgeler yukarıdan aşağıya çöp, trafik, gürültü, sokak hayvanları ve park eksikliği sorunlarını göstermektedir.\n\nÇöp sorununu belirten kişi sayısı, gürültü sorununu belirtenlerin kaç katıdır?",
           ["2 katı", "3 katı", "4 katı", "Eşittir"], "A", "orta", "Tip5c", "grafikli + işlem", "grafik", f"gorseller/{T}_02.svg", "a",
           "Grafikteki veriler karşılaştırılarak sorunların büyüklüğü değerlendirilir.", "Çöp sorununu 18, gürültü sorununu 9 kişi belirtmiştir. 18, 9'un 2 katıdır. Cevap A.",
           {"B": "3 kat için gürültü 6 olmalıydı.", "C": "4 kat için gürültü 4,5 olmalıydı.", "D": "Çubukların uzunlukları farklıdır."}, cizim=cz("yatay çubuk", "Mahalle anketi (V06)")))

G[f"{T}_03"] = vv("V08", bant={0: "Dilek-Öneri Kutusu", 1: ["1. Kantin", "çok pahalı."], 2: ["2. Bahçe", "çok kirli."], 3: ["3. Sınıflara geri", "dönüşüm kutusu", "konsun."], 4: ["4. Teneffüsler", "çok kısa."]})
S.append(Q("Görselde bir okulun dilek-öneri kutusundan çıkan dört kart gösterilmiştir. Kartlardan bazıları yalnızca bir sorunu dile getirmekte, bazıları ise bir çözüm önermektedir.\n\nHangi kart bir çözüm önerisi içermektedir?",
           ["3", "1", "2", "4"], "A", "kolay", "Tip4d", "görselli + ayırt etme", "belge", f"gorseller/{T}_03.svg", "c",
           "Bir sorunu dile getirmek ile çözüm önermek farklıdır.", "3. kart sınıflara geri dönüşüm kutusu konmasını önermektedir; bu bir çözüm önerisidir. Diğer kartlar yalnızca sorunu belirtir. Cevap A.",
           {"B": "Kantinin pahalı olduğu yalnızca bir sorundur.", "C": "Bahçenin kirli olduğu yalnızca bir sorundur.", "D": "Teneffüslerin kısa olduğu yalnızca bir sorundur."}, cizim=cz("belge", "Dilek-öneri kartları (V08)")))

G[f"{T}_04"] = vv("V11", isaret={0: "1", 1: "2", 2: "3", 3: "4", 4: "5"})
S.append(Q("Görselde bir mahallenin krokisi verilmiştir. Krokide okul, park, market, apartman, hastane ve cami ile yollar gösterilmiş, bazı yerler numaralandırılmıştır.\n\nKrokinin sağ üst köşesindeki ok kuzey yönünü göstermektedir. Hastanede yatan hastalar, hastanenin kuzeyindeki ağaçlık parkta akşamları yapılan etkinliklerin gürültüsünden şikâyet etmektedir.\n\nŞikâyet edilen alan hangi numarayla gösterilmiştir?",
           ["2", "1", "3", "5"], "A", "kolay", "Tip2b", "görselli + kroki", "harita", f"gorseller/{T}_04.svg", "a",
           "Toplumsal sorunlar yaşanılan çevre incelenerek fark edilir.", "Hastane krokinin alt sırasında ortadadır. Kuzey yukarıyı gösterdiğine göre hastanenin hemen kuzeyinde park bulunur; park 2 numarayla gösterilmiştir. Cevap A.",
           {"B": "1 numara hastanenin batısındaki yoldadır.", "C": "3 numara hastanenin kuzeydoğusundaki kavşaktadır.", "D": "5 numara hastanenin doğusundaki camidedir."}, cizim=cz("kroki", "Mahalle krokisi (V11)")))

G[f"{T}_05"] = balonlar([("Ahmet Bey", "Mahallede araçlar yola park ediliyor; boş arsaya otopark yapılsın.", dict(yetiskin=True, giysi=PAL[0], sac=1)),
                         ("Ayşe Hanım", "Çocukların oynayacak yeri yok; arsaya park yapılsın.", dict(kiz=True, yetiskin=True, giysi=PAL[1], sac=2)),
                         ("Fatma Teyze", "Akşamları oturacak gölgeli bir yer de olsa iyi olur.", dict(kiz=True, yetiskin=True, gozluk=True, giysi=PAL[2], sac=3))])
S.append(Q("Görselde mahalledeki boş arsanın nasıl kullanılacağı hakkında üç komşunun görüşü verilmiştir.\n\nÜç görüşü birlikte dikkate alan öneri aşağıdakilerden hangisidir?",
           ["Arsanın bir bölümüne otopark, diğer bölümüne oyun alanı ve ağaçlı oturma yerleri yapılması", "Arsaya otopark yapılması ve otopark gelirinin mahalle bütçesine aktarılması", "Arsanın tamamına çocuk oyun alanı ve spor aletleri yapılması", "Arsanın hiçbir düzenleme yapılmadan boş bırakılması"], "A", "orta", "Tip3d", "görselli + uzlaşma", "konuşma", f"gorseller/{T}_05.svg", "ç",
           "Farklı görüşleri dikkate alan öneriler daha çok kişinin ihtiyacını karşılar.", "Otopark Ahmet Bey'in, oyun alanı Ayşe Hanım'ın, ağaçlı oturma yerleri Fatma Teyze'nin isteğini karşılar. Cevap A.",
           {"B": "Yalnızca Ahmet Bey'in görüşünü dikkate alır.", "C": "Yalnızca Ayşe Hanım'ın görüşünü dikkate alır.", "D": "Hiçbir görüşü dikkate almaz."}, cizim=cz("konuşma balonları", "Üç komşu", "kod (svg)")))

G[f"{T}_06"] = sutun_grafik("Okulda aylık su tüketimi", ["Eylül", "Ekim", "Kasım", "Aralık"], [90, 100, 70, 65], eksen="Tüketim (ton)", ymax=120, adim=20, deger_yaz=True)
S.append(Q("Bir okulda kasım ayının başında bütün lavabolara sensörlü musluk takılmıştır. Grafikte okulun aylara göre su tüketimi verilmiştir.\n\nSensörlü musluk uygulamasının başka okullarda da yapılmasını savunan biri, grafikten hangi kanıtı kullanabilir?",
           ["Sensörlü musluklar takıldıktan sonra su tüketimi azalmıştır.", "Su tüketimi her ay bir önceki aydan fazla olmuştur.", "En çok su sensörlü muslukların takıldığı kasımda harcanmıştır.", "Su tüketimi dört ay boyunca hiç değişmemiştir."], "A", "orta", "Tip5a", "grafikli + kanıt", "grafik", f"gorseller/{T}_06.svg", "d",
           "Bir öneri, uygulamanın sonuçlarını gösteren verilerle savunulur.", "Ekimde 100 ton olan tüketim, musluklar takıldıktan sonra kasımda 70, aralıkta 65 tona düşmüştür. Cevap A.",
           {"B": "Kasım ve aralıkta tüketim azalmıştır.", "C": "En çok su ekimde harcanmıştır.", "D": "Tüketim aydan aya değişmiştir."}, cizim=cz("sütun grafiği", "90-100-70-65", "kod (svg)")))

S.append(Q("Mahallesindeki bir sorunu çözmek isteyen bir kişinin başvurabileceği yerler şunlardır:\n\nI. Muhtarlık\nII. Belediye\nIII. Bir futbol takımının taraftar grubu\n\nBunlardan hangileri toplumsal sorunların çözümü için başvurulabilecek kurumlardır?",
           ["Yalnız I", "I ve II", "II ve III", "I, II ve III"], "B", "kolay", "Tip1", "öncüllü + kurum", "metin", None, "c",
           "Toplumsal sorunlar için muhtarlık ve belediye gibi kurumlara başvurulabilir.", "Muhtarlık ve belediye mahalle ve şehir sorunlarıyla ilgilenen kurumlardır. Taraftar grubu bu sorunlarla ilgilenen bir kurum değildir. Cevap B.",
           {"A": "Belediye de başvurulabilecek bir kurumdur.", "C": "Taraftar grubu bir kurum değildir.", "D": "Taraftar grubu bir kurum değildir."}))

S.append(Q("Bir okulun kütüphanesinde kitap sayısı çok azdır. Öğrenciler bu soruna çözüm önerileri hazırlamaktadır.\n\nAşağıdakilerden hangisi bu soruna yönelik bir çözüm önerisi DEĞİLDİR?",
           ["Kütüphanenin kapısını teneffüslerde kilitli tutmak", "Okulda kitap bağışı kampanyası düzenlemek", "Belediye kütüphanesiyle kitap paylaşımı için iş birliği yapmak", "Okul-aile birliğinden yeni kitaplar için destek istemek"], "A", "kolay", "Tip3a", "olumsuz + çözüm", "metin", None, "c",
           "Çözüm önerisi sorunu azaltmaya yönelik olmalıdır.", "Kapıyı kilitlemek kitap sayısını artırmaz; öğrencilerin kitaplara ulaşmasını da zorlaştırır. Cevap A.",
           {"B": "Bağış kitap sayısını artırır.", "C": "İş birliği kitap çeşidini artırır.", "D": "Destek yeni kitap almayı sağlar."}, kok_tipi="olumsuz"))

G[f"{T}_09"] = kartlar([("Öğretmen", "Öğrenciler ekran başında çok vakit geçirdiği için kitap okumuyor.", {}), ("Veli", "Okulun ve mahallenin kütüphanesinde ilgi çekici kitap az.", {}), ("Öğrenci", "Ödevler çok olduğu için okumaya zaman kalmıyor.", {})], sutun=3, numara=False, baslik="Gençler neden az kitap okuyor?")
S.append(Q("Görselde gençlerin az kitap okuması sorununun nedeni hakkında üç kişinin görüşü verilmiştir.\n\nBu görüşlerden çıkarılabilecek en doğru sonuç aşağıdakilerden hangisidir?",
           ["Bir sorunun nedenleri farklı kişilerce farklı değerlendirilebilir.", "Sorunun tek bir nedeni vardır ve herkes bu konuda hemfikirdir.", "Görüş bildirenlerin hiçbiri ortada bir sorun olduğunu kabul etmemektedir.", "Sorunun nedeni yalnızca öğrencilerin ödevlerinin çok olmasıdır."], "A", "orta", "Tip3l", "görselli + genelleme", "kart", f"gorseller/{T}_09.svg", "b",
           "Toplumsal sorunların nedenleri farklı bakış açılarıyla değerlendirilebilir.", "Öğretmen ekran süresini, veli kitap azlığını, öğrenci ödev yoğunluğunu neden olarak görmektedir. Aynı sorunun nedenleri farklı değerlendirilmiştir. Cevap A.",
           {"B": "Üç farklı neden söylenmiştir.", "C": "Hepsi sorunun varlığını kabul eder.", "D": "Bu yalnızca öğrencinin görüşüdür."}, cizim=cz("kartlar", "Üç bakış açısı", "kod (svg)")))

S.append(Q("Bir okulda öğrenci meclisi kararlarını üyelerin oylarıyla almaktadır.\n\nBu mecliste kararlar oylama yapılmadan yalnızca meclis başkanı tarafından verilseydi aşağıdakilerden hangisinin yaşanması beklenirdi?",
           ["Farklı görüşlerin kararlara yansımasının azalması", "Meclis üyelerinin kararlara daha çok katılması", "Kararların bütün öğrencilerce daha çok benimsenmesi", "Mecliste daha çok görüşün dile getirilmesi"], "A", "orta", "Tip3c", "bağlam + varsayım", "metin", None, "ç",
           "Oylama ve müzakere farklı görüşlerin kararlara yansımasını sağlar.", "Kararı tek kişi verirse diğer üyelerin görüşleri dikkate alınmaz; farklı görüşlerin kararlara yansıması azalır. Cevap A.",
           {"B": "Üyeler karara katılamaz.", "C": "Görüşü alınmayanlar kararı daha az benimser.", "D": "Görüş bildirmenin anlamı azalır."}))

S.append(Q("Bir sahil kasabasında plajlar yaz aylarında çok kirlenmektedir. Balıkçılar denize atılan plastiklerin ağlarına takıldığını, otel sahipleri turistlerin azaldığını, belediye ise temizlik için yeterli personeli olmadığını söylemiştir. Yapılan toplantıda gönüllü temizlik günleri düzenlenmesine, plaja ayrıştırılmış çöp kutuları konmasına ve otellerin temizlik masrafına katkı vermesine karar verilmiştir.\n\nBu toplantıyla ilgili aşağıdakilerden hangisi söylenebilir?",
           ["Sorundan farklı biçimlerde etkilenen tarafların görüşleri dinlenerek iş birliğine dayalı bir çözüm bulunmuştur.", "Sorunun çözümü yalnızca belediyeye bırakılmış ve diğer taraflardan hiçbir katkı beklenmemiştir.", "Toplantıda yalnızca balıkçıların görüşü dinlenmiş ve onların önerisi değiştirilmeden kabul edilmiştir.", "Toplantıda bütün tarafların görüşü dinlenmiş ama temizlik masrafının tamamı yine yalnızca belediyeye bırakılmıştır."], "A", "zor", "Tip3f", "uzun şıklı + bağlam", "metin", None, "ç",
           "Farklı tarafların katkısıyla üretilen çözümler daha uygulanabilir olur.", "Balıkçılar, otel sahipleri ve belediye görüşlerini söylemiş; gönüllüler, oteller ve belediye birlikte çalışacak biçimde karar alınmıştır. Cevap A.",
           {"B": "Oteller ve gönüllüler de katkı verecektir.", "C": "Üç tarafın görüşü dinlenmiştir.", "D": "Oteller de temizlik masrafına katkı verecektir."}))

S.append(Q("Toplumun birçok üyesini etkileyen ve çözümü için insanların, kurumların birlikte çaba göstermesini gerektiren durumlara ne ad verilir?",
           ["Toplumsal sorun", "Kişisel tercih", "Gelenek", "Görev"], "A", "kolay", "Tip4a", "bağlam + kavram", "metin", None, "a",
           "Toplumsal sorunlar birçok kişiyi etkiler ve birlikte çözülür.", "Birçok kişiyi etkileyen ve birlikte çözülmesi gereken durumlar toplumsal sorunlardır. Cevap A.",
           {"B": "Kişisel tercih bir kişinin kendi seçimidir.", "C": "Gelenek, kuşaktan kuşağa aktarılan alışkanlıklardır.", "D": "Görev, bir kişinin yapmakla yükümlü olduğu iştir."}))

G[f"{T}_13"] = akis([("Neden", "Atıklar nehre bırakılıyor."), ("Sonuç 1", "?"), ("Sonuç 2", "Balıkçıların geçimi zorlaşıyor.")], yon='yatay')
S.append(Q("Görseldeki akışta bir toplumsal sorunun neden ve sonuçları gösterilmiştir. Akışın ortasındaki kutu boş bırakılmıştır.\n\nBoş kutuya aşağıdakilerden hangisi yazılmalıdır?",
           ["Nehirdeki balıklar azalıyor.", "Fabrikalara yeni makineler alınıyor.", "Nehir kenarına ağaç dikiliyor.", "Balıkçılar daha çok balık tutuyor."], "A", "orta", "Tip3j", "görselli + neden-sonuç", "şema", f"gorseller/{T}_13.svg", "a",
           "Toplumsal sorunlarda bir sonuç başka bir sonuca yol açabilir.", "Atıklar nehri kirletince balıklar azalır; balık azalınca da balıkçıların geçimi zorlaşır. Cevap A.",
           {"B": "Makine alınması akışla ilgili değildir.", "C": "Ağaç dikmek bir çözümdür, sonuç değildir.", "D": "Balıklar azalınca daha az balık tutulur."}, cizim=cz("akış", "Neden-sonuç zinciri", "kod (svg)")))

G[f"{T}_14"] = tablo_svg(["Öneri", "Evet", "Hayır"], [["1. Bahçeye bank konsun", "18", "12"], ["2. Teneffüsler 5 dakika uzasın", "12", "18"], ["3. Kantinde fiyat listesi asılsın", "15", "15"]], genis=[560, 220, 220], ust="6/C sınıfı oylama sonuçları")
S.append(Q("Görselde bir sınıfta 30 öğrencinin katıldığı oylamanın sonuçları verilmiştir. Sınıfta şu kural uygulanmaktadır: \"Oyların yarısından fazlasını Evet olarak alan öneri kabul edilir.\"\n\nBu kurala göre hangi öneriler kabul edilmiştir?",
           ["Yalnız 1", "1 ve 3", "2 ve 3", "1, 2 ve 3"], "A", "orta", "Tip5b", "tablolu + kural", "tablo", f"gorseller/{T}_14.svg", "ç",
           "Ortak karar alırken önceden belirlenen kurallara uyulur.", "30 oyun yarısı 15'tir. Yarısından fazla, yani en az 16 evet oyu alan yalnızca 1. öneridir (18). 3. öneri tam yarı (15) almıştır; yarıdan fazla değildir. Cevap A.",
           {"B": "15 oy yarıdan fazla değildir.", "C": "2. öneri 12 evet oyu almıştır.", "D": "2 ve 3 kuralı karşılamaz."}, cizim=cz("tablo", "Oylama sonuçları", "kod (svg)")))

anahtar(S, "CBDABCBABDCADA")
yaz_set(KAZ, T, BAS + "Test 04", OC, S, G)
