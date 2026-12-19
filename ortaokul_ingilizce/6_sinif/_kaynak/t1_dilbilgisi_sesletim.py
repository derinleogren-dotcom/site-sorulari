from kit6 import *


def _siklik(W, H):
    """Süpürme çizelgesi: gün başlıkları + adlı 4 satır (Ali 7, Zeynep 5, Emre 2, Defne 0)."""
    o = []; ch = 0.86 * H / 4
    for r, (k, s) in enumerate(zip(["ali", "zeynep", "emre", "defne"], [set(range(7)), {0, 1, 2, 3, 4}, {1, 3}, set()])):
        y = 0.13 * H + r * ch
        o.append(K.ikon(k + "_on_duz")(0.075 * W, y + ch * 0.4, ch * 0.62))
        o.append(K.rect(0.02 * W, y + ch * 0.74, 0.11 * W, ch * 0.24, "#FFFFFF", rx=8, sw=2))
        for d in range(7):
            x = 0.16 * W + d * 0.115 * W
            o.append(K.rect(x, y + ch * 0.15, 0.1 * W, ch * 0.7, K.P["yesil"] if d in s else "#FFFFFF", rx=10, sw=2.5))
            if d in s: o.append(K.isaret(x + 0.05 * W, y + ch / 2, ch * 0.22, "tik"))
    return "".join(o)


_SIK_YAZI = [kutu(0.16 + d * 0.115, 0.035, 0.1, 0.07, g, kalin=True, maks=34) for d, g in enumerate(["Mon", "Tue", "Wed", "Thu", "Fri", "Sat", "Sun"])] + \
            [kutu(0.02, (0.13 + r * 0.215 + 0.215 * 0.74), 0.11, 0.215 * 0.24, a, kalin=True, maks=30) for r, a in enumerate(["Ali", "Zeynep", "Emre", "Defne"])]

Q("G1", "K8 Tablo → sıklık", "orta",
  "Look at the chart. It shows how many days the students sweep the classroom in a week.\n\n**Which sentence is correct?**",
  "Ali always sweeps the classroom.",
  [("Zeynep never sweeps the classroom.", "Zeynep 5/7: usually."),
   ("Emre usually sweeps the classroom.", "Emre 2/7: sometimes."),
   ("Defne sometimes sweeps the classroom.", "Defne 0/7: never.")],
  "Gün sayısı sıklık zarfına çevrilir.", "Ali 7/7, Zeynep 5/7, Emre 2/7, Defne 0/7.", "Ali always.",
  g=SC(dict(ham=[_siklik]), _SIK_YAZI), uyaran="tablo", tarif="4 öğrenci × 7 gün süpürme çizelgesi.", beceri="sıklık zarfları")

Q("G1", "K7 Sıralama", "orta",
  "Look at the scale from 100% to 0%.\n\n**Which order is correct from 100% to 0%?**",
  "always – usually – sometimes – rarely – never",
  [("always – sometimes – usually – rarely – never", "usually > sometimes."),
   ("never – rarely – sometimes – usually – always", "Ters sıra (0 → 100)."),
   ("usually – always – sometimes – never – rarely", "Sıra karışık.")],
  "Sıklık zarfları yüzdeye göre dizilir.", "%100, %80, %50, %20, %0.", "always-usually-sometimes-rarely-never.",
  g=TB("ING6_T1G_G02"), uyaran="grafik", uzun=True, tarif="Sıklık ölçeği 5 sütun.", beceri="sıklık zarfı sırası")

Q("G1", "K2 must / mustn't", "kolay",
  "Look at the library rules.\n\n**Which sentence is correct?**",
  "We mustn't eat in the library.",
  [("We must use our phones in the library.", "Telefon yasak."),
   ("We mustn't read books in the library.", "Kitap okumak serbest."),
   ("We must eat sandwiches in the library.", "Yiyecek yasak.")],
  "İzin işareti must/can, yasak işareti mustn't.", "Sol: kitap, kalem (izin); sağ: telefon, yiyecek (yasak).", "Yemek yasak.",
  g=TBY("ING6_T1G_G03", [("boya", (x - 0.003, y - 0.005, 0.386, 0.1)) for x in (0.06, 0.56) for y in (0.62, 0.77)] + [("metin", (0.06, 0.6, 0.38, 0.28), ["**Read books.**", "**Write with your pencil.**"], {"punto": 46, "hiza": "orta", "aralik": 2.3}), ("metin", (0.56, 0.6, 0.38, 0.28), ["**No phones!**", "**No food or drinks!**"], {"punto": 46, "hiza": "orta", "aralik": 2.3})]), tarif="Kütüphane kuralları: izin/yasak.", beceri="must / mustn't")

