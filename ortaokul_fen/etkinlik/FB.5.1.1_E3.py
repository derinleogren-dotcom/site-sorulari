SON = " Horizontal 16:9. Clean flat vector-style educational illustration, soft natural colors, crisp outlines. No text, no letters, no numbers, no watermark. Do NOT draw any empty box, frame or blank band; the picture fills the whole width."
def leke():
    s = '<svg viewBox="0 0 700 168" width="180mm"><g font-size="13" text-anchor="middle">'
    for i, (a, b) in enumerate([("Başlangıç", ""), ("Çeyrek tur", "yaklaşık 7. gün"), ("Yarım tur", "yaklaşık 14. gün"), ("Üç çeyrek tur", "yaklaşık 20. gün"), ("Tam tur", "yaklaşık 27. gün")]):
        x = 70 + i * 140
        s += f'<circle cx="{x}" cy="70" r="50" fill="#ffe9a8" stroke="#d99a1c" stroke-width="2"/><text x="{x}" y="142" font-weight="700">{a}</text><text x="{x}" y="160">{b}</text>'
        if i < 4: s += f'<path d="M{x+58} 70h20m-6-5l7 5-7 5" fill="none" stroke="#555" stroke-width="2"/>'
    return s + '<ellipse cx="25" cy="70" rx="4" ry="8" fill="#6b3a12"/></g></svg>'
