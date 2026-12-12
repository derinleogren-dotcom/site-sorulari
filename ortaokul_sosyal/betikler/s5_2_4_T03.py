from s5_2_4_ortak import *
G = {}; S = []; T = "T03"

G[f"{T}_01"] = vv("V10", bant={0: "Defne", 1: "Ali", 2: "Elif"})
S.append(Q("Görselde Defne, sınıfta komşu ülkelerle ilgili topladığı bilgileri duvar haritası yardımıyla sunmaktadır.\n\nDefne'nin duvar haritasını kullanarak arkadaşlarına en kolay gösterebileceği bilgi aşağıdakilerden hangisidir?",
           ["Komşu ülkelerin Türkiye'ye göre hangi yönde olduğu", "Komşu ülkelerde hangi dillerin konuşulduğu", "Komşu ülkelerde hangi para birimlerinin kullanıldığı", "Komşu ülkelerin nüfuslarının yıllara göre değişimi"], "A", "kolay", "Tip3k", "görselli + kaynak seçimi", "resim", f"gorseller/{T}_01.svg", "a",
           "Haritalar ülkelerin konumunu ve birbirlerine göre yönlerini gösterir.", "Duvar haritasında ülkelerin yerleri ve Türkiye'ye göre yönleri görülür. Dil, para birimi ve nüfus değişimi haritada gösterilmez; bunlar için ansiklopedi ya da güvenilir internet siteleri kullanılır. Cevap A.",
           {"B": "Dil bilgisi siyasi haritada yer almaz.", "C": "Para birimi haritada gösterilmez.", "D": "Nüfus değişimi için grafik ya da tablo gerekir."}, cizim=cz("sahne", "Duvar haritasıyla sunum (V10)")))

G[f"{T}_02"] = harita("V03", bant={0: "Bir öğrencinin araştırdığı komşu ülkeler"})
S.append(Q("Haritada bir öğrencinin araştırma yaptığı komşu ülkeler renkli olarak gösterilmiştir.\n\nBuna göre aşağıdaki ülkelerden hangisi bu öğrencinin araştırdığı ülkeler arasında YER ALMAZ?",
           ["Gürcistan", "Ermenistan", "İran", "Irak"], "D", "kolay", "Tip3a", "görselli + olumsuz", "harita", f"gorseller/{T}_02.svg", "b",
           "Haritada ülkelerin yerleri ve komşulukları incelenerek bilgi bulunur.", "Haritada kuzeydoğudaki Gürcistan, doğudaki Ermenistan, Azerbaycan (Nahçıvan) ve İran renklidir. Türkiye'nin güneydoğusundaki Irak ise renksizdir. Cevap D.",
           {"A": "Gürcistan kuzeydoğuda renkli gösterilmiştir.", "B": "Ermenistan doğuda renkli gösterilmiştir.", "C": "İran doğuda renkli gösterilmiştir."}, kok_tipi="olumsuz", cizim=cz("harita", "Doğu komşuları (V03)")))

G[f"{T}_03"] = vv("V13")
S.append(Q("Görselde bir öğrencinin Gürcistan hakkında hazırladığı bilgi kartı verilmiştir. Öğrenci, bulduğu bazı bilgileri kartın alt kısmına simgelerle kaydetmiştir.\n\nKarttaki simgeler aşağıdaki bilgilerden hangisini göstermek için kullanılmış OLAMAZ?",
           ["Ülkenin dağlık bir yapıya sahip olduğu", "Ülkenin büyük bölümünün çöllerle kaplı olduğu", "Ülkede çayın sevilen bir içecek olduğu", "Ülkeye trenle ulaşım yapılabildiği"], "B", "orta", "Tip3g", "görselli + olumsuz + kayıt", "belge", f"gorseller/{T}_03.svg", "ç",
           "Bilgiler simgelerle de kaydedilebilir.", "Kartta dağ, su, çay takımı ve tren simgeleri vardır. Çölü gösteren bir simge yoktur; ayrıca Gürcistan çöllerle kaplı değildir. Cevap B.",
           {"A": "Dağ simgesi bu bilgiyi gösterir.", "C": "Çay takımı simgesi bu bilgiyi gösterir.", "D": "Tren simgesi bu bilgiyi gösterir."}, kok_tipi="olumsuz", cizim=cz("bilgi kartı", "Gürcistan kartı (V13)")))

