from arac import *
S = []
ISG = (["İngiltere", "Fransa", "İtalya", "Yunanistan"], [6, 2, 2, 1])
# 1 K2 liman · kolay
S.append(q("görselli", "kolay", "K2",
 "Görselde 30 Ekim 1918'de Osmanlı Devleti ile İtilaf devletleri arasında bir ateşkes antlaşmasının imzalandığı limandaki İngiliz zırhlısı canlandırılmıştır.\n\n"
 "<b>Bu antlaşma ve imzalandığı yer aşağıdakilerin hangisinde birlikte verilmiştir?</b>",
 ["Mondros Ateşkes Antlaşması - Limni Adası", "Brest-Litovsk Antlaşması - Limni Adası", "Mondros Ateşkes Antlaşması - İstanbul", "Sevr Antlaşması - Paris"],
 ["Karıştırılan antlaşma: Brest-Litovsk Rusya ile imzalanmıştır.", "Yer hatası: Mondros, Limni Adası'ndaki Mondros limanında imzalanmıştır.", "Karıştırılan antlaşma: Sevr 1920'de imzalanmıştır."],
 "Mondros Ateşkes Antlaşması 30 Ekim 1918'de Limni Adası'nın Mondros limanında Agamemnon zırhlısında imzalanmıştır.", "30 Ekim 1918 + liman → Mondros, Limni.",
 g=("ust", "V01", []), beceri="görsel yorumlama"))

# 2 K1 öncüllü · orta
S.append(q("öncüllü", "orta", "K1",
 "Mondros Ateşkes Antlaşması'nın bazı maddeleri şunlardır:\n\n"
 "I. Çanakkale ve İstanbul boğazlarındaki istihkâmlar İtilaf devletlerince işgal edilecek.\nII. Osmanlı ordusu, sınırların korunması ve iç güvenlik için gerekli olanlar dışında terhis edilecek.\n"
 "III. İtilaf devletlerine ait savaş esirleri serbest bırakılacak.\nIV. Telgraf, telsiz ve demiryolları İtilaf devletlerinin denetimine bırakılacak.\n\n"
 "<b>Bu maddelerden hangileri, Osmanlı Devleti'nin işgallere karşı direnme imkânını ortadan kaldırmaya yöneliktir?</b>",
 ["I ve II", "I, II ve IV", "II ve III", "III ve IV"],
 ["Eksik değerlendirme: IV, haberleşme ve ulaşımı da denetim altına alır.", "Ters değerlendirme: Esirlerin serbest bırakılması direnme gücüyle ilgili değildir.", "Ters değerlendirme: III direnme gücünü doğrudan etkilemez."],
 "Mondros ile Osmanlı Devleti'nin ordusu, savunma noktaları, haberleşmesi ve ulaşımı İtilaf denetimine girmiştir.", "I, II, IV direnme gücünü yok eder; III değil.", cevap="B", beceri="çıkarım"))

# 3 K3 işgal haritası · orta
S.append(q("görselli", "orta", "K3",
 "Haritada Mondros Ateşkes Antlaşması'ndan sonra İtilaf devletlerinin işgal ettiği bazı yerler renkli noktalarla gösterilmiştir (mavi: İngiltere, mor: Fransa, yeşil: İtalya, turuncu: Yunanistan).\n\n"
 "<b>Haritaya göre aşağıdakilerden hangisi söylenemez?</b>",
 ["Yunanistan Doğu Anadolu'da işgal yapmıştır.", "İngiltere, en çok yeri işgal eden devlettir.", "İtalya, Antalya ve Konya çevresini işgal etmiştir.", "İşgaller Anadolu'nun farklı bölgelerine yayılmıştır."],
 ["Harita okuma: Mavi noktalar en fazladır.", "Harita okuma: Yeşil noktalar Antalya ve Konya'dadır.", "Harita okuma: Noktalar batıdan doğuya dağılmıştır."],
 "Mondros'tan sonra İngiltere İstanbul, Musul ve Güneydoğu'da; Fransa Adana ve Mersin'de; İtalya Antalya ve Konya'da; Yunanistan İzmir'de işgal yapmıştır.", "Turuncu nokta yalnız İzmir'de.",
 g=("ust", "V02", []), kok_tipi="olumsuz", beceri="harita okuma"))

