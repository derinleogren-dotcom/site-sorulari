import sys; sys.path.insert(0, "/mnt/project-files/ortaokul_havuz/inkilap/ITA83_ortak")
from ita83 import *
K = "İTA.8.3.1"; S = []
GDO = (34.0, 35.4, 44.5, 38.6)

# 1 · K2 · terazi · orta
S.append(Q("K2", "orta", "şema",
 "Yukarıdaki terazide, 1921 yılında Fransa'nın Güney'deki işgalini sürdürüp sürdürmeme kararını etkileyen durumlar gösterilmiştir. Terazinin sağ kefesi ağır basmıştır.\n\n"
 "<b>Terazinin sağ kefesinin ağır basması aşağıdakilerden hangisiyle sonuçlanmıştır?</b>",
 ["Fransa'nın TBMM ile Ankara Antlaşması'nı imzalaması", "Ermenistan'ın Gümrü Antlaşması'nı imzalaması",
  "İngiltere'nin Güney'deki şehirleri yeniden işgal etmesi", "Fransa'nın Hatay'ı Türkiye'ye bırakması"], "A",
 "Kayıplar, Suriye'deki sorunlar ve Sakarya Zaferi Fransa'yı TBMM ile anlaşmaya yöneltmiştir.",
 "Sol kefe: Güney'deki toprak ve çıkarlar. Sağ kefe: ağır kayıplar, Suriye'deki karışıklıklar, Sakarya Zaferi ile güçlenen TBMM. Sonuç: çekilme kararı.", "Cevap A.",
 {"B": "Karıştırılan taraf: Gümrü Ermenistan ile imzalanmıştır.", "C": "Uydurma gelişme: İngiltere bölgeye dönmemiştir.",
  "D": "Ters bilgi: Hatay sınır dışında kalmış, 1939'da katılmıştır."},
 kalip="görselli", beceri="çıkarım",
 gorsel=terazi_("Güney'deki çıkarlar", "Kayıplar, Suriye, Sakarya", egim=12), baz="terazi"))

# 2 · K1 · öncüllü · zor
S.append(Q("K1", "zor", "metin",
 "Mondros Ateşkes Antlaşması'ndan sonra İtilaf devletleri Osmanlı ordusunun terhis edilmesini ve silahların teslim edilmesini istedi. Erzurum'daki kolordunun komutanı "
 "Kâzım Karabekir ise birliklerini dağıtmadı ve silahları teslim etmedi. 1920'de TBMM'nin kararıyla Doğu harekâtını bu kolordu gerçekleştirdi.\n\n"
 "Bu bilgilere göre,\nI. Kâzım Karabekir'in tutumu Doğu Cephesi'nde düzenli bir ordunun bulunmasını sağlamıştır.\n"
 "II. Mondros'un ordunun terhisiyle ilgili hükümleri her yerde uygulanabilmiştir.\nIII. Doğu'daki başarıda Mondros sonrası alınan kararların da payı vardır.\n\n"
 "<b>yargılarından hangilerine ulaşılabilir?</b>",
 ["Yalnız I", "I ve III", "II ve III", "I, II ve III"], "B",
 "Kâzım Karabekir'in kolordusunu dağıtmaması Doğu harekâtının düzenli orduyla yapılmasını mümkün kılmıştır.",
 "I: birlikleri dağıtmadı → düzenli ordu. II: Metin tersini söylüyor. III: Mondros sonrası karar (dağıtmamak) başarıya katkı.", "Cevap B.",
 {"A": "Eksik adım: Mondros sonrası tutum ile başarı arasındaki bağ (III) da kurulabilir.", "C": "Ters çıkarım: Erzurum'da terhis uygulanmamıştır.",
  "D": "Ters çıkarım: II metinle çelişir."},
 kalip="öncüllü", kok_tipi="öncüllü"))