G[f"{T}_04"] = vv("V14", bant={0: ["İnternette her bilgiyi", "hızlıca bulurum.", "Başka kaynağa gerek yok."], 1: ["Ben bulduğum bilgiyi", "ansiklopediyle de", "kontrol ederim."]})
S.append(Q("Görselde Ali ve Zeynep'in komşu ülkeler hakkında bilgi toplama yöntemleriyle ilgili görüşleri verilmiştir. Ali tablet, Zeynep ansiklopedi tutmaktadır.\n\nHangi öğrencinin yöntemi daha doğrudur ve bunun nedeni nedir?",
           [["Ali", "İnternet en hızlı kaynak olduğu için"], ["Zeynep", "Ansiklopedi en yeni bilgileri içerdiği için"], ["Zeynep", "Bilgiyi farklı bir kaynakla doğruladığı için"], ["Ali", "Tek kaynak kullanmak yeterli olduğu için"]], "C", "orta", "Tip2d", "görselli + görüş değerlendirme + sütunlu", "konuşma", f"gorseller/{T}_04.svg", "c",
           "Bilgiler birden fazla güvenilir kaynakla karşılaştırılarak doğrulanır.", "Zeynep bulduğu bilgiyi ikinci bir kaynakla kontrol etmektedir; bu doğrulamadır. Ali ise tek kaynakla yetinmektedir. Cevap C.",
           {"A": "Hızlı olmak doğruluğu göstermez.", "B": "Ansiklopediler her zaman en yeni bilgiyi içermez.", "D": "Tek kaynak yanlış bilgi içerebilir."}, sutun=["Öğrenci", "Neden"], cizim=cz("görüş", "Ali ve Zeynep (V14)")))

G[f"{T}_05"] = vv("V18", bant={0: "Can", 1: "Elif", 2: ["İnternet sitesinde Suriye'nin", "başkenti Şam yazıyor."], 3: ["Ansiklopedide de", "Şam yazıyor."]})
S.append(Q("Görselde Can ve Elif'in kütüphanede yaptığı bir konuşma verilmiştir.\n\nCan ve Elif'in bu konuşmada bilgi toplamanın hangi aşamasını gerçekleştirdikleri söylenebilir?",
           ["Bilgiyi doğrulama", "Kaynakları belirleme", "Bilgiyi kaydetme", "Araştırma konusunu seçme"], "A", "orta", "Tip4c", "görselli + bağlam", "konuşma", f"gorseller/{T}_05.svg", "c",
           "Aynı bilginin farklı kaynaklarda aynı olması bilginin doğru olduğunu destekler.", "Can bilgiyi internet sitesinde, Elif ise ansiklopedide aramış; iki kaynakta da aynı bilgiyi bulmuşlardır. Bu, bilgiyi doğrulamadır. Cevap A.",
           {"B": "Kaynaklar zaten belirlenmiş ve kullanılmaktadır.", "C": "Bilgiyi bir yere yazmamışlardır.", "D": "Konu zaten seçilmiştir."}, cizim=cz("sahne", "Kütüphanede doğrulama (V18)")))

