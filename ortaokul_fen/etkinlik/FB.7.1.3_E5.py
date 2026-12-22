V=("?","✓"); X=("?","✗")
def merdiven():
    s = '<svg viewBox="0 0 700 122" width="176mm"><defs><marker id="u" markerWidth="8" markerHeight="8" refX="7" refY="4" orient="auto"><path d="M0 0L8 4L0 8z" fill="#444"/></marker></defs><path d="M30 62H684" stroke="#444" stroke-width="2.4" marker-end="url(#u)"/><g font-size="13" text-anchor="middle">'
    for x, k, t in ((90, "400 km", "yaklaşık 1 yıl"), (230, "600 km", "yıllarca"), (400, "800 km", "yüzlerce yıl"), (560, "1000 km", "1000 yıl ve daha çok")):
        s += f'<path d="M{x} 54v16" stroke="#444" stroke-width="2.4"/><text x="{x}" y="88" font-weight="700">{k}</text><text x="{x}" y="45" fill="#c01f1f">{t}</text>'
    return s + '</g><text x="30" y="18" font-size="13" font-weight="700" fill="#c01f1f">Yakıtı biten uydunun yörüngede kalma süresi</text><text x="30" y="112" font-size="13" font-weight="700">Uydunun yerden yüksekliği</text></svg>'
