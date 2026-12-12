from s7_1_2_ortak import *
G = {}; S = []; T = "T03"

G[f"{T}_01"] = v08(["Rampa", "Sesli kitap", "İşaret dili kulübü", "Kabartma harita"])
S.append(Q("Görselde bir sınıfın, okullarını özel gereksinimli öğrenciler için daha erişilebilir yapmak amacıyla hazırladığı fikir panosu gösterilmiştir.\n\nPanodaki fikirlerden hangisi işitme yetersizliği olan öğrencilerle iletişimi kolaylaştırmaya yöneliktir?",
           ["İşaret dili kulübü", "Rampa", "Sesli kitap", "Kabartma harita"], "A", "kolay", "Tip2a", "görselli + eşleştirme", "resim", f"gorseller/{T}_01.svg", "c",
           "İşaret dili, işitme yetersizliği olan bireylerle iletişimi sağlar.", "İşaret dili kulübünde öğrenciler işaret dilini öğrenir ve işitme yetersizliği olan arkadaşlarıyla daha kolay iletişim kurar. Cevap A.",
           {"B": "Rampa tekerlekli sandalye kullananlara yöneliktir.", "C": "Sesli kitap görme yetersizliği olanlara yöneliktir.", "D": "Kabartma harita görme yetersizliği olanlara yöneliktir."}, cizim=cz("sahne + notlar", "Fikir panosu (V08)")))

G[f"{T}_02"] = vv("V09", isaret={0: "1", 1: "2", 2: "3"})
S.append(Q("Görselde dört katlı bir binanın kesiti gösterilmiştir. 1 numara merdivenleri, 2 numara asansörü, 3 numara giriş rampasını göstermektedir.\n\nTekerlekli sandalye kullanan bir bireyin binaya girip en üst kata çıkabilmesi için hangi numaralı düzenlemeleri kullanması gerekir?",
           ["2 ve 3", "1 ve 2", "Yalnız 1", "1 ve 3"], "A", "orta", "Tip2b", "görselli + uygulama", "kesit", f"gorseller/{T}_02.svg", "a",
           "Tekerlekli sandalyeyle merdiven kullanılamaz.", "Birey binaya rampadan (3) girer, üst kata asansörle (2) çıkar. Merdivenler (1) tekerlekli sandalyeyle kullanılamaz. Cevap A.",
           {"B": "Merdiven tekerlekli sandalyeyle kullanılamaz.", "C": "Merdiven tekerlekli sandalyeyle kullanılamaz.", "D": "Merdiven tekerlekli sandalyeyle kullanılamaz; asansör gereklidir."}, cizim=cz("kesit", "Bina erişilebilirliği (V09)")))

G[f"{T}_03"] = v11(["Kitap okuma", "Afiş hazırlama", "Resim", "Spor"])
S.append(Q("Bir okulda düzenlenen farkındalık haftasında öğrenciler, özel gereksinimli arkadaşlarıyla birlikte yapılacak etkinliklere gönüllü olmuştur. Resimli grafikte etkinliklere göre gönüllü öğrenci sayıları gösterilmiştir. Her simge 2 öğrenciyi, yarım simge 1 öğrenciyi gösterir.\n\nGrafiğe göre aşağıdakilerden hangisi doğrudur?",
           ["Spor etkinliğine gönüllü olanlar, resim etkinliğine gönüllü olanlardan 2 fazladır.", "Afiş hazırlamaya 3 öğrenci gönüllü olmuştur.", "En az öğrenci spor etkinliğine gönüllü olmuştur.", "Toplam 13 öğrenci gönüllü olmuştur."], "A", "orta", "Tip5c", "grafikli + yorum", "grafik", f"gorseller/{T}_03.svg", "a",
           "Resimli grafikte simge sayısı anahtardaki değerle çarpılır.", "Kitap okuma 4 × 2 = 8, afiş 3 × 2 = 6, resim 2,5 × 2 = 5, spor 3,5 × 2 = 7 öğrencidir. Spor (7) resimden (5) 2 fazladır. Cevap A.",
           {"B": "Afiş hazırlamaya 3 × 2 = 6 öğrenci gönüllü olmuştur.", "C": "En az öğrenci (5) resim etkinliğine gönüllü olmuştur.", "D": "Toplam 8 + 6 + 5 + 7 = 26 öğrencidir; 13 simge sayısıdır."}, cizim=cz("resimli grafik", "Gönüllüler (V11)")))

