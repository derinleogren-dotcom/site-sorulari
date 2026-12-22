# İngilizce 7 · E7.1.SP1
def yen(kurgu, alan, neden, kok, s, ilke, veri, sonuc, g=None, uyaran="metin", islev=None, zorluk=None, tip=None, istem=None, **k):
    d = dict(karar="yenile", kurgu=kurgu, baglam_alani=alan, neden=neden, kok=kok, **s, ilke=ilke, veri=veri, sonuc=sonuc, uyaran=uyaran,
             gorsel_kaynak=None, cizim_tarif=None, tip=tip or ("Görselli · " if g else "Bağlam · ") + alan, kok_tipi="olumlu", **k)
    if g: d.update(g=g, gorsel_islev=islev)
    else: d["gorsel"] = None
    if zorluk: d["zorluk"] = zorluk
    if istem: d["istem"] = istem
    return d
def onar(a, b, c, harf, **k): return dict(karar="onar", celdiriciler=dict(zip([h for h in "ABCD" if h != harf], (a, b, c))), **k)
BT = [16, 20]
BO = []
def _aile(yol):
    svg, Y = [], F.Yazi(); W = F.W
    L = [("Mum", 41, "anne", ("kamera", "salata")), ("Dad", 44, "baba", ("futbol_topu", "gitar")), ("Grandma", 68, "nine", ("boya_paleti", "kek")), ("Grandpa", 72, "dede", ("satranc", "kitap_acik"))]
    for i, (ad, yas, av, ik) in enumerate(L):
        x, y = 20 + i % 2 * 790, 20 + i // 2 * 350; rk = F.SERIT[i]
        svg += [F.rect(x, y, 770, 330, "#FFFFFF", rx=20, sw=3), F.rect(x, y, 250, 330, F._acik(rk), rx=20, sw=3), F.avatar(av, x + 125, y + 165, 200)]
        Y(x + 280, y + 22, 300, 60, ad, boy=44, kalin=True, dikey="orta"); Y(x + 560, y + 22, 180, 60, f"Age: {yas}", boy=32, dikey="orta", hiza="sag")
        svg.append(F.line(x + 280, y + 92, x + 740, y + 92, sw=2))
        for k, a in enumerate(ik): svg.append(F.K.ikon(a)(x + 390 + k * 230, y + 210, 170))
    F.ciz(yol, 720, svg, Y)


