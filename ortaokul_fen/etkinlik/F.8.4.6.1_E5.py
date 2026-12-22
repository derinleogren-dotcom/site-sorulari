SON = " Clean flat vector-style educational illustration, soft natural colors, crisp outlines. No text, no letters, no numbers, no watermark. Do NOT draw any empty box, frame or blank band; the picture fills the whole width."
def serit(dolu):
    X = lambda y: 40 + (y - 1920) * 6
    s = '<svg viewBox="0 0 740 118" width="176mm"><path d="M30 72H712m-11-7l12 7-12 7" fill="none" stroke="#0b5e44" stroke-width="4"/>'
    for y in range(1920, 2031, 10):
        s += f'<path d="M{X(y)} 64v16" stroke="#0b5e44" stroke-width="2"/>' + (f'<text x="{X(y)}" y="97" font-size="13" text-anchor="middle">{y}</text>' if y % 20 == 0 else '')
    if dolu:
        for h, y, dy in (("A", 1926, 0), ("B", 1935, 0), ("C", 1961, 0), ("Ç", 1970, 0), ("D", 2023, 0)):
            s += f'<circle cx="{X(y)}" cy="72" r="5" fill="#c01f1f"/><path d="M{X(y)} 66V44" stroke="#c01f1f"/><text x="{X(y)}" y="24" font-size="15" font-weight="800" text-anchor="middle" fill="#c01f1f">{h}</text><text x="{X(y)}" y="39" font-size="12" text-anchor="middle" fill="#c01f1f">{y}</text>'
    return s + '</svg>'