G[f"{T}_06"] = harita("V20", isaret=N3, bant={0: "Güney ve doğu komşularımız"})
S.append(Q("Haritada Türkiye'nin güneyinde ve doğusunda yer alan komşu ülkeler numaralandırılmıştır.\n\nBaşkenti Bağdat olan ülkenin numarası ve bu ülkenin adı aşağıdakilerin hangisinde birlikte verilmiştir?",
           [["1", "Suriye"], ["2", "Irak"], ["3", "İran"], ["2", "Suriye"]], "B", "orta", "Tip4a", "görselli + harita + sütunlu", "harita", f"gorseller/{T}_06.svg", "b",
           "Irak'ın başkenti Bağdat, Suriye'nin Şam, İran'ın Tahran'dır.", "1 numara Akdeniz kıyısındaki Suriye, 2 numara ortadaki Irak, 3 numara doğudaki İran'dır. Başkenti Bağdat olan ülke Irak'tır. Cevap B.",
           {"A": "Suriye'nin başkenti Şam'dır.", "C": "İran'ın başkenti Tahran'dır.", "D": "2 numaralı ülke Irak'tır."}, sutun=["Numara", "Ülke"], cizim=cz("harita", "Güney komşuları (V20)")))

G[f"{T}_07"] = harita("V01", bant={0: "Türkiye ve kara sınırı komşuları"})
S.append(Q("Haritada Türkiye ve kara sınırı komşuları gösterilmiştir.\n\nHaritaya göre aşağıdakilerden hangisi doğrudur?",
           ["Yunanistan, Türkiye'nin doğusunda yer alır.", "Gürcistan'ın Akdeniz'e kıyısı vardır.", "Bulgaristan ile İran arasında kara sınırı vardır.", "Suriye ve Irak, Türkiye'nin güneyinde yer alır."], "D", "orta", "Tip4d", "görselli + yargı", "harita", f"gorseller/{T}_07.svg", "b",
           "Haritalar komşu ülkelerin yönünü ve kıyılarını gösterir.", "Suriye (bej) ve Irak (turuncu) Türkiye'nin güneyinde yer alır. Yunanistan batıdadır, Gürcistan Karadeniz kıyısındadır, Bulgaristan ile İran birbirinden çok uzaktır. Cevap D.",
           {"A": "Yunanistan batıdadır.", "B": "Gürcistan Karadeniz kıyısındadır.", "C": "İki ülke arasında Türkiye vardır."}, cizim=cz("harita", "Türkiye ve komşuları (V01)")))

G[f"{T}_08"] = sutun_grafik("Bilgiyi doğrulamak için seçilen kaynak", ["Ansiklopedi", "Atlas", "Resmî site", "Sosyal medya"], [12, 8, 16, 4], eksen="Öğrenci sayısı", ymax=18, adim=2)
S.append(Q("Bir okuldaki 40 öğrenciye \"Komşu bir ülkeyle ilgili bulduğunuz bilgiyi doğrulamak için hangi kaynağa bakarsınız?\" sorusu sorulmuştur. Her öğrenci bir kaynak seçmiştir. Sonuçlar grafikte verilmiştir.\n\nGrafiğe göre güvenilirliği kesin olmayan bir kaynağı seçen öğrenci sayısı ile resmî siteyi seçen öğrenci sayısı arasındaki fark kaçtır?",
           ["4", "8", "12", "16"], "C", "zor", "Tip5c", "grafikli + işlem", "grafik", f"gorseller/{T}_08.svg", "c",
           "Sosyal medya paylaşımlarının yazarı ve doğruluğu çoğu zaman belli değildir.", "Güvenilirliği kesin olmayan kaynak sosyal medyadır (4 öğrenci). Resmî siteyi 16 öğrenci seçmiştir. 16 − 4 = 12. Cevap C.",
           {"A": "Bu, yalnızca sosyal medyayı seçenlerin sayısıdır.", "B": "Bu, atlası seçenlerin sayısıdır.", "D": "Bu, resmî siteyi seçenlerin sayısıdır."}, cizim=cz("sütun grafiği", "12-8-16-4", "kod (svg)")))

