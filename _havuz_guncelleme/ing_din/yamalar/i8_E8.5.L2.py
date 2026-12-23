# İngilizce 8 · E8.5.L2
def N(kg, alan, neden, kok, harf, dogru, c, ilke, veri, sonuc, **k):
    return dict(karar="yenile", kurgu=kg, baglam_alani=alan, neden=neden, kok=kok, **sec(harf, dogru, c), ilke=ilke, veri=veri, sonuc=sonuc, **({"gorsel": None} if "g" not in k else {}), **k)
def X(ilke, veri, sonuc, cd=None, **k):
    d = dict(karar="onar", ilke=ilke, veri=veri, sonuc=sonuc, **k)
    if cd: d["celdiriciler"] = cd
    return d
BT = []; BO = []
T = {
1: X("Bir hesaba girmek için kullanıcının bildiği gizli sözcük gerekir.", "'I can't open my e-mails. I forgot my ______ again!'", "Unutulan ve e-postayı açmayı engelleyen şey 'password'dür.",
  **sec("B", "password", [("keyboard", "Bilgisayarla ilgili bildiği bir sözcüğü seçer; klavye unutulup hesap kapanmaz."), ("screen", "'Open' fiilini ekranı açmak diye düşünür."), ("message", "Açılmak istenen şeyi, açmak için gereken şeyle karıştırır.")])),
2: N("KG8", "görüntülü aramada sorun", "dört nesne resminden seçme işi ünitede tekrar ediyor",
  "Elif is on a video call with her grandmother in Kars.\nElif: Grandma, I can hear you very well, but my screen is black. I can't see you!\nThis is what Grandma sees on her tablet.\n\n**What should Grandma turn on?**",
  "C", "the camera", [("the microphone", "Sorunun ses olduğunu sanır; Elif sesi iyi duyuyor, mikrofon da açık."), ("the speaker", "'Hear' sözcüğüne takılır; hoparlör açık görünüyor."), ("the Wi-Fi", "Görüntü yoksa bağlantı yoktur diye düşünür; arama sürüyor.")],
  "Sorun, ekrandaki ayarlarla eşleştirilir: görüntü gelmiyorsa kapalı olan kamera açılır.", "Elif duyuyor ama görmüyor; ekranda yalnız kamera 'off'.", "Büyükanne kamerayı açmalıdır.",
  uyaran="belge", gorsel_islev="Hangi ayarın kapalı olduğu yalnız tablet ekranındadır.",
  g=lambda y: K8.tablo(y, "Video call · Settings", ["", ""], [["Microphone", "ON"], ["Speaker", "ON"], ["Camera", "OFF"], ["Wi-Fi", "ON"]], ilk_gen=0.5, renk="mavi", H=680)),
3: X("'Download' bir dosyayı internetten kendi cihazına almaktır.", "Kerem şarkıları internetten alıp otobüste dinliyor.", "Doğru tanım A'dır.",
  **sec("A", "to copy something from the Internet to your device", [("to send something from your device to the Internet", "'Download' ile tersini anlatan 'upload' sözcüğünü karıştırır."), ("to listen to something on the Internet with a friend", "Cümledeki 'listen' eylemini 'download' sanır."), ("to delete something from your device for more space", "'Down' ekini silmek ya da azaltmak diye yorumlar.")])),
4: X("Sorun, Ali'nin ilk sözünde açıkça söylenir.", "'My Internet connection is so slow today. The video won't load!'", "Ali'nin internet bağlantısı çok yavaştır.",
  **sec("D", "His Internet connection is very slow.", [("His modem is lost, and he can't find it.", "Defne'nin modem önerisini sorunun kendisi sanır."), ("His computer turns off again and again.", "'Turn off … turn on again' önerisini arıza diye anlar."), ("His video is too short for his homework.", "'Won't load' ifadesini videonun uzunluğuyla ilgili sanır.")])),
5: X("Tanımdaki işlev, sözcüğe götürür.", "Birkaç sözcük yazılıyor, birçok web sitesi gösteriliyor.", "Bu iş arama motorunun (search engine) işidir.",
  **sec("C", "search engine", [("e-mail account", "'Type a few words' ifadesini mesaj yazmak sanır."), ("online game", "En çok kullanılan yerin oyun olacağını varsayar, tanıma bakmaz."), ("chat room", "Yazı yazılan bir yer arar, 'shows many websites' bölümünü atlar.")])),
6: N("KG3", "sözcük oyunu cümleleri", "'sandwich' kartı cevabı ele veriyordu",
  "For an IT vocabulary game, Mrs. Er's students write sentences with new words:\nI. I logged in, so I can see my messages now.\nII. I downloaded the map, so I can use it offline.\nIII. I uploaded my video, so my friends can watch it.\nIV. I logged out, so I can answer my e-mails now.\n\n**In which sentences are the words used correctly?**",
  "B", "I, II and III", [("I and IV", "'Log in' ile 'log out' ifadelerini aynı anlamda sanır."), ("II, III and IV", "İndirme ve yüklemeyi bilir, hesaptan çıkınca e-posta yazılamayacağını atlar."), ("I, III and IV", "'Offline' iken indirilmiş haritanın kullanılabileceğini düşünmez.")],
  "Sözcüğün anlamı, 'so' ile gelen sonuçla tutarlı olmalıdır.", "Giriş → mesajları görür; indirme → çevrim dışı kullanır; yükleme → arkadaşları izler; çıkış → e-posta yazamaz.", "IV tutarsızdır; I, II ve III doğrudur."),
7: X("Sözcüğün anlamı, sohbette onunla ne yapıldığından çıkarılır.", "'I left a comment under it.' 'Thanks! I'll read it now.'", "Okunan ve gönderinin altına yazılan şey yorumdur.",
  **sec("D", "a short message that you write under a post", [("a photo that you share after a school trip", "Sohbetteki 'photos' sözcüğüyle yorumu karıştırır."), ("a post that you share on your own page", "'Post' ile 'comment'i aynı şey sanır; yorum gönderinin altındadır."), ("a call that you make to thank a friend", "'Thanks' sözcüğünü görüp teşekkür araması sanır.")])),
8: X("Tanımda verilen her özellik sözcükle eşlenir.", "Kötü bir program; e-postayla bulaşır; dosyalara zarar verir.", "Anlatılan şey 'virus'tür.",
  **sec("A", "a virus", [("an update", "Program olduğunu bulur; güncelleme zarar vermez, iyileştirir."), ("an attachment", "'Through e-mails' ipucuna bakar; ek yalnız virüsü taşıyabilir."), ("a password", "Güvenlik konusunu bulur; şifre dosyaları korur.")])),
9: X("'Upload' bilgisayardaki dosyayı internete göndermektir.", "Ekran: 'Uploading Science Project.pdf … 80% complete.'", "Defne'nin proje dosyası internete gönderiliyor.",
  **sec("C", "Defne is sending her project file to the Internet.", [("Defne is copying a project from the Internet.", "'Upload' ile 'download' yönünü ters çevirir."), ("Defne has finished sending her project file.", "'Complete' sözcüğünü görür, %80 olduğunu atlar."), ("Defne is closing the page with her project.", "'Don't close this page' uyarısındaki 'don't' sözcüğünü atlar.")])),
10: X("Ekrandaki seçeneklerden, yaşanan soruna uygun olan seçilir.", "Ece şifresini hatırlamıyor; sayfanın altında 'Forgot your password?' yazıyor.", "Ece 'Forgot your password?' bağlantısına tıklamalıdır.",
  **sec("D", "the question \"Forgot your password?\"", [("the \"LOG IN\" button under the boxes", "Şifre yazmadan giriş yapılabileceğini sanır."), ("the empty box next to \"Username\"", "Kullanıcı adını yazmanın sorunu çözeceğini düşünür."), ("the empty box next to \"Password\"", "Şifrenin yazılacağı kutuyu seçer; Ece onu bilmiyor.")])),
11: N("KG7", "uçakta kardeş", "'online'ın zıddını ezbere sorma",
  "Defne can't talk to her brother now. She explains the reason to her friend:\n\"He's on a plane, so he can't send or get any messages for four hours. I'll write to him when he lands.\"\n\n**Which word describes Defne's brother now?**",
  "A", "offline", [("online", "Mesajlaşma konusunu bulur, 'can't' olumsuzluğunu atlar."), ("logged in", "Hesabı olan kişinin bağlı olduğunu varsayar."), ("downloaded", "'Lands' (iner) sözcüğünden 'indirmek' anlamına gider.")],
  "'Offline', internete bağlı olmayan kişi ya da cihaz için kullanılır.", "Uçakta; dört saat boyunca mesaj gönderemiyor ve alamıyor.", "Kardeşi şu anda çevrim dışıdır."),
12: N("KG17", "çevrim içi derse katılma", "üç kişilik tik/çarpı tablosu ünitede tekrar ediyor",
  "Emre wants to join an online lesson. He clicked the link that his teacher sent, and he typed his name. Now he sees this page.\n\n**What does Emre need to do now?**",
  "B", "Wait for his teacher to let him in", [("Click the link again and type his name", "Katılamadığını sanıp başa döner; ekran adını almış."), ("Turn on his camera and microphone", "Kapalı kamerayı sorun sanır; not, sonra açılabileceğini söylüyor."), ("Call his teacher and ask for a password", "Giriş için şifre gerektiğini varsayar; ekranda şifre istenmiyor.")],
  "Ekrandaki 'Please wait' ve 'will let you in' ifadeleri sıradaki işi söyler.", "'Your teacher will let you in soon.' Kamera derste açılabilir.", "Emre öğretmeninin onu derse almasını beklemelidir.",
  uyaran="belge", gorsel_islev="Emre'nin hangi aşamada olduğu yalnız ekrandan anlaşılır.",
  g=lambda y: K8.ekran(y, "ENGLISH 8/B · Online lesson", ["Hello, Emre!", "Please wait. Your teacher will let you in soon.", "Camera: off  ·  Microphone: off", "(You can turn them on in the lesson.)"], H=820)),
13: X("Bazı fiiller belli adlarla kullanılır; 'surf' fiili 'the Internet' ile kalıp oluşturur.", "Yağmurlu günlerde evde saatlerce yapılan iş.", "Doğru kalıp 'surf the Internet'tir.",
  **sec("C", "Internet", [("password", "İnternetle ilgili bir ad seçer; şifrede gezinilmez."), ("screen", "Bakılan yeri seçer; 'surf the screen' kalıbı yoktur."), ("message", "'Send' ile kullanılan adı 'surf' ile kullanır.")])),
14: X("'As an attachment' bir dosyanın e-postaya eklenerek gönderilmesidir.", "Kerem ödevini nereye göndereceğini soruyor; öğretmen 'to my e-mail address as an attachment' diyor.", "Attachment, e-postayla gönderilen dosyadır.",
  **sec("A", "a file that you send with an e-mail", [("the name that you write in an e-mail", "E-postadaki konu ya da imza satırıyla karıştırır."), ("the address that you send an e-mail to", "Aynı cümledeki 'e-mail address' ifadesiyle karıştırır."), ("the homework that you write on paper", "'Homework' sözcüğünü bulur, dosyanın e-postaya eklendiğini atlar.")])),
15: N("KG13", "tablette yer açma", "'Ali'nin çevrim içi zamanı' pastası W1'de de var",
  "Ali wants to download a new video program, but this message appears on his tablet. He decides to delete only one group of files.\n\n**Which files should Ali delete?**",
  "D", "the videos", [("the songs", "Boş yere 1 GB ekler: 2 + 1 = 3 GB, 5 GB'a yetmez."), ("the photos", "Boş yere 2 GB ekler: 2 + 2 = 4 GB, bir GB eksik kalır."), ("the games", "En küçük grubu seçer: 2 + 0,5 = 2,5 GB olur.")],
  "Silinecek grup, boş yerle toplanınca programın istediği yere ulaşmalıdır.", "Program 5 GB, boş yer 2 GB; en az 3 GB açılmalı. Videolar 4 GB.", "Tek başına yeterli yer açan grup videolardır.",
  uyaran="tablo", gorsel_islev="Gereken yer ve dosyaların boyutu yalnız ekrandadır.",
  g=lambda y: K8.tablo(y, "Not enough space! You need 5 GB. Free: 2 GB", ["Files", "Size"], [["Songs", "1 GB"], ["Photos", "2 GB"], ["Games", "0.5 GB"], ["Videos", "4 GB"]], ilk_gen=0.5, renk="kirmizi", H=780)),
16: X("'Personal information' bir kişinin kim olduğunu ya da nerede yaşadığını gösteren bilgidir.", "'This game website asks for my home address. I don't want to share my personal information.'", "Yusuf'un kişisel bilgisi ev adresidir.",
  **sec("B", "his home address", [("the website's address", "'Address' sözcüğünü bulur, web adresinin herkese açık olduğunu atlar."), ("the name of the game", "Sitenin sorduğu şeyi değil sitenin adını seçer."), ("the strangers' messages", "'Strangers' sözcüğüne takılır; bilgi Yusuf'a ait olmalıdır.")])),
17: X("'Log out' hesaptan çıkmaktır; ortak bilgisayarda hesabı başkasına açık bırakmamak için yapılır.", "'When you finish using the library computers…' işin sonunda yapılıyor.", "Doğru tanım C'dir.",
  **sec("C", "to leave your account so that others can't use it", [("to open your account so that you can use it", "Zıt anlamlı 'log in' ile karıştırır."), ("to make a new account so that you can join", "'Sign up' ile karıştırır; hesap zaten var."), ("to turn off the computer so that it can rest", "Hesaptan çıkmayı bilgisayarı kapatmak sanır.")])),
18: N("KG9", "çevrim içi mağaza sepeti", "sepet–bisiklet–pasta–radyo resimleri; üçü ilgisiz",
  "Mrs. Aksoy is shopping online for her daughter. She shows her husband the page and says, \"The shoes are in my shopping cart.\"\n\n**What hasn't Mrs. Aksoy done yet?**",
  "A", "She hasn't paid for the shoes.", [("She hasn't logged in to the shop.", "Sayfanın üstündeki 'Hello, Sevgi Aksoy' satırını görmez."), ("She hasn't chosen the size.", "Ürün satırındaki 36 numarayı okumaz."), ("She hasn't written her address.", "Teslimat satırındaki adresin yazılı olduğunu atlar.")],
  "'Shopping cart' seçilen ama henüz ödenmeyen ürünlerin listesidir.", "Giriş yapılmış, numara seçilmiş, adres yazılmış; 'PAY NOW' düğmesi bekliyor.", "Yapılmayan tek iş ödemedir.",
  uyaran="belge", gorsel_islev="Hangi adımların tamamlandığı yalnız sepet sayfasındadır.",
  g=lambda y: K8.tablo(y, "Hello, Sevgi Aksoy!  ·  Your shopping cart (1)", ["", ""], [["Product", "Blue shoes, size 36"], ["Price", "950 TL"], ["Send to", "Lale Street 8, Bursa"], ["Next step", "[ PAY NOW ]"]], ilk_gen=0.34, renk="turuncu", H=740)),
19: X("Bilinmeyen sözcük, cümlenin öncesi ve sonrası karşılaştırılarak çözülür.", "Bilgisayar yavaştı; 'update' yüklendi; şimdi daha hızlı ve daha güvenli.", "Update, programı iyileştiren yeni sürümdür.",
  **sec("D", "a new version of a program that makes it better", [("a new part that you buy and put in a computer", "'Installed' fiilini parça takmak diye anlar."), ("a bad program that makes a computer slower", "'Slow' sözcüğünü update'in sonucu sanır; önceki durumdur."), ("a person who comes home and repairs computers", "İyileşmeyi tamirciye bağlar; 'installed' bir programla ilgilidir.")])),
20: X("'Offline' internete bağlı olmamaktır; nedeni de mesajda verilir.", "'I was offline all day. There's no Wi-Fi in my grandma's village.'", "Elif bütün gün internete bağlı değildi.",
  **sec("B", "She wasn't connected to the Internet all day.", [("She left her phone at home on Saturday.", "Yanıtsız mesajları telefonun yanında olmamasına bağlar."), ("She was too tired after the visit to answer.", "Köye gidişi yorgunlukla ilişkilendirir; mesajda böyle bir neden yok."), ("She didn't want to use Wi-Fi in the village.", "'There's no Wi-Fi' ifadesini isteğe bağlı bir seçim sanır.")])),
}
O = {
1: dict(karar="onar", kurgu="KG3", parts=[
  ("Write TWO things that Emre does online. Use the Internet verbs in his speech.", "He logs in with his password. / He downloads his homework.", 2, (1, "İki işten yalnız birini doğru yazan cevap 1 puan alır.")),
  ("Explain the meaning of 'download' in your own words.", "To copy a file from the Internet to your computer.", 3, (1, "\"To take\" gibi internetten bilgisayara alındığını belirtmeyen cevap 1 puan alır.")),
  ("Emre uses a computer at the library. Write what he must do when he finishes, and explain why.", "He must log out because other people can use his account.", 3, (1, "\"Log out\" yazıp nedenini açıklamayan cevap 1 puan alır."))]),
2: dict(karar="onar", kurgu="KG7", parts=[
  ("Write the correct word for each definition (1–4).", "1. offline / 2. attachment / 3. upload / 4. search engine", 4, (2, "Dört sözcükten iki ya da üçünü doğru eşleyen cevap 2 puan alır.")),
  ("Write ONE sentence with 'attachment' and ONE sentence with 'search engine'.", "I sent my homework as an attachment. / I use a search engine to find information for my project.", 4, (2, "Sözcüklerden yalnız birini anlamlı bir cümlede kullanan cevap 2 puan alır."))]),
3: dict(karar="onar", kurgu="KG15", parts=[
  ("Write the labels for bars I and II.", "I: slow connection / II: forgetting passwords", 2, (1, "İki etiketten yalnız birini doğru yazan cevap 1 puan alır.")),
  ("Suggest ONE solution for the problem in bar II. Explain how it helps.", "Write your passwords in a notebook at home, so you can check them when you forget.", 3, (1, "Çözüm yazıp nasıl yardım ettiğini açıklamayan cevap 1 puan alır.")),
  ("Calculate how many more students have a slow connection than a virus.", "14 − 5 = 9 more students.", 2, (1, "İki sayıyı doğru okuyup farkı yanlış bulan cevap 1 puan alır."))]),
4: dict(karar="onar", kurgu="KG3", parts=[
  ("Explain the words 'offline' and 'post' in the messages.", "Offline: not connected to the Internet. Post: something that you share online.", 4, (2, "Sözcüklerden yalnız birini doğru açıklayan cevap 2 puan alır.")),
  ("Write Defne's answer to Can's last message.", "Sure! I'll look at it and write a comment now.", 2, (1, "\"Yes\" yazıp ne yapacağını söylemeyen cevap 1 puan alır.")),
  ("Write a kind and useful comment for Can's post about the project.", "Great job, Can! The photos are clear. You can add the date too.", 2, (1, "\"Nice\" gibi projeye bağlanmayan tek sözcük yazan cevap 1 puan alır."))]),
5: dict(karar="yenile", kurgu="KG3", baglam_alani="büyükannenin ekran mesajları", neden="tablet–kamera–sepet eşleştirmesi L1 ve SI2'de de aynı",
  kok="Yusuf's grandmother has a new computer. When she sees a message that she doesn't understand, she writes it in her notebook and asks Yusuf.",
  parts=[
  ("Explain message 1 and message 2 to Grandma in simple words.", "Message 1: Your Internet is weak / not strong now. Message 2: The file is on your computer now.", 4, (2, "Mesajlardan yalnız birini doğru açıklayan cevap 2 puan alır.")),
  ("Grandma's password is \"1234\". Write what message 3 wants her to do, and suggest a better password.", "It wants her to change her password. A better one is \"Rose1952garden\". (Harf ve rakam içeren daha uzun her örnek kabul edilir.)", 3, (1, "Şifrenin değişeceğini yazıp örnek vermeyen cevap 1 puan alır."))],
  uyaran="belge", gorsel_islev="Açıklanacak mesajlar yalnız büyükannenin defterindedir.",
  g=lambda y: K8.sayfa(y, "Ask Yusuf!", "1. \"Your connection is weak.\"\n2. \"Download complete.\"\n3. \"Your password isn't strong enough. Please choose a new one.\"", tur="gunluk")),
}

