from kit6 import *

# ---------------- ENG.6.1 Dinleme (L1–L4) · 20 test
Q("L1", "K2 En uygun", "kolay",
  "Ali and Zeynep are walking to the school door. Look at the clock and the bell.\n\n**What does the teacher most probably say to them?**",
  "Hurry up! The bell rings at half past eight.",
  [("Good night! See you tomorrow.", "Sabah sahnesi; vedalaşma kalıbı bağlama uymaz."),
   ("It's lunch time. Let's go to the canteen.", "Saat 8.30, öğle 12.30 değil."),
   ("School finishes at four o'clock.", "Okula girişte çıkış saati söylenmez; saatle çelişir.")],
  "Resimdeki saat ve zil, konuşmanın konusunu (okula giriş) belirler.", "Saat 8.30, zil, öğretmen kapıda.", "Uygun söz: zilin 8.30'da çaldığını hatırlatan uyarı.",
  g=TB("ING6_T1L_G01"), tarif="Okul bahçesi, zil, saat 8.30; öğretmen kapıda.", beceri="dinleme öncesi bağlam tahmini")

Q("L2", "K8 Boşluk doldurma", "kolay",
  "Listen to the teacher. She is giving tasks to Ali and Elif.\n\n**Which of the following completes the conversation?**",
  "Can you water the plants, please?",
  [("Can you sweep the floor, please?", "Bu görev Ali'ye verildi; Elif'in yanında saksı ve sulama kabı var."),
   ("Where is the canteen?", "Görev verme işlevi yok."),
   ("What time is it?", "Saat sorma; Elif'in cevabıyla bağlantısız.")],
  "Kişinin yanındaki nesne verilen görevi gösterir.", "Ali: süpürge; Elif: saksı, sulama kabı. Elif: 'Sure, I love flowers.'", "Elif'e bitki sulama görevi verilir.",
  g=TB("ING6_T1L_G02", ["Ali, can you sweep the floor, please?", "Elif, ______"]), tarif="Öğretmen görev dağıtıyor; balonlarda yönerge, ikincisinde boşluk.", beceri="görev verme ifadesini ayırt etme",
  metin="Elif: Sure, I love flowers!")

Q("L2", "K1 Öncüllü", "orta",
  "Mr Demir is reading the class task chart aloud. Look at the chart.\n\n**I.** Ali sweeps the floor and gives out the books.\n**II.** Zeynep only waters the plants.\n**III.** Emre and Defne both water the plants.\n\n**Which of the sentences above are correct according to the chart?**",
  "I and II",
  [("Only I", "II de doğru; Zeynep'in satırında yalnız sulama tikli."),
   ("I and III", "Emre'nin satırında sulama çarpılı."),
   ("I, II and III", "III yanlış; Emre bitki sulamıyor.")],
  "Tablo satır satır okunur; tik = görev var.", "Ali: süpürge ✓, kitap ✓; Zeynep: sulama ✓; Emre: çöp ✓, kitap ✓; Defne: süpürge ✓, sulama ✓.", "I ve II doğru.",
  g=TBX("ING6_T1L_G03", ogeler=[kutu(0.04 + 0.184 * 0.5, 0.04 + (r + 1.5) * 0.184 - 0.03, 0.184 * 0.47, 0.06, a, kalin=True, maks=30) for r, a in enumerate(["Ali", "Zeynep", "Emre", "Defne"])],
      ek_ham=[lambda W, H: "".join(K.rect(0.04 * W + 5, (0.04 + (r + 1) * 0.184) * H + 4, 0.184 * W - 10, 0.184 * H - 8, "#FFFFFF", sw=0.01) + K.ikon(k + "_on_duz")((0.04 + 0.184 * 0.27) * W, (0.04 + (r + 1.5) * 0.184) * H, 0.13 * H) for r, k in enumerate(["ali", "zeynep", "emre", "defne"]))]), uyaran="tablo", tarif="4 öğrenci × 4 görev tik/çarpı çizelgesi.", beceri="dinlenen bilgiyi tabloyla doğrulama")

