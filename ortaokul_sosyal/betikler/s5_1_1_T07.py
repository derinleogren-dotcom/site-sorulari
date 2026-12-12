import sys; sys.path.insert(0, '/home/claude/scripts')
from havuz_lib import *
OUT = sys.argv[1]
OC = "SB.5.1.1 Dâhil olduğu gruplar ve bu gruplardaki rolleri arasındaki ilişkileri çözümleyebilme"
G = {}; S = []
def cz(t, d): return {"tur": t, "tarif": d, "kaynak": "kod (svg)", "sizdirma": "yok"}

# 1 · K · A · Tip3h
S.append(Q("Beden eğitimi öğretmeni, öğrencilerine farklı spor gruplarındaki rolleri anlatmıştır. Ardından tahtaya \"kaleci, forvet, defans oyuncusu, kaptan\" rollerini yazmış ve bu rollerin hepsinin aynı anda bulunabileceği bir grup örneği istemiştir.\n\nÖğrencilerin vereceği doğru örnek aşağıdakilerden hangisi olabilir?",
           ["Futbol takımı", "Okul korosu", "Satranç kulübü", "Basketbol takımı"], "A", "kolay", "Tip3h", "bağlam", "metin", None, "a",
           "Roller, ait oldukları grubun amacına ve işleyişine göre belirlenir.", "Kaleci, forvet, defans ve kaptan futbol takımında bulunur. Cevap A.",
           {"B": "Korodaki roller şef, solist ve üyedir.", "C": "Satrançta bu roller yoktur.", "D": "Basketbolda kaleci yoktur."}))

# 2 · K · C · Tip4d
G['T07_02'] = kartlar([('Zeynep Hanım', 'Hafta sonları torunları Emre ile İpek’e masal anlatır.', dict(kiz=True, yetiskin=True, giysi=PAL[3], sac=3, gozluk=True)),
                       ('Emre', 'Ablasıyla birlikte dedesinin bahçesini sular.', dict(giysi=PAL[0], sac=1)),
                       ('İpek', 'Kardeşi Emre’nin ödevlerine yardım eder.', dict(kiz=True, giysi=PAL[2], sac=2))], 2, figur=True)
S.append(Q("Görseldeki kartlarda üç kişi ve bu kişilerin üstlendiği birer sorumluluk tanıtılmıştır.\n\nKartlardaki kişilerin ortak olarak dâhil olduğu grup aşağıdakilerden hangisidir?",
           ["Okul", "Mahalle derneği", "Aile", "Spor kulübü"], "C", "kolay", "Tip4d", "görselli", "resim", "gorseller/T07_02.svg", "a",
           "Büyükanne, torun, abla ve kardeş rolleri aile grubunda üstlenilir.", "Kartlarda büyükanne, torun ve kardeş ilişkisi vardır. Cevap C.",
           {"A": "Ödev yardımı evde yapılır; okul grubu değildir.", "B": "Dernekten söz edilmez.", "D": "Spor kulübüyle ilgili bilgi yoktur."}, cizim=cz("kişi kartları", "Üç aile üyesi")))

# 3 · K · D · Tip3l (sözel sütunlu)
S.append(Q("Öğretmen tahtaya \"torun, sınıf başkanı, gönüllü\" rollerini yazmış ve öğrencilerden bu rolleri edinilme biçimlerine göre sınıflandırmalarını istemiştir.\n\nBu rollerin doğru sınıflandırılması aşağıdakilerin hangisinde verilmiştir?",
           [["Sınıf başkanı", "Torun", "Gönüllü"], ["Torun", "Gönüllü", "Sınıf başkanı"], ["Gönüllü", "Sınıf başkanı", "Torun"], ["Torun", "Sınıf başkanı", "Gönüllü"]], "D", "kolay", "Tip3l", "bağlam", "metin", None, "a",
           "Roller doğuştan, seçimle ya da kişinin isteğiyle edinilebilir.", "Torunluk doğuştan, başkanlık seçimle, gönüllülük kişinin isteğiyledir. Cevap D.",
           {"A": "Torun ile sınıf başkanı yer değiştirmiş.", "B": "Seçim ve isteğe bağlı roller yer değiştirmiş.", "C": "Doğuştan ve isteğe bağlı roller yer değiştirmiş."},
           sutun=["Doğuştan", "Seçimle", "Kendi isteğiyle"]))

