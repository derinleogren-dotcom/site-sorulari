def mercekler():
    r, o = 90, ''
    A = [("1 · Buğdayın yaprak hücresi", "Çekirdek içeride, koyu renkli."), ("2 · Çekirdekte ne var?", "Paketlenmiş, kısa ve kalın yapı.", "Siyezde 14 tane."), ("3 · Paketi açınca", "Çok uzun, iki zincirli,", "sarmal molekül."),
         ("4 · Molekülün bir bölümü", "Belirli bir özellikten sorumlu", "nükleotid dizisi."), ("5 · En küçük parça", "Bir fosfat, bir şeker ve", "bir organik bazdan oluşur.")]
    for i, a in enumerate(A):
        cx, cy = 115 + (i % 3) * 230, 96 + (i // 3) * 285
        o += f'<path d="M{cx+64} {cy+64}l24 24" stroke="#8a6230" stroke-width="11" stroke-linecap="round"/><circle cx="{cx}" cy="{cy}" r="{r}" fill="#fff" stroke="#0b5e44" stroke-width="4"/>'
        if i == 0: o += f'<rect x="{cx-52}" y="{cy-36}" width="104" height="72" rx="12" fill="#dff0c8" stroke="#5f8f35" stroke-width="4"/><circle cx="{cx+12}" cy="{cy}" r="22" fill="#c9b3e6" stroke="#6b4aa0" stroke-width="2.5"/><path d="M{cx} {cy-4}q6-10 12 0t12 0M{cx-1} {cy+8}q7-9 13 0t12-2" fill="none" stroke="#4a2c80" stroke-width="2.5"/>'
        o += f'<text x="{cx}" y="{cy+113}" font-size="13.5" font-weight="700" fill="#0b5e44" text-anchor="middle">{a[0]}</text>' + "".join(f'<text x="{cx}" y="{cy+130+j*15}" font-size="12.5" text-anchor="middle">{t}</text>' for j, t in enumerate(a[1:]))
        if i: o += f'<text x="{cx-70}" y="{cy+170}" font-size="13">Adı:</text><path d="M{cx-40} {cy+172}h112" stroke="#777"/>'
    o += '<g font-size="13.5"><text x="482" y="312" font-weight="700" fill="#0b5e44">Büyükten küçüğe diz</text>' + "".join(f'<text x="482" y="{352+j*46}">{j+1}.</text><path d="M500 {354+j*46}h150" stroke="#777"/>' for j in range(4)) + '</g>'
    return f'<svg viewBox="0 0 690 560" width="172mm">{o}</svg>'
K = [("O", "Nükleotid", "Nükleotidlerden oluşan, iki zincirli yönetici molekül kim?"), ("K", "Çekirdek zarı", "Bitkiye yeşil rengini veren yapı kim?"), ("M", "Kromozom", "Zincir bitti!"),
     ("T", "Başla", "DNA’nın yapı birimi kim?"), ("U", "Gen", "DNA’nın paketlenip kısalmasıyla oluşan yapı kim?"), ("A", "Hücre duvarı", "Hücrenin enerji santrali kim?"), ("H", "DNA", "DNA’nın bir özellikten sorumlu bölümü kim?")]
KART = '<div style="display:grid;grid-template-columns:repeat(4,1fr);gap:3mm">' + "".join(f'<div style="border:.4mm dashed #15936b;border-radius:2mm;overflow:hidden;font-size:9.8pt;line-height:1.25;min-height:35mm;display:flex;flex-direction:column"><div style="background:#e6f5ef;padding:1.6mm 2mm;display:flex;justify-content:space-between;font-weight:700"><span>{b}</span><span style="background:#0b5e44;color:#fff;border-radius:50%;width:6mm;height:6mm;text-align:center;line-height:6mm">{h}</span></div><div style="padding:1.6mm 2mm;flex:1">{s}</div></div>' for h, b, s in K) + '<div style="display:flex;flex-direction:column;justify-content:center;font-size:9.8pt;font-weight:600">Şifre:<div style="display:flex;gap:1.2mm;margin-top:1.5mm">' + '<span style="width:7mm;height:9mm;border:.35mm solid #555;border-radius:1mm"></span>' * 5 + '</div></div></div>'
E = dict(
 kod="F.8.2.1.1", sinif=8, tur="Pekiştirme (konu bitince)", baslik="Siyez Tanesinin İçine Yolculuk", bicim="İkili çalışma", sure="15 dakika",
 kazanim="Nükleotid, gen, DNA ve kromozom kavramlarını açıklayarak bu kavramlar arasında ilişki kurar.",
 amac="Nükleotid, gen, DNA ve kromozomu çizerek tanımak, aralarındaki ilişkiyi kurmak.",
 sayfalar=[[
  dict(t="uyaran", gorsel="F.8.2.1.1_E3_G1", en=74, metin="<p>Kastamonulu çiftçi Satı Teyze, büyüklerinden kalan siyez buğdayını hâlâ ekiyor. Tohumlarını inceleyen araştırmacılar, siyezin bir vücut hücresinde 14, ekmeklik buğdayınkinde 42 kromozom olduğunu anlattı.</p><p>Satı Teyze’nin torunu Kaan, hücrenin içini görmek istiyor.</p>"),
  dict(t="gorev", no=1, tur="Büyüteçle yaklaş ve çiz", k="Boş merceklere ipuçlarında anlatılan yapıları çizip adlarını yazınız. Dört yapıyı büyükten küçüğe diziniz.", ciz=mercekler(),
       cev="2 kromozom (X ya da çubuk biçimi) · 3 DNA (ikili sarmal) · 4 gen (sarmalın boyanmış bir bölümü) · 5 nükleotid (fosfat, şeker, baz). Sıra: kromozom, DNA, gen, nükleotid."),
 ],[
  dict(t="gorev", no=2, tur="Kart zinciri oyunu", k="“Başla” kartındaki sorunun yanıtını bir başka kartın üst bölümünde bulup o karttan devam ediniz. İki kart zincire girmez. Geçtiğiniz kartların harflerini sırayla yazınız.", ciz=KART,
       cev="Başla (T) → Nükleotid (O) → DNA (H) → Gen (U) → Kromozom (M). Şifre: TOHUM. Zincire girmeyenler: çekirdek zarı (K), hücre duvarı (A)."),
  dict(t="gorev", no=3, tur="Hatayı bul, düzelt", k="Kaan’ın defterindeki üç cümlede de hata var. Cümleleri düzeltip nedenini yazınız.",
       tablo=dict(yuk=38, gen=["50mm", "58mm", ""], bas=["Kaan’ın cümlesi", "Doğrusu", "Nedeni"], satir=[
        ["Siyezin bir hücresinde 14 kromozom var, demek ki 14 geni var.", ("?", "Siyezin 14 kromozomunda çok sayıda gen vardır."), ("?", "Gen, DNA’nın bir bölümüdür. Bir kromozomdaki DNA’da çok sayıda gen bulunur.")],
        ["Gen, DNA’nın dışında duran ayrı bir parçadır.", ("?", "Gen, DNA’nın bir bölümüdür."), ("?", "Gen de nükleotidlerden oluşur ve DNA zinciri üzerinde yer alır.")],
        ["Ekmeklik buğdayın kromozomu daha çok, demek ki nükleotid çeşidi de daha çok.", ("?", "İki buğdayda da dört çeşit nükleotid vardır."), ("?", "Nükleotidler taşıdıkları baza göre adenin, timin, guanin ve sitozin nükleotidi olarak dört çeşittir. Canlılarda değişen, bunların sayısı ve dizilişidir.")]])),
 ]],
 istem={"F.8.2.1.1_E3_G1": "Wide 16:9 scene in a golden einkorn wheat field in northern Turkey with green forested hills behind. On the left one elderly village woman with a flowered headscarf holds three wheat ears in her left hand. On the right one boy about thirteen in a blue shirt holds one large magnifying glass over the wheat ears; through the lens the grains of ONE ear appear clearly enlarged, showing slim flat ears with long thin awns and small husked grains in two neat rows. In the foreground one open cloth sack full of small brown grains. Exactly two people. Clean flat vector-style educational illustration, soft natural colors, crisp outlines. No text, no letters, no numbers, no watermark. Do NOT draw any empty box, frame or blank band; the picture fills the whole width."},
 ogretmen=[
  ("Uygulama", ["Konu bitince yapılır: 1. görev 6 dk, 2. görev 4 dk, 3. görev 5 dk.", "Çizimlerde güzellik değil, ayırt edici özellik aranır.", "2. görev kartlar kesilerek masada dizme oyunu olarak da oynanabilir."]),
  ("Kendini denetleme", "Şifre TOHUM çıkmıyorsa ikili, son doğru karttan yeniden başlar. Şifreyi harflerden tahmin edenlere zinciri kartların içeriğiyle anlattırınız."),
  ("Kabul edilen farklı yanıtlar", ["Kromozom tek çubuk ya da X biçiminde çizilebilir.", "Gen, DNA çiziminin bir bölümü renklendirilerek ya da çerçevelenerek gösterilebilir.", "3. görevde kaç gen olduğu sorulmaz; “çok sayıda” yeterlidir."]),
  ("Olası yanılgılar ve sorulacak soru", ["“Her kromozomda bir gen vardır.” Sorunuz: 14 özellik bütün bir buğdayı anlatmaya yeter mi?", "“Kromozom ile DNA ayrı ayrı maddelerdir.” Sorunuz: 2. mercekteki paketi açınca ne çıktı?", "“Kromozom sayısı çok olan canlı daha gelişmiştir.” Sorunuz: Ekmeklik buğdayda 42, insanda 46 kromozom var; aradaki fark neyi anlatır?"]),
  ("Puanlama", "1. görev 5 (dört çizim ve ad, bir sıralama), 2. görev 4 (doğru geçiş), 3. görev 6 puan (cümle başına 2); toplam 15 puan."),
  ("Destek", "1. görevde yapı adlarını tahtaya karışık yazınız; öğrenci önce adları, sonra çizimleri yapsın."),
  ("Zenginleştirme", "Dört kavramı da kullanarak Satı Teyze’nin anlayacağı en çok iki cümlelik bir açıklama yazsınlar."),
  ("Dayanak", "Program F.8.2.1.1. Kromozom sayıları gerçektir (siyez 14, ekmeklik buğday 42) ve siyez Kastamonu’da yetiştirilir. Satı Teyze ile Kaan kurgudur."),
 ])
