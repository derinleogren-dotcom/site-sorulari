R = {"H": (10, "#ffffff", "#222"), "O": (13, "#e4573d", "#fff"), "C": (13, "#4a4a4a", "#fff"), "N": (13, "#3f6fc4", "#fff"), "Cl": (14, "#7dbb4a", "#111")}
def at(x, y, e):
    r, f, t = R[e]; return f'<circle cx="{x}" cy="{y}" r="{r}" fill="{f}" stroke="#333" stroke-width="1.3"/><text x="{x}" y="{y+4.2}" font-size="12" font-weight="700" fill="{t}" text-anchor="middle">{e}</text>'
def mol(x, y, m):
    P = {"H2": [(-9, 0, "H"), (9, 0, "H")], "O2": [(-12, 0, "O"), (12, 0, "O")], "N2": [(-12, 0, "N"), (12, 0, "N")], "C": [(0, 0, "C")], "Cl2": [(-13, 0, "Cl"), (13, 0, "Cl")], "HCl": [(-12, 0, "H"), (10, 0, "Cl")],
     "H2O": [(-15, 9, "H"), (15, 9, "H"), (0, -3, "O")], "CO2": [(-22, 0, "O"), (22, 0, "O"), (0, 0, "C")], "NH3": [(-18, 8, "H"), (18, 8, "H"), (0, 17, "H"), (0, -4, "N")], "CH4": [(-19, 0, "H"), (19, 0, "H"), (0, -19, "H"), (0, 19, "H"), (0, 0, "C")]}
    return "".join(at(x + a, y + b, e) for a, b, e in P[m])
def kutu(x, y, w, h, ic, ad=""):
    return f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="7" fill="#f6faf8" stroke="#9cc4b5"/>' + "".join(mol(x + a, y + b, m) for a, b, m in ic) + (f'<text x="{x+w/2}" y="{y+h+14}" font-size="12" text-anchor="middle">{ad}</text>' if ad else "")
def ok(x, y): return f'<path d="M{x} {y}h18m-7-6l7 6-7 6" fill="none" stroke="#c01f1f" stroke-width="2.6"/>'
def harf(x, y, h): return f'<text x="{x}" y="{y}" font-size="16" font-weight="800" fill="#0b5e44">{h}</text>'
MODEL = '<svg viewBox="0 0 690 212" width="178mm">' + harf(2, 45, "A") + kutu(20, 5, 128, 74, [(26, 20, "H2"), (26, 54, "H2"), (88, 37, "O2")], "Hidrojen + oksijen") + ok(154, 42) + kutu(180, 5, 122, 74, [(32, 38, "H2O"), (88, 38, "H2O")], "Su") \
 + harf(368, 45, "B") + kutu(386, 5, 128, 74, [(28, 37, "C"), (88, 37, "O2")], "Karbon + oksijen") + ok(520, 42) + kutu(546, 5, 122, 74, [(61, 37, "CO2")], "Karbondioksit") \
 + harf(2, 158, "C") + kutu(20, 112, 128, 80, [(32, 40, "N2"), (96, 15, "H2"), (96, 40, "H2"), (96, 65, "H2")], "Azot + hidrojen") + ok(154, 152) + kutu(180, 112, 122, 80, [(30, 34, "NH3"), (92, 34, "NH3")], "Amonyak") \
 + harf(326, 158, "D") + kutu(343, 112, 172, 80, [(39, 40, "CO2"), (102, 25, "H2"), (102, 55, "H2"), (147, 25, "H2"), (147, 55, "H2")], "Karbondioksit + hidrojen") + ok(521, 152) + kutu(546, 112, 142, 80, [(34, 40, "CH4"), (106, 21, "H2O"), (106, 58, "H2O")], "Metan + su") + "</svg>"