G[f"{T}_04"] = vv("V12", bant={0: "1", 1: "2", 2: "3", 3: "4"})
S.append(Q("Görseldeki simgeler, özel gereksinimli bireyler için fırsat eşitliğine yönelik bir proje hazırlamanın adımlarını sırasıyla göstermektedir.\n\nKitap simgesiyle gösterilen 2. adım aşağıdakilerden hangisidir?",
           ["Benzer girişimleri incelemek", "Sorunu fark etmek", "Yeni fikir üretmek", "Fikri paylaşmak"], "A", "kolay", "Tip2c", "görselli + simge yorumlama", "şema", f"gorseller/{T}_04.svg", "b",
           "Yeni fikir üretmeden önce benzer örnekler incelenir.", "Sorun fark edildikten sonra daha önce yapılmış benzer girişimler incelenir; kitap simgesi araştırmayı temsil eder. Cevap A.",
           {"B": "Sorunu fark etmek büyüteçle gösterilen 1. adımdır.", "C": "Yeni fikir üretmek ampulle gösterilen 3. adımdır.", "D": "Fikri paylaşmak panoyla gösterilen 4. adımdır."}, cizim=cz("akış", "Proje adımları (V12)")))

G[f"{T}_05"] = tablo_svg(["Yetersizlik türü", "Bir düzenleme örneği"], [["Görme yetersizliği", "Sesli trafik ışığı"], ["İşitme yetersizliği", "Işıklı yangın alarmı"], ["Bedensel yetersizlik", "?"]], genis=[340, 420], ust="Düzenleme örnekleri")
S.append(Q("Tabloda bazı yetersizlik türleri ve bu bireyler için yapılan düzenlemelere örnekler verilmiştir. Bir yer soru işaretiyle gösterilmiştir.\n\nSoru işaretli yere aşağıdakilerden hangisi yazılmalıdır?",
           ["Bina girişine rampa yapılması", "Kitapların kabartma yazıyla basılması", "Filmlere sesli betimleme eklenmesi", "Duyuruların işaret diliyle yapılması"], "A", "kolay", "Tip5d", "tablolu + tamamlama", "tablo", f"gorseller/{T}_05.svg", "b",
           "Bedensel yetersizliği olan bireyler için fiziksel düzenlemeler yapılır.", "Rampa, tekerlekli sandalye kullananların binaya girmesini sağlar; bedensel yetersizliğe yönelik bir düzenlemedir. Cevap A.",
           {"B": "Kabartma yazı görme yetersizliğine yöneliktir.", "C": "Sesli betimleme görme yetersizliğine yöneliktir.", "D": "İşaret dili işitme yetersizliğine yöneliktir."}, cizim=cz("tablo", "Düzenleme örnekleri", "kod (svg)")))

