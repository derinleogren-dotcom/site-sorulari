import sys; sys.path.insert(0, '/home/claude/scripts')
from havuz_lib import *
OUT = sys.argv[1]
OC = "SB.5.1.1 Dâhil olduğu gruplar ve bu gruplardaki rolleri arasındaki ilişkileri çözümleyebilme"
G = {}; S = []
def cz(t, d): return {"tur": t, "tarif": d, "kaynak": "kod (svg)", "sizdirma": "yok"}

# 1 · K · D · Tip3e
S.append(Q("Selin ailesinde kardeştir. Sınıfında kitaplık sorumlusu olarak kitapların düzenini sağlar. Okulun tiyatro kulübünde ise yıl sonu gösterisinde oyuncu olarak rol almaktadır.\n\nBuna göre Selin ile ilgili aşağıdakilerden hangisi doğrudur?",
           ["Selin'in bütün rolleri okulla ilgilidir.", "Selin'in kitaplık sorumluluğu ailesindeki rolüdür.",
            "Selin yalnızca bir gruba dâhildir.", "Selin üç farklı grupta üç farklı rol üstlenmektedir."], "D", "kolay", "Tip3e", "bağlam", "metin", None, "a",
           "Kişi farklı gruplarda farklı roller üstlenir.", "Aile–kardeş, sınıf–kitaplık sorumlusu, kulüp–oyuncu. Cevap D.",
           {"A": "Kardeşlik aile rolüdür.", "B": "Kitaplık sorumluluğu sınıftadır.", "C": "Üç gruba dâhildir."}))

# 2 · K · A · Tip4b (sütunlu, görsel)
G['T08_02'] = balonlar([('Mira', 'Okulda sınıf başkanıyım ve okul korosunda şarkı söylüyorum. Okuldan sonra halk dansları ekibine gidiyorum. Hafta sonları da babaanneme bahçe işlerinde yardım ediyorum.', dict(kiz=True, giysi=PAL[4], sac=1))])
S.append(Q("Görselde Mira'nın dâhil olduğu grupları anlattığı konuşma verilmiştir.\n\nMira'nın dâhil olduğu gruplar okul içinde ve okul dışında olmasına göre aşağıdakilerin hangisinde doğru sınıflandırılmıştır?",
           [["Sınıf, koro", "Halk dansları ekibi, aile"], ["Sınıf", "Koro, halk dansları ekibi, aile"], ["Sınıf, koro, halk dansları ekibi", "Aile"], ["Koro, aile", "Sınıf, halk dansları ekibi"]], "A", "kolay", "Tip4b", "görselli", "resim", "gorseller/T08_02.svg", "a",
           "Kişinin grupları okul içinde ve dışında olabilir.", "Sınıf ve koro okuldadır; halk dansları ekibi okuldan sonra, aile evdedir. Cevap A.",
           {"B": "Koro okul içindedir.", "C": "Halk dansları ekibine okuldan sonra gider.", "D": "Sınıf okul içinde, aile okul dışındadır."},
           sutun=["Okul içindeki gruplar", "Okul dışındaki gruplar"], cizim=cz("konuşma balonu", "Mira grupları anlatıyor")))

