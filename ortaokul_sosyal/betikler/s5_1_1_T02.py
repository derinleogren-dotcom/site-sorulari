import sys; sys.path.insert(0, '/home/claude/scripts')
from havuz_lib import *
OUT = sys.argv[1]
OC = "SB.5.1.1 Dâhil olduğu gruplar ve bu gruplardaki rolleri arasındaki ilişkileri çözümleyebilme"
G = {}; S = []

# 1 · K · B · Tip4b (sütunlu sınıflandırma)
G['T02_01'] = balonlar([('Ece', 'Ailemle her hafta sonu pikniğe gideriz.', dict(kiz=True, giysi=PAL[2])),
                        ('Kaan', 'Okulumuzun satranç kulübünde kulüp başkanıyım.', dict(giysi=PAL[0], sac=1)),
                        ('Nehir', 'Okul korosunda solist olarak şarkı söylüyorum.', dict(kiz=True, giysi=PAL[1], sac=2, ten=1)),
                        ('Baran', 'Mahallemizdeki kitap okuma grubuna bu ay katıldım.', dict(giysi=PAL[3], ten=2))], sutun=2)
S.append(Q("Sosyal bilgiler öğretmeni, öğrencilerinden kendilerini tek bir cümleyle tanıtmalarını istemiştir. Dört öğrencinin söyledikleri görseldeki konuşma balonlarında verilmiştir. Öğretmen, öğrencileri tanıtımlarında yalnızca bir grubu belirtenler ile hem bir grubu hem de o gruptaki rolünü belirtenler olarak iki kümeye ayırmıştır.\n\nÖğretmenin yaptığı ayırma aşağıdakilerin hangisinde doğru verilmiştir?",
           [["Ece", "Kaan, Nehir, Baran"], ["Ece, Baran", "Kaan, Nehir"], ["Kaan, Nehir", "Ece, Baran"], ["Baran", "Ece, Kaan, Nehir"]], "B", "kolay", "Tip4b", "görselli", "resim", "gorseller/T02_01.svg", "a",
           "Grup, ortak amaçla bir araya gelen topluluktur; rol, kişinin o gruptaki konumudur.",
           "Ece aile, Baran okuma grubu adını verir ama rol söylemez; Kaan başkan, Nehir solisttir. Cevap B.",
           {"A": "Baran rol belirtmemiştir.", "C": "Kümeler ters çevrilmiştir.", "D": "Ece rol belirtmemiştir."},
           sutun=["Yalnızca grup belirtenler", "Grup ve rol belirtenler"],
           cizim={"tur": "konuşma balonları", "tarif": "Dört öğrenci ve tanıtım cümleleri", "kaynak": "kod (svg)", "sizdirma": "yok"}, sur=2))

# 2 · K · tablo · Tip5
S.append(Q("Selin, bir hafta boyunca farklı ortamlarda yaptığı işleri tabloya yazmıştır.\n\nTablodaki bilgilere göre Selin'in dâhil olduğu bir grup ile bu gruptaki rolü aşağıdakilerin hangisinde doğru eşleştirilmiştir?",
           ["Sınıf – takım kaptanı", "Voleybol takımı – nöbetçi öğrenci", "Aile – gönüllü", "Voleybol takımı – takım kaptanı"], "D", "kolay", "Tip2c", "tablo", "tablo", None, "a",
           "Rol, kişinin bulunduğu grupta üstlendiği konumdur; her rol kendi grubuyla eşleşir.",
           "Çarşamba satırında Selin voleybol takımında kaptan olarak ısınmayı yönetir. Cevap D.",
           {"A": "Kaptanlık sınıfa değil takıma aittir.", "B": "Nöbetçilik sınıfta üstlenilir.", "C": "Gönüllülük mahalledeki gönüllü grubunda üstlenilir."},
           tablo={"baslik": ["Gün", "Selin'in yaptıkları"], "satirlar": [
               ["Pazartesi", "Sınıfının nöbetçisi olduğu için teneffüste pencereleri açar."],
               ["Çarşamba", "Okul voleybol takımının kaptanı olarak antrenmanda ısınma hareketlerini yönetir."],
               ["Cumartesi", "Babaannesini ziyaret eder ve ona ilaçlarını hatırlatır."],
               ["Pazar", "Mahalledeki gönüllü grubuyla parkı temizler, çöp poşetlerini dağıtır."]]}))

