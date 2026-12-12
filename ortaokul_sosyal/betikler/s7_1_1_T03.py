from s7_1_1_ortak import *
G = {}; S = []; T = "T03"

G[f"{T}_01"] = v08("Sözüm kesilince üzülüyorum.", "Sen hep her şeyi bozuyorsun!", isaret=N(2))
S.append(Q("Görselin 1. panelinde Elif, 2. panelinde Emre bir arkadaşıyla konuşmaktadır. Söyledikleri balonlarda verilmiştir.\n\nPanellerdeki konuşmalarla ilgili aşağıdakilerden hangisi doğrudur?",
           ["1. panelde ben dili, 2. panelde sen dili kullanılmıştır.", "1. panelde sen dili, 2. panelde ben dili kullanılmıştır.", "İki panelde de ben dili kullanılmıştır.", "İki panelde de sen dili kullanılmıştır."], "A", "orta", "Tip2c", "görselli + karşılaştırma", "konuşma", f"gorseller/{T}_01.svg", "d",
           "Ben dili duyguyu anlatır; sen dili karşıdakini suçlar.", "Elif kendi duygusunu (üzüntü) suçlamadan anlatmıştır; bu ben dilidir. Emre ise parmağıyla gösterip arkadaşını suçlamıştır; bu sen dilidir. Cevap A.",
           {"B": "Paneller ters eşleştirilmiştir.", "C": "Emre'nin sözü suçlayıcıdır; ben dili değildir.", "D": "Elif'in sözü kendi duygusunu anlatır; sen dili değildir."}, cizim=cz("iki panel", "Ben dili / sen dili (V08)")))

G[f"{T}_02"] = v09(isaret=N(4))
S.append(Q("Görselde bir kulüp toplantısı gösterilmiştir. Öğretmen toplantının başında \"Söz almak isteyen elini kaldırsın ve sırasını beklesin.\" kuralını hatırlatmıştır. Toplantıda öğrenciler şöyle davranmıştır:\n\nAli: Elini kaldırıp sırası gelince konuştu.\nDefne: Emre konuşurken söz almadan araya girdi.\nEmre: Konuşmasını bitirince sözü arkadaşına bıraktı.\nElif: Arkadaşları konuşurken not aldı.\n\nToplantı kuralına uymayan öğrenci hangisidir?",
           ["Defne", "Ali", "Emre", "Elif"], "A", "kolay", "Tip3h", "görselli + kural uygulama", "resim", f"gorseller/{T}_02.svg", "d",
           "Toplantılarda söz alarak ve sırayla konuşulur.", "Defne söz almadan Emre'nin konuşmasını kesmiştir; bu, toplantı kuralına aykırıdır. Cevap A.",
           {"B": "Ali kurala uygun olarak söz almıştır.", "C": "Emre sözü arkadaşına bırakmıştır.", "D": "Not almak etkin dinlemeye yardım eder."}, cizim=cz("sahne", "Kulüp toplantısı (V09)")))

G[f"{T}_03"] = v11(["Merhaba, ben yeni arkadaşın.", "Seni tanıyor muyum?", "Bir hediye kazandın!", "Ne hediyesi?", "Adresini ve şifreni yaz!"], isaret=N(5))
S.append(Q("Görselde Arda'nın telefonuna tanımadığı bir hesaptan gelen mesajlar ve Arda'nın cevapları gösterilmiştir. Beyaz balonlar gelen, yeşil balonlar Arda'nın gönderdiği mesajlardır.\n\nArda'nın 5 numaralı mesajı okuduktan sonra yapması gereken en uygun davranış aşağıdakilerden hangisidir?",
           ["Kişisel bilgilerini paylaşmayıp durumu ailesine ya da öğretmenine bildirmek", "Hediyeyi kaçırmamak için adresini ve şifresini hemen yazmak", "Yalnızca adresini yazıp şifresini saklamak", "Hesabın gerçek olup olmadığını anlamak için şifresini deneme amaçlı göndermek"], "A", "orta", "Tip2b", "görselli + karar", "ekran", f"gorseller/{T}_03.svg", "ç",
           "Sanal ortamda kişisel bilgiler tanınmayan kişilerle paylaşılmaz.", "Tanımadığı bir hesap kişisel bilgilerini ve şifresini istemektedir. Arda bilgilerini paylaşmamalı, durumu güvendiği bir yetişkine bildirmelidir. Cevap A.",
           {"B": "Şifre ve adres tanınmayan kişilerle paylaşılmaz.", "C": "Adres de kişisel bir bilgidir.", "D": "Şifre hiçbir amaçla paylaşılmaz."}, cizim=cz("telefon ekranı", "Mesajlaşma (V11)")))