# 3 · K3 · olumsuz · kolay
S.append(Q("K3", "kolay", "metin",
 "<b>Aşağıdakilerden hangisi Fransa'yı Güney'deki işgali sona erdirmeye yönelten nedenlerden biri <u>değildir</u>?</b>",
 ["Ermenistan'ın Gümrü Antlaşması'nı imzalaması", "Güney'deki halk direnişinin Fransızları yıpratması",
  "Sakarya Zaferi ile TBMM'nin askerî gücünü kanıtlaması", "Fransa'nın Suriye'deki sorunlarla uğraşması"], "A",
 "Fransa'nın çekilmesinde halk direnişi, Suriye'deki sorunlar ve Sakarya Zaferi etkilidir. Gümrü, Ermenistan ile ilgilidir.",
 "B, C, D Fransa'yı etkileyen nedenlerdir; A Doğu Cephesi'ne aittir.", "Cevap A.",
 {"B": "Gerçek neden: Halk direnişi Fransızları yıpratmıştır.", "C": "Gerçek neden: Antlaşma Sakarya'dan sonra imzalanmıştır.",
  "D": "Gerçek neden: Fransa Suriye'deki karışıklıklarla uğraşıyordu."},
 kalip="metin", beceri="neden belirleme", kok_tipi="olumsuz"))

# 4 · K5 · tablo (iki sütunlu seçenek) · zor
S.append(Q("K5", "zor", "şema",
 "Yukarıdaki tabloda 1921'de imzalanan iki antlaşmanın Misakımillî açısından sonuçları gizlenmiştir.\n\n"
 "<b>Tablodaki K ve L hücrelerine yazılması gerekenler aşağıdakilerin hangisinde doğru verilmiştir?</b>",
 ["K: Batum Gürcistan'a bırakıldı. · L: Hatay sınır dışında kaldı, özel yönetim kuruldu.", "K: Hatay sınır dışında kaldı. · L: Batum Gürcistan'a bırakıldı.",
  "K: Kars Ermenistan'a bırakıldı. · L: Musul Fransa'ya bırakıldı.", "K: Batum Türkiye'ye katıldı. · L: Hatay Türkiye'ye katıldı."], "A",
 "Moskova Antlaşması ile Batum Gürcistan'a bırakılmış (Misakımillî'den ilk taviz); Ankara Antlaşması ile Hatay sınır dışında kalmış, özel yönetim kurulmuştur.",
 "K: Moskova (Mart 1921) satırı · L: Ankara (Ekim 1921) satırı.", "Cevap A.",
 {"B": "Yer değiştirme: Batum Moskova'nın, Hatay Ankara Antlaşması'nın konusudur.", "C": "Ters bilgi: Kars Türkiye'de kalmış, Musul İngiliz denetimindeydi.",
  "D": "Ters bilgi: Batum ve Hatay bu antlaşmalarla sınır dışında kalmıştır."},
 kalip="görselli + uzun şıklı", beceri="tablo okuma", uzun=True,
 gorsel=tablo(["Antlaşma", "Taraf", "Misakımillî açısından sonuç"], [["Moskova (Mart 1921)", "Sovyet Rusya", "K"], ["Ankara (Ekim 1921)", "Fransa", "L"]]), baz="ITA831_V10"))

# 5 · K6 · eşleştirme (olay-yıl) · kolay
S.append(Q("K6", "kolay", "şema",
 "Yukarıdaki şemanın sol sütununda Doğu ve Güney cephelerine ait bazı gelişmeler, sağ sütununda yıllar verilmiştir.\n\n"
 "<b>Gelişmeler yıllarla doğru eşleştirildiğinde aşağıdakilerden hangisi elde edilir?</b>",
 ["1-b, 2-c, 3-d, 4-a", "1-a, 2-b, 3-c, 4-d", "1-b, 2-c, 3-a, 4-d", "1-c, 2-b, 3-d, 4-a"], "A",
 "Kars'ın alınması 1920 · Ankara Antlaşması 1921 · Hatay'ın katılması 1939 · Kahraman unvanı 1973.",
 "1 Kars → b 1920 · 2 Ankara → c 1921 · 3 Hatay → d 1939 · 4 Kahraman → a 1973.", "Cevap A.",
 {"B": "Eşleştirme hatası: Sol ve sağ sütun sırayla eşleştirilmiş.", "C": "Karıştırılan yıl: Hatay 1939'da katılmış, Kahraman unvanı 1973'te verilmiştir.",
  "D": "Karıştırılan yıl: Kars 1920'de alınmış, Ankara Antlaşması 1921'de imzalanmıştır."},
 kalip="görselli", beceri="eşleştirme", sira_sabit=True,
 gorsel=eslestir(["Kars'ın alınması", "Ankara Antlaşması", "Hatay'ın yurda katılması", "Maraş'a 'Kahraman' unvanı"], ["1973", "1920", "1921", "1939"]), baz="ITA831_V14"))

