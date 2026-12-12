from s7_3_2_ortak import *
G = {}; S = []; T = "T04"

G[f"{T}_01"] = v01()
S.append(Q("Haritada Hindistan'dan Avrupa'ya uzanan iki ticaret yolu gösterilmiştir. 1 numaralı nokta Hindistan'ı, 2 numaralı nokta Avrupa'yı göstermektedir. Kırmızı yol eski ticaret yolu, mavi yol ise Coğrafi Keşiflerle bulunan deniz yoludur.\n\nMavi yolu kullanan bir gemi Avrupa'dan Hindistan'a giderken aşağıdakilerden hangisinin yakınından geçer?",
           ["Afrika'nın güney ucunun", "Anadolu'nun", "Karadeniz'in", "Arap Yarımadası'nın kuzeyinin"], "A", "kolay", "Tip3j", "harita + okuma", "harita", f"gorseller/{T}_01.svg", "b",
           "Haritadaki yollar takip edilerek geçilen yerler belirlenir.", "Mavi yol Avrupa'dan çıkıp Afrika'nın batı kıyılarını izler, 3 numaralı noktada Afrika'nın güney ucunu dolaşır ve Hindistan'a ulaşır. Cevap A.",
           {"B": "Anadolu'dan kırmızı yol geçmektedir.", "C": "Mavi yol Karadeniz'e girmez.", "D": "Arap Yarımadası'nın kuzeyinden kırmızı yol geçmektedir."}, cizim=cz("harita", "Eski ve yeni ticaret yolu (V01)")))

G[f"{T}_02"] = v03(("Önce: El tezgâhı", "Sonra: Fabrika ve buharlı araçlar"))
S.append(Q("Görselin 2. bölümünde temsilî olarak gösterilen fabrika üretimi, Sanayi İnkılabı ile önce Avrupa'da yaygınlaşmıştır. Avrupa'daki fabrikalar çok büyük miktarlarda üretim yapmaya başlamıştır. Bu fabrikaların çalışması için pamuk, demir ve kömür gibi hammaddelere, ürettikleri malları satmak için de yeni pazarlara ihtiyaç duyulmuştur.\n\nBu durum Avrupalı devletleri aşağıdakilerden hangisine yöneltmiştir?",
           ["Hammadde ve pazar bulabilecekleri yeni topraklar aramaya", "Fabrikalarını kapatıp el tezgâhlarına geri dönmeye", "Buharlı gemilerin kullanılmasını yasaklamaya", "Diğer ülkelerle ticaret yapmayı bırakmaya"], "A", "orta", "Tip2a", "görselli + sonuç", "resim", f"gorseller/{T}_02.svg", "ç",
           "Sanayileşme, hammadde ve pazar ihtiyacını artırmıştır.", "Hammadde ve pazar ihtiyacı artınca Avrupalı devletler bu ihtiyaçlarını karşılayacak yeni topraklar aramaya başlamıştır. Cevap A.",
           {"B": "Fabrikalar artan üretim nedeniyle çoğalmıştır.", "C": "Buharlı gemiler hammadde ve ürün taşımak için kullanılmıştır.", "D": "Pazar ihtiyacı ticareti artırır."}, cizim=cz("önce/sonra", "El tezgâhı ve fabrika (V03)")))

