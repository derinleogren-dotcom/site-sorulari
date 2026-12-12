from s6_1_3_ortak import *
G = {}; S = []; T = "T02"

G[f"{T}_01"] = vv("V02")
S.append(Q("Görselde bir şehirde araçların art arda dizilerek beklediği ve çevreye gürültü yaydığı bir trafik sıkışıklığı gösterilmiştir.\n\nBu sorunun şehirde yaşayanlar üzerindeki olası sonucu aşağıdakilerden hangisidir?",
           ["Yolda geçen sürenin uzaması ve gürültünün artması", "Toplu taşıma kullanan kişi sayısının azalması", "İnsanların işe daha erken ve dinlenmiş varması", "Egzoz gazlarının azalarak havanın temizlenmesi"], "A", "kolay", "Tip3j", "görselli + sonuç", "resim", f"gorseller/{T}_01.svg", "a",
           "Toplumsal sorunların insanların günlük hayatına etkileri vardır.", "Araçlar yolda uzun süre beklemekte, gürültü çizgileri de çevreye yayılan sesi göstermektedir. Trafik sıkışıklığı zaman kaybına ve gürültüye yol açar. Cevap A.",
           {"B": "Sıkışıklık toplu taşıma kullanımını azaltmaz; tersine onu çekici kılabilir.", "C": "Sıkışıklık yolculuğu uzatır ve yorar.", "D": "Bekleyen araçlar egzoz gazını artırır."}, cizim=cz("sahne", "Trafik sıkışıklığı (V02)")))

G[f"{T}_02"] = vv("V03", bant={0: "Önce", 1: "Sonra"})
S.append(Q("Görselde bir parkın yapılan düzenlemeden önceki ve sonraki hâli gösterilmiştir.\n\nParkta yapılan düzenleme aşağıdaki sorunlardan hangisine yönelik bir çözümdür?",
           ["Çöplerin gelişigüzel bırakılması", "Parkta oturma yeri olmaması", "Parkın aydınlatmasının yetersiz olması", "Parkta ağaç bulunmaması"], "A", "kolay", "Tip3b", "görselli + çıkarım", "resim", f"gorseller/{T}_02.svg", "c",
           "Çözüm önerisi, fark edilen soruna yönelik olmalıdır.", "Önceki hâlde çöp torbaları yere bırakılmıştır. Sonraki hâlde ayrı renkte geri dönüşüm kutuları konmuş, çöpler ortadan kalkmıştır. Cevap A.",
           {"B": "Bank iki hâlde de vardır.", "C": "Aydınlatma direği iki hâlde de vardır.", "D": "Ağaçlar iki hâlde de vardır."}, cizim=cz("önce/sonra", "Çöplü park → düzenli park (V03)")))

G[f"{T}_03"] = vv("V07", bant={i: f"{i + 1}. adım" for i in range(5)})
S.append(Q("Görselde bir toplumsal sorunu çözmek için izlenebilecek beş adım simgelerle gösterilmiştir: büyüteç sorunu fark etmeyi, konuşma balonu tartışmayı, ampul çözüm üretmeyi, sandık oylamayı, fidan seçilen çözümü uygulamayı simgeler.\n\nOkul meclisi, okul önündeki trafik sorunu için çalışmaktadır. Meclis üyeleri \"hız kesici yapılması\", \"okul geçidinde görevli bulunması\" ve \"servislerin arka kapıdan girmesi\" gibi yeni fikirler ortaya koymuştur.\n\nMeclisin yaptığı bu çalışma akıştaki hangi adıma karşılık gelir?",
           ["3. adım", "1. adım", "4. adım", "5. adım"], "A", "orta", "Tip4b", "görselli + yorum", "şema", f"gorseller/{T}_03.svg", "c",
           "Sorun fark edilip tartışıldıktan sonra çözüm önerileri üretilir.", "Meclis üyeleri soruna yönelik yeni fikirler üretmiştir. Bu, ampul simgesiyle gösterilen çözüm üretme adımıdır; 3. adımdır. Cevap A.",
           {"B": "1. adım (büyüteç) sorunu fark etmektir.", "C": "4. adım (sandık) önerileri oylamaktır.", "D": "5. adım (fidan) seçilen çözümü uygulamaktır."}, cizim=cz("akış", "Beş adım (V07)")))