# 4 · K · B · Tip5c (tablo)
S.append(Q("Bir okul servisinde öğrencilerin rolleri ve sorumlulukları tabloda verilmiştir.\n\nTabloya göre aşağıdakilerden hangisi söylenebilir?",
           ["Servisteki bütün öğrencilerin sorumlulukları aynıdır.", "Kemer takmak serviste bütün öğrencilerin ortak sorumluluğudur.",
            "Eda'nın kemer takma sorumluluğu yoktur.", "Yolcu öğrenciler eksik öğrenciyi şoföre bildirir."], "B", "kolay", "Tip5c", "tablo", "tablo", None, "b",
           "Bir grupta herkesin ortak sorumlulukları ve rollere özgü ek sorumluluklar olabilir.", "Her iki satırda da kemer takmak vardır. Cevap B.",
           {"A": "Eda'nın ek sorumlulukları vardır.", "C": "Eda da kemerini takar.", "D": "Bu, Eda'nın sorumluluğudur."},
           tablo={"baslik": ["Rol", "Sorumluluklar"], "satirlar": [
               ["Servis sorumlusu öğrenci (Eda)", "Kemerini takar; herkesin kemerini taktığını kontrol eder; eksik öğrenciyi şoföre bildirir."],
               ["Yolcu öğrenciler (Can, Efe, Nur)", "Kemerini takar; yolculuk boyunca yerinde oturur."]]}))

# 5 · O · C · Tip4a
G['T07_05'] = zaman([('Eylül 2025', 'Okulun satranç kulübüne katıldı.', 'Rol: üye'), ('Aralık 2025', 'Kulüp turnuvasında maçları yönetti.', 'Rol: hakem'),
                     ('Mart 2026', 'Kulüp üyeleri onu bir dönemliğine başkan seçti.', 'Rol: kulüp başkanı'), ('Haziran 2026', 'Başkanlık süresi doldu; kulüpte kalmaya devam etti.', 'Rol: üye')], 'Deniz’in satranç kulübündeki yılı')
S.append(Q("Deniz'in okul satranç kulübünde geçirdiği bir yıl zaman şeridinde gösterilmiştir.\n\nZaman şeridine göre,\nI. Deniz aynı grupta farklı zamanlarda farklı roller üstlenmiştir.\nII. Deniz başkanlık süresi dolunca kulüpten ayrılmıştır.\nIII. Kulüpteki bazı roller belirli bir süre için üstlenilmektedir.\n\nyargılarından hangilerine ulaşılabilir?",
           ["Yalnız I", "I ve II", "I ve III", "II ve III"], "C", "orta", "Tip4a", "öncüllü + görselli", "şema", "gorseller/T07_05.svg", "b",
           "Bir gruptaki rol zamanla değişebilir; bazı roller süreli üstlenilir.", "Üye, hakem, başkan ve yeniden üye olmuştur (I); başkanlık bir dönemliktir (III); kulüpte kalmıştır (II yanlış). Cevap C.",
           {"A": "III de şeritte vardır.", "B": "II yanlıştır.", "D": "II yanlıştır."}, cizim=cz("zaman şeridi", "Deniz, satranç kulübü 2025–2026")))

