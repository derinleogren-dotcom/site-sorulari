# İngilizce 5 · 5_T2_Okuma
BIRIM = "5_T2_Okuma"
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
BT = [3, 4, 6, 8, 12, 14, 20]
on(1, "KG18", A="'Don't eat in class' kuralını izin gibi okur.", B="El kaldırma kuralını bulur, yemek yasağını gözden kaçırır.", D="'Raise your hand to speak' kuralını II. cümleyle eşleştiremez.", sonuc="El kaldırma ve temizlik kuralları panoda vardır; II ve III doğrudur.")
ye(2, "KG15", "kapıdaki notun türü", "ikonlu ders programı 3 ile aynı görsel; davetiye ve alışveriş listesi bariz ilgisiz",
  "Defne finds this paper on the floor of her classroom. There is no title on it.\n\n**What is this paper?**",
  "a homework note", [("a class timetable", "Gün adlarını görünce program sanır; dersler ve saatler sıralanmıyor."), ("a list of class rules", "Emir cümlelerini kural sanır; bunlar bir günün ödevleridir."), ("an exam paper", "'Page' ve 'questions' sözcüklerinden sınav olduğunu düşünür.")],
  ("Bir metnin türü, içindeki işe ve amaca bakılarak anlaşılır.", "Do questions, learn words, bring your notebook on Wednesday: evde yapılacak işler.", "Kâğıt bir ödev notudur."),
  lambda y: K8.sayfa(y, "", "For Wednesday:\nMaths: Do the questions on page 54.\nEnglish: Learn ten new words.\nBring your notebook!", tur="not", boy=48), "Metnin türü yalnız kâğıttaki cümlelerden anlaşılır.", "not")
on(5, "KG7", sil=[], A="Listede 'two pencils' vardır; ilk karttaki kalemi atlar.", B="'Eraser' sözcüğünün silgi olduğunu hatırlamaz.", C="Listede 'a ruler' yazar; cetvelin adını tanımaz.", sonuc="Hesap makinesi listede yoktur; listedeki sharpener ise resimlerde yoktur.")
on(7, "KG18", sil=[], A="'Four days a week' sözünü 'every day' ile aynı sayar.", C="İlk cümledeki 'I'm in 5/B' bilgisini gözden kaçırır.", D="Sevdiği dersi beden sanır; 'favourite' sözcüğü English içindir.", sonuc="Matematik çarşamba günü yoktur; yalnız ikinci cümle yanlıştır.")
ye(9, "KG8", "okul kütüphanesinde kitap seçme", "10 ile aynı sayılar ve aynı 'sevilen ders' konusu; tek bakışta bulunuyor",
  "There are four new books in the school library. Elif wants to read a short book about animals. She has only one week to read it.\n\n**Which book is the best for Elif?**",
  "Our Cat Pamuk", [("The Big Blue Whale", "Hayvanlarla ilgilidir ama 96 sayfadır; Elif kısa bir kitap istiyor."), ("A Day in Space", "En kısa kitaptır; konusu hayvan değil uzaydır."), ("The Football Team", "Sayfa sayısı azdır; konusu spordur, hayvan değildir.")],
  ("İki ölçüt birlikte aranır: konu animals, kitap kısa.", "Animals: Our Cat Pamuk 52, The Big Blue Whale 96. Kısa olan 52 sayfadır.", "Elif'e en uygun kitap Our Cat Pamuk'tur."),
  lambda y: F.tablo(y, "NEW BOOKS", ["Book", "Topic", "Pages"], [["Our Cat Pamuk", "animals", "52"], ["The Big Blue Whale", "animals", "96"], ["A Day in Space", "space", "50"], ["The Football Team", "sports", "58"]], boy=46, ilk_gen=420, renk="#4A7FC1"), "Kitapların konusu ve sayfa sayısı yalnız listededir.", "tablo")
