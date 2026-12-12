from s6_3_2_ortak import *
G = {}; S = []; T = "T04"

G[f"{T}_01"] = vv("V01", isaret=N(9), bant={0: ""})
S.append(Q("Haritada VII-XIII. yüzyıllar arasında İslam medeniyetinin önemli ilim ve kültür merkezlerinden bazıları numaralarla gösterilmiştir.\n\nAbbasi Devleti'nin başkenti olan ve Beytülhikme'nin kurulduğu şehir hangi numarayla gösterilmiştir?",
           ["4", "3", "5", "1"], "A", "orta", "Tip2b", "görselli + harita", "harita", f"gorseller/{T}_01.svg", "a",
           "Abbasilerin başkenti Bağdat, Dicle Nehri kıyısında kurulmuştur.", "Bağdat, bugünkü Irak'ta Dicle Nehri kıyısındadır; haritada 4 numarayla gösterilmiştir. Cevap A.",
           {"B": "3 numara Şam'dır; Emevilerin başkentidir.", "C": "5 numara Kahire'dir.", "D": "1 numara Mekke'dir."}, cizim=cz("harita", "İlim merkezleri (V01)")))

G[f"{T}_02"] = vv("V06")
S.append(Q("Görselde çöl ortasında yapılmış bir kervansaray görülmektedir. Kervansarayların kalın duvarları, tek ve sağlam bir giriş kapısı vardı. İçinde yolcular için odalar, hayvanlar için ahırlar ve su kaynakları bulunurdu.\n\nKervansarayların bu özelliklerle yapılmasının temel nedeni aşağıdakilerden hangisidir?",
           ["Yolcuların ve kervanların güvenliğini sağlamak ve ihtiyaçlarını karşılamak", "Bilginlerin gökyüzünü gözlemlemesini sağlamak", "Hastaları tedavi etmek", "Öğrencilere düzenli eğitim vermek"], "A", "orta", "Tip3j", "görselli + neden", "resim", f"gorseller/{T}_02.svg", "c",
           "Kervansaraylar ticaret yollarında güvenli konaklama sağlayan yapılardır.", "Kalın duvarlar ve tek kapı güvenliği; odalar, ahırlar ve su kaynakları da yolcuların ihtiyaçlarını karşılamayı sağlar. Cevap A.",
           {"B": "Gökyüzü gözlemleri rasathanelerde yapılırdı.", "C": "Hastalar darüşşifalarda tedavi edilirdi.", "D": "Düzenli eğitim medreselerde verilirdi."}, cizim=cz("sahne", "Kervansaray (V06)")))

G[f"{T}_03"] = vv("V09")
S.append(Q("Görselde bir masanın üzerinde terazi, kitap ve mühürlü bir belge bulunmaktadır. Terazi adaleti, kitap yazılı hukuk kurallarını, mühürlü belge ise kadının verdiği kararı temsil etmektedir.\n\nBu görselden İslam medeniyetinde hukukla ilgili hangi çıkarım yapılabilir?",
           ["Kararların yazılı kurallara dayandırılmasına ve kayıt altına alınmasına önem verilmiştir.", "Davalar hiçbir kayıt tutulmadan görülmüştür.", "Hukuk kuralları yalnızca ticarette uygulanmıştır.", "Kadılar karar vermek yerine yalnızca belge yazmıştır."], "A", "orta", "Tip3b", "görselli + çıkarım", "resim", f"gorseller/{T}_03.svg", "c",
           "Yazılı kurallar ve kayıtlar adaletli bir yargının temelidir.", "Kitap yazılı kuralları, mühürlü belge de kararların kayda geçirildiğini gösterir. Cevap A.",
           {"B": "Mühürlü belge kararların kayıt altına alındığını gösterir.", "C": "Görselde ticaretle ilgili bir öğe yoktur.", "D": "Mühürlü belge kadının verdiği kararı temsil eder."}, cizim=cz("kompozisyon", "Hukuk (V09)")))

