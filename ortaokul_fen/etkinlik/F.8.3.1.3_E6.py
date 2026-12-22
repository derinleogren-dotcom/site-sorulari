SON = " Clean flat vector-style educational illustration, soft natural colors, crisp outlines. No text, no letters, no numbers, no watermark. Do NOT draw any empty box, frame or blank band; the picture fills the whole width."
def harita():
    k = lambda x, y, w, t, r, h=28: f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="6" fill="{r}" stroke="#0b5e44" stroke-width="1.5"/><text x="{x+w/2}" y="{y+19}" font-size="13" font-weight="700" text-anchor="middle">{t}</text>'
    b = lambda x, y, n: f'<rect x="{x}" y="{y}" width="152" height="30" rx="4" fill="#fff" stroke="#c01f1f" stroke-width="1.6"/><text x="{x+7}" y="{y+20}" font-size="13" font-weight="700" fill="#c01f1f">{n}</text>'
    t = lambda x, y, m: f'<text x="{x}" y="{y}" font-size="12" text-anchor="middle">{m}</text>'
    s = '<svg viewBox="0 0 680 200" width="180mm"><g stroke="#777" stroke-width="1.6" fill="none"><path d="M340 32V44M110 56V44H570V56M340 44V56"/></g>'
    s += k(280, 4, 120, "BASINÇ", "#94d2bb") + k(50, 56, 120, "Katı", "#e6f5ef") + k(280, 56, 120, "Sıvı", "#e6f5ef") + k(510, 56, 120, "Gaz", "#e6f5ef")
    s += t(110, 103, "Şu artarsa basınç artar:") + b(34, 107, 1) + t(110, 158, "Şu artarsa basınç azalır:") + b(34, 164, 2)
    s += t(262, 103, "Şu ikisi artarsa artar:") + b(196, 107, 3) + b(196, 164, 4) + '<path d="M340 84V90M262 90H436M262 90V93M436 90V93M110 84V91M570 84V91" stroke="#777" stroke-width="1.6" fill="none"/>'
    s += t(436, 103, "Basınç, sıvıyla iletilir:") + b(360, 107, 5)
    s += t(593, 103, "Atmosferin yaptığı:") + b(518, 107, 6)
    return s + '</svg>'
