from s7_1_2_ortak import *
G = {}; S = []; T = "T06"

G[f"{T}_01"] = vv("V05", bant={0: "a", 1: "b", 2: "c", 3: "d", 4: "?", 5: ""})
S.append(Q("Görselde kabartma (Braille) alfabesinin ilk dört harfi verilmiştir. Bu alfabede her hücrede iki sütun ve üç satır hâlinde altı nokta yeri bulunur. Sol sütundaki noktalar yukarıdan aşağıya 1, 2, 3; sağ sütundakiler 4, 5, 6 olarak numaralandırılır. Buna göre a harfi 1; b harfi 1 ve 2; c harfi 1 ve 4; d harfi 1, 4 ve 5 numaralı noktalarla yazılmıştır.\n\nSoru işaretli hücreye yazılacak e harfi 1 ve 5 numaralı noktalarla yazıldığına göre, bu hücrede hangi noktalar kabarık olmalıdır?",
           ["Sol sütunun üstündeki ve sağ sütunun ortasındaki noktalar", "Sol sütunun üstündeki ve ortasındaki noktalar", "İki sütunun da üstündeki noktalar", "Sağ sütunun üstündeki ve ortasındaki noktalar"], "A", "zor", "Tip3e", "görselli + örüntü tamamlama", "kart", f"gorseller/{T}_01.svg", "b",
           "Nokta numaraları sütun ve satıra göre belirlenir.", "1 numara sol sütunun üstü, 5 numara sağ sütunun ortasıdır. Cevap A.",
           {"B": "Bu noktalar 1 ve 2'dir; b harfini verir.", "C": "Bu noktalar 1 ve 4'tür; c harfini verir.", "D": "Bu noktalar 4 ve 5'tir."}, cizim=cz("kartlar", "Kabartma alfabe (V05)")))

G[f"{T}_02"] = v07()
S.append(Q("Görseldeki sınıfa tekerlekli sandalye kullanan Arda katılacaktır. Öğretmen, beden eğitimi dersindeki oyunların kurallarını Arda'nın da oynayabileceği biçimde öğrencilerle birlikte uyarlayacaklarını söylemiştir.\n\nÖğretmenin bu tutumu aşağıdakilerden hangisine örnektir?",
           ["Etkinliklerde herkesin katılımını sağlamaya", "Oyunları yalnızca kazananlar için düzenlemeye", "Beden eğitimi dersini kısaltmaya", "Oyunları tamamen kaldırmaya"], "A", "kolay", "Tip2c", "görselli + çıkarım", "resim", f"gorseller/{T}_02.svg", "a",
           "Fırsat eşitliği herkesin etkinliklere katılabilmesini gerektirir.", "Öğretmen oyunları Arda'nın da katılabileceği biçimde uyarlamak istemektedir. Bu, herkesin etkinliklere katılımını sağlamaya örnektir. Cevap A.",
           {"B": "Öğretmen kazanmaya değil katılıma önem vermektedir.", "C": "Ders süresiyle ilgili bir karar yoktur.", "D": "Oyunlar kaldırılmamış, uyarlanmıştır."}, cizim=cz("sahne", "Sınıf (V07)")))

G[f"{T}_03"] = vv("V10", isaret={0: "1", 1: "2", 2: "3"})
S.append(Q("Görselde bir yaya geçidindeki trafik ışığı gösterilmiştir. 1 numara ışığın renklerini, 2 numara ışıktan çıkan sesli uyarıyı, 3 numara direğin dibindeki sarı hissedilebilir yüzeyi göstermektedir.\n\n2 numaralı düzenlemenin yapılma nedeni aşağıdakilerden hangisidir?",
           ["Görme yetersizliği olan yayaların ne zaman karşıya geçebileceklerini sesle anlayabilmesi", "Sürücülerin kavşaktan daha hızlı geçebilmesi", "Işıkların gece daha parlak görünmesi", "İşitme yetersizliği olan yayaların sesle uyarılması"], "A", "orta", "Tip3j", "görselli + neden", "resim", f"gorseller/{T}_03.svg", "a",
           "Sesli uyarı, ışığı göremeyenlere bilgi verir.", "Sesli trafik ışığı, ışığın rengini göremeyen yayalara geçiş zamanını sesle bildirir. Cevap A.",
           {"B": "Sesli uyarı yayalara yöneliktir.", "C": "Sesli uyarı ışığın parlaklığını değiştirmez.", "D": "İşitme yetersizliği olan bireyler sesli uyarıyı duyamaz."}, cizim=cz("sahne", "Sesli trafik ışığı (V10)")))

