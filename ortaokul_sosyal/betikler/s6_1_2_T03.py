from s6_1_2_ortak import *
G = {}; S = []; T = "T03"

G[f"{T}_01"] = vv("V05", bant={0: "Dede", 1: "Baba", 2: "Ali", 3: "Kerem"})
S.append(Q("Görselde dede, baba ve iki çocuktan oluşan bir aile millî takımın maçını birlikte izlemektedir. Duvarda Türk bayrağı asılıdır.\n\nDede, baba ve iki çocuğun millî takımın maçını bir arada izlemesi en çok neyi gösterir?",
           ["Millî duyguların farklı kuşakları ortak bir heyecanda birleştirdiğini", "Futbolu yalnızca çocukların sevdiğini", "Maçların yalnızca evde izlenebildiğini", "Ailede herkesin farklı takımı tuttuğunu"], "A", "kolay", "Tip3l", "görselli + genelleme", "resim", f"gorseller/{T}_01.svg", "a",
           "Millî takımın başarısı gibi ortak duygular toplumu birleştirir.", "Dede, baba ve çocuklar farklı yaşlardadır; ama millî takım için aynı heyecanı paylaşırlar. Bu, millî duyguların kuşakları birleştirdiğini gösterir. Cevap A.",
           {"B": "Dede ve baba da maçı izlemektedir.", "C": "Görsel yalnızca bir evi göstermektedir; bu yargıya varılamaz.", "D": "Hepsi millî takımı desteklemektedir."}, cizim=cz("sahne", "Millî maç izleyen aile (V05)")))

G[f"{T}_02"] = vv("V01")
S.append(Q("Görselde bir okulda yapılan millî bayram töreni gösterilmiştir. Törenin başında İstiklal Marşı okunacaktır.\n\nİstiklal Marşı okunurken öğrencilerin göstermesi gereken davranış aşağıdakilerden hangisidir?",
           ["Arkadaşlarıyla sohbet etmek", "Sıradan çıkıp bayrağa koşmak", "Hazır olda durarak saygı göstermek", "Marşı dinlemeden sınıfa dönmek"], "C", "kolay", "Tip4c", "görselli + davranış", "resim", f"gorseller/{T}_02.svg", "a",
           "Millî sembollere saygı, toplumsal birliğin göstergesidir.", "İstiklal Marşı okunurken hazır olda durulur ve marş saygıyla söylenir ya da dinlenir. Cevap C.",
           {"A": "Sohbet etmek saygısızlıktır.", "B": "Tören düzeni bozulur.", "D": "Marş dinlenmeden ayrılmak saygısızlıktır."}, cizim=cz("sahne", "Bayram töreni (V01)")))

G[f"{T}_03"] = vv("V06", bant={0: "Depremden sonra Malatya'ya yardım gönderen iller"})
S.append(Q("Haritada bir depremden sonra Türkiye'nin farklı illerinden Malatya'ya gönderilen yardımlar oklarla gösterilmiştir. Haritanın sağ üst köşesinde yön oku bulunmaktadır.\n\nHaritaya göre yardım gönderen illerin çoğu Malatya'nın hangi yönündedir?",
           ["Doğusunda", "Batısında", "Güneyinde", "Kuzeydoğusunda"], "B", "zor", "Tip4b", "görselli + harita", "harita", f"gorseller/{T}_03.svg", "a",
           "Yardım ülkenin her yönünden gelebilir; harita yön bilgisiyle okunur.", "Okların büyük bölümü haritanın sol tarafındaki, yani Malatya'nın batısındaki illerden başlamaktadır. Doğudan ve kuzeydoğudan da birkaç ok gelir. Cevap B.",
           {"A": "Doğudan yalnızca birkaç ok vardır.", "C": "Güneyden gelen ok sayısı azdır.", "D": "Kuzeydoğudan birkaç ok gelir; çoğunluk batıdadır."}, cizim=cz("harita", "Yardım okları (V06)")))

