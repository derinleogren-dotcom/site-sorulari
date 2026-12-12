from s7_1_1_ortak import *
G = {}; S = []; T = "O3"

G[f"{T}_01"] = v04(["1", "2", "3", "4"], fs=44)
S.append(OQ("Görselde okul gazetesi için haber hazırlayan bir grup gösterilmiştir. Balonlar 1'den 4'e kadar numaralandırılmıştır.\n\nAşağıdaki soruları cevaplayınız.",
            [("a", "Numaralı balonların her birine, grup çalışmasında olumlu iletişime örnek olacak birer cümle yazınız. DÖRT cümle de birbirinden farklı olmalıdır.", "Her uygun cümle 3 puan: \"Herkes sırayla fikrini söylesin.\", \"Senin önerin çok iyi, not alalım.\", \"Anlamadığım bir yer var, tekrar anlatır mısın?\", \"Görevleri birlikte paylaştıralım.\" Aynı anlamdaki ikinci cümle ya da suçlayıcı cümle puan almaz.", 12, "d"),
             ("b", "Grup çalışmasında olumlu iletişimin bir yararını yazınız.", "Uygun bir yarar: görev paylaşımı kolaylaşır, herkesin fikri değerlendirilir, anlaşmazlık azalır, iş daha verimli biter (4).", 4, "d")],
            "kolay", "K7", f"gorseller/{T}_01.svg", "konuşma", "Grup çalışmasında olumlu iletişim iş birliğini güçlendirir.", "", cizim=cz("sahne + balonlar", "Grup çalışması (V04)")))

G[f"{T}_02"] = vv("V05", isaret=N(4), bant={0: "Can", 1: "Defne", 2: "Emre", 3: "Zeynep"})
S.append(OQ("Görselde dört öğrencinin, bir arkadaşları kendileriyle konuşurken takındığı duruşlar verilmiştir.\n\nAşağıdaki soruları cevaplayınız.",
            [("a", "Can'ın duruşunun olumlu beden dili örneği olduğunu görselden İKİ ipucuyla açıklayınız.", "Her ipucu 3 puan: karşısındakine dönük durması, dik ve sakin duruşu, kollarını rahat bırakması, yüzünü karşıya çevirmesi.", 6, "d"),
             ("b", "Defne'nin ve Zeynep'in duruşlarının, konuşan arkadaşlarına neler hissettirebileceğini ayrı ayrı yazınız.", "Defne (4): sırtını döndüğü için arkadaşı önemsenmediğini, dinlenmediğini hissedebilir. Zeynep (4): başka yere baktığı için arkadaşı ilgisizlik, dikkatinin başka yerde olduğu duygusunu yaşayabilir.", 8, "d")],
            "orta", "K15", f"gorseller/{T}_02.svg", "resim", "Beden dili sözlerden bağımsız mesajlar verir.", "", cizim=cz("kartlar", "Beden dili (V05)")))

G[f"{T}_03"] = v08("Merhaba Zeynep, nasılsın?", "Sen hep yanlış yapıyorsun!", isaret=N(2))
S.append(OQ("Görselin 2. panelinde Emre, ödevde hata yapan arkadaşı Can'a balondaki sözü söylemiştir. Ben dilinde kişi; kendi duygusunu, bu duyguya yol açan durumu ve isteğini suçlamadan anlatır.\n\nAşağıdaki soruları cevaplayınız.",
            [("a", "Emre'nin sözünü ben dilinin üç öğesini (duygu, durum, istek) içerecek biçimde yeniden yazınız.", "Örnek: \"Ödevde hata olunca endişeleniyorum, birlikte kontrol edebilir miyiz?\" Duygu (3), durum (3), istek (4). Suçlama içeren cevap en fazla 3 puan alır.", 10, "d"),
             ("b", "Emre'nin kullandığı sen dilinin iletişime olası bir etkisini yazınız.", "Can kendini suçlanmış hisseder, savunmaya geçer, tartışma çıkar, arkadaşlık zedelenir (4).", 4, "d")],
            "zor", "K17", f"gorseller/{T}_03.svg", "konuşma", "Ben dili suçlamadan duyguyu ve isteği anlatır.", "", cizim=cz("iki panel + balonlar", "Ben dili (V08)")))

G[f"{T}_04"] = v11(["Sunum hazır mı?", "Evet, akşam atarım.", "Yeni gelen çocukla dalga geçelim!", "Neden?", "Fotoğrafını da gruba atarım!"], isaret=N(5))
S.append(OQ("Görselde Arda'nın bir sınıf arkadaşıyla mesajlaşması gösterilmiştir. Beyaz balonlar arkadaşının, yeşil balonlar Arda'nın mesajlarıdır.\n\nAşağıdaki soruları cevaplayınız.",
            [("a", "Sanal ortamda saygılı iletişim kurallarına aykırı olan mesajların numaralarını yazınız ve gerekçelendiriniz.\nSeçimim: ______  Gerekçem: ______", "3 ve 5 (her biri 2 puan). 3: bir arkadaşla alay etmeyi önermektedir (2). 5: bir kişinin fotoğrafını izinsiz paylaşmayı önermektedir (2). Kurallara uygun bir mesaj da seçilmişse 2 puan düşülür.", 8, "d"),
             ("b", "Arda'nın 5 numaralı mesaja verebileceği uygun bir cevap yazınız.", "Alaya ya da izinsiz paylaşıma karşı çıkan saygılı bir cevap (en az birine karşı çıkmak yeterlidir): \"Bunu yapma, izni olmadan fotoğrafını paylaşmak onu üzer. Onu tanımaya çalışalım.\" (6). Karşı çıkıp gerekçe yazmayan cevap 3 puan alır.", 6, "d")],
            "orta", "K4", f"gorseller/{T}_04.svg", "ekran", "Sanal ortamda da başkalarının haklarına saygı gösterilir.", "", cizim=cz("telefon ekranı", "Mesajlaşma (V11)")))