G[f"{T}_09"] = karsilastir(("Ece'nin kaydı", ["Ülke: Ermenistan", "Başkent: Erivan", "Denize kıyısı: Yok", "Kaynak: Okul atlası (2025)"]), ("Kaan'ın kaydı", ["Ülke: Ermenistan", "Başkent: Erivan", "Denize kıyısı: Yok"]))
S.append(Q("Görselde Ece ve Kaan'ın Ermenistan hakkında topladıkları bilgileri kaydettikleri notlar verilmiştir.\n\nKaan'ın kaydında eksik olan bilgi ve bu bilginin neden gerekli olduğu aşağıdakilerin hangisinde birlikte verilmiştir?",
           [["Ülkenin adı", "Hangi ülkenin araştırıldığını gösterdiği için"], ["Bilginin kaynağı", "Bilginin nereden alındığını ve kontrol edilebileceğini gösterdiği için"], ["Başkent", "Ülkenin yönetim merkezini gösterdiği için"], ["Denize kıyısı", "Ülkenin konumunu gösterdiği için"]], "B", "orta", "Tip3d", "görselli + karşılaştırma + sütunlu", "şema", f"gorseller/{T}_09.svg", "ç",
           "Kaydedilen bilginin kaynağı da yazılır.", "İki kayıt karşılaştırıldığında Kaan'ın kaydında kaynak satırının olmadığı görülür. Kaynak, bilginin nereden alındığını gösterir ve gerektiğinde tekrar kontrol edilmesini sağlar. Cevap B.",
           {"A": "Kaan ülkenin adını yazmıştır.", "C": "Kaan başkenti yazmıştır.", "D": "Kaan denize kıyı bilgisini yazmıştır."}, sutun=["Eksik bilgi", "Neden gerekli?"], cizim=cz("karşılaştırma", "İki kayıt", "kod (svg)")))

S.append(Q("Bir öğrenci, okul atlasını kullanarak komşu ülkeler hakkında bilgi toplamak istemektedir. Öğrencinin aradığı bilgiler şunlardır:\n\nI. Yunanistan'ın başkenti\nII. Irak'ın hangi ülkelerle komşu olduğu\nIII. Gürcistan'da bir ailenin dün akşam ne yediği\n\nBu bilgilerden hangileri atlasta bulunabilir?",
           ["I ve II", "Yalnız I", "Yalnız III", "I, II ve III"], "A", "kolay", "Tip1", "öncüllü + bağlam", "metin", None, "a",
           "Atlaslarda ülkelerin konumu, başkentleri ve komşuları yer alır.", "Atlasta başkentler (I) ve ülkelerin komşuları (II) gösterilir. Bir ailenin ne yediği (III) atlasta yer almaz; bu ancak o aileyle konuşularak öğrenilebilir. Cevap A.",
           {"B": "II de atlasta bulunabilir.", "C": "III atlasta bulunamaz.", "D": "III atlasta bulunamaz."}))

S.append(Q("Bilgi toplama sürecinin bir aşaması, aranan bilgiye kaynak içinden ulaşmaktır.\n\nAşağıdakilerden hangisi bu aşamaya, yani bilgiyi bulmaya örnektir?",
           ["Araştırmaya başlamadan önce kütüphaneye gidip gitmemeye karar vermek", "Kaydedilen bilgilerin altına kullanılan kaynakların adını ve tarihini yazmak", "Bulunan bilgiyi bir arkadaşının kullandığı başka bir kaynakla karşılaştırmak", "Ansiklopedinin içindekiler bölümünden Yunanistan maddesini bulup okumak"], "D", "orta", "Tip3c", "uzun şıklı + bağlam", "metin", None, "b",
           "Bilgiyi bulma aşamasında kaynak içinde aranan bilgiye ulaşılır.", "Ansiklopedide ilgili maddeyi bulup okumak, bilgiyi bulmadır. Diğer seçenekler kaynak belirleme, kaydetme ve doğrulama aşamalarına örnektir. Cevap D.",
           {"A": "Bu, kaynak belirleme aşamasıdır.", "B": "Bu, kaydetme aşamasıdır.", "C": "Bu, doğrulama aşamasıdır."}))

