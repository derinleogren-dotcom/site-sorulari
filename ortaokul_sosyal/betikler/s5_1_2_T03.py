import sys; sys.path.insert(0, "/mnt/project-files/ortaokul_sosyal/betikler")
from uretim import *
KAZ = "SB.5.1.2"; OC = "SB.5.1.2 Kültürel özelliklere saygı duymanın birlikte yaşamaya etkisini yorumlayabilme"
G = {}; S = []; T = "T03"
V05_NO = {0: "1", 1: "2", 2: "3", 3: "4", 4: "5", 5: "Kültürümüz"}

S.append(Q("Kültürel özelliklerle ilgili aşağıdakilerden hangisi doğrudur?",
           ["Yalnızca büyük şehirlerde yaşayan insanlarda görülür.", "Yöreden yöreye farklılık gösterebilir.", "Doğal çevreyle ve yaşam biçimiyle hiçbir ilgisi yoktur.", "Yalnızca yaşlı insanları ilgilendirir."],
           "B", "kolay", "Tip3e", "bilgi", "yok", None, "a",
           "Kültürel özellikler her toplulukta vardır ve yöreden yöreye değişir.", "Yemek, giyim, müzik ve gelenekler yörelere göre farklılaşır. Cevap B.",
           {"A": "Köylerde ve kasabalarda da kültürel özellikler vardır.", "C": "Yemek ve giyim gibi özellikler doğal çevreden etkilenir.", "D": "Kültür her yaştan insanı kapsar."}, baglam=False))

G[f"{T}_02"] = vg("SB.5.1.2_V08", bant={1: "Okul kültür kulübünde en sevilen etkinlik", 0: "= 4 öğrenci"}, bant_kalin=True)
S.append(Q("Okul kültür kulübündeki öğrencilerin en sevdiği etkinlik resimli grafikte verilmiştir. Etkinlikler yukarıdan aşağıya davul-zurna gösterisi, ebru atölyesi, çay ikramı ve kilim dokuma gösterisidir.\n\nGrafiğe göre,\nI. Ebru atölyesini seçen öğrenci sayısı 14'tür.\nII. Davul-zurna gösterisini seçenlerin sayısı, kilim dokuma gösterisini seçenlerin üç katından fazladır.\nIII. Çay ikramını seçenlerin sayısı, ebru atölyesini seçenlerin yarısından azdır.\n\nyargılarından hangileri doğrudur?",
           ["Yalnız I", "Yalnız II", "I ve II", "I, II ve III"], "C", "zor", "Tip5a", "öncüllü + grafikli", "grafik", f"gorseller/{T}_02.svg", "a",
           "Resimli grafikte simge sayısı anahtardaki değerle çarpılır.", "Ebru 3,5 × 4 = 14 (I). Davul-zurna 20, kilim 6; 6 × 3 = 18 < 20 (II). Çay 8, ebrunun yarısı 7; 8 > 7 (III yanlış). Cevap C.",
           {"A": "II de doğrudur.", "B": "I de doğrudur.", "D": "8, 7'den azdır sanılmış."}, kok_tipi="öncüllü", cizim=cz("resimli grafik", "Anahtar 4 öğrenci (V08)")))

G[f"{T}_03"] = vg("SB.5.1.2_V05", bant=V05_NO, bant_kalin=True)
S.append(Q("Görseldeki kavram haritasında kültürümüze ait bazı ögeler numaralandırılmıştır.\n\nBu ögelerle ilgili aşağıdakilerden hangisi <u>yanlıştır</u>?",
           ["2 numaralı öge düğün ve şenliklerde müzik yapmak için kullanılır.", "3 numaralı öge su üzerine boya serpilerek yapılan bir sanattır.",
            "5 numaralı öge kilim ve halı dokumak için kullanılır.", "1 numaralı öge yalnızca tek bir yörede kullanılan bir eşyadır."], "D", "orta", "Tip4c", "görselli", "şema", f"gorseller/{T}_03.svg", "a",
           "Bazı kültürel ögeler bütün yörelerde ortaktır; bazıları yöreden yöreye farklılaşır.", "Çay takımı ülkenin her yerinde kullanılır; 'yalnızca tek bir yörede' ifadesi yanlıştır. Cevap D.",
           {"A": "Davul-zurna düğün ve şenlik çalgısıdır.", "B": "Ebru su üzerinde yapılır.", "C": "Tezgâhta kilim dokunur."}, kok_tipi="olumsuz", cizim=cz("kavram haritası", "Numaralı beş öge (V05)")))

