def harita():
    s = '<svg viewBox="0 0 720 210" width="156mm"><defs><marker id="u" markerWidth="7" markerHeight="7" refX="6" refY="3.5" orient="auto"><path d="M0 0L7 3.5L0 7z" fill="#555"/></marker></defs><g stroke="#555" stroke-width="1.8" fill="none">'
    for d in ("M146 41H284","M424 41H562","M354 62V146","M632 62V146","M562 167H426"): s += f'<path d="{d}" marker-end="url(#u)"/>'
    s += '<path d="M282 167H150" stroke-dasharray="6 4" marker-end="url(#u)"/></g><g font-size="14" text-anchor="middle">'
    for x, y, t, b in ((76,41,"1",1),(354,41,"2",1),(632,41,"3",1),(354,167,"4",1),(632,167,"Güneş",0),(76,167,"Voyager 1",0)):
        s += f'<rect x="{x-70}" y="{y-21}" width="140" height="42" rx="8" fill="{"#fff" if b else "#e6f5ef"}" stroke="#15936b" stroke-width="2"/>'
        s += f'<text x="{x-60}" y="{y-7}" font-size="13.5" font-weight="700" fill="#0b5e44">{t}</text><path d="M{x-56} {y+13}h112" stroke="#bbb"/>' if b else f'<text x="{x}" y="{y+5}" font-weight="700">{t}</text>'
    s += '<text x="215" y="28">milyarlarcası</text><text x="215" y="58">içindedir</text><text x="493" y="28">milyarlarcası</text><text x="493" y="58">içindedir</text><text x="361" y="108" text-anchor="start">bizimkinin adı</text><text x="639" y="108" text-anchor="start">bize en yakını</text><text x="494" y="158">içindedir</text><text x="215" y="158" font-weight="700" fill="#0b5e44">5</text><path d="M158 186H276" stroke="#bbb"/><text x="354" y="206" font-size="13.5">Noktalı ok: 5 numaralı boşluğa ilişkiyi yazınız.</text>'
    return s + '</g></svg>'
