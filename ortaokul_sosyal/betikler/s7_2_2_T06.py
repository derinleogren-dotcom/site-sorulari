from s7_2_2_ortak import *
G = {}; S = []; T = "T06"

G[f"{T}_01"] = v05()
S.append(Q("Görselde aralarında anlaşmazlık bulunan iki ülkenin temsilcileri ile Türkiye'nin temsilcisi bir masa etrafında gösterilmiştir. Turuncu bayrakçık Türkiye'yi temsil etmektedir.\n\nGörüşmede A ve C ile B'nin rolleri karşılaştırıldığında aşağıdakilerden hangisi söylenebilir?",
           ["A ve C anlaşmazlığın taraflarıdır; B ise taraflar arasında uzlaşma arayan arabulucudur.", "A, B ve C anlaşmazlığın taraflarıdır.", "B anlaşmazlığın taraflarından biridir; A ve C arabulucudur.", "A ve C görüşmeyi yönetmektedir; B yalnızca izleyicidir."], "A", "orta", "Tip3e", "görselli + karşılaştırma", "resim", f"gorseller/{T}_01.svg", "a",
           "Arabulucu taraflardan biri değildir; taraflar arasında köprü kurar.", "Turuncu bayrakçık ortadaki B'nin önündedir; B Türkiye'nin temsilcisidir. A ve C anlaşmazlık içindeki ülkelerin temsilcileridir. Cevap A.",
           {"B": "Türkiye anlaşmazlığın tarafı değildir.", "C": "B Türkiye'yi temsil eder ve arabulucudur.", "D": "Görüşmede arabulucu B'dir."}, cizim=cz("sahne", "Barış görüşmesi (V05)")))

G[f"{T}_02"] = v07()
S.append(Q("Görselde Türkiye'nin desteğiyle kurak bir bölgede açılan bir su kuyusu gösterilmiştir.\n\nBu çalışma en çok hangi soruna yönelik bir çözümdür?",
           ["İnsanların temiz suya ulaşamaması", "Okyanuslarda plastik atıkların birikmesi", "Şehirlerde trafik sıkışıklığı yaşanması", "Kutuplardaki buzulların erimesi"], "A", "kolay", "Tip2c", "görselli + ilişki", "resim", f"gorseller/{T}_02.svg", "a",
           "Su kuyuları temiz suya erişim sorununa çözümdür.", "Kurak bölgede açılan su kuyusu, bölgede yaşayanların temiz suya ulaşmasını sağlar. Cevap A.",
           {"B": "Su kuyusu okyanus kirliliğiyle ilgili değildir.", "C": "Görselde şehir ya da trafik yoktur.", "D": "Su kuyusu buzulların erimesini önlemez."}, cizim=cz("sahne", "Su kuyusu (V07)")))

G[f"{T}_03"] = v10("Buzulların erimesi", fs=58)
S.append(Q("Görselde ortadaki termometre küresel ısınmayı, çevresindeki kutular ise küresel ısınmanın sonuçlarını göstermektedir: sel, kuraklık, insanların yaşadıkları yeri terk etmek zorunda kalması ve buzulların erimesi.\n\nGörseldeki bilgilere göre küresel ısınmayla ilgili en uygun değerlendirme aşağıdakilerden hangisidir?",
           ["Etkileri farklı bölgelere ve alanlara yayıldığı için ülkelerin iş birliğiyle çözülmesi gereken bir sorundur.", "Yalnızca tek bir ülkeyi etkileyen ve o ülkenin tek başına çözebileceği bir sorundur.", "Hiçbir olumsuz sonucu olmayan bir doğa olayıdır.", "Yalnızca buzulları etkileyen, insanları ilgilendirmeyen bir durumdur."], "A", "orta", "Tip3j", "görselli + değerlendirme", "şema", f"gorseller/{T}_03.svg", "c",
           "Küresel sorunlar ortak çaba gerektirir.", "Görselde küresel ısınmanın sel, kuraklık, göç ve buzulların erimesi gibi farklı sonuçları vardır. Bu kadar geniş etkili bir sorun ülkelerin birlikte çalışmasını gerektirir. Cevap A.",
           {"B": "Sonuçlar dünyanın farklı yerlerini etkiler.", "C": "Görseldeki sonuçların hepsi olumsuzdur.", "D": "Göç ve sel insanları doğrudan etkiler."}, cizim=cz("neden-sonuç", "Küresel ısınma (V10)")))

