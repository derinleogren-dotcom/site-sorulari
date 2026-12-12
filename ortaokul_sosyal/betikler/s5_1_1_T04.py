import sys; sys.path.insert(0, '/home/claude/scripts')
from havuz_lib import *
OUT = sys.argv[1]
OC = "SB.5.1.1 Dâhil olduğu gruplar ve bu gruplardaki rolleri arasındaki ilişkileri çözümleyebilme"
G = {}; S = []
def cz(t, d): return {"tur": t, "tarif": d, "kaynak": "kod (svg)", "sizdirma": "yok"}

# 1 · K · D · Tip4
G['T04_01'] = kartlar([('Araştırmacı', 'Kaynak kitaplardan ve ansiklopedilerden konuyla ilgili bilgi toplar.', None),
                       ('Yazıcı', 'Toplanan bilgileri düzenleyerek rapora geçirir.', None),
                       ('Sunucu', 'Hazırlanan raporu sınıfa anlatır, soruları yanıtlar.', None),
                       ('Zaman sorumlusu', 'Grubun işleri teslim tarihine yetiştirip yetiştiremediğini takip eder.', None)], 2, baslik='PROJE GRUBUNDA GÖREV DAĞILIMI')
S.append(Q("Dört öğrenci, sosyal bilgiler dersindeki proje ödevi için bir grup kurmuş ve görseldeki gibi görev dağılımı yapmıştır. Ödevin teslim gününe iki gün kala grubun hâlâ bilgi toplama aşamasında olduğu ortaya çıkmıştır.\n\nBu durumu daha önce fark edip grubu uyarması beklenen öğrenci hangi rolü üstlenmiştir?",
           ["Araştırmacı", "Yazıcı", "Sunucu", "Zaman sorumlusu"], "D", "kolay", "Tip4d", "görselli", "şema", "gorseller/T04_01.svg", "a",
           "Her rol, gruptaki belirli bir işin takibini üstlenir.", "Teslim tarihini takip etmek zaman sorumlusunun görevidir. Cevap D.",
           {"A": "Araştırmacı bilgi toplar; takvimi izlemez.", "B": "Yazıcı bilgi gelince çalışır.", "C": "Sunucu en son aşamadadır."}, cizim=cz("görev kartları", "Proje grubu dört rol")))

# 2 · K · B · Tip3c (varsayım, görsel)
G['T04_02'] = balonlar([('Ela', 'Ailemle İzmir’den Erzurum’a taşındık. Yeni okulumda 5/D sınıfına yazıldım ve okulun kayak takımına katıldım. İzmir’deki yüzme takımımı ve sınıf arkadaşlarımı özlüyorum.', dict(kiz=True, giysi=PAL[0], sac=2))])
S.append(Q("Görselde, ailesiyle başka bir şehre taşınan Ela'nın yeni okulundaki ilk haftasını anlattığı konuşma verilmiştir.\n\nEla'nın ailesi İzmir'den hiç taşınmasaydı aşağıdakilerden hangisinin gerçekleşmesi beklenirdi?",
           ["Ela hiçbir gruba dâhil olmazdı.", "Ela İzmir'deki sınıfında ve yüzme takımında yer almaya devam ederdi.",
            "Ela'nın ailesindeki rolü sona ererdi.", "Ela Erzurum'daki kayak takımının üyesi olurdu."], "B", "kolay", "Tip3c", "görselli", "resim", "gorseller/T04_02.svg", "b",
           "Kişinin yaşadığı yer, dâhil olduğu grupları ve rollerini belirler.", "Taşınmasaydı İzmir'deki sınıfı ve yüzme takımı sürerdi. Cevap B.",
           {"A": "Eski grupları devam ederdi.", "C": "Aile rolü taşınmaya bağlı değildir.", "D": "Kayak takımına taşındığı için katılmıştır."}, cizim=cz("konuşma balonu", "Ela taşınmayı anlatıyor"), sur=2))

