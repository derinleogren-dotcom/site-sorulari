import sys; sys.path.insert(0, '/home/claude/scripts')
from havuz_lib import *
OUT = sys.argv[1]
OC = "SB.5.1.1 Dâhil olduğu gruplar ve bu gruplardaki rolleri arasındaki ilişkileri çözümleyebilme"
G = {}; S = []
def cz(t, d): return {"tur": t, "tarif": d, "kaynak": "kod (svg)", "sizdirma": "yok"}

# 1 · K · A · Tip4
G['T03_01'] = balonlar([('Tuna', 'Anneannemin ilk torunuyum; bayramlarda kuzenlerimi kapıda ben karşılarım.', dict(giysi=PAL[0])),
                        ('Melek', 'Okul bandosunda trampet çalıyorum ve törenlerde yürüyüşe katılıyorum.', dict(kiz=True, giysi=PAL[2], sac=2)),
                        ('Kuzey', 'Bu yıl izci grubuna katıldım; kamp malzemelerinden ben sorumluyum.', dict(giysi=PAL[1], sac=1, ten=1)),
                        ('Defne', 'Sınıfımızın kitap köşesi sorumlusu benim; kitapları ben düzenlerim.', dict(kiz=True, giysi=PAL[3], sac=3))], sutun=2)
S.append(Q("Öğrenciler, dâhil oldukları gruplardan birindeki rollerini görseldeki gibi anlatmıştır. Öğretmen, bu gruplardan yalnızca birinin kişinin doğuştan üyesi olduğu bir grup olduğunu belirtmiştir.\n\nBuna göre doğuştan üyesi olduğu gruptaki rolünü anlatan öğrenci hangisidir?",
           ["Tuna", "Melek", "Kuzey", "Defne"], "A", "kolay", "Tip4d", "görselli", "resim", "gorseller/T03_01.svg", "a",
           "Aile, kişinin doğuştan dâhil olduğu gruptur; torunluk ve kardeşlik doğuştan gelen rollerdir.",
           "Tuna ailesindeki torun rolünü anlatmıştır. Cevap A.",
           {"B": "Bandoya sonradan katılınır.", "C": "İzci grubuna katılmak isteğe bağlıdır.", "D": "Sınıftaki görev sonradan verilir."}, cizim=cz("konuşma balonları", "Dört öğrenci, dört rol")))

# 2 · K · C · Tip4b (sütunlu)
G['T03_02'] = kavram('Okul Korosu', [('Koro şefi', 'müzik öğretmeni'), ('Solist', 'Elif'), ('Koro üyeleri', '5 ve 6. sınıflar'), ('Piyano eşliği', 'Berk')])
S.append(Q("Okul korosunun bu yılki konser hazırlığında kimin hangi rolü üstlendiği şemada gösterilmiştir. Koroda yer alan Elif ve Berk 6. sınıf öğrencisidir.\n\nŞemaya göre korodaki öğretmenin rolü ile öğrencilerin rolleri aşağıdakilerin hangisinde doğru verilmiştir?",
           [["Solist", "Koro şefi, piyano eşliği"], ["Koro şefi", "Piyano eşliği"], ["Koro şefi", "Solist, koro üyesi, piyano eşliği"], ["Piyano eşliği", "Solist, koro üyesi"]], "C", "kolay", "Tip4b", "görselli", "şema", "gorseller/T03_02.svg", "a",
           "Bir grupta farklı kişiler farklı roller üstlenir.", "Şef öğretmendir; solist, üyeler ve piyanist öğrencidir. Cevap C.",
           {"A": "Şef öğretmendir, öğrenci değildir.", "B": "Solist ve üyeler eksik.", "D": "Piyanist Berk'tir, öğretmen değildir."},
           sutun=["Öğretmenin rolü", "Öğrencilerin rolleri"], cizim=cz("kavram şeması", "Okul korosu rolleri"), sur=2))

# 3 · K · B · Tip3h (kavram)
S.append(Q("Okulun çevre kulübü, okul bahçesine fidan dikmek için bir etkinlik düzenlemiştir. Kulüp üyeleri önce bir toplantı yapmış ve görevleri paylaşmıştır. Etkinlik günü Aslı fidanları bahçeye taşımış, Ömer çukurları kazmış, Nil ise dikilen fidanları sulamıştır. Akşamüstü bütün fidanlar dikilmiştir.\n\nKulüp üyelerinin bu etkinlikteki çalışma biçimi aşağıdaki kavramlardan hangisiyle en iyi açıklanır?",
           ["Rol çatışması", "İş bölümü", "Gruptan ayrılma", "Doğuştan edinilen rol"], "B", "kolay", "Tip3h", "bağlam", "metin", None, "b",
           "İş bölümünde her üye ortak amaca kendi rolüyle katkı verir.", "Üyeler görevleri paylaşarak fidan dikme amacına ulaşmıştır. Cevap B.",
           {"A": "Rollerin sorumlulukları çakışmamıştır.", "C": "Kimse gruptan ayrılmamıştır.", "D": "Kulüp görevleri sonradan paylaştırılır."}, sur=2))