# ---- Düzeltme turu (kör çözüm kusurları) ----
def _konusan(ad, poz="on_duz", ikon=None):   # telefon görüşmesi paneli: göğüsten yukarı kişi, köşede telefon simgesi
    kd = poz == "yan_telefon"
    return lambda x, y, w, h: (F.K.kisi(ad, poz, x + w / 2, y + h * (1.85 if kd else 2.25), h * (1.75 if kd else 2.15), ayna=False)
        + ("" if kd else F.nesne_ikon("akilli_telefon", x + 75, y + 75, 80, "#FFFFFF")) + (F.K.ikon(ikon)(x + w - 110, y + h - 90, 140) if ikon else ""))
def _yukleme(yol):   # dosya yükleme penceresi
    s, Y = [], F.Yazi(); W, H = 1600, 640
    s += [F.rect(0, 0, W, H, "#E9EDF1", sw=0.01), F.rect(120, 40, W - 240, H - 80, "#FFFFFF", rx=22, sw=4)]
    F.baslik_bandi(s, Y, 120, 40, W - 240, 90, "My Projects · Library computer 4", "#34507A", boy=38)
    s += [F.K.ikon("bilgisayar")(290, 320, 210), F.rect(460, 300, 900, 50, "#E3E8ED", rx=25, sw=3), F.rect(460, 300, 720, 50, "#6BAA5A", rx=25, sw=3)]
    Y(460, 200, 900, 80, "Uploading 'Science Project.pdf' …", boy=44, kalin=True, dikey="orta"); Y(460, 365, 900, 60, "80% complete", boy=40, dikey="orta")
    Y(180, 480, W - 360, 80, "Please don't close this page.", boy=42, kalin=True, hiza="orta", dikey="orta", renk=(190, 60, 50))
    return F.ciz(yol, H, s, Y)
