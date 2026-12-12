from s7_1_2_ortak import *
G = {}; S = []; T = "T04"

G[f"{T}_01"] = vv("V01", isaret=N(2), bant={0: "Önce", 1: "Sonra"})
S.append(Q("Görselde bir okul girişinin yapılan düzenlemeden önceki (1) ve sonraki (2) hâli gösterilmiştir. 2. panelde merdivenlerin yanına tutamaklı bir rampa ve rampanın başına sarı bir şerit eklenmiştir.\n\nOkul yönetiminin bu düzenlemeyi yapmasının temel amacı aşağıdakilerden hangisidir?",
           ["Özel gereksinimli öğrencilerin okula başkasının yardımına ihtiyaç duymadan girebilmesini sağlamak", "Okulun daha süslü görünmesini sağlamak", "Okul girişindeki merdivenleri tamamen kaldırmak", "Öğrencilerin okula daha geç girmesini sağlamak"], "A", "orta", "Tip3j", "görselli + neden", "resim", f"gorseller/{T}_01.svg", "a",
           "Erişilebilir girişler bağımsız yaşamayı destekler.", "Rampa tekerlekli sandalye kullananların, sarı şerit görme yetersizliği olanların okula kendi başlarına girebilmesini sağlar. Cevap A.",
           {"B": "Düzenleme süsleme amacıyla yapılmamıştır.", "C": "2. panelde merdivenler hâlâ yerindedir.", "D": "Rampa girişi geciktirmek için yapılmaz."}, cizim=cz("önce/sonra", "Okul girişi (V01)")))

G[f"{T}_02"] = v03()
S.append(Q("Görselde bazı erişilebilirlik simgeleri numaralı kartlarda verilmiştir.\n\nHangi karttaki simge, işitme yetersizliği olan bireylere yönelik bir hizmet ya da düzenlemenin bulunduğunu gösterir?",
           ["3", "2", "4", "6"], "A", "kolay", "Tip2a", "görselli + simge okuma", "kart", f"gorseller/{T}_02.svg", "b",
           "Üstü çizili kulak simgesi işitme yetersizliğini temsil eder.", "3 numaralı karttaki üstü çizili kulak, işitme yetersizliği olan bireylere yönelik hizmetleri gösterir. Cevap A.",
           {"B": "2 numaralı kart bastonlu kişi simgesidir; görme yetersizliğini gösterir.", "C": "4 numaralı kart kabartma yazıyı gösterir.", "D": "6 numaralı kart rampayı gösterir."}, cizim=cz("kartlar", "Erişilebilirlik simgeleri (V03)")))

G[f"{T}_03"] = vv("V06", isaret={0: "1", 1: "2"})
S.append(Q("Tabloda iki okuldaki erişilebilirlik düzenlemeleri simgelerle gösterilmiştir. ✓ düzenlemenin olduğunu, ✗ olmadığını belirtir.\n\n2. okulun bütün öğrenciler için erişilebilir olması için hangi düzenlemelerin yapılması gerekir?",
           ["Rampa, işitme desteği ve tekerlekli sandalye erişimi", "Asansör ve kabartma yazı", "Yalnızca asansör", "Kabartma yazı ve rampa"], "A", "orta", "Tip3b", "görselli + çözüm", "tablo", f"gorseller/{T}_03.svg", "c",
           "Eksikler tablodaki ✗ işaretlerinden belirlenir.", "2. okulda rampa, işitme desteği ve tekerlekli sandalye erişimi satırlarında ✗ vardır. Bu düzenlemeler yapılmalıdır. Cevap A.",
           {"B": "2. okulda asansör ve kabartma yazı zaten vardır.", "C": "2. okulda asansör zaten vardır.", "D": "2. okulda kabartma yazı zaten vardır."}, cizim=cz("tablo", "İki okul karşılaştırması (V06)")))

G[f"{T}_04"] = v08(["Web sitesine sesli okuma", "Kantinde kabartma menü", "İşaret dili oyunları", "Spor salonuna rampa"])
S.append(Q("Görselde Can ile Elif'in sınıfının, okullarında fırsat eşitliğini güçlendirmek için panoya yazdığı fikirler gösterilmiştir.\n\nPanodaki fikirlerden hangisi, görme yetersizliği olan öğrencilerin kantinden kimseye sormadan ürün seçebilmesini sağlar?",
           ["Kantinde kabartma menü", "Web sitesine sesli okuma", "İşaret dili oyunları", "Spor salonuna rampa"], "A", "kolay", "Tip2b", "görselli + eşleştirme", "resim", f"gorseller/{T}_04.svg", "c",
           "Kabartma yazı dokunarak okunur.", "Kabartma yazılı menü sayesinde görme yetersizliği olan öğrenciler ürünleri ve fiyatları dokunarak okuyabilir. Cevap A.",
           {"B": "Sesli okuma web sitesindeki bilgilere yöneliktir; kantinle ilgili değildir.", "C": "İşaret dili işitme yetersizliğine yöneliktir.", "D": "Rampa bedensel yetersizliğe yöneliktir."}, cizim=cz("sahne + notlar", "Fikir panosu (V08)")))

