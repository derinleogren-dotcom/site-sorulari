SON = " Clean flat vector-style educational illustration, soft natural colors, crisp outlines. No text, no letters, no numbers, no watermark. Do NOT draw any empty box, frame or blank band; the picture fills the whole width."
def ptablo():
    P = [["H"]+[""]*16+["He"], ["Li","Be"]+[""]*10+["B","C","N","O","F","Ne"], ["Na","Mg"]+[""]*10+["Al","Si","P","S","Cl","Ar"], "K Ca Sc Ti V Cr Mn Fe Co Ni Cu Zn Ga Ge As Se Br Kr".split()]
    s, n = '<svg viewBox="0 0 690 176" width="182mm"><g text-anchor="middle">', 0
    for g in range(18): s += f'<text x="{45+g*36}" y="{12}" font-size="11.5" fill="#0b5e44" font-weight="700">{g+1}</text>'
    for r in range(4):
        s += f'<text x="13" y="{42+r*39}" font-size="12.5" fill="#0b5e44" font-weight="700">{r+1}</text>'
        for g in range(18):
            if P[r][g]:
                n += 1; x, y = 27 + g * 36, 17 + r * 39
                s += f'<rect x="{x}" y="{y}" width="36" height="39" fill="#fff" stroke="#555"/><text x="{x+18}" y="{y+28}" font-size="16" font-weight="700">{P[r][g]}</text><text x="{x+4}" y="{y+12}" font-size="11" text-anchor="start" fill="#555">{n}</text>'
    return s + '</g></svg>'
