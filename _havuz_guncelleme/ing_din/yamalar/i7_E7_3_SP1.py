# İngilizce 7 · E7.3.SP1
def yen(kurgu, alan, neden, kok, s, ilke, veri, sonuc, g=None, uyaran="metin", islev=None, zorluk=None, tip=None, istem=None, **k):
    d = dict(karar="yenile", kurgu=kurgu, baglam_alani=alan, neden=neden, kok=kok, **s, ilke=ilke, veri=veri, sonuc=sonuc, uyaran=uyaran,
             gorsel_kaynak=None, cizim_tarif=None, tip=tip or ("Görselli · " if g else "Bağlam · ") + alan, kok_tipi="olumlu", **k)
    if g: d.update(g=g, gorsel_islev=islev)
    else: d["gorsel"] = None
    if zorluk: d["zorluk"] = zorluk
    if istem: d["istem"] = istem
    return d
def onar(a, b, c, harf, **k): return dict(karar="onar", celdiriciler=dict(zip([h for h in "ABCD" if h != harf], (a, b, c))), **k)
BT = []
BO = []
def _grafik(yol, baslik, xler, ds, birim, ymax, adim, xadi=None, kay=None):
    """Çizgi grafik: ilk nokta eksenden içeride, sayı etiketleri çizgiye değmez (kay: {sıra: (dx, dy)})."""
    W, H, svg, Y = F.W, 820, [], F.Yazi()
    F.baslik_bandi(svg, Y, 50, 20, W - 100, 76, baslik, "#2F7D4F", boy=36)
    svg.append(F.rect(30, 110, W - 60, H - 130, "#FFFFFF", rx=16, sw=2))
    x0, x1, y0, y1 = 170, W - 80, 180, H - (150 if xadi else 110)
    for v in range(0, ymax + 1, adim):
        yy = y1 - (y1 - y0) * v / ymax
        svg.append(F.line(x0, yy, x1, yy, sw=1.2, color="#C9CED6")); Y(60, yy - 20, 95, 40, str(v), boy=30, hiza="sag", dikey="orta")
    Y(60, 122, 500, 40, birim, boy=28, italik=True)
    svg += [F.line(x0, y0 - 10, x0, y1, sw=3), F.line(x0, y1, x1, y1, sw=3)]
    dx = (x1 - x0 - 200) / (len(ds) - 1); N = [(x0 + 100 + i * dx, y1 - (y1 - y0) * d / ymax) for i, d in enumerate(ds)]
    svg.append('<polyline points="%s" fill="none" stroke="#2F6FB5" stroke-width="7" stroke-linejoin="round"/>' % " ".join(f"{a:.1f},{b:.1f}" for a, b in N))
    for i, ((a, b), d) in enumerate(zip(N, ds)):
        kx, ky = (kay or {}).get(i, (0, -42)); svg.append(F.circle(a, b, 12, "#2F6FB5", sw=2.5))
        Y(a + kx - 50, b + ky - 22, 100, 44, str(d), boy=34, kalin=True, hiza="orta", dikey="orta", renk=(31, 78, 130))
        Y(a - 140, y1 + 14, 280, 46, xler[i], boy=32, kalin=True, hiza="orta")
    if xadi: Y(x0, y1 + 62, x1 - x0, 40, xadi, boy=28, italik=True, hiza="orta")
    F.ciz(yol, H, svg, Y)


def _tatil(yol):
    pr = F.K.parca
    def plaj(x, y, w, h): return pr("ap_sahil", x + w / 2, y + h, yukseklik=h) + pr("zeynep_yan_yuruyen", x + w / 2, y + h - 12, yukseklik=h * .68)
    def deniz(x, y, w, h):
        su = y + 330   # su çizgisi: yüzücünün kendi su şeridi iki yandan kırpılır, altı denizle örtülür
        dal = "".join(f'<path d="M{x + a},{y + b} q22,-16 44,0 t44,0" fill="none" stroke="#DCEEFA" stroke-width="5"/>' for a, b in [(60, 400), (330, 385), (190, 450), (380, 470), (40, 480)])
        ps = pr("zeynep_yan_yuzen", x + w / 2, su + 22, genislik=w * 1.12)
        return F.rect(x, y, w, h, "#DDF1FB", sw=.01) + F.circle(x + w - 90, y + 80, 42, "#FBD85D", sw=2.5) + ps + F.rect(x, su, w, h, "#62B2E3", sw=.01) + dal
    def yemek(x, y, w, h):
        pen = F.rect(x + w / 2 - 95, y + 45, 190, 140, "#22365E", sw=5) + F.circle(x + w / 2 + 45, y + 90, 20, "#F8EBB0", sw=1) + F.line(x + w / 2, y + 45, x + w / 2, y + 185, sw=5)
        return F.rect(x, y, w, h, "#FBEBD3", sw=.01) + F.rect(x, y + h - 90, w, 90, "#C9976B", sw=.01) + pen + pr("zeynep_yan_oturan", x + 140, y + h - 25, yukseklik=300) + pr("yemek_masasi_yan", x + 325, y + h - 22, genislik=290)
    F.paneller(yol, [plaj, deniz, yemek], sutun=3, etiketler=["I", "II", "III"], H=540)


