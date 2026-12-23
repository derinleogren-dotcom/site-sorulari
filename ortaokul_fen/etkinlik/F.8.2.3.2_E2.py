def yer(x, no, a, c, kutu):
    s = f'<rect x="{x}" y="4" width="226" height="222" rx="5" fill="#fff" stroke="#888"/><text x="{x+113}" y="24" font-size="13.5" font-weight="700" text-anchor="middle">{no}. {a}</text><text x="{x+113}" y="42" font-size="12.5" text-anchor="middle">{c}</text><path d="M{x+8} 206H{x+218}" stroke="#8a6230" stroke-width="3"/><path d="M{x+20} 206C{x+20} 150 {x+40} 90 {x+113} 76" fill="none" stroke="#4d8f3a" stroke-width="3"/><path d="M{x+34} 128q-20-6-22-24q22-2 26 14zM{x+62} 90q-8-18 6-30q14 12 2 30z" fill="#8cc474" stroke="#4d8f3a"/>'
    if kutu == "ucgen": s += f'<path d="M{x+138} 96L{x+72} 200H{x+204}Z" fill="#eef7fc" stroke="#3b7ea6" stroke-width="2" stroke-dasharray="6 4"/>'
    if kutu == "kare": s += f'<rect x="{x+86}" y="96" width="104" height="104" fill="#eef7fc" stroke="#3b7ea6" stroke-width="2" stroke-dasharray="6 4"/>'
    return s
