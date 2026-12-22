def cetvel(ek="", h=74, y=30):
    s = f'<svg viewBox="0 0 680 {h}" width="178mm">' + ek + f'<path d="M25 {y}H655" stroke="#333" stroke-width="2.5"/>'
    for i in range(0, 29): s += f'<path d="M{25+i*22.5} {y-(9 if i%2==0 else 5)}v{18 if i%2==0 else 10}" stroke="#333" stroke-width="{1.6 if i%2==0 else 1}"/>'
    return s + "".join(f'<text x="{25+i*45}" y="{y+25}" font-size="13" text-anchor="middle">{i}</text>' for i in range(15)) + "</svg>"
def cubuk(ph):
    a, b = (14 - ph) * 9, ph * 9
    return f'<svg viewBox="0 0 170 38" style="width:44mm;display:block;margin:auto"><text x="2" y="14" font-size="12">H⁺</text><rect x="30" y="4" width="{a:.0f}" height="12" fill="#d9455f"/><text x="2" y="33" font-size="12">OH⁻</text><rect x="30" y="23" width="{b:.0f}" height="12" fill="#4b74c9"/></svg>'
S = [("K", "Kawah Ijen krater gölü, Endonezya", 0.2, "H⁺", "Asit"), ("L", "Río Tinto ırmağı, İspanya", 2.3, "H⁺", "Asit"), ("M", "Temiz havada yağan yağmur", 5.6, "H⁺", "Asit"), ("N", "Arı su", 7.0, "Eşit", "Nötr"), ("P", "Deniz suyu", 8.1, "OH⁻", "Baz"), ("R", "Van Gölü", 9.7, "OH⁻", "Baz")]
SATIR = [[f"<b>{a}</b>", b, f"{c:.1f}".replace(".", ","), cubuk(c), (("o" if a == "K" else "?"), d), (("o" if a == "K" else "?"), e)] for a, b, c, d, e in S]
E = dict(
 kod="F.8.4.4.4", sinif=8, tur="Yapılandırma (konu sırasında)", baslik="Aynı Mavi, Bambaşka İki Göl", bicim="İkili çalışma", sure="30 dakika",
 kazanim="Maddelerin asitlik ve bazlık durumlarına ilişkin pH değerlerini kullanarak çıkarımda bulunur.",
 amac="Dünyanın farklı sularının pH değerlerini karşılaştırıp pH cetvelinin nasıl okunduğunu kendimiz bulmak.",
 sayfalar=[[
  dict(t="uyaran", gorsel="F.8.4.4.4_E2_G1", en=88, metin="<p>Soldaki göl Endonezya’daki bir yanardağın kraterinde, sağdaki ülkemizde: Van Gölü. İkisi de turkuaz görünür. Van Gölü’nde inci kefali yaşar, insanlar yüzer. Krater gölünde balık yoktur, suyuna dokunmak bile tehlikelidir.</p><p>İki göl arasındaki fark renkten değil, <b>pH</b> denen bir ölçümden anlaşılır.</p>"),
  dict(t="gorev", no=1, tur="Verileri oku", k="Çubuklar sudaki H⁺ ve OH⁻ iyonlarını temsilî olarak karşılaştırır. K satırını örnek alarak son iki sütunu doldurunuz.",
       tablo=dict(yuk=15.5, gen=["8mm","","13mm","50mm","22mm","26mm"], bas=["", "Su örneği", "pH", "İyonlar (temsilî)", "Fazla olan iyon", "Asit, baz ya da nötr"], satir=SATIR)),
  dict(t="gorev", no=2, tur="Cetvele yerleştir", k="Altı su örneğinin harfini pH cetvelinde yerine yazınız. Sonra asitlerin bulunduğu bölümü kırmızıya, bazların bulunduğu bölümü maviye boyayınız.", ciz=cetvel(h=118, y=66),
       cev="K 0’ın hemen sağında, L 2 ile 2,5 arasında, M 5,5’in biraz sağında, N 7’de, P 8’in biraz sağında, R 9,5 ile 10 arasındadır. 0–7 arası kırmızı, 7–14 arası mavi boyanır; 7 boyanmaz."),
 ],[
  dict(t="gorev", no=3, tur="Kuralını yaz", k="Cetvele ve çubuklara bakarak bir pH kuralı yazınız. Kuralınız hem <b>7’nin anlamını</b> hem de <b>7’den uzaklaştıkça</b> neyin değiştiğini anlatsın.", satir=4,
       cev="pH 7 nötrdür; H⁺ ile OH⁻ eşittir. pH 7’den küçükse madde asittir ve pH küçüldükçe asitlik artar. pH 7’den büyükse madde bazdır ve pH büyüdükçe bazlık artar."),
  dict(t="gorev", no=4, tur="Kuralını sına", k="Üç yeni su daha var. Yalnız kuralınızı kullanarak boş kutuları doldurunuz.",
       tablo=dict(yuk=13, gen=["58mm","32mm","",""], bas=["Yeni su", "Asit mi, baz mı?", "Karşılaştır", "Hangisi daha güçlü?"], satir=[
        ["<b>S:</b> Natron Gölü, Tanzanya, pH 10,5", ("?", "Baz"), "R ile (Van Gölü)", ("?", "S daha bazik")],
        ["<b>T:</b> Eski bir madenden sızan su, pH 4,0", ("?", "Asit"), "L ile (Río Tinto)", ("?", "L daha asidik")],
        ["<b>U:</b> Bir dağ deresi, pH 7,4", ("?", "Baz (7’ye çok yakın)"), "P ile (deniz suyu)", ("?", "P daha bazik")]])),
  dict(t="gorev", no=5, tur="Aralığı işaretle, karar ver", k="Alabalık, pH’ı 6,5 ile 8,0 arasında olan sularda iyi gelişir. Bu aralığı cetvelde tarayınız ve K’den U’ya dokuz sudan pH’ı uygun olanları yazınız.", ciz=cetvel(h=66, y=26), satir=2,
       cev="6,5–8,0 arası taranır. Uygun olanlar: N (7,0) ve U (7,4). P (8,1) sınırın biraz üstündedir. pH tek koşul değildir; oksijen, sıcaklık ve tuzluluk da önemlidir."),
  dict(t="gorev", no=6, tur="Yanlışı düzelt", k="Bir gezgin krater gölü için şöyle yazmış: “pH’ı 0,2. Neredeyse sıfır, demek ki içinde asit yok gibi.” Gezginin yanılgısını düzeltiniz.", satir=3,
       cev="pH’ın sıfıra yakın olması asidin az değil, çok fazla olduğunu gösterir. Çubukta da H⁺ en uzun, OH⁻ yok denecek kadar azdır. Asitliği olmayan nötr suyun pH’ı 0 değil, 7’dir."),
  dict(t="gorev", no=7, tur="Çıkış sorusu", k="Río Tinto, Atlas Okyanusu’na dökülür. Irmağın suyu denizle karıştıkça pH’ı hangi yönde değişir? Gerekçesini yazınız.", satir=3,
       cev="pH’ı 2,3’ten yukarı doğru yükselir. Deniz suyu baziktir (8,1); OH⁻ iyonları ırmağın H⁺ iyonlarının bir bölümünü giderir, ırmak suyu da seyrelir. Asitlik azalır."),
 ]],
 ogretmen=[
  ("Uygulama", ["5 dk: Metin ve görsel. “İki göle bakarak hangisi tehlikeli, anlayabilir miydiniz?” diye sorunuz.", "10 dk: 1 ve 2. görev ikili yapılır.", "7 dk: 3. görevde önce herkes kendi cümlesini yazar, sonra ikili uzlaşır.", "8 dk: 4–7. görev; 7. görev bireysel çıkış yanıtıdır."]),
  ("Dikkat", "Kural baştan söylenmez. Çubuklar gerçek oranı göstermez; pH’taki 1 birimlik farkın iyon sayısında çok büyük fark olduğu istenirse sözle belirtilir, hesap yaptırılmaz."),
  ("Kabul edilen farklı yanıtlar", ["3. görevde “0’a yaklaştıkça asit güçlenir, 14’e yaklaştıkça baz güçlenir” yeterlidir.", "4. görevde U için “nötre çok yakın baz” ya da “zayıf baz” kabul edilir.", "7. görevde “nötre yaklaşır” doğrudur; deniz suyunun payı arttıkça 7’yi geçip 8’e yaklaşabileceği eklenebilir."]),
  ("Olası yanılgılar ve sorulacak soru", ["“pH büyüdükçe asitlik artar.” Sorunuz: K’nin mi, M’nin mi H⁺ çubuğu daha uzun?", "“Bazik su canlı için zararsızdır.” Sorunuz: Natron Gölü’nde neden pek az canlı türü yaşar?", "“Yağmurun pH’ı 5,6 ise her yağmur zararlıdır.” Sorunuz: 5,6 ile 4,0 cetvelde nerede duruyor?"]),
  ("İsteğe bağlı puanlama", "Cetvele yerleştirme, kuralı yazma, sınama için 1–3 puan; toplam 9 puan."),
  ("Destek", "Cetvelin altına 7’den sola “asit”, sağa “baz” okları çizdiriniz; ondalık sayılar için yarım çizgileri birlikte okuyunuz."),
  ("Zenginleştirme", "İnci kefali Van Gölü’nde yaşar, yumurtlamak için derelere girer. Dere ile gölün pH’ını düşünerek bu göçün neden zorunlu olabileceğini araştırsınlar."),
  ("Dayanak", "Program F.8.4.4.4. pH değerleri yayımlanmış ölçümlerden alınmış yaklaşık değerlerdir: Kawah Ijen 0,1–0,3; Río Tinto ortalama 2,3; Van Gölü 9,7–9,9; Natron Gölü 9–10,5. T ve U suları kurgudur. Alabalık için 6,5–8,0 en uygun aralıktır, daha geniş aralığa bir süre dayanabilir."),
 ])
E["istem"] = {"F.8.4.4.4_E2_G1": "One wide picture divided in the middle by a thin vertical line into two landscape scenes seen from above at a slant. LEFT: a round volcanic crater with bare grey-yellow rocky walls, no plants at all, white smoke rising from one side of the shore, filled with an opaque turquoise lake, no animals. RIGHT: a very large open lake of the same turquoise color, green grassy shore, a snow-capped mountain far behind, exactly three silver slender fish jumping near the shore, two people swimming. Horizontal 16:9. Clean flat vector-style educational illustration, soft natural colors, crisp outlines. No text, no letters, no numbers, no watermark. Do NOT draw any empty box, frame or blank band; the picture fills the whole width."}
