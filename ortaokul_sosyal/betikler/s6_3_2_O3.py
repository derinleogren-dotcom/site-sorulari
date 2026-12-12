from s6_3_2_ortak import *
G = {}; S = []; T = "O3"
ALAN = {0: "Eğitim", 1: "Bilim", 2: "Hukuk", 3: "Sanat", 4: "Mimari"}

G[f"{T}_01"] = vv("V10", isaret=N(3))
S.append(OQ("Görselde bir rafın üzerinde tıp ve eczacılıkla ilgili bazı öğeler numaralarla gösterilmiştir.\n\nAşağıdaki soruları cevaplayınız.",
            [("a", "İlaç hazırlarken bitkileri ezmek için kullanılan aracın numarasını ve adını yazınız.", "3 (1), havan / dibek (1).", 2, "a"),
             ("b", "Görseldeki kitap ve şifalı otlardan yola çıkarak İslam medeniyetinin tıp ve eczacılık alanındaki İKİ katkısını açıklayınız.", "Her katkı 4 puan: tıp bilgilerinin kitaplarda toplanıp aktarılması (El-Kanun gibi eserler); bitkilerden ilaç hazırlanması ve eczacılığın gelişmesi; darüşşifalarda tedavi ve hekim yetiştirme.", 8, "b"),
             ("c", "Bu alanda yetişen ve eseri Avrupa'da yüzyıllarca okutulan bir İslam bilgininin adını yazınız.", "İbn Sina (2). Zehravi, Razi gibi tıp alanında eserleri Avrupa'da okutulan başka bir bilgin de kabul edilir.", 2, "a")],
            "orta", "K15", f"gorseller/{T}_01.svg", "resim", "Tıp ve eczacılıkta bilgi kitaplar aracılığıyla aktarılmıştır.", "", cizim=cz("kompozisyon", "Tıp (V10)")))

G[f"{T}_02"] = v08()
S.append(OQ("Bir okulun öğrencileri müze gezisinden sonra \"En çok ilgimi çeken alan\" anketini doldurmuştur. Grafikteki simgeler soldan sağa mimari (cami), bilim (usturlap), sanat (hat çerçevesi), eğitim (kitap) ve hukuk (terazi) alanlarını göstermektedir. Sanat alanını 7, eğitim alanını 5 öğrenci seçmiştir.\n\nMüze gelecek gezi için şu kararı vermiştir:\n• 6 ya da daha fazla öğrencinin seçtiği alanlar için ayrı bir rehberli tur düzenlenecek.\n• 6'dan az öğrencinin seçtiği alanlar tek bir ortak turda birleştirilecek.\n\nAşağıdaki soruları cevaplayınız.",
            [("a", "Grafiğe göre ayrı rehberli tur düzenlenecek alanları yazınız. Bu alanların her biri için rehberin tanıtabileceği İslam medeniyetine ait birer eser ya da kurum yazınız.", "Alanlar: mimari, bilim, sanat (her biri 1 puan). Örnekler (her biri 2 puan; üçüncüsü 1 puan): mimari → kervansaray, Kubbetü's-Sahra, darüşşifa; bilim → usturlap, El-Kanun, cebir kitabı, rasathane; sanat → hat, tezhip, çini, minyatür.", 8, "b"),
             ("b", "Hukuk alanının az ilgi görmesinin bir nedenini tahmin ediniz ve bu alana ilgiyi artırmak için müzeye bir öneri yazınız.", "Neden (3): hukuk alanının müzede somut eserlerle daha az gösterilmesi / kavramların soyut olması. Öneri (3): kadı sicilleri, mühürlü belgeler gibi eserler sergilemek, canlandırma yapmak, örnek bir davayı anlatmak.", 6, "c")],
            "orta", "K10", f"gorseller/{T}_02.svg", "grafik", "Veriler koşullara göre yorumlanarak karar verilir.", "", cizim=cz("sütun grafik", "Gezi anketi (V08)")))

G[f"{T}_03"] = vv("V03", bant=ALAN, isaret=N(8))
S.append(OQ("Görselin üst kısmında beş alan, altta ise numaralı kartlar verilmiştir. Bu soruda yalnızca şu kartları kullanınız: 1 medrese binası, 2 çini tabak, 4 kervansaray, 6 tezhip, 8 şadırvan.\n\nAşağıdaki soruları cevaplayınız.",
            [("a", "1, 2, 4, 6 ve 8 numaralı kartları alanlarına göre gruplandıran bir tablo çiziniz. Tablonun sütunlarına alan adlarını, altına kart numaralarını yazınız.", "Tablo çizimi ve sütun başlıkları (2). Doğru yerleştirme (her kart 1,6 puan, toplam 8): Sanat 2, 6; Mimari 1, 4, 8. Medrese binasını eğitim sütununa ya da hem mimari hem eğitim sütununa yazan kabul edilir.", 10, "b"),
             ("b", "Tablonuza bilim ve hukuk alanları için eklenebilecek, İslam medeniyetine ait birer eser, kurum ya da çalışma yazınız.", "Bilim (2): usturlap, rasathane, El-Kanun, cebir kitabı. Hukuk (2): kadılık, kadı sicilleri, yazılı hukuk kuralları.", 4, "c")],
            "orta", "K14", f"gorseller/{T}_03.svg", "şema", "Eserler alanlarına göre sınıflandırılabilir.", "", cizim=cz("sınıflama", "Eser-alan (V03)")))

