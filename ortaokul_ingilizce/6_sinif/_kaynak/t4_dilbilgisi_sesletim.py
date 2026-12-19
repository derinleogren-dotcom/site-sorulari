from t4_ortak import *
# G1: present simple (job routines), What does…do?, Where does…work?, frequency adverbs; P1: -s/-es sesleri, soru tonlaması
# 1
Q("G1", "K4 Tamamlama", "kolay", 'Ece is presenting her mother\'s job card in the "Our Families" project:\n\n"My mother ___ in a hospital."\n\n**Which word completes Ece\'s sentence?**', "works",
  [("work", "3. tekil -s."), ("working", "Yardımcı yok."), ("is work", "Yanlış yapı.")],
  "Geniş zamanda 3. tekil -s.", "Kart: anne doktor, City Hospital'da çalışıyor.", "works.", g=KARTLAR([("doktor", "Ece's Mum · Dr Leyla", [("Job:", "doctor"), ("Workplace:", "City Hospital"), ("Working hours:", "8 a.m. – 4 p.m.")], "termometre")], su=1, W=900, H=700, punto=38, renk="#D7F0FF"), tarif="Ece'nin annesinin meslek kartı.", beceri="dil bilgisi",
  surum=2,
  uyaran='belge')
# 2
Q("G1", "K2 Soru", "orta", 'For the "Family Jobs" survey, Ece is filling in Kerem\'s form:\n\nEce: "___ does your father do?"\nKerem: "He\'s a farmer."\n\n**Which word completes Ece\'s survey question?**', "What",
  [("Where", "Yer değil."), ("When", "Zaman değil."), ("Who", "Kişi değil.")],
  "What does … do? = meslek.", "Form: Kerem'in babası çiftçi → meslek sorusu What does … do?", "What.", g=KARTLAR([("ciftci", "Family Jobs Survey · Kerem's father", [("Job:", "farmer"), ("Workplace:", "a farm in Bursa"), ("Animals:", "sheep and cows"), ("Starts work:", "5 a.m.")], "inek")], su=1, W=900, H=760, punto=36, renk="#E2F7D5"), tarif="Aile meslekleri anketi: Kerem'in babası çiftçi.", beceri="soru kalıbı",
  surum=2,
  uyaran='belge')
# 3
Q("G1", "K2 Olumsuz", "orta", 'Defne is writing about her uncle under his photo in the family album:\n\n"My uncle is a cook. He ___ in an office. He works in a restaurant."\n\n**Which words complete Defne\'s sentence correctly?**', "doesn't work",
  [("don't work", "3. tekil."), ("doesn't works", "-s olmaz."), ("not works", "Yardımcı gerekli.")],
  "Olumsuz: doesn't + yalın fiil.", "Amca: restoranda aşçı, ofiste çalışmıyor → doesn't work.", "doesn't work.", g=SAHNE_BALON(dict(bg="ap_mutfak", kisiler=[("baba", "yan_gosteren", 0.35, 0.62)], nesneler=[("sebze_tabak", 0.68, 0.62, 0.14, "merkez")]), [(0.5, 0.04, 0.46, 0.22, 0.42, 0.32, "I cook in a restaurant. I never work in an office!")], ad_etiket=[("Uncle Ahmet", 0.35, 0.96)]), tarif='Restoran mutfağında Ahmet amca; balon: ofiste hiç çalışmıyor.', beceri="olumsuz",
  surum=2,
  uyaran='gorsel')
# 4
Q("G1", "K3 Tablo", "orta", "Mr and Mrs Kaya's children made a table about their parents' weekends.\n\n**Which sentence matches the Kayas' table?**", "Mr Kaya never works on Sundays.",
  [("Mr Kaya always works on Sundays.", "Hiç."), ("Mrs Kaya never works on Saturdays.", "Bazen."), ("Mrs Kaya always works on Sundays.", "Hiç.")],
  "Sıklık zarfları tablodan.", "Mr Kaya Sun: never.", "never.",
  g=TABLO(["", "Saturday", "Sunday"], [["Mr Kaya", "always", "never"], ["Mrs Kaya", "sometimes", "never"]], punto=36, renk="#E1F0FA"), uyaran="tablo", tarif="Hafta sonu çalışma tablosu.", beceri="sıklık zarfı", uzun=True,
  surum=2)