Q("G1", "K8 3. tekil -s", "orta",
  "Look at the two students' days.\n\n**Which sentence is correct?**",
  "Elif has breakfast at half past six.",
  [("Can go to school on foot.", "Can servisle gider; ayrıca 'goes' olmalı."),
   ("Elif walks to school at eight o'clock.", "Elif 7.30'da yürür."),
   ("Can paints pictures at four o'clock.", "Can 4'te futbol oynar.")],
  "Özne he/she iken fiil -s alır; bilgi resimle doğrulanır.", "Can: 7.00 kahvaltı, 8.00 servis, 4.00 futbol; Elif: 6.30 kahvaltı, 7.30 yürüyerek, 4.00 resim.", "Elif 6.30'da kahvaltı yapar.",
  g=TBY("ING6_T1G_G04", [("metin", (0.33, 0.1, 0.14, 0.1), ["**Can**"], {"punto": 54}), ("metin", (0.81, 0.1, 0.14, 0.1), ["**Elif**"], {"punto": 54})] + [("metin", (x, 0.355 + r * 0.21, 0.1, 0.09), [t], {"punto": 34, "hiza": "orta"}) for x, ts in ((0.355, ["breakfast", "school bus", "football"]), (0.835, ["breakfast", "on foot", "painting"])) for r, t in enumerate(ts)]), uyaran="tablo", tarif="Can ve Elif'in günü karşılaştırması.", beceri="geniş zaman 3. tekil")

Q("G1", "K3 Sınıflandırma", "orta",
  "Look at the three boxes: at – on – in.\n\n**Which group goes with \"on\"?**",
  "Monday / 29th October / Friday morning",
  [("8 o'clock / noon / half past seven", "Saatler 'at' ile."),
   ("October / autumn / 2026", "Ay, mevsim, yıl 'in' ile."),
   ("night / the weekend / lunch time", "'at' ile kullanılır.")],
  "Gün ve tarih 'on' ile, saat 'at', ay/mevsim 'in'.", "Kutular: saat (at), takvim günü (on), sonbahar ağacı (in).", "Günler/tarihler on.",
  g=TBY("ING6_T1G_G05", [("baslik", (0.08 + i * 0.32, 0.1, 0.2, 0.1), t, {"punto": 64}) for i, t in enumerate(["at", "on", "in"])]), uzun=True, tarif="at/on/in kutuları.", beceri="zaman edatları")

Q("P1", "K8 Hece", "orta",
  "Look at the pictures.\n\n**Which word has three syllables?**",
  "banana",
  [("pencil", "pen-cil: 2."),
   ("calculator", "cal-cu-la-tor: 4."),
   ("bell", "1 hece.")],
  "Sözcük hecelere ayrılır.", "bell 1, pencil 2, banana 3, calculator 4, flag 1.", "ba-na-na.",
  g=TB("ING6_T1G_G06"), tarif="Hece kartları (resimli).", beceri="hece sayısı")

