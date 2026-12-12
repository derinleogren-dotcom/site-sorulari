from s6_1_1_ortak import *
G = {}; S = []; T = "O2"

G[f"{T}_01"] = vv("V04", bant={0: "Geçmiş", 1: "Bugün", 2: "Gelecek"})
S.append(OQ("Tabloda Zeynep'in geçmişte, bugün ve gelecekte dâhil olduğu ya da olmayı planladığı gruplar ✓ ile gösterilmiştir. Satırlardaki simgeler yukarıdan aşağıya aile, okul, futbol takımı ve hastaneyi göstermektedir.\n\nKural: Üç sütunda da işaretli grup \"S\" (sürüyor), geçmişte ya da bugün olup gelecekte olmayan grup \"B\" (bitiyor), yalnızca gelecekte işaretli grup \"Y\" (yeni) harfiyle kodlanır.\n\nAşağıdaki soruları cevaplayınız.",
            [("a", "Kurala göre dört grubu kodlayınız.", "Aile S, okul B, futbol takımı B, hastane Y. Her doğru kod 2 puan.", 8, "c"),
             ("b", "Zeynep'in hastane grubunda üstlenebileceği bir rolü ve bu role hazırlanmak için bugün yapabileceği bir şeyi yazınız.", "Doktor, hemşire, sağlık çalışanı vb. (2); fen derslerine çalışmak, bilim ya da sağlık kulübüne katılmak, ilk yardım öğrenmek vb. (2).", 4, "ç")],
            "orta", "K9", f"gorseller/{T}_01.svg", "tablo", "Bazı gruplar sürer, bazıları biter, bazılarına yeni katılınır.", "", cizim=cz("tablo", "Zeynep geçmiş-bugün-gelecek (V04)")))

G[f"{T}_02"] = vv("V08", isaret=N4)
S.append(OQ("Görseldeki numaralı fotoğraflar bir ailenin yıllar içindeki hâlini sırasıyla göstermektedir.\n\nAşağıdaki soruları cevaplayınız.",
            [("a", "1'den 2'ye ve 2'den 3'e geçerken aileye kimin katıldığını ve bu katılımla kimin hangi yeni rolü kazandığını yazınız.", "1→2: bir çocuk katılır; eşler anne ve baba olur. 2→3: ikinci çocuk katılır; ilk çocuk abla/ağabey olur. Her geçiş 3 puan (katılan 1, yeni rol 2).", 6, "c"),
             ("b", "3'ten 4'e geçerken ailenin yapısı nasıl değişmiştir?", "Dedenin katılmasıyla çekirdek aile geniş aileye dönüşmüştür. 3 puan.", 3, "c"),
             ("c", "4 numaralı fotoğraftaki babanın bu ailedeki rollerini yazınız.", "Eş, baba ve (dedenin oğluysa) oğul/evlat; dede annenin babasıysa damat da kabul. Her doğru rol 1 puan.", 3, "b")],
            "orta", "K10", f"gorseller/{T}_02.svg", "resim", "Aileye yeni üyelerin katılması diğer üyelere yeni roller kazandırır.", "", cizim=cz("4 fotoğraf", "Ailenin değişimi (V08)")))

