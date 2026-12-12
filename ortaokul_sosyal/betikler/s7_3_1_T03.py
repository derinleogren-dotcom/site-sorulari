from s7_3_1_ortak import *
G = {}; S = []; T = "T03"

G[f"{T}_01"] = v08()
S.append(Q("Görselde Osmanlı Devleti'ndeki esnaf ve zanaatkâr örgütlerinde (loncalarda) meslek eğitiminin basamakları temsilî olarak gösterilmiştir.\n\nBu görselden aşağıdaki çıkarımlardan hangisi yapılabilir?",
           ["Meslekte ilerlemek için belirli basamaklardan geçmek ve deneyim kazanmak gerekirdi.", "Bir kişi mesleğe doğrudan usta olarak başlardı.", "Çıraklar hiçbir zaman usta olamazdı.", "Meslek eğitiminde basamaklar yoktu; herkes aynı konumdaydı."], "A", "kolay", "Tip2a", "görselli + çıkarım", "resim", f"gorseller/{T}_01.svg", "d",
           "Loncalar meslek eğitimini düzenli basamaklarla sağlamıştır.", "Görselde çıraktan kalfaya, kalfadan ustaya yükselen basamaklar vardır. Bu, meslekte ilerlemenin aşama aşama olduğunu gösterir. Cevap A.",
           {"B": "Görselde ilk basamak çıraklıktır.", "C": "Oklar çıraktan ustaya doğru ilerlemeyi gösterir.", "D": "Görselde üç farklı basamak vardır."}, cizim=cz("basamak", "Çırak-kalfa-usta (V08)")))

G[f"{T}_02"] = v09(acik=("Kuruluş", "Bursa'nın fethi", "İstanbul'un fethi", "Mısır seferi", "Preveze Deniz Savaşı"))
S.append(Q("Görseldeki zaman şeridinde Osmanlı tarihine ait bazı olaylar ve yılları gösterilmiştir.\n\nZaman şeridine göre İstanbul'un fethi ile Preveze Deniz Savaşı arasında kaç yıl vardır?",
           ["85", "64", "75", "95"], "A", "orta", "Tip2b", "görselli + bilgi toplama", "şema", f"gorseller/{T}_02.svg", "c",
           "Zaman şeridinden yıllar okunarak olaylar arasındaki süre hesaplanabilir.", "İstanbul'un fethi 1453, Preveze Deniz Savaşı 1538 yılındadır. 1538 − 1453 = 85. Cevap A.",
           {"B": "İstanbul'un fethi ile Mısır seferi arasındaki süredir.", "C": "Yanlış hesaplanmıştır.", "D": "Yanlış hesaplanmıştır."}, cizim=cz("zaman şeridi", "Olaylar (V09)")))

G[f"{T}_03"] = v11(("Askerî", "Ekonomik", "Toplumsal ve siyasi"))
S.append(Q("Görseldeki kartlarda Osmanlı Devleti'nin politikalarını temsil eden simgeler verilmiştir: 1 donanma, 2 top gülleleri, 3 kervansaray, 4 sikke, 5 Rumeli'de kurulan köy, 6 halka tanınan haklara ilişkin belge, 7 kale, 8 tarımsal üretim yapılan tarla.\n\nHangi kartlar \"Ekonomik\" kutusuna yerleştirilmelidir?",
           ["3, 4 ve 8", "1, 2 ve 7", "5 ve 6", "2, 4 ve 5"], "A", "orta", "Tip5c", "görselli + sınıflama", "kart", f"gorseller/{T}_03.svg", "c",
           "Politikalar askerî, ekonomik ve toplumsal-siyasi olarak sınıflandırılabilir.", "Kervansaray ticareti, sikke parayı, tarla tarımsal üretimi temsil eder; bunlar ekonomiktir. Cevap A.",
           {"B": "Donanma, gülle ve kale askerîdir.", "C": "Köy (iskân) ve belge (halka tanınan haklar) toplumsal ve siyasidir.", "D": "Gülle askerî, köy toplumsaldır."}, cizim=cz("sınıflama", "Kartlar (V11)")))

G[f"{T}_04"] = v12()
S.append(Q("Görselde Defne ve Emre, Osmanlı Devleti'nin ticaret politikasını araştırmak için kütüphanede çalışmaktadır. Masada eski belge ve harita ruloları ile bir sikke bulunmaktadır.\n\nMasadaki sikke, öğrencilere en çok hangi konuda bilgi toplama imkânı verir?",
           ["Dönemin parası ve ekonomik hayatı", "Osmanlı mimarisinde kubbe yapımı", "Osmanlı ordusunun savaş düzeni", "Osmanlı döneminde kullanılan kıyafetler"], "A", "kolay", "Tip2c", "görselli + kaynak", "resim", f"gorseller/{T}_04.svg", "c",
           "Her kaynak türü belirli konularda bilgi verir.", "Sikkeler dönemin parası hakkında bilgi verir; ticaret ve ekonomik hayatı anlamaya yardımcı olur. Cevap A.",
           {"B": "Sikke mimari hakkında bilgi vermez.", "C": "Sikke ordunun savaş düzenini göstermez.", "D": "Sikke kıyafetler hakkında bilgi vermez."}, cizim=cz("sahne", "Kütüphane (V12)")))

