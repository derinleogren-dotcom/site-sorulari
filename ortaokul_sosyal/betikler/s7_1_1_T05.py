from s7_1_1_ortak import *
G = {}; S = []; T = "T05"

G[f"{T}_01"] = v02("Saat 4'te kütüphanede buluşalım mı?", bant={0: "Gönderici", 1: "Mesaj", 2: "Kanal", 3: "Alıcı", 4: "?"})
S.append(Q("Şemada iletişim sürecinin öğeleri gösterilmiştir. Emre, Defne'ye telefonla balondaki mesajı göndermiş; Defne de \"Tamam, 4'te orada olurum.\" diye cevap vermiştir. Bir öğenin adı soru işaretiyle gösterilmiştir.\n\nSoru işaretli yere aşağıdakilerden hangisi yazılmalıdır?",
           ["Geri bildirim", "Gürültü", "Önyargı", "Kanal"], "A", "orta", "Tip3e", "görselli + tamamlama", "şema", f"gorseller/{T}_01.svg", "c",
           "Alıcının mesaja verdiği cevap geri bildirimdir.", "Defne'nin Emre'ye verdiği cevap, alıcının mesaja tepkisidir; buna geri bildirim denir. Cevap A.",
           {"B": "Gürültü bir iletişim engelidir; süreçte bir öğe değildir.", "C": "Önyargı bir iletişim engelidir.", "D": "Kanal şemada telefon olarak ayrıca gösterilmiştir."}, cizim=cz("şema", "İletişim süreci (V02)")))

G[f"{T}_02"] = v04(["Postanelerin tarihini merak ediyorum.", "Kütüphaneden kitap bulalım.", "Bilgileri ansiklopediyle karşılaştıralım.", "Mektuplar kaç günde ulaşırdı?"])
S.append(Q("Görselde \"Geçmişte haberleşme\" konusunu araştıran bir grubun üyelerinin söyledikleri verilmiştir.\n\nHangi öğrencinin sözü, topladıkları bilgilerin doğruluğunu değerlendirmeye yöneliktir?",
           ["Emre", "Ali", "Zeynep", "Elif"], "A", "orta", "Tip2b", "görselli + eşleştirme", "konuşma", f"gorseller/{T}_02.svg", "ç",
           "Bilgiler farklı kaynaklarla karşılaştırılarak doğrulanır.", "Emre, bulunan bilgilerin ansiklopediyle karşılaştırılmasını önermektedir; bu, bilgilerin doğruluğunu değerlendirmektir. Cevap A.",
           {"B": "Ali merak ettiği konuyu belirtmiştir.", "C": "Zeynep bilgi toplamak için bir kaynak önermiştir.", "D": "Elif bir araştırma sorusu sormuştur."}, cizim=cz("sahne + balonlar", "Araştırma grubu (V04)")))

G[f"{T}_03"] = v09(isaret=N(4))
S.append(Q("Görselde bir kulüp toplantısı gösterilmiştir. Öğretmen, okul gazetesi çıkaracaklarını söylemiş ve öğrencilerden konuyla ilgili sorularını sormalarını istemiştir. Öğrenciler şunları söylemiştir:\n\nAli: \"Toplantı ne zaman bitecek?\"\nDefne: \"Gazetede hangi konulara yer vereceğiz?\"\nEmre: \"Teneffüs ne zaman?\"\nElif: \"Bu kulüp gereksiz bence.\"\n\nHangi öğrenci konuyla ilgili ve bilgi edinmeye yönelik bir soru sormuştur?",
           ["Defne", "Ali", "Emre", "Elif"], "A", "kolay", "Tip3h", "görselli + uygulama", "resim", f"gorseller/{T}_03.svg", "b",
           "Konuyla ilgili sorular bilgi edinmeyi sağlar.", "Defne'nin sorusu okul gazetesiyle ilgilidir ve yeni bilgi edinmeye yöneliktir. Cevap A.",
           {"B": "Ali'nin sorusu gazete konusuyla ilgili değildir.", "C": "Emre'nin sorusu konuyla ilgili değildir.", "D": "Elif soru sormamış, olumsuz bir yargı bildirmiştir."}, cizim=cz("sahne", "Kulüp toplantısı (V09)")))