G[f"{T}_04"] = vv("V06")
S.append(OQ("Görselde ticaret yolu üzerinde yapılmış bir kervansaray görülmektedir.\n\nDeniz: \"Kervansaraylar yalnızca birer bina değildi; ticaretin gelişmesine ve kültürlerin kaynaşmasına da katkı sağladı.\"\n\nAşağıdaki soruları cevaplayınız.",
            [("a", "Deniz'in ticaretle ilgili yorumunu destekleyen bir bilgi yazınız ve açıklayınız.", "Kervansarayın işlevi (3): konaklama, güvenlik, hayvanların ve yüklerin korunması. Ticarete etkisi (3): mallar uzak yerlere güvenle taşınmış, ticaret artmıştır.", 6, "c"),
             ("b", "Kervansarayların kültürlerin kaynaşmasına nasıl katkı sağlamış olabileceğini açıklayınız.", "Farklı bölgelerden gelen tüccar ve yolcular aynı yerde konaklamış (3); bilgi, haber, eşya ve gelenekler paylaşılmıştır (3).", 6, "c")],
            "orta", "K13", f"gorseller/{T}_04.svg", "resim", "Kervansaraylar ticaret ve kültür alışverişine katkı sağlamıştır.", "", cizim=cz("sahne", "Kervansaray (V06)")))

S.append(OQ("Sınıfınız \"İslam medeniyetinin bilime katkıları\" konulu bir sunum hazırlayacaktır. Sunumda yalnızca bir bilgin tanıtılabilecektir. İki öneri vardır; bunlardan istediğinizi seçebilirsiniz:\n\n1. öneri: Harezmi\n2. öneri: Biruni\n\nAşağıdaki soruyu cevaplayınız.",
            [("a", "Seçtiğim bilgin: ________\nÇalıştığı alan: ________\nÖnemli bir çalışması: ________\nGerekçem (bu bilginin çalışmalarının neden insanlığın ortak mirası sayıldığını ve günümüze bir etkisini yazınız):\n________\n________\n________", "Seçim puanlanmaz. Alan (3): Harezmi → matematik (cebir), astronomi ya da coğrafya; Biruni → astronomi, coğrafya, matematik, fizik ya da tarih; bilginin çalıştığı alanlardan herhangi biri tam puan alır. Çalışma (5): Harezmi → cebir kitabı, Hint rakamlarının ve sıfırın yayılması, astronomi tabloları; Biruni → Dünya'nın büyüklüğünü hesaplama, Hindistan hakkındaki eseri, maddelerin özgül ağırlığını ölçme; bilginle doğru eşleşen başka bir çalışma da kabul edilir. Gerekçe (8): somut bilgi (3), ortak mirasa katkıyı açıklama (3), günümüzle ilişki (2).", 16, "c")],
            "orta", "K4", None, "metin", "Bilginlerin çalışmaları insanlığın ortak mirasına katkı sağlamıştır.", ""))

S.append(OQ("İslam medeniyetinde bilgiler farklı yollarla korunmuş ve başka toplumlara aktarılmıştır.\n\nAşağıdaki soruyu cevaplayınız.",
            [("a", "Bilginin korunmasını ya da başka toplumlara aktarılmasını sağlayan ÜÇ yöntem yazınız (ör. bir kurum, bir malzeme, bir çalışma).", "Her yöntem 3 puan: çeviriler (Beytülhikme, İspanya'daki Latince çeviriler), kâğıt üretimi, kütüphaneler, medreseler, kitapların el yazmasıyla çoğaltılması.", 9, "a"),
             ("b", "Yazdığınız yöntemlerden birinin insanlığın ortak mirasına katkısını ayrıntılı açıklayınız.", "Yöntemle katkı arasında açık bağ (5), somut örnek (4). Örnek: Çeviriler sayesinde Yunanca eserler korunmuş, geliştirilmiş ve Latinceye çevrilerek Avrupa'ya ulaşmıştır.", 9, "c")],
            "orta", "K7", None, "metin", "Bilginin korunması ve aktarılması ortak mirasın sürmesini sağlar.", ""))

G[f"{T}_07"] = balonlar([("Ece", "İslam medeniyetindeki bilim çalışmaları sadece o dönemin insanları için önemliydi; bugüne bir etkisi yoktur.", dict(kiz=True, giysi=PAL[4], sac=2))])
S.append(OQ("Görselde Ece'nin İslam medeniyetindeki bilim çalışmaları hakkındaki görüşü verilmiştir.\n\nAşağıdaki soruları cevaplayınız.",
            [("a", "Ece'nin görüşünün neden yanlış olduğunu İKİ örnekle açıklayınız.", "Her örnek 4 puan: cebir bugün de okullarda öğretilir; \"algoritma\" sözcüğü Harezmi'den gelir; rakamlar ve sıfır Avrupa'ya bu yolla ulaşmıştır; El-Kanun Avrupa'da yüzyıllarca okutulmuştur; usturlap gibi araçlar günümüz ölçüm araçlarına temel olmuştur.", 8, "c"),
             ("b", "Ece'ye, İslam medeniyetinin bilim dışındaki bir alanda da günümüze etkisi olduğunu göstermek için hangi örneği verirsiniz? Örneğinizin hangi alanla ilişkili olduğunu da yazınız.", "Katkı (2), doğru alan (2), günümüzdeki etkisi (2). Örnek: medreseler → eğitim → bugünkü okul düzenine örnek olması; kervansaraylar → mimari → günümüze ulaşan yapılar; hat → sanat → bugün de süren bir sanat.", 6, "b")],
            "orta", "K2", f"gorseller/{T}_07.svg", "konuşma", "İslam medeniyetinin bilime katkılarının etkileri günümüzde de sürmektedir.", "", cizim=cz("konuşma balonu", "Ece'nin görüşü", "kod (svg)")))

yaz_set(KAZ, T, BAS + "OYSS 3", OC, S, G, oyss=True)