# 5
Q("G1", "K2 Kısa yanıt", "orta", 'Zeynep meets Can\'s sister Aylin at the school gate and asks Can about her:\n\nZeynep: "Does your sister work at a bank?"\nCan: "No, ___. She works at a school."\n\n**Which words complete Can\'s answer?**', "she doesn't",
  [("she isn't", "Does sorusu."), ("she don't", "3. tekil."), ("she not", "Eksik.")],
  "Does…? → No, she doesn't.", "Aylin okulda Matematik öğretmeni; bankada çalışmıyor → No, she doesn't.", "she doesn't.", g=SAHNE_BALON(dict(bg="ap_okul_bahce", kisiler=[("ogrt_k", "on_duz", 0.3, 0.62), ("can", "on_duz", 0.58, 0.64), ("zeynep", "yan_duz", 0.82, 0.64, True)]), [(0.03, 0.04, 0.42, 0.22, 0.28, 0.3, "Hi! I'm Aylin. I teach Maths at this school.")], ad_etiket=[("Aylin", 0.3, 0.96), ("Can", 0.58, 0.96), ("Zeynep", 0.82, 0.96)]), tarif='Okul kapısında Aylin, Can ve Zeynep.', beceri="kısa yanıt",
  surum=2,
  uyaran='gorsel')
# 6
Q("G1", "K1 Öncüllü", "orta",
  "Ms Kaya puts three students' sentences about jobs on the class board.\n\n**Which of the sentences on the board are correct?**", "I and III",
  [("Only II", "doesn't."), ("I and II", "II yanlış."), ("II and III", "II yanlış.")],
  "Geniş zaman doğruluğu.", "I doğru; II 'doesn't' olmalı; III doğru soru.", "I ve III.",
  g=PANO("6B · Our Sentences about Jobs", [("termometre", "I. She works at night.\n(Ece)", "#FFF6B3"), ("fabrika", "II. He don't like his job.\n(Ali)", "#D7F0FF"), ("otobus", "III. Does he drive a bus?\n(Emre)", "#E2F7D5"), ("kalem", "Ms Kaya: Find the correct sentences!", "#FDE2E4")]), tarif='Panoda öğrencilerin üç cümlesi.', beceri="dil bilgisi",
  surum=2,
  uyaran='belge')
# 7
Q("G1", "K7 Sıralama", "orta", "Emre and Zeynep are playing a word-card game. Zeynep must make a question with all of Emre's cards.\n\n**Which question can Zeynep make with the cards?**", "Where does your mother work?",
  [("Where your mother does work?", "Yardımcı başta."), ("Does where your mother work?", "Soru sözcüğü başta."), ("Where does work your mother?", "Özne-fiil.")],
  "Wh- + does + özne + fiil.", 'Kartlar: work, your, does, where, mother, ? → Where does your mother work?', "Doğru soru.", g=ILAN("Emre's Word Cards", "work  ·  your  ·  does\nwhere  ·  mother  ·  ?", sahne=dict(bg="ap_salon", kisiler=[("emre", "yan_konusan", 0.35, 0.62), ("zeynep", "on_duz", 0.7, 0.62)]), renk="#FFF0C9", punto=56, alt="Use all the cards!"), tarif="Emre'nin sözcük kartları ve iki çocuk.", beceri="soru oluşturma", uzun=True,
  surum=2,
  uyaran='belge')
# 8
Q("G1", "K4 Tamamlama", "orta", 'Dr Aydın\'s secretary writes his daily plan on the clinic board:\n\n"Dr Aydın ___ at 8 a.m. and ___ at 5 p.m."\n\n**Which words complete the sentence about Dr Aydın\'s plan?**', "starts work / finishes work",
  [("start work / finish work", "3. tekil."), ("starts work / finish work", "finishes."), ("starting work / finishing work", "Yardımcı yok.")],
  "3. tekil -s/-es.", "08.00 başlar, 17.00 biter.", "starts / finishes.",
  g=TABLO(["Time", "Activity"], [["8 a.m.", "start work"], ["12 p.m.", "lunch"], ["5 p.m.", "finish work"]], punto=36, renk="#D9F0D3"), uyaran="tablo", tarif="Doktorun günlük planı.", beceri="rutin",
  surum=2)
# 9
Q("G1", "K3 Görsel", "orta", "Kerem's class visits the fire station, and a firefighter shows them his equipment.\n\n**Which sentence describes the firefighter's job routine?**", "He puts out fires and helps people.",
  [("He flies planes every day.", "İtfaiyeci."), ("He teaches English.", "İtfaiyeci."), ("He sells vegetables.", "İtfaiyeci.")],
  "Rutin cümlesi.", "İtfaiyeci.", "Yangın söndürür.", g=SC(dict(zemin_renk="#FDECEA", kisiler=[("itfaiye", "yan_gosteren", 0.25, 0.8)], nesneler=[("yangin_sondurucu", 0.6, 0.65, 0.18, "merkez")])), tarif="İtfaiyeci ve yangın tüpü.", beceri="rutin", uzun=True,
  surum=2)
