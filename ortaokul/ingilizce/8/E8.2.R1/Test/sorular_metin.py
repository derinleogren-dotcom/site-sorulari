# E8.2.R1 · 20 soru (gençlerin düzenli etkinlikleri hakkında kısa metinleri anlama).
exec(open("/home/user/ing8/ortak8.py", encoding="utf-8").read())


def serit(n, saatler, ikonlar, bos=None, W=1800, H=650):
    yol = os.path.join(GD, f"{n:02d}"); s = K.Sahne(W, H); s.ekle(K.rutin_seridi(W, H, saatler, ikonlar, bos)); s.kaydet(yol)
    if os.path.exists(yol + ".svg"): os.remove(yol + ".svg")
    return f"{n:02d}.png"


def ilan(n, sp, kx, metin, renk="#FFF7D6"):
    yol = os.path.join(GD, f"{n:02d}"); K.ciz(sp, yol, 1600, 1000)
    if os.path.exists(yol + ".svg"): os.remove(yol + ".svg")
    im = _I.open(yol + ".png").convert("RGB"); W, H = im.size; d = _D.Draw(im)
    x, y, w, h = kx; d.rounded_rectangle([x * W, y * H, (x + w) * W, (y + h) * H], radius=18, fill=renk, outline="#333333", width=5)
    im.save(yol + ".png"); etiketle(yol + ".png", yol + ".png", [kutu(x, y, w, h, metin, maks=40)])
    return f"{n:02d}.png"

T1 = "\"Hi, I'm Burak. I'm fourteen and I live in Trabzon. I'm crazy about football. I train with my team three times a week, on Mondays, Wednesdays and Fridays. At weekends, I usually go to the seaside with my uncle.\""

# 1
Q("Görsel seçenek", "kolay", "resim",
  "Read the text.\n" + T1 + "\n**Which picture shows what Burak usually does at weekends?**",
  "A",
  [("B", "Futbol hafta içi antrenman."), ("C", "Metinde yok."), ("D", "Metinde yok.")],
  "'At weekends' cümlesi aranır.", "Hafta sonu amcasıyla deniz kenarı.", "A.",
  g=lambda n: sahne(n, dict(tur="panel", sutun=4, satir=1, bant=0.14, paneller=[
      dict(bg="ap_sahil", kisiler=[("kerem", "yan_duz", 0.3, 0.9), ("baba", "yan_duz", 0.65, 0.9)]),
      dict(bg="ap_park", kisiler=[("kerem", "yan_kosan", 0.45, 0.9)], nesneler=[("futbol_topu", 0.78, 0.9, 0.1)]),
      dict(bg="ap_salon", kisiler=[("kerem", "yan_oturan", 0.4, 0.9)], nesneler=[("televizyon", 0.78, 0.7, 0.25)]),
      dict(bg="ap_market", kisiler=[("kerem", "yan_duz", 0.4, 0.9)], nesneler=[("alisveris_sepeti", 0.75, 0.9, 0.18)])]), 1800, 700,
                    ogeler=[bant(4, 1, 0.14, ["A", "B", "C", "D"])]),
  cizim="4 panel: deniz, futbol, TV, market.", beceri="metinden bilgi bulma")

# 2
Q("Metin · sıklık", "kolay", "metin",
  "Read the text again.\n" + T1 + "\n**How often does Burak train with his team?**",
  "Three times a week.",
  [("Every day.", "Yalnız üç gün."), ("Once a week.", "Üç gün."), ("Only at weekends.", "Hafta sonu balık.")],
  "Günler sayılır.", "Pzt, Çarş, Cuma.", "Haftada üç.", g=None, beceri="sıklık bilgisi")