# 6 · K7 · kartlar · orta
S.append(Q("K7", "orta", "şema",
 "Yukarıdaki kartlarda Doğu sınırımızın oluşma sürecindeki gelişmeler karışık olarak verilmiştir.\n\n<b>Kartların eskiden yeniye doğru sıralanışı aşağıdakilerden hangisidir?</b>",
 ["III - I - IV - II", "I - III - IV - II", "III - IV - I - II", "III - I - II - IV"], "A",
 "Sevr (Ağustos 1920) → Kâzım Karabekir'in harekâtı (Eylül-Kasım 1920) → Gümrü (Aralık 1920) → Kars Antlaşması (Ekim 1921).",
 "III Sevr · I harekât · IV Gümrü · II Kars Antlaşması.", "Cevap A.",
 {"B": "Kronoloji: Harekât, Sevr'den sonradır.", "C": "Kronoloji: Gümrü, harekâtın sonucudur.", "D": "Kronoloji: Kars Antlaşması (1921), Gümrü'den (1920) sonradır."},
 kalip="görselli", beceri="kronoloji", sira_sabit=True,
 gorsel=kartlar(["Kâzım Karabekir komutasındaki kolordu Doğu harekâtına başladı.", "Kars Antlaşması ile doğu sınırı kesinleşti.",
                 "Sevr Antlaşması ile Doğu'da bir Ermeni devleti kurulması öngörüldü.", "Ermenistan ile Gümrü Antlaşması imzalandı."]), baz="ITA831_V12"))

# 7 · K8 · kavram · orta
S.append(Q("K8", "kolay", "şema",
 "Yukarıdaki kavram haritasında Doğu Cephesi ile ilgili bilgiler verilmiş, bir dal boş bırakılmıştır.\n\n<b>Boş dala aşağıdakilerden hangisi yazılabilir?</b>",
 ["Kâzım Karabekir komutasındaki düzenli ordu savaştı.", "Halk, Kuvayımilliye birlikleriyle direndi.", "Fransızlarla ateşkes yapıldı.", "Ankara Antlaşması ile kapandı."], "A",
 "Doğu Cephesi'nde Kâzım Karabekir komutasındaki düzenli ordu Ermenistan'a karşı savaşmıştır.",
 "Dallar: Ermenistan'a karşı · Sarıkamış-Kars-Gümrü alındı · Gümrü Antlaşması ile kapandı · boş.", "Cevap A.",
 {"B": "Karıştırılan cephe: Halk direnişi Güney'in özelliğidir.", "C": "Karıştırılan cephe: Fransızlarla ateşkes Güney'le ilgilidir.",
  "D": "Karıştırılan antlaşma: Ankara Antlaşması Güney'i kapatmıştır."},
 kalip="görselli", beceri="kavram ilişkilendirme",
 gorsel=kavram("Doğu Cephesi", ["Ermenistan'a karşı mücadele", "Sarıkamış, Kars ve Gümrü alındı", "Gümrü Antlaşması ile kapandı", "?"]), baz="ITA831_V16"))

# 8 · K9 · D/Y · orta
S.append(Q("K9", "orta", "metin",
 "• Moskova Antlaşması ile Batum'un Gürcistan'a bırakılması, Misakımillî'den verilen ilk tavizdir.\n"
 "• Gümrü Antlaşması'ndan sonra Ermenistan'da yönetim değişmiştir.\n"
 "• Ankara Antlaşması ile Güney sınırımız Misakımillî'ye tam olarak uygun çizilmiştir.\n"
 "• Kars Antlaşması'nı TBMM, Kafkas cumhuriyetleriyle imzalamıştır.\n\n"
 "<b>Yukarıdaki yargılar sırasıyla doğru (D) ya da yanlış (Y) olarak değerlendirildiğinde aşağıdakilerden hangisi elde edilir?</b>",
 ["D - D - Y - D", "D - Y - Y - D", "Y - D - Y - D", "D - D - D - D"], "A",
 "Batum ilk tavizdir; Ermenistan'da Sovyet yönetimi kurulmuştur; Hatay sınır dışında kalmıştır; Kars Antlaşması Kafkas cumhuriyetleriyle imzalanmıştır.",
 "1 D · 2 D · 3 Y (Hatay sınır dışında) · 4 D.", "Cevap A.",
 {"B": "Bilgi eksikliği: Ermenistan'da yönetim değişikliği Gümrü'nün uygulanamamasının nedenidir.", "C": "Bilgi eksikliği: Batum'un bırakılması ilk tavizdir.",
  "D": "Karıştırılan bilgi: Hatay sınır dışında kaldığı için III yanlıştır."},
 kalip="metin", beceri="doğru-yanlış", sira_sabit=True))

