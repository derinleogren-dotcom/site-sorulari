from s6_3_3_ortak import *
G = {}; S = []; T = "O3"

G[f"{T}_01"] = v03(kutu=["", "", ""])
S.append(OQ("Görselde Karahanlılar döneminde yazılmış üç eser temsilî kapaklarla gösterilmiştir. Kırmızı kitap Kutadgu Bilig'i, mavi kitap Divanü Lügati't-Türk'ü, yeşil kitap Atabetü'l-Hakayık'ı temsil etmektedir.\n\nAşağıdaki soruları cevaplayınız.",
            [("a", "Kitapların altındaki boş kutulara eserlerin yazıldığı dili yazınız.", "Kutadgu Bilig: Türkçe (2). Divanü Lügati't-Türk: Arapça (Türkçe-Arapça sözlük; \"Arapça açıklamalı Türkçe sözlük\" de kabul edilir) (2). Atabetü'l-Hakayık: Türkçe (2).", 6, "a"),
             ("b", "Araplara Türkçe öğretmek amacıyla hazırlanan eserin rengini yazınız. Bu eserin hazırlanmasını dönemin koşullarıyla açıklayınız.", "Mavi (2). Türkler İslam dünyasında siyasi ve askerî bakımdan güçlenmiş, Araplarla ilişkiler artmıştır; Arapların Türkçeyi öğrenme ihtiyacı doğmuştur (6).", 8, "b")],
            "orta", "K15", f"gorseller/{T}_01.svg", "şema", "Eserler, yazıldıkları dönemin koşullarını yansıtır.", "", cizim=cz("kitap kapakları", "Eserler (V03)")))

G[f"{T}_02"] = vv("V06", isaret=N(6), bant={0: "Yazılı kaynak", 1: "Yazısız kaynak"})
S.append(OQ("Görselde Türk tarihine ait bazı kaynaklar numaralı kartlarda verilmiştir: 1 Kök Türk harfli yazıtlı taş, 2 Arap harfleriyle yazılmış kitap, 3 Arap harfli sikkeler, 4 kervansaray, 5 çini tabak, 6 kümbet.\n\nAşağıdaki soruları cevaplayınız.",
            [("a", "Kartların numaralarını görseldeki \"Yazılı kaynak\" ve \"Yazısız kaynak\" kutularına yerleştiriniz.", "Yazılı kaynak: 1, 2, 3. Yazısız kaynak: 4, 5, 6. Her doğru yerleştirilen kart 1 puan.", 6, "a"),
             ("b", "2-6 numaralı kartlardan birini seçiniz ve bu kaynağın Türklerin İslamiyet'ten sonraki hayatı hakkında hangi bilgiyi verdiğini açıklayınız.", "Seçilen kart ve uygun açıklama (8): sikke, hükümdarın sultan unvanını ve Arap alfabesinin kullanıldığını gösterir; kervansaray ticaretin ve yolculuğun geliştiğini gösterir; kümbet mezar geleneğinin değiştiğini gösterir; kitap Arap harfleriyle yazı yazıldığını gösterir; çini tabak süsleme sanatlarının geliştiğini gösterir.", 8, "a")],
            "orta", "K3", f"gorseller/{T}_02.svg", "kart", "Kaynaklar dönemine ve türüne göre sınıflandırılır.", "", cizim=cz("kartlar", "Kaynaklar (V06)")))

G[f"{T}_03"] = v08_bos("", fs=60)
S.append(OQ("Şemanın ortasında cami, çevresinde kitap, kervansaray ve hat sanatı yer almaktadır. Sağ alttaki kutu boş bırakılmıştır.\n\nAşağıdaki soruları cevaplayınız.",
            [("a", "Boş kutuya, İslamiyet'in kabulünden sonra Türk kültüründe yaygınlaşan bir örnek daha yazınız ve hangi alana ait olduğunu belirtiniz.", "Uygun örnek ve alan (6): medrese (eğitim), kümbet (mimari / mezar), imaret (yardımlaşma), tezhip (sanat), Hicri takvim (zaman), vakıf (dayanışma). Şemada olan bir örneği tekrarlayan cevap puan almaz.", 6, "ç"),
             ("b", "Şemadaki kervansaray için bir \"Neden → Yapı → Sonuç\" şeması çiziniz.", "Neden (3): ticaret yollarında güvenli konaklama ihtiyacı. Yapı: kervansaray. Sonuç (5): ticaret gelişti, şehirler büyüdü, kültürel etkileşim arttı. Şema biçiminde (kutular ve oklar) olmayan ama içeriği doğru cevap en çok 6 puan alır.", 8, "ç")],
            "orta", "K14", f"gorseller/{T}_03.svg", "şema", "Yapılar bir ihtiyaçtan doğar ve sonuçlar doğurur.", "", cizim=cz("şema", "Değişim alanları (V08)")))

