from s7_2_1_ortak import *
G = {}; S = []; T = "T05"

G[f"{T}_01"] = v02()
S.append(Q("Görselde bir akıllı telefonun parçalarının dünyanın farklı yerlerinde üretildiği, bu parçaların tek bir telefonda birleştirildiği gösterilmiştir.\n\nBu durum ülkeler arasında nasıl bir ilişki olduğunu ortaya koyar?",
           ["Ülkelerin üretimde birbirine bağımlı hâle gelmesi", "Ülkelerin üretimde birbirinden tamamen bağımsız olması", "Ticaretin yalnızca komşu ülkeler arasında yapılması", "Teknolojinin yalnızca tek bir ülkede gelişmesi"], "A", "orta", "Tip2c", "görselli + ilişki", "harita", f"gorseller/{T}_01.svg", "a",
           "Küresel üretim zincirleri ülkeleri birbirine bağlar.", "Bir telefonun üretimi için birçok ülkenin parçasına ihtiyaç vardır. Ülkeler üretimde birbirine bağımlıdır. Cevap A.",
           {"B": "Ülkeler birbirinin ürettiği parçalara ihtiyaç duyar.", "C": "Parçalar farklı kıtalardan gelmektedir.", "D": "Parçalar birçok ülkede üretilmektedir."}, cizim=cz("harita + ürün", "Üretim zinciri (V02)")))

G[f"{T}_02"] = v04()
S.append(Q("Görselde markette alışveriş yapan Zeynep ve annesi gösterilmiştir. Zeynep, ürünlerin etiketlerini okurken şöyle demiştir:\n\nZeynep: \"Bu kahve Brezilya'dan, bu muz Ekvador'dan gelmiş; bu çay ise Rize'de üretilmiş.\"\n\nZeynep'in sözlerini anlamını değiştirmeden özetleyen cümle aşağıdakilerden hangisidir?",
           ["Markette hem yurt dışından hem de yurt içinden gelen ürünler bulunmaktadır.", "Marketteki bütün ürünler yurt dışından gelmiştir.", "Marketteki bütün ürünler Türkiye'de üretilmiştir.", "Brezilya kahvesi Rize çayından daha lezzetlidir."], "A", "orta", "Tip3g", "görselli + özetleme", "resim", f"gorseller/{T}_02.svg", "c",
           "Özetlerken bilgiye yeni yargı eklenmez.", "Zeynep, iki ürünün yurt dışından, bir ürünün yurt içinden geldiğini söylemiştir. Markette ikisi de vardır. Cevap A.",
           {"B": "Çay Rize'de üretilmiştir.", "C": "Kahve ve muz yurt dışından gelmiştir.", "D": "Bu kişisel bir yargıdır; Zeynep lezzetten söz etmemiştir."}, cizim=cz("sahne", "Market (V04)")))

G[f"{T}_03"] = vv("V09", bant={0: "Bir fabrikadan çıkan dumanın rüzgârla taşınması"})
S.append(Q("Haritada bir fabrikadan çıkan dumanın rüzgârla doğuya doğru taşındığı gösterilmiştir.\n\nHaritadaki durumu anlatan cümlelerden hangisi nesnel ve doğrudur?",
           ["Fabrikadan çıkan duman rüzgârla birkaç ülkenin üzerine taşınmaktadır.", "Bu fabrika dünyanın en kötü fabrikasıdır.", "Duman yalnızca fabrikanın bulunduğu şehirde kalmaktadır.", "Dumanın ulaştığı ülkelerdeki herkes hastalanmıştır."], "A", "orta", "Tip2b", "harita + nesnel ifade", "harita", f"gorseller/{T}_03.svg", "c",
           "Nesnel cümle, haritada görülebilen bilgiyi aktarır.", "Haritada duman bulutları birkaç ülkenin üzerinden doğuya ilerlemektedir. A seçeneği bunu yargı katmadan aktarır. Cevap A.",
           {"B": "\"En kötü\" kişisel bir yargıdır.", "C": "Duman başka ülkelerin üzerine de taşınmaktadır.", "D": "Haritada insanların hastalandığına dair bilgi yoktur."}, cizim=cz("harita", "Hava kirliliği (V09)")))