T = {
1: yen("KG8", "konuk yazarı tanıtma", "2 ve 3 ile aynı hobi ikonlu profil kartı",
  "The writer Ms Aral is going to visit the school. Before Kerem introduces her on the stage, his teacher gives him a checklist.\n\n**Which introduction has all the points on the checklist?**",
  sec("D", "Ms Aral is tall and blond. She is generous: she gives free books to schools.", [
    ("Ms Aral is tall and blond. She writes children's books and lives in Muğla.", "Meslek ve yer bilgisini kişilik özelliği sayar; kişilik ve örnek eksiktir."),
    ("Ms Aral is generous and funny. Everybody in our school loves her books.", "Kişiliği bulur, dış görünüş maddesinin eksik olduğunu görmez."),
    ("Ms Aral is tall and blond. She is a very generous and cheerful woman.", "Görünüş ve kişiliği denetler, kişiliği gösteren örneği aramaz.")]),
  "Listedeki her madde tanıtımda ayrı ayrı aranır: görünüş, kişilik, kişiliği gösteren örnek.", "D: 'tall and blond' görünüş; 'generous' kişilik; 'gives free books to schools' örnektir.", "Üç maddeyi de içeren tek tanıtım D'dir.",
  lambda y: F.belge(y, "CHECKLIST · Introducing a guest", "1. Say what the person looks like.\n2. Say what the person is like.\n3. Give an example of the person's character.", boy=44, renk="#4A7FC1"), "kontrol listesi", "Tanıtımda bulunması gereken üç bilgi yalnız listededir."),
2: yen("KG4", "köyün en yaşlısı", "1 ve 3 ile aynı hobi ikonlu profil kartı",
  "Ali visits the oldest person in his village and takes notes. Later he reports on her in the classroom:\n\n<i>\"(I) Hatice Nine is ninety-four years old and she is quite tall. (II) She has got long white hair. (III) She is a cheerful woman. (IV) She is generous to children, too.\"</i>\n\n**Which sentence in Ali's report doesn't match his notes?**",
  sec("A", "Sentence I", [
    ("Sentence II", "'White hair in a long braid' notunu saç uzunluğu bilgisi olarak görmez."),
    ("Sentence III", "'Always laughs' notunun 'cheerful' anlamına geldiğini çıkaramaz."),
    ("Sentence IV", "Notta 'generous' sözcüğünü arar, ceviz dağıtma davranışını ona bağlamaz.")]),
  "Rapordaki her cümle notlarla eşlenir; davranış notları sıfata çevrilir.", "Not: 94 yaşında, 'very short'. Rapor: 'quite tall'. Ötekiler: braid → long hair, always laughs → cheerful, gives walnuts → generous.", "Yanlış aktarılan bilgi boydur; birinci cümle notlara uymaz.",
  lambda y: F.belge(y, "Hatice Nine", "- 94 years old\n- very short, walks with a stick\n- white hair in a long braid\n- always laughs\n- gives walnuts to all the children", ust="My notes · Ali", boy=42), "not", "Ali'nin notları yalnız defter sayfasındadır."),
3: onar("Dedenin satranç ikonunu annenin kartında sanır; annede kamera ve salata vardır.", "Ninenin boya paletini dedeye ait sayar; dedede satranç ve kitap vardır.", "Annenin kamerasını nineye ait sayar; ninede palet ve kek vardır.", "C",
  secenekler=["My mum loves playing chess and cooking.", "My grandpa loves painting and reading.", "My dad loves football and playing the guitar.", "My grandma loves taking photos and baking."],
  uyaran="kart", g=_aile, gorsel_islev="Aile üyelerinin sevdiği etkinlikler yalnız kartlardaki resimlerdedir.", gorsel_kaynak=None),
4: onar("Zeynep'i Can'dan uzun sanır; sıradaki en uzun öğrenci Can'dır.", "Yan yana durmayan Defne ile Zeynep'i ters karşılaştırır; Zeynep biraz daha uzundur.", "Defne ile Ali'nin sırasını ters okur; Ali daha kısadır.", "D",
  secenekler=["Zeynep is the tallest and Ali is the shortest.", "Defne is taller than Zeynep and Emre.", "Ali is taller than Defne and Emre.", "Can is the tallest and Emre is the shortest."],
  istem="A school health room with a height chart on the wall (no numbers). Five 13-year-old students stand in a line facing the viewer, feet on the same floor line, flat shoes. From left to right: a boy with curly black hair and glasses in a purple hoodie (the tallest), a girl with long red hair in a red jacket (third tallest), a boy with short brown hair in an orange T-shirt (fourth), a girl with a dark ponytail in a blue jumper (second tallest, clearly taller than the red-haired girl), a boy with straight black hair in a green striped T-shirt (clearly the shortest). Leave an empty white strip under their feet for name labels."),
5: dict(karar="onar", neden="anahtar çözümle çelişiyordu: doğru öncüller I ve II", **sec("A", "I and II", [
    ("I only", "Boy karşılaştırmasını doğrular, kilo sütununda Ali'nin 47, Emre'nin 44 kg olduğuna bakmaz."),
    ("II and III", "En hafif öğrenciyi Emre sanır; Defne 41 kg ile ondan hafiftir."),
    ("I, II and III", "En kısa öğrenciyi en hafif öğrenci sayar; Emre en kısa ama en hafif değildir.")])),
6: onar("Kıvırcık saç 4 öğrenciyle en kısa çubuktur; en yüksek çubuğu aramaz.", "Uzun saç çubuğu 8'dir; yandaki 'ponytail' çubuğunun değerini okur.", "'More popular than' yapısını ters okur; 6, 8'den küçüktür.", "A"),
7: yen("KG2", "ses yarışması jürisi", "'What is he like?' sorusu SI1'de dört kez soruluyor",
  "Two jury members write notes about a new singer. The presenter wants to tell the audience something that both of them think.\n\n**What can the presenter say?**",
  sec("B", "Both of them think that the singer is shy.", [
    ("Both of them think that the singer is funny.", "Yalnız Bay Tan'ın yazdığı özelliği iki üyeye de mal eder."),
    ("Both of them think that the singer is tall.", "Boy bilgisini iki notta da var sanır; yalnız Bayan Oya yazmıştır."),
    ("Both of them think that the singer is hard-working.", "'Practises every day' bilgisini okur, bunun tek notta geçtiğini görmez.")]),
  "'Both' ile kurulan cümle iki kaynakta da bulunan bilgiyi anlatmalıdır; aynı bilgi farklı sözlerle yazılabilir.", "Oya: 'She never looks at the audience.' Tan: 'She speaks very quietly and turns red.' İkisi de çekingenliği anlatır.", "Ortak düşünce şarkıcının çekingen olduğudur.",
  lambda y: F.tablo(y, "Jury notes · Singer 7", ["Jury member", "Notes"], [["Oya", "She is tall and slim. She never looks at people when she speaks. She practises every day."], ["Tan", "She has got a great voice. She turns red when people look at her. Her jokes are funny."]], ilk_gen=300, renk="#C2569B", boy=36), "tablo", "İki üyenin düşünceleri yalnız not tablosundadır.", "zor"),
8: onar("Emre'nin mesajındaki gri saçı ve 'patient' sözcüğünü tersine çevirir.", "Mesajda gençlik ya da sporla ilgili bilgi yokken kendi tahminini ekler.", "'Very patient' yerine 'funny' yazar, sakalı da başka bir kişiden alır.", "B"),
9: yen("KG9", "kuzenini anlatma", "14 ile aynı 'portreyi tarife eşle' işi",
  "Can gives a short talk about his cousin:\n\n<i>\"My cousin Ada works as a nurse in Van. She has got short red hair and freckles. She is always calm, even when the hospital is very busy.\"</i>\n\nAfter the talk, his classmates ask some questions. One classmate didn't listen carefully, because Can has already given the answer.\n\n**Which question is it?**",
  sec("D", "What is Ada like, Can?", [
    ("How tall is Ada, Can?", "Saç bilgisini görünüşün tamamı sayar; boydan söz edilmemiştir."),
    ("Why did Ada move to Van?", "Van'da çalıştığı bilgisini taşınma nedeni sanır; neden söylenmemiştir."),
    ("What does Ada do at weekends?", "Mesleğiyle ilgili bilgiyi hafta sonu etkinliği sanır.")]),
  "Her soru konuşmadaki bilgiyle eşlenir; yanıtı konuşmada bulunan soru gereksizdir.", "'She is always calm' cümlesi kişiliği bildirir ve 'What is Ada like?' sorusunun yanıtıdır.", "Boy, taşınma nedeni ve hafta sonu bilgisi yok; kişilik bilgisi vardır."),
10: yen("KG3", "ben ve arkadaşlarım nasıl görüyoruz?", "O2 ve L1 ile aynı evet/hayır tablosu",
  "Lale gives herself points for three qualities. Then her friends give her points, too. She shows the results to the class and talks about them.\n\n**Which report can Lale give, according to the graph?**",
  sec("D", "I think I'm patient, but my friends don't agree.", [
    ("I think I'm talkative, but my friends don't agree.", "'Talkative' sütunlarının hangisinin Lale'ye ait olduğunu karıştırır."),
    ("My friends and I both think that I'm very patient.", "Yalnız Lale'nin 9 puanını okur; arkadaşlarının 3 puanını görmez."),
    ("My friends think that I'm not very generous.", "Arkadaşlarının verdiği 8 puanı düşük sanır; en yüksek puanlardan biridir.")]),
  "Aynı özellikteki iki sütun karşılaştırılır: yakınsa görüş ortak, uzaksa görüş ayrıdır.", "Patient: Lale 9, arkadaşları 3. Talkative: Lale 4, arkadaşları 9. Generous: 8 ve 8.", "Lale kendini sabırlı buluyor, arkadaşları bu görüşte değil.",
  lambda y: K8.cift_cubuk(y, "What is Lale like? (points out of 10)", ["patient", "talkative", "generous"], ["Lale", "her friends"], [[9, 4, 8], [3, 9, 8]], 10, 2, y_adi="Points"), "grafik", "Lale'nin ve arkadaşlarının puanları yalnız grafiktedir.", "zor"),
11: onar("Dedenin kasketini babaya ait sayar; baba bıyıklıdır ve kasketi yoktur.", "Atkuyruklu Zeynep'i kısa kıvırcık saçlı biriyle karıştırır.", "Ninenin gri saçını anneye ait sayar; annenin saçı koyudur.", "C",
  secenekler=["My dad has got a beard and he wears a cap.", "My sister Zeynep has got short curly hair.", "My grandpa wears a cap and my grandma wears glasses.", "My mum has got short grey hair and she wears glasses."],
  sonuc="Kasketli dede ve gözlüklü nineyi anlatan cümle doğrudur. Cevap C."),
12: yen("KG14", "okul görevlisini tanıtma", "resimde yapılan işi söylüyor; görünüş ve kişilikle ilgisi yok",
  "Duru is speaking about the school caretaker. She follows the four steps on her speech plan. She has already said three sentences:\n\n<i>\"This is Salih Bey, our caretaker. He is a tall man with a grey moustache. He is very helpful.\"</i>\n\n**Which sentence should Duru say next?**",
  sec("A", "He repairs our broken chairs in his lunch break.", [
    ("He also has got big hands and dark brown eyes.", "İkinci adıma geri döner; görünüş bilgisi zaten verilmiştir."),
    ("He is a very kind, friendly and generous person.", "Üçüncü adımı uzatır; örnek yerine yeni sıfatlar ekler."),
    ("His name is Salih and he works at our school.", "Birinci adımı yineler; tanıtma cümlesi söylenmiştir.")]),
  "Söylenen cümleler plandaki adımlarla eşlenir; sıradaki adım bulunur.", "1. ad: 'This is Salih Bey'; 2. görünüş: 'tall, grey moustache'; 3. kişilik: 'helpful'; sıradaki 4. adım örnektir.", "Yardımseverliği gösteren örnek, kırık sandalyeleri onarmasıdır.",
  lambda y: K8.akis(y, ["Introduce the person.", "Describe the person's appearance.", "Say one thing about his or her personality.", "Give an example of this personality."], baslik="My speech plan"), "şema", "Konuşmanın adımları yalnız plandadır."),
13: onar("Düşünce balonlarının sahiplerini değiştirir; futbolu düşünen Emre'dir.", "Yalnız top balonuna bakar, Ali'nin kitapları düşündüğünü görmez.", "Ayakta duran çocukları boş geziyor sanır; ikisinin de planı vardır.", "C"),
14: yen("KG15", "kaçış odası görevleri", "9 ile aynı 'portreyi tarife eşle' işi",
  "Four friends are playing an escape-room game, and every player needs a role. Kaan talks about his friend Zehra:\n\n<i>\"Zehra reads everything twice and she never hurries. She doesn't like running, and she is too shy to give orders to other people.\"</i>\n\n**Which role is the best for Zehra?**",
  sec("C", "the Reader", [
    ("the Leader", "Zehra'nın dikkatli oluşunu liderlik için yeterli sayar; 'shy' sözcüğünü atlar."),
    ("the Runner", "'Doesn't like running' cümlesindeki olumsuzluğu kaçırır."),
    ("the Joker", "Kaan'ın sözlerinde şakacılıkla ilgili bilgi yokken arkadaşlık bilgisini buna yorar.")]),
  "Davranışlar kişilik sıfatlarına çevrilip rol kartlarındaki özelliklerle eşlenir.", "'reads everything twice' → careful; 'never hurries' → patient. Reader kartı: patient and careful.", "Zehra'ya en uygun rol Reader'dır.",
  lambda y: F.tablo(y, "ESCAPE ROOM · Roles", ["Role", "This player ...", "He or she must be ..."], [["Leader", "tells everyone what to do", "outgoing and brave"], ["Runner", "takes the keys to the doors", "fast and energetic"], ["Reader", "studies the secret letters", "patient and careful"], ["Joker", "makes the guard laugh", "funny and cheerful"]], ilk_gen=260, renk="#E98A3A"), "tablo", "Rollerin gerektirdiği özellikler yalnız oyun tablosundadır."),
15: onar("Mine'nin sözünü değiştirmeden söyler; 'my' Elif'in kendi kardeşini anlatır.", "'Tall' ile 'helpful' bilgilerini karşıt sözcüklerle aktarır.", "Mine'nin kız olduğunu unutup 'his', erkek kardeş için de 'sister' der.", "A",
  secenekler=["Her brother is twenty and tall. He is shy but helpful.", "My brother is twenty and tall. He is shy but helpful.", "Her brother is twenty and short. He is shy and rude.", "His sister is twenty and tall. She is shy but helpful."],
  sonuc="'My brother' aktarılırken 'her brother' olur, öteki bilgiler aynı kalır. Cevap A."),
17: onar("'Always shares' ile 'likes sharing' ifadelerinin aynı anlama geldiğini görmez.", "'Not selfish' ifadesindeki olumsuzluğu kaçırır; cümle 'generous' ile uyumludur.", "Kalem vermeyi paylaşmanın bir örneği olarak düşünmez.", "D"),
18: onar("Fotoğraftaki okul bahçesinden bisikleti çıkarır; yazıda bisiklet geçmez.", "Ali'yi sporcu sanır; yazı şakalarını ve derslerini anlatır.", "Fotoğrafın altındaki 'school garden' sözünü sayfanın konusu sanır.", "B",
  secenekler=["Ali's New Bicycle: A Birthday Present", "Meet Ali: A Funny and Hard-working Boy", "A Great Match: Ali Scores Three Goals", "Our School Garden: Ali Plants Flowers"],
  kok="The school newspaper has a page about Ali this month, but the headline is missing.\n\n**Which headline is the most suitable for the newspaper page?**",
  veri="Yazı Ali'nin şakalarını (tells jokes) ve çalışkanlığını (works very hard) anlatır.", uyaran="belge", gorsel_islev="Haberin metni yalnız gazete sayfasındadır.",
  g=lambda y: F.belge(y, "?  ?  ?", "Ali is in class 7/B. Everybody in his class knows him because he always tells jokes and makes his friends laugh. He has got short dark hair and a big smile.\n\nAli is also a great student. He does his homework every day and studies for hours before exams. \"He never gives up,\" says his teacher. \"He works very hard, and he helps his classmates too.\"", ust="THE SCHOOL TIMES · 7th Grade News", avatar_ad="ali", boy=38, renk="#6B4FA0", alt="Photo: Ali in the school garden"), gorsel_kaynak=None),
19: onar("Soruyu evet/hayır sorusu sanır; komşuyla ilgili hiçbir bilgi vermez.", "Sorunun komşuyla ilgili olduğunu atlar, kendini anlatır.", "'What is he like?' sorusunu nasıl yaşadığı sanır; görünüş ve kişilik söylemez.", "B",
  secenekler=["Yes, I have. We've got a new neighbour in our building.", "He's got short black hair and he is a very polite man.", "I'm tall and polite. I always say hello to my neighbours.", "He lives on the third floor with his wife and two cats."],
  kok="In the English lesson, the teacher asks each student to report on a neighbour's appearance and personality.\n\n**Teacher:** What does your new neighbour look like, Can? And what is he like?\n**Can:** ______\n\n**Which report answers both of the teacher's questions?**",
  veri="'What does he look like?' görünüşü, 'What is he like?' kişiliği sorar.",
  sonuc="Hem görünüşü (short black hair) hem kişiliği (polite) bildiren yanıt B'dir."),
}
O = {
1: dict(karar="onar", kurgu="KG17", parts=[
  ("Write one sentence about her appearance.", "She has got short grey hair. / She wears glasses.", 3, (1, "Yalnız sözcük yazan cevap (\"glasses\") 1 puan alır.")),
  ("Write one sentence about her hobbies.", "She likes painting and baking cakes.", 3, (2, "İki hobiden yalnız birini cümleyle yazan cevap 2 puan alır.")),
  ("Ali says, \"My grandma is a good teacher for small children.\" Support his idea with a personality word on the card.", "She is a good teacher because she is patient (kind).", 4, (2, "Karttaki sıfatı yazıp 'because' ile öğretmenliğe bağlamayan cevap 2 puan alır."))]),
2: dict(karar="onar", kurgu="KG8", parts=[
  ("Write the name of the student who wears glasses.", "Can.", 2, None),
  ("Report two things about Elif in one sentence. Use \"but\".", "Elif is tall, but she doesn't wear glasses. / Elif is tall, but she hasn't got a fringe.", 4, (2, "İki bilgiyi doğru verip cümleleri 'but' ile bağlamayan cevap 2 puan alır.")),
  ("A new teacher wants to call Ayşe, but Elif and Ayşe are both tall. Write a sentence that will help the teacher find Ayşe. Explain why it helps.", "Ayşe has got a fringe. Elif hasn't got a fringe, so the teacher can find Ayşe.", 4, (2, "Ayırt eden özelliği (fringe) yazıp Elif'le farkını açıklamayan cevap 2 puan alır."))]),
3: dict(karar="onar", kurgu="KG3", parts=[
  ("Write the number of students with green eyes.", "Three.", 2, None),
  ("Compare blue eyes and black eyes. Write one sentence with the numbers in the graph.", "Eight students have got black eyes, but five students have got blue eyes. / More students have got black eyes than blue eyes (8 > 5).", 4, (2, "Karşılaştırmayı doğru kurup grafikteki sayıları yazmayan cevap 2 puan alır.")),
  ("Selin says, \"Most students in my class have got brown eyes.\" Decide if she is right. Use the numbers in the graph.", "She isn't right. Twelve students have got brown eyes, but sixteen students haven't. (28 öğrencinin yarısı 14'tür.) / \"Brown is the most common colour, but it isn't more than half of the class.\"", 4, (2, "Kahverenginin en yüksek çubuk olduğunu yazıp sınıf toplamıyla karşılaştırmayan cevap 2 puan alır."))]),
4: dict(karar="onar", kurgu="KG7", parts=[
  ("Report her job and appearance.", "Elif's aunt is a doctor. She has got short blond hair.", 4, (2, "Meslek ya da görünüşten yalnız birini doğru aktaran cevap 2 puan alır.")),
  ("Report her personality.", "She is very hard-working and kind.", 2, (1, "İki sıfattan yalnız birini aktaran cevap 1 puan alır.")),
  ("Elif says \"my aunt\", but your report starts with \"Elif's aunt\". Explain why you change this part.", "I say \"Elif's aunt\" (her aunt) because she isn't my aunt. She is Elif's aunt.", 4, (2, "'my' sözcüğünün 'her' olduğunu yazıp nedenini açıklamayan cevap 2 puan alır."))]),
5: dict(karar="onar", kurgu="KG18", parts=[
  ("Write the first part of your report. Say the student's name and describe his or her appearance.", "This is Emre. He has got short black hair.", 4, (2, "Adı yazıp fotoğraftaki görünüşe uymayan ya da görünüş içermeyen cevap 2 puan alır.")),
  ("Write the second part of your report. Choose a personality adjective and explain it with the teacher's note.", "He is hard-working because he never misses his homework. / Defne is cheerful because she always laughs. / Zeynep is generous because she shares her lunch.", 6, (3, "Nota uygun sıfatı yazıp öğretmenin notunu gerekçe olarak kullanmayan cevap 3 puan alır."))]),
}