G[f"{T}_05"] = tablo_svg(["Kaynak", "Güvenilir mi?", "Gerekçe"], [["Bakanlığın resmî internet sitesi", "", ""], ["Yazarı belirsiz bir blog", "", ""], ["Ansiklopedi", "", ""]], genis=[390, 200, 330], ust="Selin'in kaynak tablosu")
S.append(OQ("Aşağıdaki metni okuyunuz.\n\n\"Selin, ödevinde üç kaynak kullanmıştır. Bakanlığın resmî internet sitesindeki bilginin tarihi ve kurum adı bellidir. Yazarı belli olmayan bir blogdaki bilginin tarihi de yazmamaktadır. Ansiklopedideki bilgi ise uzmanlar tarafından yazılmış ve yayınevi tarafından kontrol edilmiştir.\"\n\nAşağıdaki soruları cevaplayınız.",
            [("a", "Metindeki bilgilere göre tabloyu doldurunuz.", "Resmî site: Evet, kurum ve tarih belli (4). Blog: Hayır ya da \"belirsiz, emin olamayız\"; yazar ve tarih belli değil (4). Ansiklopedi: Evet, uzmanlarca yazılmış ve kontrol edilmiş (4). Her satırda karar 2, gerekçe 2 puan.", 12, "ç"),
             ("b", "Selin, blogdaki bilgiyi kullanmak isterse önce ne yapmalıdır?", "Bilgiyi güvenilir kaynaklarla (resmî site, ansiklopedi) karşılaştırarak doğrulamalıdır (2).", 2, "ç")],
            "kolay", "K3", f"gorseller/{T}_05.svg", "tablo", "Kaynakların güvenilirliği yazar, tarih ve kurum bilgisiyle değerlendirilir.", "", cizim=cz("tablo", "Kaynak tablosu", "kod (svg)")))

G[f"{T}_06"] = tablo_svg(["Kavram", "Örnek"], [["Empati", "Kamyon sesi yüzünden konuşulanı duyamamak"], ["Gürültü", "Arkadaşının üzüldüğünü anlayıp onu teselli etmek"], ["Geri bildirim", "Öğretmenin sorusuna öğrencinin cevap vermesi"]], genis=[230, 640], ust="Ali'nin kavram tablosu")
S.append(OQ("Ali, iletişimle ilgili bazı kavramlar ve örneklerden bir tablo hazırlamıştır. Ancak iki satırdaki örnekleri yanlış kavramlara yazmıştır.\n\nAşağıdaki soruları cevaplayınız.",
            [("a", "Hangi iki satırdaki örnekler yer değiştirmelidir? Gerekçenizle açıklayınız.", "Empati ve Gürültü satırları (4). Arkadaşını anlayıp teselli etmek empatidir; kamyon sesi yüzünden duyamamak gürültüdür (4).", 8, "c"),
             ("b", "Tabloya \"Önyargı\" kavramı için bir örnek yazınız.", "Bir kişi ya da grup hakkında tanımadan, önceden olumsuz yargıya varan bir örnek (6); yalnızca tanım yazan cevap 3 puan alır: \"Yeni gelen öğrencinin başka şehirden geldiği için kendileriyle anlaşamayacağını düşünmek.\" (6).", 6, "a")],
            "orta", "K1", f"gorseller/{T}_06.svg", "tablo", "Kavramlar uygun örneklerle eşleştirilir.", "", cizim=cz("tablo", "Kavram tablosu", "kod (svg)")))

S.append(OQ("Öğretmen, sosyal medyanın iletişime etkisini sormuştur. İki öğrencinin yorumu şöyledir:\n\nKaan: \"Sosyal medya bilinçli kullanılırsa iletişime katkı sağlar; bilinçsiz kullanılırsa zarar verebilir.\"\nNil: \"Sosyal medyanın iletişime hiçbir yararı yoktur.\"\n\nAşağıdaki soruları cevaplayınız.",
            [("a", "Hangi öğrencinin yorumu daha doğrudur?", "Kaan (4).", 4, "d"),
             ("b", "Seçiminizi, sosyal medyanın iletişime bir olumlu ve bir olumsuz etkisinden örnek vererek açıklayınız.", "Olumlu etki (5): uzaktaki akrabalarla görüntülü konuşmak, haberlere hızlı ulaşmak. Olumsuz etki (5): yemekte herkesin telefona bakması, doğrulanmamış bilgilerin hızla yayılması, kişisel bilgilerin tehlikeye girmesi.", 10, "ç")],
            "orta", "K13", None, "metin", "İletişim araçları bilinçli kullanıldığında yararlıdır.", ""))

yaz_set(KAZ, T, BAS + "OYSS 3", OC, S, G, oyss=True)