# 4 K13 halk balon · orta
S.append(q("görselli", "orta", "K13",
 "Görselde soldan sağa yaşlı bir adam, bir kadın ve bir esnaf, Mondros'tan sonra yaşanan işgallerle ilgili düşüncelerini söylemektedir.\n\n"
 "<b>Hangi kişinin düşüncesi, Müdafaa-i Hukuk cemiyetlerinin amacıyla uyumludur?</b>",
 ["Yalnız kadın", "Yalnız yaşlı adam", "Kadın ve esnaf", "Yaşlı adam ve esnaf"],
 ["Ters değerlendirme: İtilaf'a sığınmak millî bir tutum değildir.", "Ters değerlendirme: Manda isteği millî cemiyetlerin amacına aykırıdır.", "Ters değerlendirme: İki kişi de millî tutum göstermemektedir."],
 "Müdafaa-i Hukuk cemiyetleri, bölgelerini işgallere karşı halkın gücüyle savunmayı amaçlamıştır.", "Yalnız kadın direnişi savunur.",
 g=("ust", "V07", ["İtilaf devletlerinin insafına sığınmaktan başka çaremiz yok.", "Cemiyete katılıp toprağımızı kendimiz savunmalıyız.", "Amerikan mandasını kabul edersek kurtuluruz."], [], 38),
 kok_tipi="görüş", beceri="değerlendirme"))

# 5 K6 eşleştirme 3+4 · orta
S.append(q("görselli", "orta", "K6",
 "Şemanın sol sütununda Mondros'tan sonra kurulan bazı millî cemiyetler, sağ sütununda kuruluş amaçları verilmiştir. Sağ sütundaki seçeneklerden biri fazladır.\n\n<b>Doğru eşleştirme aşağıdakilerden hangisidir?</b>",
 ["1-b, 2-c, 3-a", "1-b, 2-d, 3-a", "1-c, 2-b, 3-a", "1-d, 2-c, 3-b"],
 ["Karıştırılan cemiyet: Kilikyalılar Adana çevresiyle ilgilidir.", "Karıştırılan cemiyet: Trakya ile Kilikya yer değiştirmiş.", "Karıştırılan cemiyet: Redd-i İlhak İzmir ile ilgilidir."],
 "Trakya-Paşaeli Trakya'yı, Kilikyalılar Adana çevresini, Redd-i İlhak İzmir'i korumak amacıyla kurulmuştur.", "1-b, 2-c, 3-a.",
 g=("ust", "V15", ["Trakya-Paşaeli Cemiyeti", "Kilikyalılar Cemiyeti", "Redd-i İlhak Cemiyeti", "İzmir'in Yunanistan'a verilmesine karşı çıkmak",
                   "Trakya'yı Yunan ve Bulgar tehlikesine karşı korumak", "Adana ve çevresini Fransız işgaline karşı savunmak", "Doğu Anadolu'yu Ermeni tehlikesine karşı korumak"], [], 38, eslestir_ek(3, 4)),
 kok_tipi="eşleştirme", beceri="sınıflama"))

# 6 K8 zaman şeridi · kolay
S.append(q("görselli", "kolay", "K8",
 "Zaman şeridinde Mondros'tan sonraki gelişmeler tarih sırasıyla verilmiş, kesikli kutu boş bırakılmıştır.\n\n<b>Kesikli kutuya aşağıdakilerden hangisi yazılmalıdır?</b>",
 ["İzmir'in Yunanlar tarafından işgali", "Saraybosna suikastı", "Brest-Litovsk Antlaşması", "Çanakkale kara savaşlarının başlaması"],
 ["Kronoloji: Suikast 1914'tedir.", "Kronoloji: Brest-Litovsk Mart 1918'dedir.", "Kronoloji: Çanakkale 1915'tedir."],
 "Paris Barış Konferansı'ndan sonra İzmir 15 Mayıs 1919'da Yunanlarca işgal edilmiştir.", "Ocak 1919'dan sonra → Mayıs 1919 İzmir.",
 g=("ust", "V17", ["Ekim 1918 · Mondros", "Kasım 1918 · İtilaf donanması İstanbul'da", "Aralık 1918 · Meclis-i Mebusan kapatıldı", "Ocak 1919 · Paris Barış Konferansı", "?"], [], 32),
 beceri="kronoloji"))

