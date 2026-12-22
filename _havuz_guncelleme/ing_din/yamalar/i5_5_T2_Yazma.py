# İngilizce 5 · 5_T2_Yazma
BIRIM = "5_T2_Yazma"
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
BT = [3, 7, 9, 16, 18]
ye(1, "KG4", "yazma öncesi sözcük kutuları", "ev, yiyecek, hayvan sözcükleri yanıtı ele veriyor; aynı sınıf sahnesi",
  "Defne is going to write about her school. Before writing, she puts her words in four boxes. But one word is in the wrong box.\n\n**Which box has the wrong word?**",
  "Box III", [("Box I", "'Weekend' sözcüğünü gün adı saymaz; başlık Days and Times'tır."), ("Box II", "Drama'nın bir ders adı olduğunu bilmez, yanlış sanır."), ("Box IV", "'Tidy' sözcüğünün eylem olduğunu hatırlamaz.")],
  ("Yazma öncesinde sözcükler başlıklarına göre gruplanır.", "Objects kutusunda poster, Music, seat var. Music bir eşya değil, ders adıdır.", "Yanlış sözcük üçüncü kutudadır; Music ikinci kutuya gider."),
  lambda y: F.tablo(y, "MY WORD BOXES", ["Box", "Title", "Words"], [["I", "Days and Times", "Monday, weekend, noon"], ["II", "Lessons", "Science, Drama, Maths"], ["III", "Objects", "poster, Music, seat"], ["IV", "Actions", "tidy, borrow, follow"]], boy=44, ilk_gen=130, renk="#4A7FC1"), "Kutulardaki sözcükler yalnız tablodadır.", "tablo")
ye(2, "KG8", "ödünç alınan sözlük için not", "kedi, pizza, büyükanne şıkları bariz konu dışı",
  "Kerem isn't in the classroom now. Can borrows Kerem's dictionary and writes a note for him. The teacher says, \"Good, but Kerem wants to know when he can have it back.\"\n\n**Which sentence completes Can's note?**",
  "You can have it back at noon.", [("You can find it on my desk now.", "Sözlüğün yerini söyler; ne zaman geri geleceğini bildirmez."), ("The lesson starts at ten o'clock.", "Saat verir ama bu, dersin saatidir; geri verme zamanı değildir."), ("I need it because my book is old.", "Ödünç alma nedenini ekler; zamanla ilgili bilgi vermez.")],
  ("Nota, okuyanın gereksindiği bilgi eklenir: when he can have it back.", "'Have it back' geri almak, 'at noon' zaman bildirir.", "Boşluğa sözlüğün öğlen geri verileceğini söyleyen cümle gelir."),
  lambda y: K8.sayfa(y, "", "Hi Kerem,\nYour dictionary is with me.\nI need it for the English lesson.\n____________________\nThank you!\nCan", tur="not", boy=46), "Notun eksik yeri yalnız kâğıttadır.", "not")
on(4, "KG10", A="'On Tuesdays' doğrudur; gün adlarından önce 'on' gelir.", C="'My favourite lesson is' tekil özneyle doğru kurulmuştur.", D="'We play' doğrudur; We ile fiil yalın kalır.", sonuc="'The lesson' tekildir; II. cümle 'The lesson starts …' olmalıdır.")
on(5, "KG3", A="'Keep your desk clean' cümlesinin de kural olduğunu görmez.", B="Kardeşi anlatan cümleyi kural sanır, ilk kuralı atlar.", C="Futbolla ilgili kişisel bilgiyi afişin konusundan ayırmaz.", veri="I ve III öğrenciye ne yapacağını söyler. II, Ayşe'nin kardeşi hakkında bilgi verir.", sonuc="Afişte I. ve III. notlar kullanılabilir.")
on(6, "KG15", A="Ad satırına yazılacak bilgidir; o satır zaten doludur.", B="Kulüp gününü yazar; 'Day' satırında bu bilgi vardır.", C="Yaşı yazar; formda 'Age' satırının karşısındadır.", ilke="Formda her alana, başlığının istediği bilgi yazılır.", veri="Class = sınıf. Ali 'I'm in 5/C!' diyor.", sonuc="Class satırına 5/C yazılır.")
ye(8, "KG14", "yazma görevi kartı", "başka soruya (7) bağlı; 'favourite colour' ve 'stay at home' şıkları bariz yanlış",
  "Ms. Kaya gives the class this task card. Four students write two sentences.\n\n**Which text follows all the steps on the card?**",
  "We have Music on Mondays at noon. I like it because we sing songs.", [("We have Music on Mondays at noon. We sing songs with our teacher.", "Ders, gün ve saati yazar; neden sevdiğini söylemez."), ("We have Music on Mondays. I like it because we sing songs.", "Günü yazar ama ikinci adımdaki saati unutur."), ("It is on Mondays at noon. I like it because we sing songs.", "Dersin adını yazmaz; okuyan 'it' sözcüğünü anlayamaz.")],
  ("Yazma görevindeki her adım metinde aranır.", "Lesson: Music; day: Mondays; time: at noon; why: because we sing songs.", "Dört bilgiyi de veren metin görevi tamamlar."),
  lambda y: F.belge(y, "WRITING TASK", "1. Write the name of a lesson.\n2. Write its day and time.\n3. Write why you like it.", boy=50, renk="#6BAA5A"), "Görevin adımları yalnız karttadır.", "belge")