G[f"{T}_03"] = v06()
S.append(Q("Şemanın sol tarafındaki görseller Avrupa'daki üç gelişmeyi temsil etmektedir: Coğrafi Keşifler (harita), Sanayi İnkılabı (fabrika) ve yeni fikir akımları (kitap). Bu gelişmelerden çıkan oklar, Osmanlı Devleti'nin yaptığı yenilikleri temsil eden ortadaki binada birleşmektedir. Sağdaki kutular ise yeniliklerin sonuçları için ayrılmıştır.\n\nŞemaya dayanarak aşağıdakilerden hangisi söylenebilir?",
           ["Osmanlı yeniliklerinin birden fazla nedeni vardır.", "Osmanlı yeniliklerinin tek nedeni Coğrafi Keşiflerdir.", "Avrupa'daki gelişmeler Osmanlı'yı hiç etkilememiştir.", "Osmanlı yenilikleri tek bir sonuç doğurmuştur."], "A", "orta", "Tip3b", "görselli + çıkarım", "şema", f"gorseller/{T}_03.svg", "a",
           "Tarihî olayların genellikle birden fazla nedeni ve sonucu vardır.", "Üç ayrı gelişmeden çıkan oklar ortadaki binada birleşmektedir. Bu, Osmanlı yeniliklerinin birden fazla nedeni olduğunu gösterir. Cevap A.",
           {"B": "Şemada üç neden vardır.", "C": "Oklar Avrupa'daki gelişmelerin Osmanlı'yı etkilediğini gösterir.", "D": "Şemada sonuçlar için üç ayrı kutu vardır."}, cizim=cz("şema", "Neden-yenilik-sonuç (V06)")))

G[f"{T}_04"] = v08()
S.append(Q("Görselde, 1876'da ilan edilen Kanun-ı Esasi ile açılan meclisi temsil eden bir bina gösterilmiştir. Bu meclisin Meclis-i Mebusan bölümünün üyeleri seçimle belirleniyor, Meclis-i Âyan bölümünün üyelerini ise padişah atıyordu.\n\nBu bilgilere göre meclis hakkında aşağıdakilerden hangisi söylenebilir?",
           ["Mecliste hem halkın hem de padişahın belirlediği üyeler bulunmuştur.", "Meclis yalnızca padişahın belirlediği üyelerden oluşmuştur.", "Meclis yalnızca halkın seçtiği üyelerden oluşmuştur.", "Meclisin üyelerini Avrupa devletleri belirlemiştir."], "A", "kolay", "Tip2b", "görselli + bilgi", "resim", f"gorseller/{T}_04.svg", "b",
           "I. Meşrutiyet'te açılan meclis iki bölümlüdür.", "Meclis-i Mebusan üyeleri seçimle, Meclis-i Âyan üyeleri padişahın atamasıyla belirlenmiştir. Cevap A.",
           {"B": "Meclis-i Mebusan üyeleri seçimle belirlenmiştir.", "C": "Meclis-i Âyan üyelerini padişah atamıştır.", "D": "Metinde Avrupa devletlerinden söz edilmez; üyeleri seçim ve padişah belirlemiştir."}, cizim=cz("sahne", "Meclis binası (V08)")))

G[f"{T}_05"] = kartlar([("İpucu 1", "1839'da ilan edilmiştir.", {}), ("İpucu 2", "Herkesin can, mal ve namus güvenliğinin sağlanacağı belirtilmiştir.", {}), ("İpucu 3", "Vergilerin herkesin gelirine göre alınacağı belirtilmiştir.", {})], sutun=1, numara=False, baslik="Bilmece kartları")
S.append(Q("Kartlarda Osmanlı Devleti'nde yapılan bir yenilikle ilgili ipuçları verilmiştir.\n\nİpuçlarında anlatılan yenilik aşağıdakilerden hangisidir?",
           ["Tanzimat Fermanı", "Islahat Fermanı", "Kanun-ı Esasi", "Nizam-ı Cedit"], "A", "kolay", "Tip4b", "görselli + kavram", "kart", f"gorseller/{T}_05.svg", "ç",
           "Tanzimat Fermanı, can ve mal güvenliğini devlet güvencesine almıştır.", "1839'da ilan edilen, can, mal ve namus güvenliğini ve gelire göre vergiyi düzenleyen belge Tanzimat Fermanı'dır. Cevap A.",
           {"B": "Islahat Fermanı 1856'da ilan edilmiştir.", "C": "Kanun-ı Esasi 1876'da ilan edilen anayasadır.", "D": "Nizam-ı Cedit, III. Selim'in kurduğu ordudur."}, cizim=cz("kartlar", "Bilmece", "kod (svg)")))

