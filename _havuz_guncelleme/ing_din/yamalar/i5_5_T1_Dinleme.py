# İngilizce 5 · 5_T1_Dinleme
BIRIM = "5_T1_Dinleme"
import re as _re, yama as _Y
_B = {t: {q["no"]: q for q in _Y.taban(_Y.yollar("i5", BIRIM)[t])["sorular"]} for t in "TO"}
T, O, BT, BO = {}, {}, [], []
def on(no, kg, kok=None, ilke=None, veri=None, sonuc=None, sil=(), s=None, **cd):
    """onar: harfle verilen gerekçeler değişir, ötekiler kalır; sil: silinecek alanlar."""
    q = _B["T"][no]; ek = {k: cd.pop(k) for k in ("istem", "g", "gorsel", "gorsel_islev", "uyaran", "belge") if k in cd}
    d = dict(karar="onar", kurgu=kg, celdiriciler={**q["celdiriciler"], **cd}, **ek)
    for a, v in (("kok", kok), ("ilke", ilke), ("veri", veri), ("sonuc", sonuc), ("secenekler", s)):
        if v: d[a] = v
    for a in sil: d[a] = None
    T[no] = d
def ye(no, kg, alan, neden, kok, dogru, celd, coz, g=None, isl=None, uy="metin", **k):
    """yenile: cevap harfi tabandan alınır; celd = 3 (şık, gerekçe); coz = (ilke, veri, sonuç)."""
    q = _B["T"][no]
    d = dict(karar="yenile", kurgu=kg, baglam_alani=alan, beceri=alan, tip=("Görselli · " if g else "Bağlam · ") + alan, neden=neden, kok=kok,
             kok_tipi="olumsuz" if "NOT" in kok else "olumlu", uyaran=uy, **sec(q["cevap"], dogru, celd), ilke=coz[0], veri=coz[1], sonuc=coz[2])
    for a in ("belge", "tablo", "metin", "secenek_sutun"):
        if a in q: d[a] = None
    if g: d.update(g=g, gorsel_islev=isl)
    elif "gorsel" not in k: d["gorsel"] = None
    d.update(k); T[no] = d
def oy(no, kg, parts, karar="onar", **k):
    """parts: (görev|None, beklenen|None, puan|None, (puan, metin)|None|'='); None tabandaki değeri, '=' tabandaki kısmi puanı korur."""
    q = _B["O"][no]; out = []
    for i, (kok, bek, puan, ks) in enumerate(parts):
        b = q["parts"][i] if i < len(q["parts"]) else {}
        if ks == "=":
            m = _re.sub(r"^\S+ KISMİ PUAN:\s*", "", b["puanlama"]["kismi"]); ks = (max(int(x) for x in _re.findall(r"(\d+) puan", m)), m)
        out.append((f"**{kok}**" if kok else b["kok"], bek or b["beklenen"], puan or b["puan"], ks))
    d = dict(karar=karar, kurgu=kg, parts=out)
    if karar == "yenile":
        for a in ("belge", "tablo", "metin"):
            if a in q: d[a] = None
        if "g" not in k: d["gorsel"] = None
    d.update(k); O[no] = d