# 6 · O · A · Tip3j (neden, görsel)
G['T07_06'] = balonlar([('Selin', 'Bugün Nermin Teyze’nin alışverişini yapmaya gittim. Kapıyı açınca Kaan’ın da biraz önce aynı alışverişi getirdiğini söyledi.', dict(kiz=True, giysi=PAL[1], sac=2)),
                        ('Kaan', 'Asıl sorun Hüseyin Amca. Bu hafta ona hiç kimse gitmemiş, ekmeği bile bitmiş.', dict(giysi=PAL[0], sac=1, ten=1))])
S.append(Q("Bir mahallede 8 gençten oluşan bir yardım grubu kurulmuştur. Grup, yaşlı 6 komşunun alışverişlerini yapmaktadır. Grup kurulurken kimin hangi komşuya gideceği konuşulmamıştır. Grubun iki üyesi arasında geçen konuşma görselde verilmiştir.\n\nGrupta yaşanan sorunun temel nedeni aşağıdakilerden hangisidir?",
           ["Grup üyeleri arasında görev dağılımı yapılmamış olması", "Grubun üye sayısının yardım bekleyen komşu sayısından az olması",
            "Komşuların alışveriş listelerinin çok uzun olması", "Grubun kurulmasından önce komşulara haber verilmesi"], "A", "orta", "Tip3j", "görselli", "resim", "gorseller/T07_06.svg", "b",
           "Grup içinde roller ve görevler paylaşılmazsa işler aksar.", "Kimin nereye gideceği belirlenmediği için bir komşuya iki kişi gitmiş, birine kimse gitmemiştir. Cevap A.",
           {"B": "8 üye, 6 komşudan fazladır.", "C": "Liste uzunluğundan söz edilmez.", "D": "Haber verilmesi sorunu açıklamaz."}, cizim=cz("diyalog", "Selin ve Kaan")))

# 7 · O · D · Tip5d (kesir)
G['T07_07'] = sutun_grafik('Sağlıklı yaşam kulübünde görev dağılımı', ['Etkinlik planlayıcı', 'Afiş hazırlayıcı', 'Sunucu', 'Görevsiz üye'], [3, 5, 4, 12], eksen='Öğrenci sayısı', ymax=14, adim=2)
S.append(Q("Sağlıklı yaşam kulübündeki 24 öğrencinin her biri ya bir görev üstlenmiş ya da görevsiz üye olarak kulüpte yer almıştır. Kulüpteki görev dağılımı grafikte gösterilmiştir.\n\nGrafiğe göre kulüpteki öğrencilerin kaçta kaçı bir görev üstlenmiştir?",
           ["1/8", "1/6", "1/3", "1/2"], "D", "orta", "Tip5d", "grafikli", "grafik", "gorseller/T07_07.svg", "b",
           "Grafikteki birkaç sütun birlikte okunarak oran bulunur.", "3 + 5 + 4 = 12; 12/24 = 1/2. Cevap D.",
           {"A": "Yalnız etkinlik planlayıcılar (3/24).", "B": "Yalnız sunucular (4/24).", "C": "Afiş hazırlayıcılar ve etkinlik planlayıcılar (8/24); sunucular atlanmış."}, cizim=cz("sütun grafiği", "3, 5, 4, 12")))

