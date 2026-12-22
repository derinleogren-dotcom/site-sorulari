SON = " Clean flat vector-style educational illustration, soft natural colors, crisp outlines. No text, no letters, no numbers, no watermark. Do NOT draw any empty box, frame or blank band; the picture fills the whole width."
V=("?","✓"); X=("?","✗")
E = dict(
 kod="FB.7.3.4", sinif=7, tur="Karar etkinliği (konu sonu)", baslik="Hangi Duyuru Yayına Girmeli?", bicim="Grup çalışması (4 kişi)", sure="40 dakika",
 kazanim="Kan bağışının toplumsal dayanışma açısından önemini tartışabilme",
 amac="Kan bağışıyla ilgili duyuruların gerekçelerini ve çelişkilerini bulmak, kan bağışının önemini anlatan geçerli bir duyuru yazmak.",
 istem={"FB.7.3.4_E5_G1": "Inside a small local radio studio, front three-quarter view. A woman presenter about forty with headphones sits at the desk before a large studio microphone on the left. In front of her lie exactly four plain sheets of paper spread like a fan, all blank; she points at one of them with a pen. Through the big glass window behind her, a calm town street is visible with a white blood donation bus parked on the right and three adults of different ages waiting in line beside it. A plain round wall clock with only hands, no numerals. Landscape 16:9." + SON},
 sayfalar=[[
  dict(t="uyaran", gorsel="FB.7.3.4_E5_G1", en=70, metin="<p>Yerel radyonun sunucusu Derya, cumartesi günü ilçeye gelecek kan bağışı aracını duyuracak. Dinleyicilerden dört metin gelmiş, yayında ise yalnız 20 saniyelik bir boşluk var.</p><p>Siz yayın kurulusunuz. Bir metni seçecek, sonra kendi duyurunuzu yazacaksınız.</p>"),
  dict(t="mal", ad="Bilgi masası", m=["Kan fabrikada üretilemez, yalnız insandan alınır. Hastanelerde yılın her günü kan gerekir.", "Bir bağıştan alyuvar, kan pulcuğu ve plazma ayrılabilir; en çok üç hastaya ulaşabilir. Kan pulcuğu yaklaşık 5 gün saklanabilir.", "18–65 yaşında, en az 50 kg olan sağlıklı kişiler ön muayeneden sonra bağış yapabilir. Bağış gönüllüdür, karşılığında para ya da hediye verilmez.", "Kan bağışı bir tedavi ya da zayıflama yöntemi değildir."]),
  dict(t="kart", k=2, m=[
   ("Duyuru A", [("Gerekçe", "Bir bağış üç hastaya kadar ulaşabilir."), ("Çağrı", "Cumartesi bağış yapan herkese alışveriş çeki veriyoruz. Çekini almak için gel!"), ("Dinleyici yorumu", "“En ilgi çekici duyuru bu.”")]),
   ("Duyuru B", [("Gerekçe", "Kan üretilemez, kan pulcuğu birkaç günde bozulur. Tanımadığımız bir hasta bize güvenir."), ("Çağrı", "Durumunuz uygunsa düzenli bağışçı olun, gönüllü olarak gelin."), ("Dinleyici yorumu", "“Biraz uzun, sakin bir metin.”")]),
   ("Duyuru C", [("Gerekçe", "Hastanelerde yılın her günü kana gerek vardır."), ("Çağrı", "Bu yüzden yalnız büyük bir deprem olduğunda bağışa gönüllü olun."), ("Dinleyici yorumu", "“Çok duygulandım.”")]),
   ("Duyuru D", [("Gerekçe", "Kan bağışı insanı zayıflatır, kanındaki kirleri temizler."), ("Çağrı", "Zayıflamak ve temizlenmek için gönüllü bağışçı olun."), ("Dinleyici yorumu", "“Bunu bilmiyordum, hemen gelirim.”")])]),
  dict(t="gorev", no=1, tur="Kartları çözümle", k="Her üye bir duyuruyu alsın. Duyurunun dinleyiciyi bağışa hangi nedenle çağırdığını ve bilgi masasındaki hangi bilgiyle uyuştuğunu ya da çeliştiğini yazınız.",
       tablo=dict(yuk=13.5, gen=["22mm", "62mm", ""], bas=["Duyuru", "Dinleyici neden gelsin?", "Bilgi masasına göre"], satir=[
        ["A", ("?", "Hediye çeki almak için"), ("?", "Üç hasta bilgisi doğru; hediye verilmesi, bağışın karşılıksız olmasıyla çelişir.")],
        ["B", ("?", "Tanımadığı hastaya yardım için"), ("?", "Kanın üretilemediği ve kısa süre saklandığı bilgisiyle uyuşur.")],
        ["C", ("?", "Yalnız büyük depremde yardım için"), ("?", "Gerekçe doğru; çağrı “her gün gerekir” bilgisiyle çelişir.")],
        ["D", ("?", "Zayıflamak, temizlenmek için"), ("?", "Yanlış; bağış tedavi ya da zayıflama yöntemi değildir.")]])),
 ],[
  dict(t="gorev", no=2, tur="Ölçütlerle sına", k="Duyuru ölçütü karşılıyorsa ✓, karşılamıyorsa ✗ koyunuz.",
       tablo=dict(yuk=7.4, gen=["", "20mm", "20mm", "20mm", "20mm"], bas=["Yayın ölçütü", "A", "B", "C", "D"], satir=[
        ["Gerekçesindeki bilgi doğru olmalı", V, V, V, X], ["Bağışın karşılıksız oluşuna uymalı", X, V, V, V], ["Çağrısı kendi gerekçesiyle çelişmemeli", V, V, X, V]])),
  dict(t="gorev", no=3, tur="Kararını savun", k="Üç ölçütü de karşılayan duyuruyu seçiniz ve kararınızı savununuz.",
       tablo=dict(yuk=11, gen=["40mm", ""], bas=["Bölüm", "Kurulumuzun yanıtı"], satir=[
        ["<b>İddiamız</b>", ("?", "B duyurusu yayına girmelidir.")], ["<b>Kanıtımız</b>", ("?", "Kan üretilemez, kan pulcuğu yaklaşık 5 gün saklanabilir; B, gönüllü ve düzenli bağış istiyor.")],
        ["<b>Gerekçemiz</b>", ("?", "Bilgisi doğru, karşılık vaat etmiyor, çağrısı gerekçesinden çıkıyor. A hediye vaadiyle, C çelişkisiyle, D yanlış bilgisiyle elenir.")]])),
  dict(t="iki", b=[
  dict(t="gorev", no=4, tur="Çelişkiyi gider", k="C duyurusunun gerekçesine dokunmadan yalnız çağrı cümlesini yeniden yazınız.", satir=2,
       cev="Örnek: “Bu yüzden yalnız afetlerde değil, yıl boyunca düzenli olarak gönüllü bağışçı olun.”"),
  dict(t="gorev", no=5, tur="Kararın sınırı", k="Yayın kurulunun hangi yeni bilgiyi alması, B duyurusunu yayından kaldırmasını ya da değiştirmesini gerektirir?", satir=2,
       cev="Örnek: Aracın cumartesi gelmeyeceğinin ya da bağış koşullarının değiştiğinin öğrenilmesi; metindeki bir bilginin Türk Kızılay kaynaklarıyla uyuşmaması."),
  ]),
  dict(t="gorev", no=6, tur="Kendi duyurunu yaz", k="20 saniyede okunacak (yaklaşık 40 sözcük) bir kan bağışı duyurusu yazınız. Metinde kan bağışını toplumsal dayanışmaya bağlayan bir gerekçe bulunsun.", satir=4,
       cev="Örnek: “Bugün hiç tanımadığınız biri hastanede kan bekliyor. Yarın bekleyen siz ya da yakınınız olabilir. Kan üretilemez, yalnız insandan insana ulaşır. 18 yaşını doldurmuş ve sağlıklıysanız cumartesi günü bağış aracına gelin. Karşılık beklemeden verdiğiniz kan, hepimizi birbirimize bağlar.”"),
  dict(t="gorev", no=7, tur="Seslendir ve denetle", k="Duyurunuzu başka bir gruba okuyunuz. Dinleyen grup süreyi ölçüp tabloyu doldursun.",
       tablo=dict(yuk=8.5, bas=["Süre (saniye)", "Bilgi doğru mu?", "Karşılıksız mı?", "Çelişki var mı?", "Önerimiz"], satir=[[("?", "Örnek: 19"), ("?", "Evet"), ("?", "Evet"), ("?", "Yok"), ("?", "Yaş koşulu da söylensin.")]])),
  dict(t="rubrik", m=[["Çözümleme", "Bir duyuru doğru", "2–3 duyuru doğru", "Dört duyuru da doğru"], ["Ölçüt ve karar", "Karar ölçütlere dayanmıyor", "Karar doğru, gerekçe eksik", "Gerekçe üç ölçüte dayanıyor"], ["Çelişki", "Çelişki bulunmamış", "Bulunmuş, giderilmemiş", "Tutarlı bir çağrı yazılmış"], ["Duyuru metni", "Bilgi yanlış ya da gerekçe yok", "Doğru, dayanışma bağı zayıf", "Doğru, tutarlı, dayanışmaya bağlı"]]),
 ]],
 ogretmen=[
  ("Süreç bileşenleri", "a) mantıksal temellendirme (1 ve 3. görev), b) çelişkileri tespit etme (1, 2 ve 4. görev), c) geçerli fikir oluşturma (4, 6 ve 7. görev)."),
  ("Uygulama", ["5 dk: Metin ve bilgi masası okunur.", "8 dk: 1. görev; her üye bir kartı anlatır.", "13 dk: 2–5. görev.", "14 dk: Duyuru yazılır, eşleşen gruba okunur, süre tutulur."]),
  ("Kararın anahtarı", "Üç ölçüt birlikte alındığında yalnız B kalır. A’daki “üç hasta” bilgisi doğrudur ve öğrenciyi çeker; duyuru hediye vaadiyle elenir. Dinleyici yorumları ölçüt değildir."),
  ("Kabul edilen farklı yanıtlar", ["2. görevde D için “karşılıksız” satırına ✗ koyan, “zayıflama bir karşılık gibi sunuluyor” derse kabul edilir; karar değişmez.", "4. görevde “her gün” ile uyumlu her çağrı doğrudur."]),
  ("Dikkat", "Bağış 18 yaşından sonra yapılır; öğrenciler bağış yapmaya değil, bilgi vermeye yönlendirilir. Bağış yapamayan aile bireyleri için kimse sorgulanmaz. Bu etkinlik sağlık tavsiyesi değildir."),
  ("Olası yanılgılar ve sorulacak soru", ["“Kan yalnız afette gerekir.” Sorunuz: Kan pulcuğu 5 gün dayanıyorsa geçen ay verilen bugün işe yarar mı?", "“Hediye verilirse daha iyi olur.” Sorunuz: Çek için gelen biri, sağlık sorununu görevliden saklar mı?", "“Kan bağışı insanı zayıflatır.” Sorunuz: Bilgi masasında bununla ilgili ne yazıyor?"]),
  ("Puanlama", "Dört ölçüt, her biri 1–3 puan. Not = toplam ÷ 12 × 100."),
  ("Destek", "Duyuru için cümle başları veriniz: “Bugün …”, “Çünkü …”, “Bu yüzden …”."),
  ("Zenginleştirme", "Aynı ölçütlerle organ bağışının önemini anlatan 10 saniyelik bir duyuru yazsınlar."),
  ("Dayanak", "Program FB.7.3.4. Radyo, dinleyici metinleri ve yorumlar kurgudur. Yaş ve kilo koşulu Türk Kızılay’ın duyurduğu genel koşullardır; ilk bağışta üst yaş sınırı daha düşük olabilir."),
 ])
