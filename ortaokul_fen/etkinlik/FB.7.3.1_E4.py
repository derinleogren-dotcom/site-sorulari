SON = " Clean flat vector-style educational illustration, soft natural colors, crisp outlines. No text, no letters, no numbers, no watermark. Do NOT draw any empty box, frame or blank band; the picture fills the whole width."
def duzenek(w, bos=0):
    o = f'<svg viewBox="0 {-62 if bos else 0} 640 {212 if bos else 150}" {w}>'
    o += '<path d="M30 40h120v78q0 12-12 12H42q-12 0-12-12z" fill="#eaf4fb" stroke="#3b7ea6" stroke-width="2"/><path d="M28 34h124v8H28z" fill="#2f6fb0"/><path d="M31 82q30-10 60 0t58 0v36q0 11-11 11H42q-11 0-11-11z" fill="#a9764a"/>'
    o += '<path d="M178 84h42m-9-6l10 6-10 6M424 84h42m-9-6l10 6-10 6" fill="none" stroke="#c01f1f" stroke-width="2.4"/>'
    o += '<path d="M262 52l12 78h92l12-78" fill="#f4fafd" stroke="#3b7ea6" stroke-width="2"/><path d="M270 104l4 25h92l4-25z" fill="#d8b48e"/><path d="M252 48q68 74 136 0" fill="#fff" stroke="#666" stroke-width="2" stroke-dasharray="4 2"/><path d="M280 66q40 30 80 0q-40-12-80 0z" fill="#7a4b26"/><path d="M308 90v8m12-6v8m12-10v8" stroke="#7a4b26" stroke-width="2.4"/>'
    o += '<path d="M490 78h126v46H490z" fill="#fff" stroke="#888" stroke-width="2"/><path d="M490 90h126M490 101h126M490 112h126" stroke="#ddd"/><ellipse cx="553" cy="101" rx="34" ry="13" fill="#7a4b26"/><path d="M553 48v26m-6-8l6 9 6-9" fill="none" stroke="#c01f1f" stroke-width="2.4"/>'
    return o + '<g font-size="13" text-anchor="middle"><text x="90" y="24">Yoğrulan poşet</text><text x="320" y="24">Bez ve bardak</text><text x="553" y="24">Kâğıt havlu</text></g></svg>'