# 4 · K · D · Tip5 (tablo)
S.append(Q("Tabloda dört kişinin dâhil olduğu bir grup, bu gruptaki rolü ve bu rolü nasıl edindiği yazılmıştır. Ancak tablodaki satırlardan birinde rolün edinilme biçimi yanlış yazılmıştır.\n\nYanlış bilginin yer aldığı satır hangisidir?",
           ["1", "2", "3", "4"], "D", "kolay", "Tip3d", "tablo", "tablo", None, "a",
           "Bazı roller doğuştan, bazıları seçimle, bazıları kişinin isteğiyle edinilir.", "Torunluk seçimle edinilmez, doğuştandır. Cevap D.",
           {"A": "Kardeşlik doğuştandır.", "B": "Sınıf başkanı seçilir.", "C": "Gönüllülük kişinin isteğiyle olur."},
           tablo={"baslik": ["Satır", "Kişi", "Grup", "Rol", "Edinilme biçimi"], "satirlar": [
               ["1", "Ayla", "Aile", "kardeş", "doğuştan"], ["2", "Burak", "5/C sınıfı", "sınıf başkanı", "seçimle"],
               ["3", "Ceren", "Kızılay gönüllüleri", "gönüllü", "kendi isteğiyle"], ["4", "Doruk", "Aile", "torun", "seçimle"]]}))

# 5 · O · A · Tip5 (daire grafik)
G['T03_05'] = daire_grafik('Mahalle gönüllü grubunda görev dağılımı', ['Toplama ekibi: 8 kişi', 'Dağıtım ekibi: 6 kişi', 'Kayıt ekibi: 4 kişi', 'Duyuru ekibi: 2 kişi'], [8, 6, 4, 2])
S.append(Q("Bir mahallede kurulan gönüllü grubu, ihtiyaç sahibi ailelere kışlık giysi ulaştırmak için çalışmaktadır. Gruptaki 20 üyenin her biri yalnızca bir ekipte görev almaktadır. Grubun görev dağılımı grafikte gösterilmiştir.\n\nGrafiğe göre aşağıdakilerden hangisi söylenebilir?",
           ["Grupta en çok üye toplama ekibinde görev almaktadır.", "Kayıt ekibindeki üye sayısı dağıtım ekibindekinden fazladır.",
            "Grubun bütün üyeleri aynı görevi yapmaktadır.", "Duyuru ekibindeki üyeler aynı zamanda dağıtım ekibinde çalışmaktadır."], "A", "orta", "Tip5c", "grafikli", "grafik", "gorseller/T03_05.svg", "b",
           "Grafik, grup içindeki iş bölümünü ve rollerin dağılımını gösterir.", "Toplama ekibi 8 kişiyle en kalabalık ekiptir. Cevap A.",
           {"B": "4 < 6.", "C": "Dört farklı ekip vardır.", "D": "Her üye yalnızca bir ekiptedir."}, cizim=cz("daire grafiği", "8, 6, 4, 2")))

# 6 · O · B · Tip4
G['T03_06'] = kartlar([('Ece · Yayın sorumlusu', 'Hangi haberlerin yayımlanacağına ekiple birlikte karar verir.', dict(kiz=True, giysi=PAL[2])),
                       ('Kaan · Muhabir', 'Okuldaki etkinliklerde öğrenci ve öğretmenlerle röportaj yapar.', dict(giysi=PAL[0], sac=1)),
                       ('Nisa · Fotoğrafçı', 'Gazetedeki haberler için etkinliklerde fotoğraf çeker.', dict(kiz=True, giysi=PAL[1], sac=2, ten=1)),
                       ('Emir · Tasarımcı', 'Yazıları ve fotoğrafları gazetenin sayfalarına yerleştirir.', dict(giysi=PAL[3], ten=2))], 2, figur=True, baslik='OKUL GAZETESİ EKİBİ')
