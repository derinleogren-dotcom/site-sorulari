import sys; sys.path.insert(0, '/home/claude/scripts')
from havuz_lib import *
OUT = sys.argv[1]
OC = "SB.5.1.1 Dâhil olduğu gruplar ve bu gruplardaki rolleri arasındaki ilişkileri çözümleyebilme"
G = {}; S = []
def cz(t, d): return {"tur": t, "tarif": d, "kaynak": "kod (svg)", "sizdirma": "yok"}

# 1 · K · B · Tip4d (görselden kavram çifti)
G['T06_01'] = balonlar([('Yusuf', 'Yaz tatilinde dedemlerin köyüne gittik. Amcamın oğullarıyla birlikte bahçede çalıştık. Dedem beni herkese “büyük torunum” diye tanıtıyor.', dict(giysi=PAL[5], sac=2))])
S.append(Q("Görselde Yusuf'un yaz tatilini anlattığı konuşma verilmiştir.\n\nYusuf'un konuşmasında sözünü ettiği grup ve bu gruptaki rolü aşağıdaki kavram çiftlerinden hangisiyle ifade edilir?",
           ["Okul – öğrenci", "Aile – torun", "Takım – kaptan", "Mahalle – komşu"], "B", "kolay", "Tip4d", "görselli", "resim", "gorseller/T06_01.svg", "a",
           "Geniş aile de bir gruptur; torunluk bu gruptaki bir roldür.", "Dedesi onu torunu olarak tanıtır. Cevap B.",
           {"A": "Tatil okulda geçmez.", "C": "Takımdan söz edilmez.", "D": "Köyde bulunmak komşuluk rolünü anlatmaz; dedesiyle akrabadır."}, cizim=cz("konuşma balonu", "Yusuf köy tatilini anlatıyor")))

# 2 · K · D · Tip3h (örnek)
S.append(Q("Sosyal bilgiler öğretmeni, rollerin farklı yollarla edinilebildiğini anlatmıştır. Tahtaya \"doğuştan\", \"görevlendirmeyle\", \"kendi isteğiyle\" ve \"seçimle\" ifadelerini yazmış ve öğrencilerden her biri için bir örnek bulmalarını istemiştir.\n\nAşağıdakilerden hangisi seçimle edinilen bir role örnek olabilir?",
           ["Kardeş", "Nöbetçi öğrenci", "Gönüllü", "Okul meclisi başkanı"], "D", "kolay", "Tip3h", "bağlam", "metin", None, "a",
           "Roller doğuştan, görevlendirmeyle, kişinin isteğiyle ya da seçimle edinilir.", "Meclis başkanı üyelerin oylarıyla seçilir. Cevap D.",
           {"A": "Kardeşlik doğuştandır.", "B": "Nöbetçilik görevlendirmeyle verilir.", "C": "Gönüllülük kişinin kendi isteğiyledir."}))

# 3 · K · A · Tip2c (eşleştirme, görsel kartlar)
G['T06_03'] = kartlar([('Aile', 'Anne, baba, çocuklar', None), ('Okul korosu', 'Şef, solist, koro üyeleri', None),
                       ('Kızılay gönüllüleri', 'Ekip başı, gönüllüler', None), ('Futbol takımı', 'Kaptan, kaleci, oyuncular', None)], 2)
S.append(Q("Görseldeki numaralı kartlarda dört grup ve bu gruplardaki bazı roller verilmiştir. Aşağıda ise bu grupların amaçları harflerle sıralanmıştır.\n\na) Afet ve ihtiyaç durumlarında insanlara yardım etmek\nb) Maçlarda takım olarak başarı elde etmek\nc) Üyelerinin bakımını, sevgisini ve güvenliğini sağlamak\nd) Şarkılarla etkinliklerde müzik sunmak\n\nGruplar ile amaçları aşağıdakilerin hangisinde doğru eşleştirilmiştir?",
           ["1-c, 2-d, 3-a, 4-b", "1-c, 2-b, 3-a, 4-d", "1-a, 2-d, 3-c, 4-b", "1-d, 2-c, 3-a, 4-b"], "A", "kolay", "Tip2c", "görselli", "şema", "gorseller/T06_03.svg", "a",
           "Her grup belirli bir amaç için bir araya gelir; roller bu amaca hizmet eder.", "Aile–bakım, koro–müzik, Kızılay–yardım, takım–maç. Cevap A.",
           {"B": "Koro ile takımın amaçları yer değiştirmiş.", "C": "Aile ile Kızılay'ın amaçları yer değiştirmiş.", "D": "Aile ile koronun amaçları yer değiştirmiş."}, cizim=cz("grup kartları", "Dört grup ve rolleri")))

