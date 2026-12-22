SON = " Clean flat vector-style educational illustration, soft natural colors, crisp outlines. No text, no letters, no numbers, no watermark. Do NOT draw any empty box, frame or blank band; the picture fills the whole width."
def no(x, y, n): return f'<circle cx="{x}" cy="{y}" r="12" fill="#0b5e44"/><text x="{x}" y="{y+5}" font-size="14" font-weight="700" fill="#fff" text-anchor="middle">{n}</text>'
VUCUT = '''<svg viewBox="0 0 300 330" width="72mm"><path d="M150 8c-30 0-42 22-40 46 2 20 10 32 22 40v18c-34 6-62 14-70 38l-22 118 26 4 22-90 4 60c0 26-4 46-6 82h128c-2-36-6-56-6-82l4-60 22 90 26-4-22-118c-8-24-36-32-70-38V94c12-8 20-20 22-40 2-24-10-46-40-46z" fill="#fbeee2" stroke="#b48a64" stroke-width="2"/>
<ellipse cx="150" cy="38" rx="30" ry="20" fill="#f6d3d8" stroke="#c98a94"/><circle cx="150" cy="62" r="5" fill="#c01f1f"/>
<path d="M138 98q6 12 12 4q6 8 12-4q4 16-6 16q-6 0-6-6q0 6-6 6q-10 0-6-16z" fill="#c01f1f"/>
<path d="M112 196q-12 14 0 30q10 4 12-8q-6-8 0-16q-2-8-12-6zM188 196q12 14 0 30q-10 4-12-8q6-8 0-16q2-8 12-6z" fill="#b98a80" stroke="#7d5a52"/><path d="M110 192q8-12 16 4zM190 192q-8-12-16 4z" fill="#c01f1f"/>
<path d="M128 214q22-12 46 0q4 8-6 8q-18-4-34 4q-10-2-6-12z" fill="#e0752d" stroke="#a04a10"/>
<path d="M122 286q28-14 56 0q-28 16-56 0z" fill="none" stroke="#c01f1f" stroke-width="2" stroke-dasharray="5 4"/>
<g stroke="#444" stroke-width="1.2" fill="none"><path d="M155 62H258M164 106H258M192 188L258 162M172 218H258M178 286H258"/></g>''' + no(270,62,1)+no(270,106,2)+no(270,160,3)+no(270,218,4)+no(270,286,5) + '</svg>'
def kt(x, w, m, b=0): return f'<rect x="{x}" y="6" width="{w}" height="62" rx="7" fill="{"#fff" if b else "#e6f5ef"}" stroke="#15936b" stroke-width="1.8" {"stroke-dasharray=\"6 4\"" if b else ""}/>' + "".join(f'<text x="{x+(8 if b else w/2)}" y="{24+i*18}" font-size="12.5" {"" if b else "text-anchor=\"middle\""}>{t}</text>' for i, t in enumerate(m))
ok = lambda x: f'<path d="M{x} 37h14m-7-6l8 6-8 6" fill="none" stroke="#c01f1f" stroke-width="2.4"/>'
ZINCIR = '<svg viewBox="0 0 680 74" width="176mm">' + kt(2,112,["Rüzgâr balonu","hızla alçalttı."])+ok(117)+kt(136,124,["Uyarılan bez:"],1)+ok(263)+kt(282,124,["Kana verdiği","hormon:"],1)+ok(409)+kt(428,250,["Görselde gördüğüm iki belirti:"],1)+'</svg>'
def graf():
    s = '<svg viewBox="0 0 600 210" width="160mm"><rect x="60" y="93" width="520" height="38" fill="#dff1e8"/><g stroke="#ddd">'
    for i in range(6): s += f'<path d="M60 {170-i*25.6:.0f}H580"/>'
    for i in range(11): s += f'<path d="M{60+i*52} 30V170"/>'
    s += '</g><path d="M60 22V170H586" stroke="#333" stroke-width="2" fill="none"/>'
    y = lambda v: 170-(v-40)*1.28
    p = [(0,88),(1,78),(2,74)]
    s += '<path d="M' + "L".join(f"{60+a*52} {y(v):.0f}" for a, v in p) + '" fill="none" stroke="#c01f1f" stroke-width="3"/>' + "".join(f'<circle cx="{60+a*52}" cy="{y(v):.0f}" r="4" fill="#c01f1f"/>' for a, v in p)
    s += '<circle cx="216" cy="' + f'{y(130):.0f}' + '" r="5" fill="#fff" stroke="#c01f1f" stroke-width="2.4"/><circle cx="372" cy="' + f'{y(88):.0f}' + '" r="5" fill="#fff" stroke="#c01f1f" stroke-width="2.4"/>'
    s += '<g font-size="12"><text x="60" y="14">Kan şekeri (mg/dL)</text>' + "".join(f'<text x="54" y="{y(v)+4:.0f}" text-anchor="end">{v}</text>' for v in (40,60,80,100,120,140))
    for i, t in enumerate(["02.30","03.30","04.30","05.30","06.30","07.30","08.30"]): s += f'<text x="{60+i*78}" y="186" text-anchor="middle">{t}</text>' if 0 else ''
    for a, t in ((0,"02.30"),(2,"04.30"),(4,"06.30"),(6,"08.30"),(8,"10.30"),(10,"12.30")): s += f'<text x="{60+a*52}" y="186" text-anchor="middle">{t}</text>'
    return s + '<text x="320" y="204" text-anchor="middle">Saat</text><text x="172" y="160" font-weight="700">↑ Kahvaltı</text><rect x="372" y="3" width="22" height="13" fill="#dff1e8" stroke="#0b5e44"/><text x="400" y="14">Açlıkta normal aralık (70–100)</text></g></svg>'