G[f"{T}_06"] = kartlar([("Sorun", "Okul bahçesindeki oyun alanına giden yol çakıl taşlarıyla kaplıdır. Tekerlekli sandalye kullanan Kerem bu yüzden oyun alanına gidememektedir.", {})], sutun=1, numara=False, baslik="Okul meclisine gelen bir sorun")
S.append(Q("Kartta okul meclisine iletilen bir sorun verilmiştir.\n\nBu soruna yönelik en uygun çözüm önerisi aşağıdakilerden hangisidir?",
           ["Oyun alanına giden yolun düz ve sert bir zeminle kaplanması", "Kerem'in teneffüslerde sınıfta kalması", "Oyun alanının bütün öğrencilere kapatılması", "Yola daha çok çakıl taşı dökülmesi"], "A", "kolay", "Tip3k", "görselli + çözüm seçme", "kart", f"gorseller/{T}_06.svg", "c",
           "Çözüm, sorunun nedenini ortadan kaldırmalıdır.", "Sorunun nedeni çakıllı yoldur. Yol düz ve sert bir zeminle kaplanırsa Kerem de oyun alanına gidebilir. Cevap A.",
           {"B": "Bu öneri Kerem'in oyun hakkını kısıtlar.", "C": "Bu öneri herkesi oyundan mahrum bırakır.", "D": "Bu öneri sorunu büyütür."}, cizim=cz("bilgi kartı", "Okul meclisi sorunu", "kod (svg)")))

S.append(Q("Özel gereksinimli bireyler için fırsat eşitliğinin sağlanmasıyla ilgili şu ifadeler verilmiştir:\n\nI. Bireylerin yeteneklerini geliştirip topluma katkı sunmasını kolaylaştırır.\nII. Toplumda dayanışmanın güçlenmesine katkı sağlar.\nIII. Bireylerin bağımsız yaşama imkânını artırır.\n\nBu ifadelerden hangileri doğrudur?",
           ["Yalnız I", "Yalnız II", "I ve II", "I, II ve III"], "D", "orta", "Tip1", "öncüllü + önem", "metin", None, "a",
           "Fırsat eşitliği hem bireye hem topluma yarar sağlar.", "Fırsat eşitliği bireylerin yeteneklerini geliştirmesini (I), toplumsal dayanışmayı (II) ve bağımsız yaşamayı (III) destekler. Cevap D.",
           {"A": "II ve III de doğrudur.", "B": "I ve III de doğrudur.", "C": "III de doğrudur."}))

S.append(Q("Aşağıdakilerden hangisi işitme yetersizliği olan bireyler için yapılan düzenlemelerden biri değildir?",
           ["Asansör düğmelerinin kabartma yazılı yapılması", "Televizyon programlarına işaret dili tercümanı eklenmesi", "Filmlerin altyazılı yayımlanması", "Havalimanlarında anonsların yazılı ekranlarda da gösterilmesi"], "A", "orta", "Tip3a", "olumsuz + sınıflama", "metin", None, "b",
           "İşitme yetersizliği olan bireyler için görsel ve yazılı destek sağlanır.", "Kabartma yazılı düğmeler dokunarak okumaya yöneliktir; görme yetersizliği olan bireyler için yapılır. Cevap A.",
           {"B": "İşaret dili işitme yetersizliği olan bireylere yöneliktir.", "C": "Altyazı işitme yetersizliği olan bireylere yöneliktir.", "D": "Yazılı ekran işitme yetersizliği olan bireylere yöneliktir."}, kok_tipi="olumsuz"))

G[f"{T}_09"] = balonlar([("Selin", "Özel gereksinimli bireyler için yapılan düzenlemeler yalnızca onların işine yarar.", dict(kiz=True, giysi=PAL[3], sac=0))])
S.append(Q("Görselde Selin'in düşüncesi verilmiştir. Selin'in düşüncesi eksik ve yanlıştır.\n\nSelin'in düşüncesini düzeltmek için aşağıdakilerden hangisi söylenmelidir?",
           ["Bu düzenlemelerin çoğu herkesin işine yarar; örneğin alçak tabanlı otobüsler yaşlılara ve bebek arabalı ailelere de kolaylık sağlar.", "Bu düzenlemeler hiç kimsenin işine yaramaz.", "Bu düzenlemeler yalnızca çocukların işine yarar.", "Bu düzenlemeler yalnızca turistler için yapılır."], "A", "orta", "Tip3d", "görselli + düzeltme", "konuşma", f"gorseller/{T}_09.svg", "a",
           "Erişilebilir düzenlemeler toplumun tamamına yarar sağlar.", "Erişilebilirlik düzenlemeleri özel gereksinimli bireylerin yanında yaşlılar, küçük çocuklu aileler ve geçici olarak sakatlanan kişiler gibi pek çok kişinin işine yarar. Cevap A.",
           {"B": "Bu düzenlemeler pek çok kişinin işine yarar.", "C": "Yetişkinler de bu düzenlemelerden yararlanır.", "D": "Düzenlemeler toplumun bütün bireyleri içindir."}, cizim=cz("konuşma balonu", "Selin'in düşüncesi", "kod (svg)")))

