import sys; sys.path.insert(0, '/home/claude/scripts')
from havuz_lib import *
OUT = sys.argv[1]
OC = "SB.5.1.1 Dâhil olduğu gruplar ve bu gruplardaki rolleri arasındaki ilişkileri çözümleyebilme"
G = {}; S = []
def cz(t, d): return {"tur": t, "tarif": d, "kaynak": "kod (svg)", "sizdirma": "yok"}

# 1 · K · C · Tip4
G['T05_01'] = kartlar([('Sınıf öğretmeni', 'Öğrencileri sakin bir şekilde toplanma alanına yönlendirir.', None),
                       ('Kapı sorumlusu', 'Sınıfın kapısını açık tutar, çıkışın düzenli olmasını sağlar.', None),
                       ('Sayım sorumlusu', 'Toplanma alanında sınıftaki öğrencileri listeye göre sayar.', None),
                       ('Çanta sorumlusu', 'Sınıfın ilk yardım çantasını toplanma alanına taşır.', None)], 2, baslik='DEPREM TATBİKATINDA ROLLER')
S.append(Q("Okulda yapılan deprem tatbikatı öncesinde 5/E sınıfında görseldeki gibi bir görev dağılımı yapılmıştır. Tatbikat sırasında sınıf toplanma alanına ulaşmıştır.\n\nSınıfta eksik öğrenci olup olmadığını belirlemek hangi rolü üstlenen kişinin sorumluluğudur?",
           ["Sınıf öğretmeni", "Kapı sorumlusu", "Sayım sorumlusu", "Çanta sorumlusu"], "C", "kolay", "Tip4d", "görselli", "şema", "gorseller/T05_01.svg", "a",
           "Rol, kişinin grup içinde yerine getireceği görevi belirler.", "Öğrencileri listeye göre saymak sayım sorumlusunun görevidir. Cevap C.",
           {"A": "Öğretmen yönlendirir; sayım görevi verilmiştir.", "B": "Kapı sorumlusu çıkışla ilgilenir.", "D": "Çanta sorumlusu ilk yardım çantasını taşır."}, cizim=cz("görev kartları", "Tatbikat rolleri")))

# 2 · K · A · Tip4
G['T05_02'] = balonlar([('Defne', 'Sınıfımızın mesajlaşma grubunda öğretmenimiz duyuruları paylaşıyor. Ben de grubun öğrenci temsilcisi olarak grup kurallarını hatırlatıyorum.', dict(kiz=True, giysi=PAL[1])),
                        ('Umut', 'Ben 5/C sınıfındayım. Bizim sınıfın böyle bir grubu yok ama okulun satranç kulübünde turnuva hakemiyim.', dict(giysi=PAL[0], sac=1, ten=1))])
S.append(Q("Görselde Defne ile Umut arasında geçen bir konuşma verilmiştir.\n\nKonuşmaya göre aşağıdakilerden hangisi doğrudur?",
           ["Defne ile Umut farklı gruplarda farklı roller üstlenmektedir.", "Umut, Defne'nin sınıfının mesajlaşma grubunda kuralları hatırlatmaktadır.",
            "Defne, satranç kulübünde turnuva hakemidir.", "İki öğrenci de aynı gruplara dâhildir."], "A", "kolay", "Tip4c", "görselli", "resim", "gorseller/T05_02.svg", "a",
           "Her öğrencinin dâhil olduğu gruplar ve bu gruplardaki rolleri farklı olabilir.", "Defne mesajlaşma grubunda temsilci, Umut satranç kulübünde hakemdir. Cevap A.",
           {"B": "Bu rol Defne'nindir.", "C": "Hakemlik Umut'un rolüdür.", "D": "Sınıfları da farklıdır."}, cizim=cz("diyalog", "Defne ve Umut")))

# 3 · K · D · Tip3
S.append(Q("Rana; ailesi, 5/B sınıfı, oturduğu apartman ve okulun münazara kulübü olmak üzere dört gruba dâhildir. Rana'nın bu gruplardan yalnızca birine kendisi başvurarak ve kendi isteğiyle katıldığı bilinmektedir.\n\nRana'nın kendi isteğiyle katıldığı grup aşağıdakilerden hangisidir?",
           ["Aile", "5/B sınıfı", "Apartman", "Münazara kulübü"], "D", "kolay", "Tip3h", "bağlam", "metin", None, "a",
           "Bazı gruplara doğuştan ya da yaşanılan yere göre, bazılarına ise isteğe bağlı olarak katılınır.", "Kulüplere öğrenci kendi isteğiyle başvurur. Cevap D.",
           {"A": "Aileye doğuştan dâhil olunur.", "B": "Sınıf, okula kayıtla belirlenir.", "C": "Apartman, ailenin oturduğu yere bağlıdır."}))