Q("L3", "K7 Sıralama", "orta",
  "Emre is talking about his school day. Look at his day.\n\nEmre: \"I get on the school bus at ______. The bell rings at half past eight. I have lunch at half past twelve. At three o'clock I read a book in the library and at four I play football.\"\n\n**Which time completes Emre's sentence?**",
  "half past seven",
  [("half past eight", "Bu saat zilin saati."),
   ("seven o'clock", "Servis saatinde yelkovan 6'da; 7.30."),
   ("half past twelve", "Öğle yemeği saati.")],
  "Şeritteki ilk saat ve ikon (servis) eşleşir.", "Şerit: 7.30 servis, 8.30 zil, 12.30 sandviç, 3.00 kitap, 4.00 top.", "Servis saati 7.30 = half past seven.",
  g=TB("ING6_T1L_G04"), tarif="Emre'nin günü: 5 analog saat ve etkinlik ikonları.", beceri="ayrıntı dinleme (saat)")

Q("L3", "K10 Bağlam", "kolay",
  "Listen to Defne. She is at school with her friends and teachers.\n\nDefne: \"Today is a very special day for our country. We are wearing red and white. There are flags everywhere and we are singing songs in the schoolyard.\"\n\n**Which day is Defne talking about?**",
  "Republic Day – 29th October",
  [("Teachers' Day – 24th November", "Öğretmenler Günü'nde bayrak ve kırmızı-beyaz kıyafet öne çıkmaz."),
   ("New Year's Day – 1st January", "Okulda bayraklı tören; millî gün."),
   ("Mother's Day – May", "Ülke için özel gün değil.")],
  "'special day for our country' + bayraklar millî bayramı gösterir.", "Bahçede bayraklar, bayrak dizileri, öğrenciler.", "Cumhuriyet Bayramı.",
  g=TB("ING6_T1L_G05"), tarif="29 Ekim kutlaması, büyük bayrak, öğrenciler.", beceri="ana fikir dinleme (millî gün)")

Q("L2", "K6 Eşleştirme", "orta",
  "Elif and her mum are texting. Look at the messages.\n\n**Which of the following is Elif's reply in the second message?**",
  "I'm in the library. I'm helping the librarian.",
  [("Yes, I'm going to the cinema tonight.", "Annenin sorusu 'Where are you?'; yer cevabı gerekir."),
   ("I'm fine, thanks. And you?", "Hal hatır sorusu yok."),
   ("At four o'clock, Mum.", "Saat değil yer soruluyor.")],
  "Mesajlaşmada yanıt bir önceki soruyla uyumlu olur.", "1: Where are you, Elif? 3: OK. Come home at five.", "Yer bildiren cevap: kütüphanedeyim.",
  g=TB("ING6_T1L_G06", ["Where are you, Elif? It's late!", "______", "OK! Come home at five, please."]), tarif="Anne-Elif yazışması, orta mesaj boş.", beceri="soru-cevap uyumu")

Q("L3", "Görsel seçenek", "orta",
  "Can is talking to his friend on the phone.\n\nCan: \"My classmates play football at break time but I don't. I'm the plant monitor this week. I take the watering can and give water to the flowers in our classroom.\"\n\n**Which picture shows Can at break time?**",
  "A",
  [("B", "Kütüphanede kitap okumak Can'ın anlattığı iş değil."),
   ("C", "Can teneffüste futbol oynamadığını söylüyor."),
   ("A and C", "C konuşmada açıkça reddediliyor.")],
  "Olumsuz cümle (I don't) çeldiriciyi eler; görev ayrıntısı doğru resmi seçtirir.", "Paneller: A sulama, B kütüphane, C futbol.", "Can bitki suluyor → A.",
  g=TB("ING6_T1L_G07", ["A", "B", "C"]), tarif="3 panel: Can bitki suluyor / kütüphanede okuyor / bahçede top.", beceri="ayrıntıdan resim seçme")

Q("L3", "K9 Doğru/Yanlış", "orta",
  "Emre and Defne are in the canteen. Listen to them.\n\nEmre: \"I'm so hungry! What time is it?\"\nDefne: \"It's half past twelve. We have thirty minutes for lunch.\"\n\n**Which of the following is <u>NOT</u> correct?**",
  "They are in the canteen before school starts.",
  [("It is lunch time.", "Doğru; saat 12.30, yemek arası."),
   ("Emre wants to eat something.", "Doğru; 'I'm so hungry'."),
   ("The lunch break is thirty minutes.", "Doğru; Defne söylüyor.")],
  "Olumsuz kökte metin + resimle çelişen yargı aranır.", "Saat 12.30; kantin sırası.", "Okul başlamadan önce değil, öğle arası.",
  g=TB("ING6_T1L_G08", ["What time is it?"]), kt="olumsuz", tarif="Kantinde saat 12.30, Emre ve Defne sırada.", beceri="ayrıntı doğrulama")