BT = [2, 3, 6, 7, 9, 12, 14, 15]
on(1, "KG8", istem="A school gate on a sunny morning. A boy aged 11 in an orange T-shirt with a blue school bag walks towards the open gate and waves. A female teacher in a grey jacket stands next to the gate, turns to him and smiles. The full gate and both people are visible, feet on the ground. Leave empty white space above the boy and above the teacher for speech bubbles. Do not draw speech bubbles or any writing.")
on(4, "KG15", istem="A school garden on a sunny day during a celebration. Strings of small red flags and coloured balloons tied to the trees and to the school wall. Six students aged 11 in school uniforms stand in two rows and sing; each holds a small red paper flag. A male teacher in a dark suit stands in front of them next to a microphone on a stand. All balloons are tied, nothing floats in the air. Do not draw any writing, numbers or dates.")
ye(5, "KG15", "görüntülü sınıf buluşması", "13 ve 18 ile aynı 'Where are you from?' diyaloğu",
  "It is a winter morning. The students of 5/A meet children from three other countries in a video call. One of the children says:\n<i>\"Good afternoon, friends! My name is Min. It's four o'clock here, and my lessons finish now.\"</i>\nThe clocks on the classroom screen show the time in each country.\n\n**Which country is Min in?**",
  "South Korea", [("Türkiye", "Görüşmenin yapıldığı ülkeyi seçer; Ankara'da saat 10.00'dur."), ("Brazil", "04.00'ü görür ama orada gece olduğunu, 'Good afternoon' denmeyeceğini düşünmez."), ("the UK", "Ekrandaki 07.00 sabahtır; konuşmadaki 'four o'clock' ile tutmaz.")],
  ("Konuşmadaki saat ile günün bölümü (afternoon) birlikte kullanılır.", "Four o'clock + good afternoon = 16.00. Ekranda 16.00 yalnız Seoul'da var; 04.00 gecedir.", "Min, Güney Kore'dedir."),
  lambda y: F.tablo(y, "WORLD CLOCK", ["City", "Time"], [["Ankara, Türkiye", "10.00"], ["Seoul, South Korea", "16.00"], ["Brasília, Brazil", "04.00"], ["London, the UK", "07.00"]], boy=46, renk="#34507A"), "Ülkelerdeki saat yalnız ekrandadır.", "tablo")
ye(8, "KG17", "okulda tahliye tatbikatı", "16 ve 11 ile aynı yer resimleri; sıra resimden bellidir",
  "It is ten o'clock, and the school bell rings three times. The students hear the principal's voice.\n<i>Principal:</i> \"This is a practice, so don't worry! First, leave your bags on your desks. Then, line up at the door, nice and straight. After that, walk to the garden. Please don't run. In the garden, your teachers count you.\"\n\n**What do the students do just after they line up?**",
  "They walk to the garden.", [("They leave their bags.", "Çantaları bırakmak sıraya girmekten önceki iştir; 'First' sözcüğünü atlar."), ("They run to the garden.", "Bahçeye gidileceğini anlar ama 'Please don't run' uyarısını kaçırır."), ("They count the teachers.", "Sayma işini duyar, kimin kimi saydığını karıştırır.")],
  ("First, then, after that sözcükleri olayların sırasını bildirir.", "Then: line up at the door → After that: walk to the garden.", "Sıraya girdikten hemen sonra bahçeye yürürler."))
on(10, "KG7", B="Yüzde 40'ı yarı sanır ve Yusuf ile Ayşe'nin yorumlarını sınamaz.", C="Ece'yi doğru sayar; yüzde 25 ile yüzde 20'yi de karşılaştırmaz.", D="Ayşe'nin yorumundaki toplamayı yapmaz: 20 + 15 = 35, 40'tan küçüktür.")
ye(11, "KG5", "yağmurda maç değişikliği", "2 ve 20 ile aynı 'konuşma nerede geçiyor?' sorusu",
  "The poster shows today's match. Then the players listen to a voice message from their coach.\n<i>Coach:</i> \"Hi, team! It's raining, so we can't play on the sports field. Come to the sports hall. The match is at three o'clock, not four. Wear the same T-shirts!\"\n\n**Which information is correct after the coach's message?**",
  "sports hall – 3 p.m. – red T-shirts", [("sports field – 3 p.m. – red T-shirts", "Saatin değiştiğini duyar, yağmur yüzünden yerin de değiştiğini kaçırır."), ("sports hall – 4 p.m. – red T-shirts", "Yeni yeri duyar ama 'not four' sözünü saat bilgisi sanır."), ("sports hall – 3 p.m. – blue T-shirts", "'The same T-shirts' sözünü afişteki renkle birleştirmez.")],
  ("Mesajda değişen bilgiler yenilenir, değişmeyen bilgi afişten alınır.", "Yer: sports hall; saat: 3, not 4; tişört: same → afişte red.", "Doğru bilgi: spor salonu, 3 p.m., kırmızı tişört."),
  lambda y: F.afis(y, "5/A – 5/C FOOTBALL MATCH", [("Place", "sports field"), ("Time", "4 p.m."), ("Wear", "red T-shirts")], boy=46), "Tişört rengi ve eski bilgiler yalnız afiştedir.", "afiş")
