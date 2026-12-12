from s5_1_3_ortak import *
G = {}; S = []; T = "T06"

# 1 · K · D · Tip4d (görsel kavram)
G[f"{T}_01"] = vg("SB.5.1.3_V01", bant={0: "Öğretmen", 1: "Zeynep", 2: "Emre", 3: "Kerem"})
S.append(Q("Görselde, okul bahçesinde öğretmenleriyle birlikte bir etkinlik yapan öğrenciler verilmiştir. Masada gıda dolu koliler ve bir bağış kutusu, Emre'nin elinde ise kitaplar bulunmaktadır.\n\nGörseldeki öğrencilerin katıldığı etkinlik aşağıdakilerden hangisidir?",
           ["Kitap fuarı", "Bilim şenliği", "Spor müsabakası", "Yardım kampanyası"], "D", "kolay", "Tip4d", "görselli + bağlam", "resim", f"gorseller/{T}_01.svg", "e",
           "Okullarda koli, kitap ve para toplanarak yardım kampanyaları düzenlenir.", "Gıda kolileri, bağış kutusu ve getirilen kitaplar bir yardım kampanyasını gösterir. Cevap D.",
           {"A": "Kitaplar satış için değil bağış için getirilmektedir.", "B": "Deney ya da proje yoktur.", "C": "Spor etkinliği yoktur."}, cizim=cz("resim", "Okul bahçesinde kampanya masası (V01)")))

# 2 · O · B · Tip4c (görsel yorum)
G[f"{T}_02"] = vg("SB.5.1.3_V12", bant={0: "Kütüphaneci", 1: "Ece", 2: "Kerem", 3: "Zeynep"})
S.append(Q("Görselde, öğrencilerin evlerinde okudukları kitapları okul kütüphanesine bağışladığı gün verilmiştir. Kerem, yere bırakılan bağışları incelemektedir.\n\nBu bağışın okul toplumuna en önemli katkısı aşağıdakilerden hangisidir?",
           ["Okuldaki kitap sayısının azalmasına yol açması", "Daha çok öğrencinin farklı kitaplara ulaşmasını sağlaması",
            "Kütüphanenin kapanmasına neden olması", "Öğrencilerin kitap okumasını engellemesi"], "B", "orta", "Tip4c", "görselli + yorum", "resim", f"gorseller/{T}_02.svg", "e",
           "Paylaşılan kitaplar bilgiye erişimi artırır; bu da bir dayanışma biçimidir.", "Bağışla kütüphanedeki kitap çeşidi artar, daha çok öğrenci yararlanır. Cevap B.",
           {"A": "Bağış kitap sayısını artırır.", "C": "Bağış kütüphaneyi güçlendirir.", "D": "Bağış okumayı kolaylaştırır."}, cizim=cz("resim", "Kütüphaneye kitap bağışı (V12)")))

# 3 · Z · C · Tip4a (görselli öncüllü)
G[f"{T}_03"] = vg("SB.5.1.3_V16", bant={0: "Ömer Dede", 1: "Ayşe Hanım", 2: "Murat Bey", 3: "Kerem"})
S.append(Q("Görselde, Ramazan ayında bir mahallede farklı evlerde oturan komşuların bir araya geldiği iftar sofrası verilmiştir.\n\nGörsele göre,\nI. Sofrada farklı yiyecek ve içecekler bulunmaktadır.\nII. İftar sofrası bir evin salonunda kurulmuştur.\nIII. Sofrada farklı yaşlardan kişiler bulunmaktadır.\n\nifadelerinden hangileri söylenebilir?",
           ["Yalnız I", "I ve II", "I ve III", "II ve III"], "C", "zor", "Tip4a", "görselli + öncüllü", "resim", f"gorseller/{T}_03.svg", "b",
           "Ortak sofralar her yaştan insanı bir araya getirerek dayanışmayı güçlendirir.", "Sofrada pide, yemek, salata, hurma ve meyve suyu vardır (I). Sofra parkta kurulmuştur (II yanlış). Yaşlı, yetişkin ve çocuk komşular vardır (III). Cevap C.",
           {"A": "III de görselde vardır.", "B": "Sofra açık havada, parktadır.", "D": "II görselle çelişir."}, cizim=cz("resim", "Parkta ortak iftar sofrası (V16)")))