# 4 · K · B · Tip5 (tablo)
S.append(Q("Tabloda Kerem'in bir gün içinde bulunduğu yerler ve bu yerlerde üstlendiği roller gösterilmiştir.\n\nTabloya göre Kerem ile ilgili aşağıdakilerden hangisi söylenebilir?",
           ["Gün boyunca yalnızca okulla ilgili roller üstlenmiştir.", "Aynı gün içinde dört farklı rol üstlenmiştir.",
            "Kalecilik rolünü ailesi içinde üstlenmiştir.", "Nöbetçilik rolü doğuştan gelen bir roldür."], "B", "kolay", "Tip5c", "tablo", "tablo", None, "a",
           "Kişi gün içinde farklı gruplarda farklı roller üstlenir.", "Ağabey, nöbetçi, kaleci ve torun olmak üzere dört rol vardır. Cevap B.",
           {"A": "Ev ve dedesinin evi okul dışıdır.", "C": "Kalecilik hentbol takımındadır.", "D": "Nöbetçilik görevlendirmeyle verilir."},
           tablo={"baslik": ["Saat", "Bulunduğu yer", "Kerem'in rolü"], "satirlar": [
               ["08.00", "Ev", "ağabey"], ["10.00", "Okul", "nöbetçi öğrenci"], ["15.00", "Spor salonu", "hentbol takımının kalecisi"], ["19.00", "Dedesinin evi", "torun"]]}))

# 5 · O · C · Tip3c (varsayım, görsel)
G['T05_05'] = kavram('Sınıf kitaplığı', [('Kayıt sorumlusu', 'Aslı'), ('Ödünç takipçisi', 'Murat'), ('Bağış sorumlusu', 'Pelin'), ('Kitap tanıtıcısı', 'Taha')])
S.append(Q("5/A sınıfı öğrencileri sınıfta bir kitaplık kurmuştur. Kitaplıkta görev alan öğrenciler ve rolleri şemada gösterilmiştir. Kayıt sorumlusu kitapları deftere işler, ödünç takipçisi kimin hangi kitabı aldığını yazar, bağış sorumlusu yeni kitap bağışlarını toplar, kitap tanıtıcısı ise her hafta sınıfa bir kitap tanıtır.\n\nKitaplıkta bağış sorumlusu rolü hiç olmasaydı aşağıdakilerden hangisinin yaşanması beklenirdi?",
           ["Kitapların deftere işlenmesi aksardı.", "Kimin hangi kitabı aldığı bilinemezdi.",
            "Kitaplığa yeni kitap kazandırılması güçleşirdi.", "Sınıfa haftalık kitap tanıtımı yapılamazdı."], "C", "orta", "Tip3c", "görselli", "şema", "gorseller/T05_05.svg", "b",
           "Gruptaki her rol, grubun işleyişinde belirli bir işi üstlenir; rol boş kalırsa o iş aksar.", "Yeni kitap bağışlarını toplayan bağış sorumlusudur. Cevap C.",
           {"A": "Kayıt sorumlusunun işidir.", "B": "Ödünç takipçisinin işidir.", "D": "Kitap tanıtıcısının işidir."}, cizim=cz("kavram şeması", "Sınıf kitaplığı rolleri")))

# 6 · O · A · Tip5d (sayısal)
G['T05_06'] = daire_grafik('Müze gezisinde görev dağılımı', ['Grup lideri: 4 öğrenci', 'Harita sorumlusu: 4 öğrenci', 'Fotoğrafçı: 4 öğrenci', 'Not tutucu: 12 öğrenci'], [4, 4, 4, 12])
S.append(Q("24 öğrenci müze gezisine katılmıştır. Öğretmen öğrencileri eşit sayıda kişiden oluşan gruplara ayırmıştır. Her grupta bir lider, bir harita sorumlusu ve bir fotoğrafçı bulunmakta, gruptaki diğer öğrenciler not tutmaktadır. Görev dağılımı grafikte gösterilmiştir.\n\nGrafiğe ve verilen bilgilere göre her grupta kaç not tutucu vardır?",
           ["3", "4", "6", "12"], "A", "orta", "Tip5d", "grafikli", "grafik", "gorseller/T05_06.svg", "b",
           "Her grupta bir lider olduğuna göre lider sayısı grup sayısını verir.", "4 lider → 4 grup; 12 not tutucu ÷ 4 = 3. Cevap A.",
           {"B": "Grup sayısı yanıt sanılmış.", "C": "Bir gruptaki toplam kişi sayısı (24 ÷ 4) yanıt sanılmış.", "D": "Toplam not tutucu sayısı."}, cizim=cz("daire grafiği", "4, 4, 4, 12")))