G[f"{T}_04"] = v11(["Yarın sinemaya gelir misin?", "Tamam.", "Bana kızdın mı?", "Hayır, kısa yazdım :)", "Peki, yarın görüşürüz!"], isaret=N(5))
S.append(Q("Görselde Can ile arkadaşı arasındaki mesajlaşma gösterilmiştir. Beyaz balonlar arkadaşının, yeşil balonlar Can'ın mesajlarıdır.\n\nBu mesajlaşmadan çıkarılabilecek en uygun sonuç aşağıdakilerden hangisidir?",
           ["Yazılı mesajlarda ses tonu ve yüz ifadesi görülmediği için mesajlar yanlış anlaşılabilir.", "Mesajlaşmada kısa cevap vermek her zaman en doğru yoldur.", "Arkadaşlar yalnızca yüz yüze görüştüklerinde anlaşabilir.", "Yazılı iletişimde yanlış anlaşılma hiç yaşanmaz."], "A", "orta", "Tip2c", "görselli + çıkarım", "ekran", f"gorseller/{T}_04.svg", "d",
           "Yazılı iletişimde sözsüz ipuçları eksiktir.", "Can'ın \"Tamam.\" cevabı kısa olduğu için arkadaşı onun kızdığını düşünmüştür. Bu, yazılı mesajların yanlış anlaşılabileceğini gösterir. Cevap A.",
           {"B": "Kısa cevap burada yanlış anlaşılmaya yol açmıştır.", "C": "Mesajlaşmada da sonunda anlaşmışlardır.", "D": "Mesajlaşmada yanlış anlaşılma yaşanmıştır."}, cizim=cz("telefon ekranı", "Mesajlaşma (V11)")))

G[f"{T}_05"] = karsilastir(("Olumlu iletişim", ["1. Teşekkür etmek", "2. Sözünü kesmek", "3. Göz teması kurmak"]), ("Olumsuz iletişim", ["4. Alay etmek", "5. Bağırmak", "6. Suçlamak"]))
S.append(Q("Bir öğrenci bazı davranışları olumlu ve olumsuz iletişim örnekleri olarak gruplandırmıştır. Ancak bir davranışı yanlış gruba yazmıştır.\n\nYanlış gruba yazılan davranış hangi numaralıdır?",
           ["2", "3", "4", "6"], "A", "kolay", "Tip2a", "görselli + hata bulma", "tablo", f"gorseller/{T}_05.svg", "d",
           "Söz kesmek iletişimi bozan bir davranıştır.", "Konuşanın sözünü kesmek olumsuz bir davranıştır; olumlu iletişim grubuna yazılması hatalıdır. Cevap A.",
           {"B": "Göz teması olumlu bir davranıştır.", "C": "Alay etmek olumsuz bir davranıştır.", "D": "Suçlamak olumsuz bir davranıştır."}, cizim=cz("karşılaştırma", "Olumlu/olumsuz iletişim", "kod (svg)")))

G[f"{T}_06"] = tablo_svg(["Kaynak", "Yazarı belli mi?", "Tarihi var mı?", "Resmî kurum mu?"], [["K", "Hayır", "Hayır", "Hayır"], ["L", "Evet", "Evet", "Evet"], ["M", "Hayır", "Evet", "Hayır"], ["N", "Evet", "Hayır", "Hayır"]], genis=[150, 240, 220, 240], ust="İnternette bulunan dört kaynak")
S.append(Q("Bir öğrenci ödevi için internette dört kaynak bulmuş ve bu kaynakları tablodaki ölçütlere göre incelemiştir.\n\nTabloya göre öğrencinin en güvenilir kaynak olarak seçmesi gereken kaynak hangisidir?",
           ["L", "K", "M", "N"], "A", "orta", "Tip5b", "tablolu + karşılaştırma", "tablo", f"gorseller/{T}_06.svg", "ç",
           "Yazarı, tarihi belli olan resmî kaynaklar daha güvenilirdir.", "L kaynağı bütün ölçütleri karşılamaktadır: yazarı belli, tarihi var ve resmî bir kurumdur. Cevap A.",
           {"B": "K hiçbir ölçütü karşılamamaktadır.", "C": "M yalnızca bir ölçütü karşılamaktadır.", "D": "N yalnızca bir ölçütü karşılamaktadır."}, cizim=cz("tablo", "Kaynak değerlendirme", "kod (svg)")))

S.append(Q("Bazı iletişim örnekleri şunlardır:\n\nI. Uzaktaki arkadaşına el sallamak\nII. Kızgın olduğunu kaşlarını çatarak göstermek\nIII. Telefonda annesine ödevini anlatmak\n\nBu örneklerden hangileri sözsüz iletişime örnektir?",
           ["Yalnız I", "Yalnız II", "I ve II", "II ve III"], "C", "orta", "Tip1", "öncüllü + sınıflama", "metin", None, "a",
           "Sözsüz iletişimde jest ve mimikler kullanılır.", "El sallamak (I) ve kaş çatmak (II) söz kullanılmadan yapılan iletişimdir. Telefonda anlatmak (III) sözlü iletişimdir. Cevap C.",
           {"A": "II de sözsüz iletişimdir.", "B": "I de sözsüz iletişimdir.", "D": "III sözlü iletişimdir."}))