# 4 · K · C · Tip5c (tablo)
S.append(Q("Yılmaz ailesi, evdeki işleri paylaşmak için bir tablo hazırlamış ve tabloyu buzdolabının kapağına asmıştır.\n\nTabloya göre aşağıdakilerden hangisi söylenebilir?",
           ["Evdeki bütün sorumlulukları anne üstlenmektedir.", "Kuzey'in ailede hiçbir sorumluluğu yoktur.",
            "Aile üyeleri ailedeki rollerine göre farklı sorumluluklar üstlenmiştir.", "Ece'nin sorumluluğu ailenin en büyük üyesi olmasından kaynaklanır."], "C", "kolay", "Tip5c", "tablo", "tablo", None, "b",
           "Aile içindeki roller farklı sorumluluklar getirir.", "Her üye rolüne uygun farklı bir iş üstlenmiştir. Cevap C.",
           {"A": "İşler paylaşılmıştır.", "B": "Kuzey oyuncaklarını toplar.", "D": "Ece abladır; ailenin en büyük üyesi değildir."},
           tablo={"baslik": ["Aile üyesi", "Ailedeki rolü", "Sorumluluğu"], "satirlar": [
               ["Ayşe Hanım", "anne", "İş dönüşü market alışverişini yapar."], ["Ali Bey", "baba", "Akşam yemeğini hazırlar."],
               ["Ece (10 yaşında)", "abla", "Kardeşine her akşam kitap okur."], ["Kuzey (6 yaşında)", "kardeş", "Oyuncaklarını toplar."]]}))

# 5 · O · D · Tip4a (öncüllü, görsel)
G['T06_05'] = kavram('Nil', [('Aile', 'Rol: kardeş'), ('Robotik takımı', 'Rol: kodlayıcı'), ('Sınıf mesaj grubu', 'Rol: üye'), ('Park temizlik grubu', 'Rol: sözcü')], dict(kiz=True, giysi=PAL[4], sac=3, ten=1))
S.append(Q("Nil, dâhil olduğu grupları ve bu gruplardaki rollerini zihin haritasında göstermiştir. Robotik takımı ve sınıf mesaj grubu okuluyla ilgilidir. Park temizlik grubunu ise mahallesindeki çocuklar kurmuştur ve grubun sözcüsü, grubun isteklerini muhtarlığa iletir.\n\nBuna göre,\nI. Nil'in dâhil olduğu grupların bazıları okul dışındadır.\nII. Nil'in rollerinin hepsi seçimle edinilmiştir.\nIII. Nil bazı gruplarda grubu adına konuşma sorumluluğu taşır.\n\nyargılarından hangilerine ulaşılabilir?",
           ["Yalnız I", "Yalnız III", "I ve II", "I ve III"], "D", "orta", "Tip4a", "öncüllü + görselli", "şema", "gorseller/T06_05.svg", "b",
           "Kişi okul içi ve dışındaki gruplarda farklı yollarla edinilmiş roller üstlenir.",
           "Aile ve park grubu okul dışıdır (I); sözcü grubu adına konuşur (III); kardeşlik seçimle edinilmez (II). Cevap D.",
           {"A": "III de doğrudur.", "B": "I de doğrudur.", "C": "II yanlıştır."}, cizim=cz("zihin haritası", "Nil: dört grup")))

# 6 · O · B · Tip3j (neden)
S.append(Q("Bir ortaokulun robotik takımında her öğrencinin bir rolü vardır: Ayşe tasarımcı, Burak montajcı, Cemre kodlayıcı, Deniz ise takım kaptanıdır. Yarışma günü Cemre hastalanmış ve yarışmaya gelememiştir. Takımda Cemre'nin yazdığı programı değiştirmeyi bilen kimse olmadığı için robot görevleri tamamlayamamıştır. Takımın robotu diğer takımlarınkinden küçüktü ancak kurallara uygundu. Yarışma kuralları gereği kaptanlar yarışmada konuşma yapmamıştır.\n\nTakımın görevleri tamamlayamamasının temel nedeni aşağıdakilerden hangisidir?",
           ["Takım üyelerinin farklı rolleri olması", "Kodlayıcı rolünü üstlenebilecek başka bir üyenin bulunmaması",
            "Takımın robotunun diğer takımlarınkinden küçük olması", "Takım kaptanının yarışmada konuşma yapmaması"], "B", "orta", "Tip3j", "bağlam", "metin", None, "b",
           "Bir rol boş kaldığında ve o rolün sorumluluğunu üstlenen olmadığında grubun işleyişi aksar.", "Programı değiştirebilecek tek kişi gelmemiştir. Cevap B.",
           {"A": "İş bölümü başarısızlığın nedeni değildir.", "C": "Robot kurallara uygundur.", "D": "Kurallar gereği hiçbir kaptan konuşmamıştır."}))