# 7 · O · B · Tip1
S.append(Q("Bayramda geniş aile, büyükannenin evinde toplanmıştır. Doruk misafirlere ikramda bulunmuş, küçük kuzenleriyle oyun oynamıştır. Ablası Selin mutfakta yemek hazırlığına yardım etmiştir. Babaları ise aile büyüklerini ziyaret programını düzenlemiştir.\n\nBuna göre,\nI. Aile içinde üyeler farklı sorumluluklar üstlenmiştir.\nII. Doruk'un ailedeki rolleri yalnızca ablasıyla ilişkisinden kaynaklanmaktadır.\nIII. Geniş ailede bir kişi hem torun hem kuzen gibi birden fazla rol üstlenebilir.\n\nyargılarından hangilerine ulaşılabilir?",
           ["Yalnız I", "I ve III", "II ve III", "I, II ve III"], "B", "orta", "Tip1", "öncüllü", "metin", None, "b",
           "Aile bir gruptur; üyeler aile içinde birden fazla rol ve farklı sorumluluklar üstlenir.",
           "Görevler farklıdır (I). Doruk torun, kardeş ve kuzendir (III). Rolleri yalnızca ablasıyla ilişkili değildir (II yanlış). Cevap B.",
           {"A": "III de metinden çıkar.", "C": "II yanlıştır.", "D": "II yanlıştır."}))

# 8 · O · D · Tip4b (sütunlu)
G['T05_08'] = karsilastir(('Geçen yıl (4. sınıf)', ['4/B sınıfı: öğrenci', 'Mahalle voleybol takımı: yedek oyuncu']),
                          ('Bu yıl (5. sınıf)', ['5/A sınıfı: sınıf başkanı', 'Mahalle voleybol takımı: as oyuncu', 'Okul korosu: üye']))
S.append(Q("Cansu, geçen yıl ve bu yıl dâhil olduğu grupları ve bu gruplardaki rollerini görseldeki gibi karşılaştırmıştır.\n\nCansu'nun iki yıl boyunca aynı kaldığı grup ve bu gruptaki rol değişimi aşağıdakilerin hangisinde doğru verilmiştir?",
           [["Okul korosu", "üye → solist"], ["4/B sınıfı", "öğrenci → sınıf başkanı"], ["Mahalle voleybol takımı", "as oyuncu → yedek oyuncu"], ["Mahalle voleybol takımı", "yedek oyuncu → as oyuncu"]], "D", "orta", "Tip4b", "görselli", "şema", "gorseller/T05_08.svg", "b",
           "Kişi aynı grupta kalsa da rolü zamanla değişebilir.", "İki yılda da yer aldığı grup voleybol takımıdır; yedekten asa geçmiştir. Cevap D.",
           {"A": "Koroya bu yıl katılmıştır.", "B": "4/B ile 5/A farklı sınıflardır.", "C": "Değişimin yönü ters verilmiştir."},
           sutun=["Aynı kaldığı grup", "Rol değişimi"], cizim=cz("karşılaştırma kutusu", "Geçen yıl – bu yıl"), sur=2))

