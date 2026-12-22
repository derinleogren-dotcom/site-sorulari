SON = " Horizontal 16:9. Clean flat vector-style educational illustration, soft natural colors, crisp outlines. No text, no letters, no numbers, no watermark. Do NOT draw any empty box, frame or blank band; the picture fills the whole width."
R, M = "#c01f1f", "#1f5fa8"
def gemi(x, y): return f'<path d="M{x-13} {y-4}H{x+13}L{x+9} {y+4}H{x-9}z" fill="#b98a4a" stroke="#6e4f24" stroke-width=".5"/><path d="M{x} {y-4}v-5" stroke="#6e4f24" stroke-width=".8"/>'
def ok(x, y, b, c):  # b: kare sayısı (+ sağ, - sol); 1 kare = 5 mm
    u = b*5; s = 1 if b > 0 else -1
    return f'<path d="M{x} {y}h{u-2.2*s:.1f}" stroke="{c}" stroke-width="1.3"/><path d="M{x+u-2.6*s:.1f} {y-1.7}L{x+u} {y}L{x+u-2.6*s:.1f} {y+1.7}z" fill="{c}"/>'
def sema():
    o = '<svg viewBox="0 0 176 76" width="176mm"><g stroke="#c9d6d1" stroke-width=".25">' + "".join(f'<path d="M{x} 0V76"/>' for x in range(20, 176, 5)) + "</g>"
    d = [("1", [3, 2]), ("2", [4, 1]), ("3", [5, -2]), ("4", [1, -4]), ("5", [3, -3])]
    for i, (n, k) in enumerate(d):
        y = 8 + i*15; xm = 87.5 if i != 1 else 87.5
        o += f'<text x="2" y="{y+1.4}" font-size="3.8" font-weight="700">{n}. deneme</text><path d="M20 {y+4.2}H176" stroke="#9b8a63" stroke-width=".5"/>' + gemi(97, y)
        if k[1] > 0: o += ok(110, y-2.6, k[0], R) + ok(110, y+1.8, k[1], M)
        else: o += ok(110, y, k[0], R) + ok(85, y, k[1], M)
    return o + "</svg>"
def serit():
    o = '<svg viewBox="0 0 176 15" width="176mm">'; x = 1
    for b in (1, 2, 3, 4, 6):
        w = b*10
        o += f'<path d="M{x} 2.5h{w-4}v-2l4 5.5-4 5.5v-2H{x}z" fill="#fdeeee" stroke="#444" stroke-width=".35" stroke-dasharray="1.2 .8"/><text x="{x+(w-3)/2}" y="7.2" font-size="{3 if b>1 else 2.6}" text-anchor="middle">{b*100}{" N" if b>1 else ""}</text>'; x += w+3
    return o + "</svg>"