G[f"{T}_05"] = tablo_svg(["Düzenleme", "Yararlanan bireyler"], [["I. Sesli betimleme", "a. İşitme yetersizliği olan bireyler"], ["II. Altyazı", "b. Bedensel yetersizliği olan bireyler"], ["III. Alçaltılmış kaldırım", "c. Görme yetersizliği olan bireyler"]], genis=[330, 500], ust="Düzenlemeler ve yararlananlar")
S.append(Q("Tabloda bazı düzenlemeler ve bu düzenlemelerden yararlanan bireyler karışık olarak verilmiştir.\n\nDüzenlemeler yararlanan bireylerle doğru eşleştirildiğinde aşağıdakilerden hangisi elde edilir?",
           ["I-c, II-a, III-b", "I-a, II-b, III-c", "I-b, II-c, III-a", "I-c, II-b, III-a"], "A", "orta", "Tip4b", "tablolu + eşleştirme", "tablo", f"gorseller/{T}_05.svg", "b",
           "Her düzenleme belli bir gereksinime yanıt verir.", "Sesli betimleme görme (c), altyazı işitme (a), alçaltılmış kaldırım bedensel yetersizliği olan bireylere (b) yöneliktir. Cevap A.",
           {"B": "Sesli betimleme işitme yetersizliğine yönelik değildir.", "C": "Sesli betimleme bedensel yetersizliğe yönelik değildir.", "D": "Altyazı bedensel yetersizliğe yönelik değildir."}, cizim=cz("tablo", "Eşleştirme", "kod (svg)")))

G[f"{T}_06"] = kartlar([("Girişim", "Bazı müzelerde eserlerin dokunarak incelenebilen kopyaları ve kabartma yazılı açıklamaları bulunmaktadır.", {}), ("Amacı", "?", {})], sutun=1, baslik="İncelenen bir girişim")
S.append(Q("Bir öğrenci, özel gereksinimli bireyler için yapılan benzer girişimleri incelerken kartları hazırlamıştır. İkinci kart boş bırakılmıştır.\n\nİkinci karta aşağıdakilerden hangisi yazılmalıdır?",
           ["Görme yetersizliği olan ziyaretçilerin eserleri dokunarak tanıyabilmesi", "Eserlerin daha hızlı satılabilmesi", "Müzeye gelen ziyaretçi sayısının azaltılması", "İşitme yetersizliği olan ziyaretçilerin rehberi duyabilmesi"], "A", "kolay", "Tip3e", "görselli + tamamlama", "kart", f"gorseller/{T}_06.svg", "b",
           "Dokunarak inceleme görme yetersizliği olan bireylere yöneliktir.", "Dokunulabilen kopyalar ve kabartma yazılar, görme yetersizliği olan ziyaretçilerin eserleri tanımasını sağlar. Cevap A.",
           {"B": "Müzelerdeki eserler satılmaz.", "C": "Girişim ziyaretçiyi artırmaya yöneliktir.", "D": "Dokunma ve kabartma yazı işitmeyle ilgili değildir."}, cizim=cz("kartlar", "Müze girişimi", "kod (svg)")))

S.append(Q("Özel gereksinimli bireylerle ilgili şu ifadeler verilmiştir:\n\nI. Uygun destek sağlandığında pek çok alanda başarılı olabilirler.\nII. Hiçbir işte çalışamazlar.\nIII. Her konuda her zaman başkalarının yardımına muhtaçtırlar.\n\nBu ifadelerden hangileri doğrudur?",
           ["Yalnız I", "Yalnız II", "I ve III", "II ve III"], "A", "orta", "Tip1", "öncüllü + yargı", "metin", None, "a",
           "Önyargılar fırsat eşitliğinin önündeki engellerdendir.", "Uygun destek sağlandığında özel gereksinimli bireyler eğitimde, sporda, sanatta ve çalışma hayatında başarılı olabilir (I). II ve III önyargılı genellemelerdir. Cevap A.",
           {"B": "II önyargılı bir genellemedir.", "C": "III önyargılı bir genellemedir.", "D": "II ve III önyargılı genellemelerdir."}))

