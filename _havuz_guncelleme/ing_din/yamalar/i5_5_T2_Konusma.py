# İngilizce 5 · 5_T2_Konusma
BIRIM = "5_T2_Konusma"
import re as _re, yama as _Y
_B = {t: {q["no"]: q for q in _Y.taban(_Y.yollar("i5", BIRIM)[t])["sorular"]} for t in "TO"}
T, O, BT, BO = {}, {}, [], []
def on(no, kg, kok=None, ilke=None, veri=None, sonuc=None, sil=(), s=None, **cd):
    """onar: harfle verilen gerekçeler değişir, ötekiler kalır; sil: silinecek alanlar."""
    q = _B["T"][no]; ek = {k: cd.pop(k) for k in ("istem", "g", "gorsel", "gorsel_islev", "uyaran", "belge") if k in cd}
    d = dict(karar="onar", kurgu=kg, celdiriciler={**q["celdiriciler"], **cd}, **ek)
    for a, v in (("kok", kok), ("ilke", ilke), ("veri", veri), ("sonuc", sonuc), ("secenekler", s)):
        if v: d[a] = v
    for a in sil: d[a] = None
    T[no] = d
def ye(no, kg, alan, neden, kok, dogru, celd, coz, g=None, isl=None, uy="metin", **k):
    """yenile: cevap harfi tabandan alınır; celd = 3 (şık, gerekçe); coz = (ilke, veri, sonuç)."""
    q = _B["T"][no]
    d = dict(karar="yenile", kurgu=kg, baglam_alani=alan, beceri=alan, tip=("Görselli · " if g else "Bağlam · ") + alan, neden=neden, kok=kok,
             kok_tipi="olumsuz" if "NOT" in kok else "olumlu", uyaran=uy, **sec(q["cevap"], dogru, celd), ilke=coz[0], veri=coz[1], sonuc=coz[2])
    for a in ("belge", "tablo", "metin", "secenek_sutun"):
        if a in q: d[a] = None
    if g: d.update(g=g, gorsel_islev=isl)
    elif "gorsel" not in k: d["gorsel"] = None
    d.update(k); T[no] = d
def oy(no, kg, parts, karar="onar", **k):
    """parts: (görev|None, beklenen|None, puan|None, (puan, metin)|None|'='); None tabandaki değeri, '=' tabandaki kısmi puanı korur."""
    q = _B["O"][no]; out = []
    for i, (kok, bek, puan, ks, *j) in enumerate(parts):   # 5. öğe: tabandaki alt soru sırası
        i = j[0] if j else i; b = q["parts"][i] if i < len(q["parts"]) else {}
        if ks == "=":
            m = _re.sub(r"^\S+ KISMİ PUAN:\s*", "", b["puanlama"]["kismi"]); ks = (max(int(x) for x in _re.findall(r"(\d+) puan", m)), m)
        out.append((f"**{kok}**" if kok else b["kok"], bek or b["beklenen"], puan or b["puan"], ks))
    d = dict(karar=karar, kurgu=kg, parts=out)
    if karar == "yenile":
        for a in ("belge", "tablo", "metin"):
            if a in q: d[a] = None
        if "g" not in k: d["gorsel"] = None
    d.update(k); O[no] = d
BT = [3, 5, 6, 9, 11, 17]
ye(1, "KG8", "sınıf konuşmasına ekleme", "ilgisiz sözcük listeleri (hayvan, yiyecek, taşıt) yanıtı ele veriyor",
  "Ece shows the plan of her talk to her teacher. The teacher says, \"This is a good plan. But your friends want to hear a time, too. Please add one sentence with a time.\"\n\n**Which sentence should Ece add to her talk?**",
  "The first lesson starts at half past eight.", [("The first lesson on Mondays is always Turkish.", "Gün ve ders adı verir; öğretmenin istediği saat bilgisi yoktur."), ("The two lessons in the morning are great fun.", "'Morning' günün bölümüdür; dersin kaçta olduğunu söylemez."), ("The break is long, and we play in the garden.", "Teneffüsü anlatır; ne zaman başladığını belirtmez.")],
  ("Konuşma planına, öğretmenin istediği bilgi türü eklenir: a time.", "Planda gün, dersler ve teneffüs var; saat yok. 'At half past eight' bir saattir.", "Saat bildiren tek cümle ilk dersin 8.30'da başladığını söyler."),
  lambda y: F.belge(y, "MY MONDAY MORNING", "Say hello.\nTalk about two lessons: Turkish and Maths.\nTalk about the break.\nSay thank you.", boy=48, renk="#4A7FC1"), "Konuşma planında saat olmadığı yalnız karttan görülür.", "not")