# 9 · O · A · Tip3 · uzun şıklı
S.append(Q("5/B sınıfının öğretmen ve veli onayıyla kurulan mesajlaşma grubunda öğrenci temsilcisi Ozan'dır. Ozan, grupta ödev duyurularını paylaşmak ve grup kurallarını hatırlatmakla görevlidir. Bir gün gruptaki bir öğrenci, bir arkadaşı hakkında kırıcı bir mesaj yazmıştır.\n\nOzan'ın temsilci rolüne en uygun davranışı ve gerekçesi aşağıdakilerin hangisinde verilmiştir?",
           ["Mesajı yazan arkadaşına grup kurallarını nazikçe hatırlatmak ve durumu öğretmenine bildirmek; çünkü temsilci, grupta saygılı iletişimi korumakla sorumludur.",
            "Mesajı görmezden gelip konuyu hiç açmamak; çünkü temsilcinin görevi yalnızca ödev duyurularını paylaşmak olduğundan arkadaşlar arasındaki tartışmalar onu ilgilendirmez.",
            "Mesajı yazan öğrenciyi gruptakilere şikâyet ederek ona sert bir karşılık vermek; çünkü temsilci, haksızlığa uğrayan kişinin yerine onu savunmak için cevap yazmalıdır.",
            "Mesajlaşma grubunu tamamen kapatıp yeni bir grup kurmak; çünkü bir grupta kural ihlali olduğunda grubun bütün üyeleri sorumluluklarını kaybetmiş sayılır ve grup dağılmalıdır."],
           "A", "orta", "Tip3k", "uzun şıklı", "metin", None, "b",
           "Temsilci rolü, grubun kurallarını gözetmeyi ve sorunları yetkiliye iletmeyi gerektirir.", "Ozan'ın görevi kuralları hatırlatmaktır; sorunu öğretmenine bildirir. Cevap A.",
           {"B": "Kuralları hatırlatmak da görevidir.", "C": "Sert karşılık kurallara aykırıdır.", "D": "Bir kişinin hatası grubu dağıtmayı gerektirmez."}))

# 10 · Z · C · Tip3 · görsel (yorumu destekle)
G['T05_10'] = balonlar([('Ahmet', 'Leyla dâhil olduğu grupların hiçbirinden ayrılmamalı, hepsine eskisi gibi devam etmeli.', dict(giysi=PAL[0])),
                        ('Zehra', 'Leyla ailesindeki sorumluluklarını bırakırsa diğer işlerine yetişebilir.', dict(kiz=True, giysi=PAL[2], sac=2)),
                        ('Kemal', 'Leyla haftasını planlamalı; gerekirse isteğe bağlı gruplarından birine daha az zaman ayırmalı.', dict(giysi=PAL[1], sac=1, ten=1)),
                        ('Bora', 'Seçimle gelen roller bırakılamaz; Leyla yalnızca sınıf başkanlığına devam etmeli.', dict(giysi=PAL[3], ten=2))], sutun=2)
S.append(Q("Leyla; sınıf başkanlığı, izci grubu, kütüphane gönüllülüğü ve keman kursu nedeniyle hafta içi her gün okul sonrasında meşguldür. Son zamanlarda ödevlerini yetiştirememekte, ailesiyle de daha az vakit geçirmektedir. Sınıftaki dört öğrenci Leyla'nın durumu hakkında görseldeki yorumları yapmıştır.\n\nHangi öğrencinin yorumu, Leyla'nın rolleri ile sorumlulukları arasında denge kurmasına en uygun yorumdur?",
           ["Ahmet", "Zehra", "Kemal", "Bora"], "C", "zor", "Tip3e", "görselli", "resim", "gorseller/T05_10.svg", "b",
           "Birden çok rolü olan kişi zamanını planlayarak sorumluluklarını dengeler.", "Kemal planlama ve isteğe bağlı bir faaliyeti azaltmayı önerir. Cevap C.",
           {"A": "Hiçbir değişiklik sorunu çözmez.", "B": "Aile sorumlulukları bırakılmaz.", "D": "Seçimle gelen roller devredilebilir; diğer sorumlulukları da yok sayar."}, cizim=cz("görüş balonları", "Dört yorum")))

# 11 · Z · D · Tip3d (yer değiştirme ile düzeltme)
S.append(Q("Tabloda üç öğrencinin bazı rolleri, bu rollerin ait olduğu gruplar ve rollerin edinilme biçimi verilmiştir. Ancak \"Edinilme biçimi\" sütunundaki bilgilerden ikisi yanlış satırlara yazılmıştır. Bu iki bilginin yerleri birbiriyle değiştirilirse tablo doğru hâle gelecektir.\n\nYerleri değiştirilmesi gereken bilgiler hangi satırlardadır?",
           ["1 ve 3", "2 ve 6", "4 ve 5", "1 ve 2"], "D", "zor", "Tip3d", "tablo", "tablo", None, "a",
           "Roller doğuştan, seçimle, görevlendirmeyle ya da kişinin isteğiyle edinilir.",
           "Kardeşlik doğuştan, kulüp başkanlığı seçimledir; 1 ve 2. satırlardaki bilgiler yer değiştirmelidir. Cevap D.",
           {"A": "3. satır doğrudur.", "B": "2 ve 6 değişirse sınıf başkanlığı doğuştan olur.", "C": "Görevlendirme ile kendi isteği yer değiştirirse iki yeni hata çıkar."},
           tablo={"baslik": ["Satır", "Öğrenci", "Rol", "Grup", "Edinilme biçimi"], "satirlar": [
               ["1", "Arya", "kardeş", "Aile", "seçimle"], ["2", "Arya", "kulüp başkanı", "Okul bilim kulübü", "doğuştan"],
               ["3", "Berk", "torun", "Aile", "doğuştan"], ["4", "Berk", "nöbetçi", "5/C sınıfı", "görevlendirmeyle"],
               ["5", "Ceyda", "gönüllü", "Genç Kızılay", "kendi isteğiyle"], ["6", "Ceyda", "sınıf başkanı", "5/C sınıfı", "seçimle"]]}))