G[f"{T}_04"] = vv("V12", bant={0: "1", 1: "2", 2: "3", 3: "4"})
S.append(Q("Görseldeki simgeler, bir öğrenci grubunun fırsat eşitliğine yönelik proje adımlarını sırasıyla göstermektedir. Grubun yaptıkları şunlardır:\n\n• Okul kütüphanesinde kabartma yazılı kitap olmadığını fark ettiler.\n• Kabartma kitap köşesi kurulmasını önerdiler.\n• Önerilerini okul panosunda paylaştılar.\n\nGrubun 2. adımda yapması gereken iş aşağıdakilerden hangisidir?",
           ["Başka okullardaki kabartma kitap köşelerini incelemek", "Kütüphanedeki eksikliği fark etmek", "Kabartma kitap köşesi önermek", "Öneriyi okul panosunda paylaşmak"], "A", "orta", "Tip2d", "görselli + eşleştirme", "şema", f"gorseller/{T}_04.svg", "b",
           "Yeni fikir üretmeden önce benzer örnekler incelenir.", "Sorun fark edildikten (1) sonra benzer girişimler incelenir (2); ardından fikir üretilir (3) ve paylaşılır (4). Kitap simgesi incelemeyi temsil eder. Cevap A.",
           {"B": "Eksikliği fark etmek 1. adımdır.", "C": "Öneri geliştirmek 3. adımdır.", "D": "Paylaşmak 4. adımdır."}, cizim=cz("akış", "Proje adımları (V12)")))

G[f"{T}_05"] = tablo_svg(["Gözlenen sorun", "Önerilen çözüm"], [["Asansör düğmeleri çok yüksekte", "Düğmelerin tekerlekli sandalyeden uzanılabilecek yüksekliğe indirilmesi"], ["Okul zili yalnızca sesli uyarı veriyor", "?"]], genis=[360, 520], ust="Öğrencilerin hazırladığı tablo")
S.append(Q("Bir grup öğrenci okullarında gözledikleri sorunları ve çözüm önerilerini tabloya yazmıştır. Bir çözüm önerisi soru işaretiyle gösterilmiştir.\n\nSoru işaretli yere aşağıdakilerden hangisi yazılmalıdır?",
           ["Zile ışıklı bir uyarı eklenmesi", "Zilin sesinin kısılması", "Zilin tamamen kaldırılması", "Zilin üzerine kabartma yazı eklenmesi"], "A", "orta", "Tip5d", "tablolu + tamamlama", "tablo", f"gorseller/{T}_05.svg", "c",
           "İşitme yetersizliği olan bireyler görsel uyarılardan yararlanır.", "Yalnızca sesli uyarı veren zili işitme yetersizliği olan öğrenciler fark edemez. Işıklı uyarı eklenirse bu öğrenciler de zili fark eder. Cevap A.",
           {"B": "Sesi kısmak sorunu çözmez; herkesin fark etmesini zorlaştırır.", "C": "Zili kaldırmak herkes için sorun yaratır.", "D": "Kabartma yazı zil sesini fark etmeyi sağlamaz."}, cizim=cz("tablo", "Sorun ve çözüm", "kod (svg)")))