T[1].update(kok="Can wants to check his e-mails, but there is a problem. One word is missing in his speech bubble.\n\n**Which word completes what Can says in the picture?**", uyaran="resim", gorsel_islev="Can'ın sorunu yalnız konuşma balonundadır.",
  g=lambda y: K8.sahne(y, "ap_salon", kisiler=[("can", "on_el_goguste", 0.42, 0.97, 0.6)], balonlar=[(0.06, 0.04, 0.88, 0.18, 0.44, 0.35, "Can: Oh no! I can't open my e-mails. I forgot my ______ again!")]))
T[4].update(kok="On Saturday afternoon, Ali can't watch a video for his homework, so he calls Defne for help. Their phone call is in the pictures.\n\n**What is Ali's problem in the phone call?**")
T[9].update(uyaran="belge", gorsel_islev="Dosyanın durumu yalnız ekrandaki iletidedir.", g=_yukleme)
T[14].update(uyaran="resim", gorsel_islev="Öğretmenin yanıtı yalnız görüşmenin ikinci resmindedir.",
  g=lambda y: F.paneller(y, [_konusan("kerem"), _konusan("ogrt_k")], sutun=2, alt_yazilar=["Kerem: Where should I send my homework?", "Teacher: Send it to my e-mail address as an attachment, please."], H=470, boy=38))