# 3
Q("Takvim · metin", "orta", "resim",
  "Read Lale's blog post and look at the planner.\n\"I have a busy week! I have guitar lessons twice a week, on Tuesdays and Thursdays. I go swimming every Saturday. On Sundays, I relax at home.\"\n**Which day is shown WRONG in the planner?**",
  "Friday",
  [("Tuesday", "Gitar; doğru."), ("Thursday", "Gitar; doğru."), ("Saturday", "Yüzme; doğru.")],
  "Metin ile çizelge gün gün karşılaştırılır.", "Planlayıcıda cuma gitar var; metinde yok.", "Cuma.",
  g=lambda n: sahne(n, dict(takvim=(0.05, 0.25, 0.9, 0.45, 7, 1, {(1, 0): "gitar", (3, 0): "gitar", (4, 0): "gitar", (5, 0): "mayo"}),
                            bant=[(0.05, 0.25, 0.9, 0.07)]), ogeler=gunler(0.05, 0.25, 0.9, 0.07)),
  cizim="Lale'nin haftalık planlayıcısı.", beceri="metin-çizelge karşılaştırma")

# 4
Q("Öncüllü", "orta", "metin",
  "\"Nehir is a member of the school's nature club. Every Thursday after school, the club members meet in the garden. They plant trees and water the flowers. Nehir also takes photos of birds and shares them on the school website once a month.\"\nI. The nature club meets once a week.\nII. Nehir shares bird photos every week.\nIII. The club members work in the school garden.\n**Which of the statements above are true?**",
  "I and III",
  [("Only I", "III de doğru."), ("I and II", "Ayda bir paylaşıyor."), ("II and III", "II yanlış.")],
  "Her öncül metinle karşılaştırılır.", "Her perşembe; ayda bir paylaşım.", "I ve III.", g=None, beceri="öncül değerlendirme")

# 5
Q("Grafikli", "orta", "grafik",
  "\"In our class survey, we asked 32 students about their favourite after-school activity. Most of them like playing sports. Painting is the least popular. The same number of students chose music and reading.\"\n**Look at the graph. Which of the following is correct according to the graph and the text?**",
  "Seven students chose reading.",
  [("Twelve students chose music.", "Müzik 7."), ("Painting is more popular than reading.", "Resim en az."), ("Most students chose reading.", "Spor en çok.")],
  "Metin ve grafik birlikte okunur.", "spor 14, müzik 7, kitap 7, resim 4.", "Kitap 7.",
  g=lambda n: grafik_cubuk(f"{n:02d}", [14, 7, 7, 4], ["futbol_topu", "gitar", "kitap_acik", "boya_paleti"], 15, 15, adlar=["sports", "music", "reading", "painting"]),
  cizim="Okul sonrası etkinlik grafiği.", beceri="metin-grafik")

# 6
Q("Rutin şeridi", "orta", "resim",
  "\"Every Saturday, Arda wakes up at eight and goes to the bakery to buy fresh bread. At ten, he cycles to the park with his friends. He has lunch at home at one. In the afternoon, at three, he plays chess with his grandpa.\"\n**Which part of the timeline is NOT correct?**",
  "The picture at ten",
  [("The picture at eight", "8:00 ekmek; doğru."), ("The picture at one", "13:00 yemek; doğru."), ("The picture at three", "15:00 satranç; doğru.")],
  "Her saat-ikon çifti metinle eşlenir.", "Saat 10'da bisiklet yerine kitap var.", "Saat 10.",
  g=lambda n: serit(n, [(8, 0), (10, 0), (1, 0), (3, 0)], ["ekmek", "kitap_acik", "corba_kase", "satranc"]),
  cizim="Arda'nın cumartesi şeridi (10'da hata).", beceri="metin-görsel tutarlılık")

# 7
Q("Ana fikir", "orta", "metin",
  "\"Many teenagers in Türkiye spend their summer holidays in different ways. Some go to summer schools to learn new skills. Others help their families in the fields or in shops. Some of them travel with their parents, and some just relax and sleep a lot!\"\n**What is the text mainly about?**",
  "How teenagers spend their summer holidays",
  [("Why summer schools are important", "Yalnız bir örnek."), ("Teenagers who work in shops", "Yalnız bir örnek."), ("The best places to travel", "Yerlerden söz edilmiyor.")],
  "Ana fikir tüm örnekleri kapsar.", "Dört farklı tatil biçimi.", "Gençlerin yaz tatili.", g=None, beceri="ana fikir")