G[f"{T}_06"] = kartlar([("Sınav günü", "Sınavda bütün öğrencilere aynı sorular verilmiştir. Az gören Ece'ye ise aynı soruların büyük puntolu basılmış kâğıdı verilmiştir.", {})], sutun=1, numara=False, baslik="Bir okuldan haber")
S.append(Q("Kartta bir okulda yaşanan bir durum verilmiştir.\n\nEce'ye büyük puntolu kâğıt verilmesi aşağıdakilerden hangisiyle açıklanabilir?",
           ["Fırsat eşitliğini sağlamak için ihtiyaca göre düzenleme yapılması", "Ece'ye haksız bir ayrıcalık tanınması", "Sınav kurallarının çiğnenmesi", "Diğer öğrencilere haksızlık yapılması"], "A", "orta", "Tip4d", "görselli + kavram", "kart", f"gorseller/{T}_06.svg", "a",
           "Fırsat eşitliği, herkese ihtiyacına göre destek verilmesini gerektirebilir.", "Ece'ye aynı sorular verilmiş, yalnızca okuyabilmesi için yazılar büyütülmüştür. Bu, fırsat eşitliği için ihtiyaca göre yapılan bir düzenlemedir. Cevap A.",
           {"B": "Sorular aynıdır; ayrıcalık değil, eşit koşul sağlanmıştır.", "C": "Düzenleme sınav kurallarına uygundur.", "D": "Diğer öğrencilerin hakları etkilenmemiştir."}, cizim=cz("bilgi kartı", "Sınav günü", "kod (svg)")))

S.append(Q("Bir okul bahçesini daha erişilebilir yapmak için şu fikirler önerilmiştir:\n\nI. Bahçe kapısına dar bir turnike yapılması\nII. Oyun alanına tekerlekli sandalyeyle kullanılabilen bir salıncak konması\nIII. Bahçe yollarının çakıl taşıyla kaplanması\n\nBu fikirlerden hangileri fırsat eşitliğini destekler?",
           ["Yalnız I", "Yalnız II", "I ve III", "II ve III"], "B", "orta", "Tip1", "öncüllü + değerlendirme", "metin", None, "c",
           "Erişilebilir düzenlemeler engelleri kaldırır.", "Tekerlekli sandalyeyle kullanılabilen salıncak (II) herkesin oyuna katılmasını sağlar. Dar turnike (I) ve çakıl yollar (III) tekerlekli sandalyenin geçişini zorlaştırır. Cevap B.",
           {"A": "Dar turnike geçişi zorlaştırır.", "C": "I ve III erişimi zorlaştırır.", "D": "Çakıl yollar erişimi zorlaştırır."}))

S.append(Q("Aşağıdakilerden hangisi işitme yetersizliği olan bir öğrencinin derse katılımını kolaylaştırmaz?",
           ["Öğretmenin tahtaya dönük olarak konuşması", "Öğretmenin konuşurken yüzünü öğrenciye dönük tutması", "Önemli bilgilerin tahtaya yazılması", "Öğrencinin öğretmeni rahatça görebileceği bir yerde oturması"], "A", "orta", "Tip3a", "olumsuz + uygulama", "metin", None, "c",
           "İşitme yetersizliği olan bireyler dudak okuma ve yazılı bilgilerden yararlanır.", "Öğretmen tahtaya dönük konuşursa öğrenci dudaklarını ve yüz ifadesini göremez; bu katılımı zorlaştırır. Cevap A.",
           {"B": "Yüzün görünmesi dudak okumayı kolaylaştırır.", "C": "Yazılı bilgi işitme yetersizliği olan öğrenciye yardımcı olur.", "D": "Öğretmeni görmek anlamayı kolaylaştırır."}, kok_tipi="olumsuz"))

