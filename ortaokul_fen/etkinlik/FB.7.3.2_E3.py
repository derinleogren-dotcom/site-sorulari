SON = " Clean flat vector-style educational illustration, soft natural colors, crisp outlines. No text, no letters, no numbers, no watermark. Do NOT draw any empty box, frame or blank band; the picture fills the whole width."
E = dict(
 kod="FB.7.3.2", sinif=7, tur="Pekiştirme (konu bitince)", baslik="Babaannenin Öğüt Defteri Doğru mu?", bicim="Bireysel", sure="15 dakika",
 kazanim="Sindirim sisteminin sağlığı için yapılması gerekenler konusunda bilgi toplayabilme",
 amac="Sindirim sağlığıyla ilgili öğütleri iki kaynakla doğrulamak, yanlışları düzeltmek ve eksik bilgi için araştırma planı yapmak.",
 istem={"FB.7.3.2_E3_G1": "A cosy Turkish village kitchen at lunch time, eye-level view. On the left an elderly grandmother with a headscarf sits at a wooden table turning the page of an old open notebook whose pages show only tiny drawings of a carrot and a soap bar. On the right a boy about twelve sits at the same table gulping his food very fast: both cheeks are puffed out, a big spoon is raised to his mouth, crumbs are flying, his eyes are on the ball he holds under his arm. On the table: a bowl of bean stew, a bowl of salad, two slices of bread, a jug of water. Landscape 16:9." + SON},
 sayfalar=[[
  dict(t="uyaran", gorsel="FB.7.3.2_E3_G1", en=82, metin="<p>Babaanne Zehra Hanım, annesinden kalan defterdeki sofra öğütlerini torunu Ege’ye okuyor. Ege merak ediyor: “Bunların hepsi doğru mu?”</p><p>Birlikte iki kaynağa başvuruyorlar. Aile sağlığı merkezinden bir broşür alıyor, bir diyetisyenle görüşüp not tutuyorlar.</p>"),
  dict(t="kart", k=2, m=[
   ("Kaynak 1 · Aile sağlığı merkezi broşürü", [("Öğün", "Kahvaltı ve öteki öğünler atlanmamalı."), ("Yeme biçimi", "Besinler yavaş yenmeli, iyi çiğnenmeli."), ("Besin", "Sebze, meyve ve kuru baklagil gibi lifli besinlere her gün yer verilmeli."), ("Temizlik", "Yemekten önce eller sabunla yıkanmalı.")]),
   ("Kaynak 2 · Diyetisyenle görüşme notu", [("Öğün", "Öğün atlamak beslenme düzenini bozar."), ("Yeme biçimi", "İyi çiğnenen lokma daha kolay sindirilir."), ("Besin", "Lif, bağırsakların düzenli çalışmasına yardım eder."), ("Hareket", "Yemekten hemen sonra koşulmaz, bir süre beklenir. Hafif yürüyüş yapılabilir.")])]),
  dict(t="gorev", no=1, tur="Doğrula ve sınıfla", k="Kaynak öğüdü destekliyorsa ✓, öğüde karşı çıkıyorsa ✗, bu konuda bilgi vermiyorsa – koyunuz. Son sütuna “kalsın”, “düzeltilsin” ya da “araştırılsın” yazınız.",
       tablo=dict(yuk=16, gen=["86mm", "25mm", "25mm", ""], bas=["Defterdeki öğüt", "Kaynak 1", "Kaynak 2", "Kararım"], satir=[
        [("o", "1. Lokmanı iyi çiğne, acele etme."), ("o", "✓"), ("o", "✓"), ("o", "Kalsın")],
        ["2. Sofradan kalkar kalkmaz koş, yediğin erisin.", ("?", "–"), ("?", "✗"), ("?", "Düzeltilsin")],
        ["3. Sebzeyi, kuru fasulyeyi sofradan eksik etme.", ("?", "✓"), ("?", "✓"), ("?", "Kalsın")],
        ["4. Sabah bir şey yeme, miden dinlensin.", ("?", "✗"), ("?", "✗"), ("?", "Düzeltilsin")],
        ["5. Elini sabunlamadan sofraya oturma.", ("?", "✓"), ("?", "–"), ("?", "Kalsın")],
        ["6. Yemeğin üstüne karpuz yeme.", ("?", "–"), ("?", "–"), ("?", "Araştırılsın")]])),
 ],[
  dict(t="gorev", no=2, tur="Yanlışı düzelt", k="“Düzeltilsin” dediğiniz iki öğüdü doğru biçimde yeniden yazınız. Her birinin yanına sindirim sağlığıyla ilgili gerekçenizi ekleyiniz.",
       tablo=dict(yuk=27, gen=["18mm", "", ""], bas=["Öğüt no.", "Doğru öğüt", "Gerekçem"], satir=[
        [("?", "2"), ("?", "Yemekten sonra bir süre bekle, sonra koş. İstersen hafifçe yürü."), ("?", "Ağır harekette kaslara daha çok kan gider; mide ve bağırsakların çalışması zorlaşabilir.")],
        [("?", "4"), ("?", "Sabah kahvaltını yap, öğün atlama."), ("?", "Düzenli öğünler sindirim sisteminin düzenli çalışmasına yardım eder. İki kaynak da bunu söylüyor.")]])),
  dict(t="gorev", no=3, tur="Görseli yorumla", k="Görselde Ege’nin sofradaki davranışını inceleyiniz. Ona defterdeki hangi öğüdü, neden hatırlatırdınız?", satir=4,
       cev="1. öğüt. Ege ağzını doldurmuş, hızlı hızlı yiyor. İyi çiğnenmeyen besin büyük parçalar hâlinde yutulur; sindirimi zorlaşır, midede ağırlık hissi olabilir. (Yemekten sonra topla koşacağını düşünen, 2. öğüdün düzeltilmiş hâlini de hatırlatabilir.)"),
  dict(t="gorev", no=4, tur="Araştırma fişini doldur", k="İki kaynak da 6. öğüt için bilgi vermiyor. Bu öğüdü araştıracağınız fişi tamamlayınız.",
       tablo=dict(yuk=18, gen=["58mm", ""], bas=["Fişteki bölüm", "Yazdığım"], satir=[
        ["<b>Araştırma sorum</b>", ("?", "Örnek: Yemekten hemen sonra karpuz yemek sindirimi zorlaştırır mı?")],
        ["<b>Başvuracağım kaynak</b>", ("?", "Örnek: Sağlık Bakanlığının beslenme rehberi")],
        ["<b>Bilgiyi doğrulama yolum</b>", ("?", "Örnek: Bulduğum bilgiyi bir diyetisyene sorar, iki kaynağı karşılaştırırım.")],
        ["<b>Kaydederken yazacaklarım</b>", ("?", "Örnek: Bilginin kısa özeti, kaynağın adı, tarihi, görüştüğüm kişi")]])),
 ]],
 ogretmen=[
  ("Süreç bileşenleri", "a) araç belirleme (4. görev), b) bilgi bulma (1. görev), c) doğrulama (1 ve 2. görev), ç) kaydetme (4. görev)."),
  ("Uygulama", ["3 dk: Metin ve iki kaynak okunur.", "5 dk: 1. görev bireysel yapılır, eşler kararlarını karşılaştırır.", "7 dk: 2–4. görev. Süre yetmezse 4. görev evde tamamlanır."]),
  ("Kabul edilen farklı yanıtlar", ["5. öğüt için “araştırılsın” diyen, “tek kaynak yetmez” gerekçesini yazmışsa kabul edilir.", "3. görevde görselden bir ayrıntı (dolu yanaklar, kaşık, dökülen kırıntı) belirtilmelidir.", "4. görevde tarihi ve yazarı belli her güvenilir kaynak kabul edilir."]),
  ("Olası yanılgılar ve sorulacak soru", ["“Eskiden beri söylenen öğüt doğrudur.” Sorunuz: 4. öğüt de eskiden kalma, kaynaklar ne diyor?", "“Kaynakta yazmıyorsa yanlıştır.” Sorunuz: Broşürde koşmaktan söz edilmiyor; bu, koşmanın zararsız olduğunu gösterir mi?", "“Lifli besin hemen kana geçer.” Sorunuz: Kaynak 2’ye göre lif nerede işe yarıyor?"]),
  ("Puanlama", "1. görevde her öğüt satırı 1 puan (5), 2. görevde her düzeltme 1 ve her gerekçe 1 puan (4), 3. görev 2 puan, 4. görevde her bölüm 1 puan (4). Toplam 15 puan."),
  ("Destek", "1. görevde kaynak kartlarında ilgili cümleyi aynı renkle çizdiriniz; önce yalnız 2, 3 ve 4. öğüt yapılabilir."),
  ("Zenginleştirme", "Ailelerinden bir sofra öğüdü dinleyip aynı fişle doğrulasınlar."),
  ("Dikkat", "Hastalık adlarına girilmez; amaç bilginin nasıl doğrulandığını görmektir. Karpuz öğüdü için kesin karar istenmez."),
  ("Dayanak", "Program FB.7.3.2. Kişiler, defter, broşür ve görüşme notu kurgudur; içerdikleri öneriler genel beslenme önerileriyle uyumludur."),
 ])
