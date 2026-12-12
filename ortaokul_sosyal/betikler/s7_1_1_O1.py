from s7_1_1_ortak import *
G = {}; S = []; T = "O1"

G[f"{T}_01"] = vv("V01", isaret=N(2), bant={0: "", 1: ""})
S.append(OQ("Görselin 1. panelinde Zeynep ile Ali yüz yüze konuşmaktadır. 2. panelde Zeynep konuşmaya devam etmektedir.\n\nAşağıdaki soruları cevaplayınız.",
            [("a", "Hangi panelde etkili iletişim engellenmektedir? Görseldeki ipucuyla açıklayınız.", "2. panel (2). Ali Zeynep'e dönük değildir; öne eğilmiş, telefona yönelmiştir. Dikkati başka yerde olduğu için Zeynep'i dinlememektedir (4). Telefonu anmadan Ali'nin Zeynep'e dönük olmadığını ya da ilgisiz durduğunu açıklayan cevap da tam puan alır.", 6, "d"),
             ("b", "2. paneldeki Ali'nin etkili bir dinleyici olması için yapması gereken İKİ davranış yazınız.", "Her uygun davranış 3 puan: telefonu bırakmak, Zeynep'e dönüp göz teması kurmak, başını sallamak, anlamadığı yeri sormak, sözünü kesmeden dinlemek.", 6, "d")],
            "kolay", "K15", f"gorseller/{T}_01.svg", "resim", "Etkin dinleme ilgiyi gösteren davranışlarla olur.", "", cizim=cz("iki panel", "Dinleme (V01)")))

G[f"{T}_02"] = v02("Yarın kütüphanede çalışalım mı?", bant={0: "Alıcı", 1: "Mesaj", 2: "Kanal", 3: "Gönderici", 4: "Geri bildirim"})
S.append(OQ("Can, Emre'nin Defne'ye telefonla mesaj gönderdiği iletişim sürecini şemada göstermiştir. Ancak şemadaki iki öğenin adı yer değiştirmiştir.\n\nAşağıdaki soruları cevaplayınız.",
            [("a", "Yer değiştirmesi gereken iki öğenin adını yazınız ve doğru yerlerini açıklayınız.", "Gönderici ile Alıcı yer değiştirmelidir (2). Mesajı gönderen Emre gönderici (2), mesajı alan Defne alıcıdır (2).", 6, "c"),
             ("b", "Defne'nin bu mesaja verebileceği bir geri bildirim cümlesi yazınız.", "Mesajla ilgili uygun bir cevap: \"Olur, saat 3'te orada olurum.\" ya da \"Yarın işim var, cumartesi çalışalım mı?\" (4).", 4, "d")],
            "orta", "K1", f"gorseller/{T}_02.svg", "şema", "İletişim sürecinde her öğenin bir görevi vardır.", "", cizim=cz("şema", "İletişim süreci (V02)")))

G[f"{T}_03"] = vv("V06", bant={0: "0", 1: "2", 2: "4", 3: "6", 4: "8", 5: "10", 6: "12", 7: "Uzay", 8: "Eski haberleşme", 9: "Hayvanlar", 10: "Spor tarihi", 11: "Müzik"})
S.append(OQ("Grafikte bir sınıftaki öğrencilerin araştırmak istedikleri konular gösterilmiştir. Her öğrenci yalnızca bir konu seçmiştir. Öğretmen, en az 8 öğrencinin seçtiği her konu için bir araştırma grubu kurulacağını söylemiştir.\n\nAşağıdaki soruları cevaplayınız.",
            [("a", "En çok ve en az seçilen konuları yazınız.", "En çok: Uzay (11) (2); en az: Müzik (4) (2).", 4, "a"),
             ("b", "Hangi konular için araştırma grubu kurulacaktır?", "Uzay (11), Eski haberleşme (9), Hayvanlar (8) (her biri 1 puan; üçü birden doğruysa 4).", 4, "a"),
             ("c", "\"Eski haberleşme\" grubunun araştırmada kullanabileceği İKİ araştırma sorusu yazınız.", "Her uygun soru 3 puan; örnek: \"Telefon yokken insanlar uzaktaki yakınlarına nasıl haber gönderirdi?\", \"Telgraf ülkemizde ne zaman kullanılmaya başlandı?\" Konuyla ilgisiz ya da cevabı zaten bilinen soru puan almaz.", 6, "b")],
            "orta", "K10", f"gorseller/{T}_03.svg", "grafik", "Araştırma merak edilen konuyla ve açık sorularla başlar.", "", cizim=cz("sütun grafik", "Araştırma konuları (V06)")))

