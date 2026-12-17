# E8.4.L1 · 20 soru (telefon ifadeleri ve ilgili sözcükler).
exec(open("/home/user/ing8/ortak8.py", encoding="utf-8").read())

# 1
Q("Görselli · ifade", "kolay", "resim",
  "Listen to (read) the phone call between Emre and Zeynep's sister.\n**What does \"Hold on, please.\" mean in this conversation?**",
  "Wait a moment, please.",
  [("Call me back later.", "Geri arama istemiyor; bekletiyor."), ("You have the wrong number.", "Yanlış numara denmiyor."), ("Speak louder, please.", "Sesi yükseltmek 'speak up'.")],
  "'Hold on' = beklemek.", "Zeynep'i çağırmak için bekletiyor.", "Bekleyin.",
  g=lambda n: arama(n, "emre", "elif", "ap_salon", "ap_mutfak", "Hello. This is Emre. Can I speak to Zeynep, please?", "Hold on, please. I'll get her."),
  cizim="Emre salonda, Zeynep'in kız kardeşi mutfakta telefonda.", beceri="telefon ifadesini anlama")

# 2
Q("Görselli · bağlam", "orta", "resim",
  "Listen to (read) the phone call.\n**What is the problem?**",
  "Can dialled the wrong number.",
  [("The pizza shop is closed.", "Dükkân değil, ev çıkıyor."), ("Can's phone battery is low.", "Pil sorunu yok."), ("The line is busy.", "Hat açıldı; meşgul değil.")],
  "'Wrong number' anahtar ifade.", "Pizzacı yerine bir ev açıyor.", "Yanlış numara.",
  g=lambda n: arama(n, "can", "defne", "ap_salon", "ap_yatak_oda", "Hello! Is that Pizza Planet? I'd like to order a large pizza.", "Sorry, you have the wrong number. This is a house."),
  cizim="Can pizza siparişi veriyor; karşıda bir ev.", beceri="sorunu belirleme")

# 3
Q("Sözcük", "kolay", "metin",
  "Listen to (read) Ms. Demir.\n\"When your phone rings, pick it up and say 'Hello'. In other words, ______ the phone.\"\n**Which word completes the sentence?**",
  "answer",
  [("hang up", "Kapatmak; tersi."), ("dial", "Numara çevirmek; aramak."), ("charge", "Şarj etmek.")],
  "Çalan telefonu açmak = answer.", "Pick up + Hello.", "answer.", g=None, beceri="sözcük anlamı")

# 4
Q("Görselli · not alma", "orta", "resim",
  "Listen to (read) the phone call between Ali and Elif's mother.\n**What does Elif's mother offer to do?**",
  "To take a message for Elif",
  [("To call Ali's mother", "Böyle bir teklif yok."), ("To bring Elif to the phone now", "Elif evde değil."), ("To give Ali Elif's new number", "Numara verilmiyor.")],
  "'Can I take a message?' = mesaj alayım mı?", "Elif dışarıda.", "Mesaj almak.",
  g=lambda n: arama(n, "ali", "anne", "ap_sinif", "ap_salon", "Hello, this is Ali. Is Elif at home?", "Sorry, she's out. Can I take a message?"),
  cizim="Ali sınıfta; Elif'in annesi salonda.", beceri="teklifi anlama")

# 5
Q("Grafikli", "orta", "grafik",
  "The graph shows how long four friends talk on the phone every day. Listen to (read) one of them.\n\"I usually talk on the phone for half an hour every day. I call my cousin, and we chat about school.\"\n**Who is speaking?**",
  "Emre",
  [("Can", "Can 10 dakika."), ("Elif", "Elif 45 dakika."), ("Defne", "Defne 20 dakika.")],
  "Half an hour = 30 dakika.", "Can 10, Elif 45, Emre 30, Defne 20.", "Emre.",
  g=lambda n: grafik_cubuk(f"{n:02d}", [10, 45, 30, 20], ["can_on_duz", "elif_on_duz", "emre_on_duz", "defne_on_duz"], 50, 5, adlar=["Can", "Elif", "Emre", "Defne"]),
  cizim="Günlük telefon süresi (dk) çubuk grafiği.", beceri="grafikle dinlenen bilgiyi eşleme")

