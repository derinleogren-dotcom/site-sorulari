def G(x, y, ad, w=3, h=3, on=None, sayi=None, k=40, y1="", b=17):
    """Izgara; on: soldan sağa sütun yükseklikleri (görünüm), sayi: üstten plan (arkadan öne)"""
    o = K.yaz(x + w*k/2, y - 10, ad, b, K.K, w=700)
    for i in range(h):
        for j in range(w):
            d = (on and h - i <= on[j]) or (sayi and sayi[i][j])
            o += K.dik(x + j*k, y + i*k, k, k, "#a9c1f7" if d else "#fff", "#7f8ea3", sw=1.3) + (K.yaz(x + (j+.5)*k, y + (i+.5)*k + 7, sayi[i][j], 19, w=700) if sayi and sayi[i][j] else "")
    return o + (K.yaz(x + w*k/2, y + h*k + 20, y1, 15, "#5b6b7a") if y1 else "")
def yapi(y, x0, y0, k=34):
    s = K.kupler(y, k); return f'<g transform="translate({x0} {y0})">{s[s.index(">")+1:-6]}</g>'
def ok(x1, y1, x2, y2): t = K.math.degrees(K.math.atan2(y2-y1, x2-x1)); return K.cz(x1, y1, x2, y2, K.M, 3) + f'<path transform="translate({x2} {y2}) rotate({t:.1f})" d="M6 0l-14 -8v16Z" fill="{K.M}"/>'
on = lambda y: [max(r[j] for r in y) for j in range(len(y[0]))]
sag = lambda y: [max(r) for r in y[::-1]]
sar = lambda s, mm, n="": (f"<style>.{n}{{display:none}}</style>" if n else "") + f'<div class="svg" style="width:{mm}mm;margin:1mm auto">{s}</div>'  # n: öğretmen kâğıdında gizlenecek boş çizimin adı
gor = lambda s, n: f'<div class="{n}">{s}</div>'
Y1 = [[3, 2, 1], [1, 1, 0], [1, 0, 0]]; Y2 = [[2, 0, 1], [3, 1, 0], [1, 0, 0]]
yon = lambda: ok(34, 218, 60, 203) + K.yaz(28, 238, "ön", 18, K.M, w=700) + ok(202, 218, 176, 203) + K.yaz(210, 238, "sağ", 18, K.M, w=700)
isin = lambda d: K.svg(720, 244, yapi(Y1, 24, 0, 31) + yon() + "".join(G(290 + i*145, 48, a, on=v if d else None, k=40, sayi=s if d else None, y1=z) for i, (a, v, s, z) in enumerate((("Üstten", None, [[int(c > 0) for c in r] for r in Y1], "alt kenar: ön taraf"), ("Önden", on(Y1), None, ""), ("Sağdan", sag(Y1), None, "sol kenar: ön taraf")))))
oyun = K.svg(720, 186, "".join(G(80 + i*230, 30, a, k=43, y1=z) for i, (a, z) in enumerate((("Üstten", "alt kenar: ön taraf"), ("Önden", ""), ("Sağdan", "sol kenar: ön taraf")))))
iki = lambda d: K.svg(720, 190, G(20, 42, "Önden", 2, 2, [2, 1], k=48) + G(150, 42, "Sağdan", 2, 2, [2, 1], k=48, y1="sol kenar: ön taraf") + K.cz(290, 14, 290, 176, "#9fb4e4", 1.5, "5 4") + G(370, 42, "1. yapı, üstten", 2, 2, sayi=d and [[0, 1], [2, 0]], k=48, y1="alt kenar: ön taraf") + G(560, 42, "2. yapı, üstten", 2, 2, sayi=d and [[1, 1], [2, 1]], k=48, y1="alt kenar: ön taraf"))
not4 = lambda d: K.svg(720, 178, G(10, 38, "Mimarın notu", sayi=Y2, k=36, y1="alt kenar: ön taraf") + K.cz(145, 14, 145, 165, "#9fb4e4", 1.5, "5 4") + "".join(G(172 + i*140, 38, a, on=v if d else None, k=36) for i, (a, v) in enumerate((("Önden", on(Y2)), ("Arkadan", on(Y2)[::-1]), ("Sağdan", sag(Y2)), ("Soldan", sag(Y2)[::-1])))))
gz = K.svg(400, 300, yapi([[2, 1], [1, 0]], 12, 96, 40) + K.dik(190, 60, 16, 200, "#c9a27a", "#8d6e63", 3, 2) + K.dik(222, 66, 166, 194, "#fff", "#8aa5e6", 6, 1.6) + G(237, 100, "Önden", 2, 2, [2, 1], k=30, b=20) + G(315, 100, "Üstten", 2, 2, None, [[" ", " "], [" ", 0]], k=30, b=20) + G(276, 192, "Sağdan", 2, 2, [1, 2], k=30, b=20) + K.yaz(90, 34, "Mimarın yapısı", 22, w=700) + K.yaz(305, 34, "Ustanın gördüğü", 21, w=700) + K.yaz(198, 284, "kitaptan perde", 20))
E = dict(kod="MAT.7.4.1", sinif=7, cikti="Eş küplerle oluşturulan yapılar ile görünümleri arasındaki ilişkiyi çözümleyebilme", tur="Oyun (konu bitince)", ad="Gizli Yapı: Mimar ve Usta", calisma="İkili oyun", sure="20 dakika",
 amac="Eş küplerle kurulan bir yapıyı görünümleriyle anlatmak, görünümlerden yapıyı yeniden kurmak.",
 giris="<p>Mimar Zeynep, tasarladığı taş kuleyi ustaya göstermeyi unutmuştur. Ustanın elinde yalnız üstten, önden ve sağdan görünümler vardır.</p><p>Bu oyunda bir oyuncu mimar, öteki usta olur. Bakalım usta, görmediği yapıyı kurabilecek mi?</p><p><b>Gerekenler:</b> ikili başına 12 eş küp, perde olarak dik duran bir kitap, saat</p>",
 gorsel=gz, gorsel_mm=58, kes=3,
 gorevler=[
  ("ISINMA", "9 küple çizimdeki yapıyı kurunuz. Yapıya üstten, önden ve sağdan bakıp gördüğünüz kareleri boyayınız.", [("svg", gor(isin(0), "b1"), 172)], "Üstten arka sıra 3, orta sıra 2, ön sıra 1 kare; önden soldan sağa 3, 2, 1 kare; sağdan soldan sağa 1, 1, 3 kare görünür." + sar(isin(1), 150, "b1")),
  ("OYNA", "Kuralları okuyup iki el oynayınız. Mimar olduğunuz elde görünümleri kendi kâğıdınıza çiziniz.", [
   ("metin", '<ol style="margin:0;padding-left:5mm"><li>Mimar, perdenin arkasında en çok 6 küple gizli bir yapı kurar. Yapı 3 × 3 karelik tabana sığar, en çok 3 kat olur. Her küp masaya ya da başka bir küpün tam üstüne oturur.</li><li>Mimar üç görünümü boyar, kâğıdı ustaya verir. Bu iş en çok 3 dakika sürer.</li><li>Usta yalnız görünümlere bakarak kendi 6 küpüyle yapıyı en çok 2 dakikada kurar. Mimar ipucu vermez.</li><li>Perde kalkar. İki oyuncu iki yapıyı da çizimlerle karşılaştırıp puanları yazar. Sonra roller değişir.</li><li>İki elin sonunda puanı çok olan kazanır. Puanlar eşitse ikisi de kazanır.</li></ol>'),
   ("metin", '<b>Puanlar.</b> Mimar: doğru çizdiği her görünüm için 1 puan. Usta: kurduğu yapıda çizime uyan her görünüm için 1 puan. Üç görünüm de uyduğu hâlde iki yapı farklıysa iki oyuncuya da 2 ek puan.'),
   ("svg", gor(oyun, "b3"), 165), ("tablo", ["Oyuncu", "Mimarken aldığım", "Ustayken aldığım", "Ek puan", "Toplam"], [["", "", "", "", ""], ["", "", "", "", ""]], [2, 1.5, 1.5, 1, 1], 8)], "<style>.b3{display:none}</style>Yapı serbesttir. Çizimler, perde kalkınca küplerden yapıya bakılarak denetlenir. Bir elde mimar en çok 3, usta en çok 3 puan alır; ek puan bunların dışındadır."),
  ("AYNI GÖRÜNÜM, FARKLI YAPI", "Önden ve sağdan görünümü aşağıdaki gibi olan iki farklı yapı kurunuz. Üstten görünümlerini çizip her kareye o karedeki küp sayısını yazınız.", [("svg", gor(iki(0), "b4"), 172), ("metin", "Bu iki görünüme uyan yapıda en az kaç küp, en çok kaç küp bulunur? Nasıl bulduğunuzu yazınız."), ("satir", 5)], "Ön sol karede her zaman 2 küp vardır. Örnek 1: ön sol 2, arka sağ 1 (3 küp). Örnek 2: ön sol 2, öteki üç karede 1 (5 küp). En az 3, en çok 5 küp gerekir. Uyan yapı sayısı 5'tir, herhangi ikisi kabul edilir." + sar(iki(1), 150, "b4")),
  ("KARŞILIKLI YÖNLER", "Mimar bu kez üstten görünümün her karesine küp sayısını yazmış. Yapıyı kurup dört yönden görünümünü çiziniz.", [("svg", gor(not4(0), "b2"), 172), ("metin", "Karşılıklı iki yönden görünümler arasında nasıl bir ilişki var? Üstüne sayı yazılmış üstten görünüm, ustaya hangi bilgiyi fazladan verir?"), ("satir", 5)], "Önden 3, 1, 1; arkadan 1, 1, 3; sağdan 1, 3, 2; soldan 2, 3, 1 kare. Önden ile arkadan, sağdan ile soldan görünüm birbirinin aynadaki yansıması gibidir. Sayılı üstten görünüm her karedeki kat sayısını da verir, bu yüzden tek bir yapıyı anlatır." + sar(not4(1), 160, "b2"))],
 ogretmen=[("Süreç", "a) Görünümler çizilir (1 ve 4), görünümlerden yapı kurulur (2 ve 3). b) Yapı ile görünümler arasındaki ilişkiler yazılır (3 ve 4)."),
  ("Hazırlık", "İkili başına 12 eş küp gerekir. Küp yoksa kesme şeker kullanılır. Kitap dik durmazsa iki sıra arasına çanta konabilir."),
  ("Uygulama", ["3 dk: 1. görev birlikte yapılır. \"Sağdan bakınca ön taraf solda kalır.\" bilgisi yapının sağına geçilerek gösterilir.", "10 dk: 2. görev. İki el oynanır, her el 5 dakikadır. Süreyi siz duyurunuz.", "4 dk: 3. görev ikili olarak yapılır.", "3 dk: 4. görevde çizim bölüşülür, sorular birlikte yanıtlanır."]),
  ("Olası yanılgılar ve sorulacak soru", ["Önden bakınca arkadaki küpleri çizmez. Sorunuz: Arkadaki yüksek kule öndeki alçak küpün üstünden görünmez mi?", "Sağdan görünümde ön ile arkayı karıştırır. Sorunuz: Yapının sağına geçince ön taraf hangi elinizde kalıyor?", "Üç görünümün yapıyı her zaman tek biçimde belirlediğini sanır. Sorunuz: 3. görevdeki iki yapıya önden bakınca fark gördünüz mü?"]),
  ("Kabul edilen farklı yanıtlar", "3. görevde ön sol karede 2 küp varsa ve sağ sütunda da arka sırada da en az bir tane 1 küplük kare bulunuyorsa yapı doğrudur. \"Küpler birbirine değsin\" koşulunu kendisi ekleyen öğrenci en az 4 küp bulur, gerekçesiyle kabul edilir."),
  ("Destek", "İlk elde yapı 4 küple ve 2 × 2 tabanla kurulur. Usta önce üstten görünüme göre tabanı dizer, sonra katları ekler."),
  ("Zenginleştirme", "Mimar yalnız iki görünüm verir. Usta bu görünümlere uyan en az küplü yapıyı arar."),
  ("Dayanak", "Türkiye Yüzyılı Maarif Modeli MAT.7.4.1. Bağlam kurgudur.")])
