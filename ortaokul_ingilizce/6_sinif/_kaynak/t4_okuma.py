from t4_ortak import *
MET1 = ("**My Family's Jobs**\nHi, I'm Emre. My mother is a doctor. She works at the city hospital. She starts work at eight and finishes at five. "
        "My father is a cook. He works in a restaurant. He works in the evenings, so he cooks breakfast for us in the mornings. "
        "My sister Nil is a university student. She wants to be an engineer.")
MET2 = ("**Homes Around the World**\nPeople live in different homes. In big cities, many families live in flats. Flats are in tall buildings. "
        "In villages, people usually live in detached houses with gardens. Some houses in the Black Sea region are made of wood. "
        "In very cold places, some people build igloos from snow.")
# 1
Q("R1", "K10 Ayrıntı", "kolay",
  "Emre wrote a text about his family for the class blog.\n\n**Where does Emre's mother work, according to his text?**",
  "At the city hospital",
  [("In a restaurant", "Baba."),
   ("At a university", "Abla."),
   ("At home", "Yok.")],
  "Metinden ayrıntı.", "My mother is a doctor... city hospital.", "Hastane.",
  g=BELGE("Reading Text", MET1, ["hastane"], kisi="emre", renk="#E1F0FA"), uyaran="belge", tarif="Emre'nin metni.", beceri="ayrıntı okuma",
  surum=2)
# 2
Q("R2", "K1 Öncüllü", "orta",
  "Ms Kaya asks three questions about Emre's blog text.\n\n**I.** Emre's father works in the evenings.\n**II.** Emre's mother finishes work at eight.\n**III.** Nil wants to be an engineer.\n\n**Which statements are correct according to Emre's text?**",
  "I and III",
  [("Only I", "III de doğru."),
   ("I and II", "Beşte biter."),
   ("II and III", "II yanlış.")],
  "Önermeler metinle karşılaştırılır.", "Akşam çalışır; 5'te biter; mühendis.", "I ve III.",
  g=BELGE("Reading Text", MET1, ["kitap_acik"], kisi="emre", renk="#FFF0C9"), uyaran="belge", tarif="Emre'nin metni (sarı).", beceri="doğru-yanlış",
  surum=2)
# 3
Q("R3", "K10 Çıkarım", "orta",
  'It is early morning in Emre\'s kitchen. Emre\'s text says, "He works in the evenings, so he cooks breakfast for us in the mornings."\n\n**Why does Emre\'s father cook breakfast?**',
  "Because he works in the evenings and is at home in the mornings.",
  [("Because Emre's mother can't cook.", "Söylenmedi."),
   ("Because the restaurant is closed.", "Söylenmedi."),
   ("Because Nil asks him every day.", "Söylenmedi.")],
  "so bağlacıyla neden-sonuç.", "He works in the evenings, so…", "Sabah evde.",
  g=SC(dict(bg="ap_mutfak", masa=[(0.42, 0.66, 0.3)], kisiler=[("baba", "yan_gosteren", 0.34, 0.62), ("emre", "on_mutlu", 0.82, 0.62)], nesneler=[("yumurta_ikili", 0.48, 0.665, 0.06), ("ekmek", 0.57, 0.665, 0.07), ("peynir_dilim", 0.66, 0.665, 0.045)])), tarif="Mutfakta baba kahvaltı hazırlıyor.", beceri="çıkarım", uzun=True,
  surum=2)
# 4
Q("R1", "K3 Görsel", "orta",
  'At the job fair, every stand has a job card without the name of the job.\n\n**Which job is on this job card?**',
  "a factory worker",
  [("a doctor", "Hastane."),
   ("a farmer", "Tarla."),
   ("a firefighter", "İtfaiye.")],
  "Kart bilgisinden meslek çıkarımı.", "Kask, yelek, fabrika.", "Fabrika işçisi.",
  g=TABLO(["Job card", ""], [["Workplace", "factory"], ["Clothes", "helmet, orange vest"], ["Work hours", "7 a.m. – 3 p.m."]], punto=36, renk="#E8EEF5"),
  tarif="İş kartı.", beceri="bilgi eşleme", uyaran="tablo",
  surum=2)
