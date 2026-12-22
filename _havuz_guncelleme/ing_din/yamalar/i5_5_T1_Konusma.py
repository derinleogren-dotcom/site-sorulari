# İngilizce 5 · 5_T1_Konusma
BIRIM = "5_T1_Konusma"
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
BT = [5, 8]
on(1, "KG8", s=["Goodbye, Ali! See you tomorrow.", "I'm fine, thanks. And you, Ali?", "Hi, Ali! I'm Defne. Nice to meet you.", "It's in the library, near the lab."], A="Vedalaşma sözüdür; daha yeni tanışan biri bunu söylemez.", B="'How are you?' sorusunun yanıtıdır; Ali adını soruyor.", D="Bir eşyanın ya da yerin nerede olduğunu söyler, ad bildirmez.", veri="Ali: 'Hello! I'm Ali. What's your name?' Yanıtta selam ve ad bulunmalı.")
ye(2, "KG8", "mikrofonu isteme", "4, 9 ve 11 ile aynı boş balonlu sahne",
  "Ms. Yılmaz teaches her class how to ask for something politely. Later, Can needs the microphone for his talk, and he uses all three steps on the card.\n\n**What does Can say to the school assistant?**",
  "Excuse me, can I use the microphone, please?", [("Hello, can I use the microphone, please?", "Selam verir ama karttaki ilk adım olan 'Excuse me' sözünü kullanmaz."), ("Excuse me, give me the microphone, please.", "İlk ve son adım vardır; soru yerine emir cümlesi kurar."), ("Excuse me, can I use the microphone now?", "İki adımı uygular, 'please' sözcüğünü unutur.")],
  ("Kibar istek, karttaki üç adımın hepsini taşımalıdır.", "Excuse me → 1; can I … ? → 2; please → 3.", "Üç adımı birlikte kullanan cümle mikrofonu kibarca ister."),
  lambda y: F.belge(y, "ASK POLITELY!", "1. Say \"Excuse me\".\n2. Ask a question with \"Can I …?\"\n3. Say \"please\" at the end.", boy=48, renk="#6BAA5A"), "Üç adım yalnız karttadır.", "belge")
on(3, "KG17", A="Önce 'When …?' sorusunu yanıtlar, iki sorunun sırasını karıştırır.", B="'When does it meet?' sorusuna ülke adıyla yanıt verir.", D="Kulüp davetine vedalaşarak yanıt verir; konuşma sürdüğü için uymaz.")
ye(4, "KG15", "okula gelen konuğa yol gösterme", "2, 9 ve 11 ile aynı boş balonlu sahne; yanıt haritasız bulunuyor",
  "Elif is helping visitors at the school gate today. A man says, \"Good morning! I'm here for the writer's talk. Where is it?\" Elif looks at the school guide.\n\n**What should Elif say?**",
  "It's in the conference hall. Go to the ground floor.", [("It's in the library. Go to the second floor.", "Yazar sözcüğünden kitapları düşünür; konuşma kütüphanede değildir."), ("It's in the conference hall. Go to the first floor.", "Salonu doğru bulur, katı yönetim bölümünün satırından okur."), ("It's in the classroom. Go to the third floor.", "Konuşmanın sınıfta yapıldığını sanır; rehberde konuşma başka yerdedir.")],
  ("Yol gösterirken konuğun istediği etkinliğin yeri rehberden bulunur.", "Writer's talk → conference hall → ground floor.", "Elif, konuğu zemin kattaki konferans salonuna gönderir."),
  lambda y: F.tablo(y, "SCHOOL GUIDE · TODAY", ["Floor", "Places"], [["3rd floor", "classrooms 5/A – 5/D"], ["2nd floor", "library, lab"], ["1st floor", "administration department"], ["Ground floor", "conference hall (writer's talk), canteen"]], boy=42, ilk_gen=380, renk="#4A7FC1"), "Etkinliğin yeri ve katı yalnız rehberdedir.", "tablo")
