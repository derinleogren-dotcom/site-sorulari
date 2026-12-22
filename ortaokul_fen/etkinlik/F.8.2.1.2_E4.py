R = {"A": "#d23b3b", "T": "#f0c02e", "G": "#3f78c4", "C": "#4a9e4a"}
def merdiven():
    z1, z2 = "AGTCAT", "TCAGTA"
    o = '<path d="M20 18H330" stroke="#b98a4a" stroke-width="11" stroke-linecap="round"/><path d="M20 312H330" stroke="#b98a4a" stroke-width="11" stroke-linecap="round"/><path d="M95 18V312M255 18V312" stroke="#777" stroke-width="5"/>'
    for i in range(6):
        y = 48 + i * 46
        o += f'<rect x="98" y="{y-4}" width="154" height="8" fill="#eee" stroke="#888"/>'
        for x, b in ((112, z1[i]), (178, z2[i])):
            if i in (0, 1) or x == 112: o += f'<rect x="{x}" y="{y-11}" width="60" height="22" fill="{R[b]}" stroke="#444"/>'
            else: o += f'<rect x="{x}" y="{y-11}" width="60" height="22" fill="#fff" stroke="#444" stroke-dasharray="4 3"/>'
        for x in (95, 255):
            o += f'<rect x="{x-11}" y="{y-9}" width="22" height="18" fill="#fff" stroke="#444" stroke-width="1.6"/><circle cx="{x}" cy="{y+23}" r="8.5" fill="#8a5fb0" stroke="#4a2c80"/>'
    o += '<g stroke="#555"><path d="M340 18H378M267 48H378M264 71H378M240 94H378M330 312H378"/></g><g font-size="14.5"><text x="384" y="23">Üst çubuk (sabit)</text><text x="384" y="50">Beyaz bant: şeker</text><text x="384" y="76">Hamur topu: fosfat</text><text x="384" y="102">Renkli kâğıt: organik baz</text><text x="384" y="317">Alt çubuk (çevrilir)</text></g>'
    o += '<g font-size="14.5"><g transform="translate(860 0) scale(-1 1)"><path d="M396 268a34 13 0 1 0 52-8" fill="none" stroke="#c01f1f" stroke-width="3"/><path d="M438 253l3 14 12-9z" fill="#c01f1f"/></g><text x="384" y="225">Üstten bakınca saat</text><text x="384" y="242">yönünde çeviriniz</text></g><path d="M40 48V278M34 48h12M34 278h12" stroke="#c01f1f" stroke-width="2"/><text x="30" y="163" font-size="14.5" fill="#c01f1f" text-anchor="middle" transform="rotate(-90 30 163)">Model boyu</text>'
    return f'<svg viewBox="0 0 560 330" width="118mm">{o}</svg>'
