from s7_4_1_ortak import *
G = {}; S = []; T = "T04"
g = lambda n: f"gorseller/{T}_{n:02d}.svg"

G[f"{T}_01"] = v02()
S.append(Q("Görselin sol bölümünde bir hükümdar çadırı, sağ bölümünde ise Türk bayrağının dalgalandığı meclis binası ve seçim sandığı gösterilmiştir. Bir öğrenci bu görsele \"Egemenlik kayıtsız şartsız milletindir.\" başlığını koymuştur.\n\nÖğrencinin seçtiği başlık görselin hangi bölümünü açıklamaktadır?",
    ["Yalnızca sağ bölümünü", "Yalnızca sol bölümünü", "Her iki bölümünü de", "Hiçbir bölümünü"], "A", "orta", "Tip2c", "görselli + başlık uygunluğu", "önce/sonra", g(1), "a",
    "Millî egemenlikte yönetme yetkisi millete aittir; millet bu yetkiyi seçtiği meclis aracılığıyla kullanır.", "Meclis ve sandık millî egemenliği gösterir. Hükümdar çadırı ise egemenliğin bir kişide olduğu saltanatı temsil eder. Cevap A.",
    {"B": "Hükümdar çadırı saltanatı temsil eder.", "C": "Sol bölüm millî egemenliği göstermez.", "D": "Sağ bölüm millî egemenliği gösterir."}, cizim=cz("önce/sonra", "Saltanattan cumhuriyete (V02)")))

G[f"{T}_02"] = v11()
S.append(Q("Grafikte 7. sınıf öğrencilerinin hazırlamak istedikleri panonun konusu simgelerle gösterilmiştir. Simgeler soldan sağa seçim sandığı (demokratik devlet), terazi (hukuk devleti), hastane (sosyal devlet), cami-kilise-havra (laik devlet) ve kitaptır (anayasa).\n\nHukuk devleti ve sosyal devlet konularını seçen öğrencilerin toplamı kaçtır?",
    ["14", "11", "16", "18"], "A", "kolay", "Tip5a", "grafikli + işlem", "grafik", g(2), "a",
    "Grafikteki değerler eksenden okunur.", "Terazi 8, hastane 6 öğrenci; toplam 8 + 6 = 14. Cevap A.",
    {"B": "Hastane ve laiklik toplamıdır (6 + 5).", "C": "Sandık ve hastane toplamıdır (10 + 6).", "D": "Sandık ve terazi toplamıdır (10 + 8)."}, cizim=cz("sütun grafik", "Pano tercihi (V11)")))

G[f"{T}_03"] = v09()
S.append(Q("Görselde bir sınıfta yapılan başkanlık seçimi gösterilmiştir. Çetelede kırmızı aday 12, mavi aday 9, sarı aday 5 oy almıştır. Seçimi kırmızı aday kazanmıştır. Seçimden sonra mavi ve sarı adaylar yeni başkanı tebrik etmiş ve sınıf işlerinde ona yardım edeceklerini söylemiştir.\n\nAdayların bu davranışı demokrasinin aşağıdaki ilkelerinden hangisine uygundur?",
    ["Seçim sonucuna saygı göstermek", "Oyları gizli kullanmak", "Seçimi her yıl tekrarlamak", "Yalnız çoğunluğun görüşünü dinlemek"], "A", "orta", "Tip3n", "görselli + davranış değerlendirme", "resim", g(3), "c",
    "Demokraside seçimi kaybedenler sonuca saygı gösterir; kazananlar azınlığın haklarını da gözetir.", "Kaybeden adayların kazananı tebrik edip destek vermesi seçim sonucuna saygıdır. Cevap A.",
    {"B": "Gizli oy, oy verme anıyla ilgilidir.", "C": "Davranış seçim sıklığıyla ilgili değildir.", "D": "Demokraside azınlığın görüşü de dinlenir."}, cizim=cz("sahne", "Sınıf seçimi (V09)")))