on(6, "KG15", B="Telefon ile topu karıştırır: I. resimde telefon, IV. resimde top vardır.", C="Okuma ile sandviç yemeyi karıştırır; okuma kütüphanededir.", D="Cümleleri resimlerin veriliş sırasıyla eşler, işaretlere bakmaz.")
ye(7, "KG3", "ortak dil bulma", "9 ve 13 ile aynı 'bayram konuşması' olayı; III. öncül bariz yanlış",
  "Three guest students are at the school for the festival. They want to talk to one another, and the table shows their languages.\n\nI. Mia and Luis can talk to each other in Spanish.\nII. Mia and Hana can talk to each other in English.\nIII. Luis and Hana can talk to each other in English.\n\n**Which statements are correct?**",
  "I and II", [("I only", "Mia ile Hana'nın ortak dilinin İngilizce olduğunu görmez."), ("II and III", "Luis'in satırında İngilizce olmadığını fark etmez, İspanyolcayı da atlar."), ("I, II and III", "Mia herkesle konuşabildiği için üç kişinin de anlaştığını sanır.")],
  ("İki kişinin konuşabilmesi için ikisinin satırında da aynı dil bulunmalıdır.", "Mia–Luis: Spanish. Mia–Hana: English. Luis–Hana: ortak dil yok.", "I ve II doğru, III yanlıştır."),
  lambda y: F.tablo(y, "OUR GUESTS", ["Name", "Languages"], [["Mia", "English, Spanish"], ["Luis", "Spanish, French"], ["Hana", "Japanese, English"]], boy=46, renk="#6BAA5A"), "Konukların dilleri yalnız tablodadır.", "tablo")
on(9, "KG6", B="Yaş sormak için kullanılır; müdürün yanıtında yaş yoktur.", C="Ülke ya da şehir sorar; yanıt kulüpleri sayıyor.", D="Renk sorar; yanıttaki 'six clubs' bilgisiyle ilgisi yoktur.", sonuc="Yanıt 'There are six clubs' ile başladığı için soru kulüp sayısını sormalıdır.")
on(10, "KG4", kok="Elif is presenting her guitar to the class in a 'show and tell' activity. All her sentences should be about her guitar or her music.\n(I) \"This is my guitar. It's from my grandpa.\"\n(II) \"I play it every day after school.\"\n(III) \"I'm in the music club. We meet on Mondays.\"\n(IV) \"My favourite lesson is Maths because I like numbers.\"\n\n**Which sentence does <u>NOT</u> fit Elif's presentation?**",
  A="Gitarı ve kimden geldiğini tanıtır; sunumun ilk cümlesidir.", B="'It' gitarın yerini tutar; ne zaman çaldığını anlatır.", C="Müzik kulübü konunun içindedir; konu dışı sanılmamalıdır.", veri="Sunumun konusu gitar ve müzik; IV. cümle matematikten söz ediyor.")
ye(11, "KG2", "maçta kavga eden arkadaşlar", "2, 4 ve 9 ile aynı boş balonlu sahne; 3 ve 18 ile aynı kulüp seçimi",
  "Class 5/A and class 5/B are playing football. Two players push each other and start to fight over the ball. Kerem is the captain, and he wants to stop them.\n\n**What should Kerem say?**",
  "Don't fight! Follow the rules and play safe.", [("Let's get started! Everybody is ready now.", "Bir işi başlatma sözüdür; maç zaten sürüyor ve sorun kavgadır."), ("Line up, nice and straight, near the gate!", "Sıraya girme çağrısıdır; iki oyuncunun kavgasını durdurmaz."), ("Sit down and relax. The lesson is over.", "Dinlenmeye çağırır; maç alanında ve kavga sırasında uymaz.")],
  ("Kalıp cümle, konuşanın amacına göre seçilir.", "Amaç: kavgayı durdurmak. 'Don't fight' olumsuz emir, 'play safe' güvenli oyun çağrısıdır.", "Kerem kurallara uymalarını ve güvenli oynamalarını söyler."))