G[f"{T}_06"] = tablo_svg(["Askerî", "Eğitim", "Haberleşme"], [["Nizam-ı Cedit ordusu", "Darülfünun", "Telgraf"], ["Yeniçeri Ocağı'nın kaldırılması", "Kanun-ı Esasi", "Posta teşkilatı"]], genis=[330, 260, 260], ust="Defne'nin sınıflandırması")
S.append(Q("Defne, Osmanlı Devleti'nde yapılan bazı yenilikleri etkiledikleri alanlara göre tabloya yerleştirmiştir. Defne bir yeniliği yanlış sütuna yazmıştır.\n\nYanlış sütuna yazılan yenilik aşağıdakilerden hangisidir?",
           ["Kanun-ı Esasi", "Darülfünun", "Telgraf", "Nizam-ı Cedit ordusu"], "A", "orta", "Tip3e", "tablolu + sınıflama", "tablo", f"gorseller/{T}_06.svg", "b",
           "Yenilikler etkiledikleri alana göre sınıflandırılır.", "Kanun-ı Esasi Osmanlı'nın ilk anayasasıdır; hukuk ve yönetimle ilgilidir, eğitimle ilgili değildir. Cevap A.",
           {"B": "Darülfünun bir yükseköğretim kurumudur; eğitim sütununda doğru yerdedir.", "C": "Telgraf haberleşme aracıdır.", "D": "Nizam-ı Cedit bir ordudur."}, cizim=cz("tablo", "Defne'nin tablosu", "kod (svg)")))

S.append(Q("Avrupa'da yaşanan bazı gelişmelerle ilgili şu bilgiler verilmiştir:\n\nI. Coğrafi Keşifler sonucunda Avrupalılar yeni kıtalar ve deniz yolları bulmuştur.\nII. Sanayi İnkılabı ilk olarak Osmanlı Devleti'nde başlamıştır.\nIII. Fransız İhtilali milliyetçilik fikrini yaymıştır.\n\nBu bilgilerden hangileri doğrudur?",
           ["Yalnız I", "I ve III", "II ve III", "I, II ve III"], "B", "orta", "Tip1", "öncüllü + doğruluk değerlendirme", "metin", None, "ç",
           "Avrupa'daki gelişmeler dünya dengelerini değiştirmiştir.", "Coğrafi Keşiflerle yeni kıtalar ve deniz yolları bulunmuştur (I). Sanayi İnkılabı 18. yüzyılda İngiltere'de başlamıştır (II yanlış). Fransız İhtilali milliyetçilik fikrini yaymıştır (III). Cevap B.",
           {"A": "III de doğrudur.", "C": "II yanlıştır.", "D": "II yanlıştır."}))

S.append(Q("Aşağıdakilerden hangisi II. Mahmut döneminde yapılan yeniliklerden biri değildir?",
           ["Nizam-ı Cedit ordusunun kurulması", "Yeniçeri Ocağı'nın kaldırılması", "İlk resmî gazete olan Takvim-i Vekayi'nin çıkarılması", "Tıp eğitimi veren bir okulun (Tıbbiye) açılması"], "A", "orta", "Tip3a", "olumsuz + bilgi", "metin", None, "ç",
           "II. Mahmut ordu, eğitim ve haberleşmede yenilikler yapmıştır.", "Nizam-ı Cedit ordusunu 1793'te III. Selim kurmuştur. Diğerleri II. Mahmut döneminde yapılmıştır. Cevap A.",
           {"B": "Yeniçeri Ocağı 1826'da II. Mahmut döneminde kaldırılmıştır.", "C": "Takvim-i Vekayi 1831'de II. Mahmut döneminde çıkarılmıştır.", "D": "Tıbbiye 1827'de II. Mahmut döneminde açılmıştır."}, kok_tipi="olumsuz"))

G[f"{T}_09"] = balonlar([("Ada", "Telgraf ve demiryolu, merkezin uzak bölgelerdeki olaylardan çabuk haberdar olmasını ve oralara hızla asker göndermesini sağladı.", dict(kiz=True, giysi=PAL[4], sac=1)),
                         ("Ozan", "Telgraf ve demiryolu yalnızca ticaret için kuruldu; devlet yönetimine hiçbir etkisi olmadı.", dict(kiz=False, giysi=PAL[5], sac=2))])
