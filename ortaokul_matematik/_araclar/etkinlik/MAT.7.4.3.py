def kutu(a, b, c, x, y, k, kup=(), renk=("#ffe3b0", "#f7c948", "#e0a92e"), dolgu="none"):
    """Saydam açık kutu: (x, y) ön yüzün sol alt köşesi; a en, b derinlik, c yükseklik; ayrıtlarda birim çentikleri; kup: [(i, j, z)] içteki küpler"""
    p = lambda i, j, z: (x + (i + .42*j)*k, y - (z + .36*j)*k); o = ""
    pg = lambda L, f, s=K.C, w=1.3: f'<polygon points="{" ".join(f"{q[0]:.1f},{q[1]:.1f}" for q in L)}" fill="{f}" stroke="{s}" stroke-width="{w}" stroke-linejoin="round"/>'
    cz = lambda s, e, w=2, d="", r=K.C: K.cz(*p(*s), *p(*e), r, w, d)
    o += pg([p(0,0,0), p(a,0,0), p(a,b,0), p(0,b,0)], "#f3f6fb", "none") + pg([p(0,b,0), p(a,b,0), p(a,b,c), p(0,b,c)], dolgu, "none")
    o += cz((0,b,0), (a,b,0), 1.4, "6 4") + cz((0,b,0), (0,b,c), 1.4, "6 4") + cz((0,0,0), (0,b,0), 1.4, "6 4")
    for i, j, z in sorted(kup, key=lambda q: (-q[1], q[2], q[0])):
        o += pg([p(i,j,z), p(i+1,j,z), p(i+1,j,z+1), p(i,j,z+1)], renk[0]) + pg([p(i,j,z+1), p(i+1,j,z+1), p(i+1,j+1,z+1), p(i,j+1,z+1)], renk[1]) + pg([p(i+1,j,z), p(i+1,j+1,z), p(i+1,j+1,z+1), p(i+1,j,z+1)], renk[2])
    for s, e in (((0,0,0),(a,0,0)), ((0,0,0),(0,0,c)), ((a,0,0),(a,0,c)), ((0,0,c),(a,0,c)), ((a,0,0),(a,b,0)), ((a,b,0),(a,b,c)), ((0,0,c),(0,b,c)), ((a,0,c),(a,b,c)), ((0,b,c),(a,b,c))): o += cz(s, e)
    for i in range(1, a): q = p(i,0,0); o += K.cz(q[0], q[1], q[0], q[1]+8, K.K, 2)
    for i in range(1, c): q = p(0,0,i); o += K.cz(q[0]-8, q[1], q[0], q[1], K.K, 2)
    for i in range(1, b): q = p(a,i,0); o += K.cz(q[0], q[1], q[0]+8, q[1]+3, K.K, 2)
    return o
