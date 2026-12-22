SON = " Horizontal 16:9. Clean flat vector-style educational illustration, soft natural colors, crisp outlines. No text, no letters, no numbers, no watermark. Do NOT draw any empty box, frame or blank band; the picture fills the whole width."
D = '<svg viewBox="0 0 40 40" width="11mm" style="display:block;margin:0 auto"><circle cx="20" cy="20" r="18" fill="#fff" stroke="#444" stroke-width="1.6"/></svg>'
IKI = '''<svg viewBox="0 0 400 120" preserveAspectRatio="none"><path d="M200 0V120" stroke="#bbb" vector-effect="non-scaling-stroke"/></svg><div style="position:absolute;top:1mm;left:2mm;color:#0b5e44;font-weight:700;font-size:9.4pt">Dönme</div><div style="position:absolute;top:1mm;left:51.5%;color:#0b5e44;font-weight:700;font-size:9.4pt">Dolanma</div>'''
def harita():
    def k(x, t, r): return f'<rect x="{x-60}" y="6" width="120" height="30" rx="7" fill="{r}" stroke="#0b5e44" stroke-width="1.6"/><text x="{x}" y="26" font-size="14" font-weight="700" text-anchor="middle">{t}</text>'
    def b(x, y, m, n): return f'<text x="{x}" y="{y}" font-size="12.5" text-anchor="middle">{m}</text><rect x="{x-103}" y="{y+6}" width="206" height="27" rx="4" fill="#fff" stroke="#c01f1f" stroke-width="1.6"/><text x="{x-95}" y="{y+24}" font-size="13" font-weight="700" fill="#c01f1f">{n}</text>'
    s = '<svg viewBox="0 0 700 158" width="182mm"><g stroke="#777" stroke-width="1.6"><path d="M120 36V48M350 36V48M580 36V48"/></g>'
    s += k(120, "GÜNEŞ", "#ffe08a") + k(350, "DÜNYA", "#b9dcf2") + k(580, "AY", "#dcdcdc")
    s += b(120, 60, "Şundan oluşur:", 1) + b(120, 116, "Kendi çevresinde bir turu:", 2)
    s += b(350, 60, "Kendi çevresinde bir turu:", 3) + b(350, 116, "Güneş’in çevresinde bir turu:", 4)
    s += b(580, 60, "Parlak görünmesinin nedeni:", 5) + b(580, 116, "Yüzeyindeki çukurların adı:", 6)
    return s + "</svg>"
def tepsi():
    s = '<svg viewBox="0 0 640 118" width="150mm"><rect x="250" y="4" width="380" height="94" rx="8" fill="#efe3cf" stroke="#8a6230" stroke-width="1.6"/><g font-size="13" text-anchor="middle">'
    s += '<circle cx="110" cy="50" r="22" fill="#7db7e0" stroke="#2f6a94" stroke-width="2"/><text x="110" y="92">Dünya topu</text><text x="110" y="110" font-weight="700">4 cm</text>'
    for x, r, t in [(300, 5.5, "1 cm"), (375, 11, "2 cm"), (455, 22, "4 cm"), (560, 33, "6 cm")]:
        s += f'<circle cx="{x}" cy="44" r="{r}" fill="#ccc" stroke="#555" stroke-width="2"/><text x="{x}" y="94" font-weight="700">{t}</text>'
    return s + '<text x="440" y="114">Çekmecedeki yedek toplar</text></g></svg>'
def ust():
    s = '<svg viewBox="0 0 640 200" width="132mm"><g font-size="14.5" text-anchor="middle"><path d="M330 8Q372 98 330 192" fill="none" stroke="#999" stroke-width="1.5" stroke-dasharray="6 4"/>'
    s += '<circle cx="80" cy="100" r="40" fill="#ffd35c" stroke="#d99a1c" stroke-width="2"/><text x="80" y="105" font-weight="700">Güneş</text>'
    s += '<circle cx="351" cy="100" r="72" fill="none" stroke="#777" stroke-width="1.6" stroke-dasharray="3 4"/><circle cx="351" cy="100" r="20" fill="#7db7e0" stroke="#2f6a94" stroke-width="2"/><text x="351" y="104.5" font-size="12" font-weight="700">Dünya</text><circle cx="279" cy="100" r="9" fill="#d6d6d6" stroke="#555" stroke-width="2"/><text x="252" y="88">Ay</text>'
    s += '<text x="545" y="80">İnce noktalı çember:</text><text x="545" y="97">Ay’ın yolu</text><text x="545" y="122">Uzun kesikli çizgi:</text><text x="545" y="139">Dünya’nın yolundan bir parça</text>'
    return s + "</g></svg>"
