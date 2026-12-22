# İngilizce 5 · 5_T2_DilBilgisi_Sesletim
BIRIM = "5_T2_DilBilgisi_Sesletim"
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
BT = [1, 3, 6, 8, 13, 17]
ye(2, "KG6", "yere düşen tahta kalemleri", "telefon, sandviç, top, kamera yasak işaretleri birimlerde çok tekrarlı",
  "The lesson is over, and Defne is helping the teacher.\n<i>Ms. Kaya:</i> \"Defne, the board markers are on the floor. Please put ______ in the box.\"\n\n**Which word completes Ms. Kaya's sentence?**",
  "them", [("it", "'It' tek bir eşya içindir; burada birden çok kalem var."), ("they", "'They' cümlenin başında, özne yerinde kullanılır."), ("their", "'Their' bir addan önce gelir; ardından ad gelmiyor.")],
  ("Fiilden sonra gelen çoğul eşya adının yerine 'them' kullanılır.", "The board markers çoğuldur; 'put' fiilinden sonra gelir.", "Please put them in the box."))
ye(4, "KG3", "iki arkadaşın okul alışkanlıkları", "masa, küre ve çanta fotoğrafı 12 ile aynı",
  "Elif and Can answer three questions for the class magazine.\n\nI. Can doesn't borrow books from the library.\nII. Elif and Can forget their homework.\nIII. They tidy their desks every day.\n\n**Which sentences are correct?**",
  "I and III", [("I only", "Tablonun son satırında ikisinin de 'yes' dediğini görmez."), ("II and III", "'Forget' satırındaki 'no' yanıtlarını olumlu cümleyle eşler."), ("I, II and III", "Olumsuz yanıtın 'don't' ile kurulacağını düşünmez.")],
  ("'No' yanıtı olumsuz cümleyle (don't / doesn't), 'yes' yanıtı olumlu cümleyle anlatılır.", "Borrow: Can no; forget: ikisi de no; tidy: ikisi de yes.", "I ve III tabloya uyar; II 'They don't forget …' olmalıydı."),
  lambda y: F.tablo(y, "DO YOU …?", ["Question", "Elif", "Can"], [["borrow books from the library", "yes", "no"], ["forget your homework", "no", "no"], ["tidy your desk every day", "yes", "yes"]], boy=46, ilk_gen=560, renk="#6BAA5A"), "Elif ve Can'ın yanıtları yalnız tablodadır.", "tablo")
on(5, "KG10", A="'On Monday' doğrudur; gün adından önce 'on' kullanılır.", C="'My favourite lesson is' tekil özneyle doğru kurulmuştur.", D="'At nine o'clock' doğrudur; saatten önce 'at' gelir.", sonuc="II. cümle 'We have Art on Wednesday' olmalıdır.")
on(7, "KG7", B="II. resimde cetvel yerdedir, masanın altında durur: under.", C="III. resimde cetvel kitapların yanındadır: next to.", D="IV. resimde çanta vardır; cetvel kitabın üstünde görünmez.", sonuc="'On the book' kitabın üstünde demektir; bu I. resimdir.")
on(9, "KG15", A="Sayı doğrudur; çoğul adla 'There is' kullanır.", C="Grafikte bir tahta vardır; 'two' ile 'boards' da gerekirdi.", D="Yapı doğrudur; bilgisayar sayısı 8 değil 4'tür.", sonuc="On iki sandalye çoğuldur: There are twelve chairs.")
on(10, "KG17", A="'On Fridays' sözünü ikiye böler, fiili sona bırakır.", B="Cümleye fiille başlar; özne (We) önce gelmelidir.", D="Gün adını edatından ayırır, 'on' sözcüğünü sona atar.")
on(11, "KG18", A="Cümlenin sonunda soru işareti yoktur; Ayşe'yi doğru sanır.", B="'Don't run' cümlesinin bir uyarı, yani emir olduğunu görmez.", D="Defne'nin 'mustn't' açıklamasını atlar, Ayşe'yi doğru sayar.")
ye(12, "KG8", "ders ve teneffüs saatlerini sorma", "4 ile aynı masa fotoğrafı ve aynı 'There is' ölçümü",
  "Selin is a new student, and she asks Kerem a question about today's lessons. Kerem looks at the list and says, \"At quarter past ten.\"\n\n**What is Selin's question?**",
  "What time does the Art lesson start?", [("What time does the Drama lesson start?", "'Quarter past' bilgisini bulur ama 9.15'i 10.15 diye okur."), ("What time does the Art lesson finish?", "Doğru satırdadır; başlama ile bitiş saatini karıştırır."), ("What time does the Drama lesson finish?", "Saat 10.00'u seçer; 'quarter past' sözünü atlar.")],
  ("Quarter past ten = 10.15. Yanıttaki saat listede bulunur, soru ona göre kurulur.", "Drama 9.15–10.00, Art 10.15–11.00. 10.15 Art dersinin başlama saatidir.", "Soru: What time does the Art lesson start?"),
  lambda y: F.tablo(y, "TODAY", ["Lesson", "Start", "Finish"], [["Drama", "9.15", "10.00"], ["Art", "10.15", "11.00"]], boy=52, ilk_gen=340, renk="#8A6BB8"), "Derslerin başlama ve bitiş saatleri yalnız listededir.", "tablo")
