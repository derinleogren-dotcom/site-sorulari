SON = " Clean flat vector-style educational illustration, soft natural colors, crisp outlines. No text, no letters, no numbers, no watermark. Do NOT draw any empty box, frame or blank band; the picture fills the whole width."
VERI = [("Kurşun", 1, 25), ("Kalay", 2, 120), ("Çinko", 1, 110), ("Alüminyum", 2, 800), ("Kurşun", 3, 75), ("Kalay", 1, 60), ("Alüminyum", 1, 400), ("Çinko", 3, 330)]
def kartlar():
    s = '<svg viewBox="0 0 720 196" width="186mm"><rect x="1" y="1" width="718" height="194" fill="none" stroke="#888" stroke-dasharray="7 5" stroke-width="1.5"/><path d="M1 98H719M180 1V195M360 1V195M540 1V195" stroke="#888" stroke-dasharray="7 5" stroke-width="1.5"/>'
    for i, (ad, m, q) in enumerate(VERI):
        x, y = i % 4 * 180, i // 4 * 97
        s += f'<circle cx="{x+24}" cy="{y+24}" r="13" fill="#0b5e44"/><text x="{x+24}" y="{y+29}" font-size="15" font-weight="800" fill="#fff" text-anchor="middle">{i+1}</text><text x="{x+46}" y="{y+30}" font-size="17" font-weight="700">{ad}</text><text x="{x+46}" y="{y+54}" font-size="14.5">Kütle: {m} kg</text><text x="{x+46}" y="{y+77}" font-size="14.5" font-weight="700">Isı: {q} kJ</text>'
    return s + '</svg>'
def grafik(dolu):
    s = '<svg viewBox="0 0 620 172" preserveAspectRatio="xMidYMid meet"%s><g stroke="#dcdcdc">' % (' width="125mm"' if dolu else '')
    for v in range(0, 451, 25): s += f'<path d="M{100+v}  10V128"/>'
    s += '</g><path d="M100 8V128H560" fill="none" stroke="#333" stroke-width="2"/><g font-size="13">'
    for i, (ad, v) in enumerate((("Kurşun", 25), ("Kalay", 60), ("Çinko", 110), ("Alüminyum", 400))):
        s += f'<text x="94" y="{29+i*29}" text-anchor="end">{ad}</text>'
        if dolu: s += f'<rect x="100" y="{15+i*29}" width="{v}" height="19" fill="#c01f1f" opacity=".7"/>'
    s += "".join(f'<text x="{100+v}" y="144" text-anchor="middle">{v}</text>' for v in range(0, 451, 50))
    return s + '<text x="330" y="164" text-anchor="middle">1 kilogramını eritmek için gereken ısı (kJ)</text></g></svg>'
