# İngilizce 7 · E7.1.W1
def yen(kurgu, alan, neden, kok, s, ilke, veri, sonuc, g=None, uyaran="metin", islev=None, zorluk=None, tip=None, istem=None, **k):
    d = dict(karar="yenile", kurgu=kurgu, baglam_alani=alan, neden=neden, kok=kok, **s, ilke=ilke, veri=veri, sonuc=sonuc, uyaran=uyaran,
             gorsel_kaynak=None, cizim_tarif=None, tip=tip or ("Görselli · " if g else "Bağlam · ") + alan, kok_tipi="olumlu", **k)
    if g: d.update(g=g, gorsel_islev=islev)
    else: d["gorsel"] = None
    if zorluk: d["zorluk"] = zorluk
    if istem: d["istem"] = istem
    return d
def onar(a, b, c, harf, **k): return dict(karar="onar", celdiriciler=dict(zip([h for h in "ABCD" if h != harf], (a, b, c))), **k)
BT = [4, 16, 18]
BO = []
def _yildiz(yol):
    import math
    svg, Y = [], F.Yazi(); W = F.W
    F.baslik_bandi(svg, Y, 50, 20, W - 100, 80, "OUR HOBBIES", "#8A4B7D", boy=40)
    svg.append(F.rect(50, 115, W - 100, 480, "#FFFFFF", rx=16, sw=3))
    for i, (ad, av) in enumerate([("Defne", "defne"), ("Elif", "elif")]):
        svg.append(F.avatar(av, 480 + i * 560, 180, 100)); Y(550 + i * 560, 140, 300, 80, ad, boy=40, kalin=True, dikey="orta")
    for r, (h, a, n) in enumerate([("cooking", "corba_kase", (5, 2)), ("reading", "kitap_acik", (2, 5))]):
        y = 245 + r * 175; svg.append(F.line(50, y, W - 50, y, sw=2)); svg.append(F.K.ikon(a)(130, y + 88, 110)); Y(205, y + 48, 200, 80, h, boy=38, kalin=True, dikey="orta")
        for c in range(2):
            for k in range(5):
                cx, cy = 470 + c * 560 + k * 88, y + 88
                pt = " ".join(f"{cx + (38 if j % 2 == 0 else 16) * math.sin(j * math.pi / 5):.1f},{cy - (38 if j % 2 == 0 else 16) * math.cos(j * math.pi / 5):.1f}" for j in range(10))
                svg.append(f'<polygon points="{pt}" fill="{"#F5B82E" if k < n[c] else "#FFFFFF"}" stroke="#3A3A3A" stroke-width="2.5"/>')
    for x in (420, 980): svg.append(F.line(x, 115, x, 595, sw=2))
    F.ciz(yol, 620, svg, Y)