# 5
Q("R2", "K11 Grafik", "orta",
  '6B students voted for their dream jobs, and the results are on the classroom wall.\n\n**Which statement is true according to the chart?**',
  "More students want to be doctors than teachers.",
  [("Most students want to be pilots.", "Doktor en çok."),
   ("Teachers and pilots have the same number.", "5 ≠ 3."),
   ("Nobody wants to be a farmer.", "2 kişi.")],
  "Grafik okuma.", "doctor 9, teacher 5, pilot 3, farmer 2.", "Doktor > öğretmen.",
  g=CUBUK([9, 5, 3, 2], ["ilac_seti", "kitap_acik", "ucak", "traktor"], 10, 5, adlar=["doctor", "teacher", "pilot", "farmer"], baslik="Our dream jobs"), uyaran="grafik", tarif="Hayal meslek grafiği.", beceri="grafik okuma",
  surum=2)
# 6
Q("R3", "K10 Ana fikir", "orta",
  'Defne is reading a text called "Homes Around the World" in her English book.\n\n**What is the main idea of the text?**',
  "People live in different kinds of homes in different places.",
  [("Flats are better than houses.", "Kıyas yok."),
   ("Igloos are made of wood.", "Kar."),
   ("Everybody lives in a village.", "Yanlış.")],
  "Ana fikir.", "different homes.", "Farklı evler.",
  g=BELGE("Reading Text", MET2, ["apartman"], kisi="defne", renk="#D9F0D3"), uyaran="belge", tarif="Evler metni.", beceri="ana fikir", uzun=True,
  surum=2)
# 7
Q("R4", "K6 Eşleştirme", "orta",
  'After reading "Homes Around the World", Zeynep matches places with homes on three cards.\n\n**Which matching is correct according to the text?**',
  "big cities – flats, villages – detached houses, cold places – igloos",
  [("big cities – igloos, villages – flats, cold places – detached houses", "Karışık."),
   ("big cities – detached houses, villages – igloos, cold places – flats", "Karışık."),
   ("big cities – flats, villages – igloos, cold places – detached houses", "Karışık.")],
  "Yer-ev eşleştirmesi.", "Metindeki eşleşmeler.", "Doğru eşleşme.",
  g=SC(dict(_boyut=(1800, 700), ham=[lambda W, H: "".join(K.rect((0.03 + i * 0.33) * W, 0.06 * H, 0.28 * W, 0.88 * H, c, rx=18, sw=3) + K.rect((0.03 + i * 0.33) * W + 3, 0.72 * H, 0.28 * W - 6, 0.22 * H - 3, z, rx=16, sw=0.01) for i, (c, z) in enumerate([("#EEF3F8", "#C9CED6"), ("#EAF6EA", "#9CCB6B"), ("#EAF4FB", "#FFFFFF")])),
                                      lambda W, H: K.nesne("apartman", 0.17 * W, 0.76 * H, h=0.6 * H) + K.nesne("mustakil_ev", 0.5 * W, 0.76 * H, h=0.52 * H),
                                      IGLO(0.83, 0.78, 0.085), lambda W, H: "".join(K.circle(x * W, y * H, 6, "#FFFFFF", sw=1.5) for x, y in ((0.72, 0.15), (0.8, 0.22), (0.9, 0.12), (0.94, 0.3), (0.75, 0.35)))]),
     [kutu(0.03 + i * 0.33, 0.07, 0.28, 0.1, t, kalin=True, maks=44) for i, t in enumerate(["1", "2", "3"])]), tarif="Apartman, müstakil ev, köy evi.", beceri="eşleştirme", uzun=True,
  surum=2)