# 8
Q("Profil · eşleme", "orta", "resim",
  "Read the profiles.\nAyşe: \"I go to the library every day after school. I'm a bookworm!\"\nEmre: \"I practise the guitar for an hour every evening.\"\nDefne: \"I go jogging every morning before school.\"\n**Who is in the picture?**",
  "Defne",
  [("Ayşe", "Kütüphane değil, park; sabah koşu."), ("Emre", "Gitar yok."), ("Ayşe and Emre", "Tek kişi.")],
  "Görseldeki etkinlik profillerle eşlenir.", "Sabah parkta koşan kız.", "Defne.",
  g=lambda n: sahne(n, dict(bg="ap_park", kisiler=[("defne", "yan_kosan", 0.45, 0.9)], nesneler=[("saat_7", 0.85, 0.25, 0.18, "merkez"), ("okul_cantasi", 0.15, 0.92, 0.12)])),
  cizim="Sabah parkta koşan Defne; saat 7.", beceri="profil eşleme")

# 9
Q("Mesaj · çıkarım", "zor", "resim",
  "Read the messages between Elif and her mother.\n**Why will Elif be late today?**",
  "She has an extra rehearsal for the school play.",
  [("She has a football match.", "Maç değil prova."), ("She is going to the cinema with Zeynep.", "Sinema yok."), ("She missed the school bus.", "Söylenmiyor.")],
  "Neden mesajda açıkça yer alır.", "'We have an extra rehearsal for the play today.'", "Prova.",
  g=lambda n: sohbet_genis(n, "elif", "anne", [("sol", "Mum, I'll be home late today. We have an extra rehearsal for the school play."),
                                               ("sag", "OK, dear. What time will you finish?"), ("sol", "At about six. Zeynep's dad can drive us home.")]),
  cizim="Elif–anne mesajları.", beceri="neden bulma")

# 10
Q("Sözcük anlamı", "orta", "metin",
  "\"My cousin Sinan is a real couch potato. He spends hours on the sofa watching series and eating crisps. He rarely goes out.\"\n**What does 'couch potato' mean in the text?**",
  "A person who is lazy and watches a lot of TV",
  [("A person who loves cooking potatoes", "Gerçek anlam değil."), ("A person who does a lot of sport", "Zıt."), ("A person who sells sofas", "İlgisiz.")],
  "Bağlamdan anlam çıkarılır.", "Kanepede saatlerce dizi, nadiren dışarı.", "Tembel, TV düşkünü.", g=None, beceri="bağlamdan anlam")

# 11
Q("Tablo · metin", "orta", "resim",
  "\"Kerem never plays computer games on school days. He reads every evening. He rides his bike only at weekends, and he plays football with his friends.\"\nThe table shows three boys' activities on weekdays (Mon–Fri).\n**Which row belongs to Kerem?**",
  "The first row",
  [("The second row", "Bilgisayar ✓."), ("The third row", "Kitap ✗, bisiklet ✓."), ("None of the rows", "Birinci satır uyuyor.")],
  "Hafta içi: bilgisayar ✗, kitap ✓, bisiklet ✗, futbol ✓.", "Kerem satırı bu bilgiyle aynı.", "Kerem.",
  g=lambda n: tablo(n, ["kerem", "ali", "yusuf"], ["bilgisayar", "kitap_acik", "bisiklet", "futbol_topu"],
                    [["carpi", "tik", "carpi", "tik"], ["tik", "tik", "carpi", "tik"], ["carpi", "carpi", "tik", "tik"]]),
  cizim="3 genç × 4 hafta içi etkinlik.", beceri="metin-tablo eşleme")

