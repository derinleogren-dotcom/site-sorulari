# İngilizce 5 · 5_T2_Sozcuk
BIRIM = "5_T2_Sozcuk"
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
BT = [2, 8, 10]
ye(1, "KG15", "sınıf dolabının rafları", "2, 9 ve 12 ile aynı dört eşya kartı",
  "Mia is reading a story in the English lesson. She doesn't know the meaning of the word \"noon\". Ms. Kaya says, \"You can find help in our classroom cupboard.\"\n\n**Which shelf should Mia look at?**",
  "Shelf III", [("Shelf I", "Tahta kalemiyle yazılır; bir sözcüğün anlamı orada bulunmaz."), ("Shelf II", "Boş kâğıtları (sheets) kitap sayfası sanır; üzerinde yazı yoktur."), ("Shelf IV", "Kalem kutularını seçer; bunlar anlam öğrenmeye yaramaz.")],
  ("Bilinmeyen sözcüğün anlamına sözlükten (dictionary) bakılır.", "I board markers, II empty sheets, III dictionaries, IV pencil cases.", "Mia üçüncü rafa bakmalıdır."),
  lambda y: F.tablo(y, "CLASSROOM CUPBOARD", ["Shelf", "What is there?"], [["I", "board markers"], ["II", "empty sheets"], ["III", "dictionaries"], ["IV", "pencil cases"]], boy=46, ilk_gen=300, renk="#4A7FC1"), "Raflardaki eşyalar yalnız listededir.", "tablo")
ye(3, "KG2", "silgi ödünç alma", "küreyi tek bakışta bulma işi; 6 ile aynı masa fotoğrafı",
  "Emre and Selin are texting on Sunday evening. The next day, everything happens just like in their messages.\n\n**Which sentence is correct for Monday?**",
  "Selin lends a rubber to Emre.", [("Emre lends a rubber to Selin.", "'Lend' (ödünç vermek) sözcüğünü 'borrow' (ödünç almak) ile karıştırır."), ("Selin borrows a rubber from Emre.", "Silgiyi alan kişinin Selin olduğunu sanır; Selin'in iki silgisi var."), ("Emre forgets his rubber at home.", "Emre'nin silgisi evde değildir; mesajda silgisi olmadığını yazıyor.")],
  ("Borrow = ödünç almak, lend = ödünç vermek. Aynı olay iki kişi açısından anlatılır.", "Emre 'Can I borrow …?' diye sorar; Selin 'Sure! I've got two' der.", "Silgiyi veren Selin'dir: Selin lends a rubber to Emre."),
  lambda y: K8.telefon(y, "Selin", [("sag", "Hi, Selin! I haven't got a rubber. Can I borrow one for the Art lesson tomorrow?", "19:10"), ("sol", "Sure! I've got two. One of them is for you.", "19:12")]), "Kimin silgi istediği yalnız mesajlardadır.", "sohbet ekranı")
ye(4, "KG7", "kitaplıkta numara bulma", "gün adını ders adlarından ayırma; ezber",
  "The books in the classroom have numbers. Defne wants to read \"The Little Star\". Her teacher says, \"It is number sixty-seven.\" Defne goes to the bookshelves.\n\n**Which bookshelf is the book on?**",
  "Bookshelf 2", [("Bookshelf 1", "'Sixty' sözcüğünü duyup 60'ta biten rafı seçer; 67, 60'tan büyüktür."), ("Bookshelf 3", "Basamakları ters çevirir, sixty-seven yerine 76 diye okur."), ("Bookshelf 4", "Sayının son rakamını (7) on ile karıştırır, 87'yi arar.")],
  ("Sayı önce rakamla yazılır, sonra hangi aralıkta olduğuna bakılır.", "Sixty-seven = 67; 61–70 aralığı ikinci raftadır.", "Kitap Bookshelf 2'dedir."),
  lambda y: F.tablo(y, "CLASS LIBRARY", ["Bookshelf", "Book numbers"], [["1", "51 – 60"], ["2", "61 – 70"], ["3", "71 – 80"], ["4", "81 – 90"]], boy=48, ilk_gen=420, renk="#6BAA5A"), "Rafların numara aralıkları yalnız görseldedir.", "tablo")
