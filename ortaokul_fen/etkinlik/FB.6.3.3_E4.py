SON = " Clean flat vector-style educational illustration, soft natural colors, crisp outlines. No text, no letters, no numbers, no watermark. Do NOT draw any empty box, frame or blank band; the picture fills the whole width."
def torba(x, ad, yer, kosul, zemin, nem):
    o = f'<g transform="translate({x},0)"><rect x="4" y="26" width="152" height="104" rx="8" fill="{zemin}" stroke="#777" stroke-width="1.6"/>'
    o += f'<rect x="30" y="38" width="100" height="82" rx="5" fill="#fff" stroke="#3b7ea6" stroke-width="2"/><path d="M30 48h100" stroke="#3b7ea6" stroke-width="4"/><rect x="40" y="58" width="80" height="54" fill="{"#cfe8f7" if nem else "#f3efe6"}" stroke="#bbb"/>'
    for i in range(10): o += f'<ellipse cx="{52+(i%5)*14}" cy="{74+(i//5)*20}" rx="4.6" ry="3.6" fill="#8a8f3c" stroke="#5c6026"/>'
    return o + f'<text x="80" y="18" font-size="15" font-weight="700" text-anchor="middle">{ad}</text><text x="80" y="147" font-size="13" text-anchor="middle" font-weight="600">{yer}</text><text x="80" y="164" font-size="12.5" text-anchor="middle">{kosul}</text></g>'