Q("L1", "K2 En uygun", "kolay",
  "Zeynep is walking to the school bus. Look at the clock in the corner.\n\n**What does Zeynep say?**",
  "I get on the school bus at half past seven every morning.",
  [("I go to bed at half past seven.", "Sabah ve servis bağlamıyla çelişir."),
   ("I have lunch at seven o'clock.", "Servis sahnesi; öğle yemeği değil."),
   ("I walk to school at half past eight.", "Saat 7.30 ve servis gösteriliyor.")],
  "Saat + nesne (servis) birlikte okunur.", "Köşe saat 7.30, servis aracı.", "Servise 7.30'da biner.",
  g=TB("ING6_T1L_G09"), tarif="Sabah servisi, köşede saat 7.30.", beceri="bağlamdan ifade tahmini")

Q("L3", "K2 En uygun", "kolay",
  "Defne is giving a present to her teacher.\n\n**Which of the following completes the conversation?**",
  "Happy Teachers' Day! This is for you.",
  [("Happy New Year! See you next year.", "Konfeti olsa da gün Öğretmenler Günü; yılbaşı değil."),
   ("Congratulations on your new house!", "Bağlamla ilgisiz."),
   ("Excuse me, can I go out?", "İzin isteme; hediye vermeyle ilgisiz.")],
  "Hediye + öğretmene teşekkür = Öğretmenler Günü kutlaması.", "Öğretmen: 'Oh, thank you so much, Defne!'", "Kutlama ve hediye sunma ifadesi.",
  g=TB("ING6_T1L_G10", ["______", "Oh, thank you so much, Defne!"]), tarif="Defne öğretmene hediye veriyor, konfeti.", beceri="kutlama ifadesi")

Q("L4", "Grafikli", "zor",
  "The class voted for the class president. Mr Demir announces: \"The winner got more than ten votes. The second student got seven votes.\"\n\n**According to the graph and the announcement, which is correct?**",
  "Elif is the class president and Ali is second.",
  [("Ali is the class president and Can is second.", "Ali 7 oyla ikinci."),
   ("Can is the class president and Elif is second.", "Can en az oyu (5) aldı."),
   ("Elif and Ali got the same number of votes.", "12 ≠ 7.")],
  "Grafikteki çubuk değerleri duyurudaki sayılarla eşlenir.", "Ali 7, Elif 12, Can 5 oy.", "10'dan fazla = Elif; 7 = Ali.",
  g=CUBUK([7, 12, 5], ["ali_on_duz", "elif_on_duz", "can_on_duz"], 14, 7, adlar=["Ali", "Elif", "Can"], baslik="Class President Vote"), uyaran="grafik", tarif="Üç aday portresi, oy çubukları 7–12–5.", beceri="dinlenen sayıyı grafikle eşleme")

Q("L2", "K6 Eşleştirme", "orta",
  "Mr Demir says: \"Elif waters the plants. Can sweeps the floor. Emre puts the rubbish in the bin. Zeynep gives out the books.\"\n\n**Which pictures show Can's and Emre's tasks?**",
  "II and III",
  [("I and II", "I Elif'in görevi (sulama)."),
   ("I and IV", "IV Zeynep'in kitap görevi."),
   ("III and IV", "IV Can'ın değil Zeynep'in görevi.")],
  "Her kişi kendi görev nesnesiyle eşleşir.", "I sulama, II süpürme, III çöp, IV kitap.", "Can → II, Emre → III.",
  g=SC(dict(tur="panel", sutun=2, satir=2, paneller=[GOREV("sula", "elif"), GOREV("supur", "can"), GOREV("cop", "emre", "ap_okul_bahce"), GOREV("kitap", "zeynep", alici="ali")]), [bant(2, 2, 0.12, ["I", "II", "III", "IV"])]), tarif="4 panel: sulama, süpürme, çöp, kitap.", beceri="kişi ↔ görev eşleme")

Q("L3", "K8 Boşluk doldurma", "orta",
  "Ali is in the school library. Zeynep is the library monitor today.\n\n**Which of the following completes Zeynep's answer?**",
  "Sure. Please bring it back on Friday.",
  [("No, the canteen is closed.", "Kütüphane bağlamı; kantin sorulmadı."),
   ("I water the plants on Monday.", "Soruya cevap değil."),
   ("It's half past ten.", "Saat sorulmadı.")],
  "Kütüphane görevlisi ödünç verme isteğine cevap verir.", "Ali: 'Can I borrow this book, please?'", "Kabul + iade günü.",
  g=TB("ING6_T1L_G13", ["Can I borrow this book, please?", "______"]), tarif="Zeynep kütüphane masasında, Ali kitap istiyor.", beceri="rol ve görev dinleme")