on(10, "KG4", A="'Hi Tom!' selamını e-postanın bir bölümü saymaz.", B="'What's your favourite lesson?' cümlesini gözden kaçırır.", D="'Because I love painting' sözünün neden bildirdiğini görmez.", sonuc="E-postada öğretmenin adı geçmez; öteki üç bölüm vardır.")
on(11, "KG14", A="Selam ve tanıtımı ayrıntı, beden dersini giriş sanır.", C="Duygu cümlesini ayrıntı, futbol bilgisini bitiş sayar.", D="'Hello! I'm Yusuf' cümlesini bitiş olarak düşünür.", sonuc="Part 1 giriş, Part 2 ayrıntılar, Part 3 duygu ve bitiştir.")
ye(12, "KG10", "öğretmeni anlatan paragraf", "aynı sınıf fotoğrafı (küre) üç birimde var; resimden doğru–yanlış",
  "Zeynep writes about her Art teacher. Her friend reads it and says, \"You write 'Ms. Aydın' three times. Write it once, in the first sentence!\" Zeynep changes the other two sentences.\n\n**Which sentences are correct?**",
  "Her lessons are great. We like her very much.", [("She lessons are great. We like her very much.", "'Lessons' sözcüğünden önce 'her' yerine 'she' kullanır."), ("Her lessons are great. We like she very much.", "'Like' fiilinden sonra 'her' yerine 'she' yazar."), ("His lessons are great. We like him very much.", "Ms. unvanının kadınlar için kullanıldığını gözden kaçırır.")],
  ("Ad yinelenmesin diye yerine zamir yazılır.", "Ms. Aydın's lessons → her lessons; like Ms. Aydın → like her.", "Doğru cümleler: Her lessons are great. We like her very much."),
  lambda y: F.belge(y, "MY ART TEACHER", "Ms. Aydın is our Art teacher.\nMs. Aydın's lessons are great.\nWe like Ms. Aydın very much.", boy=50, renk="#E08A3C"), "Değiştirilecek cümleler yalnız defterdedir.", "not")
on(13, "KG7", s=["Maths is the most popular lesson, and Science is the least popular.", "Science is the most popular lesson, and Music is the least popular.", "Science is the most popular lesson, and Maths is the least popular.", "Science is the most popular lesson, and Art is the least popular."],
  A="Matematik (7) ikinci sıradadır; en uzun sütunu en az sevilen sanır.", C="En uzun sütunu bulur; matematiği (7) en kısa sütun sanır.", D="En uzun sütunu bulur; müziği (2) görmeyip resmi (5) seçer.", sonuc="En çok fen (10), en az müzik (2) seviliyor.")
on(14, "KG15", B="İlk saatte yelkovanın 6'yı gösterdiğini görmez.", C="İkinci saatte yelkovan 12'dedir; tam saati buçuk okur.", D="'Start' ile 'finish' saatlerinin yerini değiştirir.", sonuc="Okul 8.30'da başlar, 3.00'te biter: half past eight – three o'clock.")
ye(15, "KG17", "metne başlık seçme", "kedi, kale, çatal resimleri bariz konu dışı",
  "Emre writes this text for the school magazine, but it has no title yet.\n<i>\"We hang our coats near the door. We put our books on the bookshelf. At the end of the day, we throw the rubbish in the bin.\"</i>\n\n**Which title is the best for Emre's text?**",
  "How We Tidy Our Classroom", [("How We Choose Our Books", "Yalnız kitaplık cümlesine bakar; seçmekten söz edilmiyor."), ("What We Wear at School", "'Coats' sözcüğüne takılır; metin giysileri anlatmaz."), ("When We Go Home", "'At the end of the day' sözünü metnin konusu sanır.")],
  ("Başlık, metindeki bütün cümleleri kapsamalıdır.", "Hang coats, put books on the bookshelf, throw rubbish in the bin: hepsi düzenleme işidir.", "Sınıfın nasıl toplandığını söyleyen başlık uygundur."))
