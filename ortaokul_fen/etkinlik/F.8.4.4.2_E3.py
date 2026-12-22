L = [("Limon", 40), ("Kalıp sabun", 45), ("Yoğurt", 90), ("Lavabo açıcı", 75), ("Sofra tuzu", 20), ("Elma", 50), ("Karbonat", 15), ("Sirke", 65), ("Diş macunu", 95), ("Toz şeker", 45), ("Gazoz", 25), ("Çamaşır sodası", 60)]
FIS = '<svg viewBox="0 0 330 372" style="width:86mm;display:block;margin:1mm auto"><path d="M10 6' + "".join(f"l7.75 {6 if i % 2 == 0 else -6}" for i in range(40)) + "V362" + "".join(f"l-7.75 {6 if i % 2 == 0 else -6}" for i in range(40)) + 'Z" fill="#fffdf5" stroke="#999"/><g font-size="15"><text x="165" y="37" text-anchor="middle" font-weight="700" font-size="16">KÖŞE BAKKAL</text>' \
 + "".join(f'<circle cx="32" cy="{58+i*23}" r="7" fill="#fff" stroke="#555"/><text x="50" y="{63+i*23}">{a}</text><text x="298" y="{63+i*23}" text-anchor="end">{f} TL</text>' for i, (a, f) in enumerate(L)) + '<path d="M22 328H304" stroke="#555" stroke-dasharray="4 3"/><text x="50" y="349" font-weight="700">TOPLAM</text><text x="298" y="349" text-anchor="end" font-weight="700">625 TL</text></g></svg>'