E = dict(
 kod="FB.5.1.1", sinif=5, tur="Pekiştirme (konu bitince)", baslik="Ansiklopedi Baskıya Girmeden Önce", bicim="İkili çalışma", sure="20 dakika",
 kazanim="Güneş’in yapısı ve dönme hareketi ile ilgili bilgileri toplayabilme",
 amac="Güneş’le ilgili bilgileri farklı kaynaklardan toplamak, doğrulamak ve hatalı bir sayfayı düzeltmek.",
 istem={"FB.5.1.1_E3_G1": "Top-down view of one very wide encyclopedia draft sheet lying on an editor's desk; a hand holding a red pencil enters at the lower right corner. The sheet shows exactly three separate drawings side by side, clearly spaced on a cream background. LEFT drawing: a large yellow Sun with a wedge cut out, and inside the wedge there are brown rocks and blue water. CENTRE drawing: a yellow Sun ball and a blue-green Earth ball standing side by side, both EXACTLY the same size. RIGHT drawing: a child standing in a meadow, looking directly up at the bright Sun through binoculars." + SON},
 sayfalar=[[
  dict(t="uyaran", gorsel="FB.5.1.1_E3_G1", en=80, metin="<p>Editör Sevda, çocuk ansiklopedisinin Güneş sayfasını baskıya hazırlıyor. Taslaktaki çizimlerde hatalar var. Masasında da dört kaynaktan aldığı notlar duruyor.</p><p>Bu gece baskıya girecek sayfayı siz düzelteceksiniz.</p>"),
  dict(t="kart", k=2, m=[
   ("Kart A · Gözlemevi kitapçığı", [("Hazırlayan", "Gözlemevinde çalışan gökbilimciler"), ("Yazan bilgi", "Güneş çok sıcak gazlardan oluşur. Kendi çevresinde bir turunu yaklaşık 27 günde tamamlar.")]),
   ("Kart B · Bilim dergisi", [("Hazırlayan", "Üniversitede çalışan bir gökbilimci"), ("Yazan bilgi", "Güneş çok sıcak gazlardan oluşur. İç içe katmanları vardır.")]),
   ("Kart C · Telefona gelen mesaj", [("Hazırlayan", "Belli değil"), ("Yazan bilgi", "Güneş yanan kayalardan oluşur. Hep aynı yerde durur, hiç dönmez.")]),
   ("Kart D · Uzay kurumunun sitesi", [("Hazırlayan", "Kurumun uzmanları"), ("Yazan bilgi", "Güneş’in iç içe katmanları vardır. Bir turu yaklaşık 27 gün sürer. Güneş lekeleri çevrelerinden daha az sıcaktır.")])]),
  dict(t="gorev", no=1, tur="Doğrula ve seç", k="Sevda’nın kuralı şöyle: Bir bilgi, hazırlayanı belli <u>en az iki</u> kaynakta varsa sayfaya girer. Kartları karşılaştırıp tabloyu doldurunuz.",
       tablo=dict(yuk=9.4, gen=["68mm", "", "", "32mm"], bas=["Bilgi", "Hangi kartlarda var?", "Konusu: Yapı mı, hareket mi?", "Sayfaya girer mi?"], satir=[
        ["Çok sıcak gazlardan oluşur.", ("o", "A ve B"), ("o", "Yapı"), ("o", "Evet")],
        ["Bir turunu yaklaşık 27 günde tamamlar.", ("?", "A ve D"), ("?", "Hareket"), ("?", "Evet")],
        ["Yanan kayalardan oluşur.", ("?", "C"), ("?", "Yapı"), ("?", "Hayır")],
        ["İç içe katmanları vardır.", ("?", "B ve D"), ("?", "Yapı"), ("?", "Evet")],
        ["Lekeleri çevrelerinden daha az sıcaktır.", ("?", "Yalnız D"), ("?", "Yapı"), ("?", "Şimdilik hayır")]])),
  dict(t="gorev", no=2, tur="Çizimleri düzelt", k="Taslaktaki üç çizimin her birinde bir hata var. Hatayı ve doğrusunu yazınız.",
       tablo=dict(yuk=11.5, gen=["30mm", "", ""], bas=["Çizim", "Hata ne?", "Nasıl çizilmeli?"], satir=[
        ["Soldaki", ("?", "Güneş’in içinde kaya ve su var."), ("?", "İç içe, çok sıcak gaz katmanları çizilmeli.")],
        ["Ortadaki", ("?", "Güneş ile Dünya aynı büyüklükte."), ("?", "Güneş, Dünya’dan çok daha büyük çizilmeli.")],
        ["Sağdaki", ("?", "Çocuk dürbünle Güneş’e bakıyor."), ("?", "Çocuk Güneş’e bakmamalı; gözlemevinin yayımladığı fotoğrafı incelemeli.")]])),
 ],[
  dict(t="gorev", no=3, tur="Kâğıt bardakla dene, sonra çiz", k="Sevda sayfaya, Güneş’in döndüğünü gösteren bir çizim dizisi de ekleyecek. Aşağıdaki işlemi yapıp her adımda lekenin yerini çiziniz.", ciz=leke(),
       cev="Çeyrek tur: Leke tam ortada. Yarım tur: Leke sağ kenarda. Üç çeyrek tur: Leke arkada, daire boş kalır. Tam tur: Leke yeniden sol kenarda."),
  dict(t="bas", ad="Nasıl yapılır?", m=["Bardağa bir leke çizip bardağı masaya koyunuz. Bardak Güneş’tir.", "Lekeyi, başlangıç çizimindeki gibi sol kenara getiriniz.", "Başınızı oynatmayınız. Bardağın önünü <b>soldan sağa</b> doğru çeyrek tur çeviriniz ve lekeye bakınız.", "Çevirmeyi sürdürünüz. Leke arkada kalırsa daireyi boş bırakınız."]),
  dict(t="gorev", no=4, tur="Gerekçelendir", k="Matbaacı soruyor: “14. ile 27. gün arasında leke yok mu oldu?” Matbaacıya bardakta gördüğünüzü anlatarak yanıt veriniz.", satir=3,
       cev="Leke yok olmadı. Güneş döndüğü için leke Güneş’in arka yüzüne geçti. Dönme sürünce sol kenardan yeniden göründü."),
  dict(t="gorev", no=5, tur="Yeni sayfayı hazırla", k="Güneş’in içini gösteren doğru bir çizim yapınız. Altına, 1. görevde “Evet” dediğiniz bilgilerle iki cümle yazınız.", kutu=62, kutu_gizle=1, satir=2,
       cev="Çizim: Kesilmiş bir daire; içinde en az iki, iç içe bölüm. Kaya, su ya da katı bir kabuk bulunmaz. Cümle örneği: Güneş çok sıcak gazlardan oluşur. İç içe katmanları vardır. Kendi çevresindeki bir turunu yaklaşık 27 günde tamamlar."),
 ]],
 ogretmen=[
  ("Süreç bileşenleri", "Bilgiyi bulma ve doğrulama (1. görev), hatayı bilgiyle düzeltme (2. görev), dönmeyi modelle gösterme (3 ve 4. görev), kaydetme (5. görev)."),
  ("Uygulama", ["6 dk: 1. görev, ilk satır örnektir.", "3 dk: 2. görev.", "6 dk: 3 ve 4. görev. Her ikiliye bir kâğıt bardak ve kalem gerekir.", "5 dk: 5. görev."]),
  ("Güvenlik", "Güneş’e hiçbir zaman doğrudan bakılmaz; dürbün, teleskop ve mercekle bakmak gözde kalıcı zarar yapar. Bu etkinlikte Güneş gözlemi yapılmaz."),
  ("Kabul edilen farklı yanıtlar", ["1. görevin son satırında “Hayır” ya da “İkinci bir kaynak bulunca girer” yanıtı doğrudur. Bilgi yanlış değildir, yalnız kurala göre doğrulanmamıştır.", "2. görevde sağdaki çizim için “Filtreli teleskopla, bir uzmanla gözlem yapmalı” yanıtı da olur."]),
  ("Olası yanılgılar ve sorulacak soru", ["“Güneş kaya gibi katıdır.” Sorunuz: Bunu yazan kaynağı kim hazırlamış? Öteki kartlarda ne yazıyor?", "“Leke kendi kendine yürüyor.” Sorunuz: Bardaktaki lekeyi siz ittiniz mi, yoksa bardağı mı çevirdiniz?", "“Güneş küçüktür, çünkü küçük görünür.” Sorunuz: Uzaktaki otobüs de küçük görünür, gerçekten küçük mü?"]),
  ("Bilgi notu", "Güneş gaz olduğu için her yeri aynı sürede dönmez. 27 gün, lekelerin Dünya’dan görülen dönüş süresidir. Lekeler çoğu zaman bir tur bitmeden kaybolur; çizimdeki lekenin uzun ömürlü olduğu varsayılmıştır."),
  ("Destek", "1. görevde aynı bilgiyi kartlarda aynı renkle çizdiriniz. 5. görevdeki cümleler sözlü alınabilir."),
  ("Zenginleştirme", "Lekeyle ilgili bilgi için ikinci bir güvenilir kaynak bulup kaynağın adını ve hazırlayanını not etsinler."),
  ("Dayanak", "Program FB.5.1.1. Editör, taslak ve kart metinleri kurgudur, kartlardaki bilimsel bilgiler (C kartı dışında) doğrudur. Katman adları program gereği verilmemiştir."),
 ])