on(10, "KG7", sil=[], A="6'nın 3'ün iki katı olduğunu görmez, Zeynep'i atlar.", B="Toplamı 20 sanır; 8 + 11 + 6 + 3 = 28 eder.", C="Ece'nin toplamını sınamaz, Zeynep'in doğru yorumunu da atlar.")
ye(11, "KG4", "okulun web sayfası", "aynı sınıf fotoğrafı (küre, bilgisayar, çanta) üç birimde var",
  "Emre's little sister asks about his school. Emre writes four sentences for her after he reads the school web page.\n(I) School starts at half past eight. (II) There are six lessons in a day. (III) Lunch is at noon. (IV) School finishes at half past three.\n\n**Which sentence does <u>NOT</u> match the web page?**",
  "IV", [("I", "Sayfada 8.30 yazar; 'half past eight' aynı saattir."), ("II", "Sayfadaki 'six lessons a day' bilgisini gözden kaçırır."), ("III", "'Noon' ile 12.00'nin aynı saat olduğunu bilmez.")],
  ("Yazıyla verilen saat, sayfadaki rakamla karşılaştırılır.", "8.30 = half past eight; 12.00 = noon; bitiş 3.00 = three o'clock.", "Okul 3.30'da değil 3.00'te biter; IV. cümle sayfayla uyuşmaz."),
  lambda y: F.belge(y, "OUR SCHOOL DAY", "Start: 8.30\nLessons: six lessons a day\nLunch: 12.00 – 1.00\nFinish: 3.00", boy=50, renk="#6BAA5A"), "Okul gününün saatleri yalnız sayfadadır.", "web sayfası", kok_tipi="olumsuz")
on(13, "KG18", A="11.00'in öğleden önce olduğunu düşünmez, III. cümleyi atlar.", B="'Don't bring your guitars' uyarısını 'bring' diye okur.", D="Oda ve saati doğrular, gitar uyarısındaki olumsuzluğu kaçırır.", sonuc="Ders 12 numaralı odada ve sabah saatindedir; gitar getirilmez: I ve III.")
ye(15, "KG14", "okul müzesi etiketi", "dört eşya kartı 5 ile aynı; yanıt 'numbers' ve 'lines' sözcükleriyle hemen bulunuyor",
  "There is a small school museum in Ali's town. He reads this card next to an old object.\n\n**What is the old object?**",
  "a school bell", [("a wall clock", "'Eight o'clock' sözünden saat olduğunu düşünür; saat elle çalınmaz."), ("a classroom board", "'Teacher' sözcüğüne takılır; tahta ses çıkarmaz."), ("a guitar", "Sesi olan bir eşya arar; gitar dersi başlatmaz.")],
  ("Adı verilmeyen eşya, ne işe yaradığını anlatan ipuçlarından çıkarılır.", "Loud sound, a teacher shakes it, students go to their classrooms → okul zili.", "Eski eşya bir okul zilidir."),
  lambda y: F.belge(y, "FROM AN OLD SCHOOL", "It is small, but its sound is very loud.\nAt eight o'clock, a teacher takes it\nand shakes it in the garden.\nThe students hear it and\ngo to their classrooms.", boy=46, renk="#8A5A35"), "Eşyayı anlatan ipuçları yalnız müze kartındadır.", "belge")
on(16, "KG4", A="Notta 'I love the microscope!' yazar; fen dersinde kullandığını anlatır.", B="Notta 'we read stories' cümlesi Türkçe dersi için geçer.", C="Science, Turkish ve Maths'i saymaz; notta üç ders vardır.", sonuc="Ali matematiği sevmez, sorular da zordur; ifade nota uymaz.")
on(17, "KG14", A="Laboratuvarı gitarla, festivali mikroskopla eşler; mekânları karıştırır.", C="Kalem kutusuna mikroskobu, laboratuvara kalemleri verir.", D="Kalem kutusunu topla, futbolu kalemlerle eşler.", sonuc="Her başlık kendi konusundaki resimle eşleşir: 1–d, 2–c, 3–a, 4–b.")
ye(18, "KG17", "çöp kutusu sorunu mektubu", "boş sınıf sahnesi; 'kitchen, bed' şıkları bariz ilgisiz",
  "The students of 5/A write a letter to the headteacher.\n\n**What do the students want?**",
  "a new rubbish bin for the garden", [("a new bookshelf for the classroom", "Mektupta kitaplık geçmez; 'new' sözcüğünden tahmin yürütür."), ("a longer break in the garden", "'At the break' sözünü istek sanır; teneffüs yalnız zamandır."), ("a clean desk for every student", "Temizlik konusunu bulur, sorunun bahçede olduğunu kaçırır.")],
  ("Mektubun isteği, anlatılan sorundan ve 'Can we have …?' sorusundan bulunur.", "There is rubbish on the grass; there is only one small bin; 'Can we have one more?'", "Öğrenciler bahçeye yeni bir çöp kutusu istiyor."),
  lambda y: K8.sayfa(y, "", "Dear Mr. Kaya,\nAt the break, we eat our fruit in the garden.\nThen there is rubbish on the grass.\nThere is only one small bin near the gate.\nCan we have one more, please?\nClass 5/A", tur="mektup", boy=46), "Sorun ve istek yalnız mektuptadır.", "mektup")