G[f"{T}_05"] = tablo_svg(["Olay", "Yıl", "Önemi"], [["İstanbul'un fethi", "1453", "Şehir başkent oldu"], ["Belgrad'ın fethi", "1521", "Orta Avrupa'nın kapısı açıldı"], ["Rodos'un fethi", "1522", "Doğu Akdeniz'de güvenlik sağlandı"], ["Mohaç Meydan Muharebesi", "1526", "Osmanlı'nın Orta Avrupa'daki gücü arttı"]], genis=[330, 110, 440], ust="Önemli olaylar")
S.append(Q("Tabloda Osmanlı tarihine ait bazı olaylar, yılları ve önemleri verilmiştir.\n\nTablodaki bilgileri anlamını değiştirmeden en doğru biçimde ifade eden cümle aşağıdakilerden hangisidir?",
           ["Belgrad'ın fethi, Rodos'un fethi ve Mohaç Meydan Muharebesi 1521-1526 yılları arasında gerçekleşmiştir.", "Tablodaki olayların hepsi aynı yıl gerçekleşmiştir.", "Rodos'un fethi Belgrad'ın fethinden önce gerçekleşmiştir.", "İstanbul'un fethi tablodaki en son olaydır."], "A", "orta", "Tip5d", "tablolu + dönüştürme", "tablo", f"gorseller/{T}_05.svg", "c",
           "Tablodaki bilgiler eksiksiz ve doğru biçimde cümleye dönüştürülür.", "Belgrad 1521, Rodos 1522, Mohaç 1526 yılındadır; üçü de 1521-1526 arasındadır. Cevap A.",
           {"B": "Olaylar farklı yıllarda gerçekleşmiştir.", "C": "Rodos 1522'de, Belgrad 1521'de alınmıştır.", "D": "İstanbul'un fethi tablodaki en eski olaydır."}, cizim=cz("tablo", "Olaylar", "kod (svg)")))

G[f"{T}_06"] = kartlar([("1. kaynak", "İstanbul'un fethi sırasında yaşamış bir tarihçinin yazdığı eser", {}), ("2. kaynak", "Kimin yazdığı belli olmayan bir sosyal medya paylaşımı", {}), ("3. kaynak", "Fetihle ilgili çekilmiş bir sinema filmi", {})], sutun=1, baslik="Kaynak kartları")
S.append(Q("Bir öğrenci İstanbul'un fethiyle ilgili bilgi toplamak için kartlardaki kaynaklara ulaşmıştır.\n\nBu kaynaklardan hangisi bilgi toplamak için en güvenilir olanıdır?",
           ["1. kaynak", "2. kaynak", "3. kaynak", "2. ve 3. kaynak"], "A", "orta", "Tip3k", "görselli + kaynak değerlendirme", "kart", f"gorseller/{T}_06.svg", "ç",
           "Olayın yaşandığı döneme ait ve yazarı belli kaynaklar daha güvenilirdir.", "Olayı yaşayan bir tarihçinin eseri dönemin birinci elden kaynağıdır. Kaynağı belirsiz paylaşım ve kurgu içerebilen film daha az güvenilirdir. Cevap A.",
           {"B": "Yazarı belli olmayan paylaşımın doğruluğu kontrol edilemez.", "C": "Filmler kurgusal öğeler içerebilir.", "D": "Bu iki kaynak da daha az güvenilirdir."}, cizim=cz("kartlar", "Kaynaklar", "kod (svg)")))

S.append(Q("Osmanlı Devleti'nin ekonomik politikalarıyla ilgili şu bilgiler verilmiştir:\n\nI. Kervansaraylar tüccarların yolculuk sırasında güvenle konaklamasını sağlamıştır.\nII. Loncalar esnafın ürettiği malların kalitesini ve fiyatlarını denetlemiştir.\nIII. Osmanlı Devleti ticaret yollarını kapatarak gelirlerini artırmıştır.\n\nBu bilgilerden hangileri doğrudur?",
           ["Yalnız I", "Yalnız II", "I ve II", "II ve III"], "C", "orta", "Tip1", "öncüllü + doğruluk değerlendirme", "metin", None, "ç",
           "Osmanlı ticareti koruyarak ve düzenleyerek gelir elde etmiştir.", "Kervansaraylar tüccarların konaklaması için yapılmıştır (I). Loncalar kalite ve fiyatı denetlemiştir (II). Ticaret yollarını kapatmak geliri azaltır; Osmanlı yolları denetleyerek gelir sağlamıştır (III yanlış). Cevap C.",
           {"A": "II de doğrudur.", "B": "I de doğrudur.", "D": "III yanlıştır."}))