S.append(Q("Aşağıdakilerden hangisi bir okulda özel gereksinimli öğrenciler için fırsat eşitliği sağlamaya yönelik bir fikir değildir?",
           ["Özel gereksinimli öğrencilerin okul gezilerine katılmaması", "Gezi otobüslerinin rampalı araçlardan seçilmesi", "Görme yetersizliği olan öğrencilere büyük puntolu sınav kâğıdı verilmesi", "Sınıfta işaret dili bilen bir yardımcı öğretmen bulunması"], "A", "kolay", "Tip3a", "olumsuz + değerlendirme", "metin", None, "c",
           "Fırsat eşitliği herkesin etkinliklere katılabilmesini gerektirir.", "Özel gereksinimli öğrencilerin gezilere katılmaması onları etkinliklerden uzaklaştırır; fırsat eşitliğine aykırıdır. Cevap A.",
           {"B": "Rampalı otobüs geziye katılımı sağlar.", "C": "Büyük punto okumayı kolaylaştırır.", "D": "İşaret dili bilen öğretmen iletişimi sağlar."}, kok_tipi="olumsuz"))

G[f"{T}_09"] = balonlar([("Ayşe", "Okulun web sitesindeki duyurular yalnızca resim olarak yayımlanıyor; ekran okuyucu kullanan görme yetersizliği olan velimiz duyuruları okuyamıyor.", dict(kiz=True, giysi=PAL[1], sac=1))])
S.append(Q("Görselde Ayşe'nin okulundaki bir sorunu anlattığı konuşma verilmiştir. Ekran okuyucular, ekrandaki yazıları sesli okuyan programlardır.\n\nBu soruna yönelik en uygun öneri aşağıdakilerden hangisidir?",
           ["Duyuruların ekran okuyucunun okuyabileceği yazılı metin olarak da yayımlanması", "Duyuruların web sitesinden tamamen kaldırılması", "Duyuruların yalnızca daha büyük resimlerle yayımlanması", "Velinin duyuruları okumayı bırakması"], "A", "orta", "Tip3k", "görselli + karar", "konuşma", f"gorseller/{T}_09.svg", "c",
           "Dijital ortamlarda da erişilebilirlik sağlanmalıdır.", "Ekran okuyucular resimdeki yazıyı okuyamaz. Duyurular yazılı metin olarak da yayımlanırsa veli bunları dinleyebilir. Cevap A.",
           {"B": "Kaldırmak herkesin bilgiye erişimini engeller.", "C": "Resim büyütmek ekran okuyucu için çözüm değildir.", "D": "Bu öneri velinin bilgi alma hakkını kısıtlar."}, cizim=cz("konuşma balonu", "Ayşe'nin sorunu", "kod (svg)")))

S.append(Q("Ülkemizde özel gereksinimli bireylerin eğitim, çalışma ve ulaşım gibi haklarını koruyan yasal düzenlemeler bulunmaktadır.\n\nBu yasal düzenlemeler olmasaydı aşağıdakilerden hangisi beklenirdi?",
           ["Özel gereksinimli bireylerin haklarını kullanması zorlaşırdı.", "Özel gereksinimli bireylerin sayısı azalırdı.", "Toplumda hiç kimse özel gereksinimli bireylere yardım etmezdi.", "Bütün binalar kendiliğinden erişilebilir olurdu."], "A", "orta", "Tip3c", "bağlam + varsayım", "metin", None, "a",
           "Yasal düzenlemeler hakların güvence altına alınmasını sağlar.", "Yasal düzenlemeler bu hakları güvence altına alır. Bunlar olmasaydı özel gereksinimli bireylerin haklarını kullanması zorlaşırdı. Cevap A.",
           {"B": "Yasalar özel gereksinimli birey sayısını belirlemez.", "C": "Bu aşırı bir genellemedir; gönüllü yardımlar yine olabilirdi.", "D": "Düzenleme zorunluluğu olmasa erişilebilir bina sayısı azalırdı."}))

