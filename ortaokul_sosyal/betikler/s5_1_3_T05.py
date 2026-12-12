from s5_1_3_ortak import *
G = {}; S = []; T = "T05"

# 1 · K · C · Tip4c (görsel yorum)
G[f"{T}_01"] = vg("SB.5.1.3_V02", bant={0: "Çiftçi", 1: "Dede", 2: "Baba", 3: "Emre", 4: "Elif"})
S.append(Q("Görselde, köyde hasat zamanı Çiftçi Hasan Bey'in tarlasında yapılan imeceye katılan bir aile verilmiştir.\n\nEmre ve Elif'in de bu imeceye katılması aşağıdakilerden hangisini gösterir?",
           ["Tarım işlerinin yalnızca makinelerle yapıldığını", "Köyde yalnızca yetişkinlerin çalıştığını",
            "Çocukların da dayanışma faaliyetlerine katkı sağlayabileceğini", "Hasadın tek bir kişi tarafından yapılabileceğini"], "C", "kolay", "Tip4c", "görselli + yorum", "resim", f"gorseller/{T}_01.svg", "c",
           "Dayanışma faaliyetlerine her yaştan insan gücü ölçüsünde katılabilir.", "Dede, baba ve çocuklar birlikte çalışmaktadır; çocuklar da katkı sağlamaktadır. Cevap C.",
           {"A": "Görselde insanlar da çalışmaktadır.", "B": "Çocuklar da çalışmaktadır.", "D": "İmece birlikte çalışmaktır."}, cizim=cz("resim", "Tarlada imece (V02)")))

# 2 · O · A · Tip3g (bilgi öncüllü)
S.append(Q("Osmanlı Devleti döneminde kurulan vakıflar; çeşmeler, aşevleri, kervansaraylar ve hastaneler yaptırmıştır. Bazı vakıflar yaralı leyleklerin tedavisi ve kış aylarında kuşların beslenmesi için de çalışmıştır.\n\nBu bilgilere göre,\nI. Vakıflar toplumun ihtiyaçlarını karşılamaya yönelik çalışmıştır.\nII. Vakıfların hizmetleri yalnızca insanlara yönelik olmuştur.\nIII. Vakıflar yalnızca para dağıtmak amacıyla kurulmuştur.\n\nyargılarından hangilerine ulaşılabilir?",
           ["Yalnız I", "I ve II", "I ve III", "II ve III"], "A", "orta", "Tip3g", "öncüllü + bilgi metni", "metin", None, "a",
           "Vakıflar, geçmişte toplumun ve canlıların ihtiyaçlarını karşılayan kurumsal yardımlaşma örnekleridir.", "Çeşme, aşevi, hastane ihtiyaçlara yöneliktir (I). Leylek ve kuşlara da hizmet verilmiştir (II yanlış). Yapılan hizmetler para dağıtmakla sınırlı değildir (III yanlış). Cevap A.",
           {"B": "Hayvanlara da hizmet verilmiştir.", "C": "Vakıflar çeşme, hastane gibi hizmetler de vermiştir.", "D": "II ve III metinle çelişir."}))

# 3 · O · D · Tip4b (görselli sınıflama)
G[f"{T}_03"] = vg("SB.5.1.3_V07", bant={0: "1", 1: "2", 2: "3", 3: "4"}, bant_kalin=True)
S.append(Q("Görseldeki şemada, bağış kutusu çevresinde numaralandırılmış dört yardım biçimi verilmiştir: 1 gıda kolisi, 2 kitap bağışı, 3 ortak iftar sofrası, 4 deprem çantası.\n\nBu yardım biçimlerinden hangileri doğrudan insanların yiyecek ihtiyacını karşılamaya yöneliktir?",
           ["1 ve 2", "1 ve 3", "2 ve 4", "3 ve 4"], "B", "orta", "Tip4b", "görselli + sınıflama", "şema", f"gorseller/{T}_03.svg", "a",
           "Dayanışma biçimleri yiyecek, eğitim ve afet hazırlığı gibi farklı ihtiyaçlara yöneliktir.", "Gıda kolisi (1) ve iftar sofrası (3) yiyecek ihtiyacına yöneliktir. Kitap (2) eğitime, deprem çantası (4) afet hazırlığına yöneliktir. Cevap B.",
           {"A": "Kitap yiyecek ihtiyacı değildir.", "C": "Kitap ve deprem çantası yiyecek ihtiyacına yönelik değildir.", "D": "Deprem çantası afet hazırlığıdır."}, cizim=cz("kavram şeması", "Dört yardım biçimi (V07)")))

