SON = " Horizontal 16:9. Clean flat vector-style educational illustration, soft natural colors, crisp outlines. No text, no letters, no numbers, no watermark. Do NOT draw any empty box, frame or blank band; the picture fills the whole width."
G = [("Merkür", .38, "#a9a29a"), ("Venüs", .95, "#e5c07b"), ("Dünya", 1, "#4a90c2"), ("Mars", .53, "#c8643c"), ("Jüpiter", 11.2, "#d9b08c"), ("Satürn", 9.4, "#e8d3a0"), ("Uranüs", 4, "#a5d8dd"), ("Neptün", 3.9, "#4f74c9")]
XX = [52, 100, 150, 200, 298, 464, 580, 650]
def seri():
    s = '<svg viewBox="0 0 700 176" width="180mm"><path d="M0 8Q22 78 0 148Z" fill="#f6b93b" stroke="#c77d0a" stroke-width="2"/><text x="12" y="20" font-size="13">Güneş</text>'
    for i, ((a, c, r), x) in enumerate(zip(G, XX)):
        q = c * 6
        if a == "Satürn": s += f'<ellipse cx="{x}" cy="78" rx="{q*1.45:.0f}" ry="14" fill="none" stroke="#b79b5a" stroke-width="5"/>'
        s += f'<circle cx="{x}" cy="78" r="{q:.1f}" fill="{r}" stroke="#555" stroke-width="1"/>'
        if a == "Satürn": s += f'<path d="M{x-q*1.45:.0f} 78a{q*1.45:.0f} 14 0 0 0 {q*2.9:.0f} 0" fill="none" stroke="#b79b5a" stroke-width="5"/>'
        if a == "Jüpiter": s += f'<path d="M{x-62} 54h124M{x-66} 72h132M{x-65} 92h130M{x-58} 110h116" stroke="#a97848" stroke-width="4"/>'
        s += f'<text x="{x}" y="168" font-size="13" text-anchor="middle">{a}</text>'
    return s + '</svg>'
