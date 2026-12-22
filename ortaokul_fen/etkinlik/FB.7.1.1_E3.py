V, X = ("?", "✓"), ("?", "✗")
def kutu(x, y, t, tur):
    r = {"soru": ("#e6f5ef", "#15936b", 2), "bos": ("#fff", "#15936b", 2), "son": ("#fff4e0", "#e39a1b", 1.6)}[tur]
    w, h = {"soru": (222, 40), "bos": (280, 56), "son": (150, 30)}[tur]
    o = f'<rect x="{x-w/2}" y="{y-h/2}" width="{w}" height="{h}" rx="7" fill="{r[0]}" stroke="{r[1]}" stroke-width="{r[2]}"/>'
    if tur == "bos": return o + f'<text x="{x-w/2+7}" y="{y-h/2+14}" font-size="12" font-weight="700" fill="#0b5e44">{t}</text><path d="M{x-w/2+12} {y+19}H{x+w/2-12}" stroke="#bbb"/><path d="M{x-w/2+60} {y-5}H{x+w/2-12}" stroke="#bbb"/>'
    return o + f'<text x="{x}" y="{y+4.5}" font-size="13" text-anchor="middle" font-weight="600">{t}</text>'
def ok(a, b, c, d, t):
    return f'<path d="M{a} {b}L{c} {d}" stroke="#555" stroke-width="1.8" marker-end="url(#u)"/><text x="{(a+c)/2+(7 if t=="Hayır" else -7)}" y="{(b+d)/2+2}" font-size="12" font-weight="700" fill="{"#c01f1f" if t=="Hayır" else "#0b5e44"}" text-anchor="{"start" if t=="Hayır" else "end"}">{t}</text>'
AGAC = ('<svg viewBox="0 0 720 360" width="184mm"><defs><marker id="u" markerWidth="7" markerHeight="7" refX="6" refY="3.5" orient="auto"><path d="M0 0L7 3.5L0 7z" fill="#555"/></marker></defs>'
 + ok(250,42,130,73,"Evet") + ok(330,42,430,66,"Hayır") + ok(385,126,225,158,"Evet") + ok(500,126,560,158,"Hayır")
 + ok(130,218,78,253,"Evet") + ok(200,218,238,253,"Hayır") + ok(530,218,430,253,"Evet") + ok(590,218,607,248,"Hayır") + ok(565,292,490,326,"Evet") + ok(620,292,640,326,"Hayır")
 + kutu(290,21,"Yeryüzünde mi bulunur?","soru") + kutu(115,90,"Yer teleskobu","son") + kutu(450,97,"1. soru","bos") + kutu(165,189,"2. soru","bos") + kutu(565,189,"3. soru","bos")
 + kutu(78,270,"Uzay istasyonu","son") + kutu(240,270,"Uzay mekiği","son") + kutu(408,270,"Uzay sondası","son") + kutu(604,271,"Gök cisimlerini mi gözler?","soru") + kutu(465,342,"Uzay teleskobu","son") + kutu(642,342,"Haberleşme uydusu","son") + "</svg>")