# 4 · Z · B · Tip5c (daire grafiği yargı)
G[f"{T}_04"] = daire_grafik("Kampanyada toplanan 120 bağış paketinin türleri", ["Gıda: 48 paket", "Giysi: 36 paket", "Kırtasiye: 24 paket", "Oyuncak: 12 paket"], [48, 36, 24, 12])
S.append(Q("Bir okulda ihtiyaç sahibi ailelere yönelik düzenlenen kampanyada toplanan bağış paketlerinin türleri grafikte verilmiştir.\n\nGrafiğe göre,\nI. Gıda paketleri, toplam paketlerin yarısından azdır.\nII. Giysi paketlerinin sayısı, oyuncak paketlerinin sayısının üç katıdır.\nIII. Kırtasiye paketleri, giysi paketlerinden fazladır.\n\nyargılarından hangilerine ulaşılabilir?",
           ["Yalnız I", "I ve II", "I ve III", "II ve III"], "B", "zor", "Tip5c", "öncüllü + grafikli", "grafik", f"gorseller/{T}_04.svg", "e",
           "Kampanya sonuçlarının incelenmesi, ihtiyaca uygun yardımın planlanmasını kolaylaştırır.", "48 < 60 (I). 36 = 3 × 12 (II). 24 < 36 olduğu için III yanlıştır. Cevap B.",
           {"A": "II de grafikten çıkar.", "C": "III yanlıştır.", "D": "III yanlıştır."}, cizim=cz("daire grafiği", "48, 36, 24, 12", "kod (svg)")))

# 5 · K · D · Tip3a (olumsuz)
S.append(Q("Aşağıdakilerden hangisi toplumumuzda yardımlaşma ve dayanışmaya dayanan geleneklerden biri <u>değildir</u>?",
           ["İmece", "Askıda ekmek", "Sadaka taşı", "Ebru sanatı"], "D", "kolay", "Tip3a", "olumsuz", "metin", None, "a",
           "İmece, askıda ekmek ve sadaka taşı yardımlaşmaya dayanan geleneklerdir.", "Ebru, su üzerine boyayla desen yapılan bir el sanatıdır; yardımlaşma geleneği değildir. Cevap D.",
           {"A": "İmece birlikte çalışmaya dayanır.", "B": "Askıda ekmek ihtiyaç sahibine ekmek bırakmaktır.", "C": "Sadaka taşı gizli yardım geleneğidir."}, kok_tipi="olumsuz", baglam=False))

# 6 · O · C · Tip3b (belge, afiş)
G[f"{T}_06"] = kartlar([("Neler?", "Mama, battaniye, su kabı", None), ("Nereye?", "Okul girişindeki bağış kutusu", None), ("Ne zaman?", "1-10 Ocak", None), ("Kimler?", "Bütün öğrenciler ve veliler", None)], 2, numara=False, baslik="Sokak Hayvanlarına Kış Desteği")
S.append(Q("Görselde, bir okulun öğrenci meclisinin hazırladığı kampanya afişi verilmiştir.\n\nAşağıdaki sorulardan hangisinin cevabı bu afişte <u>yoktur</u>?",
           ["Kampanyada neler toplanacaktır?", "Bağışlar nereye bırakılacaktır?", "Toplanan bağışlar hangi barınağa ulaştırılacaktır?", "Kampanyaya kimler katılabilir?"],
           "C", "orta", "Tip3b", "görselli + belge", "belge", f"gorseller/{T}_06.svg", "a",
           "Bir kampanya afişi; ne, nerede, ne zaman ve kimlerin katılacağı gibi temel bilgileri verir.", "Afişte neler, nereye, ne zaman ve kimler yazılıdır; bağışların ulaştırılacağı barınak yazılı değildir. Cevap C.",
           {"A": "Mama, battaniye, su kabı yazılıdır.", "B": "Okul girişindeki bağış kutusu yazılıdır.", "D": "Bütün öğrenciler ve veliler yazılıdır."}, kok_tipi="olumsuz", cizim=cz("afiş", "Sokak hayvanları kampanyası", "kod (svg)")))