E = dict(
 kod="F.8.4.4.2", sinif=8, tur="Pekiştirme (konu bitince)", baslik="Bakkal Fişinde Kim Asit?", bicim="Bireysel", sure="15 dakika",
 kazanim="Asit ve bazlara günlük yaşamdan örnekler verir.",
 amac="Bir alışveriş fişindeki asit ve bazları bulmak, bu maddelerle ilgili yanlış düşünceleri düzeltmek.",
 sayfalar=[[
  dict(t="uyaran", gorsel="F.8.4.4.2_E3_G1", en=88, metin=f"<p>Mahalle bakkalı Cemal Amca, tezgâhtaki poşetin fişini çırağı Umut’a uzatıyor: “Bu fişte asit de var baz da. Bul bakalım!”</p>{FIS}"),
  dict(t="gorev", no=1, tur="Sınıflandır ve hesapla", k="Fişteki yuvarlakları boyayınız: asit kırmızı, baz mavi, ikisi de değilse boş. Sonra ürünleri tabloya yazıp fiyatlarını toplayınız.<br><span style='font-weight:400'><b>Kendini denetle:</b> Asitlerin toplamı 270 TL olmalı. Üç toplam birlikte fişin toplamını vermeli.</span>",
       tablo=dict(yuk=32, gen=["40mm","","30mm"], bas=["Grup", "Fişteki ürünler", "Toplam (TL)"], satir=[
        ["<b>Asit içeren</b>", ("?", "Limon, yoğurt, elma, sirke, gazoz"), ("?", "270")],
        ["<b>Baz özelliği gösteren</b>", ("?", "Kalıp sabun, lavabo açıcı, karbonat, diş macunu, çamaşır sodası"), ("?", "290")],
        ["<b>İkisi de değil</b>", ("?", "Sofra tuzu, toz şeker"), ("?", "65")]])),
 ],[
  dict(t="gorev", no=2, tur="Bilmeceyi çöz, eşleştir", k="Asitlerin adları Latince sözcüklerden gelir. İpucunu çözüp asidi fişteki ürünle eşleştiriniz. Bir asit fişte yoktur; onun canlısını yazınız.",
       tablo=dict(yuk=16, gen=["36mm","","46mm"], bas=["Asidin adı", "Adının ipucu", "Ürün ya da canlı"], satir=[
        ["<b>Laktik asit</b>", "<i>Lac:</i> İneğin, koyunun verdiği beyaz içecek", ("?", "Yoğurt")],
        ["<b>Sitrik asit</b>", "<i>Citrus:</i> Portakalın ve mandalinanın da içinde bulunduğu meyve ailesi", ("?", "Limon")],
        ["<b>Formik asit</b>", "<i>Formica:</i> Yuvasına yiyecek taşıyan, ısırınca yakan küçük böcek", ("?", "Fişte yok: karınca")],
        ["<b>Asetik asit</b>", "<i>Acetum:</i> Üzüm suyunun ekşimesiyle elde edilen, salataya konan sıvı", ("?", "Sirke")],
        ["<b>Malik asit</b>", "<i>Malum:</i> Ağaçta yetişen, kesilince içi kararan sert meyve", ("?", "Elma")],
        ["<b>Karbonik asit</b>", "<i>Carbo:</i> Kömür. Şişe açılınca fışkıran gazın adında da bu sözcük var.", ("?", "Gazoz")]])),
  dict(t="gorev", no=3, tur="Yanlışı düzelt", k="Umut, fişin arkasına üç cümle yazmış; üçü de yanlış. Her cümleyi çürüten bir ürünü fişten bulunuz, sonra cümlenin doğrusunu yazınız.",
       tablo=dict(yuk=38, gen=["50mm","42mm",""], bas=["Umut’un cümlesi", "Çürüten ürün", "Doğrusu"], satir=[
        ["“Asitler tehlikelidir, yenmez ve içilmez.”", ("?", "Limon, yoğurt, elma, sirke ya da gazoz"), ("?", "Bazı asitler tehlikelidir; ama yediğimiz ve içtiğimiz birçok besinde de zayıf asitler bulunur.")],
        ["“Bazlar yalnız temizlikte kullanılır.”", ("?", "Karbonat"), ("?", "Bazların birçoğu temizlikte kullanılır; ama karbonat hamur işlerinde kabartmaya yarar, bazı mide ilaçlarında da baz bulunur.")],
        ["“Mutfaktaki her madde ya asittir ya bazdır.”", ("?", "Sofra tuzu ya da toz şeker"), ("?", "Asit de baz da olmayan maddeler vardır; suda çözünen şeker ve sofra tuzu turnusolün rengini değiştirmez.")]])),
 ]],
 ogretmen=[
  ("Uygulama", "Asit ve baz örnekleri işlendikten hemen sonra bireysel yapılır. 5 dk 1. görev, 4 dk 2. görev, 6 dk 3. görev. Toplam tutmayan öğrenci yanıtı görmeden kendi hatasını arar."),
  ("Hazırlık", "Kırmızı ve mavi kalem yeterlidir. Renkli kalem yoksa yuvarlağa A ve B yazılır."),
  ("Kabul edilen farklı yanıtlar", ["1. görevde “diş macunu” ve “gazoz” için ürüne göre küçük farklar olabilir; bu fişte diş macunu baz, gazoz asit sayılmıştır.", "3. görevde ikinci cümle için “diş macunu” da kabul edilir, öğrenci diş temizliğini temizlikten ayrı tuttuğunu yazmışsa.", "Limon, portakal gibi turunçgillerdendir; 2. görevde yalnız fişteki ürün yazılır."]),
  ("Olası yanılgılar ve sorulacak soru", ["“Yoğurt süt ürünüdür, asit olamaz.” Sorunuz: Bekleyen yoğurdun tadı neye benziyor, bu tat hangi grubun özelliği?", "“Karbonatın adı karbonik aside benziyor, demek ki asit.” Sorunuz: Karbonatlı su kırmızı turnusolde ne yapar?", "“Tuz ve şeker de bazdır.” Sorunuz: Şekerli suya batırılan turnusolde bir değişme görür müyüz?"]),
  ("Güvenlik", "Lavabo açıcı ve çamaşır sodası gösteri için bile öğrenciye verilmez; etiketteki uyarı işaretlerinden söz edilebilir."),
  ("Puanlama", "Doğru sınıflanan her ürün 1 (12), doğru eşleştirme 1 (6), her düzeltme 2 puan (6). Toplam 24."),
  ("Destek", "1. görevde önce ekşi tadıyla bilinen besinleri, sonra temizlik ürünlerini işaretletiniz."),
  ("Zenginleştirme", "Evdeki üç ürünün etiketinden asit ya da baz adını bulup kendi bilmece kartlarını yazsınlar. Ürünler açılmaz, yalnız etiket okunur."),
  ("Dayanak", "Program F.8.4.4.2. Bakkal, fiş ve fiyatlar kurgudur. Asit adlarının Latince kökleri gerçektir: lac süt, acetum sirke, malum elma, formica karınca, carbo kömür."),
 ])
E["istem"] = {"F.8.4.4.2_E3_G1": "A cozy small neighborhood grocery counter seen from the front. An elderly shopkeeper with a grey mustache and green apron stands behind the wooden counter and hands a long blank white paper strip to a teenage boy apprentice on the right. On the counter one open cloth shopping bag with these items clearly visible and separate: two yellow lemons, two red apples, a white tub of yogurt, a glass bottle of light brown vinegar, a green glass bottle of soda, one plain beige bar of soap, one toothpaste tube without any label. Shelves with plain unlabeled jars in the background. Horizontal 16:9. Clean flat vector-style educational illustration, soft natural colors, crisp outlines. No text, no letters, no numbers, no watermark. Do NOT draw any empty box, frame or blank band; the picture fills the whole width."}