# 12
Q("Sahne · doğru bilgi", "kolay", "resim",
  "\"Zehra lives in a village. Every morning she feeds the chickens before school. In the afternoons, she helps her grandma in the garden.\"\n**What is Zehra doing in the picture?**",
  "She is feeding the chickens before school.",
  [("She is helping her grandma in the garden.", "Nine yok; tavuklar var."), ("She is doing her homework.", "Ödev değil."), ("She is coming home from school.", "Saat 7; okul öncesi.")],
  "Görseldeki eylem metinle eşlenir.", "Kız tavukların yanında.", "Okul öncesi tavuk besliyor.",
  g=lambda n: sahne(n, dict(bg="ap_ciftlik", kisiler=[("ayse", "yan_egilmis", 0.4, 0.9)], nesneler=[("tavuk", 0.65, 0.9, 0.15), ("tavuk_civciv", 0.78, 0.92, 0.1), ("saat_7", 0.85, 0.25, 0.15, "merkez")])),
  cizim="Çiftlikte tavuk besleyen kız; saat 7.", beceri="metin-görsel")

# 13
Q("Olumsuz kök", "orta", "metin",
  "\"Hi! I'm Pelin. I go to an art course every Sunday morning. I love drawing animals. I don't like getting up early, but on Sundays I do it happily! After the course, I usually have lunch with my friends.\"\n**Which of the following is NOT true about Pelin?**",
  "She hates going to the art course.",
  [("She goes to the course once a week.", "Her pazar."), ("She likes drawing animals.", "Doğru."), ("She usually eats lunch with friends on Sundays.", "Doğru.")],
  "'happily' kursu sevdiğini gösterir.", "Erken kalkmayı sevmiyor ama pazar mutlu.", "Kurstan nefret etmiyor.", kt="olumsuz", g=None, beceri="olumsuz kök")

# 14
Q("Uzun şıklı · çıkarım", "zor", "metin",
  "\"Can and his twin sister Cansu are very different. Can goes to bed at ten and gets up early to jog. Cansu stays up late to chat with her friends online, so she often misses breakfast. But they both love animals, and every evening they take their dog for a walk together.\"\n**Which of the following can we understand from the text?**",
  "The twins have different sleeping habits but share an evening activity.",
  [("Cansu is healthier than Can because she sleeps more.", "Geç yatıyor; çıkarım desteklenmiyor."),
   ("Can and Cansu never do anything together.", "Akşam köpek gezdiriyorlar."),
   ("Both twins get up early and have breakfast together.", "Cansu kahvaltıyı kaçırıyor.")],
  "Farklar + ortak nokta birlikte.", "Uyku düzeni farklı; köpek gezdirme ortak.", "Doğru çıkarım.", g=None, beceri="çıkarım", uzun=True)

# 15
Q("Ders programı", "orta", "resim",
  "\"Our class has P.E. on Mondays and Fridays. We have music once a week, on Wednesdays. We have art on Tuesdays.\"\n**According to the text and the timetable, which day has music?**",
  "Wednesday",
  [("Monday", "Beden eğitimi."), ("Tuesday", "Resim."), ("Friday", "Beden eğitimi.")],
  "Metin ve tablo birlikte okunur.", "Çarşamba sütununda müzik simgesi.", "Çarşamba.",
  g=lambda n: sahne(n, dict(takvim=(0.05, 0.25, 0.9, 0.45, 5, 1, {(0, 0): "futbol_topu", (1, 0): "boya_paleti", (2, 0): "gitar", (4, 0): "futbol_topu"}),
                            bant=[(0.05, 0.25, 0.9, 0.07)]), ogeler=gunler(0.05, 0.25, 0.9, 0.07, adlar=("Mon", "Tue", "Wed", "Thu", "Fri"))),
  cizim="Haftalık ders programı.", beceri="programdan bilgi")

# 16
Q("Başlık", "orta", "metin",
  "\"Every Saturday, a group of teenagers in İzmir meet at the beach. They collect plastic bottles and bags. Then they take them to the recycling centre. They have been doing this for two years.\"\n**What is the best title for the text?**",
  "Young Beach Cleaners",
  [("A Day at the Recycling Centre", "Ayrıntı."), ("Swimming in İzmir", "Yüzme yok."), ("How to Make Plastic Bags", "İlgisiz.")],
  "Başlık ana fikri yansıtır.", "Gençler her cumartesi plaj temizliyor.", "Genç plaj temizleyicileri.", g=None, beceri="başlık bulma")

