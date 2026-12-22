import math
SON = " Clean flat vector-style educational illustration, soft natural colors, crisp outlines. No text, no letters, no numbers, no watermark. Do NOT draw any empty box, frame or blank band; the picture fills the whole width."
def cember(w=96, orta=""):
    s = f'<svg viewBox="-150 -150 300 300" width="{w}mm"><circle r="120" fill="#fff" stroke="#333" stroke-width="2"/><circle r="52" fill="#fff" stroke="#333" stroke-width="2"/>'
    for i in range(24):
        a = math.radians(i * 15 - 90); c, d = math.cos(a), math.sin(a)
        s += f'<path d="M{52*c:.1f} {52*d:.1f}L{120*c:.1f} {120*d:.1f}" stroke="{"#333" if i % 6 == 0 else "#aaa"}" stroke-width="{1.8 if i % 6 == 0 else 1}"/><text x="{135*c:.1f}" y="{135*d+5:.1f}" font-size="14" text-anchor="middle">{i:02d}</text>'
    return s + f'<g font-size="14" font-weight="700" text-anchor="middle">{orta}</g></svg>'
E = dict(
 kod="FB.7.3.5", sinif=7, tur="Pekiştirme (konu bitince)", baslik="Fırıncının Günü Nasıl Değişmeli?", bicim="Bireysel", sure="15 dakika",
 kazanim="Dolaşım sisteminin sağlığı için yapılması gerekenler konusunda bilgi toplayabilme",
 amac="Bir günün saatlerini boyayarak incelemek, dolaşım sağlığı bilgilerini kaynakla doğrulamak ve daha sağlıklı bir gün planlamak.",
 istem={"FB.7.3.5_E3_G1": "A neighbourhood bakery at night, wide view. In the centre a baker about forty-five in a white apron sits slumped on a low stool, looking down at a glowing smartphone in one hand; in his other hand he holds an open small bag of salted crackers. Behind him a warm brick bread oven and wooden shelves with round loaves. On the right, leaning against the wall, an unused dusty bicycle with a cobweb between its spokes. Through the window on the left a dark street with a crescent moon. Landscape 16:9." + SON},
 sayfalar=[[
  dict(t="uyaran", gorsel="FB.7.3.5_E3_G1", en=76, metin="<p>Halil Usta ekmekleri sabaha yetiştirmek için gece 02.00’de fırına giriyor. İşi 10.00’da bitiyor ama günün geri kalanı koltukta ve masa başında geçiyor.</p><p>Kızı Nisan, babasının kalbine iyi bakmasını istiyor. Aile sağlığı merkezindeki hemşireden bilgi alıp babasının bir gününü yazıyor.</p>"),
  dict(t="kart", k=2, m=[
   ("Hemşireden alınan bilgi (yetişkinler için)", [("Uyku", "Günde en az 7 saat"), ("Hareket", "Haftada en az 150 dakika; örneğin beş gün, günde 30 dakika tempolu yürüyüş ya da bisiklet"), ("Tuz", "Günde 5 gramdan az; hazır atıştırmalık ve ekmekteki tuz da sayılır"), ("Oturma", "Uzun süre aralıksız oturulmamalı")]),
   ("Halil Usta’nın bir günü", [("02–10", "Fırında iş (tezgâh başında, ayakta)"), ("10–14", "Koltukta telefon ve televizyon"), ("14–16", "Yemek, ev işleri"), ("16–19", "Masa başında hesap"), ("19–21", "Koltukta telefon ve televizyon"), ("21–02", "Uyku")])]),
  dict(t="gorev", no=1, tur="Günü boya, saatleri say", k="Halil Usta’nın gününü çembere işleyip her uğraşı farklı renge boyayınız. Sonra süreleri hesaplayıp hemşirenin bilgisiyle karşılaştırınız.", ciz=cember(92, '<text y="-4">Şimdiki</text><text y="15">gün</text>'),
       tablo=dict(yuk=9, bas=["Uğraş", "Toplam süre", "Hemşirenin bilgisine uygun mu? Neden?"], gen=["48mm", "34mm", ""], satir=[
        [("o", "Fırında iş"), ("o", "8 saat"), ("o", "Bu süre değişmeyecek.")],
        ["Uyku", ("?", "5 saat"), ("?", "Uygun değil; en az 7 saat olmalı, 2 saat eksik.")],
        ["Ekran karşısında oturma", ("?", "6 saat"), ("?", "Uygun değil; ilk oturuş 4 saat aralıksız sürüyor.")],
        ["Tempolu hareket", ("?", "0"), ("?", "Uygun değil; haftada en az 150 dakika olmalı.")]])),
 ],[
  dict(t="gorev", no=2, tur="Yanlışı bul, düzelt", k="Nisan’ın komşulardan duyup yazdığı beş cümleden üçü yanlıştır. Yanlış olanları bulup hemşirenin bilgisinden ya da öğrendiklerinizden yararlanarak düzeltiniz.",
       tablo=dict(yuk=12.5, gen=["78mm", "20mm", ""], bas=["Duyulan cümle", "D / Y", "Doğrusu"], satir=[
        ["1. Kalp de bir kastır, düzenli hareketle güçlenir.", ("?", "D"), ("?", "")],
        ["2. Tezgâh başında ayakta duran, hareket etmiş sayılır.", ("?", "Y"), ("?", "Ayakta durmak yetmez; nabzı artıran tempolu hareket gerekir.")],
        ["3. Az uyuyan, enerji içeceğiyle uykusunu tamamlar.", ("?", "Y"), ("?", "İçecek uykunun yerini tutmaz; içindeki kafein nabzı artırabilir, uykuyu bozabilir.")],
        ["4. Tuzlu krakerdeki tuz da günlük tuza eklenir.", ("?", "D"), ("?", "")],
        ["5. Kalp sağlığını yaşlanınca düşünmek yeter.", ("?", "Y"), ("?", "Uyku, hareket ve beslenme alışkanlıkları her yaşta önemlidir.")]])),
  dict(t="gorev", no=3, tur="Yeni günü tasarla", k="Fırındaki 8 saati değiştirmeden Halil Usta’ya yeni bir gün çiziniz. Üç değişikliği yararıyla birlikte tabloya yazınız; biri görseldeki bir eşyayla ilgili olsun.", ciz=cember(72, '<text y="-4">Yeni</text><text y="15">gün</text>'),
       tablo=dict(yuk=13, gen=["", ""], bas=["Değişiklik", "Dolaşım sistemine yararı"], satir=[
        [("?", "Örnek: Uyku 19–02 olur, 5 saatten 7 saate çıkar."), ("?", "Kalp ve damarlar yeterince dinlenir.")],
        [("?", "Örnek: 10.00’da eve bisikletle döner, 30 dakika pedal çevirir."), ("?", "Nabzı artıran düzenli hareket kalp kasını güçlendirir.")],
        [("?", "Örnek: Kalan oturma saatleri her saat başı kısa yürüyüşle bölünür."), ("?", "Uzun süre hareketsiz kalmaz, bacaklardaki kanın dönüşü kolaylaşır.")]])),
  dict(t="gorev", no=4, tur="Doğrula", k="Hemşirenin uyku bilgisini hangi ikinci kaynakla, nasıl doğrulardınız?", satir=2,
       cev="Örnek: Sağlık Bakanlığının sitesindeki uyku önerisini bulur, saati ve yaş grubunu hemşireden aldığım bilgiyle karşılaştırır, kaynağı ve tarihi yazarım."),
 ]],
 ogretmen=[
  ("Süreç bileşenleri", "a) araç belirleme (4. görev), b) bilgi bulma (1. görev), c) doğrulama (2 ve 4. görev), ç) kaydetme (1 ve 3. görev)."),
  ("Hazırlık ve süre", "Dört renk boya kalemi yeterlidir. 1. görev 6 dk, 2. görev 4 dk, 3 ve 4. görev 5 dk. Süre yetmezse 3. görevin çemberi evde boyanır."),
  ("Çember anahtarı", "Fırın 02–10, ekran 10–14 ve 19–21, yemek ve ev 14–16, hesap 16–19, uyku 21–02. Toplam: 8 + 6 + 2 + 3 + 5 = 24 saat."),
  ("Kabul edilen farklı yanıtlar", ["3. görev: Uyku 7 saat ve üstü olan, fırın saatleri değişmeyen her plan kabul edilir. Uyku bölünmeden yazılmalıdır.", "Görselden yararlanılan eşya bisiklettir; “krakeri bırakıp yerine meyve yemek” de geçerlidir.", "1. görev: Yürünen kısa ev işleri hareket sayılmışsa “tempolu” sözcüğüne dikkat çekiniz."]),
  ("Olası yanılgılar ve sorulacak soru", ["“Yorulan kişi yeterince hareket etmiştir.” Sorunuz: Halil Usta tezgâhtayken nabzı ne kadar artar?", "“Hareket kalbi yıpratır.” Sorunuz: Çalıştırılan kol kasına ne olur?", "“Tuz yalnız tuzluktan gelir.” Sorunuz: Görselde Halil Usta’nın elinde ne var?"]),
  ("Puanlama", "Çember 2, 1. görev tablosu 3, 2. görevde her cümle 1 (5), 3. görevde her değişiklik ve gerekçe 1 (3), 4. görev 2 puan. Toplam 15 puan."),
  ("Destek", "Çemberde uğraşların sınır çizgilerini önceden kalınlaştırınız; 3. görevde iki değişiklik yeterlidir."),
  ("Zenginleştirme", "Aynı çemberi kendi günleri için boyayıp değiştirmek istedikleri tek bir saati belirlesinler. (13–14 yaş için öneri günde 60 dakika hareket, 8–10 saat uykudur.)"),
  ("Dikkat", "Hastalık adlarına girilmez. Öneriler yetişkinler içindir ve bu etkinlik sağlık tavsiyesi değildir."),
  ("Dayanak", "Program FB.7.3.5. Halil Usta ve günü kurgudur. Uyku, hareket ve tuz değerleri yetişkinler için yaygın uluslararası önerilerdir."),
 ])
