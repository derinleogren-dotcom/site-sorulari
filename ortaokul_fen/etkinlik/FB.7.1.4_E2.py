def yol():
    U = '<svg viewBox="0 0 720 176" width="184mm"><defs><marker id="u" markerWidth="7" markerHeight="7" refX="6" refY="3.5" orient="auto"><path d="M0 0L7 3.5L0 7z" fill="#555"/></marker></defs><g stroke="#555" stroke-width="1.8" marker-end="url(#u)">'
    o = lambda a, b, c, d: f'<path d="M{a} {b}L{c} {d}" marker-end="url(#u)"/>'
    U += o(82,88,104,88) + o(172,78,216,46) + o(172,98,216,130)
    for x in (288, 398, 508): U += o(x,42,x+36,42)
    for x in (288, 398): U += o(x,134,x+36,134)
    U += o(508,126,546,108) + o(508,142,546,156) + '</g><g font-size="12">'
    kut = [(14,66,"7"),(106,66,"")] + [(x,20,"") for x in (220,328,438,548)] + [(x,112,"") for x in (220,328,438)] + [(550,86,""),(550,134,"")]
    for x, y, t in kut: U += f'<rect x="{x}" y="{y}" width="66" height="{44 if x<550 or y==20 else 40}" rx="8" fill="#fff" stroke="#15936b" stroke-width="2"/><text x="{x+33}" y="{y+29}" font-size="20" font-weight="700" fill="#555" text-anchor="middle">{t}</text>'
    return U + '<text x="14" y="58" font-weight="700">Başlangıç</text><text x="220" y="13" font-weight="700" fill="#0b5e44">K yolu</text><text x="220" y="174" font-weight="700" fill="#0b5e44">L yolu</text><text x="624" y="110">ya da</text></g></svg>'
def film():
    s = '<svg viewBox="0 0 720 138" width="184mm"><rect x="2" y="2" width="716" height="134" rx="4" fill="#333"/>'
    for i in range(24): s += f'<rect x="{12+i*30}" y="7" width="12" height="7" fill="#fff"/><rect x="{12+i*30}" y="124" width="12" height="7" fill="#fff"/>'
    for i, t in enumerate(("Bugün", "", "", "")): s += f'<rect x="{10+i*177}" y="20" width="169" height="98" fill="#fff"/><text x="{16+i*177}" y="33" font-size="12" font-weight="700" fill="#0b5e44">{i+1}. kare</text><path d="M{18+i*177} 112h153" stroke="#bbb"/>'
    return s + "</svg>"