# 8
Q("R1", "K4 Tamamlama", "kolay",
  "Kerem's mum wants to buy bread at the weekend, and she checks the sign at the bakery door.\n\n**When is the bakery closed, according to the sign?**",
  "On Sunday",
  [("On Monday", "Açık."),
   ("On Saturday", "Açık."),
   ("Every evening at 6", "21:00'e kadar.")],
  "Tabela okuma.", "Mon–Sat 9–21, Sun closed.", "Pazar.",
  g=BELGE("Yılmaz Bakery", "**OPENING HOURS**\nMonday – Saturday: 9 a.m. – 9 p.m.\nSunday: CLOSED", ["ekmek"], renk="#FFE5CC"), uyaran="belge", tarif="Fırın çalışma saatleri tabelası.", beceri="ayrıntı okuma",
  surum=2)
# 9
Q("R2", "K10 Ayrıntı", "orta",
  "Defne gets a message from Zeynep about her family.\n\n**What does Zeynep's aunt do, according to the message?**",
  "She is a vet. She looks after sick animals.",
  [("She is a teacher at a school.", "Veteriner."),
   ("She is a farmer with cows.", "Veteriner."),
   ("She is a cook in a café.", "Veteriner.")],
  "E-postadan meslek bilgisi.", "vet, sick animals.", "Veteriner.",
  g=BELGE("New Message", "Hi Defne,\nMy aunt is a vet. She works at an animal clinic. She looks after sick cats and dogs. I want to visit her clinic on Saturday!\nZeynep", ["kedi", "kopek"], kisi="zeynep", renk="#E1F0FA"), uyaran="belge", tarif="Zeynep'in e-postası.", beceri="ayrıntı okuma", uzun=True,
  surum=2)
# 10
Q("R3", "K7 Sıralama", "orta",
  "A firefighter's day is described on a poster at the fire station. Ece writes four sentences about it:\n\n(1) He checks the fire engine.\n(2) He arrives at the fire station at seven.\n(3) He has lunch with his colleagues.\n(4) He goes home the next morning.\n\n**In which order do these happen, according to the poster?**",
  "2 – 1 – 3 – 4",
  [("1 – 2 – 3 – 4", "Önce varış."),
   ("2 – 3 – 1 – 4", "Önce kontrol."),
   ("2 – 1 – 4 – 3", "Öğle önce.")],
  "Rutin sıralama.", "Afiş: 7'de varış → itfaiye aracını kontrol → öğle yemeği → ertesi sabah eve = 2-1-3-4.", "2-1-3-4.",
  g=ILAN("A Firefighter's Day", "Ali arrives at the fire station at seven. First, he checks the fire engine. At noon he has lunch with his colleagues. In the evening he trains with his team. He goes home the next morning.", ikonlar=["itfaiye_bina"], renk="#FBE3E3", punto=40), tarif="İtfaiye istasyonunda 'Bir İtfaiyecinin Günü' afişi.", beceri="sıralama",
  surum=2,
  uyaran='belge')
# 11
Q("R4", "K1 Öncüllü", "zor",
  "Defne's family wants to move to a village, and her dad finds an advert in the newspaper.\n\n**I.** The house has got three bedrooms.\n**II.** It is in the city centre.\n**III.** It has got a garden.\n\n**Which statements are correct according to the advert?**",
  "I and III",
  [("Only II", "Köyde."),
   ("I and II", "Köy."),
   ("I, II and III", "II yanlış.")],
  "İlan okuma.", "3 bedrooms, garden, village.", "I ve III.",
  g=BELGE("FOR RENT", "Detached house in Çamlı Village\n3 bedrooms, 1 bathroom\nBig garden with fruit trees\nCall: 555 44 22", ["mustakil_ev"], renk="#D9F0D3"), uyaran="belge", tarif="Kiralık ev ilanı.", beceri="ilan okuma",
  surum=2)