# 7 · O · A · Tip5a (öncüllü, grafik)
G['T06_07'] = sutun_grafik('Gönüllü kulübündeki üye sayısı', ['Eylül', 'Ekim', 'Kasım', 'Aralık'], [8, 12, 12, 20], eksen='Üye sayısı', ymax=22, adim=2)
S.append(Q("Bir okulun gönüllü kulübündeki üye sayısının aylara göre değişimi grafikte verilmiştir. Kulüpte her ay bir başkan ve bir sekreter görev yapmaktadır. Aralık ayında üye sayısı artınca üyeler, kayıtların düzenli tutulması için ikinci bir sekreter seçmiştir.\n\nBuna göre,\nI. Kulübün üye sayısı en çok kasım ile aralık arasında artmıştır.\nII. Aralık ayında kulüpte sekreter rolünü iki kişi üstlenmiştir.\nIII. Ekim ve kasım aylarında kulübe aynı öğrenciler üyedir.\n\nyargılarından hangilerine ulaşılabilir?",
           ["I ve II", "I ve III", "II ve III", "I, II ve III"], "A", "orta", "Tip5a", "öncüllü + grafikli", "grafik", "gorseller/T06_07.svg", "b",
           "Grup büyüdükçe iş bölümü ve rol sayısı artabilir.", "Artışlar 4, 0, 8'dir (I). Aralıkta iki sekreter vardır (II). Sayının aynı kalması üyelerin aynı olduğunu göstermez (III). Cevap A.",
           {"B": "III'e ulaşılamaz.", "C": "III'e ulaşılamaz.", "D": "III'e ulaşılamaz."}, cizim=cz("sütun grafiği", "8, 12, 12, 20")))

# 8 · O · C · Tip3k (uzun şıklı)
S.append(Q("Kuzey, 5/A sınıfının okul meclisindeki temsilcisidir. Okul meclisi her sınıftan bir gezi önerisi istemiştir. Sınıfta bazı öğrenciler müze gezisini, bazıları ise hayvanat bahçesi gezisini önermiştir. Kuzey ise hayvanat bahçesine gitmeyi daha çok istemektedir.\n\nKuzey'in temsilci rolüne en uygun davranışı ve gerekçesi aşağıdakilerin hangisinde verilmiştir?",
           ["Kendi istediği hayvanat bahçesi gezisini önermek; çünkü temsilci seçildiği için sınıf adına karar verme yetkisi yalnızca ona aittir.",
            "Önerileri meclise götürmeden kararı öğretmenine bırakmak; çünkü temsilcinin görevi önerileri toplamak değil, öğretmenin kararlarını sınıfa duyurmaktır.",
            "Sınıfta oylama yapıp çoğunluğun tercih ettiği öneriyi meclise götürmek; çünkü temsilci, sınıfın ortak görüşünü yansıtmakla sorumludur.",
            "Müze önerisini götürmek; çünkü bu öneriyi yapan öğrenci sınıf başkanının yakın arkadaşı olduğu için onun önerisine öncelik verilmelidir."],
           "C", "orta", "Tip3k", "uzun şıklı", "metin", None, "b",
           "Temsilci kendi isteğini değil, temsil ettiği grubun ortak görüşünü taşır.", "Oylama sınıfın ortak görüşünü ortaya çıkarır. Cevap C.",
           {"A": "Temsilci tek başına karar vermez.", "B": "Önerileri iletmek temsilcinin görevidir.", "D": "Kişisel yakınlık temsil ölçütü değildir."}))