on(5, "KG7", B="I. saatte yelkovanın 6'yı gösterdiğini görmez, buçuğu atlar.", C="II. saatte yelkovan 12'dedir; tam saati buçuk okur.", D="Akrep 7 ile 8 arasındadır; bir önceki saati (6) okur.")
on(6, "KG18", A="Masanın üstündeki kırmızı kalemliği görmez, II. cümleyi atlar.", C="Masada bilgisayar olduğunu sanır, tahtayı da gözden kaçırır.", D="III. cümledeki bilgisayarı resimde aramadan doğru kabul eder.")
on(7, "KG8", A="Harf harf söylemeyi ister; Zeynep sözcüğü duymadı, yeniden duymalı.", C="Kitap ya da kapı açma eylemidir; duyma sorununu çözmez.", D="Eşya ödünç alma eylemidir; sözcüğü duymaya yardım etmez.", veri="Zeynep: 'Sorry, I can't hear you. Can you ______, please?' Söyleneni bir daha duymak ister.")
ye(9, "KG4", "günlük sınıf görevlisi", "1, 2 ve 12 ile aynı dört eşya kartı",
  "Defne is the class helper today. After school, she writes a note to her teacher about her four jobs.\n<i>\"The board is clean now. All the books are on the bookshelf again. The coats are still on the chairs. There is no rubbish in the bin.\"</i>\n\n**Which job isn't finished yet?**",
  "Job 3", [("Job 1", "'The board is clean' cümlesi bu işin bittiğini söyler."), ("Job 2", "Kitapların rafa dönmesinin 'tidy up' işi olduğunu görmez."), ("Job 4", "'No rubbish' sözünü olumsuz sanır; çöp kutusu boşaltılmıştır.")],
  ("Nottaki her cümle listedeki bir işle eşlenir; 'still' işin sürdüğünü gösterir.", "Coats are still on the chairs → 'Hang the coats' yapılmamış.", "Bitmeyen iş üçüncü iştir."),
  lambda y: F.belge(y, "JOBS FOR THE CLASS HELPER", "1. Clean the board.\n2. Tidy up the bookshelf.\n3. Hang the coats.\n4. Empty the rubbish bin.", boy=48, renk="#E08A3C"), "Görevlerin numarası ve adı yalnız listededir.", "kontrol listesi")
on(11, "KG7", kok="The school counts the objects in the lost-property box and shows the numbers in a chart. Ms. Aydın says, \"There are more ______ than rulers in the box.\"\n\n**Which word completes Ms. Aydın's sentence?**", s=["erasers", "books", "bags", "pencils"],
  A="Silgi sütunu 3, cetvel 5'tir; 'more' yerine 'fewer' gerekirdi.", B="Kitap sütunu 2'dir ve en kısa sütundur; cetvelden azdır.", C="Çantayı kutuda sanır; grafikte çanta sütunu bulunmaz.", veri="Pencils 9, rulers 5, erasers 3, books 2.", sonuc="Cetvelden (5) çok olan tek eşya kalemdir (9).")
ye(12, "KG8", "çalışma odasının saatleri", "1, 2 ve 9 ile aynı dört eşya kartı",
  "There is a new study room at school. Kerem reads the sign on its door and wants to choose a time for his Maths homework.\n\n**When can Kerem use the study room?**",
  "on Thursday at one o'clock", [("on Saturday at three o'clock", "Cumartesi hafta sonudur; o gün oda öğlen kapanır."), ("on Monday at ten o'clock", "Hafta içi odanın öğlen açıldığını (from noon) kaçırır."), ("on Sunday at half past twelve", "'Noon' saat 12'dir; 12.30'da oda kapanmıştır.")],
  ("Weekday hafta içi, weekend hafta sonu, noon öğle saati 12 demektir.", "Hafta içi 12.00–16.00, hafta sonu 9.00–12.00. Perşembe hafta içidir, saat 1 aralıktadır.", "Kerem perşembe saat birde çalışabilir."),
  lambda y: F.tablo(y, "STUDY ROOM", ["Days", "Open"], [["weekdays", "from noon to 4 p.m."], ["weekend", "from 9 a.m. to noon"]], boy=50, ilk_gen=480, renk="#D9574F"), "Odanın açık olduğu saatler yalnız tabeladadır.", "belge")
on(13, "KG18", B="Mikroskop fen dersinde kullanılır; Can'ın yorumunu doğru sanır.", C="Can'ın yanlışını görmez, Ali'nin doğru yorumunu da atlar.", D="Resim dersinde boya kullanıldığını bilmez, Defne'yi atlar.", veri="Dördü de ders adıdır. Art → paints, Maths → numbers; microscope → Science, PE değil.")
on(14, "KG14", A="Tahtayı çantanın içine, sıraları duvara koyar; yer sözcükleri karışmıştır.", B="Küreyi yazı aracı, silgiyi harita sanır; işlevler karışmıştır.", D="Kalem kutusunu cetvel, hesap makinesini resim aracı sanır.", veri="Board duvarda, books çantada, schoolbags sıranın altında olur.", sonuc="Eşyaları doğru yer ve işleviyle anlatan cümle seçilir.")
on(15, "KG7", A="'Come in' ile 'go out' kalıplarının yönünü karıştırır.", B="Harf harf söyletme (spell) ile tekrar istemeyi (repeat) karıştırır.", C="Dışarı çıkma izni ile sözcüğü harfletme kalıbını karıştırır.")
ye(16, "KG7", "ödev defteri", "mikroskoplu sahnede gitarı elemek için ders bilgisi gerekmiyor",
  "Can writes his homework in his notebook, but he doesn't write the names of the lessons.\n\n**Which lesson has <u>NO</u> homework in Can's notebook?**",
  "Drama", [("Music", "'Learn the new song' ödevinin müzik dersine ait olduğunu görmez."), ("IT", "Bilgisayarda afiş yapma işini bilişim dersiyle eşleştiremez."), ("Maths", "'Solve ten problems' ödevini matematik dersine bağlayamaz.")],
  ("Ödevdeki eylem ve nesne dersin adını verir.", "song → Music; problems → Maths; poster on the computer → IT. Oyunla ilgili ödev yok.", "Ödevi olmayan ders Drama'dır."),
  lambda y: F.belge(y, "MY HOMEWORK", "Monday: Solve ten problems on page 58.\nTuesday: Learn the new song.\nThursday: Make a poster on the computer.", boy=48, renk="#8A6BB8"), "Ödevler yalnız Can'ın defterindedir.", "not", kok_tipi="olumsuz")