# 10
Q("G1", "K11 Grafik", "orta", '6A students asked their parents, "Do you work at weekends?" and made a chart.\n\n**Which statement is true according to the chart?**', "Most parents never work at weekends.",
  [("Most parents always work at weekends.", "4."), ("Sometimes and always are the same.", "6 ≠ 4."), ("Nobody sometimes works at weekends.", "6.")],
  "Grafik + sıklık zarfı.", "never 14, sometimes 6, always 4.", "never en çok.",
  g=CUBUK([14, 6, 4], ["yatak_yan", "saat_duvar", "bilgisayar"], 16, 8, adlar=["never", "sometimes", "always"], baslik="Do your parents work at weekends?"), uyaran="grafik", tarif="Hafta sonu çalışma grafiği.", beceri="sıklık zarfı",
  surum=2)
# 11
Q("G1", "K2 Soru", "zor", 'Yusuf shows Ece two cards about his parents\' workplaces:\n\nEce: "___ your parents work in the same place?"\nYusuf: "No, they don\'t. My mum works at a bank and my dad works at a factory."\n\n**Which word completes Ece\'s question?**', "Do",
  [("Does", "Çoğul özne."), ("Are", "Fiil var."), ("Is", "Çoğul.")],
  "Çoğul özne → Do.", "İki kart: anne bankada, baba fabrikada; özne 'your parents' çoğul → Do.", "Do.", g=KARTLAR([("anne", "Yusuf's Mum", [("Job:", "bank clerk"), ("Workplace:", "Central Bank")], None), ("baba", "Yusuf's Dad", [("Job:", "engineer"), ("Workplace:", "a car factory")], "fabrika")], W=1600, H=720, punto=36, renk="#FFF3C4"), tarif="Yusuf'un anne ve babasının iş kartları.", beceri="soru kalıbı",
  surum=2,
  uyaran='belge')
# 12
Q("G1", "K2 Sıklık zarfı yeri", "orta", "Can is writing about his dad's mornings in his diary, and he tries four sentences.\n\n**Which of Can's sentences uses the frequency adverb correctly?**", "My dad usually gets up at six.",
  [("My dad gets usually up at six.", "Fiilden önce."), ("Usually my dad get up at six.", "gets."), ("My dad usually get up at six.", "gets.")],
  "Sıklık zarfı fiilden önce.", "usually + gets.", "Doğru cümle.", uyaran="metin", beceri="sıklık zarfı", uzun=True,
  surum=2)
# 13
Q("P1", "K9 Sesletim", "orta", 'Defne\'s grandpa is retired, and she writes about his day:\n\n"He **works** in the garden. He **watches** TV. He **drives** to the market."\n\n**Which verb in Defne\'s text ends with the /ɪz/ sound?**', "watches",
  [("works", "/s/."), ("drives", "/z/."), ("None of them", "watches /ɪz/.")],
  "-s/-es sesletimi.", 'watch + es → /ɪz/; works /s/, drives /z/.', "watches.", g=SERIT([((8, 0), "bahce_ust", "He works in the garden."), ((11, 0), "araba_mavi", "He drives to the market."), ((20, 0), "televizyon", "He watches TV.")], baslik="Grandpa's Day", renk="#E2F7D5"), tarif='Dedenin günü: saatli üç etkinlik şeridi.', beceri="sesletim",
  surum=2,
  uyaran='grafik')
# 14
Q("P1", "K9 Sesletim", "orta", 'In the pronunciation lesson, Ms Kaya writes four groups of verbs on the board.\n\n**In which group do all the verbs end with the /s/ sound?**', "cooks – helps – sits",
  [("teaches – fixes – washes", "/ɪz/."), ("plays – drives – sells", "/z/."), ("cooks – plays – fixes", "Karışık.")],
  "Sessiz sonrası /s/.", "k, p, t → /s/.", "cooks–helps–sits.", uyaran="metin", beceri="sesletim", uzun=True,
  surum=2)
