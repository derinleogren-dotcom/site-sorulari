SON = " Clean flat vector-style educational illustration, soft natural colors, crisp outlines. No text, no letters, no numbers, no watermark. Do NOT draw any empty box, frame or blank band; the picture fills the whole width."
def boru(n, d, ok, tx, ty):
    s = f'<path d="{d}" fill="none" stroke="#444" stroke-width="21" stroke-linejoin="round"/><path d="{d}" fill="none" stroke="#fff" stroke-width="17" stroke-linejoin="round"/>'
    for x, y, a in ok: s += f'<path transform="translate({x},{y}) rotate({a})" d="M-8 0H8M2-5l7 5-7 5" fill="none" stroke="#444" stroke-width="1.8"/>'
    return s + f'<circle cx="{tx}" cy="{ty}" r="10.5" fill="#0b5e44"/><text x="{tx}" y="{ty+4.6}" font-size="13" font-weight="700" fill="#fff" text-anchor="middle">{n}</text>'
def organ(x, y, ad):
    a = "".join(f'<path d="M{x} {y+18+i*11}q30 {(-1)**i*9} 58 0t58 0" fill="none" stroke="#777" stroke-width="1.6"/>' for i in range(6))
    return f'<rect x="{x}" y="{y}" width="116" height="92" rx="14" fill="#f4f1ea" stroke="#8a7a55" stroke-width="2"/>{a}<rect x="{x+18}" y="{y+34}" width="80" height="22" rx="5" fill="#f4f1ea"/><text x="{x+58}" y="{y+50}" font-size="14" font-weight="700" text-anchor="middle">{ad}</text>'
HARITA = '<svg viewBox="0 0 700 318" width="168mm">' + boru(3, "M318 128H140", [(268,128,180),(190,128,180)], 229, 128) + boru(4, "M140 186H318", [(190,186,0),(268,186,0)], 229, 186) \
 + boru(1, "M352 140L404 34H560", [(376,91,-64),(520,34,0)], 460, 34) + boru(2, "M560 86H440L372 160", [(520,86,180),(408,121,133)], 470, 86) \
 + boru(5, "M372 176L440 232H560", [(405,203,39),(520,232,0)], 470, 232) + boru(6, "M560 284H404L350 190", [(520,284,180),(378,239,-120)], 460, 284) \
 + organ(34, 111, "Akciğerler") + organ(556, 14, "Beyin") + organ(556, 212, "Bacak kası") \
 + '<path d="M345 218C300 186 292 152 303 131C316 108 338 116 345 132C352 116 376 108 388 131C399 152 390 186 345 218z" fill="#f3d9d9" stroke="#8a3b3b" stroke-width="2.4"/><text x="345" y="166" font-size="15" font-weight="700" text-anchor="middle">Kalp</text></svg>'