E = dict(
 kod="FB.7.1.4", sinif=7, tur="Yapılandırma (konu sırasında)", baslik="Ormandan Yıldızlara Bir Ömür", bicim="İkili çalışma", sure="40 dakika",
 kazanim="Yıldızların yaşamını açıklayarak yapılandırabilme",
 amac="Farklı yaşlardaki gök cisimlerini sıralayarak yıldızların yaşamını ve bu yaşamın neye bağlı olduğunu kendimiz bulmak.",
 sayfalar=[[
  dict(t="uyaran", gorsel="FB.7.1.4_E2_G1", en=84, metin="<p>Orman mühendisi Aslı, bir meşenin yüzlerce yıl süren yaşamını izleyemez. Ama ormanda bir gün dolaşınca her yaştan meşe görür ve sırayı kurar.</p><p>Gökbilimciler de aynı yolu izler. Bir yıldızın yaşamı milyonlarca, milyarlarca yıl sürdüğü için farklı yaşlardaki pek çok gök cismine bakıp sırayı ipuçlarından çıkarırlar.</p>"),
  dict(t="gorev", no=1, tur="Ormanda sırayı kur", k="Resimde meşenin yaşamından beş dönem var. Bunları gençten yaşlıya doğru sıralayınız, sırayı bulduran bir ipucu yazınız.", satir=2,
       cev="Çimlenen palamut, fidan, büyük yeşil meşe, dalları kuruyan yaşlı meşe, devrilmiş yosunlu gövde. Örnek ipucu: Gövde kalınlaşıyor; devrilmiş gövde önceden ayakta duran bir ağaç olmalı."),
  dict(t="kart", k=4, m=[
   ("1 · Kırmızı dev", [("Kütle", "1 Güneş"), ("İpucu", "Çok şişmiş, yüzeyi soğumuş. Dış katmanları gevşek.")]),
   ("2 · Süpernova", [("Kütle", "15 Güneş"), ("İpucu", "Dev bir patlama. Aynı yerde eskiden kırmızı bir süperdev vardı.")]),
   ("3 · Önyıldız", [("Kütle", "Topluyor"), ("İpucu", "Gaz ve tozun içinde büzülüp ısınıyor. Henüz yıldız değil.")]),
   ("4 · Beyaz cüce", [("Kütle", "0,6 Güneş"), ("İpucu", "Dünya kadar küçük. Çevresindeki gaz dağılıp gitmiş, yavaşça soğuyor.")]),
   ("5 · Büyük kütleli yıldız", [("Kütle", "15 Güneş"), ("İpucu", "Mavi ve çok sıcak. Merkezinde enerji üretiyor.")]),
   ("6 · Nötron yıldızı", [("Kütle", "1,4 Güneş"), ("İpucu", "Şehir kadar küçük. Çevresinde patlama kalıntısı var.")]),
   ("7 · Bulutsu", [("Kütle", "Çok büyük"), ("İpucu", "Soğuk gaz ve toz bulutu. Yer yer topaklanıyor.")]),
   ("8 · Gezegenimsi bulutsu", [("Kütle", "Az gaz"), ("İpucu", "Uzaya yayılan gaz kabuğu. Ortasında küçük, sıcak bir cisim.")]),
   ("9 · Küçük kütleli yıldız", [("Kütle", "1 Güneş"), ("İpucu", "Sarı. Merkezinde enerji üretiyor, çapı pek değişmiyor.")]),
   ("10 · Kara delik", [("Kütle", "10 Güneş"), ("İpucu", "Işık bile kaçamıyor. Süpernovadan geriye kalmış.")]),
   ("11 · Kırmızı süperdev", [("Kütle", "15 Güneş"), ("İpucu", "Çapı Güneş’in yüzlerce katı. Patlamaya yakın.")]),
   ("Ölçek", [("1 Güneş", "Güneş’in kütlesi kadar kütle demektir.")])]),
  dict(t="gorev", no=2, tur="Yıldızların sırasını kur", k="Kartlardaki kütleleri ve ipuçlarını kullanarak kart numaralarını yaşam yollarına yerleştiriniz.", ciz=yol(),
       cev="Başlangıç: 7 → 3. &nbsp; K yolu: 9 → 1 → 8 → 4. &nbsp; L yolu: 5 → 11 → 2 → 6 ya da 10."),
 ],[
  dict(t="gorev", no=3, tur="Verileri incele", k="Gözlemevinin dört yıldız için hesapladığı değerler aşağıdadır. Son sütuna, yıldızın 2. görevde hangi yoldan gittiğini yazınız.",
       tablo=dict(yuk=8.4, gen=["28mm", "40mm", "40mm", "", "22mm"], bas=["Yıldız", "Başlangıç kütlesi", "Enerji ürettiği uzun dönem", "Sonunda geriye kalan", "Yol (K / L)"], satir=[
        [("o", "Güneş"), ("o", "1 Güneş"), ("o", "10 milyar yıl"), ("o", "Beyaz cüce"), ("o", "K")],
        ["M yıldızı", "5 Güneş", "100 milyon yıl", "Beyaz cüce", ("?", "K")],
        ["N yıldızı", "12 Güneş", "20 milyon yıl", "Nötron yıldızı", ("?", "L")],
        ["P yıldızı", "40 Güneş", "5 milyon yıl", "Kara delik", ("?", "L")]])),
  dict(t="gorev", no=4, tur="Kuralını yaz", k="Tabloya dayanarak iki kural yazınız: Bir yıldızın sonunu ne belirliyor? Yıldızın kütlesi ile ömrü arasında nasıl bir ilişki var?", satir=4,
       cev="Yıldızın sonunu başlangıçtaki kütlesi belirler: küçük kütleli yıldız beyaz cüceye dönüşür; büyük kütleli yıldız süpernova olarak patlar, geriye nötron yıldızı ya da kara delik kalır. Kütle büyüdükçe yıldızın ömrü kısalır."),
  dict(t="gorev", no=5, tur="Kuralını sına", k="Gökyüzündeki iki gerçek yıldız için kuralınızı kullanınız.",
       tablo=dict(yuk=12, gen=["58mm", "", ""], bas=["Yıldız", "Ömrü Güneş’ten uzun mu, kısa mı?", "Bundan sonra geçeceği dönemler"], satir=[
        ["<b>Sirius:</b> 2 Güneş kütleli, enerji üretiyor", ("?", "Kısa"), ("?", "Kırmızı dev → gezegenimsi bulutsu → beyaz cüce")],
        ["<b>Rigel:</b> yaklaşık 20 Güneş kütleli, mavi", ("?", "Çok daha kısa"), ("?", "Kırmızı süperdev → süpernova → nötron yıldızı ya da kara delik")]])),
  dict(t="gorev", no=6, tur="Güneş’in filmini çiz", k="Güneş’in bugününü ve gelecekteki üç dönemini film karelerine çizip adlandırınız. Kareler arasında boyut ve renk farkı görünmelidir.", ciz=film(),
       cev="1. Küçük kütleli yıldız (sarı) · 2. Kırmızı dev (karenin çoğunu kaplar) · 3. Gezegenimsi bulutsu (yayılan gaz, ortada küçük cisim) · 4. Beyaz cüce (çok küçük, beyaz)."),
  dict(t="gorev", no=7, tur="Hatayı düzelt", k="Aslı’nın oğlu Kuzey, “Büyük yıldızın yakıtı daha çoktur, o yüzden daha uzun yaşar.” diyor. Kuzey’in yanıldığı noktayı tablodan iki yıldızla gösteriniz.", satir=3,
       cev="Yakıtın çok olması tek başına yetmez; büyük kütleli yıldız yakıtını çok daha hızlı tüketir. Güneş 10 milyar yıl enerji üretirken ondan 12 kat kütleli N yıldızı 20 milyon yıl üretir."),
 ]],
 istem={"FB.7.1.4_E2_G1": "One wide view of a sunny oak forest clearing that shows five different life stages of the same kind of oak tree at the same moment, clearly separated and in mixed order from left to right: (far left) a large healthy mature oak with a thick trunk and full green crown; (left of centre) a tiny acorn on the ground splitting open with one small green sprout and two leaves, shown in the foreground large enough to see; (centre) a fallen dead oak trunk lying on the ground, covered with moss and mushrooms; (right of centre) a slim young oak sapling about as tall as a person; (far right) a very old oak with a cracked, hollow trunk, bare dry branches at the top and only a few leaves. One female forest engineer in a green vest stands at the back between the trees, small, taking notes. Horizontal 16:9. Clean flat vector-style educational illustration, soft natural colors, crisp outlines. No text, no letters, no numbers, no watermark. Do NOT draw any empty box, frame or blank band; the picture fills the whole width."},
 ogretmen=[
  ("Süreç bileşenleri", "Hiyerarşik ilişkileri ortaya koyma (1–4. görev), uyumlu bir bütün oluşturma (5–7. görev)."),
  ("Uygulama", ["5 dk: Metin ve 1. görev.", "12 dk: 2. görev ikili yapılır. İsterseniz kartları fotokopiden kestirip sıraya dizdiriniz; kesmeden numara yazmak da yeterlidir.", "10 dk: 3 ve 4. görev. Önce herkes kendi kuralını yazar, sonra ikili uzlaşır.", "13 dk: 5, 6 ve 7. görev."]),
  ("Dikkat", "Sıra ve kural öğrenciye baştan verilmez. Kartların numarası rastgeledir. Yıldızların hangi kütlede hangi yola gittiğinin sınır değeri istenmez."),
  ("Kabul edilen farklı yanıtlar", ["2. görevde kara delik ile nötron yıldızının yeri değişebilir.", "1. görevde devrilen gövdenin çevresindeki yeni fidanı görüp çember kuran öğrenciyi destekleyiniz: Patlayan yıldızın saçtığı madde de yeni bulutsulara katılır.", "5. görevde Rigel’in bir süperdev olduğunu bilen öğrenci süpernovadan başlayabilir."]),
  ("Olası yanılgılar ve sorulacak soru", ["“Her yıldız sonunda patlar.” Sorunuz: M yıldızından geriye ne kalmış?", "“Kırmızı dev büyük kütleli yıldızdır.” Sorunuz: 1 numaralı kartta kütle kaç Güneş?", "“Gezegenimsi bulutsudan gezegen oluşur.” Sorunuz: 8 numaralı karttaki gaz toplanıyor mu, yayılıyor mu?"]),
  ("İsteğe bağlı puanlama", "Sırayı kurma, kuralı yazma ve sınama için 1–3 puan; toplam 9 puan."),
  ("Destek", "Kütlesi 1 Güneş olan ve 15 Güneş olan kartları iki renk kalemle çerçeveletiniz; her yol tek renkle kurulmaya başlar."),
  ("Zenginleştirme", "Güneş’in 10 milyar yılını 1 metrelik şeritle göstersinler. N yıldızının ömrü bu şeritte kaç milimetre olur? (2 mm)"),
  ("Dayanak", "Program FB.7.1.4. Kütle ve süreler yaklaşık bilimsel değerlerdir; M, N ve P yıldızları örnek olarak seçilmiştir. Sirius ve Rigel gerçek yıldızlardır."),
 ])