# 7 · Z · B · Tip3k (uzun şıklı karar)
S.append(Q("5/D sınıfı, sokak hayvanları için kulübe yapma kampanyası düzenlemektedir. Görev dağılımı yapılırken Arda, ailesinin maddi durumunun iyi olmadığını ve kampanyaya para veremeyeceğini sınıf başkanına söylemiştir.\n\nSınıf başkanının bu durumda vereceği en uygun karar ve gerekçesi aşağıdakilerden hangisidir?",
           ["Arda'yı kampanya listesinden çıkarmak; çünkü yardımlaşma çalışmalarına yalnızca maddi durumu iyi olanlar katılabilir.",
            "Arda'nın afiş hazırlayarak ya da kulübe boyayarak katkı vermesini sağlamak; çünkü dayanışmaya herkes emeğiyle de katılabilir.",
            "Arda'dan diğer öğrencilerle aynı miktarda para istemek; çünkü bir kampanyada herkesin katkısının tamamen aynı olması gerekir.",
            "Arda'nın durumunu bütün sınıfa duyurmak; çünkü herkesin bu durumu öğrenmesi kampanyanın daha kolay yürümesini sağlar."],
           "B", "zor", "Tip3k", "uzun şıklı + bağlam", "metin", None, "c",
           "Dayanışmada herkes gücü ölçüsünde katkı sağlar; kişilerin onuru korunur.", "Arda emeğiyle katılabilir; durumu duyurulmamalı ve kimse dışlanmamalıdır. Cevap B.",
           {"A": "Kimse maddi durumu yüzünden dışlanmamalıdır.", "C": "Katkılar herkesin gücüne göredir.", "D": "Kişinin özel durumu duyurulursa onuru incinir."}))

# 8 · K · B · Tip4a (görselli öncüllü)
G[f"{T}_08"] = vg("SB.5.1.3_V15", bant={0: "Nine", 1: "Ece", 2: "Dede", 3: "Ali"})
S.append(Q("Görselde, Ece ile Ali'nin bir huzurevine yaptığı ziyaret verilmiştir.\n\nGörsele göre,\nI. Ziyarete bir meyve sepeti götürülmüştür.\nII. Ali, dedeye kitap okumaktadır.\nIII. Ziyaret bir okul sınıfında yapılmaktadır.\n\nifadelerinden hangileri söylenebilir?",
           ["Yalnız I", "I ve II", "I ve III", "II ve III"], "B", "kolay", "Tip4a", "görselli + öncüllü", "resim", f"gorseller/{T}_08.svg", "b",
           "Yaşlılarla vakit geçirmek ve onlara ikramda bulunmak bir dayanışma biçimidir.", "Yerde meyve sepeti (I), Ali'nin elinde dedeye dönük açık kitap vardır (II). Ortam bir oturma odasıdır (III yanlış). Cevap B.",
           {"A": "II de görselde vardır.", "C": "Ortam sınıf değildir.", "D": "III görselle çelişir."}, cizim=cz("resim", "Huzurevi ziyareti (V15)")))

# 9 · O · A · Tip3j (görselli neden)
G[f"{T}_09"] = vg("SB.5.1.3_V21", bant={0: "Depremden hemen sonra", 1: "Yardımlar ulaştıktan sonra"})
S.append(Q("Görselde, depremden etkilenen bir ailenin yardımlar ulaşmadan önceki ve ulaştıktan sonraki durumu verilmiştir. Afetlerden sonra bağışların AFAD ve Kızılay gibi resmî kurumlar aracılığıyla gönderilmesi önerilmektedir.\n\nBu önerinin temel nedeni aşağıdakilerden hangisidir?",
           ["Yardımların ihtiyaç sahiplerine düzenli ve doğru biçimde ulaşmasını sağlamak", "Bağış yapanların adlarını herkese duyurmak",
            "Afet bölgesine yalnızca kurum görevlilerinin girmesini sağlamak", "Bağışların afet bölgesinde satılmasını sağlamak"], "A", "orta", "Tip3j", "görselli + neden", "resim", f"gorseller/{T}_09.svg", "e",
           "Kurumlar, yardımların ihtiyaca göre planlanmasını ve adil dağıtılmasını sağlar.", "Kurumlar ihtiyaçları belirleyip yardımları düzenli dağıtır; görseldeki çadır ve koliler bu düzenle ulaşmıştır. Cevap A.",
           {"B": "Yardımda amaç duyuru değildir.", "C": "Gönüllüler de yardım eder.", "D": "Bağışlar satılmaz."}, cizim=cz("önce/sonra", "Hasarlı bina / çadır ve yardım (V21)")))

# 10 · K · D · Tip3i (akıştan çıkarım)
G[f"{T}_10"] = vg("SB.5.1.3_V05")
S.append(Q("Görseldeki akış şemasında bir yardım kampanyasının aşamaları resimlerle gösterilmiştir. Şema soldan sağa doğru okunmaktadır.\n\nBu şemaya göre bağışların kolilere yerleştirilmesinden hemen sonra hangi aşama gelir?",
           ["Kampanya fikrini ortaya atma", "Görev ve zaman planı yapma", "Katkı verenlere teşekkür etme", "Kolileri ihtiyaç sahiplerine ulaştırma"],
           "D", "kolay", "Tip3i", "görselli + sıralama", "şema", f"gorseller/{T}_10.svg", "e",
           "Yardım kampanyası fikir, plan, toplama, dağıtım ve teşekkür aşamalarıyla tamamlanır.", "Koli resminden sonra kamyon resmi gelir; bu, kolilerin ulaştırılmasıdır. Cevap D.",
           {"A": "Fikir ilk aşamadır (ampul).", "B": "Plan ikinci aşamadır (defter).", "C": "Teşekkür son aşamadır (hediye)."}, kok_tipi="sıralama", cizim=cz("akış şeması", "Ampul → defter → koli → kamyon → hediye (V05)")))