E = dict(
 kod="F.8.2.1.2", sinif=8, tur="Model yapımı", baslik="Köprüye İlham Veren Sarmal", bicim="Model yapımı · Grup (4 kişi)", sure="40 dakika",
 kazanim="DNA'nın yapısını model üzerinde gösterir.",
 amac="DNA’nın yapısını gösteren bir model kurmak, modeli ölçütlerle sınamak ve onarmak.",
 sayfalar=[[
  dict(t="uyaran", gorsel="F.8.2.1.2_E4_G1", en=74, metin="<p>Singapur’daki Helix Köprüsü’nden yayalar, birbirine sarılan çelik boruların içinden geçerek yürür. 280 metrelik köprünün tasarımcıları DNA’dan ilham almıştır. Köprüde gece ışıkla yanan harfler de DNA’nın bazlarını gösterir.</p><p>Siz de bu fikrin kaynağını, DNA modelini kuracaksınız.</p>"),
  dict(t="iki", b=[
   dict(t="guv", m=["Makası oturarak kullanınız, elden ele kapalı veriniz.", "Pipet parçalarını ve hamuru ağzınıza götürmeyiniz.", "İpi boynunuza ya da parmağınıza dolamayınız."]),
   dict(t="mal", m=["40 cm’lik 2 kalın ip, 2 kurşun kalem (çubuk)", "6 cm’lik 6 pipet parçası, 12 parça beyaz bant", "Oyun hamurundan 12 küçük top (fosfat)", "2 cm × 4 cm kâğıtlar: 4 kırmızı, 4 sarı, 2 mavi, 2 yeşil", "Cetvel, yapıştırıcı, makas"])]),
  dict(t="gorev", no=1, tur="Modelini planla", k="1. zincirdeki bazların karşısına gelecek bazları yazınız. Renkler: A kırmızı, T sarı, G mavi, C yeşil.",
       tablo=dict(yuk=8.5, gen=["34mm"] + [""] * 6, bas=["Basamak", "1", "2", "3", "4", "5", "6"], satir=[["1. zincir"] + [f"<b>{x}</b>" for x in "AGTCAT"], ["2. zincir"] + [("?", x) for x in "TCAGTA"]])),
  dict(t="mal", ad="Modelin sağlaması gereken ölçütler", m=["İki zincir ve altı basamak olmalı.", "Her nükleotidde bir fosfat, bir şeker, bir organik baz bulunmalı.", "Her basamakta bazlar kurala uygun eşleşmeli.", "Çevrilince iki zincir birbirine sarılmalı, basamaklar kopmamalı."]),
  dict(t="uyaran", metin=f'<div class="cz">{merdiven()}</div>'),
 ],[
  dict(t="bas", m=["Her pipet parçasına plana göre iki renkli kâğıdı yan yana sarıp yapıştırınız.", "İki ipi 6 cm arayla üst kaleme bağlayınız.", "İlk pipeti iplerin arasına koyup iki ucunu beyaz bantla iplere tutturunuz.", "Öteki pipetleri 5 cm aralıkla aynı biçimde ekleyiniz.", "Her bandın altına ipi saracak biçimde bir hamur topu sıkıştırınız.", "İplerin alt uçlarını ikinci kaleme bağlayınız."]),
  dict(t="gorev", no=2, tur="Modelde göster", k="Modelinizden tek bir nükleotid seçip büyük boy çiziniz. Çizimin üzerinde üç parçanın adını yazınız.", kutu=38, kutu_gizle=1,
       cev="Bir hamur topu (fosfat), ona komşu beyaz bant (şeker) ve o şekere bağlı tek bir renkli kâğıt (organik baz). Karşıdaki baz çizilmez; o öteki zincirin nükleotidine aittir."),
  dict(t="gorev", no=3, tur="Ölçütlerle sına", k="Modelinizi dört ölçüte göre denetleyiniz. Eksik varsa düzeltip ne yaptığınızı yazınız.",
       tablo=dict(yuk=8.5, gen=["", "44mm", "56mm"], bas=["Denetim sorusu", "Modelde saydığım", "Eksik ve düzeltmem"], satir=[
        ["Kaç zincir, kaç basamak var?", ("?", "2 zincir, 6 basamak"), ("?", "Gruba göre değişir")],
        ["Kaç fosfat, şeker ve baz var?", ("?", "12, 12 ve 12"), ("?", "")],
        ["Kaç A-T, kaç G-C basamağı var?", ("?", "4 A-T, 2 G-C"), ("?", "")],
        ["Çevrilince kopan basamak oldu mu?", ("?", "0 kopan basamak"), ("?", "")]])),
  dict(t="gorev", no=4, tur="Çevir ve ölç", k="Üst kalemi sabit tutup alt kalemi çeviriniz. Model boyunu (ilk ve son basamak arası) her durumda ölçüp yazınız.",
       tablo=dict(yuk=8.5, gen=["", "33mm", "33mm", "33mm"], bas=["", "Çevrilmemiş", "Yarım tur", "Bir tam tur"], satir=[
        ["Model boyu (cm)", ("?", "25"), ("?", "23"), ("?", "17–18")], ["Basamak sayısı", ("?", "6"), ("?", "6"), ("?", "6")], ["Baz eşleşmeleri değişti mi?", ("?", "Hayır"), ("?", "Hayır"), ("?", "Hayır")]])),
  dict(t="gorev", no=5, tur="Sonuca ulaş", k="Çevirince modelde değişeni ve değişmeyeni ölçümlerinizle açıklayınız.", satir=3,
       cev="İki zincir birbirine sarıldı, ikili sarmal oluştu ve model kısaldı (25 cm’den yaklaşık 17 cm’ye). Basamak sayısı ve baz eşleşmeleri değişmedi; yani dizilişteki bilgi aynı kaldı."),
 ],[
  dict(t="gorev", no=6, tur="Onarım ekibi", k="Modelinizi başka bir grupla değiştiriniz. Gelen modelin 2. zincirindeki yalnız bir bazın rengi gizlice değiştirilmiş; hatayı bulup onarınız.",
       tablo=dict(yuk=13, bas=["Hatalı basamak no", "Hatalı eşleşme", "Onarılmış eşleşme", "Hatayı nasıl anladık?"], satir=[[("?", "Örnek: 3"), ("?", "T-G"), ("?", "T-A"), ("?", "1. zincirdeki T’nin karşısına yalnız A gelebilir.")]])),
  dict(t="gorev", no=7, tur="Düşün ve açıkla", k="Hücrede DNA’daki hataların bir bölümü onarılır. Aynı basamakta iki baz birden değişseydi grubunuz hatayı fark edebilir miydi? Nedeniyle yazınız.", satir=4,
       cev="İki baz birden değişip kurala uyan yeni bir çift oluştursaydı (T-A yerine G-C) hatayı fark edemezdik; çünkü bakacağımız sağlam eş kalmazdı. Tek baz değişince karşısındaki sağlam baz doğrusunu gösterir. Hücrede de her hata onarılamaz."),
  dict(t="gorev", no=8, tur="Modelin sınırı", k="Modelinizin gerçek DNA’ya benzeyen iki, benzemeyen iki yönünü yazınız.",
       tablo=dict(yuk=30, gen=["50%", "50%"], bas=["Benzeyen", "Benzemeyen"], satir=[[("?", "İki zinciri var ve sarmal.<br>A ile T, G ile C eşleşiyor."), ("?", "Yalnız 6 basamağı var; gerçek DNA’da milyonlarca olabilir.<br>Parçaların rengi, büyüklüğü ve maddesi gerçek değil.")]])),
  dict(t="gorev", no=9, tur="Hata kaynağını bul", k="Bir grubun modeli çevrilince yamuk duruyor, iki ip arasındaki uzaklık her yerde aynı kalmıyor. Yapımda ne yanlış gitmiş olabilir?", satir=2,
       cev="Pipetler eşit uzunlukta kesilmemiş, basamak aralıkları eşit alınmamış ya da bant gevşek kaldığı için pipetler kaymış olabilir."),
  dict(t="rubrik", m=[["Plan ve eşleşme", "3 ya da daha çok hatalı eşleşme", "1–2 hatalı eşleşme", "Bütün eşleşmeler doğru"], ["Modelin yapısı", "Fosfat, şeker ya da baz hiç gösterilmemiş", "Bazı nükleotidlerde parça eksik", "Her nükleotid tam, model sarmal oluyor"], ["Sınama ve ölçüm", "Ölçüm yok", "Ölçüm var, düzeltme ya da birim eksik", "Dört denetim ve üç ölçüm tam"], ["Onarım ve açıklama", "Hata bulunamamış", "Hata onarılmış, gerekçe yok", "Onarım eşleşme kuralıyla açıklanmış"]]),
 ]],
 istem={"F.8.2.1.2_E4_G1": "Wide 16:9 view of a modern pedestrian bridge over calm bay water at dusk, seen from inside its entrance looking along the walkway. TWO separate shiny steel tubes wind around the walkway like a double spiral, one tube outside the other, connected to each other by many short straight steel rods at regular spacing. The curved walkway floor runs through the middle of the spiral. Five pedestrians in the distance walk on it. Small round glowing lights in only two colours, red and green, are set in pairs along the floor edge. City skyline in the far background. Clean flat vector-style educational illustration, soft natural colors, crisp outlines. No text, no letters, no numbers, no watermark. Do NOT draw any empty box, frame or blank band; the picture fills the whole width."},
 ogretmen=[
  ("Hazırlık (15 dk)", ["Pipetleri, ipleri ve renkli kâğıtları önceden kesip grup poşetlerine koyunuz; süre ancak böyle yeter.", "İp olarak makrome ya da ayakkabı bağı kalınlığında yumuşak ip uygundur. Esnek lastik kullanılmaz.", "8 grup için: 16 ip, 48 pipet parçası, 96 bant, 96 kâğıt, yaklaşık 200 g oyun hamuru."]),
  ("Süre", ["5 dk: Metin, ölçütler ve plan.", "15 dk: Yapım. İki kişi basamakları, iki kişi ipleri ve hamuru hazırlar.", "10 dk: 2–5. görev.", "10 dk: 6–9. görev; 9. görev eve bırakılabilir."]),
  ("Onarım oyunu", "Modeller değiştirilmeden önce her grup, 2. zincirdeki tek bir bazın üzerine başka renkte kâğıt sarar ve yerini bir kenara yazar. 1. zincir sağlam kabul edilir."),
  ("Beklenen sonuç", "25 cm başlangıç boyudur. Ölçüm ipin yumuşaklığına göre 1–2 cm değişebilir; çevirdikçe boyun kısalması ve basamak sayısının aynı kalması değişmez."),
  ("Malzeme yoksa", "1. sayfadaki şema üzerinde boş bazlar boyanır. 4. görev için şu ölçümleri veriniz: 25 cm, 23 cm, 17 cm. Onarım için 1. zinciri A G T C A T, 2. zinciri T C G G T A olan bir dizi yazınız (hata 3. basamakta)."),
  ("Dikkat", "Bağ adlarına ve nükleotid sayısı hesaplarına girilmez. 3. görevde yalnız modeldeki parçalar sayılır."),
  ("Olası yanılgılar ve sorulacak soru", ["“Basamağın tamamı bir nükleotiddir.” Sorunuz: Basamağın iki yarısı aynı ipe mi bağlı?", "“İki zincir birbirinin aynısıdır.” Sorunuz: 1. basamakta iki ipte de aynı renk mi var?", "“DNA’daki her hata kalıcıdır.” Sorunuz: Onarım ekibi doğru bazı nereden bildi?"]),
  ("Atık", "Hamur kutusuna, ipler ve kalemler yerine döner; kâğıt ve plastik pipetler ayrı geri dönüşüm kutularına atılır."),
  ("Puanlama", "Dört ölçüt, her biri 1–3 puan. Not = toplam ÷ 12 × 100."),
  ("Destek", "Renk anahtarını masaya bırakınız: kırmızının karşısı sarı, mavinin karşısı yeşil."),
  ("Zenginleştirme", "Alt kalemi ters yönde çevirip iki sarmalı karşılaştırsınlar. Helix Köprüsü’nün sarmalı, canlılardaki olağan DNA’nın tersi yöndedir."),
  ("Dayanak", "Program F.8.2.1.2. Helix Köprüsü 2010’da açılmıştır; 280 m uzunluk, DNA ilhamı, ışıklı baz harfleri ve ters yönlü sarmal gerçek bilgilerdir. Ölçümler, model ölçülerinden hesaplanmış örnek değerlerdir."),
 ])
