from t4_ortak import *
# G1: present simple (job routines), What does…do?, Where does…work?, frequency adverbs; P1: -s/-es sesleri, soru tonlaması
# 1
Q("G1", "K4 Tamamlama", "kolay", "Look at the picture.\n\n\"My mother ___ in a hospital.\"\n\n**Which word completes the sentence?**", "works",
  [("work", "3. tekil -s."), ("working", "Yardımcı yok."), ("is work", "Yanlış yapı.")],
  "Geniş zamanda 3. tekil -s.", "She → works.", "works.", g=yer("ap_hastane", [("doktor", "on_duz", 0.5, 0.62)]), tarif="Hastanede doktor anne.", beceri="dil bilgisi")
# 2
Q("G1", "K2 Soru", "orta", "A: \"___ does your father do?\"\nB: \"He's a farmer.\"\n\n**Which word completes the question?**", "What",
  [("Where", "Yer değil."), ("When", "Zaman değil."), ("Who", "Kişi değil.")],
  "What does … do? = meslek.", "He's a farmer.", "What.", g=SC(dict(bg="ap_ciftlik", kisiler=[("ciftci", "yan_gosteren", 0.35, 0.62)], nesneler=[("koyun", 0.7, 0.7, 0.16, "merkez")])), tarif="Çiftlikte çiftçi ve koyun.", beceri="soru kalıbı")
# 3
Q("G1", "K2 Olumsuz", "orta", "\"My uncle is a cook. He ___ in an office.\"\n\n**Which completes the sentence correctly?**", "doesn't work",
  [("don't work", "3. tekil."), ("doesn't works", "-s olmaz."), ("not works", "Yardımcı gerekli.")],
  "Olumsuz: doesn't + yalın fiil.", "He doesn't work.", "doesn't work.", g=SC(dict(bg="ap_mutfak", kisiler=[("baba", "yan_gosteren", 0.4, 0.62)])), tarif="Mutfakta aşçı.", beceri="olumsuz")
# 4
Q("G1", "K3 Tablo", "orta", "Look at the table.\n\n**Which sentence is correct?**", "Mr Kaya never works on Sundays.",
  [("Mr Kaya always works on Sundays.", "Hiç."), ("Mrs Kaya never works on Saturdays.", "Bazen."), ("Mrs Kaya always works on Sundays.", "Hiç.")],
  "Sıklık zarfları tablodan.", "Mr Kaya Sun: never.", "never.",
  g=TABLO(["", "Saturday", "Sunday"], [["Mr Kaya", "always", "never"], ["Mrs Kaya", "sometimes", "never"]], punto=36, renk="#E1F0FA"), uyaran="tablo", tarif="Hafta sonu çalışma tablosu.", beceri="sıklık zarfı", uzun=True)
# 5
Q("G1", "K2 Kısa yanıt", "orta", "A: \"Does your sister work at a bank?\"\nB: \"No, ___. She works at a school.\"\n\n**Which completes the answer?**", "she doesn't",
  [("she isn't", "Does sorusu."), ("she don't", "3. tekil."), ("she not", "Eksik.")],
  "Does…? → No, she doesn't.", "Kısa yanıt.", "she doesn't.", g=SC(dict(bg="ap_sinif", kisiler=[("ogrt_k", "on_duz", 0.5, 0.62)])), tarif="Sınıfta öğretmen.", beceri="kısa yanıt")
# 6
Q("G1", "K1 Öncüllü", "orta",
  "**I.** She works at night.\n**II.** He don't like his job.\n**III.** Does he drive a bus?\n\n**Which sentences are correct?**", "I and III",
  [("Only II", "doesn't."), ("I and II", "II yanlış."), ("II and III", "II yanlış.")],
  "Geniş zaman doğruluğu.", "II: doesn't like.", "I ve III.",
  g=SC(dict(bg="ap_sehir", nesneler=[("otobus", 0.5, 0.65, 0.4, "merkez")])), tarif="Şehirde otobüs.", beceri="dil bilgisi")