G[f"{T}_04"] = v11(("Ekonomi", "Sağlık", "Kültür", "Çevre"))
S.append(Q("Kavram haritasında ortadaki dünya küreselleşmeyi, çevredeki simgeler küreselleşmenin etkilediği alanları göstermektedir. Kaan simgelerin yanındaki kutulara alan adlarını yazmış, ancak bir kutuda hata yapmıştır.\n\nHangi simgenin kutusunda hata vardır ve doğrusu ne olmalıdır?",
           ["Telefon · İletişim", "Gemi · Kültür", "Pizza · Çevre", "Fabrika · Ekonomi"], "A", "orta", "Tip5b", "görselli + hata bulma", "şema", f"gorseller/{T}_04.svg", "b",
           "Simgeler temsil ettikleri alanla eşleşmelidir.", "Telefon simgesi iletişimi temsil eder; kutuya \"Sağlık\" yazılması hatalıdır. Cevap A.",
           {"B": "Gemi ticareti, yani ekonomiyi temsil eder; doğru yazılmıştır.", "C": "Pizza yemek kültürünü temsil eder; doğru yazılmıştır.", "D": "Fabrika dumanı çevreyi temsil eder; doğru yazılmıştır."}, cizim=cz("kavram haritası", "Alanlar (V11)")))

G[f"{T}_05"] = tablo_svg(["Kavram", "Açıklama"], [["I. E-ticaret", "a) Derslerin internet üzerinden izlenmesi"], ["II. Uzaktan eğitim", "b) Toplumların birbirinin yemek ve müziğinden etkilenmesi"], ["III. Kültürel etkileşim", "c) İnternet üzerinden alışveriş yapılması"]], genis=[280, 600], ust="Kavramlar ve açıklamalar")
S.append(Q("Tabloda küreselleşmeyle ilgili bazı kavramlar ve açıklamaları karışık olarak verilmiştir.\n\nKavramlar ile açıklamalar aşağıdakilerin hangisinde doğru eşleştirilmiştir?",
           ["I-c, II-a, III-b", "I-a, II-c, III-b", "I-b, II-a, III-c", "I-c, II-b, III-a"], "A", "orta", "Tip4c", "tablolu + eşleştirme", "tablo", f"gorseller/{T}_05.svg", "a",
           "Kavramlar açıklamalarıyla eşleştirilir.", "E-ticaret internetten alışveriştir (I-c). Uzaktan eğitim derslerin internetten izlenmesidir (II-a). Kültürel etkileşim toplumların birbirinden etkilenmesidir (III-b). Cevap A.",
           {"B": "E-ticaret alışverişle, uzaktan eğitim derslerle ilgilidir.", "C": "E-ticaret alışverişle ilgilidir.", "D": "Uzaktan eğitim derslerle, kültürel etkileşim toplumlarla ilgilidir."}, cizim=cz("tablo", "Kavramlar", "kod (svg)")))

G[f"{T}_06"] = kartlar([("1. haber", "Bir Türk şirketi ürünlerini 40 ülkeye satmaya başladı.", {}), ("2. haber", "Bir müzik grubunun şarkısı birçok ülkede dinleniyor.", {}), ("3. haber", "Okullarda yabancı dil derslerinin saati arttı.", {})], sutun=1, baslik="Gazete haberleri")
S.append(Q("Kartlarda üç gazete haberi verilmiştir.\n\nBu haberlerden hangisi küreselleşmenin ekonomi alanındaki etkisine örnektir?",
           ["1. haber", "2. haber", "3. haber", "2. ve 3. haber"], "A", "kolay", "Tip3k", "görselli + seçme", "kart", f"gorseller/{T}_06.svg", "a",
           "Ürünlerin başka ülkelere satılması ekonomik bir etkinliktir.", "Bir şirketin ürünlerini 40 ülkeye satması dış ticaretin, yani ekonominin konusudur. Cevap A.",
           {"B": "Müzik kültür alanındadır.", "C": "Yabancı dil eğitimi eğitim ve kültür alanındadır.", "D": "Bu haberler ekonomiyle ilgili değildir."}, cizim=cz("kartlar", "Haberler", "kod (svg)")))

S.append(Q("Aşağıdakilerden hangileri küreselleşmenin sonuçları arasında gösterilebilir?\n\nI. Bir ülkede üretilen bir ürünün dünyanın birçok yerinde satılabilmesi\nII. Bir ülkede ortaya çıkan bir hastalığın kısa sürede başka ülkelere yayılabilmesi\nIII. İnsanların dünyanın farklı yerlerindeki gelişmeleri anında öğrenebilmesi",
           ["Yalnız I", "I ve II", "II ve III", "I, II ve III"], "D", "orta", "Tip1", "öncüllü + sınıflama", "metin", None, "a",
           "Küreselleşmenin hem olumlu hem olumsuz sonuçları vardır.", "Ürünlerin dünyaya yayılması (I), hastalıkların hızla yayılabilmesi (II) ve haberlerin anında öğrenilmesi (III) küreselleşmenin sonuçlarıdır. Cevap D.",
           {"A": "II ve III de küreselleşmenin sonucudur.", "B": "III de küreselleşmenin sonucudur.", "C": "I de küreselleşmenin sonucudur."}))