E = dict(
 kod="F.8.4.1.2", sinif=8, tur="Pekiştirme (konu bitince)", baslik="Telefonun Kilidini Elementler Açıyor", bicim="Bireysel çalışma", sure="15 dakika",
 kazanim="Elementleri periyodik tablo üzerinde metal, yarımetal ve ametal olarak sınıflandırır.",
 amac="Elementleri periyodik tablodaki yerlerine bakarak metal, yarımetal, ametal ve soygaz olarak sınıflandırmak.",
 istem={"F.8.4.1.2_E3_G1": "A phone repair workbench in the evening, seen from slightly above at an angle. In the centre a smartphone lies opened like a book: on one side its black glass screen with a simple padlock icon glowing, on the other side its aluminium frame with a silver rectangular battery, a small dark square chip, thin orange copper coils and tiny gold-coloured contacts clearly visible. A repairer's two hands hold tweezers above the chip. Beside the phone stand four small empty open sorting trays in four different colours: blue, green, yellow and pink. In the window behind, a tube light sign shaped like a simple phone outline glows orange-red." + SON},
 sayfalar=[[
  dict(t="uyaran", gorsel="F.8.4.1.2_E3_G1", en=60, metin="<p>Tamirci Ozan, kapanmış bir telefonu açıyor. Pilinde lityum, bobininde bakır, çipinde silisyum var. Dükkânın kırmızı tabelasında ise neon parlıyor. Telefonun sahibi Ece şifresini unutmuş ama hatırlatma notu elementlerden oluşuyor.</p>"),
  dict(t="gorev", no=1, tur="Haritayı boya", k="İlk dört periyodu dört renge boyayınız: metal, yarımetal, ametal, soygaz. Önce renk anahtarını doldurunuz.", ciz=ptablo() + "<div style='display:grid;grid-template-columns:repeat(4,1fr);gap:3mm;margin-top:1.5mm;font-weight:600'>" + "".join(f"<div><span style='display:inline-block;width:9mm;height:5mm;border:.3mm solid #555;vertical-align:middle'></span> {a}</div>" for a in ("Metal", "Yarımetal", "Ametal", "Soygaz")) + "</div>",
       cev="Yarımetal: B, Si, Ge, As. Soygaz: He, Ne, Ar, Kr. Ametal: H, C, N, O, F, P, S, Cl, Se, Br. Kalan 18 element metaldir."),
  dict(t="gorev", no=2, tur="Şifreyi çöz", k="Ece’nin notundaki adreslere gidip tabloyu doldurunuz. Şifre: ……………………<br><span style='font-weight:400'><b>Rakamlar:</b> metal 4 · yarımetal 7 · ametal 2 · soygaz 9 (soldan sağa sırayla)</span>",
       tablo=dict(yuk=6.6, gen=["24mm", "", "", "", "", "", ""], bas=["Adres", "14. grup<br>3. periyot", "11. grup<br>4. periyot", "18. grup<br>4. periyot", "16. grup<br>2. periyot", "15. grup<br>4. periyot", "13. grup<br>3. periyot"], satir=[
        ["<b>Sembol</b>", ("?", "Si"), ("?", "Cu"), ("?", "Kr"), ("?", "O"), ("?", "As"), ("?", "Al")],
        ["<b>Sınıfı</b>", ("?", "Yarımetal"), ("?", "Metal"), ("?", "Soygaz"), ("?", "Ametal"), ("?", "Yarımetal"), ("?", "Metal")],
        ["<b>Rakam</b>", ("?", "7"), ("?", "4"), ("?", "9"), ("?", "2"), ("?", "7"), ("?", "4")]])),
  dict(t="gorev", no=3, tur="Yanlış kutuyu bul", k="Ozan’ın çırağı element kartlarını dört kutuya ayırmış, dördünü yanlış kutuya koymuş. Yanlış kartları bulup gerekçesiyle düzeltiniz.<br><span style='font-weight:400'><b>Metal:</b> Li, Cu, H, Al &nbsp;·&nbsp; <b>Yarımetal:</b> Si, Ge, C &nbsp;·&nbsp; <b>Ametal:</b> P, S, Ne, Cl &nbsp;·&nbsp; <b>Soygaz:</b> He, Ar, F, Kr</span>",
       tablo=dict(yuk=8, gen=["24mm", "32mm", ""], bas=["Yanlış kart", "Doğru kutusu", "Tablodaki yerine göre gerekçem"], satir=[
        [("?", "H"), ("?", "Ametal"), ("?", "1. grupta durur ama ametaldir; bu grubun ayrık elemanıdır.")],
        [("?", "C"), ("?", "Ametal"), ("?", "Yarımetaller basamak çizgisinin yanındadır; C sağ üstteki ametal bölgesindedir.")],
        [("?", "Ne"), ("?", "Soygaz"), ("?", "18. gruptadır.")],
        [("?", "F"), ("?", "Ametal"), ("?", "17. gruptadır, soygazlar 18. gruptadır.")]])),
 ]],
 ogretmen=[
  ("Uygulama", ["6 dk: 1. görev. Boya kalemi yoksa M, Y, A, S harfleri yazılabilir.", "4 dk: 2. görev. Şifre: <b>749274</b>. Yanlış çıkan, boyamasına geri döner.", "5 dk: 3. görev."]),
  ("Yarımetal sınırı", "Yarımetaller B ile Al arasından başlayıp sağ aşağı inen basamak çizgisinin yanındadır. Bütün kaynaklar aynı listeyi vermez; bu sayfada B, Si, Ge, As alınmıştır. Selenyumu yarımetal gösteren bir kaynağa dayanan yanıtı kabul ediniz."),
  ("Soygazlar", "Ametaller arasında ayrı bir ad taşırlar ve 18. grubu oluştururlar. “Soygaz da ametaldir” diyen öğrenci haklıdır; bu etkinlikte en özel adı yazması istenir."),
  ("Olası yanılgılar ve sorulacak soru", ["“1. gruptaki her element metaldir.” Sorunuz: Hidrojen bu grubun neresinde, hangi sınıfta?", "“Tablonun ortası yarımetaldir.” Sorunuz: Bakır ve demir hangi sınıfta?", "“Gaz olan her element soygazdır.” Sorunuz: Oksijen hangi grupta?"]),
  ("Puanlama (isteğe bağlı)", "1. görev 4 (her sınıf 1), 2. görev 6 (her adres 1), 3. görev 4 (her kart 1); toplam 14 puan."),
  ("Destek", "Basamak çizgisini kalın kalemle önceden çiziniz; önce yalnız soygazları boyatınız."),
  ("Zenginleştirme", "Kendi altı haneli şifrelerini adreslerle yazıp arkadaşlarına çözdürsünler; şifrede dört sınıfın da bulunması koşulunu koyunuz."),
  ("Dayanak", "Program F.8.4.1.2; elementlerin özelliklerine girilmez, soygazlar üzerinde durulur. Lityum, bakır ve silisyum gerçekten telefonlarda kullanılır. Ozan, Ece ve şifre kurgudur."),
 ])