# 9 · O · B · Tip4c (yargı, görsel kartlar)
G['T06_09'] = kartlar([('Ayla · Afiş', 'Kermesin afişlerini hazırlar ve okul panosuna asar.', dict(kiz=True, giysi=PAL[2])),
                       ('Bora · Kasa', 'Satışlarda para üstünü verir, geliri deftere yazar.', dict(giysi=PAL[0], sac=1)),
                       ('Cem · Mutfak', 'Ailesiyle birlikte kermes için kek pişirir.', dict(giysi=PAL[1], ten=1)),
                       ('Dilek · Stant', 'Masaları düzenler, ürünleri etiketleyip yerleştirir.', dict(kiz=True, giysi=PAL[3], sac=2))], 2, figur=True, baslik='5/C SINIFI KERMES HAZIRLIĞI')
S.append(Q("5/C sınıfı, kütüphanesine kitap almak için bir kermes düzenlemiştir. Öğrencilerin kermesteki görevleri görseldeki kartlarda verilmiştir. Kermes sonunda hedeflenen gelire ulaşılmıştır.\n\nGörseldeki bilgilere göre aşağıdaki yorumlardan hangisi doğrudur?",
           ["Kermesteki bütün görevleri tek bir öğrenci üstlenmiştir.", "Kermesin başarısı, öğrencilerin farklı rollerini yerine getirmesine bağlıdır.",
            "Bora'nın görevi kermesin afişlerini hazırlamaktır.", "Öğrencilerin kermesteki rolleri ailelerindeki rolleriyle aynıdır."], "B", "orta", "Tip4c", "görselli", "resim", "gorseller/T06_09.svg", "b",
           "Ortak amaca, üyelerin farklı rollerini yerine getirmesiyle ulaşılır.", "Dört öğrencinin dört ayrı görevi kermesi tamamlamıştır. Cevap B.",
           {"A": "Dört öğrenci görev almıştır.", "C": "Bora kasadadır.", "D": "Kermes rolleri sınıf içinde verilmiştir."}, cizim=cz("görev kartları", "Kermes: afiş, kasa, mutfak, stant")))

# 10 · Z · D · Tip3i (sıralama, görsel)
G['T06_10'] = kartlar([('Rol dağılımı', 'Üyeler aralarından başkan, sekreter ve sözcü seçer.', None), ('Ortak amaç', 'Oyun alanlarını korumak isteyen çocuklar bir araya gelir.', None),
                       ('Görevlerin yapılması', 'Her üye kendi rolünün sorumluluklarını yerine getirir.', None), ('Kurallar', 'Toplantılarda nasıl davranılacağına dair kurallar belirlenir.', None)], 2)
S.append(Q("Görseldeki kartlarda Ayşe'nin mahallesindeki çocuk meclisinin kuruluş aşamaları karışık sırayla verilmiştir. Ayşe, başkanı hangi yolla seçeceklerini toplantı kurallarında önceden belirlediklerini söylemiştir.\n\nBuna göre kartların oluş sırasına göre doğru sıralaması aşağıdakilerden hangisidir?",
           ["1 - 2 - 3 - 4", "2 - 1 - 4 - 3", "4 - 2 - 1 - 3", "2 - 4 - 1 - 3"], "D", "zor", "Tip3i", "görselli", "şema", "gorseller/T06_10.svg", "b",
           "Grup ortak amaçla kurulur, kurallarını belirler, rollerini dağıtır ve roller yerine getirilir.", "Önce ortak amaç (2) olur; seçim yolu kurallarda belirlendiği için kurallar (4) rol dağılımından (1) önce gelir; en son görevler yapılır (3). Cevap D.",
           {"A": "Kart numaraları aşama sırası sanılmış.", "B": "Kurallar ile roller yer değiştirmiş.", "C": "Kurallar amaçtan önce konmuş."}, cizim=cz("aşama kartları", "Dört aşama, karışık")))

# 11 · Z · A · Tip3d (düzeltme, görsel)
G['T06_11'] = kavram('Okuldaki gruplar', [('Okul aile birliği', 'Rol: veli temsilcisi'), ('Okul meclisi', 'Rol: sınıf temsilcisi'), ('Okul korosu', 'Rol: kaleci'), ('Okul futbol takımı', 'Rol: solist')])
S.append(Q("Bir öğrenci, okuldaki bazı grupları ve bu gruplarda üstlenilebilecek birer rolü şemadaki gibi göstermiştir. Öğretmeni, şemada iki dalda hata yapıldığını ve tek bir değişiklikle şemanın doğru hâle getirilebileceğini söylemiştir.\n\nŞemanın doğru hâle gelmesi için aşağıdakilerden hangisi yapılmalıdır?",
           ["Okul korosu ile okul futbol takımı dallarındaki rollerin yerleri değiştirilmelidir.", "Okul meclisi dalındaki rol \"veli temsilcisi\" yapılmalıdır.",
            "Okul aile birliği dalı şemadan çıkarılmalıdır.", "Okul korosu dalındaki rol \"sınıf temsilcisi\" yapılmalıdır."], "A", "zor", "Tip3d", "görselli", "şema", "gorseller/T06_11.svg", "a",
           "Her rol, ait olduğu grubun amacına uygun olmalıdır.", "Kaleci futbol takımına, solist koroya aittir; yer değiştirmeleri iki hatayı birlikte düzeltir. Cevap A.",
           {"B": "Meclisteki rol doğrudur.", "C": "Veli temsilcisi okul aile birliğinde doğru bir roldür.", "D": "Tek hatayı düzeltir, takımdaki hata kalır; ayrıca sınıf temsilcisi koroda bir rol değildir."}, cizim=cz("kavram şeması", "İki dalda hatalı rol")))