S.append(Q("Bir öğrenci \"Osmanlı donanması Akdeniz'de nasıl güçlendi?\" sorusuna cevap aramaktadır.\n\nAşağıdakilerden hangisi bu öğrencinin başvurabileceği kaynaklardan biri değildir?",
           ["Osmanlı mutfağına ait yemek tariflerinin yer aldığı bir kitap", "Preveze Deniz Savaşı'nı anlatan bir tarih kitabı", "Osmanlı tersaneleriyle ilgili arşiv belgeleri", "Piri Reis'in denizcilikle ilgili eseri Kitab-ı Bahriye"], "A", "kolay", "Tip3a", "olumsuz + kaynak", "metin", None, "c",
           "Kaynak, araştırma sorusuyla ilgili olmalıdır.", "Yemek tarifleri kitabı donanma hakkında bilgi vermez. Cevap A.",
           {"B": "Preveze bir deniz savaşıdır.", "C": "Tersaneler gemilerin yapıldığı yerlerdir.", "D": "Kitab-ı Bahriye bir denizcilik eseridir."}, kok_tipi="olumsuz"))

G[f"{T}_09"] = balonlar([("Emre", "İnternette Osmanlı tarihiyle ilgili okuduğum her bilgi kesinlikle doğrudur; başka kaynaklara bakmama gerek yok.", dict(kiz=False, giysi=PAL[2], sac=0))])
S.append(Q("Görselde Emre'nin araştırma yaparken söylediği söz verilmiştir. Emre'nin düşüncesi yanlıştır.\n\nEmre'nin düşüncesini düzeltmek için aşağıdakilerden hangisi söylenmelidir?",
           ["Bilgilerin doğruluğu, farklı ve güvenilir kaynaklarla karşılaştırılarak kontrol edilmelidir.", "Tarih araştırmasında hiçbir kaynağa bakılmamalıdır.", "Yalnızca tek bir kaynak okumak yeterlidir.", "Bilgiler hiçbir zaman kontrol edilmemelidir."], "A", "orta", "Tip3d", "görselli + düzeltme", "konuşma", f"gorseller/{T}_09.svg", "ç",
           "Toplanan bilgiler doğrulanmadan kullanılmamalıdır.", "İnternette yanlış ya da eksik bilgiler de bulunabilir. Bu yüzden bilgiler güvenilir kaynaklarla karşılaştırılmalıdır. Cevap A.",
           {"B": "Araştırma kaynaklara dayanır.", "C": "Tek kaynak yanıltıcı olabilir.", "D": "Bilgilerin doğruluğu kontrol edilmelidir."}, cizim=cz("konuşma balonu", "Emre'nin sözü", "kod (svg)")))

S.append(Q("Osmanlı Devleti, güçlü bir donanma kurarak Akdeniz'deki adaları ve kıyıları fethetmiş, deniz ticaret yollarını korumuştur.\n\nOsmanlı Devleti güçlü bir donanma kurmasaydı aşağıdakilerden hangisi beklenirdi?",
           ["Akdeniz'deki adaların fethedilmesi ve deniz ticaretinin korunması zorlaşırdı.", "Osmanlı Akdeniz'de daha çok ada fethederdi.", "Deniz ticaret yolları daha güvenli olurdu.", "Osmanlı'nın deniz savaşlarında kazandığı zaferler artardı."], "A", "orta", "Tip3c", "bağlam + varsayım", "metin", None, "d",
           "Deniz hâkimiyeti güçlü bir donanma gerektirir.", "Güçlü bir donanma olmadan adalar fethedilemez ve deniz yolları korunamazdı. Cevap A.",
           {"B": "Donanma olmadan ada fethetmek zorlaşır.", "C": "Donanma olmadan deniz yolları korunamaz.", "D": "Donanma olmadan deniz zaferi kazanılamaz."}))

