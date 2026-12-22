KART = '<svg viewBox="0 0 680 540" preserveAspectRatio="xMidYMid meet"><circle cx="340" cy="26" r="9" fill="#e6f5ef" stroke="#15936b" stroke-width="2"/><path d="M40 60H640" stroke="#15936b" stroke-width="2" stroke-dasharray="7 6"/><path d="M40 480H640" stroke="#15936b" stroke-width="2" stroke-dasharray="7 6"/><g font-size="15" fill="#444"><text x="40" y="40">Başlık:</text><text x="40" y="512">Kaynak:</text><text x="470" y="512">Tarih:</text></g></svg>'
E = dict(
 kod="FB.7.3.9", sinif=7, tur="Pekiştirme (konu bitince)", baslik="Asfaltçıya Gelen Mesaj Doğru Mu?", bicim="Bireysel çalışma", sure="20 dakika",
 kazanim="Boşaltım sisteminin sağlığı ile ilgili araştırma yapabilme",
 amac="Boşaltım sisteminin sağlığı için araç seçmek, bilgiyi doğrulamak ve doğru biçimde kaydetmek.",
 sayfalar=[[
  dict(t="uyaran", gorsel="FB.7.3.9_E3_G1", en=74, metin="<p>Bekir Usta yaz sıcağında kızgın asfaltın başında yol yapıyor. Yoğun saatlerde su içmeyi unutuyor, tuvalete gitmeyi erteliyor. Yol işçilerinin mesaj grubunda böbrek sağlığı üzerine beş ileti dolaşıyor.</p><p>Bekir Usta, iletilere inanmadan önce küçük bir araştırma yapmak istiyor.</p>"),
  dict(t="gorev", no=1, tur="Aracı eşleştir", k="Her soru için en uygun aracın harfini yazınız. Bir araç açıkta kalacak.",
       ciz='<div style="font-size:9.6pt;line-height:1.45;background:#f5f8f7;padding:1.4mm 3mm;border-radius:1.5mm"><b>A</b> Çalışanlarla anket · <b>B</b> Sağlık Bakanlığının sayfası · <b>C</b> Aile hekimiyle görüşme · <b>D</b> Üç gün tutulan çizelge · <b>E</b> Peynir paketinin etiketi · <b>F</b> Bitki çayı satan sayfanın yorumları</div>',
       tablo=dict(yuk=7.4, gen=["", "18mm"], bas=["Bekir Usta’nın sorusu", "Araç"], satir=[
        ["Bir yetişkin günde en çok ne kadar tuz almalı?", ("?", "B")],
        ["İş günlerinde kaç bardak su içiyorum?", ("?", "D")],
        ["Şantiyedeki on iki kişi tuvalete gitmeyi neden erteliyor?", ("?", "A")],
        ["Benim yaşıma ve sağlığıma göre ne kadar su içmeliyim?", ("?", "C")],
        ["Öğlen ekmeğimin arasına koyduğum peynirin 100 gramında kaç gram tuz var?", ("?", "E")]])),
  dict(t="gorev", no=2, tur="Bilgiyi doğrula", k="Her iletiyi iki kaynakla karşılaştırınız. Doğrulananı ✓, yanlış çıkanı ✗, kaynaklarda bulunmayanı ? ile işaretleyiniz.",
       ciz='<div class="kar" style="--k:2"><div><h4>1. kaynak · Halk sağlığı kitapçığı</h4><p>Sıcakta çalışanlar terle su kaybeder. Susamayı beklemeden, aralıklarla su içmelidirler. Yetişkinlerin günlük toplam tuzu 5 gramın altında olmalıdır. Ekmek ve peynirdeki tuz da bu toplama girer.</p></div><div><h4>2. kaynak · Aile hekimiyle görüşme</h4><p>Tuvalet ihtiyacını sürekli ertelemek idrar kesesini zorlar. Dengeli beslenmek ve hareket etmek boşaltım sistemini de korur. Gereken su miktarı kişiye, işe ve havaya göre değişir.</p></div></div>',
       tablo=dict(yuk=7.4, gen=["", "18mm", "28mm"], bas=["Gruptaki ileti", "İşaret", "Kaynak no"], satir=[
        ["“Susamadıysan su içmene gerek yok.”", ("?", "✗"), ("?", "1")],
        ["“Peynirin tuzu da günlük tuz hesabına girer.”", ("?", "✓"), ("?", "1")],
        ["“İş bitene kadar tuvaleti tutmanın zararı olmaz.”", ("?", "✗"), ("?", "2")],
        ["“Maydanoz suyu böbrekleri bir gecede temizler.”", ("?", "?"), ("?", "Yok")],
        ["“Dengeli beslenme ve hareket boşaltım sistemini korur.”", ("?", "✓"), ("?", "2")]])),
  ],[
  dict(t="gorev", no=3, tur="Kaydı düzelt", k="Bekir Usta’nın araştırma defterindeki üç kayıtta da hata ya da eksik var. Kayıtları kaynaklara göre düzeltiniz.",
       tablo=dict(yuk=19, gen=["68mm", ""], bas=["Defterdeki kayıt", "Düzeltilmiş kayıt"], satir=[
        ["Yemeğe eklediğim tuz 5 gramı geçmesin yeter.", ("?", "Ekmek ve peynirdeki tuz da içinde, günlük toplam tuz 5 gramın altında olmalı.")],
        ["Herkes her gün aynı miktarda su içmeli.", ("?", "Gereken su kişiye, işe ve havaya göre değişir; sıcakta çalışan susamadan, aralıklarla içmeli.")],
        ["Tuvaleti ertelemek keseyi zorlar. (Kaynak: biri söyledi)", ("?", "Bilgi doğru, kaynak eksik. Kaynak: Aile hekimiyle görüşme; hekimin adı ve görüşme tarihi.")]])),
  dict(t="gorev", no=4, tur="Kartı hazırla", k="Şantiye kulübesinin duvarına asılacak bir hatırlatma kartı hazırlayınız. <span style='font-weight:400'>Kartta doğrulanmış üç bilgi, bir çizim, kaynak ve tarih bulunsun.</span>", kutu=120, kutu_gizle=1, zemin=KART,
       cev="Örnek kart: Susamadan, aralıklarla su iç. Ekmeğin ve peynirin tuzunu da say, günde 5 gramı geçme. Tuvalet ihtiyacını erteleme. Kaynak: Halk sağlığı kitapçığı; aile hekimiyle görüşme."),
 ]],
 istem={"FB.7.3.9_E3_G1": "Wide 16:9 scene at a road construction site on a very hot sunny summer day. One middle-aged road worker in an orange vest and white hard hat stands in the centre holding a long rake over fresh black steaming asphalt; a yellow road roller is in the background on the right. Clear sweat drops on his forehead and temples, sweat stains on his shirt. On a folding table under a small sunshade at the left foreground: one full, untouched glass water jug with one upside-down clean glass beside it, one cheese sandwich next to an opened block of white cheese in a plain unlabelled package, one salt shaker, and one smartphone lying face up with a blank glowing screen showing only plain coloured message bubbles. Clean flat vector-style educational illustration, soft natural colors, crisp outlines. No text, no letters, no numbers, no watermark. Do NOT draw any empty box, frame or blank band; the picture fills the whole width."},
 ogretmen=[
  ("Süreç bileşenleri", "Kullanılacak aracı belirleme (1. görev), bilgi bulma ve doğrulama (2. görev), bilgiyi kaydetme (3 ve 4. görev)."),
  ("Uygulama", ["Konu bitince bireysel yapılır: 4 dk, 6 dk, 5 dk, 5 dk.", "Yanıtlar ikili olarak karşılaştırılır; farklı işaretlenen iletide kaynak cümlesi birlikte okunur."]),
  ("1. görevin gerekçesi", "F açıkta kalır: Satıcının sayfasındaki yorumların kimden geldiği bilinmez, satıcı ürününü satmak ister, bilimsel dayanak da yoktur."),
  ("Kabul edilen farklı yanıtlar", ["1. görev: “Bir yetişkin günde en çok ne kadar tuz almalı?” sorusunda C de gerekçelendirilirse kabul edilir; o durumda 4. soru için de C yazılır.", "2. görev: Maydanoz iletisine ✗ koyan öğrenciye sorunuz: Hangi kaynakta yazıyor? İki kaynakta da geçmediği için doğru işaret ? olur; böyle bir bilgi doğrulanmadan kaydedilmez.", "3. görevde anlamı koruyan her düzeltme kabul edilir."]),
  ("Olası yanılgılar ve sorulacak soru", ["“Susamıyorsam vücudumun suya ihtiyacı yoktur.” Sorunuz: Bekir Usta asfaltın başında hangi yolla su kaybediyor?", "“Tuz yalnız tuzluktan gelir.” Sorunuz: Peynir paketinin etiketinde ne yazıyor?", "“Bir bilgiyi çok kişi paylaştıysa doğrudur.” Sorunuz: Paylaşanlar bilgiyi nereden almış?"]),
  ("Puanlama", "1. görev 5, 2. görev 5 (işaret), 3. görev 6 puan (kayıt başına 2), 4. görev 4 puan (üç doğru bilgi 3, kaynak 1); toplam 20 puan."),
  ("Destek", "2. görevde kaynaklardaki su, tuz ve tuvalet sözcüklerini üç renkle çizdiriniz; aynı renkli cümleyi ileti ile karşılaştırsın."),
  ("Zenginleştirme", "Kendi ailelerinden birinin su, tuz ve tuvalet alışkanlığını üç gün izinle kaydedip kartlarındaki önerilerle karşılaştırsınlar."),
  ("Dayanak", "Program FB.7.3.9. Günlük 5 gramın altındaki tuz önerisi Dünya Sağlık Örgütünündür. Bekir Usta, iletiler, kitapçık ve görüşme metni kurgudur."),
 ])
