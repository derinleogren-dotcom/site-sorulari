from s7_2_2_ortak import *
G = {}; S = []; T = "T05"

G[f"{T}_01"] = v02()
S.append(Q("Haritada 2022 yılında açılan Karadeniz tahıl koridoru gösterilmiştir. 1 numaralı noktadaki limandan çıkan tahıl gemileri 2 numaralı noktadaki boğazdan geçmektedir. Türkiye bu girişimde arabulucu olarak önemli bir rol üstlenmiştir.\n\nHaritaya göre Türkiye'nin bu girişimde önemli bir rol üstlenmesinde etkili olan özellik aşağıdakilerden hangisidir?",
           ["Karadeniz'i Akdeniz'e bağlayan boğazların Türkiye'de bulunması", "Türkiye'nin tahıl üretimi yapmaması", "Türkiye'nin Karadeniz'e kıyısının olmaması", "Gemilerin Türkiye'ye hiç uğramaması"], "A", "orta", "Tip2c", "harita + ilişki", "harita", f"gorseller/{T}_01.svg", "a",
           "Coğrafi konum bir ülkenin bölgesel sorunlardaki rolünü etkiler.", "Gemiler Karadeniz'den Akdeniz'e ancak Türkiye'deki boğazlardan geçerek ulaşabilir. Bu konum Türkiye'nin rolünü güçlendirmiştir. Cevap A.",
           {"B": "Türkiye tahıl üreten bir ülkedir; ayrıca bu durum haritada yoktur.", "C": "Türkiye'nin Karadeniz'e kıyısı vardır.", "D": "Gemiler 2 numaralı noktadaki boğazdan geçmektedir."}, cizim=cz("harita", "Tahıl koridoru (V02)")))

G[f"{T}_02"] = v04()
S.append(Q("Görselde Türkiye'den gönderilen bir ekibin başka bir ülkedeki çalışması gösterilmiştir.\n\nGörseldeki durumu en iyi özetleyen başlık aşağıdakilerden hangisidir?",
           ["Türk arama kurtarma ekibi yurt dışındaki deprem bölgesinde görevde", "Şehirde yeni binalar yapılıyor", "Köpekler için eğitim merkezi açıldı", "Trafik ışıkları yenilendi"], "A", "kolay", "Tip3g", "görselli + özetleme", "resim", f"gorseller/{T}_02.svg", "c",
           "Başlık görselin ana fikrini yansıtmalıdır.", "Görselde hasarlı bina, arama kurtarma görevlileri, arama köpeği ve Türk bayrağı vardır. Bu, Türk ekibinin deprem bölgesindeki çalışmasını gösterir. Cevap A.",
           {"B": "Görselde inşaat çalışması yoktur.", "C": "Köpek, arama kurtarma ekibinin bir parçasıdır; görselin konusu eğitim merkezi değildir.", "D": "Trafik ışığı görselin ana konusu değildir."}, cizim=cz("sahne", "Arama kurtarma (V04)")))

G[f"{T}_03"] = v09("Doğal afet", "İnsan kaynaklı sorun")
S.append(Q("Görseldeki kartlarda bazı sorunlar gösterilmiştir: 1 sel, 2 fabrika kaynaklı hava kirliliği, 3 savaş nedeniyle kurulan çadır kent, 4 heyelan, 5 küresel ısınma, 6 deprem. Kartlar iki kutuya yerleştirilecektir.\n\nHangi numaralı kartlar \"Doğal afet\" kutusuna yerleştirilmelidir?",
           ["1, 4 ve 6", "2 ve 3", "1, 2 ve 5", "3, 5 ve 6"], "A", "orta", "Tip2b", "görselli + sınıflama", "kart", f"gorseller/{T}_03.svg", "b",
           "Doğal afetler doğa olaylarının sonucunda ortaya çıkar.", "Sel, heyelan ve deprem doğa olaylarının yol açtığı afetlerdir. Hava kirliliği ve savaş insan kaynaklıdır. Cevap A.",
           {"B": "Hava kirliliği ve savaş insan kaynaklıdır.", "C": "Fabrika kaynaklı hava kirliliği insan kaynaklıdır.", "D": "Savaş nedeniyle kurulan çadır kent insan kaynaklı bir soruna aittir."}, cizim=cz("sınıflama", "Sorun kartları (V09)")))