def _telefon(yol):
    svg, Y = [], F.Yazi()
    def oda(i, x, duvar, zemin, kisi, ayna):
        return F.kirp(f"oda{i}", x, 0, 800, 900, F.rect(x, 0, 800, 900, duvar, sw=.01) + F.rect(x, 760, 800, 140, zemin, sw=.01)
            + F.rect(x + (70 if i == 0 else 530), 330, 200, 230, "#22365E", sw=6) + F.circle(x + (215 if i == 0 else 675), 390, 24, "#F8EBB0", sw=1) + F.line(x + (170 if i == 0 else 630), 330, x + (170 if i == 0 else 630), 560, sw=5)
            + F.K.parca(kisi, x + 400, 870, yukseklik=590, ayna=ayna))
    svg += [oda(0, 0, "#FDF1DC", "#D2A679", "elif_yan_telefon", False), oda(1, 800, "#E3EEE0", "#A9805B", "zeynep_yan_telefon", True), F.rect(792, 0, 16, 900, "#FFFFFF", sw=3)]
    for x, m, tx in ((60, "How was your weekend?", 400), (860, "It was great! ____________", 1200)):
        svg.append(F.K.konusma_balonu(x, 30, 680, 170, tx, 262)); Y(x + 30, 40, 620, 150, m, boy=46, hiza="orta", dikey="orta")
    for x, ad in ((560, "Elif"), (890, "Zeynep")):
        svg.append(F.rect(x, 800, 170, 60, "#FFFFFF", rx=30, sw=2.5)); Y(x, 800, 170, 60, ad, boy=34, kalin=True, hiza="orta", dikey="orta")
    F.ciz(yol, 900, svg, Y)


