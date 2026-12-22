SON = " Clean flat vector-style educational illustration, soft natural colors, crisp outlines. No text, no letters, no numbers, no watermark. Do NOT draw any empty box, frame or blank band; the picture fills the whole width."
def grafik(dolu):
    X = lambda t: 62 + t * 32; Y = lambda s: 250 - s * 3.4
    s = '<svg viewBox="0 0 620 456" preserveAspectRatio="xMidYMid meet"%s><g stroke="#dcdcdc">' % (' width="112mm"' if dolu else '')
    for v in range(-50, 71, 10): s += f'<path d="M62 {Y(v):.0f}H{X(17)}"/>'
    for t in range(0, 18): s += f'<path d="M{X(t)} {Y(70):.0f}V{Y(-50):.0f}"/>'
    s += f'</g><path d="M62 {Y(70):.0f}V{Y(-50):.0f}M62 {Y(0):.0f}H{X(17)}" stroke="#333" stroke-width="2"/><g font-size="13"><g text-anchor="end">' + "".join(f'<text x="56" y="{Y(v)+4:.0f}">{str(v).replace("-", "−")}</text>' for v in range(-40, 61, 20)) + '</g><g text-anchor="middle">'
    s += "".join(f'<text x="{X(t)}" y="{Y(-50)+15:.0f}">{t}</text>' for t in range(0, 17, 2)) + f'<text x="{X(8.5)}" y="{Y(-50)+20:.0f}" dy="1"></text><text transform="translate(18,220) rotate(-90)">Sıcaklık (°C)</text></g><text x="{X(17)}" y="{Y(70)-0+(-0):.0f}"></text><text x="{X(8.5)}" y="{Y(-50)+33:.0f}" text-anchor="middle">Zaman (dakika)</text>'
    if dolu:
        for d, st in (([(0,-40),(2,0),(10,0),(16,60)], ''), ([(0,-40),(1,0),(5,0),(8,60)], ' stroke-dasharray="7 5" style="stroke:#1d4f91"')):
            s += '<path d="M' + "L".join(f"{X(a)} {Y(b):.0f}" for a, b in d) + f'" fill="none" stroke="#c01f1f" stroke-width="2.6"{st}/>'
        s += "".join(f'<circle cx="{X(a)}" cy="{Y(b):.0f}" r="3.6" fill="#c01f1f"/>' for a, b in [(0,-40),(2,0),(4,0),(6,0),(8,0),(10,0),(12,20),(14,40),(16,60)])
        s += f'<g fill="#c01f1f"><text x="{X(13.2)}" y="{Y(22):.0f}">Tam tencere</text><text x="{X(3)}" y="{Y(48):.0f}" fill="#1d4f91">Yarım tencere</text></g>'
    return s + '</g></svg>'
def tanecik():
    s = '<svg viewBox="0 0 640 172" width="172mm">'
    for i, a in enumerate(("1. dakika", "6. dakika", "13. dakika")):
        x = 35 + i * 205
        s += f'<rect x="{x}" y="4" width="160" height="144" rx="5" fill="#fff" stroke="#444" stroke-width="1.8"/><text x="{x+80}" y="165" font-size="13.5" font-weight="700" text-anchor="middle">{a}</text>'
    return s + '</svg>'