# 3 · K · görselli (zihin haritası) · Tip4
G['T02_03'] = kavram('Deniz', [('Aile', 'Rol: torun'), ('5/A sınıfı', 'Rol: nöbetçi'), ('?', 'Rol: kaleci'), ('İzci grubu', 'Rol: oba başı')], dict(kiz=True, giysi=PAL[1], sac=2))
S.append(Q("Deniz, dâhil olduğu grupları ve bu gruplardaki rollerini gösteren bir zihin haritası hazırlamıştır. Haritanın her dalına önce grubun adını, altına da o gruptaki rolünü yazmıştır. Ancak dallardan birinde grubun adını yazmayı unutmuş ve yerine soru işareti koymuştur.\n\nZihin haritasında soru işareti olan yere aşağıdakilerden hangisi yazılmalıdır?",
           ["Futbol takımı", "Okul korosu", "Satranç kulübü", "Kitap okuma kulübü"], "A", "kolay", "Tip4d", "görselli", "şema", "gorseller/T02_03.svg", "a",
           "Her rol belirli bir grubun içinde anlam kazanır.", "Kaleci rolü bir futbol takımında üstlenilir. Cevap A.",
           {"B": "Koroda solist ya da koro üyesi rolü olur.", "C": "Satranç kulübünde kaleci yoktur.", "D": "Kitap kulübünde kaleci rolü yoktur."},
           cizim={"tur": "zihin haritası", "tarif": "Deniz merkezde; dört dal, biri '?'", "kaynak": "kod (svg)", "sizdirma": "yok"}))

# 4 · K · sözel · Tip3
S.append(Q("Yusuf, okulunun satranç kulübüne bu yıl katılmıştır. Kulübün ilk toplantısında üyeler, turnuva hazırlıklarını düzenlemesi için Yusuf'u kulüp sekreteri seçmiştir. Yusuf artık turnuvaya katılacak öğrencilerin listesini tutmakta ve her toplantının notlarını yazmaktadır.\n\nBu durum aşağıdakilerden hangisine örnektir?",
           ["Kişinin aile içindeki rolünün değişmesine", "Bir grubun bütün üyelerinin aynı sorumlulukları paylaşmasına",
            "Kişinin dâhil olduğu bir gruptan ayrılmasına", "Kişinin yeni katıldığı bir grupta rol ve sorumluluk üstlenmesine"], "D", "kolay", "Tip3h", "bağlam", "metin", None, "a",
           "Yeni bir gruba katılan kişi o grupta rol ve sorumluluk üstlenebilir.", "Yusuf yeni katıldığı kulüpte sekreter rolünü ve sorumluluklarını üstlenmiştir. Cevap D.",
           {"A": "Olay okul kulübünde geçer.", "B": "Sekreterin sorumlulukları diğer üyelerden farklıdır.", "C": "Yusuf gruptan ayrılmamış, gruba katılmıştır."}))

# 5 · O · grafik · Tip5
G['T02_05'] = sutun_grafik('5/C sınıfında öğrencilerin kulüplerdeki rolleri', ['Kulüp başkanı', 'Kulüp sekreteri', 'Ekip sorumlusu', 'Üye'], [4, 4, 6, 16], ymax=18, adim=2)
S.append(Q("5/C sınıfında 30 öğrenci vardır ve her öğrenci okuldaki kulüplerden yalnızca birine üyedir. Rehber öğretmen, öğrencilerin dâhil oldukları kulüplerde hangi rolü üstlendiklerini sormuş ve sonuçları grafikte göstermiştir.\n\nGrafiğe göre aşağıdakilerden hangisi söylenebilir?",
           ["Öğrencilerin çoğu kulüplerinde üye rolündedir.", "Kulüp başkanı olan öğrenci sayısı ekip sorumlusu olanlardan fazladır.",
            "Sınıftaki öğrencilerin hepsi aynı kulübe üyedir.", "Kulüp sekreteri olan öğrenciler başka bir kulüpte üyedir."], "A", "orta", "Tip5c", "grafikli", "grafik", "gorseller/T02_05.svg", "b",
           "Grafikten okunan veriler grup içindeki rollerin dağılımını gösterir.", "30 öğrencinin 16'sı üye rolündedir; 16 > 15 olduğundan çoğunluktur. Cevap A.",
           {"B": "Başkan 4, ekip sorumlusu 6'dır.", "C": "Grafik hangi kulüp olduğunu göstermez.", "D": "Her öğrenci yalnızca bir kulüptedir."},
           cizim={"tur": "sütun grafiği", "tarif": "Kulüp rolleri: 4, 4, 6, 16", "kaynak": "kod (svg)", "sizdirma": "yok"}))

