R = {"Ç": "#2f8f5b", "K": "#e8761c", "E": "#7a4bb0", "I": "#c9302c"}
def klip(ox, oy, ad, kareler, h=11, bos=False):
    """kareler: [(açıklama, {tür: kutu sayısı ya da None})]"""
    b, dip, s = 9.5, oy + 24 + h * 9.5, f'<text x="{ox}" y="{oy+12}" font-size="13" font-weight="700" fill="#0b5e44">{ad}</text>'
    for i, (ac, d) in enumerate(kareler):
        x0 = ox + 4 + i * 112; n = len(d); w = 22; bas = x0 + (104 - n * 27 + 5) / 2
        s += f'<rect x="{x0}" y="{oy+18}" width="104" height="{dip-oy-1:.0f}" rx="4" fill="#f7faf9" stroke="#cfdcd7"/>'
        for j, (t, m) in enumerate(d.items()):
            x = bas + j * 27
            for q in range(m if m is not None else h): s += f'<rect x="{x:.1f}" y="{dip-(q+1)*b:.1f}" width="{w}" height="{b}" fill="{R[t] if m is not None else "#fff"}" stroke="{"#fff" if m is not None else "#aaa"}" stroke-width=".9"/>'
            s += f'<path d="M{x-2:.1f} {dip}h26" stroke="#333" stroke-width="1.4"/><text x="{x+11:.1f}" y="{dip+13}" font-size="12" font-weight="700" fill="{R[t]}" text-anchor="middle">{t}</text>'
        s += f'<text x="{x0+52}" y="{dip+32}" font-size="12" text-anchor="middle">{ac}</text>'
    return s
A = [("dalda", {"Ç":10,"K":0}), ("düşerken", {"Ç":6,"K":4}), ("yere değmeden", {"Ç":1,"K":9})]
B = [("sudan çıkarken", {"Ç":0,"K":8}), ("yükselirken", {"Ç":4,"K":4}), ("en yüksekte", {"Ç":7,"K":1})]
C = [("bacaklar gergin", {"E":6,"K":0,"Ç":0}), ("yerden ayrılırken", {"E":0,"K":6,"Ç":0}), ("en yüksekte", {"E":0,"K":1,"Ç":5})]
D = [("oluğun başında", {"Ç":11,"K":0,"I":0}), ("ortada", {"Ç":6,"K":3,"I":2}), ("dibe varırken", {"Ç":0,"K":6,"I":5})]
VERI = '<svg viewBox="0 0 700 372" width="184mm">' + klip(4,0,"1. Çam kozalağının düşüşü",A) + klip(356,0,"2. Yunusun sıçrayışı",B) + klip(4,188,"3. Çekirgenin zıplayışı",C) + klip(356,188,"4. Tomruğun oluktan kayışı",D) + "</svg>"
P = [("tepede", {"Ç":9,"K":0,"I":0}), ("ortada", {"Ç":5,"K":None,"I":1}), ("dibe varırken", {"Ç":0,"K":5,"I":None})]
Q = [("dal gergin", {"E":7,"K":0,"Ç":0}), ("daldan ayrılırken", {"E":0,"K":None,"Ç":0}), ("en yüksekte", {"E":0,"K":2,"Ç":None})]
YENI = '<svg viewBox="0 0 700 168" width="184mm">' + klip(4,0,"5. Penguenin karda kayışı",P,9) + klip(356,0,"6. Eğilen dalın kar topunu fırlatışı",Q,9) + "</svg>"
def zipla(ox, ad, h):
    s, x = f'<text x="{ox}" y="14" font-size="13" font-weight="700" fill="#0b5e44">{ad}</text><path d="M{ox} 112H{ox+320}" stroke="#7a5a30" stroke-width="3"/>', ox + 14
    for i, q in enumerate(h):
        w = 90; s += f'<path d="M{x} 110Q{x+w/2} {110-2*q*.7:.0f} {x+w} 110" fill="none" stroke="#1f4e8c" stroke-width="2.4" stroke-dasharray="6 4"/><circle cx="{x+w/2}" cy="{110-q*.7:.0f}" r="7" fill="#e8761c" stroke="#8a3f05"/><text x="{x+w/2}" y="{110-q*.7-12:.0f}" font-size="12" text-anchor="middle">{q} cm</text>'; x += w + 10
    return s + f'<path d="M{ox+60} 128H{ox+240}m-9-4l9 4-9 4" fill="none" stroke="#444" stroke-width="1.8"/><text x="{ox+150}" y="144" font-size="12" text-anchor="middle">Videonun oynama sırası</text>'