E = dict(
 kod="FB.5.1.4", sinif=5, tur="Bütünleştirme (tema sonu)", baslik="Tozlu Kutudan Çıkan Gökyüzü", bicim="Bireysel çalışma", sure="40 dakika",
 kazanim="Güneş, Dünya ve Ay’ın birbirlerine göre hareketlerini ve hacimsel büyüklüklerini temsil eden bilimsel model oluşturabilme",
 amac="Eski bir gökyüzü modelini onarırken Güneş, Dünya ve Ay hakkında öğrendiklerinizi birleştirmek.",
 istem={"FB.5.1.4_E6_G1": "An antique repair shop workbench in warm light, seen from the front. In the centre stands an old brass mechanical orrery on a round wooden base with a small hand crank: one big yellow ball in the middle, a horizontal brass arm to the right carrying one blue-green Earth ball, and on a short brass arm next to the Earth one grey Moon ball that is EXACTLY as big as the Earth ball. The big yellow ball is about three times wider than the Earth ball. A woman restorer with glasses on the left looks at the model, holding a soft brush. On the right an open dusty wooden box and a small open drawer with four grey spare balls of different sizes." + SON},
 sayfalar=[[
  dict(t="uyaran", gorsel="FB.5.1.4_E6_G1", en=92, metin="<p>Antika onarımcısı Nermin Hanım, tozlu bir kutudan yaklaşık yüz yıllık bir model çıkarıyor. Kol çevrilince toplar hareket ediyor: Güneş, Dünya ve Ay!</p><p>Ama biri modeli yanlış onarmış. Nermin Hanım’a yardım etmek için bu temada öğrendiklerinizin hepsi gerekecek.</p>"),
  dict(t="gorev", no=1, tur="Bağlantıyı kur (FB.5.1.1, FB.5.1.2, FB.5.1.4)", k="Modelin tanıtım levhası silinmiş. Boşlukları sözcüklerle doldurunuz, iki sözcük artacaktır.<br><span style='font-weight:400'>çok sıcak gazlar · yanan kayalar · yaklaşık 1 gün · yaklaşık 27 gün · yaklaşık 365 gün · krater · Güneş’in ışığını yansıtması · kendi ışığını üretmesi</span>", ciz=harita(),
       cev="1 çok sıcak gazlar · 2 yaklaşık 27 gün · 3 yaklaşık 1 gün · 4 yaklaşık 365 gün · 5 Güneş’in ışığını yansıtması · 6 krater. Artanlar: yanan kayalar, kendi ışığını üretmesi."),
  dict(t="gorev", no=2, tur="Yanlışı düzelt (FB.5.1.1, FB.5.1.2, FB.5.1.3)", k="Cümle doğruysa D, yanlışsa Y yazınız. Yanlışlarda altı çizili bölümü düzeltiniz.",
       tablo=dict(yuk=12, gen=["", "14mm", "52mm"], bas=["Kutudan çıkan eski notlar", "D / Y", "Doğrusu"], satir=[
        ["Güneş <u>döndüğü için</u> lekeler, Dünya’dan bakınca yer değiştirir gibi görünür.", ("?", "D"), ("?", "")],
        ["Güneş’in yüzeyi <u>katıdır</u>, üstünde yürünebilir.", ("?", "Y"), ("?", "katı değildir, gazdır")],
        ["Dünya’dan Ay’ın <u>hep aynı yüzü</u> görünür.", ("?", "D"), ("?", "")],
        ["Ay kendi çevresinde <u>hiç dönmez</u>.", ("?", "Y"), ("?", "yaklaşık 27 günde bir döner")],
        ["Dolunaydan sonra Ay’ın aydınlık görünen kısmı <u>büyür</u>.", ("?", "Y"), ("?", "küçülür")],
        ["Ay’ın evreleri, Ay <u>Dünya’nın çevresinde dolandığı için</u> oluşur.", ("?", "D"), ("?", "")]])),
 ],[
  dict(t="gorev", no=3, tur="Parçaları seç (FB.5.1.4)", k="Görseldeki modeli ve çekmecedeki topları inceleyip soruları yanıtlayınız.<br><span style='font-weight:400'><b>Bilgi:</b> Dünya’nın çapı, Ay’ın çapının yaklaşık 4 katıdır. Güneş’in çapı, Dünya’nın çapının yaklaşık 109 katıdır.</span>", ciz=tepsi(),
       tablo=dict(yuk=10, gen=["72mm", ""], bas=["Soru", "Yanıtım"], satir=[
        ["Görseldeki Ay topunda yanlış olan nedir?", ("?", "Ay topu, Dünya topuyla aynı büyüklükte. Ay, Dünya’dan küçük olmalı.")],
        ["Yerine hangi yedek top takılmalı, neden?", ("?", "1 cm’lik top. 4 cm, 1 cm’nin 4 katıdır.")],
        ["Güneş topu da aynı ölçekte yapılsa çapı kaç cm olurdu? Dükkâna sığar mıydı?", ("?", "4 × 109 = 436 cm, yani 4 metreden büyük. Masaya sığmaz; bu yüzden modelde küçük yapılmıştır.")],
        ["Üç gök cismini hacmi (kapladığı yer) büyükten küçüğe doğru nasıl sıralanır?", ("?", "Güneş, Dünya, Ay")]])),
  dict(t="gorev", no=4, tur="Hareketleri çiz (FB.5.1.4)", k="Modele kuzeyden bakıyorsunuz. Ay’ın ve Dünya’nın dolanma yönünü iki okla gösteriniz.", ciz=ust(),
       cev="İkisi de saat yönünün tersinedir. Ay’ın oku soldan aşağıya, Dünya’nın oku kesikli çizgide aşağıdan yukarıya doğrudur."),
  dict(t="gorev", no=5, tur="Kolu çevir (FB.5.1.2, FB.5.1.3, FB.5.1.4)", k="4. görevdeki şekil başlangıçtır. Nermin Hanım kolu yavaşça çeviriyor. Tabloyu tamamlayınız, karanlık görünen kısmı karalayınız.",
       cev="Karalanan kısım: Yeni ayda dairenin tümü, ilk dördünde sol yarı, dolunayda hiçbir yer, son dördünde sağ yarı.",
       tablo=dict(yuk=13.5, gen=["36mm", "", "", ""], bas=["Geçen süre", "Ay, Dünya’nın neresinde?", "Evrenin adı", "Dünya’dan görünüşü"], satir=[
        ["Başlangıç", ("o", "Güneş ile Dünya’nın arasında"), ("?", "Yeni ay"), D],
        ["yaklaşık 1 hafta sonra", ("o", "Şekilde Dünya’nın altında"), ("?", "İlk dördün"), D],
        ["yaklaşık 2 hafta sonra", ("?", "Dünya’nın, Güneş’ten uzak yanında (sağda)"), ("?", "Dolunay"), D],
        ["yaklaşık 3 hafta sonra", ("?", "Şekilde Dünya’nın üstünde"), ("?", "Son dördün"), D]])),
 ],[
  dict(t="gorev", no=6, tur="Onarım raporunu yaz (FB.5.1.4)", k="Müşteri, “Bu model gerçeğin aynısı mı?” diye soruyor. Modelin doğru gösterdiği iki, gösteremediği iki şeyi yazınız.",
       tablo=dict(yuk=34, gen=["50%", "50%"], bas=["Doğru gösteriyor", "Gösteremiyor"], satir=[[("?", "Örnek: Dünya, Güneş’in çevresinde dolanıyor. Ay, Dünya’nın çevresinde dolanıyor. Ay, Dünya’dan küçük."), ("?", "Örnek: Güneş topu gerçek orana göre çok küçük. Gök cisimleri birbirine çok yakın duruyor. Güneş topu sert; gerçek Güneş gazdır.")]])),
  dict(t="gorev", no=7, tur="Kendini değerlendir", k="Her satırda size uyan kutuyu işaretleyiniz. Kanıt olarak iyi yaptığınız görevin numarasını yazınız.",
       tablo=dict(yuk=10, gen=["", "26mm", "20mm", "24mm", "24mm"], bas=["Bunu …", "Yapabiliyorum", "Kısmen", "Henüz değil", "Kanıtım"], satir=[
        ["Güneş’in yapısını ve dönmesini anlatmak", ("?", "Serbest"), ("?", ""), ("?", ""), ("?", "1, 2")],
        ["Ay’ın özelliklerini ve hareketlerini anlatmak", ("?", ""), ("?", ""), ("?", ""), ("?", "1, 2")],
        ["Ay’ın evrelerini sırasıyla göstermek", ("?", ""), ("?", ""), ("?", ""), ("?", "2, 5")],
        ["Güneş, Dünya ve Ay modelini kurmak", ("?", ""), ("?", ""), ("?", ""), ("?", "3, 4, 6")]])),
  dict(t="gorev", no=8, tur="Çıkış sorusu", k="Dönme ve dolanma için günlük yaşamdan birer örnek çiziniz. Aralarındaki farkı bir cümleyle yazınız.", kutu=58, kutu_gizle=1, zemin=IKI, satir=2,
       cev="Örnek: Topaç olduğu yerde, kendi çevresinde döner; bu dönmedir. Bir çocuk ağacın çevresinde koşarsa ağacın çevresinde dolanır."),
  dict(t="rubrik", m=[["Bilgiler (1, 2)", "12 maddenin 6’sından azı doğru", "6–9 madde doğru", "10–12 madde doğru"], ["Büyüklükler (3)", "En çok 1 doğru yanıt", "2 ya da 3 doğru yanıt", "Dört yanıt da doğru"], ["Hareket ve evre (4, 5)", "Oklar ve evreler çoğunlukla yanlış", "Oklar ya da evreler doğru", "Oklar, yerler ve evreler doğru"], ["Modeli değerlendirme (6)", "Yalnız “güzel” ya da “eski” denmiş", "Doğru iki ya da üç madde", "İki benzeyen, iki benzemeyen yön"]]),
 ]],
 ogretmen=[
  ("Uygulama", ["10 dk: 1 ve 2. görev, ardından yanıtlar ikili karşılaştırılır.", "18 dk: 3, 4 ve 5. görev.", "12 dk: 6–8. görev; çıkış yanıtları toplanır."]),
  ("Kabul edilen farklı yanıtlar", ["4. görevde yalnız yön aranır, okun yeri önemli değildir.", "5. görevde “Güneş’e göre arkada” gibi tarifler kabul edilir.", "3. görevde “Yaklaşık 4 metre” yanıtı doğrudur."]),
  ("Olası yanılgılar ve sorulacak soru", ["“Ay ile Dünya aynı büyüklüktedir.” Sorunuz: Dünya topunun yanına dizilen kaç Ay topu onun genişliğine ulaşır? (4)", "“Yeni ay, Ay’ın yeni doğmasıdır.” Sorunuz: Başlangıç şeklinde Ay yerinde duruyor mu? Aydınlık yarısı hangi yana bakıyor?", "“Dolanma ve dönme aynı şeydir.” Sorunuz: Modelde hangi top hem kendi çevresinde hem başka bir topun çevresinde hareket eder?"]),
  ("Telafi rehberi", ["1. görev 1–2, 2. görevin 1 ve 2. notu: FB.5.1.1.", "1. görev 5–6, 2. görevin 3 ve 4. notu: FB.5.1.2.", "2. görevin 5 ve 6. notu, 5. görev: FB.5.1.3.", "1. görev 3–4, 3, 4 ve 6. görev: FB.5.1.4."]),
  ("Puanlama", "Dört ölçüt, her biri 1–3 puan. Not = toplam ÷ 12 × 100. 7 ve 8. görev puanlanmaz."),
  ("Destek", "5. görevde bir silgiyi Ay yerine şekildeki çember üzerinde gezdirtiniz; önce evrenin adını, sonra çizimi isteyiniz."),
  ("Zenginleştirme", "4 cm’lik Dünya topunu ve 1 cm’lik Ay topunu hamurdan yapıp aralarına yaklaşık 120 cm koysunlar. (Ay’ın uzaklığı, Dünya’nın çapının yaklaşık 30 katıdır.)"),
  ("Dayanak", "Program FB.5.1.1, FB.5.1.2, FB.5.1.3, FB.5.1.4. Dükkân ve model kurgudur; bu tür kollu gökyüzü modelleri gerçekte de yapılmıştır. Oranlar yaklaşık gerçek değerlerdir. Yeni aydan yeni aya yaklaşık 29,5 gün geçer; haftalar buna göre yuvarlanmıştır."),
 ])