G[f"{T}_04"] = vv("V10")
S.append(Q("Bir okulda \"Okulumuzu daha çevreci yapalım\" konusunda öğrencilerin önerileri oylanmıştır. Görseldeki çetele tablosunda satırlar yukarıdan aşağıya geri dönüşüm, bisikletle gelme, toplu taşıma kullanma ve ağaç dikme önerilerini göstermektedir.\n\nBu oylamada toplam kaç oy kullanılmış ve hangi öneri en çok oyu almıştır?",
           ["32 oy · Geri dönüşüm", "32 oy · Toplu taşıma", "30 oy · Geri dönüşüm", "28 oy · Bisikletle gelme"], "A", "orta", "Tip5c", "tablolu + işlem", "tablo", f"gorseller/{T}_04.svg", "ç",
           "Çözüm önerileri arasında karar verilirken oylama yapılabilir.", "Çeteleler 12, 7, 9 ve 4'tür. 12 + 7 + 9 + 4 = 32 oy kullanılmıştır. En çok oyu 12 ile geri dönüşüm almıştır. Cevap A.",
           {"B": "Toplu taşıma 9 oyla ikincidir.", "C": "Toplam yanlış hesaplanmıştır.", "D": "Toplam ve kazanan öneri yanlıştır."}, cizim=cz("çetele", "Oylama çetelesi (V10)")))

G[f"{T}_05"] = karsilastir(("1. grubun gördüğü nedenler", ["Evcil hayvanların sokağa bırakılması", "Kısırlaştırmanın yetersiz olması"]), ("2. grubun gördüğü nedenler", ["Barınakların az olması", "Hayvanların düzenli beslenmemesi"]))
S.append(Q("Bir sınıfta sahipsiz sokak hayvanları sorununun nedenleri tartışılmıştır. Görselde iki grubun belirttiği nedenler verilmiştir.\n\nİki grubun görüşleri birlikte dikkate alınarak hazırlanmış en kapsamlı çözüm önerisi aşağıdakilerden hangisidir?",
           ["Hayvan sahiplerini bilinçlendirmek, kısırlaştırma yapmak, barınakları artırmak ve mama noktaları kurmak", "Barınak sayısını artırmak ve mahallelere mama noktaları kurmak", "Hayvan sahiplerini bilinçlendirmek, kısırlaştırmayı artırmak ve sahiplendirme günleri düzenlemek", "Sokaklara mama kapları koymak ve başka hiçbir şey yapmamak"], "A", "orta", "Tip3d", "görselli + uzlaşma", "kart", f"gorseller/{T}_05.svg", "ç",
           "Farklı görüşler dikkate alınarak düzenlenen öneriler sorunun daha çok nedenine çözüm getirir.", "Doğru seçenek birinci grubun iki nedenine (bilinçlendirme, kısırlaştırma) ve ikinci grubun iki nedenine (barınak, beslenme) birlikte çözüm getirir. Cevap A.",
           {"B": "Yalnızca ikinci grubun nedenlerine yöneliktir.", "C": "Yalnızca birinci grubun nedenlerine yöneliktir.", "D": "Yalnızca beslenme nedenine yöneliktir."}, cizim=cz("karşılaştırma", "İki grubun nedenleri", "kod (svg)")))