# 6 · O · B · Tip3i (sıralı eşleştirme, görsel)
G['T02_06'] = kartlar([('Ozan', 'Mahalle takımımızın maçlarından önce takım arkadaşlarımı toplar, hakemle takım adına konuşurum.', dict(giysi=PAL[0])),
                       ('Lale', 'Nöbet günümde teneffüste sınıfı havalandırır, tahtayı silerim.', dict(kiz=True, giysi=PAL[2])),
                       ('Kerem', 'Sınıf arkadaşlarımın önerilerini okul meclisi toplantılarında dile getiririm.', dict(giysi=PAL[3], ten=1, sac=1)),
                       ('Sude', 'Annem işteyken küçük kardeşimin ödevlerine yardım ederim.', dict(kiz=True, giysi=PAL[1], sac=3))], 2, figur=True)
S.append(Q("Öğretmen, öğrencilerinden üstlendikleri bir rolü adını söylemeden yalnızca sorumluluklarıyla anlatmalarını istemiştir. Dört öğrencinin hazırladığı kartlar görselde numara sırasıyla verilmiştir.\n\nKartlarda anlatılan rollerin ait olduğu gruplar, kart sırasına göre aşağıdakilerin hangisinde doğru verilmiştir?",
           ["Mahalle takımı – aile – okul meclisi – sınıf", "Mahalle takımı – sınıf – okul meclisi – aile",
            "Okul takımı – sınıf – okul meclisi – aile", "Mahalle takımı – sınıf – aile – okul meclisi"], "B", "orta", "Tip3i", "görselli", "resim", "gorseller/T02_06.svg", "b",
           "Sorumluluk, rolün ve ait olduğu grubun ipucunu verir.", "Ozan mahalle takımında kaptan, Lale sınıfta nöbetçi, Kerem okul meclisinde temsilci, Sude ailede abladır. Cevap B.",
           {"A": "Lale ile Sude'nin grupları yer değiştirmiş.", "C": "Ozan'ın takımı mahalle takımıdır.", "D": "Kerem ile Sude'nin grupları yer değiştirmiş."},
           cizim={"tur": "görev kartları", "tarif": "Dört öğrenci figürü ve sorumluluk cümlesi", "kaynak": "kod (svg)", "sizdirma": "yok"}, sur=2))

# 7 · O · öncüllü + görsel (zaman şeridi) · Tip1
G['T02_07'] = zaman([('2019', 'İlkokula başladı.', 'Rol: öğrenci'), ('2022', 'Mahalledeki futbol takımına katıldı.', 'Rol: forvet'),
                     ('2024', 'Takım arkadaşları onu kaptan seçti.', 'Rol: takım kaptanı'), ('2026', 'Ortaokulda okul meclisine seçildi.', 'Rol: sınıf temsilcisi')], 'Emre’nin zaman şeridi')
