SON = " Clean flat vector-style educational illustration, soft natural colors, crisp outlines. No text, no letters, no numbers, no watermark. Do NOT draw any empty box, frame or blank band; the picture fills the whole width."
def harita():
    k = lambda x, y, w, t, r: f'<rect x="{x}" y="{y}" width="{w}" height="26" rx="6" fill="{r}" stroke="#0b5e44" stroke-width="1.5"/><text x="{x+w/2}" y="{y+18}" font-size="13.5" font-weight="700" text-anchor="middle">{t}</text>'
    b = lambda x, y, n, w: f'<rect x="{x}" y="{y}" width="{w}" height="27" rx="4" fill="#fff" stroke="#c01f1f" stroke-width="1.6"/><text x="{x+6}" y="{y+18}" font-size="13" font-weight="700" fill="#c01f1f">{n}</text>'
    t = lambda x, y, m: f'<text x="{x}" y="{y}" font-size="12.5" text-anchor="middle">{m}</text>'
    s = '<svg viewBox="0 0 720 186" width="182mm"><g stroke="#777" stroke-width="1.6" fill="none"><path d="M360 28V37M238 46V37H600V46M58 88V79H418V88M238 72V79M178 79V88M298 79V88M540 88V79H662V88M600 72V79"/></g>'
    s += k(250, 2, 220, "IŞIK BİR YÜZEYE ÇARPAR", "#94d2bb") + k(178, 46, 120, "Yansır", "#e6f5ef") + k(540, 46, 120, "Soğurulur", "#e6f5ef")
    for x, a, c, n in ((58, "Pürüzsüz", "yüzeyde", 1), (178, "Pürüzlü", "yüzeyde", 2), (298, "Hep küçük, düz", "gösteren ayna", 3), (418, "Gelme açısı 35° ise", "yansıma açısı", 4), (540, "Işığı soğuran", "madde", 5), (662, "Hepsini soğuran", "cismin rengi", 6)):
        s += t(x, 104, a) + t(x, 119, c) + b(x - 55, 126, n, 110)
    return s + t(360, 178, "Yalnız bir renk ışığı yansıtan cisim o renkte, bütün renkleri yansıtan cisim beyaz görünür.") + '</svg>'
def esya():
    F = ('<path d="M-34 24H34L28 14H20Q20-22 0-22Q-20-22-20 14H-28Z"/>', '<path d="M-24-14H24L17 26H-17Z"/><path d="M-24-14Q0-42 24-14" fill="none"/>', '<path d="M-6-30H6V-14Q15-8 15 2V26H-15V2Q-15-8-6-14Z"/>', '<path d="M-20-30H2V6Q24 8 24 26H-20Z"/>')
    A = (("Beyaz şapka", "#ffffff"), ("Kırmızı kova", "#dc3527"), ("Yeşil şişe", "#36a350"), ("Siyah çizme", "#2a2a2a"))
    s = '<svg viewBox="0 0 720 176" width="152mm"><rect x="118" y="2" width="600" height="76" rx="6" fill="#f7fafc" stroke="#cfdcd7"/><rect x="118" y="98" width="600" height="76" rx="6" fill="#fff" stroke="#c01f1f" stroke-dasharray="6 4"/><g font-size="13.5" font-weight="700"><text x="4" y="38">Gün ışığında</text><text x="4" y="130" fill="#c01f1f">Yalnız kırmızı</text><text x="4" y="147" fill="#c01f1f">ışıkta: Boya!</text></g>'
    for i, (f, (ad, r)) in enumerate(zip(F, A)):
        x = 193 + i * 150; s += f'<g transform="translate({x},42)" fill="{r}" stroke="#444" stroke-width="2">{f}</g><g transform="translate({x},138)" fill="#fff" stroke="#444" stroke-width="2">{f}</g><text x="{x}" y="92" font-size="13" text-anchor="middle">{ad}</text>'
    return s + '</svg>'