S.append(Q("Görselde iki öğrencinin telgraf ve demiryolunun etkileriyle ilgili yorumları verilmiştir.\n\nHangi öğrencinin yorumu bu yeniliklerin etkilerini doğru biçimde açıklamaktadır?",
           ["Yalnız Ada'nın", "Yalnız Ozan'ın", "Hem Ada'nın hem Ozan'ın", "Hiçbirinin"], "A", "orta", "Tip3k", "görselli + değerlendirme", "konuşma", f"gorseller/{T}_09.svg", "c",
           "Ulaşım ve haberleşme yenilikleri merkezî yönetimi güçlendirmiştir.", "Telgraf haberleri hızla ulaştırmış, demiryolu asker ve malların taşınmasını hızlandırmıştır. Bu yenilikler yönetimi de etkilemiştir. Ada doğru, Ozan yanlıştır. Cevap A.",
           {"B": "Bu yenilikler yönetimi de etkilemiştir.", "C": "Ozan'ın yorumu yanlıştır.", "D": "Ada'nın yorumu doğrudur."}, cizim=cz("konuşma balonu", "Ada ve Ozan", "kod (svg)")))

S.append(Q("19. yüzyılda Avrupa devletleri buharlı gemilerden oluşan donanmalar kurdu. Rüzgâra bağlı olmadan hareket edebilen bu gemiler yelkenlilerden daha hızlıydı. Osmanlı Devleti de buharlı gemiler satın almaya ve yapmaya başladı.\n\nOsmanlı Devleti donanmasını buharlı gemilerle yenilemeseydi aşağıdakilerden hangisi beklenirdi?",
           ["Osmanlı donanması Avrupa donanmaları karşısında daha da geri kalırdı.", "Osmanlı donanması rüzgârdan bağımsız hareket ederdi.", "Avrupa donanmaları yelkenlilere geri dönerdi.", "Osmanlı gemileri Avrupa gemilerinden daha hızlı olurdu."], "A", "orta", "Tip3c", "bağlam + varsayım", "metin", None, "c",
           "Askerî teknolojiyi izlemeyen devletler güç kaybeder.", "Avrupa buharlı gemiler kullanırken Osmanlı yelkenlilerle kalsaydı donanması daha yavaş kalır ve Avrupa donanmaları karşısında geri düşerdi. Cevap A.",
           {"B": "Rüzgârdan bağımsız hareket buharlı gemilerin özelliğidir.", "C": "Avrupa'nın yelkenlilere dönmesi için bir neden yoktur.", "D": "Yelkenliler buharlı gemilerden yavaştır."}))

S.append(Q("\"1900-1908 yılları arasında Şam'dan Medine'ye uzanan Hicaz Demiryolu yapıldı. Yapımı için Osmanlı halkından ve dünyanın farklı yerlerindeki Müslümanlardan bağış toplandı. Demiryolu hacıların yolculuğunu kolaylaştırdı; devletin bölgeye asker göndermesini de hızlandırdı.\"\n\nBu metinden yapılabilecek en uygun çıkarım aşağıdakilerden hangisidir?",
           ["Hicaz Demiryolu hem dinî ve sosyal hem de askerî amaçlara hizmet etmiştir.", "Hicaz Demiryolu'nun bütün masrafını yabancı devletler karşılamıştır.", "Hicaz Demiryolu bugün de aynı biçimde kullanılıyor olabilir; çünkü çok sağlam yapılmıştır.", "Hicaz Demiryolu yalnızca yük taşımak için yapılmıştır."], "A", "zor", "Tip3f", "uzun şıklı + çıkarım", "metin", None, "ç",
           "Ulaşım yeniliklerinin birden fazla amacı olabilir.", "Demiryolu hacıların yolculuğunu kolaylaştırmış (dinî ve sosyal) ve asker göndermeyi hızlandırmıştır (askerî). Cevap A.",
           {"B": "Metinde bağışların Osmanlı halkından ve Müslümanlardan toplandığı yazmaktadır.", "C": "Metinde demiryolunun bugünkü durumuna dair bilgi yoktur. Bu ihtimal metne dayanmaz.", "D": "Metinde hacıların ve askerlerin taşındığı yazmaktadır."}))