# 7 K9 D/Y · kolay
S.append(q("bağlam", "kolay", "K9",
 "Bir öğrenci Mondros Ateşkes Antlaşması ile ilgili aşağıdaki ifadeleri doğru (D) ya da yanlış (Y) olarak işaretleyecektir.\n\n"
 "I. Antlaşma Limni Adası'ndaki Mondros limanında imzalanmıştır.\nII. Antlaşmayı Osmanlı Devleti adına Rauf (Orbay) Bey imzalamıştır.\nIII. Antlaşma ile Osmanlı ordusu güçlendirilmiştir.\nIV. 7. madde, İtilaf devletlerine güvenliklerini tehdit eden yeri işgal etme hakkı vermiştir.\n\n"
 "<b>Bütün ifadeleri doğru işaretleyen öğrencinin sıralaması aşağıdakilerden hangisidir?</b>",
 ["D - D - Y - D", "D - Y - Y - D", "D - D - D - D", "Y - D - Y - D"],
 ["Kavram yanılgısı: Antlaşmayı Rauf Bey imzalamıştır.", "Kavram yanılgısı: Ordu terhis edilmiştir.", "Kavram yanılgısı: Antlaşma Mondros limanında imzalanmıştır."],
 "Mondros'u Osmanlı adına Bahriye Nazırı Rauf Bey imzalamış; ordu terhis edilmiş; 7. madde işgallere zemin hazırlamıştır.", "D, D, Y, D.", cevap="A", beceri="bilgi değerlendirme"))

# 8 K10 hata kartlar · orta
S.append(q("görselli", "orta", "K10",
 "Numaralı kartlara Mustafa Kemal'in Mondros Ateşkes Antlaşması karşısındaki tutumuyla ilgili bilgiler yazılmıştır.\n\n<b>Hangi numaralı karttaki bilgi yanlıştır?</b>",
 ["1", "2", "3", "4"],
 ["Doğru kart: 7. maddenin belirsizliğine itiraz etmiştir.", "Doğru kart: İskenderun'a çıkarmaya karşı direnilmesini istemiştir.", "Doğru kart: İşgal donanmasını görünce bu sözü söylemiştir."],
 "Mustafa Kemal, Mondros'un haksız uygulamalarına karşı çıkmış ve ordunun dağıtılmasına, silahların teslimine karşı tedbirler almıştır.", "4. kart yanlış.", cevap="D",
 g=("ust", "V13", ["Mondros'un 7. maddesindeki belirsizliğe itiraz etti.", "İskenderun'a çıkacak İngiliz askerlerine karşı konulmasını istedi.",
                   "İstanbul'a geldiğinde işgal gemileri için “Geldikleri gibi giderler.” dedi.", "Ordunun terhis edilerek silahların teslim edilmesini destekledi."], [], 36, kart_ek(4)),
 beceri="hata bulma"))

# 9 K4 grafik · orta
S.append(q("grafikli", "orta", "K4",
 "Grafikte bir haritada Mondros'tan sonra işgal edildiği gösterilen yerlerin işgalci devletlere göre sayısı verilmiştir.\n\n"
 "<b>Grafiğe göre İngiltere'nin işgal ettiği yer sayısı, diğer üç devletin işgal ettiği yerlerin toplamından kaç fazladır?</b>",
 ["1", "2", "3", "4"],
 ["Hesap hatası: 6 − (2 + 2 + 1) = 1.", "Hesap hatası: Yunanistan da toplama katılmalıdır.", "Hesap hatası: Diğer üçünün toplamı 5'tir."],
 "İngiltere, Mondros'tan sonra en çok yeri işgal eden İtilaf devleti olmuştur.", "6 − 5 = 1.", cevap="A",
 g=("bar", "İşgal edilen yer sayısı", ISG[0], ISG[1], "Yer sayısı", dict(ymax=7, renkler=["#2f6496", "#6a3fb0", "#4d7d2a", "#b0640f"])), beceri="hesaplama"))