T = {
1: dict(karar="onar", istem="A photo studio with a plain light background and a camera on a tripod in the foreground. Two 13-year-old students stand side by side facing the camera, feet on the same floor line, flat shoes: on the left a boy with straight black hair in a green striped T-shirt who holds a football, on the right a girl with long red hair in a red jacket who holds three books. The girl is clearly taller, by about half a head. Leave an empty white strip under their feet for name labels."),
2: onar("Dede ile ninenin boylarını ve gözlük bilgisini birlikte ters okur.", "'Both' ile gözlüğü ikisine de verir; dedede gözlük yoktur.", "Boy çizgilerine bakmaz, gözlüğün kimde olduğunu da karıştırır.", "C",
  secenekler=["Grandma is taller than Grandpa. Grandpa wears glasses, but Grandma doesn't.", "Grandpa is shorter than Grandma. They both wear glasses.", "Grandpa is taller than Grandma. Grandma wears glasses, but Grandpa doesn't.", "They are the same height. Grandpa wears glasses, but Grandma doesn't."],
  sonuc="Boy, gözlük ve 'but' karşıtlığı yalnız C paragrafında doğru verilmiştir."),
3: yen("KG3", "kız kardeşlerin cumartesisi", "T3, T8 ve T12 hobi ikonunu cümleye çeviren aynı iş",
  "Eda and Sıla are sisters. Their brother makes a graph about their Saturdays, and he wants to write a sentence to compare their personalities.\n\n**Which sentence does the graph support?**",
  sec("B", "Eda is more outgoing than Sıla because she spends more time with friends.", [
    ("Sıla is more talkative than Eda because she spends more time with friends.", "Sütunların renklerini karıştırıp arkadaşlarla geçen beş saati Sıla'ya verir."),
    ("Eda is more hard-working than Sıla because she spends more time at home.", "Evde tek başına geçen süreyi Eda'nınki sanır; ders çalışma bilgisi de yoktur."),
    ("Sıla is more generous than Eda because she spends more time with family.", "Aile süresi iki kardeşte eşittir; grafikten cömertlik sonucu da çıkmaz.")]),
  "Kişilik karşılaştırması, grafikteki veriyle desteklenen bir 'because' cümlesiyle yazılır.", "Arkadaşlarla: Eda 5, Sıla 1 saat. Yalnız: Eda 1, Sıla 5 saat. Aileyle: ikisi de 3 saat.", "Arkadaşlarıyla daha çok zaman geçiren Eda daha dışa dönüktür.",
  lambda y: K8.cift_cubuk(y, "Saturdays: How many hours do they spend ...?", ["with friends", "alone", "with family"], ["Eda", "Sıla"], [[5, 1, 3], [1, 5, 3]], 6, 1, y_adi="Hours"), "grafik", "Kardeşlerin zamanı nasıl geçirdiği yalnız grafiktedir.", "zor"),
5: yen("KG4", "masal kahramanlarını karşılaştırma", "1, 2 ve 6 ile aynı boy resmi",
  "Tuna writes about two fairy tale characters for the school magazine. He uses this table:\n\n<i>(I) The Giant is cleverer than Keloğlan. (II) Keloğlan is shorter than the Giant. (III) Keloğlan is more patient than the Giant. (IV) The Giant is stronger than Keloğlan.</i>\n\n**Which sentence doesn't match the table?**",
  sec("A", "Sentence I", [
    ("Sentence II", "'Shorter than' yapısında kısa olanın Dev olduğunu sanır."),
    ("Sentence III", "'Gets angry quickly' notunun sabırsızlık anlamına geldiğini çıkaramaz."),
    ("Sentence IV", "Ağaçları eliyle çeken Dev'in güçlü olduğunu tablodan okumaz.")]),
  "Karşılaştırma cümlesinde 'than'den önceki kişinin o özelliğe daha çok sahip olması gerekir.", "Dev her oyuna kanar, Keloğlan her soruna çözüm bulur: daha zeki olan Keloğlan'dır.", "Birinci cümle tersine yazılmıştır.",
  lambda y: F.tablo(y, "Fairy tale characters", ["", "Keloğlan", "The Giant"], [["Height", "short", "very tall"], ["What does he do?", "finds an answer to every problem", "believes every trick"], ["When there is a problem", "waits calmly", "gets angry quickly"], ["Power", "can't carry heavy things", "pulls up trees with one hand"]], ilk_gen=380, renk="#3BA3A3"), "tablo", "Kahramanların özellikleri yalnız tablodadır."),
6: yen("KG9", "iki kafe çalışanı", "1, 2 ve 5 ile aynı boy resmi",
  "İpek is writing about two waiters at her uncle's café. She doesn't know some things about them yet, so there are question marks in her notes.\n\n**Which sentence can İpek write with the information she has?**",
  sec("B", "Nuri is older and more patient than Tahir.", [
    ("Nuri is taller and more patient than Tahir.", "Tahir'in boyunu bilmeden karşılaştırma yapar; tabloda soru işareti vardır."),
    ("Tahir is older and more careful than Nuri.", "Yaşları ters okur, dikkat bilgisinin Tahir için bulunmadığını görmez."),
    ("Tahir is shorter and more talkative than Nuri.", "Boy bilgisi eksikken kısa olduğunu varsayar; yalnız konuşkanlık bilgisine bakar.")]),
  "İki kişiyi karşılaştırmak için o özelliğin iki sütunda da bilinmesi gerekir.", "İki sütunu da dolu satırlar: yaş (34, 29), müşterilere davranış, konuşma. Boy satırında Tahir, dikkat satırında Tahir bilinmiyor.", "Yaş ve sabır bilgisi tam olduğu için yalnız B yazılabilir.",
  lambda y: F.tablo(y, "İpek's notes", ["", "Nuri", "Tahir"], [["Age", "34", "29"], ["Height", "181 cm", "?"], ["With angry customers", "stays calm", "gets angry, too"], ["Talking", "a little", "a lot"], ["Careful?", "never breaks a glass", "?"]], ilk_gen=420, renk="#E98A3A"), "tablo", "Bilinen ve bilinmeyen bilgiler yalnız not tablosundadır.", "zor"),
7: yen("KG7", "öğretmenin düzeltme notu", "yazma sürecini resimden sıralatıyor; karşılaştırma yazdırmıyor",
  "Arda writes about his aunt and uncle. His teacher likes his ideas but leaves a note at the bottom of the page.\n\n**Which sentence follows the teacher's note and keeps Arda's ideas?**",
  sec("D", "They are both calm, but my uncle is taller than my aunt.", [
    ("They are both tall, but my uncle is calmer than my aunt.", "Ortak özellik ile farklı özelliğin yerini değiştirir."),
    ("My aunt is calm and short, and my uncle is calm and tall.", "Bilgiyi korur ama 'both' ve 'but' sözcüklerini kullanmaz."),
    ("They are both calm, but my aunt is taller than my uncle.", "Notu uygular, boy karşılaştırmasını ters yazar.")]),
  "'Both' ortak özelliği, 'but' farklılığı bağlar; anlam değişmemelidir.", "Ortak: calm. Fark: aunt short, uncle tall → uncle is taller.", "Notu uygulayan ve bilgileri koruyan cümle D'dir.",
  lambda y: F.belge(y, "My Aunt and My Uncle", "My aunt is calm. My uncle is calm, too. My aunt is short. My uncle is tall.\n\nTeacher's note: Good ideas, but the sentences are too short! Write ONE sentence. Use \"both\" and \"but\".", boy=42, renk="#C0392B"), "taslak", "Arda'nın cümleleri ve öğretmenin isteği yalnız kâğıttadır."),
8: onar("Defne'nin sütunu ile Elif'in sütununu ters okur.", "Yalnız Defne'nin beş yıldızına bakar; Elif yemek yapmaya iki yıldız vermiştir.", "Yalnız Elif'in tercihini okur, Defne'yi de aynı sayar.", "C",
  secenekler=["I love cooking, but Defne prefers reading.", "Defne and I both love cooking at weekends.", "Defne loves cooking, but I prefer reading.", "Defne and I both prefer reading to cooking."],
  kok="On Saturday, Defne and Elif give stars to their hobbies. Five stars mean \"I love it\", and one star means \"I don't like it\". Later, Elif writes a paragraph about Defne and herself.\n\n**Which sentence is suitable for Elif's paragraph, according to their stars?**",
  ilke="İki kişinin farklı tercihleri 'but' ile karşılaştırılır; 'I' yazıyı yazan Elif'tir.", veri="Defne: cooking 5, reading 2. Elif: cooking 2, reading 5.", uyaran="tablo", g=_yildiz, gorsel_islev="İki kızın tercihleri yalnız yıldız tablosundadır.",
  sonuc="Farklı ilgileri 'but' ile doğru yazan cümle C'dir.", gorsel_kaynak=None),
9: onar("Cümlelerin yalnız sıralandığını sanır; ikinci cümle birinciye karşıttır.", "Kız kardeşin sporu sevmemesini erkek kardeşin sporcu olmasının nedeni sayar.", "'So' ile sonuç bağlar; birinin sporcu olması ötekinin sevmemesine yol açmaz.", "D",
  veri="Erkek kardeş 'very sporty', kız kardeş ise 'doesn't like sports at all': iki bilgi birbirine karşıttır."),
10: onar("'Old' sıfatının '-er' aldığını bilmez, 'older than' yapısını yanlış sanır.", "Uzun sıfatta 'more' kullanıldığını unutur, 'talkative' için '-er' bekler.", "Karşılaştırma içermeyen cümleyi hatalı sayar; 'both friendly' doğrudur.", "C"),
11: onar("Numara sırasını izler; paragraf 'But' ile başlayamaz.", "Farkı anlatan 3'ü, farkların duyurulduğu 1'den önce yazar.", "'We' zamiriyle başlatır; kimden söz edildiği henüz belli değildir.", "A"),
12: yen("KG5", "her yıl ölçülen boylar", "3 ve 18 ile aynı evet/hayır tablosunu cümleye çevirme",
  "Two years ago, Naz wrote in her diary: \"Berk is taller than me.\" Today she wants to write a new sentence with the information in the table.\n\n**Which sentence is correct for 2026?**",
  sec("D", "I am taller than Berk now.", [
    ("Berk is still taller than me.", "2024 sütununa bakar; o yıl Berk daha uzundu."),
    ("Berk and I are the same height.", "Boyların eşit olduğu 2025 sütununu bu yıl sanır."),
    ("Berk is shorter than last year.", "Naz'ın Berk'i geçmesini boyunun kısalması diye yorumlar.")]),
  "Karşılaştırma, istenen yıla ait iki ölçü okunarak yazılır.", "2024: Berk 150, Naz 146. 2025: ikisi 152. 2026: Berk 154, Naz 159.", "Bu yıl Naz, Berk'ten 5 cm uzundur.",
  lambda y: F.tablo(y, "Naz and Berk · Heights on 1 September", ["", "2024", "2025", "2026"], [["Berk", "150 cm", "152 cm", "154 cm"], ["Naz", "146 cm", "152 cm", "159 cm"]], renk="#4A7FC1", boy=40), "tablo", "Üç yılın boyları yalnız tablodadır."),
13: onar("Yaş bilgisini doğru okur ama 'They both have got moustaches' cümlesini atlar.", "'My father is stronger' cümlesindeki kişiyi amca sanır.", "'Taller' olan amcanın 'stronger' da olduğunu varsayar.", "B"),
14: onar("Listede 'name' satırının yanında 'Yes' yazdığını görmez.", "Saç ve gözlük bilgisinin 'appearance' olduğunu fark etmez.", "'No' yazan iki satırı okumadan listeyi tamamlanmış sayar.", "C",
  secenekler=["Can's name and his class", "Can's hair and his glasses", "Can's personality and a comparison", "nothing, because it is complete"],
  veri="Listede 'name' ve 'appearance' satırlarında Yes, 'personality' ve 'comparison' satırlarında No yazar."),
15: yen("KG18", "sorumluluk paragrafı", "20 ile aynı 'gözlüklü Can' resmi; doğru şık çok uzun",
  "Umut writes a paragraph about his friend Sena and her brother. The first sentence gives his opinion, and he needs a second sentence to support it.\n\n**Which sentence should Umut write in the empty line?**",
  sec("D", "She feeds their cat every day, but he often forgets it.", [
    ("She has got long dark hair, but he has got short hair.", "Karşılaştırma içerdiği için uygun bulur; görünüş sorumluluğu kanıtlamaz."),
    ("She loves their old cat, and he loves it very much, too.", "Kedi konusunu yeterli sayar; ortak sevgi aradaki farkı göstermez."),
    ("She is thirteen years old, but he is only ten years old.", "Büyük kardeşin daha sorumlu olacağını varsayar; yaş kanıt değildir.")]),
  "Destekleyen cümle, ilk cümledeki özelliği gösteren bir davranış vermelidir.", "'responsible' işini düzenli yapan kişidir: Sena kediyi her gün besler, kardeşi unutur.", "İddiayı davranışla kanıtlayan cümle D'dir.",
  lambda y: F.belge(y, "Sena and Her Brother", "Sena is more responsible than her brother. ________________________\nThat's why their mum always gives Sena the keys of the house.", boy=44, renk="#6AA84F"), "taslak", "Paragrafın ilk ve son cümlesi yalnız kâğıttadır."),
17: yen("KG8", "öğretmenlere veda kartı", "R1 ve O5 ile aynı ikizler bağlamı",
  "Two teachers, Ms Ak and Mr Er, are leaving the school. Class 7-E wants to write one sentence on their goodbye card. The sentence must compare the two teachers, and it must make both of them happy.\n\n**Which sentence is the best for the card?**",
  sec("C", "Ms Ak is funnier than Mr Er, and he is more patient than her.", [
    ("Ms Ak is funnier than Mr Er, and he is more boring than her.", "Karşılaştırma vardır ama Mr Er'i üzecek bir sıfat içerir; ikinci ölçütü atlar."),
    ("Ms Ak and Mr Er are our favourite teachers at this school.", "İki öğretmeni de mutlu eder ama aralarında karşılaştırma yapmaz."),
    ("Ms Ak is better than Mr Er, but we like him, too.", "Birini ötekinden üstün tutar; 'we like him, too' bunu düzeltmez.")]),
  "Cümle iki ölçütü birlikte sağlamalıdır: karşılaştırma yapısı ve iki kişiye de olumlu özellik.", "C: 'funnier than' ve 'more patient than' iki karşılaştırmadır; ikisi de olumlu sıfattır.", "Karta en uygun cümle C'dir."),
19: onar("Doğru bir karşılaştırma seçer ama nedenini bildiren bölümü aramaz.", "Ortak yaşı bildirir; ne karşılaştırma ne neden vardır.", "İki görünüş bilgisini yan yana getirmeyi neden göstermek sanır.", "A",
  secenekler=["My sister is more patient than me because she never gets angry.", "My sister is more patient than me and my little brother.", "My sister and I are both twelve and we are both patient.", "My sister has got long hair and I have got short hair."],
  sonuc="'because' ile neden bildiren tek cümle A'dır."),
20: onar("Yazan kişinin Ali olduğunu unutup 'I' zamirini Can için kullanır.", "'Short dark hair' için geçerli olan 'both'u gözlüğe de uygular.", "Portrelerdeki gözlüğün Can'da olduğunu ters okur.", "A",
  secenekler=["Can wears glasses, but I don't.", "I wear glasses, but Can doesn't.", "Can and I both wear glasses.", "Can doesn't wear glasses, and I don't."],
  sonuc="Farkı doğru kişiyle ve 'but' ile yazan cümle A'dır."),
}
O = {
1: dict(karar="onar", kurgu="KG15", parts=[
  ("Write a sentence to compare their height.", "Kerem is taller than Ayşe. / Ayşe is shorter than Kerem.", 3, (1, "Doğru kişiyi seçip 'than' ya da '-er' ekini kullanmayan cümle 1 puan alır.")),
  ("Compare their hobbies in one sentence. Use \"but\".", "Kerem likes football, but Ayşe likes playing the guitar.", 3, (2, "Hobileri iki ayrı cümleyle doğru yazıp 'but' kullanmayan cevap 2 puan alır.")),
  ("Write who you want to be in the same show group with. Compare Kerem and Ayşe in your reason.", "I want to be with Ayşe because she is more musical than Kerem and I like singing. (Resme uygun her karşılaştırma kabul edilir.)", 4, (2, "Kişiyi seçip nedenini yazan ama ikisini karşılaştırmayan cevap 2 puan alır."))]),
2: dict(karar="onar", kurgu="KG7", parts=[
  ("Write a sentence to compare Selin's and Mert's height.", "Mert is taller than Selin. / Selin is shorter than Mert.", 2, (1, "Doğru kişiyi seçip 'than' yapısını yanlış kuran cümle 1 puan alır.")),
  ("Compare their free-time activities in one sentence. Use \"but\".", "Selin plays chess, but Mert likes swimming. / Selin plays chess, but Mert doesn't.", 4, (2, "Etkinlikleri doğru yazıp cümleleri 'but' ile bağlamayan cevap 2 puan alır.")),
  ("Write who will be a better teacher for a five-year-old child. Compare their personalities in your reason.", "Selin, because she is more patient than Mert. / Mert, because he is more energetic than Selin.", 4, (2, "Kişiyi ve sıfatı yazıp 'more ... than' ile karşılaştırmayan cevap 2 puan alır."))]),
3: dict(karar="onar", kurgu="KG14", parts=[
  ("Correct the sentence: \"My brother is more tall than me.\"", "My brother is taller than me.", 2, None),
  ("Correct the sentence: \"Can is intelligenter than Ali.\"", "Can is more intelligent than Ali.", 2, None),
  ("Explain Mert's problem in these two sentences. Write the rule for \"-er\" and \"more\".", "We use \"-er\" with short adjectives (tall → taller) and \"more\" with long adjectives (intelligent → more intelligent).", 4, (2, "Kuralın yalnız bir yarısını (kısa ya da uzun sıfat) doğru yazan cevap 2 puan alır.")),
  ("Write a new sentence to compare Elif and Defne with the adjective \"happy\".", "Elif is happier than Defne.", 2, (1, "\"happyer\" yazıp karşılaştırma yapısını doğru kuran cevap 1 puan alır."))]),
4: dict(karar="onar", kurgu="KG3", parts=[
  ("Compare Kerem and Yusuf in one sentence. Use \"more\".", "Kerem does more sport than Yusuf.", 3, (1, "Doğru kişiyi yazıp 'more' ya da 'than' sözcüğünü eksik bırakan cevap 1 puan alır.")),
  ("Compare Ayşe and Ece in one sentence. Use \"less\".", "Ayşe does less sport than Ece.", 3, (1, "Doğru kişiyi yazıp 'less' ya da 'than' sözcüğünü eksik bırakan cevap 1 puan alır.")),
  ("Yusuf writes, \"I'm the laziest person in this class.\" Decide if the graph is enough to support his sentence. Explain your answer.", "It isn't enough. The graph shows only his sport hours. He can be hard-working at school or at home. (\"The graph has only four students\" de kabul edilir.)", 4, (2, "\"It isn't enough\" yazıp nedenini grafikle açıklamayan cevap 2 puan alır."))]),
5: dict(karar="onar", kurgu="KG7", parts=[
  ("Plan your paragraph. Write one thing that is the same and two things that are different about you and a family member.", "Same: We both have got brown eyes. Different: My sister is taller than me. She is quieter.", 3, (2, "Ortak ya da farklı özelliklerden biri eksikse 2 puan verilir.")),
  ("Write your paragraph for the class magazine \"Me and My Family\" (4–5 sentences). Compare appearance and personality, and use \"than\", \"both\" and \"but\".", "My sister Ela and I have both got brown eyes, but she is taller than me. She is quieter than me, too. I am more talkative than her because I love telling stories. We are different, but we are good friends.", 7, (4, "Görünüş ve kişilikten yalnız birini karşılaştıran ya da istenen üç sözcükten ikisini kullanan paragraf 4 puan alır."))]),
}