G[f"{T}_03"] = kartlar([("Gençlik Merkezi Duyurusu", "Bilgisayar kursumuza 12–16 yaş arası kursiyer alınacaktır. Kursu başarıyla bitiren ve 16 yaşını dolduran gençler, sonraki dönemlerde gönüllü eğitmen olarak görev alabilir. Gönüllü eğitmenlerden biri her yıl merkez gençlik meclisine temsilci seçilir.", {})], sutun=1, numara=False)
S.append(OQ("Görselde bir belediye gençlik merkezinin duyurusu verilmiştir.\n\nAşağıdaki soruları cevaplayınız.",
            [("a", "Duyuruya göre 12 yaşındaki bir öğrencinin bu merkezde yıllar içinde sırayla üstlenebileceği ÜÇ rolü yazınız.", "Kursiyer → gönüllü eğitmen → gençlik meclisi temsilcisi. Her doğru rol 2 puan (sıra yanlışsa toplamdan 2 puan düşülür).", 6, "ç"),
             ("b", "Bu roller arasındaki değişimin nasıl gerçekleştiğini duyurudaki şartları kullanarak açıklayınız.", "Kursu bitirip 16 yaşını doldurunca eğitmen olunabilir (3); gönüllü eğitmenler arasından seçimle temsilci olunur (3).", 6, "d")],
            "orta", "K8", f"gorseller/{T}_03.svg", "belge", "Aynı grupta deneyim, yaş ve seçimle roller değişir.", "", cizim=cz("duyuru", "Gençlik merkezi duyurusu", "kod (svg)")))

G[f"{T}_04"] = sutun_grafik("6/C sınıfında gelecekte çalışılmak istenen alanlar", ["Sağlık", "Eğitim", "Teknoloji", "Sanat"], [8, 5, 9, 4], eksen="Öğrenci sayısı", ymax=10, adim=2, deger_yaz=True)
S.append(OQ("Grafikte 6/C sınıfındaki öğrencilerin gelecekte hangi alanda çalışmak istedikleri gösterilmiştir. Her öğrenci yalnızca bir alan seçmiştir.\n\nAşağıdaki soruları cevaplayınız.",
            [("a", "En çok seçilen alanı yazınız ve bu alandaki İKİ meslek grubunu örnek veriniz.", "Teknoloji, 9 öğrenci (2). Yazılımcı, bilgisayar mühendisi, teknisyen, robotik uzmanı vb. (2 + 2).", 6, "b"),
             ("b", "Siz bu alanlardan hangisini seçerdiniz? Seçtiğiniz alanda gelecekte üstlenebileceğiniz İKİ rolü yazınız.", "Seçim puanlanmaz. Alana uygun iki rol, örneğin sağlıkta doktor ve gönüllü ilk yardımcı (3 + 3).", 6, "ç")],
            "kolay", "K7", f"gorseller/{T}_04.svg", "grafik", "Kişi gelecekte dâhil olacağı meslek gruplarını ilgi alanlarına göre seçer.", "", cizim=cz("sütun grafiği", "8-5-9-4", "kod (svg)")))

G[f"{T}_05"] = balonlar([("Selin", "Dedem geçen yıl emekli oldu. Artık hiçbir grubun üyesi değil, yalnızca evde oturuyor.", dict(kiz=True, giysi=PAL[2], sac=2))])
S.append(OQ("Görselde Selin'in dedesi hakkındaki konuşması verilmiştir.\n\nAşağıdaki soruları cevaplayınız.",
            [("a", "Selin'in görüşü doğru mudur? Gerekçesiyle açıklayınız.", "Doğru değildir (2). Emeklilikle yalnızca iş yerindeki grup ve çalışan rolü sona erer; dede aile (baba, dede, eş), mahalle gibi gruplarda rollerini sürdürür (4).", 6, "d"),
             ("b", "Selin'in dedesinin emeklilikten sonra katılabileceği İKİ grubu ve bu gruplardaki rolünü yazınız.", "Emekliler derneği – üye; gönüllü kuruluş – gönüllü; mahalle satranç grubu – oyuncu; cami/köy derneği vb. – üye; torunlarıyla geniş aile – dede. Her grup-rol çifti 3 puan.", 6, "a")],
            "kolay", "K2", f"gorseller/{T}_05.svg", "resim", "Emeklilik bir rolün sona ermesidir; kişi yeni gruplara katılabilir.", "", cizim=cz("konuşma balonu", "Selin", "kod (svg)")))