E = dict(
 kod="FB.7.1.3", sinif=7, tur="Karar etkinliği (konu sonu)", baslik="Köye İnternet, Göğe Çizgi", bicim="Grup çalışması (4 kişi)", sure="40 dakika",
 kazanim="Uzay araştırmalarının yol açabileceği problemleri çözebilme",
 amac="Yeni bir uydu ağının yol açabileceği problemleri belirlemek, verilere dayanarak en uygun planı seçmek.",
 sayfalar=[[
  dict(t="uyaran", gorsel="FB.7.1.3_E5_G1", en=84, metin="<p>Dağ köyü Karataş’ta internet yok. Hekim Sevgi Hanım, hastalarını görüntülü görüşmeyle muayene edebilmek için uydudan internet istiyor.</p><p>Köyün üstündeki tepede ise bir gözlemevi var. Gökbilimci Orhan Bey, yeni uyduların fotoğraflarında çizgi bırakmasından ve yörüngede çöp birikmesinden kaygılı. Uydu ağı için dört plan var; siz karar kurulusunuz.</p>"),
  dict(t="gorev", no=1, tur="Problemleri yapılandır", k="Resmi ve metni kullanarak neden–problem zincirlerini tamamlayınız.",
       tablo=dict(yuk=11.5, gen=["", "", "46mm"], bas=["Ne yapılıyor?", "Hangi probleme yol açabilir?", "Kim ya da ne etkilenir?"], satir=[
        [("o", "Fırlatılan roketin boş parçaları yere düşüyor."), ("o", "Parçalar yerleşim yerine ya da denize düşebilir."), ("o", "İnsanlar, deniz canlıları")],
        ["Parlak yüzeyli yüzlerce uydu gökyüzünden geçiyor.", ("?", "Gözlem fotoğraflarında ışık çizgileri oluşur."), ("?", "Gökbilimciler, gözlemevi")],
        ["Görevi biten uydular yörüngede bırakılıyor.", ("?", "Uzay çöpü birikir, çarpışma olasılığı artar."), ("?", "Çalışan uydular, uzay istasyonu")]])),
  dict(t="gorev", no=2, tur="Problemi özetle", k="Karar kurulunun çözmesi gereken problemi, “… isterken … nasıl önlenir?” kalıbıyla tek cümlede yazınız.", satir=2,
       cev="Örnek: Köye internet götürmek isterken gözlemlerin bozulması ve yörüngede çöp birikmesi nasıl önlenir?"),
  dict(t="kart", k=2, m=[
   ("Plan A · Parlak ve kalabalık", [("Uydular", "1200 uydu, 550 km yükseklik"), ("Görev sonu", "Son yakıtıyla 1 yıl içinde atmosfere indirilir."), ("Gözlem", "Her 100 fotoğraftan 24’ünde çizgi oluşur."), ("Görüşme", "Ses gecikmesi fark edilmez."), ("Maliyet", "Orta")]),
   ("Plan B · Koyu ve az", [("Uydular", "Koyu kaplı 400 uydu, 550 km yükseklik"), ("Görev sonu", "Son yakıtıyla 1 yıl içinde atmosfere indirilir."), ("Gözlem", "Her 100 fotoğraftan 4’ünde çizgi oluşur."), ("Görüşme", "Ses gecikmesi fark edilmez."), ("Maliyet", "En yüksek")]),
   ("Plan C · Yüksekten geniş görüş", [("Uydular", "Koyu kaplı 150 uydu, 1100 km yükseklik"), ("Görev sonu", "Yakıtı biter, kendi hâline bırakılır."), ("Gözlem", "Her 100 fotoğraftan 2’sinde çizgi oluşur."), ("Görüşme", "Ses gecikmesi fark edilmez."), ("Maliyet", "En düşük")]),
   ("Plan D · Çok uzakta üç uydu", [("Uydular", "3 büyük uydu, 36 000 km yükseklik"), ("Görev sonu", "Biraz daha yüksekte bir yörüngeye alınır, orada kalır."), ("Gözlem", "Fotoğraflarda çizgi oluşmaz."), ("Görüşme", "Ses yaklaşık yarım saniye geç gelir."), ("Maliyet", "Orta")])]),
 ],[
  dict(t="gorev", no=3, tur="Veriye dayanarak tahmin et", k="C planındaki uydunun yerini şemada işaretleyiniz. Görevi bittikten sonra yörüngede ne kadar kalacağını, nedeniyle birlikte yazınız.", ciz=merdiven(), satir=2,
       cev="İşaret 1000 km’nin sağına konur. Yükseklik arttıkça yörüngede kalma süresi uzadığı için 1100 km’deki uydu bin yıldan uzun süre kalabilir."),
  dict(t="gorev", no=4, tur="Ölçütlerle sına", k="Kurulun üç ölçütü var. Ölçütü karşılayan plana ✓, karşılamayana ✗ koyunuz.",
       tablo=dict(yuk=8.6, gen=["", "20mm", "20mm", "20mm", "20mm"], bas=["Ölçüt", "A", "B", "C", "D"], satir=[
        ["Görüntülü muayenede ses gecikmesi fark edilmemeli", V, V, V, X], ["Görevi biten uydu en geç 5 yıl içinde yörüngeden ayrılmalı", V, V, X, X], ["Her 100 gözlem fotoğrafından en çok 5’inde çizgi olmalı", X, V, V, V]])),
  dict(t="gorev", no=5, tur="Kararını savun", k="Üç ölçütü de karşılayan planı seçiniz ve kararınızı savununuz.",
       tablo=dict(yuk=17, gen=["42mm", ""], bas=["Bölüm", "Kurulumuzun yanıtı"], satir=[
        ["<b>İddiamız</b><br>Hangi plan?", ("?", "B planı uygulanmalıdır.")],
        ["<b>Kanıtımız</b><br>Hangi kart bilgileri?", ("?", "1 yıl içinde atmosfere indirilir, 100 fotoğraftan 4’ünde çizgi bırakır, ses gecikmez.")],
        ["<b>Gerekçemiz</b><br>Öteki planlar neden elendi?", ("?", "A gözlemi bozar. C’nin uyduları bin yıldan uzun süre çöp olarak kalır. D’nin sesi gecikir, uyduları da yörüngede kalır.")]])),
  dict(t="gorev", no=6, tur="Kararın sınırı", k="Hangi yeni bilgi kararınızı değiştirirdi? Bir örnek veriniz.", satir=2,
       cev="Örnek: C planına görev sonunda uyduyu birkaç yılda indiren bir düzenek eklenmesi. Koyu kaplamanın birkaç ayda soyulduğunun ölçülmesi."),
  dict(t="rubrik", m=[["Problemi belirleme", "Tek problem yazılmış", "Problemler var, etkilenen eksik", "Problemler ve etkilenenler tam, özet açık"], ["Tahmin", "Veriye dayanmıyor", "Süre doğru, neden eksik", "Süre ve neden şemaya dayanıyor"], ["Ölçüt kullanma", "3 ve daha çok hata", "1–2 hata", "Tabloda hata yok"], ["Karar ve gerekçe", "Gerekçe yok", "Gerekçe tek ölçüte dayanıyor", "Gerekçe üç ölçüte dayanıyor"]]),
 ]],
 istem={"FB.7.1.3_E5_G1": "One wide night scene in the mountains under a very dark, clear sky full of stars. RIGHT side: a hilltop with one white observatory dome, its slit open and a telescope pointing up to the left. LEFT side, lower in the valley: a small mountain village with six stone houses with warm lit windows; on the roof of the nearest house one small round satellite dish pointing up. Across the sky exactly five thin, straight, bright white parallel streaks left by satellites run diagonally from the lower left to the upper right and pass right over the part of the sky the telescope is pointing at. No moon, no clouds, no people. Horizontal 16:9. Clean flat vector-style educational illustration, soft natural colors, crisp outlines. No text, no letters, no numbers, no watermark. Do NOT draw any empty box, frame or blank band; the picture fills the whole width."},
 ogretmen=[
  ("Süreç bileşenleri", "Yapılandırma (1), özetleme (2), veriye dayalı tahmin (3), önermeler üzerinden akıl yürütme (4 ve 5), değerlendirme (5 ve 6)."),
  ("Uygulama", ["5 dk: Metin okunur; roller dağıtılır (hekim, gökbilimci, uydu mühendisi, muhasebeci).", "8 dk: 1 ve 2. görev.", "12 dk: Her üye bir planı anlatır; 3 ve 4. görev.", "10 dk: 5. görev. Gruplar kararını bir cümleyle söyler; “C en ucuzu, neden onu seçmediniz?” diye sorunuz.", "5 dk: 6. görev bireysel yazılır."]),
  ("Kararın anahtarı", "Yalnız B üç ölçütü karşılar. C en ucuz olması ve az çizgi bırakmasıyla, D hiç çizgi bırakmamasıyla öğrenciyi çeker. C’nin elenmesi için karttaki yükseklik 3. görevdeki şemayla birleştirilmelidir."),
  ("Kabul edilen farklı yanıtlar", ["1. görevde “köyde yıldız izleyenler”, “uydudan yararlanan herkes” yanıtları da doğrudur.", "3. görevde “en az bin yıl” ve “insan ömrüyle ölçülemeyecek kadar uzun” kabul edilir.", "Başka bir planı seçen grup, hangi ölçütten vazgeçtiğini açıkça yazmışsa gerekçe puanı alır; ölçüt puanı almaz."]),
  ("Olası yanılgılar ve sorulacak soru", ["“Görevi biten uydu hemen yere düşer.” Sorunuz: 1000 km’deki uydu şemaya göre ne kadar kalıyor?", "“Yüksekteki uydu zararsızdır, çünkü uzaktadır.” Sorunuz: Orada bin yıl kalırsa kimin yoluna çıkar?", "“Fotoğraftaki çizgiler kayan yıldızdır.” Sorunuz: Beş çizgi neden birbirine paralel?"]),
  ("Puanlama", "Dört ölçüt, her biri 1–3 puan. Not = toplam ÷ 12 × 100."),
  ("Destek", "4. görevde ölçütleri birer birer okuyup kartlardaki ilgili satırın altını çizdiriniz."),
  ("Zenginleştirme", "Beşinci bir plan kartı yazsınlar: B’den ucuz olsun, üç ölçütü de karşılasın. Aynı şablonu kullansınlar."),
  ("Dayanak", "Program FB.7.1.3. Yörüngede kalma süreleri NASA Yörünge Çöpü Ofisi’nin yaklaşık değerlerine uygundur (600 km altı yıllar, 800 km yüzyıllar, 1000 km üstü bin yıl ve fazlası). 36 000 km’de yarım saniyelik gecikme, sinyalin gidiş geliş yolundan hesaplanır. Köy, planlar, çizgi oranları ve maliyetler kurgudur."),
 ])