# 17
Q("Sahne · çıkarım", "zor", "resim",
  "\"Mert is a volunteer at an animal shelter. He goes there twice a week. He feeds the cats and dogs and cleans their cages. He also takes the dogs for a walk.\"\n**Which question CANNOT be answered from the text?**",
  "What time does Mert go to the shelter?",
  [("How often does Mert go to the shelter?", "Haftada iki."), ("What does Mert do at the shelter?", "Besleme, temizlik, gezdirme."), ("Which animals does Mert feed?", "Kedi ve köpek.")],
  "Metinde saat bilgisi yok.", "Sıklık, iş ve hayvan bilgisi var.", "Saat sorusu yanıtlanamaz.", kt="olumsuz",
  g=lambda n: sahne(n, dict(bg="ap_park", kisiler=[("emre", "yan_yuruyen", 0.4, 0.9)], nesneler=[("kopek", 0.7, 0.92, 0.2), ("kedi", 0.15, 0.92, 0.12)])),
  cizim="Köpek gezdiren gönüllü genç.", beceri="yanıtlanamayan soru")

# 18
Q("Gönderi · amaç", "orta", "metin",
  "Read the notice in the picture.\n**What is the purpose of this text?**",
  "To invite students to a club",
  [("To teach the rules of chess", "Kurallar yok."), ("To complain about a club", "Şikâyet yok."), ("To describe a chess match", "Maç yok.")],
  "Davet dili: 'Join… welcome… Bring…'.", "Kulüp duyurusu.", "Davet.",
  g=lambda n: ilan(n, dict(bg="ap_sinif", nesneler=[("satranc", 0.8, 0.9, 0.2)]), (0.3, 0.12, 0.42, 0.34), "Join our Chess Club! We meet every Wednesday at 3:30 in Room 12. Beginners are welcome. Bring a friend!"), cizim="Sınıf panosunda kulüp duyurusu.", beceri="metin amacı")

# 19
Q("Karşılaştırma", "zor", "metin",
  "\"Ozan: I get up at 6:30, go to school and come home at 4. Then I do my homework.\nIrmak: I get up at 7:30 because my school is near my house. I come home at 3:30 and go to my dance class.\"\n**Which of the following is correct?**",
  "Irmak gets up an hour later than Ozan.",
  [("Ozan comes home earlier than Irmak.", "Ozan 4, Irmak 3:30."), ("Both of them go to a dance class.", "Yalnız Irmak."), ("Ozan's school is near his house.", "Irmak'ın okulu yakın.")],
  "Saatler karşılaştırılır.", "6:30 – 7:30.", "Bir saat geç.",
  g=lambda n: sahne(n, dict(tur="panel", sutun=2, satir=1, bant=0.12, paneller=[dict(bg="ap_yatak_oda", kisiler=[("ali", "yan_duz", 0.4, 0.9)], nesneler=[("saat_6_30", 0.8, 0.3, 0.2, "merkez")]), dict(bg="ap_yatak_oda", kisiler=[("zeynep", "yan_duz", 0.4, 0.9)], nesneler=[("saat_7_30", 0.8, 0.3, 0.2, "merkez")])]), 1600, 800, ogeler=[bant(2, 1, 0.12, ["Ozan", "Irmak"])]), cizim="Ozan 6:30, Irmak 7:30 kalkış.", beceri="iki metni karşılaştırma")

# 20
Q("Sıralama", "orta", "metin",
  "Put the sentences in order to make a short text.\na) Then she has breakfast and catches the school bus at 7:30.\nb) After school, she goes to the basketball court with her team.\nc) Damla's day starts at 6:45 when her alarm rings.\nd) She comes home at 7 p.m., very tired but happy.\n**Which is the correct order?**",
  "c – a – b – d",
  [("a – c – b – d", "'Then' ilk cümle olamaz."), ("c – b – a – d", "Okul sonrası kahvaltıdan önce olamaz."), ("c – a – d – b", "Eve dönüş en sonda.")],
  "Zaman sırası ve bağlaçlar.", "6:45 → 7:30 → okul sonrası → 19:00.", "c – a – b – d.", g=None, beceri="metin sıralama")