# 12 · Z · B · Tip3 · olumsuz + görsel
G['T05_12'] = kartlar([('Takım → kaptan', 'Maç öncesinde takımı motive etmesini ve takım adına hakemle konuşmasını bekler.', None),
                       ('Kulüp üyeleri → sekreter', 'Kulübün bütün kararlarını üyelere sormadan tek başına vermesini bekler.', None),
                       ('Aile → abla', 'Küçük kardeşine örnek olmasını ve gerektiğinde ona yardım etmesini bekler.', None),
                       ('Sınıf → temsilci', 'Sınıfın önerilerini okul meclisine iletmesini bekler.', None)], 2)
S.append(Q("Görseldeki kartlarda bazı grupların, gruplarındaki bir rolü üstlenen kişiden beklentileri yazılmıştır.\n\nKartlardan hangisinde belirtilen beklenti, ilgili rolün sorumluluklarıyla <u>uyuşmamaktadır</u>?",
           ["1", "2", "3", "4"], "B", "zor", "Tip3a", "görselli", "şema", "gorseller/T05_12.svg", "b",
           "Grup üyeleri, rol sahiplerinden rolün gerektirdiği davranışları bekler.", "Sekreter not tutar, kayıt yapar; kararları tek başına vermez. Cevap B.",
           {"A": "Kaptanın görevleriyle uyumludur.", "C": "Abla rolüyle uyumludur.", "D": "Temsilci rolüyle uyumludur."}, kok_tipi="olumsuz", cizim=cz("beklenti kartları", "Dört rol beklentisi")))

# 13 · Z · A · Tip3 · görsel akış
G['T05_13'] = akis([('1. hafta', 'Mahalledeki çocuklar, parkı temiz tutmak için bir grup kurmaya karar verdi.'),
                    ('2. hafta', 'Grup, ilk toplantısında amacını ve kurallarını belirledi.'),
                    ('3. hafta', 'Üyeler oylamayla Nazlı’yı grup sözcüsü seçti; diğer görevler gönüllülere dağıtıldı.'),
                    ('7. hafta', 'Nazlı başka bir şehre taşındı; grup, yeni sözcüsünü yine oylamayla seçti.')], yon='dikey')
S.append(Q("Bir mahallede çocukların kurduğu bir grubun ilk iki ayı görselde sırasıyla verilmiştir.\n\nGörsele göre aşağıdakilerden hangisine ulaşılabilir?",
           ["Bir gruptaki rol, onu üstlenen kişi gruptan ayrıldığında başka bir üye tarafından üstlenilebilir.", "Grup kurulmadan önce bütün roller belirlenmiştir.",
            "Gruptaki bütün roller oylamayla dağıtılmıştır.", "Sözcünün taşınmasıyla grup dağılmıştır."], "A", "zor", "Tip3b", "görselli", "şema", "gorseller/T05_13.svg", "b",
           "Grup sürer; roller üyeler arasında el değiştirebilir.", "Nazlı taşınınca sözcülük yeni seçilen üyeye geçmiştir. Cevap A.",
           {"B": "Roller 3. haftada belirlenmiştir.", "C": "Yalnız sözcü oylamayla seçilmiş, diğer görevler gönüllülere verilmiştir.", "D": "Grup yeni sözcü seçerek devam etmiştir."}, cizim=cz("akış şeması", "Dört hafta")))

set_yaz(OUT, dict(oc=OC, sinif=5, baslik="Sosyal Bilgiler 5 · SB.5.1.1 Gruplar ve Roller · Test 05", set_no="05"), S, G)
ozet(S)