G[f"{T}_04"] = v11({"egitim": "Medrese", "bilim": "Rasathane", "sanat": "Hat", "mimari": "Cami", "hukuk": "?"}, merkez="İslam medeniyeti")
S.append(Q("Görseldeki kavram haritasında İslam medeniyetinin katkıları alan simgeleriyle ilişkilendirilmiştir: kitap eğitim, usturlap bilim, terazi hukuk, hat çerçevesi sanat, cami mimari alanını göstermektedir. Kutulardan biri boş bırakılmıştır.\n\nSoru işaretli kutuya aşağıdakilerden hangisi yazılmalıdır?",
           ["Kadılık", "Tezhip", "Darüşşifa", "Usturlap"], "A", "orta", "Tip2d", "görselli + tamamlama", "şema", f"gorseller/{T}_04.svg", "b",
           "Kadılık, İslam medeniyetinde yargı görevini yürüten kurumdur.", "Soru işaretli kutu terazi simgesinin, yani hukukun yanındadır. Hukukla ilgili kavram kadılıktır. Cevap A.",
           {"B": "Tezhip bir sanat dalıdır.", "C": "Darüşşifa bir hastanedir; sağlıkla ilgilidir.", "D": "Usturlap bir bilim aracıdır."}, cizim=cz("kavram haritası", "Alanlar (V11)")))

G[f"{T}_05"] = karsilastir(("Beytülhikme", ["IX. yüzyıl, Bağdat", "Çeviri ve araştırma merkezi", "Bilginler eserleri inceledi."]), ("Nizamiye Medreseleri", ["XI. yüzyıl, Bağdat ve başka şehirler", "Düzenli eğitim veren okullar", "Öğrencilere burs verildi."]))
S.append(Q("Görselde İslam medeniyetindeki iki kurum karşılaştırılmıştır.\n\nBu iki kurumun ortak özelliği aşağıdakilerden hangisidir?",
           ["Eğitim ve bilimin gelişmesine katkı sağlamaları", "Aynı yüzyılda kurulmaları", "Yalnızca çeviri yapmaları", "Endülüs'te kurulmaları"], "A", "orta", "Tip5d", "görselli + karşılaştırma", "tablo", f"gorseller/{T}_05.svg", "b",
           "Benzer işlevli kurumlar ortak özellikleriyle karşılaştırılabilir.", "Beytülhikme araştırma ve çeviriyle bilime, Nizamiye Medreseleri de düzenli eğitimle eğitime katkı sağlamıştır. Cevap A.",
           {"B": "Beytülhikme IX., Nizamiye XI. yüzyılda kurulmuştur.", "C": "Nizamiye Medreseleri eğitim kurumudur; yalnızca çeviri yapmamıştır.", "D": "İkisi de Bağdat'ta kurulmuştur."}, cizim=cz("karşılaştırma", "İki kurum", "kod (svg)")))

G[f"{T}_06"] = tablo_svg(["No", "Katkı", "Ahmet'in yazdığı alan"], [["1", "Harezmi'nin cebir çalışmaları", "Bilim"], ["2", "Tezhip", "Sanat"], ["3", "Nizamiye Medreseleri", "Eğitim"], ["4", "Usturlap", "Sanat"]], genis=[80, 500, 360], ust="Ahmet'in tablosu")
S.append(Q("Ahmet, İslam medeniyetinin bazı katkılarını alanlarıyla eşleştirmiştir.\n\nAhmet hangi satırdaki eşleştirmeyi düzeltmelidir?",
           ["4", "1", "2", "3"], "A", "kolay", "Tip5b", "tablolu + hata bulma", "tablo", f"gorseller/{T}_06.svg", "b",
           "Usturlap bir gözlem ve ölçüm aracıdır; bilim alanıyla ilişkilidir.", "Usturlap gök cisimlerinin konumunu ölçmeye yarayan bir araçtır; sanat değil bilim alanıyla ilişkilidir. Cevap A.",
           {"B": "Cebir bir matematik çalışmasıdır; bilim alanındadır.", "C": "Tezhip bir kitap süsleme sanatıdır.", "D": "Nizamiye Medreseleri eğitim kurumudur."}, cizim=cz("tablo", "Eşleştirme", "kod (svg)")))

S.append(Q("Biruni ile ilgili şu ifadeler verilmiştir:\n\nI. Dünya'nın büyüklüğünü hesaplamaya çalışmıştır.\nII. Hindistan'ın tarihi ve kültürü hakkında eser yazmıştır.\nIII. El-Kanun fi't-Tıb adlı tıp kitabını yazmıştır.\n\nBu ifadelerden hangileri doğrudur?",
           ["I ve II", "I ve III", "II ve III", "I, II ve III"], "A", "orta", "Tip1", "öncüllü + bilgi", "metin", None, "a",
           "Biruni astronomi, coğrafya ve tarih alanlarında çalışmıştır.", "Biruni Dünya'nın büyüklüğünü hesaplamış (I) ve Hindistan hakkında eser yazmıştır (II). El-Kanun fi't-Tıb İbn Sina'nın eseridir (III yanlış). Cevap A.",
           {"B": "III İbn Sina'ya aittir.", "C": "III yanlıştır; I doğrudur.", "D": "III yanlıştır."}))