S.append(Q("Emre, hayatındaki bazı önemli olayları ve bu olaylarla birlikte üstlendiği rolleri bir zaman şeridinde göstermiştir.\n\nZaman şeridine göre,\nI. Emre'nin futbol takımındaki rolü zamanla değişmiştir.\nII. Emre yeni bir gruba katıldığında önceki gruplarından ayrılmıştır.\nIII. Emre'nin dâhil olduğu grup sayısı 2019'dan sonra artmıştır.\n\nyargılarından hangilerine ulaşılabilir?",
           ["Yalnız I", "I ve II", "I ve III", "II ve III"], "C", "orta", "Tip4a", "öncüllü + görselli", "şema", "gorseller/T02_07.svg", "b",
           "Kişi yeni gruplara katıldıkça yeni roller üstlenir; bir gruptaki rolü de zamanla değişebilir.",
           "Forvetken kaptan olmuştur (I). Okula ek olarak takıma, sonra meclise katılmıştır (III). Gruplardan ayrıldığına dair bilgi yoktur (II). Cevap C.",
           {"A": "III de şeritten çıkar.", "B": "II'yi doğrulayan bilgi yok.", "D": "II'ye ulaşılamaz."},
           cizim={"tur": "zaman şeridi", "tarif": "Emre: 2019, 2022, 2024, 2026", "kaynak": "kod (svg)", "sizdirma": "yok"}))

# 8 · O · uzun şıklı · Tip3
S.append(Q("Zeynep, okul korosunun solisti ve aynı zamanda 5/B sınıfının başkanıdır. Bu hafta perşembe günü koro provası ile okul müdürünün sınıf başkanlarıyla yapacağı toplantı aynı saate denk gelmiştir. Toplantıda sınıfların okul gezisiyle ilgili önerileri dinlenecek, provada ise yaklaşan konserin şarkıları çalışılacaktır.\n\nZeynep'in iki rolünün sorumluluklarını dengelemek için yapabileceği en uygun davranış ve gerekçesi aşağıdakilerin hangisinde verilmiştir?",
           ["Provaya kimseye haber vermeden gitmemek ve toplantıya katılmak; çünkü seçimle kazanılan sınıf başkanlığı her zaman koro solistliğinden daha önemlidir.",
            "Koro öğretmenine durumu önceden bildirip toplantıya katılmak, kaçırdığı provayı ek çalışmayla telafi etmek; çünkü böylece iki rolün sorumluluğunu da gözetir.",
            "Sınıf başkanlığından hemen istifa edip yalnızca koroya devam etmek; çünkü bir öğrencinin okulda aynı anda iki farklı rol üstlenmesi kurallara aykırıdır.",
            "Kimseye haber vermeden provaya gitmek ve toplantı kararlarını sonradan arkadaşlarından öğrenmek; çünkü koro solistliği sınıf başkanlığından her zaman daha önemli bir görevdir."],
           "B", "orta", "Tip3k", "uzun şıklı", "metin", None, "b",
           "Farklı gruplardaki rollerin sorumlulukları planlama ve iletişimle dengelenir.",
           "B seçeneği hem toplantıdaki temsil görevini hem de koroya karşı sorumluluğu gözetir. Cevap B.",
           {"A": "Rolleri önem sırasına koyup koroya haber vermemek dengeleme değildir.", "C": "Aynı anda birden çok rol üstlenmek kurallara aykırı değildir.", "D": "Haber vermemek iki gruba karşı da sorumsuzluktur."}, sur=2))

# 9 · O · C · Tip3j (neden, görsel)
G['T02_09'] = karsilastir(('Okul takımı · kaptan', ['Antrenman saatlerini takım arkadaşlarına duyurur.', 'Maçta hakemle takım adına konuşur.']),
                          ('Aile · ağabey', ['Kardeşini sabahları okul servisine kadar götürür.', 'Akşam sofrasının hazırlanmasına yardım eder.']))
