# İngilizce 5 · 5_T1_Yazma
BIRIM = "5_T1_Yazma"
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
BT = [3, 11, 18, 19]
ye(1, "KG3", "okul dergisine başlık", "düşünce balonundaki iki ikon yanıtı doğrudan veriyor",
  "Before writing for the school magazine, Ece writes four ideas in her notebook. She wants a title for all four ideas, not for only one of them.\n\n**Which title is the best for Ece's text?**",
  "My School Volleyball Team", [("Our Yellow School Uniforms", "Tek bir fikri (sarı forma) başlık yapar, öteki üçünü dışarıda bırakır."), ("My Saturdays at Home", "Cumartesi antrenmanını evde geçen gün sanır; not okuldaki takımla ilgilidir."), ("The New Coach in 5/C", "Yalnız antrenör fikrini alır; 5/C bilgisi notlarda da yoktur.")],
  ("Başlık, ayrıntılardan birini değil bütün fikirlerin ortak konusunu söyler.", "Coach, uniforms, Saturday training, first match: hepsi takımla ilgili.", "Dört fikri birden kapsayan başlık okul voleybol takımıdır."),
  lambda y: F.belge(y, "MY IDEAS", "- our coach, Ms. Ak\n- yellow volleyball uniforms\n- training on Saturdays\n- our first match with 5/C", boy=48, cizgili=False), "Ece'nin dört fikri yalnız defterdedir.", "not")
on(2, "KG18", A="'Because it's a thinking game' cümlesindeki nedeni gözden kaçırır.", B="İlk cümledeki 'Atatürk Secondary School' adını okumaz.", C="Kulübün gününü (Wednesdays) ve sevme nedenini metinde aramaz.")
ye(4, "KG9", "velilere davetiye", "17 kez kullanılan dört mekân paneli; yer adı tek bakışta bulunuyor",
  "Class 5/A is preparing a folk dance show. Defne writes this invitation for the parents, but an important piece of information is missing.\n\n**What should Defne add to her invitation?**",
  "the time of the show", [("the place of the show", "'In the conference hall' sözünü yer bilgisi olarak görmez."), ("the date of the show", "Kartta '28 October' yazdığını kaçırır."), ("the kind of the show", "'Folk dance' gösterinin türünü söyler; bunu eksik sanır.")],
  ("Davetiye 'What, When, Where, What time' sorularını yanıtlamalıdır.", "What: folk dance show; date: 28 October; where: conference hall. Saat yazılmamış.", "Eksik bilgi gösterinin saatidir."),
  lambda y: K8.sayfa(y, "Dear Parents,", "Please come to our folk dance show on 28 October. We dance in the conference hall, and our coach plays the drum. See you there!\nThe students of 5/A", tur="mektup", boy=46), "Davetiyede hangi bilgilerin bulunduğu yalnız karttadır.", "davetiye")
on(5, "KG9", A="İşaretli olan kutuları okur; bunlar metinde zaten vardır.", B="Üçüncü kutunun işaretli olduğunu görmez, kuralı eksik sanır.", C="Birinci kutunun işaretli olduğunu görmez; Can kendini tanıtmıştır.")
ye(6, "KG8", "kulüp duyurusu yazma", "küçük afiş eşlemesi; 23 Nisan sözcüğü yanıtı veriyor",
  "The students write notices for their clubs. Ms. Aydın says, \"A good notice has all the information on this card.\"\n\n**Which notice has all the information?**",
  "Maths Club: Solve fun problems with us on Mondays in Room 6.", [("Film Club: Watch great films with us on Fridays after school.", "Kulüp, etkinlik ve gün vardır; buluşma yeri yazılmamıştır."), ("Drama Club: Come to the conference hall and act with us.", "Yer ve etkinlik vardır; hangi gün toplanıldığı yoktur."), ("Art Club: We are in the art room every Tuesday at 3.30.", "Yer, gün ve saat vardır; kulüpte ne yapıldığı söylenmez.")],
  ("Duyuru, karttaki dört maddeyle tek tek denetlenir.", "Maths Club (ad), solve fun problems (etkinlik), Mondays (gün), Room 6 (yer).", "Dört bilgiyi de taşıyan duyuru matematik kulübününkidir."),
  lambda y: F.belge(y, "A GOOD NOTICE", "1. the name of the club\n2. the activity\n3. the day\n4. the place", boy=48, renk="#4A7FC1"), "Aranacak dört bilgi yalnız karttadır.", "kontrol listesi")