G[f"{T}_04"] = v12("Bugün işte çok yoruldum.", "Çok yorulmuşsun babacığım, istersen sofrayı ben toplayayım.")
S.append(Q("Görselde bir ailenin akşam yemeğindeki konuşmasının bir bölümü verilmiştir.\n\nElif'in cevabında öne çıkan iletişim becerisi aşağıdakilerden hangisidir?",
           ["Empati kurma", "Önyargılı olma", "Konuyu değiştirme", "Eleştiri yapma"], "A", "kolay", "Tip4d", "görselli + kavram", "konuşma", f"gorseller/{T}_04.svg", "d",
           "Empati, karşısındakinin duygusunu anlayıp ona göre davranmaktır.", "Elif babasının yorgun olduğunu anlamış ve ona yardım etmeyi önermiştir. Bu, empati kurmaya örnektir. Cevap A.",
           {"B": "Elif babası hakkında önceden bir yargıya varmamıştır.", "C": "Elif babasının söylediğiyle ilgili cevap vermiştir.", "D": "Elif babasını eleştirmemiştir."}, cizim=cz("sahne + balonlar", "Aile sofrası (V12)")))

G[f"{T}_05"] = tablo_svg(["İletişim öğesi", "Örnekteki karşılığı"], [["Gönderici", "Öğretmen"], ["Mesaj", "?"], ["Kanal", "E-posta"], ["Alıcı", "Öğrenciler"], ["Geri bildirim", "Öğrencilerin \"Anladık.\" cevabı"]], genis=[260, 520], ust="Öğretmenin gezi duyurusu")
S.append(Q("Öğretmen, yarınki geziyle ilgili duyuruyu öğrencilere e-postayla göndermiş; öğrenciler de \"Anladık.\" diye cevap vermiştir. Tabloda bu örnekteki iletişim sürecinin öğeleri yazılmıştır. Bir öğe soru işaretiyle gösterilmiştir.\n\nSoru işaretli yere aşağıdakilerden hangisi yazılmalıdır?",
           ["Yarınki geziyle ilgili duyuru", "Bilgisayar", "Okul müdürü", "Öğrencilerin sınıfı"], "A", "orta", "Tip5d", "tablolu + tamamlama", "tablo", f"gorseller/{T}_05.svg", "c",
           "Mesaj, göndericinin iletmek istediği duygu, düşünce ya da bilgidir.", "Öğretmenin öğrencilere iletmek istediği bilgi geziyle ilgili duyurudur; bu, mesajdır. Cevap A.",
           {"B": "Bilgisayar iletimde kullanılan araçtır; mesaj değildir.", "C": "Örnekte okul müdürü yer almaz.", "D": "Sınıf bir mekândır; mesaj değildir."}, cizim=cz("tablo", "İletişim öğeleri", "kod (svg)")))

G[f"{T}_06"] = kartlar([("Bir internet sayfası", "\"Okullar yarın tatil!\" (Haberi yazanın adı ve haberin tarihi yazmıyor.)", {}), ("Valiliğin resmî internet sitesi", "\"Okullarımızda eğitim yarın normal şekilde devam edecektir.\" (Bugünün tarihiyle yayımlanmış.)", {})], sutun=1, baslik="Kerem'in okuduğu iki bilgi")
S.append(Q("Kerem, yarın okulların tatil olup olmadığını öğrenmek için internette araştırma yapmış ve kartlardaki iki bilgiyle karşılaşmıştır.\n\nKerem'in hangi bilgiye güvenmesi daha doğrudur?",
           ["2. karttaki bilgiye; çünkü resmî ve güncel bir kaynaktan alınmıştır.", "1. karttaki bilgiye; çünkü daha heyecan verici bir haberdir.", "1. karttaki bilgiye; çünkü daha kısa yazılmıştır.", "İki bilgiye de eşit derecede güvenmelidir; çünkü ikisi de internettedir."], "A", "orta", "Tip3g", "görselli + kaynak", "kart", f"gorseller/{T}_06.svg", "ç",
           "Bilgi değerlendirilirken kaynağın güvenilirliği ve güncelliği dikkate alınır.", "1. kartta yazar ve tarih yoktur. 2. kart ise resmî bir kurumun bugünkü açıklamasıdır; bu nedenle daha güvenilirdir. Cevap A.",
           {"B": "Bir haberin heyecan verici olması doğru olduğunu göstermez.", "C": "Kısa yazılmış olmak güvenilirlik ölçütü değildir.", "D": "İnternette yer almak iki bilgiyi eşit derecede güvenilir yapmaz."}, cizim=cz("bilgi kartları", "İki kaynak", "kod (svg)")))