S.append(Q("VIII. yüzyılda İslam dünyasında kâğıt üretimi yaygınlaşmıştır.\n\nAşağıdakilerden hangisi kâğıdın yaygınlaşmasının sonuçlarından biri olarak gösterilemez?",
           ["Taşa yazı kazımanın yaygınlaşması", "Kitap sayısının artması", "Kütüphanelerin zenginleşmesi", "Bilginin daha kolay yayılması"], "A", "orta", "Tip3a", "olumsuz + sonuç", "metin", None, "c",
           "Kâğıt, yazılı eserlerin çoğalmasını kolaylaştırmıştır.", "Kâğıt yaygınlaştıkça yazı için taş gibi zor malzemelere daha az ihtiyaç duyulmuştur; taşa yazı kazımanın yaygınlaşması bir sonuç değildir. Cevap A.",
           {"B": "Ucuz kâğıt kitap sayısını artırmıştır.", "C": "Kitaplar arttıkça kütüphaneler zenginleşmiştir.", "D": "Kitapların çoğalması bilginin yayılmasını kolaylaştırmıştır."}, kok_tipi="olumsuz"))

G[f"{T}_09"] = balonlar([("Kerem", "İslam medeniyetinin mimariye katkısını anlatan bir pano hazırlayacağım. Panoya hangi örneği koymalıyım?", dict(kiz=False, giysi=PAL[0], sac=1))])
S.append(Q("Görselde Kerem, hazırlayacağı pano için bir örnek aramaktadır.\n\nKerem için en uygun örnek ve gerekçesi aşağıdakilerden hangisidir?",
           ["Kubbetü's-Sahra; çünkü kubbesi ve süslemeleriyle günümüze ulaşan bir yapıdır.", "El-Kanun fi't-Tıb; çünkü Avrupa'da okutulan bir tıp kitabıdır.", "Usturlap; çünkü zamanı ve yönü belirlemeye yarayan bir araçtır.", "Tezhip; çünkü kitap sayfalarını süsleyen bir sanattır."], "A", "kolay", "Tip3k", "görselli + karar", "konuşma", f"gorseller/{T}_09.svg", "b",
           "Mimari katkılar yapılarla örneklendirilir.", "Kerem mimariyle ilgili örnek arıyor. Kubbetü's-Sahra bir yapıdır ve mimari katkıya örnektir. Cevap A.",
           {"B": "El-Kanun tıp alanındadır.", "C": "Usturlap bilim alanındadır.", "D": "Tezhip sanat alanındadır; bir yapı değildir."}, cizim=cz("konuşma balonu", "Kerem'in panosu", "kod (svg)")))

S.append(Q("XII. yüzyılda İspanya'da İslam bilginlerinin Arapça yazdığı pek çok kitap Latinceye çevrilmiştir. Bu kitaplar Avrupa'daki okullarda uzun süre okutulmuştur.\n\nBu çeviriler yapılmasaydı aşağıdakilerden hangisi beklenirdi?",
           ["İslam bilginlerinin çalışmalarının Avrupa'da tanınması gecikirdi.", "İslam dünyasında hiç Arapça kitap yazılmazdı.", "İslam bilginleri yeni eserler yazmayı bırakırdı.", "Avrupa'da hiçbir zaman okul açılmazdı."], "A", "orta", "Tip3c", "bağlam + varsayım", "metin", None, "c",
           "Çeviriler bilginin farklı dillere ve toplumlara ulaşmasını sağlar.", "Avrupa'daki okullarda Latince kullanıldığından çeviriler olmasaydı bu eserler Avrupa'da daha geç tanınırdı. Cevap A.",
           {"B": "Arapça kitaplar çevirilerden önce yazılmıştır.", "C": "Çeviriler İslam bilginlerinin eser yazmasını etkilemezdi.", "D": "Bu aşırı bir genellemedir."}))