G[f"{T}_04"] = v12("Bugün toplantıda fikrimi kimse dinlemedi.", "?")
S.append(OQ("Görselde bir ailenin akşam yemeğindeki konuşmasının bir bölümü verilmiştir. Elif'in cevabı soru işaretiyle gösterilmiştir.\n\nAşağıdaki soruları cevaplayınız.",
            [("a", "Elif'in babasıyla empati kurarak söyleyebileceği bir cümle yazınız.", "Babanın duygusunu anlayan ve destek olan bir cümle: \"Fikrin dinlenmeyince üzülmüşsündür babacığım, bize anlatmak ister misin?\" (6). Duyguyu fark etmeyen ya da konuyu değiştiren cevap puan almaz.", 6, "d"),
             ("b", "Aile içi iletişimi güçlendiren İKİ davranış yazınız.", "Her uygun davranış 3 puan: birbirini dinlemek, günün nasıl geçtiğini sormak, kararları birlikte almak, yemekte telefonu bırakmak, teşekkür etmek.", 6, "d")],
            "orta", "K7", f"gorseller/{T}_04.svg", "konuşma", "Empati aile içi iletişimi güçlendirir.", "", cizim=cz("sahne + balonlar", "Aile sofrası (V12)")))

G[f"{T}_05"] = tablo_svg(["Araştırma basamağı", "Cem'in yaptığı"], [["Merak ettiği konu", ""], ["Sorduğu soru", ""], ["Bilgi topladığı kaynaklar", ""], ["Bilgiyi doğrulama yolu", ""]], genis=[360, 480], ust="Cem'in araştırma tablosu")
S.append(OQ("Aşağıdaki metni okuyunuz.\n\n\"Cem, okulunun eski yıllarını merak etti. 'Okulumuz ne zaman kuruldu?' diye sordu. Bu sorunun cevabı için okulun arşivindeki belgeleri inceledi ve emekli bir öğretmenle görüştü. Arşivdeki belgede yazan yıl ile öğretmenin söylediği yılı karşılaştırdı.\"\n\nAşağıdaki soruyu cevaplayınız.",
            [("a", "Metindeki bilgileri tablodaki uygun satırlara yazınız.", "Merak ettiği konu: okulun eski yılları (3). Sorduğu soru: Okulumuz ne zaman kuruldu? (3). Kaynaklar: okul arşivindeki belgeler ve emekli öğretmen (3). Doğrulama: belgedeki yıl ile öğretmenin söylediğini karşılaştırmak (3).", 12, "c")],
            "kolay", "K3", f"gorseller/{T}_05.svg", "tablo", "Araştırma; merak, soru, bilgi toplama ve doğrulama basamaklarından oluşur.", "", cizim=cz("tablo", "Araştırma tablosu", "kod (svg)")))

