SON = " Clean flat vector-style educational illustration, soft natural colors, crisp outlines. No text, no letters, no numbers, no watermark. Do NOT draw any empty box, frame or blank band; the picture fills the whole width."
def k(x, y, t, d=""):
    b = 0 if t else 1
    return f'<rect x="{x}" y="{y}" width="136" height="44" rx="8" fill="{"#fff" if b else "#e6f5ef"}" stroke="#15936b" stroke-width="1.8" {"stroke-dasharray=\"6 4\"" if b else ""}/>' + (f'<text x="{x+68}" y="{y+27}" font-size="14" font-weight="700" text-anchor="middle">{t}</text>' if t else "")
ok = lambda x, y, w=26: f'<path d="M{x} {y}h{w}m-8-6l9 6-9 6" fill="none" stroke="#c01f1f" stroke-width="2.4"/>'
SEMA = '<svg viewBox="0 0 680 196" width="174mm"><g font-size="13.5" font-weight="700" fill="#0b5e44"><text x="4" y="14">Erkek üreme sistemi: spermin yolu</text><text x="4" y="116">Dişi üreme sistemi: yumurtadan bebeğe</text></g>' + k(4,24,"Testis")+ok(144,46)+k(178,24,"")+ok(318,46)+k(352,24,"")+ok(492,46)+'<text x="530" y="51" font-size="13.5">vücut dışı</text>'+k(4,126,"")+ok(144,148)+k(178,126,"")+ok(318,148)+k(352,126,"")+ok(492,148)+k(526,126,"Doğum kanalı")+'<g font-size="12.5" text-anchor="middle" fill="#c01f1f"><text x="158" y="190">................................</text><text x="332" y="190">................................</text><text x="506" y="190">................................</text></g></svg>'
q = lambda s: ("?", s)
V = q("✓"); B = q("")
E = dict(
 kod="FB.6.3.5", sinif=6, tur="Yapılandırma (konu sırasında)", baslik="Montaj Kılavuzu Kaybolan Maket", bicim="Grup çalışması (3 kişi)", sure="35 dakika",
 kazanim="İnsanda üremeyi sağlayan yapı ve organlar arasındaki ilişkileri çözümleyebilme",
 amac="Üremeyi sağlayan yapı ve organların birbirine nasıl bağlı olduğunu parça kartlarından kendimiz bulmak.",
 istem={"FB.6.3.5_E2_G1": "A tidy museum model workshop. A female model maker about fifty in a blue work apron stands behind a long wooden table, looking thoughtfully at an open empty folder in her hand. On the table in front of her, exactly four plain plaster teaching models on small round stands, clearly separated, left to right: (1) one single smooth ball; (2) a cluster of about sixteen small balls stuck together like a raspberry; (3) a small curled bean-like embryo teaching model with tiny limb buds; (4) a larger baby-like fetus teaching model, curled, with formed arms and legs, umbilical cord. Behind her, wooden shelves with closed cardboard crates and tools. Neutral textbook style, respectful, front view, landscape 16:9." + SON},
 sayfalar=[[
  dict(t="uyaran", gorsel="FB.6.3.5_E2_G1", en=74, metin="<p>Görme engelli ziyaretçiler için bir müzede dokunularak gezilen bir insan vücudu maketi hazırlanıyor. Maket ustası Selma Hanım üreme sistemi parçalarını açıyor. Fakat montaj kılavuzu kutudan çıkmıyor.</p><p>Elinde yalnız parça kartları var. Her kart, parçanın ne aldığını, ne yaptığını ve ne verdiğini söylüyor.</p>"),
  dict(t="kart", k=3, m=[
   ("Testis", [("Yapar", "Ergenlikten sonra sperm üretir."), ("Verir", "Sperm")]),
   ("Üretra", [("Alır", "Sperm"), ("Yapar", "Spermin geçtiği son yoldur."), ("Verir", "Spermi vücut dışına")]),
   ("Sperm kanalı", [("Alır", "Yeni üretilen sperm"), ("Yapar", "Spermi taşır."), ("Verir", "Spermi son yola")]),
   ("Rahim", [("Alır", "Embriyo"), ("Yapar", "Ergenlikten sonra duvarı her ay kalınlaşır. Embriyo buraya tutunur, fetüs olur, gelişir. Embriyo gelmezse kalınlaşan bölüm kanla birlikte atılır. Buna âdet denir."), ("Verir", "Bebek")]),
   ("Yumurtalık", [("Yapar", "Yumurta hücresi üretir. Ergenlikten sonra genellikle her ay bir yumurta bırakır."), ("Verir", "Yumurta")]),
   ("Yumurta kanalı", [("Alır", "Yumurta ve sperm"), ("Yapar", "İkisi burada birleşir (döllenme), zigot oluşur. Bölünen zigotu taşır."), ("Verir", "Embriyo")])]),
  dict(t="gorev", no=1, tur="Parçaları birleştir", k="Kartlardaki “alır” ve “verir” bilgilerini izleyerek boş kutulara organ adlarını yazınız. Kırmızı noktalı yerlere, okla geçen şeyin adını yazınız.", ciz=SEMA,
       cev="Erkek: Testis → sperm kanalı → üretra. Dişi: Yumurtalık → (yumurta) → yumurta kanalı → (embriyo) → rahim → (bebek) → doğum kanalı. Doğum kanalı aynı zamanda spermin girdiği yoldur."),
  dict(t="gorev", no=2, tur="Görseli kullan", k="Görselde soldan sağa zigot, hücre topu, embriyo ve fetüs modelleri var. Selma Hanım bunları maketin hangi organına koymalı? Tabloya yazınız.",
       tablo=dict(yuk=9, bas=["Tek top (zigot)", "Küçük toplar kümesi", "Kıvrık model (embriyo)", "Bebeğe benzeyen (fetüs)"], satir=[[q("Yumurta kanalı"), q("Yumurta kanalı"), q("Rahim"), q("Rahim")]])),
 ],[
  dict(t="gorev", no=3, tur="Örüntüyü bul", k="Her organın yaptığı işi ✓ ile işaretleyiniz. <span style='font-weight:400'>Doğum kanalı, spermin girdiği ve bebeğin çıktığı yoldur.</span>",
       tablo=dict(yuk=7, gen=["46mm", "", "", ""], bas=["Organ", "Üreme hücresi üretir", "Taşır ya da yol olur", "Bebeğin gelişmesini sağlar"], satir=[
        [("o", "Testis"), ("o", "✓"), ("o", ""), ("o", "")],
        ["Sperm kanalı", B, V, B], ["Üretra", B, V, B], ["Yumurtalık", V, B, B], ["Yumurta kanalı", B, V, B], ["Rahim", B, B, V], ["Doğum kanalı", B, V, B]])),
  dict(t="gorev", no=4, tur="Kuralını yaz", k="Tabloya ve şemaya bakarak iki cümle yazınız: Erkek ve dişi sistemde ortak olan işler nelerdir? Bir organın işi, sıradaki organı nasıl etkiler?", satir=4,
       cev="İki sistemde de üreme hücresi üreten bir organ (testis, yumurtalık) ve bu hücreleri taşıyan kanallar vardır; dişide ayrıca bebeğin geliştiği rahim bulunur. Organlar bir zincir gibi çalışır: Bir organın verdiğini sıradaki alır, biri işini yapmazsa sıradaki de yapamaz."),
  dict(t="gorev", no=5, tur="Kuralını sına", k="Kuralınızı iki yeni durumda kullanınız.",
       tablo=dict(yuk=14, gen=["58mm", "", ""], bas=["Yeni durum", "Yumurta kanalında ne olur?", "Rahimde ne olur?"], satir=[
        ["<b>1.</b> Yumurtalık yumurta bıraktı ama yumurta spermle karşılaşmadı.", q("Döllenme olmaz, zigot oluşmaz."), q("Embriyo gelmez; kalınlaşan bölüm kanla atılır (âdet).")],
        ["<b>2.</b> Testislerde sperm üretilmiyor. Yumurta kanala geldi.", q("Sperm gelmediği için döllenme olmaz."), q("Embriyo gelmez, bebek gelişmez.")]])),
  dict(t="gorev", no=6, tur="Montaj hatasını bul", k="Çırak, yumurta kanalını kutuda unutup yumurtalığı doğrudan rahme yapıştırmış. Bu makette hangi iki iş anlatılamaz? Yazınız.", satir=2,
       cev="Sperm ile yumurtanın birleşmesi (döllenme) ve bölünen zigotun rahme taşınması anlatılamaz. Bu iki iş yumurta kanalında gerçekleşir."),
  dict(t="gorev", no=7, tur="Sesli rehberi yaz", k="Ziyaretçi parmağını rahim parçasına koyunca iki cümlelik bir ses duyacak. Metni, rahmin başka bir organla ilişkisini de anlatacak biçimde yazınız.", satir=3,
       cev="Örnek: “Şu an rahme dokunuyorsunuz. Yumurta kanalından gelen embriyo burada tutunur, gelişir ve bebek doğum kanalından dünyaya gelir.”"),
 ]],
 ogretmen=[
  ("Süreç bileşenleri", "a) yapı ve organları şemada belirleme (1, 2), b) aralarındaki ilişkileri belirleme (3–7)."),
  ("Uygulama", ["15 dk: 1 ve 2. görev. Her üye iki kart okur; kartları kesip masada dizmek de uygundur.", "12 dk: 3–5. görev. 4. görevde önce herkes kendi cümlesini yazar.", "8 dk: 6 ve 7. görev; sesli rehber metinleri okunur."]),
  ("Saygılı dil", "Organ adları bilimsel adlarıyla, doğal bir sesle söylenir. Kişisel soru sorulmaz, öğrenciden kendi bedeniyle ilgili bilgi istenmez. Merak edilen sorular adsız kâğıtla bir kutuda toplanabilir."),
  ("Dikkat", "Kural öğrenciye baştan verilmez, 4. görevde kendisi yazar. Kart sırası bilerek karışıktır. Doğum kanalının bilimsel adı vajinadır."),
  ("Kabul edilen farklı yanıtlar", ["2. görev: Hücre topu için “yumurta kanalından rahme geçerken” denirse kabul edilir.", "3. görev: Yumurta kanalı için “döllenmenin olduğu yer” notu eklenebilir."]),
  ("Olası yanılgılar ve sorulacak soru", ["“Döllenme rahimde olur.” Sorunuz: Hangi kart hem yumurtayı hem spermi alıyor?", "“Âdet bir hastalıktır.” Sorunuz: Rahim kartında duvar neden atılıyor?", "“Yumurta her ay bebeğe dönüşür.” Sorunuz: Zigot oluşması için kanalda kimler karşılaşmalı?"]),
  ("İsteğe bağlı puanlama", "Parçaları birleştirme, kuralı yazma ve sınama için 1–3 puan; toplam 9 puan."),
  ("Destek", "1. görevde yumurtanın yolunu parmakla izletiniz; “Bu kart ne verdi? Bunu alan kart hangisi?” diye sorunuz."),
  ("Zenginleştirme", "Yumurta kanalı için de iki cümlelik sesli rehber metni yazsınlar."),
  ("Dayanak", "Program FB.6.3.5. Müze ve Selma Hanım kurgudur. Kart metinleri ders kitabı düzeyinde sadeleştirilmiştir."),
 ])
