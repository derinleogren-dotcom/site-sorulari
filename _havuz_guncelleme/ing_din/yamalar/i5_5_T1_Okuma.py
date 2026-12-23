# İngilizce 5 · 5_T1_Okuma
BIRIM = "5_T1_Okuma"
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
    for i, (kok, bek, puan, ks, *j) in enumerate(parts):   # 5. öğe: tabandaki alt soru sırası
        i = j[0] if j else i; b = q["parts"][i] if i < len(q["parts"]) else {}
        if ks == "=":
            m = _re.sub(r"^\S+ KISMİ PUAN:\s*", "", b["puanlama"]["kismi"]); ks = (max(int(x) for x in _re.findall(r"(\d+) puan", m)), m)
        out.append((f"**{kok}**" if kok else b["kok"], bek or b["beklenen"], puan or b["puan"], ks))
    d = dict(karar=karar, kurgu=kg, parts=out)
    if karar == "yenile":
        for a in ("belge", "tablo", "metin"):
            if a in q: d[a] = None
        if "g" not in k: d["gorsel"] = None
    d.update(k); O[no] = d
BT = [6, 7, 9, 14, 17, 18, 19]
on(1, "KG18", sil=["belge"], A="Afişteki gün ve saati maç programı sanır; gitar ve şarkıyı görmez.", B="Panodaki her yazıyı kural sanır; afiş 'Join us!' diye davet ediyor.", C="Şarkı söylemeyi tören sanır; afişte bayram adı ve tarih yoktur.")
ye(2, "KG3", "konferans salonu duyurusu", "simgeli kural afişi beş birimde aynı",
  "Two classes are going to watch a show in the conference hall. Their teachers read the notice on the door first.\n\nI. The students can watch a show there on a Monday.\nII. The students mustn't drink fruit juice in the hall.\nIII. A four-year-old child can't go in alone.\n\n**According to the notice, which statements are correct?**",
  "II and III", [("I only", "'Closed on Mondays' bilgisini tersine anlar, öteki kuralları okumaz."), ("I and II", "İçecek yasağını bulur ama pazartesi salonun kapalı olduğunu kaçırır."), ("III only", "Yaş kuralını bulur, meyve suyunun da bir içecek olduğunu düşünmez.")],
  ("Kural genel söylenir; örnek duruma öğrenci uygular (fruit juice → drink, four → under six).", "Closed on Mondays → I yanlış. No food or drinks → II doğru. Under six: with an adult → III doğru.", "II ve III doğrudur."),
  lambda y: F.belge(y, "CONFERENCE HALL", "Closed on Mondays.\nNo food or drinks in the hall, please.\nChildren under six must come with an adult.", boy=48, renk="#D9574F"), "Salonun kuralları yalnız duyurudadır.", "duyuru")
on(3, "KG18", sil=["belge"], B="Kulüp satırını okumaz; kartta resim değil bilim kulübü yazar.", C="Okulun adındaki 'Atatürk' sözcüğünü Zeynep'in soyadı sanır.", D="Sınıf satırındaki 5/C bilgisini kaçırır, ilk cümleyi yanlış sayar.")
ye(4, "KG15", "teyzenin kartpostalı", "Sözcük biriminde de olan 'from Italy → Italian' boşluğu",
  "Can gets a postcard from his aunt Sevgi. She is travelling this week.\n\n**Which countries does Can's aunt visit, in the correct order?**",
  "France – Italy – Türkiye", [("Italy – France – Türkiye", "İki yeri bulur ama 'now' ve 'on Thursday' sözcüklerinin sırasını karıştırır."), ("Spain – Italy – Türkiye", "Eyfel Kulesi'nin İspanya'da olduğunu sanır; kule Fransa'dadır."), ("France – Spain – Türkiye", "Roma'yı İspanya'da bir şehir sanır; Roma İtalya'dadır.")],
  ("Yer adından ülke bulunur, zaman sözcükleri sırayı verir.", "Now: the Eiffel Tower → France. Thursday: Rome → Italy. Sunday: İzmir → Türkiye.", "Sıra Fransa, İtalya, Türkiye'dir."),
  lambda y: K8.sayfa(y, "Dear Can,", "I'm at the Eiffel Tower now. It's very tall! On Thursday, I'm going to Rome by train. On Sunday, I'm coming home to İzmir. See you there!\nLove, Aunt Sevgi", tur="mektup", boy=46), "Teyzenin gezdiği yerler ve günler yalnız karttadır.", "kartpostal")