# 8 · O · B · Tip3k (uzun şıklı, görsel)
G['T07_08'] = balonlar([('Ozan', 'Okul bandosunda trampetçiyim. 23 Nisan töreninde bando yürüyüşü var. Ama ailem aynı sabah büyükannemi ziyarete gitmek istiyor.', dict(giysi=PAL[2], sac=1))])
S.append(Q("Görselde Ozan'ın yaşadığı bir durum verilmiştir. Bando öğretmeni, trampetçilerin yürüyüşte temposu tutmakla görevli olduğunu ve törenden bir hafta önce katılım listesini kesinleştireceğini duyurmuştur.\n\nOzan'ın iki rolünün sorumluluklarını dengeleyen en uygun davranış ve gerekçesi aşağıdakilerin hangisinde verilmiştir?",
           ["Ailesine hiç haber vermeden sabah erkenden törene gitmek; çünkü okulda üstlenilen görevler her zaman aile içindeki sorumluluklardan daha önemlidir.",
            "Durumu ailesine ve bando öğretmenine anlatıp törene katılmak, ziyareti tören sonrasına almayı önermek; çünkü böylece iki rolün sorumluluğu da gözetilir.",
            "Bando öğretmenine hiç haber vermeden törene katılmamak; çünkü bandoda başka trampetçiler de olduğundan onun yokluğu yürüyüşü hiçbir şekilde etkilemeyecektir.",
            "Trampetini bandodaki bir arkadaşına verip onun yerine çalmasını istemek; çünkü bir rolün sorumluluğu öğretmene sormadan istenilen herhangi bir kişiye devredilebilir."],
           "B", "orta", "Tip3k", "uzun şıklı", "resim", "gorseller/T07_08.svg", "b",
           "Farklı gruplardaki rollerin sorumlulukları iletişim ve planlamayla dengelenir.", "B, hem bandoya hem ailesine karşı sorumluluğunu gözetir. Cevap B.",
           {"A": "Aileyi yok sayar.", "C": "Bandoyu habersiz bırakır.", "D": "Rol öğretmene sorulmadan devredilemez."}, cizim=cz("konuşma balonu", "Ozan'ın ikilemi")))

# 9 · Z · A · Tip4c (olumsuz, görsel)
G['T07_09'] = kartlar([('Karar 1', 'Hafta sonu kahvaltısını her hafta başka bir aile üyesi hazırlayacak.', None), ('Karar 2', 'Evin en küçüğü Can, salondaki çiçekleri sulayacak.', None),
                       ('Karar 3', 'Anne ve baba, çocukların okul toplantılarına sırayla katılacak.', None), ('Karar 4', 'Abla Elif, kardeşi Can’ın ödevlerine yardım edecek.', None)], 2, baslik='AİLE TOPLANTISINDA ALINAN KARARLAR')
S.append(Q("Bir ailede yapılan toplantıda evdeki sorumlulukların paylaşılması için görseldeki kararlar alınmıştır.\n\nBu kararlara göre aşağıdakilerden hangisi <u>söylenemez</u>?",
           ["Ailedeki bütün sorumlulukları yalnızca anne ve baba üstlenmektedir.", "Bazı sorumluluklar ailenin bütün üyeleri tarafından paylaşılmaktadır.",
            "Can'ın ailedeki rolü ona da sorumluluk getirmektedir.", "Elif'in abla rolü, kardeşine karşı bir sorumluluk içermektedir."], "A", "zor", "Tip4c", "görselli", "şema", "gorseller/T07_09.svg", "b",
           "Aile içinde her üyenin rolüne uygun sorumlulukları vardır.", "Can ve Elif'in de sorumlulukları vardır. Cevap A.",
           {"B": "Kahvaltıyı herkes sırayla hazırlar.", "C": "Can çiçekleri sular.", "D": "Elif kardeşine ödevde yardım eder."}, kok_tipi="olumsuz", cizim=cz("karar kartları", "Aile toplantısı")))

# 10 · Z · C · Tip3i (sıralama)
S.append(Q("Tabloda dört öğrencinin farklı gruplardaki rolleri verilmiştir.\n\nTabloya göre öğrencilerin üstlendikleri toplam rol sayısına göre çoktan aza doğru sıralaması aşağıdakilerden hangisidir?",
           ["Ali, Cansu, Dila, Bora", "Cansu, Dila, Ali, Bora", "Cansu, Ali, Dila, Bora", "Cansu, Ali, Bora, Dila"], "C", "zor", "Tip3i", "tablo", "tablo", None, "a",
           "Kişi aynı grupta da birden fazla rol üstlenebilir.", "Cansu 5, Ali 4, Dila 3, Bora 2 rol üstlenir. Cevap C.",
           {"A": "Cansu'nun aile rolleri eksik sayılmış.", "B": "Dila'nın rolleri fazla, Ali'nin rolleri eksik sayılmış.", "D": "Dila'nın okuldaki iki rolünden biri sayılmamış."},
           tablo={"baslik": ["Öğrenci", "Ailedeki rolleri", "Okuldaki rolleri", "Okul dışındaki rolleri"], "satirlar": [
               ["Ali", "ağabey, torun", "öğrenci", "mahalle takımında kaleci"], ["Bora", "kardeş", "öğrenci", "–"],
               ["Cansu", "abla, torun, kuzen", "öğrenci", "halk dansları ekibinde solist"], ["Dila", "kardeş", "öğrenci, nöbetçi", "–"]]}))

