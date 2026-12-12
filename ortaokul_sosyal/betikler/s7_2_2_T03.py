from s7_2_2_ortak import *
G = {}; S = []; T = "T03"

G[f"{T}_01"] = v08()
S.append(Q("Görselde, önünde farklı ülkelerin bayraklarını temsil eden renkli bayrakların dalgalandığı uluslararası bir kuruluşun binası gösterilmiştir. Türkiye de bu tür kuruluşlarda yer almaktadır.\n\nTürkiye'nin uluslararası kuruluşlarda yer almasının en önemli amacı aşağıdakilerden hangisidir?",
           ["Bölgesel ve küresel sorunların çözümünde diğer ülkelerle birlikte çalışmak", "Diğer ülkelerle bütün ilişkilerini kesmek", "Yalnızca kendi iç sorunlarıyla ilgilenmek", "Başka ülkelerin yönetimini ele geçirmek"], "A", "kolay", "Tip2a", "görselli + amaç", "resim", f"gorseller/{T}_01.svg", "a",
           "Uluslararası kuruluşlar ülkelerin iş birliği yaptığı yerlerdir.", "Farklı ülkelerin bayrakları, birçok ülkenin bir arada çalıştığını gösterir. Türkiye bu kuruluşlarda sorunların çözümü için diğer ülkelerle iş birliği yapar. Cevap A.",
           {"B": "Uluslararası kuruluşlar ilişkileri güçlendirir.", "C": "Bu kuruluşlar ortak sorunlarla ilgilenir.", "D": "Uluslararası kuruluşlar ülkelerin bağımsızlığına saygı gösterir."}, cizim=cz("sahne", "Uluslararası kuruluş (V08)")))

G[f"{T}_02"] = v09("Bölgesel sorun", "Küresel sorun")
S.append(Q("Görseldeki kartlarda bazı sorunlar gösterilmiştir. 1 numaralı kart bir şehirdeki seli, 4 numaralı kart bir köydeki heyelanı, 5 numaralı kart dünyanın genelinde sıcaklıkların artmasını, 6 numaralı kart bir bölgedeki depremi göstermektedir.\n\nBu kartlardan hangisi \"Küresel sorun\" kutusuna yerleştirilmelidir?",
           ["5", "1", "4", "6"], "A", "orta", "Tip2b", "görselli + sınıflama", "kart", f"gorseller/{T}_02.svg", "b",
           "Küresel sorunlar bütün dünyayı etkiler.", "Sel, heyelan ve deprem belirli bir bölgede yaşanan afetlerdir. Sıcaklıkların dünyanın genelinde artması (küresel ısınma) bütün dünyayı etkiler. Cevap A.",
           {"B": "Bir şehirdeki sel bölgesel bir sorundur.", "C": "Bir köydeki heyelan bölgesel bir sorundur.", "D": "Bir bölgedeki deprem bölgesel bir sorundur."}, cizim=cz("sınıflama", "Sorun kartları (V09)")))

G[f"{T}_03"] = v11()
S.append(Q("Görselde bir havalimanında uçağa yüklenmeyi bekleyen yardım kolileri ve bu kolileri getiren kamyon gösterilmiştir.\n\nGörsel, afet bölgelerine yapılan yardımın hangi aşamasını yansıtmaktadır?",
           ["Toplanan yardımların ihtiyaç duyulan bölgeye ulaştırılması", "Afetin yol açtığı zararın tespit edilmesi", "Yıkılan binaların yeniden yapılması", "Yardım için bağış kampanyası duyurulması"], "A", "orta", "Tip5c", "görselli + süreç", "resim", f"gorseller/{T}_03.svg", "a",
           "Yardımın ulaştırılması, yardım sürecinin önemli bir aşamasıdır.", "Kolilerin kamyonla havalimanına getirilmesi ve uçağa yüklenecek olması, yardımın bölgeye ulaştırıldığını gösterir. Cevap A.",
           {"B": "Görselde hasar tespiti yapılmamaktadır.", "C": "Görselde yeniden yapım çalışması yoktur.", "D": "Koliler zaten toplanmıştır; kampanya aşaması geçmiştir."}, cizim=cz("sahne", "Yardım uçağı (V11)")))

