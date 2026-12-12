from s7_3_1_ortak import *
G = {}; S = []; T = "O2"

G[f"{T}_01"] = v03("")
S.append(OQ("Haritada Osmanlı Devleti'nin uyguladığı bir politika gösterilmiştir. Oklar yapılan göçleri, ok uçlarındaki evler yeni kurulan köyleri göstermektedir. 1 numaralı nokta Edirne'yi, 2 numaralı nokta Bursa'yı göstermektedir.\n\nAşağıdaki soruları cevaplayınız.",
            [("a", "Okların hangi bölgeden hangi bölgeye uzandığını yazınız.", "Anadolu'dan (Asya) Rumeli'ye / Balkanlara (Avrupa) (4). Yalnızca bir bölge doğru yazılırsa 2 puan.", 4, "c"),
             ("b", "Haritada gösterilen politikanın adını ve bu politikanın İKİ amacını yazınız.", "İskân politikası (2). Her uygun amaç 3 puan: fethedilen yerlerde Türk nüfusunu artırmak; fethedilen toprakları kalıcı hâle getirmek; boş toprakları tarıma açmak; Anadolu'daki göçebe Türkmenleri yerleşik hayata geçirmek; sınır bölgelerinin güvenliğini sağlamak.", 8, "d")],
            "orta", "K15", f"gorseller/{T}_01.svg", "harita", "İskân politikası fethedilen yerlerin kalıcı olmasını sağlamıştır.", "", cizim=cz("harita", "İskân (V03)")))

G[f"{T}_02"] = v07()
S.append(OQ("Görselde Osmanlı döneminden günümüze ulaşmış bir kervansarayın önünde geleneksel ürünler satan esnaf gösterilmiştir. K halı, M çini satmaktadır; L ve N müşterilerdir. Osmanlı döneminde bu tür esnaf, mesleğine göre bir loncaya bağlıydı. Bir öğrenci şöyle demiştir:\n\nEce: \"Lonca kuralları sayesinde halk kaliteli ve uygun fiyatlı mallara ulaşabiliyordu.\"\n\nAşağıdaki soruları cevaplayınız.",
            [("a", "Bir loncanın K ve M gibi esnaftan beklediği İKİ kuralı yazınız.", "Her uygun kural 3 puan: kaliteli mal üretmek; belirlenen fiyatlara uymak; müşteriyi aldatmamak; çırak ve kalfa yetiştirmek; ölçü ve tartıda dürüst olmak.", 6, "c"),
             ("b", "Ece'nin yorumunu destekleyen bir gerekçe yazınız.", "Uygun gerekçe (6): Loncalar malların kalitesini ve fiyatlarını denetlemiş, kurallara uymayan esnafı cezalandırmıştır; bu yüzden halk kalitesiz ya da pahalı mal almaktan korunmuştur. Denetimden söz edilmeden yalnızca 'esnaf dürüsttü' yazılırsa 3 puan.", 6, "d")],
            "orta", "K13", f"gorseller/{T}_02.svg", "resim", "Loncalar üretimde kalite ve düzen sağlamıştır.", "", cizim=cz("sahne", "Çarşı (V07)")))

G[f"{T}_03"] = sutun_grafik("Bir kervansaraya bir ayda gelen malların türleri (temsilî)", ["İpek", "Baharat", "Halı", "Çini"], [30, 25, 15, 10], eksen="Yük sayısı", ymax=35, adim=5, deger_yaz=True)
S.append(OQ("Grafikte Osmanlı döneminde bir kervansaraya bir ayda gelen kervanların taşıdığı malların yük sayısı temsilî olarak gösterilmiştir.\n\nAşağıdaki soruları cevaplayınız.",
            [("a", "Kervansaraya gelen toplam yük sayısını bulunuz.", "30 + 25 + 15 + 10 = 80 (4).", 4, "c"),
             ("b", "Yük sayısı 20'den az olan malları yazınız.", "Halı ve çini (her biri 2 puan; yanlış mal eklenirse 1 puan düşülür).", 4, "c"),
             ("c", "İpek ve baharat yüklerinin toplamının bütün yüklerin yarısından fazla olup olmadığını gösteriniz ve bu durumun hangi ticaret yollarıyla ilişkili olduğunu yazınız.", "30 + 25 = 55; 80'in yarısı 40; 55 > 40, yarısından fazladır (2). İpek İpek yoluyla, baharat Baharat yoluyla taşınır (2).", 4, "d")],
            "orta", "K10", f"gorseller/{T}_03.svg", "grafik", "Ticaret yolları Osmanlı ekonomisini canlandırmıştır.", "", cizim=cz("sütun grafik", "Kervansaray malları", "kod (svg)")))