# 6
Q("Öncüllü", "orta", "metin",
  "I. Talk to you later.\nII. Hold the line, please.\nIII. Bye for now.\nIV. Who's calling, please?\n**Which of the phrases above are used to END a phone call?**",
  "I and III",
  [("I and II", "II bekletmek için."), ("II and IV", "İkisi de görüşme ortasında/başında."), ("III and IV", "IV başta sorulur.")],
  "Kapanış ifadeleri.", "Talk to you later, Bye for now.", "I ve III.", g=None, beceri="ifadeleri işlevine göre ayırma")

# 7
Q("Görsel seçenek", "orta", "resim",
  "Listen to (read) Defne.\n\"Sorry, I can't talk long. My phone is going to switch off. I must charge it now.\"\n**Which picture shows Defne's problem?**",
  "D",
  [("A", "Mektup; telefon sorunu değil."), ("B", "Bilet ilgisiz."), ("C", "Pizza ilgisiz.")],
  "'Charge' = şarj; sorun pil.", "Telefon kapanacak.", "Pil (D).",
  g=lambda n: sahne(n, dict(tur="panel", sutun=4, satir=1, bant=0.14, paneller=[
      dict(bg="ap_salon", nesneler=[("mektup", 0.5, 0.75, 0.35)]), dict(bg="ap_salon", nesneler=[("bilet_bos", 0.5, 0.75, 0.3)]),
      dict(bg="ap_salon", nesneler=[("pizza", 0.5, 0.75, 0.35)]), dict(bg="ap_salon", nesneler=[("pil", 0.5, 0.75, 0.4)])]), 1800, 700,
      ogeler=[bant(4, 1, 0.14, ["A", "B", "C", "D"])]),
  cizim="4 panel: mektup, bilet, pizza, pil.", beceri="sözcük-görsel eşleme")

# 8
Q("Görselli · çıkarım", "orta", "resim",
  "Listen to (read) Defne and Ali.\n**Why couldn't Defne reach Ali in the morning?**",
  "The line was busy because Ali's brother was on the phone.",
  [("Ali's phone was broken.", "Kırık telefon yok."), ("Defne had the wrong number.", "Numara doğru; kardeşi konuşuyordu."), ("Ali didn't want to talk to her.", "Özür diliyor; istemediği yok.")],
  "Hat meşgul = biri konuşuyor.", "Kardeşi bir saat telefonda.", "Hat meşguldü.",
  g=lambda n: arama(n, "defne", "ali", "ap_park", "ap_salon", "I called you three times this morning, Ali!", "Sorry! My brother was on the phone for an hour."),
  cizim="Defne parkta, Ali salonda.", beceri="neden çıkarma", uzun=True)

# 9
Q("Not · uzun şıklı", "zor", "resim",
  "Kerem's father took a phone message for Kerem's mother. Look at the note.\n**Which of the following is TRUE?**",
  "Ms. Arslan wants Mrs. Kaya to call her back before 5 p.m.",
  [("Mrs. Kaya called Ms. Arslan and left a message for her.", "Arayan Arslan."), ("Ms. Arslan will call Mrs. Kaya again after 5 p.m.", "Geri aranmak isteyen Arslan."),
   ("Mrs. Kaya must send a text message to Ms. Arslan.", "Mesaj değil, geri arama.")],
  "Mesaj notunu okuma.", "To: Kaya, From: Arslan, call back before 5.", "Doğru seçenek.",
  g=lambda n: ilan(n, dict(bg="ap_salon", nesneler=[("akilli_telefon", 0.85, 0.9, 0.3)]), (0.08, 0.1, 0.62, 0.78),
                   "PHONE MESSAGE\nTo: Mrs. Kaya\nFrom: Ms. Arslan\nMessage: Please call me back before 5 p.m.\nNumber: 0532 456 78 90"),
  cizim="Salonda telefon mesajı notu.", beceri="mesaj notunu anlama", uzun=True)

