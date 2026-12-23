SON = " Horizontal 16:9. Clean flat vector-style educational illustration, soft natural colors, crisp outlines. No text, no letters, no numbers, no watermark. Do NOT draw any empty box, frame or blank band; the picture fills the whole width."
CICEK = '''<svg viewBox="-10 0 490 215" width="125mm"><path d="M230 214V188" stroke="#4c9a4a" stroke-width="9"/><path d="M212 178C150 168 95 120 84 40C140 58 200 110 216 172zM248 178C310 168 365 120 376 40C320 58 260 110 244 172z" fill="#fbf3b8" stroke="#c9b24a" stroke-width="2"/><path d="M206 186Q172 190 158 168Q190 164 214 178zM254 186Q288 190 302 168Q270 164 246 178z" fill="#8ccb7e" stroke="#4c9a4a" stroke-width="1.6"/>
<path d="M230 62C224 100 226 120 214 142C204 164 214 190 230 190S256 164 246 142C234 120 236 100 230 62z" fill="#b6dca0" stroke="#4c9a4a" stroke-width="2"/><ellipse cx="230" cy="60" rx="13" ry="6" fill="#7fb96a" stroke="#4c9a4a" stroke-width="1.6"/><g fill="#fff" stroke="#777"><circle cx="224" cy="158" r="4.5"/><circle cx="236" cy="158" r="4.5"/><circle cx="230" cy="171" r="4.5"/></g>
<g fill="none" stroke="#b98a2a" stroke-width="2.6"><path d="M210 172C196 140 184 120 178 92M250 172C264 140 276 120 282 92"/></g><g fill="#f2a516" stroke="#a86c00" stroke-width="1.6"><ellipse cx="177" cy="84" rx="7" ry="12"/><ellipse cx="283" cy="84" rx="7" ry="12"/></g>
<g stroke="#555" stroke-width="1.2"><path d="M290 82L388 100M241 58L330 18M242 160L388 150M296 178L388 190M92 60L70 24"/></g><g font-size="13"><text x="392" y="98">Erkek organ</text><text x="392" y="113" font-size="11.5">(polen burada)</text><text x="334" y="20">Dişi organ</text><text x="392" y="150">Dişi organın</text><text x="392" y="165">alt kısmı</text><text x="392" y="195">Çanak yaprak</text><text x="30" y="18">Taç yaprak</text></g></svg>'''
def dongu():
    k = [(105, 40, "Tohum"), (310, 40, ""), (515, 40, "Yapraklı, uzun bitki"), (515, 118, ""), (310, 118, ""), (105, 118, "")]
    o = '<svg viewBox="0 0 620 158" width="164mm"><defs><marker id="d" markerWidth="8" markerHeight="8" refX="6" refY="4" orient="auto"><path d="M0 0L8 4L0 8z" fill="#15936b"/></marker></defs><g stroke="#15936b" stroke-width="2.4" marker-end="url(#d)">'
    for p in ("M185 40H227", "M390 40H432", "M515 64V92", "M435 118H393", "M230 118H188", "M105 94V67"): o += f'<path d="{p}" fill="none" marker-end="url(#d)"/>'
    o += "</g>"
    for i, (x, y, t) in enumerate(k): o += f'<rect x="{x-78}" y="{y-22}" width="156" height="44" rx="8" fill="{"#e6f5ef" if t else "#fff"}" stroke="#15936b" stroke-width="1.8"/><text x="{x-70}" y="{y-7}" font-size="12" font-weight="700" fill="#0b5e44">{i+1}</text><text x="{x}" y="{y+6}" font-size="13" text-anchor="middle">{t}</text>'
    return o + "</svg>"