S.append(Q("Bir ülkede yaşayan insanların sayısının ve yaş, cinsiyet gibi özelliklerinin belirlenmesi için yapılan çalışmaya ne ad verilir?",
           ["Nüfus sayımı", "Seferberlik", "İskân", "Tımar"], "A", "kolay", "Tip4a", "kavram", "metin", None, "a",
           "Nüfus sayımı, devletin asker ve vergi işlerini planlamasını kolaylaştırır.", "İnsanların sayısını ve özelliklerini belirlemek için yapılan çalışma nüfus sayımıdır. Cevap A.",
           {"B": "Seferberlik, savaş için bütün gücün harekete geçirilmesidir.", "C": "İskân, insanların yeni yerlere yerleştirilmesidir.", "D": "Tımar, Osmanlı'nın toprak düzenidir."}))

G[f"{T}_13"] = sutun_grafik("Ödevde kullanılan kaynaklar", ["Kitap", "Gazete", "Fotoğraf", "Belge"], [12, 8, 5, 7], eksen="Kaynak sayısı", ymax=14, adim=2, deger_yaz=True)
S.append(Q("Grafikte bir öğrencinin \"Osmanlı yenilikleri\" ödevinde kullandığı kaynakların sayısı türlerine göre gösterilmiştir.\n\nGazete ve belge sayılarının toplamı, kitap ve fotoğraf sayılarının toplamından kaç eksiktir?",
           ["2", "15", "17", "1"], "A", "kolay", "Tip5a", "grafikli + işlem", "grafik", f"gorseller/{T}_13.svg", "b",
           "Grafikteki veriler gruplanarak karşılaştırılabilir.", "Gazete + belge = 8 + 7 = 15. Kitap + fotoğraf = 12 + 5 = 17. 17 − 15 = 2. Cevap A.",
           {"B": "Gazete ve belgenin toplamıdır.", "C": "Kitap ve fotoğrafın toplamıdır.", "D": "Gazete ile belge arasındaki farktır."}, cizim=cz("sütun grafik", "Ödev kaynakları", "kod (svg)")))

G[f"{T}_14"] = akis([("1", "Avrupa'da fabrikalar kurulur"), ("2", "Fabrikalar çok ve ucuz ürün üretir"), ("3", "?"), ("4", "Osmanlı'da bazı el tezgâhları kapanır")], yon='yatay')
S.append(Q("Görseldeki akışta, Sanayi İnkılabı'nın Osmanlı ekonomisini nasıl etkilediği adım adım gösterilmiştir. Üçüncü kutu boş bırakılmıştır.\n\nBoş kutuya aşağıdakilerden hangisi yazılmalıdır?",
           ["Ucuz Avrupa malları Osmanlı pazarlarına girer", "Osmanlı el tezgâhları Avrupa'ya çok ürün satar", "Avrupa fabrikaları üretimi durdurur", "Osmanlı'da kumaş fiyatları artar ve el üretimi çoğalır"], "A", "orta", "Tip3i", "görselli + sıralama", "şema", f"gorseller/{T}_14.svg", "c",
           "Sanayileşen Avrupa'nın ucuz malları Osmanlı el üretimini geriletmiştir.", "Ucuz Avrupa malları Osmanlı pazarlarına girince el tezgâhları rekabet edemez ve bazıları kapanır. Cevap A.",
           {"B": "Bu durum el tezgâhlarının kapanmasına yol açmaz.", "C": "Fabrikalar üretimi durdurmamıştır.", "D": "Ucuz mallar fiyatları düşürür, el üretimini azaltır."}, cizim=cz("akış", "Sanayinin etkisi", "kod (svg)")))

anahtar_s(S, 3754, {6: "B"})
yaz_set(KAZ, T, BAS + "Test 04", OC, S, G)
