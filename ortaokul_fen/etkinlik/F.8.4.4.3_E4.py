def r(ad, c): return ("?", f'<span style="display:inline-block;width:9mm;height:5mm;border-radius:1mm;border:.2mm solid #555;background:{c};vertical-align:middle;margin-right:1.5mm"></span>{ad}')
def bardak(x, s, ad): return f'<path d="M{x} 30h54l-6 62h-42z" fill="#fff" stroke="#444" stroke-width="2"/><path d="M{x+2} 48h50l-4.4 43h-41.2z" fill="{s}"/><text x="{x+27}" y="110" font-size="13" text-anchor="middle">{ad}</text>'
TABAK = '<svg viewBox="0 0 660 122" width="166mm">' + bardak(10, "#7d4a9e", "Lahana suyu") + bardak(112, "#8a5a8f", "Meyve suyu") + bardak(214, "#f0b92a", "Zerdeçallı su") + '<path d="M292 62h34m-9-7l9 7-9 7" fill="none" stroke="#c01f1f" stroke-width="3"/><rect x="345" y="22" width="300" height="78" rx="9" fill="#fff" stroke="#444" stroke-width="2"/>' + "".join(f'<circle cx="{385+i*44}" cy="{42+j*19}" r="7.5" fill="#eef6fa" stroke="#6a8a99"/>' for i in range(6) for j in range(3)) + '<text x="495" y="115" font-size="13" text-anchor="middle">Beyaz tabak: her sütunda bir sıvı, her satırda bir bitki suyu</text></svg>'
E = dict(
 kod="F.8.4.4.3", sinif=8, tur="Deney", baslik="Kekteki Meyve Neden Yeşerdi?", bicim="Deney · Grup (4 kişi)", sure="40 dakika",
 kazanim="Günlük hayatta ulaşılabilecek malzemeleri asit-baz ayracı olarak kullanır.",
 amac="Üç bitkinin suyunu ayraç olarak deneyip en kullanışlısıyla bilinmeyen sıvıları tanımak ve bir tarifi düzeltmek.",
 sayfalar=[[
  dict(t="uyaran", gorsel="F.8.4.4.3_E4_G1", en=80, metin="<p>Fırıncı Rukiye, yaban mersinli kek yapıyor. Bir gün tarife yanlışlıkla iki katı karbonat koyuyor. Kekin dilimini kestiğinde mor meyvelerin çevresinin yeşile döndüğünü görüyor. Meyveler tazedir, küf yoktur.</p><p>Meyvenin rengini ne değiştirdi? Mutfaktaki başka hangi bitkiler böyle davranır? Deneyerek bulacaksınız.</p>"),
  dict(t="iki", b=[
   dict(t="guv", m=["Koruyucu gözlük takınız. Sıvıları tatmayınız, X, Y, Z sıvılarını koklamayınız.", "Sıcak su, bıçak ve rende kullanılmaz; bitki suları hazır verilir.", "Zerdeçal ve meyve suyu giysiyi boyar, önlük giyiniz. Göze sıçrarsa bol suyla yıkayınız."]),
   dict(t="mal", m=["Onar mL kırmızı lahana suyu, yaban mersini suyu, zerdeçallı su", "Beşer mL sirke, arı su, karbonatlı su", "Beşer mL X, Y ve Z sıvısı", "1 büyük, düz beyaz tabak, 9 damlalık, kürdan, boya kalemleri"])]),
  dict(t="gorev", no=1, tur="Hipotez kur", k="Yaban mersini suyuna sirke ve karbonatlı su damlatılınca ne olacağını tahmin ediniz. “Eğer … damlatılırsa … olur, çünkü …” biçiminde bir hipotez yazınız.", satir=2,
       cev="Örnek: Eğer yaban mersini suyuna karbonatlı su damlatılırsa rengi yeşile ya da maviye döner, çünkü kekte de karbonat fazlaydı. Sirkede başka bir renk olur, çünkü sirke asittir. (Gerekçeli her tahmin kabul edilir.)"),
  dict(t="bas", m=["Tabakta altı sütun belirleyiniz: sirke, arı su, karbonatlı su, X, Y, Z.", "İlk satıra her sıvıdan <b>5 damla</b> koyunuz. İkinci ve üçüncü satırda yineleyiniz. Her sıvı için ayrı damlalık kullanınız.", "İlk satırdaki her sıvıya <b>2 damla</b> kırmızı lahana suyu ekleyiniz.", "İkinci satıra yaban mersini suyundan, üçüncü satıra zerdeçallı sudan ikişer damla ekleyiniz.", "Her damlayı temiz bir kürdanla karıştırınız. Bir dakika sonra renklere bakınız."]),
  dict(t="uyaran", metin=f'<div class="cz">{TABAK}</div>'),
  dict(t="gorev", no=2, tur="Değişkenleri belirle", k="Kırmızı lahana suyuyla yaptığınız deneyin (ilk satır) değişkenlerini yazınız.",
       tablo=dict(yuk=12, gen=["33%","33%","34%"], bas=["Bağımsız değişken", "Bağımlı değişken", "Kontrol edilen değişken"], satir=[[("?", "Sıvının türü"), ("?", "Oluşan renk"), ("?", "Sıvı ve lahana suyu damla sayısı, bekleme süresi, tabağın rengi")]])),
 ],[
  dict(t="gorev", no=3, tur="Boya ve kaydet", k="Gördüğünüz rengi kutuya boyayıp adını yazınız.",
       tablo=dict(yuk=38, gen=["42mm","48mm","48mm",""], bas=["Sıvı", "Kırmızı lahana", "Yaban mersini", "Zerdeçal"], satir=[
        ["<b>Sirke</b> (asit)", r("Pembe-kırmızı", "#e2527c"), r("Pembe-kırmızı", "#cf4a6b"), r("Sarı", "#f3c22f")],
        ["<b>Arı su</b> (nötr)", r("Mor", "#7d4a9e"), r("Soluk mor", "#9a6a9f"), r("Sarı", "#f3c22f")],
        ["<b>Karbonatlı su</b> (baz)", r("Mavi", "#4b7fb8"), r("Mavi-yeşil", "#6b8f8c"), r("Turuncuya dönük", "#e08a2a")]])),
  dict(t="gorev", no=4, tur="Ayraçları yarıştır", k="Kayıtlarınıza bakarak ✓ ya da ✗ koyunuz. Son satıra bu ayracı hangi iş için kullanacağınızı yazınız.",
       tablo=dict(yuk=28, gen=["42mm","48mm","48mm",""], bas=["Soru", "Kırmızı lahana", "Yaban mersini", "Zerdeçal"], satir=[
        ["Asidi arı sudan ayırıyor mu?", ("?", "✓"), ("?", "✓"), ("?", "✗")],
        ["Bazı arı sudan ayırıyor mu?", ("?", "✓"), ("?", "✓"), ("?", "✓")],
        ["Hangi iş için kullanırım?", ("?", "Asidi, nötrü ve bazı ayırmak için"), ("?", "Asidi ve bazı ayırmak için; renkler biraz soluk"), ("?", "Yalnız bazı tanımak için")]])),
 ],[
  dict(t="gorev", no=5, tur="Bilinmeyeni tanı", k="X, Y ve Z sıvılarının renklerini yazıp ne olduklarına karar veriniz.",
       tablo=dict(yuk=13, gen=["10mm","34mm","34mm","28mm",""], bas=["", "Lahanada", "Zerdeçalda", "Asit, baz, nötr", "Kanıtım"], satir=[
        ["<b>X</b>", r("Pembe", "#e2527c"), r("Sarı", "#f3c22f"), ("?", "Asit"), ("?", "Lahana, sirkedeki rengi aldı.")],
        ["<b>Y</b>", r("Mavi-yeşil", "#3f9384"), r("Kızıl kahve", "#a8431f"), ("?", "Baz"), ("?", "İki ayraç da baz rengi verdi.")],
        ["<b>Z</b>", r("Mor", "#7d4a9e"), r("Sarı", "#f3c22f"), ("?", "Nötr"), ("?", "Lahana, arı sudaki gibi kaldı.")]])),
  dict(t="gorev", no=6, tur="Yanlışı düzelt", k="Bir öğrenci “Z sıvısı zerdeçalı sarı bıraktı, demek ki asit.” diyor. Bu sonuca neden varılamayacağını açıklayınız.", satir=2,
       cev="Zerdeçal hem asitte hem nötr sıvıda sarı kalır. Sarı renk yalnız sıvının baz olmadığını gösterir. Z’nin asit olup olmadığını anlamak için lahana suyu gibi asitte renk değiştiren bir ayraç gerekir."),
  dict(t="gorev", no=7, tur="Hata kaynağını bul", k="Bir grubun arı suyu, lahana suyuyla mor yerine pembe olmuş. Bunun iki olası nedenini yazınız.", satir=2,
       cev="Sirkenin damlalığı ya da kürdanı arı suda da kullanılmıştır. Yan sütundaki sirke tabakta yayılıp arı suya karışmış olabilir. Tabak ya da kap iyi yıkanmamış da olabilir."),
  dict(t="gorev", no=8, tur="Tarifi düzelt", k="Rukiye Hanım’a kısa bir not yazınız. Notta meyvelerin neden yeşerdiğini ve sonraki kekte ne yapması gerektiğini belirtiniz.", satir=4,
       cev="Örnek: Yaban mersininin suyu doğal bir ayraçtır. Karbonat bazdır; hamurda fazla kalınca meyvenin mor boyası yeşile, maviye döndü. Kek küflü değil. Karbonatı tarifteki kadar koyup iyice karıştırınız. Hamura yoğurt ya da limon suyu eklerseniz bazın fazlası azalır, meyveler mor kalır."),
  dict(t="rubrik", m=[["Plan", "Hipotez ya da değişken yok", "Değişkenlerin bir kısmı doğru", "Hipotez ve bütün değişkenler doğru"], ["Uygulama ve kayıt", "Sıvılar karışmış, kayıt eksik", "Kayıt var, bazı renkler eksik", "Bütün renkler boyanmış ve adlandırılmış"], ["Ayraç kullanma", "Bir sıvı doğru tanınmış", "İki sıvı doğru, kanıt eksik", "Üç sıvı da kanıtıyla doğru"], ["Günlük yaşama aktarma", "Öneri var, gerekçe yok", "Nedeni ya da çözümü eksik", "Neden ve çözüm asit-bazla açıklanmış"]]),
 ]],
 ogretmen=[
  ("Hazırlık (15 dk, öğretmen yapar)", ["Lahana suyu: 3–4 yaprağı doğrayıp 200 mL sıcak suda 10 dakika bekletip süzünüz.", "Yaban mersini suyu: Bir avuç çözünmüş meyveyi poşette ezip 50 mL su ile süzünüz. Yoksa böğürtlen ya da kara dut kullanılabilir.", "Zerdeçallı su: Yarım çay kaşığı zerdeçalı 50 mL suya karıştırınız; dibe çöker, kullanmadan çalkalayınız.", "Karbonatlı su: Bir çay kaşığı karbonat, 100 mL su. Sirke beyaz sirke olsun.", "X limonlu su, Y rendelenmiş <b>kalıp sabunun</b> suyu, Z şekerli sudur. Sıvı sabun baz olmayabilir, kullanmayınız.", "Musluk suyu hafif bazik olabilir; arı su ya da nötre yakın içme suyu alınız."]),
  ("Beklenen sonuç", "Renkler bitkinin türüne ve miktarına göre açık ya da koyu olur; sıralama değişmez. Zerdeçal karbonatlı suda ancak hafif turuncuya döner, kalıp sabunlu suda kızıl kahverengi olur."),
  ("Malzeme yoksa", "3 ve 5. görevdeki kırmızı yanıtlardan yalnız renk adlarını tahtaya yazınız; karar ve kanıt sütununu öğrenciler doldurur. Yalnız kırmızı lahana ile de yapılabilir."),
  ("Süre", "8 dk metin, hipotez ve hazırlık; 15 dk damlatma ve kayıt; 17 dk öteki görevler."),
  ("Olası yanılgılar ve sorulacak soru", ["“Her renkli bitki her maddeyi ayırır.” Sorunuz: Zerdeçal sirke ile suyu ayırabildi mi?", "“Kek küflenmiştir.” Sorunuz: Tabakta karbonatlı suyla meyve suyu küflenmeden nasıl yeşerdi?", "“Renk değiştiren sıvı ayraçtır.” Sorunuz: Rengi değişen lahana suyu mu, sirke mi?"]),
  ("Atık ve temizlik", "Damlalar kâğıt havluyla alınır, tabak yıkanır. Kalan sıvılar bol suyla lavaboya dökülür. Deneyde kullanılan bitkiler yenmez."),
  ("Puanlama", "Dört ölçüt, her biri 1–3 puan. Not = toplam ÷ 12 × 100."),
  ("Destek", "Tabağın kenarına bant yapıştırıp sıvı adlarını yazdırınız; önce yalnız lahana satırını tamamlatınız."),
  ("Zenginleştirme", "Lahana suyuna batırılıp kurutulan kahve filtresinden şerit kessinler. Şeritle evde limonata ve maden suyunu deneyip renkleri karşılaştırsınlar."),
  ("Dayanak", "Program F.8.4.4.3. Fırıncı ve olay kurgudur. Yaban mersini boyasının karbonatı fazla hamurda yeşile döndüğü, gıda kimyası ve pastacılık kaynaklarında geçer."),
 ])
E["istem"] = {"F.8.4.4.3_E4_G1": "A bakery kitchen counter, straight front view. On the LEFT a white plate with one thick slice of yellow sponge cake containing about ten blueberries; around each berry the cake is stained clearly green-teal. On the RIGHT a second white plate with an identical slice where the berries and the stains around them are purple. Between them a small bowl of fresh blueberries and a small open glass jar of white powder with a metal spoon. Behind the counter a woman baker with a white cap and beige apron leans forward and looks puzzled at the left slice. Horizontal 16:9. Clean flat vector-style educational illustration, soft natural colors, crisp outlines. No text, no letters, no numbers, no watermark. Do NOT draw any empty box, frame or blank band; the picture fills the whole width."}