# 4 · Z · A · Tip4b (görselli sınıflama)
G[f"{T}_04"] = vg("SB.5.1.3_V18", isaret={0: "1", 1: "2", 2: "3", 3: "4"})
S.append(Q("Görseldeki numaralı resimlerde farklı dayanışma örnekleri verilmiştir: 1. resimde bakkalda ihtiyaç sahibi biri için ekmek parası önceden ödenmekte, 2. resimde köylüler bir komşunun evinin çatısını birlikte onarmak için toplanmakta, 3. resimde öğrenciler sınıf kumbarasında para biriktirmekte, 4. resimde depremden etkilenen bölgeye yardım ulaştırılmaktadır.\n\nBu resimlerden hangileri yüzyıllardır süren geleneksel dayanışma uygulamalarına örnektir?",
           ["1 ve 2", "1 ve 3", "2 ve 4", "3 ve 4"], "A", "zor", "Tip4b", "görselli + sınıflama", "resim", f"gorseller/{T}_04.svg", "a",
           "Askıda ekmek ve imece, toplumumuzda geçmişten bugüne süren geleneksel dayanışma uygulamalarıdır.", "Askıda ekmek (1) ve imece (2) geleneksel uygulamalardır. Sınıf kumbarası ve afet yardımının dağıtılması bu adla bilinen gelenekler değildir. Cevap A.",
           {"B": "Sınıf kumbarası bir gelenek adı değildir.", "C": "Afet yardımı belirli bir gelenek değildir.", "D": "İkisi de geleneksel bir uygulama adı değildir."}, cizim=cz("resim 2×2", "Askıda ekmek, imece, kumbara, afet (V18)")))

# 5 · K · C · Tip3a (olumsuz)
S.append(Q("Bir sınıf, yardım kampanyası için gruplara ayrılmıştır.\n\nGrup çalışması sırasında aşağıdaki davranışlardan hangisi grup uyumunu <u>bozar</u>?",
           ["Görevini zamanında yerine getirmek", "Arkadaşlarının fikirlerini dinlemek", "Bütün kararları tek başına vermek", "Zorlanan arkadaşına yardım etmek"],
           "C", "kolay", "Tip3a", "olumsuz + bağlam", "metin", None, "c",
           "Grup dinamiği; görev paylaşımı, dinleme ve ortak kararla sağlanır.", "Kararları tek başına vermek diğerlerini dışlar ve grup uyumunu bozar. Cevap C.",
           {"A": "Sorumluluk grubu güçlendirir.", "B": "Dinlemek uyumu artırır.", "D": "Yardımlaşma uyumu artırır."}, kok_tipi="olumsuz"))

# 6 · O · D · Tip3b (belge, pano)
G[f"{T}_06"] = vg("SB.5.1.3_V20", zemin=True, bant={1: "Elif", 2: "Can",
                                                   3: ["AYLIK DAYANIŞMA PLANI", "1. hafta: Huzurevi ziyareti", "2. hafta: Köy okuluna kitap", "3. hafta: Fidan dikimi", "4. hafta: Barınağa mama"]})
S.append(Q("Görselde, 5/C sınıfının bir aylık dayanışma planı verilmiştir.\n\nBu plandaki faaliyetlerde aşağıdakilerden hangisine yönelik bir çalışma <u>yoktur</u>?",
           ["Yaşlılara", "Çevreye", "Hayvanlara", "Afetzedelere"], "D", "orta", "Tip3b", "görselli + belge", "belge", f"gorseller/{T}_06.svg", "a",
           "Dayanışma faaliyetleri insanlara, çevreye ve hayvanlara yönelik olabilir.", "Huzurevi yaşlılara, fidan çevreye, mama hayvanlara yöneliktir; afetzedelere yönelik bir faaliyet yoktur. Cevap D.",
           {"A": "Huzurevi ziyareti vardır.", "B": "Fidan dikimi vardır.", "C": "Barınağa mama vardır."}, kok_tipi="olumsuz", cizim=cz("resim + pano", "Aylık dayanışma planı (V20)")))

# 7 · Z · B · Tip5a (öncüllü + grafik)
G[f"{T}_07"] = sutun_grafik("Sınıf kumbaralarında biriken para", ["5/A", "5/B", "5/C", "5/D"], [120, 90, 150, 60], eksen="Para (TL)", ymax=160, adim=20)
S.append(Q("Bir okulda beşinci sınıflar, köy okulundaki öğrencilere kırtasiye almak için sınıf kumbaralarında para biriktirmiştir. Grafikte kumbaralarda biriken paralar verilmiştir.\n\nGrafiğe göre,\nI. 5/C'de biriken para, 5/D'dekinin iki katından fazladır.\nII. Kumbaralarda toplam 420 TL birikmiştir.\nIII. En az para biriktiren sınıf 5/B'dir.\n\nyargılarından hangilerine ulaşılabilir?",
           ["Yalnız I", "I ve II", "I ve III", "II ve III"], "B", "zor", "Tip5a", "öncüllü + grafikli", "grafik", f"gorseller/{T}_07.svg", "e",
           "Küçük birikimler bir araya gelince ihtiyaç sahiplerine önemli bir destek olur.", "150 > 2 × 60 = 120 (I). 120 + 90 + 150 + 60 = 420 (II). En az 5/D'dedir (III yanlış). Cevap B.",
           {"A": "II de grafikten çıkar.", "C": "En az para 5/D'dedir.", "D": "III yanlıştır."}, cizim=cz("sütun grafiği", "120, 90, 150, 60", "kod (svg)")))