S.append(Q("Aşağıdakilerden hangisi aile içinde olumlu iletişimi güçlendiren davranışlardan biri değildir?",
           ["Yemekte herkesin yalnızca kendi telefonuyla ilgilenmesi", "Aile bireylerinin birbirine gününün nasıl geçtiğini sorması", "Ailece alınacak kararların birlikte konuşularak verilmesi", "Akşamları birlikte sohbet etmek için zaman ayrılması"], "A", "kolay", "Tip3a", "olumsuz + bilgi", "metin", None, "d",
           "Birlikte vakit geçirmek ve konuşmak aile iletişimini güçlendirir.", "Herkesin telefonuyla ilgilenmesi aile bireylerinin birbiriyle konuşmasını engeller. Cevap A.",
           {"B": "Birbirine ilgi göstermek iletişimi güçlendirir.", "C": "Birlikte karar almak iletişimi güçlendirir.", "D": "Birlikte sohbet etmek iletişimi güçlendirir."}, kok_tipi="olumsuz"))

G[f"{T}_09"] = balonlar([("Baran", "Sınıf grubunda Kaan'ın komik fotoğrafını paylaşalım, herkes gülsün!", dict(kiz=False, giysi=PAL[0], sac=2))])
S.append(Q("Görselde Baran'ın arkadaşlarına yaptığı bir öneri verilmiştir.\n\nBaran'ın önerisine verilebilecek en uygun cevap aşağıdakilerden hangisidir?",
           ["Kaan'ın izni olmadan fotoğrafını paylaşmak onu üzebilir; paylaşmamalıyız.", "Fotoğrafı paylaşalım ama Kaan'a söylemeyelim.", "Fotoğrafı yalnızca başka sınıfların grubunda paylaşalım.", "Fotoğrafın altına daha komik bir yazı da ekleyelim."], "A", "orta", "Tip3k", "görselli + karar", "konuşma", f"gorseller/{T}_09.svg", "d",
           "Sanal ortamda başkalarının haklarına saygı gösterilir.", "Bir kişinin fotoğrafı izni olmadan paylaşılmamalıdır; bu davranış onu üzebilir ve arkadaşlığa zarar verir. Cevap A.",
           {"B": "Kaan'dan habersiz paylaşmak yine onun hakkını çiğner.", "C": "Hangi grupta olursa olsun izinsiz paylaşım doğru değildir.", "D": "Bu, alay etmeyi artırır."}, cizim=cz("konuşma balonu", "Baran'ın önerisi", "kod (svg)")))

S.append(Q("Dil, insanların duygu ve düşüncelerini birbirine aktarmasını sağlayan en önemli iletişim aracıdır.\n\nBir ülkede insanlar ortak bir dil kullanmasaydı aşağıdakilerden hangisi beklenirdi?",
           ["İnsanların birbiriyle anlaşması zorlaşırdı.", "İnsanlar birbirini daha kolay anlardı.", "Hiçbir yazılı eser ortaya çıkmazdı.", "İnsanlar hiç sözsüz iletişim kurmazdı."], "A", "orta", "Tip3c", "bağlam + varsayım", "metin", None, "d",
           "Ortak dil iletişimi kolaylaştırır.", "Ortak dil olmasaydı insanlar duygu ve düşüncelerini birbirine aktarmakta zorlanırdı. Cevap A.",
           {"B": "Ortak dil olmadan anlaşmak zorlaşır.", "C": "Farklı dillerde yine eser yazılabilirdi.", "D": "Ortak dil olmasa sözsüz iletişim daha çok kullanılabilirdi."}))