E = dict(
 kod="F.8.3.1.3", sinif=8, tur="Bütünleştirme (ünite sonu)", baslik="Çiftlikte Basınç Avı", bicim="Bireysel çalışma", sure="40 dakika",
 kazanim="Katı, sıvı ve gazların basınç özelliklerinin günlük yaşam ve teknolojideki uygulamalarına örnekler verir.",
 amac="Bir çiftlikteki araçlardan yola çıkarak basınç ünitesinin bilgilerini birleştirmek ve kendi öğrenmenizi değerlendirmek.",
 istem={"F.8.3.1.3_E6_G1": "One wide busy farmyard scene in side view, all things clearly separated. Left: a water tank standing on a tall metal tower, with a pipe going down to a tap that fills a drinking trough. Centre: a green tractor with very wide, large rear tyres and narrower front tyres, with a front loader raising one round straw bale; the shiny silver hydraulic cylinders of the loader arms are clearly visible; its narrow front wheels are sunk a little in wet mud. In front of it, a pitchfork with thin sharp tines is stuck in a small hay pile. Right: a black-and-white cow stands calmly in an open milking shed with the four cups of a milking machine attached to its udder, hoses leading to a steel milk can. A farmer in rubber boots looks at the sunken front wheels." + SON},
 sayfalar=[[
  dict(t="uyaran", gorsel="F.8.3.1.3_E6_G1", en=96, metin="<p>Yağmurlu bir gecenin sabahında çiftçi Hacer Hanım işe koyuluyor. İnek sağılacak, yalak dolacak, saman balyaları taşınacak. Çiftlikteki işlerin çoğunu basınç kolaylaştırıyor. Birinde ise basınç, Hacer Hanım’a sorun çıkarıyor.</p>"),
  dict(t="gorev", no=1, tur="Bağlantıyı kur (F.8.3.1.1, F.8.3.1.2, F.8.3.1.3)", k="Kavram haritasındaki boşlukları doldurunuz. İki kavram artacaktır.<br><span style='font-weight:400'>ağırlık · derinlik · kabın genişliği · yüzey alanı · yoğunluk · Pascal ilkesi · hacim · açık hava basıncı</span>", ciz=harita(),
       cev="1 ağırlık · 2 yüzey alanı · 3 ve 4 derinlik, yoğunluk (sırası değişebilir) · 5 Pascal ilkesi · 6 açık hava basıncı. Artanlar: kabın genişliği, hacim."),
  dict(t="gorev", no=2, tur="Yanlışı düzelt (F.8.3.1.1, F.8.3.1.2, F.8.3.1.3)", k="Cümle doğruysa D, yanlışsa Y yazınız. Yanlışlarda altı çizili bölümü düzeltiniz.",
       tablo=dict(yuk=12.5, gen=["", "13mm", "42mm"], bas=["Çiftlikten cümleler", "D / Y", "Doğrusu"], satir=[
        ["Traktörün arka lastiği geniş olunca toprağa yaptığı basınç <u>azalır</u>.", ("?", "D"), ("?", "")],
        ["Su deposu daha yükseğe konursa yalaktaki musluğa gelen suyun basıncı <u>azalır</u>.", ("?", "Y"), ("?", "artar")],
        ["Su yüksekliği eşit olan geniş ve dar iki deponun tabanındaki su basınçları <u>eşittir</u>.", ("?", "D"), ("?", "")],
        ["Sağım başlığı sütü çekerken içindeki hava basıncı, dışarıdaki hava basıncından <u>büyüktür</u>.", ("?", "Y"), ("?", "küçüktür")],
        ["Dirgenin uçları sivriltilirse samana değen yüzey alanı <u>küçülür</u>.", ("?", "D"), ("?", "")],
        ["Kapalı borudaki yağ, kendisine uygulanan basıncı <u>yalnız aşağıya</u> iletir.", ("?", "Y"), ("?", "her yöne")]])),
 ],[
  dict(t="gorev", no=3, tur="Görselde avla (F.8.3.1.3)", k="Her satırdaki ipucuna uyan aracı ya da parçayı görselde bulunuz. Çiftlik dışından da birer örnek yazınız.",
       tablo=dict(yuk=8.6, gen=["66mm", "", ""], bas=["İpucu", "Çiftlikteki", "Çiftlik dışından örneğim"], satir=[
        ["Katı basıncını <b>azaltmak</b> için yapılmış", ("?", "Traktörün geniş arka lastiği"), ("?", "Örnek: Kar ayakkabısı")],
        ["Katı basıncını <b>artırmak</b> için yapılmış", ("?", "Dirgenin sivri uçları"), ("?", "Örnek: Bıçak, iğne")],
        ["Sıvının <b>derinliğinden</b> yararlanıyor", ("?", "Kule üstündeki su deposu"), ("?", "Örnek: Yükseğe asılan serum")],
        ["Sıvının basıncı <b>iletmesinden</b> yararlanıyor", ("?", "Kaldırma kolunun silindirleri"), ("?", "Örnek: Araba freni, berber koltuğu")],
        ["<b>Hava basıncı farkından</b> yararlanıyor", ("?", "Süt sağım makinesi"), ("?", "Örnek: Elektrikli süpürge, vantuz")]])),
  dict(t="gorev", no=4, tur="Sorunu çöz (F.8.3.1.1 ve F.8.3.1.3)", k="Traktör balyayı kaldırınca dar ön tekerlekleri çamura daha çok battı. Tablodaki üç soruyu yanıtlayınız.",
       tablo=dict(yuk=17, gen=["62mm", ""], bas=["Soru", "Yanıtım"], satir=[
        ["<b>Kol, ağır balyayı nasıl kaldırıyor?</b><br>Yağ, basınç, iletmek sözcüklerini kullanınız.", ("?", "Pompa yağa basınç uygular. Kapalı borulardaki yağ basıncı silindirdeki pistona iletir, piston kolu yukarı iter.")],
        ["<b>Ön tekerlekler neden daha çok battı?</b>", ("?", "Balyanın ağırlığı ön tekerleklere bindi. Yüzey alanı aynı kaldığı için çamura yapılan basınç arttı.")],
        ["<b>Balyayı bırakmadan batma nasıl azaltılır?</b>", ("?", "Ön tekerleklerin altına geniş kalas koymak ya da geniş lastik takmak. Yüzey alanı artar, basınç azalır.")]])),
  dict(t="gorev", no=5, tur="Kendini değerlendir", k="Her satırda size uyan kutuyu işaretleyiniz. Kanıt olarak iyi yaptığınız görevin numarasını yazınız.",
       tablo=dict(yuk=7.4, gen=["", "25mm", "20mm", "24mm", "24mm"], bas=["Bunu …", "Yapabiliyorum", "Kısmen", "Henüz değil", "Kanıtım"], satir=[
        ["Katı basıncını etkileyen değişkenleri açıklamak", ("?", "Serbest"), ("?", ""), ("?", ""), ("?", "1, 2, 4")],
        ["Sıvı basıncını etkileyen değişkenleri açıklamak", ("?", ""), ("?", ""), ("?", ""), ("?", "1, 2")],
        ["Basıncın yaşamdaki uygulamalarına örnek vermek", ("?", ""), ("?", ""), ("?", ""), ("?", "3, 4")]])),
  dict(t="gorev", no=6, tur="Çıkış sorusu", k="Bu ünitede en çok karıştırdığınız iki kavramı ve onları artık nasıl ayırt ettiğinizi yazınız.", satir=2,
       cev="Örnek: Ağırlık ile basıncı karıştırıyordum. Ağırlık aynı kalsa da yüzey alanı değişince basınç değişir."),
  dict(t="rubrik", m=[["Kavramlar (1, 2)", "12 maddenin 6’sından azı doğru", "6–9 madde doğru", "10–12 madde doğru"], ["Uygulamalar (3)", "En çok 4 doğru örnek", "5–7 doğru örnek", "8–10 doğru örnek"], ["Sorunu çözme (4)", "Basınçla açıklanmamış", "Bir ya da iki yanıt gerekçeli", "Üç yanıt da basınçla gerekçeli"]]),
 ]],
 ogretmen=[
  ("Uygulama", ["12 dk: 1 ve 2. görev, ardından iki kişi yanıtlarını karşılaştırır.", "20 dk: 3 ve 4. görev.", "8 dk: 5 ve 6. görev; çıkış yanıtları toplanır."]),
  ("Kabul edilen farklı yanıtlar", ["3. görevde katı basıncını azaltan örnek olarak geniş lastik beklenir; çizmenin geniş tabanı da gerekçesiyle kabul edilir.", "4. görevde ön tekerlek sayısını artırmak ya da yere taş sermek de olur."]),
  ("Olası yanılgılar ve sorulacak soru", ["“Büyük depo, büyük basınç yapar.” Sorunuz: İki deponun su yüksekliği eşitse genişlik neyi değiştirir?", "“Makine sütü emer.” Sorunuz: Başlığın içindeki hava azalınca dışarıdaki hava ne yapar?", "“Yağ, kuvveti olduğu gibi iletir.” Sorunuz: Büyük pistonda kuvvet neden daha büyük? (İletilen basınçtır.)"]),
  ("Telafi rehberi", ["1. görev 1–2, 2. görevin 1 ve 5. cümlesi, 4. görev: F.8.3.1.1.", "1. görev 3–4, 2. görevin 2 ve 3. cümlesi: F.8.3.1.2.", "1. görev 5–6, 2. görevin 4 ve 6. cümlesi, 3. görev: F.8.3.1.3."]),
  ("Puanlama", "Üç ölçüt, her biri 1–3 puan. Not = toplam ÷ 9 × 100. 5 ve 6. görev puanlanmaz."),
  ("Destek", "1. görevde artan iki kavramı baştan söyleyiniz. 3. görevde aracın yerini gösterip adını ve nedenini isteyiniz."),
  ("Zenginleştirme", "Evde ya da sokakta aynı ipuçlarına uyan beş yeni örnek bulup çizsinler. Pascal ilkesini bir cümleyle anlatıp “ilke” denmesinin nedenini tartışsınlar."),
  ("Dayanak", "Program F.8.3.1.1, F.8.3.1.2, F.8.3.1.3; bağıntı kullanılmaz. Çiftlik kurgudur, araçların çalışma biçimi gerçektir."),
 ])
