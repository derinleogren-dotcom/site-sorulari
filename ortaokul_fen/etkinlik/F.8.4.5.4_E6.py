SON = " Clean flat vector-style educational illustration, soft natural colors, crisp outlines. No text, no letters, no numbers, no watermark. Do NOT draw any empty box, frame or blank band; the picture fills the whole width."
def ku(x, y, w, t, bos=0):
    r = f'<rect x="{x-w/2}" y="{y-15}" width="{w}" height="30" rx="7" fill="{"#fff" if bos else "#0b5e44"}" stroke="#0b5e44" stroke-width="1.8"/>'
    return r + (f'<circle cx="{x-w/2+15}" cy="{y}" r="9.5" fill="#f2b84b"/><text x="{x-w/2+15}" y="{y+5}" font-size="13" font-weight="800" text-anchor="middle">{t}</text>' if bos else f'<text x="{x}" y="{y+5}" font-size="13.5" font-weight="700" fill="#fff" text-anchor="middle">{t}</text>')
AG = ('<svg viewBox="0 0 700 236" width="158mm"><g fill="none" stroke="#777" stroke-width="1.8"><path d="M310 38L165 66M390 38L535 66M165 96V122M120 150L85 186M165 152V186M210 150L262 186M535 96L450 122M535 96L620 122M450 152V186M620 152V186"/></g>'
 + ku(350, 24, 190, "Maddeye ısı verilirse") + ku(165, 81, 190, "sıcaklığı artabilir") + ku(535, 81, 190, "hâli değişebilir")
 + ku(165, 137, 220, "Gereken ısı nelere bağlı?") + ku(75, 201, 118, "1", 1) + ku(200, 201, 118, "2", 1) + ku(322, 201, 112, "3", 1)
 + ku(450, 137, 160, "Bu sırada sıcaklık") + ku(620, 137, 156, "Gereken ısı") + ku(450, 201, 132, "4", 1) + ku(612, 201, 160, "5", 1)
 + '<text x="612" y="232" font-size="12.5" text-anchor="middle">(iki etken)</text><text x="450" y="232" font-size="12.5" text-anchor="middle">(saf maddede)</text></svg>')
def eksen(dolu):
    s = '<svg viewBox="0 0 560 170" preserveAspectRatio="xMidYMid meet"%s><path d="M70 10V150H540" fill="none" stroke="#333" stroke-width="2"/><path d="M70 90H530" stroke="#aaa" stroke-dasharray="5 4"/><g font-size="13"><text x="62" y="94" text-anchor="end">0</text><text x="62" y="138" text-anchor="end">−5</text><text x="62" y="34" text-anchor="end">10</text><text x="536" y="166" text-anchor="end">Zaman</text><text transform="translate(18,82) rotate(-90)" text-anchor="middle">Sıcaklık (°C)</text></g><path d="M66 134h8M66 90h8M66 30h8" stroke="#333" stroke-width="2"/>' % (' width="100mm"' if dolu else '')
    if dolu: s += '<path d="M70 134L130 90H400L500 30" fill="none" stroke="#c01f1f" stroke-width="2.6"/><path d="M270 90l-8-9m8 9l8-9" stroke="#c01f1f" stroke-width="2"/><text x="270" y="74" font-size="13" font-weight="700" fill="#c01f1f" text-anchor="middle">İstanbul</text>'
    return s + '</svg>'