q = lambda *a: [("?", x) for x in a]
E = dict(
 kod="F.8.4.5.2", sinif=8, tur="Yapılandırma (konu sırasında)", baslik="Hangi Külçe Daha Çok Isı İster?", bicim="Grup çalışması (3–4 kişi)", sure="35 dakika",
 kazanim="Hâl değiştirmek için gerekli ısının maddenin cinsi ve kütlesiyle ilişkili olduğunu deney yaparak keşfeder.",
 amac="Bir maddenin hâlini değiştirmek için gereken ısının nelere bağlı olduğunu fırın kayıtlarından kendimiz bulmak.",
 istem={"F.8.4.5.2_E2_G1": "Wide 16:9 scene inside a metal casting workshop. In the center, one long electric furnace with TWO identical round openings side by side seen from slightly above, glowing the same orange. LEFT opening: a small amount of silvery metal that is completely melted, a smooth shiny liquid surface with no solid pieces. RIGHT opening: a much larger amount of the same silvery metal, only partly melted, four big solid ingots still sticking out of the liquid. A female foundry master with face shield, heat-resistant gloves and long leather apron stands behind the furnace holding a long ladle. A large finished bronze bell hangs in the background." + SON},
 sayfalar=[[
  dict(t="uyaran", gorsel="F.8.4.5.2_E2_G1", en=76, metin="<p>Bir döküm atölyesinde çan, heykel ve olta kurşunu yapılıyor. Nermin Usta metalleri elektrikli fırında önce erime sıcaklığına getiriyor. Sonra fırının sayacından, katının <b>tamamen sıvı olması için</b> harcanan ısıyı okuyup bir karta yazıyor.</p><p>Isı birimi kilojoule’dür (kJ). Usta, bir sonraki eritmede ne kadar ısı gerekeceğini önceden bilmek istiyor.</p>"),
  dict(t="gorev", no=1, tur="Gözlem", k="Resimde aynı metal, aynı fırının iki gözünde aynı anda ısıtılmaya başlandı. Gözler arasındaki iki farkı yazınız.", satir=2,
       cev="Soldaki metal az, sağdaki çoktur. Soldaki tamamen erimiş, sağdakinde hâlâ katı parçalar vardır."),
  dict(t="gorev", no=2, tur="Kartları eşle", k="2. sayfanın altındaki kartları kesiniz. Yalnız <u>bir</u> özelliği farklı olan kartları yan yana getirip tabloyu doldurunuz.",
       tablo=dict(yuk=10, gen=["24mm", "38mm", "38mm", ""], bas=["Kartlar", "Aynı olan özellik", "Farklı olan özellik", "Isı nasıl değişti?"], satir=[
        [("o", "1 ve 5"), ("o", "Cins (kurşun)"), ("o", "Kütle: 1 kg, 3 kg"), ("o", "25 kJ’den 75 kJ’ye çıktı, 3 katı oldu")],
        q("6 ve 2", "Cins (kalay)", "Kütle: 1 kg, 2 kg", "60 kJ’den 120 kJ’ye çıktı, 2 katı oldu"),
        q("3 ve 8", "Cins (çinko)", "Kütle: 1 kg, 3 kg", "110 kJ’den 330 kJ’ye çıktı, 3 katı oldu"),
        q("1 ve 7", "Kütle (1 kg)", "Cins: kurşun, alüminyum", "25 kJ’den 400 kJ’ye çıktı"),
        q("2 ve 4", "Kütle (2 kg)", "Cins: kalay, alüminyum", "120 kJ’den 800 kJ’ye çıktı")])),
  dict(t="gorev", no=3, tur="Grafiğe dök", k="Yalnız 1 kg’lık dört kartı seçip çubuk grafiği çiziniz.", kutu=52, kutu_gizle=1, zemin=grafik(0), cev=grafik(1)),
 ],[
  dict(t="gorev", no=4, tur="Kuralını yaz", k="Kartlardan çıkardığınız kuralı kendi cümlenizle yazınız: Bir katıyı eritmek için gereken ısı nelere, nasıl bağlıdır?", satir=3,
       cev="Eritmek için gereken ısı maddenin kütlesine ve cinsine bağlıdır. Aynı maddenin kütlesi arttıkça gereken ısı aynı oranda artar. Kütleler eşit olsa da farklı maddeler farklı miktarda ısı ister."),
  dict(t="gorev", no=5, tur="Kuralını sına", k="Ustanın yeni kayıtlarını önce kuralınızla tahmin ediniz, sonra okunan değerle karşılaştırınız.",
       tablo=dict(yuk=11, gen=["", "42mm", "36mm", "40mm"], bas=["Yeni durum", "Tahminim ve nedeni", "Sayaçta okunan", "Kuralım tuttu mu?"], satir=[
        ["4 kg kurşun, erime sıcaklığında katı"] + [("?", "100 kJ; 1 kg’ın 4 katı"), "100 kJ", ("?", "Evet, kütleyle arttı.")],
        ["1 kg gümüş, erime sıcaklığında katı<br>(1 kg kalayla aynı mı olur?)"] + [("?", "Farklı olur; cinsi farklı"), "105 kJ", ("?", "Evet, 60 kJ’den farklı.")]])),
  dict(t="gorev", no=6, tur="Kuralını genişlet", k="Kuralınız sıvının gaz olmasında da geçerli mi? Kaynama sıcaklığındaki sıvıların kayıtlarına bakıp kararınızı iki satırı karşılaştırarak kanıtlayınız.",
       tablo=dict(yuk=8, bas=["Kaynama sıcaklığındaki sıvı", "1 kg su", "2 kg su", "1 kg etil alkol"], satir=[["Tamamen buharlaşması için gereken ısı", "2260 kJ", "4520 kJ", "850 kJ"]]), satir=3,
       cev="Evet. Aynı madde olan suyun kütlesi 2 katına çıkınca gereken ısı da 2 katına çıkmıştır. Kütleleri eşit olan su ile alkol farklı miktarda ısı istemiştir."),
  dict(t="gorev", no=7, tur="Hatayı düzelt", k="Çırak Umut, “3 kg kurşun, 1 kg alüminyumdan ağırdır. Demek ki onu eritmek daha çok ısı ister.” diyor. Umut’un yanıldığı noktayı iki kart numarası vererek açıklayınız.", satir=3,
       cev="5 numaralı kartta 3 kg kurşun 75 kJ, 7 numaralı kartta 1 kg alüminyum 400 kJ ısı ister. Umut yalnız kütleye bakmıştır; maddenin cinsi de farklıdır. Kütleler ancak aynı madde için tek başına karşılaştırılabilir."),
  dict(t="uyaran", metin=f'<p style="font-weight:700;color:#0b5e44">Kesilecek fırın kartları <span style="font-weight:400;color:#444">(Kesik çizgiler boyunca, makası oturarak kullanınız.)</span></p><div class="cz">{kartlar()}</div>'),
 ]],
 ogretmen=[
  ("Uygulama", ["5 dk: Resim incelenir, 1. görev yapılır; kartlar kesilir.", "12 dk: Kartlar masada eşlenir, tablo ve grafik doldurulur.", "5 dk: 4. görevde önce herkes kendi cümlesini yazar, sonra grup ortak cümlede uzlaşır.", "8 dk: 5 ve 6. görev.", "5 dk: 7. görev bireysel çıkış yanıtı olarak alınır."]),
  ("Dikkat", "Kural baştan söylenmez, 4. görevde kendileri yazar. Çift taraflı baskıda kartlar kesilince 1. sayfa da kesilir; tek taraflı bastırınız ya da kartları kesmeden işaretletiniz. Program formülle hesap istemez; “kaç katı” demek yeterlidir."),
  ("Kabul edilen farklı yanıtlar", ["2. görev: Yalnız kütlesi farklı çiftler 1–5, 6–2, 3–8, 7–4; yalnız cinsi farklı çiftler 1 kg’lık dört kartın ya da 2 ve 4’ün ikili eşleşmeleridir. Dört satırda iki türden de örnek bulunmalıdır.", "5. görev: Gümüş için sayı istenmez, “farklı olur” yeterlidir."]),
  ("Olası yanılgılar ve sorulacak soru", ["“Erirken metalin sıcaklığı artar, ısı bunun için gerekir.” Sorunuz: Usta sayacı hangi sıcaklıkta sıfırlıyor?", "“Ağır olan her zaman daha çok ısı ister.” Sorunuz: 5 ve 7 numaralı kartlar ne diyor?", "“Çok metalin erime sıcaklığı daha yüksektir.” Sorunuz: Resimdeki iki gözde sıcaklık farklı mı?"]),
  ("Deneyle görmek için", "İki özdeş kaba eşit miktarda oda sıcaklığında su koyup birine 1, ötekine 3 özdeş buz küpü atınız. 3 küplü kapta su daha çok soğur, buzun tamamının erimesi daha uzun sürer."),
  ("İsteğe bağlı puanlama", "Eşleme, kuralı yazma ve sınama için 1–3 puan; toplam 9 puan."),
  ("Destek", "Önce aynı adlı kartları üst üste koydurunuz; böylece “yalnız kütlesi farklı” çiftler kendiliğinden çıkar."),
  ("Zenginleştirme", "Tunç bir çan için 4 kg kalay ayrı eritilecek olsa sayacın kaç kJ göstereceğini bulsunlar (240 kJ). Sayaçta 300 kJ kaldıysa hangi metalden kaç kilogram eritilebileceğini önersinler (ör. 5 kg kalay ya da 2 kg çinko)."),
  ("Dayanak", "Program F.8.4.5.2. Atölye kurgudur; metallerin erime, su ve etil alkolün buharlaşma ısıları gerçek değerlerin yuvarlanmış hâlidir."),
 ])