k = 25
dort = K.svg(740, 216, kutu(4, 3, 2, 16, 180, k, [(0, 0, 0)]) + kutu(2, 2, 6, 202, 180, k, [(0, 0, 0)]) + kutu(3, 3, 3, 330, 180, k, [(0, 0, 0)]) + kutu(7, 2, 2, 500, 180, k, [(0, 0, 0)]) + "".join(K.yaz(x, 209, a, 20, K.K, w=700) for x, a in ((66, "A"), (227, "B"), (367, "C"), (587, "D"))))
E = dict(kod="MAT.7.4.3", sinif=7, cikti="Dikdörtgenler prizmasının hacmini eş nesneler aracılığıyla yorumlayabilme", tur="Keşif (konudan önce)", ad="Hangi Koli Daha Çok Alır?", calisma="Grup çalışması (3-4 kişi)", sure="10 dakika",
 amac="Kolilerin kaç küp alacağını tahmin etmek, tahmini küplerle kurup sayarak sınamak.",
 giris="<p>Depo görevlisi Şükran, küp biçimli eş sabunları kolilere yerleştirecektir. Kolilerde hiç boşluk kalmayacaktır.</p><p>Elinde dört ayrı koli vardır. Şükran, en çok sabun alan koliyi uzağa gidecek siparişe ayırmak istemektedir.</p>",
 gorsel=K.svg(300, 178, kutu(5, 3, 3, 26, 164, 37, [(0, 2, 0), (1, 2, 0), (2, 2, 0), (0, 1, 0), (1, 1, 0), (0, 0, 0), (0, 2, 1)])), gorsel_mm=50,
 gorevler=[
  ("ÖNCE TAHMİN ET", "Her koli için tahmininizi ve gerekçenizi yazınız. Kolilerin içinde birer sabun, ayrıtlarında sabun boyunda aralıklar vardır.", [("svg", dort, 172), ("tablo", ["Koli", "Tahminim (sabun)", "Gerekçem", "Kurunca saydığım", "Konu sonunda: Düzeltmem"], [["A", C("Serbest"), C("Serbest"), C("24"), C("Konu bitince")], ["B", C("Serbest"), C("Serbest"), C("24"), ""], ["C", C("Serbest"), C("Serbest"), C("27"), ""], ["D", C("Serbest"), C("Serbest"), C("28"), ""]], [.7, 1.6, 3.4, 1.6, 2.6], 8)], "Gerekçesi olan her tahmin kabul edilir. Sayılar ancak 2. görevden sonra yazılır. En çok sabunu D alır."),
  ("KUR VE SAY", "Grubunuza verilen kolinin içini küplerle kurup sayınız. A ve B kolilerini tabaka tabaka düşünerek tabloyu doldurunuz.", [("tablo", ["Nasıl saydım?", "Bir tabakadaki küp", "Tabaka sayısı", "Bütün küpler"], [["A kolisi, alttan üste doğru", C("12"), C("2"), C("24")], ["A kolisi, önden arkaya doğru", C("8"), C("3"), C("24")], ["B kolisi, alttan üste doğru", C("4"), C("6"), C("24")]], [2.6, 1.6, 1.4, 1.4], 8)], "Sayma yönü değişince tabakalar değişir, bütün küplerin sayısı değişmez."),
  ("YENİ KOLİ ÖNER", "Şükran, \"En yüksek koli en çok sabunu alır.\" diyor. Bu sözü bulduğunuz sayılarla sınayınız.", [("satir", 2), ("metin", "A ile aynı sayıda sabun alan, A'dan ve B'den farklı bir koli tasarlayınız. Ölçülerini sabun sayısıyla yazınız.<br>Uzunluk ……… Genişlik ……… Yükseklik ………")], "Söz her zaman doğru değildir: En yüksek koli B'dir ama yalnız 24 sabun alır. Daha alçak olan C 27, D 28 sabun alır. Yeni koli örnekleri: 6 × 4 × 1, 8 × 3 × 1, 12 × 2 × 1, 24 × 1 × 1.")],
 ogretmen=[("Dersteki yeri", "Hacim konusuna geçmeden hemen önce yapılır, puanlanmaz. Öğrenci kâğıdında konunun terimi bilerek geçmez. Siz de konu sonuna kadar kullanmayınız."),
  ("Hazırlık", "Her gruba en az 28 eş küp verilir. Küp yoksa kesme şeker kullanılır. Koliler gruplara paylaştırılır: birinci grup A, ikinci grup B, üçüncü grup C, dördüncü grup D. Küpleri azsa bir grup yalnız iki tabaka kurar."),
  ("Uygulama", ["3 dk: Tahminler bireysel yazılır. Küpler henüz dağıtılmaz.", "5 dk: Her grup kendi kolisini kurar, sayısını tahtaya yazar. Tablo birlikte doldurulur.", "2 dk: 3. görev grupça konuşulup yazılır."]),
  ("Geri dönüş", "Çıktı işlendikten sonra ilk tablonun son sütunu doldurulur. Öğrenci her koli için \"Hacmi … küptür.\" cümlesini yazar ve tahmininin neden şaştığını belirtir."),
  ("Olası yanılgılar ve sorulacak soru", ["Yalnız çizimde görünen yüzleri sayar. Sorunuz: Kurduğunuz kolinin ortasındaki küpler çizimde görünüyor mu?", "Yüksek olan daha çok alır sanır. Sorunuz: B'nin bir tabakasında kaç küp var, A'nınkinde kaç?", "Üç ayrıtı toplar (A için 9). Sorunuz: Yalnız en alt tabakada kaç küp saydınız?"]),
  ("Destek", "Önce 2 × 2 × 2'lik bir koli kurdurunuz. Öğrenci alt tabakayı kaldırıp ayrı sayar."),
  ("Zenginleştirme", "24 küple kurulabilecek bütün kolileri arasınlar. Yatırılınca aynı olanlar bir sayılırsa 6 koli vardır."),
  ("Dayanak", "Türkiye Yüzyılı Maarif Modeli MAT.7.4.3. Bağlam kurgudur.")])