q = lambda s: ("?", s)
E = dict(
 kod="FB.6.3.7", sinif=6, tur="Pekiştirme (konu bitince)", baslik="Balon Pilotunun Görünmez Habercileri", bicim="Bireysel", sure="20 dakika",
 kazanim="İç salgı bezlerinin vücut için önemini yapılandırabilme",
 amac="İç salgı bezlerini bir günün olaylarıyla ilişkilendirmek ve bezlerin birlikte çalıştığını göstermek.",
 istem={"FB.6.3.7_E3_G1": "Hot-air balloon flight at sunrise over Cappadocia with fairy chimneys and valleys far below. Close view of one wicker basket at the centre: a male balloon pilot about forty in a dark jacket grips the burner handle above his head with one hand and the basket edge with the other. A sudden gust: his scarf and hair blow strongly to the right, the basket tilts slightly. His eyes are wide open with large pupils, clear sweat drops on his forehead, mouth slightly open as he breathes fast. No passengers. Three colourful balloons in the distance on the left. Landscape 16:9." + SON},
 sayfalar=[[
  dict(t="uyaran", gorsel="FB.6.3.7_E3_G1", en=80, metin="<p>Kapadokya’da balonlar gün doğarken havalanır. Pilot Yavuz bu yüzden gece yarısından sonra kalkar. Aç uyanır, kahvaltı eder, uçar, eve döner.</p><p>Bu sırada kanında görünmez haberciler dolaşır. Her haberciyi başka bir bez gönderir.</p>"),
  dict(t="iki", b=[
   dict(t="uyaran", metin=f'<div class="cz">{VUCUT}</div>'),
   dict(t="gorev", no=1, tur="Bezleri tanı", k="Şemada numaralanan bezlerin adlarını yazınız.",
       tablo=dict(yuk=14.5, gen=["12mm", ""], bas=["No", "Bezin adı"], satir=[["1", q("Hipofiz bezi")], ["2", q("Tiroit bezi")], ["3", q("Böbrek üstü bezi")], ["4", q("Pankreas")], ["5", q("Eşeysel bezler (kadında yumurtalık, erkekte testis)")]]))]),
  dict(t="gorev", no=2, tur="Günü çözümle", k="Yavuz’un gününde hangi hormon öne çıktı? Tabloyu örnekteki gibi doldurunuz.",
       tablo=dict(yuk=11.4, gen=["64mm", "30mm", "30mm", ""], bas=["Olay", "Bez", "Hormon", "Vücuda yararı"], satir=[
        [("o", "03.30 · Akşamdan beri bir şey yemedi, kan şekeri azalıyor."), ("o", "Pankreas"), ("o", "Glukagon"), ("o", "Kan şekerini yükseltir.")],
        ["05.00 · Kahvaltıdaki simit ve baldan sonra kan şekeri yükseldi.", q("Pankreas"), q("İnsülin"), q("Kan şekerini düşürür.")],
        ["09.00 · On yaşındaki kızı kapıdaki boy çizgisini 6 cm geçmiş.", q("Hipofiz"), q("Büyüme hormonu"), q("Büyümeyi sağlar.")],
        ["14.00 · On üç yaşındaki oğlunun bıyıkları terlemeye başlamış.", q("Eşeysel bezler"), q("Eşeysel hormon"), q("Ergenlik değişimlerini başlatır.")],
        ["Gün boyu · Vücudu, uyurken bile enerji harcadı.", q("Tiroit"), q("Tiroksin"), q("Enerji üretiminin hızını düzenler.")]])),
 ],[
  dict(t="gorev", no=3, tur="Zinciri tamamla", k="06.10’da ani bir rüzgâr çıktı. Görseli inceleyip zincirin boş kutularını doldurunuz.", ciz=ZINCIR,
       cev="Böbrek üstü bezi → adrenalin → gözleri açılmış, alnı terlemiş, hızlı soluyor. Adrenalin kalp atışını ve solunumu hızlandırır, vücudu ani duruma hazırlar."),
  dict(t="gorev", no=4, tur="Grafiği tamamla", k="Grafikteki boş yuvarlaklardan geçerek Yavuz’un kan şekeri çizgisini tamamlayınız. Glukagonun ve insülinin etkili olduğu bölümleri iki ayrı renkle gösteriniz.", ciz=graf(),
       cev="Çizgi 04.30’dan sonra yükselir, 05.30’da 130’a çıkar, sonra 08.30’da 88’e iner. 05.30–08.30 arasındaki inişte insülin, 02.30–04.30 arasındaki açlıkta şekerin daha çok düşmemesinde glukagon etkilidir."),
  dict(t="gorev", no=5, tur="Hatayı düzelt", k="Balon şirketinin sağlık broşüründe iki yanlış cümle var. Cümleleri düzeltip nedenini yazınız.",
       tablo=dict(yuk=24, gen=["66mm", ""], bas=["Broşürdeki cümle", "Doğrusu ve nedeni"], satir=[
        ["“Hormonlar bezlerden organlara ince borularla gider.”", q("Hormonlar kana verilir ve kanla taşınır; bu nedenle uzaktaki organlara da ulaşır.")],
        ["“İnsülin yeter, glukagona gerek yoktur.”", q("İkisi de gerekir. İnsülin düşürür, glukagon yükseltir; kan şekeri birlikte dengede tutulur.")]])),
  dict(t="gorev", no=6, tur="Bütünü açıkla", k="Yavuz’un balon ekibinde pilot, yer ekibi ve hava gözlemcisi birlikte çalışır. İç salgı bezlerini bu ekibe benzeterek “uyum” sözcüğünün geçtiği iki cümle yazınız.", satir=4,
       cev="Örnek: Ekipte herkesin işi ayrıdır ama uçuş uyumla olur. Bezler de ayrı hormonlar salgılar; hipofiz öteki bezleri uyarır, hepsi uyum içinde çalışınca vücut dengede kalır. Biri az ya da çok çalışırsa bütün vücut etkilenir."),
 ]],
 ogretmen=[
  ("Süreç bileşenleri", "a) bezleri inceleyip mantıksal ilişki kurma (1–4), b) bezlerin önemini uyumlu bir bütün olarak açıklama (5, 6)."),
  ("Uygulama", ["Konu bitince bireysel yapılır: 7 dk ilk sayfa, 10 dk ikinci sayfa, 3 dk ikili karşılaştırma.", "4. görev için iki renkli kalem gerekir."]),
  ("Kabul edilen farklı yanıtlar", ["1. görev: 5 için “eşeysel bezler” yeterlidir.", "3. görev: Görselde görülen her uygun belirti kabul edilir. Kalp atışının hızlanması doğrudur ama görselde görülmez; öğrenciye bunu sorunuz.", "4. görev: İki yuvarlaktan geçen her düzgün çizgi kabul edilir."]),
  ("Olası yanılgılar ve sorulacak soru", ["“İnsülin kan şekerini yükseltir.” Sorunuz: Çizgi hangi saatten sonra iniyor, o sırada hangi hormon çoğaldı?", "“Adrenalin yalnız korkunca salgılanır.” Sorunuz: Sevinince ya da yarışırken kalbiniz neden hızlanır?", "“Hormonlar yalnız ergenlikte salgılanır.” Sorunuz: Yavuz’un kızı ergenlikten önce nasıl uzadı?"]),
  ("Puanlama", "1. görev 5, 2. görev 4 (satır başına 1), 3. görev 3, 4. görev 3, 5. görev 2, 6. görev 3 puan; toplam 20 puan."),
  ("Destek", "2. görev için hormon adlarını tahtaya yazınız: insülin, tiroksin, büyüme hormonu, eşeysel hormon, adrenalin."),
  ("Zenginleştirme", "Kendi seçtikleri bir mesleğin gününden üç olay yazıp olayda öne çıkan bezi eşleştirsinler. Kendi sağlık bilgilerini yazmaları gerekmez."),
  ("Kapsam", "Bezlerin yapısına girilmez. Hipofizin öteki bezleri uyardığı bilgisi yalnız cümle düzeyinde kullanılır."),
  ("Dayanak", "Program FB.6.3.7. Yavuz’un günü ve kan şekeri değerleri kurgudur. Grafikteki aralık açlık değeridir; yemekten sonra yükselmesi olağandır."),
 ])
