# İngilizce 5 · 5_T2_Dinleme
BIRIM = "5_T2_Dinleme"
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
BT = [1, 2, 3, 7, 9, 11, 13, 15]
ye(4, "KG3", "kayıp eşya anonsu", "tek sözcük–tek resim eşleme; Sözcük biriminde dört kez var",
  "At break time, the students hear an announcement.\n<i>Announcer:</i> \"Attention, please! There is something in the office. It is small and green. There are two pencils, a rubber and a ruler in it. Its owner is probably in 5/B, because '5/B' is on it.\"\n\n**What is in the office?**",
  "a pencil case", [("a green pencil", "Kalemler eşyanın içindedir; içindekini eşyanın kendisi sanır."), ("a class notebook", "'5/B' yazısını defter etiketi sanır; deftere cetvel ve silgi konmaz."), ("a green ruler", "Rengi ve cetvel sözcüğünü birleştirir; cetvel içindeki eşyalardan biridir.")],
  ("Eşyanın adı söylenmez; içine konanlardan çıkarılır.", "Small, green, 'two pencils, a rubber and a ruler in it' → kalem kutusu.", "Ofisteki eşya bir kalem kutusudur."))
on(5, "KG18", B="'Today is Wednesday' cümlesini duymaz, gün bilgisini atlar.", C="'Don't use your calculators' uyarısını izin sanır, I'i de atlar.", D="Cetvel ve gün bilgisini doğrular ama hesap makinesi yasağını kaçırır.", veri="Wednesday; 'take out your rulers'; 'Don't use your calculators'.")
on(6, "KG15", A="I. saat 7.00'dir; Elif 'I get up at seven o'clock' diyor.", B="II. saat 8.30'dur; 'half past eight' ile aynı zamandır.", C="III. saat 12.00'dir; öğle yemeği saatidir.")
on(8, "KG17", A="Saatlere bakmadan cümleleri verildiği sırayla okur.", C="Öğle yemeğini (12.00) saat 10.00'daki beden dersinden önceye koyar.", D="Günü öğle yemeğiyle başlatır; ilk saat 8.30'dur.")
ye(10, "KG14", "sözcük oyununda harfleme", "8. ve 13. soruyla aynı 'tekrar eder misin?' kalıbı",
  "The students play a spelling game. The teacher says the letters of a word, but one letter is missing. The students find the word and its meaning.\n<i>Teacher:</i> \"S – E – (beep) – T. You sit on it in the classroom.\"\n\n**Which letter do the students say?**",
  "A", [("L", "'Self' ya da 'selt' gibi bir sözcük kurar; anlam ipucunu kullanmaz."), ("N", "'Sent' sözcüğünü bulur; bu, üstüne oturulan bir şey değildir."), ("C", "'Sect' diye bir sözcük kurar; sınıf eşyası bildirmez.")],
  ("Eksik harf, anlam ipucuna uyan sözcüğü tamamlamalıdır.", "You sit on it → seat: S-E-A-T.", "Eksik harf A'dır."))
on(12, "KG18", B="'Don't eat in the classroom' uyarısını izin sanır, Can'ı atlar.", C="Resimdeki tahta ve sıraları görmez, öğretmeni dışarıda sanır.", D="Ali ve Can'ı doğrular, Elif'in yemekle ilgili yorumunu sınamaz.")
ye(14, "KG15", "öğretmenin değişiklik duyurusu", "3, 9 ve 11 ile aynı ders programı okuma",
  "The teacher writes tomorrow's lessons on the smartboard. Then she speaks to the class.\n<i>Teacher:</i> \"Listen carefully, please. There are two changes tomorrow. Mr. Tan isn't at school, so we haven't got PE. We have Drama at that time. And Maths starts at half past nine, not at nine.\"\n\n**Which plan is correct for tomorrow?**",
  "Maths 9.30 – Art 10.30 – Drama 11.30", [("Maths 9.30 – Drama 10.30 – PE 11.30", "Drama dersini resmin yerine koyar; değişen ders bedendir."), ("Maths 9.00 – Art 10.30 – Drama 11.30", "Beden yerine dramayı yazar, matematiğin yeni saatini kaçırır."), ("Maths 9.30 – Art 10.30 – PE 11.30", "Yeni saati duyar ama beden dersinin olmadığını kaçırır.")],
  ("Konuşmadaki değişiklikler tahtadaki plana uygulanır, değişmeyen satır aynı kalır.", "9.00 → 9.30 Maths; 10.30 Art aynı; 11.30 PE → Drama.", "Doğru plan: Maths 9.30, Art 10.30, Drama 11.30."),
  lambda y: K8.ekran(y, "TOMORROW'S LESSONS", ["9.00     Maths", "10.30    Art", "11.30    PE"], tur="tahta", H=700), "Eski plan yalnız akıllı tahtadadır.", "tablo")