# 3 · K · B · Tip2c (eşleştirme, görsel)
G['T08_03'] = kartlar([('Okul müdürü', 'Grup: okul', None), ('Rehber öğretmen', 'Grup: okul', None), ('Okul aile birliği başkanı', 'Grup: okul aile birliği', None), ('Okul görevlisi', 'Grup: okul', None)], 2)
S.append(Q("Görseldeki numaralı kartlarda okulda bulunan bazı roller verilmiştir. Aşağıda ise bu rollere ait sorumluluklar harflerle sıralanmıştır.\n\na) Öğrencilere eğitim ve meslek seçimi konusunda rehberlik eder.\nb) Okulun yönetiminden ve işleyişinden sorumludur.\nc) Okulun temizliğinde ve düzeninde görev alır.\nd) Velilerin okulla iş birliğini düzenler.\n\nRoller ile sorumluluklar aşağıdakilerin hangisinde doğru eşleştirilmiştir?",
           ["1-a, 2-b, 3-d, 4-c", "1-b, 2-a, 3-d, 4-c", "1-b, 2-c, 3-d, 4-a", "1-d, 2-a, 3-b, 4-c"], "B", "kolay", "Tip2c", "görselli", "şema", "gorseller/T08_03.svg", "a",
           "Aynı grup (okul) içinde farklı kişiler farklı roller ve sorumluluklar üstlenir.", "Müdür–yönetim, rehber öğretmen–rehberlik, aile birliği başkanı–veli iş birliği, görevli–temizlik. Cevap B.",
           {"A": "Müdür ile rehber öğretmenin sorumlulukları yer değiştirmiş.", "C": "Rehber öğretmen ile görevlinin sorumlulukları yer değiştirmiş.", "D": "Müdür ile aile birliği başkanının sorumlulukları yer değiştirmiş."}, cizim=cz("rol kartları", "Okuldaki dört rol")))

# 4 · K · C · Tip4d
G['T08_04'] = kavram('Arda', [('Okul basketbol takımı', None), ('İzci grubu', None), ('Aile', None), ('5/C sınıfı', None)], dict(giysi=PAL[1], sac=2, ten=2))
S.append(Q("Arda, dâhil olduğu grupları zihin haritasında göstermiştir.\n\nHaritadaki gruplardan hangisine Arda doğuştan dâhil olmuştur?",
           ["Okul basketbol takımı", "İzci grubu", "Aile", "5/C sınıfı"], "C", "kolay", "Tip4d", "görselli", "şema", "gorseller/T08_04.svg", "a",
           "Aile, kişinin doğuştan dâhil olduğu gruptur.", "Aileye doğumla dâhil olunur. Cevap C.",
           {"A": "Takıma sonradan seçilir.", "B": "İzci grubuna isteğe bağlı katılınır.", "D": "Sınıfa okula kayıtla girilir."}, cizim=cz("zihin haritası", "Arda: dört grup")))

# 5 · O · A · Tip5b (tablo, sütunlu)
S.append(Q("Ali, Beril ve Cem'den oluşan proje grubu, her hafta rolleri değiştirmeye karar vermiştir. İlk üç haftanın rol dağılımı tabloda verilmiştir.\n\nGrup aynı düzende devam ederse 4. haftada sunucu ve yazıcı rollerini kimler üstlenir?",
           [["Ali", "Beril"], ["Beril", "Cem"], ["Cem", "Ali"], ["Ali", "Cem"]], "A", "orta", "Tip5b", "tablo", "tablo", None, "b",
           "Gruplarda roller dönüşümlü olarak paylaşılabilir.", "Sunucu sırası Ali–Beril–Cem, yazıcı sırası Beril–Cem–Ali'dir; 4. hafta yeniden başa döner: Ali ve Beril. Cevap A.",
           {"B": "Düzen bir hafta kaydırılmış.", "C": "3. hafta tekrarlanmış.", "D": "Yazıcı sırası araştırmacı sütunuyla karıştırılmış."},
           sutun=["Sunucu", "Yazıcı"],
           tablo={"baslik": ["Hafta", "Sunucu", "Yazıcı", "Araştırmacı"], "satirlar": [["1", "Ali", "Beril", "Cem"], ["2", "Beril", "Cem", "Ali"], ["3", "Cem", "Ali", "Beril"]]}))