G[f"{T}_04"] = v10("Mahalle Sofrası", "Cumartesi saat 19.00", "Park Meydanı")
S.append(Q("Yerel gazetede şu haber yer almıştır: \"Mahalle sakinleri cumartesi akşamı saat 19.00'da Park Meydanı'nda kurulacak ortak sofrada buluşacak.\" Görselin solunda bu haber, sağında ise bir öğrencinin haberden hazırladığı afiş gösterilmiştir.\n\nAfişle ilgili aşağıdakilerden hangisi söylenebilir?",
           ["Afişte haberdeki gün ve saat değiştirilmiştir.", "Afiş haberle ilgisi olmayan bir etkinliği duyurmaktadır.", "Haberdeki etkinlik, yer ve zaman korunarak afişe dönüştürülmüştür.", "Afişte haberdeki sofra resmi çıkarılmıştır."], "C", "orta", "Tip3k", "görselli + dönüştürme", "belge", f"gorseller/{T}_04.svg", "b",
           "Bir bilgi başka biçime dönüştürülürken bağlamı korunmalıdır.", "Afişte haberdeki etkinlik (mahalle sofrası), yer (Park Meydanı) ve zaman (cumartesi 19.00) korunmuş, sofra resmi de kullanılmıştır. Cevap C.",
           {"A": "Gün ve saat aynıdır.", "B": "Afiş aynı etkinliği duyurur.", "D": "Sofra resmi afişte de vardır."}, cizim=cz("dönüştürme", "Haber → afiş (V10)")))

G[f"{T}_05"] = vv("V12", isaret=N4)
S.append(Q("Görselde dört gelenek numaralandırılmıştır.\n\nBu geleneklerden hangisi aile içinde büyüklere duyulan saygıyı en açık biçimde gösterir?",
           ["1", "2", "3", "4"], "A", "kolay", "Tip4d", "görselli + yorum", "resim", f"gorseller/{T}_05.svg", "a",
           "El öpme, büyüklere saygının bir göstergesidir.", "1 numaralı görselde çocuk ninesinin elini öpmektedir; bu, aile büyüklerine saygının geleneksel bir göstergesidir. Cevap A.",
           {"B": "Düğün bir kutlama geleneğidir.", "C": "Asker uğurlama vatan görevine saygıyı gösterir.", "D": "Bayramlaşma komşular arasında da yapılır."}, cizim=cz("2×2", "Dört gelenek (V12)")))

G[f"{T}_06"] = kavram("Kültürel bağlarımız", [("Dil", "Türkçe"), ("Gelenek", "Kına gecesi"), ("Ortak tarih", "Kurtuluş Savaşı"), ("Sanat", "Türküler")])
S.append(Q("Bir öğrenci aşağıdaki metni görseldeki şemaya dönüştürmüştür:\n\n\"Ortak dilimiz Türkçe, kına gecesi gibi geleneklerimiz ve türkülerimiz bizi birbirimize bağlar.\"\n\nÖğrenci, metinde olmayan hangi bilgiyi şemaya eklemiştir?",
           ["Dil – Türkçe", "Gelenek – Kına gecesi", "Sanat – Türküler", "Ortak tarih – Kurtuluş Savaşı"], "D", "zor", "Tip3d", "görselli + dönüştürme", "şema", f"gorseller/{T}_06.svg", "b",
           "Bilgi dönüştürülürken metinde olmayan bilgi eklenmemelidir.", "Metinde Türkçe, kına gecesi ve türküler vardır; ortak tarih ve Kurtuluş Savaşı metinde geçmez. Cevap D.",
           {"A": "Metinde Türkçe geçer.", "B": "Metinde kına gecesi geçer.", "C": "Metinde türküler geçer."}, cizim=cz("kavram haritası", "Kültürel bağlar", "kod (svg)")))

G[f"{T}_07"] = kartlar([("I", "Kızılay'a kan bağışında bulunmak", {}), ("II", "Yası olan komşuya taziye ziyaretine gitmek", {}), ("III", "Okul kantininden yiyecek satın almak", {})], sutun=3, numara=False, baslik="Davranışlar")
S.append(Q("Görseldeki kartlarda üç davranış verilmiştir.\n\nBu davranışlardan hangileri yardımlaşma ve dayanışmaya örnektir?",
           ["Yalnız I", "I ve II", "II ve III", "I, II ve III"], "B", "kolay", "Tip1", "öncüllü + görselli", "kart", f"gorseller/{T}_07.svg", "a",
           "Yardımlaşma ve dayanışma, zor günde insanların birbirine destek olmasıdır.", "Kan bağışı (I) ve taziye ziyareti (II) insanların zor günde birbirine destek olmasıdır. Kantinden alışveriş bir ihtiyaçtır, dayanışma değildir. Cevap B.",
           {"A": "II de dayanışmadır.", "C": "III dayanışma değildir.", "D": "III dayanışma değildir."}, cizim=cz("kartlar", "Üç davranış", "kod (svg)")))