# 9 · K10 · mektup (eski belge) · zor
S.append(Q("K10", "zor", "belge",
 "Yukarıdaki temsilî mektup, 1920 yılında Urfa'da yaşayan bir gencin İstanbul'daki ağabeyine yazdığı varsayılarak hazırlanmıştır. Mektuptaki bilgilerden biri tarihsel olarak hatalıdır.\n\n"
 "<b>Mektuptaki hatalı bilgi aşağıdakilerden hangisidir?</b>",
 ["Kars'ın alınmasıyla Urfa'daki Fransız garnizonunun çekildiği", "Ali Saip Bey'in halkı örgütlediği",
  "Çevre köylerden gönüllülerin geldiği", "Fransızların şehirden çekilmek zorunda kaldığı"], "A",
 "Urfa, Nisan 1920'de halkın direnişiyle kurtulmuştur; Kars ise Ekim 1920'de alınmıştır. Doğu'daki gelişmeler Urfa'nın kurtuluşuyla ilgili değildir.",
 "Mektup: Ali Saip Bey'in önderliği, köylerden gönüllüler, Fransızların çekilmesi; 'Kars'ın alınması haberi üzerine çekildiler' ifadesi kronolojik olarak hatalı.", "Cevap A.",
 {"B": "Doğru bilgi: Ali Saip Bey Urfa direnişinin önderidir.", "C": "Doğru bilgi: Çevre köylerden destek gelmiştir.",
  "D": "Doğru bilgi: Fransızlar Nisan 1920'de çekilmiştir."},
 kalip="görselli + uzun şıklı", beceri="hata bulma", uzun=True,
 gorsel=belge_("eski", ["Ağabeyciğim, Ali Saip Bey halkı örgütledi; çevre köylerden gönüllüler geldi. Fransızlar şehri terk etmek zorunda kaldı. "
                         "Duyduğumuza göre Kars'ın alındığı haberi gelince Fransız garnizonu korkup çekilmiş. Nisan 1920"], fs=34), baz="belge:eski"))

# 10 · K13 · balon (eleştirel değerlendirme) · zor
S.append(Q("K13", "zor", "şema",
 "Öğretmen, Ankara Antlaşması'nı “olumlu ve olumsuz yönleriyle” değerlendirmelerini istemiştir. Öğrencilerin değerlendirmeleri yukarıda verilmiştir.\n\n"
 "<b>Hangi öğrenci antlaşmanın Misakımillî açısından olumsuz bir yönünü dile getirmiştir?</b>",
 ["Emre", "Ece", "Kerem", "Hiçbiri"], "B",
 "Ankara Antlaşması ile Hatay'ın sınır dışında kalması, Misakımillî açısından olumsuz bir sonuçtur.",
 "Emre: Fransa'nın tanıması (olumlu) · Ece: Hatay'ın sınır dışında kalması (olumsuz) · Kerem: Güney Cephesi'nin kapanması (olumlu).", "Cevap B.",
 {"A": "Olumlu yön: Tanınma TBMM için bir kazanımdır.", "C": "Olumlu yön: Cephenin kapanması birliklerin Batı'ya kaydırılmasını sağlamıştır.",
  "D": "Hatalı değerlendirme: Ece'nin söylediği olumsuz bir yöndür."},
 kalip="görselli", beceri="eleştirel değerlendirme", sira_sabit=True,
 gorsel=ogrenciler(["emre", "ece", "kerem"], ["Bir İtilaf devleti TBMM'yi ilk kez tanıdı.", "Hatay, sınırlarımızın dışında kaldı.", "Güney'deki birlikler Batı'ya gönderilebildi."]),
 baz="ITA831_V11"))

