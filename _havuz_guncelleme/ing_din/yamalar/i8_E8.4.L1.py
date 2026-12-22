# İngilizce 8 · E8.4.L1
def N(kg, alan, neden, kok, harf, dogru, c, ilke, veri, sonuc, **k):
    return dict(karar="yenile", kurgu=kg, baglam_alani=alan, neden=neden, kok=kok, **sec(harf, dogru, c), ilke=ilke, veri=veri, sonuc=sonuc, **({"gorsel": None} if "g" not in k else {}), **k)
def X(ilke, veri, sonuc, cd=None, **k):
    d = dict(karar="onar", ilke=ilke, veri=veri, sonuc=sonuc, **k)
    if cd: d["celdiriciler"] = cd
    return d
BT = []; BO = []
T = {
1: X("'Hold on' telefonda 'hatta kalın, biraz bekleyin' demektir.", "Ardından gelen 'I'll get her' cümlesi, Zeynep'i çağırmaya gittiğini gösterir.", "Anlamı 'Wait a moment, please.' ifadesidir.",
  dict(A="Beklemeyi, kapatıp sonra yeniden aramak olarak anlar ('call back').", C="Aranan kişinin orada olmadığını sanır; oysa kardeşi Zeynep'i çağırıyor.", D="'Hold on' ile sesi yükseltme isteği olan 'speak up'ı karıştırır.")),
2: X("Konuşmadaki sorun, karşı tarafın verdiği yanıttan anlaşılır.", "Can pizzacıyı arıyor; yanıt: 'you have the wrong number. This is a house.'", "Can yanlış numara çevirmiştir.",
  dict(A="'Sorry' sözcüğünden dükkânın kapalı olduğunu çıkarır; açan bir evdir.", B="Telefon sorunlarını pille sınırlar; konuşma kesilmeden sürüyor.", C="Hat meşgul olsaydı telefon hiç açılmazdı; bunu düşünmez."),
  istem="Two panels side by side with a thin vertical line between them, a phone call. Left panel: a hungry boy aged 13 with curly black hair and a purple hoodie sits on a bench outside a school, holds a mobile phone to his ear and looks at a folded pizza leaflet with a drawing of a pizza and no writing. Right panel: a surprised elderly woman in slippers and a cardigan stands in a home hallway and holds the receiver of an old corded telephone; a cat sits at her feet. Leave the top third of each panel plain and empty for a speech bubble. No writing anywhere."),
3: X("'Pick up' ile 'answer the phone' aynı işi, çalan telefonu açmayı anlatır.", "Telefon çalıyor, açıp 'Hello' diyoruz.", "Boşluğa 'answer' gelir.",
  dict(B="'Pick up'ın tersini seçer; 'hang up' telefonu kapatmaktır.", C="'Dial' numara çevirmektir; bunu arayan kişi yapar.", D="Telefonla ilgili bildiği başka bir fiili seçer; ortada pil yoktur.")),
4: X("'Can I take a message?' cümlesi, not alıp iletme önerisidir.", "Elif dışarıda ('she's out'); annesi Ali'nin sözünü iletmeyi öneriyor.", "Anne, Elif için mesaj almayı öneriyor.",
  **sec("C", "To take a message for Elif", [("To call Ali back in the evening", "Mesaj almayı geri arama sözüyle karıştırır."), ("To bring Elif to the phone now", "'She's out' ifadesinin evde olmadığını bildirdiğini atlar."), ("To give Ali another phone number", "Kişi yoksa başka numara verildiğini varsayar; numara geçmiyor.")])),
5: X("Konuşmadaki süre ifadesi grafikteki dakikaya çevrilir.", "Half an hour = 30 dakika. Can 10, Elif 45, Emre 30, Defne 20.", "30 dakikalık sütun Emre'ye aittir.",
  dict(A="'Half' sözcüğünü en kısa süre gibi düşünür; Can 10 dakikadır.", C="Yarım saati 45 dakika sanır, 'three quarters' ile karıştırır.", D="Sütunu 30 yerine 20 çizgisinden okur.")),
6: X("Bir görüşmeyi bitiren ifadeler vedalaşma ya da sonra konuşma bildirir.", "I ve III veda ifadesidir; II bekletir, IV görüşmenin başında arayanı sorar.", "Görüşmeyi bitirenler I ve III'tür.",
  dict(B="'Hold the line' ifadesini telefonu kapatmak sanır.", C="'Please' geçen iki kibar cümleyi veda olarak düşünür.", D="'Who's calling?' sorusunun başta sorulduğunu bilmez.")),
7: N("KG8", "telefoncunun sesli menüsü", "resimli dört şıkta üçü konuyla ilgisizdi",
  "Defne's phone screen has broken. She lives in İzmir. She calls the phone company from her dad's phone, and the screen shows the words of the recorded voice.\n\n**Which number should Defne press?**",
  "D", "four", [("one", "Ekran kırılınca yeni telefon alınacağını düşünür; onarımı atlar."), ("two", "'Questions' sözcüğünü duyup her soru için iki tuşunu seçer."), ("three", "'Repair' sözcüğünü duyar duymaz karar verir, şehri denetlemez.")],
  "Menüdeki seçenek, arayanın hem işini hem de yerini karşılamalıdır.", "İş: ekran onarımı (repair); yer: İzmir, yani İstanbul dışındaki şehirler.", "Defne dört tuşuna basmalıdır.",
  uyaran="belge", gorsel_islev="Sesli menünün seçenekleri yalnız ekrandadır.",
  g=lambda y: K8.ekran(y, "MAVİ PHONE · Voice menu", ["If you want to buy a phone, press one.", "For questions about your bill, press two.", "If you need a repair in İstanbul, press three.", "For repairs in other cities, press four."], tur="tahta", H=760)),
8: X("Sebep, olayın hemen ardından verilen açıklamada aranır.", "Defne sabah üç kez aramış; Ali'nin kardeşi bir saat telefonda konuşmuş.", "Hat meşgul olduğu için ulaşamamıştır.",
  **sec("C", "Ali's brother was using the phone.", [("Ali's phone was broken all morning.", "Ulaşılamayan telefonu bozuk sanır; telefon o sırada kullanılıyordu."), ("Defne dialled the wrong number.", "Üç aramanın da yanlış numaraya yapıldığını düşünür; numara Ali'nindir."), ("Ali was angry with his brother.", "Ali'nin açıklamasını kardeşine kızgınlık diye yorumlar; Defne'den özür diliyor.")])),
9: X("Mesaj notunda 'To' notun kime, 'From' kimden olduğunu gösterir.", "To: Mrs. Kaya, From: Ms. Arslan, 'call me back before 5 p.m.'", "Ms. Arslan saat beşten önce geri aranmak istiyor.",
  dict(B="'To' ile 'From' satırlarını yer değiştirerek okur.", C="'Call me back' cümlesinde kimin arayacağını karıştırır.", D="'Message' sözcüğünden yazılı mesaj istendiğini sanır.")),
10: X("'Hang up' telefonu kapatmaktır; 'don't hang up' hatta kalmayı ister.", "Can bir sorusu daha olduğunu söylüyor, dedesi 'I'm still here' diyor.", "Can dedesinin hatta kalmasını istiyor.",
  dict(A="'Hang up' fiilini anlar, önündeki 'don't' sözcüğünü atlar.", C="Ek sorunun başka bir aramada sorulacağını sanır.", D="Dede zaten telefonda; mesaj bırakmaya gerek olmadığını düşünmez."),
  istem="Two panels side by side with a thin vertical line between them, a phone call. Left panel: a boy aged 13 with curly black hair sits cross-legged on his bed, holds a mobile phone to his ear and raises one hand as if to say wait; an open exercise book lies on his knees. Right panel: an old man with a grey moustache and a flat cap sits on a wooden chair in front of a stone village house, holds a mobile phone to his ear and smiles; two hens near his feet. Leave the top third of each panel plain and empty for a speech bubble. No writing anywhere."),
11: N("KG3", "şirket santrali", "'Who's calling?' anlamı T6 ve T19'da da soruluyor",
  "Mr. Yarar calls a big company:\nMr. Yarar: Hello. Can I speak to Ms. Selma Tok, please?\nOperator: One moment, please. I'll put you through.\n(music)\nWoman: Hello, Selma Tok speaking.\n\n**What does \"I'll put you through\" mean in this call?**",
  "D", "I'll connect you to the person that you want.", [
    ("I'll take a message for the person that you want.", "Aranan kişinin yerinde olmadığını varsayar; Selma hemen yanıt veriyor."),
    ("I'll give you the number of the person that you want.", "'Through' sözcüğünden yeni bir numara verileceğini çıkarır."),
    ("I'll call you back when the person is available.", "Müzikli bekletmeyi, telefonun kapanması olarak yorumlar.")],
  "Bilinmeyen ifade, konuşmanın devamında ne olduğuna bakılarak çözülür.", "Operatör bu sözü söylüyor, müzik çalıyor, ardından Selma Tok konuşuyor.", "'Put through' aranan kişiye bağlamak demektir."),
12: N("KG9", "112 acil çağrı", "dört mekân resmi ünitedeki beş birimde tekrar ediyor",
  "Ece calls 112:\nOperator: 112, what's the emergency?\nEce: Hello, my name is Ece Demir. My neighbour fell down the stairs. He can't move his leg.\nThe operator fills in a form during the call.\n\n**What will the operator ask next?**",
  "C", "Can you give me the address, please?", [
    ("Who's calling, please?", "Formda arayanın adının yazılı olduğunu görmez."),
    ("What happened to your neighbour?", "Olay satırının doldurulduğuna bakmaz."),
    ("Can I have your phone number?", "Numara satırının boş olduğunu varsayar; ekranda yazıyor.")],
  "Sorulacak soru, formda boş kalan bilgiyi tamamlar.", "Formda ad, olay ve numara dolu; adres satırı boş.", "Operatör adresi sormalıdır.",
  uyaran="belge", gorsel_islev="Hangi bilginin eksik olduğu yalnız formdan görülür.",
  g=lambda y: K8.tablo(y, "112 · Call form", ["", ""], [["Caller", "Ece Demir"], ["Phone number", "0555 000 01 12"], ["Problem", "man, fell down the stairs, leg"], ["Address", "………………"]], ilk_gen=0.34, renk="kirmizi", H=720)),
13: X("'Text message' telefondan yazılı olarak gönderilen kısa iletidir.", "'I sent you a text message', 'you didn't reply', 'Did you read it?'; okunan bir ileti.", "Yusuf dün telefondan kısa bir mesaj yazmıştır.",
  **sec("A", "He wrote a short message on the phone.", [("He made a video call from his phone.", "'Message' sözcüğünden görüntülü görüşmeyi anlar; 'read' ipucunu atlar."), ("He left a voice message on the phone.", "Sesli mesajla karıştırır; sesli mesaj okunmaz, dinlenir."), ("He sent his friend a letter by post.", "'Sent' fiilini postayla ilişkilendirir, 'text' sözcüğünü atlar.")])),
14: N("KG8", "gemideki amca", "ilgisiz nesnelerin elendiği resimli soru",
  "Kerem's uncle works on a ship. He leaves a voice message for Kerem on Monday:\n\"Hi Kerem! From tomorrow until Sunday we'll be at sea, so my mobile won't have any signal. There's Internet on the ship, but it's too slow for video calls. I can only read my e-mails in the evening. Talk to you soon!\"\n\n**How can Kerem contact his uncle on Thursday?**",
  "D", "By writing an e-mail to him", [
    ("By calling him on his mobile", "Denizde sinyal olmadığını söyleyen cümleyi kaçırır."),
    ("By making a video call to him", "İnternet olduğunu duyar, yavaşlığın görüntülü aramayı engellediğini atlar."),
    ("By sending a text message to him", "Yazılı iletinin sinyal istemediğini sanır; telefon hiç çekmiyor.")],
  "Her iletişim yolu, mesajdaki koşullarla ayrı ayrı sınanır.", "Perşembe denizde: telefon çekmiyor; internet yavaş, görüntülü arama olmuyor; akşam e-posta okunuyor.", "Çalışan tek yol e-postadır."),
15: X("Sıklık zarfları büyükten küçüğe dizilip dilimlerle eşlenir.", "usually (arama) %50, sometimes (mesaj) %30, rarely (görüntülü) %20.", "Mesajların dilimi %30'dur.",
  **sec("B", "30%", [("50%", "'Usually' ile 'sometimes' sıklığını karıştırır."), ("20%", "'Sometimes'ı en seyrek sanır; 'rarely' daha seyrektir."), ("80%", "Aramayı ve mesajı birlikte toplar: 50 + 30.")])),
16: X("Her öncül, iki resimdeki sözlerle ayrı ayrı sınanır.", "Defne Yusuf için mesaj bırakmak istiyor; Yusuf derste; Emre 'Go ahead, I'm listening' diyor.", "II ve III doğrudur; Defne Emre'yi değil Yusuf'u aradığı için I yanlıştır.",
  dict(A="Telefonu açan kişiyi, aranan kişi sanır.", B="Yusuf'un meşgul olduğunu bulur, 'Go ahead' ifadesinin mesaj almak olduğunu atlar.", D="II ve III'ü doğru bulur, Defne'nin kimi aradığını denetlemez.")),
17: X("'Call back' daha önce arayan kişiyi sonra geri aramaktır.", "Can piyano dersinin ortasında; 'Can I call you back in an hour?' diyor, Elif kabul ediyor.", "Can dersten sonra Elif'i arayacaktır.",
  dict(A="'Free' sorusunu davet sanır; derse katılma planı konuşulmuyor.", B="'Call back' yerine hemen yazılı mesaj geleceğini düşünür.", C="Can meşgul olduğu için mesaj bırakılacağını varsayar; ikisi zaten konuşuyor.")),
18: N("KG15", "cevapsız aramalar", "'kim konuşuyor?' işi T5'te de var; 'Nobody' şıkkı zayıf",
  "Elif's phone was on silent this afternoon. Now she looks at the call list and says to her mum:\n\"I missed some calls. I'm going to ring back the person who tried to call me first.\"\n\n**Who is Elif going to call?**",
  "A", "Emre", [
    ("Defne", "En erken aramayı bulur, onun yanıtlandığını görmez."),
    ("Zeynep", "Listenin en üstündeki aramayı ilk arama sanır."),
    ("Can", "Yalnız cevapsız aramalara bakar, saatleri karşılaştırmaz.")],
  "İki ölçüt birlikte aranır: arama cevapsız olmalı ve cevapsızların en erkeni olmalı.", "Cevapsızlar: Emre 15.50, Can 16.10, Zeynep 16.45. Defne'nin 15.30 araması yanıtlanmış.", "Elif Emre'yi geri arayacak.",
  uyaran="belge", gorsel_islev="Aramaların saati ve durumu yalnız listededir.",
  g=lambda y: K8.tablo(y, "Elif's phone · Recent calls", ["Name", "Time", "Call"], [["Zeynep", "16.45", "missed"], ["Can", "16.10", "missed"], ["Emre", "15.50", "missed"], ["Defne", "15.30", "answered · 4 min"]], renk="yesil", H=780)),
19: X("Arayan kişi önce selam verir, kendini tanıtır ve kiminle konuşmak istediğini söyler.", "Arayan Ece; telefonu Zeynep'in annesi açıyor.", "Uygun ilk söz B'dir.",
  dict(A="Telefonu açanın söyleyeceği sözü arayana söyletir.", C="'Wrong number' ifadesini telefonu açan kişi söyler; ev doğrudur.", D="Konuşma başlamadan veda ifadesi kullanır.")),
20: N("KG17", "tünelden geçen tren", "gürültü ve 'speak up' olayı SI1 ve W1'de de var",
  "Zeynep is on a train to Eskişehir, and she calls Can:\nZeynep: Hi Can! I'm going to be at the station at ... (silence) ... with my cousin.\nCan: Sorry? You're breaking up. What time?\nZeynep: ... (silence) ... tunnels here. I'll send you a text!\n\n**Why does Zeynep decide to send a text?**",
  "C", "Can can't hear some of her words.", [
    ("Can doesn't know her new number.", "Sorunun numarada olduğunu sanır; ikisi konuşabiliyor."),
    ("Her phone battery is very low.", "Kesilmeyi pile bağlar; Zeynep tünellerden söz ediyor."),
    ("The people on the train are too noisy.", "Trende gürültü olacağını varsayar; sorun sesin kesilmesidir.")],
  "Kararın nedeni, konuşmada yaşanan iletişim sorunudur.", "Sözlerin arası sessiz; Can 'You're breaking up' diyor; Zeynep tünellerin olduğunu söylüyor.", "Can sözlerin bir bölümünü duyamıyor; bu yüzden mesaj yazılacak."),
}
O = {
1: dict(karar="onar", kurgu="KG3", parts=[
  ("Explain what Elif's mother means by \"Hold on, please.\"", "She asks Can to wait a moment because she will call Elif.", 2, (1, "\"Wait\" yazıp kimin neden beklediğini belirtmeyen cevap 1 puan alır.")),
  ("Write TWO other phrases that the person who answers the phone can say.", "Who's calling, please? / I'll get her for you. / Can I take a message?", 2, (1, "Uygun ifadelerden yalnız birini yazan cevap 1 puan alır.")),
  ("Elif isn't in her room. Write what her mother says to Can now.", "Sorry, she isn't here. Can I take a message? / Can you call her later?", 3, (1, "Elif'in olmadığını söyleyip bir çözüm önermeyen cevap 1 puan alır."))]),
2: dict(karar="onar", kurgu="KG15", parts=[
  ("Write who called and who the message is for.", "Mr. Toprak called. The message is for Defne.", 2, (1, "İki kişiden yalnız birini doğru yazan cevap 1 puan alır.")),
  ("Write what Defne must do and when.", "She must call Mr. Toprak back before 6 p.m.", 2, (1, "Geri arayacağını yazıp saati yazmayan cevap 1 puan alır.")),
  ("Defne calls Mr. Toprak at 5 p.m. Write her first TWO sentences on the phone. Use the information in the note.", "Hello, Mr. Toprak. This is Defne. My mum gave me your message. What time is the match?", 4, (2, "Kendini tanıtıp arama nedenini yazmayan cevap 2 puan alır."))]),
3: dict(karar="onar", kurgu="KG3", parts=[
  ("Write how many calls Zeynep made. Use the graph.", "She made 8 calls.", 1, None),
  ("Explain how Zeynep's sentence helps you to check your answer.", "Eight is more than Ali's 5 calls and fewer than Defne's 12 calls.", 3, (1, "Yalnız Ali ya da yalnız Defne ile karşılaştıran cevap 1 puan alır.")),
  ("Write ONE sentence to compare Emre and Ali. Use the numbers in the graph.", "Emre made ten more calls than Ali. / Emre made 15 calls, but Ali made only 5.", 2, (1, "Karşılaştırmayı doğru yazıp grafikteki sayıları kullanmayan cevap 1 puan alır."))]),
4: dict(karar="onar", kurgu="KG8", parts=[
  ("Write the phone conversation between you and Yusuf's sister in at least FOUR lines.", "Me: Hello, this is Ece. Can I speak to Yusuf, please? / Sister: Sorry, he's at football practice. Can I take a message? / Me: Yes, please. Can he bring my book to school tomorrow? / Sister: Sure, I'll tell him. Bye!", 6, (3, "Kişiyi isteyen, yokluğunu bildiren, mesajı ileten ve kapatan dört satırdan ikisini doğru yazan cevap 3 puan alır.")),
  ("Yusuf's sister writes a short note for him. Write her note. Include your name and what you want.", "Yusuf, Ece called. Please bring her book to school tomorrow.", 3, (1, "Arayanı ya da istenen işi eksik bırakan cevap 1 puan alır."))]),
5: dict(karar="yenile", kurgu="KG17", baglam_alani="arama uygulamasının kaydı", neden="nesne resmiyle sorun eşleştirme; T2 ve T7 ile aynı sorunlar",
  kok="Yusuf wants to order a birthday cake for his mother. He tries three times, and an app on his phone writes what he hears.",
  parts=[
  ("Explain the problem in call 1 and call 2. Write one sentence for each.", "Call 1: The line is busy because somebody else is talking. Call 2: He has dialled the wrong number.", 4, (2, "İki aramadan yalnız birinin sorununu doğru açıklayan cevap 2 puan alır.")),
  ("Write what Yusuf should do after call 3.", "He should call the cake shop again after 9 a.m. tomorrow.", 2, (1, "\"Call again\" yazıp ne zaman arayacağını belirtmeyen cevap 1 puan alır.")),
  ("Write a polite sentence that Yusuf can say to the woman in call 2.", "I'm sorry, I have the wrong number. / Sorry to disturb you.", 2, (1, "Özür dileyip nedenini söylemeyen ya da tersini yapan cevap 1 puan alır."))],
  uyaran="belge", gorsel_islev="Yusuf'un her aramada duyduğu söz yalnız kayıttadır.",
  g=lambda y: K8.tablo(y, "Call notes", ["Call", "Time", "What Yusuf hears"], [["1", "17.50", "The number that you called is engaged."], ["2", "17.55", "Cake shop? No, dear. This is a house."], ["3", "18.05", "Sweet Cakes is closed now. We open at 9 a.m."]], ilk_gen=0.12, renk="turuncu", H=700)),
}

# ---- Düzeltme turu (kör çözüm kusurları) ----
def _konusan(ad, poz="on_duz", ikon=None):   # telefon görüşmesi paneli: göğüsten yukarı kişi, köşede telefon simgesi
    kd = poz == "yan_telefon"
    return lambda x, y, w, h: (F.K.kisi(ad, poz, x + w / 2, y + h * (1.85 if kd else 2.25), h * (1.75 if kd else 2.15), ayna=False)
        + ("" if kd else F.nesne_ikon("akilli_telefon", x + 75, y + 75, 80, "#FFFFFF")) + (F.K.ikon(ikon)(x + w - 110, y + h - 90, 140) if ikon else ""))
T[4].update(gorsel_islev="Annenin yanıtı yalnız görüşmenin ikinci resmindedir.", uyaran="resim",
  g=lambda y: F.paneller(y, [_konusan("ali", "yan_telefon"), _konusan("anne")], sutun=2, alt_yazilar=["Ali: Hello, this is Ali. Is Elif at home?", "Elif's mother: Sorry, she's out. Can I take a message?"], H=470, boy=38))