G[f"{T}_04"] = v05()
S.append(Q("Görselde belediye görevlisinin yaşlı bir kadına gıda kolisi verdiği, yolda bir ambulansın ve okul servisinin bulunduğu bir sokak gösterilmiştir.\n\nGörseldeki uygulamalar Türkiye Cumhuriyeti'nin hangi niteliğiyle ilgilidir?",
    ["Sosyal devlet", "Laik devlet", "Demokratik devlet", "Hukuk devleti"], "A", "kolay", "Tip2a", "görselli + nitelik belirleme", "resim", g(4), "b",
    "Sosyal devlet; sağlık, eğitim ve sosyal yardım hizmetleriyle vatandaşın refahını sağlar.", "Gıda yardımı, ambulans (sağlık) ve okul servisi (eğitim) sosyal devlet uygulamalarıdır. Cevap A.",
    {"B": "Laiklik inanç özgürlüğüyle ilgilidir.", "C": "Demokrasi seçim ve özgürlüklerle ilgilidir.", "D": "Hukuk devleti yargı ve kanunlarla ilgilidir."}, cizim=cz("sahne", "Sosyal hizmetler (V05)")))

G[f"{T}_05"] = v08()
S.append(Q("Zaman şeridinde soldan sağa şu gelişmeler simgelerle gösterilmiştir:\n1 TBMM'nin açılması (1920)\n2 Cumhuriyet'in ilanı (1923)\n3 1924 Anayasası'nın (Teşkilât-ı Esasiye Kanunu) kabulü\n4 Kadınlara milletvekili seçme ve seçilme hakkının verilmesi (1934)\n5 Laiklik ilkesinin anayasaya girmesi (1937)\n\nCumhuriyet'in ilanı ile laiklik ilkesinin anayasaya girmesi arasında kaç yıl geçmiştir?",
    ["14", "3", "11", "17"], "A", "kolay", "Tip5d", "görselli + süre hesaplama", "zaman şeridi", g(5), "a",
    "Zaman şeridinde iki olay arasındaki süre yıllar çıkarılarak bulunur.", "1937 − 1923 = 14 yıl. Cevap A.",
    {"B": "1937 − 1934'tür.", "C": "1934 − 1923'tür.", "D": "1937 − 1920'dir."}, cizim=cz("zaman şeridi", "Gelişmeler (V08)")))

G[f"{T}_06"] = v10()
S.append(Q("Kartlarda numaralarla şu simgeler gösterilmiştir: 1 seçim sandığı, 2 terazi, 3 hastane, 4 cami-kilise-havra, 5 ambulans, 6 gazete, 7 okul, 8 gıda kolisi. Ceren kartları \"Demokratik devlet\" ve \"Laik devlet\" kutularına yerleştirecektir.\n\nCeren hangi kartları bu iki kutuya yerleştirmelidir?",
    ["Demokratik: 1 ve 6 – Laik: 4", "Demokratik: 1 ve 2 – Laik: 4", "Demokratik: 6 ve 7 – Laik: 4 ve 8", "Demokratik: 1 – Laik: 4 ve 6"], "A", "orta", "Tip2e", "görselli + çoklu sınıflama", "kart", g(6), "b",
    "Seçim ve basın özgürlüğü demokrasinin, inanç özgürlüğü laikliğin göstergesidir.", "Sandık (1) ve gazete (6) demokratik devleti, ibadethaneler (4) laik devleti temsil eder. Cevap A.",
    {"B": "Terazi hukuk devletidir.", "C": "Okul ve koli sosyal devlettir.", "D": "Gazete basın özgürlüğüdür; demokrasiyle ilgilidir."}, cizim=cz("kartlar", "Sınıflama kartları (V10)")))

S.append(Q("Atatürk'ün \"Hâkimiyet bilakaydüşart milletindir.\" sözü TBMM'nin salonunda yer almaktadır.\n\nBu sözün meclis salonunda bulunmasıyla aşağıdakilerden hangisi vurgulanmaktadır?",
    ["Mecliste görev yapan milletvekillerinin, kanun yapma yetkisini milletten aldığı ve millet adına kullandığı", "Meclisin, ülkeyi yöneten bir ailenin isteklerini yerine getirmek için kurulmuş bir kurum olduğu", "Milletvekillerinin bir kez seçildikten sonra hayatları boyunca görevde kalacakları", "Mecliste yapılacak bütün kanunların din kurallarına uygun olarak hazırlanacağı"], "A", "orta", "Tip3g", "uzun şıklı + bağlam amaç", "metin", None, "c",
    "Millî egemenlik Türkiye Cumhuriyeti'nin temelidir.", "Söz \"Egemenlik kayıtsız şartsız milletindir.\" anlamına gelir. Meclis yetkisini milletten alır ve millet adına kullanır. Cevap A.",
    {"B": "Egemenlik bir aileye ait değildir.", "C": "Milletvekilleri seçimle ve belirli süre için görev yapar.", "D": "Laik devlette kanunlar din kurallarına göre yapılmaz."}))

