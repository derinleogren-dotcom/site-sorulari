SON = " Horizontal 16:9. Clean flat vector-style educational illustration, soft natural colors, crisp outlines. No text, no letters, no numbers, no watermark. Do NOT draw any empty box, frame or blank band; the picture fills the whole width."
def meydan():
    s = '<svg viewBox="70 0 420 250" width="88mm"><rect x="70" y="4" width="420" height="242" rx="10" fill="#f4f0e6"/><circle cx="280" cy="125" r="70" fill="none" stroke="#888" stroke-width="1.6" stroke-dasharray="5 4"/><g font-size="14" text-anchor="middle">'
    s += '<rect x="254" y="112" width="52" height="26" rx="4" fill="#9aa7ad" stroke="#445"/><text x="280" y="130" font-size="13.5" font-weight="700">Heykel</text>'
    for x, y, t, c in [(280, 21, "Saat kulesi", "#f2c38b"), (118, 125, "Çınar ağacı", "#bfe0b0"), (280, 229, "Çeşme", "#bcdcf0"), (442, 125, "Köprü", "#e3c9e8")]:
        s += f'<rect x="{x-43}" y="{y-13}" width="86" height="26" rx="5" fill="{c}" stroke="#666"/><text x="{x}" y="{y+4.5}">{t}</text>'
    for x, y, n in [(280, 195, 1), (350, 125, 2), (280, 55, 3), (210, 125, 4)]:
        s += f'<circle cx="{x}" cy="{y}" r="11" fill="#fff" stroke="#c01f1f" stroke-width="2"/><text x="{x}" y="{y+4.5}" font-weight="700" fill="#c01f1f">{n}</text>'
    s += '<path d="M280 180v-24m-5 7l5-8 5 8" fill="none" stroke="#c01f1f" stroke-width="2.4"/><path d="M322 187q12-9 19-21m-8 3l9-5 0 10" fill="none" stroke="#555" stroke-width="2"/>'
    return s + "</g></svg>"
def yol():
    s = '<svg viewBox="96 8 368 226" width="76mm"><circle cx="280" cy="118" r="82" fill="none" stroke="#888" stroke-width="1.6" stroke-dasharray="5 4"/><circle cx="280" cy="118" r="26" fill="#7db7e0" stroke="#2f6a94" stroke-width="2"/><g font-size="15" text-anchor="middle"><text x="280" y="122.5" font-size="14" font-weight="700">Dünya</text>'
    for x, y, tx, ty, t in [(280, 200, 332, 226, "1. konum"), (362, 118, 420, 122, "2. konum"), (280, 36, 332, 20, "3. konum"), (198, 118, 140, 122, "4. konum")]:
        s += f'<circle cx="{x}" cy="{y}" r="17" fill="#d6d6d6" stroke="#666" stroke-width="2"/><text x="{tx}" y="{ty}">{t}</text>'
    return s + '<path d="M280 183v-15" stroke="#c01f1f" stroke-width="3"/><path d="M280 168l12 4-12 4z" fill="#c01f1f"/><path d="M330 190q15-11 22-26m-9 4l10-6 0 11" fill="none" stroke="#555" stroke-width="2"/><text x="246" y="180" fill="#c01f1f">Bayrak</text></g></svg>'