S.append(Q("İslam medeniyetinde kitapçılar çarşıları kurulmuş, şehirlerde halka açık kütüphaneler yaygınlaşmış, kitap yazma ve çoğaltma önemli bir meslek hâline gelmiştir.\n\nBu gelişmelerin insanlığın ortak mirasına katkısını en iyi açıklayan ifade aşağıdakilerden hangisidir?",
           ["Kitap üretiminin ve okuma alışkanlığının yaygınlaşması, bilginin korunmasına ve daha geniş kesimlere ulaşmasına katkı sağlamıştır.", "Kütüphanelerin yalnızca hükümdarlara açık tutulması, bilginin halktan saklanarak korunmasını sağlamış ve okuma alışkanlığını azaltmıştır.", "Kitapların el yazmasıyla çoğaltılması bilgilerin tamamen yanlış aktarılmasına yol açmış, bu nedenle hiçbir eser günümüze ulaşmamıştır.", "Kitapçılar çarşısının kurulması en çok kâğıt ve mürekkep ticaretini geliştirmiş, kitap yazma ise zamanla zengin ailelerin uğraşı olarak kalmıştır."], "A", "zor", "Tip3f", "uzun şıklı + bağlam", "metin", None, "c",
           "Kitap kültürü bilginin korunmasını ve yayılmasını sağlar.", "Kütüphanelerin halka açık olması ve kitap üretiminin artması, bilginin korunmasını ve daha çok kişiye ulaşmasını sağlamıştır. Cevap A.",
           {"B": "Metinde kütüphanelerin halka açık olduğu belirtilmiştir.", "C": "Pek çok el yazması eser günümüze ulaşmıştır.", "D": "Metinde kitap yazma ve çoğaltmanın önemli bir meslek hâline geldiği, kütüphanelerin halka açıldığı belirtilmiştir."}))

S.append(Q("Yazıyı belirli ölçü ve kurallara göre güzel ve estetik biçimde yazma sanatına ne ad verilir?",
           ["Hat", "Tezhip", "Çini", "Minyatür"], "A", "kolay", "Tip4a", "bağlam + kavram", "metin", None, "a",
           "Hat, İslam medeniyetinde gelişen güzel yazı sanatıdır.", "Yazının kurallarına göre güzel yazılmasına hat sanatı denir. Cevap A.",
           {"B": "Tezhip kitap süsleme sanatıdır.", "C": "Çini desenli pişmiş toprak kaplamadır.", "D": "Minyatür kitaplardaki küçük resimlerdir."}))

G[f"{T}_13"] = yatay_grafik("Bir kütüphanedeki el yazması eserlerin konuları (temsilî)", ["Tıp", "Astronomi", "Matematik", "Hukuk", "Coğrafya"], [14, 10, 8, 7, 4], eksen="Eser sayısı", xmax=16, adim=2)
S.append(Q("Grafikte bir kütüphanede bulunan el yazması eserlerin konularına göre sayıları verilmiştir.\n\nTıp konulu eserlerin sayısı, hukuk konulu eserlerin sayısının kaç katıdır?",
           ["2", "3", "4", "7"], "A", "orta", "Tip5a", "grafikli + işlem", "grafik", f"gorseller/{T}_13.svg", "b",
           "Grafikteki iki değer bölme işlemiyle karşılaştırılır.", "Tıp 14, hukuk 7 eserdir. 14 ÷ 7 = 2. Cevap A.",
           {"B": "Bu değer grafikte bir karşılığa sahip değildir.", "C": "Tıp ile astronominin farkıdır.", "D": "Hukuk eserlerinin sayısıdır."}, cizim=cz("yatay çubuk grafik", "El yazmaları", "kod (svg)")))

G[f"{T}_14"] = akis([("1", "Darüşşifaya gelme"), ("2", "Hekimin muayenesi"), ("3", "?"), ("4", "İyileşip evine dönme")], yon='yatay')
S.append(Q("Görseldeki akışta bir hastanın darüşşifada geçirdiği süreç gösterilmiştir. Üçüncü kutu boş bırakılmıştır.\n\nBoş kutuya aşağıdakilerden hangisi yazılmalıdır?",
           ["İlaç ve bakımla tedavi edilme", "Darüşşifaya kayıt yaptırma", "Hekimin yeniden muayene etmesi", "Hekimin tıp kitabı yazması"], "A", "kolay", "Tip3i", "görselli + tamamlama", "şema", f"gorseller/{T}_14.svg", "b",
           "Darüşşifada hasta muayeneden sonra tedavi edilir.", "Muayene edilen hasta ilaç ve bakımla tedavi edilir, iyileşince evine döner. Cevap A.",
           {"B": "Kayıt darüşşifaya gelişte, muayeneden önce yapılır.", "C": "Muayene 2. adımda yapılmıştır; iyileşmek için tedavi gerekir.", "D": "Kitap yazmak hekimin işidir; hastanın sürecinin bir adımı değildir."}, cizim=cz("akış", "Darüşşifa", "kod (svg)")))

anahtar_s(S, 3204, {6: "A"})
yaz_set(KAZ, T, BAS + "Test 04", OC, S, G)