Q("G1", "K2 Özne-fiil uyumu", "kolay",
  "Look at the two pictures.\n\n**Which of the following describes the pictures correctly?**",
  "Ali sweeps the floor. Zeynep and Emre water the plants.",
  [("Ali sweep the floor. Zeynep and Emre waters the plants.", "Uyum ters."),
   ("Ali sweeps the floor. Zeynep and Emre waters the plants.", "Çoğul özne -s almaz."),
   ("Ali water the plants. Zeynep and Emre sweep the floor.", "Görevler ters.")],
  "Tekil özne fiil+s, çoğul özne yalın fiil.", "I: Ali süpürüyor; II: Zeynep ve Emre suluyor.", "sweeps / water.",
  g=TBX("ING6_T1G_G07", dict(paneller=[
      dict(bg="ap_sinif", kisiler=[("ali", "yan_egilmis", 0.4, 0.62)], nesneler=[("supurge", 0.5, 0.8, 0.46, "merkez", -28)]),
      dict(bg="ap_sinif", kisiler=[("zeynep", "yan_egilmis", 0.22, 0.6), ("emre", "yan_egilmis", 0.8, 0.6, True)], nesneler=[("saksi", 0.44, 0.97, 0.2), ("saksi", 0.58, 0.97, 0.2), ("sulama_kabi", 0.33, 0.76, 0.11, "merkez", 20)],
           ham=[lambda W, H: K.nesne("sulama_kabi", 0.69 * W, 0.76 * H, h=0.11 * H, capa="merkez", aci=-20, ayna=True), SU_DAMLASI([(0.39, 0.8), (0.4, 0.84), (0.41, 0.88), (0.63, 0.8), (0.62, 0.84), (0.61, 0.88)])])]),
      [bant(2, 1, 0.14, ["I", "II"])]), uzun=True, tarif="Tek kişi / iki kişi paneli.", beceri="özne-fiil uyumu")

Q("G1", "K8 have to", "orta",
  "Look at the chart. Each student has one duty this week.\n\n**Which question and answer are correct?**",
  "\"Does Can have to water the plants?\" – \"Yes, he does.\"",
  [("\"Do Can have to water the plants?\" – \"Yes, he do.\"", "3. tekilde does."),
   ("\"Does Can has to water the plants?\" – \"Yes, he has.\"", "Does sonrası yalın 'have'."),
   ("\"Is Can have to water the plants?\" – \"Yes, he is.\"", "have to sorusu does ile.")],
  "have to soru yapısı: Does + özne + have to.", "Çizelge: Can sulama, Elif zil, Defne çöp tikli.", "Does Can have to…? Yes, he does.",
  g=TB("ING6_T1G_G08"), uyaran="tablo", uzun=True, tarif="3 öğrenci × 3 görev çizelgesi.", beceri="have to sorusu")

Q("G1", "K9 Doğru davranış", "kolay",
  "Look at the picture in the schoolyard.\n\n**Which sentence is correct for the picture?**",
  "Can mustn't throw paper on the ground.",
  [("Emre mustn't put rubbish in the bin.", "Emre doğru davranıyor."),
   ("Can must throw paper on the ground.", "Yanlış davranış must ile söylenmez."),
   ("Emre must throw paper on the ground.", "Kural değil.")],
  "Çarpı işaretli davranış mustn't ile anlatılır.", "Emre ✓ çöpü kutuya; Can ✗ kâğıdı yere.", "Can mustn't…",
  g=TBX("ING6_T1G_G09", ogeler=AD_ETIKET([("Emre", 0.22, 0.34), ("Can", 0.7, 0.36)])[1], ek_ham=AD_ETIKET([("Emre", 0.22, 0.34), ("Can", 0.7, 0.36)])[0]), tarif="Bahçe kural sahnesi.", beceri="mustn't")

Q("G1", "K2 Soru kalıbı", "orta",
  "Look at the picture. Defne asks a question and Ali answers.\n\nAli: \"At half past seven. The school bus comes then.\"\n\n**What is Defne's question?**",
  "What time do you leave home in the morning?",
  [("Where do you live?", "Cevap saat; yer değil."),
   ("How do you go to school?", "Cevap saat bildiriyor."),
   ("What time does the bell ring?", "Zil 8.30; cevap servis saati.")],
  "Cevaptaki bilgi soru sözcüğünü belirler.", "At half past seven + servis.", "What time do you…?",
  g=TB("ING6_T1G_G10", ["______", "At half past seven."]), tarif="Defne soruyor, Ali cevaplıyor; saat 7.30, servis.", beceri="wh- soruları")

