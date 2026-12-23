# İngilizce 5 · 5_T1_DilBilgisi_Sesletim
BIRIM = "5_T1_DilBilgisi_Sesletim"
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
BT = [1, 2, 5, 12, 14, 15, 16, 17]
on(3, "KG17", A="Oturmadan önce kitabı açar; I. resimde öğrenci yalnız oturuyor.", B="Kitap açma ile yazmayı yer değiştirir; II. resimde kitap açıktır.", C="Sırayı yazmayla başlatır; yazma III. resimdedir.")
on(4, "KG14")
ye(6, "KG2", "yıldızlı 'the' kullanımı", "9 ve 7 ile aynı ders sevme / düşünce balonu işi",
  "Ms. Demir puts this card on the board. After reading it, Emre writes this under his aunt's photo:\n<i>\"This is ______ old tower in Paris. It is ______ Eiffel Tower.\"</i>\n\n**Which words complete Emre's sentences?**",
  "an – the", [("a – the", "'Old' sesli harfle başlar; öncesinde 'a' değil 'an' gelir."), ("the – an", "İki sözcüğün yerini değiştirir; tek ve bilinen kuleye 'the' gerekir."), ("a – an", "Eyfel Kulesi'nin dünyada tek olduğunu, 'the' aldığını kaçırır.")],
  ("Ses kuralı (a/an) ile bilinen tek yer kuralı (the) birlikte uygulanır.", "old → sesli harf → an old tower. Eiffel Tower → tek ve bilinen yer → the.", "Boşluklara sırayla 'an' ve 'the' gelir."),
  lambda y: F.belge(y, "A · AN · THE", "a boy, a gate, a big school\nan apple, an e-mail, an easy question\nthe Bosphorus, the Black Sea (There is only one!)", boy=46, renk="#8A6BB8"), "Üç kuralın örnekleri yalnız karttadır.", "belge")
ye(7, "KG6", "turnuvada kayıt masası", "Konuşma ve Dinleme birimlerindeki 'Where are you from?' balonu",
  "There is a chess tournament at the school. A teacher at the desk asks each player some questions and writes the answers. This is his form for one player.\n\n**Which question gives him the answer on line 3?**",
  "Who is your coach?", [("What is your club?", "Kulüp bilgisi ikinci satırdadır; üçüncü satırda bir kişi vardır."), ("Where is your coach?", "Coach sözcüğünü görür ama 'where' yer sorar, kişi sormaz."), ("What is your name?", "Bir kişi adı arar; oyuncunun adı birinci satırdadır.")],
  ("Soru sözcüğü yanıtın türüne göre seçilir: kişi → who, bilgi → what.", "3. satır: Mr. Tan, his coach. Bir kişiyi sorar.", "Uygun soru 'Who is your coach?' olur."),
  lambda y: F.belge(y, "CHESS TOURNAMENT · PLAYER FORM", "1. Deniz Aydın\n2. the chess club\n3. Mr. Tan (coach)\n4. ten years old", boy=48, renk="#4A7FC1"), "Oyuncunun yanıtları yalnız formdadır.", "form")
on(8, "KG1", kok="Can and Ece play 'Find the differences' with two photos of their classroom (left and right). Can says a sentence about each thing in the right photo.\n\n**Which sentence about the RIGHT photo is <u>NOT</u> correct?**")
ye(9, "KG15", "gezi grubu kurma", "1 ile aynı 'Do you like …ing?' ikon işi; kökte cinsiyet ipucu yetiyor",
  "Ayşe wants to find a partner for the free time on the school trip. She says, \"I like taking photos, but I don't like shopping.\" She asks four friends the same two questions.\n\n**Who is the best partner for Ayşe?**",
  "Selin", [("Mert", "İlk soruya 'Yes, I do' der ama alışverişi de sever; ikinci yanıtı okumaz."), ("Deniz", "Alışverişi sevmez ama fotoğraf çekmeyi de sevmez."), ("Kaan", "Yanıtları Ayşe'nin söylediklerinin tam tersidir; satırı ters okur.")],
  ("Kısa yanıtlar tercihi bildirir: Yes, I do = sever; No, I don't = sevmez.", "Ayşe: photos evet, shopping hayır. Aynı yanıtlar yalnız Selin'in satırındadır.", "Ayşe'ye en uygun eş Selin'dir."),
  lambda y: F.tablo(y, "Ayşe's questions", ["", "Do you like taking photos?", "Do you like shopping?"], [["Mert", "Yes, I do.", "Yes, I do."], ["Deniz", "No, I don't.", "No, I don't."], ["Selin", "Yes, I do.", "No, I don't."], ["Kaan", "No, I don't.", "Yes, I do."]], boy=42, ilk_gen=260, renk="#6BAA5A"), "Arkadaşların yanıtları yalnız tablodadır.", "tablo")