SEMA = '<svg viewBox="0 0 660 170" width="172mm">' + torba(0,"1. torba","Dolabın içi","Ilık · nemli · karanlık","#8d8d92",1)+torba(166,"2. torba","Buzdolabı","Soğuk · nemli · karanlık","#6f8fa8",1)+torba(332,"3. torba","Dolabın içi","Ilık · kuru · karanlık","#8d8d92",0)+torba(498,"4. torba","Masanın üstü","Ilık · nemli · aydınlık","#fdf3c4",1)+'</svg>'
CIZ = '<svg viewBox="0 0 660 190" preserveAspectRatio="xMidYMid meet"><g fill="#fff" stroke="#15936b" stroke-width="1.6" stroke-dasharray="6 4"><rect x="8" y="26" width="200" height="124"/><rect x="230" y="26" width="200" height="124"/><rect x="452" y="26" width="200" height="124"/></g><g font-size="14" text-anchor="middle" font-weight="600"><text x="108" y="17">2. gün</text><text x="330" y="17">3. gün</text><text x="552" y="17">5. gün</text></g><g font-size="13"><text x="8" y="176">Kök: ............ mm</text><text x="230" y="176">Kök: ............ mm</text><text x="452" y="176">Kök: ............ mm</text></g></svg>'
q = lambda s: ("?", s)
E = dict(
 kod="FB.6.3.3", sinif=6, tur="Deney", baslik="Gemide Filizler Neden Çıkmadı?", bicim="Deney · Grup (4 kişi)", sure="40 dakika + 5 gün kısa gözlem",
 kazanim="Tohumun çimlenmesine etki eden faktörlere ilişkin hipotez oluşturabilme",
 amac="Çimlenmeye etki eden faktörler için hipotez kurmak, değişkenleri kontrol ederek hipotezleri sınamak.",
 istem={"FB.6.3.3_E4_G1": "Inside the small galley (kitchen) of a ship at sea, a round porthole on the wall showing blue waves. A male ship cook about forty, white apron and cap, stands in the centre looking puzzled at two identical clear glass jars on the steel counter in front of him. Left jar: small green-brown lentils with many white sprouts and tiny green leaves. Right jar: the same lentils, completely unsprouted, with a thin layer of frost on the glass. Behind him on the right, the open door of a big walk-in cold storage room with icicles and cold mist. Exactly two jars. Landscape 16:9." + SON},
 sayfalar=[[
  dict(t="uyaran", gorsel="FB.6.3.3_E4_G1", en=74, metin="<p>Uzun yola çıkan bir gemide taze yeşillik çabuk biter. Aşçı Sinan Usta bu yüzden iki kavanozda mercimek çimlendiriyor. Kavanozlardan biri filizle doluyor, öteki ise günlerdir aynı duruyor.</p><p>Görseldeki kavanozları inceleyiniz. Sonra dört torbayla küçük bir deney kurup Sinan Usta’ya filiz tarifi yazacaksınız.</p>"),
  dict(t="iki", b=[
   dict(t="guv", m=["Deneydeki mercimekler ve filizler yenmez.", "Dökülen suyu hemen siliniz.", "Torbalara dokunduktan sonra ellerinizi yıkayınız."]),
   dict(t="mal", m=["Yeşil mercimek: 40 tane (kırık olmayan)", "Kilitli buzdolabı poşeti: 4 adet", "Kâğıt havlu: 8 yaprak · Su · Dereceli kap", "Cetvel · Kalem · Etiket"])]),
  dict(t="uyaran", metin=f'<div class="cz">{SEMA}</div>'),
  dict(t="gorev", no=1, tur="Hipotez kur", k="Şemadaki torbaları inceleyiniz. Her soru için sınanabilir bir hipotez yazınız.",
       tablo=dict(yuk=12, gen=["62mm", ""], bas=["Sorumuz", "Hipotezimiz (… olursa … olur.)"], satir=[
        ["Sıcaklık çimlenmeyi etkiler mi?", q("Örnek: Ortam soğuk olursa daha az tohum çimlenir.")],
        ["Su çimlenmeyi etkiler mi?", q("Örnek: Tohumlar kuru kalırsa çimlenmez.")],
        ["Işık mercimeğin çimlenmesini etkiler mi?", q("Örnek: Ortam karanlık olursa da tohumlar çimlenir.")]])),
  dict(t="bas", m=["Her torbaya ikiye katlanmış 2 yaprak havlu ve 10 mercimek koyunuz.", "1, 2 ve 4. torbadaki havluyu 15’er mL suyla ıslatınız. 3. torbaya su koymayınız.", "Torbaların içinde biraz hava bırakıp ağızlarını kapatınız, numaralarını yazınız.", "Torbaları şemadaki yerlerine koyunuz. 4. torba güneşi doğrudan almasın.", "Beş gün boyunca aynı saatte çimlenen tohumları sayınız. Kökü kabuktan çıkan tohum çimlenmiş sayılır."]),
 ],[
  dict(t="gorev", no=2, tur="Değişkenleri belirle", k="Hangi iki torbanın karşılaştırılacağını bulup tabloyu tamamlayınız.",
       tablo=dict(yuk=10.5, gen=["30mm", "28mm", "36mm", "38mm", ""], bas=["Araştırılan", "Torbalar", "Bağımsız değişken", "Bağımlı değişken", "Kontrol edilenler"], satir=[
        [("o", "Sıcaklık"), ("o", "1 ve 2"), ("o", "Sıcaklık"), ("o", "Çimlenen tohum sayısı"), ("o", "Su, ışık, tohum türü ve sayısı")],
        ["Su", q("1 ve 3"), q("Su (havlunun nemi)"), q("Çimlenen tohum sayısı"), q("Sıcaklık, ışık, tohum türü ve sayısı")],
        ["Işık", q("1 ve 4"), q("Işık"), q("Çimlenen tohum sayısı"), q("Sıcaklık, su, tohum türü ve sayısı")]])),
  dict(t="gorev", no=3, tur="Gözle ve say", k="Her gün çimlenen toplam tohum sayısını yazınız.",
       tablo=dict(yuk=8.5, gen=["62mm", "", "", "", "", ""], bas=["Torba", "1. gün", "2. gün", "3. gün", "4. gün", "5. gün"], satir=[
        ["<b>1.</b> Ilık, nemli, karanlık", q("0"), q("4"), q("8"), q("9"), q("9")],
        ["<b>2.</b> Soğuk, nemli, karanlık", q("0"), q("0"), q("0"), q("0"), q("0")],
        ["<b>3.</b> Ilık, kuru, karanlık", q("0"), q("0"), q("0"), q("0"), q("0")],
        ["<b>4.</b> Ilık, nemli, aydınlık", q("0"), q("3"), q("8"), q("9"), q("9")]])),
  dict(t="gorev", no=4, tur="Çiz ve ölç", k="1. torbadan bir tohum seçip üç ayrı günde çiziniz. Kökün boyunu cetvelle ölçünüz.", kutu=58, zemin=CIZ,
       cev="Önce kabuk yarılır ve ucu sivri beyaz kök çıkar, sonra gövde uzar. Örnek ölçüm: 2. gün 3 mm, 3. gün 10 mm, 5. gün 30 mm."),
  dict(t="gorev", no=5, tur="Sonuca ulaş", k="Hipotezlerinizi 5. günün sayılarıyla karşılaştırınız.",
       tablo=dict(yuk=13, gen=["22mm", "40mm", ""], bas=["Faktör", "Hipotezim desteklendi mi?", "Kanıtım (torba ve sayı)"], satir=[
        ["Sıcaklık", q("Evet / Hayır"), q("Ilık 1. torbada 9, soğuk 2. torbada 0 tohum çimlendi. Uygun sıcaklık gerekir.")],
        ["Su", q("Evet / Hayır"), q("Nemli 1. torbada 9, kuru 3. torbada 0 tohum çimlendi. Su gerekir.")],
        ["Işık", q("Evet / Hayır"), q("Karanlıkta da aydınlıkta da 9 tohum çimlendi. Mercimek için ışık gerekmez.")]])),
 ],[
  dict(t="gorev", no=6, tur="Hatayı bul", k="Bir grup 4. torbayı güneş gören kalorifer üstüne koymuş. Havlu kurumuş, 2 tohum çimlenmiş. Grup “Işık çimlenmeyi engeller.” demiş. Bu sonuca neden güvenemeyeceğimizi açıklayınız.", satir=4,
       cev="1. torbayla karşılaştırıldığında yalnız ışık değil, sıcaklık ve su miktarı da değişmiştir. Sonucun hangisinden kaynaklandığı bilinemez. Torba oda sıcaklığında tutulmalı, havlu nemli kalmalıdır."),
  dict(t="gorev", no=7, tur="Önerme sun", k="Sinan Usta için üç adımlı bir filiz tarifi yazınız. Her adımda deneyinizden bir kanıt kullanınız.",
       tablo=dict(yuk=25, gen=["12mm", "80mm", ""], bas=["Adım", "Ne yapsın?", "Kanıtımız"], satir=[
        ["1", q("Örnek: Mercimekleri nemli tutsun."), q("Kuru torbada hiç tohum çimlenmedi.")],
        ["2", q("Örnek: Kavanozu soğuk depoya değil, ılık mutfağa koysun."), q("Soğuktaki torbada 0, ılıktakinde 9 tohum çimlendi.")],
        ["3", q("Örnek: Çimlenene kadar ışık aramasın; dolap da olur."), q("Karanlıktaki ve aydınlıktaki torbalarda sayı aynı.")]])),
  dict(t="gorev", no=8, tur="Yeni hipotez kur", k="Bu deneyde denemediğiniz bir faktör seçiniz. O faktörle ilgili yeni bir hipotez yazınız.", satir=4,
       cev="Örnek: Tohum türü: “Mercimek, nohuttan daha kısa sürede çimlenir.” Tohumun yaşı, suyun tuzlu olması, suyun miktarı da seçilebilir. Hipotez ölçülebilir olmalıdır."),
  dict(t="rubrik", m=[["Hipotez", "Hipotezler sınanamıyor", "Bir ya da iki hipotez uygun", "Üç hipotez de sınanabilir"], ["Değişkenler", "Torbalar yanlış seçilmiş", "Torbalar doğru, değişken eksik", "Torbalar ve değişkenler doğru"], ["Gözlem ve kayıt", "Günlerin çoğu boş", "Sayılar var, çizim ya da ölçüm eksik", "Sayılar, çizim ve ölçüm tam"], ["Sonuç ve tarif", "Kanıt kullanılmamış", "Bazı adımların kanıtı var", "Her adım deneyle kanıtlanmış"]]),
 ]],
 ogretmen=[
  ("Süreç bileşenleri", "a) faktörleri tanımlama (1), b) neden sonuç ilişkisi (5, 6), c) değişkenleri belirleme (2), ç) değişkenleri kontrol etme (3, 6), d) önerme sunma (1, 7, 8)."),
  ("Hazırlık ve süre", ["Kabuklu yeşil mercimek kullanınız. Kırmızı mercimeğin kabuğu soyulup ikiye ayrılmıştır, çimlenmez.", "İlk gün 20 dk: 1 ve 2. görev, kurulum. Her gün 3–5 dk: sayım. Son gün 20 dk: 5–8. görev.", "Pazartesi başlatınız, son sayım cuma ya da cumartesi yapılır. Cumartesi yoksa 4. günde bitirilebilir.", "Buzdolabı 4–6 °C olmalıdır. Hafta sonu torbaları eve veriniz."]),
  ("Beklenen sonuç", "Kırmızı sayılar örnek ölçümdür. 1 ve 4. torbada tohumların çoğu 2–4. günde çimlenir. Buzdolabında beş günde hiç ya da en çok bir iki tohum çimlenir; daha uzun sürede birkaçı daha çimlenebilir."),
  ("Oksijen", "Oksijensiz ortam sınıfta kurulamaz, bu nedenle deneye alınmadı. Çimlenen tohumun oksijene de gereksinim duyduğunu siz açıklayınız; torbada hava bu yüzden bırakılır."),
  ("Malzeme yoksa", "3 ve 4. görevin kırmızı değerlerini hazır veri olarak tahtaya yazınız."),
  ("Kabul edilen farklı yanıtlar", ["1. görev: “Işık olmazsa çimlenmez.” de geçerli bir hipotezdir; deney onu desteklemez.", "5. görev: Yanıt grubun kendi hipotezine göre evet ya da hayır olur; önemli olan sayıyla tutarlı olmasıdır."]),
  ("Olası yanılgılar ve sorulacak soru", ["“Her tohum için ışık gerekir.” Sorunuz: 1. torba neredeydi, kaç tohum çimlendi?", "“Hipotezim yanlış çıktı, deney bozuldu.” Sorunuz: Yanlış çıkan hipotezden ne öğrendiniz?", "“Tohum çimlenmek için toprak ister.” Sorunuz: Torbada toprak var mıydı?"]),
  ("Puanlama", "Dört ölçüt, her biri 1–3 puan. Not = toplam ÷ 12 × 100."),
  ("Destek", "2. görevde önce “İki torbada farklı olan tek şey ne?” diye sorunuz; şemada o sözcüğü daire içine aldırınız."),
  ("Zenginleştirme", "8. görevdeki hipotezi evde iki torbayla sınayıp sonucu tablo olarak getirsinler."),
  ("Atık", "Filizler toprağa dikilir ya da organik atığa atılır. Küflenen torba açılmadan çöpe konur."),
  ("Dayanak", "Program FB.6.3.3. Gemi öyküsü ve örnek ölçümler kurgudur. Mercimek yaklaşık 5 °C’nin altında çimlenmez, 15–20 °C dolayında hızlı çimlenir. Bazı tohumların ışığa gereksinimi vardır; sonuç mercimek içindir."),
 ])