G[f"{T}_04"] = tablo_svg(["Kod", "Politika"], [["İ", "İskân"], ["S", "İstimalet"], ["T", "Tımar"], ["D", "Deniz (donanma) politikası"], ["K", "Ticaret politikası"]], genis=[120, 460], ust="Kodlama kuralı")
S.append(OQ("Tabloda Osmanlı Devleti'nin bazı politikaları için kodlar verilmiştir.\n\nÖrnekler: 1) Preveze'de Haçlı donanmasının yenilmesi 2) Bir sipahiye bir köyün vergi gelirinin verilmesi 3) Anadolu'dan bazı ailelerin Rumeli'deki bir köye yerleştirilmesi 4) Bursa'da bedesten ve hanlar yapılması 5) Fethedilen bir şehirde halkın ibadethanelerine dokunulmaması 6) Gelibolu'da tersane kurulması\n\nAşağıdaki soruyu cevaplayınız.",
            [("a", "Her örneğin numarasının yanına kurala uygun kodu yazınız.", "1 D, 2 T, 3 İ, 4 K, 5 S, 6 D (her doğru kod 2 puan).", 12, "c")],
            "kolay", "K9", f"gorseller/{T}_04.svg", "tablo", "Politikalar uygulamalarına göre tanınır.", "", cizim=cz("tablo", "Kodlama kuralı", "kod (svg)")))

G[f"{T}_05"] = v10()
S.append(OQ("Görseldeki kavram haritasında ortadaki kale Osmanlı Devleti'nin cihan devleti hâline gelmesini sağlayan politikaları temsil etmektedir. Köy evi iskânı, tarla tımarı, gemi donanmayı, kervansaray ticareti göstermektedir. Bir daire boş bırakılmıştır.\n\nAşağıdaki soruları cevaplayınız.",
            [("a", "Boş daireye yazılabilecek bir politikayı yazınız.", "İstimalet (hoşgörü, gönül alma) politikası (2). Lonca düzeni, fetih ya da ordu politikası, devşirme gibi haritada olmayan uygun bir politika da kabul edilir.", 2, "c"),
             ("b", "Ortasında \"Tımar\" yazan, çevresinde devlet, köylü ve sipahi olan bir kavram haritası çiziniz. Her öğenin yanına tımar sistemindeki görevini yazınız.", "Kavram haritası çizilmiş (1). Devlet: toprağın sahibidir, vergi gelirini sipahiye verir (3). Köylü: toprağı işler, vergisini sipahiye öder (3). Sipahi: vergiyle geçinir, atlı asker yetiştirir, savaşa katılır, bölgenin güvenliğini sağlar (3). Harita çizilmeden yalnızca görevler yazılırsa en çok 9 puan.", 10, "d")],
            "orta", "K14", f"gorseller/{T}_05.svg", "şema", "Tımar sistemi devlet, köylü ve sipahiyi birbirine bağlar.", "", cizim=cz("kavram haritası", "Politikalar (V10)")))