Q("G1", "K8 Takvim", "orta",
  "Look at Elif's week.\n\n**Which sentence is correct?**",
  "Elif plays the guitar on Wednesdays.",
  [("Elif plays chess on Fridays.", "Satranç Pazartesi."),
   ("Elif plays football on Mondays.", "Futbol Cuma."),
   ("Elif plays the guitar in Wednesday.", "Gün 'on' ile.")],
  "Takvim bilgisi + on + günler.", "Pzt satranç, Çar gitar, Cuma futbol.", "on Wednesdays gitar.",
  g=TB("ING6_T1G_G11", ["Monday", "Tuesday", "Wednesday", "Thursday", "Friday"]) if False else TABLO(["Mon", "Tue", "Wed", "Thu", "Fri"], [["!satranc", "", "!gitar", "", "!futbol_topu"]], punto=42),
  uyaran="tablo", tarif="Elif'in haftası (ikonlu).", beceri="on + günler")

Q("G1", "K4 Doğru cümle", "orta",
  "Look at the classroom.\n\n**Which sentence is <u>NOT</u> correct?**",
  "Emre is reading a book.",
  [("Ali is reading a book.", "Doğru."),
   ("Zeynep is pointing at the board.", "Doğru."),
   ("Emre is watering the plants.", "Doğru.")],
  "Resimdeki eylemlerle cümleler karşılaştırılır.", "Ali kitap okuyor, Zeynep tahtayı gösteriyor, Emre bitki suluyor.", "Emre kitap okumuyor.",
  g=TBX("ING6_T1G_G12", dict(nesneler=[("kitap_acik", 0.22, 0.685, 0.08), ("saksi", 0.69, 0.97, 0.17)]), AD_ETIKET([("Ali", 0.1, 0.33), ("Zeynep", 0.48, 0.3), ("Emre", 0.8, 0.33)])[1],
      AD_ETIKET([("Ali", 0.1, 0.33), ("Zeynep", 0.48, 0.3), ("Emre", 0.8, 0.33)])[0] + [lambda W, H: K.nesne("sulama_kabi", 0.765 * W, 0.79 * H, h=0.1 * H, capa="merkez", aci=-25, ayna=True), SU_DAMLASI([(0.715, 0.83), (0.71, 0.86), (0.705, 0.89)])]), kt="olumsuz", tarif="Sınıfta üç eylem.", beceri="eylem cümleleri")

Q("P1", "K8 Vurgu", "zor",
  "Look at the stress cards. A big circle shows the stressed syllable.\n\n**In which word is the stress on the second syllable?**",
  "balloon",
  [("pencil", "PEN-cil: ilk hece."),
   ("teacher", "TEA-cher: ilk hece."),
   ("Monday", "MON-day: ilk hece.")],
  "Vurgulu hece büyük daireyle gösterilir.", "PEN-cil, TEA-cher, bal-LOON, ba-NA-na.", "bal-LOON.",
  g=TB("ING6_T1G_G13"), tarif="Vurgu kartları.", beceri="sözcük vurgusu")

Q("G1", "K1 Öncüllü", "zor",
  "Look at the school timeline.\n\n**I.** We must be at school at twenty past eight.\n**II.** The bell rings at half past eight.\n**III.** School finishes at half past four.\n\n**Which of the sentences above are correct?**",
  "I and II",
  [("Only II", "I de doğru."),
   ("II and III", "Çıkış 3.30."),
   ("I, II and III", "III yanlış.")],
  "Zaman şeridindeki saatler cümlelerle karşılaştırılır.", "8.20 okulda ol, 8.30 zil, 12.00 yemek, 3.30 çıkış.", "I ve II.",
  g=TB("ING6_T1G_G14"), tarif="Okul zaman şeridi.", beceri="must + saat")

Q("G1", "K2 don't / doesn't", "orta",
  "It's Saturday. Look at Defne.\n\n**Which sentence is correct?**",
  "Defne doesn't go to school on Saturdays.",
  [("Defne don't go to school on Saturdays.", "3. tekilde doesn't."),
   ("Defne doesn't goes to school on Saturdays.", "doesn't + yalın fiil."),
   ("Defne goes to school on Saturdays.", "Resimde okul yok işareti.")],
  "Olumsuz geniş zaman: doesn't + fiil.", "Defne evde; yasak işaretli zil.", "doesn't go.",
  g=TB("ING6_T1G_G15"), tarif="Defne hafta sonu evde; zil yasak işaretli.", beceri="olumsuz geniş zaman")