# 12
Q("R1", "K8 Sözcük anlamı", "orta",
  'Kerem wrote about his uncle on his blog, and he used a new word.\n\n**What does "pilot" mean in Kerem\'s blog post?**',
  "a person who flies a plane",
  [("a person who cooks food", "Aşçı."),
   ("a person who sells bread", "Fırıncı."),
   ("a person who builds houses", "İnşaat.")],
  "Bağlamdan anlam.", 'Blog: uçak uçuruyor, havaalanında, üniforma → uçak kullanan kişi.', "Uçak kullanan.",
  g=BELGE("Kerem's Blog · My Uncle", "My uncle is a **pilot**. He flies planes to many countries. He wears a dark blue uniform and a hat. He is often at the airport, and sometimes he is in Japan or Brazil for three days!", ["ucak"], kisi="kerem", renk="#D7F0FF", punto=48), tarif="Kerem'in dayısı hakkındaki blog yazısı.", beceri="sözcük anlamı",
  surum=2,
  uyaran='belge')
# 13
Q("R2", "K3 Tablo", "orta",
  "Ali made a table about the Kaya family for his project.\n\n**Who works at night, according to Ali's table?**",
  "Uncle Mert",
  [("Mrs Kaya", "Gündüz."),
   ("Mr Kaya", "Gündüz."),
   ("Grandpa", "Emekli.")],
  "Tablodan bilgi.", "Mert: security guard, night.", "Mert.",
  g=TABLO(["Name", "Job", "Work time"], [["Mrs Kaya", "teacher", "day"], ["Mr Kaya", "farmer", "day"], ["Uncle Mert", "security guard", "night"], ["Grandpa", "retired", "—"]], punto=32, renk="#F3EEFB"), uyaran="tablo", tarif="Kaya ailesi tablosu.", beceri="tablo okuma",
  surum=2)
# 14
Q("R3", "K10 Çıkarım", "zor",
  "Can is writing in his diary late in the evening.\n\n**What is Can's mother's job, according to the diary?**",
  "She is a surgeon.",
  [("She is a cook.", "Ameliyat."),
   ("She is a pilot.", "Ameliyat."),
   ("She is a shop assistant.", "Ameliyat.")],
  "İpucundan meslek çıkarımı.", "operations, patients.", "Cerrah.",
  g=BELGE("Can's Diary", "Mum came home very late again. She had three operations today. She was tired but happy because all the patients are fine.", ["ilac_seti"], kisi="can", renk="#FFF0C9"), uyaran="belge", tarif="Can'ın günlüğü.", beceri="çıkarım",
  surum=2)
# 15
Q("R4", "K10 Ayrıntı", "orta",
  'In "Homes Around the World", there is a photo of a mountain house in the Black Sea region.\n\n**What are some houses in the Black Sea region made of?**',
  "wood",
  [("snow", "Soğuk yerler."),
   ("glass", "Yok."),
   ("stone", "Yok.")],
  "Ayrıntı bulma.", "made of wood.", "Ahşap.",
  g=SC(dict(bg="ap_dag", nesneler=[("ahsap_ev", 0.5, 0.58, 0.45, "merkez")])), tarif="Dağda ahşap ev.", beceri="ayrıntı okuma",
  surum=2)