G[f"{T}_09"] = balonlar([("Nehir", "Özel gereksinimli biriyle karşılaşınca ona hemen, hiçbir şey sormadan yardım etmeliyiz.", dict(kiz=True, giysi=PAL[0], sac=2))])
S.append(Q("Görselde Nehir'in düşüncesi verilmiştir. Nehir'in düşüncesi yanlıştır.\n\nNehir'in düşüncesini düzeltmek için aşağıdakilerden hangisi söylenmelidir?",
           ["Önce yardıma ihtiyacı olup olmadığını sormalı, istiyorsa nasıl yardım edebileceğimizi öğrenmeliyiz.", "Özel gereksinimli bireylere hiçbir zaman yardım etmemeliyiz.", "Yardım etmek için bireyin ailesinden izin almalıyız.", "Yardımı yalnızca tanıdığımız kişilere yapmalıyız."], "A", "orta", "Tip3d", "görselli + düzeltme", "konuşma", f"gorseller/{T}_09.svg", "a",
           "Yardım ederken kişinin isteğine ve bağımsızlığına saygı gösterilir.", "Özel gereksinimli bireyler pek çok işi kendi başına yapabilir. Bu nedenle önce yardıma ihtiyaç olup olmadığı sorulmalıdır. Cevap A.",
           {"B": "İhtiyaç duyulduğunda yardım edilmelidir.", "C": "Yetişkin bir bireye doğrudan sorulmalıdır.", "D": "Yardım tanıdık ayrımı yapılmadan sunulabilir."}, cizim=cz("konuşma balonu", "Nehir'in düşüncesi", "kod (svg)")))

S.append(Q("Bazı okullarda görme yetersizliği olan öğrenciler için ders kitaplarının kabartma yazılı ve sesli kopyaları hazırlanmaktadır.\n\nBu kopyalar hazırlanmasaydı aşağıdakilerden hangisi beklenirdi?",
           ["Görme yetersizliği olan öğrenciler ders kitaplarından yararlanmakta zorlanırdı.", "Bütün öğrenciler ders kitaplarını daha kolay okurdu.", "İşitme yetersizliği olan öğrenciler derslere katılamazdı.", "Okullarda hiç ders kitabı kullanılmazdı."], "A", "orta", "Tip3c", "bağlam + varsayım", "metin", None, "a",
           "Erişilebilir ders materyalleri eğitimde fırsat eşitliği sağlar.", "Kabartma ve sesli kitaplar olmasaydı görme yetersizliği olan öğrenciler ders kitaplarını okuyamaz, derslerden yeterince yararlanamazdı. Cevap A.",
           {"B": "Bu kopyalar olmadan bazı öğrenciler zorlanır.", "C": "Bu kopyalar işitme yetersizliğiyle ilgili değildir.", "D": "Bu aşırı bir genellemedir."}))

S.append(Q("Bir ilçede özel gereksinimli gençler için bilgisayar ve el sanatları kursları açılmıştır. Kursu bitiren gençlerin bir bölümü iş bulmuş, aileler gençlerin kendilerine olan güveninin arttığını belirtmiştir.\n\nBu bilgilerden çıkarılabilecek en uygun sonuç aşağıdakilerden hangisidir?",
           ["Eğitim fırsatları, özel gereksinimli bireylerin çalışma hayatına katılmasını ve kendine güvenmesini destekleyebilir.", "İlçedeki diğer kursların öğrenci sayısı azalmış olabilir; çünkü gençler bu kursları tercih etmeye başlamıştır.", "Kursu bitiren gençlerin hepsi kesinlikle iş bulmuştur; iş bulamayan hiçbir genç kalmamıştır.", "Gençlerin özgüveninin artmasının tek nedeni bilgisayar kursudur; el sanatları kursunun bu sonuçta hiçbir etkisi olmamıştır."], "A", "zor", "Tip3f", "uzun şıklı + çıkarım", "metin", None, "a",
           "Eğitim, bağımsız yaşamın ve çalışma hayatının temelidir.", "Kurs sonrasında gençlerin bir bölümü iş bulmuş ve özgüvenleri artmıştır. Bu, eğitim fırsatlarının çalışma hayatına katılımı destekleyebileceğini gösterir. Cevap A.",
           {"B": "Metinde diğer kurslarla ilgili bir bilgi yoktur; bu çıkarım metne dayanmaz.", "C": "Metinde gençlerin bir bölümünün iş bulduğu söylenmektedir.", "D": "İki kurs birlikte etkili olmuştur; tek neden gösterilemez."}))