VID = '<svg viewBox="0 0 700 150" width="176mm">' + zipla(10, "M videosu", (90, 60, 40)) + zipla(366, "N videosu", (40, 60, 90)) + "</svg>"
E = dict(
 kod="FB.7.2.3", sinif=7, tur="Yapılandırma (konu sırasında)", baslik="Hangi Video Tersten Oynuyor?", bicim="İkili çalışma", sure="35 dakika",
 kazanim="Enerji dönüşümünden hareketle enerjinin korunduğuna yönelik tümevarımsal akıl yürütebilme",
 amac="Doğadan dört hareketi kare kare inceleyerek enerjiyle ilgili bir kural bulmak ve bu kuralı yeni videolarda kullanmak.",
 sayfalar=[[
  dict(t="uyaran", gorsel="FB.7.2.3_E2_G1", en=88, metin="<p>Belgesel kurgucusu Mehtap, yavaş çekim kamerasıyla kaydedilen dört hareketi izliyor. Bilgisayar her videodan üç kare seçiyor ve o karedeki enerjiyi kutularla gösteriyor. Dolu her kutu aynı miktar enerjidir.</p><p><b style='color:#2f8f5b'>Ç</b>: çekim potansiyel enerjisi, <b style='color:#7a4bb0'>E</b>: esneklik potansiyel enerjisi, <b style='color:#e8761c'>K</b>: kinetik enerji, <b style='color:#c9302c'>I</b>: ısı.</p>"),
  dict(t="gorev", no=1, tur="Kutuları say", k="Her karedeki dolu kutuların toplamını bulup tabloya yazınız.", ciz=VERI,
       tablo=dict(yuk=7.6, gen=["62mm", "", "", ""], bas=["Karedeki toplam kutu", "1. kare", "2. kare", "3. kare"], satir=[
        [("o", "1. Çam kozalağı"), ("o", "10 + 0 = 10"), ("o", "6 + 4 = 10"), ("o", "1 + 9 = 10")],
        ["2. Yunus", ("?", "0 + 8 = 8"), ("?", "4 + 4 = 8"), ("?", "7 + 1 = 8")],
        ["3. Çekirge", ("?", "6"), ("?", "6"), ("?", "1 + 5 = 6")],
        ["4. Tomruk", ("?", "11"), ("?", "6 + 3 + 2 = 11"), ("?", "6 + 5 = 11")]])),
  dict(t="gorev", no=2, tur="Örüntüyü bul", k="Her videoda birinci kareden üçüncü kareye geçerken azalan ve artan enerjileri yazınız.",
       tablo=dict(yuk=8.6, bas=["", "1. Kozalak", "2. Yunus", "3. Çekirge", "4. Tomruk"], satir=[
        ["Azalan", ("o", "Çekim potansiyel"), ("?", "Kinetik"), ("?", "Esneklik potansiyel"), ("?", "Çekim potansiyel")],
        ["Artan", ("o", "Kinetik"), ("?", "Çekim potansiyel"), ("?", "Çekim potansiyel (ve biraz kinetik)"), ("?", "Kinetik ve ısı")]])),
 ],[
  dict(t="gorev", no=3, tur="Kuralını yaz", k="Dört videonun hepsine uyan bir kural yazınız. Kuralınız hem enerji türlerini hem de toplamı anlatmalıdır.", satir=3,
       cev="Enerji bir türden başka bir türe dönüşür: biri azalırken öteki artar. Sürtünme varsa bir kısmı ısıya dönüşür. Isı da sayıldığında toplam enerji değişmez; enerji yok olmaz, yoktan var olmaz."),
  dict(t="gorev", no=4, tur="Kuralını sına", k="İki yeni videoda bazı sütunlar boş kalmış. Boş sütunları kuralınıza göre boyayınız.", ciz=YENI,
       cev="Penguen (toplam 9): ortada K = 3 kutu, dibe varırken I = 4 kutu. Kar topu (toplam 7): daldan ayrılırken K = 7 kutu, en yüksekte Ç = 5 kutu."),
  dict(t="gorev", no=5, tur="Ters oynayan videoyu bul", k="Lastik top iki videoda da yalnız bir kez bırakılıyor, sonra kimse dokunmuyor. Hangi video tersten oynatılıyor? Enerjiyle açıklayınız.", ciz=VID, satir=3,
       cev="N videosu tersten oynuyor. Top her çarpmada enerjisinin bir kısmını ısıya ve sese dönüştürür, bu yüzden her seferinde daha az yükselir. N’de ise top dışarıdan enerji almadan daha yükseğe çıkıyor; bu, yoktan enerji oluşması demektir."),
  dict(t="gorev", no=6, tur="Hatayı düzelt", k="Mehtap’ın yardımcısı Alper, “Tomruk dibe vardığında enerjisinin 5 kutusu yok olmuş.” diye not almış. Notu düzeltip doğru biçimde yeniden yazınız.", satir=2,
       cev="Örnek: Tomruk ile oluk arasındaki sürtünme nedeniyle 5 kutu enerji ısıya dönüştü. Kinetik enerji (6 kutu) ile ısı (5 kutu) toplanınca baştaki 11 kutu yine bulunur."),
  dict(t="gorev", no=7, tur="Kendi videonu tasarla", k="Çevrenizden bir hareket seçip üç karesinin enerji sütunlarını çiziniz. Her karede toplam 6 kutu olmalıdır.", ciz='<svg viewBox="0 0 700 100" width="180mm">' + "".join(f'<rect x="{6+i*232}" y="2" width="222" height="96" rx="5" fill="#fff" stroke="#b9d9cd" stroke-width="1.6"/><text x="{16+i*232}" y="18" font-size="12" font-weight="700" fill="#0b5e44">{i+1}. kare</text><path d="M{26+i*232} 80h182" stroke="#333" stroke-width="1.4"/>' for i in range(3)) + "</svg>",
       cev="Örnek (kaydıraktan kayan çocuk): 1. kare Ç 6 · 2. kare Ç 3, K 2, I 1 · 3. kare Ç 0, K 4, I 2. Her karede toplam 6 kutudur."),
 ]],
 istem={"FB.7.2.3_E2_G1": "Four equal panels side by side in one row, like four nature-documentary video stills, separated only by thin white lines. Panel 1: a pine tree on a sunny slope, one brown pine cone falling straight down in mid-air between a branch and the ground. Panel 2: a grey dolphin leaping in a high arc above a blue sea, at the very top of its jump, water drops below. Panel 3: a close-up of a green grasshopper on a leaf with its long back legs strongly bent and ready to jump. Panel 4: a steep green forest hillside with a long smooth half-pipe timber chute running from the upper left to the lower right, one bark-covered log sliding down in the middle of the chute, two forest workers with helmets standing safely far away at the top. Horizontal 16:9. Clean flat vector-style educational illustration, soft natural colors, crisp outlines. No text, no letters, no numbers, no watermark. Do NOT draw any empty box, frame or blank band; the picture fills the whole width."},
 ogretmen=[
  ("Süreç bileşenleri", "Dönüşümlerde örüntü bulma (1 ve 2. görev), enerjinin korunumuna yönelik genelleme yapma ve sınama (3–7. görev)."),
  ("Uygulama", ["10 dk: Metin, 1 ve 2. görev ikili yapılır.", "7 dk: 3. görevde önce herkes kendi cümlesini yazar, sonra ikili uzlaşır. Birkaç kuralı tahtaya alıp dört videoyla deneyiniz.", "13 dk: 4–6. görev.", "5 dk: 7. görev bireysel yapılır."]),
  ("Dikkat", "Kural öğrenciye baştan verilmez. Kutular bağıntı kullanmadan karşılaştırma yapmak içindir; program bu konuda matematiksel bağıntı istemez. İlk üç videoda hava direnci çok küçük olduğu için gösterilmemiştir."),
  ("Kabul edilen farklı yanıtlar", ["3. görevde “Toplam kutu hiç değişmiyor, yalnız yer değiştiriyor” gibi cümleler yeterlidir.", "5. görevde yalnız ısıyı yazan yanıt da doğrudur.", "7. görevde her karede toplamı 6 olan ve olaya uyan bütün çizimler kabul edilir."]),
  ("Olası yanılgılar ve sorulacak soru", ["“Sürtünme enerjiyi yok eder.” Sorunuz: Tomruğun son karesinde ısı kutularını da sayınca kaç ediyor?", "“Yunus en yüksekte enerjisizdir.” Sorunuz: Üçüncü karede hangi sütun dolu?", "“Enerji yalnız çekim potansiyelden kinetiğe dönüşür.” Sorunuz: Çekirgede ilk kare hangi enerjiyle başlıyor?"]),
  ("İsteğe bağlı puanlama", "Örüntüyü bulma, kuralı yazma ve sınama için 1–3 puan; toplam 9 puan."),
  ("Destek", "Her video için 6–11 düğme veriniz; öğrenci düğmeleri kareden kareye bir enerji adından ötekine taşısın. Düğme eklenmez, çıkarılmaz."),
  ("Zenginleştirme", "Bir topu telefonla yavaş çekimde kaydedip düz ve ters oynatsınlar; arkadaşları hangisinin ters olduğunu enerjiyle açıklasın."),
  ("Dayanak", "Program FB.7.2.3. Kutu sayıları ve sıçrama yükseklikleri kurgudur; dönüşümlerin yönü gerçeğe uygundur."),
 ])