on(5, "KG17", sil=["belge"])
ye(8, "KG8", "teknoloji kulübü başvurusu", "7 ve 16 ile aynı ikonlu kulüp çizelgesi",
  "The technology club is looking for new members. Four students read the poster.\n\n**Who can join the club?**",
  "Zeynep: \"I'm in 5/C. I'm free on Thursdays, but I haven't got a computer.\"", [("Ali: \"I'm in 7/A. I'm free on Thursdays, and I've got a new computer.\"", "Gün uyar ama afiş yalnız 5 ve 6. sınıfları çağırıyor."), ("Emre: \"I'm in 6/B. I go to a music lesson on Thursdays after school.\"", "Sınıfı uyar, kulüp gününde müzik dersi olduğunu gözden kaçırır."), ("Elif: \"I'm in 5/A. I'm free on Tuesdays, but I'm busy on Thursdays.\"", "Boş günü salı; öğrenci 'free' sözcüğünü görüp günü okumaz.")],
  ("Afişteki her koşul öğrencinin sözüyle tek tek karşılaştırılır.", "Year 5 or 6; free on Thursdays; you don't need a computer. Zeynep: 5/C, perşembe boş; bilgisayar gerekmiyor.", "Koşulları sağlayan tek öğrenci Zeynep'tir."),
  lambda y: F.belge(y, "TECHNOLOGY CLUB · We make robots!", "New members, welcome!\n- You must be in Year 5 or Year 6.\n- You must be free on Thursdays after school.\n- You don't need a computer.", boy=46, renk="#4A7FC1"), "Katılma koşulları yalnız afiştedir.", "afiş")
on(10, "KG4", sil=["belge"], A="Mektubun konusunu bildirir: Cumhuriyet Bayramı okulda kutlanacak.", B="Törenin saatini ve yerini verir; velilerin bilmesi gerekir.", D="Velilerden istenen işi söyler: öğrenciler forma ile gelmeli.")
ye(11, "KG15", "okul sitesinde arama", "1 ve 16 ile aynı kulüp afişleri",
  "Ece is preparing a short talk about 30 August. She finds four links on the school website, but she has time to read only one of them.\n\n**Which link should Ece open?**",
  "Link 2", [("Link 1", "Cumhuriyet Bayramı 29 Ekim'dir; iki bayramın tarihini karıştırır."), ("Link 3", "Çocuk Bayramı 23 Nisan'dır; ağustos ayıyla ilgisi yoktur."), ("Link 4", "Gençlik ve Spor Bayramı 19 Mayıs'tır; başlıktaki sayıya bakmaz.")],
  ("Başlıklar hızlıca taranır; aranan tarih, bayramın adıyla eşlenir.", "30 August = Victory Day. Öteki başlıklar 29 October, 23 April ve 19 May ile ilgilidir.", "Ece ikinci bağlantıyı açmalıdır."),
  lambda y: F.tablo(y, "SCHOOL WEBSITE · National days", ["Link", "Title"], [["1", "Republic Day: our songs"], ["2", "Victory Day: Atatürk and his army"], ["3", "Children's Day: guests from Spain"], ["4", "Youth and Sports Day: photos"]], boy=44, ilk_gen=200, renk="#34507A"), "Bağlantıların başlıkları yalnız ekrandadır.", "web sayfası")
ye(12, "KG3", "kayıp matara ilanı", "görselde ipucu olmayan başlık tahmini; 'yeni kulüp' cevabı metinde hazır",
  "There is a new note on the notice board near the canteen.\n<i>\"Hello, everyone! My water bottle is red, and there is a cat on it. I think it is in the sports hall, but I can't see it there. Please bring it to 5/C. Thank you! Zeynep\"</i>\n\n**Why does Zeynep write this note?**",
  "She wants to get her bottle back.", [("She wants to sell her red bottle.", "Matara tanıtıldığı için satış ilanı sanır; notta fiyat yoktur."), ("She wants to show her new cat.", "'A cat on it' sözünü gerçek bir kedi sanır; kedi bir resimdir."), ("She wants to go to the sports hall.", "Yer adını görür, spor salonunun yalnız aranan yer olduğunu kaçırır.")],
  ("Notun amacı, yazanın okurlardan istediği şeyden bulunur.", "'I can't see it there' ve 'Please bring it to 5/C' cümleleri kaybolan eşyayı geri istediğini gösterir.", "Zeynep matarasını geri almak istiyor."))