G[f"{T}_04"] = v11()
S.append(Q("Ali görseli şöyle anlatmıştır:\n\n1) Pistte bir uçak bulunmaktadır.\n2) Kamyonun yanında yardım kolileri vardır.\n3) Koliler bir gemiye yüklenmektedir.\n4) Görsel, yardımların taşınma aşamasını göstermektedir.\n\nAli'nin anlattıklarından hangisi görselle uyumlu değildir?",
           ["3", "1", "2", "4"], "A", "kolay", "Tip5b", "görselli + hata bulma", "resim", f"gorseller/{T}_04.svg", "a",
           "Görsel anlatılırken yalnızca görülenler aktarılır.", "Görselde gemi yoktur; koliler pistte, uçağın ve kamyonun yanındadır. 3. ifade yanlıştır. Cevap A.",
           {"B": "Pistte bir uçak vardır.", "C": "Kamyonun yanında koliler vardır.", "D": "Uçak, kamyon ve koliler yardımın taşınmasını gösterir."}, cizim=cz("sahne", "Yardım uçağı (V11)")))

G[f"{T}_05"] = tablo_svg(["Sorun", "Çözüm için iş birliği"], [["I. Küresel ısınma", "a) Aşı ve ilaç çalışmalarının ülkelerle paylaşılması"], ["II. Gıda sıkıntısı", "b) Ağaçlandırma ve yenilenebilir enerji kullanımı"], ["III. Salgın hastalık", "c) Tahıl gemilerinin geçişi için arabuluculuk"]], genis=[260, 640], ust="Sorunlar ve çözümler")
S.append(Q("Tabloda bazı küresel sorunlar ve bu sorunların çözümü için yapılan iş birlikleri karışık olarak verilmiştir.\n\nSorunlar ile çözümler aşağıdakilerin hangisinde doğru eşleştirilmiştir?",
           ["I-b, II-c, III-a", "I-a, II-b, III-c", "I-c, II-a, III-b", "I-b, II-a, III-c"], "A", "orta", "Tip4c", "tablolu + eşleştirme", "tablo", f"gorseller/{T}_05.svg", "b",
           "Her çözüm, sorunun nedenine yönelik olmalıdır.", "Ağaçlandırma ve yenilenebilir enerji küresel ısınmaya (I-b), tahıl gemilerinin geçişi gıda sıkıntısına (II-c), aşı ve ilaç paylaşımı salgına (III-a) yöneliktir. Cevap A.",
           {"B": "Aşı paylaşımı küresel ısınmaya çözüm değildir.", "C": "Arabuluculukla tahıl geçişi küresel ısınmayla ilgili değildir.", "D": "Aşı paylaşımı gıda sıkıntısına çözüm değildir."}, cizim=cz("tablo", "Sorunlar ve çözümler", "kod (svg)")))

G[f"{T}_06"] = kartlar([("1. haber", "İki komşu ülke arasındaki sınır anlaşmazlığı nedeniyle bölgede gerginlik yaşanıyor.", {}), ("2. haber", "Dünyanın ortalama sıcaklığı son yüzyılda belirgin biçimde arttı.", {}), ("3. haber", "Okyanuslardaki plastik atıklar birçok kıtanın kıyısına ulaştı.", {})], sutun=1, baslik="Haber kartları")
S.append(Q("Kartlarda üç haber verilmiştir.\n\nBu haberlerden hangisi bölgesel bir sorunu anlatmaktadır?",
           ["1. haber", "2. haber", "3. haber", "2. ve 3. haber"], "A", "orta", "Tip3k", "görselli + seçme", "kart", f"gorseller/{T}_06.svg", "b",
           "Bölgesel sorunlar belirli bir bölgeyi etkiler.", "İki komşu ülke arasındaki anlaşmazlık belirli bir bölgeyi etkileyen bölgesel bir sorundur. Cevap A.",
           {"B": "Dünyanın sıcaklığının artması küresel bir sorundur.", "C": "Birçok kıtayı etkileyen okyanus kirliliği küresel bir sorundur.", "D": "Bu iki haber küresel sorunları anlatır."}, cizim=cz("kartlar", "Haberler", "kod (svg)")))

S.append(Q("Türkiye'nin bölgesel ve küresel sorunlardaki rolüyle ilgili şu bilgiler verilmiştir:\n\nI. Türkiye, afet bölgelerinde sahra hastaneleri kurmuştur.\nII. Türkiye, bazı ülkelerde su kuyuları açmıştır.\nIII. Türkiye, ülkeler arasındaki anlaşmazlıklarda arabuluculuk yapmıştır.\n\nBu bilgilerden hangileri doğrudur?",
           ["Yalnız I", "Yalnız III", "I ve II", "I, II ve III"], "D", "orta", "Tip1", "öncüllü + bilgi", "metin", None, "a",
           "Türkiye sorunların çözümüne farklı yollarla katkı sağlar.", "Türkiye afet bölgelerinde sahra hastaneleri kurmuş (I), Afrika'daki bazı ülkelerde su kuyuları açmış (II) ve arabuluculuk yapmıştır (III). Üçü de doğrudur. Cevap D.",
           {"A": "II ve III de doğrudur.", "B": "I ve II de doğrudur.", "C": "III de doğrudur."}))