ye(13, "KG10", "halk oyunları kulübü konuşması", "5 ve 18 ile aynı tanışma diyaloğu",
  "Emre says, \"The folk dance club is only for girls.\" Then the club teacher talks to the class:\n(I) \"We meet on Tuesdays after school.\"\n(II) \"We wear beautiful costumes.\"\n(III) \"Ten boys and eight girls dance in our club.\"\n(IV) \"Our first show is on 29 October.\"\n\n**Which sentence shows that Emre is wrong?**",
  "III", [("I", "Toplanma gününü söyler; kulübe kimlerin katıldığını anlatmaz."), ("II", "Güzel giysilerin yalnız kızlar için olduğunu varsayar; cümle bunu söylemez."), ("IV", "Gösterinin tarihini verir; kulüp üyeleri hakkında bilgi içermez.")],
  ("Bir genellemeyi çürütmek için ona uymayan bir bilgi gerekir.", "Emre: only for girls. Öğretmen: ten boys … dance in our club.", "Kulüpte on erkek öğrenci olduğunu söyleyen III. cümle Emre'yi yanlışlar."), gorsel=None)
ye(16, "KG9", "okul santralinin kaydı", "8 ve 11 ile aynı kulüp ve yer panelleri",
  "Ece's father calls the school to visit the secretary, but he hears this recording:\n<i>\"Welcome to Cumhuriyet Secondary School. The secretary's room is on the first floor. The school is open from 8.30 to 4 p.m. on weekdays. Bring your ID card with you. Thank you!\"</i>\n\n**Which question does he still need to ask?**",
  "What is the secretary's name?", [("Which floor is the room on?", "Kayıtta 'on the first floor' bilgisi vardır; bunu duymamış."), ("What time does the school close?", "Kapanış saati 'to 4 p.m.' sözüyle verilmiştir; saat aralığını anlamaz."), ("What should I bring with me?", "'Bring your ID card' cümlesini kaçırır; ne getireceği söyleniyor.")],
  ("Sorulması gereken bilgi, kayıtta bulunmayan bilgidir.", "Kayıtta kat, saat ve kimlik kartı var; sekreterin adı yok.", "Baba, sekreterin adını sormalıdır."))
on(17, "KG15", kok="On 28 October, the students hear an announcement. The announcer shows a clock on the screen.\n<i>Announcer:</i> Good morning, students! Tomorrow is 29 October, Republic Day. Please wear your school uniforms and bring a Turkish flag. The celebration in the school garden starts at this time in the morning. Don't be late!\n\nI. The celebration is in the school garden.\nII. The students wear their own clothes.\nIII. The celebration starts at ten o'clock.\n\n**Which statements about the announcement are correct?**",
  B="Ekrandaki saatin 10.00'ı gösterdiğini okumaz, III. cümleyi atlar.", C="'School uniforms' sözünü öğrencilerin kendi giysileri sanır, yeri de atlar.", D="Yeri ve saati bulur ama okul forması bilgisini yanlış anlar.",
  veri="Yer: school garden. Giysi: school uniforms. Ekrandaki saat: 10.00.", sonuc="I ve III doğru; öğrenciler forma giyeceği için II yanlıştır.")
ye(18, "KG3", "okul seslerini kaydetme", "5 ve 13 ile aynı tanışma diyaloğu",
  "Zeynep records different voices at school for her technology club. Now her friends listen to Recording 3 and guess the speaker.\n\n**Who is probably speaking in the recording?**",
  "the coach", [("the secretary", "Okulda çalışan herkesin böyle konuşabileceğini düşünür; koşma ve takım sözünü kaçırır."), ("the librarian", "Kütüphanede bağırmak yasaktır; kayıtta yüksek ses ve koşu var."), ("the doctor", "'Drink some water' sözünü sağlık öğüdü sanır, takım ipucunu görmez.")],
  ("Konuşan kişi, kullandığı sözcüklerden ve seslerden çıkarılır.", "Whistle (düdük), 'Run', 'team', 'Pass the ball' spor çalışmasını gösterir.", "Konuşan kişi takımın antrenörüdür."),
  lambda y: F.belge(y, "Recording 3", "(a whistle)\n\"Run, Emre, run! Pass the ball to Ali!\n(a whistle)\nGreat job, team! Now drink some water.\"", boy=46, renk="#4A7FC1"), "Kaydın dökümü yalnız görseldedir.", "belge")