S.append(Q("\"İstanbul'un fethinden sonra şehirden ayrılan halkın geri dönmesi istendi. Rum, Ermeni ve Yahudi topluluklara ibadet etme ve kendi dinî işlerini yürütme hakkı tanındı. Anadolu'nun farklı yerlerinden de şehre yeni aileler getirildi.\"\n\nBu metinden yapılabilecek en uygun çıkarım aşağıdakilerden hangisidir?",
           ["Fetihten sonra İstanbul'da hem istimalet hem de iskân politikası uygulanmıştır.", "Fetihten sonra İstanbul'da yalnızca Türkler yaşamış, başka hiçbir topluluk şehirde kalmamıştır.", "Şehre getirilen ailelerin çoğu tüccar olabilir; çünkü İstanbul önemli bir ticaret şehridir.", "Fetihten sonra şehirdeki toplulukların ibadet etmesi yasaklanmıştır."], "A", "zor", "Tip3f", "uzun şıklı + çıkarım", "metin", None, "d",
           "Fethedilen yerlerde istimalet ve iskân politikaları birlikte uygulanmıştır.", "Topluluklara ibadet hakkı tanınması istimalet, Anadolu'dan şehre aile getirilmesi iskân politikasıdır. Cevap A.",
           {"B": "Metinde Rum, Ermeni ve Yahudi toplulukların şehirde yaşadığı anlatılır.", "C": "Metinde getirilen ailelerin mesleklerine dair bilgi yoktur; bu ihtimal metne dayanmaz.", "D": "Metne göre ibadet hakkı tanınmıştır."}))

S.append(Q("Osmanlı Devleti'nde devlete ait toprakların vergi gelirinin, asker yetiştirmeleri karşılığında sipahilere verilmesi sistemine ne ad verilir?",
           ["Tımar", "İskân", "İstimalet", "Lonca"], "A", "kolay", "Tip4a", "kavram", "metin", None, "c",
           "Tımar sistemi toprak ve askerlik düzenidir.", "Toprak gelirlerinin asker yetiştirmesi karşılığında sipahilere verilmesi tımar sistemidir. Cevap A.",
           {"B": "İskân, yerleştirme politikasıdır.", "C": "İstimalet, gönül alma politikasıdır.", "D": "Lonca, esnaf örgütüdür."}))

G[f"{T}_13"] = sutun_grafik("Bir tersanede yapılan gemi sayısı (temsilî)", ["1. yıl", "2. yıl", "3. yıl", "4. yıl"], [10, 15, 25, 30], eksen="Gemi sayısı", ymax=35, adim=5, deger_yaz=True)
S.append(Q("Grafikte Osmanlı döneminde bir tersanede yıllara göre yapılan gemi sayısı temsilî olarak gösterilmiştir.\n\n4. yılda yapılan gemi sayısı 1. yılda yapılanın kaç katıdır?",
           ["3", "20", "30", "2"], "A", "kolay", "Tip5a", "grafikli + işlem", "grafik", f"gorseller/{T}_13.svg", "c",
           "Kat, büyük değerin küçük değere bölünmesiyle bulunur.", "4. yılda 30, 1. yılda 10 gemi yapılmıştır. 30 ÷ 10 = 3. Cevap A.",
           {"B": "İki değer arasındaki farktır.", "C": "4. yılın değeridir.", "D": "Yanlış hesaplanmıştır."}, cizim=cz("sütun grafik", "Tersane", "kod (svg)")))

G[f"{T}_14"] = akis([("1", "Bilgi toplanır"), ("2", "Bilginin kaynağı belirlenir"), ("3", "?"), ("4", "Doğru bilgiler araştırmada kullanılır")], yon='yatay')
S.append(Q("Görseldeki akışta, bir öğrencinin topladığı bilgilerin doğruluğunu değerlendirme adımları gösterilmiştir. Üçüncü kutu boş bırakılmıştır.\n\nBoş kutuya aşağıdakilerden hangisi yazılmalıdır?",
           ["Bilgi başka güvenilir kaynaklarla karşılaştırılır", "Araştırma konusu belirlenir", "Bilgi hiç incelenmeden rapora yazılır", "Kaynaklar çöpe atılır"], "A", "kolay", "Tip3i", "görselli + sıralama", "şema", f"gorseller/{T}_14.svg", "ç",
           "Bilgilerin doğruluğu farklı kaynaklarla karşılaştırılarak değerlendirilir.", "Kaynak belirlendikten sonra bilgi başka güvenilir kaynaklarla karşılaştırılır; doğru olduğu anlaşılan bilgiler kullanılır. Cevap A.",
           {"B": "Konu araştırmanın başında belirlenir.", "C": "Bilgiler incelenmeden kullanılmamalıdır.", "D": "Kaynaklar karşılaştırma için gereklidir."}, cizim=cz("akış", "Doğrulama", "kod (svg)")))

anahtar_s(S, 3743, {6: "C"})
yaz_set(KAZ, T, BAS + "Test 03", OC, S, G)
