SON = " Clean flat vector-style educational illustration, soft natural colors, crisp outlines. No text, no letters, no numbers, no watermark. Do NOT draw any empty box, frame or blank band; the picture fills the whole width."
q = lambda s: ("?", s)
V = q("✓"); X = q("✗")
SERIT = '<svg viewBox="0 0 720 150" width="180mm"><rect x="24" y="34" width="672" height="50" fill="#fff" stroke="#333" stroke-width="1.8"/><g stroke="#bbb">' + "".join(f'<path d="M{24+i*28} 34V84"/>' for i in range(1, 24)) + '</g><g font-size="11.5" text-anchor="middle">' + "".join(f'<text x="{24+i*56}" y="100">{(12+i*2)%24:02d}.00</text>' for i in range(13)) + '</g><g font-size="13"><text x="24" y="22">Öğle</text><text x="360" y="22" text-anchor="middle">Gece yarısı</text><text x="696" y="22" text-anchor="end">Ertesi gün öğle</text>' + "".join(f'<rect x="{x}" y="120" width="22" height="16" fill="#fff" stroke="#333"/><text x="{x+28}" y="133">{t}</text>' for x, t in ((24,"Uyku"),(130,"Ekranlı antrenman"),(330,"Yemek"),(440,"Hareket"),(560,"Ekransız saat"))) + '</g></svg>'
E = dict(
 kod="FB.6.3.9", sinif=6, tur="Karar etkinliği (konu sonu)", baslik="Finalden Önce Kime İnanmalı?", bicim="Grup çalışması (4 kişi)", sure="40 dakika",
 kazanim="Denetleyici ve düzenleyici sistemlerin sağlığı için yapılması gerekenlerle ilgili bilgi toplayabilme",
 amac="Sinir sisteminin ve iç salgı bezlerinin sağlığı için bilgi toplamak, bilgiyi doğrulamak ve kanıtla karar vermek.",
 istem={"FB.6.3.9_E5_G1": "Late night in a computer gaming practice room, a dark window with a crescent moon and stars at the back left. Three teenage players about fourteen sit side by side at a long desk with glowing monitors showing a simple colourful game scene. Left player yawns widely with a hand at the mouth; middle player rubs one red tired eye; right player slumps forward with a very hunched neck. On the desk: exactly three slim unbranded energy-drink cans, one tipped over, and one open packet of crisps. A plain wall clock without digits behind them has its hands showing two o'clock. Blue screen light on their faces. Landscape 16:9." + SON},
 sayfalar=[[
  dict(t="uyaran", gorsel="FB.6.3.9_E5_G1", en=78, metin="<p>Yaşları 13 ile 15 arasında değişen bir e-spor takımı on gün sonra finale çıkacak. Oyuncular yorgun, tepkileri yavaşlamış. Herkesin ayrı bir önerisi var.</p><p>Antrenör Melih Bey yalnız bir öneriyi uygulayacak. Siz takımın araştırma ekibisiniz.</p>"),
  dict(t="gorev", no=1, tur="Araştırmayı planla", k="Görselde sağlığı bozabilecek iki durum daha bulunuz. Her biri için bir araştırma sorusu ve bilgi toplama aracı yazınız.",
       tablo=dict(yuk=10, gen=["46mm", "", "50mm"], bas=["Görselde gördüğüm", "Araştırma sorum", "Kullanacağım araç"], satir=[
        [("o", "Oyuncular gece geç saatte oturuyor."), ("o", "Bu yaşta kaç saat uyumak gerekir?"), ("o", "Aile hekimiyle görüşme")],
        [q("Örnek: Masada enerji içeceği kutuları var."), q("Enerji içeceği bu yaşa uygun mu?"), q("Sağlık Bakanlığının sayfası")],
        [q("Örnek: Uzun süre ekrana bakıyorlar."), q("Ekran, uykuya dalmayı etkiler mi?"), q("Uyku hekimi, bilimsel dergi")]])),
  dict(t="kart", k=2, m=[
   ("Öneri A · Enerji içeceği", [("Diyor ki", "“Maçtan önce iç, uyanık kal.”"), ("1. kaynak", "Üniversitenin sağlık dergisi: İçindeki kafein, uyanıklığı kısa süre artırır."), ("2. kaynak", "Çocuk hekimi: Kafeinin kısa süreli etkisi doğrudur. Ama kalbi hızlandırabilir, uykuyu bozar; bu yaşa önermiyorum.")]),
   ("Öneri B · Hafıza tozu", [("Diyor ki", "“Beynin iki kat hızlanır.”"), ("1. kaynak", "Tozu satan sayfa: Müşterilerimiz çok memnun!"), ("2. kaynak", "Eczacı: Böyle bir etkiyi gösteren bilimsel bir araştırma bulamadım. İçeriği de belli değil.")]),
   ("Öneri C · Düzenli uyku", [("Diyor ki", "“Her gece aynı saatte yat, 9 saat uyu.”"), ("1. kaynak", "Uyku hekimi: 13–18 yaşta günde 8–10 saat uyku önerilir. Beyin uykuda öğrenilenleri düzenler."), ("2. kaynak", "Üniversite kitabı: Süre önerisi aynıdır. Büyüme hormonu en çok uykuda salgılanır.")]),
   ("Öneri D · Mavi ışık gözlüğü", [("Diyor ki", "“Bu gözlükle gece de oyna, uykun bozulmaz.”"), ("1. kaynak", "Gözlük mağazası: Gözlüğümüz uykuyu korur."), ("2. kaynak", "Bilimsel derleme: On yedi araştırma birlikte incelendi. Uykuya yararı belirsizdir.")])]),
  dict(t="gorev", no=2, tur="Bilgiyi doğrula", k="Üç ölçütü kartlara uygulayınız. Karşılayana ✓, karşılamayana ✗ koyunuz.",
       tablo=dict(yuk=8, gen=["", "22mm", "22mm", "22mm", "22mm"], bas=["Ölçüt", "A", "B", "C", "D"], satir=[
        ["1. kaynak uzman mı? (Satıcı uzman sayılmaz.)", V, X, V, X],
        ["2. kaynak, 1. kaynağın bilgisini doğruluyor mu?", V, X, V, X],
        ["Öneri 13–15 yaşındakiler için uygun mu?", X, X, V, X]])),
 ],[
  dict(t="gorev", no=3, tur="Kararını savun", k="Antrenöre hangi öneriyi vereceğinize karar veriniz. Kararınızı kartlardaki kanıtla savununuz.",
       tablo=dict(yuk=11, gen=["46mm", ""], bas=["Bölüm", "Grubumuzun yanıtı"], satir=[
        ["<b>İddiamız</b>", q("Takım düzenli uyku önerisini (C) uygulamalıdır.")],
        ["<b>Kanıtımız</b>", q("Uyku hekimi 8–10 saat öneriyor, üniversite kitabı aynı süreyi doğruluyor.")],
        ["<b>Gerekçemiz</b>", q("Üç ölçütü de yalnız C karşılıyor. Uyku hem beyni hem hormonları destekler. A bu yaşa uygun değil.")]])),
  dict(t="gorev", no=4, tur="Bir günü tasarla", k="Şeritte her kare bir saattir. Kararınıza uygun bir günü boyayarak planlayınız.<br><span style='font-weight:400'>Koşullar: 8–10 saat kesintisiz uyku · en çok 2 saat ekranlı antrenman · uykudan önceki son saat ekransız · en az 1 saat hareket</span>", ciz=SERIT,
       cev="Örnek: 16.00–17.00 hareket, 17.00–19.00 antrenman, 19.00–20.00 yemek, 21.00–22.00 ekransız saat, 22.00–07.00 uyku (9 saat), 07.00–08.00 kahvaltı."),
  dict(t="gorev", no=5, tur="Bilgiyi kaydet", k="Kendi seçtiğiniz bir soruyu evde araştırınız. Bulduğunuz bilgiyi bu karta kaydediniz.<br><span style='font-weight:400'>Örnek konular: kask ve beyin · iyotlu tuz ve tiroit · şekerli içecek ve pankreas · tütünün sinirlere zararı</span>",
       tablo=dict(yuk=9, gen=["46mm", ""], bas=["Kayıt kartı", "Benim araştırmam"], satir=[
        ["Sorum", q("Örnek: Tiroit bezinin sağlığı için iyot neden gerekir?")],
        ["Bulduğum bilgi (bir cümle)", q("Tiroit bezi, tiroksin yapmak için iyot kullanır.")],
        ["1. kaynak ve tarih", q("Sağlık Bakanlığının sayfası, okunduğu gün")],
        ["Doğrulayan 2. kaynak", q("Aile hekimiyle görüşme, görüşme tarihi")]])),
  dict(t="gorev", no=6, tur="Kararın sınırı", k="Hangi yeni bilgi 3. görevdeki kararınızı değiştirirdi? Bir örnek yazınız.", satir=2,
       cev="Örnek: Uyku hekimlerinin bu yaş için farklı bir süre önermesi."),
  dict(t="rubrik", m=[["Araç seçme", "Soruya uygun araç yok", "Bir araç uygun", "Araçların hepsi uygun"], ["Doğrulama", "İkinci kaynak kullanılmamış", "1–2 hatalı işaret", "Tabloda hata yok"], ["Karar", "Gerekçe yok", "Gerekçe tek ölçüte dayanıyor", "Gerekçe üç ölçüte dayanıyor"], ["Plan ve kayıt", "Koşulların çoğu eksik", "Bir koşul ya da kaynak eksik", "Koşullar ve kaynaklar tam"]]),
 ]],
 ogretmen=[
  ("Süreç bileşenleri", "a) araç belirleme (1), b) bilgi bulma (kartlar, 5), c) doğrulama (2, 3), ç) kaydetme (4, 5)."),
  ("Uygulama", ["8 dk: metin ve 1. görev.", "12 dk: Her üye bir kartı anlatır, grup 2. görevi doldurur.", "15 dk: 3 ve 4. görev. Şerit için beş renkli kalem gerekir.", "5 dk: 6. görev. 5. görev ev çalışmasıdır, sonraki derste kaynaklar karşılaştırılır."]),
  ("Kararın anahtarı", "A kartının bilgisi doğrudur; onu eleyen ölçüt yaşa uygunluktur. “Doğru bilgi” ile “uygun öneri” arasındaki fark burada tartışılır. B’nin içeriği belli değildir, uygun sayılmaz. B ve D’de birinci kaynak satıcıdır, ikinci kaynak doğrulamaz."),
  ("Kabul edilen farklı yanıtlar", ["4. görev: Dört koşulu sağlayan her plan kabul edilir.", "2. görev: D’de son ölçüt için “Gözlük zararsız ama gece oynamak bu yaşa uygun değil.” gerekçesi beklenir.", "A’nın 2. ölçütünde ✗ koyan öğrenci “Hekim öneriyi desteklemiyor.” derse ölçütü birlikte yeniden okuyunuz: Sorulan, bilginin doğrulanmasıdır. Öneriyi eleyen üçüncü ölçüttür."]),
  ("Olası yanılgılar ve sorulacak soru", ["“Çok kişi memnunsa ürün işe yarar.” Sorunuz: Memnuniyeti söyleyen kim, ne kazanıyor?", "“Uyurken beyin durur.” Sorunuz: Uyku hekimi beynin uykuda ne yaptığını söylüyor?", "“İki siteyi okudum, doğrulandı.” Sorunuz: İkinci site bilgiyi birincisinden mi almış?"]),
  ("Puanlama", "Dört ölçüt, her biri 1–3 puan. Not = toplam ÷ 12 × 100. 5. görev gelmeden plan ve kayıt ölçütünü yalnız plana göre puanlayınız."),
  ("Destek", "Kartlardaki kaynak adlarını uzman için yeşil, satıcı için turuncu çizdiriniz."),
  ("Zenginleştirme", "Bir hekim ya da rehber öğretmenle görüşmek için üç soru hazırlayıp görüşmeyi kayıt kartına yazsınlar."),
  ("Dikkat", "Öğrencinin kendi uyku ya da sağlık bilgisini paylaşması istenmez; plan takım için yapılır."),
  ("Dayanak", "Program FB.6.3.9. Takım, öneriler ve görüşmeler kurgudur. 13–18 yaş için 8–10 saat uyku, uyku hekimliği kuruluşlarının önerisidir. On yedi araştırmalık derleme 2023 tarihli Cochrane incelemesidir."),
 ])