G[f"{T}_04"] = v12()
S.append(Q("Görseldeki akışta, kuraklık ve yoksulluk yaşayan bir ülkeye yapılan yardımın adımları gösterilmiştir.\n\nBir okuldaki öğrencilerin harçlıklarından bu ülke için bağış yapması akıştaki hangi adıma örnektir?",
           ["Yardım toplama", "Sorunu belirleme", "Ulaştırma", "Kalıcı çözüm"], "A", "kolay", "Tip2d", "görselli + sınıflama", "şema", f"gorseller/{T}_04.svg", "b",
           "Her çalışma, sürecin ilgili adımına yerleştirilir.", "Bağış yapmak, yardım için kaynak toplamaktır. Bu, kumbarayla gösterilen \"Yardım toplama\" adımıdır. Cevap A.",
           {"B": "Sorunu belirleme, ihtiyaçların incelenmesidir.", "C": "Ulaştırma, yardımların bölgeye taşınmasıdır.", "D": "Kalıcı çözüm, okul gibi uzun vadeli yatırımlardır."}, cizim=cz("akış", "Yardım süreci (V12)")))

G[f"{T}_05"] = tablo_svg(["Hizmet", "Örnek"], [["Barınma", "Geçici barınma merkezleri ve konutlar"], ["Sağlık", "Hastanelerde ücretsiz muayene ve aşı"], ["Eğitim", "Sığınmacı çocukların okula kaydedilmesi"]], genis=[200, 620], ust="Türkiye'nin sığınmacılara sağladığı bazı hizmetler")
S.append(Q("Tabloda Türkiye'nin ülkesine sığınan insanlara sağladığı bazı hizmetler gösterilmiştir.\n\nTablodaki bilgileri anlamını değiştirmeden en doğru biçimde ifade eden cümle aşağıdakilerden hangisidir?",
           ["Türkiye, sığınmacılara barınma, sağlık ve eğitim alanlarında hizmet sunmaktadır.", "Türkiye, sığınmacılara yalnızca barınma imkânı sağlamaktadır.", "Sığınmacı çocuklar Türkiye'de okula gidememektedir.", "Türkiye, sığınmacıların bütün ihtiyaçlarını tamamen karşılamış ve hiçbir sorun kalmamıştır."], "A", "orta", "Tip5d", "tablolu + yeniden ifade", "tablo", f"gorseller/{T}_05.svg", "c",
           "Tablodaki bilgiler eksiksiz ve abartısız aktarılır.", "Tabloda barınma, sağlık ve eğitim olmak üzere üç hizmet vardır. A seçeneği bunları eksiksiz ve abartısız aktarır. Cevap A.",
           {"B": "Tabloda sağlık ve eğitim hizmetleri de vardır.", "C": "Tabloda çocukların okula kaydedildiği yazmaktadır.", "D": "\"Bütün ihtiyaçlar tamamen\" ifadesi tabloya dayanmayan bir abartıdır."}, cizim=cz("tablo", "Sığınmacılara hizmetler", "kod (svg)")))

G[f"{T}_06"] = kartlar([("1. kavram: İnsani yardım", "Zor durumdaki insanların yiyecek, su, barınma ve sağlık gibi temel ihtiyaçlarının karşılanması", {}), ("2. kavram: Arabuluculuk", "Aralarında anlaşmazlık bulunan tarafların barışçıl yollarla uzlaşmasına yardım edilmesi", {})], sutun=1, baslik="Kavram kartları")
S.append(Q("Kartlarda iki kavram ve tanımları verilmiştir.\n\nAşağıdaki durumlardan hangisi 1. kavrama (insani yardım) örnektir?",
           ["Selden etkilenen insanlara içme suyu ve gıda dağıtılması", "İki ülkenin temsilcilerinin görüşme masasında bir araya getirilmesi", "Taraflar arasında ateşkes için görüşme yapılması", "Anlaşmazlığın çözümü için taraflara uzlaşma önerisi sunulması"], "A", "orta", "Tip4d", "görselli + kavram ayırt etme", "kart", f"gorseller/{T}_06.svg", "a",
           "İnsani yardım temel ihtiyaçları karşılar; arabuluculuk uzlaşma arar.", "Su ve gıda dağıtmak temel ihtiyaçları karşılamaktır; bu insani yardımdır. Diğer seçenekler arabuluculuğa örnektir. Cevap A.",
           {"B": "Tarafları bir araya getirmek arabuluculuktur.", "C": "Ateşkes görüşmesi arabuluculuktur.", "D": "Uzlaşma önerisi sunmak arabuluculuktur."}, cizim=cz("kartlar", "Kavramlar", "kod (svg)")))