# 3 · K · A · Tip3
S.append(Q("Sosyal bilgiler öğretmeni, \"rol\" ve \"sorumluluk\" kavramlarını birlikte kullanan bir cümle yazılmasını istemiştir. Öğrenciler Gizem adlı bir öğrenciyle ilgili farklı cümleler yazmıştır.\n\nAşağıdaki cümlelerden hangisinde Gizem'in bir gruptaki rolü ile bu rolün sorumluluğu birlikte verilmiştir?",
           ["Kütüphane kulübünün başkanı olan Gizem, kulübün kitap bağışı kampanyasını planlar.", "Gizem, kütüphane kulübüne bu yıl üye olmuştur.",
            "Gizem, sınıf başkanı seçildiği için çok mutlu olmuştur.", "Gizem'in ablası üniversitede okumaktadır."], "A", "kolay", "Tip3h", "bağlam", "metin", None, "a",
           "Rol kişinin gruptaki konumu, sorumluluk ise bu konumun gerektirdiği görevlerdir.", "A'da başkanlık rolü ve kampanya planlama sorumluluğu birliktedir. Cevap A.",
           {"B": "Grup var; rol ve sorumluluk yok.", "C": "Rol var; sorumluluk yok.", "D": "Ablanın durumu Gizem'in rolünü anlatmaz."}))

# 4 · K · C · Tip4
G['T04_04'] = kavram('Ayşe Hanım', [('Kızı Elif', 'Rol: anne'), ('Annesi Fatma', 'Rol: kız evlat'), ('Kardeşi Can', 'Rol: abla'), ('Yeğeni Efe', 'Rol: teyze')], dict(kiz=True, yetiskin=True, giysi=PAL[3], sac=0))
S.append(Q("Şemada Ayşe Hanım'ın ailesindeki bazı kişiler ve Ayşe Hanım'ın bu kişilere göre ailedeki rolü gösterilmiştir.\n\nŞemaya göre aşağıdakilerden hangisi söylenebilir?",
           ["Aile içindeki roller zamanla hiç değişmez.", "Ayşe Hanım'ın bütün rolleri aynı sorumlulukları getirir.",
            "Bir kişi aynı grup içinde birden fazla rol üstlenebilir.", "Ayşe Hanım'ın her rolü ayrı bir aileye üye olmasından kaynaklanır."], "C", "kolay", "Tip4c", "görselli", "şema", "gorseller/T04_04.svg", "b",
           "Kişi aynı grupta, ilişki kurduğu kişiye göre farklı roller üstlenebilir.", "Ayşe Hanım tek ailede anne, kız evlat, abla ve teyzedir. Cevap C.",
           {"A": "Şema zaman bilgisi vermez; roller zamanla değişebilir.", "B": "Annelik ile ablalığın sorumlulukları farklıdır.", "D": "Hepsi aynı geniş ailedir."}, cizim=cz("aile şeması", "Ayşe Hanım ve dört aile üyesi")))

# 5 · O · B · Tip5d (sayısal ilişki)
G['T04_05'] = sutun_grafik('Öğrencilerin ailede üstlendiği sorumluluklar', ['Sofra kurmak', 'Kardeşe yardım', 'Alışverişe yardım', 'Evcil hayvan bakımı'], [18, 12, 9, 6], ymax=20, adim=2)
S.append(Q("Bir okulda 5. sınıf öğrencilerine aile içindeki rolleri gereği hangi sorumlulukları üstlendikleri sorulmuştur. Her öğrenci birden fazla sorumluluk işaretleyebilmiştir. Sonuçlar grafikte gösterilmiştir.\n\nGrafiğe göre sofra kurmaya yardım ettiğini belirten öğrenci sayısı, evcil hayvan bakımı yaptığını belirten öğrenci sayısının kaç katıdır?",
           ["2", "3", "4", "6"], "B", "orta", "Tip5d", "grafikli", "grafik", "gorseller/T04_05.svg", "b",
           "Grafikteki iki sütun karşılaştırılarak oran bulunur.", "18 ÷ 6 = 3. Cevap B.",
           {"A": "Sofra kurma ile alışverişe yardım (18 ÷ 9) karşılaştırılmış.", "C": "Ölçek okunmadan çubuk boyu tahmin edilmiş.", "D": "Evcil hayvan bakımının değeri yanıt sanılmış."}, cizim=cz("sütun grafiği", "18, 12, 9, 6"), sur=3))

# 6 · O · D · Tip4 · olumsuz
G['T04_06'] = balonlar([('Selin', 'Sınıf başkanlığına aday oldum ve arkadaşlarım bana oy verdi.', dict(kiz=True, giysi=PAL[2])),
                        ('Okan', 'Kardeşim doğunca ağabey oldum.', dict(giysi=PAL[1], sac=1)),
                        ('İrem', 'Hayvan barınağında gönüllü olmak için kendim başvurdum.', dict(kiz=True, giysi=PAL[4], sac=2, ten=1)),
                        ('Tolga', 'Öğretmenimiz bu hafta beni sınıfın nöbetçisi olarak görevlendirdi.', dict(giysi=PAL[0], ten=2))], sutun=2)