# 15
Q("P1", "K9 Tonlama", "orta", "Defne and Can are visiting a hospital room, and Defne asks Can a question.\n\n**How does Defne's voice usually go at the end of her question?**", "It goes up.",
  [("It goes down.", "Evet/hayır sorusu."), ("It stays the same.", "Yükselir."), ("It stops in the middle.", "İlgisiz.")],
  "Yes/No sorusu yükselen ton.", 'Balon: Does … ? (Yes/No sorusu) → ses sonda yükselir.', "Yükselir.", g=SAHNE_BALON(dict(bg="ap_hastane", kisiler=[("defne", "yan_konusan", 0.32, 0.64), ("can", "yan_duz", 0.68, 0.64, True)]), [(0.04, 0.04, 0.5, 0.22, 0.3, 0.32, "Does your mum work at this hospital?")], ad_etiket=[("Defne", 0.32, 0.96), ("Can", 0.68, 0.96)]), uyaran='gorsel', tarif="Hastane girişinde Defne Can'a Yes/No sorusu soruyor.", beceri="tonlama",
  surum=2)
# 16
Q("P1", "K9 Vurgu", "orta", 'Kerem looks up the word "engineer" in his dictionary. The mark ˈ shows the stressed syllable.\n\n**Where is the stress in "engineer", according to the dictionary entry?**', "en-gi-NEER",
  [("EN-gi-neer", "Son hece."), ("en-GI-neer", "Son hece."), ("No stress", "Vurgu var.")],
  "Sözcük vurgusu.", "Sözlük: ˈ işareti 'nɪə' hecesinden önce → en-gi-NEER.", "en-gi-NEER.", g=BELGE("Kerem's Dictionary", "**engineer** (noun)\n/ˌen.dʒɪˈnɪə/\nen · gi · neer\nA person who designs machines, roads or bridges.\nMy aunt is an engineer. She works at a factory.", ["kitap_acik", "fabrika"], kisi="kerem", renk="#E1F0FA", punto=50), tarif='Sözlük maddesi: engineer, sesletim ve vurgu işareti.', beceri="vurgu",
  surum=2,
  uyaran='belge')
# 17
Q("G1", "K12 Bağlam", "zor", 'Ece is writing about her grandma under a photo from the village:\n\n"My grandma is retired. She ___ work now, but she ___ in the garden every morning."\n\n**Which words complete Ece\'s text?**', "doesn't / works",
  [("don't / works", "3. tekil."), ("doesn't / work", "works."), ("isn't / working", "Geniş zaman.")],
  "Olumsuz + olumlu geniş zaman.", "retired, garden.", "doesn't / works.", g=SC(dict(bg="ap_koy", kisiler=[("nine", "yan_gosteren", 0.36, 0.62)], nesneler=[("cicek_saksi_pembe", 0.6, 0.97, 0.16), ("cicek_saksi_sari", 0.7, 0.97, 0.16), ("cicek_saksi_mor", 0.8, 0.97, 0.16)], ham=[lambda W, H: K.nesne("sulama_kabi", 0.49 * W, 0.5 * H, h=0.11 * H, capa="merkez", aci=28), SU_DAMLASI([(0.555, 0.57), (0.565, 0.62), (0.575, 0.67), (0.585, 0.72), (0.592, 0.77)], r=0.009)])), tarif="Bahçede nine.", beceri="dil bilgisi",
  surum=2)
# 18
Q("G1", "K3 Tablo", "orta", "Ali made a table about his relatives' jobs for his homework.\n\n**Which question and answer match Ali's table?**", "Where does Ali's aunt work? – At a bakery.",
  [("Where does Ali's aunt work? – She's a baker.", "Yer sorusu."), ("What does Ali's aunt do? – At a bakery.", "Meslek sorusu."), ("Where do Ali's aunt work? – At a bakery.", "does.")],
  "Soru-yanıt uyumu.", "aunt: baker, bakery.", "Doğru eşleşme.",
  g=TABLO(["Person", "Job", "Workplace"], [["Ali's aunt", "baker", "bakery"], ["Ali's uncle", "pilot", "airport"]], punto=34, renk="#FFF0C9"), uyaran="tablo", tarif="Meslek tablosu.", beceri="soru-yanıt", uzun=True,
  surum=2)
# 19
Q("P1", "K9 Sesletim", "kolay", "Kerem pins four notes about his family on his bedroom board.\n\n**Which verb in Kerem's notes ends with the /z/ sound?**", "lives",
  [("works", "/s/."), ("washes", "/ɪz/."), ("helps", "/s/.")],
  "-s sesletimi.", 'Notlar: works /s/, washes /ɪz/, lives /z/, helps /s/.', "lives.", g=PANO("Kerem's Family", [("baba_on_duz", "My dad works at a bank.", "#FFF6B3"), ("anne_on_duz", "My mum washes the car on Sundays.", "#D7F0FF"), ("ali_on_duz", "My brother lives in Ankara.", "#E2F7D5"), ("ayse_on_duz", "My sister helps old people.", "#FDE2E4")]), tarif="Kerem'in ailesi hakkındaki dört not.", beceri="sesletim",
  surum=2,
  uyaran='belge')