# 6 · O · D · Tip1
S.append(Q("Doğa, 5/B sınıfının başkanıdır ve okul futbol takımında oynamaktadır. Perşembe günü saat 15.00'te okul müdürü sınıf başkanlarıyla toplantı yapacaktır. Takım arkadaşları ise Doğa'nın aynı saatteki hazırlık maçına gelmesini beklemektedir.\n\nBuna göre,\nI. Farklı gruplar aynı kişiden aynı anda farklı beklentiler içinde olabilir.\nII. Doğa'nın iki rolü de seçimle edinilmiştir.\nIII. Farklı rollerin sorumlulukları bazen birbiriyle çakışabilir.\n\nyargılarından hangilerine ulaşılabilir?",
           ["Yalnız I", "Yalnız II", "I ve II", "I ve III"], "D", "orta", "Tip1", "öncüllü", "metin", None, "b",
           "Birden çok grupta yer alan kişinin rol sorumlulukları çakışabilir.", "Sınıf ve takım aynı saatte farklı şey bekler (I, III). Takımdaki oyunculuğun seçimle edinildiği belirtilmemiştir (II). Cevap D.",
           {"A": "III de çıkar.", "B": "II'ye ulaşılamaz.", "C": "II'ye ulaşılamaz."}))

# 7 · O · B · Tip4c
G['T08_07'] = karsilastir(('Hafta içi', ['5/D sınıfı: öğrenci', '5/D sınıfı: salı nöbetçisi', 'Satranç kulübü: üye']),
                          ('Hafta sonu', ['Aile: kardeşine bakan ağabey', 'Dedesinin evi: torun', 'Mahalle bisiklet grubu: üye']))
S.append(Q("Görselde Toprak'ın hafta içi ve hafta sonu en çok zaman geçirdiği gruplar ve bu gruplardaki rolleri karşılaştırılmıştır.\n\nGörsele göre aşağıdaki yorumlardan hangisi doğrudur?",
           ["Toprak'ın hafta sonu üstlendiği rollerin hepsi seçimle edinilmiştir.", "Toprak'ın öne çıkan rolleri, zaman geçirdiği gruba göre değişmektedir.",
            "Toprak hafta içi hiçbir gruba dâhil olmamaktadır.", "Toprak'ın nöbetçilik rolü hafta sonu da sürmektedir."], "B", "orta", "Tip4c", "görselli", "şema", "gorseller/T08_07.svg", "b",
           "Kişinin rolleri bulunduğu gruba göre değişir.", "Hafta içi okuldaki, hafta sonu aile ve mahalledeki gruplarda farklı roller üstlenir. Cevap B.",
           {"A": "Ağabeylik ve torunluk seçimle edinilmez.", "C": "Hafta içi sınıfına ve satranç kulübüne dâhildir.", "D": "Nöbetçilik salı günüyle sınırlıdır."}, cizim=cz("karşılaştırma kutusu", "Hafta içi – hafta sonu")))

# 8 · O · C · Tip3k (uzun şıklı)
S.append(Q("Yağmur, okul gazetesinin muhabiridir. Okulun bilim şenliğiyle ilgili haber hazırlarken bir arkadaşı ona şenliğe 500 öğrencinin katıldığını söylemiştir. Ancak Yağmur, okul idaresinin duyurusunda katılımcı sayısının 300 olarak yazıldığını görmüştür.\n\nYağmur'un muhabir rolüne en uygun davranışı ve gerekçesi aşağıdakilerin hangisinde verilmiştir?",
           ["Haberi arkadaşının söylediği sayıyla yayımlamak; çünkü muhabirin görevi yalnızca duyduklarını yazmak olduğundan bilginin doğruluğu onu ilgilendirmez.",
            "Haberi hiç yazmayıp gazeteden ayrılmak; çünkü bir muhabir çelişkili bilgiyle karşılaştığında artık o grupta görev yapmaya devam edemez.",
            "Bilgiyi okul idaresine sorarak doğrulamak ve haberi doğru sayıyla yazmak; çünkü muhabir, okurlara doğru bilgi ulaştırmakla sorumludur.",
            "Yanlış sayıyı söyleyen arkadaşının adını haberde yazarak onu suçlamak; çünkü muhabirin asıl görevi hata yapan kişileri bütün okula duyurmaktır."],
           "C", "orta", "Tip3k", "uzun şıklı", "metin", None, "b",
           "Rolün sorumluluğu, grubun ürettiği işin niteliğini belirler.", "Muhabir bilgiyi doğrulayıp doğru haberi yazar. Cevap C.",
           {"A": "Doğruluk muhabirin sorumluluğudur.", "B": "Çelişkili bilgi görevi bırakmayı gerektirmez.", "D": "Suçlamak muhabirin görevi değildir."}))