on(19, "KG18", A="Kitabın hayvanlarla ilgili olduğunu söyleyen Ece'yi doğru sayar; konu ülkelerdir.", C="Rafların olduğu yeri kantin sanır, Ali'nin doğru yorumunu atlar.", D="Ali ve Can'ı doğrular ama Ece'nin yorumundaki kitap konusunu sınamaz.")
ye(20, "KG8", "film kulübünde seçim", "2 ve 11 ile aynı yer tahmini",
  "Three friends in the film club want to watch a film together. The list on the wall shows this week's films.\n<i>Defne:</i> I don't like long films. Two hours is too long for me!\n<i>Can:</i> I'm busy on Mondays.\n<i>Ece:</i> I love films about animals.\n\n**Which film is good for all of them?**",
  "Little Fox", [("Star Boy", "Gün ve süre uyar ama film uzayla ilgilidir; Ece'nin isteğini atlar."), ("Brave Dog", "Hayvan filmi ve kısadır ama pazartesidir; Can'ın sözünü kaçırır."), ("Ocean Friends", "Hayvan filmidir ve günü uyar ama 150 dakikadır; Defne'yi unutur.")],
  ("Üç kişinin isteği aynı filmde birlikte aranır.", "Defne: kısa film; Can: pazartesi değil; Ece: hayvan. Little Fox: çarşamba, 70 dakika, bir tilki.", "Üç koşulu da sağlayan film Little Fox'tur."),
  lambda y: F.tablo(y, "FILM CLUB · THIS WEEK", ["Film", "Day", "Minutes", "About"], [["Star Boy", "Wednesday", "70", "space"], ["Brave Dog", "Monday", "60", "a dog"], ["Ocean Friends", "Wednesday", "150", "sea animals"], ["Little Fox", "Wednesday", "70", "a fox"]], boy=40), "Filmlerin günü, süresi ve konusu yalnız listededir.", "tablo")
oy(1, "KG15", [("Find Ali's place on the school map. Write its letter and its name.", None, None, (1, "Yalnız D harfini ya da yalnız \"sports field\" adını yazan cevap 1 puan alır.")),
  ("Find Zeynep's place on the school map. Write its letter and its name.", None, None, (1, "Yalnız A harfini ya da yalnız \"library\" adını yazan cevap 1 puan alır.")), (None, "You must be quiet. / You can't eat or drink. / Don't use your phone.", None, "=")])
oy(2, "KG15", [(None, None, None, (1, "Yalnız ayı (April) ya da yalnız günü (23) yazan cevap 1 puan alır.")), (None, None, None, "="), (None, None, None, "="),
  ("It rains on 23 April. Write the time of the event that has a problem and explain why.", "11.00 – The folk dances. They are in the school garden.", 3, (1, "Halk oyunlarını ya da 11.00'i yazıp bahçede olduğunu belirtmeyen cevap 1 puan alır."))])
oy(3, "KG8", [("Write the club on Wednesday.", None, None, None), ("Write the day without a club.", None, None, None), ("Write two words you can hear in the talk about these clubs.", None, None, "="),
  ("Emre can't come before four o'clock. Write the club he can join and explain why.", "The football club. It starts at four o'clock. (The other clubs start at 3.30.)", 3, (1, "Futbol kulübünü bulup saat bilgisini yazmayan cevap 1 puan alır."))])
oy(4, "KG15", [(None, None, None, "="), ("Explain why Can likes the lab. Write one sentence.", None, None, (1, "\"Experiments\" sözcüğünü yazıp cümle kurmayan cevap 1 puan alır.")), ("Write about yourself: your favourite place at school and your club (2–3 sentences).", None, None, "=")])
oy(5, "KG7", [("Write the club that has the most members.", None, None, None), ("Write the club that has the fewest members.", None, None, None),
  ("Six new students join the art club. Explain if it is now bigger than the science club. Use the numbers.", "Yes. 7 + 6 = 13, and the science club has 11 members.", 4, (2, "13 sayısını bulup bilim kulübünün 11 üyesiyle karşılaştırmayan cevap 2 puan alır.")), ("Write which club you want to join. Give a reason.", "I want to join the music club because I love playing the guitar.", 4, (2, "Kulübü yazıp neden belirtmeyen cevap 2 puan alır."))])