S.append(Q("Can, iki farklı gruptaki rollerini ve bu rollerin ona yüklediği sorumlulukları görseldeki gibi karşılaştırmıştır. Karşılaştırmada Can'ın takımdaki sorumlulukları ile ailesindeki sorumluluklarının birbirinden tamamen farklı olduğu görülmektedir.\n\nBu durumun temel nedeni aşağıdakilerden hangisidir?",
           ["Takım arkadaşlarının Can'ın ailesini tanımaması", "Can'ın ailesinin takımdan daha kalabalık olması",
            "Can'ın iki grupta farklı roller üstlenmiş olması", "Can'ın takımda antrenmanlara düzenli katılması"], "C", "orta", "Tip3j", "görselli", "şema", "gorseller/T02_09.svg", "b",
           "Sorumluluklar, kişinin gruptaki rolüne göre belirlenir.", "Kaptan ve ağabey rolleri farklı sorumluluklar getirir. Cevap C.",
           {"A": "Tanışıklık sorumluluğu belirlemez.", "B": "Grup büyüklüğü sorumluluk türünü açıklamaz.", "D": "Bu, sorumluluklardan biridir; farkın nedeni değildir."},
           cizim={"tur": "karşılaştırma kutusu", "tarif": "Kaptan ve ağabey rollerinin sorumlulukları", "kaynak": "kod (svg)", "sizdirma": "yok"}, sur=2))

# 10 · Z · olumsuz kök + görsel (görüş balonları) · Tip4
G['T02_10'] = balonlar([('Elif', 'Bir kişi aynı anda hem ailesinde hem okulunda farklı roller üstlenebilir.', dict(kiz=True, giysi=PAL[4])),
                        ('Onur', 'Bazı rolleri doğuştan, bazılarını seçilerek ya da gönüllü olarak üstleniriz.', dict(giysi=PAL[5], sac=2)),
                        ('Arda', 'Gruptaki rolümüz, o grupta hangi sorumlulukları yerine getireceğimizi belirler.', dict(giysi=PAL[0], ten=1, sac=1)),
                        ('Sena', 'Bir grupta üstlendiğimiz rol hiç değişmez; ilk hangi roldeysek hep o rolde kalırız.', dict(kiz=True, giysi=PAL[2], sac=3))], sutun=2)
S.append(Q("Sınıfta \"gruplar ve roller\" konusu üzerine bir tartışma yapılmıştır. Tartışmada dört öğrencinin dile getirdiği görüşler görselde verilmiştir.\n\nBu öğrencilerden hangisinin görüşü <u>yanlıştır</u>?",
           ["Elif", "Onur", "Arda", "Sena"], "D", "zor", "Tip4c", "görselli", "resim", "gorseller/T02_10.svg", "b",
           "Roller zamanla ve koşullara göre değişebilir.", "Örneğin forvet olan bir oyuncu kaptan seçilebilir; bu nedenle Sena'nın görüşü yanlıştır. Cevap D.",
           {"A": "Kişi aynı anda birden çok grupta farklı rollerde olabilir.", "B": "Kardeşlik doğuştan, başkanlık seçimle edinilir.", "C": "Rol, sorumlulukları belirler."},
           kok_tipi="olumsuz", cizim={"tur": "görüş balonları", "tarif": "Dört öğrencinin görüşü", "kaynak": "kod (svg)", "sizdirma": "yok"}))

# 11 · Z · A · Tip5b (tablo, sütunlu)
S.append(Q("Tabloda dört öğrencinin dâhil olduğu gruplar ve bu gruplardaki rolleri gösterilmiştir. Tabloda \"–\" işareti, öğrencinin o gruba dâhil olmadığını belirtmektedir.\n\nTabloya göre dâhil olduğu grup sayısı en fazla olan öğrenciler ile seçimle edinilmiş bir rolü olan öğrenciler aşağıdakilerin hangisinde doğru verilmiştir?",
           [["Ada ve Cem", "Yalnız Berk"], ["Yalnız Ada", "Yalnız Berk"], ["Ada ve Cem", "Berk ve Duru"], ["Yalnız Cem", "Ada ve Berk"]], "A", "zor", "Tip5b", "tablo", "tablo", None, "b",
           "Tablodaki satır ve sütunlar kişi, grup ve rol ilişkisini birlikte gösterir.",
           "Ada ve Cem dörder gruptadır. Seçimle edinilen tek rol Berk'in sınıf başkanlığıdır; nöbetçilik sırayla verilir, Duru kulüpte üyedir. Cevap A.",
           {"B": "Cem de dört gruptadır.", "C": "Duru'nun seçimle edinilmiş rolü yoktur.", "D": "Ada'nın rolleri seçimle edinilmemiştir."},
           sutun=["En fazla gruba dâhil olanlar", "Seçimle edinilmiş rolü olanlar"],
           tablo={"baslik": ["Öğrenci", "Aile", "Sınıf", "Okul takımı", "Koro", "Gönüllü kulübü"], "satirlar": [
               ["Ada", "abla", "öğrenci", "–", "solist", "üye"],
               ["Berk", "kardeş", "sınıf başkanı", "kaleci", "–", "–"],
               ["Cem", "ağabey", "öğrenci", "forvet", "koro üyesi", "–"],
               ["Duru", "kardeş", "nöbetçi", "–", "–", "üye"]]}, sur=2))