Q("L4", "K1 Öncüllü", "zor",
  "Elif is talking about her calendar.\n\nElif: \"In October, I have a chess tournament on the 10th and we celebrate Republic Day on the 29th. In November, I play the guitar in a concert, and we give presents to our teachers on the 24th.\"\n\n**I.** The flag is on 29th October.\n**II.** The guitar concert is in October.\n**III.** The present is on 24th November.\n\n**Which of the sentences above are correct?**",
  "I and III",
  [("Only I", "III de doğru."),
   ("I and II", "Gitar konseri Kasım'da."),
   ("II and III", "II yanlış.")],
  "Takvimdeki ikon ve dinlenen tarih birlikte doğrulanır.", "Ekim: satranç 10, bayrak 29; Kasım: gitar, hediye 24.", "I ve III doğru.",
  g=TABLO(["Month", "Week 1", "Week 2", "Week 3", "Week 4"], [["October", "", "!satranc:10th", "", "!turk_bayragi:29th"], ["November", "", "!gitar:15th", "", "!hediye_kutusu:24th"]], punto=40), uyaran="tablo", tarif="Ekim-Kasım takvim şeridi; bayrak, hediye, satranç, gitar.", beceri="takvim ve tarih dinleme")

Q("L1", "K13 Çıkarım", "orta",
  "Ali is at home in the evening. Look at his thought bubble.\n\n**What is Ali probably thinking?**",
  "I must get up at seven tomorrow. The school bus comes early.",
  [("I want to watch a film until midnight.", "Düşüncede saat 7 ve servis var; geç yatma değil."),
   ("I play football at the weekend.", "Düşünce balonunda top yok."),
   ("Today is Republic Day.", "Bayrak ya da kutlama yok.")],
  "Düşünce balonundaki ikonlar (saat 7, servis) çıkarımın dayanağıdır.", "Düşünce: saat 7, okul servisi.", "Yarın erken kalkacak.",
  g=TB("ING6_T1L_G15"), tarif="Ali masada; düşüncede saat 7 ve servis.", beceri="resimden çıkarım")

Q("L3", "Uzun şıklı", "zor",
  "Listen to the school announcement.\n\n\"Good morning, students! This week, 6A is responsible for the school garden. On Monday and Wednesday, they water the trees. On Friday, they collect the rubbish. 6B helps in the library every Tuesday and Thursday.\"\n\n**Which of the following is correct according to the announcement?**",
  "Students in 6A collect the rubbish in the garden on Friday.",
  [("Students in 6B water the trees on Monday and Wednesday.", "Bu görev 6A'nın; 6B kütüphanede."),
   ("Students in 6A help in the library every Tuesday and Thursday.", "Kütüphane görevi 6B'nin."),
   ("Students in 6B collect the rubbish in the school garden every day.", "6B çöp toplamıyor; 'her gün' de yok.")],
  "Duyuruda sınıf-gün-görev üçlüsü birlikte izlenir.", "6A: Pzt/Çar ağaç sulama, Cuma çöp; 6B: Salı/Perş kütüphane.", "6A Cuma çöp toplar.",
  uzun=True, uyaran="metin", beceri="duyurudan ayrıntı")

Q("L4", "K2 En uygun", "zor",
  "Kerem listened to a podcast about school roles. After the podcast, he says: \"I want to be a member of the eco-team. I think a clean school is important.\"\n\n**Which of the following shows Kerem's opinion best?**",
  "Keeping the school clean is everybody's responsibility.",
  [("Chess is the best club at our school.", "Kulüp tercihi; görüşle ilgisiz."),
   ("Our school starts too early in the morning.", "Rutinle ilgili; çevre ekibi değil."),
   ("I don't like working with my friends.", "Ekibe katılmak isteğiyle çelişir.")],
  "Dinleme sonrası görüş, konuşmacının gerekçesiyle tutarlı olmalı.", "'a clean school is important'.", "Temiz okul herkesin sorumluluğu.",
  g=SC(dict(bg="ap_salon", kisiler=[("kerem", "yan_oturan", 0.3, 0.55)], masa=[(0.2, 0.64, 0.45)], nesneler=[("radyo", 0.5, 0.645, 0.12)],
            dusunce=[(0.5, 0.05, 0.44, 0.32, 0.36, 0.4, ["geri_donusum_kutulari", "supurge_cocuk", "cop_torbasi"])])),
  tarif="Kerem masada radyo dinliyor; düşüncede geri dönüşüm kutuları, süpürge, çöp torbası.", beceri="dinleme sonrası görüş bildirme")