Q("G1", "K8 Boşluk doldurma", "zor",
  "Read the text.\n\n\"My name is Kerem. I'm the board monitor. I ______ clean the board after every lesson, so the board is never dirty. My friend Ece ______ forgets her duty. She waters the plants every day.\"\n\n**Which words complete the text?**",
  "always – never",
  [("never – always", "Tahta hiç kirli değil → always; Ece her gün sular → never forgets."),
   ("sometimes – always", "Ece her gün suluyor; always forgets çelişir."),
   ("rarely – usually", "Anlamla çelişir.")],
  "Bağlamdaki ipuçları sıklık zarfını belirler.", "'board is never dirty', 'every day'.", "always / never.",
  uyaran="metin", beceri="sıklık zarfı bağlamda")

Q("P1", "K5 Farklı olan", "orta",
  "**In which group does one word have a different number of syllables?**",
  "bell – flag – school – pencil",
  [("bag – desk – book – chair", "Hepsi 1 hece."),
   ("teacher – classroom – Monday – lesson", "Hepsi 2 hece."),
   ("window – canteen – lesson – duty", "Hepsi 2 hece.")],
  "Her gruptaki hece sayıları sayılır.", "bell 1, flag 1, school 1, pencil 2.", "İlk grupta pencil farklı.",
  uyaran="metin", beceri="hece sayısı")

Q("G1", "Grafikli", "zor",
  "The graph shows how many days a week four students walk to school.\n\n**Which sentence is correct?**",
  "Zeynep usually walks to school.",
  [("Can always walks to school.", "Can 2 gün: sometimes."),
   ("Ece never walks to school.", "Ece 5 gün: always (5 okul günü)."),
   ("Kerem sometimes walks to school.", "Kerem 0 gün: never.")],
  "Okul haftası 5 gün; 5 = always, 4 = usually, 2 = sometimes, 0 = never.", "Can 2, Zeynep 4, Ece 5, Kerem 0.", "Zeynep usually.",
  g=CUBUK([2, 4, 5, 0], ["can_on_duz", "zeynep_on_duz", "ece_on_duz", "kerem_on_duz"], 5, 5, adlar=["Can", "Zeynep", "Ece", "Kerem"], baslik="Days we walk to school (Mon–Fri)"),
  uyaran="grafik", tarif="Okula yürüme gün sayısı grafiği.", beceri="sıklık + grafik")

Q("G1", "K8 Boşluk doldurma", "kolay",
  "Mr Demir: \"Students, you ______ wear your school uniform every day. It's a school rule.\"\n\n**Which word completes the sentence?**",
  "must",
  [("mustn't", "Kural uymayı gerektiriyor."),
   ("doesn't", "Yardımcı fiil yanlış; you ile don't."),
   ("is", "Yapıya uymaz.")],
  "Kural = must.", "It's a school rule.", "must.",
  g=SC(dict(bg="ap_okul_bahce", ham=[ASKILIK(0.335, 0.465, 0.345, 0.93), lambda W, H: K.nesne("okul_uniformasi", 0.4 * W, 0.335 * H, h=0.3 * H, capa="ust")], kisiler=[("ogrt_e", "yan_gosteren", 0.2, 0.72), ("kerem", "yan_duz", 0.55, 0.55, True), ("ece", "yan_duz", 0.75, 0.55, True)])),
  tarif="Öğretmen askılıktaki okul formasını gösteriyor.", beceri="must")

Q("P1", "K2 Tonlama", "zor",
  "Zeynep is asking her classmates questions. Some questions end with a rising tone (↗).\n\n**Which question usually has a rising tone at the end?**",
  "Are you the plant monitor this week?",
  [("What time does the bell ring?", "Wh- soruları genelde alçalan tonla biter."),
   ("Where is the library?", "Wh- sorusu; alçalan ton."),
   ("Who cleans the board?", "Wh- sorusu; alçalan ton.")],
  "Evet/hayır soruları yükselen tonla biter.", "Are you…? yes/no sorusu.", "Are you the plant monitor…?",
  g=SC(dict(bg="ap_sinif", kisiler=[("zeynep", "yan_duz", 0.3, 0.56), ("emre", "yan_duz", 0.7, 0.56, True)], balon=[(0.05, 0.03, 0.4, 0.2, 0.3, 0.33)]),
       [balon(0.05, 0.03, 0.4, 0.2, "?")]), tarif="Zeynep Emre'ye soru soruyor; balonda yükselen ok.", beceri="tonlama")