ye(2, "KG6", "afiş asmaya yardım", "cetvel ödünç isteme; gitar şıkkı bariz ilgisiz, borrow diyaloğu birimlerde çok tekrarlı",
  "There are ten new posters in the classroom box.\n<i>Ms. Kaya:</i> \"Emre, would you like to hang the posters with me?\"\nEmre loves this kind of work, and he has free time now.\n\n**What does Emre say to Ms. Kaya?**",
  "I'd love to. Where are the posters?", [("Sorry, I can't. I don't feel all right.", "Öneriyi geri çevirir; Emre bu işi seviyor ve boş zamanı var."), ("Can you give me a hand with the posters?", "Kendisi yardım ister; oysa yardım isteyen öğretmendir."), ("You're welcome. The posters are great.", "Teşekküre verilen yanıttır; burada teşekkür değil öneri var.")],
  ("'Would you like to …?' önerisi 'I'd love to' ile kabul edilir.", "Emre bu işi seviyor ve zamanı var; öneriyi kabul eder ve afişlerin yerini sorar.", "Emre 'I'd love to' diyerek yardım etmeyi kabul eder."))
ye(4, "KG15", "hasta arkadaşa telefonla bilgi", "ikonlu ders programından gün bulma; dört birimde tekrar",
  "It is Wednesday evening. Mia is better now, and she can go to school tomorrow. She phones you and asks, \"What do I need for tomorrow?\" You look at the class list.\n\n**What do you say to Mia?**",
  "Bring a dictionary and a notebook.", [("Bring your paints and some big sheets.", "Bugünün (çarşamba) satırını okur; Mia yarını soruyor."), ("Bring your sports shoes and a T-shirt.", "Cumanın satırını okur; çarşambadan sonraki gün perşembedir."), ("Bring a ruler and a pencil case.", "Salının satırını okur; o gün geride kalmıştır.")],
  ("Önce 'tomorrow' sözcüğünün hangi gün olduğu bulunur, sonra o günün satırı okunur.", "Bugün Wednesday, yarın Thursday. Thursday: a dictionary, a notebook.", "Mia'ya sözlük ve defter getirmesi söylenir."),
  lambda y: F.tablo(y, "WHAT DO WE NEED?", ["Day", "Things"], [["Tuesday", "a ruler, a pencil case"], ["Wednesday", "paints, big sheets"], ["Thursday", "a dictionary, a notebook"], ["Friday", "sports shoes, a T-shirt"]], boy=46, ilk_gen=300, renk="#6BAA5A"), "Günlere göre gereken eşyalar yalnız listededir.", "tablo")
on(7, "KG15", A="I. saat 7.00'dir; Ali'nin kalkış saatiyle aynıdır.", B="III. saat 12.30'dur; 'half past twelve' ile uyuşur.", C="IV. saat 3.00'tür; eve dönüş saatini doğru söyler.", sonuc="II. saat 8.30'dur; 'nine o'clock' diyen cümle afişle uyuşmaz.")
ye(8, "KG7", "teneffüs etkinlikleri anketi", "okula geliş grafiği OYSS 4'te de var; 'nobody' diyen şık bariz yanlış",
  "Elif asks her classmates, \"What do you do at the break?\" Everybody chooses one activity. Now she presents the results to the class.\n\n**Which sentence should Elif say?**",
  "Nine students play games, but only three students read books.", [("Nine students read books, but only three students play games.", "Tablonun ilk ve son satırındaki sayıları yer değiştirir."), ("Seven students draw pictures, and five students talk to friends.", "Ortadaki iki satırın sayılarını birbirine karıştırır."), ("Nine students play games, but only three students draw pictures.", "İlk sayıyı doğru okur, resim çizenleri alttaki satırdan alır.")],
  ("Sunumda her etkinlik kendi satırındaki sayıyla söylenir.", "Play games 9, talk to friends 7, draw pictures 5, read books 3.", "Dokuz öğrenci oyun oynar, üç öğrenci kitap okur."),
  lambda y: F.tablo(y, "AT THE BREAK", ["Activity", "Students"], [["play games", "9"], ["talk to friends", "7"], ["draw pictures", "5"], ["read books", "3"]], boy=46, ilk_gen=460, renk="#E08A3C"), "Öğrenci sayıları yalnız tablodadır.", "tablo")