# 10
Q("Görselli · ifade", "orta", "resim",
  "Listen to (read) Can and his grandfather.\n**What does Can want?**",
  "He wants his grandfather to stay on the line.",
  [("He wants to end the call quickly.", "'Don't hang up' tersini söylüyor."), ("He wants to call his grandfather later.", "Şimdi konuşmak istiyor."), ("He wants to leave a message.", "Mesaj yok.")],
  "'Hang up' = kapatmak; 'Don't hang up' = kapatma.", "Bir sorusu daha var.", "Hatta kalmasını.",
  g=lambda n: arama(n, "can", "dede", "ap_yatak_oda", "ap_koy", "Grandpa, don't hang up! I have one more question.", "OK, I'm still here. Go ahead."),
  cizim="Can odasında, dede köyde.", beceri="olumsuz emir ifadesini anlama")

# 11
Q("Anlam", "kolay", "metin",
  "Listen to (read) Mr. Yıldız's secretary.\n\"Good morning, Yıldız Company. Who's calling, please?\"\n**What does the secretary want to learn?**",
  "The name of the caller",
  [("The caller's phone number", "Numara sorulmuyor."), ("The time of the meeting", "İlgisiz."), ("The reason for the call", "Kim sorusu; neden değil.")],
  "'Who's calling?' = kim arıyor.", "İsim.", "Arayanın adı.", g=None, beceri="soru işlevi")

# 12
Q("Görsel seçenek · yer", "orta", "resim",
  "Listen to (read) Ece.\n\"Mum, can you speak up, please? I'm buying some fruit and vegetables for dinner, and there are a lot of people here.\"\n**Where is Ece?**",
  "C",
  [("A", "Kütüphanede alışveriş yok."), ("B", "Parkta sebze alınmaz."), ("D", "Sınıfta alışveriş yok.")],
  "Mekân ipuçları: meyve, sebze, kalabalık.", "Alışveriş yeri.", "Market (C).",
  g=lambda n: sahne(n, dict(tur="panel", sutun=4, satir=1, bant=0.14, paneller=[
      dict(bg="ap_kutuphane"), dict(bg="ap_park"), dict(bg="ap_market"), dict(bg="ap_sinif")]), 1800, 700,
      ogeler=[bant(4, 1, 0.14, ["A", "B", "C", "D"])]),
  cizim="4 mekân: kütüphane, park, market, sınıf.", beceri="mekân çıkarma")

# 13
Q("Bağlam", "orta", "metin",
  "Listen to (read) Yusuf.\n\"I sent you a text message yesterday, but you didn't reply. Did you read it?\"\n**What did Yusuf do yesterday?**",
  "He wrote a short message on the phone.",
  [("He made a video call.", "Görüntülü arama değil."), ("He left a voice message.", "Sesli değil, yazılı."), ("He sent a letter by post.", "Posta değil.")],
  "'Text message' = yazılı kısa mesaj.", "Cevap gelmedi.", "SMS.", g=None, beceri="sözcük anlamı")

# 14
Q("Görselli · eşleme", "orta", "resim",
  "Listen to (read) Kerem.\n\"My grandma doesn't use a mobile phone. So I write to her on paper, put it in an envelope and post it every month.\"\n**Which picture shows how Kerem contacts his grandma?**",
  "IV",
  [("I", "Cep telefonu kullanmıyor."), ("II", "Radyo iletişim aracı değil."), ("III", "Pil ilgisiz.")],
  "Kâğıt + zarf + posta = mektup.", "Telefon yok.", "Mektup (IV).",
  g=lambda n: adimlar(n, ["akilli_telefon", "radyo", "pil", "mektup"], adlar=("I", "II", "III", "IV")),
  cizim="I telefon, II radyo, III pil, IV mektup.", beceri="iletişim yolu sözcüğü")

# 15
Q("Grafikli · yorum", "orta", "grafik",
  "Listen to (read) Elif. The chart shows how she contacts her friends.\n\"I usually call my friends. I sometimes send text messages, and I rarely make video calls on my computer.\"\n**Which slice of the chart is for TEXT MESSAGES?**",
  "30%",
  [("50%", "En büyük dilim: arama (usually)."), ("20%", "En küçük: görüntülü (rarely)."), ("100%", "Bütün grafik.")],
  "Sıklık zarfları + dilimler.", "usually 50, sometimes 30, rarely 20.", "30%.",
  g=lambda n: grafik_pasta(f"{n:02d}", [50, 30, 20], ["akilli_telefon", "mektup", "bilgisayar"]),
  cizim="Elif'in iletişim yolları pasta grafiği.", beceri="grafik + sıklık")