# 8 · O · C · Tip3e (doğru yargı, görsel bağlam)
G[f"{T}_08"] = vg("SB.5.1.3_V22", bant={0: "Öğretmen", 1: "Ayşe", 2: "Yusuf"})
S.append(Q("Görselde, okulda kurulan oyuncak ve kitap toplama standı verilmiştir. Öğretmen, toplanan oyuncakların ve kitapların hastanede tedavi gören çocuklara götürüleceğini açıklamıştır.\n\nBu kampanya ile ilgili aşağıdaki yargılardan hangisi doğrudur?",
           ["Toplanan oyuncaklar okulda satılacaktır.", "Kampanyaya yalnızca öğretmenler katılabilir.",
            "Kampanya, hastanedeki çocukların moralini yükseltmeye yöneliktir.", "Standa yalnızca yeni alınmış oyuncaklar getirilebilir."], "C", "orta", "Tip3e", "görselli + yargı", "resim", f"gorseller/{T}_08.svg", "b",
           "Dayanışma yalnızca maddi ihtiyaçlara değil, insanların moraline de yönelik olabilir.", "Oyuncak ve kitaplar hastanedeki çocuklara götürülecektir; amaç onların moralini yükseltmektir. Cevap C.",
           {"A": "Satış söz konusu değildir.", "B": "Öğrenciler de getirmektedir.", "D": "Sağlam ve temiz oyuncaklar da bağışlanabilir."}, cizim=cz("resim", "Oyuncak ve kitap standı (V22)")))

# 9 · K · A · Tip3j (görselli neden)
G[f"{T}_09"] = vg("SB.5.1.3_V17", bant={0: "Defne", 1: "Kerem"})
S.append(Q("Görselde, mahalledeki parkta sokak hayvanlarıyla ilgilenen ve onlar için yiyecek kolisi getiren Defne ve Kerem verilmiştir.\n\nDefne ve Kerem'in bu davranışının temel nedeni aşağıdakilerden hangisidir?",
           ["Yiyecek bulmakta zorlanan sokak hayvanlarına destek olmak", "Parktaki bankları boyamak", "Hayvanları parktan uzaklaştırmak", "Parka gelen insanların sayısını artırmak"],
           "A", "kolay", "Tip3j", "görselli + neden", "resim", f"gorseller/{T}_09.svg", "e",
           "Yardımlaşma ve dayanışma, hayvanlar gibi bütün canlılara yönelik de olabilir.", "Sokak hayvanları yiyecek bulmakta zorlanır; Defne ve Kerem onlara destek olmaktadır. Cevap A.",
           {"B": "Boyama yapılmamaktadır.", "C": "Hayvanlar beslenmektedir, uzaklaştırılmamaktadır.", "D": "Amaç insan sayısı değildir."}, cizim=cz("resim", "Parkta sokak hayvanlarına yardım (V17)")))

# 10 · O · D · K13 (görüş değerlendirme)
G[f"{T}_10"] = balonlar([("Mert", "Dayanışma, zor günlerde insanların birbirine güvenmesini sağlar.", dict(giysi=PAL[0])),
                         ("Ece", "Dayanışma yalnızca deprem ve sel gibi afet zamanlarında gereklidir.", dict(kiz=True, giysi=PAL[2])),
                         ("Can", "Dayanışma, toplumda birlik ve beraberliği güçlendirir.", dict(giysi=PAL[3]))])
S.append(Q("Görselde, \"Dayanışma neden önemlidir?\" sorusuna üç öğrencinin verdiği cevaplar verilmiştir.\n\nBu öğrencilerden hangileri doğru bir görüş bildirmiştir?",
           ["Yalnız Mert", "Mert ve Ece", "Ece ve Can", "Mert ve Can"], "D", "orta", "K13", "görselli + görüş", "belge", f"gorseller/{T}_10.svg", "a",
           "Dayanışma, toplumsal güveni ve birliği güçlendirir; yalnızca afetlerde değil her zaman gereklidir.", "Mert güveni, Can birliği vurgular; ikisi doğrudur. Dayanışma günlük hayatta da gereklidir; Ece yanılır. Cevap D.",
           {"A": "Can'ın görüşü de doğrudur.", "B": "Ece'nin görüşü yanlıştır.", "C": "Ece'nin görüşü yanlıştır."}, cizim=cz("konuşma balonları", "Üç görüş", "kod (svg)")))