on(10, "KG4", A="'This is my classroom' tekil ve doğrudur; başlangıç cümlesidir.", B="'There is a big board' tekil isimle doğru kurulmuştur.", D="'I like my classroom' cümlesinde I ile yalın fiil doğrudur.", sonuc="'A computer' tekildir; III. cümle 'There is a computer …' olmalıdır.")
ye(12, "KG3", "askıdaki montu tarif etme", "eşya kartları birimde ikinci kez; yanıt tek sözcükle bulunuyor",
  "It is cold in the garden. Can goes back to the classroom for Kerem's coat.\n<i>Can:</i> \"Which coat is your coat?\"\n<i>Kerem:</i> \"It's blue.\"\n<i>Can:</i> \"But there are three blue coats here!\"\nKerem says one more sentence, and Can brings coat 2.\n\n**What does Kerem say?**",
  "It's under the clock.", [("It's next to the door.", "1 numaralı montu tarif eder; o da mavidir ama Kerem'in değildir."), ("It's near the window.", "4 numaralı mavi montun yerini söyler; Can 2'yi getiriyor."), ("It's next to the board.", "3 numaranın yeridir; o mont kırmızıdır, mavi değildir.")],
  ("Aynı renkteki eşyaları ayırmak için yer bilgisi verilir.", "Mavi montlar: 1 next to the door, 2 under the clock, 4 near the window. Can 2'yi getiriyor.", "Kerem montunun saatin altında olduğunu söyler."),
  lambda y: F.tablo(y, "COATS IN 5/B", ["Coat", "Colour", "Where?"], [["1", "blue", "next to the door"], ["2", "blue", "under the clock"], ["3", "red", "next to the board"], ["4", "blue", "near the window"]], boy=44, ilk_gen=180, renk="#4A7FC1"), "Montların rengi ve yeri yalnız tablodadır.", "tablo")
on(13, "KG8", kok="At the end of the first month, your English teacher talks to every student. She asks, \"How do you feel about speaking English in class? And what is your plan?\"\n\n**Which answer gives both a feeling and a plan?**",
  s=["We speak English on Tuesdays, and the lesson starts at ten o'clock.", "I feel a bit shy because my friends speak English very well.", "I'll learn five new words every day and write them in my notebook.", "I feel a bit shy, but I'll speak English with my friends at the break."],
  A="Dersin gününü ve saatini söyler; duygu da plan da yoktur.", B="Duyguyu ve nedenini söyler; ne yapacağını anlatmaz.", C="Bir plan verir; konuşurken ne hissettiğini söylemez.", ilke="İki parçalı soruya iki parçalı yanıt verilir: duygu ve plan.", veri="'I feel a bit shy' duygudur; 'I'll speak English with my friends' plandır.", sonuc="Duyguyu ve planı birlikte veren yanıt sondaki yanıttır.")
on(14, "KG18", A="Planda matematik olmadığını görmez, üçüncü cümleyi yanlış sayar.", C="Saat 10.00'daki bilgisayar resmini IT dersiyle eşleştiremez.", D="Öğle yemeğini de ders sayar; planda iki ders vardır.", sonuc="İlk üç cümle doğrudur; planda üç değil iki ders bulunur.")
on(15, "KG6", s=["It's my favourite lesson, and we have it today.", "It's in the school garden at eleven o'clock.", "It's at eleven o'clock, and I have my paints.", "It's in the school garden, next to the gate."],
  A="Ders hakkında görüş bildirir; yer ve saat sorusu yanıtsız kalır.", C="Saati söyler ama 'Where …?' sorusuna yanıt vermez.", D="Yeri söyler ama 'what time?' sorusunu atlar.", sonuc="Hem yeri hem saati söyleyen tek yanıt bahçe ve saat on biri birlikte verir.")
ye(16, "KG18", "sevilen günü anlatma", "'konu dışı hayvan sözcükleri' hazırlık sorusu; üç birimde aynı kurgu",
  "The teacher asks two questions: \"What is your favourite school day? Why do you like it?\" Three students answer.\n\nI. <i>Ece:</i> \"It's Friday because we have PE and Drama.\"\nII. <i>Kerem:</i> \"I love Wednesdays. We have double Art lessons, and I love painting.\"\nIII. <i>Can:</i> \"It's Monday. It's the first day of the week.\"\n\n**Who answers both questions?**",
  "Ece and Kerem", [("Ece only", "Kerem 'because' demediği için nedenini söylemediğini sanır."), ("Kerem and Can", "Ece'nin 'because' ile verdiği nedeni gözden kaçırır."), ("Ece, Kerem and Can", "Can'ın pazartesi hakkında verdiği bilgiyi sevme nedeni sayar.")],
  ("İki soru vardır: gün ve neden. Neden, 'because' olmadan da anlatılabilir.", "Ece: Friday + PE, Drama. Kerem: Wednesday + double Art. Can: Monday, ama neden sevdiği yok.", "İki soruyu da Ece ve Kerem yanıtlar."))