S.append(Q("Olumlu iletişimle ilgili şu ifadeler verilmiştir:\n\nI. Arkadaşlıkların güçlenmesine katkı sağlar.\nII. Sorunların barışçıl yollarla çözülmesini kolaylaştırır.\nIII. Grup çalışmalarında iş birliğini artırır.\n\nBu ifadelerden hangileri doğrudur?",
           ["Yalnız I", "Yalnız III", "I ve II", "I, II ve III"], "D", "orta", "Tip1", "öncüllü + çıkarım", "metin", None, "d",
           "Olumlu iletişim bireysel ve toplumsal ilişkileri güçlendirir.", "Olumlu iletişim arkadaşlıkları güçlendirir (I), sorunların barışçıl çözümünü kolaylaştırır (II) ve grupta iş birliğini artırır (III). Cevap D.",
           {"A": "II ve III de doğrudur.", "B": "I ve II de doğrudur.", "C": "III de doğrudur."}))

S.append(Q("Aynı anda çok sayıda insana bilgi ulaştıran araçlara kitle iletişim araçları denir.\n\nAşağıdakilerden hangisi bir kitle iletişim aracı değildir?",
           ["Bir arkadaşa yazılan mektup", "Gazete", "Radyo", "Televizyon"], "A", "kolay", "Tip3a", "olumsuz + sınıflama", "metin", None, "a",
           "Mektup kişiden kişiye iletişim aracıdır.", "Gazete, radyo ve televizyon aynı anda çok sayıda insana ulaşır. Bir arkadaşa yazılan mektup ise yalnızca bir kişiye ulaşır. Cevap A.",
           {"B": "Gazete çok sayıda okura ulaşır.", "C": "Radyo çok sayıda dinleyiciye ulaşır.", "D": "Televizyon çok sayıda izleyiciye ulaşır."}, kok_tipi="olumsuz"))

G[f"{T}_09"] = balonlar([("Ozan", "Arkadaşım konuşurken onu dinlediğimi göstermek için hiçbir şey yapmama gerek yok.", dict(kiz=False, giysi=PAL[3], sac=2))])
S.append(Q("Görselde Ozan'ın dinlemeyle ilgili düşüncesi verilmiştir. Ozan'ın düşüncesi yanlıştır.\n\nOzan'ın düşüncesini düzeltmek için aşağıdakilerden hangisi söylenmelidir?",
           ["Göz teması kurmak, başını sallamak ve soru sormak, karşıdakine onu dinlediğini gösterir.", "Dinlerken başka işlerle uğraşmak arkadaşa ilgi gösterir.", "Arkadaşın sözünü kesmek onu dinlediğini gösterir.", "Dinlerken arkadaşa sırtını dönmek onu rahatlatır."], "A", "orta", "Tip3d", "görselli + düzeltme", "konuşma", f"gorseller/{T}_09.svg", "d",
           "Dinlediğini göstermek iletişimi güçlendirir.", "Dinleyen kişi göz teması, baş sallama ve sorularla ilgisini göstermelidir; böylece konuşan kişi dinlendiğini anlar. Cevap A.",
           {"B": "Başka işlerle uğraşmak ilgisizlik gösterir.", "C": "Söz kesmek iletişimi bozar.", "D": "Sırt dönmek ilgisizlik gösterir."}, cizim=cz("konuşma balonu", "Ozan'ın düşüncesi", "kod (svg)")))

S.append(Q("Bir okulda işitme engelli öğrenciler de eğitim görmektedir. Okul yönetimi, bütün öğrencilere temel işaret dili kursu açmaya karar vermiştir.\n\nBu karar uygulanırsa aşağıdakilerden hangisi beklenir?",
           ["İşitme engelli öğrencilerle arkadaşlarının iletişim kurması kolaylaşır.", "Okulda sözlü iletişim tamamen ortadan kalkar.", "İşitme engelli öğrenciler okulda daha yalnız kalır.", "Öğrencilerin birbirini anlaması zorlaşır."], "A", "orta", "Tip3c", "bağlam + varsayım", "metin", None, "d",
           "Ortak bir iletişim yolu bulunması iletişimi kolaylaştırır.", "Öğrenciler işaret dilini öğrenirse işitme engelli arkadaşlarıyla daha kolay iletişim kurar. Cevap A.",
           {"B": "İşaret dili sözlü iletişimin yerini tamamen almaz.", "C": "İletişim kolaylaşacağı için yalnızlık azalır.", "D": "Ortak dil öğrenmek anlaşmayı kolaylaştırır."}))