# 11 · Z · C · Tip5d (grafik, örüntü)
G[f"{T}_11"] = sutun_grafik("Mahalle kütüphanesine bağışlanan kitap sayısı", ["Ekim", "Kasım", "Aralık", "Ocak"], [40, 55, 70, 85], eksen="Kitap sayısı", ymax=100, adim=10)
S.append(Q("Bir mahallede muhtarlık, mahalle kütüphanesi için kitap bağışı kampanyası başlatmıştır. Grafikte dört ayda bağışlanan kitap sayıları verilmiştir.\n\nBağışlanan kitap sayısı her ay aynı miktarda artmaya devam ederse şubat ayında kaç kitap bağışlanır?",
           ["90", "95", "100", "110"], "C", "zor", "Tip5d", "grafikli + bağlam", "grafik", f"gorseller/{T}_11.svg", "e",
           "Düzenli sürdürülen kampanyalar, dayanışmanın giderek güçlenmesini sağlar.", "Her ay 15 kitap artmıştır: 40, 55, 70, 85. Şubatta 85 + 15 = 100 kitap. Cevap C.",
           {"A": "Artış 5 alınmıştır.", "B": "Artış 10 alınmıştır.", "D": "Artış 25 alınmıştır."}, cizim=cz("sütun grafiği", "40, 55, 70, 85", "kod (svg)")))

# 12 · O · A · K13 (müzakere)
G[f"{T}_12"] = balonlar([("Selin", "Kitap kampanyasının standını okul bahçesinde kuralım. Herkes kolayca kitap getirebilir.", dict(kiz=True, giysi=PAL[4])),
                         ("Burak", "Bence mahalle pazarında kuralım. Böylece daha çok kişiye ulaşırız.", dict(giysi=PAL[1]))])
S.append(Q("Görselde, kitap kampanyasının standının nerede kurulacağı konusunda farklı düşünen Selin ve Burak'ın görüşleri verilmiştir.\n\nSelin ve Burak'ın ortak bir karara varabilmesi için en uygun davranış aşağıdakilerden hangisidir?",
           ["Birbirlerini dinleyip iki önerinin güçlü yanlarını birleştiren bir çözüm aramak", "Sesini daha çok yükselten kişinin önerisini uygulamak",
            "Anlaşamadıkları için kampanyadan vazgeçmek", "Her birinin kendi standını diğerine haber vermeden kurması"], "A", "orta", "K13", "görselli + görüş", "belge", f"gorseller/{T}_12.svg", "d",
           "Müzakere; farklı görüşleri dinleyip gerekçeleri tartışarak ortak bir karara varmaktır.", "Dinlemek ve önerileri birleştirmek (örneğin hafta içi okulda, hafta sonu pazarda stant) uzlaşma sağlar. Cevap A.",
           {"B": "Baskı uzlaşma değildir.", "C": "Vazgeçmek sorunu çözmez, dayanışmayı engeller.", "D": "Haber vermeden hareket etmek iş birliğini bozar."}, cizim=cz("konuşma balonları", "İki görüş", "kod (svg)")))

# 13 · Z · D · Tip1 (öncüllü, bağlam)
S.append(Q("Bartın'da yaşanan sel felaketinden sonra Ankara'daki bir okulda öğrenciler, selden etkilenen öğrencilere moral mektupları yazmıştır. Veliler gıda ve giysi kolileri hazırlamış, belediye de kolileri taşımak için araç vermiştir.\n\nBu olaydan,\nI. Dayanışma yalnızca maddi yardımla yapılabilir.\nII. Farklı kişi ve kurumlar iş birliği yapmıştır.\nIII. Moral vermek gibi manevi destekler de dayanışmanın bir parçasıdır.\n\nsonuçlarından hangilerine ulaşılabilir?",
           ["Yalnız II", "I ve II", "I ve III", "II ve III"], "D", "zor", "Tip1", "öncüllü + bağlam", "metin", None, "b",
           "Dayanışma maddi ve manevi desteklerle, kişilerin ve kurumların iş birliğiyle yapılır.", "Mektuplar manevi destektir (III), I'i çürütür. Öğrenciler, veliler ve belediye iş birliği yapmıştır (II). Cevap D.",
           {"A": "III de olaydan çıkar.", "B": "I olayla çelişir.", "C": "I olayla çelişir."}))

yaz_set(KAZ, T, BAS + "Test 05", OC, S, G)