G[f"{T}_04"] = vg("SB.5.1.2_V12", bant={0: ["Ali:", "Yöremizin yemek", "tariflerinden kitapçık", "hazırlayıp kütüphaneye", "koyalım."],
                                       1: ["Zeynep:", "Arkadaşlarımızla", "röportaj yapıp", "kısa bir video", "hazırlayalım."],
                                       2: ["Emre:", "Ailemizin geleneklerini", "kendimize saklayalım,", "kimseyle", "paylaşmayalım."]})
S.append(Q("Öğretmen, öğrencilerden kültürel özellikleri tanıtacak bir çalışma önermelerini istemiştir. Öğrencilerin önerileri görselde verilmiştir.\n\nHangi öğrencilerin önerisi, kültürel özellikleri bir ürüne dönüştürüp paylaşmaya örnektir?",
           ["Yalnız Ali", "Ali ve Zeynep", "Zeynep ve Emre", "Ali, Zeynep ve Emre"], "B", "orta", "K13", "görselli + görüş", "belge", f"gorseller/{T}_04.svg", "b",
           "Kültürel özellikler kitapçık, röportaj, sunum gibi ürünlere dönüştürülerek paylaşılabilir.", "Ali yazılı bir ürün (kitapçık), Zeynep dijital bir ürün (video) önermiştir. Emre paylaşmamayı önermektedir. Cevap B.",
           {"A": "Zeynep'in önerisi de bir üründür.", "C": "Emre paylaşmayı reddetmektedir.", "D": "Emre'nin önerisi ürün ya da paylaşım değildir."}, cizim=cz("konuşma balonları", "Üç öneri (V12)")))

S.append(Q("Hatay'da yüzyıllardır farklı inançlara sahip insanlar aynı mahallelerde yaşamaktadır. Kentte cami, kilise ve havra aynı sokak üzerinde bulunur. Komşular birbirlerinin bayramlarını kutlar ve düğünlerine katılır.\n\nHatay'da farklı inançlardan insanların birlikte yaşayabilmesinin temel nedeni aşağıdakilerden hangisidir?",
           ["Kentte yaşayan insanların farklı inanç ve geleneklere saygı göstermesi, yüzyıllar boyunca bir arada barış içinde yaşamalarını sağlamıştır.",
            "Kentte eskiden beri yalnızca tek bir inanca sahip insanlar yaşadığı için farklılıklardan kaynaklanan hiçbir anlaşmazlık ortaya çıkmamıştır.",
            "Kentteki ibadet yerleri yan yana yapıldığı için insanlar birbirleriyle hiç karşılaşmadan ayrı ayrı yaşamayı tercih etmiştir.",
            "Kentte yaşayan insanlar kendi geleneklerini tamamen bırakarak tek bir ortak gelenek oluşturdukları için birlikte yaşayabilmiştir."],
           "A", "zor", "Tip3j", "uzun şıklı + bağlam", "metin", None, "c",
           "Kültürel ve inançsal farklılıklara saygı, barış içinde birlikte yaşamanın temelidir.", "Metinde komşular birbirlerinin bayram ve düğünlerine katılır; bu saygının göstergesidir. Cevap A.",
           {"B": "Metinde farklı inançlar vardır.", "C": "Komşular bayram ve düğünlerde bir araya gelir.", "D": "Herkesin kendi bayramı ve ibadet yeri sürmektedir."}))

S.append(Q("Bir okulda farklı yörelerin el sanatlarını tanıtan bir sergi açılmıştır. Serginin ilk dört günündeki ziyaretçi sayıları tabloda verilmiştir.\n\nBuna göre sergiyi bu dört günde toplam kaç kişi ziyaret etmiştir?",
           ["160", "180", "190", "200"], "D", "kolay", "Tip5d", "tablo", "tablo", None, "b",
           "Kültürel ürünler sergiyle paylaşılır; tablo verisi toplanarak yorumlanır.", "35 + 40 + 55 + 70 = 200. Cevap D.",
           {"A": "Bir gün eksik toplanmış (35 + 55 + 70).", "B": "Perşembe 50 okunmuş.", "C": "Toplamada 10 eksik bulunmuş."},
           tablo={"baslik": ["Gün", "Ziyaretçi sayısı"], "satirlar": [["Pazartesi", "35"], ["Salı", "40"], ["Çarşamba", "55"], ["Perşembe", "70"]]}))