S.append(Q("Okul gazetesi ekibindeki öğrencilerin rolleri ve sorumlulukları görseldeki kartlarda verilmiştir. Gazetenin bu ayki sayısında okul kermesiyle ilgili bir haber yer almaktadır. Haberde öğrencilerle yapılan röportaj vardır ancak kermesten hiç fotoğraf bulunmamaktadır.\n\nBu eksikliğin, hangi öğrencinin rolünün sorumluluğunu yerine getirmemesinden kaynaklandığı söylenebilir?",
           ["Ece", "Nisa", "Kaan", "Emir"], "B", "orta", "Tip3j", "görselli", "resim", "gorseller/T03_06.svg", "b",
           "Bir rolün sorumluluğu yerine getirilmediğinde grubun ortak ürünü eksik kalır.", "Fotoğraf çekmek Nisa'nın sorumluluğudur. Cevap B.",
           {"A": "Ece karar verir, fotoğraf çekmez.", "C": "Röportaj yapılmıştır.", "D": "Emir ancak çekilen fotoğrafı yerleştirebilir."}, cizim=cz("görev kartları", "Gazete ekibi dört rol")))

# 7 · O · D · Tip1
S.append(Q("Murat, hafta sonları amcasının fırınında ona yardım etmektedir. Okulda ise matematik kulübünün başkanıdır. Geçen hafta Murat, kulübün yarışmaya hazırlık toplantısını yapmayı unutmuştur. Bu yüzden kulüp üyeleri bir araya gelememiş ve yarışma için çalışma planını belirleyememiştir. Ertesi gün üyeler Murat'a toplantı günüyle ilgili bir duyuru beklediklerini söylemiştir.\n\nBuna göre,\nI. Bir rolün sorumlulukları yerine getirilmediğinde grubun işleyişi aksayabilir.\nII. Murat'ın kulüpteki rolü, ailesindeki rolünün bir sonucudur.\nIII. Grup üyeleri, gruptaki rolleri olan kişilerden belirli davranışlar bekler.\n\nyargılarından hangilerine ulaşılabilir?",
           ["Yalnız I", "Yalnız II", "I ve II", "I ve III"], "D", "orta", "Tip1", "öncüllü", "metin", None, "b",
           "Rol, gruptaki diğer üyelerin beklentilerini de belirler.", "Toplantı yapılamamıştır (I); üyeler başkandan duyuru beklemiştir (III). Kulüp rolü ailesinden kaynaklanmaz (II). Cevap D.",
           {"A": "III de metinden çıkar.", "B": "II metinle desteklenmez.", "C": "II'ye ulaşılamaz."}))

# 8 · O · C · Tip2 (eşleştirme, görsel kartlar)
G['T03_08'] = kartlar([('Sınıf başkanı', 'Grup: 5/A sınıfı', None), ('Kulüp sekreteri', 'Grup: satranç kulübü', None),
                       ('Takım kaptanı', 'Grup: voleybol takımı', None), ('Abla', 'Grup: aile', None)], 2)
S.append(Q("Görseldeki numaralı kartlarda dört rol ve bu rollerin ait olduğu gruplar verilmiştir. Aşağıda ise bu rollere ait birer sorumluluk harflerle sıralanmıştır.\n\na) Toplantı notlarını yazar, turnuva listesini tutar.\nb) Maç öncesinde takım arkadaşlarını motive eder, hakemle konuşur.\nc) Kardeşinin okul çantasını hazırlamasına yardım eder.\nd) Sınıfın istek ve önerilerini öğretmene iletir.\n\nKartlar ile sorumluluklar aşağıdakilerin hangisinde doğru eşleştirilmiştir?",
           ["1-a, 2-d, 3-b, 4-c", "1-d, 2-b, 3-a, 4-c", "1-d, 2-a, 3-b, 4-c", "1-c, 2-a, 3-b, 4-d"], "C", "orta", "Tip2c", "görselli", "şema", "gorseller/T03_08.svg", "a",
           "Her rolün kendine özgü sorumlulukları vardır.", "Başkan önerileri iletir (d), sekreter not tutar (a), kaptan takımı yönetir (b), abla kardeşine yardım eder (c). Cevap C.",
           {"A": "Not tutmak başkanın değil sekreterin işidir.", "B": "Sekreter ile kaptanın sorumlulukları yer değiştirmiş.", "D": "Başkan ile ablanın sorumlulukları yer değiştirmiş."}, cizim=cz("rol kartları", "Dört rol ve grup")))

# 9 · O · A · Tip3 · uzun şıklı + görsel
G['T03_09'] = balonlar([('Öğretmen', 'Bu yıl okulumuzda bir afet gönüllüleri grubu kuracağız. Gruptaki her öğrencinin bir görevi olacak.', dict(yetiskin=True, giysi=PAL[5], sac=1, gozluk=True)),
                        ('Asel', 'Ben ilk yardım kursunda öğrendiklerimi grup arkadaşlarıma anlatmak ve onlara kısa sunumlar hazırlamak istiyorum.', dict(kiz=True, giysi=PAL[4], sac=2))])