# 12 · Z · C · Tip3c (varsayım, görsel)
G['T06_12'] = balonlar([('Ali', '5/A sınıfı temsilcisiyim. Sınıfımızın kantinde meyve satılması önerisini okul meclisine ben ilettim.', dict(giysi=PAL[0], sac=1)),
                        ('Selma Hanım', 'Meclisteki temsilciler sayesinde öğrencilerin isteklerini öğreniyor, kararlarımızda bunları dikkate alıyoruz.', dict(kiz=True, yetiskin=True, giysi=PAL[3], gozluk=True))])
S.append(Q("Görselde okul meclisi toplantısında söz alan sınıf temsilcisi Ali ile müdür yardımcısı Selma Hanım'ın konuşmaları verilmiştir.\n\nOkul meclisinde sınıf temsilcisi rolü hiç olmasaydı ve meclis yalnızca öğretmenlerden oluşsaydı aşağıdakilerden hangisi beklenirdi?",
           ["Öğrencilerin okul dışındaki grupları ortadan kalkardı.", "Sınıf başkanlarının sınıf içindeki görevleri sona ererdi.",
            "Öğrencilerin önerilerinin okul yönetimine ulaşması zorlaşırdı.", "Öğretmenlerin derslerdeki rolleri tamamen değişirdi."], "C", "zor", "Tip3c", "görselli", "resim", "gorseller/T06_12.svg", "b",
           "Temsilci rolü, grubun görüşlerini daha büyük bir gruba taşır.", "Öneriler meclise temsilciler aracılığıyla ulaşmaktadır. Cevap C.",
           {"A": "Okul dışı gruplar meclise bağlı değildir.", "B": "Sınıf başkanlığı sınıf içinde sürer.", "D": "Derslerdeki roller meclisle ilgili değildir."}, cizim=cz("diyalog", "Temsilci ve müdür yardımcısı")))

# 13 · Z · A · Tip3f (problem durumu)
S.append(Q("Bir izci grubu kamp hazırlığı yapmıştır. Kamp günü çadırlar kurulmamış, yiyecekler ise iki kez satın alınmıştır. Grup lideri, bazı üyelerin \"Nasılsa başkası yapar.\" diye düşündüğünü, bazılarının da başkasının işini yaptığını fark etmiştir.\n\nGrup liderinin bu sorunu çözmek için öncelikle yapması gereken aşağıdakilerden hangisidir?",
           ["Görevleri dağıtıp her üyenin rolünü açıkça belirlemek", "Hazırlık işlerinin tamamını tek başına kendisi üstlenmek", "Gruba yeni üyeler alarak kamp ekibinin sayısını artırmak", "Kampı ertelemek ve hazırlığı bir sonraki yıla bırakmak"], "A", "zor", "Tip3f", "bağlam", "metin", None, "b",
           "Rolleri belli olmayan grupta işler aksar ya da tekrarlanır; açık rol dağılımı grubun amacına ulaşmasını sağlar.", "Sorunun kaynağı kimin ne yapacağının belli olmamasıdır; görevler dağıtılıp roller belirlenmelidir. Cevap A.",
           {"B": "Tek kişinin her işi yapması grup çalışmasını ortadan kaldırır.", "C": "Üye sayısı artsa da roller belirsiz kalır.", "D": "Sorunu çözmez, yalnızca erteler."}))

set_yaz(OUT, dict(oc=OC, sinif=5, baslik="Sosyal Bilgiler 5 · SB.5.1.1 Gruplar ve Roller · Test 06", set_no="06"), S, G)
ozet(S)