S.append(Q("Türk bayrağı millî birliğimizin sembolüdür ve ona saygı göstermek her vatandaşın görevidir.\n\nAşağıdakilerden hangisi bayrağımıza saygı göstermeye örnek DEĞİLDİR?",
           ["Bayrağı yere düşürmemek", "Bayrak çekilirken hazır olda durmak", "Yıpranmış ve yırtılmış bayrağı direkte bırakmak", "Millî bayramlarda evlere bayrak asmak"], "C", "kolay", "Tip3a", "olumsuz + davranış", "metin", None, "a",
           "Bayrağa saygı, millî değerlere bağlılığın göstergesidir.", "Yıpranmış ve yırtılmış bayrak direkte bırakılmaz; yenisiyle değiştirilir. Diğer davranışlar saygı göstergesidir. Cevap C.",
           {"A": "Bayrak yere düşürülmez.", "B": "Bayrak çekilirken saygı gösterilir.", "D": "Bayram coşkusunu bayrakla paylaşmaktır."}, kok_tipi="olumsuz"))

G[f"{T}_09"] = balonlar([("Elif", "Bence en güzel gelenek, bayramlarda büyükleri ziyaret etmektir.", dict(kiz=True, giysi=PAL[0], sac=2)),
                         ("Kerem", "Bayramlarda pek çok aile büyüklerini ziyaret eder.", dict(giysi=PAL[5], sac=1))])
S.append(Q("Görselde Elif ile Kerem'in bayramlarla ilgili konuşmaları verilmiştir.\n\nBu konuşmalardan hangisi nesnel bir ifadedir?",
           ["Yalnız Elif'in", "Yalnız Kerem'in", "İkisinin de", "Hiçbirinin"], "B", "orta", "Tip3e", "görselli + nesnel ifade", "resim", f"gorseller/{T}_09.svg", "c",
           "Nesnel ifade kişisel görüş içermez, herkesçe doğrulanabilir.", "Elif \"bence en güzel\" diyerek kişisel görüşünü bildirmiştir. Kerem ise gözlenebilir ve doğrulanabilir bir bilgi vermiştir. Cevap B.",
           {"A": "Elif'in ifadesi öznel bir yargıdır.", "C": "Elif'in ifadesi öznedir.", "D": "Kerem'in ifadesi nesneldir."}, cizim=cz("konuşma balonu", "Elif ve Kerem", "kod (svg)")))

S.append(Q("Düğün, bayram, asker uğurlama gibi gelenekler büyüklerden küçüklere aktarılarak bugüne kadar gelmiştir.\n\nGelenekler kuşaktan kuşağa aktarılmasaydı aşağıdakilerden hangisinin yaşanması beklenirdi?",
           ["Kuşaklar arasındaki kültürel bağın zayıflaması", "Bayramların daha kalabalık kutlanması", "Kuşaklar arasındaki anlayışın daha da artması", "Türkçenin daha çok konuşulması"], "A", "orta", "Tip3c", "bağlam + varsayım", "metin", None, "a",
           "Geleneklerin aktarılması kuşaklar arasındaki bağı güçlendirir.", "Gelenekler büyüklerle küçükleri ortak alışkanlıklarda buluşturur. Aktarılmasaydı kuşaklar arasındaki kültürel bağ zayıflardı. Cevap A.",
           {"B": "Gelenekler aktarılmazsa bayram coşkusu azalabilir.", "C": "Aktarım olmazsa kuşaklar birbirinden uzaklaşır; anlayış artmaz.", "D": "Dil kullanımı bundan doğrudan etkilenmez."}))