on(10, "KG7", kok="Ms. Aydın puts four pictures on the board. The names of the two pictures in each row sound similar.\nI. top left  II. top right  III. bottom left  IV. bottom right\n\n**Which option matches the words with Ms. Aydın's pictures?**",
  A="Koyun (sheep) ile geminin (ship) adlarını karıştırır; ilkinde ses uzundur.", B="Ağaç (tree) ile üç (three) sözcüklerinin ilk seslerini karıştırır.", D="Hem sheep–ship hem tree–three çiftinde adları ters yazar.", ilke="Sheep uzun, ship kısa sesle; tree 't', three 'th' sesiyle söylenir.", veri="I koyun, II gemi, III ağaç, IV üç elma.", sonuc="Sırayla sheep, ship, tree, three yazılır.")
ye(11, "KG14", "okul radyosunda haber okuma", "oklar soruyu çözüyor; program bu temada düz cümle tonlaması istiyor",
  "Elif reads the school news on the radio. Her teacher says, \"In a positive statement, your voice goes down at the end.\" Then Elif practises three sentences.\n\nI. The chess club is in Room 12.\nII. Our coach is from Kazakhstan.\nIII. Are you in the drama club?\n\n**In which sentences does Elif's voice go down at the end?**",
  "I and II", [("I only", "II. cümlenin de bilgi veren düz bir cümle olduğunu görmez."), ("II and III", "'Are you …?' sorusunu düz cümle sanır, I. cümleyi de atlar."), ("I, II and III", "Evet/hayır sorusunda sesin yükseldiğini hesaba katmaz.")],
  ("Düz (olumlu) cümlede ses sonda düşer; evet/hayır sorusunda yükselir.", "I ve II bilgi verir, noktayla biter. III 'Are you …?' ile başlayan sorudur.", "Ses I ve II. cümlelerin sonunda düşer."))
ye(13, "KG8", "okul servisi sırası", "tahtayı gösteren öğretmen sahnesi; üç şık bariz ilgisiz",
  "The students are waiting for the school bus. They are pushing one another at the door of the bus. Their teacher wants them to make a line.\n\n**Which instruction should the teacher give?**",
  "Line up, please!", [("Sit down, please!", "Oturma yönergesidir; öğrenciler henüz otobüse binmedi."), ("Don't line up, please!", "'Don't' cümleyi olumsuz yapar; istenenin tersini söyler."), ("Lining up, please!", "Fiile -ing ekler; emir cümlesi yalın fiille başlar.")],
  ("Emir cümlesi yalın fiille başlar; olumsuzu 'Don't' ile kurulur.", "İstenen: make a line = line up. Olumlu bir istek.", "Öğretmen 'Line up, please!' demelidir."))
