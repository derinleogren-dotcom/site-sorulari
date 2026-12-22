SON = " Clean flat vector-style educational illustration, soft natural colors, crisp outlines. No text, no letters, no numbers, no watermark. Do NOT draw any empty box, frame or blank band; the picture fills the whole width."
HALKA = '''<svg viewBox="0 0 640 290" width="172mm"><rect x="2" y="2" width="636" height="286" rx="10" fill="#f7f7f7" stroke="#999" stroke-width="1.5"/><ellipse cx="275" cy="145" rx="255" ry="133" fill="#e6f5ef" stroke="#15936b" stroke-width="2.5"/><ellipse cx="385" cy="158" rx="125" ry="88" fill="#fff4e0" stroke="#e39a1b" stroke-width="2.5"/>
<g font-size="14" font-weight="700" text-anchor="middle"><text x="215" y="36" fill="#0b5e44">Biyoteknoloji</text><text x="385" y="100" fill="#9a5d00">Genetik mühendisliği</text><text x="572" y="26" fill="#555">İkisi de değil</text></g></svg>'''
E = dict(
 kod="F.8.2.5.1", sinif=8, tur="Pekiştirme (konu bitince)", baslik="Kahvaltı Sofrasında Kaç Laboratuvar Var?", bicim="Bireysel çalışma", sure="15 dakika",
 kazanim="Genetik mühendisliğini ve biyoteknolojiyi ilişkilendirir.",
 amac="Sofradaki ürünlerin nasıl elde edildiğine bakarak genetik mühendisliği ile biyoteknoloji arasında ilişki kurmak.",
 istem={"F.8.2.5.1_E3_G1": "A generous breakfast table on the terrace of a small village guesthouse, seen from slightly above. On the wooden table, clearly separated: a bowl of white yogurt with a spoon, a plate of green and black olives, a plate with white cheese blocks, a round loaf of sourdough bread with two slices cut, two bananas, a small dish of dried apricots, a glass jar of golden honey with a wooden dipper, a jar of cucumber pickles, and a folded newspaper with only grey blurred lines. Behind the table stands one old olive tree whose thick trunk shows a visible graft joint. A middle-aged woman with a headscarf puts a teapot on the table." + SON},
 sayfalar=[[
  dict(t="uyaran", gorsel="F.8.2.5.1_E3_G1", en=74, metin="<p>Pansiyon işleten Nermin Hanım, konuklarına her sabah yöresel kahvaltı hazırlıyor. Bir konuğu “Sofranızda laboratuvardan çıkmış bir şey yoktur herhâlde.” deyince gülümsüyor ve sofradaki yedi şeyin öyküsünü birer karta yazıyor.</p>"),
  dict(t="kart", k=3, m=[
   ("1 · Yoğurt", [("Öyküsü", "Ilık süte bir kaşık yoğurt katılır. İçindeki bakteriler sütü mayalar.")]),
   ("2 · Zeytin", [("Öyküsü", "Yabani zeytin fidanına, iri meyveli bir zeytin ağacından alınan dal aşılanır.")]),
   ("3 · Peynir mayası", [("Öyküsü", "Buzağının sütü pıhtılaştıran enzimini ürettiren gen, küf mantarına aktarılır. Enzimi mantar üretir.")]),
   ("4 · Ekmeklik buğday", [("Öyküsü", "İri taneli ve dayanıklı bitkiler kuşaklar boyunca seçilip çaprazlanır.")]),
   ("5 · Muz", [("Öyküsü", "Beğenilen bir bitkiden alınan küçük parça, laboratuvarda aynı yapıda binlerce fideye çoğaltılır.")]),
   ("6 · Kuru kayısı", [("Öyküsü", "Kayısılar toplanır, ikiye ayrılır ve güneşte kurutulur.")]),
  ]),
  dict(t="kart", k=1, m=[("7 · Gazetedeki haber", [("Öyküsü", "Kalıtsal bir göz hastalığı olan kişinin göz hücrelerine, bozuk genin sağlam kopyası aktarıldı.")])]),
  dict(t="gorev", no=1, tur="Halkalara yerleştir", k="Yedi kartın numarasını şemada ait olduğu bölgeye yazınız. Karar verirken kendinize şunu sorunuz: Canlıdan yararlanılmış mı, canlının genlerine doğrudan müdahale edilmiş mi?", ciz=HALKA,
       cev="Genetik mühendisliği halkası: 3, 7. Yalnız biyoteknoloji halkası: 1, 2, 4, 5. İkisi de değil: 6."),
  ],[
  dict(t="gorev", no=2, tur="Yanlışı düzelt", k="Konuk, gezi günlüğüne aşağıdaki cümleleri yazmış. Cümle doğruysa D, yanlışsa Y yazınız; yanlışlarda altı çizili bölümü düzeltiniz.",
       tablo=dict(yuk=14.5, gen=["", "14mm", "58mm"], bas=["Günlükteki cümle", "D / Y", "Altı çizili bölümün doğrusu"], satir=[
        ["Yoğurt mayalamak bir <u>biyoteknoloji</u> uygulamasıdır.", ("?", "D"), ("?", "")],
        ["Zeytin ağacı aşılanırken ağacın genleri <u>değiştirilir</u>.", ("?", "Y"), ("?", "değiştirilmez")],
        ["Peynir mayası üreten küf mantarı, buzağıya ait bir <u>gen</u> taşır.", ("?", "D"), ("?", "")],
        ["Bütün biyoteknoloji uygulamaları genetik mühendisliğinin <u>içinde</u> yer alır.", ("?", "Y"), ("?", "yalnız bir bölümü içinde")],
        ["Laboratuvarda çoğaltılan muz fideleri birbirinin <u>genetik kopyasıdır</u>.", ("?", "D"), ("?", "")],
        ["Islah çalışmasında istenen özellik <u>birkaç günde</u> elde edilir.", ("?", "Y"), ("?", "kuşaklar boyunca")]])),
  dict(t="gorev", no=3, tur="Yeni kart üret", k="Görseldeki sofradan, kartı olmayan ve yapımında canlıdan yararlanılan bir yiyecek seçiniz. Kartını doldurunuz.",
       tablo=dict(yuk=29, gen=["62mm", ""], bas=["Kartın bölümü", "Yanıtım"], satir=[
        ["<b>Yiyeceğin adı ve yararlanılan canlı</b>", ("?", "Örnek: Turşu. Lahana ya da salatalığın üzerindeki bakterilerden yararlanılır. (Ekmek ve maya mantarı da kabul edilir.)")],
        ["<b>Hangi bölgeye girer? Neden?</b>", ("?", "Yalnız biyoteknoloji halkasına girer. Bakteriden yararlanılır ama genlerine müdahale edilmez.")],
        ["<b>Hangi değişiklik onu genetik mühendisliği halkasına taşırdı?</b>", ("?", "Bakteriye başka bir canlıdan gen aktarılması, örneğin turşuya vitamin üreten bir bakteri kazandırılması.")],
        ["<b>O zaman biyoteknoloji halkasından çıkar mıydı? Neden?</b>", ("?", "Çıkmazdı. Yine canlıdan yararlanılmaktadır; genetik mühendisliği uygulamaları biyoteknolojinin içindedir.")]])),
 ]],
 ogretmen=[
  ("Uygulama", ["5 dk: Metin ve 1. görev. İki komşu şemalarını karşılaştırsın.", "4 dk: 2. görev.", "6 dk: 3. görev; bir iki kart sesli okunur."]),
  ("Yöntem adları", "Kartlarda yöntemin adı bilerek yazılmadı. Sözlü sorunuz: 2 aşılama, 3 gen aktarımı, 4 ıslah, 5 klonlama, 7 gen tedavisi."),
  ("Kabul edilen farklı yanıtlar", ["Bu etkinlikte ölçüt, genlere doğrudan müdahaledir. Klonlamayı genetik mühendisliği içinde sayan kaynaklar vardır; öğrenci 5’i iç halkaya koyup “genetik kopya üretiliyor” gerekçesini yazarsa kabul ediniz.", "3. görevde bal seçilirse arıdan yararlanıldığı, ama balı arının kendisinin yaptığı konuşulur. Gerekçeli yanıt kabul edilir."]),
  ("Olası yanılgılar ve sorulacak soru", ["“Biyoteknoloji yalnız laboratuvarda yapılır.” Sorunuz: Yoğurt mutfakta mayalanırken sütü değiştiren canlı hangisi?", "“Aşılama genleri değiştirir.” Sorunuz: Aşılanan dal hangi ağacın meyvesini verir?", "“İki kavram aynı şeydir.” Sorunuz: 1. kart neden iç halkaya giremiyor?"]),
  ("Puanlama (isteğe bağlı)", "1. görev 7 puan, 2. görev 6 puan, 3. görev 4 puan; toplam 17 puan."),
  ("Destek", "Kartlarda yararlanılan canlının altını yeşil, “gen” sözcüğünü turuncu kalemle çizdiriniz."),
  ("Zenginleştirme", "Evdeki üç ürünün etiketini okuyup aynı şemaya yerleştirsinler; emin olamadıkları ürün için hangi bilgiye gerek olduğunu yazsınlar."),
  ("Dayanak", "Program F.8.2.5.1. Buzağı geni aktarılmış mikroorganizmalarla peynir mayası üretimi dünyada 1990’dan beri uygulanır. Pansiyon öyküsü kurgudur; kartlar Türkiye’deki her ürünün böyle üretildiği anlamına gelmez."),
 ])