# 16
Q("R1", "K12 Bağlam", "orta",
  'Yusuf wants to work on a farm in the summer holiday, and he looks at the job adverts in the newspaper.\n\n**Which advert should Yusuf read?**',
  "\"Help wanted: pick fruit and feed animals. July–August.\"",
  [("\"Doctor needed at the city hospital.\"", "Çiftlik değil."),
   ("\"Pilot needed for long flights.\"", "Çiftlik değil."),
   ("\"Teacher wanted for a language school.\"", "Çiftlik değil.")],
  "Amaca uygun metin seçimi.", "Çiftlik + yaz.", "Meyve toplama ilanı.",
  g=SCY(dict(bg="ap_ciftlik", kisiler=[("ciftci", "yan_duz", 0.72, 0.6, True)], nesneler=[("meyve_sepeti", 0.82, 0.97, 0.1)],
             ham=[lambda W, H: K.rect(0.17 * W, 0.6 * H, 0.016 * W, 0.37 * H, "#8B5E3C", sw=2) + K.rect(0.5 * W, 0.6 * H, 0.016 * W, 0.37 * H, "#8B5E3C", sw=2),
                  lambda W, H: K.rect(0.13 * W, 0.12 * H, 0.42 * W, 0.5 * H, "#C8935F", rx=10, sw=3) + K.rect(0.15 * W, 0.15 * H, 0.38 * W, 0.44 * H, "#E3B98A", rx=6, sw=2) +
                               "".join(K.rect(x * W, y * H, 0.17 * W, 0.18 * H, c, rx=4, sw=2) + K.circle((x + 0.085) * W, (y + 0.015) * H, 8, "#D9534F", sw=2) for x, y, c in ((0.165, 0.18, "#FFFFFF"), (0.35, 0.18, "#FFF4B8"), (0.165, 0.39, "#D6EAF8"), (0.35, 0.39, "#D5F5E3")))]),
       [("metin", (x + 0.005, y + 0.03, 0.16, 0.14), ["**" + a + "**", t], {"punto": 30, "hiza": "orta", "temiz": False, "aralik": 1.4}) for x, y, a, t in ((0.165, 0.18, "A", "Doctor needed"), (0.35, 0.18, "B", "Pilot needed"), (0.165, 0.39, "C", "Teacher wanted"), (0.35, 0.39, "D", "Help wanted: farm"))]), tarif="Çiftlikte ilan panosu.", beceri="amaca uygun okuma", uzun=True,
  surum=2)
# 17
Q("R2", "K8 Gönderme", "orta",
  'Zeynep is reading a science magazine at the library: "Mr Aksoy is a scientist. **He** works in a laboratory."\n\n**Who does "He" refer to in Zeynep\'s magazine?**',
  "Mr Aksoy",
  [("the laboratory", "Yer."),
   ("a student", "Yok."),
   ("the writer", "Yok.")],
  "Zamir gönderimi.", "He = Mr Aksoy.", "Mr Aksoy.",
  g=yer("ap_lab", [("bilimci", "yan_gosteren", 0.35, 0.62)], [("mikroskop", 0.58, 0.49, 0.17), ("deney_tupu_spor", 0.7, 0.49, 0.1)]), tarif="Laboratuvarda bilim insanı.", beceri="gönderim",
  surum=2)
# 18
Q("R3", "K6 Kişi seçme", "orta",
  'Ms Kaya puts a job riddle on the board for the class.\n\n**Which job is the answer to the riddle?**',
  "a traffic police officer",
  [("a cook", "İçeride."),
   ("a scientist", "Laboratuvar."),
   ("a cleaner", "Trafik yok.")],
  "İpuçlarından çıkarım.", 'İpuçları: üniforma, dışarıda, trafik ışıklarında yardım → trafik polisi.', "Trafik polisi.",
  g=ILAN("Job Riddle Corner", "I wear a uniform and a white hat.\nI work outside, in the sun and in the rain.\nI help people and cars at the traffic lights.\nWho am I?", sahne=dict(bg="ap_sokak", nesneler=[("trafik_isigi", 0.6, 0.55, 0.3, "merkez")]), renk="#D7F0FF", punto=44), tarif='Panoda meslek bilmecesi ve trafik ışığı.', beceri="çıkarım",
  surum=2,
  uyaran='belge')
# 19
Q("R4", "K4 Tamamlama", "orta",
  'Defne writes about her grandparents\' house under a drawing of it: "My grandparents live in a village house. It is made of ___. It is cool in summer and warm in winter."\n\n**Which word completes Defne\'s text, according to the drawing?**',
  "stone",
  [("wood", "Taş."),
   ("snow", "Taş."),
   ("glass", "Taş.")],
  "Görsel + metin.", 'Çizim: duvarlar gri taşlardan → stone.', "stone.",
  g=SC(dict(zemin_renk="#EAF4E4", nesneler=[("koy_evi", 0.5, 0.56, 0.78, "merkez")], ham=AD_ETIKET([("Grandparents' house · Kayalı Village", 0.5, 0.06), ("roof: red tiles", 0.2, 0.3), ("walls: ?", 0.84, 0.62)], w=0.3)[0]), AD_ETIKET([("Grandparents' house · Kayalı Village", 0.5, 0.06), ("roof: red tiles", 0.2, 0.3), ("walls: ?", 0.84, 0.62)], w=0.3)[1]), tarif='Köy evinin etiketli çizimi; duvarlar taş.', beceri="görsel-metin",
  surum=2,
  uyaran='gorsel')