G[f"{T}_06"] = sutun_grafik("Öğrenci meclisine gelen öneri sayısı", ["Kantin", "Bahçe", "Kütüphane", "Temizlik"], [24, 18, 9, 15], eksen="Öneri sayısı", ymax=30, adim=5, deger_yaz=True)
S.append(Q("Grafikte bir okulun öğrenci meclisine bir ayda gelen önerilerin konulara göre dağılımı verilmiştir. Meclis bu ay en çok öneri gelen iki konuyu ele almaya karar vermiştir.\n\nMeclisin bu ay ele alacağı konular hangileridir?",
           ["Kantin ve bahçe", "Kantin ve temizlik", "Bahçe ve kütüphane", "Temizlik ve kütüphane"], "A", "kolay", "Tip5d", "grafikli + öncelik", "grafik", f"gorseller/{T}_06.svg", "ç",
           "Öneriler önceliklendirilirken veriden yararlanılabilir.", "En çok öneri kantin (24) ve bahçe (18) konularında gelmiştir. Cevap A.",
           {"B": "Temizlik 15 öneriyle üçüncüdür.", "C": "Kütüphane 9 öneriyle en azdır.", "D": "Bunlar en az öneri gelen iki konudur."}, cizim=cz("sütun grafiği", "24-18-9-15", "kod (svg)")))

S.append(Q("Bir öğrenci, toplumsal sorunlara çözüm önerisi geliştirirken dikkat edilmesi gerekenleri şöyle sıralamıştır:\n\nI. Önerinin sorunun nedenine yönelik olması\nII. Önerinin uygulanabilir olması\nIII. Önerinin yalnızca öneriyi yapan kişinin işine yaraması\n\nBunlardan hangileri doğru birer ölçüttür?",
           ["Yalnız I", "I ve II", "I ve III", "I, II ve III"], "B", "kolay", "Tip1", "öncüllü + ölçüt", "metin", None, "c",
           "İyi bir çözüm önerisi sorunun nedenine yönelik, uygulanabilir ve toplumun yararına olmalıdır.", "Öneri sorunun nedenine yönelik ve uygulanabilir olmalıdır. Yalnızca öneriyi yapanın işine yarayan bir öneri toplumsal sorunu çözmez. Cevap B.",
           {"A": "Uygulanabilirlik de önemli bir ölçüttür.", "C": "III toplumun yararını gözetmez.", "D": "III doğru bir ölçüt değildir."}))

S.append(Q("Toplumsal sorunlar, toplumun birçok üyesini etkileyen ve birlikte çözülmesi gereken sorunlardır.\n\nAşağıdakilerden hangisi toplumsal bir sorun DEĞİLDİR?",
           ["Bir öğrencinin tuttuğu takımın maçı kaybetmesi", "Bir şehirde hava kirliliğinin artması", "Bir ilçede su kesintilerinin sık yaşanması", "Okul çevresinde yaya geçidi bulunmaması"], "A", "kolay", "Tip3a", "olumsuz + kavram", "metin", None, "a",
           "Kişisel durumlar toplumsal sorunlardan ayrılır.", "Tuttuğu takımın kaybetmesi kişiyi üzebilir ama toplumun birlikte çözmesi gereken bir sorun değildir. Diğerleri birçok insanı etkiler. Cevap A.",
           {"B": "Hava kirliliği bütün şehri etkiler.", "C": "Su kesintisi bütün ilçeyi etkiler.", "D": "Yaya geçidi olmaması bütün öğrencileri etkiler."}, kok_tipi="olumsuz"))