S.append(Q("Bir mahallenin mesajlaşma grubunda \"Yarın bütün gün sular kesilecek!\" mesajı paylaşılmıştır. Mesajı okuyanların çoğu, doğruluğunu kontrol etmeden başka gruplara da göndermiştir. Pek çok kişi gece boyunca su biriktirmiştir. Ertesi gün böyle bir kesinti olmadığı anlaşılmıştır.\n\nBu olaydan çıkarılabilecek en uygun sonuç aşağıdakilerden hangisidir?",
           ["Doğruluğu kontrol edilmeden yayılan bilgiler, insanların gereksiz yere endişelenmesine ve yanlış kararlar almasına yol açabilir.", "Mesajlaşma gruplarında paylaşılan bilgilerin tamamı yanlıştır; bu nedenle bu gruplar hiçbir zaman, hiçbir amaçla kullanılmamalıdır.", "Mahallede su kesintileri bundan sonra daha seyrek yaşanabilir; çünkü insanlar gece boyunca su biriktirmeyi öğrenmiştir.", "Yalnızca bilgiyi ilk paylaşan kişi suçludur; mesajı hiç kontrol etmeden başkalarına gönderenlerin ise hiçbir sorumluluğu yoktur."], "A", "zor", "Tip3f", "uzun şıklı + çıkarım", "metin", None, "ç",
           "Bilgi paylaşmadan önce doğruluğu kontrol edilmelidir.", "Mesaj kontrol edilmeden yayılmış ve insanlar gereksiz yere su biriktirmiştir. Bu, doğrulanmamış bilgilerin yanlış kararlara yol açabileceğini gösterir. Cevap A.",
           {"B": "Bir yanlış mesajdan bütün bilgilerin yanlış olduğu sonucu çıkarılamaz.", "C": "Su biriktirmek kesintilerin sıklığını etkilemez; metinde böyle bir bilgi yoktur.", "D": "İlk paylaşanın sorumluluğu vardır; ancak kontrol etmeden yayanlar da sorumludur."}))

S.append(Q("Konuşulanı yalnızca duymakla kalmayıp anlamaya çalışarak, ilgiyle ve soru sorarak dinlemeye ne ad verilir?",
           ["Etkin dinleme", "Önyargı", "Sen dili", "Kanal"], "A", "kolay", "Tip4a", "bağlam + kavram", "metin", None, "d",
           "Etkin dinleme iletişimi güçlendirir.", "Konuşulanı anlamaya çalışarak ilgiyle dinlemek etkin dinlemedir. Cevap A.",
           {"B": "Önyargı, önceden yargıya varmaktır.", "C": "Sen dili, karşıdakini suçlayan anlatımdır.", "D": "Kanal, mesajın iletildiği yoldur."}))

G[f"{T}_13"] = sutun_grafik("Ece'nin ailesiyle sohbet ettiği süre", ["Pazartesi", "Salı", "Çarşamba", "Perşembe"], [20, 30, 15, 35], eksen="Süre (dakika)", ymax=40, adim=5, deger_yaz=True)
S.append(Q("Grafikte Ece'nin dört gün boyunca akşam yemeğinden sonra ailesiyle sohbet ettiği süreler gösterilmiştir.\n\nEce bu dört günde ailesiyle toplam kaç dakika sohbet etmiştir?",
           ["100", "85", "80", "70"], "A", "kolay", "Tip5a", "grafikli + işlem", "grafik", f"gorseller/{T}_13.svg", "c",
           "Toplam süre, değerlerin toplanmasıyla bulunur.", "20 + 30 + 15 + 35 = 100 dakika. Cevap A.",
           {"B": "Çarşamba günü toplama eklenmemiştir.", "C": "Pazartesi günü toplama eklenmemiştir.", "D": "Salı günü toplama eklenmemiştir."}, cizim=cz("sütun grafik", "Aile sohbeti", "kod (svg)")))

G[f"{T}_14"] = akis([("1", "Konuyu birlikte belirlemek"), ("2", "Herkesin görüşünü almak"), ("3", "?"), ("4", "Çalışmayı birleştirip sunmak")], yon='yatay')
S.append(Q("Görseldeki akışta bir proje grubunun çalışma adımları gösterilmiştir. Üçüncü kutu boş bırakılmıştır.\n\nBoş kutuya aşağıdakilerden hangisi yazılmalıdır?",
           ["Görevleri ortak kararla paylaştırmak", "Projeyi tek bir kişinin yapmasını istemek", "Gruptan ayrılıp tek başına çalışmak", "Görüşleri alınan arkadaşları dinlememek"], "A", "orta", "Tip3i", "görselli + sıralama", "şema", f"gorseller/{T}_14.svg", "d",
           "Grup çalışmasında görev paylaşımı ortak kararla yapılır.", "Görüşler alındıktan sonra görevler ortak kararla paylaştırılır; ardından herkesin çalışması birleştirilip sunulur. Cevap A.",
           {"B": "Grup çalışmasında iş tek kişiye bırakılmaz.", "C": "Gruptan ayrılmak iş birliğini bozar.", "D": "Görüşleri alınan arkadaşları dinlememek ortak kararı engeller."}, cizim=cz("akış", "Proje grubu", "kod (svg)")))

anahtar_s(S, 3503, {6: "D"})
yaz_set(KAZ, T, BAS + "Test 03", OC, S, G)
