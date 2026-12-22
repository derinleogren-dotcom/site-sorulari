import math
SON = " Clean flat vector-style educational illustration, soft natural colors, crisp outlines. No text, no letters, no numbers, no watermark. Do NOT draw any empty box, frame or blank band; the picture fills the whole width."
def yuzey(ox, ad, ys):
    # yüzey noktaları (18 birim aralık); paralel ışınlar gelir, yansıma gerçek eğimle hesaplanır
    P = [(ox + 10 + i * 20, 150 - y) for i, y in enumerate(ys)]; s = f'<path d="M{P[0][0]} 172 ' + "".join(f"L{x} {y}" for x, y in P) + f'L{P[-1][0]} 172Z" fill="#5b5566" stroke="#2c2833" stroke-width="1.5"/>'
    d = (math.sin(math.radians(35)), math.cos(math.radians(35)))
    for i in (1, 3, 5, 7):
        (x0, y0), (x1, y1) = P[i], P[i + 1]; hx, hy = (x0 + x1) / 2, (y0 + y1) / 2
        n = (y1 - y0, -(x1 - x0)); L = math.hypot(*n); n = (n[0] / L, n[1] / L); k = d[0] * n[0] + d[1] * n[1]; r = (d[0] - 2 * k * n[0], d[1] - 2 * k * n[1])
        s += f'<path d="M{hx-d[0]*95:.1f} {hy-d[1]*95:.1f}L{hx:.1f} {hy:.1f}" stroke="#c01f1f" stroke-width="2"/><path d="M{hx-d[0]*48:.1f} {hy-d[1]*48:.1f}l{-d[0]*9-d[1]*4:.1f} {-d[1]*9+d[0]*4:.1f}M{hx-d[0]*48:.1f} {hy-d[1]*48:.1f}l{-d[0]*9+d[1]*4:.1f} {-d[1]*9-d[0]*4:.1f}" stroke="#c01f1f" stroke-width="2"/>'
        ex, ey = hx + r[0] * 78, hy + r[1] * 78
        s += f'<path d="M{hx:.1f} {hy:.1f}L{ex:.1f} {ey:.1f}M{ex-r[0]*9-r[1]*4:.1f} {ey-r[1]*9+r[0]*4:.1f}L{ex:.1f} {ey:.1f}L{ex-r[0]*9+r[1]*4:.1f} {ey-r[1]*9-r[0]*4:.1f}" stroke="#1f6fb0" stroke-width="2" fill="none"/>'
    return s + f'<text x="{ox+100}" y="194" font-size="15" font-weight="700" text-anchor="middle">{ad}</text>'