ye(14, "KG14", "olumsuz cümlede ses tonu", "programın bu temadaki sesletim konusu olumsuz cümle tonlamasıdır; 18 hece vurgusu soruyor",
  "Ms. Aydın says, \"In a negative sentence, your voice goes down at the end.\" Defne writes a <b>negative</b> sentence and draws an arrow for her voice (↗ up, ↘ down).\n\n**Which one is correct?**",
  "We don't have Art today. ↘", [("We don't have Art today. ↗", "Cümle olumsuzdur; ok yukarı bakar, oysa ses sonda düşer."), ("We have Art today. ↘", "Ok doğrudur; cümlede 'don't' olmadığı için olumsuz değildir."), ("Do we have Art today? ↗", "Olumsuz cümle yerine evet/hayır sorusu yazar.")],
  ("Olumsuz cümlede (don't / doesn't) ses cümlenin sonunda düşer.", "'We don't have Art today' olumsuzdur; doğru ok ↘ okudur.", "İki koşula da uyan seçenek olumsuz cümle ve aşağı oktur."))
on(15, "KG7", A="Com-pu-ter sözcüğünü iki parça sayar; üç kez alkışlanır.", B="Maths tek parçadır; sonundaki 's' için ayrıca alkışlar.", C="Mu-sic sözcüğünün iki parça olduğunu duymaz.", veri="Maths tek parça, Mu-sic iki parça, Com-pu-ter üç parçadır.")
on(16, "KG3", B="'Know' sözcüğü 'no' gibi okunur; baştaki 'k' harfini okur sanır.", C="'Write' ile 'right' aynı okunur; I. cümleyi yanlış sayar.", D="'Book' sözcüğünün 'b' ile başladığını duymaz.", ilke="Bazı sözcüklerde yazılan bir harf söylenmez.", veri="Write, 'right' gibi; know, 'no' gibi okunur. Book sözcüğünde 'b' söylenir.", sonuc="Write'taki 'w' ve know'daki 'k' söylenmez: I ve II doğrudur.")
ye(18, "KG4", "ses kayıtlarını değerlendirme", "hece vurgusu bu temanın sesletim konusu değil; kart resimleri tekrar",
  "Four students read a sentence aloud. Ms. Aydın listens and writes where their voices go at the end. In negative sentences the voice goes down, and in \"Do you …?\" questions it goes up.\n\n**Who needs to read the sentence again?**",
  "Yusuf", [("Ali", "'Don't' ile kurulan cümlede ses düşer; Ali doğru okumuştur."), ("Ece", "'Do you …?' sorusunda ses yükselir; Ece doğru okumuştur."), ("Can", "Can'ın cümlesi 'doesn't' ile olumsuzdur; ses doğru yerde düşer.")],
  ("Olumsuz cümlede ses sonda düşer, evet/hayır sorusunda yükselir.", "Yusuf: 'We don't have IT today.' cümlesi olumsuzdur ama sesi yükselmiştir.", "Cümlesini yeniden okuması gereken Yusuf'tur."),
  lambda y: F.tablo(y, "READING ALOUD", ["Student", "Sentence", "Voice"], [["Ali", "I don't have a ruler.", "down"], ["Ece", "Do you have a ruler?", "up"], ["Can", "She doesn't like Maths.", "down"], ["Yusuf", "We don't have IT today.", "up"]], boy=44, ilk_gen=200, renk="#D9574F"), "Cümleler ve ses yönleri yalnız tablodadır.", "tablo")