S.append(OQ("Arda'nın ailesi, babasının işi nedeniyle Kars'tan İzmir'e taşınmıştır. Arda Kars'ta okulun kayak takımında ve mahallesindeki futbol grubundaydı. İzmir'de yeni bir okula kaydoldu ve okulun yelken kulübüne katıldı.\n\nBir öğrenci şu yorumu yapmıştır: \"Göç, kişinin dâhil olduğu grupları değiştirir.\"\n\nAşağıdaki soruları cevaplayınız.",
            [("a", "Bu yorumu destekleyen İKİ kanıtı metinden yazınız.", "Kayak takımından ve mahalledeki futbol grubundan ayrılmıştır (3); yeni okula ve yelken kulübüne katılmıştır (3).", 6, "c"),
             ("b", "Arda'nın göçten sonra değişmeyen bir grubunu ve İzmir'de katılabileceği başka bir grubu rolüyle birlikte yazınız.", "Değişmeyen: aile (evlat) (3); okul değiştiği için \"okul\" kabul edilmez. Yeni: yeni mahalle (komşu), yeni arkadaş grubu, izci grubu vb. (3).", 6, "a")],
            "orta", "K13", None, "metin", "Göç, kişinin gruplarını ve rollerini değiştiren etkenlerdendir.", ""))

G[f"{T}_07"] = kavram("Kerem (bugün)", [("Aile", "evlat, ağabey"), ("Okul", "6. sınıf öğrencisi"), ("Basketbol takımı", "oyuncu"), ("Mahalle", "komşu")])
S.append(OQ("Şemada Kerem'in bugün dâhil olduğu gruplar ve bu gruplardaki rolleri verilmiştir.\n\nAşağıdaki soruları cevaplayınız.",
            [("a", "On yıl sonra rolü değişmiş olabilecek İKİ dalı şema üzerinde işaretleyiniz ve her biri için olası değişikliği yazınız.", "Okul (lise/üniversite öğrencisi ya da mezun) ve basketbol takımı (kaptan, antrenör ya da takımdan ayrılma); taşınma varsayımıyla mahalle, yeni bir aile rolü (eş, amca/dayı) yazılırsa aile de kabul. İki dal × 4 puan (işaret 1, değişiklik 3); en fazla 8 puan.", 8, "a"),
             ("b", "On yıl sonra da değişmeden sürecek bir rolü ve nedenini yazınız.", "Evlat (3): doğuştan kazanılır ve hayat boyu sürer (3). Ağabey de kabul: kardeşi olduğu sürece bu rol sürer.", 6, "d")],
            "orta", "K15", f"gorseller/{T}_07.svg", "şema", "Bazı roller zamanla değişir, aile rolleri sürer.", "", cizim=cz("kavram haritası", "Kerem'in rolleri", "kod (svg)")))

S.append(OQ("Aşağıdaki iki değişiklikten hangisinin bir öğrencinin gruplarını ve rollerini daha çok değiştireceğini düşünüyorsunuz?\n\n1. Ailesine yeni bir kardeşin katılması\n2. Aynı şehirde ortaokuldan liseye geçmek\n\nAşağıdaki soruyu cevaplayınız.",
            [("a", "Seçimim: ________\nGerekçelerim (İKİ): ________\nSeçtiğim değişiklikte sona erebilecek bir rol ve kazanılabilecek bir rol: ________", "Seçim puanlanmaz. Gerekçeler: kardeş doğunca aile içinde yeni rol (abla/ağabey) ve sorumluluklar gelir ama diğer gruplar sürer; liseye geçişte okul, sınıf, kulüpler ve arkadaş grubu değişebilir vb. (4 + 4). Sona eren rol (3) ve kazanılan rol (3) seçimle uyumlu olmalı.", 14, "d")],
            "zor", "K4", None, "metin", "Farklı değişiklikler grupları farklı ölçüde etkiler.", ""))

yaz_set(KAZ, T, BAS + "OYSS 2", OC, S, G, oyss=True)