# 11 · H1 · harita (Musul) · orta
S.append(Q("H1", "orta", "şema",
 "Yukarıdaki haritada bazı yerler numaralandırılmıştır. 1919'da İngiltere ile Fransa arasında yapılan anlaşmaya göre İngiltere bu yerlerden birini kendi denetiminde tutmuş, "
 "diğerlerindeki askerlerini çekip bölgeyi Fransa'ya bırakmıştır.\n\n<b>İngiltere'nin kendi denetiminde tuttuğu yer haritada hangi numarayla gösterilmiştir?</b>",
 ["I", "II", "III", "IV"], "D",
 "Suriye İtilafnamesi (1919) ile İngiltere Musul'u elinde tutmuş; Maraş, Antep ve Urfa'yı Fransa'ya bırakmıştır.",
 "I Maraş · II Antep · III Urfa · IV Musul.", "Cevap D.",
 {"A": "Ters bilgi: Maraş Fransızlara bırakılmıştır.", "B": "Ters bilgi: Antep Fransızlara bırakılmıştır.", "C": "Ters bilgi: Urfa Fransızlara bırakılmıştır."},
 kalip="görselli", beceri="harita okuma", sira_sabit=True,
 gorsel=harita(GDO, [("I", SEHIR["Maraş"], "Maraş"), ("II", SEHIR["Antep"], "Antep"), ("III", SEHIR["Urfa"], "Urfa"), ("IV", SEHIR["Musul"], "Musul")], yazilar=[("Akdeniz", (34.9, 35.8), 38)]),
 baz="harita:guneydogu"))

# 12 · Tip3c · metin · zor
S.append(Q("Tip3c", "zor", "metin",
 "Bir öğrenci şu bilgileri bir araya getirmiştir:\n– Gümrü Antlaşması'yla Kars ve çevresi Türkiye'ye bırakıldı.\n– Ermenistan'da kısa süre sonra yönetim değişti ve Gümrü uygulanamadı.\n\n"
 "Öğrenci bu bilgilerden “Gümrü uygulanamasa da Kars, Türkiye sınırları içinde kalmıştır.” sonucuna varmıştır.\n\n"
 "<b>Öğrencinin bu sonuca ulaşabilmesi için aşağıdakilerden hangisini de bilmesi gerekir?</b>",
 ["Kars Antlaşması ile Kars'ın Türkiye'de kaldığını", "Kâzım Karabekir'in Doğu Cephesi komutanı olduğunu",
  "Ermenistan'ın Sevr'i geçersiz saydığını", "Doğu harekâtının Eylül 1920'de başladığını"], "A",
 "Gümrü uygulanamayınca doğu sınırı Ekim 1921'deki Kars Antlaşması ile kesinleşmiş, Kars Türkiye'de kalmıştır.",
 "Elde edilen bilgi: Gümrü uygulanamadı. Eksik halka: sınırı belirleyen sonraki antlaşma.", "Cevap A.",
 {"B": "Bağ kurmuyor: Komutan bilgisi sınırla ilgili değildir.", "C": "Bağ kurmuyor: Gümrü uygulanamadığı için bu bilgi sonucu desteklemez.",
  "D": "Bağ kurmuyor: Harekâtın başlangıç tarihi sınırı göstermez."},
 kalip="metin", beceri="ek bilgi belirleme"))