S.append(Q("Bir şehirde kaldırımlara görme yetersizliği olan bireyler için hissedilebilir yüzeyler döşenmiştir. Birkaç ay sonra bazı yüzeylerin üzerine araçlar park edildiği, reklam tabelaları konduğu görülmüştür. Görme yetersizliği olan bireyler kaldırımlarda yine zorlanmaya başlamıştır.\n\nBu durumdan çıkarılabilecek en uygun sonuç aşağıdakilerden hangisidir?",
           ["Düzenlemelerin yapılması kadar toplumun bu düzenlemelere duyarlı davranması da fırsat eşitliği için önemlidir.", "Belediye hissedilebilir yüzeyleri kaldırmayı düşünüyor olabilir; çünkü bazı yüzeylerin üzerine araçlar park edilmiştir.", "Hissedilebilir yüzeyler hiçbir işe yaramaz; bu nedenle şehirlerde bu tür düzenlemeler kesinlikle yapılmamalıdır.", "Kaldırımlardaki sorunun tek nedeni reklam tabelalarıdır; araçların bu sorunda hiçbir etkisi olmamıştır."], "A", "zor", "Tip3f", "uzun şıklı + çıkarım", "metin", None, "a",
           "Fırsat eşitliği kurallara uyan duyarlı bireylerle sürer.", "Yüzeyler yapılmış ama insanların duyarsız davranışları bu düzenlemeleri işlevsiz bırakmıştır. Bu, toplumun duyarlılığının da önemli olduğunu gösterir. Cevap A.",
           {"B": "Metinde belediyenin böyle bir düşüncesi olduğuna dair bilgi yoktur; bu çıkarım metne dayanmaz.", "C": "Sorun yüzeylerde değil, onları kapatan davranışlardadır.", "D": "Araçlar da yüzeyleri kapatmıştır; tek neden gösterilemez."}))

S.append(Q("Özel gereksinimli öğrencilerin, gerekli destekler sağlanarak diğer öğrencilerle aynı sınıflarda eğitim görmesine ne ad verilir?",
           ["Kaynaştırma (bütünleştirme) eğitimi", "Uzaktan eğitim", "Yaygın eğitim", "Yetişkin eğitimi"], "A", "orta", "Tip4a", "bağlam + kavram", "metin", None, "a",
           "Kaynaştırma eğitimi eğitimde fırsat eşitliğini destekler.", "Özel gereksinimli öğrencilerin destekle diğer öğrencilerle aynı sınıflarda eğitim görmesine kaynaştırma eğitimi denir. Cevap A.",
           {"B": "Uzaktan eğitim, ders araçlarla uzaktan yapılır.", "C": "Yaygın eğitim, okul dışındaki kurslar gibi eğitimlerdir.", "D": "Yetişkin eğitimi, yetişkinlere yönelik eğitimdir."}))

G[f"{T}_13"] = sutun_grafik("Bir ilçedeki sesli trafik ışığı sayısı", ["2022", "2023", "2024", "2025"], [8, 14, 20, 30], eksen="Işık sayısı", ymax=32, adim=4, deger_yaz=True)
S.append(Q("Grafikte bir ilçedeki sesli trafik ışığı sayısının yıllara göre değişimi gösterilmiştir.\n\nBu dört yıldaki sesli trafik ışığı sayısının ortalaması kaçtır?",
           ["18", "72", "30", "22"], "A", "orta", "Tip5a", "grafikli + işlem", "grafik", f"gorseller/{T}_13.svg", "b",
           "Ortalama, toplamın değer sayısına bölünmesiyle bulunur.", "8 + 14 + 20 + 30 = 72; 72 : 4 = 18. Cevap A.",
           {"B": "Toplamdır; 4'e bölünmemiştir.", "C": "En büyük değerdir.", "D": "En büyük ve en küçük değer arasındaki farktır."}, cizim=cz("sütun grafik", "Sesli trafik ışıkları", "kod (svg)")))

G[f"{T}_14"] = akis([("1", "Öğrencilerin ilgisini öğrenmek"), ("2", "İşaret dili bilen bir eğitmen bulmak"), ("3", "?"), ("4", "Törende işaret dili kullanmak")], yon='yatay')
S.append(Q("Görseldeki akışta bir okulda işaret dili kulübü kurmanın adımları gösterilmiştir. Üçüncü kutu boş bırakılmıştır.\n\nBoş kutuya aşağıdakilerden hangisi yazılmalıdır?",
           ["Haftalık kurs saatlerini düzenlemek", "Kulübü kapatmak", "Eğitmeni göndermek", "Öğrencilere kulübü duyurmamak"], "A", "orta", "Tip3i", "görselli + sıralama", "şema", f"gorseller/{T}_14.svg", "c",
           "Kulüp çalışmaları planlı yürütülür.", "Eğitmen bulunduktan sonra kurs saatleri düzenlenir; öğrenciler işaret dilini öğrenince bunu törenlerde kullanır. Cevap A.",
           {"B": "Kulübü kapatmak çalışmayı bitirir.", "C": "Eğitmen olmadan dil öğrenilemez.", "D": "Duyurulmayan kulübe katılım olmaz."}, cizim=cz("akış", "İşaret dili kulübü", "kod (svg)")))

anahtar_s(S, 3604, {6: "A"})
yaz_set(KAZ, T, BAS + "Test 04", OC, S, G)