on(7, "KG17", B="Önce kontrol eder; oysa ilk fotoğrafta Elif oturup yazıyor.", C="Kontrol ile sınıfa okumayı yer değiştirir; II. fotoğrafta kâğıdına eğiliyor.", D="Sürecin sonundaki okumayı başa koyar, fotoğraf sırasını izlemez.")
ye(8, "KG7", "gezi otobüsü kuralları", "telefon-sandviç-top-kamera işaretleri birçok birimde aynı",
  "Class 5/B is going on a school trip. Kerem looks at his notes and writes four rules for the bus, but one of his rules is wrong.\n\n**Which rule does <u>NOT</u> match Kerem's notes?**",
  "Eat your sandwiches on the bus.", [("Don't use your phone on the bus.", "Notta telefon için 'no' yazıyor; olumsuz emir doğrudur."), ("Wear your seat belt on the bus.", "Notta emniyet kemeri için 'yes' yazıyor; olumlu emir doğrudur."), ("Don't shout on the bus.", "'Shouting' için 'no' yazıyor; kuralın notla uyuştuğunu göremez.")],
  ("'Yes' notu olumlu emirle, 'no' notu 'Don't' ile yazılır.", "Food: no → 'Don't eat …' olmalı; Kerem 'Eat …' yazmış.", "Yiyecekle ilgili kural nota uymuyor."),
  lambda y: F.tablo(y, "BUS RULES · my notes", ["What?", "Yes / No"], [["phones", "no"], ["seat belts", "yes"], ["shouting", "no"], ["food", "no"]], boy=46), "Nelere izin verildiği yalnız notlardadır.", "not")
ye(9, "KG6", "sekretere e-posta", "tek edat boşluğu; Sözcük ve Okuma birimlerindeki 'from' işiyle aynı",
  "Ece writes an e-mail to the school secretary. One sentence is missing in her e-mail.\n\n**Which sentence completes the e-mail?**",
  "I can't find my student card.", [("I want to buy a new school bag.", "'My photo is on it' cümlesi çantaya uymaz; eşya fotoğraflıdır."), ("My favourite colour is blue.", "'Blue' sözcüğüne takılır; 'It' burada bir eşyanın yerini tutar."), ("I can take photos of the school.", "'Photo' sözcüğüne takılır; Ece fotoğraf çekmek istemiyor.")],
  ("Eksik cümle, ardından gelen 'It' sözcüğünün neyi anlattığını söylemelidir.", "'It is blue, and my photo and class are on it.' → öğrenci kartı. 'Is it in your office?' → kayıp.", "Eksik cümle öğrenci kartının bulunamadığını bildirir."),
  lambda y: F.eposta(y, "Ece Kaya", "Ms. Er, School Secretary", "Help, please", "Dear Ms. Er,\nMy name is Ece Kaya.\n____________________________\nIt is blue, and my photo and my class are on it. Is it in your office?\nThank you,\nEce", boy=44), "Boşluğun önü ve arkası yalnız e-postadadır.", "e-posta")
on(10, "KG8", B="Doğum günü kartına yazılır; 29 Ekim bir millî bayramdır.", C="Kütüphaneye gelenleri karşılar; bayram kartının amacına uymaz.", D="Sınıf kuralı bildirir; büyükanneye yazılan kutlamaya uymaz.", veri="Kart 29 Ekim'de büyükanneye yazılıyor: Republic Day kutlaması.", sonuc="Bayramın adını ve iyi dileği taşıyan cümle seçilir.")
on(12, "KG14", A="'We meet on Tuesdays' notunu okulun bilgisi sanır; bu kulübün günüdür.", C="Kantini anlatan notu kulübe koyar; kantin okulun bir yeridir.", D="İki bölümü yer değiştirir; deney ve toplantı günü kulübe aittir.")
on(13, "KG7", s=["The football club is the most popular club, and only three students like the chess club.", "The music club is the most popular club, and only three students like the chess club.", "The football club is the most popular club, and only three students like the art club.", "The football club is the most popular club, and only five students like the chess club."],
  B="En yüksek sütunu müzik (7) sanır; futbol 10'dur.", C="Üç öğrencinin sütununu resim (5) sanır; üç, satrancın sayısıdır.", D="Satranç sütununu yandaki resim sütununun değeriyle (5) okur.", veri="Football 10, music 7, art 5, chess 3.", sonuc="Futbol en çok sevilen kulüptür, satrancı üç öğrenci sever.")