on(12, "KG17", A="Kantindeki molayı, sınıfı göstermeden önceye koyar.", B="Sınıfı gösterip sonra tanışır; oysa ilk söz 'Are you new?' sorusudur.", D="Vedalaşmayı kantinden önceye koyar; 'See you tomorrow' günün sonudur.")
on(13, "KG18", B="Japonya ve İtalya'dan gelen çocukları kaçırır, Ayşe'nin yorumunu atlar.", C="Yusuf'un yorumunu doğru sayar; konuşmada kütüphane kuralı yoktur.", D="'I'm very excited' cümlesinin duygu bildirdiğini görmez, Ece'yi atlar.")
ye(14, "KG14", "arkadaşını tanıtma", "kart notu işi 15 ve 19'da da var; yanlış not bariz",
  "Kerem introduces his e-pal Luis to the class like this:\n<i>\"This is my friend Luis. He's from Mexico. He likes playing the guitar.\"</i>\nNow it is Ece's turn. She introduces her e-pal and follows Kerem's model.\n\n**Which introduction is correct for the girl on the card?**",
  "This is my friend Sofia. She's from Argentina. She likes dancing.", [("This is my friend Sofia. He's from Argentina. He likes dancing.", "Modeldeki 'he' zamirini kız için de aynen kullanır."), ("This is my friend Sofia. I'm from Argentina. I like dancing.", "Arkadaşını değil kendini anlatır; 'she' yerine 'I' kullanır."), ("This is my friend Sofia. She's from Mexico. She likes dancing.", "Zamiri değiştirir ama ülkeyi modelden kopyalar.")],
  ("Modelin yapısı korunur; ad, zamir, ülke ve etkinlik yeni kişiye göre değişir.", "Kart: Sofia, a girl, Argentina, dancing. Kız için 'she' kullanılır.", "Dört bilgiyi de doğru değiştiren tanıtım seçilir."),
  lambda y: F.belge(y, "MY E-PAL", "Name: Sofia (girl)\nCountry: Argentina\nLikes: dancing", boy=50, renk="#8A6BB8"), "Sofia'nın ülkesi ve sevdiği etkinlik yalnız karttadır.", "rol kartı")
on(15, "KG14", A="Defne'nin şehrini Can'ın kartından alır; Defne Ankaralıdır.", B="Can ile Defne'nin şehir ve kulüp bilgilerini birbirine karıştırır.", C="Bilgiler doğrudur ama 'I from' yazar; 'am' eksiktir.", veri="Can: İzmir, science club. Defne: Ankara, drama club. Kalıp: I'm … I'm from … I'm in the …", sonuc="Karttaki bilgileri ve 'I'm' yapısını doğru kullanan seçenek seçilir.")
on(16, "KG7", A="En yüksek sütunu İtalya sanır; Almanya 8, İtalya 5'tir.", C="En kısa sütunu İngiltere (4) sanır; Japonya 2'dir.", D="Japonya ile İtalya sütunlarını ters okur: 2, 5'ten azdır.", veri="Germany 8, Italy 5, England 4, Japan 2.", sonuc="En çok konuk Almanya'dan, en az konuk Japonya'dandır.")
on(17, "KG8", A="Kulübün gününü ve yerini söyler; duygu ve neden yoktur.", B="Kendini tanıtır; öğretmenin sorduğu duyguya yanıt vermez.", C="Okul kurallarını sıralar; 'How do you feel?' sorusuna uymaz.", veri="Soru 'How do you feel?'; yanıtta duygu (happy) ve neden (because) aranır.", sonuc="Duygu ve nedeni birlikte veren tek yanıt drama kulübünden söz edendir.")
ye(18, "KG4", "antrenörün mesajını iletme", "3 ve 11 ile aynı kulüp ve gün seçimi",
  "Yusuf is the team captain. The coach gives him this note and says, \"Please tell the team.\" Four players hear four different messages, but only one of them is correct.\n\n**Which message gives the coach's information correctly?**",
  "No training today. Come tomorrow at four, and bring your water.", [("No training tomorrow. Come today at four, and bring your water.", "Bugün ile yarını yer değiştirir; antrenman bugün yok."), ("No training today. Come tomorrow at five, and bring your water.", "Eski saati aktarır; notta 'four o'clock, not five' yazıyor."), ("No training today. Come tomorrow at four, and bring your uniform.", "Gün ve saat doğrudur, getirilecek eşyayı değiştirir.")],
  ("Bir mesaj iletilirken gün, saat ve istenen eşya değişmeden aktarılır.", "Not: no training today; tomorrow, four o'clock, not five; water.", "Üç bilgiyi de doğru aktaran mesaj seçilir."),
  lambda y: F.belge(y, "FOR THE TEAM", "There is no training today.\nCome to the sports field tomorrow at\nfour o'clock, not five.\nDon't forget your water!\nCoach Murat", boy=46, renk="#6BAA5A"), "Antrenörün verdiği bilgiler yalnız nottadır.", "belge")