# 13 · Tip3k · grafik (temsilî) · orta
S.append(Q("Tip3k", "orta", "grafik",
 "Yukarıdaki temsilî grafikte 1920-1921 yıllarında Kafkasya üzerinden Anadolu'ya ulaşan yardımların miktarı gösterilmiştir.\n\n"
 "<b>Bu grafik aşağıdaki araştırma sorularından hangisine cevap aramak için en uygun kanıttır?</b>",
 ["Doğu'da güvenliğin sağlanması, dışarıdan gelen yardımların Anadolu'ya ulaşmasını nasıl etkilemiştir?", "Doğu Cephesi'nde hangi komutan görev yapmıştır?",
  "Güney'de hangi şehirler unvan almıştır?", "Gümrü Antlaşması'nın maddeleri nelerdir?"], "A",
 "Grafik zaman içinde yardım miktarındaki değişimi gösterir; Doğu'nun kapanmasıyla (Aralık 1920) ilişkilendirilebilir.",
 "Yardım miktarı Aralık 1920'den sonra belirgin biçimde artıyor.", "Cevap A.",
 {"B": "Grafikte yok: Komutan bilgisi verilmemiştir.", "C": "Grafikte yok: Unvanlar Güney'le ilgilidir.", "D": "Grafikte yok: Antlaşma maddeleri grafikle gösterilemez."},
 kalip="grafikli", beceri="kanıt-soru uyumu",
 gorsel=cizgi(["Ağu 1920", "Eki 1920", "Ara 1920", "Şub 1921", "Nis 1921"], [("Ulaşan yardım (temsilî birim)", [5, 8, 20, 45, 60])], "Yardım (temsilî)",
              baslik="Kafkasya üzerinden gelen yardım (temsilî)", ylim=(0, 70)),
 baz="grafik", cizim=dict(tur="çizgi grafik", tarif="5-8-20-45-60 temsilî.", sizdirma="Yok", durum="cizildi", cizen="matplotlib")))

# 14 · K4 · hesaplama · kolay
S.append(Q("K4", "kolay", "metin",
 "Fransızlar, İngilizlerin yerine 30 Ekim 1919'da Maraş'a yerleşti. 21 Ocak 1920'de başlayan halk ayaklanması 22 gün sürdü ve Fransızlar şehri terk etmek zorunda kaldı.\n\n"
 "<b>Buna göre Fransızların Maraş'tan çekildiği tarih aşağıdakilerden hangisidir?</b>",
 ["12 Şubat 1920", "21 Ocak 1920", "2 Şubat 1920", "12 Mart 1920"], "A",
 "21 Ocak + 22 gün = 12 Şubat 1920 (Ocak 31 gündür: 21 Ocak'tan 31 Ocak'a 10 gün, kalan 12 gün Şubat).", "21 Ocak'tan itibaren 22 gün sayılır.", "12 Şubat 1920. Cevap A.",
 {"B": "Hesap hatası: Ayaklanmanın başladığı gün alınmış.", "C": "Hesap hatası: Ocak ayından kalan gün sayısı yanlış hesaplanmış (22 − 20 gibi).",
  "D": "Hesap hatası: Bir ay fazla eklenmiş."},
 kalip="metin", beceri="hesaplama"))

# 15 · S1 · sahne (şehir savunması, 2. kullanım) + söz · orta
S.append(Q("S1", "orta", "resim",
 "Yukarıdaki görselde Güney'deki bir şehrin surları önünde toplanan halk canlandırılmıştır. Görselin üst kısmına bir not eklenmiştir.\n\n"
 "<b>Görsel ve not birlikte değerlendirildiğinde Güney Cephesi için aşağıdakilerden hangisi söylenebilir?</b>",
 ["Mücadele, toplumun farklı kesimlerinin katılımıyla yürütülmüştür.", "Mücadeleyi yalnız düzenli ordu birlikleri yürütmüştür.",
  "Halk, işgalcilerle iş birliği yapmıştır.", "Savaş, Gümrü Antlaşması ile sona ermiştir."], "A",
 "Güney Cephesi'nde direniş, toplumun bütün kesimlerinin katılımıyla yürütülmüştür.",
 "Görsel: çiftçi, esnaf, kadın ve gönüllü asker. Not: hepsi savunmanın neferi.", "Cevap A.",
 {"B": "Ters bilgi: Güney'de düzenli ordu yoktu.", "C": "Ters bilgi: Halk işgalcilere direnmiştir.", "D": "Karıştırılan antlaşma: Gümrü Doğu'ya aittir."},
 kalip="görselli + bağlam", beceri="görsel-metin yorumlama", baglam=True, gorsel=sahne("ITA.8.3.1", "sehir_savunma", yazilar=[((330, 330, 940, 170), "Burada yalnız üniformalı olan asker değildir; çiftçi, esnaf, kadın da bu savunmanın neferidir.", 32)]), baz="ITA831_V03"))

set_yaz(K, 8, S)