# 10 Tip3c varsayım · zor
S.append(q("bağlam", "zor", "Tip3c",
 "Mondros'un 7. maddesine göre İtilaf devletleri, güvenliklerini tehdit eden bir durum ortaya çıkarsa herhangi bir stratejik noktayı işgal edebilecekti. Maddede “tehdit”in ne olduğu açıklanmamıştı.\n\n"
 "<b>Bu madde antlaşmada yer almasaydı aşağıdakilerden hangisinin gerçekleşme ihtimali en yüksek olurdu?</b>",
 ["İtilaf devletleri Anadolu'da istedikleri yeri işgal etmek için hukuki bir gerekçe bulmakta zorlanırdı.", "Osmanlı ordusu terhis edilmezdi.",
  "Boğazlar İtilaf devletlerine kapalı kalırdı.", "Osmanlı Devleti Birinci Dünya Savaşı'ndan galip ayrılırdı."],
 ["İlgisiz çıkarım: Terhis ayrı bir maddedir.", "İlgisiz çıkarım: Boğazlar ayrı bir maddeyle açılmıştır.", "Dayanaksız: Savaşın sonucu belli olmuştu."],
 "7. madde, İtilaf devletlerinin Anadolu'yu işgal etmesine zemin hazırlayan en tehlikeli maddedir.", "7. madde yok → işgale gerekçe zor.", kok_tipi="varsayım", beceri="varsayım"))

# 11 H1 resmî belge · zor
S.append(q("uzun şıklı + görselli", "zor", "H1",
 "Görselde Mustafa Kemal'in Kasım 1918'de, İngilizlerin İskenderun'a asker çıkarmak istemesi üzerine İstanbul'a gönderdiği telgraftan bir bölüm sadeleştirilerek verilmiştir.\n\n"
 "<b>Bu belgeye göre aşağıdakilerden hangisine ulaşılabilir?</b>",
 ["Mustafa Kemal, Mondros'un haksız biçimde uygulanmasına karşı direnme kararlılığı göstermiştir.",
  "Mustafa Kemal, İngilizlerin İskenderun'a çıkmasını Mondros'a uygun bulmuştur.",
  "Mustafa Kemal, ordunun hemen terhis edilmesini önermiştir.",
  "Telgraf, İzmir'in işgaline karşı bir tepki olarak yazılmıştır."],
 ["Ters bilgi: Belgede çıkarmanın antlaşmaya aykırı olduğu yazılıdır.", "Dayanaksız: Belgede terhisten söz edilmez.", "Yer hatası: Belge İskenderun ile ilgilidir."],
 "Mustafa Kemal, Yıldırım Orduları Grubu Komutanı olarak İskenderun'a çıkarmaya karşı direnme emri vermiştir.", "Aykırı + ateşle karşılık → direniş.",
 g=("ust", "V08", ["Yıldırım Orduları Grubu Komutanlığından", "İngilizlerin İskenderun'a asker çıkarmak istemesi ateşkes antlaşmasına aykırıdır. Bu isteğe uyulamaz. Karaya çıkmak isteyen İngiliz askerlerine ateşle karşılık verilecektir."], [], 40),
 beceri="kaynak yorumlama"))

# 12 K12 ağaç · zor
S.append(q("görselli", "zor", "K12",
 "Yukarıdaki ağaçta en üstteki kutudan başlanarak her kutudaki yargı doğru ise “D”, yanlış ise “Y” yolundan ilerlenecektir.\n\n<b>Bütün yargıları doğru değerlendiren öğrenci hangi çıkışa ulaşır?</b>",
 ["1", "3", "4", "7"],
 ["Kavram yanılgısı: Mondros'u padişahın imzaladığı sanılmış.", "Kavram yanılgısı: Meclis-i Mebusan'ın kapatılmadığı sanılmış.", "Kavram yanılgısı: Boğazların kapalı kaldığı sanılmış."],
 "Mondros ile Boğazlar İtilaf'a açılmıştır (D). Antlaşmayı padişah değil Rauf Bey imzalamıştır (Y). Meclis-i Mebusan Aralık 1918'de kapatılmıştır (D).", "D → Y → D = 3.", cevap="B",
 g=("ust", "V14", ["Mondros ile Boğazlar İtilaf gemilerine açıldı.", "Mondros'u Osmanlı adına padişah imzaladı.", "Mondros Paris'te imzalandı.",
                   "İtilaf donanması Kasım 1918'de İstanbul'a geldi.", "Meclis-i Mebusan Aralık 1918'de kapatıldı.", "İzmir İtalyanlarca işgal edildi.", "Osmanlı ordusu terhis edildi."], [], 30, agac_ek()),
 beceri="değerlendirme"))

