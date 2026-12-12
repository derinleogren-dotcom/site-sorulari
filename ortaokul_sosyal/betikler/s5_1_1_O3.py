from s5_1_1_ortak import *
G = {}; S = []; T = "O3"

G[f"{T}_01"] = vv("V08", bant={0: "Öğretmen", 1: "Elif", 2: "Can", 3: "Zeynep"})
S.append(OQ("Görselde okulun kütüphane kulübü toplantısı verilmiştir. Kulübün bir danışman öğretmeni, bir kitap görevlisi ve üyeleri vardır.\n\nAşağıdaki soruları cevaplayınız.",
            [("a", "Kulübün kitap görevlisi kimdir? Görselde onu işaretleyiniz ve hangi ipucundan anladığınızı yazınız.", "Zeynep (2). Yanındaki kitap yığını / kitapları taşıyor olması (3).", 5, "a"),
             ("b", "Danışman öğretmenin kulüpteki rolünü ve bir sorumluluğunu yazınız.", "Kulübü yönlendiren danışman (2); etkinlikleri planlamak, üyelere yol göstermek (2).", 4, "a"),
             ("c", "Elif ve Can'ın kulüpteki rolünü yazınız. Kitap görevlisi olmasaydı kulüpte nasıl bir sorun çıkabilirdi?", "Üye (2). Kitapların düzeni, ödünç verilmesi ve takibi aksar; kitaplar kaybolabilir (3).", 5, "c")],
            "orta", "K15", f"gorseller/{T}_01.svg", "resim", "Grup içinde farklı rollerin farklı sorumlulukları vardır.", "", cizim=cz("sahne", "Kütüphane kulübü (V08)")))

G[f"{T}_02"] = vv("V10", bant=V10K)
S.append(OQ("Görselde teneffüste okul bahçesi verilmiştir. Bahçede o gün nöbetçi olan öğretmen ile oyun oynayan öğrenciler bulunmaktadır. Bir süre sonra Can, koşarken düşüp dizini yaralamıştır.\n\nAşağıdaki soruyu cevaplayınız.",
            [("a", "Can'ın yanındaki Emre'nin ne yapması gerektiğini tahmin ediniz.\n\nTahminim: ________\nİpucu: Görseldeki yetişkine bakınız; teneffüste bahçede neden bulunduğunu düşününüz.\nGerekçem: ________", "Tahmin: durumu hemen nöbetçi öğretmene haber vermek (okul idaresine ya da sağlık görevlisine haber vermek, Can'a yardım edip öğretmeni çağırmak da kabul) (4). Gerekçe: teneffüste öğrencilerin güvenliği nöbetçi öğretmenin sorumluluğundadır (4).", 8, "a"),
             ("b", "Nöbetçi öğretmenlik rolü hangi yolla edinilir? Bu rolün İKİ sorumluluğunu yazınız.", "Görevlendirmeyle (okul yönetimince) (2). Bahçeyi gözetmek, kavga ve kazaları önlemek, düzeni sağlamak (2 + 2).", 6, "b")],
            "kolay", "K4", f"gorseller/{T}_02.svg", "resim", "Görevlendirmeyle edinilen rollerin belirli sorumlulukları vardır.", "", cizim=cz("sahne", "Teneffüs ve nöbetçi öğretmen (V10)")))

G[f"{T}_03"] = vv("V16", bant={0: "Öğretmen", 1: "Emre", 2: "Defne", 3: "Can"})
S.append(OQ("Görselde okulun çevre kulübü, parkta bir etkinlik yapmaktadır. Öğretmen işleri yönlendirmekte, Emre fidan dikmekte, Defne çöp toplamakta, Can ise fidanları sulamak için su taşımaktadır.\n\nAşağıdaki tabloyu görsele göre doldurunuz.\n\nKişi | Görevi | Görevin kulübün amacına katkısı",
            [("a", "Öğretmen, Emre, Defne ve Can için tabloyu doldurunuz.", "Öğretmen – yönlendirme, iş bölümü yapma – etkinliğin düzenli yürümesi; Emre – fidan dikme – parkın yeşillenmesi; Defne – çöp toplama – parkın temiz kalması; Can – su taşıma/sulama – fidanın yaşaması. Her satır 3 puan (görev 1,5, katkı 1,5).", 12, "a"),
             ("b", "Kulübün ortak amacını bir cümleyle yazınız.", "Çevreyi korumak, parkı temiz ve yeşil tutmak. 2 puan.", 2, "b")],
            "orta", "K3", f"gorseller/{T}_03.svg", "resim", "Grup üyeleri ortak amaç için iş bölümü yapar.", "", cizim=cz("sahne", "Çevre kulübü parkta (V16)")))