CIZGI = '<svg viewBox="0 0 176 22" width="176mm"><path d="M18 9H158" stroke="#333" stroke-width=".6"/>' + "".join(f'<path d="M{88+i*10} {6.5 if i else 3}V{11.5}" stroke="{"#c01f1f" if i==0 else "#333"}" stroke-width=".5"/><text x="{88+i*10}" y="16" font-size="3.2" text-anchor="middle">{abs(i)*100 if i else 0}</text>' for i in range(-7, 8)) + '<text x="1" y="10" font-size="3.6">Sol</text><text x="164" y="10" font-size="3.6">Sağ</text><text x="88" y="21" font-size="3.2" text-anchor="middle">Kuvvet (N) · 1 cm = 100 N</text></svg>'
BOS = '<svg viewBox="0 0 176 30" width="176mm"><g stroke="#c9d6d1" stroke-width=".25">' + "".join(f'<path d="M{x} 0V24"/>' for x in range(3, 176, 5)) + "".join(f'<path d="M0 {y}H176"/>' for y in range(4, 25, 5)) + '</g><path d="M0 22H176" stroke="#9b8a63" stroke-width=".7"/>' + '<g transform="translate(88 14) scale(1.5)">' + gemi(0, 0) + '</g><text x="88" y="28" font-size="3.4" text-anchor="middle">1 kare = 100 N</text></svg>'
E = dict(
 kod="FB.6.2.1", sinif=6, tur="Yapılandırma (konu sırasında)", baslik="Karadan Yürüyen Gemiler", bicim="Grup çalışması (3–4 kişi)", sure="35 dakika",
 kazanim="Bir cisme etki eden aynı doğrultudaki kuvvetler arasındaki ilişkileri açıklayarak bileşke kuvveti yapılandırabilme",
 amac="Bir cismi birlikte çeken kuvvetlerin yerine geçen tek kuvveti bulmak ve bunun kuralını kendimiz yazmak.",
 sayfalar=[[
  dict(t="uyaran", gorsel="FB.6.2.1_E2_G1", en=74, metin="<p>1453’te Osmanlı gemileri karadan, yağlanmış kızaklar üzerinde Haliç’e indirildi. Bir müze bu olayı küçük bir tekneyle canlandırıyor.</p><p>Denemelerde iki takım tekneyi halatla çekti. Sonra aynı işi <b>tek</b> bir halat yaptı ve gereken kuvvet ölçüldü.</p>"),
  dict(t="gorev", no=1, tur="Okları oku", k="Şemada 1 kare 100 N’dur. Kırmızı ve mavi okların büyüklüğünü ve yönünü yazınız.", ciz=sema(),
       tablo=dict(yuk=7.6, gen=["24mm", "44mm", "44mm", ""], bas=["Deneme", "Kırmızı kuvvet", "Mavi kuvvet", "Aynı işi yapan tek halat"], satir=[
        ["1", ("o", "300 N, sağa"), ("o", "200 N, sağa"), "500 N, sağa"],
        ["2", ("?", "400 N, sağa"), ("?", "100 N, sağa"), "500 N, sağa"],
        ["3", ("?", "500 N, sağa"), ("?", "200 N, sola"), "300 N, sağa"],
        ["4", ("?", "100 N, sağa"), ("?", "400 N, sola"), "300 N, sola"],
        ["5", ("?", "300 N, sağa"), ("?", "300 N, sola"), "Kuvvet gerekmedi (0 N)"]])),
  dict(t="gorev", no=2, tur="Grupla ve ilişkiyi bul", k="Denemeleri iki gruba ayırınız. Her grupta tek halatın kuvveti nasıl bulunmuş, yazınız.",
       tablo=dict(yuk=12, gen=["40mm", "28mm", "58mm", ""], bas=["Grup", "Denemeler", "Büyüklüğü nasıl bulunur?", "Yönü nasıl bulunur?"], satir=[
        ["İki kuvvet aynı yönde", ("?", "1, 2"), ("?", "İki kuvvet toplanır."), ("?", "Kuvvetlerle aynı yöndedir.")],
        ["İki kuvvet zıt yönde", ("?", "3, 4, 5"), ("?", "Büyükten küçük çıkarılır."), ("?", "Büyük kuvvetin yönündedir. Eşitlerse sonuç sıfırdır.")]])),
 ],[
  dict(t="gorev", no=3, tur="Kuralını yaz", k="Tek halatın uyguladığı kuvvete <u>bileşke kuvvet</u> denir. Bileşke kuvvetin nasıl bulunduğunu kendi cümlelerinizle yazınız.", satir=4,
       cev="Bileşke kuvvet, birden çok kuvvetin yaptığı işi tek başına yapan kuvvettir. Aynı yönlü kuvvetler toplanır. Zıt yönlü kuvvetlerde büyükten küçük çıkarılır; yönü büyük kuvvetin yönüdür."),
  dict(t="gorev", no=4, tur="Kuralını sına", k="Sonucu önce kuralınızla bulup yazınız. Sonra alttaki şeritleri kesip 0’dan başlayarak uç uca diziniz; son ucun yeri sonucu gösterir.", ciz=CIZGI,
       tablo=dict(yuk=10, gen=["78mm", "", ""], bas=["Yeni deneme", "Kuralımla bulduğum", "Şeritlerle bulduğum"], satir=[
        ["<b>6.</b> 200 N sağa, 600 N sola", ("?", "400 N, sola"), ("?", "400 N, sola")],
        ["<b>7.</b> 200 N sağa, 100 N sağa, 400 N sola", ("?", "100 N, sola"), ("?", "100 N, sola")]])),
  dict(t="gorev", no=5, tur="Çekiş planını çiz", k="Üç takım 100 N, 200 N ve 300 N kuvvet uyguluyor; üçü de çekecek. Bileşke kuvvet 400 N ve sağa olsun diye üç oku çiziniz.", ciz=BOS,
       cev="300 N ve 200 N sağa (3 ve 2 kare), 100 N sola (1 kare): 300 + 200 − 100 = 400 N, sağa."),
  dict(t="gorev", no=6, tur="Hatayı düzelt", k="Görevli Tuna, 5. deneme için “İki takım toplam 600 N kuvvetle çekti. Tekne çok hızlı gitmiştir.” diyor. Tuna’nın hatasını açıklayınız.", satir=3,
       cev="Kuvvetler zıt yönlüdür, toplanmaz. 300 N ile 300 N eşit olduğu için bileşke kuvvet sıfırdır. Duran tekne yerinden oynamaz."),
  dict(t="uyaran", metin=f'<p style="font-size:9pt;color:#444;margin:0"><b>Kuvvet şeritleri:</b> Kesikli çizgilerden kesiniz. Sola çeken kuvvet için şeridi ters çeviriniz.</p><div class="cz">{serit()}</div>'),
 ]],
 istem={"FB.6.2.1_E2_G1": "Side view of an outdoor museum re-enactment on a grassy hill with the sea and an old city wall far behind. In the centre one small wooden sailing boat with a single mast and rolled sail sits on two long greased wooden rails laid flat on the ground. A thick rope runs from the right end of the boat to a team of four people in Ottoman-style clothes on the right, who lean back and pull the rope to the right. A second rope runs from the left end of the boat to a team of two people on the left, who lean back and pull to the left. Both ropes are straight and horizontal. The boat is level and stands still." + SON},
 ogretmen=[
  ("Süreç bileşenleri", "a) Kuvvetler arasındaki mantıksal ilişkiyi ortaya koyma (1 ve 2. görev). b) İlişkiyi bileşke kuvvet olarak açıklama (3–6. görev)."),
  ("Uygulama", ["8 dk: metin ve 1. görev bireysel.", "10 dk: 2 ve 3. görev; herkes kendi cümlesini yazar, grup ortak cümlede uzlaşır.", "10 dk: şeritler kesilir, 4. görev.", "7 dk: 5 ve 6. görev bireysel."]),
  ("Dikkat", ["Kuralı öğrenci yazmadan “topla, çıkar” demeyiniz.", "Kâğıt tek yüzlü basılmalıdır; şeritler 2. sayfanın altındadır. Baskı %100 ölçekle alınırsa 1 cm 100 N’u gösterir."]),
  ("Şeritler nasıl dizilir?", "6. deneme: 200 şeridi 0’dan sağa konur, ucu 200’dedir. 600 şeridi oradan sola uzatılır, ucu solda 400’e gelir."),
  ("Kabul edilen farklı yanıtlar", ["2. görev: “Zıt yönde farkları alınır.”", "5. görev: Okların teknenin ön ya da arka ucundan başlaması fark etmez; yön ve kare sayısı doğru olmalıdır.", "3. görev: “Kuvvetlerin ortak etkisi” anlatımı yeterlidir."]),
  ("Olası yanılgılar ve sorulacak soru", ["“Bileşke her zaman en büyük kuvvetten büyüktür.” Sorunuz: 3. denemede 500 N’dan büyük mü?", "“Tekne hep sağa gider, önü o yanda.” Sorunuz: 4. denemede hangi yandaki kuvvet büyük?", "“Üç kuvvet varsa kural değişir.” Sorunuz: Aynı yönlü ikisini önce birleştirirsek kaç kuvvet kalır?"]),
  ("İsteğe bağlı puanlama", "İlişkiyi bulma, kuralı yazma ve sınama için 1–3 puan; toplam 9 puan."),
  ("Destek", "2. görevden önce 1 ve 3. denemeyi şeritlerle birlikte diziniz."),
  ("Zenginleştirme", "100, 200 ve 300 N’luk takımların hepsi çekerken bileşke kaç farklı büyüklükte olabilir? (0, 200, 400 ve 600 N.)"),
  ("Dayanak", "Program FB.6.2.1. Gemilerin 1453’te karadan yürütülmesi gerçektir. Müze denemesi ve kuvvet ölçümleri kurgudur; ölçülenler, zeminin etkisi önemsenmeden verilmiştir."),
 ])