# 7
Q("G1", "K7 Sıralama", "orta", "Put the words in order: **work / your / does / where / mother / ?**\n\n**Which is correct?**", "Where does your mother work?",
  [("Where your mother does work?", "Yardımcı başta."), ("Does where your mother work?", "Soru sözcüğü başta."), ("Where does work your mother?", "Özne-fiil.")],
  "Wh- + does + özne + fiil.", "Soru düzeni.", "Doğru soru.", g=SC(dict(bg="ap_salon", kisiler=[("emre", "yan_konusan", 0.3, 0.62), ("zeynep", "on_duz", 0.65, 0.62)])), tarif="İki çocuk konuşuyor.", beceri="soru oluşturma", uzun=True)
# 8
Q("G1", "K4 Tamamlama", "orta", "Look at Dr Aydın's daily plan.\n\n\"Dr Aydın ___ at 8 a.m. and ___ at 5 p.m.\"\n\n**Which completes the sentence?**", "starts work / finishes work",
  [("start work / finish work", "3. tekil."), ("starts work / finish work", "finishes."), ("starting work / finishing work", "Yardımcı yok.")],
  "3. tekil -s/-es.", "08.00 başlar, 17.00 biter.", "starts / finishes.",
  g=TABLO(["Time", "Activity"], [["8 a.m.", "start work"], ["12 p.m.", "lunch"], ["5 p.m.", "finish work"]], punto=36, renk="#D9F0D3"), uyaran="tablo", tarif="Doktorun günlük planı.", beceri="rutin")
# 9
Q("G1", "K3 Görsel", "orta", "Look at the picture.\n\n**Which sentence describes his job routine?**", "He puts out fires and helps people.",
  [("He flies planes every day.", "İtfaiyeci."), ("He teaches English.", "İtfaiyeci."), ("He sells vegetables.", "İtfaiyeci.")],
  "Rutin cümlesi.", "İtfaiyeci.", "Yangın söndürür.", g=SC(dict(zemin_renk="#FDECEA", kisiler=[("itfaiye", "yan_gosteren", 0.25, 0.8)], nesneler=[("yangin_sondurucu", 0.6, 0.65, 0.18, "merkez")])), tarif="İtfaiyeci ve yangın tüpü.", beceri="rutin", uzun=True)
# 10
Q("G1", "K11 Grafik", "orta", "Look at the chart about how often parents work at weekends.\n\n**Which sentence is correct?**", "Most parents never work at weekends.",
  [("Most parents always work at weekends.", "4."), ("Sometimes and always are the same.", "6 ≠ 4."), ("Nobody sometimes works at weekends.", "6.")],
  "Grafik + sıklık zarfı.", "never 14, sometimes 6, always 4.", "never en çok.",
  g=CUBUK([14, 6, 4], ["yatak_yan", "saat_duvar", "bilgisayar"], 16, 8, adlar=["never", "sometimes", "always"], baslik="Do your parents work at weekends?"), uyaran="grafik", tarif="Hafta sonu çalışma grafiği.", beceri="sıklık zarfı")
# 11
Q("G1", "K2 Soru", "zor", "A: \"___ your parents work in the same place?\"\nB: \"No, they don't. My mum works at a bank and my dad works at a factory.\"\n\n**Which word completes the question?**", "Do",
  [("Does", "Çoğul özne."), ("Are", "Fiil var."), ("Is", "Çoğul.")],
  "Çoğul özne → Do.", "they don't.", "Do.", g=SC(dict(zemin_renk="#E8EEF5", kisiler=[("anne", "on_duz", 0.2, 0.8), ("baba", "on_duz", 0.8, 0.8)], nesneler=[("fabrika", 0.5, 0.5, 0.3, "merkez")])), tarif="Anne, baba ve fabrika.", beceri="soru kalıbı")
# 12
Q("G1", "K2 Sıklık zarfı yeri", "orta", "**Which sentence is correct?**", "My dad usually gets up at six.",
  [("My dad gets usually up at six.", "Fiilden önce."), ("Usually my dad get up at six.", "gets."), ("My dad usually get up at six.", "gets.")],
  "Sıklık zarfı fiilden önce.", "usually + gets.", "Doğru cümle.", uyaran="metin", beceri="sıklık zarfı", uzun=True)