SEMA = '<svg viewBox="0 58 700 168" width="172mm" fill="none"><g fill="#1d1d1f">' + yuzey(8, "K", [4, 6, 3, 5, 6, 6, 5, 4, 6, 4]) .replace("K</text>", "K taşı</text>") + yuzey(243, "L taşı", [4, 9, 2, 5, 9, 8, 1, 3, 7, 4]) + yuzey(478, "M taşı", [4] * 10) + '</g><g font-size="13"><path d="M190 214h26" stroke="#c01f1f" stroke-width="2.4"/><text x="222" y="219" fill="#c01f1f">Gelen ışın</text><path d="M372 214h26" stroke="#1f6fb0" stroke-width="2.4"/><text x="404" y="219" fill="#1f6fb0">Yansıyan ışın</text></g></svg>'
E = dict(
 kod="FB.6.4.1", sinif=6, tur="Yapılandırma (konu sırasında)", baslik="Taştan Ayna Olur mu?", bicim="Grup çalışması (3–4 kişi)", sure="35 dakika",
 kazanim="Işığın farklı yüzeylerdeki yansıma olaylarına ilişkin bilimsel çıkarım yapabilme",
 amac="Bazı yüzeylerde kendimizi neden görebildiğimizi, bazılarında neden göremediğimizi deneyerek bulmak.",
 istem={"FB.6.4.1_E2_G1": "Two scenes side by side forming one continuous picture inside a Neolithic mud-brick room of central Anatolia, about 8000 years ago. LEFT half: a craftswoman in simple woven clothes sits on a reed mat and grinds a palm-sized round black stone against a flat rough sandstone; the upper face of her black stone is dull, matte, dark grey, with fine scratches and shows no reflection at all. RIGHT half: the same craftswoman holds up the same round black stone, now finished, very glossy and mirror-like; her own face is clearly visible as a reflection in the shiny black surface, which is turned toward the viewer. Warm daylight enters from an opening in the roof." + SON},
 sayfalar=[[
  dict(t="uyaran", gorsel="FB.6.4.1_E2_G1", en=84, metin="<p>Konya’daki Çatalhöyük’te kazı yapan arkeologlar, avuç içi kadar parlak siyah taşlar buldu. Taşlar yaklaşık 8000 yıllıktı. İnsanlar o dönemde camdan ayna yapmayı bilmiyordu. Ama siyah bir taşı günlerce işleyerek yüzlerini görebiliyorlardı.</p><p>Taş aynı taş. Peki yüzeyinde ne değişti?</p>"),
  dict(t="gorev", no=1, tur="Dene ve kaydet", k="Loş bir yerde her yüzeye önce bakıp yüzünüzü arayınız. Sonra yandan fener tutup karşıdaki beyaz kâğıda düşen ışığı yazınız.",
       tablo=dict(yuk=10.5, gen=["50mm", "52mm", ""], bas=["Yüzey", "Yüzüm görünüyor mu?", "Karşıdaki kâğıda düşen ışık"], satir=[
        [("o", "Ayna"), ("o", "Evet, net"), ("o", "Küçük, parlak bir leke")],
        ["Düz alüminyum folyo", ("?", "Evet, biraz bulanık"), ("?", "Küçük, parlak bir leke")],
        ["Buruşturulup açılmış folyo", ("?", "Hayır"), ("?", "Dört bir yana dağılmış lekeler")],
        ["Mat beyaz kâğıt", ("?", "Hayır"), ("?", "Geniş, soluk bir aydınlık")],
        ["Kapalı telefon ekranı (siyah)", ("?", "Evet, koyu ama net"), ("?", "Küçük, parlak bir leke")]])),
  dict(t="gorev", no=2, tur="Büyüteçle bak", k="Aynı taşın işlenirken üç ayrı zamandaki yüzeyi çok büyütülmüştür. Mavi okları izleyip tabloyu doldurunuz.", ciz=SEMA,
       tablo=dict(yuk=10.5, gen=["58mm", "", "", ""], bas=["", "K taşı", "L taşı", "M taşı"], satir=[
        ["<b>Yüzey nasıl?</b>", ("?", "Az pürüzlü"), ("?", "Çok pürüzlü"), ("?", "Pürüzsüz")],
        ["<b>Mavi oklar birbirine göre nasıl?</b>", ("?", "Biraz dağılmış"), ("?", "Çok dağılmış"), ("?", "Paralel")],
        ["<b>Kaçıncı sırada? (1, 2, 3)</b>", ("?", "2"), ("?", "1"), ("?", "3")]])),
 ],[
  dict(t="gorev", no=3, tur="Kuralını yaz", k="Bir yüzeyde yüzümüzü ne zaman görürüz, ne zaman göremeyiz? “Yüzey” ve “yansıyan ışınlar” sözlerini kullanarak kuralınızı yazınız.", satir=3,
       cev="Yüzey pürüzsüzse paralel gelen ışınlar paralel yansır ve yüzümüzü görürüz. Yüzey pürüzlüyse yansıyan ışınlar farklı yönlere dağılır ve yüzümüzü göremeyiz."),
  dict(t="gorev", no=4, tur="Adını koy", k="Bilim insanları bu iki olaya “düzgün yansıma” ve “dağınık yansıma” der. 1. görevdeki dört yüzeyi doğru sütuna yerleştiriniz.",
       tablo=dict(yuk=17, gen=["50%", "50%"], bas=["Düzgün yansıma", "Dağınık yansıma"], satir=[[("?", "Düz folyo, kapalı telefon ekranı"), ("?", "Buruşuk folyo, mat beyaz kâğıt")]])),
  dict(t="gorev", no=5, tur="Kuralını sına", k="Önce yüzeye dokunup tahmininizi, sonra bakıp gördüğünüzü yazınız. Son satır için çevrenizden bir yüzey seçiniz.",
       tablo=dict(yuk=10.5, gen=["48mm", "38mm", "44mm", ""], bas=["Yeni yüzey", "Dokununca", "Tahminim: Yansıma türü", "Yüzümü gördüm mü?"], satir=[
        ["Çelik kaşığın sırtı", ("?", "Pürüzsüz"), ("?", "Düzgün"), ("?", "Evet (küçük görünür)")],
        ["Havlu ya da kazak", ("?", "Pürüzlü"), ("?", "Dağınık"), ("?", "Hayır")],
        ["", ("?", "Örnek: Cam, pürüzsüz"), ("?", "Örnek: Düzgün"), ("?", "Örnek: Evet")]])),
  dict(t="gorev", no=6, tur="Hatayı düzelt", k="Müzede bir ziyaretçi, “İşlenmemiş taş ışığı hiç yansıtmıyor, o yüzden kendimizi göremiyoruz.” diyor. Yanlışını 1. görevdeki bir gözleminizle düzeltiniz.", satir=3,
       cev="Mat taş da ışığı yansıtır ama dağınık yansıtır. Kanıt: Mat beyaz kâğıtta da yüzümüzü göremedik; yine de fenerin ışığı ondan yansıyıp karşıdaki kâğıdı aydınlattı."),
  dict(t="gorev", no=7, tur="Çıkış sorusu: Çiz", k="Parlak siyah taş yere düştü, yüzeyi derin çizildi. Çizik yüzeyi ve üç paralel ışının yansımasını çiziniz.", kutu=38, kutu_gizle=1,
       cev="Çizimde yüzey girintili çıkıntılıdır. Üç ok yüzeye paralel gelir, yüzeyden farklı yönlere ayrılır. Taş artık çizik yerlerde ışığı dağınık yansıtır."),
 ]],
 ogretmen=[
  ("Süreç bileşenleri", "a) Nitelikleri tanımlama: 1 ve 2. görev. b) Veri toplama ve kaydetme: 1. görev. c) Yorumlama: 3–7. görev."),
  ("Hazırlık", ["Grup başına: küçük düz ayna, el feneri, 20 cm’lik iki parça alüminyum folyo, iki mat beyaz kâğıt, kapalı bir telefon, çelik kaşık, havlu parçası.", "Folyonun birini buruşturup açınız. Ötekini kartona gergin yapıştırınız; parlak yüzü üstte olsun.", "Oda ne kadar loş olursa ışık lekesi o kadar iyi görülür. Fener yüzeye eğik, karşı kâğıt 20–30 cm uzakta tutulur.", "Fener kimsenin gözüne tutulmaz."]),
  ("Uygulama", ["12 dk: 1. görev.", "8 dk: 2 ve 3. görev. Herkes önce kendi kuralını yazar, sonra grup ortak cümlede uzlaşır.", "15 dk: 4–7. görev."]),
  ("Dikkat", "Kuralı ve terimleri 3. görev bitmeden söylemeyiniz. Çizimlerde görüntü oluşumuna ve bağıntıya girilmez."),
  ("Kabul edilen farklı yanıtlar", ["Pürüzsüz yerine düz, parlak, kaygan; pürüzlü yerine girintili çıkıntılı denebilir.", "Düz folyoda yüzün bulanık görünmesi doğaldır; folyo hafif kırışıktır.", "Kaşıkta yüz küçük ve eğri görünür. Yüzey pürüzsüz olduğu için yansıma yine düzgündür."]),
  ("Olası yanılgılar ve sorulacak soru", ["“Koyu yüzeyde görüntü olmaz.” Sorunuz: Siyah telefon ekranında ne gördün?", "“Mat yüzey ışığı yansıtmaz.” Sorunuz: Mat kâğıda fener tutunca karşıdaki kâğıt neden aydınlandı?", "“Beyaz kâğıt en çok aydınlatıyor, öyleyse ayna gibidir.” Sorunuz: Aydınlık küçük bir leke mi, geniş bir alan mı?"]),
  ("İsteğe bağlı puanlama", "Gözlem, kural ve sınama için 1–3 puan; toplam 9 puan."),
  ("Destek", "2. görevde mavi oklar cetvelle uzatılır: Aralarındaki uzaklık hep aynı kalıyorsa paraleldir."),
  ("Zenginleştirme", "Mat bir plastik kapağın yarısını saydam bantla kaplayıp iki yarının yansımasını karşılaştırsınlar."),
  ("Dayanak", "Program FB.6.4.1. Çatalhöyük’te bulunan parlatılmış obsidyen (volkan camı) diskler genellikle ayna sayılır ve yaklaşık MÖ 6000’e tarihlenir; bazı araştırmacılar kullanım amacını tartışır. Taş önce sert taşa sürtülür, sonra ince malzemeyle parlatılır. 2. görevdeki yüzeyler model çizimdir."),
 ])
