def _kol(x, y, n, on):
    return f'<path d="M{x} {y+8}q0 -8 8 -8h24q8 0 8 8v22h-40Z" fill="{"#f7c948" if on else "#dfe4ea"}" stroke="{K.C}" stroke-width="1.6"/>' + K.dik(x - 3, y + 26, 46, 13, "#f7c948" if on else "#dfe4ea", K.C, 5, 1.6) + K.yaz(x + 20, y + 22, n, 17, w=700)
_g = K.dik(80, 8, 370, 24, "#1e3a8a", rx=4) + K.yaz(265, 26, "SAHNE", 17, "#fff", w=700) + "".join(_kol(12 + 51 * j, 44 + 50 * i, 10 * i + j + 1, (10 * i + j + 1) % 7 == 0) for i in range(3) for j in range(10)) + K.yaz(265, 216, "Deneme: 7'nin katı olan koltuklar yandı.", 19, K.K, w=700)
def _iki(dolu):
    o = ""; q = 36
    for t, ad in enumerate(("Sol tablo: 2 ve 5'in katları", "Sağ tablo: 3 ve 9'un katları")):
        x0 = 4 + t * 384; o += K.yaz(x0 + 180, 18, ad, 17, K.K, w=700)
        for n in range(1, 101):
            x, y = x0 + (n - 1) % 10 * q, 28 + (n - 1) // 10 * q; a, b = (n % 2, n % 5) if t == 0 else (n % 3, n % 9)
            o += K.dik(x, y, q, q, "#ffe3b0" if dolu and b == 0 else "#fff", "#7f8ea3") + K.yaz(x + q / 2, y + 23, n, 15.5)
            if dolu and a == 0: o += f'<circle cx="{x + q / 2}" cy="{y + q / 2}" r="15" fill="none" stroke="#c0392b" stroke-width="2"/>'
    return K.svg(752, 392, o)