TARLA = '<svg viewBox="0 0 700 230" preserveAspectRatio="xMidYMid meet">' + yer(2,1,"Kare karpuzun çekirdeği","Kutu yok","") + yer(237,2,"Kare karpuzun çekirdeği","Üçgen biçimli kutuda","ucgen") + yer(472,3,"Yuvarlak karpuzun çekirdeği","Küp biçimli kutuda","kare") + '</svg>'
E = dict(
 kod="F.8.2.3.2", sinif=8, tur="Yapılandırma (konu sırasında)", baslik="Kare Karpuzun Çekirdeğini Eksek?", bicim="İkili çalışma", sure="30 dakika",
 kazanim="Örneklerden yola çıkarak modifikasyonu açıklar.",
 amac="Dört gerçek örneğin ortak yanlarını bulup modifikasyonu kendi cümlemizle açıklamak.",
 sayfalar=[[
  dict(t="uyaran", gorsel="F.8.2.3.2_E2_G1", en=74, metin="<p>Japonya’nın Zentsuji kentinde vitrinlerde kare karpuzlar satılıyor. Süs için alınan bu karpuzların biri 18 santimetrelik bir küp kadar.</p><p>Manav Levent, bir internet ilanında “Kare karpuz tohumu” görüyor ve almayı düşünüyor. Sizce bu tohumdan ne çıkar? Karar vermeden önce dört örneği inceleyelim.</p>"),
  dict(t="kart", k=2, m=[
   ("Kart 1 · Kare karpuz", [("Ne oluyor", "Küçük karpuz saydam bir küp kutuya konur, kutuyu doldurarak büyür."), ("Genleri", "Kutuya konmadan önceki genleriyle aynı."), ("Sonra", "Aynı dalda, kutusuz bırakılan karpuz yuvarlak olur.")]),
   ("Kart 2 · Beyaz kuşkonmaz", [("Ne oluyor", "Topraktan çıkan sürgünler toprakla örtülür, ışık görmez, beyaz kalır."), ("Genleri", "Aynı kökten çıkan yeşil sürgünlerinkiyle aynı."), ("Sonra", "Örtü kaldırılınca çıkan sürgünler yeşil olur.")]),
   ("Kart 3 · Bonsai çam", [("Ne oluyor", "Çam küçük saksıda yetiştirilir, dalları ve kökleri budanır. Kırk yaşında ama boyu 60 cm."), ("Genleri", "Budanmaya başlanmadan önceki genleriyle aynı."), ("Sonra", "Tohumları ormana ekilince metrelerce boylanan çamlar yetişir.")]),
   ("Kart 4 · Bağlamacının parmağı", [("Ne oluyor", "Parmak uçları yıllarca tele basar, derisi kalınlaşıp nasır olur."), ("Genleri", "Çalmaya başlamadan önceki genleriyle aynı."), ("Sonra", "Çalmayı bırakınca nasır incelir. Çocukları nasırsız doğar.")])]),
  dict(t="gorev", no=1, tur="Örnekleri çözümle", k="Kartlardaki bilgileri tabloya aktarınız. İlk satır örnektir.",
       tablo=dict(yuk=18, gen=["30mm","36mm","","30mm",""], bas=["Örnek", "Değişen özellik", "Buna yol açan çevre koşulu", "Genler değişti mi?", "Koşul ortadan kalkınca ya da yeni kuşakta"], satir=[
        ["Karpuz", ("o","Meyvenin biçimi"), ("o","Kutunun içinde büyümek"), ("o","Hayır"), ("o","Yuvarlak karpuz olur")],
        ["Kuşkonmaz", ("?","Sürgünün rengi"), ("?","Işık görmemek"), ("?","Hayır"), ("?","Yeşil sürgün çıkar")],
        ["Çam", ("?","Ağacın boyu"), ("?","Küçük saksı ve budama"), ("?","Hayır"), ("?","Tohumundan uzun çam yetişir")],
        ["Parmak", ("?","Derinin kalınlığı"), ("?","Sürekli tele basmak"), ("?","Hayır"), ("?","Nasır incelir, çocuğa geçmez")]])),
  ],[
  dict(t="gorev", no=2, tur="Kuralını yaz", k="Bu dört değişikliğin her birine <b>modifikasyon</b> denir. Tablodaki üç ortak yanı kullanarak modifikasyonu kendi cümlenizle açıklayınız.", satir=3,
       cev="Modifikasyon, çevre koşullarının etkisiyle canlının dış görünüşünde (fenotipinde) oluşan değişikliktir. Genlerin yapısı değişmez, bu yüzden yavrulara geçmez. Koşul ortadan kalkınca çoğu zaman değişiklik kaybolabilir."),
  dict(t="gorev", no=3, tur="Tahminini çiz", k="Üç çekirdek, sıcaklığı ve toprağı aynı olan üç tarlada yetiştiriliyor. Kuralınıza göre her bitkide oluşacak karpuzu çiziniz.", kutu=60, zemin=TARLA,
       cev="1. tarla: Yuvarlak karpuz. 2. tarla: Kutunun biçimini alan, üçgen görünüşlü karpuz. 3. tarla: Kare karpuz. Biçimi belirleyen çekirdeğin geldiği karpuz değil, büyüdüğü kutudur."),
  dict(t="gorev", no=4, tur="Kuralını sına", k="İki yeni örnek modifikasyon mudur? Kararınızı ve gerekçenizi yazınız.",
       tablo=dict(yuk=20, gen=["72mm","28mm",""], bas=["Yeni örnek", "Kararımız", "Gerekçemiz"], satir=[
        ["Kampçılar on gün sonra çadırı kaldırıyor. Altında kalan çimler sararmış. Birkaç hafta içinde aynı çimler yeniden yeşeriyor.", ("?","Evet"), ("?","Renk, ışıksız kalınca değişmiş; ışık gelince eski hâline dönmüş. Genler değişmemiş.")],
        ["Kısa bacaklı bir köpek ırkı olan daksundun yavruları hangi evde, hangi mamayla büyürse büyüsün kısa bacaklı oluyor.", ("?","Hayır"), ("?","Kısa bacak çevre koşuluna bağlı değil, genlerle yavruya geçiyor.")]])),
  dict(t="gorev", no=5, tur="Manavı uyar", k="Levent’e “Kare karpuz tohumu” ilanının neden yanıltıcı olduğunu anlatan kısa bir ileti yazınız.", satir=3,
       cev="Örnek: Levent Bey, karpuzu kare yapan tohumu değil, içinde büyüdüğü kutudur. Kare biçim genlerinde yazmaz, bu yüzden tohumla geçmez. Bu tohumu ekerseniz yuvarlak karpuz alırsınız; kare istiyorsanız kutu gerekir."),
 ]],
 ogretmen=[
  ("Uygulama", ["10 dk: Metin, kartlar ve 1. görev. İkilide herkes iki kartı okuyup ötekine anlatır.", "5 dk: 2. görevde önce tek başına yazılır, sonra ortak cümle kurulur.", "7 dk: 3. görev çizilir. Çizimler yan yana konup 1 ile 3 karşılaştırılır.", "8 dk: 4 ve 5. görev."]),
  ("Dikkat", "Modifikasyonun tanımını etkinlikten önce vermeyiniz. 2. görevde “çevre”, “genlerin yapısı değişmez” ve “kalıtsal değil” düşüncelerinin üçü de aranır."),
  ("Kabul edilen farklı yanıtlar", ["2. görev: “Genlerin işleyişi değişir, yapısı değişmez” denebilir.", "3. görev: Karpuzun büyüklüğü ve deseni önemli değildir, biçimine bakılır.", "5. görev: Kutudan söz eden her doğru gerekçe kabul edilir."]),
  ("Olası yanılgılar ve sorulacak soru", ["“Kare karpuzun çekirdeğinden kare karpuz çıkar.” Sorunuz: Çekirdeği ekince kutuyu da ekmiş olur muyuz?", "“Uzun süren değişiklik genlere işler.” Sorunuz: Kırk yıllık bonsainin tohumundan nasıl bir ağaç çıkıyor?", "“Modifikasyon hemen eski hâline döner.” Sorunuz: Olgunlaşmış kare karpuz kutudan çıkınca yuvarlaklaşır mı?"]),
  ("İsteğe bağlı puanlama", "Örnekleri çözümleme, kuralı yazma ve sınama için 1–3 puan; toplam 9 puan."),
  ("Destek", "Her kartta çevre koşulunu mavi, genlerle ilgili bilgiyi sarı kalemle boyatınız; tablo bu renklerden doldurulur."),
  ("Zenginleştirme", "Evde bir hafta içinde bir modifikasyon örneği arayıp fotoğraflasınlar; hangi koşulu değiştirirlerse özelliğin değişeceğini yazsınlar (ör. karanlıkta filizlenen soluk patates sürgünü)."),
  ("Dayanak", "Program F.8.2.3.2. Zentsuji’de yetiştirilen kare karpuzlar yaklaşık 18 cm’lik küplerdir, ham toplandığı için yenmez, süs olarak satılır. Kuşkonmaz, bonsai ve nasır bilinen gerçek örneklerdir; manav, ilan ve üç tarla kurgudur."),
 ],
 istem={"F.8.2.3.2_E2_G1": "Wide 16:9 scene of a watermelon field in Japan at harvest. In the foreground, still attached to green vines on the ground: on the left, one normal round striped watermelon lying free on the soil; in the center, one watermelon growing inside a transparent cube-shaped box with a thin metal frame, filling the box and having a clear cube shape with flat faces and rounded corners; on the right, a smiling farmer with a straw hat kneels, facing left, holding a finished cube-shaped striped watermelon in both hands. Realistic green and dark green stripes. Clean flat vector-style educational illustration, soft natural colors, crisp outlines. No text, no letters, no numbers, no watermark. Do NOT draw any empty box, frame or blank band; the picture fills the whole width."},
)