S.append(Q("Dört öğrenci, üstlendikleri bir rolü nasıl edindiklerini görseldeki gibi anlatmıştır.\n\nÖğrencilerin anlattıklarına göre aşağıdaki eşleştirmelerden hangisi <u>yanlıştır</u>?",
           ["Selin – seçimle edinilen rol", "Okan – aileye doğumla bağlı rol", "İrem – kendi isteğiyle edinilen rol", "Tolga – seçimle edinilen rol"], "D", "orta", "Tip2c", "görselli", "resim", "gorseller/T04_06.svg", "a",
           "Roller seçimle, doğumla, kişinin isteğiyle ya da görevlendirmeyle edinilebilir.", "Tolga seçilmemiş, öğretmeni tarafından görevlendirilmiştir. Cevap D.",
           {"A": "Oylamayla seçilmiştir.", "B": "Kardeşin doğumuyla oluşmuştur.", "C": "Kendisi başvurmuştur."}, kok_tipi="olumsuz", cizim=cz("konuşma balonları", "Dört öğrenci, rolün edinilme biçimi")))

# 7 · O · A · Tip1
S.append(Q("Barış, yaz tatilini köyde yaşayan dedesinin yanında geçirmiştir. Köyde komşularla birlikte imece usulüyle bahçe sulama işine katılmış, köyün çocuk futbol takımında da kaleci olarak oynamıştır. Okullar açılınca şehre dönen Barış, okulunun futbol takımında forvet olarak oynamaya devam etmiştir.\n\nBuna göre,\nI. Kişinin dâhil olduğu gruplar bulunduğu yere göre değişebilir.\nII. Kişinin benzer amaçlı gruplardaki rolleri birbirinden farklı olabilir.\nIII. Kişi yeni bir gruba katıldığında ailesindeki rolü sona erer.\n\nyargılarından hangilerine ulaşılabilir?",
           ["I ve II", "I ve III", "II ve III", "I, II ve III"], "A", "orta", "Tip1", "öncüllü", "metin", None, "b",
           "Gruplar ve roller yere ve zamana göre değişebilir.", "Köyde ve şehirde farklı gruplara katılmıştır (I); iki futbol takımında farklı roller üstlenmiştir (II); dedesinin yanında torunluk sürmektedir (III yanlış). Cevap A.",
           {"B": "III yanlıştır.", "C": "III yanlıştır.", "D": "III yanlıştır."}))

# 8 · O · C · Tip3 · görsel
G['T04_08'] = kartlar([('Hasan Bey · Yönetici', 'Aidatları toplar, apartmandaki onarım işlerini düzenler.', dict(yetiskin=True, giysi=PAL[0], sac=1, gozluk=True)),
                       ('Selma Hanım · Denetçi', 'Apartmanın gelir ve gider hesaplarını kontrol eder.', dict(kiz=True, yetiskin=True, giysi=PAL[3])),
                       ('Mina · Çocuk temsilcisi', 'Çocukların oyun alanıyla ilgili isteklerini apartman toplantısında dile getirir.', dict(kiz=True, giysi=PAL[2], sac=2)),
                       ('Nur Ailesi · Sakinler', 'Toplantılara katılır, apartmanın ortak kurallarına uyar.', dict(yetiskin=True, giysi=PAL[1], ten=1))], 2, figur=True, baslik='APARTMANDA ROLLER')
S.append(Q("Bir apartmanda yaşayanların apartmana ilişkin rolleri ve sorumlulukları görseldeki kartlarda verilmiştir. Apartmandaki çocuklar, bahçedeki oyun parkında bulunan kırık salıncağın onarılmasını istemektedir.\n\nBu isteğin yerine getirilmesi için rollerine göre sırasıyla hangi kişilerin harekete geçmesi beklenir?",
           ["Selma Hanım → Mina", "Mina → Selma Hanım", "Mina → Hasan Bey", "Hasan Bey → Mina"], "C", "orta", "Tip3i", "görselli", "resim", "gorseller/T04_08.svg", "b",
           "Grup içinde roller birbirini tamamlar; bir rolün işi diğerini başlatır.", "Mina isteği toplantıda dile getirir, Hasan Bey onarımı düzenler. Cevap C.",
           {"A": "Denetçi onarım düzenlemez.", "B": "Onarım denetçinin değil yöneticinin işidir.", "D": "İsteği önce temsilci iletmelidir."}, cizim=cz("rol kartları", "Apartman: yönetici, denetçi, çocuk temsilcisi, sakinler")))