T = {
1: onar("Saati doğru okur ama geçmiş gün için geniş zaman kullanır.", "Futbol oynadığı 11 a.m. satırını müze satırı sanır.", "Kahvaltı saatini akşamki filmin saati sanır.", "A",
  veri="Çizelgede 2 p.m. satırında 'visited the museum' yazar ve olay geçen cumartesi olmuştur.", sonuc="I visited the museum at 2 p.m."),
2: yen("KG17", "tiyatroda elektrik kesintisi", "1, 13 ve O1 ile aynı saatli gün çizelgesi",
  "Defne is an actress. She describes an evening in her theatre with three notes, but one note is missing.\n\n**What does Defne say for the missing part?**",
  sec("C", "We finished the play with the lights of our phones.", [("We learned our words two months before the play.", "Oyundan önceki hazırlığı anlatır; ışıklar söndükten sonrasını değil."), ("We are going to play again in the same theatre.", "Gelecekteki bir planı söyler; boşluk geçmiş bir olay ister."), ("We went home early because nobody came to the play.", "Alkışlayan izleyicilerle çelişir; salonda insanlar vardır.")]),
  "Eksik olay bir öncekinin sonucu, bir sonrakinin nedeni olmalıdır.", "Işıklar söndü → ? → izleyiciler beş dakika alkışladı. Alkışın nedeni oyunu sürdürmeleridir.", "Zinciri tamamlayan cümle C'dir.",
  lambda y: K8.akis(y, ["The lights in the theatre went out in the middle of the play.", "?", "Everybody stood up and clapped for five minutes."], baslik="My best evening"), "akış", "Eksik parçanın önündeki ve arkasındaki olaylar yalnız şemadadır."),
3: onar("Üç fotoğrafı sondan başa doğru anlatır.", "Birinci ve ikinci fotoğrafın yerini değiştirir.", "Tek bir tatil gününü her gün yapılan bir iş gibi anlatır.", "A",
  secenekler=["First we went to the beach. Then we swam. Finally, we had dinner.", "First we had dinner. Then we swam. Finally, we went to the beach.", "First we swam. Then we went to the beach. Finally, we had dinner.", "First we go to the beach. Then we swim. Finally, we have dinner."],
  sonuc="Fotoğrafların sırasını geçmiş zamanla veren cümle A'dır.",
  gorsel_islev="Olayların sırası yalnız üç fotoğraftadır.", g=_tatil,
  istem="Three holiday photos side by side, each in a white frame, with the same 13-year-old girl: dark brown ponytail. Left photo: morning, she arrives at a sandy beach on foot, wearing a yellow T-shirt and shorts and carrying a beach bag; the sea is behind her. Middle photo: she is swimming far out in the blue sea, water all around her, no sand near her. Right photo: evening, she sits at a restaurant table by the sea with her mother and father; plates of fish and salad are on the table, and the sky is dark blue. Leave an empty white strip under each photo for a number.", gorsel_kaynak=None),
4: onar("'Last year' ifadesine karşın fiili yalın bırakır.", "Geniş zaman -s ekini 'I' öznesiyle kullanır.", "-ing biçimini yardımcı fiil olmadan kullanır.", "D",
  veri="'Last year' geçmiş zaman ister; make düzensizdir ve geçmiş biçimi made'dir. 'put' da geçmiştedir."),
5: yen("KG7", "ilk uçak yolculuğu", "7, 18 ve O3 ile aynı yaşam zaman çizelgesi",
  "Lale flew for the first time last week. Her cousin asks, \"How did you feel?\" Lale draws this graph and then describes her journey. In the graph, 1 means \"very scared\" and 5 means \"very happy\".\n\n**Which description matches Lale's graph?**",
  sec("B", "I was happy at home, but I was very scared when the plane took off. In the air I felt better, and I was very happy when we landed.", [
    ("I was scared at home, but I was very happy when the plane took off. In the air I felt bad, and I was very scared when we landed.", "Ölçeği ters okur; 1'i mutlu, 5'i korkmuş sanır."),
    ("I was happy at home and very happy when the plane took off. In the air I was scared, and I felt better when we landed.", "Kalkıştaki en düşük noktayı en yüksek nokta sanır."),
    ("I was happy at home, but I was very scared when the plane took off. In the air I felt worse, and I was still scared when we landed.", "Kalkıştan sonra çizginin yükseldiğini görmez.")]),
  "Çizginin her noktası ölçekteki duyguyla eşlenip sırayla anlatılır.", "Home: 4; take-off: 1; in the air: 3; landing: 5.", "Mutlu → çok korkmuş → daha iyi → çok mutlu sırası B'dedir.",
  lambda y: _grafik(y, "My first flight", ["at home", "take-off", "in the air", "landing"], [4, 1, 3, 5], "feeling", 5, 1, kay={0: (46, -18), 1: (0, -46), 2: (-14, -44)}), "grafik", "Lale'nin duyguları yalnız grafiktedir.", "zor"),
6: onar("III. cümleyi atlar; Can 'it was fun' diye yazmıştır.", "Havanın eksi on beş derece olduğunu görmez, II'yi doğru sayar.", "Kayak ve eğlenceyi doğru bulur, hava bilgisini denetlemez.", "A"),
7: yen("KG4", "kendi kendisiyle çelişen dağ öyküsü", "5, 18 ve O3 ile aynı yaşam zaman çizelgesi",
  "Tarık tells his friends about a day in the mountains. His sister Nil listens and says, \"One of your sentences can't be true!\"\n\n<i>\"We left all our phones at home that day. (I) We walked to the top of the mountain in three hours. (II) I sent a photo to my mum from there. (III) On the way back, it started to rain. (IV) We came home at six, and our clothes were wet.\"</i>\n\n**Which sentence can't be true?**",
  sec("B", "II", [("I", "Üç saatlik yürüyüşte öykünün geri kalanıyla çelişen bir şey yoktur."), ("III", "Yağmurun IV'teki ıslak giysileri açıkladığını görmez."), ("IV", "Islak giysilerin nedenini III. cümlede bulamaz.")]),
  "Bir öyküdeki her cümle daha önce verilen bilgilerle tutarlı olmalıdır.", "İlk cümle: 'We left all our phones at home.' II: 'I sent a photo to my mum from there.' Telefonsuz fotoğraf gönderilemez.", "Çelişen cümle II'dir."),
8: onar("Programda şarkı söyleyen kişi Ece'dir, Emre değildir.", "Gitar çalan Can'ın satırını Emre'nin satırı sanır.", "'Everyone clapped' sözünü Emre'nin alkışladığı biçiminde anlar.", "C"),
9: onar("Geçmişteki günü şimdiki zamanla anlatır, korkuyu da atlar.", "Günlükte geçmeyen kızgınlık ve sıkılma duygularını ekler.", "Yaşanmış bir günü gelecek zamanla anlatır.", "B",
  secenekler=["I am excited about my new school.", "I was excited but a little scared.", "I was angry and bored in class.", "I will be happy at my new school."]),
10: yen("KG18", "felaket bir yemek dersi", "4 ve 16 ile aynı tek sözcüklük boşluk doldurma",
  "On Monday, Arda tells his friends about his first cooking lesson:\n\n<i>\"My first cooking lesson was a disaster! ______ Everybody drank three glasses of water after the first bite.\"</i>\n\n**Which sentence supports Arda's idea?**",
  sec("C", "I put salt in the cake, not sugar.", [("There were ten students in the kitchen.", "Dersle ilgili bir sayı verir ama kötü geçtiğini göstermez."), ("Our teacher gave us a cake recipe.", "Dersin nasıl başladığını anlatır; 'disaster' görüşünü desteklemez."), ("The lesson finished at five o'clock.", "Bitiş saatini söyler; dersin nasıl geçtiğini göstermez.")]),
  "Bir görüşü destekleyen cümle, o görüşün nedenini gösteren bir olay anlatır.", "Görüş: 'It was a disaster.' Sonraki cümle: herkes su içti. Pastaya şeker yerine tuz koymak ikisini de açıklar.", "Destekleyen cümle C'dir."),
11: onar("Grafiğin en kısa sütununu en uzun sütun sanır; o sütun 2'dir.", "'Relatives' sütunundaki sekiz öğrenciyi görmez.", "Evde kalan 6 ile denize giden 12 öğrenciyi ters karşılaştırır.", "C",
  secenekler=["Most students went abroad last summer.", "Nobody visited their relatives.", "The seaside was the most popular place.", "More students stayed at home than went to the seaside."]),
12: onar("Genel bir beğenisini söyler; belirli bir günü anlatmaz.", "Daha yaşanmamış, yarınki bir günden söz eder.", "Şu anki sınıfını söyler; bir anısını anlatmaz.", "D",
  secenekler=["I like Sundays the most because I can sleep late in the morning.", "Tomorrow is my birthday, and my friends are going to come.", "I am in the seventh grade, and I have got a baby brother.", "It was the day my baby brother was born. I held him first."],
  veri="'Was' ile sorulan en güzel gün yaşanmış bir gündür; D'de 'was born' ve 'held' geçmiş zamandadır.", sonuc="Geçmiş bir deneyimi anlatan yanıt D'dir."),
13: onar("12.30'daki yemeğin kendisini yemekten sonraki iş sanır.", "Sabah 07.30'daki yolculuğu öğleden sonraya yerleştirir.", "Kale ziyaretinin yemekten önce, 10.00'da olduğunu görmez.", "D"),
14: onar("'Went' fiilinin 'go'nun doğru geçmişi olduğunu bilmez.", "'Met' fiilinin 'meet'in doğru geçmişi olduğunu bilmez.", "'Had' fiilinin 'have'in doğru geçmişi olduğunu bilmez.", "B",
  secenekler=["Sentence I", "Sentence II", "Sentence III", "Sentence IV"],
  veri="'Read' düzensiz bir fiildir; geçmişte de 'read' yazılır, yalnız okunuşu değişir: I read two books."),
15: yen("KG15", "fişten bir günü anlatma", "SI1'deki heykel sahnesiyle aynı resim ve olay",
  "Derin keeps all the receipts from her holidays. Her friend finds one in her bag and asks, \"What did you do that day?\"\n\n**Which sentence can Derin say, according to the receipt?**",
  sec("D", "We visited the aquarium in the morning, and later we bought a toy shark.", [("We bought a toy shark in the morning, and later we visited the aquarium.", "İki saatin sırasını ters okur; oyuncak öğleden sonra alınmıştır."), ("We visited the aquarium in the evening, and we didn't buy anything.", "11.20'yi akşam sanır ve hediyelik satırını görmez."), ("We visited the aquarium with three adults and one student.", "Yetişkin ve öğrenci sayılarının yerini değiştirir.")]),
  "Fişteki saat, sayı ve ürün bilgileri geçmiş zamanlı anlatıma çevrilir.", "11.20 tickets: 3 students, 1 adult; 14.05 gift shop: 1 toy shark.", "Sırayı ve olayları doğru anlatan cümle D'dir.",
  lambda y: F.afis(y, "SEA WORLD · RECEIPT", [("Date", "17 August"), ("11.20", "aquarium tickets: 3 students, 1 adult"), ("14.05", "gift shop: 1 toy shark"), ("Total", "740 TL")], renk="#1B7F9C", boy=42), "fiş", "O günün saatleri ve alınanlar yalnız fiştedir."),
16: yen("KG2", "aynı konser, iki anlatım", "4 ve 10 ile aynı tek sözcüklük boşluk doldurma",
  "Ela and Mert went to the same concert. They describe it to their friends at school.\n\n<i>Ela: The concert was amazing! The singer wore a white dress. It rained, but we danced all night.\nMert: I didn't like it. The music was too loud, and the singer wore a red dress. My shoes got wet because of the rain.</i>\n\n**Which information is the same in both descriptions?**",
  sec("D", "It rained at the concert.", [("The concert was amazing.", "Yalnız Ela'nın görüşüdür; Mert konseri beğenmemiştir."), ("The music was too loud.", "Yalnız Mert söyler; Ela müziğin sesinden söz etmez."), ("The singer's dress was white.", "Ela'nın bilgisini alır; Mert kırmızı elbise der.")]),
  "İki anlatımdaki bilgiler yan yana konur; ikisinde de geçen aranır.", "Ela: 'It rained.' Mert: 'My shoes got wet because of the rain.'", "İki anlatımda da ortak olan bilgi yağmurdur."),
17: onar("Büyükannenin bilgisayarı olmadığını söylediğini kaçırır.", "'I played outside every day' cümlesinin tersini seçer.", "'We made our own toys' cümlesini satın almak diye anlar.", "A",
  secenekler=["Children's lives were different in the past.", "Grandma had a computer when she was a child.", "Grandma never played outside with friends.", "Grandma bought all her toys from a shop."]),
18: yen("KG8", "bir dakikalık öykü", "5, 7 ve O3 ile aynı yaşam zaman çizelgesi",
  "The school podcast wants short stories from students. The podcast team shares these rules.\n\n**Which story can the team choose?**",
  sec("B", "I saw a dolphin near Kaş last July. I was so happy!", [("I saw a dolphin last July. It was big and grey.", "Zamanı yazar ama yeri ve duyguyu unutur."), ("I often see dolphins near Kaş. They make me happy.", "Bir alışkanlık anlatır; yaşanmış tek bir olay yoktur."), ("I was very happy last July. We had a great time.", "Zamanı ve duyguyu yazar, yeri söylemez.")]),
  "Öyküde kuralların hepsi birlikte aranır: geçmiş olay, yer, duygu.", "B: saw, last July → geçmiş; near Kaş → yer; so happy → duygu.", "Bütün kurallara uyan öykü B'dir.",
  lambda y: F.afis(y, "ONE-MINUTE STORIES", ["Tell us about ONE past event.", "Say where it was.", "Say how you felt."], ana_ikon="radyo", renk="#D1495B", alt="School Podcast", boy=46), "kural", "Öykülerin uyması gereken kurallar yalnız duyurudadır.", "zor"),
19: onar("'Didn't go' olumsuz fiilini olumlu gibi okur.", "'I was ill' cümlesinin sağlıklı anlamına geldiğini sanır.", "Dünkü olayı her gün yapılan bir iş gibi yorumlar.", "A",
  secenekler=["Ece wasn't at school yesterday.", "Ece went to school yesterday.", "Ece was healthy yesterday.", "Ece goes to school every day."],
  veri="'I didn't go to school yesterday because I was ill.' cümlesi, dün okulda olmadığını ve nedenini söyler.", sonuc="Ece wasn't at school yesterday."),
20: onar("Geçen hafta sonu sorulurken her hafta yaptığını anlatır.", "Geçmiş sorulurken yarınki planını söyler.", "Kendi hafta sonunu anlatmak yerine yeni bir soru sorar.", "C",
  secenekler=["I go to birthday parties every weekend.", "I am going to go to a party tomorrow evening.", "I went to my cousin's party and danced.", "Do you like birthday parties, too?"],
  veri="Soru 'How was your weekend?' biçimindedir; 'It was great!' yanıtından sonra geçmiş zamanlı bir ayrıntı gelir.", sonuc="I went to my cousin's party and danced.",
  gorsel_islev="Telefondaki soru ve yarım kalan cevap yalnız konuşma balonlarındadır.", g=_telefon, gorsel_kaynak=None),
}
O = {
1: dict(karar="onar", kurgu="KG17", parts=[
  ("Write two sentences about Emre's morning. Use the times.", "He had breakfast at half past eight. He went swimming at ten.", 3, (1, "Yalnız bir etkinliği doğru saat ve geçmiş zamanla yazan cevap 1 puan alır.")),
  ("Write one sentence about his afternoon and evening. Use \"and then\".", "He visited his cousins at three, and then he played chess at eight.", 3, (1, "İki etkinlikten yalnız birini geçmiş zamanla yazan cevap 1 puan alır.")),
  ("Emre says, \"I was very hungry after my second activity.\" Explain why. Use the table.", "He went swimming, and he had breakfast before that, so he needed food again.", 4, (2, "Yalnız \"he went swimming\" yazıp açlıkla ilişkisini kurmayan cevap 2 puan alır."))]),
2: dict(karar="onar", kurgu="KG4", parts=[
  ("Write the past forms of these verbs: go, see, have.", "went, saw, had", 3, (2, "Üç fiilden yalnız ikisinin geçmiş biçimini doğru yazan cevap 2 puan alır.")),
  ("Write two sentences for Kerem's zoo story. Use two of these verbs.", "We went to the zoo last Sunday. I saw a baby elephant.", 4, (2, "İki cümleden yalnız birini doğru geçmiş zamanla kuran cevap 2 puan alır.")),
  ("Kerem writes, \"I didn't saw the lions.\" Correct the sentence and explain the rule.", "I didn't see the lions. We use the first form of the verb after \"didn't\".", 3, (1, "Cümleyi düzeltip kuralı yazmayan cevap 1 puan alır."))]),
3: dict(karar="onar", kurgu="KG7", parts=[
  ("Write Grandma Nermin's life story in three sentences. Start with \"Grandma Nermin was born\".", "Grandma Nermin was born in Sinop in 1956. She started working at the post office in 1975. She got married in 1979.", 6, (4, "Çizelgedeki olaylardan yalnız ikisini doğru yıl ve geçmiş zamanla yazan cevap 4 puan alır.")),
  ("Yusuf says, \"My grandma got married in İzmir.\" Decide if the timeline supports this. Explain with the years.", "It doesn't, because she got married in 1979, but she moved to İzmir in 1988.", 4, (2, "Desteklemediğini yazıp iki yılı karşılaştırmayan cevap 2 puan alır."))]),
4: dict(karar="onar", kurgu="KG3", parts=[
  ("Write the place where most students went.", "Their grandparents' village.", 2, None),
  ("Write one sentence to compare two places in the graph. Use the past tense.", "More students went to a ski resort than went abroad.", 4, (2, "Sayıları doğru verip karşılaştırma yapmayan bir cümle 2 puan alır.")),
  ("Ms Arslan says, \"Most of you travelled during the holiday.\" Decide if she is right. Explain with the numbers.", "She is right because sixteen students travelled, and only seven stayed at home.", 4, (2, "Haklı olduğunu yazıp 16 ve 7 sayılarını karşılaştırmayan cevap 2 puan alır."))]),
5: dict(karar="onar", kurgu="KG8", parts=[
  ("Describe an unforgettable day in your life in four sentences. Write when it was, where you were, what happened and how you felt.", "It was 12 June last year. I was at my grandpa's farm in Tokat. A baby horse was born that morning. I was surprised and very happy.", 7, (4, "Dört bilgiden ikisini ya da üçünü geçmiş zamanla yazan cevap 4 puan alır.")),
  ("Explain why you will never forget that day. Write one sentence with \"because\".", "I will never forget it because I gave the baby horse its name.", 3, (1, "Yalnız duygusunu yineleyip yeni bir neden yazmayan cevap 1 puan alır."))]),
}