on(17, "KG8", A="Küre ülkeleri gösterir; ödevdeki yanlışı silmeye yaramaz.", B="Hesap makinesi işlem yapar; yazılan yanlışı silmez.", D="Tahta sınıftadır ve ödünç verilmez; Yusuf evde ödev yapıyor.", veri="Yusuf: 'Can I borrow your ______? I made a mistake.' Yanlışı silmek için silgi gerekir.")
on(18, "KG7", B="9.00 ile 8.30'u karıştırır; III. saat daha erkendir.", C="9.00'dan önce 10.30'u yazar; IV. saati yanlış okur.", D="12.30'u 10.30'dan önceye koyar; II. saat en geç olandır.")
on(19, "KG14", A="İkinci cümleyi doğru sayar; hikâye cetvelde değil kitapta okunur.", B="Hesap makinesinin sayılarla ilgili olduğunu bilmez, 1'i yanlış sayar.", C="Kürenin ülkeleri gösterdiğini bilmez, 3'ü yanlış sayar.")
on(20, "KG14", A="Cetvel, silgi ve kalemin üçünün de okul eşyası olduğunu görmez.", B="'Globe' sözcüğünü ders adı sanır, günler grubunu da atlar.", C="Üçüncü gruptaki 'globe' sözcüğünün ders olmadığını kaçırır.")
oy(1, "KG14", [(None, None, None, "="), (None, None, None, "="),
  ("Your cousin asks, \"Which one do I need to draw a straight line?\" Write the object and explain what we do with object III.", "You need the ruler. We do Maths / work with numbers with a calculator.", 4, (2, "Yalnız cetveli bulan ya da yalnız hesap makinesinin işini yazan cevap 2 puan alır."))])
oy(2, "KG7", [(None, None, None, (1, "Yalnız \"eight\" yazıp \"o'clock\" eklemeyen cevap 1 puan alır.")), (None, None, None, (1, "\"One o'clock\" ya da \"half past two\" yazan cevap 1 puan alır.")), (None, None, None, (1, "\"Ten o'clock\" ya da \"half past eleven\" yazan cevap 1 puan alır.")),
  ("Mia's English lesson starts at half past ten. It is the time on clock I now. Write how many minutes or hours she has got and explain how you found it.", "Two and a half hours. From 8.00 to 10.30.", 3, (1, "İki saati de doğru okuyup aradaki süreyi yanlış bulan cevap 1 puan alır."))])
oy(3, "KG15", [("Write the lessons on Tuesday.", None, None, "="), ("Write the day with PE.", None, None, None), ("Write the day with two Maths lessons.", None, None, None),
  ("On Tuesday morning, Can's friend says, \"Don't forget your paints!\" Explain if this is right or wrong. Use the timetable.", "It is wrong. There is no Art lesson on Tuesday. Art is on Wednesday.", 3, (1, "\"Wrong\" yazıp resim dersinin gününü belirtmeyen cevap 1 puan alır."))])
oy(4, "KG6", [("Write the missing word in phrase 1: Can I ______ in?", None, None, None), ("Write the missing word in phrase 2: How do you ______ it?", None, None, None), ("Write the missing word in phrase 3: Can you ______, please?", None, None, (1, "Anlamı yakın ama kalıba uymayan \"again\" sözcüğünü yazan cevap 1 puan alır.")),
  ("Write a new phrase for the poster. The situation is: You haven't got a pencil.", "Can I borrow your pencil, please?", 3, (1, "\"Pencil please\" gibi isteği anlaşılan, soru yapısı kurulmamış cevap 1 puan alır."))])
oy(5, "KG7", [(None, None, None, "="), (None, None, None, (2, "\"There is\" ya da \"There are\" ile tek doğru cümle yazan cevap 2 puan; iki cümlede de is/are uyumu yanlışsa 1 puan alır."))])