on(14, "KG4", A="Tanıtım yazısına telefon numarası eklenmesini doğru bulur; kişisel bilgi paylaşılmaz.", B="Can'ın nokta kullanmama önerisini doğru sayar, Ece'yi atlar.", D="Cümle sonunda nokta gerektiğini unutur, Can'ı doğru sayar.")
on(15, "KG8", A="Kendini tanıtır; ne okulun büyüklüğünü ne kulüpleri yazar.", B="Okulun büyüklüğünü yazar ama kulüp sorusunu yanıtsız bırakır.", C="Kulüpleri yazar ama okulun büyük olup olmadığını söylemez.", veri="Hans'ın soruları: Is it big? What clubs are there?", sonuc="Büyüklüğü ve kulüpleri birlikte veren yanıt doğrudur.")
ye(16, "KG7", "antrenör röportajı", "kulüp-gün-oda tablosu Sözcük, Konuşma ve Dinleme birimlerinde de var",
  "Yusuf interviews the new coach for the school newspaper. He takes short notes. Now he is changing his notes into sentences.\n\n**Which text gives the notes correctly?**",
  "Coach Murat is from Azerbaijan. He likes swimming, but he doesn't like running.", [("Coach Murat is Azerbaijan. He likes swimming, but he doesn't like running.", "Ülke adının önüne 'from' koymayı unutur; kişi ülke olamaz."), ("Coach Murat is from Azerbaijan. He like swimming, but he don't like running.", "'He' ile 'likes' ve 'doesn't' kullanılacağını atlar."), ("Coach Murat is from Azerbaijan. He likes running, but he doesn't like swimming.", "Artı ve eksi işaretlerinin anlamını ters çevirir.")],
  ("Notlar cümleye çevrilirken bilgi de dil yapısı da doğru kalmalıdır.", "Azerbaijan → is from; swimming (+) → likes; running (–) → doesn't like.", "Bilgisi ve yapısı doğru olan metin seçilir."),
  lambda y: F.belge(y, "INTERVIEW NOTES", "Coach Murat\ncountry: Azerbaijan\n(+) swimming\n(–) running", ust="(+) = likes, (–) = doesn't like", boy=48, renk="#6BAA5A"), "Antrenörün bilgileri yalnız notlardadır.", "not")
on(17, "KG17", A="'In the club' cümlesini kulübün adı verilmeden önce yazar.", C="Selam ve ad cümlesini ikinci sıraya koyar; yazı tanıtımla başlar.", D="'See you' kapanışını deney ayrıntısından önceye koyar.")
ye(20, "KG8", "yazı yarışması koşulları", "ikonu tek bakışta okunan profil kartı; yüz kesik çizilmiş",
  "There is a writing competition at school. Kerem's text is about his favourite place at school. It has fifty words. He writes only his name under it, and he sends it on 3 October.\n\nI. The number of words is right.\nII. Kerem must also write his class.\nIII. Kerem sends his text too late.\n\n**According to the competition rules, which statements are correct?**",
  "I and II", [("I only", "Sözcük sayısını denetler, sınıf bilgisinin eksik olduğunu fark etmez."), ("II and III", "3 Ekim'in 5 Ekim'den önce olduğunu görmez, sözcük sayısını da denetlemez."), ("I, II and III", "'Before 5 October' kuralını yanlış uygular, metni geç kalmış sayar.")],
  ("Yarışmaya yazmadan önce koşullar tek tek denetlenir.", "40–60 words: 50 uygun. Name and class: yalnız ad var. Before 5 October: 3 Ekim uygun.", "I ve II doğru, III yanlıştır."),
  lambda y: F.belge(y, "WRITING COMPETITION", "Topic: My favourite place at school\n- Write 40–60 words.\n- Write your name and class.\n- Send your text before 5 October.", boy=46, renk="#D9574F"), "Yarışma koşulları yalnız duyurudadır.", "duyuru")
oy(1, "KG7", [(None, None, None, (1, "\"Ali library\" gibi yeri doğru, cümlesi eksik cevap 1 puan alır.")), (None, None, None, (1, "\"Zeynep lab\" gibi yeri doğru, cümlesi eksik cevap 1 puan alır.")), (None, None, None, "="),
  ("At 11 o'clock, Ali and Emre go to the canteen. Write one sentence about them and use \"They\".", "They are in the canteen.", 2, (1, "\"They\" yazıp \"are\" yerine \"is\" kullanan cevap 1 puan alır."))])
oy(2, "KG7", [(None, None, None, "="), (None, None, None, (1, "Uygun bir kuralı emir cümlesi kurmadan yazan cevap (\"clean school\") 1 puan alır.")),
  ("Choose one of your rules and explain why it is important. Write one sentence.", "Don't use your phone in class because we can't listen to our teacher.", 3, (1, "Kuralı yazıp nedenini açıklamayan cevap 1 puan alır."))])
oy(3, "KG8", [(None, None, None, "="), (None, None, None, "=")])
oy(4, "KG15", [(None, None, None, "="), (None, None, None, "="), (None, None, None, (1, "Lucy'nin kartıyla ilgili ama soru yapısı bozuk cevap 1 puan alır."))])
oy(5, "KG4", [(None, None, None, (1, "Yanlış sözcüğü (\"ali\") bulup düzeltilmiş biçimini yazmayan cevap 1 puan alır.")), ("Write two ideas that Ali can add to his text.", None, None, "="), (None, None, None, (1, "Beğendiğini söyleyip neyi beğendiğini yazmayan cevap (\"It is good\") 1 puan alır."))])