# ---------------- OYSS
OY("G1", "OYSS (görselli)", "orta",
   "Look at the chart. It shows how often the students help in the library (Mon–Fri).",
   [P("**Write** a sentence for each student with always / usually / sometimes / never.", "Ali always helps in the library. Elif usually helps… Can sometimes helps… Defne never helps…", 8, "Her doğru cümle 2 puan; zarf doğru, -s eki eksikse 1 puan.")],
   "Gün sayısı → sıklık zarfı.", g=TABLO(["", "Mon", "Tue", "Wed", "Thu", "Fri"], [["Ali", "@tik", "@tik", "@tik", "@tik", "@tik"], ["Elif", "@tik", "@tik", "@carpi", "@tik", "@tik"], ["Can", "@carpi", "@tik", "@carpi", "@tik", "@carpi"], ["Defne", "@carpi", "@carpi", "@carpi", "@carpi", "@carpi"]],
                                           ikon_sutun=["ali_on_duz", "elif_on_duz", "can_on_duz", "defne_on_duz"], renk="#E8E0F7"),
   uyaran="tablo", tarif="Kütüphane yardımı çizelgesi.", beceri="sıklık zarfları")

OY("G1", "OYSS (görselli)", "orta",
   "Look at the classroom rules poster.",
   [P("**Write** two rules with \"must\".", "We must listen to the teacher. We must keep the classroom tidy.", 4, "Bir doğru kural 2 puan."),
    P("**Write** two rules with \"mustn't\".", "We mustn't run in the classroom. We mustn't shout.", 4, "Bir doğru kural 2 puan.")],
   "İşaretlerden must/mustn't kuralları.", g=SC(dict(_boyut=(1600, 800), ham=[lambda W, H: K.izin_isareti(0.15 * W, 0.4 * H, 0.15 * H, "kitap_acik") + K.izin_isareti(0.38 * W, 0.4 * H, 0.15 * H, "cop_kutusu_sinif") + K.yasak_isareti(0.62 * W, 0.4 * H, 0.15 * H, "ali_yan_kosan") + K.yasak_isareti(0.85 * W, 0.4 * H, 0.15 * H, "abur_cubur")])),
   tarif="2 izin (kitap, çöp kutusu), 2 yasak (koşmak, abur cubur) işareti.", beceri="must / mustn't")

OY("P1", "OYSS (bağlam)", "kolay",
   "Read the words: **teacher – bell – banana – classroom – calculator – flag**",
   [P("**Write** the words in the correct group: 1 syllable / 2 syllables / 3 or more syllables.", "1: bell, flag; 2: teacher, classroom; 3+: banana, calculator", 6, "Her doğru sözcük 1 puan.")],
   "Hece sayısına göre gruplama.", uyaran="metin", beceri="hece")

OY("G1", "OYSS (bağlam)", "zor",
   "Read about Ece's day and correct the mistakes.\n\"Ece get up at seven. She have breakfast at half past seven. She don't walk to school. She go by bus.\"",
   [P("**Rewrite** the text correctly.", "Ece gets up at seven. She has breakfast at half past seven. She doesn't walk to school. She goes by bus.", 8, "Her doğru düzeltme 2 puan.")],
   "3. tekil şahıs geniş zaman.", uyaran="metin", beceri="3. tekil -s")

OY("G1", "OYSS (görselli)", "orta",
   "Look at Kerem's school day.",
   [P("**Write** three sentences about Kerem's day. Use at + time.", "Kerem gets up at seven. He has lunch at half past twelve. He does his homework at five.", 6, "Her doğru cümle 2 puan; edat ya da -s eksikse 1 puan.")],
   "at + saat ile rutin cümleleri.", g=SC(dict(_boyut=(1800, 700), ham=[lambda W, H: K.rutin_seridi(W, H, [(7, 0), (12, 30), (5, 0)], ["kerem_yan_uyuyan" if False else "yatak_yan", "pizza_dilim", "kitap_acik"], renk="#EAF6EA")])),
   tarif="Kerem'in günü: 7.00 yatak, 12.30 yemek, 5.00 kitap.", beceri="at + saat")