# 9 · Z · D · Tip5a (öncüllü, grafik)
G['T08_09'] = daire_grafik('Okul meclisindeki temsilcilerin sınıf düzeyleri', ['5. sınıflar: 6 temsilci', '6. sınıflar: 6 temsilci', '7. sınıflar: 5 temsilci', '8. sınıflar: 5 temsilci'], [6, 6, 5, 5])
S.append(Q("Bir ortaokulda her şube, okul meclisine bir temsilci göndermektedir. Meclisteki 22 temsilcinin sınıf düzeylerine göre dağılımı grafikte gösterilmiştir.\n\nGrafiğe ve verilen bilgilere göre,\nI. Okuldaki 5. sınıf şubelerinin sayısı 8. sınıf şubelerinin sayısından fazladır.\nII. Meclisteki temsilcilerin yarısından fazlası 5 ve 6. sınıflardandır.\nIII. 7. sınıf temsilcilerinin hepsi meclis başkanlığına aday olmuştur.\n\nyargılarından hangilerine ulaşılabilir?",
           ["Yalnız I", "Yalnız II", "I ve III", "I ve II"], "D", "zor", "Tip5a", "öncüllü + grafikli", "grafik", "gorseller/T08_09.svg", "b",
           "Temsilci sayısı, temsil edilen grup sayısını yansıtır.", "6 > 5 (I); 12 > 11 (II); adaylıkla ilgili bilgi yoktur (III). Cevap D.",
           {"A": "II de doğrudur.", "B": "I de doğrudur.", "C": "III'e ulaşılamaz."}, cizim=cz("daire grafiği", "6, 6, 5, 5")))

# 10 · Z · B · Tip3c (varsayım, görsel)
G['T08_10'] = kavram('Ece', [('Aile', 'Rol: abla'), ('5/A sınıfı', 'Rol: sınıf başkanı'), ('Okul korosu', 'Rol: solist')], dict(kiz=True, giysi=PAL[0], sac=2))
S.append(Q("Ece'nin dâhil olduğu gruplar ve bu gruplardaki rolleri zihin haritasında gösterilmiştir. Sosyal bilgiler öğretmeni, sınıfa şu soruyu sormuştur: \"Bir insanın aynı anda yalnızca tek bir gruba dâhil olabildiği hayalî bir dünya düşünün.\"\n\nBöyle bir dünyada Ece ile ilgili aşağıdakilerden hangisi beklenirdi?",
           ["Ece'nin üstlendiği rollerin sayısı artardı.", "Ece aile, sınıf ve koro gruplarından yalnızca birinde rol üstlenebilirdi.",
            "Ece'nin solistliği sınıf başkanlığına dönüşürdü.", "Ece'nin bütün rolleri seçimle belirlenirdi."], "B", "zor", "Tip3c", "görselli", "şema", "gorseller/T08_10.svg", "b",
           "Gerçek hayatta kişi aynı anda birçok grupta birçok rol üstlenir; bu varsayım bunu ortadan kaldırır.", "Tek gruba izin verildiğinde Ece'nin üç rolünden yalnız biri kalırdı. Cevap B.",
           {"A": "Rol sayısı azalırdı.", "C": "Roller birbirine dönüşmez.", "D": "Varsayım rollerin edinilme biçimini değiştirmez."}, cizim=cz("zihin haritası", "Ece: üç grup")))