E = dict(
 kod="FB.6.3.2", sinif=6, tur="Yapılandırma (konu sırasında)", baslik="On İki Yaşındaki Çocuğun Buluşu", bicim="İkili çalışma", sure="40 dakika",
 kazanim="Bitkilerde üreme, büyüme ve gelişme hakkında bilimsel çıkarım yapabilme",
 amac="Bir çiçeğin meyve vermesi ve bir bitkinin büyümesi için nelerin gerektiğini verilerden bulmak.",
 sayfalar=[[
  dict(t="uyaran", gorsel="FB.6.3.2_E2_G1", en=80, metin="<p>Vanilya, bir orkidenin meyvesinden elde edilir. Bitki Meksika’dan Réunion Adası’na götürüldü. Adada çiçek açtı ama yıllarca meyve vermedi. Meksika’da çiçeklere konan arılar adada yoktu.</p><p>1841’de adada yaşayan 12 yaşındaki Edmond, ince bir çubukla çiçeğe dokundu. Bir süre sonra o çiçeğin yerinde meyve büyüdü.</p>"),
  dict(t="gorev", no=1, tur="Çiçeği incele", k="Edmond çubukla hangi iki kısım arasında köprü kurmuş olabilir? Polenin izlediği yolu okla çiziniz.", ciz=CICEK,
       cev="Erkek organdan dişi organa. Ok, erkek organın sarı ucundan başlar, dişi organın tepesinde biter."),
  dict(t="gorev", no=2, tur="Verileri incele", k="Bir vanilya serasında her denemede 10 çiçek izlendi. Boş sütuna “ulaştı”, “ulaşmadı” ya da “bazılarına ulaştı” yazınız.",
       tablo=dict(yuk=9, gen=["18mm", "80mm", "", "30mm"], bas=["Deneme", "Çiçeklere ne yapıldı?", "Polen dişi organın tepesine ulaştı mı?", "Oluşan meyve"], satir=[
        [("o", "1"), ("o", "Arı yok, çiçeklere dokunulmadı."), ("o", "Ulaşmadı"), ("o", "0")],
        ["2", "Arı yok, polen çubukla dişi organın tepesine kondu.", ("?", "Ulaştı"), "9"],
        ["3", "Arı yok, polen çubukla taç yaprağa kondu.", ("?", "Ulaşmadı"), "0"],
        ["4", "Seraya arı kondu, arı bazı çiçeklere uğradı.", ("?", "Bazılarına ulaştı"), "4"],
        ["5", "Arı kondu ama çiçekler ince tülle örtüldü.", ("?", "Ulaşmadı"), "0"]])),
  dict(t="gorev", no=3, tur="Kuralını yaz", k="Bir çiçekten meyve oluşması için ne olmalıdır? Kuralınızı yazınız.", satir=2,
       cev="Polen, erkek organdan dişi organın tepesine taşınmalıdır (tozlaşma). Polen ulaşmayan çiçekte meyve oluşmaz."),
 ],[
  dict(t="gorev", no=4, tur="Farkı bul", k="Aynı boydaki dört vanilya bitkisi bir ay izlendi. K ile karşılaştırıp uzamayı azaltan farkı yazınız.",
       tablo=dict(yuk=9, gen=["18mm", "", "", "24mm", "26mm", "44mm"], bas=["Bitki", "Işık", "Su", "Sıcaklık", "Uzama", "K’den farkı"], satir=[
        [("o", "K"), ("o", "Aydınlık, gölgeli"), ("o", "Düzenli"), ("o", "27 °C"), ("o", "40 cm"), ("o", "Karşılaştırma bitkisi")],
        ["L", "Karanlık oda", "Düzenli", "27 °C", "5 cm", ("?", "Işık almıyor")], ["M", "Aydınlık, gölgeli", "Verilmedi", "27 °C", "4 cm", ("?", "Su verilmemiş")], ["N", "Aydınlık, gölgeli", "Düzenli", "12 °C", "3 cm", ("?", "Sıcaklık düşük")]])),
  dict(t="gorev", no=5, tur="Kuralını yaz", k="Bir bitkinin büyümesi hangi etkenlere bağlıdır? Tablodan iki sayı kullanarak yazınız.", satir=3,
       cev="Işığa, suya ve uygun sıcaklığa bağlıdır. Örnek: Koşulları uygun K bitkisi 40 cm, ışık almayan L bitkisi 5 cm uzadı."),
  dict(t="gorev", no=6, tur="Yaşam döngüsünü tamamla", k="Boş kutulara uygun evreyi yazınız: <span style='font-weight:400'>Tozlaşma · Fide · Meyve · Çiçek</span>", ciz=dongu(),
       cev="2: Fide, 4: Çiçek, 5: Tozlaşma, 6: Meyve. (Meyvenin içindeki tohumla döngü yeniden başlar.)"),
  dict(t="gorev", no=7, tur="Kurallarını sına", k="Kurallarınızı iki yeni durumda deneyiniz. Tahmininizi ve nedenini yazınız.",
       tablo=dict(yuk=15, gen=["74mm", "44mm", ""], bas=["Yeni durum", "Ne beklersiniz?", "Neden?"], satir=[
        ["Kabak çiçekleri açtı. Hafta boyunca yağmur yağdı, arılar uçmadı.", ("?", "Az kabak oluşur."), ("?", "Polen dişi organa taşınamaz.")],
        ["Boyu uzayan domates fidesi, ışık almayan bir depoya kondu; suyu ve sıcaklığı uygun.", ("?", "Büyümesi yavaşlar, bitki zayıflar."), ("?", "Büyüme için ışık da gerekir.")]])),
  dict(t="gorev", no=8, tur="Çıkış sorusu", k="Bir köyde kiraz ağaçları çiçekteyken böcek ilacı sıkıldı, arılar öldü. O yıl kiraz az oldu. Nedenini ve köylülere bir önerinizi yazınız.", satir=4,
       cev="Arılar öldüğü için polen dişi organlara az taşındı, az meyve oluştu. Öneri: Ağaçlar çiçekteyken ilaç sıkılmamalıdır."),
 ]],
 istem={"FB.6.3.2_E2_G1": "Tropical island plantation in the morning, about 1841. In the foreground on the right, a 12-year-old boy of African descent in a simple light shirt and straw hat leans gently toward a climbing vanilla orchid vine on a wooden post. With his right hand he holds one thin wooden stick that touches the centre of one large pale yellow-green orchid flower; a tiny yellow pollen grain cluster is visible on the tip of the stick. The vine has thick green oval leaves and exactly three open pale yellow-green flowers. On the lower part of the vine hangs one bunch of long thin green pods. In the background green hills and the blue sea. No bees and no other insects anywhere. Calm, dignified mood." + SON},
 ogretmen=[
  ("Süreç bileşenleri", "a) Etkenlere ait nitelikleri tanımlama (1. görev). b) Veri toplama ve kaydetme (2 ve 4. görev). c) Yorumlama ve değerlendirme (3, 5–8. görev)."),
  ("Uygulama", ["5 dk: metin ve 1. görev.", "12 dk: 2 ve 3. görev. Herkes önce kendi kuralını yazar, sonra ikili uzlaşır.", "13 dk: 4–6. görev.", "10 dk: 7 ve 8. görev."]),
  ("Dikkat", ["“Tozlaşma” sözcüğünü 3. görev bitmeden kullanmayınız; öğrenci olayı kendi cümlesiyle anlatsın, sonra adını siz söyleyiniz.", "Çizim, kısımları göstermek için sadeleştirilmiş genel bir çiçektir. Vanilya çiçeğinde polen ile dişi organın arasında ince bir zar bulunur; Edmond çubukla bu zarı kaldırmıştır."]),
  ("Gerçek çiçekle", "Olanak varsa lale, zambak ya da gelincik gibi iri bir çiçekte aynı kısımları buldurunuz. Polen alerjisi olanlar yalnız uzaktan bakar."),
  ("Kabul edilen farklı yanıtlar", ["4. görev, L için “karanlıkta kalmış.”", "7. görev, 1. satır: “Hiç oluşmaz” yanıtı, polen taşınamadığı gerekçesiyle kabul edilir.", "7. görev, 2. satır: “Bir süre ince ve soluk uzar, sonra zayıflar” yanıtı da doğrudur.", "8. görev: “Akşam arılar kovandayken” ya da “çiçekler döküldükten sonra ilaçlanmalı.”"]),
  ("Olası yanılgılar ve sorulacak soru", ["“Her çiçek meyve olur.” Sorunuz: 1. denemede 10 çiçek açtı, kaç meyve oluştu?", "“Arı çiçeğe zarar verir.” Sorunuz: 1 ve 4. denemede fark nedir?", "“Bitkiye yalnız su yeter.” Sorunuz: L bitkisine su verildi mi, ne kadar uzadı?"]),
  ("İsteğe bağlı puanlama", "Veriyi okuma, kuralı yazma ve sınama için 1–3 puan; toplam 9 puan."),
  ("Destek", "2. görevde polenin konduğu yeri 1. görevdeki çizimde parmakla göstertiniz."),
  ("Zenginleştirme", "Vanilya satan bir dükkândaki çubuğun neden pahalı olduğunu, her çiçeğe elle dokunulduğunu düşünerek açıklasınlar."),
  ("Dayanak", "Program FB.6.3.2. Edmond Albius’un 1841’de Réunion Adası’nda vanilya için hızlı bir elle tozlaştırma yolu bulduğu gerçektir. Tablolardaki deneme verileri kurgudur."),
 ])