S.append(OQ("Öğretmen, bilgilerin doğruluğunu nasıl değerlendirebileceğimizi sormuştur. Deniz şöyle cevap vermiştir:\n\nDeniz: \"Bir bilgiyi çok sayıda kişi paylaşmışsa o bilgi kesinlikle doğrudur.\"\n\nAşağıdaki soruları cevaplayınız.",
            [("a", "Deniz'in cevabı doğru mudur? Gerekçenizle açıklayınız.", "Hayır (2). Paylaşım sayısı bilginin doğruluğunu göstermez; yanlış bilgiler de hızla ve çok sayıda kişi tarafından paylaşılabilir (4).", 6, "ç"),
             ("b", "Bir bilginin doğruluğunu değerlendirmek için kullanılabilecek İKİ yol yazınız.", "Her uygun yol 3 puan: kaynağın belli ve güvenilir olup olmadığına bakmak, farklı güvenilir kaynaklarla karşılaştırmak, yayım tarihini kontrol etmek, resmî kurumların açıklamalarına bakmak, konunun uzmanına sormak.", 6, "ç")],
            "orta", "K2", None, "metin", "Bilginin doğruluğu kaynak ve karşılaştırmayla değerlendirilir.", ""))

G[f"{T}_07"] = kartlar([("Kart 1", "Sen hiç beni dinlemiyorsun!", {}), ("Kart 2", "Sözüm kesilince üzülüyorum, sonuna kadar dinler misin?", {}), ("Kart 3", "Sus artık, yeter!", {})], sutun=1, baslik="Sözü kesilen bir öğrencinin söyleyebilecekleri")
S.append(OQ("Kartlarda, konuşurken sözü sürekli kesilen bir öğrencinin söyleyebileceği üç farklı cümle verilmiştir.\n\nAşağıdaki soruları cevaplayınız.",
            [("a", "Hangi kart olumlu iletişime en uygun örnektir? Seçiminizi gerekçelendiriniz.\nSeçimim: ______  Gerekçem: ______", "Kart 2 (2). Öğrenci karşısındakini suçlamadan kendi duygusunu (üzüntü) anlatmış ve isteğini kibarca belirtmiştir; ben dili kullanmıştır (4).", 6, "d"),
             ("b", "Kart 3'teki cümleyi ben diliyle yeniden yazınız.", "Duygu (3) ve istek (3) içeren, suçlamayan bir cümle: \"Aynı anda konuşunca kendimi duyuramıyorum, biraz beni dinler misin?\" Yalnızca duygu ya da yalnızca istek içeren cevap 3 puan alır; Kart 2'yi aynen yazan cevap 2 puan alır; suçlama içeren cevap puan almaz.", 6, "d")],
            "orta", "K4", f"gorseller/{T}_07.svg", "kart", "Ben dili suçlamadan duyguyu anlatır.", "", cizim=cz("kartlar", "Üç cümle", "kod (svg)")))

S.append(OQ("Aşağıda bir iletişim sorunu ve çözümü model olarak verilmiştir.\n\nModel: Durum: Grup toplantısında herkes aynı anda konuşuyor. · Sorun: Kimse kimseyi duyamıyor. · Çözüm: Söz alma sırası belirlemek.\n\nAşağıdaki soruyu cevaplayınız.",
            [("a", "Siz de modele uygun olarak, okulda ya da ailede yaşanabilecek İKİ farklı iletişim sorunu için \"Durum · Sorun · Çözüm\" yazınız. Modeldeki durumu kullanmayınız.", "Her şema 8 puan: durum (2), sorun (3), çözüm (3). Örnek: Durum: Arkadaşı konuşurken telefona bakmak · Sorun: Arkadaşı dinlenmediğini düşünüp kırılıyor · Çözüm: Telefonu bırakıp göz teması kurmak. Durum: Kardeşler bilgisayar için tartışıyor · Sorun: Bağırarak konuşuyorlar · Çözüm: Sakinleşip sıra belirlemek. Çözümü olumlu iletişimle ilgisiz olan şemada çözüm puanı verilmez; modeldeki durumu kullanan şema puan almaz.", 16, "d")],
            "zor", "K18", None, "metin", "İletişim sorunları olumlu iletişim yollarıyla çözülebilir.", ""))

yaz_set(KAZ, T, BAS + "OYSS 1", OC, S, G, oyss=True)