# 16
Q("Öncüllü · görselli", "zor", "resim",
  "Listen to (read) the phone call between Defne and Emre.\nI. Defne wants to talk to Emre.\nII. Yusuf isn't available now.\nIII. Emre is going to take a message.\n**Which of the statements are correct?**",
  "II and III",
  [("I only", "Defne Yusuf'u istiyor."), ("I and II", "I yanlış."), ("I, II and III", "I yanlış.")],
  "Diyalogdan doğru bilgi.", "Yusuf derste; Emre not alacak.", "II ve III.",
  g=lambda n: arama(n, "defne", "emre", "ap_okul_bahce", "ap_kutuphane", "Hi Emre. Yusuf isn't answering. Can I leave a message for him?", "Sure. He's in a lesson now. Go ahead, I'm listening."),
  cizim="Defne okul bahçesinde, Emre kütüphanede.", beceri="ayrıntı doğrulama")

# 17
Q("Uzun şıklı · sonuç", "orta", "metin",
  "Listen to (read) the phone call.\n**Elif:** Hi Can! Are you free?\n**Can:** Sorry Elif, I'm in the middle of my piano lesson. Can I call you back in an hour?\n**Elif:** Sure, no problem.\n**What will happen next?**",
  "Can will phone Elif again after his piano lesson.",
  [("Elif will go to Can's piano lesson with him.", "Böyle bir plan yok."), ("Can will send Elif a text message right now.", "Bir saat sonra arayacak."), ("Elif will leave a message with Can's teacher.", "Mesaj bırakılmıyor.")],
  "'Call back' = geri aramak.", "Bir saat sonra.", "Can Elif'i geri arayacak.", g=None, beceri="sonraki eylemi çıkarma", uzun=True)

# 18
Q("Tablo · görselli", "zor", "tablo",
  "The table shows how three friends contacted others yesterday (call, text message, e-mail). Rows from top: Can, Elif, Emre. Listen to (read) one of them.\n\"Yesterday I called my grandma and sent a text message to my cousin. I didn't write any e-mails.\"\n**Who is speaking?**",
  "Elif",
  [("Can", "Can e-posta yazmış."), ("Emre", "Emre aramamış."), ("Nobody in the table", "Elif'in satırı uyuyor.")],
  "Tabloda tik/çarpı eşleme.", "Elif: arama ✓, mesaj ✓, e-posta ✗.", "Elif.",
  g=lambda n: tablo(n, ["can", "elif", "emre"], ["akilli_telefon", "mektup", "bilgisayar"],
                    [["tik", "tik", "tik"], ["tik", "tik", "carpi"], ["carpi", "tik", "tik"]]),
  cizim="3 kişi × arama/mesaj/e-posta tik-çarpı tablosu.", beceri="tabloyla dinleneni eşleme")

# 19
Q("Durum · uzun şıklı", "orta", "metin",
  "Listen to (read) the situation.\n\"Ece calls her friend Zeynep's house. Zeynep's mother answers the phone.\"\n**What should Ece say first?**",
  "Hello, this is Ece. Can I speak to Zeynep, please?",
  [("Hold on, please. I'll get her for you.", "Bunu telefonu açan söyler."), ("Sorry, you have the wrong number.", "Arayan söylemez."), ("Bye for now. Talk to you later.", "Kapanış ifadesi.")],
  "Arayan kişi kendini tanıtır ve kişiyi ister.", "Arayan Ece.", "Doğru açılış.", g=None, beceri="uygun ifade seçme", uzun=True)

# 20
Q("Görselli · sorun", "kolay", "resim",
  "Listen to (read) Zeynep and Can.\n**What is the problem in this call?**",
  "Zeynep can't hear Can well.",
  [("Can can't find Zeynep's number.", "Numara sorunu yok."), ("Zeynep's battery is dead.", "Pil değil; ses."), ("Can dialled the wrong number.", "Doğru kişi.")],
  "'Speak up' = daha yüksek sesle konuş.", "Rüzgâr ve dalgalar.", "Ses duyulmuyor.",
  g=lambda n: arama(n, "zeynep", "can", "ap_sahil", "ap_salon", "Sorry Can, I can't hear you. It's very windy here. Can you speak up?", "OK! Can you hear me NOW?"),
  cizim="Zeynep sahilde, Can salonda.", beceri="sorunu belirleme")