SOL = '<svg viewBox="0 0 400 100" preserveAspectRatio="none"><path d="M200 0V100" stroke="#bbb" vector-effect="non-scaling-stroke"/></svg><div style="position:absolute;top:1mm;left:2mm;color:#0b5e44;font-weight:700;font-size:9.4pt">Yenilenmiş model</div><div style="position:absolute;top:1mm;left:51.5%;color:#0b5e44;font-weight:700;font-size:9.4pt">Değişikliğin gerekçesi</div>'
YK = [("?", ""), ("?", ""), ("?", ""), ("?", "")]
E = dict(
 kod="FB.7.1.5", sinif=7, tur="Bütünleştirme (tema sonu)", baslik="Voyager’ın Taşıdığı Mektup", bicim="Bireysel", sure="40 dakika",
 kazanim="Yıldız, galaksi ve evren kavramlarını açıklayarak yapılandırabilme",
 amac="Uzay teknolojileri, uzay problemleri, yıldızlar, galaksi ve evren hakkında öğrendiklerimizi tek bir olayda birleştirmek.",
 sayfalar=[[
  dict(t="uyaran", gorsel="FB.7.1.5_E6_G1", en=74, metin="<p>Voyager 1, 1977’de fırlatıldı ve gezegenlerin yanından geçerek yoluna devam etti. Üzerinde Dünya’dan sesler, müzikler ve 55 dilde selam taşıyan altın kaplama bir plak var. Türkçe selam da bunların arasında.</p><p>Araç bugün o kadar uzakta ki ona gönderilen sinyal yaklaşık bir günde ulaşıyor. Güneş’e en yakın yıldızın ışığı ise bize 4 yıldan uzun sürede geliyor.</p>"),
  dict(t="gorev", no=1, tur="Bağlantıları kur · FB.7.1.5", k="Kavram haritasındaki beş boşluğu doldurunuz.", ciz=harita(),
       cev="1: Evren · 2: Galaksi · 3: Yıldız · 4: Samanyolu Galaksisi · 5: “içindedir” ya da “içinde yol alıyor”"),
  dict(t="gorev", no=2, tur="Yanlışı düzelt · FB.7.1.1, 7.1.3, 7.1.4, 7.1.5", k="Cümlelerin başına D ya da Y yazınız. Yanlış olanları doğru biçimde yeniden yazınız.",
       tablo=dict(yuk=8, gen=["92mm", "13mm", ""], bas=["Cümle", "D / Y", "Doğrusu"], satir=[
        ["Voyager 1, uydular gibi Dünya’nın çevresinde dolanır.", ("?", "Y"), ("?", "Dünya’dan uzaklaşan bir uzay sondasıdır.")],
        ["Voyager 1 insansızdır, bilgileri radyo sinyaliyle yollar.", ("?", "D"), ("?", "")],
        ["Yörüngede bırakılan roket parçaları çalışan uydulara çarpabilir.", ("?", "D"), ("?", "")],
        ["Güneş, yaşamının sonunda süpernova olarak patlayacaktır.", ("?", "Y"), ("?", "Güneş küçük kütlelidir, beyaz cüceye dönüşür.")],
        ["Büyük kütleli yıldızlar, küçük kütlelilerden kısa yaşar.", ("?", "D"), ("?", "")],
        ["Bir takımyıldızdaki yıldızların hepsi bize aynı uzaklıktadır.", ("?", "Y"), ("?", "Yan yana görünürler ama uzaklıkları farklıdır.")]])),
  dict(t="gorev", no=3, tur="Neden, problem, çözüm · FB.7.1.3", k="Tablodaki iki olayın yol açabileceği problemi ve bir çözüm önerinizi yazınız.",
       tablo=dict(yuk=13, gen=["70mm", "", ""], bas=["Olay", "Yol açabileceği problem", "Çözüm önerisi"], satir=[
        ["Roketin boş üst parçası Dünya’nın yörüngesinde kalıyor.", ("?", "Uzay çöpü olur, uydulara çarpabilir."), ("?", "Örnek: Son yakıtıyla atmosfere indirilip yakılması.")],
        ["Yakıtı biten bir sonda, Satürn’ün yaşam bulunabilecek bir uydusuna yakın dolanıyor.", ("?", "Uyduya çarpıp Dünya’dan mikrop taşıyabilir."), ("?", "Örnek: Yakıtı bitmeden gezegenin atmosferinde yakılması.")]])),
 ],[
  dict(t="gorev", no=4, tur="Modeli yeni kanıta göre yenile · FB.7.1.1, 7.1.2", k="Bora, Voyager modeline Dünya’ya yakın uydulardaki gibi iki Güneş paneli taktı. Aşağıdaki kanıta göre modeli çizerek yenileyiniz, gerekçesini yazınız.<br><span style='font-weight:400'><b>Yeni kanıt:</b> Voyager 1’in bulunduğu yere, Dünya’ya gelenin binde birinden çok daha az Güneş ışığı ulaşır. Sonda, Dünya’ya sinyal yollamak için büyük bir çanak anten taşır.</span>", kutu=46, zemin=SOL,
       cev="Çizim: Güneş panelleri kaldırılmış; gövde, Dünya’ya dönük büyük çanak anten, bir çubuğun ucunda ışığa gerek duymayan güç kaynağı, kamera ve ölçüm araçları. Gerekçe: O uzaklıkta Güneş ışığı panele yetmez; elektrik başka bir kaynaktan sağlanmalıdır."),
  dict(t="gorev", no=5, tur="Mektubu yaz · FB.7.1.1, 7.1.4, 7.1.5", k="Plağı 100 bin yıl sonra bulacak birine 5–6 cümlelik bir mektup yazınız. Şu sözleri kullanınız: evren, galaksi, yıldız, Güneş’in geleceği, uzay sondası.", satir=5,
       cev="Örnek: “Merhaba. Bu plağı içinde insan olmayan bir uzay sondası taşıdı. Biz evrendeki milyarlarca galaksiden birinde, Samanyolu’nda yaşıyoruz. Yıldızımızın adı Güneş; çevresinde dolanan üçüncü gezegende oturuyoruz. Güneş, milyarlarca yıl sonra kırmızı dev olacak, sonunda beyaz cüceye dönüşecek. Siz bunu okurken o hâlâ parlıyor olmalı.”"),
  dict(t="gorev", no=6, tur="Kendini değerlendir", k="Her satırda size uyan kutuyu işaretleyip kanıt olarak bir görev numarası yazınız.",
       tablo=dict(yuk=6.6, gen=["88mm", "", "", "", ""], bas=["Bunu yapabiliyorum", "Evet", "Kısmen", "Henüz değil", "Kanıtım (görev no)"], satir=[
        ["Uzay teknolojilerini karşılaştırabilirim.", *YK[:3], ("?", "2, 4")], ["Bir uzay aracı modelini kanıta göre yenileyebilirim.", *YK[:3], ("?", "4")], ["Uzay araştırmalarının yol açtığı bir probleme çözüm önerebilirim.", *YK[:3], ("?", "3")], ["Yıldızların yaşamını sırasıyla anlatabilirim.", *YK[:3], ("?", "2, 5")], ["Yıldız, galaksi ve evreni ilişkilendirebilirim.", *YK[:3], ("?", "1, 5")]])),
  dict(t="gorev", no=7, tur="Çıkış sorusu", k="Bu ünitede en çok karıştırdığınız iki kavramı ve aralarındaki farkı bir cümleyle yazınız.", satir=2,
       cev="Örnek: Takımyıldız ile galaksiyi karıştırıyordum. Takımyıldız yalnız bize yan yana görünen yıldızlardır, galaksi ise gerçekten bir arada duran milyarlarca yıldızdır."),
  dict(t="rubrik", m=[["Kavram ilişkileri", "Sıra yanlış", "1–2 boşluk hatalı", "Haritanın tamamı doğru"], ["Yanlışı düzeltme", "En çok 2 cümle doğru", "3–5 cümle doğru", "Altı cümle ve düzeltmeler doğru"], ["Problem ve model", "Kanıt kullanılmamış", "Çözüm ya da gerekçe eksik", "Çözümler ve model kanıta dayalı"], ["Mektup", "İki söz kullanılmış", "Bütün sözler var, 1 bilgi hatalı", "Bütün sözler doğru ilişkiyle kullanılmış"]]),
 ]],
 istem={"FB.7.1.5_E6_G1": "One wide scene in deep dark space. In the centre foreground flies an unmanned space probe like the Voyager spacecraft: one large white dish antenna, a small ten-sided body, one long thin boom to the lower left carrying a cylindrical power source, another boom to the right carrying cameras, and on the side of the body one shiny round golden disc clearly visible. No solar panels and no astronauts. The dish antenna points toward the far LEFT, where the Sun is only a small bright yellow star far away. In the background, from the lower left to the upper right, the bright milky band of the galaxy with thousands of tiny stars and dark dust clouds. Horizontal 16:9. Clean flat vector-style educational illustration, soft natural colors, crisp outlines. No text, no letters, no numbers, no watermark. Do NOT draw any empty box, frame or blank band; the picture fills the whole width."},
 ogretmen=[
  ("Kapsam", "1. temanın beş çıktısı: FB.7.1.1 (2, 4, 5. görev), FB.7.1.2 (4), FB.7.1.3 (2, 3), FB.7.1.4 (2, 5), FB.7.1.5 (1, 2, 5)."),
  ("Uygulama", ["1–3. görev 18 dk, 4. görev 8 dk, 5. görev 9 dk, 6 ve 7. görev 5 dk.", "Süre yetmezse mektup evde tamamlanabilir."]),
  ("Yanlış yapılırsa geri dönülecek yer", ["1. görev ve 2. görevin 6. cümlesi: FB.7.1.5, kavram haritası.", "2. görevin 1 ve 2. cümlesi: FB.7.1.1, uydu ile sonda farkı.", "2. görevin 3. cümlesi ve 3. görev: FB.7.1.3, uzay çöpü.", "2. görevin 4 ve 5. cümlesi, 5. görevde Güneş’in geleceği: FB.7.1.4, yaşam yolları.", "4. görev: FB.7.1.2, modeli kanıta göre yenileme."]),
  ("Kabul edilen farklı yanıtlar", ["4. görevde öğrenci güç kaynağına “pil” ya da “yakıt” diyebilir. Voyager’da ışık istemeyen, ısıdan elektrik üreten bir güç kaynağı vardır; adı öğrenciden istenmez.", "3. görevde uygulanabilir her çözüm kabul edilir.", "5. görevde sözlerin sırası serbesttir."]),
  ("Olası yanılgılar ve sorulacak soru", ["“Voyager, Samanyolu’ndan çıktı.” Sorunuz: Sinyal ona bir günde ulaşıyor, en yakın yıldızın ışığı kaç yılda geliyor?", "“Galaksi, Güneş Sistemi’nin içindedir.” Sorunuz: Güneş Sistemi’nde kaç yıldız var, galakside kaç tane?", "“Güneş bir yıldız değildir.” Sorunuz: Uzaktaki Voyager’dan bakınca Güneş nasıl görünür?"]),
  ("Puanlama", "Dört ölçüt, her biri 1–3 puan. Not = toplam ÷ 12 × 100. 6 ve 7. görev puanlanmaz."),
  ("Destek", "5. görev için cümle başları veriniz: “Bu plağı taşıyan araç …”, “Bizim galaksimizin adı …”, “Güneş gelecekte …”."),
  ("Zenginleştirme", "Plağa konacak üç yeni resim seçip her biri için birer cümlelik gerekçe yazsınlar."),
  ("Dayanak", "Program FB.7.1.1–7.1.5. Altın plak ve 55 dilde selam: NASA. Voyager 1, Kasım 2026’da Dünya’dan yaklaşık bir ışık günü uzaklığa ulaştı. 3. görevdeki ikinci olay, 2017’de Satürn’ün atmosferine yönlendirilen Cassini sondasından esinlenmiştir. Bora kurgudur."),
 ])