S.append(Q("Görselde sosyal bilgiler öğretmeni ile Asel arasında geçen bir konuşma verilmiştir.\n\nKonuşmaya göre Asel'in bu grupta üstlenmek istediği rol ve bu rolün gruba katkısı aşağıdakilerin hangisinde doğru verilmiştir?",
           ["Bilgilendirme sorumlusu olmak istemektedir; böylece grup üyelerinin ilk yardım bilgisinin artmasına ve afetlere hazırlıklı olmasına katkı sağlayabilir.",
            "Grubun başkanı olmak istemektedir; böylece grup toplantılarını yönetip üyeler arasında görev dağılımını yaparak grubun düzenli ve uyumlu çalışmasını sağlayabilir.",
            "Duyuru sorumlusu olmak istemektedir; böylece grubun yapacağı tatbikatların tarihlerini okul panosunda ve sınıflarda arkadaşlarına duyurabilir.",
            "Malzeme sorumlusu olmak istemektedir; böylece grubun deprem çantalarını hazırlayıp okul deposundaki eksik malzemelerin listesini tutabilir."],
           "A", "orta", "Tip3k", "uzun şıklı", "resim", "gorseller/T03_09.svg", "b",
           "Üyenin üstlendiği rol, bilgi ve becerisiyle gruba katkı sağlar.", "Asel öğrendiklerini anlatmak istediği için bilgilendirme rolünü üstlenmek ister. Cevap A.",
           {"B": "Asel yönetmekten değil anlatmaktan söz eder.", "C": "Asel duyuru değil bilgi aktarımı yapmak ister.", "D": "Malzemeden söz etmemiştir."}, cizim=cz("diyalog", "Öğretmen ve Asel"), sur=2))

# 10 · Z · D · Tip4 · olumsuz
G['T03_10'] = kavram('Hakan', [('Aile', 'Rol: ağabey'), ('Okul meclisi', 'Rol: temsilci'), ('Bisiklet kulübü', 'Rol: üye'), ('Mahalle kütüphanesi', 'Rol: gönüllü')], dict(giysi=PAL[0], sac=1, ten=1))
S.append(Q("Hakan, dâhil olduğu grupları ve bu gruplardaki rollerini bir zihin haritasında göstermiştir. Okul meclisine sınıf arkadaşlarının oylarıyla seçilmiştir. Bisiklet kulübü ve mahalle kütüphanesi okulunun dışındadır.\n\nHaritadaki bilgilere göre Hakan ile ilgili aşağıdakilerden hangisi <u>söylenemez</u>?",
           ["En az bir rolü seçimle belirlenmiştir.", "Okul dışındaki gruplara da dâhildir.",
            "Ailesinde kendisinden küçük en az bir kardeşi vardır.", "Dâhil olduğu bütün gruplar aynı amaç için kurulmuştur."], "D", "zor", "Tip4c", "görselli", "şema", "gorseller/T03_10.svg", "a",
           "Kişinin dâhil olduğu grupların amaçları farklıdır.", "Aile, meclis, bisiklet kulübü ve kütüphane gönüllüleri farklı amaçlarla bir araya gelir. Cevap D.",
           {"A": "Temsilcilik seçimledir.", "B": "Kulüp ve kütüphane okul dışındadır.", "C": "Ağabey olması küçük kardeşi olduğunu gösterir."},
           kok_tipi="olumsuz", cizim=cz("zihin haritası", "Hakan: dört grup")))

# 11 · Z · B · Tip1 · öncüllü + görsel
G['T03_11'] = zaman([('2023', 'Okul tiyatro kulübü 6 üyeyle kuruldu. Bütün üyeler oyuncuydu.', None),
                     ('2024', 'Üye sayısı 15 oldu. Işık, ses ve dekor sorumluları belirlendi.', None),
                     ('2025', 'Üyeler oylamayla bir kulüp başkanı ve bir sekreter seçti.', None),
                     ('2026', 'Kulüp, başka bir okulla ilk kez ortak oyun hazırladı.', None)], 'Tiyatro kulübünün gelişimi')