S.append(Q("Bölgesel ve küresel sorunlarla ilgili şu ifadeler verilmiştir:\n\nI. Küresel ısınma, kuraklık ve sellerin artmasına yol açabilir.\nII. Küresel sorunların çözümü için ülkelerin iş birliği gerekir.\nIII. Bölgesel sorunlar yalnızca bir şehri etkiler.\n\nBu ifadelerden hangileri doğrudur?",
           ["I ve II", "Yalnız I", "Yalnız III", "II ve III"], "A", "orta", "Tip1", "öncüllü + bilgi", "metin", None, "b",
           "Bölgesel sorunlar bir bölgeyi ya da birkaç ülkeyi etkileyebilir.", "Küresel ısınma kuraklık ve seli artırabilir (I). Küresel sorunlar iş birliği gerektirir (II). Bölgesel sorunlar bir bölgeyi ya da birkaç ülkeyi etkileyebilir; yalnızca bir şehirle sınırlı değildir (III yanlış). Cevap A.",
           {"B": "II de doğrudur.", "C": "III yanlıştır.", "D": "III yanlıştır."}))

S.append(Q("Aşağıdakilerden hangisi bir ülkede yaşanan savaşın komşu ülkelere etkilerinden biri değildir?",
           ["Komşu ülkelerde gece ile gündüzün süresinin değişmesi", "Komşu ülkelere göç yaşanması", "Ülkeler arasındaki ticaretin azalması", "Sınır bölgelerinde güvenlik sorunlarının artması"], "A", "kolay", "Tip3a", "olumsuz + bilgi", "metin", None, "a",
           "Bölgesel sorunlar komşu ülkeleri de etkiler.", "Gece ile gündüzün süresi Dünya'nın hareketlerine bağlıdır; savaşla ilgisi yoktur. Cevap A.",
           {"B": "Savaş göçe neden olur.", "C": "Savaş ticareti olumsuz etkiler.", "D": "Savaş sınır güvenliğini etkiler."}, kok_tipi="olumsuz"))

G[f"{T}_09"] = balonlar([("Arda", "Türkiye başka ülkelere yalnızca para yardımı yapar; başka hiçbir katkısı yoktur.", dict(kiz=False, giysi=PAL[3], sac=0))])
S.append(Q("Görselde Arda'nın düşüncesi verilmiştir. Arda'nın düşüncesi yanlıştır.\n\nArda'nın düşüncesini düzeltmek için aşağıdakilerden hangisi söylenmelidir?",
           ["Türkiye; arama kurtarma, sağlık hizmeti, arabuluculuk ve kalkınma projeleri gibi farklı yollarla da katkı sağlar.", "Türkiye hiçbir ülkeye yardım etmez.", "Türkiye yalnızca kendi şehirlerine yardım eder.", "Yardımlar yalnızca uluslararası kuruluşlar tarafından yapılır."], "A", "orta", "Tip3d", "görselli + düzeltme", "konuşma", f"gorseller/{T}_09.svg", "c",
           "Türkiye sorunların çözümüne çok yönlü katkı sağlar.", "Türkiye para yardımının yanında arama kurtarma ekipleri, sahra hastaneleri, arabuluculuk ve su kuyusu gibi kalkınma projeleriyle katkı sağlar. Cevap A.",
           {"B": "Türkiye birçok ülkeye yardım ulaştırır.", "C": "Türkiye başka ülkelere de yardım eder.", "D": "Ülkeler de doğrudan yardım ulaştırır."}, cizim=cz("konuşma balonu", "Arda'nın düşüncesi", "kod (svg)")))

S.append(Q("Salgın hastalıklar ortaya çıktığında ülkeler aşı ve ilaç geliştirmek için bilim insanlarının çalışmalarını birbiriyle paylaşır.\n\nÜlkeler bu bilgileri hiç paylaşmasaydı aşağıdakilerden hangisi beklenirdi?",
           ["Aşı ve ilaç geliştirmek daha uzun sürer, salgınla mücadele zorlaşırdı.", "Salgın daha kısa sürede sona ererdi.", "Aşılar daha hızlı geliştirilirdi.", "Salgın hiçbir ülkeye yayılmazdı."], "A", "orta", "Tip3c", "bağlam + varsayım", "metin", None, "c",
           "Bilgi paylaşımı küresel sorunlarla mücadeleyi hızlandırır.", "Bilgi paylaşılmazsa her ülke çalışmaya baştan başlamak zorunda kalır; aşı ve ilaç geliştirmek uzar. Cevap A.",
           {"B": "Paylaşım olmazsa mücadele uzar.", "C": "Paylaşım olmazsa aşılar daha geç geliştirilir.", "D": "Bilgi paylaşımı salgının yayılmasıyla ilgili değildir."}))