S.append(Q("Ülkemizde pek çok özel gereksinimli öğrenci, diğer öğrencilerle aynı sınıflarda eğitim görmektedir.\n\nÖzel gereksinimli öğrenciler diğer öğrencilerden tamamen ayrı ortamlarda eğitim görseydi aşağıdakilerden hangisi beklenirdi?",
           ["Öğrencilerin farklılıkları tanıma ve birlikte yaşamayı öğrenme fırsatı azalırdı.", "Öğrencilerin birbirini anlaması kolaylaşırdı.", "Okullarda hiçbir erişilebilirlik düzenlemesine ihtiyaç kalmazdı.", "Bütün öğrencilerin başarısı kesinlikle artardı."], "A", "orta", "Tip3c", "bağlam + varsayım", "metin", None, "a",
           "Birlikte eğitim, farklılıklara saygıyı ve dayanışmayı güçlendirir.", "Aynı sınıfta eğitim, öğrencilerin farklılıkları tanımasını ve birlikte yaşamayı öğrenmesini sağlar. Ayrı ortamlarda bu fırsat azalırdı. Cevap A.",
           {"B": "Ayrı ortamlar birbirini tanımayı zorlaştırır.", "C": "Ayrı ortamlarda da erişilebilirlik düzenlemeleri gerekir.", "D": "Bu kesin ve dayanaksız bir yargıdır."}))

S.append(Q("Bir şehirde \"Engelsiz Park\" açılmıştır. Parkta sesli rehberler, kabartma yazılı haritalar ve tekerlekli sandalyeyle kullanılabilen oyun araçları bulunmaktadır. Park açıldıktan sonra parkı ziyaret eden özel gereksinimli çocuk sayısı artmış, aileler çocukların birlikte oynadığını söylemiştir.\n\nBu bilgilerden çıkarılabilecek en uygun sonuç aşağıdakilerden hangisidir?",
           ["Erişilebilir ortamlar, farklı gereksinimleri olan çocukların birlikte vakit geçirmesini kolaylaştırabilir.", "Şehirdeki diğer parkların ziyaretçi sayısı azalmış olabilir; çünkü insanlar yalnızca bu parka gitmeye başlamıştır.", "Ziyaretçi sayısının artmasının tek nedeni sesli rehberlerdir; oyun araçlarının bu sonuçta hiçbir etkisi olmamıştır.", "Özel gereksinimli çocuklar yalnızca bu parkta oynayabilir; diğer parkların bu çocuklara uygun hâle getirilmesi mümkün değildir."], "A", "zor", "Tip3f", "uzun şıklı + çıkarım", "metin", None, "b",
           "Erişilebilir ortamlar sosyal hayata katılımı artırır.", "Düzenlemelerden sonra özel gereksinimli çocukların parka gelişi artmış ve çocuklar birlikte oynamaya başlamıştır. Bu, erişilebilir ortamların birlikte vakit geçirmeyi kolaylaştırdığını gösterir. Cevap A.",
           {"B": "Metinde diğer parklarla ilgili bir bilgi yoktur; bu çıkarım metne dayanmaz.", "C": "Düzenlemeler birlikte etkili olmuştur; tek neden gösterilemez.", "D": "Diğer parklar da uygun hâle getirilebilir."}))