q = lambda *a: [("?", x) for x in a]
E = dict(
 kod="F.8.4.5.3", sinif=8, tur="Pekiştirme (konu bitince)", baslik="Isınmayı Bırakan Kar", bicim="Bireysel, sonra ikili kontrol", sure="20 dakika",
 kazanim="Maddelerin hâl değişimi ve ısınma grafiğini çizerek yorumlar.",
 amac="Ölçümlerden ısınma ve hâl değişimi grafiği çizmek, grafiğin her bölümünde neler olduğunu yorumlamak.",
 istem={"F.8.4.5.3_E3_G1": "Wide 16:9 cutaway scene inside a small research hut in Antarctica. In the center, a large transparent glass pot on an electric hot plate contains clearly visible CHUNKS OF WHITE SNOW FLOATING IN CLEAR LIQUID WATER, roughly half snow and half water; no steam and no bubbles. A thermometer without any markings stands in the pot. A woman researcher in a red parka looks at the thermometer while writing in a notebook. On the RIGHT an open door shows a snowy landscape, a second researcher in a red parka digging clean snow into a bucket with a shovel, and three penguins far away. Pot must be large and in the foreground." + SON},
 sayfalar=[[
  dict(t="uyaran", gorsel="F.8.4.5.3_E3_G1", en=80, metin="<p>Antarktika’daki bir araştırma kulübesinde musluk yok. İçme suyu, temiz karın eritilmesiyle elde ediliyor. Araştırmacı Sevil, dışarıdan getirdiği −40 °C’deki karı hep aynı güçte çalışan ısıtıcıya koyup sıcaklığını iki dakikada bir yazıyor.</p>"),
  dict(t="gorev", no=1, tur="Isınma grafiğini çiz", k="Sevil’in ölçümlerini grafikte noktalarla gösterip birleştiriniz.",
       tablo=dict(yuk=8, gen=["34mm"] + [""] * 9, bas=["Zaman (dakika)", "0", "2", "4", "6", "8", "10", "12", "14", "16"], satir=[["<b>Sıcaklık (°C)</b>", "−40", "0", "0", "0", "0", "0", "20", "40", "60"]]),
       kutu=105, kutu_gizle=1, zemin=grafik(0), cev="Kırmızı çizgi 1. görevin, kesikli mavi çizgi 3. görevin yanıtıdır.<br>" + grafik(1)),
 ],[
  dict(t="gorev", no=2, tur="Grafiği bölümlere ayır", k="Her kutuya, o andaki su taneciklerini küçük dairelerle çiziniz. Sonra grafiğin üç bölümünü tabloda yorumlayınız.",
       tablo=dict(yuk=17, gen=["34mm", "42mm", "", "34mm"], bas=["Bölüm", "Tenceredeki maddenin hâli", "Verilen ısı neye harcandı?", "Resimdeki tencere bu bölümde mi?"], satir=[
        ["0–2. dakika"] + q("Katı", "Karın sıcaklığını −40 °C’den 0 °C’ye çıkardı.", "Hayır"),
        ["2–10. dakika"] + q("Katı ve sıvı bir arada", "Karı eritti, sıcaklık değişmedi.", "Evet; kar ile su bir arada"),
        ["10–16. dakika"] + q("Sıvı", "Suyun sıcaklığını 0 °C’den 60 °C’ye çıkardı.", "Hayır")]),
       ciz=tanecik(), cev="1. dakika: Tanecikler yan yana ve düzenlidir. 6. dakika: Bir bölümü düzenli, bir bölümü dağınık ve yer değiştirir durumdadır. 13. dakika: Tamamı birbirine yakın ama düzensizdir. Üç çizimde de dairelerin büyüklüğü aynı olmalıdır."),
  dict(t="gorev", no=3, tur="Yanlış tahmini düzelt", k="Sevil’in arkadaşı Tarık, “Tencereye yarısı kadar kar koyarsak kar 0 °C’den daha soğukken erir, bu yüzden işimiz çabuk biter.” diyor. Aynı ısıtıcıyla ısıtılan yarım tencere karın çizgisini 1. görevdeki grafiğe kesikli olarak ekleyiniz. Sonra Tarık’ın sözündeki doğru ve yanlış bölümleri nedenleriyle yazınız.", satir=7,
       cev="Kesikli çizgi: 1. dakikada 0 °C’ye çıkar, 5. dakikaya kadar yatay gider, 8. dakikada 60 °C’ye ulaşır. Doğru bölüm: İş çabuk biter, çünkü kütle yarıya inince her bölüm için gereken ısı da yarıya iner. Yanlış bölüm: Erime sıcaklığı kütleye bağlı değildir; kar yine 0 °C’de erir, yalnız yatay bölüm kısalır."),
 ]],
 ogretmen=[
  ("Uygulama", ["7 dk: 1. görev bireysel çizilir, ikililer grafiklerini üst üste tutup karşılaştırır.", "7 dk: 2. görev.", "6 dk: 3. görev; kesikli çizgi için ayrı renk kullanılır."]),
  ("Kabul edilen farklı yanıtlar", ["2. görev: “Isı, tanecikler arasındaki çekimi yenmeye harcandı” yanıtı ikinci bölüm için uygundur.", "3. görev: Kesikli çizgide önemli olan, yatay bölümün 0 °C’de ve daha kısa olmasıdır. 1, 5 ve 8. dakikalar tam bulunmasa da çizgi kabul edilir."]),
  ("Olası yanılgılar ve sorulacak soru", ["“Sıcaklık artmıyorsa ısıtıcı ısı vermiyordur.” Sorunuz: 2. ile 10. dakikalar arasında tenceredeki kar neden azaldı?", "“Az madde daha düşük sıcaklıkta erir.” Sorunuz: Bir buz küpü ile bir buz dağı kaç °C’de erir?", "“Erirken tanecikler büyür ya da kendileri erir.” Sorunuz: Kar eriyince kütlesi değişir mi?"]),
  ("Sık görülen çizim hatası", "2 ve 10. dakikalardaki köşeleri yuvarlatmak ya da ilk noktayı 0 °C’den başlatmak. Dikey eksende sıfırın altındaki sayıları birlikte okuyunuz."),
  ("Puanlama", "1. görev 4 (eksende doğru okuma 2, üç bölümün çizimi 2), 2. görev 6, 3. görev 4 puan; toplam 14."),
  ("Destek", "İlk üç noktayı birlikte işaretleyiniz; yatay bölümü sarı kalemle boyatınız."),
  ("Zenginleştirme", "Sevil 60 °C’deki suyu kapının önüne koyuyor. Suyun −40 °C’ye kadar soğuma grafiğini sayısız, yalnız biçimiyle çizsinler."),
  ("Dayanak", "Program F.8.4.5.3. Araştırmacılar ve ölçümler kurgudur. Süreler; buzun ısınması, erimesi ve suyun ısınması için gereken gerçek ısıların oranına göre seçilmiştir. İlk ölçüm anında tencerenin aldığı ısı hesaba katılmamıştır."),
 ])