# 9 · O · D · Tip3 · uzun şıklı
S.append(Q("Emine, okul basketbol takımının kaptanıdır. Son haftalarda takım arkadaşı Sarp antrenmanlara sık sık geç kalmaktadır. Sarp'ın geç kalması nedeniyle takım, ısınma hareketlerine ve oyun çalışmalarına eksik oyuncuyla başlamak zorunda kalmaktadır.\n\nEmine'nin kaptanlık rolüne en uygun davranışı ve gerekçesi aşağıdakilerin hangisinde verilmiştir?",
           ["Sarp'ı takımdan hemen çıkarmak; çünkü takım kaptanı, takımdaki oyuncular hakkında tek başına karar verme yetkisine sahip olan kişidir.",
            "Durumu görmezden gelmek; çünkü bir oyuncunun antrenmana geç kalması yalnızca o oyuncuyu ilgilendirir ve takımın çalışmalarını etkilemez.",
            "Sarp'ın yerine antrenmanlarda kendisi iki kat çalışmak; çünkü kaptan, takımdaki bütün eksikleri tek başına kapatmakla sorumlu olan oyuncudur.",
            "Sarp'la konuşup geç kalma nedenini öğrenmek ve gerekirse antrenörle paylaşmak; çünkü kaptan, takım içi uyumu sağlamakla sorumludur."],
           "D", "orta", "Tip3k", "uzun şıklı", "metin", None, "b",
           "Lider rolündeki kişi sorunları iletişimle çözer ve grubun uyumunu gözetir.", "Kaptan, sorunu konuşarak çözmeye çalışır ve gerekirse antrenörle paylaşır. Cevap D.",
           {"A": "Kaptan oyuncu çıkarma yetkisine sahip değildir.", "B": "Geç kalma takımın çalışmasını aksatmaktadır.", "C": "Kaptan eksikleri tek başına kapatmakla sorumlu değildir."}))

# 10 · Z · A · Tip1 · öncüllü + görsel
G['T04_10'] = zaman([('1980', 'Mehmet Bey doğdu.', 'Rol: oğul, torun'), ('1986', 'Kız kardeşi doğdu.', 'Rol: ağabey'),
                     ('2008', 'Kızı Deniz doğdu.', 'Rol: baba'), ('2026', 'İlk torunu doğdu.', 'Rol: dede')], 'Mehmet Bey’in ailedeki rolleri')
S.append(Q("Zaman şeridinde Mehmet Bey'in ailesinde yaşanan bazı olaylar ve bu olaylarla birlikte üstlendiği yeni roller verilmiştir.\n\nZaman şeridine göre,\nI. Mehmet Bey'in ailedeki rolleri, aileye yeni üyeler katıldıkça artmıştır.\nII. Mehmet Bey dede olunca babalık rolü sona ermiştir.\nIII. 2026 yılında Mehmet Bey'in kızı Deniz anne olmuştur.\n\nyargılarından hangilerine kesinlikle ulaşılabilir?",
           ["Yalnız I", "I ve II", "I ve III", "II ve III"], "A", "zor", "Tip4a", "öncüllü + görselli", "şema", "gorseller/T04_10.svg", "b",
           "Aileye yeni üyeler katıldıkça kişinin aile içindeki rolleri artar; eski roller sürer.",
           "Rolleri artmıştır (I). Dede olmak babalığı bitirmez (II yanlış). Şerit torunun Deniz'in çocuğu olduğunu göstermez; Mehmet Bey'in başka çocuğu olup olmadığı bilinmez (III kesin değil). Cevap A.",
           {"B": "Babalık sürer.", "C": "Torunun annesi şeritte belirtilmemiştir.", "D": "II yanlış, III kesin değil."}, cizim=cz("zaman şeridi", "Mehmet Bey 1980–2026")))

# 11 · Z · B · Tip3j (neden, görsel)
G['T04_11'] = karsilastir(('Okul takımı · yedek', ['Antrenmanlara düzenli katılır.', 'Maçlarda gerektiğinde oyuna girer.']),
                          ('Mahalle takımı · kaptan', ['Maç günlerini arkadaşlarına duyurur.', 'Maçta takım adına hakemle konuşur.']))