G[f"{T}_09"] = balonlar([("Elif", "Apartmanımızda gece 22.00'den sonra yüksek sesle müzik dinlenmemesi kuralını önce toplantıda konuşalım, sonra karara bağlayalım.", dict(kiz=True, giysi=PAL[2], sac=3))])
S.append(Q("Görselde Elif'in apartman toplantısında yaptığı öneri verilmiştir.\n\nElif önerisini savunmak için aşağıdaki gerekçelerden hangisini kullanırsa en etkili olur?",
           ["Gece gürültüsü çalışan ve okula giden komşuların uykusunu bozmaktadır.", "Benim önerim en iyisidir; bu yüzden kimse itiraz etmemelidir.", "Bu kuralı ben istediğim için herkes kabul etmelidir.", "Diğer komşular toplantılara zaten hiç öneri getirmemektedir."], "A", "orta", "Tip4d", "görselli + gerekçe", "konuşma", f"gorseller/{T}_09.svg", "d",
           "Bir öneri, herkesi ilgilendiren somut gerekçelerle savunulur.", "Gürültünün komşuların uykusunu bozması herkesi ilgilendiren somut bir gerekçedir. Diğer seçenekler gerekçe değil, dayatma ya da suçlamadır. Cevap A.",
           {"B": "Gerekçe sunmaz, dayatma yapar.", "C": "Kişisel istek gerekçe değildir.", "D": "Komşuları suçlar; öneriyi desteklemez."}, cizim=cz("konuşma balonu", "Elif'in önerisi", "kod (svg)")))

S.append(Q("Bir okulda öğrencilerin sorunlarını ve önerilerini yazıp attığı bir dilek-öneri kutusu bulunmaktadır.\n\nBu okulda dilek-öneri kutusu ya da benzeri bir yol olmasaydı aşağıdakilerden hangisinin yaşanması beklenirdi?",
           ["Öğrencilerin sorunlarını okul yönetimine iletmesinin zorlaşması", "Öğrencilerin önerilerinin daha hızlı uygulanması", "Okuldaki sorunların daha kolay fark edilmesi", "Öğrencilerin sorunlarını daha çok paylaşması"], "A", "orta", "Tip3c", "bağlam + varsayım", "metin", None, "a",
           "Sorunların çözülmesi için önce dile getirilip ilgililere iletilmesi gerekir.", "Dilek-öneri kutusu öğrencilerin sesini yönetime ulaştırır. Böyle bir yol olmasaydı sorunları iletmek zorlaşırdı. Cevap A.",
           {"B": "Öneriler iletilemezse uygulanamaz.", "C": "Sorunlar daha zor fark edilirdi.", "D": "Paylaşma yolu azalırdı."}))

S.append(Q("Bir köyde yaz aylarında tarla sulamak için yeterli su bulunamamaktadır. Köy toplantısında bazı köylüler yeni kuyu açılmasını, bazıları damla sulamaya geçilmesini, bazıları da yağmur suyunun depolarda toplanmasını önermiştir. Uzun bir konuşmanın sonunda damla sulamaya geçilmesine ve yağmur suyu depoları kurulmasına karar verilmiştir.\n\nVerilen karar aşağıdakilerden hangisini göstermektedir?",
           ["Farklı öneriler birlikte değerlendirilerek birden çok görüşü içeren ortak bir çözüm üretilmiştir.", "Toplantıda yalnızca bir kişinin önerisi dinlenmiş ve diğer öneriler hiç konuşulmamıştır.", "Köylüler yalnızca damla sulama önerisini kabul etmiş ve diğer bütün önerileri reddetmiştir.", "Karar, köylülere hiç danışılmadan köy dışındaki bir kurum tarafından tek başına verilmiştir."], "A", "zor", "Tip3f", "uzun şıklı + bağlam", "metin", None, "ç",
           "Müzakerede farklı öneriler birleştirilerek ortak bir çözüme ulaşılabilir.", "Damla sulama ve yağmur suyu toplama önerileri birlikte kabul edilmiştir. Bu, farklı görüşlerin birleştirildiği ortak bir çözümdür. Cevap A.",
           {"B": "İki farklı öneri birlikte kabul edilmiştir.", "C": "Yağmur suyu depoları önerisi de kabul edilmiştir.", "D": "Karar köy toplantısında verilmiştir."}))