ye(19, "KG17", "yıl sonu gösterisi sunuculuğu", "kulüp ikonuyla kişi eşleme 11, 14 ve 18'de de var",
  "Ece is on the stage at the school show, and she reads the names of the groups. She has just said, \"Thank you, ballet club! That was beautiful.\"\n\n**What does Ece say next?**",
  "And now, here is the music club with two songs!", [("And now, here is the folk dance club from Class 5/C!", "Programın ilk grubunu söyler; o gösteri baleden önce bitti."), ("And now, here is the drama club with a short play!", "Son grubu söyler, üçüncü sıradaki müzik kulübünü atlar."), ("And now, here is the music club with a short play!", "Sıradaki grubu bulur ama gösterisini alttaki satırdan okur.")],
  ("Sunucu, biten gösteriden sonraki satırı söyler.", "2 ballet club → 3 music club (two songs) → 4 drama club (a short play).", "Sırada iki şarkıyla müzik kulübü vardır."),
  lambda y: F.tablo(y, "SCHOOL SHOW", ["", "Club", "Show"], [["1", "folk dance club", "dances from Rize"], ["2", "ballet club", "Swan Lake"], ["3", "music club", "two songs"], ["4", "drama club", "a short play"]], boy=44, ilk_gen=140, renk="#D9574F"), "Gösterilerin sırası yalnız programdadır.", "program")
on(20, "KG3", A="'Come to the football club on Friday' sözünün davet olduğunu görmez.", B="Konuşmada yaş sorusu yoktur; I. cümledeki soruyu da atlar.", C="Konuşmada geçmeyen yaş sorusunu var sayar.")
oy(1, "KG14", [(None, None, None, (1, "Selam ve adı yazıp sınıfı ya da soruyu yazmayan cevap 1 puan alır.")), (None, None, None, (1, "Yalnız adı yazıp sınıf ya da tanışma sözü eklemeyen cevap 1 puan alır.")), (None, None, None, (1, "Konusu anlaşılan ama soru yapısı bozuk cevap (\"Where you from?\") 1 puan alır.")),
  ("Defne introduces Ali to her friend. Write two sentences with \"he\".", "This is Ali. He is in 5/A. He is from İzmir.", 4, (2, "Bir doğru cümle yazan ya da \"he\" yerine \"she\" kullanan cevap 2 puan alır."))])
oy(2, "KG15", [(None, None, None, "="), (None, None, None, "="),
  ("Another student says, \"I'm hungry.\" Write where this student can go and tell the way. Use the map.", "Go to the canteen. It's opposite you / next to the library.", 3, (1, "Yalnız \"canteen\" yazıp yerini tarif etmeyen cevap 1 puan alır."))])
oy(3, "KG8", [(None, None, None, "="), (None, None, None, (1, "Afişteki bir bilgiyi soran ama soru yapısı bozuk cevap (\"Where chess club?\") 1 puan alır.")),
  ("Your friend says, \"I'm shy, and I don't like sports.\" Write which club you suggest and why.", "Join the chess club. You play with one friend, and it is quiet. (Futbol dışında uygun bir kulüp ve nedeni kabul edilir.)", 4, (2, "Uygun bir kulüp önerip nedenini yazmayan cevap 2 puan alır."))])
oy(4, "KG6", [(None, None, None, "="), ("Mia says, \"I love painting.\" Write one more question to ask her about this.", "Are you in the art club? / Do you paint every day? / What do you like painting?", 2, (1, "Resimle ilgili ama soru yapısı bozuk cevap 1 puan alır.")), ("Write one sentence to thank Mia.", "Thank you very much, Mia! Welcome to our school.", 2, (1, "Yalnız \"Thanks\" yazan cevap 1 puan alır."))])
oy(5, "KG1", [(None, None, None, (1, "Sabah ve okul sonrası duygularından yalnız birini doğru yazan cevap 1 puan alır.")),
  ("Write one thing that is the same for all three students after school.", "They are all happy after school.", 2, (1, "Yalnız bir öğrencinin okul sonrası duygusunu yazan cevap 1 puan alır.")), ("Write 2–3 sentences about your feelings at your new school. Give a reason.", None, None, "=", 1)])