q = lambda *a: [("?", x) for x in a]
E = dict(
 kod="F.8.4.5.4", sinif=8, tur="Bütünleştirme (ısı konusunun sonu)", baslik="Dağdan Şerbete Kar Yolculuğu", bicim="Bireysel", sure="40 dakika",
 kazanim="Günlük yaşamda meydana gelen hâl değişimleri ile ısı alışverişini ilişkilendirir.",
 amac="Isınma, hâl değişimi, ısınma grafiği ve ısı alışverişi bilgilerini tek bir öyküde birleştirip kendimizi değerlendirmek.",
 istem={"F.8.4.5.4_E6_G1": "Wide 16:9 historical Ottoman-era scene on a summer day. LEFT background: a high mountain with patches of white snow near the top. CENTER: a caravan of three mules walking down a path to the right, each carrying two big blocks of snow wrapped in thick brown felt; water drips from the bottom of the felt bundles onto the path. RIGHT foreground: a sherbet seller with turban and striped apron under a canvas awning, a copper bowl full of red sherbet with white snow pieces floating in it on his counter; many small water droplets clearly visible on the OUTSIDE surface of the copper bowl." + SON},
 sayfalar=[[
  dict(t="uyaran", gorsel="F.8.4.5.4_E6_G1", en=76, metin="<p>Buzdolabı yokken yazın soğuk şerbet içmek kolay değildi. Osmanlı döneminde karcılar, dağda kışın bastırıp sakladıkları karı kalıp kalıp keser, keçeye sarar, katırlarla iskeleye indirir, oradan gemiyle İstanbul’a yollardı.</p><p>Kar yolda erir, yetişen bölümü şerbeti soğuturdu. Bu yolculukta ısı nereden nereye gitti?</p>"),
  dict(t="gorev", no=1, tur="Kavramları bağla · 8.4.5.1, 2, 3", k="Haritadaki numaralı kutulara gelecek sözcükleri kutuların içine yazınız.", ciz=AG,
       cev="1, 2, 3: Kütle, maddenin cinsi, sıcaklık değişimi (sırası değişebilir). 4: Değişmez. 5: Kütle ve maddenin cinsi."),
  dict(t="gorev", no=2, tur="Çırağın defterini düzelt · 8.4.5.1–4", k="Doğru cümleye ✓ koyunuz. Yanlış cümlenin doğrusunu yazınız.",
       tablo=dict(yuk=8, gen=["50%", "50%"], bas=["Karcı çırağının notu", "✓ ya da doğrusu"], satir=[
        ["Büyük kar kalıbı erimek için küçükten çok ısı ister.", ("?", "✓")],
        ["Keçe, karı sıcak tuttuğu için kar çabuk erir.", ("?", "Keçe, dışarıdan gelen ısıyı azaltır; kar daha geç erir.")],
        ["0 °C’deki kar erirken sıcaklığı değişmez.", ("?", "✓")],
        ["Kar erirken çevresine ısı verir.", ("?", "Kar erirken çevresinden ısı alır.")],
        ["Islak keçe rüzgârda kururken karı ısıtır.", ("?", "Su buharlaşırken ısı alır; kar serin kalır.")]])),
  dict(t="gorev", no=3, tur="Grafikle anlat · 8.4.5.3", k="Kar −5 °C’de yola çıkıyor, İstanbul’a vardığında bir bölümü erimiş oluyor. Suyu 10 °C’ye çıkana kadar ısınma grafiğini kabaca çiziniz. İstanbul’a varış anını grafikte okla gösteriniz.", kutu=37, kutu_gizle=1, zemin=eksen(0),
       cev="<div style='display:flex;gap:4mm;align-items:center'><div>Çizgi 0 °C’ye çıkar, erime boyunca yatay gider, sonra yükselir. Ok yatay bölümün başı ya da sonu dışında bir yerindedir; çünkü o anda kar ile su bir aradadır.</div>" + eksen(1).replace("<svg ", "<svg style='flex:none' ", 1) + "</div>"),
 ],[
  dict(t="gorev", no=4, tur="Şerbetçinin ölçümlerini yorumla · 8.4.5.1, 2, 4", k="Şerbetçi, 25 °C’deki 10’ar kg şerbete sırayla 0 °C’de farklı şeyler koyup son sıcaklığı ölçüyor. Karşılaştırmaların nedenini yazınız.<br><span style='font-weight:400'><b>K:</b> 2 kg demir → 24,5 °C &nbsp;·&nbsp; <b>L:</b> 2 kg su → 21 °C &nbsp;·&nbsp; <b>M:</b> 1 kg kar → 15 °C &nbsp;·&nbsp; <b>N:</b> 2 kg kar → 8 °C</span>",
       tablo=dict(yuk=11.5, gen=["62mm", ""], bas=["Karşılaştırma", "Nedeni"], satir=[
        ["Su (L), demirden (K) daha çok soğutur.", ("?", "Kütleler eşit, cinsler farklıdır. Suyu ısıtmak için demirden daha çok ısı gerekir; su şerbetten daha çok ısı alır.")],
        ["Kar (N), eşit kütleli sudan (L) daha çok soğutur.", ("?", "Kar önce erir ve erirken şerbetten ayrıca ısı alır.")],
        ["2 kg kar (N), 1 kg kardan (M) daha çok soğutur.", ("?", "Kütle arttıkça erimek için gereken ısı da artar.")]])),
  dict(t="gorev", no=5, tur="Isının yönünü göster · 8.4.5.4", k="Her olaydaki hâl değişimini yazınız. Son sütunda su ile çevresi arasına ısının yönünü gösteren bir ok çiziniz.",
       tablo=dict(yuk=8.4, gen=["", "40mm", "52mm"], bas=["Olay", "Hâl değişimi", "Isının yönü"], satir=[
        ["Tasın içindeki kar yok oluyor.", ("?", "Erime"), ("?", "Su ← Çevre")], ["Tasın dışında su damlaları beliriyor.", ("?", "Yoğuşma"), ("?", "Su → Çevre")],
        ["Islak keçe rüzgârda kuruyor.", ("?", "Buharlaşma"), ("?", "Su ← Çevre")], ["Dağdaki göletin üstü kışın buz tutuyor.", ("?", "Donma"), ("?", "Su → Çevre")]])),
  dict(t="gorev", no=6, tur="Kendini değerlendir", k="Durumunuza uygun kutuya ✓ koyunuz, kanıt olarak bir görev numarası yazınız.",
       tablo=dict(yuk=6.4, gen=["", "24mm", "20mm", "24mm", "20mm"], bas=["Yapabildiğim iş", "Yapabiliyorum", "Kısmen", "Henüz değil", "Kanıt"], satir=[
        ["Isınmanın nelere bağlı olduğunu açıklarım. (8.4.5.1)"] + q("", "", "", "1, 4"), ["Erimek için gereken ısıyı karşılaştırırım. (8.4.5.2)"] + q("", "", "", "2, 4"),
        ["Isınma grafiği çizip yorumlarım. (8.4.5.3)"] + q("", "", "", "3"), ["Hâl değişiminde ısının yönünü bulurum. (8.4.5.4)"] + q("Kişiye göre", "", "", "5")])),
  dict(t="gorev", no=7, tur="Çıkış sorusu", k="Bu konuda en çok karıştırdığınız iki kavramı ve farkını yazınız.", satir=2, cev="Örnek: Isı ile sıcaklık. Kar erirken ısı alır ama sıcaklığı değişmez."),
  dict(t="rubrik", m=[["Kavram bağı (1, 2)", "En çok 5 doğru", "6–8 doğru", "9–10 doğru"], ["Grafik (3)", "Yatay bölüm yok", "Yatay bölüm var, ok yanlış", "Üç bölüm ve ok doğru"], ["Neden yazma (4)", "Neden yok", "Bir ya da iki neden doğru", "Üç neden doğru"], ["Isının yönü (5)", "En çok 3 doğru", "4–6 doğru", "7–8 doğru"]]),
 ]],
 ogretmen=[
  ("Uygulama", ["5 dk: Öykü okunur, resimde suyun bulunduğu üç yer (dağdaki kar, damlayan su, tasın dışı) buldurulur.", "12 dk: 1 ve 2. görev.", "15 dk: 3, 4 ve 5. görev.", "8 dk: 6 ve 7. görev; kâğıtlar toplanır."]),
  ("Telafi rehberi", ["1. görevin 1–3. kutuları ya da 4. görevin ilk satırı yanlışsa F.8.4.5.1’e dönülür.", "5. kutu, 2. görevin 1. notu ya da 4. görevin son satırı yanlışsa F.8.4.5.2.", "4. kutu, 2. görevin 3. notu ya da 3. görev yanlışsa F.8.4.5.3.", "2. görevin 4 ve 5. notu ya da 5. görev yanlışsa F.8.4.5.4."]),
  ("Kabul edilen farklı yanıtlar", ["1. görev, 5: Kütle ve cins birlikte yazılmalıdır; biri eksikse yarım doğru sayılır.", "3. görev: Süre ve eğim aranmaz; yatay bölümün 0 °C’de olması yeterlidir."]),
  ("Olası yanılgılar ve sorulacak soru", ["“Kar şerbete soğukluk verir.” Sorunuz: Tasta hangi maddeden ötekine ısı geçti?", "“Tasın dışındaki su içeriden sızar.” Sorunuz: Bakır tas su geçirir mi? Damlalar neden kırmızı değil?", "“Donan su çevresinden ısı alır.” Sorunuz: Suyun donması için ısı kaybetmesi mi, kazanması mı gerekir?"]),
  ("Puanlama", "Dört ölçüt, her biri 1–3 puan. Not = toplam ÷ 12 × 100. 6 ve 7. görev puanlanmaz."),
  ("Destek", "5. görevde “Su ısı alırsa ok suya, ısı verirse çevreye bakar.” ipucunu tahtaya yazınız."),
  ("Zenginleştirme", "Karcı için eriyen karı azaltacak bir sandık tasarlayıp seçtikleri iki malzemenin nedenini yazsınlar."),
  ("Dayanak", "Program F.8.4.5.1–F.8.4.5.4. Osmanlı döneminde Uludağ gibi dağlardan İstanbul’a kar ve buz taşındığı bilinmektedir. Şerbetçinin ölçümleri kurgudur; şerbet su gibi, kap yalıtılmış sayılarak hesaplanmış ve yuvarlanmıştır."),
 ])