ye(19, "KG15", "haftalık planı metinle karşılaştırma", "ikonlu haftalık tablo 2 ve 3 ile aynı; yalnız resim adı soruluyor",
  "Yusuf reads his cousin Mert's message about his week. Yusuf is free every day after school.\n\n**On which days can the two cousins play together after school?**",
  "on Wednesday and on Friday", [("on Monday and on Wednesday", "Pazartesi günkü gitar dersini gözden kaçırır."), ("on Tuesday and on Friday", "Salı günü Mert'in kütüphanede çalıştığını atlar."), ("on Thursday and on Friday", "Perşembe için yazan 'I tidy my room' cümlesini atlar.")],
  ("Mert'in işi olan günler elenir, boş kalan günler bulunur.", "Monday guitar, Tuesday library, Thursday tidy my room. Boş: Wednesday, Friday.", "Kuzenler çarşamba ve cuma günü oynayabilir."),
  lambda y: K8.telefon(y, "Mert", [("sag", "Can we play after school this week?", "18:05"), ("sol", "On Monday I have my guitar lesson. On Tuesday I study in the library, and on Thursday I tidy my room.", "18:07"), ("sol", "I'm free on the other two days!", "18:08")]), "Mert'in dolu günleri yalnız mesajdadır.", "sohbet ekranı")
oy(1, "KG8", [(None, None, None, (1, "Kuralı yalnız sözcükle (\"hand\", \"clean\") anlatan cevap 1 puan alır.")), (None, None, None, (1, "Yalnız \"eat\" yazıp yasağı belirtmeyen cevap 1 puan alır.")), (None, None, None, "="),
  ("Choose one rule on the poster and explain why it is important.", "Keep the classroom clean. We study here every day, and we don't want rubbish.", 3, (1, "Kuralı yazıp nedenini açıklamayan cevap 1 puan alır."))])
oy(2, "KG15", [(None, None, None, None), (None, None, None, "="), ("Explain why Lucy likes Art. Write one sentence.", None, None, (1, "Yalnız \"painting\" yazan, cümle kurmayan cevap 1 puan alır.")),
  ("Write one sentence to answer Lucy's e-mail. Compare your favourite lesson with Lucy's favourite lesson.", "My favourite lesson is Science, but your favourite lesson is Art. / I love Art, too!", 3, (1, "Yalnız kendi sevdiği dersi yazıp Lucy'ninkiyle karşılaştırmayan cevap 1 puan alır."))])
oy(3, "KG7", g=lambda y: F.tablo(y, "CLASS 5/A · TIMETABLE", ["Day", "9.00", "10.00"], [["Monday", "Maths", "Art"], ["Tuesday", "Turkish", "Maths"], ["Wednesday", "Science", "Social Studies"], ["Thursday", "Music", "IT"], ["Friday", "PE", "Turkish"]], boy=44, ilk_gen=280, renk="#E08A3C"), parts=[(None, None, None, None), (None, None, None, "="), (None, None, None, (1, "\"Ten o'clock\" yazan, ikinci dersin saatini okuyan cevap 1 puan alır.")),
  ("Mia says, \"I need my sports shoes on Thursday.\" Explain her mistake. Use the timetable.", "PE is on Friday. On Thursday we have Music and IT.", 3, (1, "Yanlış olduğunu söyleyip beden dersinin gününü yazmayan cevap 1 puan alır."))])
oy(4, "KG18", [(None, None, None, "="), ("Explain why the students don't bring their guitars. Write one sentence.", None, None, "="), (None, None, None, "=")])
oy(5, "KG4", [(None, None, None, (1, "Yalnız bir dersi doğru yazan cevap 1 puan alır.")), ("Write the lesson Elif doesn't like today and explain why.", None, None, "="), (None, None, None, "=")])