G[f"{T}_06"] = tablo_svg(["İfade", "Bilgi mi, görüş mü?"], [["", ""], ["", ""], ["", ""], ["", ""]], genis=[620, 260], ust="Bilgi ve görüş tablosu")
S.append(OQ("Aşağıdaki metni okuyunuz.\n\n\"Mohaç Meydan Muharebesi 1526 yılında yapıldı. Bence bu savaş Osmanlı tarihinin en önemli savaşıdır. Osmanlı ordusu savaşı kısa sürede kazandı. Bu zafer herkesi çok mutlu etmiş olmalı.\"\n\nAşağıdaki soruyu cevaplayınız.",
            [("a", "Metindeki dört cümleyi tabloya yazınız ve her birinin kaynaklarla doğrulanabilen bir bilgi mi yoksa kişisel görüş mü olduğunu belirtiniz.", "1. cümle bilgi; 2. cümle görüş; 3. cümle bilgi; 4. cümle görüş (tahmin). Her satır 3 puan: cümle 1, doğru belirleme 2.", 12, "ç")],
            "kolay", "K3", f"gorseller/{T}_06.svg", "tablo", "Bilgi kanıtla doğrulanabilir; görüş kişiden kişiye değişir.", "", cizim=cz("tablo", "Bilgi ve görüş", "kod (svg)")))

G[f"{T}_07"] = kartlar([("MÜZE ESER KARTI", "Eser: Osmanlı sikkesi · Dönem: 16. yüzyıl · Malzeme: gümüş · Bulunduğu yer: Bursa · Açıklama: Çarşılarda alışverişte ve ticarette kullanılmıştır.", {})], sutun=1, numara=False, baslik="Müze vitrini")
S.append(OQ("Görselde bir müzede sergilenen bir esere ait bilgi kartı verilmiştir.\n\nAşağıdaki soruları cevaplayınız.",
            [("a", "Karttaki eser birincil kaynak mıdır, ikincil kaynak mıdır? Gerekçesiyle yazınız.", "Birincil kaynak (1). Gerekçe (3): sikke incelenen döneme (16. yüzyıl) aittir ve o dönemde kullanılmıştır.", 4, "ç"),
             ("b", "Karttan Osmanlı ekonomisiyle ilgili İKİ bilgi toplayınız.", "Her uygun bilgi 2 puan: 16. yüzyılda gümüş sikke kullanılmıştır; sikkeler çarşılarda alışverişte ve ticarette kullanılmıştır; sikke Bursa'da bulunmuştur (Bursa ticaret şehridir).", 4, "c"),
             ("c", "Bu esere dayanarak bir araştırma sorusu yazınız.", "Esere dayanan uygun soru (4). Örnek: \"Osmanlı Devleti'nde sikkeler nerede ve nasıl basılırdı?\" \"16. yüzyılda Bursa'da ticaret nasıl yapılırdı?\" Eserle ilgisiz soru puan almaz.", 4, "b")],
            "kolay", "K8", f"gorseller/{T}_07.svg", "belge", "Tarihî eserler birincil kaynaktır.", "", cizim=cz("belge", "Müze eser kartı", "kod (svg)")))

S.append(OQ("Kural: \"Fethettiği yerlerde halkın gönlünü kazanan devletler, bu toprakları daha uzun süre elinde tutabilir.\"\n\nAşağıdaki soruyu cevaplayınız.",
            [("a", "Bu kuralı Osmanlı tarihinden örneklerle açıklayan İKİ cümle yazınız.", "Her cümle 8 puan: Osmanlı'nın uyguladığı uygun gönül alma örneği (istimalet: ibadet özgürlüğü, vergilerin hafifletilmesi, yerel geleneklere saygı) (4), bunun toprakların korunmasına etkisi (isyanların azalması, halkın devlete bağlanması) (3), anlamlı cümle (1). Örnek: \"Osmanlı, İstanbul'un fethinden sonra farklı inançtaki topluluklara ibadet hakkı tanıdığı için bu topluluklar devlete bağlı kaldı.\" Kuralla ilgisiz örnek en çok 2 puan alır.", 16, "d")],
            "zor", "K17", None, "metin", "İstimalet politikası fethedilen yerlerin korunmasını kolaylaştırmıştır.", ""))

yaz_set(KAZ, T, BAS + "OYSS 2", OC, S, G, oyss=True)