G[f"{T}_07"] = vg("SB.5.1.2_V04", bant={0: "Kulübün ilk günü", 1: "Tanıtım etkinliğinden sonra"})
S.append(Q("Görselde, başka bir şehirden yeni gelen Can'ın kültür kulübündeki durumu verilmiştir. İlk gün arkadaşlarından uzakta oturan Can, öğretmenin düzenlediği tanıtım etkinliğinde kendi yöresinin davul-zurnasını tanıtmıştır.\n\nÖğretmen böyle bir tanıtım etkinliği düzenlemeseydi aşağıdakilerden hangisinin yaşanması beklenirdi?",
           ["Can, ilk gündeki gibi gruptan uzak kalmayı sürdürebilirdi.", "Kulüpteki herkes davul-zurnayı çalmayı öğrenirdi.", "Can kulübün başkanı seçilirdi.", "Arkadaşları Can'ın yöresini daha iyi tanırdı."],
           "A", "orta", "Tip3c", "görselli", "resim", f"gorseller/{T}_07.svg", "c",
           "Kültürel özelliklerin tanıtılmasına fırsat vermek, yeni gelenlerin gruba katılmasını kolaylaştırır.", "Görselde Can, tanıtımdan sonra grubun ortasına geçmiştir; etkinlik olmasaydı bu değişim gerçekleşmeyebilirdi. Cevap A.",
           {"B": "Etkinlik olmadan davul-zurna tanıtılmazdı.", "C": "Başkanlıkla ilgili bilgi yoktur.", "D": "Tanıtım olmadan yöresini tanıma fırsatı azalırdı."}, cizim=cz("önce/sonra", "Can (V04)")))

G[f"{T}_08"] = vg("SB.5.1.2_V03", bant={0: "Dedesi", 1: "Ninesi", 2: "Ali", 3: "Ayşe", 4: "Babası"})
S.append(Q("Görselde Ali'nin bayram sabahı dedesi ile ninesini ziyaret ettiği an görülmektedir.\n\nAli'nin ninesinin önünde eğilmesi aşağıdaki geleneklerden hangisine örnektir?",
           ["Kına gecesi", "Hıdrellez", "Bayramlaşmada el öpme", "Asker uğurlama"], "C", "kolay", "Tip4d", "görselli", "resim", f"gorseller/{T}_08.svg", "a",
           "Bayramlarda büyüklerin elini öpmek, saygıyı gösteren bir kültürel özelliktir.", "Bayram sabahı büyüklerin önünde eğilmek el öpme geleneğidir. Cevap C.",
           {"A": "Kına gecesi düğün öncesi yapılır.", "B": "Hıdrellez bahar şenliğidir.", "D": "Asker uğurlama askere gidenler için yapılır."}, cizim=cz("resim", "Bayram ziyareti (V03)")))

G[f"{T}_09"] = vg("SB.5.1.2_V11", bant={0: "Tanıma", 1: "Paylaşma", 2: "Bir araya gelme", 3: "?"}, bant_kalin=True)
S.append(Q("Görselde, kültürel özelliklere saygının birlikte yaşamaya etkisini gösteren bir akış şeması verilmiştir.\n\nŞemada soru işareti yerine aşağıdakilerden hangisi yazılmalıdır?",
           ["Birlikte huzur içinde yaşama", "Farklılıkları yok sayma", "Komşulardan uzaklaşma", "Kendi geleneklerinden vazgeçme"], "A", "kolay", "Tip3h", "görselli", "şema", f"gorseller/{T}_09.svg", "c",
           "Tanıma, paylaşma ve bir araya gelme, birlikte huzur içinde yaşamayı sağlar.", "Akışın son basamağı birlikte yaşamadır; kilim resmi de ipliklerin birlikte oluşturduğu bütünü anlatır. Cevap A.",
           {"B": "Saygı farklılıkları yok saymak değildir.", "C": "Akış yakınlaşmayı gösterir.", "D": "Saygı, kişinin kendi geleneğini bırakmasını gerektirmez."}, cizim=cz("akış şeması", "Son kutu boş (V11)")))

G[f"{T}_10"] = sutun_grafik("Okul kütüphanesinden ödünç alınan yöresel masal kitapları", ["Eylül", "Ekim", "Kasım", "Aralık"], [12, 18, 30, 24], eksen="Kitap sayısı", ymax=32, adim=4)
S.append(Q("Bir okulda bir ay boyunca \"Masallarla yörelerimiz\" etkinliği düzenlenmiş, öğrenciler farklı yörelerin masallarını okuyup sınıfta anlatmıştır. Etkinliğin yapıldığı ay, ödünç alınan kitap sayısının en çok olduğu aydır.\n\nGrafiğe göre etkinliğin yapıldığı ay ve en az kitap ödünç alınan ay aşağıdakilerin hangisinde doğru verilmiştir?",
           [["Aralık", "Eylül"], ["Kasım", "Eylül"], ["Kasım", "Ekim"], ["Ekim", "Aralık"]], "B", "orta", "Tip5b", "grafikli + sütunlu", "grafik", f"gorseller/{T}_10.svg", "a",
           "Grafikte en yüksek ve en düşük sütun karşılaştırılır.", "En yüksek sütun Kasım (30), en düşük Eylül (12). Cevap B.",
           {"A": "Aralık (24) Kasım'dan azdır.", "C": "Ekim (18) Eylül'den fazladır.", "D": "Ekim en çok, Aralık en az değildir."}, sutun=["Etkinlik ayı", "En az kitap alınan ay"], cizim=cz("sütun grafiği", "12, 18, 30, 24", "kod (svg)")))