S.append(Q("Bir ortaokulun tiyatro kulübünün yıllar içindeki gelişimi zaman şeridinde gösterilmiştir.\n\nZaman şeridine göre,\nI. Kulübün üye sayısı arttıkça üyeler arasındaki iş bölümü de artmıştır.\nII. Kulübün kurulduğu yıl üyelerin hepsi aynı rolü üstlenmiştir.\nIII. Kulüpte seçimle belirlenen roller kuruluş yılında da bulunmaktadır.\n\nyargılarından hangilerine ulaşılabilir?",
           ["Yalnız I", "I ve II", "I ve III", "II ve III"], "B", "zor", "Tip4a", "öncüllü + görselli", "şema", "gorseller/T03_11.svg", "b",
           "Grup büyüdükçe yeni roller ortaya çıkar ve iş bölümü artar.", "2024'te yeni roller eklenmiştir (I); 2023'te herkes oyuncudur (II); seçimle belirlenen roller 2025'te ortaya çıkmıştır (III yanlış). Cevap B.",
           {"A": "II de şeritte vardır.", "C": "III yanlıştır.", "D": "III yanlıştır."}, cizim=cz("zaman şeridi", "Tiyatro kulübü 2023–2026")))

# 12 · Z · C · Tip5d (sayısal ilişki)
G['T03_12'] = sutun_grafik('Selim’in bir haftada rollerine ayırdığı süre', ['Öğrenci', 'Takım oyuncusu', 'Ağabey', 'Kulüp başkanı'], [30, 6, 7, 1], eksen='Süre (saat)', ymax=32, adim=4, deger_yaz=True)
S.append(Q("Selim, okulunun bilim kulübüne başkan seçilmiştir. Ancak bir süre sonra kulüp toplantıları aksamaya başlamıştır. Rehber öğretmeni, Selim'in bir haftada rollerine ayırdığı süreyi grafikte göstermiş ve ona kulüp başkanlığına ayırdığı süreyi, takım oyuncusu rolüne ayırdığı süreden 1 saat fazla olacak şekilde artırmasını önermiştir.\n\nSelim bu öneriye uyarsa kulüp başkanlığına haftada ayırdığı süre kaç saat artar?",
           ["4", "5", "6", "7"], "C", "zor", "Tip5d", "grafikli", "grafik", "gorseller/T03_12.svg", "b",
           "Birden fazla rolü olan kişi, zamanını planlayarak rollerinin sorumluluklarını dengeler.",
           "Takım oyuncusu 6 saat; yeni süre 6 + 1 = 7 saat. Artış 7 − 1 = 6 saattir. Cevap C.",
           {"A": "1 saat eklenmek yerine çıkarılıp (6 − 1 = 5) eski süre de düşülmüş: 5 − 1 = 4.", "B": "1 saat eklenmek yerine çıkarılmış: 6 − 1 = 5.", "D": "Yeni süre artış sanılmış."},
           cizim=cz("sütun grafiği", "30, 6, 7, 1 saat"), sur=3))

# 13 · Z · A · Tip3 · görsel akış
G['T03_13'] = akis([('1. aşama', 'Her sınıf, kendi öğrencileri arasından bir sınıf temsilcisi seçer.'),
                    ('2. aşama', 'Bütün sınıf temsilcileri bir araya gelerek okul meclisini oluşturur.'),
                    ('3. aşama', 'Meclis üyeleri, kendi aralarından okul meclisi başkanını seçer.')], yon='dikey')
S.append(Q("Bir ortaokulda okul meclisinin oluşturulma aşamaları görselde verilmiştir.\n\nBu aşamalara göre okul meclisi başkanı seçilen bir öğrenci için aşağıdakilerden hangisi kesinlikle doğrudur?",
           ["Aynı zamanda kendi sınıfının temsilcisidir.", "Okuldaki bütün kulüplerin de başkanıdır.",
            "Sınıf temsilcisi seçilmeden de bu göreve gelebilir.", "Ailesindeki rolleri de seçimle belirlenmiştir."], "A", "zor", "Tip3b", "görselli", "şema", "gorseller/T03_13.svg", "b",
           "Bir kişi iç içe gruplarda aynı anda birden çok rol üstlenebilir.", "Meclis başkanı, meclis üyeleri arasından; meclis üyeleri de sınıf temsilcilerinden oluşur. Cevap A.",
           {"B": "Kulüplerle ilgili bilgi yoktur.", "C": "Meclise yalnızca temsilciler girer.", "D": "Aile rolleri seçimle belirlenmez."}, cizim=cz("akış şeması", "Okul meclisi üç aşama")))

set_yaz(OUT, dict(oc=OC, sinif=5, baslik="Sosyal Bilgiler 5 · SB.5.1.1 Gruplar ve Roller · Test 03", set_no="03"), S, G)
ozet(S)