G[f"{T}_04"] = v12(("1. adım", "2. adım", "3. adım", "4. adım"))
S.append(Q("Görseldeki akışta, kuraklık ve yoksulluk yaşayan bir ülkeye yapılan yardımın adımları gösterilmiştir: büyüteç sorunun incelenmesini, kumbara bağış toplanmasını, uçak yardımın taşınmasını, okul binası ise bölgede yapılan okulu temsil etmektedir.\n\nBu adımlardan hangisi sorunun kalıcı çözümüne yöneliktir?",
           ["4. adım", "1. adım", "2. adım", "3. adım"], "A", "orta", "Tip2c", "görselli + sınıflama", "şema", f"gorseller/{T}_04.svg", "b",
           "Kalıcı çözümler uzun vadede ihtiyacı ortadan kaldırmayı amaçlar.", "Bölgede okul yapılması, insanların eğitim almasını sağlayarak uzun vadede yoksullukla mücadeleye katkı sağlar. Bu, kalıcı bir çözümdür. Cevap A.",
           {"B": "Sorunun incelenmesi hazırlık aşamasıdır.", "C": "Bağış toplamak yardımın kaynağını oluşturur.", "D": "Yardımın taşınması kısa vadeli bir adımdır."}, cizim=cz("akış", "Yardım süreci (V12)")))

G[f"{T}_05"] = tablo_svg(["Yıl", "Ülke", "Afet", "Türkiye'nin yardımı"], [["2015", "Nepal", "Deprem", "Arama kurtarma ve sağlık ekibi"], ["2019", "Arnavutluk", "Deprem", "Arama kurtarma ekibi, konut yapımı"], ["2022", "Pakistan", "Sel", "Gıda, çadır, ilaç"], ["2023", "Libya", "Sel", "Arama kurtarma, sahra hastanesi"]], genis=[100, 190, 150, 460], ust="Türkiye'nin yardım ettiği bazı afetler")
S.append(Q("Tabloda Türkiye'nin yardım ulaştırdığı bazı afetler gösterilmiştir.\n\nTablodaki bilgileri anlamını değiştirmeden en doğru biçimde ifade eden cümle aşağıdakilerden hangisidir?",
           ["Tabloda yer alan afetlerin ikisi deprem, ikisi sel olup Türkiye bu afetlerde farklı türlerde yardım ulaştırmıştır.", "Türkiye tablodaki bütün afetlerde yalnızca gıda yardımı göndermiştir.", "Tablodaki afetlerin hepsi aynı yıl yaşanmıştır.", "Türkiye yalnızca Avrupa'daki ülkelere yardım ulaştırmıştır."], "A", "orta", "Tip5d", "tablolu + dönüştürme", "tablo", f"gorseller/{T}_05.svg", "b",
           "Tablodaki bilgiler eksiksiz ve doğru biçimde cümleye dönüştürülür.", "Nepal ve Arnavutluk'ta deprem, Pakistan ve Libya'da sel yaşanmıştır. Yardımlar arama kurtarma, sağlık, konut ve gıda gibi farklı türlerdedir. Cevap A.",
           {"B": "Arama kurtarma, sağlık ve konut yardımı da yapılmıştır.", "C": "Afetler 2015, 2019, 2022 ve 2023 yıllarında yaşanmıştır.", "D": "Nepal ve Pakistan Asya'da, Libya Afrika'dadır."}, cizim=cz("tablo", "Afetler", "kod (svg)")))

G[f"{T}_06"] = kartlar([("Öğretmenin cümlesi", "Türkiye, bulunduğu konum nedeniyle çevresindeki bölgelerde yaşanan sorunlardan yakından etkilenen bir ülkedir.", {})], sutun=1, numara=False, baslik="Sınıf tahtası")
S.append(Q("Görselde öğretmenin tahtaya yazdığı bir cümle verilmiştir.\n\nBu cümleyi anlamını değiştirmeden en doğru biçimde ifade eden seçenek aşağıdakilerden hangisidir?",
           ["Türkiye'nin konumu, çevresindeki bölgelerde ortaya çıkan sorunların Türkiye'yi de yakından etkilemesine yol açar.", "Türkiye, çevresindeki bölgelerde yaşanan sorunlardan hiç etkilenmez.", "Türkiye, dünyadaki bütün sorunların nedenidir.", "Türkiye'nin konumu yalnızca ticaret için önemlidir."], "A", "orta", "Tip3k", "görselli + yeniden ifade", "kart", f"gorseller/{T}_06.svg", "c",
           "Yeniden ifade, anlamı korur ve abartı içermez.", "Cümle, Türkiye'nin konumu nedeniyle çevresindeki sorunlardan yakından etkilendiğini söyler. A seçeneği aynı anlamı farklı sözcüklerle verir. Cevap A.",
           {"B": "Cümlenin anlamıyla çelişir.", "C": "Cümlede böyle bir yargı yoktur; abartılıdır.", "D": "Cümle konumun sorunlardan etkilenmeyle ilişkisini anlatır."}, cizim=cz("kart", "Öğretmenin cümlesi", "kod (svg)")))