# 12 · Z · C · Tip3c (varsayım, görsel)
G['T02_12'] = akis([('Eylül', 'Seda ortaokula başladı ve 5/B sınıfına yerleşti.'), ('Ekim', 'Sınıf arkadaşlarının oylarıyla sınıf başkanı seçildi.'), ('Kasım', 'Kardeşi doğdu ve Seda abla oldu.')])
S.append(Q("Seda'nın ortaokulun ilk üç ayında yaşadığı bazı gelişmeler görselde sırasıyla verilmiştir.\n\nEkim ayındaki seçimde Seda değil de başka bir öğrenci sınıf başkanı seçilseydi, Seda'nın kasım ayı sonundaki rolleri ile ilgili aşağıdakilerden hangisi söylenebilirdi?",
           ["Seda'nın abla rolü de ortaya çıkmazdı.", "Seda'nın hiçbir grupta rolü olmazdı.",
            "Seda sınıfta öğrenci, ailede abla olurdu.", "Seda'nın ailedeki rolü de oylamayla belirlenirdi."], "C", "zor", "Tip3c", "görselli", "şema", "gorseller/T02_12.svg", "b",
           "Bir gruptaki rol değişimi, başka bir gruptaki rolü belirlemez.",
           "Başkanlık olmasa da Seda 5/B'nin öğrencisidir; kardeşi doğduğu için abladır. Cevap C.",
           {"A": "Ablalık kardeşin doğmasına bağlıdır, seçime değil.", "B": "Sınıf ve aile rolleri sürer.", "D": "Aile rolleri oylamayla belirlenmez."},
           cizim={"tur": "akış şeması", "tarif": "Eylül → Ekim → Kasım", "kaynak": "kod (svg)", "sizdirma": "yok"}, sur=2))

# 13 · Z · C · Tip5d (sayısal ilişki)
G['T02_13'] = sutun_grafik('Öğrencilerin dâhil olduğu grup sayısı', ['2 grup', '3 grup', '4 grup', '5 grup'], [6, 10, 5, 3], ymax=12, adim=2)
S.append(Q("Rehber öğretmen, 5/A sınıfındaki 24 öğrenciye dâhil oldukları grupları sormuştur. Sonuçları, her öğrencinin dâhil olduğu toplam grup sayısına göre grafikte göstermiştir. Bu sayıya aile ve sınıf da dâhildir.\n\nGrafiğe göre sınıfta üç ya da daha fazla gruba dâhil olan öğrenci sayısı kaçtır?",
           ["8", "15", "18", "21"], "C", "zor", "Tip5d", "grafikli", "grafik", "gorseller/T02_13.svg", "a",
           "Grafikteki birden fazla sütun birlikte okunarak sonuca ulaşılır.", "10 + 5 + 3 = 18. Cevap C.",
           {"A": "Yalnız 4 ve 5 grup toplanmış.", "B": "3 grup sütunu dışarıda bırakılıp 3 yerine 10 alınmış (10 + 5).", "D": "2, 3 ve 4 grup toplanmış."},
           cizim={"tur": "sütun grafiği", "tarif": "2 grup 6, 3 grup 10, 4 grup 5, 5 grup 3", "kaynak": "kod (svg)", "sizdirma": "yok"}, sur=2))

meta = dict(oc=OC, sinif=5, baslik="Sosyal Bilgiler 5 · SB.5.1.1 Gruplar ve Roller · Test 02", set_no="02")
set_yaz(OUT, meta, S, G)
ozet(S)