# 11 · Z · A · Tip3j (neden, görsel)
G['T08_11'] = balonlar([('Aslı', 'Ben sunucu olmak istiyorum.', dict(kiz=True, giysi=PAL[2])), ('Burak', 'Ben de sunucu olmak istiyorum!', dict(giysi=PAL[0], sac=1)),
                        ('Ceren', 'Sunuculuk bana çok yakışır.', dict(kiz=True, giysi=PAL[1], sac=2, ten=1)), ('Doruk', 'O zaman hepimiz sunucu olalım.', dict(giysi=PAL[3], ten=2))], sutun=2)
S.append(Q("Öğretmen, sosyal bilgiler dersi için dört kişilik proje grupları oluşturmuştur. Her grupta araştırmacı, yazıcı, tasarımcı ve sunucu rolleri olacaktır. Bir grubun ilk toplantısında geçen konuşma görselde verilmiştir. Bu grup, ödevi teslim tarihine kadar bitirememiştir.\n\nGrubun ödevi zamanında bitirememesinin temel nedeni aşağıdakilerden hangisidir?",
           ["Herkesin aynı rolü istemesi ve diğer rollerin boş kalması", "Grubun dört kişiden oluşması",
            "Ödevin sosyal bilgiler dersi için hazırlanması", "Grupların öğretmen tarafından oluşturulması"], "A", "zor", "Tip3j", "görselli", "resim", "gorseller/T08_11.svg", "b",
           "Gruptaki roller paylaşılmazsa bazı sorumluluklar sahipsiz kalır.", "Araştırma, yazım ve tasarım yapacak kimse kalmamıştır. Cevap A.",
           {"B": "Dört rol için dört kişi yeterlidir.", "C": "Dersin adı sorunu açıklamaz.", "D": "Grupları öğretmenin kurması rol dağılımını engellemez."}, cizim=cz("konuşma balonları", "Herkes sunucu olmak istiyor")))

# 12 · Z · C · Tip3d (düzeltme, görsel)
G['T08_12'] = kartlar([('Abla', 'Kardeşinin doğmasıyla edinilir.', None), ('Sınıf nöbetçisi', 'Öğretmenin görevlendirmesiyle edinilir.', None),
                       ('Kulüp sekreteri', 'Kulübe üye olur olmaz kendiliğinden edinilir.', None), ('Gönüllü', 'Kişinin kendi isteğiyle başvurmasıyla edinilir.', None)], 2)
S.append(Q("Bir öğrenci, bazı rollerin nasıl edinildiğini görseldeki kartlara yazmıştır. Öğretmeni kartlardan birinde hata olduğunu söylemiştir.\n\nKartların hepsinin doğru olması için aşağıdaki düzeltmelerden hangisi yapılmalıdır?",
           ["1. kartta \"kardeşinin doğmasıyla\" yerine \"seçimle\" yazılmalıdır.", "2. kartta \"öğretmenin görevlendirmesiyle\" yerine \"doğuştan\" yazılmalıdır.",
            "3. kartta \"üye olur olmaz kendiliğinden\" yerine \"üyelerin seçimiyle\" yazılmalıdır.", "4. kartta \"kendi isteğiyle başvurmasıyla\" yerine \"görevlendirmeyle\" yazılmalıdır."], "C", "zor", "Tip3d", "görselli", "şema", "gorseller/T08_12.svg", "a",
           "Kulüplerdeki yönetim rolleri üyeliğin kendiliğinden sonucu değildir; seçimle belirlenir.", "Her üye sekreter olamaz; sekreter üyeler arasından seçilir. Cevap C.",
           {"A": "Ablalık kardeşin doğmasıyla olur.", "B": "Nöbetçilik görevlendirmedir.", "D": "Gönüllülük kişinin isteğine bağlıdır."}, cizim=cz("rol kartları", "Rollerin edinilme biçimi, bir kart hatalı")))

set_yaz(OUT, dict(oc=OC, sinif=5, baslik="Sosyal Bilgiler 5 · SB.5.1.1 Gruplar ve Roller · Test 08", set_no="08"), S, G)
ozet(S)