S.append(Q("Türkiye'nin üyesi olduğu uluslararası kuruluşlarla ilgili şu bilgiler verilmiştir:\n\nI. Türkiye, NATO üyesidir.\nII. Türkiye, Birleşmiş Milletlerin kurucu üyelerindendir.\nIII. Türkiye, hiçbir uluslararası kuruluşa üye değildir.\n\nBu bilgilerden hangileri doğrudur?",
           ["Yalnız I", "Yalnız II", "I ve II", "II ve III"], "C", "orta", "Tip1", "öncüllü + bilgi", "metin", None, "a",
           "Türkiye birçok uluslararası kuruluşun üyesidir.", "Türkiye 1952'de NATO'ya üye olmuştur (I). 1945'te BM'nin kurucu üyeleri arasında yer almıştır (II). Bu nedenle III yanlıştır. Cevap C.",
           {"A": "II de doğrudur.", "B": "I de doğrudur.", "D": "III yanlıştır."}))

S.append(Q("Aşağıdakilerden hangisi Türkiye'nin ülkesine sığınan insanlara yönelik çalışmalarından biri değildir?",
           ["Sığınmacı çocukların eğitim almasının engellenmesi", "Barınma merkezleri kurulması", "Sağlık hizmeti verilmesi", "Gıda ve giyecek yardımı yapılması"], "A", "kolay", "Tip3a", "olumsuz + bilgi", "metin", None, "a",
           "Sığınmacılara barınma, sağlık ve eğitim imkânı sağlanır.", "Türkiye sığınmacı çocukların okula gitmesine imkân tanımaktadır. Eğitimin engellenmesi bu çalışmalardan biri değildir. Cevap A.",
           {"B": "Barınma merkezleri kurulmuştur.", "C": "Sığınmacılara sağlık hizmeti verilmektedir.", "D": "Gıda ve giyecek yardımı yapılmaktadır."}, kok_tipi="olumsuz"))

G[f"{T}_09"] = balonlar([("Kaan", "Bir ülkede yaşanan savaş yalnızca o ülkeyi etkiler; komşu ülkeler bundan hiç etkilenmez.", dict(kiz=False, giysi=PAL[2], sac=0))])
S.append(Q("Görselde Kaan'ın düşüncesi verilmiştir. Kaan'ın düşüncesi yanlıştır.\n\nKaan'ın düşüncesini düzeltmek için aşağıdakilerden hangisi söylenmelidir?",
           ["Savaştan kaçan insanlar komşu ülkelere sığındığı için savaş, komşu ülkeleri de etkileyebilir.", "Savaşlar yalnızca uzak kıtalardaki ülkeleri etkiler.", "Savaşlar hiçbir zaman göçe neden olmaz.", "Komşu ülkeler savaşın tek nedenidir."], "A", "orta", "Tip3d", "görselli + düzeltme", "konuşma", f"gorseller/{T}_09.svg", "c",
           "Bölgesel sorunlar göç yoluyla komşu ülkeleri de etkiler.", "Savaşlar göçe neden olur. Savaştan kaçan insanlar komşu ülkelere sığınır ve bu ülkeler de etkilenir. Cevap A.",
           {"B": "Savaşlar özellikle yakın ülkeleri etkiler.", "C": "Savaşlar göçün en önemli nedenlerindendir.", "D": "Bu, Kaan'ın düşüncesini düzeltmez ve dayanaksızdır."}, cizim=cz("konuşma balonu", "Kaan'ın düşüncesi", "kod (svg)")))

S.append(Q("Afet bölgelerine yardım ulaştırmak için çoğu zaman havalimanları ve limanlar kullanılır. Yardım malzemeleri uçak ve gemilerle bölgeye taşınır.\n\nAfet bölgesindeki havalimanı ve liman kullanılamaz hâle gelseydi aşağıdakilerden hangisi beklenirdi?",
           ["Yardımların bölgeye ulaştırılması gecikirdi.", "Yardıma hiç ihtiyaç kalmazdı.", "Yardımlar daha kısa sürede ulaşırdı.", "Afetin zararı kendiliğinden azalırdı."], "A", "orta", "Tip3c", "bağlam + varsayım", "metin", None, "a",
           "Ulaşım imkânları yardımın hızını belirler.", "Havalimanı ve liman kullanılamazsa yardım daha yavaş yollarla taşınmak zorunda kalır ve gecikir. Cevap A.",
           {"B": "Ulaşım sorunu ihtiyacı ortadan kaldırmaz.", "C": "Ulaşım zorlaşınca yardım daha geç ulaşır.", "D": "Ulaşım sorunu afetin zararını azaltmaz."}))