ye(17, "KG15", "sorulu e-postaya yanıt yazma", "kaba cümle bariz yanlış; metin okumadan bulunuyor",
  "Defne reads Lucy's e-mail. She wants to answer all of Lucy's questions.\n\n**Which reply is the best?**",
  "School starts at 8.30. We have six lessons, and lunch is at noon.", [("School starts at 8.30. We have six lessons, and Art is great fun.", "Öğle yemeği sorusunu yanıtlamaz, yerine görüş yazar."), ("School finishes at 3.00. We have six lessons, and lunch is at noon.", "Lucy başlangıcı sorar; yanıt bitiş saatini verir."), ("School starts at 8.30. We have Maths first, and lunch is at noon.", "Ders sayısı yerine ilk dersin adını yazar.")],
  ("Yanıt yazarken e-postadaki her soru için bir bilgi verilir.", "What time … start? → 8.30; How many lessons? → six; When … lunch? → at noon.", "Üç soruyu da yanıtlayan seçenek en uygunudur."),
  lambda y: F.eposta(y, "Lucy", "Defne", "Your school", "Hi Defne!\nWhat time does your school start?\nHow many lessons do you have in a day?\nWhen do you have lunch?\nWrite soon!\nLucy", boy=44), "Lucy'nin soruları yalnız e-postadadır.", "e-posta")
on(19, "KG18", A="'PE in the garden' bilgisini görmez, ikinci cümleyi doğru sayar.", B="Notun altındaki 'Mr. Kaya' imzasını gözden kaçırır.", C="'Wear your sports shoes' cümlesini okumadan geçer.", sonuc="Ders sınıfta değil bahçededir; yalnız ikinci cümle yanlıştır.")
ye(20, "KG18", "kütüphane kapısına yazı", "'I'm drawing my cat' bariz konu dışı; hazırlık sorusu kurgusu tekrar",
  "Ms. Demir says, \"We need a sign for the library door. Start with a verb. Use only six words. Tell the students to be quiet.\" Four students write a sign.\n\nAli: <i>\"Read quietly in the library, please.\"</i>\nElif: <i>\"Read your books very quietly in our library.\"</i>\nCan: <i>\"You read quietly in the library.\"</i>\nDefne: <i>\"Put your books on the bookshelf.\"</i>\n\n**Whose sign follows all three rules?**",
  "Ali's sign", [("Elif's sign", "Fiille başlar ve sessizlik ister; sekiz sözcük olduğunu saymaz."), ("Can's sign", "Altı sözcüktür; fiille değil 'You' ile başladığını görmez."), ("Defne's sign", "Fiille başlar, altı sözcüktür; sessizlikten söz etmediğini kaçırır.")],
  ("Yazı, verilen üç ölçütün hepsine uymalıdır.", "Ali: Read (fiil) + altı sözcük + quietly (sessizce).", "Üç kurala da uyan yazı Ali'ninkidir."))
oy(1, "KG8", [(None, None, None, "="), (None, None, None, (1, "Kuralı yalnız sözcükle (\"no run\") anlatan cevap 1 puan alır.")),
  ("Write one thing you want to change in this classroom and give a reason.", "I want a big bookshelf because we love reading.", 3, (1, "Değişikliği yazıp nedenini belirtmeyen cevap 1 puan alır."))])
oy(2, "KG15", [(None, None, None, "="), (None, None, None, "="),
  ("The form has no line for the club day. Write one question to ask the club teacher about it.", "What day is the club? / When does the club meet?", 2, (1, "Konusu anlaşılan ama soru yapısı bozuk cevap (\"Club day?\") 1 puan alır."))])
oy(3, "KG7", [(None, None, None, "="), (None, None, None, "="),
  ("Explain why your friend needs one of these things.", "She needs paints because we have Art. / She needs a lab coat for the Science lesson.", 2, (1, "Eşyayı yazıp dersle ilişkisini kurmayan cevap 1 puan alır."))])
oy(4, "KG14", [(None, None, None, "="), (None, None, None, "=")])
oy(5, "KG10", [(None, None, None, "="), (None, None, None, (1, "Okulla ilgili ama dil hatası anlamı zorlaştıran cümle 1 puan alır.")),
  ("Kerem asks, \"Why do we write 'Tuesday' with a capital letter?\" Explain it to him.", "Because it is the name of a day. The names of days start with a capital letter.", 2, (1, "Yalnız \"It is a rule\" yazan, gün adı olduğunu söylemeyen cevap 1 puan alır."))])