S.append(Q("Oğuz, hem okulunun hem de mahallesinin futbol takımında oynamaktadır. Oğuz'un bu iki takımdaki rolleri ve sorumlulukları görselde karşılaştırılmıştır. Oğuz okul takımının maçlarında hakemle hiç konuşmazken mahalle takımının maçlarında takım adına hakemle konuşmaktadır.\n\nOğuz'un iki takımdaki bu farklı davranışının temel nedeni aşağıdakilerden hangisidir?",
           ["Okul takımında antrenmanlara düzenli katılması", "Mahalle takımında kaptan rolünü üstlenmiş olması",
            "Mahalle takımının maç günlerini arkadaşlarına duyurması", "İki takımın da futbol takımı olması"], "B", "zor", "Tip3j", "görselli", "şema", "gorseller/T04_11.svg", "b",
           "Kişinin gruptaki davranışını o gruptaki rolü belirler.", "Takım adına hakemle konuşmak kaptanın sorumluluğudur. Cevap B.",
           {"A": "Doğru bilgi ama farkı açıklamaz.", "C": "Kaptanlığın başka bir sorumluluğudur; nedeni değildir.", "D": "Benzerlik farkı açıklamaz."}, cizim=cz("karşılaştırma kutusu", "Yedek oyuncu – kaptan"), sur=2))

# 12 · Z · D · Tip5
G['T04_12'] = sutun_grafik('Okul meclisindeki sınıf temsilcisi sayısı', ['2023', '2024', '2025', '2026'], [12, 16, 16, 20], eksen='Temsilci sayısı', ymax=24, adim=4)
S.append(Q("Bir ortaokulda her sınıf, okul meclisine yalnızca bir temsilci göndermektedir. Temsilciler her yıl yeniden seçilmektedir. Grafikte bu okulun meclisindeki temsilci sayısının yıllara göre değişimi gösterilmiştir.\n\nGrafiğe ve verilen bilgilere göre aşağıdakilerden hangisi söylenebilir?",
           ["2025 yılında meclise hiç yeni temsilci seçilmemiştir.", "Meclis başkanlığını her yıl aynı öğrenci üstlenmiştir.",
            "2024 yılında bazı sınıflar meclise ikişer temsilci göndermiştir.", "2026 yılında okuldaki sınıf sayısı 2023 yılına göre artmıştır."], "D", "zor", "Tip5c", "grafikli", "grafik", "gorseller/T04_12.svg", "b",
           "Grubun yapısı (sınıf sayısı) değiştikçe temsil rolünü üstlenen kişi sayısı da değişir.", "Her sınıf bir temsilci gönderdiğine göre temsilci sayısı sınıf sayısına eşittir: 12'den 20'ye çıkmıştır. Cevap D.",
           {"A": "Sayının aynı kalması kişilerin aynı olduğunu göstermez; her yıl seçim yapılır.", "B": "Başkanla ilgili bilgi yoktur.", "C": "Her sınıf yalnızca bir temsilci gönderir."}, cizim=cz("sütun grafiği", "12, 16, 16, 20")))

# 13 · Z · C · Tip3 · görsel akış
G['T04_13'] = akis([('Sabah', 'Koro öğretmeni, provanın akşam 17.00’ye alındığını duyurdu.'), ('Öğle', 'Ece, sınıf başkanı olarak öğretmeniyle gezi planını konuştu.'), ('Akşam', 'Annesi, Ece’den 17.00’de kardeşini parka götürmesini istedi.')])
S.append(Q("Okul korosu üyesi ve 5/A sınıfının başkanı olan Ece'nin bir gün içinde karşılaştığı durumlar görselde sırasıyla verilmiştir.\n\nGörsele göre aşağıdakilerden hangisi söylenebilir?",
           ["Ece'nin sabah ve öğle saatlerindeki sorumlulukları aynı gruba aittir.", "Ece'nin sınıf başkanlığı rolü ailesindeki rolünü belirlemiştir.",
            "Ece, akşam iki farklı gruptaki rolünün sorumlulukları arasında seçim yapmak durumunda kalmıştır.", "Ece'nin bütün rolleri kendi isteğiyle edindiği rollerdir."], "C", "zor", "Tip3b", "görselli", "şema", "gorseller/T04_13.svg", "b",
           "Farklı gruplardaki rollerin sorumlulukları aynı zamana denk gelebilir.", "17.00'de hem koro provası hem kardeşini parka götürme sorumluluğu vardır. Cevap C.",
           {"A": "Sabah koro, öğle sınıf grubuyla ilgilidir.", "B": "Başkanlık aile rolünü belirlemez.", "D": "Ablalık isteğe bağlı edinilmez."}, cizim=cz("akış şeması", "Sabah → Öğle → Akşam")))

set_yaz(OUT, dict(oc=OC, sinif=5, baslik="Sosyal Bilgiler 5 · SB.5.1.1 Gruplar ve Roller · Test 04", set_no="04"), S, G)
ozet(S)