# 20
Q("R1", "K10 Ayrıntı", "kolay",
  'Parents get a notice from the school about a special day.\n\n**What will parents do on Career Day, according to the notice?**',
  "They will talk about their jobs.",
  [("They will cook lunch.", "Yok."),
   ("They will clean the classrooms.", "Yok."),
   ("They will take an exam.", "Yok.")],
  "Duyuru okuma.", "talk about their jobs.", "İşlerini anlatırlar.",
  g=BELGE("CAREER DAY", "Dear students,\nOn Friday, five parents will visit our school.\nThey will talk about their jobs.\nPlace: Conference Hall · 10 a.m.", ["okul"], renk="#FCE4EC"), uyaran="belge", tarif="Meslek günü duyurusu.", beceri="duyuru okuma",
  surum=2)

# ---------------- OYSS
OY("R1", "OYSS (görselli)", "orta",
   "Emre's text about his family is on the class blog. **Answer** the questions.",
   [P("**Write** Emre's mother's working hours.", "From eight to five.", 2),
    P("**Write** where his father works.", "In a restaurant.", 2)],
   "Ayrıntı.", g=BELGE("Reading Text", MET1, ["kurabiye"], kisi="emre", renk="#F3EEFB"), uyaran="belge", tarif="Emre'nin metni (mor).", beceri="ayrıntı okuma",
  surum=2)
OY("R4", "OYSS (görselli)", "orta",
   '6C students made a chart about their homes for the school magazine.',
   [P("**Write** the most common type of home.", "Flat.", 2),
    P("**Write** one sentence comparing two home types.", "More students live in flats than in village houses.", 3, "Karşılaştırma eksik: 1 puan.")],
   "Grafik.", g=CUBUK([14, 6, 4, 1], ["apartman", "mustakil_ev", "koy_evi", "ahsap_ev"], 16, 8, adlar=["flat", "detached", "village", "wooden"], baslik="6C students' homes"), uyaran="grafik", tarif="6C ev grafiği.", beceri="grafik okuma",
  surum=2)
OY("R2", "OYSS (görselli)", "orta",
   "Kerem's parents are looking for a new home, and they find an advert for a flat.",
   [P("**Write** how many bedrooms the house has got.", "Two.", 1),
    P("**Write** one good thing and one problem about the house.", "Good: near the park. Problem: no lift on the fourth floor.", 4, "Yalnızca biri: 2 puan.")],
   "İlan.", g=BELGE("FLAT FOR SALE", "City centre, 4th floor\n2 bedrooms, small balcony\nNear the park and the school\nNo lift", ["apartman"], renk="#E1F0FA"), uyaran="belge", tarif="Satılık daire ilanı.", beceri="ilan okuma",
  surum=2)
OY("R3", "OYSS (bağlam)", "orta",
   'The city magazine has a short text about a bus driver: "Mr Öz starts work at 6 a.m. He drives a bus around the city all day. He finishes at 2 p.m."',
   [P("**Write** his job.", "Bus driver.", 2),
    P("**Write** how many hours he works.", "Eight hours.", 2)],
   "Çıkarım ve hesaplama.", uyaran="metin", beceri="çıkarım",
  surum=2)
OY("R4", "OYSS (bağlam)", "orta",
   'Zeynep\'s Geography book has a sentence about homes: "In cold places, some people build igloos from snow."',
   [P("**Write** what igloos are made of.", "Snow.", 1),
    P("**Write** why people do not build igloos in hot places.", "Because snow melts in hot places.", 3, "Mantıklı ama eksik: 1 puan.")],
   "Çıkarım.", uyaran="metin", beceri="çıkarım",
  surum=2)