S.append(Q("Aşağıdakilerden hangisi Türkiye'nin uluslararası iş birliğine katıldığını gösteren bir örnek değildir?",
           ["Bir ilçede yeni bir halk kütüphanesi açılması", "Birleşmiş Milletlerin barışı koruma görevlerine katılması", "NATO üyesi olması", "Paris İklim Anlaşması'nı onaylaması"], "A", "kolay", "Tip3a", "olumsuz + bilgi", "metin", None, "b",
           "Uluslararası iş birliği birden çok ülkenin birlikte çalışmasıdır.", "Bir ilçede kütüphane açılması ülke içinde yapılan yerel bir çalışmadır; başka ülkelerle iş birliği içermez. Cevap A.",
           {"B": "BM görevleri uluslararası iş birliğidir.", "C": "NATO uluslararası bir kuruluştur.", "D": "Paris İklim Anlaşması uluslararası bir anlaşmadır."}, kok_tipi="olumsuz"))

G[f"{T}_09"] = balonlar([("Elif", "Küresel ısınmayla mücadele etmek yalnızca devletlerin görevidir; bizim yapabileceğimiz hiçbir şey yoktur.", dict(kiz=True, giysi=PAL[1], sac=2))])
S.append(Q("Görselde Elif'in düşüncesi verilmiştir. Elif'in düşüncesi yanlıştır.\n\nElif'in düşüncesini düzeltmek için aşağıdakilerden hangisi söylenmelidir?",
           ["Enerji tasarrufu yapmak, atıkları ayırmak ve toplu taşıma kullanmak gibi davranışlarla bireyler de mücadeleye katkı sağlayabilir.", "Küresel ısınma yalnızca kutuplarda yaşayanları ilgilendirir.", "Küresel ısınmaya karşı hiçbir şey yapılamaz.", "Küresel ısınma yalnızca yaz aylarında görülür."], "A", "orta", "Tip3d", "görselli + düzeltme", "konuşma", f"gorseller/{T}_09.svg", "c",
           "Küresel sorunların çözümünde bireylerin de sorumluluğu vardır.", "Bireylerin günlük davranışları da sera gazı salımını azaltabilir. Bu nedenle herkes katkı sağlayabilir. Cevap A.",
           {"B": "Küresel ısınma bütün dünyayı etkiler.", "C": "Devletlerin ve bireylerin çabalarıyla ısınma yavaşlatılabilir.", "D": "Küresel ısınma uzun dönemli bir değişimdir."}, cizim=cz("konuşma balonu", "Elif'in düşüncesi", "kod (svg)")))

S.append(Q("Türkiye'de sıfır atık uygulamasıyla atıklar kaynağında ayrılmakta ve geri dönüşüme gönderilmektedir.\n\nBu uygulama hiç yapılmasaydı aşağıdakilerden hangisi beklenirdi?",
           ["Çöp depolama alanlarına giden atık miktarı daha fazla olurdu.", "Doğal kaynaklar daha az tüketilirdi.", "Geri dönüştürülen atık miktarı artardı.", "Çevre kirliliği kendiliğinden azalırdı."], "A", "orta", "Tip3c", "bağlam + varsayım", "metin", None, "a",
           "Geri dönüşüm, çöpe giden atığı azaltır.", "Atıklar ayrılıp geri dönüştürülmezse hepsi çöp alanlarına gider. Cevap A.",
           {"B": "Geri dönüşüm yapılmazsa doğal kaynaklar daha çok tüketilir.", "C": "Uygulama olmazsa geri dönüşüm azalır.", "D": "Atıklar arttıkça kirlilik de artar."}))