on(13, "KG7", A="İngiltere 5, Almanya 4'tür; II. yargıyı grafikte karşılaştırmaz.", B="4 + 3 + 5 = 12 toplamını yapmaz, III. yargıyı atlar.", D="Türkiye sütununun (10) en uzun olduğunu gözden kaçırır.")
ye(15, "KG8", "kantinde ülkeler haftası", "resim ile notun aynı sözcüğü taşıması; 6 ile aynı eşleme",
  "It is Countries Week in the school canteen. Yusuf brings his own lunch on Mondays and Tuesdays, and he can't eat fish.\n\n**Which food does Yusuf buy from this menu?**",
  "potatoes and eggs", [("pizza with cheese", "Balık içermez ama pazartesi menüsüdür; o gün yemeğini evden getirir."), ("beans and rice", "Salı günü de evden yemek getirdiğini unutur."), ("fish and rice", "Çarşambayı doğru seçer, balık yiyemediğini hesaba katmaz.")],
  ("Metindeki iki koşul (gün ve yiyecek) menüde birlikte aranır.", "Pazartesi ve salı elenir; çarşamba fish. Kalan: perşembe, Spain – potatoes and eggs.", "Yusuf perşembe günü patates ve yumurta alır."),
  lambda y: F.tablo(y, "COUNTRIES WEEK · LUNCH", ["Day", "Country", "Food"], [["Monday", "Italy", "pizza with cheese"], ["Tuesday", "Mexico", "beans and rice"], ["Wednesday", "Japan", "fish and rice"], ["Thursday", "Spain", "potatoes and eggs"]], boy=44, renk="#E08A3C"), "Günlerin yemekleri yalnız menüdedir.", "menü")
ye(16, "KG5", "çevre kulübü gezisi", "7 ve 8 ile aynı kulüp ve gün eşlemesi",
  "Kerem is in the environment club. He reads the club's notice on Thursday. On Friday evening, he looks at the weather on his phone: \"Saturday: rain all day.\"\n\n**What should Kerem do on Saturday?**",
  "He should be at the museum at eleven.", [("He should be at the school gate at nine.", "Notun ilk bölümünü uygular, yağmur planını okumaz."), ("He should be at the museum at nine.", "Yeni yeri bulur ama saati ilk plandan alır."), ("He should stay at home all day.", "Yağmurda gezinin tamamen iptal olduğunu sanır; not başka plan veriyor.")],
  ("Duyurudaki iki plandan hangisinin geçerli olduğunu hava durumu belirler.", "Hava: rain → 'Rainy day' planı: science museum, 11 a.m.", "Kerem saat on birde müzede olmalıdır."),
  lambda y: F.tablo(y, "ENVIRONMENT CLUB · Saturday trip", ["Weather", "Plan"], [["Sunny day", "We plant trees. Meet at the school gate at 9 a.m."], ["Rainy day", "We visit the science museum. Meet at the museum at 11 a.m."]], boy=44, ilk_gen=340, renk="#6BAA5A"), "İki planın yeri ve saati yalnız duyurudadır.", "duyuru")
on(20, "KG17", B="Okulu anlatan cümleyi yaş ve sınıf bilgisinden önceye koyar.", C="Selam ve ad vermeden yaşını yazarak başlar.", D="'Please write soon' kapanış cümlesini okul bilgisinden önceye koyar.")
oy(1, "KG15", [(None, None, None, None), (None, None, None, None),
  ("Write his school and his nationality.", None, None, (2, "Yalnız okul adını (Gazi Secondary School) ya da yalnız milliyeti (Turkish) yazan cevap 2 puan alır.")),
  ("The teacher wants to give the card back at 3.30. Write one place where she can look for this student. Give a reason from the card.", "In classroom 5/D, because he is in 5/D. / At the drama club, because he is in this club.", 3, (1, "Uygun bir yer yazıp karttan neden göstermeyen cevap 1 puan alır."))])
oy(2, "KG18", [(None, None, None, None), (None, None, None, "="), (None, None, None, "=")])
oy(3, "KG7", [("Write the most popular food or drink.", None, None, None), ("Write the least popular food or drink.", None, None, None),
  ("The canteen wants to stop selling one thing. Write which one and explain your answer with a number from the graph.", "Fruit juice, because only five students buy it.", 4, (2, "Meyve suyunu yazıp grafikteki sayıyı vermeyen cevap 2 puan alır.")),
  ("Write one sentence about what you buy at your school canteen.", "I buy a sandwich and fruit juice.", 2, (1, "Yalnız yiyecek adı yazan cevap (\"sandwich\") 1 puan alır."))])
oy(4, "KG17", [(None, None, None, (1, "\"She is bad\" gibi genel bir duygu yazan cevap 1 puan alır.")), ("Explain why Defne is happy now.", None, None, "="), ("Write 2–3 sentences about your feelings at your school. Give a reason.", None, None, "=")])
oy(5, "KG8", [(None, None, None, "="), (None, None, None, "="),
  ("Emre is at the lab door with a sandwich, goggles and a lab coat. Write what he must do before he goes in and why.", "He must finish his sandwich / leave his sandwich outside, because he can't eat in the lab.", 3, (1, "Yalnız \"sandwich\" yazıp ne yapacağını ya da nedenini belirtmeyen cevap 1 puan alır."))])