_S = [316, 405, 528, 714, 1250, 2347]
def _bin(n): return f"{n // 1000} {n % 1000:03d}" if n > 999 else str(n)
def _top(n): return sum(map(int, str(n)))
_N = [4572, 3150]
_e = lambda n, b: C("✓" if n % b == 0 else "✗")
E = dict(kod="MAT.6.1.2", sinif=6, cikti="Bir doğal sayının 2, 3, 4, 5, 6, 9 ve 10 ile tam bölünebilme kriterlerine ilişkin çıkarım yapabilme", tur="Yapılandırma (konu sırasında)", ad="Işıklı Koltukların İzi", calisma="Grup çalışması (3-4 kişi)", sure="35 dakika",
 amac="Bir sayının 2, 3, 4, 5, 6, 9 ve 10'a kalansız bölünüp bölünmediğini bölme yapmadan anlamanın yollarını bulmak.",
 giris="<p>Işıkçı Defne, tiyatro koltuklarının altına lamba takmıştır. Bir sayı seçince o sayının katı olan koltuklar yanar.</p><p>Defne, büyük numaralı bir koltuğun yanıp yanmayacağını bölme yapmadan bilmek istemektedir. Bunun için önce ilk 100 koltuktaki izleri inceleyecektir.</p>",
 gorsel=K.svg(530, 226, _g), gorsel_mm=78, kes=3,
 gorevler=[
  ("İZLERİ İŞARETLE", "Sol tabloda 2'nin katlarını yuvarlak içine alıp 5'in katlarını boyayınız. Sağ tabloda 3'ün katlarını yuvarlak içine alıp 9'un katlarını boyayınız.", [("svg", _iki(0), 182, _iki(1))], "Sol: 50 yuvarlak, 20 boyalı kutu. Sağ: 33 yuvarlak, 11 boyalı kutu."),
  ("İZLERDE NE ORTAK?", "İşaretlediğiniz sayılara bakıp tabloyu doldurunuz. 3 ve 9 için sayıların rakamlarını toplamayı deneyiniz.", [("tablo", ["İşaret", "Bu sayılarda gördüğüm ortak özellik", "İşaret", "Bu sayılarda gördüğüm ortak özellik"], [
    ["Yalnız 2'nin katları", C("Son rakam 2, 4, 6 ya da 8"), "3'ün katları", C("Rakamlarının toplamı 3, 6, 9, 12, 15 ya da 18")],
    ["Yalnız 5'in katları", C("Son rakam 5"), "9'un katları", C("Rakamlarının toplamı 9 ya da 18")],
    ["Hem 2'nin hem 5'in katları", C("Son rakam 0; bunlar 10'un katlarıdır"), "İki tabloda da yuvarlak içinde olanlar", C("Çift ve rakamları toplamı 3'ün katı; bunlar 6'nın katlarıdır (6, 12, 18, …)")]], [1.3, 2.4, 1.3, 2.4], 19)], None),
  ("SALON BÜYÜYOR", "Hesap makinesi ya da bölme işlemiyle tabloyu doldurunuz. Birbirini ele veren sütunları bulup yazınız.", [("tablo", ["Koltuk numarası", "Rakamlarının toplamı", "3'e bölümünden kalan", "9'a bölümünden kalan", "Son iki basamağındaki sayı", "4'e bölümünden kalan"], [[O(z) for z in ("135", "9", "0", "0", "35", "3")]] + [[_bin(n), C(_top(n)), C(n % 3), C(n % 9), C(n % 100), C(n % 4)] for n in _S], [1.2, 1.3, 1.3, 1.3, 1.4, 1.3], 7.6), ("satir", 2)], "Rakamların toplamı 3'e bölünüyorsa sayı da 3'e, 9'a bölünüyorsa sayı da 9'a bölünür. Son iki basamaktaki sayı 4'e bölünüyorsa sayı da 4'e bölünür. Kalanlar bile aynıdır: 316'nın rakamları toplamı 10'dur; hem 10'un hem 316'nın 9'a bölümünden kalan 1'dir."),
  ("DEFNE'NİN KURAL KARTI", "Her sayı için bir kural yazınız. Son kutuya en yararlı bulduğunuz kuralı nedeniyle yazınız.", [("tablo", ["Bölen", "Kuralımız", "Bölen", "Kuralımız"], [
    ["2", C("Son rakam çift (0, 2, 4, 6, 8)"), "3", C("Rakamlarının toplamı 3'ün katı")], ["5", C("Son rakam 0 ya da 5"), "9", C("Rakamlarının toplamı 9'un katı")], ["10", C("Son rakam 0"), "6", C("Hem 2'ye hem 3'e bölünür")], ["4", C("Son iki basamaktaki sayı 4'ün katı (00 da olur)"), "En yararlısı", C("Serbest. Örnek: 9'un kuralı, çünkü 9'a bölmek uzun sürer.")]], [1, 2.8, 1, 2.8], 11.5)], None),
  ("KURALINI SINA", "Önce kurallarınızla ✓ ya da ✗ yazınız. Sonra hesap makinesiyle denetleyip tutmayan kuralınızı düzeltiniz.", [("tablo", ["Koltuk numarası", "2", "3", "4", "5", "6", "9", "10", "Denetim"], [[_bin(n)] + [_e(n, b) for b in (2, 3, 4, 5, 6, 9, 10)] + [C("Kurallar tuttu.")] for n in _N] + [["Benim sayım:"] + [C("")] * 7 + [C("Sayıya göre")]], [1.8] + [.7] * 7 + [2], 8)], "4 572: rakamları toplamı 18, son iki basamak 72. 3 150: rakamları toplamı 9, son iki basamak 50."),
  ("NEDEN YETER, NEDEN YETMEZ?", "5 için son rakama bakmak yeter, 4 için yetmez. Bunun nedenini 10 ve 100 sayılarını kullanarak açıklayınız.", [("satir", 2)], "10, 5'e kalansız bölünür; bu yüzden onluklar ve yüzlükler hep bölünür, yalnız birliklere bakılır. 10, 4'e bölünmez; 14 ile 24'ün son rakamı aynıdır ama yalnız 24 bölünür. 100 ise 4'e bölünür; bu yüzden son iki basamak yeter.")],
 ogretmen=[("Süreç", "İzleri işaretleyip varsayım kurma (1 ve 2. görev), büyük sayılarda ilişkiyi görme (3), önerme yazma (4), yeni sayılarda sınama (5), nedenini basamak değeriyle açıklama (6)."),
  ("Uygulama", ["7 dk: 1. görevde grup ikiye ayrılır, her yarı bir tabloyu işaretler.", "6 dk: 2. görev birlikte doldurulur.", "8 dk: 3. görevde satırlar paylaşılır, sütunlar birlikte karşılaştırılır.", "6 dk: 4. görevde önce herkes kendi cümlesini söyler.", "5 dk: 5. görevde numaralar kuralla, sonra hesap makinesiyle denetlenir.", "3 dk: 6. görev sınıfça konuşulur."]),
  ("Hazırlık", "Gruba iki renk boya kalemi ve bir hesap makinesi veriniz. Hesap makinesi kalanı göstermez: 316 : 9 işleminde tam kısım 35'tir, 316 − 9 · 35 = 1 bulunur."),
  ("Kabul edilen farklı yanıtlar", ["2. görevde \"2'nin katları sütun sütun iner.\" gibi izin yerini anlatan yanıtlar da doğrudur; sayıların rakamlarına bakması istenir.", "4 için \"Sayının yarısı da çift olmalı.\" kuralı doğrudur.", "10 için \"Hem 2'ye hem 5'e bölünür.\" yazılabilir."]),
  ("Olası yanılgılar ve sorulacak soru", ["\"Son rakamı 3, 6 ya da 9 olan sayı 3'e bölünür.\" Sorunuz: Sağ tabloda 13 ile 26 yuvarlak içinde mi?", "\"Son rakamı 4 olan sayı 4'e bölünür.\" Sorunuz: 714'ün 4'e bölümünden kalan kaç oldu?", "\"3'e bölünen her sayı 9'a da bölünür.\" Sorunuz: Yuvarlak içinde olup boyanmayan bir sayı gösterir misiniz?"]),
  ("Destek", "Önce 10, 5 ve 2 ile başlatınız. 3 ve 9 için 45 sayısını onluk ve birlik çubuklarla kurdurunuz: her onluk 9 + 1'dir, artan 1'ler birliklere eklenir."),
  ("Zenginleştirme", "\"Hem 2'ye hem 4'e bölünen her sayı 8'e bölünür mü?\" sorusunu araştırsınlar. 12 bu düşünceyi çürütür."),
  ("Dayanak", "Türkiye Yüzyılı Maarif Modeli MAT.6.1.2. Bağlam kurgudur.")])
E["gorevler"][4][2][0][2][2][1:8] = [C(" ")] * 7