S.append(Q("Görme yetersizliği olan bireylerin parmak uçlarıyla dokunarak okuyup yazmasını sağlayan kabartma noktalı alfabeye ne ad verilir?",
           ["Braille alfabesi", "Mors alfabesi", "Göktürk alfabesi", "Latin alfabesi"], "A", "kolay", "Tip4a", "bağlam + kavram", "metin", None, "b",
           "Braille alfabesi XIX. yüzyılda Louis Braille tarafından geliştirilmiştir.", "Kabartma noktalarla dokunarak okunan alfabeye Braille alfabesi denir. Cevap A.",
           {"B": "Mors alfabesi kısa ve uzun sinyallerle haberleşmeyi sağlar.", "C": "Göktürk alfabesi eski Türklerin kullandığı alfabedir.", "D": "Latin alfabesi kabartma noktalı değildir."}))

G[f"{T}_13"] = sutun_grafik("Farkındalık panosuna yazılan öneri sayısı", ["5. sınıf", "6. sınıf", "7. sınıf", "8. sınıf"], [12, 18, 24, 10], eksen="Öneri sayısı", ymax=26, adim=2, deger_yaz=True)
S.append(Q("Grafikte bir okulda, özel gereksinimli öğrenciler için okulun nasıl daha erişilebilir olabileceğine dair farkındalık panosuna yazılan öneri sayıları sınıf düzeylerine göre gösterilmiştir.\n\nEn çok öneri yazan sınıf düzeyinin öneri sayısı, en az öneri yazan sınıf düzeyininkinden kaç fazladır?",
           ["14", "12", "6", "34"], "A", "kolay", "Tip5a", "grafikli + işlem", "grafik", f"gorseller/{T}_13.svg", "c",
           "Fark, büyük değerden küçük değerin çıkarılmasıyla bulunur.", "En çok öneri 7. sınıfta (24), en az öneri 8. sınıfta (10) yazılmıştır. 24 − 10 = 14. Cevap A.",
           {"B": "7. sınıf ile 5. sınıf arasındaki farktır.", "C": "7. sınıf ile 6. sınıf arasındaki farktır.", "D": "İki değerin toplamıdır."}, cizim=cz("sütun grafik", "Farkındalık panosu", "kod (svg)")))

G[f"{T}_14"] = akis([("1", "Okul binasını gezmek"), ("2", "Engel oluşturan yerleri not etmek"), ("3", "?"), ("4", "Sonuçları sınıfta sunmak")], yon='yatay')
S.append(Q("Görseldeki akışta, okullarını erişilebilirlik açısından inceleyen bir öğrenci grubunun çalışma adımları gösterilmiştir. Üçüncü kutu boş bırakılmıştır.\n\nBoş kutuya aşağıdakilerden hangisi yazılmalıdır?",
           ["Her engel için bir çözüm önerisi yazmak", "Notları sunmadan çöpe atmak", "Okul binasını yeniden gezmeden çalışmayı bitirmek", "Engelleri görmezden gelmek"], "A", "orta", "Tip3i", "görselli + sıralama", "şema", f"gorseller/{T}_14.svg", "c",
           "Sorunlar belirlendikten sonra çözüm önerileri geliştirilir.", "Grup engelleri not ettikten sonra her biri için çözüm önerisi yazmalı, ardından sonuçları sınıfta sunmalıdır. Cevap A.",
           {"B": "Notları atmak sunumu imkânsız kılar.", "C": "Bu adım çalışmayı tamamlamaz; çözüm önerisi gerekir.", "D": "Engeller 2. adımda belirlenmiştir; görmezden gelinmemelidir."}, cizim=cz("akış", "Erişilebilirlik gözlemi", "kod (svg)")))

anahtar_s(S, 3603, {6: "D"})
yaz_set(KAZ, T, BAS + "Test 03", OC, S, G)