E = dict(
 kod="FB.7.1.1", sinif=7, tur="Pekiştirme (konu bitince)", baslik="Pul Albümündeki Uzay Yolcuları", bicim="Bireysel", sure="20 dakika",
 kazanim="Uzay araştırmaları için geliştirilen teknolojileri karşılaştırabilme",
 amac="Altı uzay teknolojisini özelliklerine göre karşılaştırmak ve onları birbirinden ayıran sorular bulmak.",
 sayfalar=[[
  dict(t="uyaran", gorsel="FB.7.1.1_E3_G1", en=92, metin="<p>Tamer Usta’nın eski eşya dükkânına bir pul albümü geldi. Bir sayfada uzay teknolojilerini gösteren altı pul var; pulların altındaki yazılar silinmiş.</p><p>Tamer Usta albümü satışa çıkarmadan önce pulları tanımak ve müşterilere aralarındaki farkı anlatmak istiyor.</p>"),
  dict(t="gorev", no=1, tur="Tanı ve işaretle", k="Pulların adını albümdeki resimlerden bularak yazınız. Uygun olan özelliklere ✓, olmayanlara ✗ koyunuz.<br><span style='font-weight:400'>Haberleşme uydusu · Uzay istasyonu · Uzay mekiği · Uzay sondası · Uzay teleskobu · Yer teleskobu</span>",
       tablo=dict(yuk=8.4, gen=["34mm", "40mm", "", "", ""], bas=["Pulun yeri", "Adı", "Uzayda insan barındırır", "Dünya’nın çevresinde dolanır", "Asıl işi gök cisimlerini incelemektir"], satir=[
        ["Üst sıra, sol", ("o", "Yer teleskobu"), ("o", "✗"), ("o", "✗"), ("o", "✓")],
        ["Üst sıra, orta", ("?", "Haberleşme uydusu"), X, V, X],
        ["Üst sıra, sağ", ("?", "Uzay istasyonu"), V, V, X],
        ["Alt sıra, sol", ("?", "Uzay mekiği"), V, V, X],
        ["Alt sıra, orta", ("?", "Uzay sondası"), X, X, V],
        ["Alt sıra, sağ", ("?", "Uzay teleskobu"), X, V, V]])),
  dict(t="gorev", no=2, tur="İkişer ikişer karşılaştır", k="Tamer Usta pulları ikişerli zarflara koydu. Her zarf için iki teknolojinin bir benzerliğini ve bir farkını yazınız.",
       tablo=dict(yuk=27, gen=["40mm", "71mm", "71mm"], bas=["Zarftaki pullar", "Benzerlik", "Fark"], satir=[
        ["Yer teleskobu ile uzay teleskobu", ("?", "İkisi de gök cisimlerinden gelen ışığı toplar."), ("?", "Yer teleskobu atmosferin altındadır, bulut ve hava görüntüyü bozar. Uzay teleskobu atmosferin dışındadır.")],
        ["Uzay istasyonu ile uzay mekiği", ("?", "İkisinde de insan yaşar ve çalışır."), ("?", "İstasyon yıllarca yörüngede kalır. Mekik insan ve yük taşır, piste inip geri döner.")],
        ["Haberleşme uydusu ile uzay sondası", ("?", "İkisi de insansızdır, Dünya ile radyo sinyaliyle haberleşir."), ("?", "Uydu Dünya’nın çevresinde dolanır. Sonda uzak gök cisimlerine gider.")]])),
  ],[
  dict(t="gorev", no=3, tur="Ayırma anahtarını tamamla", k="Tamer Usta, pulu eline alan müşteri doğru ada ulaşsın diye bir anahtar çiziyor. Boş kutulara, yalnız “evet” ya da “hayır” diye yanıtlanan birer soru yazınız.", ciz=AGAC,
       cev="Örnek: <b>1.</b> İçinde insan bulunur mu? &nbsp; <b>2.</b> Yıllarca yörüngede kalır mı? &nbsp; <b>3.</b> Dünya’nın çevresinden ayrılıp uzak gök cisimlerine gider mi?"),
  dict(t="gorev", no=4, tur="Satış notlarını düzelt", k="Çırak Yavuz, müşterilere okunacak üç not yazdı. Notların doğru ya da yanlış olduğunu belirtiniz, yanlış olanları düzeltiniz.",
       tablo=dict(yuk=20, gen=["70mm", "24mm", ""], bas=["Yavuz’un notu", "Doğru / Yanlış", "Düzeltilmiş not"], satir=[
        ["“Uzay teleskobu daha net görür, çünkü yıldızlara yerdeki teleskoptan çok daha yakındır.”", ("?", "Yanlış"), ("?", "Uzay teleskobu daha net görür, çünkü atmosferin dışındadır. Yıldızlar çok uzak olduğu için aradaki yakınlık farkı önemsizdir.")],
        ["“Uzay sondası, astronotları Satürn’e götürür.”", ("?", "Yanlış"), ("?", "Uzay sondası insansızdır. Satürn’e yalnız ölçüm araçları ve kameralar taşır.")],
        ["“Uzay istasyonu da haberleşme uydusu da Dünya’nın çevresinde dolanır.”", ("?", "Doğru"), ("?", "Düzeltme gerekmez.")]])),
  dict(t="gorev", no=5, tur="Yeni pulu yerleştir", k="Albümden bir pul daha çıktı: Ay’ın yüzeyinde dolaşan, altı tekerlekli, insansız bir gezgin araç. Bu pulun altı puldan hangisine en çok benzediğini gerekçesiyle yazınız.", satir=3,
       cev="Uzay sondasına. İkisi de insansızdır, Dünya’nın çevresinde dolanmaz ve başka bir gök cismini yakından inceler. Farkı, yüzeyde hareket etmesidir."),
 ]],
 istem={"FB.7.1.1_E3_G1": "A close top-down view of an open old stamp album page lying on a dark wooden shop counter, with a magnifying glass at the far right edge of the counter. The page holds exactly six large rectangular postage-stamp pictures with perforated edges, arranged in two rows of three, all the same size. Top row, left: a ground-based observatory with a white open dome on a mountain top at night, a big telescope pointing out of it. Top row, centre: a small box-shaped communications satellite with two solar wings and two round dish antennas pointing down at the curved Earth. Top row, right: a very large space station made of many connected cylindrical modules and long solar panels above the Earth, one astronaut in a white suit floating beside it. Bottom row, left: a white winged space shuttle orbiter landing on a runway with wheels down. Bottom row, centre: a small unmanned space probe with one big dish antenna flying past the ringed planet Saturn. Bottom row, right: a cylindrical space telescope with an open lid and two solar panels, orbiting above the edge of the Earth and pointing toward a spiral galaxy. The stamps carry pictures only. Horizontal 16:9. Clean flat vector-style educational illustration, soft natural colors, crisp outlines. No text, no letters, no numbers, no watermark. Do NOT draw any empty box, frame or blank band; the picture fills the whole width."},
 ogretmen=[
  ("Süreç bileşenleri", "Özellikleri belirleme (1. görev), benzerlikleri ve farklılıkları listeleme (2. görev), ayırt edici özelliği kullanma (3–5. görev)."),
  ("Uygulama", ["4 dk: 1. görev. İlk satır örnektir.", "5 dk: 2. görev.", "6 dk: 3. görev. Bitirenler anahtarlarını değişip bir teknolojiyle dener.", "5 dk: 4 ve 5. görev."]),
  ("Kabul edilen farklı yanıtlar", ["3. görevde 2. soru için: “Görevi bitince piste iner mi?” sorusu da kabul edilir; yalnız Evet ve Hayır yolları yer değiştirir. Öğrenci okların yanındaki sözleri değiştirmişse doğrudur.", "3. görevde 3. soru için: “Başka gezegenlerin yakınına gider mi?”", "1. görevde uzay istasyonu için “gök cisimlerini inceler” denirse istasyonda gözlem de yapıldığı, asıl işin deney olduğu konuşulur.", "2. görevde doğru olan her benzerlik ve fark kabul edilir. “İkisi de uzaydadır” yanıtı yer teleskobu için yanlıştır."]),
  ("Olası yanılgılar ve sorulacak soru", ["“Teleskop uzaya, yıldızlara yaklaşmak için gönderilir.” Sorunuz: Yıldızın ışığı bize yıllarca yol alarak geliyorsa birkaç yüz kilometre yaklaşmak neyi değiştirir?", "“Uydu ile sonda aynı şeydir.” Sorunuz: Hangisi her gün Dünya’nın çevresinde dolanır?", "“Bütün uzay araçlarında astronot vardır.” Sorunuz: Satürn’ün yanından geçen araçtaki kişi kaç yıl yolda kalırdı?"]),
  ("İsteğe bağlı puanlama", "Doğru her satır 1 puan: 1. görev 5, 2. görev 3, 3. görev 3, 4. görev 3, 5. görev 1; toplam 15 puan."),
  ("Destek", "3. görevde önce iki teknolojinin 1. görevdeki satırlarını yan yana okutunuz; ✓ ile ✗’nin ayrıldığı sütun soruya dönüşür."),
  ("Zenginleştirme", "Yeni pul (gezgin araç) için anahtara bir soru daha eklesinler: “Bir gök cisminin yüzeyinde mi çalışır?”"),
  ("Dayanak", "Program FB.7.1.1. Dükkân, albüm ve satış notları kurgudur."),
 ])