S.append(Q("Her yıl 3 Aralık'ta, özel gereksinimli bireylerin haklarına ve toplumsal hayata katılımlarına dikkat çekmek amacıyla anılan güne ne ad verilir?",
           ["Dünya Engelliler Günü", "Dünya Sağlık Günü", "İnsan Hakları Günü", "Dünya Çevre Günü"], "A", "orta", "Tip4a", "bağlam + bilgi", "metin", None, "a",
           "Farkındalık günleri toplumun dikkatini önemli konulara çeker.", "3 Aralık, özel gereksinimli bireylerin haklarına dikkat çekmek için Dünya Engelliler Günü olarak anılır. Cevap A.",
           {"B": "Dünya Sağlık Günü 7 Nisan'dır.", "C": "İnsan Hakları Günü 10 Aralık'tır.", "D": "Dünya Çevre Günü 5 Haziran'dır."}))

G[f"{T}_13"] = sutun_grafik("Bir yüzme kulübündeki özel gereksinimli sporcu sayısı", ["2022", "2023", "2024", "2025"], [10, 15, 25, 30], eksen="Sporcu sayısı", ymax=35, adim=5, deger_yaz=True)
S.append(Q("Grafikte bir yüzme kulübündeki özel gereksinimli sporcu sayısının yıllara göre değişimi gösterilmiştir.\n\nSporcu sayısının en çok arttığı iki yıl arasındaki artış kaçtır?",
           ["10", "5", "20", "30"], "A", "orta", "Tip5a", "grafikli + işlem", "grafik", f"gorseller/{T}_13.svg", "a",
           "Ardışık yıllar arasındaki farklar karşılaştırılır.", "Artışlar: 2022-2023 arası 5, 2023-2024 arası 10, 2024-2025 arası 5'tir. En çok artış 10'dur. Cevap A.",
           {"B": "Diğer yıllar arasındaki artıştır.", "C": "2022 ile 2025 arasındaki toplam artıştır.", "D": "2025 yılındaki sporcu sayısıdır."}, cizim=cz("sütun grafik", "Yüzme kulübü", "kod (svg)")))

G[f"{T}_14"] = akis([("1", "Gezi yerini seçmek"), ("2", "Gezi yerinin erişimini incelemek"), ("3", "?"), ("4", "Geziyi herkesle birlikte yapmak")], yon='yatay')
S.append(Q("Görseldeki akışta, sınıfında tekerlekli sandalye kullanan bir öğrenci bulunan bir öğretmenin gezi planlama adımları gösterilmiştir. Üçüncü kutu boş bırakılmıştır.\n\nBoş kutuya aşağıdakilerden hangisi yazılmalıdır?",
           ["Rampalı bir gezi aracı ayarlamak", "Tekerlekli sandalye kullanan öğrenciyi okulda bırakmak", "Gezi yerini araştırmadan geziye çıkmak", "Geziyi iptal etmek"], "A", "orta", "Tip3i", "görselli + sıralama", "şema", f"gorseller/{T}_14.svg", "c",
           "Planlama herkesin katılımını gözetmelidir.", "Gezi yerinin erişilebilirliği araştırıldıktan sonra herkesin binebileceği rampalı bir araç ayarlanır; ardından gezi herkesle birlikte yapılır. Cevap A.",
           {"B": "Bu öğrenciyi dışlar.", "C": "Araştırma 2. adımda yapılmıştır.", "D": "Gezi 4. adımda yapılmaktadır."}, cizim=cz("akış", "Gezi planı", "kod (svg)")))

anahtar_s(S, 3606, {6: "B"})
yaz_set(KAZ, T, BAS + "Test 06", OC, S, G)