S.append(Q("Aşağıdakilerden hangisi küreselleşmenin tüketim alışkanlıklarına etkisine örnek değildir?",
           ["Bir ailenin bahçesinde yetiştirdiği domatesleri kendi sofrasında kullanması", "İnternetten başka bir ülkedeki mağazadan alışveriş yapılması", "Hazır yiyecek tüketiminin artması", "Farklı ülkelerin markalarının tercih edilmesi"], "A", "kolay", "Tip3a", "olumsuz + sınıflama", "metin", None, "a",
           "Kendi ürettiğini tüketmek küresel etkiyle ilgili değildir.", "Bahçede yetiştirilen domatesin evde tüketilmesi yerel bir üretim ve tüketimdir; küreselleşmenin etkisi değildir. Cevap A.",
           {"B": "Yurt dışından internetle alışveriş küreselleşmenin etkisidir.", "C": "Hazır yiyecek tüketiminin artması küresel tüketim alışkanlıklarının etkisidir.", "D": "Farklı ülkelerin markalarını tercih etmek küreselleşmenin etkisidir."}, kok_tipi="olumsuz"))

G[f"{T}_09"] = balonlar([("Duru", "Küreselleşme yüzünden yerel kültürümüzü korumamız imkânsızdır.", dict(kiz=True, giysi=PAL[4], sac=1))])
S.append(Q("Görselde Duru'nun küreselleşme ve yerel kültürle ilgili düşüncesi verilmiştir. Duru'nun düşüncesi yanlıştır.\n\nDuru'nun düşüncesini düzeltmek için aşağıdakilerden hangisi söylenmelidir?",
           ["Yerel kültür festivaller, el sanatlarının yaşatılması ve tanıtımla korunabilir; küreselleşme yerel kültürü dünyaya tanıtma imkânı da verir.", "Yerel kültür yalnızca müzelerde korunabilir.", "Yerel kültürü korumak yalnızca yaşlıların görevidir.", "Yerel kültür küreselleşmeden hiç etkilenmez."], "A", "orta", "Tip3d", "görselli + düzeltme", "konuşma", f"gorseller/{T}_09.svg", "a",
           "Yerel kültür bilinçli çabalarla korunabilir.", "Festivaller, el sanatlarının yaşatılması ve tanıtım yerel kültürü korur. Küreselleşme bu kültürün dünyaya tanıtılmasını da sağlayabilir. Cevap A.",
           {"B": "Yerel kültür günlük hayatta da yaşatılabilir.", "C": "Yerel kültürü korumak herkesin görevidir.", "D": "Yerel kültür küreselleşmeden etkilenebilir."}, cizim=cz("konuşma balonu", "Duru'nun düşüncesi", "kod (svg)")))

S.append(Q("Ülkeler, sınır tanımayan çevre sorunlarıyla mücadele etmek için uluslararası çevre anlaşmaları imzalamaktadır.\n\nBu anlaşmalar hiç yapılmasaydı aşağıdakilerden hangisi beklenirdi?",
           ["Ülkeler sınır ötesi çevre sorunlarıyla mücadelede ortak hareket etmekte zorlanırdı.", "Çevre sorunları kendiliğinden ortadan kalkardı.", "Ülkeler arasındaki çevre iş birliği artardı.", "Hava kirliliği yalnızca bir ülkede kalırdı."], "A", "orta", "Tip3c", "bağlam + varsayım", "metin", None, "a",
           "Küresel sorunlar ortak kurallar gerektirir.", "Anlaşmalar olmasaydı ülkeler ortak kurallar belirleyemez, sınır ötesi sorunlarla birlikte mücadele etmekte zorlanırdı. Cevap A.",
           {"B": "Sorunlar kendiliğinden ortadan kalkmaz.", "C": "Anlaşmalar olmasaydı iş birliği azalırdı.", "D": "Hava kirliliği sınır tanımaz."}))