# 11 · Z · B · Tip3d (yer değiştirme, görsel)
G['T07_11'] = akis([('1', 'Aday olmak isteyen öğrenciler belirlenir.'), ('2', 'Adaylar kendilerini sınıfa tanıtır.'), ('3', 'Oylar sayılır ve sonuç açıklanır.'),
                    ('4', 'Öğrenciler gizli oy kullanır.'), ('5', 'Seçilen başkan görevine başlar.')], yon='dikey')
S.append(Q("Bir öğrenci, sınıf başkanı seçiminin aşamalarını görseldeki gibi sıralamıştır. Öğretmeni, iki aşamanın yerinin yanlış olduğunu, bu iki aşamanın yerleri değiştirilirse sıralamanın doğru olacağını söylemiştir.\n\nYerleri değiştirilmesi gereken aşamalar hangileridir?",
           ["1 ve 2", "3 ve 4", "2 ve 4", "4 ve 5"], "B", "zor", "Tip3d", "görselli", "şema", "gorseller/T07_11.svg", "b",
           "Seçimle edinilen roller belirli bir süreç sonunda üstlenilir.", "Oylar sayılmadan önce oy kullanılmalıdır; 3 ve 4 yer değiştirmelidir. Cevap B.",
           {"A": "Aday belirleme tanıtımdan önce gelir.", "C": "Oylama tanıtımdan önce olamaz.", "D": "Başkan oylamadan sonra göreve başlar; 5 doğru yerdedir."}, cizim=cz("akış şeması", "Seçim aşamaları, ikisi yer değiştirmiş")))

# 12 · Z · D · Tip3c (varsayım, görsel)
G['T07_12'] = kavram('Okul futbol takımı', [('Antrenör', 'Ayla Öğretmen'), ('Kaptan', 'Efe'), ('Kaleci', 'Arda'), ('Oyuncular', '5–8. sınıf öğrencileri')])
S.append(Q("Okul futbol takımındaki roller şemada gösterilmiştir. Antrenör antrenmanları yönetir, kaleci kaleyi korur. Kaptan ise sahada takımı temsil eden oyuncudur.\n\nTakımda kaptan rolü hiç olmasaydı aşağıdakilerden hangisinin yaşanması beklenirdi?",
           ["Takımın antrenmanları yapılamazdı.", "Kalede duracak oyuncu kalmazdı.",
            "Takım hiçbir maça katılamazdı.", "Maçta hakemle takım adına konuşacak belirli bir oyuncu olmazdı."], "D", "zor", "Tip3c", "görselli", "şema", "gorseller/T07_12.svg", "b",
           "Bir rol ortadan kalkarsa o role ait sorumluluk sahipsiz kalır.", "Hakemle takım adına konuşmak kaptanın sorumluluğudur. Cevap D.",
           {"A": "Antrenmanları antrenör yönetir.", "B": "Kaleci rolü sürer.", "C": "Maça katılmak kaptan rolüne bağlı değildir."}, cizim=cz("kavram şeması", "Futbol takımı rolleri")))

set_yaz(OUT, dict(oc=OC, sinif=5, baslik="Sosyal Bilgiler 5 · SB.5.1.1 Gruplar ve Roller · Test 07", set_no="07"), S, G)
ozet(S)