Q("L2", "K3 Tablo", "orta",
  "Listen to Can talking about his classmates' roles.\n\nCan: \"Zeynep is the class president. Emre is the recycling monitor. Defne is the board monitor and I am the plant monitor.\"\n\n**Which row in the table is <u>NOT</u> correct?**",
  "Emre – board monitor",
  [("Zeynep – class president", "Doğru; Can böyle söylüyor."),
   ("Defne – board monitor", "Doğru."),
   ("Can – plant monitor", "Doğru.")],
  "Dinlenen rol bilgisi tablo satırlarıyla karşılaştırılır.", "Tablo: Zeynep başkan, Emre tahta, Defne tahta, Can bitki.", "Emre geri dönüşüm sorumlusu; satır yanlış.",
  g=TABLO(["Student", "Role"], [["Zeynep", "class president"], ["Emre", "board monitor"], ["Defne", "board monitor"], ["Can", "plant monitor"]],
          ikon_sutun=["zeynep_on_duz", "emre_on_duz", "defne_on_duz", "can_on_duz"]), uyaran="tablo", kt="olumsuz",
  tarif="Öğrenci-rol tablosu (biri yanlış).", beceri="dinlenen rolü tabloyla karşılaştırma")

Q("L1", "K5 Farklı olan", "kolay",
  "Your teacher says: \"Now, we are going to listen to a video about national days in Türkiye.\"\n\n**Which word do you <u>NOT</u> expect to hear in this video?**",
  "homework",
  [("ceremony", "Millî günlerde tören vardır."),
   ("flag", "Bayrak millî günlerin temel ögesi."),
   ("celebrate", "Kutlama fiili beklenir.")],
  "Dinleme öncesi konu, beklenen sözcükleri belirler.", "Konu: national days.", "'homework' konuyla ilgisiz.",
  kt="olumsuz", uyaran="metin", beceri="dinleme öncesi sözcük tahmini")

Q("L4", "K10 Bağlam", "zor",
  "Listen to Zeynep's voice message to her cousin.\n\n\"Hi Ayşe! Guess what? I'm the class president now! I'm really happy but I'm a bit nervous, too. I must help my teacher and talk to my classmates about their problems. I think it's a big responsibility.\"\n\n**How does Zeynep feel about her new role?**",
  "She is happy and excited, but she is also a little worried.",
  [("She is angry because the job is boring.", "Mutlu olduğunu söylüyor."),
   ("She is sad because she isn't the president.", "Başkan seçildi."),
   ("She is relaxed because she has no duties.", "Görevlerini sayıyor ve gergin.")],
  "Duygu ifadeleri (happy, nervous) birlikte yorumlanır.", "'really happy … a bit nervous'.", "Mutlu ama biraz endişeli.",
  g=SC(dict(bg="ap_yatak_oda", kisiler=[("zeynep", "yan_telefon", 0.35, 0.6)], dusunce=[(0.52, 0.06, 0.4, 0.3, 0.4, 0.35, ["oy_sandigi", "yuz:mutlu", "yuz:uzgun"])])),
  tarif="Zeynep telefonla sesli mesaj gönderiyor; düşüncede oy sandığı, mutlu ve tedirgin yüz.", beceri="duygu ve tutum dinleme", uzun=True)

# ---------------- OYSS (5)
OY("L2", "OYSS (görselli)", "kolay",
   "Look at the pictures. Mr Demir is reading the task list for this week.\n\"Elif waters the plants. Can sweeps the floor. Emre puts the rubbish in the bin. Zeynep gives out the books.\"",
   [P("**Write** the names under the pictures I–IV.", "I Zeynep, II Elif, III Emre, IV Can.", 4, "Her doğru ad 1 puan."),
    P("**Write** one sentence about Zeynep's task.", "Zeynep gives out the books (every day).", 2, "Fiil 3. tekil -s eki eksikse 1 puan.")],
   "Dinlenen görev cümleleri resimlerle eşlenir.", g=SC(dict(tur="panel", sutun=2, satir=2, paneller=[
      GOREV("kitap", "zeynep", "ap_kutuphane", x=0.32, alici="defne"), GOREV("sula", "elif", "ap_okul_bahce", x=0.34), GOREV("cop", "emre", kutu_ad="cop_kutusu_sinif", x=0.33), GOREV("supur", "can", x=0.4)]), [bant(2, 2, 0.12, ["I", "II", "III", "IV"])]), tarif="4 panel: Zeynep kitaplar, Elif saksı, Emre çöp torbası, Can süpürge.", beceri="dinlenen görevi resimle eşleme")