def st(a, c, z, h, u): return [f"<b>{a}</b>", ("?", c), z, h, u]
E = dict(
 kod="FB.6.1.1", sinif=6, tur="Yapılandırma (konu sırasında)", baslik="Satürn’e Neden İnilemez?", bicim="Grup çalışması (3–4 kişi)", sure="35 dakika",
 kazanim="Güneş sistemindeki gezegenleri niteliklerine göre sınıflandırabilme",
 amac="Gezegenlerin özelliklerini karşılaştırmak, onları gruplara ayırmanın kuralını verilerden kendimiz bulmak.",
 sayfalar=[[
  dict(t="uyaran", gorsel="FB.6.1.1_E2_G1", en=88, metin="<p>Uzay araçları Venüs’e ve Mars’a indi, oradan yer fotoğrafları gönderdi. Cassini aracı ise 13 yıl Satürn’ün çevresinde dolandı. Yakıtı azalınca 2017’de gezegenin bulutlarına daldı ve parçalandı.</p><p>Mühendisler ona hiç iniş ayağı takmamıştı. Bunu unuttukları için mi? Gezegenleri inceleyip kararınızı veriniz.</p>"),
  dict(t="gorev", no=1, tur="Ölç ve tamamla", k="Çizimde gezegenlerin birbirine göre büyüklükleri doğru, uzaklıkları doğru değildir. Dünya’ya bakarak “küçük” ya da “büyük” yazınız.", ciz=seri(),
       tablo=dict(yuk=7.6, gen=["30mm", "", "", "", ""], bas=["Gezegen", "Dünya’dan küçük mü, büyük mü?", "Üstüne inilecek katı yüzey", "Halka", "Uydu"], satir=[
        st("Merkür", "Küçük", "Var", "Yok", "Yok"), st("Venüs", "Küçük (az farkla)", "Var", "Yok", "Yok"), ["<b>Dünya</b>", ("o", "–"), "Var", "Yok", "Var"], st("Mars", "Küçük", "Var", "Yok", "Var"),
        st("Jüpiter", "Büyük", "Yok", "Var", "Var"), st("Satürn", "Büyük", "Yok", "Var", "Var"), st("Uranüs", "Büyük", "Yok", "Var", "Var"), st("Neptün", "Büyük", "Yok", "Var", "Var")])),
  dict(t="gorev", no=2, tur="Üç kez ayır", k="Gezegenleri her satırda yalnız yazılan ölçüte göre iki takıma ayırınız.",
       tablo=dict(yuk=11.5, gen=["40mm", "", ""], bas=["Ölçüt", "Var", "Yok"], satir=[
        ["Katı yüzeyi var mı?", ("?", "Merkür, Venüs, Dünya, Mars"), ("?", "Jüpiter, Satürn, Uranüs, Neptün")], ["Halkası var mı?", ("?", "Jüpiter, Satürn, Uranüs, Neptün"), ("?", "Merkür, Venüs, Dünya, Mars")], ["Uydusu var mı?", ("?", "Dünya, Mars, Jüpiter, Satürn, Uranüs, Neptün"), ("?", "Merkür, Venüs")]])),
 ],[
  dict(t="gorev", no=3, tur="Örüntüyü yakala", k="Hangi iki ölçüt aynı takımları verdi? Hangi ölçüt bu takımları bozdu? Bozan gezegenlerin adını yazınız.", satir=3,
       cev="Katı yüzey ve halka ölçütleri aynı takımları verdi. Uydu ölçütü bozdu: Dünya ve Mars’ın katı yüzeyi var, halkası yok ama uydusu var."),
  dict(t="gorev", no=4, tur="Kuralını yaz, takımlara ad ver", k="Her takımın ortak özelliklerini yazınız. Sonra takıma özelliğini anlatan bir ad bulunuz.",
       tablo=dict(yuk=11, gen=["40mm", "", ""], bas=["", "Merkür’ün takımı", "Jüpiter’in takımı"], satir=[
        ["Ortak özellikleri", ("?", "Katı yüzeyli, küçük, halkasız, Güneş’e yakın"), ("?", "Katı yüzeyi yok, büyük, halkalı, uydulu, Güneş’e uzak")], ["Bizim verdiğimiz ad", ("?", "Örnek: Kayalık gezegenler"), ("?", "Örnek: Bulut devleri")], ["Bilimdeki adı<br>(birlikte yazılacak)", ("?", "Karasal gezegenler"), ("?", "Gazsal gezegenler")]])),
  dict(t="gorev", no=5, tur="Kuralını sına", k="Gökbilimciler başka yıldızların çevresinde de gezegenler buluyor. İki yeni gezegeni takımlara yerleştiriniz, nedenini yazınız.",
       tablo=dict(yuk=14, gen=["70mm", "36mm", ""], bas=["Yeni gezegen", "Hangi takım?", "Neden?"], satir=[
        ["<b>X:</b> Çapı Dünya’nın 10 katı. Kalın gaz katmanları var, katı yüzeyi yok.", ("?", "Gazsal (Jüpiter’in takımı)"), ("?", "Katı yüzeyi yok ve çok büyük.")],
        ["<b>Y:</b> Çapı Dünya’nın 1,5 katı. Yüzeyi kayalık. Halkası yok.", ("?", "Karasal (Merkür’ün takımı)"), ("?", "Dünya’dan büyük olsa da yüzeyi katı. Büyüklük tek başına yetmez, yapısına bakılır.")]])),
  dict(t="gorev", no=6, tur="Aracını tasarla", k="Grubun yarısı Mars’a, yarısı Neptün’e gidecek bir araç çizsin. Her aracın gezegene uygun iki parçasını okla gösteriniz.", kutu=50, kutu_gizle=1, zemin='<svg viewBox="0 0 400 120" preserveAspectRatio="none"><path d="M200 0V120" stroke="#bbb" vector-effect="non-scaling-stroke"/></svg><div style="position:absolute;top:1mm;left:2mm;color:#0b5e44;font-weight:700;font-size:9.4pt">Mars aracı</div><div style="position:absolute;top:1mm;left:51.5%;color:#0b5e44;font-weight:700;font-size:9.4pt">Neptün aracı</div>',
       cev="Örnek, Mars: iniş ayakları ve kayalık yüzeyde giden tekerlek. Örnek, Neptün: iniş ayağı yok; çevresinde dolanırken fotoğraf çeken kamera, halkaya çarpmaya karşı kalkan."),
  dict(t="gorev", no=7, tur="Soruya dön", k="Mühendisler Cassini’ye iniş ayağı takmayı unutmuş muydu? Tablodan bir bilgi kullanarak yanıtlayınız.", satir=2,
       cev="Hayır. Satürn’ün üstüne inilecek katı yüzeyi yoktur, gazsal bir gezegendir. İniş ayağı işe yaramazdı."),
 ]],
 istem={"FB.6.1.1_E2_G1": "One wide space scene split by nature into two worlds. LEFT half: the reddish rocky ground of Mars with scattered stones and a small crater; a small white lander stands firmly on three legs on the solid ground, its legs clearly visible. RIGHT half: the giant pale-yellow planet Saturn with its wide rings fills the background; in front of it a gold spacecraft with one large round white dish antenna and NO legs dives nose-down into thick swirling yellow clouds, glowing orange at the edges, with no ground visible anywhere below. Dark starry sky connects both halves." + SON},
 ogretmen=[
  ("Süreç bileşenleri", "a) nitelikleri belirler: 1. görev. b) ayrıştırır: 2. görev. c) gruplandırır: 2–4. görevler. ç) etiketler: 4 ve 5. görev."),
  ("Uygulama", ["10 dk: Metin ve 1. görev.", "10 dk: 2 ve 3. görev. Önce herkes kendi yazar, sonra grup karşılaştırır.", "15 dk: 4–7. görevler. Takım adları okunduktan sonra “karasal” ve “gazsal” adlarını siz söyleyiniz; 4. görevin son satırı o zaman dolar."]),
  ("Dikkat", ["“Karasal” ve “gazsal” sözcüklerini 4. görevden önce kullanmayınız.", "Uydu sayısı istenmez. Jüpiter, Uranüs ve Neptün’ün halkaları soluktur, çizimde gösterilmemiştir; veri tabloda vardır."]),
  ("Kabul edilen farklı yanıtlar", ["3. görev: “Büyüklük de aynı takımları verdi.” yanıtı doğrudur (Dünya küçük takımda kalır).", "4. görev: Özelliği anlatan her ad olur. “İyi gezegenler” gibi ölçütsüz ad geri çevrilir.", "6. görev: Neptün aracı için balon, yörünge aracı ya da daldırılan sonda kabul edilir."]),
  ("Olası yanılgılar ve sorulacak soru", ["“Yalnız Satürn’ün halkası vardır.” Sorunuz: Tabloda halka sütununda kaç tane “var” gördün?", "“Bütün gezegenlerin uydusu vardır.” Sorunuz: Merkür ve Venüs satırında ne yazıyor?", "“Gezegen büyükse mutlaka gazsaldır.” Sorunuz: Y gezegeninin yüzeyi neden yapılmış?"]),
  ("İsteğe bağlı puanlama", "Ayırma, kuralı yazma, sınama için 1–3 puan. Toplam 9 puan."),
  ("Destek", "Sekiz gezegen adını küçük kâğıtlara yazdırınız; 2. görevde kâğıtları iki yığına ayırsınlar."),
  ("Zenginleştirme", "Güneş’e yakınlık sırasını da ölçüt yapsınlar: İlk dört ile son dört hangi takıma denk geliyor? Aralarında ne var? (Asteroit kuşağı)"),
  ("Dayanak", "Program FB.6.1.1. Cassini 2004–2017 arasında Satürn’ü inceledi, 15 Eylül 2017’de atmosferinde yok oldu (NASA). Çaplar Dünya = 1 alınarak: Merkür 0,38; Venüs 0,95; Mars 0,53; Jüpiter 11,2; Satürn 9,4; Uranüs 4,0; Neptün 3,9. X ve Y kurgudur."),
 ])