S.append(Q("Bir mahallede çocukların parkta top oynaması bazı komşuları rahatsız etmiştir. Muhtar, komşuları ve çocukları bir toplantıya çağırmıştır. Toplantıda herkes sırayla düşüncesini anlatmış, diğerleri dinlemiştir. Sonunda top oyunları için parkın bir bölümü ayrılmış ve saatler belirlenmiştir.\n\nBu olaydan çıkarılabilecek en uygun sonuç aşağıdakilerden hangisidir?",
           ["Sorunlar karşılıklı konuşma ve dinleme yoluyla barışçıl biçimde çözülebilir.", "Mahalledeki bütün sorunlar yalnızca toplantı yapılarak çözülür; başka hiçbir yönteme kesinlikle gerek yoktur.", "Mahalleye ilerleyen yıllarda daha büyük yeni bir park yapılabilir; çünkü toplantıda parkın küçük olduğu anlaşılmıştır.", "Toplantılarda yalnızca muhtarın konuşması yeterlidir; diğer katılımcıların görüşlerini dinlemeye gerek yoktur."], "A", "zor", "Tip3f", "uzun şıklı + çıkarım", "metin", None, "d",
           "Karşılıklı iletişim, ortak çözüm bulmayı sağlar.", "Taraflar birbirini dinleyerek herkesin kabul edeceği bir çözüm bulmuştur. Bu, sorunların iletişimle barışçıl biçimde çözülebileceğini gösterir. Cevap A.",
           {"B": "Toplantı bu sorunda işe yaramıştır; ancak her sorunun yalnızca toplantıyla çözüleceği söylenemez.", "C": "Metinde parkın küçük olduğuna dair bir bilgi yoktur; bu çıkarım metne dayanmaz.", "D": "Metinde herkesin görüşü dinlenmiştir."}))

S.append(Q("Doğruluğu kontrol edilmemiş, yanlış ya da eksik bilgilerin hızla yayılmasına ne ad verilir?",
           ["Bilgi kirliliği", "Empati", "Hoşgörü", "Geri bildirim"], "A", "kolay", "Tip4a", "bağlam + kavram", "metin", None, "ç",
           "Bilgi kirliliği, doğru bilgiye ulaşmayı zorlaştırır.", "Yanlış ya da eksik bilgilerin kontrol edilmeden yayılmasına bilgi kirliliği denir. Cevap A.",
           {"B": "Empati karşısındakini anlamaya çalışmaktır.", "C": "Hoşgörü farklılıklara saygı göstermektir.", "D": "Geri bildirim alıcının mesaja verdiği tepkidir."}))

G[f"{T}_13"] = sutun_grafik("Okul radyosunda yapılan duyuru sayısı", ["1. hafta", "2. hafta", "3. hafta", "4. hafta"], [8, 12, 10, 6], eksen="Duyuru sayısı", ymax=14, adim=2, deger_yaz=True)
S.append(Q("Grafikte bir okulun radyosunda dört hafta boyunca yapılan duyuru sayıları gösterilmiştir.\n\nBu dört haftada yapılan duyuruların haftalık ortalaması kaçtır?",
           ["9", "36", "12", "6"], "A", "orta", "Tip5a", "grafikli + işlem", "grafik", f"gorseller/{T}_13.svg", "c",
           "Ortalama, toplamın değer sayısına bölünmesiyle bulunur.", "8 + 12 + 10 + 6 = 36; 36 : 4 = 9. Cevap A.",
           {"B": "Toplam duyuru sayısıdır; 4'e bölünmemiştir.", "C": "En çok duyuru yapılan haftadır.", "D": "En az duyuru yapılan haftadır."}, cizim=cz("sütun grafik", "Okul radyosu", "kod (svg)")))

G[f"{T}_14"] = akis([("1", "Hatasını kabul etmek"), ("2", "İçtenlikle özür dilemek"), ("3", "?"), ("4", "Hatayı tekrar etmemek")], yon='yatay')
S.append(Q("Görseldeki akışta bir arkadaşını kıran kişinin izleyebileceği adımlar gösterilmiştir. Üçüncü kutu boş bırakılmıştır.\n\nBoş kutuya aşağıdakilerden hangisi yazılmalıdır?",
           ["Durumu düzeltmek için ne yapabileceğini sormak", "Hatayı arkadaşının üstüne atmak", "Arkadaşıyla konuşmayı bırakmak", "Özrünün hemen kabul edilmesini istemek"], "A", "orta", "Tip3i", "görselli + sıralama", "şema", f"gorseller/{T}_14.svg", "d",
           "Özür, hatayı onarma çabasıyla tamamlanır.", "Kişi hatasını kabul edip özür diledikten sonra durumu düzeltmek için ne yapabileceğini sorar; ardından aynı hatayı tekrarlamamaya özen gösterir. Cevap A.",
           {"B": "Hatayı başkasına atmak özrü anlamsız kılar.", "C": "Konuşmayı bırakmak ilişkiyi onarmaz.", "D": "Özrün kabulü için karşıdakine zaman tanınmalıdır."}, cizim=cz("akış", "Özür dileme", "kod (svg)")))

anahtar_s(S, 3505, {6: "C"})
yaz_set(KAZ, T, BAS + "Test 05", OC, S, G)