E = dict(
 kod="FB.7.3.1", sinif=7, tur="Deney (model kurma ve gözlem)", baslik="Yutulan Bisküvi Nereye Gidiyor?", bicim="Deney · Grup (4 kişi)", sure="40 dakika",
 kazanim="Sindirim sistemini oluşturan yapı ve organların görevlerini model üzerinde bilimsel olarak gözlemleyebilme",
 amac="Sindirim organlarının görevlerini bir model kurarak gözlemek, modelin neyi gösterip neyi gösteremediğini bulmak.",
 istem={"FB.7.3.1_E4_G1": "A long-distance touring cyclist in his thirties sits on a wooden bench beside a mountain road, his loaded touring bicycle leaning on the bench at the right. He wears a helmet and holds a round dark chocolate biscuit with one clear bite missing near his mouth, his cheek slightly full because he is chewing. On the bench beside him: an open plain packet with four more round dark biscuits and one water bottle. Green hills and a winding road behind. Side view, landscape 16:9." + SON},
 sayfalar=[[
  dict(t="uyaran", gorsel="FB.7.3.1_E4_G1", en=72, metin="<p>Bisikletiyle Toroslar’ı aşan Ferhat, yol kenarında kakaolu bisküvi yiyor. Görselde gördüğünüz çiğneme, sindirimin ilk adımı. Bir süre sonra midesindeki bisküvi artık bisküviye benzemiyor. Saatler sonra ise bir bölümü kanına geçmiş, bir bölümü kalın bağırsağına ulaşmış oluyor.</p><p>Bu yolculuğun üç durağını poşet, bez ve kâğıt havluyla kuracaksınız.</p>"),
  dict(t="iki", b=[
   dict(t="guv", m=["Kullanılan bisküvi ve su yenmez, içilmez.", "Buğday, süt ya da kakao alerjisi olanlar bisküviye dokunmaz, kayıt tutar.", "Dökülen suyu hemen siliniz; sonunda ellerinizi yıkayınız."]),
   dict(t="mal", m=["Kakaolu sade bisküvi: 4 adet", "Kilitli buzdolabı poşeti (1 litrelik): 2 adet", "Su: 100 mL · Dereceli kap · Geniş bardak", "Tülbent (20 cm × 20 cm) · Kâğıt havlu: 4 yaprak", "Cetvel · Süreölçer · Yemek kaşığı"])]),
  dict(t="uyaran", metin=f'<div class="cz">{duzenek("width=172mm")}</div>'),
  dict(t="gorev", no=1, tur="Hipotez kur", k="1. poşet elle yoğrulacak, 2. poşet kıpırdatılmadan bekleyecek. “Poşet yoğrulursa …” diye başlayan bir hipotez yazınız.", satir=2,
       cev="Örnek: Poşet yoğrulursa bisküvi daha küçük parçalara ayrılır. (Yanlış tahmin de deneyle sınanacağı için kabul edilir.)"),
  dict(t="bas", m=["Her poşete dörde bölünmüş 2 bisküvi ile 50 mL su koyunuz. Havasını çıkarıp ağzını sıkıca kapatınız.", "1. poşeti 60 saniye boyunca yavaşça sıkıp bırakınız. Bu sürede 2. poşeti masada bekletiniz.", "Her poşetteki en büyük parçayı poşetin dışından cetvelle ölçünüz.", "Tülbendi bardağın ağzına, ortası çukur kalacak biçimde geriniz. 1. poşetteki karışımı tülbendin üstüne dökünüz.", "3 dakika bekleyiniz. Bardağa geçen sıvıyı dereceli kaba aktarıp ölçünüz.", "Tülbentte kalan posayı iki yaprak havlunun üstüne alınız, iki yaprakla kapatınız. Elinizle 30 saniye bastırıp havluyu açınız."]),
 ],[
  dict(t="gorev", no=2, tur="Değişkenleri belirle", k="İlk üç basamakta karşılaştırılan iki poşetin değişkenlerini yazınız.",
       tablo=dict(yuk=12, bas=["Bağımsız değişken", "Bağımlı değişken", "Kontrol edilen değişken"], satir=[[("?", "Poşetin yoğrulup yoğrulmaması"), ("?", "En büyük parçanın boyu"), ("?", "Bisküvi sayısı, su miktarı, süre")]])),
  dict(t="gorev", no=3, tur="Ölç ve kaydet", k="Ölçümlerinizi ve gördüklerinizi tabloya yazınız.",
       tablo=dict(yuk=11, gen=["74mm", "", ""], bas=["Durak", "Ölçüm", "Görünüş (renk, kıvam)"], satir=[
        ["1. poşet (yoğrulan): en büyük parça", ("?", "2 mm"), ("?", "Koyu, akışkan bulamaç")],
        ["2. poşet (bekletilen): en büyük parça", ("?", "24 mm"), ("?", "Parçalar yumuşak ama duruyor")],
        ["Bardak: bezden geçen sıvı", ("?", "28 mL"), ("?", "Kahverengi, bulanık sıvı")],
        ["Havlu: bastırmadan önce ve sonra posa", ("o", "Ölçülmez"), ("?", "Önce ıslak ve yumuşak, sonra daha kuru ve sıkı; havlu ıslandı")]])),
  dict(t="gorev", no=4, tur="Modeli vücutla eşleştir", k="Modelin her parçasının hangi yapıyı gösterdiğini bulunuz. O yapının vücuttaki görevini yazınız.",
       tablo=dict(yuk=13, gen=["58mm", "38mm", ""], bas=["Modelde", "Vücudumuzda", "Görevi"], satir=[
        [("o", "Bisküvinin elle dörde bölünmesi"), ("o", "Ağız (dişler)"), ("o", "Besini ezip küçük parçalara ayırır.")],
        ["Poşetin sıkılıp bırakılması", ("?", "Mide (kasları)"), ("?", "Besini mide öz suyuyla karıştırıp bulamaç hâline getirir.")],
        ["Sıvının bezden bardağa geçmesi", ("?", "İnce bağırsak"), ("?", "Sindirimi tamamlanan besinleri kana geçirir.")],
        ["Havlunun posadaki suyu çekmesi", ("?", "Kalın bağırsak"), ("?", "Kalan artıklardaki suyu ve mineralleri emer.")]])),
  dict(t="gorev", no=5, tur="Sonuca ulaş", k="1. ve 2. poşetteki ölçümlere dayanarak mide kaslarının sindirime katkısını açıklayınız.", satir=3,
       cev="Yoğrulan poşette en büyük parça 2 mm, bekleyen poşette 24 mm’dir. Kasılıp gevşeyen mide kasları besini parçalar ve sıvıyla karıştırır. Besinin yapısı değişmediği için bu, fiziksel sindirimdir."),
 ],[
  dict(t="gorev", no=6, tur="Modeli tamamla", k="Modelde karaciğer ve pankreas yok. Bu iki organı gösterecek birer parçayı çizimde doğru durağa ekleyiniz; yanlarına ne salgıladıklarını yazınız.", kutu=78, zemin=duzenek("", 1),
       cev="İki parça da bezin bulunduğu ortadaki durağa (ince bağırsak) bağlanır. Örnek: İki damlalık ya da ince hortumlu iki küçük şişe. Karaciğer safra, pankreas ise enzim içeren pankreas öz suyu gönderir. Bisküvi bu organların içinden geçmez."),
  dict(t="gorev", no=7, tur="Modelin sınırını bul", k="Poşette bisküvi yalnız suyla karıştı. Ferhat’ın midesinde ve ince bağırsağında olup bu modelde olmayan sindirim türünü nedeniyle yazınız.", satir=3,
       cev="Modelde kimyasal sindirim yoktur. Suda enzim bulunmadığı için bisküvinin yapısı değişmez, yalnız parçaları küçülür. Vücutta enzimler büyük besin moleküllerini kana geçebilecek küçük moleküllere ayırır."),
  dict(t="gorev", no=8, tur="Hata kaynağını bul", k="Bir grubun 2. poşetindeki en büyük parça 4 mm çıkmış. Sizin sonucunuzdan bu kadar farklı bir ölçüme yol açabilecek bir hata ve çözümünü yazınız.", satir=3,
       cev="Örnek: 2. poşet taşınırken sallanmış ya da ölçerken sıkılmıştır; bekletilen poşete dokunulmadan ölçüm yinelenmelidir. Bisküviyi baştan ufalamak ya da poşeti uzun süre bekletmek de kabul edilir."),
  dict(t="rubrik", m=[["Plan", "Hipotez ya da değişken yok", "Değişkenlerin bir kısmı doğru", "Hipotez ve bütün değişkenler doğru"], ["Ölçüm ve kayıt", "Ölçümler eksik", "Birim ya da gözlem eksik", "Bütün ölçüm ve gözlemler tam"], ["Model ve organ", "Bir eşleştirme doğru", "Organlar doğru, görevler eksik", "Üç organ ve görevi doğru"], ["Modeli tamamlama", "Organlar yanlış durakta", "Yer doğru, salgı eksik", "Yer ve salgılar doğru, sınır açıklanmış"]]),
 ]],
 ogretmen=[
  ("Süreç bileşenleri", "a) nitelikleri tanımlama (4. görev), b) model üzerinde inceleme ve kayıt (2, 3 ve 6. görev), c) görevleri açıklama (4, 5 ve 7. görev)."),
  ("Hazırlık (5 dk)", ["Beş grup için: 20 bisküvi, 10 poşet, 5 parça tülbent, 20 yaprak kâğıt havlu.", "Kremasız, ince bisküvi seçiniz. Kakaolu bisküvi sıvıyı boyar; geçiş gözle görülür.", "Poşetin sızdırmadığını önce suyla deneyiniz."]),
  ("Süre", "Metin ve hipotez 5 dk, işlem ve ölçüm 15 dk, 4 ve 5. görev 10 dk, 6–8. görev 10 dk. Üç dakikalık süzme beklenirken 2. görev yapılır."),
  ("Beklenen sonuç", "Kırmızı sayılar örnek ölçümdür. Bisküvi türüne göre değişir; yoğrulan poşetteki parçaların daha küçük olması ve bezden renkli sıvı geçmesi değişmez."),
  ("Malzeme yoksa", "3. görevin kırmızı değerlerini hazır veri olarak tahtaya yazınız; geri kalan görevler bu veriyle yapılır."),
  ("Kabul edilen farklı yanıtlar", ["4. görev: Poşetin sıkılması için “mide” yeterlidir. Bezin delikleri için “ince bağırsağın çeperi” denebilir.", "6. görev: Parçanın biçimi serbesttir; önemli olan ince bağırsak durağına bağlanmasıdır."]),
  ("Olası yanılgılar ve sorulacak soru", ["“Besin karaciğerden de geçer.” Sorunuz: Çizdiğiniz parçadan durağa giden nedir, bisküvi mi salgı mı?", "“Sindirim yalnız midede olur.” Sorunuz: Modelde bisküviyi ilk bölen neydi?", "“Bulamaç olan besin kimyasal olarak sindirilmiştir.” Sorunuz: Poşete su dışında ne koyduk?"]),
  ("Atık ve temizlik", "Posa organik atığa, havlular çöpe atılır. Tülbent ve poşetler yıkanıp yeniden kullanılır."),
  ("Puanlama", "Dört ölçüt, her biri 1–3 puan. Not = toplam ÷ 12 × 100."),
  ("Destek", "4. görevde organ adlarını karışık sırayla tahtaya yazınız; yalnız görevler yazılsın."),
  ("Zenginleştirme", "Havluyu ikinci kez değiştirip posayı yeniden sıksınlar: Kalın bağırsakta uzun süre kalan artık neden sertleşir?"),
  ("Dayanak", "Program FB.7.3.1. Ferhat’ın öyküsü ve örnek ölçümler kurgudur. Bez yalnız geçişi gösterir; emilim gerçekte canlı bir çeperden olur."),
 ])
