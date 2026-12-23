SON = " Horizontal 16:9. Clean flat vector-style educational illustration, soft natural colors, crisp outlines. No text, no letters, no numbers, no watermark. Do NOT draw any empty box, frame or blank band; the picture fills the whole width."
V, X = ("?", "✓"), ("?", "✗")
E = dict(
 kod="FB.6.3.1", sinif=6, tur="Karar etkinliği (konu sonu)", baslik="Resifi Hangi Yavru Kurtarır?", bicim="Grup çalışması (4 kişi)", sure="40 dakika",
 kazanim="Eşeyli ve eşeysiz üremeyi karşılaştırabilme",
 amac="Mercanların iki farklı üreme yolunu karşılaştırmak ve bir resifi yenilemek için en uygun yolu seçmek.",
 sayfalar=[[
  dict(t="uyaran", gorsel="FB.6.3.1_E5_G1", en=74, metin="<p>Mercan, denizde kayaya tutunarak yaşayan bir hayvandır. Mercanların oluşturduğu resifler binlerce canlıya yuva olur.</p><p>Çok sıcak geçen bir yazdan sonra bir resifin yarısı öldü. Deniz her yıl biraz daha ısınıyor. Dalgıç Deniz’in ekibi yeni mercanlar yetiştirecek. Yolu siz seçeceksiniz.</p>"),
  dict(t="kart", k=2, m=[
   ("Kart A · Tek mercandan parça", [("Nasıl", "Sağlam, büyük bir mercan küçük parçalara kırılır. Her parça büyüyüp yeni bir mercan olur."), ("Yavrular", "Hepsi kırılan mercanla aynı özellikleri taşır."), ("Sayı", "2000 yavru"), ("Not", "Parçalar hızlı büyür, çoğu yaşar.")]),
   ("Kart B · Fırtına parçaları", [("Nasıl", "Fırtınanın kopardığı parçalar deniz dibinden toplanır, kayaya yapıştırılır."), ("Yavrular", "Her parça, koptuğu mercanla aynı özellikleri taşır."), ("Sayı", "80 yavru"), ("Not", "Hiçbir mercana dokunulmaz.")]),
   ("Kart C · Yumurtlama gecesi", [("Nasıl", "Mercanlar yılda birkaç gece suya yumurta ve sperm bırakır. Bunlar su yüzeyinden toplanır; birleşince yavrular oluşur."), ("Yavrular", "İki ayrı mercanın özelliklerini farklı biçimlerde alır."), ("Sayı", "3000 yavru"), ("Not", "Yavrular yavaş büyür, bir bölümü ölür.")]),
   ("Kart D · On mercandan parça", [("Nasıl", "On sağlam mercanın her birinden parçalar kırılır, parçalar resife dağıtılır."), ("Yavrular", "Her parça, kırıldığı mercanla aynı özellikleri taşır."), ("Sayı", "1500 yavru"), ("Not", "Parçalar hızlı büyür, çoğu yaşar.")])]),
  dict(t="gorev", no=1, tur="Kartları çözümle", k="Her üye bir kartı gruba anlatsın. Sonra tabloyu birlikte doldurunuz.",
       tablo=dict(yuk=8.6, gen=["16mm", "38mm", "50mm", ""], bas=["Kart", "Bir yavrunun kaç atası var?", "Üreme hücreleri birleşiyor mu?", "Üreme türü (eşeyli / eşeysiz)"], satir=[
        ["A", ("?", "Bir"), ("?", "Hayır"), ("?", "Eşeysiz")], ["B", ("?", "Bir"), ("?", "Hayır"), ("?", "Eşeysiz")],
        ["C", ("?", "İki"), ("?", "Evet (yumurta ve sperm)"), ("?", "Eşeyli")], ["D", ("?", "Bir"), ("?", "Hayır"), ("?", "Eşeysiz")]])),
  dict(t="gorev", no=2, tur="Sıcak yaz oyunu", k="Para atarak iki küçük bahçeyi sınayınız: Tura gelen mercan sıcağa dayanır, yazı gelen ölür. Yaşayan mercan sayısını yazınız.<br><span style='font-weight:400'><b>A bahçesi:</b> 6 mercanın özellikleri aynıdır; altısı için para <b>bir kez</b> atılır. <b>C bahçesi:</b> 6 mercanın özellikleri farklıdır; para <b>her mercan için ayrı</b> atılır. Her yaz 6 mercanla yeniden başlanır.</span>",
       tablo=dict(yuk=9, gen=["52mm", "", "", "", "", ""], bas=["Yaşayan mercan sayısı", "1. yaz", "2. yaz", "3. yaz", "4. yaz", "5. yaz"], satir=[
        ["A bahçesi (6 mercan)", ("?", "6"), ("?", "0"), ("?", "0"), ("?", "6"), ("?", "0")], ["C bahçesi (6 mercan)", ("?", "3"), ("?", "4"), ("?", "2"), ("?", "3"), ("?", "5")]]),
       cev="Sayılar örnektir. A bahçesinde sonuç hep 6 ya da 0’dır; C bahçesinde çoğu yaz en az birkaç mercan yaşar."),
 ],[
  dict(t="gorev", no=3, tur="Ölçütlerle sına", k="Ekibin üç ölçütü var. Kart ölçüte uyuyorsa ✓, uymuyorsa ✗ koyunuz.",
       tablo=dict(yuk=7.6, gen=["", "20mm", "20mm", "20mm", "20mm"], bas=["Ölçüt", "A", "B", "C", "D"], satir=[
        ["Yavrular, atalarından ve birbirlerinden farklı özellikler taşımalı", X, X, V, X], ["Yaşayan hiçbir mercan kırılmamalı", X, V, V, X], ["En az 1000 yavru elde edilmeli", V, X, V, V]])),
  dict(t="gorev", no=4, tur="Kararını savun", k="Üç ölçüte de uyan yolu seçip ekibe öneriniz.",
       tablo=dict(yuk=14, gen=["44mm", ""], bas=["Bölüm", "Grubumuzun yanıtı"], satir=[
        ["<b>Önerimiz</b>", ("?", "Yumurtlama gecesinde toplanan yavrular (C) kullanılmalıdır.")],
        ["<b>Kanıtımız</b> (kart ve oyundan)", ("?", "C’de yavrular farklıdır, mercan kırılmaz, 3000 yavru oluşur. Oyunda C bahçesi hiç bütünüyle yok olmadı.")],
        ["<b>Gerekçemiz</b>", ("?", "Yavrular farklı olunca sıcağa dayanabilenler çıkabilir. Hepsi aynıysa biri ölürken hepsi ölebilir.")]])),
  dict(t="gorev", no=5, tur="Benzerlik ve farkları listele", k="Kartlara bakarak iki üreme türünü karşılaştırınız.",
       tablo=dict(yuk=23, gen=["33%", "34%", "33%"], bas=["Yalnız eşeyli üreme", "İkisinde ortak", "Yalnız eşeysiz üreme"], satir=[[("?", "Üreme hücreleri birleşir.<br>Yavrular atalarından farklı özellikler taşır."), ("?", "Yeni bireyler oluşur.<br>Türün devamı sağlanır."), ("?", "Tek ata yeterlidir.<br>Yavrular atayla aynı özellikleri taşır.")]])),
  dict(t="gorev", no=6, tur="Kararın sınırı", k="Ekibin amacı hangi durumda olsaydı A kartını seçerdiniz? Bir örnek yazınız.", satir=2,
       cev="Örnek: Sıcağa çok dayanıklı olduğu bilinen tek bir mercanın özelliklerini hiç değişmeden, hızlıca çoğaltmak isteseydik."),
  dict(t="rubrik", m=[["Kartları çözümleme", "1–2 kart doğru", "3 kart doğru", "Dört kart doğru"], ["Ölçüt kullanma", "Ölçütlere bakılmamış", "1–2 hatalı işaret", "Tabloda hata yok"], ["Karar ve gerekçe", "Gerekçe yok", "Tek ölçüte dayanıyor", "Ölçütlere ve oyuna dayanıyor"], ["Karşılaştırma", "Tek bölme dolu", "Bir bölme hatalı", "Üç bölme de doğru"]]),
 ]],
 istem={"FB.6.3.1_E5_G1": "Wide underwater view of a coral reef in clear blue sea water with sunlight from above. The left half of the reef is healthy: branching and round corals in orange, purple, yellow and green, with about eight small colourful fish swimming among them. The right half of the reef is dead: the same coral shapes but plain white and pale grey, with no fish at all. In the middle, floating between the two halves, one scuba diver with a mask, a tank and fins faces the white corals and holds a small open mesh basket in one hand. No sharks, no litter." + SON},
 ogretmen=[
  ("Süreç bileşenleri", "a) Özellikleri belirleme (1 ve 2. görev). b, c) Benzerlik ve farklılıkları listeleme (5. görev). 3, 4 ve 6. görev bilgiyi kararda kullandırır."),
  ("Uygulama", ["10 dk: metin, kartlar, 1. görev.", "10 dk: oyun. Bir üye parayı atar, biri sayar, biri yazar.", "12 dk: 3 ve 4. görev; her grup kararını bir cümleyle söyler.", "8 dk: 5 ve 6. görev."]),
  ("Hazırlık", "Grup başına bir madenî para ya da iki yüzü farklı renkte bir pul yeterlidir."),
  ("Kararın anahtarı", "Üç ölçütü birlikte yalnız C karşılar. A ve D hızlı büyüme ve yüksek yaşama oranıyla çeker ama mercan kırılır. D’de on çeşit parça vardır; yine de her parça kendi atasının aynısıdır, atasından farklı yavru oluşmaz."),
  ("Oyun ne gösterir?", "A bahçesinde bir özellik hepsinde ortaktır; dayanıksızsa hepsi birden ölür. C bahçesinde aynı yazda bazıları yaşar. Çok seyrek de olsa C bahçesinde de 0 çıkabilir; bu, modelin şansa dayanmasındandır. Gerçekte dayanıklılık yarı yarıya olmak zorunda değildir."),
  ("Kabul edilen farklı yanıtlar", ["5. görev, ortak: “İkisi de canlılarda görülür”, “Mercan iki yolla da çoğalabilir.”", "5. görev, eşeyli: “Genellikle iki ata vardır.”", "6. görev: “Yalnız birkaç hafta zamanımız olsaydı.”"]),
  ("Olası yanılgılar ve sorulacak soru", ["“Mercan taştır ya da bitkidir.” Sorunuz: Taş yumurta bırakır mı?", "“Hayvanlar yalnız eşeyli ürer.” Sorunuz: A kartındaki parça nasıl yeni mercan oldu?", "“Eşeysiz üreme kötüdür.” Sorunuz: Hangi durumda bütün yavruların aynı olmasını isteriz?"]),
  ("Puanlama", "Dört ölçüt, her biri 1–3 puan. Not = toplam ÷ 12 × 100."),
  ("Destek", "Kartlarda “aynı özellik” sözünü mavi, “farklı biçimlerde” sözünü turuncu çizdiriniz."),
  ("Zenginleştirme", "Oyunu D kartı için kursunlar: 6 mercan 2 atadan üçer parça olsun; para kaç kez atılmalı? (İki kez.)"),
  ("Dayanak", "Program FB.6.3.1. Mercanların kopan parçalarla ve üreme hücreleriyle çoğaldığı, iki yolun da resif yenilemede kullanıldığı bilinir. Ekip, ölçütler ve yavru sayıları kurgudur."),
 ])