# 13 K7 sıralama · kolay
S.append(q("bağlam", "kolay", "K7",
 "Mondros Ateşkes Antlaşması ile ilgili bazı gelişmeler şunlardır:\n\nI. Paris Barış Konferansı'nın toplanması\nII. Musul'un İngilizlerce işgali\nIII. İzmir'in Yunanlarca işgali\nIV. Mondros Ateşkes Antlaşması'nın imzalanması\n\n"
 "<b>Bu gelişmelerin eskiden yeniye doğru sıralanışı aşağıdakilerden hangisidir?</b>",
 ["IV - II - I - III", "IV - I - II - III", "II - IV - I - III", "IV - II - III - I"],
 ["Kronoloji: Musul (Kasım 1918) Paris Barış Konferansı'ndan (Ocak 1919) öncedir.", "Kronoloji: Musul ateşkesten sonra işgal edilmiştir.", "Kronoloji: İzmir (Mayıs 1919) en son olaydır."],
 "30 Ekim 1918 Mondros, Kasım 1918 Musul, 18 Ocak 1919 Paris Barış Konferansı, 15 Mayıs 1919 İzmir.", "IV → II → I → III.", kok_tipi="sıralama", beceri="kronoloji"))

O = [
 oy("Mondros Ateşkes Antlaşması'nın 7. maddesine göre İtilaf devletleri, güvenliklerini tehdit eden bir durum olursa herhangi bir stratejik yeri işgal edebilecekti.",
    [("Bu maddenin en tehlikeli yanını yazınız.", 5, "“Tehdit”in tanımlanmamış olması; İtilaf'ın istediği yeri işgal edebilmesi."),
     ("Bu maddenin Mondros'tan sonra yaşanan işgallere etkisini örnekle açıklayınız.", 10, "İtilaf devletleri bu maddeye dayanarak Musul, İskenderun, Antep, Urfa, Adana gibi yerleri işgal etti; Anadolu'nun paylaşılmasının yolu açıldı.")]),
 oy("Haritada Mondros'tan sonra İtilaf devletlerinin işgal ettiği bazı yerler renkli noktalarla gösterilmiştir.",
    [("İzmir'i işgal eden devleti yazınız.", 5, "Yunanistan."),
     ("İşgaller karşısında halkın gösterdiği iki tepkiyi açıklayınız.", 10, "Müdafaa-i Hukuk cemiyetleri kurdu; mitingler düzenledi; silahlı direniş (Kuvâ-yı Millîye) başlattı (her tepki 5 puan).")],
    g=("ust", "V02", [])),
 oy("Mustafa Kemal, 13 Kasım 1918'de İstanbul'a geldiğinde Boğaz'da demirlemiş İtilaf donanmasını görünce “Geldikleri gibi giderler.” dedi.",
    [("Bu sözün Mustafa Kemal'in hangi düşüncesini yansıttığını yazınız.", 5, "İşgallerin kalıcı olmayacağına, vatanın kurtarılacağına inanması."),
     ("Mustafa Kemal'in Mondros'a bakışı ile Osmanlı yönetiminin bakışını karşılaştırınız.", 10, "Osmanlı yönetimi ateşkese boyun eğip İtilaf'la iyi geçinmeye çalıştı; Mustafa Kemal ise haksız uygulamalara karşı çıktı ve direnişten yana oldu.")]),
]
if __name__ == "__main__": set_kaydet("3", 1, S, O, tohum=0)