# 11 · Z · A · Tip3k (uzun şıklı karar)
S.append(Q("Yeşilyurt Mahallesi'ndeki çocuk parkının oyuncakları kırılmış, çevresi de bakımsız kalmıştır. Mahalle sakinleri bu durumdan şikâyet etmektedir.\n\nMahalle sakinlerinin bu sorunu çözmek için yapabileceği en uygun davranış ve gerekçesi aşağıdakilerden hangisidir?",
           ["Muhtarla bir onarım ve temizlik günü düzenlemek; çünkü ortak sorunlar herkesin katkısıyla daha kolay çözülür.",
            "Çocukları parka göndermeyi bırakmak; çünkü bozuk oyuncaklar zamanla kendiliğinden onarılır ve sorun ortadan kalkar.",
            "Yalnızca parkın yakınında oturan ailelerin sorunu çözmesini beklemek; çünkü park yalnızca o ailelere aittir.",
            "Her ailenin parkın bir köşesini yalnızca kendine ayırması; çünkü ortak alanlar en iyi parçalara bölünerek kullanılır."],
           "A", "zor", "Tip3k", "uzun şıklı + bağlam", "metin", None, "ç",
           "Ortak alanlarla ilgili sorunlar, toplumun iş birliği ve dayanışmasıyla çözülür.", "Muhtarla iş birliği ve ortak çalışma günü, herkesin katkısıyla sorunu çözer. Cevap A.",
           {"B": "Sorun kendiliğinden çözülmez.", "C": "Park bütün mahallenin ortak alanıdır.", "D": "Ortak alan bölünmez, birlikte korunur."}))

# 12 · K · C · Tip2a (sözel eşleştirme)
S.append(Q("Aşağıda bazı dayanışma uygulamaları ve açıklamaları verilmiştir.\n\nI. İmece\nII. Askıda ekmek\nIII. Vakıf\n\na) Toplum yararına hizmet vermek için mal ya da para ayrılarak kurulan kuruluş\nb) Köy halkının bir işi birlikte ve karşılıksız yapması\nc) Fırında ihtiyaç sahibi için önceden parası ödenmiş ekmek bırakılması\n\nUygulamalar ile açıklamalar aşağıdakilerin hangisinde doğru eşleştirilmiştir?",
           ["I-a, II-b, III-c", "I-a, II-c, III-b", "I-b, II-c, III-a", "I-c, II-b, III-a"], "C", "kolay", "Tip2a", "eşleştirme", "metin", None, "a",
           "İmece, askıda ekmek ve vakıflar toplumumuzun köklü dayanışma uygulamalarıdır.", "İmece birlikte çalışma (b), askıda ekmek önceden ödenen ekmek (c), vakıf toplum yararına kurulan kuruluştur (a). Cevap C.",
           {"A": "İmece kuruluş değildir.", "B": "İmece kuruluş, vakıf birlikte çalışma değildir.", "D": "İmece ile askıda ekmek yer değiştirmiştir."}, baglam=False))

# 13 · O · B · Tip1 (öncüllü, bağlam)
S.append(Q("Kurban Bayramı'nda Elif'in ailesi, kurban etinin bir bölümünü komşularına ve ihtiyaç sahiplerine ayırmıştır. Babası, ihtiyaç sahibi ailelerin paylarını kimse görmeden kapılarına bırakmıştır.\n\nBu durumla ilgili,\nI. Paylaşma, dinî bayramlarla ilgili geleneklerde de görülür.\nII. Yardım ederken yardım alanların onuru gözetilmiştir.\nIII. Paylaşma yalnızca akrabalar arasında yapılır.\n\nyargılarından hangilerine ulaşılabilir?",
           ["Yalnız I", "I ve II", "I ve III", "II ve III"], "B", "zor", "Tip1", "öncüllü + bağlam", "metin", None, "a",
           "Bayram gelenekleri paylaşmayı güçlendirir; yardım, alanın onurunu koruyarak yapılır.", "Kurban etinin paylaşılması bayram geleneğidir (I). Kimse görmeden bırakmak onuru korur (II). Komşular ve ihtiyaç sahipleriyle paylaşılmıştır (III yanlış). Cevap B.",
           {"A": "II de metinden çıkar.", "C": "III metinle çelişir.", "D": "III metinle çelişir."}))

yaz_set(KAZ, T, BAS + "Test 06", OC, S, G)