q = lambda *a: [("?", x) for x in a]
V = ("?", "✓"); X_ = ("?", "✗")
NOK = "……………………"
E = dict(
 kod="F.8.4.6.1", sinif=8, tur="Araştırma ve ürün (konu sonu)", baslik="Müzenin Boş Rafı", bicim="Grup (4 kişi)", sure="40 dakika + evde 1 hafta",
 kazanim="Geçmişten günümüze Türkiye'deki kimya endüstrisinin gelişimini araştırır.",
 amac="Ülkemizdeki kimya endüstrisinin gelişimini kaynaklardan araştırmak ve bulduklarımızı bir müze etiketinde sunmak.",
 istem={"F.8.4.6.1_E5_G1": "Wide 16:9 interior of a small city industry museum, straight front view. A long wooden display shelf with FIVE equal spots lit from above. From left to right: spot 1 a cone-shaped white sugar loaf wrapped at the bottom in blue paper; spot 2 an old greenish glass bottle; spot 3 a small sack of white fertilizer granules, open at the top; spot 4 a red plastic wash basin; spot 5 EMPTY, only a round light spot on the wood. On the right a woman museum curator with white gloves holds a clipboard and looks at the empty spot, thinking." + SON},
 sayfalar=[[
  dict(t="uyaran", gorsel="F.8.4.6.1_E5_G1", en=72, metin="<p>Bir şehir müzesi “Kimya Endüstrimizin Yüz Yılı” sergisini hazırlıyor. Rafta dört eşya duruyor, beşinci yer boş. Müze sorumlusu Feride Hanım iki iş için sizden yardım istiyor: Serginin girişine konacak en önemli eşyayı seçmek ve boş yere sizin araştırdığınız bir ürünü koymak.</p>"),
  dict(t="kart", k=3, m=[
   ("A · Şeker", [("Başlangıç", "1926, Alpullu (Kırklareli)"), ("Ham maddesi", "Yurdumuzda yetişen şeker pancarı"), ("Kullananlar", "Evler, tatlı ve içecek fabrikaları")]),
   ("B · Cam", [("Başlangıç", "1935, Paşabahçe (İstanbul)"), ("Ham maddesi", "Yurdumuzda çıkan kum, soda, kireç taşı"), ("Kullananlar", "Evler, içecek ve ilaç fabrikaları")]),
   ("C · Azotlu gübre", [("Başlangıç", "1961, Kütahya"), ("Ham maddesi", "Havadaki azot"), ("Kullananlar", "Çiftçiler, tarlada")]),
   ("Ç · Plastik ham maddesi", [("Başlangıç", "1970, Yarımca (Kocaeli)"), ("Ham maddesi", "Büyük bölümü yurt dışından alınan petrolün ürünleri"), ("Kullananlar", "Plastik eşya yapan fabrikalar")]),
   ("D · Bor karbür", [("Başlangıç", "2023, Bandırma (Balıkesir)"), ("Ham maddesi", "Yurdumuzda çıkarılan bor"), ("Kullananlar", "Zırh ve aşınmaya dayanıklı parça yapan fabrikalar")]),
   ("E · Sizin ürününüz", [("Başlangıç", NOK), ("Ham maddesi", NOK), ("Kullananlar", NOK)])]),
  dict(t="gorev", no=1, tur="Zaman şeridini kur", k="A, B, C, Ç ve D kartlarının harflerini zaman şeridinde doğru yere yerleştiriniz. Harfin altına yılını yazınız.", ciz="@SERIT@", cev="@CEV@"),
  dict(t="gorev", no=2, tur="Gelişimi oku", k="Kartları zaman sırasıyla karşılaştırıp tablodaki değişimleri birer örnekle yazınız.",
       tablo=dict(yuk=17, gen=["38mm", "", ""], bas=["", "İlk yıllarda (A, B)", "Sonraki yıllarda (C, Ç, D)"], satir=[
        ["<b>Ham madde</b>"] + q("Tarladan ve topraktan alınıyor: pancar, kum.", "Hava, petrol ürünleri ve bor işleniyor."),
        ["<b>Ürün ve kullanan</b>"] + q("Evde doğrudan kullanılan ürünler çok: şeker, cam eşya.", "Tarımın ve başka fabrikaların kullandığı ürünler ekleniyor.")])),
 ],[
  dict(t="gorev", no=3, tur="Giriş eşyasını seç", k="Feride Hanım’ın ölçütlerini karşılayana ✓, karşılamayana ✗ koyunuz. Üçünü de karşılayan eşyayı daire içine alınız.",
       tablo=dict(yuk=6.6, gen=["", "20mm", "20mm", "20mm", "20mm", "20mm"], bas=["Ölçüt", "A", "B", "C", "Ç", "D"], satir=[
        ["Üretimi 1950’den sonra başlamış olmalı.", X_, X_, V, V, V], ["Ham maddesi yurdumuzdan sağlanmalı.", V, V, V, X_, V], ["Başka fabrikalar da üretimde kullanmalı.", V, V, X_, V, ("?", "✓ (seçilen)")]])),
  dict(t="gorev", no=4, tur="Seçimini savun", k="Feride Hanım “Plastik hayatımızı daha çok değiştirdi, girişe onu koyalım.” diyor. Seçtiğiniz eşyayı kartlardan iki kanıtla savununuz.", satir=2,
       cev="Bor karbür (D) girişe konmalıdır. Ham maddesi olan bor yurdumuzda çıkarılır; plastiğin ham maddesinin büyük bölümü ise yurt dışından gelir. Bor karbür 2023’te üretilmeye başlamış, başka fabrikaların kullandığı bir maddedir; endüstrimizin bugün ulaştığı yeri gösterir."),
  dict(t="gorev", no=5, tur="Araştır (evde, 1 hafta)", k="Evinizden bir kimya endüstrisi ürünü seçiniz: sabun, ilaç, boya, deterjan, kâğıt gibi. Ülkemizdeki ilk fabrikasını en az iki kaynaktan araştırıp tabloyu doldurunuz.",
       tablo=dict(yuk=11, gen=["44mm", "", ""], bas=["Sorumuz", "1. kaynak", "2. kaynak"], satir=[
        ["<b>Kaynağın adı ve hazırlayanı</b>"] + q("Örnek: Fabrikanın ya da kurumun kendi tarihçesi", "Örnek: Üniversite yayını, ansiklopedi, müze sitesi"),
        ["<b>İlk fabrika nerede, ne zaman açıldı?</b>"] + q("Örnek: Kâğıt, İzmit, 1936", "Örnek: Kâğıt, İzmit, 1936"),
        ["<b>O günden bugüne ne değişti?</b>"] + q("Örnek: Ürün çeşidi arttı.", "Örnek: Atık kâğıt da ham madde oldu."),
        ["<b>Bu kaynağa neden güvendik?</b>"] + q("Örnek: Bilgiyi kurumun kendisi yayımlamış.", "Örnek: Yazarı, tarihi belli; öteki kaynakla aynı yılı veriyor.")])),
  dict(t="gorev", no=6, tur="Müze etiketini hazırla", k="Boş rafa koyacağınız ürünün etiketini tasarlayınız. Etikette şunlar bulunsun: ürünün resmi, üretime başlandığı yer ve yıl, ham maddesi, endüstrimizin gelişimindeki yeri ve kaynaklar (en çok 40 sözcük).", kutu=49, kutu_gizle=1,
       cev="Örnek: “Kâğıt. Ülkemizin ilk büyük kâğıt fabrikası 1936’da İzmit’te üretime başladı. Ham maddesi odun ve atık kâğıttır. Kitap ve defter kâğıdını yurdumuzda üretmemizi sağladı.” Yanında resim ve iki kaynak. Kart E de bu bilgilerle doldurulur, ürün zaman şeridine eklenir."),
  dict(t="rubrik", m=[["Zaman ve gelişim", "Sıralama yanlış", "Sıralama doğru, değişim eksik", "Sıralama ve iki değişim doğru"], ["Karar", "Kanıt yok", "Tek kanıt", "Ölçütlere dayanan iki kanıt"], ["Araştırma", "Kaynak yok", "Tek kaynak", "En az iki güvenilir kaynak karşılaştırılmış"], ["Müze etiketi", "Üç bilgi eksik", "Bir iki bilgi eksik", "Bütün bilgiler tam ve kısa"]]),
 ]],
 ogretmen=[
  ("Uygulama", ["1. ders, 25 dk: Kartlar okunur, 1–4. görev yapılır, araştırma ürünü seçilir.", "1 hafta: 5. görev evde yapılır. Görevler paylaşılır: iki araştırmacı, bir yazar, bir çizer.", "2. ders, 15 dk: Etiket (6. görev) hazırlanır, duvardaki ortak zaman şeridine asılır, gruplar birbirinin etiketini okur."]),
  ("Güvenlik", "Ürünler açılmaz, karıştırılmaz, denenmez. Bilgi yalnız etiket, kitap ve güvenilir sitelerden toplanır."),
  ("Kararın anahtarı", "Üç ölçütü yalnız D karşılar. Ç, günlük yaşamda en çok görülen ürün olduğu için öğrenciyi çeker; ham maddesi nedeniyle elenir. A ve B 1950’den öncedir; C doğrudan tarlada kullanılır."),
  ("Kabul edilen farklı yanıtlar", ["2. görev: “Fabrikalar yurdun başka yerlerine yayıldı”, “ürün çeşidi arttı” yanıtları da uygundur.", "5. görev: “İlk” sözü kaynaktan kaynağa değişebilir (ilk atölye, ilk fabrika). Neyin ilki olduğu yazıldıysa kabul edilir."]),
  ("Olası yanılgılar ve sorulacak soru", ["“Kimya endüstrisi yalnız ilaç ve deterjan üretir.” Sorunuz: Raftaki hangi eşya fabrikada üretilmemiş?", "“Eski fabrikaların ürünü artık önemsiz.” Sorunuz: Bugün evde şeker ve cam kullanmadığınız gün var mı?", "“İnternette yazıyorsa doğrudur.” Sorunuz: Sayfayı kim, ne zaman yazmış?"]),
  ("Puanlama", "Dört ölçüt, her biri 1–3 puan. Not = toplam ÷ 12 × 100. Her grup, bir başka grubun etiketine “İyi olan” ve “Eklenebilir” diye iki kısa not yazar. Kendi çalışması için de “En çok neyi öğrendim?” sorusunu yanıtlar."),
  ("Destek", "Araştırmada zorlanan gruba kâğıt ya da cam ürününü ve bir kaynağı siz veriniz."),
  ("Zenginleştirme", "Seçtikleri ürünün 2050’de hangi ham maddeyle üretilebileceğini tahmin eden ikinci bir etiket yazsınlar."),
  ("Dayanak", "Program F.8.4.6.1. Üretime başlama yılları gerçektir: Alpullu 1926, Paşabahçe 1935, Kütahya 1961, Petkim Yarımca 1970, Bandırma bor karbür 2023. Müze, sorumlusu ve ölçütler kurgudur."),
 ])
for b in E["sayfalar"][0]:
    if b.get("ciz") == "@SERIT@": b["ciz"] = serit(0); b["cev"] = "Kartlar soldan sağa A, B, C, Ç, D sırasıyla dizilir.<br>" + serit(1).replace('176mm', '140mm')