G[f"{T}_04"] = sutun_grafik("Can'ın bir haftada gruplarıyla geçirdiği süre", ["Aile", "Okul", "Futbol takımı", "Kitap kulübü"], [40, 30, 6, 2], eksen="Süre (saat)", ymax=45, adim=5, deger_yaz=True)
S.append(OQ("Grafikte Can'ın bir haftada dâhil olduğu gruplarla geçirdiği süreler verilmiştir.\n\nKural: Haftada 20 saatten fazla zaman geçirilen gruplar \"A\", 5 ile 20 saat arası \"B\", 5 saatten az \"C\" harfiyle kodlanır.\n\nAşağıdaki soruları cevaplayınız.",
            [("a", "Kurala göre Can'ın gruplarını kodlayınız.", "Aile A, okul A, futbol takımı B, kitap kulübü C. Her doğru kod 2 puan.", 8, "a"),
             ("b", "Arda, \"Can kitap kulübünde çok az zaman geçirdiği için oradaki rolü önemsizdir.\" demiştir. Bu görüşe katılıyor musunuz? Gerekçesiyle yazınız.", "Katılmıyorum (2). Bir rolün önemi o grupta geçirilen süreye değil, sorumluluklarına ve gruba katkısına bağlıdır (4).", 6, "b")],
            "orta", "K9", f"gorseller/{T}_04.svg", "grafik", "Kişinin her gruptaki rolü, o grupta geçirdiği süreden bağımsız olarak önemlidir.", "", cizim=cz("sütun grafik", "Gruplarla geçirilen süre", "kod (svg)")))

G[f"{T}_05"] = vv("V14", bant=V14K)
S.append(OQ("Görsel, 5/B sınıfının bu haftaki görev panosudur: Defne'nin görevi bitkileri sulamak (matara), Can'ınki sınıf kitaplığı (kitaplar), Elif'inki kırtasiye malzemesi (kalemlik), Ali'ninki temizlik (sabun).\n\nKural: Her pazartesi görevler değişir. Defne'nin görevi Can'a, Can'ınki Ali'ye, Ali'ninki Elif'e, Elif'inki Defne'ye geçer.\n\nAşağıdaki soruları cevaplayınız.",
            [("a", "Gelecek hafta her öğrencinin görevini yazınız.", "Can – bitkileri sulama, Ali – sınıf kitaplığı, Elif – temizlik, Defne – kırtasiye. Her doğru eşleşme 1,5 puan.", 6, "a"),
             ("b", "Görevler her hafta değişse de bu dört öğrencinin sınıfta değişmeyen rolü nedir? Bir kişinin aynı grupta hem değişen hem değişmeyen rolleri olabileceğini bu örnekle açıklayınız.", "Öğrenci (2). Öğrencilik rolü sürerken haftalık görev rolleri (sulama, temizlik vb.) değişir; aynı grupta kalıcı ve geçici roller birlikte bulunabilir (3).", 5, "b"),
             ("c", "Görevlerin her hafta değiştirilmesinin sınıfa bir yararını yazınız.", "Herkes farklı sorumlulukları öğrenir; iş yükü adil paylaşılır. 3 puan.", 3, "c")],
            "zor", "K10", f"gorseller/{T}_05.svg", "belge", "Görevlendirmeyle edinilen roller dönüşümlü olarak paylaşılabilir.", "", cizim=cz("görev panosu", "Dönüşümlü görevler (V14)")))

S.append(OQ("Aşağıdaki soruyu cevaplayınız.",
            [("a", "Dâhil olduğunuz DÖRT grubu ve her gruptaki rolünüzü yazınız. Ardından bu rollerden İKİSİNİN nasıl edinildiğini (doğuştan, görevlendirmeyle, kendi isteğiyle ya da seçimle) belirtiniz.", "Dört uygun grup-rol çifti (4 × 2 = 8). İki rolün edinilme yolu doğru (2 × 3,5 = 7).", 15, "a")],
            "kolay", "K7", None, "metin", "Herkes birçok gruba dâhildir ve her grupta bir rolü vardır.", ""))

G[f"{T}_07"] = tablo_svg(["Grup", "Rol", "Sorumluluk"], [["Aile", "Abla", "Kardeşine ödevinde yardım etmek"], ["Okul korosu", "Solist", "Takımın kalesini korumak"], ["Çevre kulübü", "Üye", "Kulüp toplantılarına katılmak"], ["Sınıf", "Nöbetçi öğrenci", "Maçta hakemle konuşmak"]], genis=[260, 270, 470], ust="Defne'nin rol tablosu")
S.append(OQ("Defne, dâhil olduğu gruplardaki rollerini ve sorumluluklarını tabloya yazmıştır. Öğretmeni iki satırda sorumluluğun role uymadığını söylemiştir.\n\nAşağıdaki soruları cevaplayınız.",
            [("a", "Hatalı iki satırı belirleyiniz ve bu satırlara role uygun birer sorumluluk yazınız.", "Okul korosu – solist: şarkının solo bölümünü seslendirmek (5). Sınıf – nöbetçi öğrenci: sınıfın düzenini ve temizliğini sağlamak, tahtayı silmek (5). Satırı bulma 2, düzeltme 3 puan.", 10, "a"),
             ("b", "Tablodaki hatalı sorumluluklar aslında hangi grupta hangi role aittir?", "Futbol takımında: kalenin korunması kaleciye (2,5), hakemle konuşmak kaptana aittir (2,5).", 5, "b")],
            "orta", "K1", f"gorseller/{T}_07.svg", "tablo", "Her rolün sorumlulukları o rolün grubundaki yerine uygundur.", "", cizim=cz("tablo", "Hatalı sorumluluk tablosu", "kod (svg)")))

yaz_set(KAZ, T, BAS + "OYSS 3", OC, S, G, oyss=True)