S.append(Q("\"Kapadokya'ya her yıl dünyanın farklı ülkelerinden çok sayıda turist gelmektedir. Bölgede yaşayan bazı kişiler yabancı dil öğrenerek rehberlik yapmaya başlamış, yöresel yemekler sunan restoranlar açılmıştır.\"\n\nBu metinden çıkarılabilecek en uygun sonuç aşağıdakilerden hangisidir?",
           ["Uluslararası turizm, yerel halkın iş ve yaşam biçiminde değişikliklere yol açabilmektedir.", "Bölgede yaşayan herkes, yaşı ve mesleği ne olursa olsun, başka işlerini bırakıp turist rehberi olmuştur.", "Turistlerin çoğu yöresel yemekleri sevmemiş olabilir; çünkü farklı ülkelerden gelmektedirler.", "Turizm, bölgede yaşayan insanların iş ve yaşam biçiminde hiçbir değişikliğe yol açmamış, her şey eskisi gibi sürmüştür."], "A", "zor", "Tip3f", "uzun şıklı + çıkarım", "metin", None, "a",
           "Küresel etkiler yerel yaşamı değiştirebilir.", "Metne göre turistler nedeniyle bazı kişiler yabancı dil öğrenip rehberlik yapmaya başlamış, yeni restoranlar açılmıştır. Turizm yerel halkın yaşamını değiştirmiştir. Cevap A.",
           {"B": "Metinde bazı kişilerden söz edilmektedir.", "C": "Metinde turistlerin yemekleri sevip sevmediği belirtilmemiştir; bu ihtimal metne dayanmaz.", "D": "Metne göre bölgedeki yaşam değişmiştir."}))

S.append(Q("Atmosferdeki sera gazlarının artmasıyla dünyanın ortalama sıcaklığının yükselmesine ne ad verilir?",
           ["Küresel ısınma", "Erozyon", "Deprem", "Heyelan"], "A", "kolay", "Tip4a", "kavram", "metin", None, "a",
           "Küresel ısınma dünyanın tamamını etkileyen bir sorundur.", "Sera gazlarının artmasıyla dünyanın ortalama sıcaklığının yükselmesi küresel ısınmadır. Cevap A.",
           {"B": "Erozyon, toprağın aşınıp taşınmasıdır.", "C": "Deprem, yer kabuğundaki sarsıntıdır.", "D": "Heyelan, toprağın yamaçtan kaymasıdır."}))

G[f"{T}_13"] = sutun_grafik("7-C sınıfının en çok kullandığı iletişim yolu", ["Mesajlaşma", "Görüntülü konuşma", "Sesli arama", "Mektup"], [14, 8, 6, 2], eksen="Öğrenci sayısı", ymax=16, adim=2, deger_yaz=True)
S.append(Q("Grafikte bir sınıftaki öğrencilerin en çok kullandığı iletişim yolları gösterilmiştir.\n\nMesajlaşmayı kullanan öğrenci sayısı, mektubu kullanan öğrenci sayısının kaç katıdır?",
           ["7", "12", "14", "2"], "A", "kolay", "Tip5a", "grafikli + işlem", "grafik", f"gorseller/{T}_13.svg", "b",
           "Kat, büyük sayının küçük sayıya bölünmesiyle bulunur.", "Mesajlaşmayı 14, mektubu 2 öğrenci kullanmaktadır. 14 ÷ 2 = 7. Cevap A.",
           {"B": "İki değer arasındaki farktır.", "C": "Mesajlaşmayı kullanan öğrenci sayısıdır.", "D": "Mektubu kullanan öğrenci sayısıdır."}, cizim=cz("sütun grafik", "İletişim yolları", "kod (svg)")))

G[f"{T}_14"] = akis([("1", "Ürün internetten seçilir"), ("2", "?"), ("3", "Ürün kargoya verilir"), ("4", "Ürün teslim alınır")], yon='yatay')
S.append(Q("Görseldeki akışta, internet üzerinden yapılan bir alışverişin adımları gösterilmiştir. İkinci kutu boş bırakılmıştır.\n\nBoş kutuya aşağıdakilerden hangisi yazılmalıdır?",
           ["Ödeme yapılır", "Ürün iade edilir", "Ürün mağazada denenir", "Sipariş unutulur"], "A", "kolay", "Tip3i", "görselli + sıralama", "şema", f"gorseller/{T}_14.svg", "b",
           "İnternet alışverişinde ürün seçildikten sonra ödeme yapılır.", "Ürün seçildikten sonra ödeme yapılır, ardından ürün kargoya verilir. Cevap A.",
           {"B": "Ürün henüz teslim alınmadığı için iade edilemez.", "C": "İnternet alışverişinde ürün mağazada denenmez.", "D": "Sipariş unutulursa ürün kargoya verilmez."}, cizim=cz("akış", "İnternet alışverişi", "kod (svg)")))

anahtar_s(S, 3725, {6: "D"})
yaz_set(KAZ, T, BAS + "Test 05", OC, S, G)