OY("L3", "OYSS (görselli)", "orta",
   "Look at Emre's school day and listen to him.\n\"I get on the school bus at half past seven. The bell rings at half past eight. I have lunch at half past twelve. After school, I read a book at three and I play football at four.\"",
   [P("**Answer:** What time does the bell ring?", "At half past eight (8.30).", 2),
    P("**Answer:** What does Emre do at three o'clock?", "He reads a book (in the library).", 2, "Eylem doğru, özne/fiil eki eksikse 1 puan."),
    P("**Write** two sentences about your school day. Use times.", "I get up at seven. School starts at half past eight.", 4, "Bir doğru cümle 2 puan.")],
   "Saat-etkinlik ilişkisi dinleme metniyle kurulur.", g=SC(dict(_boyut=(1800, 700), ham=[lambda W, H: K.rutin_seridi(W, H, [(7, 30), (8, 30), (12, 30), (3, 0), (4, 0)], ["otobus", "okul_zili", "corba_kase", "kitaplik", "futbol_kale_yan"], renk="#FFF6E8")])), tarif="Emre'nin günü: saatler ve farklı ikonlar.", beceri="ayrıntı dinleme + kişisel aktarım")

OY("L3", "OYSS (görselli)", "orta",
   "Look at the calendar and listen to Elif.\n\"On the 10th of October, I have a chess tournament. On the 29th, we celebrate Republic Day. In November, I play the piano in a concert on the 15th. On the 24th, we celebrate Teachers' Day.\"",
   [P("**Write** the date of Republic Day.", "29th October / the twenty-ninth of October.", 2),
    P("**Write** what Elif does on 15th November.", "She plays the piano in a concert.", 2, "Piyano ya da konser tek başına 1 puan."),
    P("**Write** one thing students do on Teachers' Day.", "They give presents / cards to their teachers.", 2)],
   "Takvim ikonları ve dinlenen tarihler eşlenir.", g=TABLO(["Date", "Event"], [["10th October", "!satranc"], ["29th October", "!bayrak_dizisi"], ["15th November", "!piyano_dik"], ["24th November", "!mektup"]], punto=40), uyaran="tablo", tarif="Tarih-etkinlik tablosu (ikonlu).", beceri="tarih ve etkinlik dinleme")

OY("L4", "OYSS (bağlam)", "zor",
   "Listen to Zeynep's voice message.\n\"Hi Ayşe! I'm the class president now! I'm really happy but a bit nervous. I must help my teacher and listen to my classmates' problems. I think it's a big responsibility.\"",
   [P("**Write** two things Zeynep must do as the class president.", "She must help her teacher. She must listen to her classmates' problems.", 4, "Bir görev doğruysa 2 puan."),
    P("**Write** how Zeynep feels. Give one reason.", "She is happy but nervous because it is a big responsibility.", 3, "Duygu doğru, gerekçe yoksa 1 puan."),
    P("**Write** which school role you want and why (one sentence).", "I want to be the plant monitor because I love flowers.", 3, "Rol var, gerekçe yoksa 1 puan.")],
   "Dinlenen mesajdaki görev ve duygu çıkarılır, öğrenci kendine aktarır.", beceri="dinleme sonrası görüş", uyaran="metin")

OY("L1", "OYSS (görselli)", "kolay",
   "Your teacher shows you this picture before a listening activity about school routines.",
   [P("**Write** three words you expect to hear in the listening.", "classroom, teacher, students, clock, lesson, bag (herhangi üçü)", 3, "Her uygun sözcük 1 puan."),
    P("**Write** one question you want to ask about the picture.", "What time is the lesson? / What is the teacher saying?", 2)],
   "Dinleme öncesi resimden konu ve sözcük tahmini yapılır.", g=SC(dict(bg="ap_sinif", kisiler=[("ogrt_e", "yan_gosteren", 0.2, 0.72), ("defne", "yan_duz", 0.6, 0.56, True), ("yusuf", "yan_duz", 0.8, 0.56, True)], nesneler=[("saat_duvar", 0.45, 0.2, 0.16, "merkez"), ("okul_cantasi", 0.7, 0.97, 0.14)])), tarif="Sınıfta öğretmen, öğrenciler, duvar saati.", beceri="dinlemeye hazırlık")