G[f"{T}_04"] = vv("V10", isaret={0: "1", 1: "2"}, bant={0: "Otağ", 1: "Kümbet"})
S.append(OQ("Görselde eski Türklerin kullandığı otağ ile Türk-İslam mimarisinde görülen kümbet yan yana verilmiştir. Bu görselle ilgili iki öğrencinin yorumu şöyledir:\n\nSelin: \"Kümbetin sivri çatısı çadırın tepesini andırır. Bu biçim, Türklerin eski geleneklerini yeni dönemde de sürdürdüğünü gösterir.\"\nKaan: \"Kümbetler, Türklerin İslamiyet'ten sonra çadırda yaşamayı bıraktığını kanıtlar.\"\n\nAşağıdaki soruları cevaplayınız.",
            [("a", "Görsel hangi öğrencinin yorumunu destekler? Nedenini açıklayınız.", "Selin (2). Kümbetin sivri çatısı otağın tepesini andırır; bu, eski bir biçimin yeni bir yapıda sürdürüldüğünü gösterir (4).", 6, "a"),
             ("b", "Kaan'ın yorumunun neden görselle kanıtlanamayacağını açıklayınız. Türklerin İslamiyet'ten sonra da sürdürdüğü bir gelenek daha yazınız.", "Kümbet bir mezar yapısıdır, konut değildir; görsel yaşam biçimi hakkında kesin bilgi vermez, göçebe hayat bir süre daha sürmüştür (5). Sürdürülen gelenek (3): misafirperverlik, ata binicilik, büyüklere saygı, kurultaya benzer danışma geleneği.", 8, "ç")],
            "orta", "K13", f"gorseller/{T}_04.svg", "resim", "Bir görselden yalnızca gösterdiği kadar sonuç çıkarılabilir.", "", cizim=cz("karşılaştırma", "Otağ ve kümbet (V10)")))

G[f"{T}_05"] = tablo_svg(["Eser", "Yazarı", "Amacı"], [["Kutadgu Bilig", "Yusuf Has Hacib", "Devlet yönetimi"], ["Siyasetname", "Nizamülmülk", "Devlet yönetimi"], ["Divan-ı Hikmet", "Edip Ahmet Yükneki", "Dinî öğütleri şiirle anlatmak"], ["Atabetü'l-Hakayık", "Edip Ahmet Yükneki", "Hukuk kuralları"]], genis=[280, 280, 400], ust="Deniz'in tablosu")
S.append(OQ("Deniz, İslamiyet'in kabulünden sonra yazılan bazı eserlerle ilgili bir tablo hazırlamıştır. Tabloda iki hata vardır.\n\nAşağıdaki soruları cevaplayınız.",
            [("a", "Tablodaki iki hatayı bulunuz ve her birinin doğrusunu yazınız.", "Divan-ı Hikmet'in yazarı Edip Ahmet Yükneki değil Ahmet Yesevi'dir (4). Atabetü'l-Hakayık'ın amacı hukuk kuralları yazmak değil ahlak öğütleri vermektir (4). Hatayı bulup doğrusunu yazmayan cevap her hata için 2 puan alır.", 8, "a"),
             ("b", "Tablodaki eserlerden birinin Türkçenin gelişmesine katkısını açıklayınız.", "Uygun açıklama (6): Kutadgu Bilig, Divan-ı Hikmet ve Atabetü'l-Hakayık Türkçe yazılarak Türkçenin yazı ve edebiyat dili olarak gelişmesini sağlamıştır; Siyasetname Farsça yazıldığı için bu madde için örnek olarak kabul edilmez.", 6, "c")],
            "orta", "K1", f"gorseller/{T}_05.svg", "tablo", "Tablodaki bilgiler doğru kaynaklarla kontrol edilir.", "", cizim=cz("tablo", "Deniz'in tablosu", "kod (svg)")))

S.append(OQ("Türk-İslam devletlerinde medreseler önemli eğitim kurumlarıdır.\n\nAşağıdaki soruları cevaplayınız.",
            [("a", "Medreselerin İKİ işlevini yazınız.", "Her işlev 3 puan: öğrenci yetiştirmek, devlete kadı, öğretmen ve görevli yetiştirmek, bilim ve din bilgisini öğretmek, bilginlerin eser yazmasını sağlamak.", 6, "ç"),
             ("b", "Yazdığınız işlevlerden birini günümüzde bu işlevi üstlenen bir kurumla karşılaştırınız. Bir benzerlik ve bir farklılık belirtiniz.", "Uygun kurum (2): okul, üniversite. Benzerlik (3): ikisi de öğrenci yetiştirir / meslek kazandırır. Farklılık (3): örneğin günümüzde eğitim zorunlu ve devlet tarafından düzenlenir; medreselerin giderleri çoğunlukla vakıflarca karşılanırdı.", 8, "c")],
            "orta", "K7", None, "metin", "Geçmişteki kurumlar günümüz kurumlarıyla karşılaştırılabilir.", ""))

G[f"{T}_07"] = kartlar([("Model", "Ben bir darüşşifayım. Şehirlerde hastaları tedavi etmek için yapıldım. Hastalar bende ücretsiz tedavi edildi, tıp bilgisi gelişti.", {})], sutun=1, baslik="Yapı konuşuyor")
S.append(OQ("Kartta bir darüşşifa (hastane) kendini tanıtmaktadır. Bu bir model örnektir.\n\nAşağıdaki soruyu cevaplayınız.",
            [("a", "Siz de cami, medrese ya da kümbetten birini seçiniz. Modele uygun olarak, seçtiğiniz yapının ağzından ÜÇ cümle yazınız: Yapının ne olduğu, nerede ya da neden yapıldığı ve Türk toplumuna etkisi.", "Her cümle 5 puan (ne olduğu, neden/nerede yapıldığı, toplumsal etkisi) + tarihsel doğruluk ve dönemle tutarlılık 1 puan. Örnek: \"Ben bir medreseyim. Şehirlerde, vakıfların desteğiyle kuruldum. Bende yetişen bilginler ve kadılar devlete ve topluma hizmet etti.\" Darüşşifayı ya da listede olmayan bir yapıyı seçen cevap puan almaz.", 16, "ç")],
            "zor", "K18", f"gorseller/{T}_07.svg", "kart", "Bir yapının işlevi ve etkisi birlikte anlatılır.", "", cizim=cz("bilgi kartı", "Yapı konuşuyor", "kod (svg)")))

yaz_set(KAZ, T, BAS + "OYSS 3", OC, S, G, oyss=True)