S.append(Q("Türkiye Cumhuriyeti'nin nitelikleriyle ilgili şu bilgiler verilmiştir:\n\nI. Devletin bayrağı, şekli kanununda belirtilen beyaz ay yıldızlı al bayraktır.\nII. Türkiye Cumhuriyeti ülkesi ve milletiyle bölünmez bir bütündür.\nIII. Devlet başkanı, hanedan üyeleri arasından seçilir.\n\nBu bilgilerden hangileri Anayasa'da yer alan niteliklerdendir?",
    ["Yalnız I", "I ve II", "II ve III", "I, II ve III"], "B", "orta", "Tip1", "öncüllü + bilgi", "metin", None, "a",
    "Anayasa'nın 3. maddesi devletin bütünlüğünü ve bayrağını belirler.", "I ve II Anayasa'nın 3. maddesinde yer alır. III saltanatın özelliğidir; cumhuriyetle bağdaşmaz. Cevap B.",
    {"A": "II de Anayasa'da yer alır.", "C": "III Anayasa'da yer almaz.", "D": "III Anayasa'da yer almaz."}))

G[f"{T}_09"] = balonlar([("Kaan", "Okulumuzda öğrenci meclisi seçimi yapıldı; ben de aday oldum.", dict(kiz=False, giysi=PAL[0], sac=1)), ("Elif", "Annem, devletin kurduğu meslek kursuna ücretsiz katıldı.", dict(kiz=True, giysi=PAL[3], sac=2)), ("Can", "Dedem, haksız bulduğu bir vergi cezasına itiraz etti; mahkeme cezayı kaldırdı.", dict(kiz=False, giysi=PAL[2], sac=0))])
S.append(Q("Görselde üç öğrencinin anlattığı durumlar verilmiştir.\n\nÖğrencilerin anlattığı durumlar sırasıyla hangi niteliklerle eşleştirilmelidir?",
    ["Demokratik – Sosyal – Hukuk", "Sosyal – Demokratik – Hukuk", "Demokratik – Hukuk – Sosyal", "Hukuk – Sosyal – Demokratik"], "A", "orta", "Tip2g", "görselli + konuşma eşleştirme", "konuşma", g(9), "b",
    "Nitelikler günlük hayattaki somut durumlarla ayırt edilir.", "Seçimde aday olmak demokrasi, ücretsiz meslek kursu sosyal devlet, cezaya itiraz edip mahkemeden hak almak hukuk devletidir. Cevap A.",
    {"B": "İlk iki eşleşme yer değiştirmiştir.", "C": "Son iki eşleşme yer değiştirmiştir.", "D": "İlk ve son eşleşme yer değiştirmiştir."}, cizim=cz("konuşma balonu", "Üç durum", "kod (svg)")))

S.append(Q("Bir öğrenci şöyle demiştir: \"Bir ülkede herkes istediği inancı seçebiliyor ama devlet, inancından dolayı bazı vatandaşlarını kamu görevine almıyor.\"\n\nBu ülkede Türkiye Cumhuriyeti'nin hangi niteliğinin tam olarak uygulanmadığı söylenebilir?",
    ["Laik devlet", "Sosyal devlet", "Cumhuriyet", "Üniter devlet"], "A", "orta", "Tip3o", "bağlam + eksik nitelik", "metin", None, "c",
    "Laik devlet, inançları nedeniyle vatandaşları arasında ayrım yapmaz.", "İnanca göre kamu görevine alınmamak, devletin inançlara eşit uzaklıkta durmadığını gösterir; laiklik tam uygulanmamaktadır. Cevap A.",
    {"B": "Durum sosyal hizmetlerle ilgili değildir.", "C": "Durum yönetim biçimiyle ilgili değildir.", "D": "Durum ülkenin bütünlüğüyle ilgili değildir."}))