on(19, "KG15", A="Kalemin harfleri P-E-N-C-I-L'dir; R ile başlamaz.", B="Silgi (E-R-A-S-E-R / R-U-B-B-E-R) son harfleriyle karışır.", D="Kitap B-O-O-K diye harflenir; dört harflidir.", ilke="Okunan harfler sırayla birleştirilir, sözcük bulunur ve resmiyle eşlenir.", sonuc="R-U-L-E-R harfleri 'ruler', yani cetvel sözcüğünü verir.")
ye(20, "KG15", "sınıf malzeme kutusu sayımı", "ikonlu ders programı; Dinleme ve Yazma birimleriyle aynı iş",
  "Elif counts the things in the class box and writes a sentence about it for her teacher.\n\n**Which sentence is correct?**",
  "There are sixty sheets, but there isn't a board marker.", [("There is sixty sheets, but there isn't a board marker.", "Sayılar doğrudur; çoğul adla 'is' kullanır."), ("There are sixteen sheets, but there isn't a board marker.", "'Sixty' (60) ile 'sixteen' (16) sayılarını karıştırır."), ("There are sixty sheets, and there is a board marker.", "Listedeki 0'ı görmez, kutuda tahta kalemi var sanır.")],
  ("Çoğul adla 'there are', olmayan tekil eşyayla 'there isn't' kullanılır.", "Sheets 60 → there are sixty sheets; board markers 0 → there isn't a board marker.", "Hem sayı hem yapı bakımından doğru cümle seçilir."),
  lambda y: F.tablo(y, "CLASS BOX", ["Things", "How many?"], [["sheets", "60"], ["rulers", "5"], ["board markers", "0"]], boy=48, ilk_gen=460, renk="#4A7FC1"), "Eşyaların sayısı yalnız listededir.", "tablo")
oy(1, "KG10", [(None, None, None, (1, "\"No phone\" gibi yasağı anlatan ama \"Don't\" ile kurulmayan cevap 1 puan alır.")), (None, "Don't eat in the computer room.", None, (1, "\"No food\" gibi yasağı anlatan ama \"Don't\" ile kurulmayan cevap 1 puan alır.")), ("Write a positive rule for your classroom.", None, None, (1, "Uygun bir kural düşünüp fiili yanlış biçimde yazan cevap (\"Raising your hand\") 1 puan alır.")),
  ("Explain why sign II is important in a computer room.", "Food and computers are not good together. The computers get dirty.", 2, (1, "Yalnız \"It is a rule\" gibi genel bir neden yazan cevap 1 puan alır."))])
oy(2, "KG7", [(None, None, None, "="), (None, "There is a schoolbag under the chair. / There is a schoolbag next to the desk.", None, "="),
  ("Yusuf's sister says, \"There is a computer on the desk.\" Write the correct sentence and explain her mistake.", "There isn't a computer on the desk. There are only two books on it.", 3, (1, "Yanlışı söyleyip \"There isn't\" ile doğru cümle kurmayan cevap 1 puan alır."))])
oy(3, "KG15", [(None, None, None, (1, "\"What time?\" gibi eksik soru yazan cevap 1 puan alır.")), (None, None, None, "="),
  ("Ali says, \"My lunch is in the morning.\" Explain if this is right or wrong. Use the time on clock II.", "It is wrong. Half past twelve is after noon, so it isn't in the morning.", 3, (1, "\"Wrong\" yazıp saati kullanmayan cevap 1 puan alır."))])
oy(4, "KG14", [(None, None, None, "="), (None, None, None, "="),
  ("Kerem reads \"three\" and \"tree\" in the same way. Explain his mistake.", "\"Three\" starts with the 'th' sound, but \"tree\" starts with the 't' sound.", 2, (1, "Yalnız bir sözcüğün ilk sesini doğru yazan cevap 1 puan alır."))])
oy(5, "KG8", [(None, None, None, "="), (None, None, None, (1, "Konusu anlaşılan ama soru yapısı bozuk cevap (\"When Art?\") 1 puan alır.")),
  ("Choose the best day for you on this timetable and explain why.", "Wednesday is the best day for me because we have Music and Maths. I love numbers.", 3, (1, "Günü yazıp programdan bir neden göstermeyen cevap 1 puan alır."))])