ye(18, "KG4", "yeni öğretmenle röportaj", "'favourite food' sorusu bariz konu dışı; boş sınıf sahnesi",
  "Yusuf has four questions for the new teacher. The teacher starts to talk before the first question.\n<i>Mr. Arslan:</i> \"Hello! I'm Mr. Arslan, and I teach IT. My first lesson starts at nine o'clock every day.\"\n\n**Which question does Yusuf still need to ask?**",
  "Question 4", [("Question 1", "Öğretmen sözüne 'I'm Mr. Arslan' diye başlar; adını söylemiştir."), ("Question 2", "'I teach IT' cümlesinin bu soruyu yanıtladığını görmez."), ("Question 3", "'Starts at nine o'clock' bilgisini duymadığını sanır.")],
  ("Konuşmada yanıtı verilen soru yeniden sorulmaz.", "Ad: Mr. Arslan; ders: IT; saat: nine o'clock. Öğrenci sayısı söylenmedi.", "Yusuf yalnız dördüncü soruyu sormalıdır."),
  lambda y: F.belge(y, "MY QUESTIONS", "1. What's your name?\n2. What do you teach?\n3. What time does your first lesson start?\n4. How many students are there in your class?", boy=46, renk="#8A6BB8"), "Soruların sırası ve içeriği yalnız kâğıttadır.", "not")
on(19, "KG17", A="Öğle yemeğini (12.00), 8.30'daki ilk dersten önceye koyar.", B="Selam ve tanıtımla başlamaz; konuşmayı ders saatiyle açar.", D="'In the end' ile başlayan cümleyi sona bırakmaz.", sonuc="Tanıtım, 8.30, 12.00 ve 3.00 sırası izlenir: II – III – IV – I.")
on(20, "KG7", A="Üçüncü satırdaki çarpıyı görmez, bütün maddeleri olumlu sayar.", C="İlk satırdaki tiki görmez; Kerem yüksek sesle konuşmuştur.", D="İkinci satırdaki tiki görmez; Kerem yeni sözcükler kullanmıştır.", sonuc="Kerem yalnız arkadaşlarına bakmamıştır; üçüncü cümle yanlıştır.")
oy(1, "KG6", [(None, None, None, "="), ("Write what Ece says when she gives the pencil.", None, None, (1, "Yalnız \"Yes\" ya da \"OK\" yazıp verme sözünü (\"Here you are\") eklemeyen cevap 1 puan alır.")), (None, None, None, None),
  ("Ece needs her pencil, too. Write what she can say to Emre politely and give a reason.", "Sorry, I need it. I have only one pencil. / Sorry, I'm drawing a picture with it.", 3, (1, "Yalnız \"No\" ya da \"Sorry\" yazıp neden bildirmeyen cevap 1 puan alır."))])
oy(2, "KG8", [(None, None, None, (1, "Yalnız \"Sorry\" ya da yalnız \"I'm late\" yazan, izin istemeyen cevap 1 puan alır.")), (None, None, None, (1, "\"Again, please\" gibi isteği anlaşılan ama soru yapısı olmayan cevap 1 puan alır.")), (None, None, None, (1, "\"Spell it\" gibi soru sözcüğü eksik cevap 1 puan alır.")),
  ("Your friend says to the teacher, \"Give me a board marker!\" Write a better sentence and explain why it is better.", "Can I borrow a board marker, please? It is polite.", 3, (2, "Kibar cümleyi doğru yazıp nedenini açıklamayan cevap 2 puan alır."))])
oy(3, "KG15", [("Your pen friend asks, \"When do you have Music?\" Write your answer.", None, None, "="), (None, None, None, "="),
  ("Your pen friend says, \"Bring your sports shoes on Thursday!\" Explain if this is right or wrong. Use the timetable.", "It is wrong. We have PE on Friday, not on Thursday.", 3, (1, "\"Wrong\" yazıp beden dersinin gününü belirtmeyen cevap 1 puan alır."))])
oy(4, "KG7", [("Write how most students come to school.", None, None, None), (None, None, None, "="),
  ("Kerem says, \"More students come by bus than by car.\" Explain if he is right or wrong. Use two numbers.", "He is wrong. Four students come by bus, but seven students come by car.", 3, (1, "\"Wrong\" yazıp grafikten sayı vermeyen cevap 1 puan alır."))])
oy(5, "KG4", [(None, None, None, (1, "Listede tik almış maddeyi yalnız sözcükle (\"hello\") yazan cevap 1 puan alır.")), (None, None, None, "=")])