# 13
Q("P1", "K9 Sesletim", "orta", "Listen to the endings: **works – watches – drives**\n\n**Which word ends with the /ɪz/ sound?**", "watches",
  [("works", "/s/."), ("drives", "/z/."), ("None of them", "watches /ɪz/.")],
  "-s/-es sesletimi.", "ch + es → /ɪz/.", "watches.", g=SC(dict(bg="ap_salon", kisiler=[("dede", "yan_oturan", 0.4, 0.62)], nesneler=[("televizyon", 0.75, 0.5, 0.18, "merkez")])), tarif="Dede televizyon izliyor.", beceri="sesletim")
# 14
Q("P1", "K9 Sesletim", "orta", "**In which group do all the verbs end with the /s/ sound?**", "cooks – helps – sits",
  [("teaches – fixes – washes", "/ɪz/."), ("plays – drives – sells", "/z/."), ("cooks – plays – fixes", "Karışık.")],
  "Sessiz sonrası /s/.", "k, p, t → /s/.", "cooks–helps–sits.", uyaran="metin", beceri="sesletim", uzun=True)
# 15
Q("P1", "K9 Tonlama", "orta", "A: \"Does your mum work at the hospital?\"\n\n**How does the voice usually go at the end of this question?**", "It goes up.",
  [("It goes down.", "Evet/hayır sorusu."), ("It stays the same.", "Yükselir."), ("It stops in the middle.", "İlgisiz.")],
  "Yes/No sorusu yükselen ton.", "Does…?", "Yükselir.", g=SOHBET("defne", "can", [("sol", "Does your mum work at the hospital?"), ("sag", "Yes, she does.")]), uyaran="metin", tarif="Defne-Can sohbet.", beceri="tonlama")
# 16
Q("P1", "K9 Vurgu", "orta", "**Where is the stress in the word \"engineer\"?**", "en-gi-NEER",
  [("EN-gi-neer", "Son hece."), ("en-GI-neer", "Son hece."), ("No stress", "Vurgu var.")],
  "Sözcük vurgusu.", "-eer vurgulu.", "en-gi-NEER.", g=SC(dict(zemin_renk="#E8EEF5", kisiler=[("isci", "on_duz", 0.3, 0.8)], nesneler=[("fabrika", 0.68, 0.5, 0.35, "merkez")])), tarif="Mühendis/işçi ve fabrika.", beceri="vurgu")
# 17
Q("G1", "K12 Bağlam", "zor", "Look at the picture. Ece writes about her grandma.\n\n\"My grandma is retired. She ___ work now, but she ___ in the garden every morning.\"\n\n**Which completes it?**", "doesn't / works",
  [("don't / works", "3. tekil."), ("doesn't / work", "works."), ("isn't / working", "Geniş zaman.")],
  "Olumsuz + olumlu geniş zaman.", "retired, garden.", "doesn't / works.", g=SC(dict(bg="ap_koy", kisiler=[("nine", "yan_gosteren", 0.36, 0.62)], nesneler=[("cicek_saksi_pembe", 0.6, 0.97, 0.16), ("cicek_saksi_sari", 0.7, 0.97, 0.16), ("cicek_saksi_mor", 0.8, 0.97, 0.16)], ham=[lambda W, H: K.nesne("sulama_kabi", 0.49 * W, 0.5 * H, h=0.11 * H, capa="merkez", aci=28), SU_DAMLASI([(0.555, 0.57), (0.565, 0.62), (0.575, 0.67), (0.585, 0.72), (0.592, 0.77)], r=0.009)])), tarif="Bahçede nine.", beceri="dil bilgisi")
# 18
Q("G1", "K3 Tablo", "orta", "Look at the table.\n\n**Which question and answer are correct?**", "Where does Ali's aunt work? – At a bakery.",
  [("Where does Ali's aunt work? – She's a baker.", "Yer sorusu."), ("What does Ali's aunt do? – At a bakery.", "Meslek sorusu."), ("Where do Ali's aunt work? – At a bakery.", "does.")],
  "Soru-yanıt uyumu.", "aunt: baker, bakery.", "Doğru eşleşme.",
  g=TABLO(["Person", "Job", "Workplace"], [["Ali's aunt", "baker", "bakery"], ["Ali's uncle", "pilot", "airport"]], punto=34, renk="#FFF0C9"), uyaran="tablo", tarif="Meslek tablosu.", beceri="soru-yanıt", uzun=True)