S.append(Q("\"2011 yılında Doğu Afrika'da yaşanan kuraklık Somali'de büyük bir kıtlığa yol açtı. Türkiye bölgeye gıda yardımı göndermenin yanı sıra hastane, okul ve su kuyuları da yaptı.\"\n\nBu metinden çıkarılabilecek en uygun sonuç aşağıdakilerden hangisidir?",
           ["Türkiye, Somali'ye acil yardımın yanında kalıcı çözümlere yönelik destek de vermiştir.", "Türkiye'nin yardımlarıyla Somali'deki bütün sorunlar tamamen ve kalıcı olarak ortadan kalkmıştır.", "Kuraklığın Somali'ye komşu ülkeleri hiç etkilememiş olması mümkündür; çünkü metinde yalnızca Somali'den söz edilmektedir.", "Türkiye, Somali'ye yalnızca gıda yardımı göndermiş, başka bir destek vermemiştir."], "A", "zor", "Tip3f", "uzun şıklı + çıkarım", "metin", None, "c",
           "Kalıcı çözümler uzun vadede ihtiyacı azaltır.", "Gıda yardımı acil ihtiyacı karşılar. Hastane, okul ve su kuyuları ise uzun vadeli, kalıcı çözümlerdir. Cevap A.",
           {"B": "\"Bütün sorunlar tamamen\" ifadesi metne dayanmayan bir abartıdır.", "C": "Metin, kuraklığın Doğu Afrika'da yaşandığını söyler; bu ihtimal metne dayanmaz.", "D": "Metinde hastane, okul ve su kuyusu da yapıldığı yazmaktadır."}))

S.append(Q("Savaş, afet ya da baskı nedeniyle ülkesini terk etmek zorunda kalıp başka bir ülkeye sığınan kişiye ne ad verilir?",
           ["Sığınmacı", "Turist", "Diplomat", "Gönüllü"], "A", "kolay", "Tip4a", "kavram", "metin", None, "a",
           "Sığınmacı, zorunlu olarak ülkesini terk eden kişidir.", "Savaş ya da afet nedeniyle başka ülkeye sığınan kişi sığınmacıdır. Cevap A.",
           {"B": "Turist gezmek için seyahat eden kişidir.", "C": "Diplomat ülkesini başka bir ülkede temsil eden kişidir.", "D": "Gönüllü karşılık beklemeden yardım eden kişidir."}))

G[f"{T}_13"] = sutun_grafik("Bir afet bölgesine gönderilen yardım uçağı", ["1. hafta", "2. hafta", "3. hafta", "4. hafta"], [3, 5, 8, 4], eksen="Uçak sayısı", ymax=10, adim=2, deger_yaz=True)
S.append(Q("Grafikte bir afet bölgesine dört hafta boyunca gönderilen yardım uçağı sayısı gösterilmiştir.\n\n3. haftada gönderilen uçak sayısı 4. haftada gönderilenin kaç katıdır?",
           ["2", "4", "8", "12"], "A", "kolay", "Tip5a", "grafikli + işlem", "grafik", f"gorseller/{T}_13.svg", "b",
           "Kat, büyük değerin küçük değere bölünmesiyle bulunur.", "3. haftada 8, 4. haftada 4 uçak gönderilmiştir. 8 ÷ 4 = 2. Cevap A.",
           {"B": "İki değer arasındaki farktır ya da 4. haftanın değeridir.", "C": "3. haftanın değeridir.", "D": "İki değerin toplamıdır."}, cizim=cz("sütun grafik", "Yardım uçakları", "kod (svg)")))

G[f"{T}_14"] = akis([("1", "İki ülke arasında anlaşmazlık çıkar"), ("2", "Türkiye arabulucu olmayı önerir"), ("3", "?"), ("4", "Anlaşma imzalanır")], yon='yatay')
S.append(Q("Görseldeki akışta, Türkiye'nin arabuluculuk yaptığı bir sürecin adımları gösterilmiştir. Üçüncü kutu boş bırakılmıştır.\n\nBoş kutuya aşağıdakilerden hangisi yazılmalıdır?",
           ["Taraflar görüşme masasında bir araya gelir", "Ülkeler arasındaki bütün yollar kapatılır", "Anlaşmazlık yeniden başlar", "Türkiye taraflardan birine savaş açar"], "A", "kolay", "Tip3i", "görselli + sıralama", "şema", f"gorseller/{T}_14.svg", "a",
           "Arabuluculukta taraflar görüşme yoluyla uzlaşır.", "Arabuluculuk önerisinden sonra taraflar bir araya gelip görüşür; ardından anlaşma imzalanır. Cevap A.",
           {"B": "Yolların kapatılması anlaşmazlığı büyütür.", "C": "Anlaşmazlığın yeniden başlaması anlaşmaya götürmez.", "D": "Arabulucu barışçıl yollarla çözüm arar."}, cizim=cz("akış", "Arabuluculuk", "kod (svg)")))

anahtar_s(S, 3733, {6: "C"})
yaz_set(KAZ, T, BAS + "Test 03", OC, S, G)