S.append(Q("Kurtuluş Savaşı yıllarında Anadolu kadınları kağnılarla cepheye cephane taşıdı. Köylüler ellerindeki yiyecekleri orduyla paylaştı. Çocuklar bile cepheye giden askerlere yardım etmek için ellerinden geleni yaptı.\n\nBu metinden çıkarılabilecek en doğru sonuç aşağıdakilerden hangisidir?",
           ["Savaşa yalnızca askerler katkı vermiştir.", "Kadınlar ve çocuklar savaştan tamamen uzak tutulmuştur.", "Köylüler orduya hiçbir destek vermemiştir.", "Ortak amaç toplumun bütün kesimlerini birleştirmiştir."], "D", "orta", "Tip3f", "uzun şıklı + bağlam", "metin", None, "a",
           "Ortak tarihteki dayanışma, toplumsal birliğin güçlü bir örneğidir.", "Kadınlar, köylüler ve çocuklar savaşa farklı biçimlerde destek olmuştur. Bu, vatanı kurtarma amacının toplumun bütün kesimlerini birleştirdiğini gösterir. Cevap D.",
           {"A": "Kadınlar, köylüler ve çocuklar da katkı vermiştir.", "B": "Kadınlar cephane taşımıştır.", "C": "Köylüler yiyeceklerini paylaşmıştır."}))

S.append(Q("Bir milletin bireylerini birbirine bağlayan, geçmişten geleceğe aktarılan dil, gelenek, sanat ve inanç gibi maddi ve manevi değerlerin tamamına verilen ad aşağıdakilerden hangisidir?",
           ["Kültür", "Ekonomi", "İklim", "Nüfus"], "A", "kolay", "Tip4a", "bağlam + kavram", "metin", None, "a",
           "Kültür, bir toplumu bir arada tutan maddi ve manevi değerlerin bütünüdür.", "Dil, gelenek, sanat ve inanç gibi kuşaktan kuşağa aktarılan maddi ve manevi değerlerin tamamına kültür denir. Cevap A.",
           {"B": "Ekonomi üretim ve tüketimle ilgilidir.", "C": "İklim hava durumunun uzun süreli ortalamasıdır.", "D": "Nüfus bir yerde yaşayan insan sayısıdır."}))

S.append(Q("Aşağıdakilerin hangisinde verilen ögelerin tamamı kültürel bağlarımıza örnektir?",
           ["Türkçe, hava durumu, türküler", "Bayramlar, trafik ışıkları, kına gecesi", "Türkçe, bayramlar, türküler", "Halk oyunları, alışveriş merkezi, düğünler"], "C", "kolay", "Tip2a", "bağlam + sınıflama", "metin", None, "a",
           "Dil, bayramlar, müzik ve gelenekler kültürel bağlardır.", "Türkçe (dil), bayramlar ve türküler (sanat) kültürel bağlardır. Diğer seçeneklerde hava durumu, trafik ışıkları ve alışveriş merkezi gibi kültürel bağ olmayan ögeler vardır. Cevap C.",
           {"A": "Hava durumu kültürel bağ değildir.", "B": "Trafik ışıkları kültürel bağ değildir.", "D": "Alışveriş merkezi kültürel bağ değildir."}))

G[f"{T}_14"] = sutun_grafik("Köy okullarına gönderilen kitap sayısı", ["6/A", "6/B", "6/C", "6/D"], [120, 80, 100, 60], eksen="Kitap sayısı", ymax=140, adim=20, deger_yaz=True)
S.append(Q("Bir okulun 6. sınıfları, \"Kardeş Okul\" kampanyasıyla köy okullarına kitap göndermiştir. Grafikte sınıfların gönderdiği kitap sayıları verilmiştir.\n\nGrafiğe göre 6. sınıflar köy okullarına toplam kaç kitap göndermiştir?",
           ["300", "320", "340", "360"], "D", "kolay", "Tip5a", "grafikli + işlem", "grafik", f"gorseller/{T}_14.svg", "b",
           "Ortak bir amaç için yapılan katkılar birleşince büyük bir dayanışma ortaya çıkar.", "120 + 80 + 100 + 60 = 360 kitap. Cevap D.",
           {"A": "6/D'nin 60 kitabı eklenmemiştir.", "B": "Toplama hatası yapılmıştır.", "C": "Toplama hatası yapılmıştır."}, cizim=cz("sütun grafiği", "120-80-100-60", "kod (svg)")))

yaz_set(KAZ, T, BAS + "Test 03", OC, S, G)