# 20
Q("G1", "K4 Tamamlama", "orta", 'Ms Kaya shows the class the astronauts\' timetable on the space station. Kerem writes:\n\n"The astronauts ___ experiments in space every day."\n\n**Which word completes Kerem\'s sentence?**', "do",
  [("does", "Çoğul."), ("doing", "Yardımcı yok."), ("is doing", "Çoğul, geniş zaman.")],
  "Çoğul özne + yalın fiil.", 'Çizelge her gün deneyler (9.00) — özne çoğul → do.', "do.", g=SERIT([((7, 0), "astronot:on_duz", "wake up"), ((9, 0), "bilimci:yan_oturan", "experiments"), ((13, 0), "sut_bardak", "lunch"), ((16, 0), "astronot:yan_gosteren", "exercise")], baslik="Space Station · The Astronauts' Day", renk="#D7F0FF"), tarif='Uzay istasyonu: astronotların günlük çizelgesi.', beceri="dil bilgisi",
  surum=2,
  uyaran='grafik')

# ---------------- OYSS
OY("G1", "OYSS (görselli)", "orta", 'Mr Demir is a bus driver, and his daughter made a table about his working day.',
   [P("**Write** two sentences about his routine using the times.", "He starts work at seven. He has lunch at twelve.", 4, "Her doğru cümle 2 puan; -s eksik: 1 puan."),
    P("**Write** a question about where he works.", "Where does he work?", 2)],
   "Rutin.", g=TABLO(["Time", "Mr Demir"], [["7 a.m.", "start work"], ["12 p.m.", "have lunch"], ["4 p.m.", "go home"]], punto=36, renk="#F3EEFB"), uyaran="tablo", tarif="Bay Demir'in günü.", beceri="rutin",
  surum=2)
OY("G1", "OYSS (görselli)", "orta", 'The class visits a science centre, and Zeynep takes a photo of a man at work.',
   [P("**Write** what this person does (job).", "He is a scientist.", 1),
    P("**Write** two sentences about his job routine.", "He works in a laboratory. He does experiments every day.", 4, "Her cümle 2 puan.")],
   "Görselden rutin.", g=SC(dict(bg="ap_lab", masa=[(0.47, 0.64, 0.3)], kisiler=[("bilimci", "yan_oturan", 0.4, 0.62)], nesneler=[("mikroskop", 0.56, 0.645, 0.17), ("kitap_acik", 0.7, 0.645, 0.06)])), tarif="Laboratuvarda oturan bilim insanı.", beceri="rutin",
  surum=2)
OY("P1", "OYSS (bağlam)", "orta", 'In the pronunciation lesson, Ms Kaya gives six verbs: **works, plays, teaches, cooks, lives, fixes**',
   [P("**Write** the /s/ group.", "works, cooks", 2),
    P("**Write** the /z/ group.", "plays, lives", 2),
    P("**Write** the /ɪz/ group.", "teaches, fixes", 2)],
   "Sesletim.", uyaran="metin", beceri="sesletim",
  surum=2)
OY("G1", "OYSS (bağlam)", "orta", "Can's English homework has two mistakes, and his sister wants to help him.",
   [P("**Rewrite**: \"My dad don't work on Fridays.\"", "My dad doesn't work on Fridays.", 2),
    P("**Rewrite**: \"Where your mum works?\"", "Where does your mum work?", 2)],
   "Düzeltme.", uyaran="metin", beceri="dil bilgisi",
  surum=2)
OY("G1", "OYSS (görselli)", "zor", 'Mrs Arslan is a nurse, and her son made a chart about her working days for three weeks.',
   [P("**Write** a sentence with \"always\".", "She always works on Mondays.", 2),
    P("**Write** a sentence with \"never\".", "She never works on Sundays.", 2)],
   "Sıklık.", g=TABLO(["", "Mon", "Wed", "Sat", "Sun"], [["Week 1", "@tik", "@tik", "@carpi", "@carpi"], ["Week 2", "@tik", "@carpi", "@tik", "@carpi"], ["Week 3", "@tik", "@tik", "@carpi", "@carpi"]], punto=32, renk="#FCE4EC"), uyaran="tablo", tarif="Hemşirenin çalışma tablosu.", beceri="sıklık zarfı",
  surum=2)