G[f"{T}_11"] = vg("SB.5.1.2_V06", bant={0: "Ahmet", 1: "Ayla", 2: "Hasan", 3: "Hatice", 4: "Zeynep"})
S.append(Q("Zeynep, görseldeki akşamı günlüğüne şöyle yazmıştır: \"Trabzonlu komşularımız Ahmet Amca ile Ayla Teyze hamsili pilav getirdi. Babaannem Hatice de onlar için Mardin usulü içli köfte yaptı. Yemekten sonra Ayla Teyze bana horonun adımlarını anlattı.\"\n\nGörsele ve günlüğe göre aşağıdakilerden hangisine ulaşılabilir?",
           ["İki aile, birbirinin yöresel yemeklerini ve geleneklerini tanıma fırsatı bulmuştur.", "Zeynep'in ailesi Trabzon'dan gelmiştir.",
            "Sofrada yalnızca Mardin yemekleri bulunmaktadır.", "Hatice Nine bu akşamki sofraya katılmamıştır."], "A", "zor", "Tip3b", "görselli + belge", "resim", f"gorseller/{T}_11.svg", "a",
           "Ortak sofralar kültürel özelliklerin tanınmasını ve paylaşılmasını sağlar.", "Hamsili pilav ve içli köfte paylaşılmış, horon anlatılmıştır. Görselde Hatice Nine sofradadır. Cevap A.",
           {"B": "Trabzonlu olan komşulardır; babaanne Mardin usulü yemek yapmıştır.", "C": "Hamsili pilav da sofradadır.", "D": "Görselde Hatice Nine sofradadır."}, cizim=cz("resim", "Ortak sofra (V06)")))

G[f"{T}_12"] = vg("SB.5.1.2_V13", isaret={0: "1", 1: "2", 2: "3", 3: "4"})
S.append(Q("Görseldeki numaralı resimlerde kültürel özelliklere saygı gösteren bazı davranışlar verilmiştir.\n\nResimlerdeki davranışların ev içinde ve ev dışında gerçekleşmesine göre sınıflandırılması aşağıdakilerin hangisinde doğru verilmiştir?",
           [["1, 3", "2, 4"], ["2", "1, 3, 4"], ["1, 2", "3, 4"], ["1, 2, 3", "4"]], "C", "kolay", "Tip4b", "görselli + sütunlu", "resim", f"gorseller/{T}_12.svg", "a",
           "Kültürel özelliklere saygı evde, okulda ve sokakta gösterilebilir.", "1 mutfakta, 2 oturma odasındadır; 3 sınıfta, 4 sokaktadır. Cevap C.",
           {"A": "3 sınıftadır, 2 evdedir.", "B": "1 mutfakta, yani ev içindedir.", "D": "3 sınıfta, yani ev dışındadır."}, sutun=["Ev içinde", "Ev dışında"], cizim=cz("resim 2×2", "Dört davranış (V13)")))

S.append(Q("Okula Bosna-Hersek'ten gelen Amra, Türkçeyi yeni öğrenmektedir. Sınıf arkadaşları ona Türkçe kelimeler öğretirken Amra da onlara kendi ülkesinin çocuk oyunlarını öğretmiştir. Yıl sonunda sınıf, iki ülkenin şarkılarından oluşan bir gösteri hazırlamıştır.\n\nBuna göre,\nI. Kültürel paylaşım karşılıklı olarak gerçekleşmiştir.\nII. Amra'nın sınıfa uyum sağlaması kolaylaşmıştır.\nIII. Sınıftaki öğrenciler kendi şarkılarını söylemekten vazgeçmiştir.\n\nyargılarından hangilerine ulaşılabilir?",
           ["Yalnız I", "Yalnız III", "I ve III", "I ve II"], "D", "zor", "Tip1", "öncüllü + bağlam", "metin", None, "c",
           "Kültürel özelliklerin karşılıklı paylaşılması, farklı kültürden gelenlerin topluma katılımını kolaylaştırır.", "Dil ve oyunlar karşılıklı öğretilmiştir (I); ortak gösteri hazırlanması uyumu gösterir (II). Gösteride iki ülkenin şarkıları vardır (III yanlış). Cevap D.",
           {"A": "II de çıkarılabilir.", "B": "III metinle çelişir.", "C": "III metinle çelişir."}, kok_tipi="öncüllü"))

yaz_set(KAZ, T, "Sosyal Bilgiler 5 · SB.5.1.2 Kültürel Özelliklere Saygı · Test 03", OC, S, G)