G[f"{T}_11"] = tablo_svg(["Uygulama", "Demokratik", "Laik", "Sosyal", "Hukuk"], [["Muhtar seçimi", "X", "", "", ""], ["Ücretsiz ders kitabı", "", "", "X", ""], ["Bağımsız mahkemeler", "", "X", "", ""], ["İnanç özgürlüğü", "", "X", "", ""]], genis=[320, 170, 130, 150, 130], ust="Selin'in çizelgesi")
S.append(Q("Selin, bazı uygulamaları Türkiye Cumhuriyeti'nin niteliklerine göre işaretlemiştir. Selin'in bir satırda yanlış işaretleme yaptığı görülmüştür.\n\nYanlış işaretlenen uygulama ve doğru niteliği aşağıdakilerden hangisidir?",
    ["Bağımsız mahkemeler – Hukuk", "Muhtar seçimi – Sosyal", "Ücretsiz ders kitabı – Demokratik", "İnanç özgürlüğü – Hukuk"], "A", "orta", "Tip5b", "tablolu + hata bulma", "tablo", g(11), "b",
    "Her uygulama ilgili olduğu nitelikle eşleştirilir.", "Bağımsız mahkemeler laiklik değil hukuk devleti niteliğidir. Diğer işaretlemeler doğrudur. Cevap A.",
    {"B": "Muhtar seçimi demokratik olarak doğru işaretlenmiştir.", "C": "Ücretsiz ders kitabı sosyal olarak doğru işaretlenmiştir.", "D": "İnanç özgürlüğü laik olarak doğru işaretlenmiştir."}, cizim=cz("tablo", "Selin'in çizelgesi", "kod (svg)")))

S.append(Q("Türkiye Cumhuriyeti'nin temel nitelikleri birbirini tamamlar. Örneğin seçimle iş başına gelen bir yönetim de kanunlara uymak zorundadır.\n\nBu örnek, hangi iki nitelik arasındaki ilişkiyi göstermektedir?",
    ["Demokratik devlet ile hukuk devleti", "Laik devlet ile sosyal devlet", "Sosyal devlet ile demokratik devlet", "Laik devlet ile hukuk devleti"], "A", "zor", "Tip3p", "bağlam + ilişkilendirme", "metin", None, "c",
    "Demokrasi ve hukukun üstünlüğü birbirini tamamlar; seçilmiş yöneticiler de hukukla sınırlıdır.", "Seçimle gelmek demokrasinin, kanunlara uymak zorunda olmak hukuk devletinin gereğidir. Cevap A.",
    {"B": "Örnekte inanç ya da sosyal hizmet yoktur.", "C": "Örnekte sosyal hizmet yoktur.", "D": "Örnekte inançla ilgili bir durum yoktur."}))

S.append(Q("Aşağıdakilerden hangisi hukuk devleti niteliğine aykırı bir durumdur?",
    ["Bir kişinin mahkeme kararı olmadan cezalandırılması", "Herkesin hakkını mahkemede arayabilmesi", "Kanunların anayasaya uygun olması", "Devletin işlemlerinin yargı denetimine açık olması"], "A", "kolay", "Tip3a", "olumsuz + aykırılık", "metin", None, "a",
    "Hukuk devletinde suç ve ceza kanunla belirlenir; kimse yargılanmadan cezalandırılamaz.", "Mahkeme kararı olmadan cezalandırma hukuk devletine aykırıdır. Diğerleri hukuk devletinin gereğidir. Cevap A.",
    {"B": "Hak arama hukuk devletinin gereğidir.", "C": "Kanunların anayasaya uygunluğu hukuk devletinin gereğidir.", "D": "Yargı denetimi hukuk devletinin gereğidir."}, kok_tipi="olumsuz"))

G[f"{T}_14"] = akis([("Sorun", "Mahallede yaşlılar için bakım hizmeti yok"), ("Talep", "Mahalleli muhtara dilekçe verir"), ("Karar", "Belediye meclisi bakım evi açılmasını oylar"), ("Sonuç", "Yaşlılara ücretsiz bakım hizmeti verilir")], yon='yatay')
S.append(Q("Akışta, bir mahalledeki sorunun çözüm süreci gösterilmiştir.\n\nBu süreçte Türkiye Cumhuriyeti'nin hangi iki niteliği birlikte görülmektedir?",
    ["Demokratik devlet ve sosyal devlet", "Laik devlet ve hukuk devleti", "Laik devlet ve sosyal devlet", "Hukuk devleti ve demokratik devlet"], "A", "zor", "Tip2h", "görselli + süreç yorumu", "şema", g(14), "c",
    "Nitelikler bir arada uygulanarak vatandaşların sorunlarına çözüm üretilir.", "Vatandaşın talebini iletmesi ve meclisin oylaması demokrasiyi, yaşlılara ücretsiz bakım sosyal devleti gösterir. Cevap A.",
    {"B": "Süreçte inanç ya da mahkeme yoktur.", "C": "Süreçte inançla ilgili bir adım yoktur.", "D": "Süreçte mahkeme yoktur."}, cizim=cz("akış", "Mahalle sorunu", "kod (svg)")))

anahtar_s(S, 3774, {7: "B"})
yaz_set(KAZ, T, BAS + "Test 04", OC, S, G)