E = dict(
 kod="FB.7.3.3", sinif=7, tur="Yapılandırma (konu sırasında)", baslik="Damarları Hangi Renge Boyamalı?", bicim="Grup çalışması (3 kişi)", sure="35 dakika",
 kazanim="Dolaşım sistemini oluşturan yapı ve organların görevlerini model üzerinde bilimsel olarak gözlemleyebilme",
 amac="Damarların neye göre adlandırıldığını ve kandaki oksijenin nerede değiştiğini bir harita üzerinde kendimiz bulmak.",
 istem={"FB.7.3.3_E2_G1": "A woman medical illustrator about thirty-five years old sits at a tidy drawing desk by a window, three-quarter view. In her right hand she holds a red pencil and in her left hand a blue pencil, looking undecided from one to the other. On the tilted desk lies a large sheet with an uncoloured outline drawing of a human heart with two pairs of tubes leaving it, drawn only in thin grey lines. A desk lamp and a small plastic model of a heart stand on the right. Landscape 16:9." + SON},
 sayfalar=[[
  dict(t="uyaran", gorsel="FB.7.3.3_E2_G1", en=66, metin="<p>Tıp kitapları için çizim yapan Selin, kan dolaşımının haritasını hazırlıyor. Yayınevinin renk kuralı açık: Oksijeni çok olan kan <b>kırmızı</b>, oksijeni az olan kan <b>mavi</b> gösterilecek.</p><p>Selin önce bütün atardamarları kırmızıya, toplardamarları maviye boyamayı düşünüyor. Sonra ölçümlere bakıp duruyor.</p>"),
  dict(t="gorev", no=1, tur="Haritayı izle", k="Altı damarda kanın akış yönünü parmağınızla izleyiniz. Tabloda boş kalan yerlere “kalpten uzağa” ya da “kalbe doğru” yazınız.", ciz=HARITA,
       tablo=dict(yuk=7.2, gen=["18mm", "48mm", "", "", ""], bas=["Damar", "Nereden nereye?", "Akış yönü", "Oksijen doygunluğu (%)", "Damarın türü"], satir=[
        ["1", "Kalpten beyne", ("o", "Kalpten uzağa"), "98", "Atardamar"], ["2", "Beyinden kalbe", ("?", "Kalbe doğru"), "65", "Toplardamar"],
        ["3", "Kalpten akciğerlere", ("?", "Kalpten uzağa"), "72", "Atardamar"], ["4", "Akciğerlerden kalbe", ("?", "Kalbe doğru"), "98", "Toplardamar"],
        ["5", "Kalpten bacağa", ("?", "Kalpten uzağa"), "98", "Atardamar"], ["6", "Bacaktan kalbe", ("?", "Kalbe doğru"), "70", "Toplardamar"]])),
  dict(t="gorev", no=2, tur="Haritayı boya", k="Renk kuralına ve ölçümlere göre altı damarı kırmızı ya da maviye boyayınız. Sonra damar numaralarını iki farklı biçimde gruplayınız.",
       tablo=dict(yuk=9, bas=["Atardamarlar", "Toplardamarlar", "Kırmızı damarlar", "Mavi damarlar"], satir=[[("?", "1, 3, 5"), ("?", "2, 4, 6"), ("?", "1, 4, 5"), ("?", "2, 3, 6")]])),
 ],[
  dict(t="gorev", no=3, tur="Kuralını yaz", k="Bir damarın atardamar mı toplardamar mı olduğu neye göre belirleniyor? Tablodan en az iki damarı örnek göstererek kendi cümlenizle açıklayınız.", satir=4,
       cev="Damarın türünü kanın akış yönü belirler: Kanı kalpten uzağa taşıyanlar atardamar, kalbe getirenler toplardamardır. Oksijen belirlemez; 3. damar atardamar olduğu hâlde %72, 4. damar toplardamar olduğu hâlde %98 doygunluktadır."),
  dict(t="gorev", no=4, tur="Turları karşılaştır", k="Kan her organın içinde çok ince kılcal damarlardan geçer. Organa giren ve organdan çıkan kanı karşılaştırıp değişimin nedenini yazınız.",
       tablo=dict(yuk=17, gen=["42mm", "24mm", "24mm", "24mm", ""], bas=["Tur", "Giren (%)", "Çıkan (%)", "Oksijen", "Kılcal damarlarda ne olmuş?"], satir=[
        ["<b>Küçük dolaşım</b><br>Kalp, akciğerler, kalp", ("?", "72"), ("?", "98"), ("?", "Arttı"), ("?", "Akciğerlerdeki havadan kana oksijen geçmiş.")],
        ["<b>Büyük dolaşım</b><br>Kalp, beyin, kalp", ("?", "98"), ("?", "65"), ("?", "Azaldı"), ("?", "Kandaki oksijen beyin hücrelerine geçmiş.")]])),
  dict(t="gorev", no=5, tur="Yolu sırala", k="Bacaktan kalbe gelen bir alyuvar, oksijen alıp yeniden bacağa dönecek. Geçeceği damarları sırasıyla yazınız.",
       ciz='<svg viewBox="0 0 640 58" width="160mm"><g fill="#fff" stroke="#15936b" stroke-width="2"><circle cx="40" cy="28" r="20"/><circle cx="220" cy="28" r="20"/><circle cx="400" cy="28" r="20"/><circle cx="580" cy="28" r="20"/></g><g fill="none" stroke="#444" stroke-width="2"><path d="M68 28h26M166 28h24m-7-5l8 5-8 5M248 28h12M360 28h10m-7-5l8 5-8 5M428 28h26M526 28h24m-7-5l8 5-8 5"/></g><g font-size="14" text-anchor="middle"><text x="40" y="33" font-weight="700">6</text><text x="130" y="33">Kalp</text><text x="310" y="33">Akciğerler</text><text x="490" y="33">Kalp</text></g></svg>',
       cev="6 → kalp → 3 → akciğerler → 4 → kalp → 5. Alyuvar bir tam turda kalpten iki kez geçer; kalp kanı bir kez akciğerlere, bir kez vücuda pompalar."),
  dict(t="gorev", no=6, tur="Kuralını sına", k="Selin haritaya iki yeni damar ekleyecek. Kuralınızı kullanarak damarın türünü ve boyanacağı rengi yazınız.",
       tablo=dict(yuk=9.5, gen=["92mm", "", ""], bas=["Yeni damar", "Türü", "Rengi"], satir=[
        ["<b>7.</b> Kanı böbrekten kalbe götürüyor.", ("?", "Toplardamar"), ("?", "Mavi")], ["<b>8.</b> Kanı akciğerlerden kalbe getiren ikinci damar.", ("?", "Toplardamar"), ("?", "Kırmızı")]])),
  dict(t="gorev", no=7, tur="Karar ver", k="Selin “Bütün atardamarlar kırmızı, bütün toplardamarlar mavi” deseydi hangi iki damar yanlış renkte basılırdı? Haritanızdan kanıtlayınız.", satir=3,
       cev="3 ve 4. damarlar. 3. damar atardamardır ama oksijeni azdır (%72), mavi olmalıdır. 4. damar toplardamardır ama oksijeni çoktur (%98), kırmızı olmalıdır."),
 ]],
 ogretmen=[
  ("Süreç bileşenleri", "a) nitelikleri tanımlama (1 ve 3. görev), b) model üzerinde inceleme ve kayıt (1, 2 ve 5. görev), c) görevleri açıklama (4, 6 ve 7. görev)."),
  ("Hazırlık", "Her gruba bir kırmızı, bir mavi boya kalemi gerekir. Renk ayırt etmekte zorlananlar kırmızı yerine düz çizgi, mavi yerine nokta kullanabilir."),
  ("Uygulama", ["12 dk: 1 ve 2. görev; bir kişi izler, biri yazar, biri boyar.", "8 dk: 3. görevde önce herkes kendi cümlesini söyler, sonra grup uzlaşır.", "15 dk: 4–7. görev. 7. görev çıkış yanıtı olarak bireysel de alınabilir."]),
  ("Dikkat", "Kural önceden söylenmez. Kalbin odacıklarına ve özel damar adlarına girilmez. Haritada damarların yerleri değil, bağlantıları gösterilmiştir."),
  ("Kabul edilen farklı yanıtlar", ["3. görev: “Kalpten çıkan”, “kalbe dönen” ifadeleri yeterlidir.", "4. görev: Büyük dolaşım için bacak (98, 70) da kullanılabilir.", "8. damar için “4. damar gibi” gerekçesi kabul edilir."]),
  ("Olası yanılgılar ve sorulacak soru", ["“Atardamar her zaman oksijeni çok kan taşır.” Sorunuz: 3. damardaki kan nereden geliyor?", "“Mavi boyanan kan gerçekten mavidir.” Sorunuz: Selin maviyi neyi anlatmak için kullanıyor?", "“Kanın oksijeni bacakta biter.” Sorunuz: 6. damardaki %70 neyi gösteriyor?"]),
  ("İsteğe bağlı puanlama", "Gruplama, kuralı yazma ve sınama için 1–3 puan; toplam 9 puan."),
  ("Destek", "Haritada kalbin çevresine bir daire çizdiriniz: Ok daireden çıkıyor mu, daireye giriyor mu?"),
  ("Zenginleştirme", "Küçük kan dolaşımını ilk kez 13. yüzyılda İbnü’n-Nefîs’in tanımladığını söyleyip onun tanımladığı yolu haritada kalın çizgiyle belirtsinler (3 ve 4)."),
  ("Dayanak", "Program FB.7.3.3. Selin ve yayınevi kurgudur; doygunluk değerleri dinlenen sağlıklı bir yetişkin için yaklaşık değerlerdir."),
 ])