S.append(Q("\"2010 yılında Türkiye ve Finlandiya'nın öncülüğünde Birleşmiş Milletlerde 'Arabuluculuk Dostları Grubu' kuruldu. Bu grup, ülkeler ve topluluklar arasındaki anlaşmazlıkların barışçıl yollarla çözülmesini desteklemektedir.\"\n\nBu metinden çıkarılabilecek en uygun sonuç aşağıdakilerden hangisidir?",
           ["Türkiye, anlaşmazlıkların barışçıl yollarla çözülmesini uluslararası düzeyde desteklemektedir.", "Bu grubun kurulmasıyla dünyadaki bütün anlaşmazlıklar tamamen sona ermiş ve hiçbir çatışma kalmamıştır.", "Gruba yalnızca Avrupa ülkeleri katılmış olabilir; çünkü grubu kuran ülkelerden biri Avrupa'dadır.", "Türkiye, anlaşmazlıkların yalnızca güç kullanılarak çözülmesi gerektiğini savunmaktadır."], "A", "zor", "Tip3f", "uzun şıklı + çıkarım", "metin", None, "c",
           "Türkiye barışçıl çözümleri destekler.", "Türkiye, anlaşmazlıkların barışçıl yollarla çözülmesini destekleyen bir grubun kurulmasına öncülük etmiştir. Cevap A.",
           {"B": "Metinde böyle bir bilgi yoktur; bu bir abartıdır.", "C": "Metinde gruba hangi ülkelerin katıldığına dair bilgi yoktur; bu ihtimal metne dayanmaz.", "D": "Metin barışçıl çözümü anlatmaktadır."}))

S.append(Q("Bir yerde uzun süre yeterli yağış düşmemesi sonucunda su kaynaklarının azalmasına ne ad verilir?",
           ["Kuraklık", "Sel", "Deprem", "Çığ"], "A", "kolay", "Tip4a", "kavram", "metin", None, "a",
           "Kuraklık yağış azlığından kaynaklanır.", "Uzun süre yağış düşmemesiyle su kaynaklarının azalması kuraklıktır. Cevap A.",
           {"B": "Sel aşırı yağışla oluşur.", "C": "Deprem yer kabuğundaki hareketlerle oluşur.", "D": "Çığ kar kütlesinin kaymasıdır."}))

G[f"{T}_13"] = sutun_grafik("Bir okulda toplanan yardım kolisi", ["Ocak", "Şubat", "Mart", "Nisan"], [15, 20, 25, 40], eksen="Koli sayısı", ymax=45, adim=5, deger_yaz=True)
S.append(Q("Grafikte bir okulda dört ay boyunca afet bölgesi için toplanan yardım kolisi sayısı gösterilmiştir.\n\nBir ayda toplanan ortalama koli sayısı kaçtır?",
           ["25", "40", "100", "20"], "A", "orta", "Tip5a", "grafikli + işlem", "grafik", f"gorseller/{T}_13.svg", "b",
           "Ortalama, toplamın değer sayısına bölünmesiyle bulunur.", "15 + 20 + 25 + 40 = 100. 100 ÷ 4 = 25. Cevap A.",
           {"B": "En çok koli toplanan ayın değeridir.", "C": "Dört ayın toplamıdır.", "D": "Şubat ayının değeridir."}, cizim=cz("sütun grafik", "Yardım kolileri", "kod (svg)")))

G[f"{T}_14"] = akis([("1", "Bir ülkede savaş çıkar"), ("2", "?"), ("3", "İnsanlar komşu ülkeye ulaşır"), ("4", "Barınma ve sağlık hizmeti verilir")], yon='yatay')
S.append(Q("Görseldeki akışta, savaş nedeniyle yaşanan bir göçün adımları gösterilmiştir. İkinci kutu boş bırakılmıştır.\n\nBoş kutuya aşağıdakilerden hangisi yazılmalıdır?",
           ["İnsanlar güvenli bir yere gitmek için yola çıkar", "Savaş sona erer ve herkes evine döner", "Sığınmacılar okula kaydedilir", "Barınma merkezleri kapatılır"], "A", "kolay", "Tip3i", "görselli + sıralama", "şema", f"gorseller/{T}_14.svg", "a",
           "Göç, güvenli bir yere ulaşma amacıyla başlar.", "Savaş çıkınca insanlar güvenli bir yere gitmek için yola çıkar, ardından komşu ülkeye ulaşır. Cevap A.",
           {"B": "Savaş sürerken göç yaşanmaktadır.", "C": "Okula kayıt, ülkeye ulaştıktan sonradır.", "D": "Barınma merkezleri sığınmacılar için açılır."}, cizim=cz("akış", "Göç süreci", "kod (svg)")))

anahtar_s(S, 3736, {6: "A"})
yaz_set(KAZ, T, BAS + "Test 06", OC, S, G)