# 19
Q("P1", "K9 Sesletim", "kolay", "**Which word has the /z/ sound at the end?**", "lives",
  [("works", "/s/."), ("washes", "/ɪz/."), ("helps", "/s/.")],
  "-s sesletimi.", "v + s → /z/.", "lives.", g=SC(dict(zemin_renk="#EAF4E4", nesneler=[("mustakil_ev", 0.5, 0.5, 0.4, "merkez")], kisiler=[("kerem", "on_duz", 0.15, 0.8)])), tarif="Kerem ve evi.", beceri="sesletim")
# 20
Q("G1", "K4 Tamamlama", "orta", "Look at the picture.\n\n\"The astronauts ___ experiments in space every day.\"\n\n**Which completes the sentence?**", "do",
  [("does", "Çoğul."), ("doing", "Yardımcı yok."), ("is doing", "Çoğul, geniş zaman.")],
  "Çoğul özne + yalın fiil.", "astronauts → do.", "do.", g=SC(dict(bg="ap_uzay", kisiler=[("astronot", "on_duz", 0.3, 0.65), ("astronot", "yan_gosteren", 0.6, 0.65)])), tarif="Uzayda iki astronot.", beceri="dil bilgisi")

# ---------------- OYSS
OY("G1", "OYSS (görselli)", "orta", "Look at Mr Demir's day.",
   [P("**Write** two sentences about his routine using the times.", "He starts work at seven. He has lunch at twelve.", 4, "Her doğru cümle 2 puan; -s eksik: 1 puan."),
    P("**Write** a question about where he works.", "Where does he work?", 2)],
   "Rutin.", g=TABLO(["Time", "Mr Demir"], [["7 a.m.", "start work"], ["12 p.m.", "have lunch"], ["4 p.m.", "go home"]], punto=36, renk="#F3EEFB"), uyaran="tablo", tarif="Bay Demir'in günü.", beceri="rutin")
OY("G1", "OYSS (görselli)", "orta", "Look at the picture.",
   [P("**Write** what this person does (job).", "He is a scientist.", 1),
    P("**Write** two sentences about her job routine.", "He works in a laboratory. He does experiments every day.", 4, "Her cümle 2 puan.")],
   "Görselden rutin.", g=SC(dict(bg="ap_lab", masa=[(0.47, 0.64, 0.3)], kisiler=[("bilimci", "yan_oturan", 0.4, 0.62)], nesneler=[("mikroskop", 0.56, 0.645, 0.17), ("kitap_acik", 0.7, 0.645, 0.06)])), tarif="Laboratuvarda oturan bilim insanı.", beceri="rutin")
OY("P1", "OYSS (bağlam)", "orta", "Put the verbs into three groups: **works, plays, teaches, cooks, lives, fixes**",
   [P("**Write** the /s/ group.", "works, cooks", 2),
    P("**Write** the /z/ group.", "plays, lives", 2),
    P("**Write** the /ɪz/ group.", "teaches, fixes", 2)],
   "Sesletim.", uyaran="metin", beceri="sesletim")
OY("G1", "OYSS (bağlam)", "orta", "Correct the mistakes.",
   [P("**Rewrite**: \"My dad don't work on Fridays.\"", "My dad doesn't work on Fridays.", 2),
    P("**Rewrite**: \"Where your mum works?\"", "Where does your mum work?", 2)],
   "Düzeltme.", uyaran="metin", beceri="dil bilgisi")
OY("G1", "OYSS (görselli)", "zor", "Look at the chart about Mrs Arslan's week as a nurse.",
   [P("**Write** a sentence with \"always\".", "She always works on Mondays.", 2),
    P("**Write** a sentence with \"never\".", "She never works on Sundays.", 2)],
   "Sıklık.", g=TABLO(["", "Mon", "Wed", "Sat", "Sun"], [["Week 1", "@tik", "@tik", "@carpi", "@carpi"], ["Week 2", "@tik", "@carpi", "@tik", "@carpi"], ["Week 3", "@tik", "@tik", "@carpi", "@carpi"]], punto=32, renk="#FCE4EC"), uyaran="tablo", tarif="Hemşirenin çalışma tablosu.", beceri="sıklık zarfı")