S.append(Q("\"Temmuz 2022'de İstanbul'da imzalanan belgelerle, savaş nedeniyle durmuş olan Ukrayna limanlarından tahıl taşınması yeniden başladı. Belgeler Türkiye ve Birleşmiş Milletlerin arabuluculuğuyla hazırlandı; Rusya ve Ukrayna bu belgeleri Türkiye ve BM ile ayrı ayrı imzaladı. Gemilerin denetimi için İstanbul'da bir ortak koordinasyon merkezi kuruldu.\"\n\nBu metinden çıkarılabilecek en uygun sonuç aşağıdakilerden hangisidir?",
           ["Türkiye, savaş hâlindeki iki ülkenin katıldığı ve küresel gıda sorununu hafifletmeye yönelik bir uzlaşmanın sağlanmasına katkıda bulunmuştur.", "Bu belgelerle Rusya ile Ukrayna arasındaki savaş tamamen sona ermiş ve iki ülke arasındaki bütün sorunlar çözülmüştür.", "Koordinasyon merkezinin İstanbul'da kurulmasının nedeni şehrin nüfusunun kalabalık olması olabilir; çünkü büyük şehirler daha çok tercih edilir.", "Tahıl taşınması Türkiye'nin herhangi bir katkısı olmadan, yalnızca iki ülkenin kendi aralarında görüşmesiyle yeniden başlamıştır."], "A", "zor", "Tip3f", "uzun şıklı + çıkarım", "metin", None, "c",
           "Arabuluculuk, savaş ortamında bile küresel sorunlara çözüm üretebilir.", "Metinde savaş sürerken Türkiye ve BM'nin arabuluculuğuyla tahıl taşınmasının yeniden başladığı anlatılır. Bu, Türkiye'nin küresel gıda sorununa yönelik bir uzlaşmaya katkısıdır. Cevap A.",
           {"B": "Metin yalnızca tahıl taşınmasından söz eder; savaşın bittiğini söylemez.", "C": "Metinde merkezin neden İstanbul'da kurulduğuna dair bilgi yoktur; bu ihtimal metne dayanmaz.", "D": "Metinde Türkiye'nin arabulucu olduğu açıkça yazmaktadır."}))

S.append(Q("Bir hastalığın kısa sürede birçok ülkeye ve kıtaya yayılarak dünya genelinde etkili olmasına ne ad verilir?",
           ["Pandemi", "Kuraklık", "Erozyon", "Heyelan"], "A", "kolay", "Tip4a", "kavram", "metin", None, "a",
           "Pandemi, küresel salgındır.", "Bir hastalığın dünya geneline yayılması pandemidir. Cevap A.",
           {"B": "Kuraklık uzun süre yağış olmamasıdır.", "C": "Erozyon toprağın taşınmasıdır.", "D": "Heyelan toprak kaymasıdır."}))

G[f"{T}_13"] = sutun_grafik("Bir yardım kuruluşunun açtığı su kuyusu sayısı", ["2021", "2022", "2023", "2024"], [12, 18, 25, 30], eksen="Kuyu sayısı", ymax=35, adim=5, deger_yaz=True)
S.append(Q("Grafikte bir yardım kuruluşunun kurak bölgelerde açtığı su kuyusu sayısı yıllara göre gösterilmiştir.\n\n2024 yılında açılan kuyu sayısı 2021 yılına göre kaç artmıştır?",
           ["18", "30", "12", "7"], "A", "kolay", "Tip5a", "grafikli + işlem", "grafik", f"gorseller/{T}_13.svg", "b",
           "Artış, son değerden ilk değerin çıkarılmasıyla bulunur.", "2024'te 30, 2021'de 12 kuyu açılmıştır. 30 − 12 = 18. Cevap A.",
           {"B": "2024 yılının değeridir.", "C": "2021 yılının değeridir.", "D": "2022'den 2023'e olan artıştır."}, cizim=cz("sütun grafik", "Su kuyuları", "kod (svg)")))

G[f"{T}_14"] = akis([("1", "Bölgenin su ihtiyacı belirlenir"), ("2", "Kuyu yeri seçilir"), ("3", "?"), ("4", "Kuyu bölge halkına teslim edilir")], yon='yatay')
S.append(Q("Görseldeki akışta, kurak bir bölgede su kuyusu açma çalışmasının adımları gösterilmiştir. Üçüncü kutu boş bırakılmıştır.\n\nBoş kutuya aşağıdakilerden hangisi yazılmalıdır?",
           ["Kuyu kazılır ve su pompası kurulur", "Bölgenin su ihtiyacı araştırılır", "Kuyu kapatılır", "Halk başka bir bölgeye taşınır"], "A", "kolay", "Tip3i", "görselli + sıralama", "şema", f"gorseller/{T}_14.svg", "a",
           "Kuyu açılmadan önce ihtiyaç ve yer belirlenir.", "Yer seçildikten sonra kuyu kazılır ve pompa kurulur; ardından halka teslim edilir. Cevap A.",
           {"B": "İhtiyaç ilk adımda belirlenmiştir.", "C": "Kuyunun kapatılması amaca aykırıdır.", "D": "Kuyu, halkın yaşadığı yerde suya ulaşması için açılır."}, cizim=cz("akış", "Su kuyusu", "kod (svg)")))

anahtar_s(S, 3735, {6: "D"})
yaz_set(KAZ, T, BAS + "Test 05", OC, S, G)