S.append(Q("Bir öğrenci, okul bahçesine bisiklet park yeri yapılması önerisini okul meclisinde sunarken \"Okula bisikletle gelen 40 öğrenci var ve bisikletler şu anda duvar diplerine bırakıldığı için hem zarar görüyor hem de yolu kapatıyor.\" demiştir.\n\nÖğrencinin bu konuşmada yaptığı aşağıdakilerden hangisidir?",
           ["Önerisini kanıta dayalı gerekçelerle savunmak", "Sorunun var olmadığını göstermek", "Önerisinden vazgeçerek uzlaşmak", "Oylama sonucunu açıklamak"], "A", "orta", "Tip4a", "bağlam + kavram", "metin", None, "d",
           "Bir öneri sayılar ve somut durumlarla desteklenerek savunulur.", "Öğrenci bisikletle gelen öğrenci sayısını ve bisikletlerin zarar görmesini gerekçe olarak sunmuştur. Bu, önerisini kanıtlarla savunmaktır. Cevap A.",
           {"B": "Öğrenci sorunu açıkça anlatmaktadır.", "C": "Önerisinden vazgeçmemiştir.", "D": "Konuşmada oylamadan söz edilmez."}))

G[f"{T}_13"] = kartlar([("1", "Mahalle sakinleri, belediyenin verdiği eldiven ve torbalarla parkı birlikte temizledi.", {}), ("2", "Öğrenci meclisi, kantin fiyatlarını okul-aile birliğiyle görüşerek düzenledi.", {}), ("3", "Köylüler, sulama sorunu için ortak bir su deposunu birlikte kurdu.", {})], sutun=3, numara=False, baslik="Çözülen sorunlar")
S.append(Q("Görselde farklı yerlerde çözülen üç sorun verilmiştir.\n\nBu örneklerin ortak özelliği aşağıdakilerden hangisidir?",
           ["Sorunların ilgili kişilerin iş birliğiyle çözülmesi", "Sorunların yalnızca bir kişinin çabasıyla çözülmesi", "Sorunların yalnızca okullarda ortaya çıkması", "Sorunların para harcanmadan hiç çözülememesi"], "A", "orta", "Tip3l", "görselli + genelleme", "kart", f"gorseller/{T}_13.svg", "c",
           "Toplumsal sorunlar iş birliğiyle daha kolay çözülür.", "Parkı sakinler ve belediye, kantin sorununu meclis ve okul-aile birliği, su sorununu köylüler birlikte çözmüştür. Cevap A.",
           {"B": "Her örnekte birden çok kişi ya da kurum vardır.", "C": "Park ve köy örnekleri okul dışındadır.", "D": "Sorunlar çözülmüştür."}, cizim=cz("kartlar", "Üç çözüm", "kod (svg)")))

G[f"{T}_14"] = kavram("Trafik sorunu", [("Neden", "Araçların çoğalması"), ("Sonuç", "Zaman kaybı"), ("Çözüm", "?")])
S.append(Q("Görseldeki kavram haritasında trafik sorununun bir nedeni (araçların çoğalması), bir sonucu ve bir çözümü yazılacaktır. Çözüm dalı boş bırakılmıştır.\n\nBu dala aşağıdakilerden hangisi yazılmalıdır?",
           ["Toplu taşımanın yaygınlaştırılması", "Hava kirliliğinin artması", "Yolların dar olması", "Gürültünün artması"], "A", "kolay", "Tip3g", "görselli + sınıflama", "şema", f"gorseller/{T}_14.svg", "c",
           "Bir sorunun nedeni, sonucu ve çözümü birbirinden ayırt edilmelidir.", "Toplu taşımanın yaygınlaştırılması özel araç sayısını azaltır; bir çözüm önerisidir. Cevap A.",
           {"B": "Hava kirliliği trafik sorununun sonucudur.", "C": "Yolların dar olması bir nedendir.", "D": "Gürültü bir sonuçtur."}, cizim=cz("kavram haritası", "Trafik sorunu", "kod (svg)")))

anahtar(S, "CADBCDBADCBDAC")
yaz_set(KAZ, T, BAS + "Test 02", OC, S, G)
