# İngilizce 7 · E7.2.L1 (metinler sesli metnin dökümüdür)
def yen(kurgu, alan, neden, kok, s, ilke, veri, sonuc, g=None, uyaran="metin", islev=None, zorluk=None, tip=None, istem=None, **k):
    d = dict(karar="yenile", kurgu=kurgu, baglam_alani=alan, neden=neden, kok=kok, **s, ilke=ilke, veri=veri, sonuc=sonuc, uyaran=uyaran,
             gorsel_kaynak=None, cizim_tarif=None, tip=tip or ("Görselli · " if g else "Bağlam · ") + alan, kok_tipi="olumlu", **k)
    if g: d.update(g=g, gorsel_islev=islev)
    else: d["gorsel"] = None
    if zorluk: d["zorluk"] = zorluk
    if istem: d["istem"] = istem
    return d
def onar(a, b, c, harf, **k): return dict(karar="onar", celdiriciler=dict(zip([h for h in "ABCD" if h != harf], (a, b, c))), **k)
BT = [3, 6, 11, 13, 15]
BO = []
T = {
1: yen("KG7", "kaleci istatistiği", "7 haftalık ikon çizelgesinden gün sayma işi birimde yedi kez vardı",
  "A sports reporter talks about a goalkeeper on the radio:\n\n<i>\"Merve Uslu is a very important player for her team. This season they had ten matches, and she played in eight of them.\"</i>\n\nCan wants to say the same thing with a frequency adverb. He uses the scale in his notebook.\n\n**Which sentence is correct?**",
  sec("A", "Merve usually plays in the matches.", [
    ("Merve sometimes plays in the matches.", "Oynamadığı iki maça bakar; ölçekte 'sometimes' 4–5 maçtır."),
    ("Merve always plays in the matches.", "'Very important player' sözünden her maçta oynadığını varsayar."),
    ("Merve rarely plays in the matches.", "Ölçeği ters okur; 'rarely' on maçın bir ya da ikisidir.")]),
  "Sayı bilgisi ölçekteki aralığa yerleştirilir ve zarfla anlatılır.", "On maçın sekizi ölçekte '8–9 out of 10' satırındadır; bu satırın zarfı 'usually'dir.", "Merve maçlarda genellikle (usually) oynar.",
  lambda y: F.tablo(y, "How often?", ["Out of 10 times", "Adverb"], [["10", "always"], ["8 – 9", "usually"], ["6 – 7", "often"], ["4 – 5", "sometimes"], ["1 – 2", "rarely"], ["0", "never"]], renk="#4A7FC1", boy=36), "tablo", "Sayıların hangi zarfa karşılık geldiği yalnız ölçektedir."),
2: yen("KG5", "gece vardiyası ve kargo", "3 ve 8 ile aynı haftalık çizelge; anahtara bakıp zarf seçme",
  "Mrs Koç is waiting for a parcel this week. She leaves a voice message for the delivery company:\n\n<i>\"I usually work in the daytime and I get home at six in the evening. But this week I'm working at night. I always leave home at six in the evening, and I never come back before eight in the morning.\"</i>\n\n**When can the driver bring the parcel this week?**",
  sec("B", "at ten in the morning", [
    ("at seven in the morning", "'In the morning' ifadesini yeterli sayar; Mrs Koç sekizden önce dönmez."),
    ("at seven in the evening", "Her zamanki programa göre düşünür; bu hafta altıda evden çıkar."),
    ("at eleven in the evening", "Gece herkesin evde olduğunu varsayar; bu hafta gece çalışıyor.")]),
  "'But this week' ile başlayan bölüm alışılmış programı değiştirir; yanıt yeni programa göre bulunur.", "Bu hafta 18.00–08.00 arası evde yok: 'always leave at six in the evening', 'never come back before eight'.", "Evde olduğu 08.00–18.00 aralığına düşen tek saat 10.00'dur."),
4: onar("'Usually get up at seven' cümlesindeki zarfı 'always' ile aynı sayar.", "'Sometimes go by bus' cümlesindeki seyrek eylemi her günkü eylem sanır.", "'Often walk' cümlesini duyar; often her gün demek değildir.", "D"),
5: yen("KG3", "uzay istasyonunda bir gün", "4 ile aynı konuşma metni",
  "On a science programme, an astronaut talks about life on the space station:\n\n<i>\"We always exercise for two hours a day, because our muscles get weak in space. We usually sleep in bags on the wall. We never wash our clothes, because there isn't enough water.\"</i>\n\nI. The astronauts exercise every day.\nII. They wash their clothes when they have time.\nIII. They sleep in bags on most nights.\n\n**According to the astronaut, which statements are correct?**",
  sec("C", "I and III", [
    ("I only", "'Usually' ile 'on most nights' ifadelerinin aynı sıklığı anlattığını bilmez."),
    ("II and III", "'Never wash' cümlesindeki 'never' sözcüğünü kaçırır."),
    ("I, II and III", "Su azlığını duyar ama hiç çamaşır yıkanmadığı sonucuna varmaz.")]),
  "Sıklık zarfı aynı anlamdaki başka bir ifadeyle karşılaştırılır.", "always = every day; usually = on most nights; never = hiçbir zaman, 'when they have time' değil.", "I ve III doğru, II yanlıştır."),
7: yen("KG8", "okul radyosuna sunucu", "3 ve 16 ile aynı 'çizelgeden kişi bul' işi",
  "The school radio needs a new presenter. The music teacher puts a notice on the door and listens to four students:\n\n<i>Ada: \"I always get up at six, and I'm never late.\"\nBarış: \"I usually wake up early, but I sometimes miss the bus.\"\nCeren: \"I often come to school at seven, but I rarely speak in front of people.\"\nDoruk: \"I love speaking, and I'm hardly ever at school before eight.\"</i>\n\n**Who is the best presenter for the school radio?**",
  sec("A", "Ada", [
    ("Barış", "'Usually wake up early' sözünü yeterli bulur, bazen otobüsü kaçırdığını atlar."),
    ("Ceren", "Erken gelmesine bakar; insanların önünde nadiren konuştuğunu duymaz."),
    ("Doruk", "Konuşmayı sevmesine bakar; 'hardly ever ... before eight' ifadesini anlamaz.")]),
  "Duyurudaki iki koşul her konuşmacının sıklık zarflarıyla karşılaştırılır.", "Program her sabah 7.30'da: 'always get up at six' ve 'never late' uyar. Barış bazen kaçırır, Ceren nadiren konuşur, Doruk sekizden önce neredeyse hiç gelmez.", "Koşulları karşılayan ve engeli olmayan tek kişi Ada'dır.",
  lambda y: F.afis(y, "SCHOOL RADIO NEEDS YOU!", ["Our programme starts at 7.30 every morning.", "Our presenter speaks to the whole school."], ana_ikon="radyo", renk="#7C3AED", boy=40, alt="Talk to the music teacher."), "afiş", "Programın saati ve sunucunun işi yalnız duyurudadır.", "zor"),
8: yen("KG4", "yemek videosunun alt yazısı", "3 ve 18 ile aynı haftalık çizelge",
  "Chef Nesrin says these sentences in a cooking video:\n\n<i>\"I always wash my hands first. I often use olive oil. I never cook with old vegetables. I sometimes add lemon.\"</i>\n\nMert writes the subtitles in his own words, but one of them has got a different meaning.\n\n**Which subtitle should Mert correct?**",
  sec("C", "Subtitle 3", [
    ("Subtitle 1", "'Every time' ifadesinin 'always' ile aynı anlama geldiğini bilmez."),
    ("Subtitle 2", "'A lot of the time' ifadesini 'often'dan çok farklı sanır."),
    ("Subtitle 4", "'On some days' ifadesinin 'sometimes' ile eş anlamlı olduğunu görmez.")]),
  "Her alt yazı, videodaki cümlenin sıklık zarfıyla eşlenir.", "1: always = every time. 2: often = a lot of the time. 3: never ≠ from time to time. 4: sometimes = on some days.", "Anlamı değişen alt yazı 3 numaradır.",
  lambda y: F.belge(y, "SUBTITLES", "1. She washes her hands every time.\n2. She uses olive oil a lot of the time.\n3. She cooks with old vegetables from time to time.\n4. She adds lemon on some days.", ust="Cooking with Nesrin · Video 12", boy=42, renk="#E98A3A"), "belge", "Mert'in alt yazıları yalnız ekrandadır."),
9: onar("Elif'in takımı olduğunu duyunca Defne'nin de her gün oynadığını sanır.", "'Not very often' ifadesini 'hiç oynamıyor' diye anlar.", "Piyano günlerini de basketbol günü sayar; iki gün için 'usually' denmez.", "A"),
10: onar("Yandaki 'sometimes' çubuğunun değerini okur, istenen zarfı karıştırır.", "'Always' çubuğunu okur; her gün oynayanlarla sık oynayanları bir tutar.", "'Never' çubuğunu okur; hiç oynamayanların sayısını verir.", "D"),
12: onar("Üç günlük yüzmeyi her gün sanır; Arda hafta sonu yüzmez.", "Hafta sonu voleybol oynadığını kaçırır, 'never' ile çelişkiyi görmez.", "Yüzme (3 gün) ile voleybolun (2 gün) zarflarını yer değiştirir.", "D",
  secenekler=["Arda always goes swimming and never plays volleyball.", "Arda often plays volleyball and rarely goes swimming.", "Arda sometimes goes swimming and often plays volleyball.", "Arda often goes swimming and sometimes plays volleyball."],
  veri="Yüzme pazartesi, çarşamba, cuma (3 gün → often); voleybol cumartesi, pazar (2 gün → sometimes)."),
14: onar("'Usually'nin 'always'den daha sık olduğunu düşünür.", "Orta sıradaki 'sometimes' ile 'usually'nin yerini değiştirir.", "Sıralamayı istenenin tersine, en azdan en çoğa yapar.", "A",
  veri="Ölçek: always (%100) > usually > sometimes > never (%0); istenen yön en çoktan en azadır."),
16: yen("KG15", "sakin saatlerde spor salonu", "7 ve 18 ile aynı 'çizelgeden kişi bul' işi",
  "Mr Uçar wants to go to the gym at a quiet time. He calls the gym, and the receptionist says:\n\n<i>\"The gym is usually crowded after five on weekdays. It is always full on Saturdays. On weekday mornings there is hardly ever a crowd.\"</i>\n\nThen he looks at the sign on the gym's website.\n\n**When should Mr Uçar go to the gym?**",
  sec("B", "on Wednesday at 9 a.m.", [
    ("on Monday at 10 a.m.", "'Weekday mornings' bilgisini uygular, tabeladaki kapalı günü görmez."),
    ("on Friday at 6 p.m.", "Hafta içi olmasını yeterli sayar; beşten sonra salon genellikle kalabalıktır."),
    ("on Saturday at 9 a.m.", "Sabah saatini seçer; cumartesi salon her zaman doludur.")]),
  "Sakin zaman konuşmadan, açık gün tabeladan bulunur; iki bilgi birleştirilir.", "Hafta içi sabahları 'hardly ever a crowd'; pazartesi kapalı.", "Hem sakin hem açık olan zaman çarşamba 09.00'dur.",
  lambda y: F.afis(y, "FIT CITY GYM", [("Monday", "closed"), ("Tuesday – Friday", "7 a.m. – 10 p.m."), ("Weekend", "8 a.m. – 8 p.m.")], renk="#1D2A33", boy=40), "afiş", "Salonun kapalı olduğu gün yalnız tabeladadır."),
17: onar("Pazar günleri maç izlediğini duymaz; televizyonu sevmediğini varsayar.", "Futbol maçı izlemeyi futbol oynamakla karıştırır.", "Pazar günkü maçlardan, hafta içi maç olmadığı sonucunu çıkarır.", "A"),
18: yen("KG10", "şampiyonlar tatlı yer mi?", "3 ve 7 ile aynı haftalık çizelge",
  "Yusuf says, \"Champions never eat sweets.\" Then a sports podcast talks about four young people from his town:\n\n<i>\"Derin never touches chocolate. Bora loves cakes and eats them every day. Kaan rarely eats sweets, but he likes ice cream. Ezgi sometimes has a big ice cream after training.\"</i>\n\nYusuf looks at the list of the town's sportspeople, too.\n\n**Who shows that Yusuf is wrong?**",
  sec("D", "Ezgi", [
    ("Derin", "Şampiyondur ama hiç tatlı yemez; Yusuf'un sözünü destekler."),
    ("Bora", "En çok tatlı yiyen kişiyi seçer; listede spor yapmadığı görülür."),
    ("Kaan", "Tatlı yemesini yeterli sayar; hiç madalyası yoktur, şampiyon değildir.")]),
  "'Champions never eat sweets' cümlesini ancak tatlı yiyen bir şampiyon çürütür.", "Listede şampiyonlar Derin ve Ezgi. Derin 'never', Ezgi 'sometimes has a big ice cream'.", "Hem şampiyon olan hem tatlı yiyen kişi Ezgi'dir.",
  lambda y: F.tablo(y, "Young people of our town", ["Name", "Sport", "Champion?"], [["Derin", "tennis", "Y"], ["Bora", "no sport", "N"], ["Kaan", "running", "N"], ["Ezgi", "judo", "Y"]], renk="#C0392B", boy=36), "tablo", "Kimin şampiyon olduğu yalnız listededir.", "zor"),
19: onar("'Twice a week' yerine her gün der, 'never stay up late' cümlesini ters anlar.", "'Usually do my homework' cümlesini olumsuza çevirir, spor bilgisi doğru olduğu için seçer.", "Spor ile ödevin sıklık zarflarını yer değiştirir.", "C",
  sonuc="Salı ve perşembe haftada iki gündür, 'never stay up late' da her zaman erken yatmak demektir. Cevap C."),
20: onar("'I love cycling' cümlesine aykırı olarak hiç binmediğini söyler.", "'Almost every day' ifadesini 'neredeyse hiç' diye anlar.", "Neredeyse her günü haftada bir iki gün sanır.", "D",
  veri="'I ride my bike almost every day' cümlesi haftada beş altı günü anlatır; her gün olmadığı için 'always' da gerekmez."),
}
O = {
1: dict(karar="onar", kurgu="KG7", parts=[
  ("Complete the sentence with a frequency adverb: Ayşe ______ goes swimming.", "often", 2, None),
  ("Complete the sentence with a frequency adverb: Kerem ______ plays chess.", "never", 2, None),
  ("Yusuf says, \"I always ride my bike, and Ayşe always goes swimming.\" Decide which part is wrong. Explain with the number of days.", "The second part is wrong. Ayşe goes swimming only three days a week, so she often goes swimming.", 6, (3, "Yanlış bölümü bulup gün sayısını ya da doğru zarfı yazmayan cevap 3 puan alır."))]),
2: dict(karar="yenile", kurgu="KG5", baglam_alani="makinistin günü", neden="T4 ile aynı radyo metni", uyaran="metin",
  kok="Rıza Bey is a train driver between Ankara and Konya. He talks about his work in a podcast:\n\n<i>\"I always drink coffee before I start, because I must be awake. I often see foxes near the railway in the morning. I rarely have lunch at home, because I'm on the train. I never use my phone when I drive.\"</i>",
  parts=[
  ("Write what Rıza Bey often sees in the morning.", "He often sees foxes (near the railway).", 2, None),
  ("Explain why he rarely has lunch at home.", "Because he is on the train at lunch time.", 3, (1, "\"Because he works\" yazıp trende olduğunu belirtmeyen cevap 1 puan alır.")),
  ("His daughter wants to ask him something at noon, when he is driving. Decide if she should call him. Give a reason with a frequency adverb.", "She shouldn't call him because he never uses his phone when he drives.", 5, (3, "Aramaması gerektiğini yazıp gerekçede 'never' zarfını kullanmayan cevap 3 puan alır."))]),
3: dict(karar="onar", kurgu="KG3", parts=[
  ("Write the number of students who never go swimming.", "Seven.", 2, None),
  ("Write two sentences about the pie chart. Use two different frequency adverbs.", "Three students always go swimming. Nine students sometimes go swimming.", 4, (2, "Grafiğe uygun yalnız bir cümle yazan cevap 2 puan alır.")),
  ("The headteacher says, \"Most students in 7-B never go swimming.\" Decide if the pie chart supports this sentence. Explain with numbers.", "It doesn't. Only seven of the twenty-four students never go swimming.", 4, (2, "Cümlenin yanlış olduğunu yazıp 7 ve 24 sayılarını kullanmayan cevap 2 puan alır."))]),
4: dict(karar="yenile", kurgu="KG4", baglam_alani="akıllı saat kaydı", neden="O1 ile aynı haftalık çizelge", uyaran="tablo",
  kok="Kaan talks about his habits to the school doctor:\n\n<i>\"(1) I usually sleep eight hours at night. (2) I always walk to school. (3) I rarely look at my phone in bed.\"</i>\n\nThe doctor compares his words with the report of his smart watch.",
  parts=[
  ("Write the number of the sentence that matches the report.", "Sentence 2.", 2, None),
  ("Correct the other two sentences. Use a different frequency adverb in each.", "I sometimes sleep eight hours at night. I usually look at my phone in bed.", 5, (3, "İki cümleden yalnız birini rapora uygun zarfla düzelten cevap 3 puan alır.")),
  ("Explain why Kaan can't sleep eight hours. Use one piece of information from the report.", "He looks at his phone in bed on six nights a week, so he sleeps late.", 3, (1, "\"He sleeps late\" yazıp rapordaki telefon bilgisini kullanmayan cevap 1 puan alır."))],
  gorsel_islev="Kaan'ın gerçek alışkanlıkları yalnız saat raporundadır.",
  g=lambda y: F.tablo(y, "SMART WATCH · Kaan's week", ["Habit", "This week"], [["sleeping 8 hours", "2 nights out of 7"], ["walking to school", "5 school days out of 5"], ["phone in bed", "6 nights out of 7"]], renk="#1D2A33", boy=38)),
5: dict(karar="onar", kurgu="KG14", parts=[
  ("Write the adverbs in order from 100% to 0%.", "always – usually – often – sometimes – rarely – never", 4, (2, "Yalnız iki komşu zarfın yerini değiştiren sıralama 2 puan alır.")),
  ("Your friend brushes his teeth thirteen times a week, not fourteen. Choose the best adverb for him and explain your choice.", "\"Usually\", because he misses it only once. / He doesn't do it every time, so \"always\" is wrong.", 3, (1, "Doğru zarfı yazıp 13 ile 14'ü karşılaştırmayan cevap 1 puan alır.")),
  ("Write a sentence about yourself. Use two of the adverbs.", "I always brush my teeth, but I rarely eat fast food.", 3, (1, "Tek zarf kullanan ya da zarfı fiilden sonra yazan cümle 1 puan alır."))]),
}
