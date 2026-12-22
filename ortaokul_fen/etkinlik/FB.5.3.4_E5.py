SON = " Horizontal 16:9. Clean flat vector-style educational illustration, soft natural colors, crisp outlines. No text, no letters, no numbers, no watermark. Do NOT draw any empty box, frame or blank band; the picture fills the whole width."
V=("?","✓"); X=("?","✗")
TAB = '<svg viewBox="0 0 400 150" preserveAspectRatio="none"><rect x="60" y="8" width="280" height="112" rx="4" fill="none" stroke="#8a6230" stroke-width="2.5" vector-effect="non-scaling-stroke"/><path d="M100 120V150M300 120V150" stroke="#8a6230" stroke-width="5" vector-effect="non-scaling-stroke"/></svg>'
E = dict(
 kod="FB.5.3.4", sinif=5, tur="Karar etkinliği (konu sonu)", baslik="Parkın Tabelasında Ne Yazsın?", bicim="Grup çalışması (4 kişi)", sure="40 dakika",
 kazanim="Destek ve hareket sisteminin sağlığı için yapılması gerekenler konusunda bilgi toplayabilme",
 amac="Kemik ve kas sağlığıyla ilgili bilgiyi güvenilir kaynaktan bulmak, doğrulamak, kaydetmek ve bir karar vermek.",
 sayfalar=[[
  dict(t="uyaran", gorsel="FB.5.3.4_E5_G1", en=86, metin="<p>Muhtar Sevim Hanım, mahalledeki çocuk parkına bir tabela diktirecek. Tabelada çocukların kemiklerini ve kaslarını koruyacak bir bilgi olacak. Tabela yıllarca orada kalacak, her gün yüzlerce çocuk okuyacak.</p><p>Mahalleli dört cümle önerdi. Yanlış bilgi yazılırsa ne olur? Kararı siz vereceksiniz.</p>"),
  dict(t="kart", k=2, m=[
   ("Kart A · Rehber", [("Ne diyor", "“5–17 yaşındaki çocuklar her gün ortalama en az 60 dakika hareket etmeli. Kemik ve kasları güçlendiren hareketler haftada en az 3 gün yapılmalı.”"), ("Kim yazdı", "Dünya Sağlık Örgütünün uzmanları, 2020"), ("Neden yazdı", "Halkı bilgilendirmek için"), ("Nasıl yayıldı", "Mahallede bilen çok az, kimse konuşmuyor")]),
   ("Kart B · Video", [("Ne diyor", "“Zıplayan çocuğun boyu kısalır, sakın ip atlamayın.”"), ("Kim yazdı", "Adı belli olmayan bir hesap, geçen ay"), ("Neden yazdı", "Daha çok izlenmek için"), ("Nasıl yayıldı", "2 milyon kez izlendi")]),
   ("Kart C · Broşür", [("Ne diyor", "“Yetişkinler haftada en az 150 dakika tempolu yürümeli.”"), ("Kim yazdı", "Hastanedeki doktorlar, 2025"), ("Neden yazdı", "Büyükleri bilgilendirmek için"), ("Nasıl yayıldı", "Hastane girişinde dağıtılıyor")]),
   ("Kart D · Reklam", [("Ne diyor", "“Günde bir tablet al, kemiklerin demir gibi olsun. Koşmana gerek yok!”"), ("Kim yazdı", "Tablet satan bir şirket, bu yıl"), ("Neden yazdı", "Ürününü satmak için"), ("Nasıl yayıldı", "Ünlü bir futbolcu tanıtıyor")])]),
  dict(t="gorev", no=1, tur="Kartı sorgula", k="Her üye bir kart alsın. Kartınızın size güven veren ve sizi şüphelendiren yanını yazınız.",
       tablo=dict(yuk=11, gen=["26mm", "", ""], bas=["Kart", "Güven veren yanı", "Şüphelendiren yanı"], satir=[
        ["A · Rehber", ("?", "Uzmanlar hazırlamış, amacı bilgi vermek."), ("?", "Örnek: Başka kaynaktan da bakılmalı.")], ["B · Video", ("?", "Örnek: Yok; çok izlenmesi kanıt değildir."), ("?", "Yazan belli değil, izlenmek istiyor.")], ["C · Broşür", ("?", "Doktorlar yazmış."), ("?", "Çocuklar için değil, yetişkinler için.")], ["D · Reklam", ("?", "Örnek: Şirketin adı belli."), ("?", "Ürün satmak istiyor; futbolcu uzman değil.")]])),
  dict(t="gorev", no=2, tur="Ölçütlerle sına", k="Muhtarın üç ölçütü var. Ölçütü karşılayan karta ✓, karşılamayana ✗ koyunuz.",
       tablo=dict(yuk=7.6, gen=["", "22mm", "22mm", "22mm", "22mm"], bas=["Ölçüt", "A", "B", "C", "D"], satir=[["Yazan kişi ya da kurum sağlık uzmanı mı?", V, X, V, X], ["Amacı satış ya da izlenme değil, bilgi vermek mi?", V, X, V, X], ["Bilgi çocuklar için mi?", V, V, X, V]])),
 ],[
  dict(t="gorev", no=3, tur="İkinci kaynaktan doğrula", k="Seçtiğiniz kartın bilgisini başka bir kaynakta arayınız. Sonucu bilgi fişine kaydediniz.",
       tablo=dict(yuk=8.6, gen=["56mm", ""], bas=["Bilgi fişi", "Kaydımız"], satir=[
        ["Araştırma sorumuz", ("?", "Örnek: Çocuklar kemikleri için günde ne kadar hareket etmeli?")], ["Kullandığımız araç ya da kişi", ("?", "Örnek: Sağlık Bakanlığının sitesi, ders kitabı, okul hemşiresi")], ["Bulduğumuz bilgi", ("?", "Örnek: Günde en az 60 dakika hareket öneriliyor.")], ["Kartla aynı mı, farklı mı?", ("?", "Aynı; iki kaynak birbirini doğruluyor.")], ["Kaynağın adı ve tarihi", ("?", "Örnek: Türkiye Fiziksel Aktivite Rehberi, 2014")]])),
  dict(t="gorev", no=4, tur="Kararını savun", k="Tabelaya hangi kartın bilgisi yazılmalı? Kararınızı üç bölümde yazınız.",
       tablo=dict(yuk=10, gen=["46mm", ""], bas=["Bölüm", "Grubumuzun yanıtı"], satir=[["<b>Kararımız</b>", ("?", "A kartının bilgisi yazılmalıdır.")], ["<b>Kanıtımız</b>", ("?", "Uzmanlar yazmış, satış amacı yok, çocuklar için; ikinci kaynak da aynısını söylüyor.")], ["<b>Ötekiler neden olmaz?</b>", ("?", "B ve D’yi uzman yazmamış. C doğru ama yetişkinler için.")]])),
  dict(t="gorev", no=5, tur="Tabelayı tasarla", k="Tabelaya, 7 yaşındaki bir çocuğun da anlayacağı kısa bir cümle ve bu parkta yapılacak bir hareketin resmini koyunuz. Kaynağın adını en alta yazınız.", kutu=48, kutu_gizle=1, zemin=TAB,
       cev="Örnek: “Her gün en az 60 dakika hareket et, kemiklerin güçlensin!” Resim: ip atlayan ya da tırmanan çocuk. Altta: Dünya Sağlık Örgütü, 2020."),
  dict(t="gorev", no=6, tur="Kararın sınırı", k="Tabela dikildikten sonra hangi haber sizi cümleyi değiştirmeye götürürdü? Bir örnek yazınız.", satir=2,
       cev="Örnek: Dünya Sağlık Örgütünün rehberini yenilemesi, uzmanların başka bir süre önermesi."),
  dict(t="rubrik", m=[["Kaynağı sorgulama", "Kartlar özetlenmiş", "Bazı kartlar sorgulanmış", "Dört kart da sorgulanmış"], ["Doğrulama ve kayıt", "İkinci kaynak yok", "Kaynak var, fiş eksik", "İkinci kaynak ve fiş tam"], ["Karar", "Gerekçe yok", "Gerekçe bir ölçüte dayanıyor", "Üç ölçüt de kullanılmış"], ["Tabela", "Bilgi yanlış ya da uzun", "Bilgi doğru, kaynak yok", "Bilgi doğru, kısa, kaynaklı"]]),
 ]],
 istem={"FB.5.3.4_E5_G1": "A sunny neighbourhood playground. In the CENTER a blank wooden sign board on two posts, its plain wooden surface empty, stands beside the path; a woman in her fifties, the local headwoman, looks at it thoughtfully with a pencil and a notebook in her hand. LEFT: one child jumps rope and another climbs a rope net. RIGHT: a child hangs from monkey bars, while two other children sit bent over on a bench, heads down, looking at phones. Trees and low apartment houses behind." + SON},
 ogretmen=[
  ("Süreç bileşenleri", "a) araçları belirler: 1. ve 3. görev. b) bilgi bulur: 3. görev. c) doğrular: 2. ve 3. görev. ç) kaydeder: 3. ve 5. görev."),
  ("Hazırlık", ["Ders kitabı ve internete bağlı bir cihaz ya da hazır çıktı bulundurunuz. Okul hemşiresi ya da beden eğitimi öğretmeni kısa süre çağrılabilir.", "Not: Bu etkinlik tıbbi tavsiye değildir; hastalığı olan öğrenci için doktoru karar verir."]),
  ("Kaynak bulunamazsa", "Şu metni okuyunuz: “Sağlık Bakanlığının 2014 tarihli Türkiye Fiziksel Aktivite Rehberi, 5–17 yaşındaki çocuklara günde en az 60 dakika fiziksel etkinlik; ayrıca haftada en az 3 kez kas ve kemik güçlendirici etkinlik öneriyor.”"),
  ("Süre", "5 dk metin, 10 dk 1 ve 2. görev, 10 dk araştırma ve fiş, 5 dk karar, 10 dk tabela ve sınır sorusu."),
  ("Kararın anahtarı", "Üç ölçütü yalnız A karşılar. B çok izlendiği, D ünlü biri tanıttığı için çeker. C ise doğru ve güvenilirdir ama yaşa uymaz; en çok burada yanılırlar."),
  ("Kabul edilen farklı yanıtlar", ["B ve D’nin güven veren yanı için “yok” yazılabilir.", "2. görevde B kartı çocuklardan söz ettiği için üçüncü ölçütte ✓ alır; bilginin yanlış olması ayrı bir sorundur.", "Tabelada günlük süre ya da haftalık güçlendirme bilgisinden biri yeterlidir."]),
  ("Olası yanılgılar ve sorulacak soru", ["“Çok izlenen bilgi doğrudur.” Sorunuz: 2 milyon kişi yazanın adını biliyor mu?", "“Kemik yalnız sütle güçlenir.” Sorunuz: A kartında hangi hareketler sayılıyor? Dengeli beslenme ve hareket birlikte gerekir.", "“Aynı kaynağa iki kez bakmak doğrulamaktır.” Sorunuz: Yazan aynı kişiyse yeni ne öğrendik?"]),
  ("Puanlama", "Dört ölçüt, her biri 1–3 puan. Not = toplam ÷ 12 × 100."),
  ("Destek", "Kartlarda “Kim yazdı” ve “Neden yazdı” satırlarını renkli kalemle çizdiriniz."),
  ("Zenginleştirme", "Bir gün boyunca hareketli geçen dakikalarını not alıp 60 dakikayla karşılaştırsınlar."),
  ("Dayanak", "Program FB.5.3.4. A kartı Dünya Sağlık Örgütünün 2020 rehberine dayanır; C kartındaki süre aynı rehberin yetişkin önerisidir. Muhtar, broşür, video ve reklam kurgudur."),
 ])