METAN = '<svg viewBox="0 0 640 112" width="166mm">' + kutu(4, 5, 190, 84, [(38, 42, "CH4"), (128, 22, "O2"), (128, 60, "O2")], "Metan + oksijen") + ok(208, 48) + '<rect x="244" y="5" width="390" height="84" rx="7" fill="#fff" stroke="#888" stroke-dasharray="5 4"/><text x="439" y="105" font-size="12" text-anchor="middle">Ürünler: karbondioksit + su</text></svg>'
HATA = '<svg viewBox="0 0 640 72" width="166mm">' + kutu(4, 4, 190, 48, [(46, 24, "H2"), (132, 24, "Cl2")], "Hidrojen + klor") + ok(208, 28) + kutu(244, 4, 130, 48, [(65, 24, "HCl")], "Hidrojen klorür") + "</svg>"
E = dict(
 kod="F.8.4.3.1", sinif=8, tur="Yapılandırma (konu sırasında)", baslik="Uzayda Su Nasıl Üretilir?", bicim="Grup çalışması (3–4 kişi)", sure="35 dakika",
 kazanim="Bileşiklerin kimyasal tepkime sonucunda oluştuğunu bilir.",
 amac="Tepkime modellerindeki atomları sayarak bileşiklerin nasıl oluştuğunu ve bu sırada neyin korunduğunu bulmak.",
 sayfalar=[[
  dict(t="uyaran", gorsel="F.8.4.3.1_E2_G1", en=76, metin="<p>Uluslararası Uzay İstasyonu’na su taşımak çok pahalıdır. Bu yüzden istasyonda, astronotların soluğundaki karbondioksiti hidrojen gazıyla tepkimeye sokan bir düzenek kullanılmıştır. Resimdeki düzeneğe iki gaz girer; bir borudan su, öteki borudan metan gazı çıkar.</p><p>Suyun hiç bulunmadığı bir yerde su nereden gelir?</p>"),
  dict(t="gorev", no=1, tur="Kopar ve yeniden kur", k="A tepkimesinin girenlerini kâğıt pullarla masada kurunuz. Aynı pullarla ürünleri yapıp hangi bağları kopardığınızı, hangilerini kurduğunuzu yazınız.", ciz=MODEL, satir=2,
       cev="İki hidrojen molekülünün ve bir oksijen molekülünün atomları arasındaki bağlar koptu. Her oksijen atomu iki hidrojen atomuna bağlandı, iki su molekülü oluştu. Pul eklenmedi, pul artmadı."),
  dict(t="gorev", no=2, tur="Say ve karşılaştır", k="B, C ve D modellerindeki atomları sayıp tabloyu tamamlayınız. A satırı örnektir.",
       tablo=dict(yuk=14, gen=["9mm","","","26mm","30mm","30mm"], bas=["", "Girenlerdeki atomlar", "Ürünlerdeki atomlar", "Tanecik sayısı<br>önce → sonra", "Girenlerin<br>kütlesi", "Ürünlerin<br>kütlesi"], satir=[
        ["<b>A</b>", ("o", "4 H, 2 O"), ("o", "4 H, 2 O"), ("o", "3 → 2"), "4 g + 32 g", "36 g"],
        ["<b>B</b>", ("?", "1 C, 2 O"), ("?", "1 C, 2 O"), ("?", "2 → 1"), "12 g + 32 g", "44 g"],
        ["<b>C</b>", ("?", "2 N, 6 H"), ("?", "2 N, 6 H"), ("?", "4 → 2"), "28 g + 6 g", "34 g"],
        ["<b>D</b>", ("?", "1 C, 2 O, 8 H"), ("?", "1 C, 2 O, 8 H"), ("?", "5 → 3"), "44 g + 8 g", "16 g + 36 g"]])),
 ],[
  dict(t="gorev", no=3, tur="Maddeleri ayır", k="Dört modeldeki maddeleri adlarıyla yerleştiriniz. Bileşiklerin yanına hangi tepkimenin ürünü olduklarını harfle ekleyiniz.",
       tablo=dict(yuk=15, gen=["42%","58%"], bas=["Element (tek tür atom)", "Bileşik (farklı tür atomlar bağlı)"], satir=[[("?", "Hidrojen, oksijen, karbon, azot"), ("?", "Su (A, D), karbondioksit (B), amonyak (C), metan (D)")]])),
  dict(t="gorev", no=4, tur="Kuralını yaz", k="Dört tepkimede ortak olanı bulunuz. “Bir bileşik oluşurken …” diye başlayan, <b>değişenleri</b> ve <b>değişmeyenleri</b> anlatan bir kural yazınız.", satir=4,
       cev="Bir bileşik oluşurken girenlerin atomları arasındaki bağlar kopar, atomlar yeni bağlarla başka biçimde birleşir ve yeni bir madde ortaya çıkar. Atomların türü, sayısı ve toplam kütle değişmez. Tanecik (molekül) sayısı değişebilir."),
  dict(t="gorev", no=5, tur="Kuralını sına: eksik ürün", k="Metan yanınca yalnız karbondioksit ve su oluşur. Kuralınızı kullanarak ürün moleküllerini kutuya çiziniz.", ciz=METAN,
       cev="1 karbondioksit ve 2 su molekülü çizilir. Girenlerde 1 C, 4 H, 4 O vardır; üründe de 1 C, 4 H, 4 O olmalıdır."),
  dict(t="gorev", no=6, tur="Kuralını sına: hatalı model", k="Aşağıdaki model bir ders videosunda kullanılmış. Modeldeki hatayı bulup nasıl düzeltileceğini yazınız.", ciz=HATA, satir=2,
       cev="Girenlerde 2 H ve 2 Cl atomu varken üründe yalnız 1 H ve 1 Cl vardır; atomlar yok olamaz. Üründe iki hidrojen klorür molekülü çizilmelidir."),
  dict(t="gorev", no=7, tur="Olaya dön", k="İstasyondaki düzenek D tepkimesini kullanır. Hidrojen atomlarının hepsi neden suya geçmez? Modeldeki sayıları kullanarak açıklayınız.", satir=2,
       cev="Girenlerdeki 8 hidrojen atomunun 4’ü iki su molekülünde, 4’ü bir metan molekülünde yer alır. Metan dışarı atılınca bu 4 hidrojen atomu da istasyondan çıkmış olur."),
  dict(t="gorev", no=8, tur="Çıkış sorusu", k="Başta sorulan soruyu yanıtlayınız: Suyun hiç bulunmadığı yerde su nereden geldi?", satir=2,
       cev="Su, var olan maddelerin atomlarından geldi: Oksijen atomları karbondioksitten, hidrojen atomları hidrojen gazından. Atomlar tepkimede yeniden bağlanarak su bileşiğini oluşturdu."),
 ]],
 ogretmen=[
  ("Uygulama", ["5 dk: Metin okunur, 1. görev pullarla yapılır.", "10 dk: 2 ve 3. görev grupça.", "7 dk: 4. görevde önce herkes kendi cümlesini yazar, sonra grup uzlaşır.", "13 dk: 5–8. görevler; 8. görev bireysel çıkış yanıtıdır."]),
  ("Hazırlık", "Grup başına 8 küçük beyaz (H), 2 büyük kırmızı (O), 1 siyah (C), 2 mavi (N) kâğıt pul ya da düğme. İsteyen grup D tepkimesini de pullarla kurar."),
  ("Dikkat", "Kural öğrenciye baştan verilmez. Tepkime denklemi yazdırılmaz; model, atom sayma ve kütle toplamı yeterlidir. B modelinde karbon katıdır, tek atomla gösterilmiştir."),
  ("Kabul edilen farklı yanıtlar", ["4. görevde “kütle korunur” yerine “girenlerin toplamı ürünlerin toplamına eşittir” denebilir.", "5. görevde moleküllerin yeri ve yönü önemsizdir, atom sayısı ve bağlanma önemlidir."]),
  ("Olası yanılgılar ve sorulacak soru", ["“Molekül sayısı azaldıysa madde de azalmıştır.” Sorunuz: A’da molekül sayısı 3’ten 2’ye indi, kütle neden 36 g kaldı?", "“Su, hidrojen ve oksijenin karışımıdır.” Sorunuz: Ürün kutusunda hidrojen ya da oksijen molekülü görüyor musun?", "“Bileşik yalnız iki elementten doğrudan oluşur.” Sorunuz: D’de girenlerden biri zaten bileşik değil mi?"]),
  ("İsteğe bağlı puanlama", "Sayma ve ayırma, kuralı yazma, sınama için 1–3 puan; toplam 9 puan."),
  ("Destek", "Modellerde aynı tür atomları aynı renk kalemle işaretletip sonra saydırınız."),
  ("Zenginleştirme", "44 g karbondioksit ile 8 g hidrojenden 36 g su çıkıyor. 88 g karbondioksit için kaç gram hidrojen gerekir, kaç gram su oluşur? (16 g hidrojen, 72 g su)"),
  ("Dayanak", "Program F.8.4.3.1. Uzay istasyonundaki karbondioksit–hidrojen düzeneği (Sabatier tepkimesi) ve metanın dışarı atılması NASA teknik raporlarında geçer. Kütleler atom kütleleri tam sayıya yuvarlanarak hesaplanmıştır."),
 ])
E["istem"] = {"F.8.4.3.1_E2_G1": "Inside a space station module, one astronaut in a blue flight suit floats on the right side and looks at a round wobbling ball of clear water floating in front of the face. In the center a compact metal machine is fixed to the wall. On the LEFT exactly two gas tanks, one grey and one white, each connected to the machine with its own pipe. From the machine exactly two pipes leave: one blue pipe goes to a transparent bag half full of water on the right, one orange pipe goes up and through the station wall to the outside. A round window shows the Earth. Horizontal 16:9. Clean flat vector-style educational illustration, soft natural colors, crisp outlines. No text, no letters, no numbers, no watermark. Do NOT draw any empty box, frame or blank band; the picture fills the whole width."}