on(18, "KG8", A="Kütüphane satırında sandviç ve top işaretleri kırmızıdır; ikisi de yasaktır.", C="Laboratuvar satırında yiyecek de top da yasaktır; işareti ters okur.", D="Sınıf tabloda yoktur; tabloda bulunmayan yere izin verildiğini varsayar.", ilke="'Can' izin verilen, 'can't' yasak olan işi bildirir; iki sütun birlikte okunur.", veri="School garden: sandviç yeşil, top yeşil. Library ve lab: ikisi de kırmızı.", sonuc="İki işin de serbest olduğu yer okul bahçesidir.")
on(19, "KG17", A="'Your' sözcüğünü 'is' sözcüğünden önceye koyar; soruda 'is' öne gelir.", B="Soru sözcüğü 'What' yerine 'is' ile başlar.", D="'Your' sözcüğünü sıfatın (favourite) arkasına koyar.")
ye(20, "KG10", "sessiz okuma yarışması", "'th' sesi 5. OYSS'de ve T2 biriminde de aynı biçimde soruluyor", 
  "Yusuf writes a rule in his notebook: \"We always use <b>an</b> before the letter U.\" His teacher says, \"Listen to the first sound, not the letter!\" and shows him an example.\n\n**Which example shows that Yusuf's rule is wrong?**",
  "a uniform", [("an umbrella", "Bu örnek Yusuf'un kuralına uyar; kuralı çürütmez."), ("a ruler", "Sözcük R ile başlar; U harfiyle ilgili kuralı sınamaz."), ("an orange", "Sözcük O ile başlar; U harfiyle ilgili bir örnek değildir.")],
  ("Kuralı çürüten örnek U ile başlamalı ama 'a' almalıdır; a/an seçimini harf değil ilk ses belirler.", "'Uniform' sözcüğü 'yu' sesiyle başlar: a uniform. 'Umbrella' ise kurala uyar.", "Kuralın yanlış olduğunu 'a uniform' gösterir."))
oy(1, "KG15", [("Write the short answer: Does Defne like playing chess?", None, None, (1, "\"Yes\" yazıp \"she does\" eklemeyen cevap 1 puan alır.")), ("Write the short answer: Does Kerem like riding a bike?", None, None, (1, "\"No\" yazıp \"he doesn't\" eklemeyen cevap 1 puan alır.")),
  ("Can and Defne want to do an activity together. Write the activity and explain your choice.", "Painting. They both like painting.", 3, (1, "Yalnız \"painting\" yazan, nedenini açıklamayan cevap 1 puan alır.")), (None, None, None, "=", 2)])
oy(2, "KG7", [(None, None, None, (2, "Kütüphane ya da kantin kuralından yalnız birini doğru yazan cevap 2 puan alır.")), (None, None, None, (1, "\"Play guitar\" gibi işi doğru, \"You can\" yapısı eksik cevap 1 puan alır.")),
  ("A student wants to eat, play ball and use a phone. Write the best place and explain why.", "The garden, because you can do all three things there.", 3, (1, "Yalnız \"garden\" yazan, nedenini açıklamayan cevap 1 puan alır."))])
oy(3, "KG14", [("Write the top row with \"a\" or \"an\": apple, plane, book.", None, None, "="), ("Write the bottom row with \"a\" or \"an\": clock, globe, ice cream.", None, None, "="),
  ("Explain why we say \"an apple\" but \"a book\". You can write in Turkish.", "Apple sesli harfle (a) başlar; book sessiz harfle (b) başlar.", 2, (1, "Yalnız bir sözcüğü açıklayan cevap 1 puan alır."))])
oy(4, "KG6", [("Write Question 1. The answer is \"I'm from Türkiye.\"", None, None, (1, "\"Where\" sözcüğünü bulup cümleyi eksik kuran cevap 1 puan alır.")), ("Write Question 2. The answer is \"My favourite lesson is Music.\"", None, None, (1, "\"What\" sözcüğünü bulup cümleyi eksik kuran cevap 1 puan alır.")), ("Write Question 3. The answer is \"Yes, I do. I love chess.\"", None, None, "=")])
oy(5, "KG7", [("Write the names of cards 1 and 2. One word has a long sound, and the other has a short sound.", None, None, (1, "\"Sheep\" ya da \"ship\" sözcüklerinden yalnız birini doğru yazan cevap 1 puan alır.")),
  ("Write the names of cards 3 and 4. The first letters are \"t\" and \"th\".", None, None, (1, "\"Tree\" ya da \"three\" sözcüklerinden yalnız birini doğru yazan cevap 1 puan alır.")),
  ("Write one more word with the \"th\" sound in \"three\".", None, None, None),
  ("A student says, \"I can see a big sheep on the sea.\" The student wants to say the name of card 2. Write the sentence correctly and explain the mistake.", "I can see a big ship on the sea. \"Ship\" has a short sound. / A sheep is an animal.", 3, (1, "Yalnız \"ship\" sözcüğünü yazıp yanlışı açıklamayan cevap 1 puan alır."))])