S.append(Q("Nehir, 2010 yılında basılmış bir ansiklopedide Bulgaristan'ın para biriminin \"leva\" olduğunu okumuştur. Daha sonra Bulgaristan'ın resmî internet sitesinde ülkenin 2026 yılından itibaren \"avro\" kullandığını görmüştür.\n\nNehir'in yaşadığı durumdan çıkarılabilecek en doğru sonuç aşağıdakilerden hangisidir?",
           ["Ansiklopediler hiçbir zaman kullanılmamalıdır.", "İnternet sitelerindeki her bilgi doğrudur.", "Bilginin güncel olup olmadığı kaynağın tarihine bakılarak kontrol edilmelidir.", "Para birimi gibi bilgiler hiçbir zaman değişmez."], "C", "orta", "Tip3j", "bağlam + sonuç çıkarma", "metin", None, "c",
           "Bazı bilgiler zamanla değişir; bu nedenle kaynakların tarihi kontrol edilir.", "Ansiklopedi basıldığında doğru olan bilgi zamanla değişmiştir. Güncel resmî kaynak yeni bilgiyi vermektedir. Bu durum, kaynağın tarihine bakılması gerektiğini gösterir. Cevap C.",
           {"A": "Ansiklopediler değişmeyen bilgiler için güvenilirdir.", "B": "Her internet sitesi güvenilir değildir; burada güvenilen resmî sitedir.", "D": "Bulgaristan'ın para birimi değişmiştir."}))

S.append(Q("Arda, komşu ülkeler hakkında bir araştırma yapmıştır. Arda'nın yaptığı işler karışık olarak verilmiştir:\n\nK. Bilgileri tabloya yazdı.\nL. Atlas ve ansiklopedi kullanmaya karar verdi.\nM. Bulduğu başkent bilgilerini ansiklopediden kontrol etti.\nN. Atlasta ülkelerin başkentlerini buldu.\n\nArda'nın yaptığı işlerin doğru sıralaması aşağıdakilerden hangisidir?",
           ["L, N, M, K", "N, L, K, M", "L, M, N, K", "K, N, M, L"], "A", "orta", "Tip3i", "sıralama + bağlam", "metin", None, "a",
           "Bilgi toplama sırası: kaynak belirleme, bulma, doğrulama, kaydetme.", "Önce kaynaklar belirlenir (L), sonra bilgi bulunur (N), ardından doğrulanır (M) ve en son kaydedilir (K). Cevap A.",
           {"B": "Kaynak belirlenmeden bilgi bulunamaz.", "C": "Bulunmayan bilgi doğrulanamaz.", "D": "Kaydetme en son yapılır."}))

S.append(Q("Hasan, bir sosyal medya paylaşımında \"Suriye'nin denize kıyısı yoktur.\" yazdığını görmüştür. Paylaşımı yapan kişinin kim olduğu belli değildir.\n\nHasan'ın bu bilgiyle ilgili yapması gereken en doğru davranış aşağıdakilerden hangisidir?",
           ["Bilgiyi hemen defterine yazıp kaynak olarak paylaşımı göstermek", "Bilgiyi atlas gibi güvenilir bir kaynaktan kontrol etmek", "Paylaşımı arkadaşlarıyla paylaşarak bilgiyi yaymak", "Paylaşımın altındaki yorumların sayısına bakarak karar vermek"], "B", "kolay", "Tip3h", "bağlam + karar", "metin", None, "c",
           "Yazarı belli olmayan bilgiler güvenilir kaynaklardan kontrol edilmelidir.", "Paylaşımın yazarı belli değildir; bilgi güvenilir bir kaynakla doğrulanmalıdır. Atlasa bakan Hasan, Suriye'nin Akdeniz'e kıyısı olduğunu ve paylaşımın yanlış olduğunu görür. Cevap B.",
           {"A": "Doğrulanmamış bilgi kaydedilmemelidir.", "C": "Yanlış bilgi yayılmamalıdır.", "D": "Yorum sayısı bilginin doğruluğunu göstermez."}))

yaz_set(KAZ, T, BAS + "Test 03", OC, S, G)