E = dict(
 kod="FB.6.4.6", sinif=6, tur="Bütünleştirme (ışık konusunun sonu)", baslik="Deniz Fenerinde Bir Işık Günü", bicim="Bireysel çalışma", sure="40 dakika",
 kazanim="Cisimlerin siyah, beyaz ve renkli görünmesini bilimsel olarak gözlemleyebilme",
 amac="Bir deniz fenerinde gördüklerinizle ışık konusunu birleştirmek ve kendi öğrenmenizi değerlendirmek.",
 istem={"FB.6.4.6_E6_G1": "A small stone pier with a lighthouse on a bright sunny day, wide side view, all things clearly separated. Centre: a round white-painted matte lighthouse tower with a black dome roof on top and a glass lamp room. In front of the tower on the flat stone pier: one large perfectly still rain puddle that shows a sharp upside-down reflection of the white tower and black dome. Left: rough choppy sea with many small waves and no reflection of anything in it. Right: at the corner of the keeper's stone hut a round bulging (convex) traffic mirror on a pole, turned toward the viewer, showing the whole pier and a boat very small and upright. A lighthouse keeper woman in a yellow coat carries a coil of rope." + SON},
 sayfalar=[[
  dict(t="uyaran", gorsel="FB.6.4.6_E6_G1", en=84, metin="<p>Fener bekçisi Derya Hanım’ın bütün işi ışıktır. Gündüz iskeleyi dolaşıp aynaları siler. Akşam fenerin beyaz ışığını yakar. Gece kulede çalışırken gözleri karanlığa alışık kalsın diye yalnız kırmızı ışık veren küçük bir lamba kullanır.</p>"),
  dict(t="gorev", no=1, tur="Bağlantıyı kur (FB.6.4.1–FB.6.4.4, FB.6.4.6)", k="Şemadaki kutuları doldurunuz. İki söz artacaktır.<br><span style='font-weight:400'>düzgün yansıma · siyah · 55° · ısınır · tümsek ayna · dağınık yansıma · çukur ayna · 35°</span>", ciz=harita(),
       cev="1 düzgün yansıma · 2 dağınık yansıma · 3 tümsek ayna · 4 35° · 5 ısınır · 6 siyah. Artanlar: 55°, çukur ayna."),
  dict(t="gorev", no=2, tur="Yanlışı düzelt (FB.6.4.1–FB.6.4.6)", k="Cümle doğruysa D, yanlışsa Y yazınız. Yanlışlarda altı çizili bölümü düzeltiniz.",
       tablo=dict(yuk=8.6, gen=["", "13mm", "46mm"], bas=["Fenerden cümleler", "D / Y", "Doğrusu"], satir=[
        ["Dalgalı denizde kulenin net görüntüsü oluşmaz, çünkü ışık <u>düzgün</u> yansır.", ("?", "Y"), ("?", "dağınık")],
        ["Düz aynaya gelen ışının gelme ve yansıma açıları <u>eşittir</u>.", ("?", "D"), ("?", "")],
        ["Köşedeki tümsek ayna, iskelenin <u>geniş</u> bir bölümünü gösterir.", ("?", "D"), ("?", "")],
        ["Siyah halat güneşte beyaz halattan çok ısınır, çünkü ışığı daha çok <u>yansıtır</u>.", ("?", "Y"), ("?", "soğurur")],
        ["Fenerin beyaz ışığı <u>tek bir renkten</u> oluşur.", ("?", "Y"), ("?", "bütün ışık renklerinden")],
        ["Gün ışığında yeşil şişe, yeşil ışığı <u>yansıttığı</u> için yeşil görünür.", ("?", "D"), ("?", "")]])),
  dict(t="gorev", no=3, tur="Görselde avla (FB.6.4.1, FB.6.4.3, FB.6.4.4)", k="İpucuna uyan yeri görselde bulunuz.",
       tablo=dict(yuk=8.6, gen=["", "", "", ""], bas=["Işığı düzgün yansıtıyor, kuleyi ters gösteriyor", "Pürüzlü, kuleyi göstermiyor", "Her şeyi küçük ve düz gösteriyor", "Güneşte en çok ısınan bölüm"], satir=[[("?", "Su birikintisi"), ("?", "Dalgalı deniz"), ("?", "Köşedeki tümsek ayna"), ("?", "Siyah kubbe")]])),
 ],[
  dict(t="gorev", no=4, tur="Boya ve açıkla (FB.6.4.4, FB.6.4.6)", k="Eşyaları yalnız kırmızı ışıkta görünecekleri renge boyayınız, sonra tabloyu doldurunuz.", ciz=esya(),
       tablo=dict(yuk=7.5, gen=["64mm", "", "", "", ""], bas=["", "Şapka", "Kova", "Şişe", "Çizme"], satir=[
        ["Kırmızı ışığı yansıtır mı, soğurur mu?", ("?", "Yansıtır"), ("?", "Yansıtır"), ("?", "Soğurur"), ("?", "Soğurur")],
        ["Görünen renk", ("?", "Kırmızı"), ("?", "Kırmızı"), ("?", "Siyah"), ("?", "Siyah")]])),
  dict(t="gorev", no=5, tur="Fenerin sorunlarını çöz (FB.6.4.3–FB.6.4.6)", k="Her sorun için önerinizi ve nedenini yazınız.",
       tablo=dict(yuk=12, gen=["86mm", "32mm", ""], bas=["Sorun", "Önerim", "Nedeni"], satir=[
        ["Lambanın ışığı dağılıyor. Işığı denize toplu göndermek için lambanın arkasına hangi ayna konmalı?", ("?", "Çukur ayna"), ("?", "Lamba uygun yere konunca ışığı bir yönde toplu yansıtır.")],
        ["Kubbenin altındaki oda yazın çok ısınıyor. Kubbe hangi renge boyanmalı?", ("?", "Beyaz ya da açık renk"), ("?", "Işığın çoğunu yansıtır, azını soğurur.")],
        ["Beyaz lamba bozuldu. Kırmızı ve yeşil lambanın yanına hangi renk lamba konursa ışık yine beyaz görünür?", ("?", "Mavi"), ("?", "Kırmızı, yeşil ve mavi ışık birleşince beyaz görünür.")]])),
  dict(t="gorev", no=6, tur="Kendini değerlendir", k="Her satırda size uyan kutuyu işaretleyiniz. Kanıt olarak iyi yaptığınız görevin numarasını yazınız.",
       tablo=dict(yuk=6.4, gen=["", "25mm", "18mm", "23mm", "20mm"], bas=["Bunu …", "Yapabiliyorum", "Kısmen", "Henüz değil", "Kanıtım"], satir=[
        ["Düzgün ve dağınık yansımayı ayırmak", ("?", "Serbest"), ("?", ""), ("?", ""), ("?", "1, 2, 3")],
        ["Gelme ve yansıma açısını karşılaştırmak", ("?", ""), ("?", ""), ("?", ""), ("?", "1, 2")],
        ["Aynaları görüntüsünden ve işinden tanımak", ("?", ""), ("?", ""), ("?", ""), ("?", "1, 2, 3, 5")],
        ["Soğurulan ışığın ısıttığını açıklamak", ("?", ""), ("?", ""), ("?", ""), ("?", "1, 2, 5")],
        ["Beyaz ışığın yapısını açıklamak", ("?", ""), ("?", ""), ("?", ""), ("?", "2, 5")],
        ["Cisimlerin rengini açıklamak", ("?", ""), ("?", ""), ("?", ""), ("?", "1, 2, 4")]])),
  dict(t="gorev", no=7, tur="Çıkış sorusu", k="Bu konuda en çok karıştırdığınız iki kavramı ve artık nasıl ayırdığınızı yazınız.", satir=2,
       cev="Örnek: Yansıma ile soğurmayı karıştırıyordum. Yansıyan ışık yüzeyden geri döner, soğurulan ışık maddede kalır ve onu ısıtır."),
  dict(t="rubrik", m=[["Kavramlar (1, 2)", "12 maddenin 6’sından azı doğru", "6–9 madde doğru", "10–12 madde doğru"], ["Gözlem (3, 4)", "En çok 2 eşya ya da yer doğru", "3–6 eşya ya da yer doğru", "7–8 eşya ya da yer doğru"], ["Sorunu çözme (5)", "Neden yazılmamış", "Bir ya da iki öneri gerekçeli", "Üç öneri de gerekçeli"]]),
 ]],
 ogretmen=[
  ("Uygulama", ["15 dk: 1–3. görev, ardından iki kişi yanıtlarını karşılaştırır.", "17 dk: 4 ve 5. görev. Kırmızı ve siyah boya kalemi gerekir.", "8 dk: 6 ve 7. görev; çıkış yanıtları toplanır."]),
  ("Kabul edilen farklı yanıtlar", ["4. görevde siyah yerine “çok koyu, karanlık” denebilir. Gerçek yeşil şişe kırmızı ışığın azını yansıtabilir, koyu kahverengi görünebilir.", "5. görevde kubbenin üstüne gölgelik ya da parlak kaplama da kabul edilir.", "Mavi lamba için gerekçe: “Üç ana ışık rengi tamamlanır.”"]),
  ("Olası yanılgılar ve sorulacak soru", ["“Kırmızı ışık her şeyi kırmızı yapar.” Sorunuz: Şişe kırmızı ışığı yansıtıyor mu?", "“Siyah cisim siyah ışık yansıtır.” Sorunuz: Bütün ışığı soğuran cisimden gözümüze ne gelir?", "“Renk cismin içindedir, ışıkla ilgisi yoktur.” Sorunuz: Aynı şişe iki ışıkta neden farklı göründü?"]),
  ("Telafi rehberi", ["FB.6.4.1: 1. görev 1–2, 2. görevin 1. cümlesi, 3. görev.", "FB.6.4.2: 1. görev 4, 2. görevin 2. cümlesi.", "FB.6.4.3: 1. görev 3, 2. görevin 3. cümlesi, 5. görevin 1. satırı.", "FB.6.4.4: 1. görev 5, 2. görevin 4. cümlesi, 5. görevin 2. satırı.", "FB.6.4.5: 2. görevin 5. cümlesi, 5. görevin 3. satırı.", "FB.6.4.6: 1. görev 6, 2. görevin 6. cümlesi, 4. görev."]),
  ("Puanlama", "Üç ölçüt, her biri 1–3 puan. 4. görevde her eşya bir maddedir. Not = toplam ÷ 9 × 100. 6 ve 7. görev puanlanmaz."),
  ("Destek", "1. görevde artan iki sözü baştan söyleyiniz. 4. görevde önce “Bu eşya hangi renk ışığı yansıtır?” sorusunu sözlü yanıtlatınız."),
  ("Zenginleştirme", "Aynı dört eşya yalnız yeşil ışıkta nasıl görünürdü? Çizip boyasınlar. (Şapka ve şişe yeşil, kova ve çizme siyah.)"),
  ("Dayanak", "Program FB.6.4.1–FB.6.4.6; bağıntı, ışınla görüntü çizimi ve renk filtresi yoktur. Eski fenerlerde lambanın arkasında çukur ayna kullanılmıştır; bugünkü fenerlerde çoğunlukla mercek bulunur. Derya Hanım kurgudur."),
 ])