ye(16, "KG8", "yeni öğrenciye yer bulma", "11. ve 4. soruyla aynı eşya resmi; 'top' bariz saçma",
  "Azra is a new student in 5/D. The teacher tells her where to sit.\n<i>Teacher:</i> \"Welcome, Azra! Your seat isn't next to the window. It's in front of the bookshelf, and there is a computer on your desk.\"\n\n**Which desk is Azra's desk?**",
  "Desk 4", [("Desk 1", "Bilgisayarı bulur ama bu sıra pencerenin yanındadır."), ("Desk 2", "Kitaplığın önündedir; üstünde bilgisayar olmadığını görmez."), ("Desk 3", "Bilgisayarı vardır ama kapının yanındadır; kitaplık ipucunu atlar.")],
  ("Üç yer ipucu birlikte kullanılır: not next to the window, in front of the bookshelf, a computer.", "Desk 4: in front of the bookshelf + computer. Desk 2'de bilgisayar yok.", "Azra dördüncü sırada oturur."),
  lambda y: F.tablo(y, "CLASS 5/D · DESKS", ["Desk", "Where?", "On the desk"], [["1", "next to the window", "a computer"], ["2", "in front of the bookshelf", "a globe"], ["3", "next to the door", "a computer"], ["4", "in front of the bookshelf", "a computer"]], boy=44, ilk_gen=200, renk="#6BAA5A"), "Sıraların yeri ve üstündeki eşya yalnız listededir.", "tablo")
on(17, "KG18", A="'Don't forget your hats' cümlesini kaçırır, III'ü atlar.", C="'Not in the classroom' sözündeki olumsuzluğu duymaz.", D="Gün ve şapkayı doğrular, dersin bahçede olduğunu kaçırır.", istem="A school garden in the morning. An empty painting easel with a white canvas stands on the grass under a tree. Next to it a small wooden table holds a paint box, three brushes in a jar and two straw hats. Everything stands firmly on the grass or on the table; nothing floats. The school building is far in the background. Do not show any students, any clock or any writing.")
on(18, "KG17", A="Ali daha istenmeden eşyayı verir; konuşma istekle başlamalı.", B="Teşekkürü, Ali silgiyi vermeden önceye koyar.", C="'You're welcome' yanıtını teşekkürden önceye koyar.")
on(19, "KG7", A="Cetvel sütununu (6) sekiz diye okur, ilk cümleyi doğru sayar.", B="En kısa sütunun silgi (2) olduğunu görmez, 3'ü yanlış sayar.", D="Kalem (8) ile kitabı (4) ters okur, toplamı da hesaplamaz.")
ye(20, "KG17", "görme engelli arkadaşa sesli tarif", "havada soru işareti olan sahne; şıklar bariz ilgisiz",
  "Emre's friend Umut can't see. On Umut's first day, Emre helps him find his seat with his words.\n<i>Emre:</i> \"We're at the door now. Walk four steps. Stop! The teacher's desk is in front of you. Turn right and walk two steps. Your hand is on a bookshelf now. Your seat is just after it.\"\n\n**What does Umut find just before his seat?**",
  "the bookshelf", [("the door", "Kapı yolun başlangıcıdır; Umut yürümeye oradan başlar."), ("the teacher's desk", "Masa ilk dört adımdan sonra gelir; ardından bir dönüş daha var."), ("the window", "Sınıfta pencere olacağını varsayar; konuşmada pencere geçmiyor.")],
  ("Yön ve sıra sözcükleri izlenerek yol zihinde kurulur.", "Door → teacher's desk → bookshelf → seat ('just after it').", "Yerinden hemen önce kitaplık vardır."), gorsel=None)
oy(1, "KG7", [("Write the time school starts.", None, None, (1, "Yalnız \"eight\" yazan, buçuğu belirtmeyen cevap 1 puan alır.")), ("Write the time of lunch.", None, None, None), ("Write the time school finishes.", None, None, None),
  ("Ali's e-pal says, \"I think Ali has lunch after school.\" Explain if this is right or wrong. Use two times.", "It is wrong. Lunch is at twelve o'clock, but school finishes at three o'clock.", 3, (1, "\"Wrong\" yazıp iki saati karşılaştırmayan cevap 1 puan alır."))])
oy(2, "KG18", [(None, None, None, "="), (None, None, None, "="),
  ("Emre says, \"I know the answer!\" and shouts it. Explain his mistake. Use a rule from the talk.", "He must raise his hand to answer. He mustn't shout / talk.", 3, (1, "\"He shouts\" yazıp konuşmadaki kuralı belirtmeyen cevap 1 puan alır."))])
oy(3, "KG7", [("Write the most popular subject.", None, None, None), (None, None, None, None), ("Write your favourite subject and give a reason.", None, None, "=")])
oy(4, "KG3", [(None, None, None, "="), ("Write one question you can ask about this classroom.", None, None, "="),
  ("Write one word you will probably hear in the talk and one word you won't hear. Explain your choice.", "I will hear \"board\" because there is a board in the photo. I won't hear \"bed\" because it isn't in a classroom.", 4, (2, "İki sözcüğü doğru seçip nedenini yazmayan cevap 2 puan alır."))])
oy(5, "KG15", [("Write Yusuf's favourite day and the reason.", None, None, "="), (None, None, None, "=")])