E = dict(
 kod="FB.5.1.2", sinif=5, tur="Yapılandırma (konu sırasında)", baslik="Kameraman Kaç Kez Döndü?", bicim="İkili çalışma", sure="35 dakika",
 kazanim="Ay’ın özellikleri, dönme ve dolanma hareketleri ile ilgili bilimsel çıkarım yapabilme",
 amac="Ay’ın özelliklerini ve hareketlerini gözlem ve verilerden kendimiz çıkarmak.",
 istem={"FB.5.1.2_E2_G1": "A town square at night in side view. In the centre a stone statue of a horse on a pedestal. A cameraman with a shoulder camera walks on a round stone path that circles the statue; he stands on the right side of the statue and his camera points LEFT, straight at the statue. In the dark blue sky, upper left, a very large full Moon with clearly visible dark grey patches and several round bright craters. One plane tree on the far left, a small clock tower without digits in the background." + SON},
 sayfalar=[[
  dict(t="uyaran", gorsel="FB.5.1.2_E2_G1", en=74, metin="<p>Belgeselci Aras, meydandaki at heykelinin çevresinde bir tur yürüyor. Kamerasını heykelden hiç ayırmıyor.</p><p>Kurguda arkadaşı soruyor: “Heykelin çevresinde dolandın. Peki kendi çevrende hiç döndün mü?” Aras emin değil. O gece gökyüzüne bakınca aynı soruyu Ay için de soruyor.</p>"),
  dict(t="gorev", no=1, tur="Silgiyle canlandır", k="Silginize bir ok çizip silgiyi 1. durağa koyunuz; ok, Aras’ın baktığı yöndür. Silgiyi ok hep heykele bakacak biçimde gezdirip Aras’ın her durakta hangi yapıya dönük olduğunu yazınız.", ciz=meydan(),
       tablo=dict(yuk=9, gen=["36mm", "30mm", "30mm", "30mm", "30mm", "30mm"], bas=["Durak", "1", "2", "3", "4", "Yeniden 1"], satir=[["Aras hangi yapıya dönük?", ("o", "Saat kulesi"), ("?", "Çınar ağacı"), ("?", "Çeşme"), ("?", "Köprü"), ("?", "Saat kulesi")]])),
  dict(t="gorev", no=2, tur="Say ve açıkla", k="Aras bir turda heykelin çevresinde ve kendi çevresinde kaçar kez dönmüş oldu? Nasıl anladığınızı yazınız.", satir=2,
       cev="Heykelin çevresinde 1, kendi çevresinde 1 kez. Yüzü sırayla dört yana döndü ve başladığı yöne geri geldi."),
  dict(t="gorev", no=3, tur="Bayrağı çiz", k="Bir astronot, Ay’ın Dünya’ya bakan yüzüne bayrak dikti. Ay’ın öteki konumlarında bayrağı çiziniz.<br><span style='font-weight:400'><b>İpucu:</b> Dünya’dan bakanlar bu bayrağın bulunduğu yüzü her zaman görür.</span>", ciz=yol(),
       cev="Bayrak her konumda Dünya’ya bakan yüzdedir: 2. konumda Ay’ın solunda, 3. konumda altında, 4. konumda sağında."),
 ],[
  dict(t="gorev", no=4, tur="Verileri tamamla", k="Tablo, Ay’ın hareketlerini gösteriyor. Düzeni bulup boşlukları doldurunuz.",
       tablo=dict(yuk=8.6, gen=["34mm", "", "", ""], bas=["Geçen süre", "Dünya’nın çevresinde", "Kendi çevresinde", "Gördüğümüz yüz"], satir=[
        ["yaklaşık 27 gün", ("o", "1 tur"), ("o", "1 tur"), ("o", "Aynı yüz")],
        ["yaklaşık 54 gün", "2 tur", "2 tur", "Aynı yüz"],
        ["yaklaşık 81 gün", ("?", "3 tur"), "3 tur", ("?", "Aynı yüz")],
        ["yaklaşık 108 gün", "4 tur", ("?", "4 tur"), ("?", "Aynı yüz")]])),
  dict(t="gorev", no=5, tur="Kuralını yaz", k="Ay döndüğü hâlde neden hep aynı yüzünü görüyoruz? Kuralınızı “tur” ve “süre” sözcüklerini kullanarak yazınız.", satir=3,
       cev="Ay, kendi çevresindeki bir turunu, Dünya’nın çevresindeki bir turuyla aynı sürede tamamlar. Bu yüzden Dünya’dan hep aynı yüzü görünür."),
  dict(t="gorev", no=6, tur="İpucundan çıkarım yap", k="Her ipucundan Ay’ın bir özelliğini çıkarınız.",
       tablo=dict(yuk=12, gen=["50%", "50%"], bas=["İpucu", "Demek ki Ay …"], satir=[
        ["Astronotlar Ay’dan taş ve toz getirdi.", ("o", "katıdır; yüzeyi kaya ve tozla kaplıdır.")],
        ["Astronotlar yüzeyde kask takıp sırtlarında hava taşıdı.", ("?", "soluyabileceğimiz havaya sahip değildir. Atmosferi yok denecek kadar azdır.")],
        ["Yüzeyin bir yeri gündüz yaklaşık 120 °C, gece yaklaşık −130 °C olur.", ("?", "gündüz çok sıcak, gece çok soğuktur.")],
        ["Güneş’e bakan yarısı parlak, öteki yarısı karanlıktır.", ("?", "kendi ışığını üretmez, Güneş’in ışığını yansıtır.")],
        ["Yüzeye çarpan göktaşları irili ufaklı çukurlar açmıştır.", ("?", "kraterlerle kaplıdır.")]])),
  dict(t="gorev", no=7, tur="Kuralını sına", k="Üç yeni durumu silginizle deneyiniz ve tabloyu doldurunuz.",
       tablo=dict(yuk=14, gen=["78mm", "", ""], bas=["Durum", "Kendi çevresinde kaç kez döner?", "Ortadan bakan hep aynı yüzü mü görür?"], satir=[
        ["Ay, Dünya’nın çevresinde 10 tur dolanır.", ("?", "10"), ("?", "Evet")],
        ["Bir dansçı, yüzü hep ateşe dönük olarak ateşin çevresinde 1 tur atar.", ("?", "1"), ("?", "Evet")],
        ["Aras heykelin çevresinde 1 tur atar ama yüzünü <b>hep saat kulesine</b> dönük tutar.", ("?", "Hiç dönmez (0)"), ("?", "Hayır; önünü, yanını ve sırtını görür")]])),
 ]],
 ogretmen=[
  ("Süreç bileşenleri", "Nitelikleri tanımlama (1–3. görev), verileri kaydetme (4. görev), yorumlama ve değerlendirme (5–7. görev)."),
  ("Uygulama", ["12 dk: 1–3. görev. Her ikiliye bir silgi ve kalem yeter; silgi küçük olmalıdır.", "8 dk: 4 ve 5. görev. Herkes önce kendi kuralını yazar.", "15 dk: 6 ve 7. görev."]),
  ("Dikkat", "Kuralı siz söylemeyiniz; 5. görevde kendileri yazar. Zorlanan ikiliye 1. görevi ayakta yaptırınız: Bir öğrenci sandalyenin çevresinde, yüzü hep sandalyeye dönük yürüsün ve karşısında gördüğü duvarı söylesin."),
  ("Yön bilgisi", "İki plan da yukarıdan (Ay için kuzeyden) çizilmiştir. Ay, saat yönünün tersine dolanır ve yine saat yönünün tersine döner."),
  ("Kabul edilen farklı yanıtlar", ["6. görevde üçüncü ipucu için “Isıyı tutacak atmosferi yoktur” yanıtı da doğrudur.", "2. görevde “Bir tam dönüş yaptı” yeterlidir."]),
  ("Olası yanılgılar ve sorulacak soru", ["“Ay hiç dönmüyor, çünkü hep aynı yüzü görünüyor.” Sorunuz: 7. görevdeki son durumda Aras hiç dönmedi. Heykel onun hep aynı yanını mı gördü?", "“Aras dönmedi, yalnız yürüdü.” Sorunuz: 1. durakta kuleye, 3. durakta çeşmeye bakıyor. Dönmeden bunu nasıl yaptı?", "“Ay’ın görmediğimiz yüzü hep karanlıktır.” Sorunuz: Güneş yeni ay sırasında Ay’ın hangi yüzünü aydınlatır?", "“Ay ışık saçar.” Sorunuz: Öyle olsaydı yarısı neden karanlık kalırdı?"]),
  ("İsteğe bağlı puanlama", "Veriyi kaydetme (1, 3, 4), kuralı yazma (5) ve sınama (7) için 1–3 puan; toplam 9 puan."),
  ("Destek", "3. görevde planı döndürüp Ay’ı her seferinde öğrencinin önüne getiriniz; bayrağın yönü hiç değişmez."),
  ("Zenginleştirme", "“Ay kendi çevresinde iki kat hızlı dönseydi ne görürdük?” sorusunu silgiyle denesinler."),
  ("Dayanak", "Program FB.5.1.2. Belgeselci kurgudur. Süreler ve sıcaklıklar yaklaşık gerçek değerlerdir; tam gözlem için 27 gün, ortalama 27,3 günden yuvarlanmıştır."),
 ])
