"""2. sınıf İngilizce etkinlikleri (1. dönem: ENG.2.1, ENG.2.2, ENG.2.3), ünite başına 4 etkinlik:
E1 Dinleme-sesletim (L1-L4, P1) · E2 Okuma-sözcük (R1-R4, V1) · E3 Yazma (W1-W6, G1) · E4 Konuşma-oyun (S1-S6)."""
import sys
sys.path.insert(0, "/mnt/project-files/ilkokul_etkinlik/ingilizce/_kaynak")
from ing import yol, kart, kartlar, cikti, yaz

S = 2
E = []


def Y(u, v): return yol(S, u, v)
def K(u, v, i, bant=0.0, **k): return kart(S, u, v, i, bant, **k)
def KS(u, v, idx, bant=0.0, **k): return kartlar(S, u, v, idx, bant, **k)
def kaz(kod): return cikti(S, [kod])[0][1]


# ───────────────────────── ENG.2.1 ─────────────────────────
U = "ENG.2.1"
E.append({
 "dosya": "ENG.2.1_E1", "sinif": S, "no": "01",
 "kod": "ENG.2.1.L1–L4 · P1",
 "kazanim": kaz("ENG.2.1.L3"),
 "baslik": "Listen and Point!",
 "sure": "2 ders saati", "bicim": "bireysel",
 "sayfalar": [[
  {"tip": "gorsel", "ikon": "dinle",
   "yonerge": "Listen and number. · Öğretmenini dinle. Duyduğun selamın numarasını resmin altına yaz.",
   "gyuk": 30, "gsutun": 25, "bos_en": 10,
   "gorseller": [dict(x, bos=True, cevap=c) for x, c in zip(KS(U, "V03", range(4), 0.22), ["2", "3", "4", "1"])],
   "cevap": "Sabah: 2 (Good morning) · Öğle: 3 (Good afternoon) · Akşam: 4 (Good evening) · Gece: 1 (Good night)"},
  {"tip": "gorsel", "ikon": "dinle",
   "yonerge": "Listen and number. · Dinle. Kimi duyuyorsan numarasını yaz.",
   "gyuk": 30, "gsutun": 25, "bos_en": 10,
   "gorseller": [dict(x, bos=True, cevap=c) for x, c in zip(KS(U, "V05", [0, 1, 2, 3], 0.2), ["1", "4", "3", "2"])],
   "cevap": "Öğretmen 1 · Müdür 4 · Öğrenci 3 · Doktor 2"},
  {"tip": "gorsel", "ikon": "dinle",
   "yonerge": "Listen. Where are they? · Kerem (K), Ece (E) ve Yusuf’u (Y) dinle. Harflerini doğru yerin altına yaz.",
   "gyuk": 24, "gsutun": 16.6, "bos_en": 10,
   "gorseller": [dict(x, bos=True, cevap=c) for x, c in zip(KS(U, "V06", range(6), 0.2), ["", "K", "Y", "E", "", ""])],
   "cevap": "Kütüphane: K · Kantin: Y · Okul bahçesi: E (sınıf, spor sahası, laboratuvar boş kalır)"},
  {"tip": "metin", "ikon": "konus", "rozet": "Hareketli",
   "yonerge": "Say the chant and clap. · Tekerlemeyi söyle. Kalın yazılan yerde el çırp.",
   "metin": "**Good** morning, good **mor**ning, **how** are you?<br>**I’m** fine, I’m **fine**, and **you**?<br>**Good**bye, good**bye**, **see** you soon!"},
 ], [
  {"tip": "gorsel", "ikon": "dinle",
   "yonerge": "Listen to Ece. What does she do? Draw or write. · Ece’yi dinle. O gün ne yaptığını çiz ya da yaz.",
   "gorsel": Y(U, "V09"), "gyuk": 30,
   "alt": [{"tip": "tablo", "baslik": ["Day · Gün", "Ece …"], "satir_yuk": 10,
            "satirlar": [["Monday", {"cevap": "reads a book (kitap)"}],
                         ["Wednesday", {"cevap": "paints (resim)"}],
                         ["Saturday", {"cevap": "flies a kite (uçurtma)"}]]}],
   "cevap": "Monday: kitap okur · Wednesday: resim yapar · Saturday: uçurtma uçurur"},
  {"tip": "gorsel", "genislik": "yarim", "ikon": "isaretle",
   "yonerge": "Listen. True or false? · Dinle. Doğruysa D, yanlışsa Y’yi boya.",
   "gorsel": Y(U, "V11"), "gyuk": 30,
   "alt": [{"tip": "dy", "ifadeler": [
       {"ifade": "They have flags.", "cevap": "D"},
       {"ifade": "They are in the library.", "cevap": "Y"},
       {"ifade": "Happy Republic Day!", "cevap": "D"}]}],
   "cevap": "1. D · 2. Y · 3. D"},
  {"tip": "gorsel", "genislik": "yarim", "ikon": "gozle",
   "yonerge": "Listen: “Good morning, teacher!” Tick the picture. · Bu sözü hangi resimde duyarız? Altına ✓ koy.",
   "gyuk": 30, "gsutun": 50, "bos_en": 9,
   "gorseller": [dict(x, bos=True, cevap=c) for x, c in zip(KS(U, "V16", [0, 1], 0.15), ["✓", ""])],
   "cevap": "1. resim (Ece öğretmene dönük, elini kaldırmış)"},
  {"tip": "cizim", "ikon": "grup", "rozet": "Ailemle",
   "yonerge": "Say “Good morning” and “Good night” at home. Draw your family. · Evde ailene sabah ve gece İngilizce selam ver. Ailenin resmini çiz.",
   "yuk": 34, "etiket": "My family · Ailem"},
 ]],
 "oz_degerlendirme": [
  "Duyduğum selamı doğru resimle eşleştirebiliyorum.",
  "Okuldaki kişileri ve yerleri dinleyince tanıyorum.",
  "Tekerlemeyi ritmine uyarak söyleyebiliyorum."],
 "ogretmen": {
  "amac": "Öğrenci selamlaşma, okuldaki kişiler ve yerler, haftanın günleri ve millî bayram içeriğini dinleyip görselle eşleştirir; selam sözlerini doğru vurgu ve ritimle söyler. (Programdaki ENG.2.1.L1–L4 ve P1 çıktıları birlikte işlenir.)",
  "materyal": ["Kurşun kalem, boya kalemleri", "Dinleme metni (Uygulama bölümünde; öğretmen okur ya da kaydeder)"],
  "uygulama": [
   "Hazırlık (L1): Resimlere birlikte bakın; “Güneş nerede, ay nerede?” diye sorarak vakitleri Türkçe konuşun.",
   "1. görev metni, iki kez okuyun: “1. Good night! 2. Good morning! 3. Good afternoon! 4. Good evening!”",
   "2. görev: “1. This is my teacher. 2. This is a doctor. 3. This is a student. 4. This is the principal.”",
   "3. görev: “Kerem: Hello! I’m Kerem. I’m in the library. · Ece: Hi! I’m Ece. I’m in the garden. · Yusuf: Hello! I’m Yusuf. I’m in the canteen.”",
   "4. görev (P1): Önce siz söyleyin, sonra sınıf tekrar etsin; kalın hecede el çırpılır. Sonra ikiye ayrılıp soru-cevap şeklinde söyleyin.",
   "5. görev: “I’m Ece. On Monday, I read a book. On Wednesday, I paint. On Saturday, I fly a kite.”",
   "6. görevde cümleleri siz okuyun; öğrenci resme bakarak D/Y boyar.",
   "8. görevi eve gönderin; ertesi gün “Who said good night?” diye sorun."],
  "farklilastirma": {
   "destek": "Metni yavaş ve resmi göstererek okuyun; 3. görevde yalnız Kerem ile başlayın. Numara yerine resmi parmakla göstermesi yeterlidir.",
   "zengin": "Öğrenci dinlediği bir cümleyi arkadaşına söylesin, arkadaşı doğru resmi göstersin (dinleyici-konuşmacı rol değişimi)."},
  "olcme": "Vakte uygun selamı ayırt edebiliyor mu? Okul yerlerini (library, canteen, garden) duyunca tanıyor mu? Tekerlemede vurgulu heceye uyuyor mu? (L4) Etkinlik sonunda “Hangi selamı en çok kullanırsın?” sorusuna Türkçe yanıt verebiliyor mu?"}
})


def B(x, cevaplar, **k):
    """kart listesine bos + cevap ekle"""
    return [dict(a, bos=True, cevap=c, **k) for a, c in zip(x, cevaplar)]


E.append({
 "dosya": "ENG.2.1_E2", "sinif": S, "no": "02",
 "kod": "ENG.2.1.R1–R4 · V1",
 "kazanim": kaz("ENG.2.1.V1"),
 "baslik": "Read and Match!",
 "sure": "2 ders saati", "bicim": "bireysel",
 "sayfalar": [[
  {"tip": "gorsel", "ikon": "oku",
   "yonerge": "Read the words. Write the number under the place. · Kelimeleri oku. Yerin altına numarasını yaz.",
   "alt": [{"tip": "ogeler", "ogeler": ["1 · library", "2 · classroom", "3 · garden", "4 · canteen", "5 · field", "6 · lab"]}],
   "gyuk": 24, "gsutun": 16.6, "bos_en": 10,
   "gorseller": B(KS(U, "V06", range(6), 0.2), ["2", "1", "4", "3", "5", "6"]),
   "cevap": "Sınıf 2 · Kütüphane 1 · Kantin 4 · Okul bahçesi 3 · Spor sahası 5 · Laboratuvar 6"},
  {"tip": "eslestir", "ikon": "eslestir",
   "yonerge": "Read and match. · Konuşmaları oku, cevaplarıyla çizgiyle eşleştir.",
   "sol": ["How are you?", "Nice to meet you.", "Goodbye!"],
   "sag": ["See you!", "Nice to meet you, too.", "I’m fine, thank you."],
   "cevap": "How are you? → I’m fine, thank you. · Nice to meet you. → Nice to meet you, too. · Goodbye! → See you!"},
  {"tip": "gorsel", "ikon": "oku",
   "yonerge": "Read. Which card is it? · Cümleyi oku. Konuşan çocuğun kart numarasını yaz (kartlar soldan sağa 1-4).",
   "gorsel": Y(U, "V17"), "gyuk": 44,
   "alt": [{"tip": "tablo", "baslik": ["Read · Oku", "Card · Kart"], "satir_yuk": 7,
            "satirlar": [["Hello! I’m Ayşe. I like books.", {"cevap": "3"}],
                         ["Hi! I’m Yusuf. I like kites.", {"cevap": "4"}],
                         ["Hello! I’m Ece. I like painting.", {"cevap": "1"}]]}],
   "cevap": "Ayşe 3 (kitap) · Yusuf 4 (uçurtma) · Ece 1 (resim paleti). Kartlar soldan sağa, yukarıdan aşağıya 1-4; 2. kart (Kerem, top) boş kalır."},
 ], [
  {"tip": "kutular", "ikon": "yaz",
   "yonerge": "Read the days. Write the missing days. · Günleri sırayla oku. Boş kutulara eksik günleri yaz.",
   "satirlar": [{"degerler": ["Monday", {"cevap": "Tuesday"}, "Wednesday", {"cevap": "Thursday"}], "ok": True},
                {"degerler": ["Friday", {"cevap": "Saturday"}, {"cevap": "Sunday"}], "ok": True}],
   "alt": [{"tip": "ogeler", "ogeler": ["Sunday", "Tuesday", "Saturday", "Thursday"]}],
   "cevap": "Tuesday, Thursday, Saturday, Sunday"},
  {"tip": "gorsel", "ikon": "oku",
   "yonerge": "Kerem’s week. Today is the yellow day. · Kerem’in haftası (ilk sütun Monday, sarı gün bugün). Oku, D ya da Y’yi boya.",
   "gorsel": Y(U, "V10"), "gyuk": 30,
   "alt": [{"tip": "dy", "ifadeler": [
       {"ifade": "Today is Wednesday.", "cevap": "D"},
       {"ifade": "On Tuesday, Kerem plays the guitar.", "cevap": "Y"},
       {"ifade": "On Saturday, Kerem rides a bike.", "cevap": "D"}]}],
   "cevap": "1. D · 2. Y (salı boş, gitar çarşamba) · 3. D"},
  {"tip": "gorsel", "genislik": "yarim", "ikon": "oku",
   "yonerge": "Read the invitation. Tick. · Davetiyeyi oku. Doğru olanı ✓ ile işaretle.",
   "alt": [{"tip": "metin", "metin": "Dear friends,<br>Come to our school show!<br>**Thursday, 29th October**<br>Happy Republic Day!"},
           {"tip": "isaretle", "secenekler": [
               {"metin": "It is a birthday party."},
               {"metin": "It is a Republic Day show.", "dogru": True},
               {"metin": "It is on Monday."}]}],
   "cevap": "It is a Republic Day show."},
  {"tip": "adimlar", "genislik": "yarim", "ikon": "grup", "rozet": "İkili · Hareketli",
   "yonerge": "Play “Weekend Clap”. · “Hafta sonu alkışı” oyununu oyna.",
   "adimlar": ["Arkadaşın günleri karışık okusun.", "Hafta içi bir gün duyarsan otur.", "Saturday ya da Sunday duyarsan ayağa kalk ve iki kez el çırp.", "Sonra rolleri değiştirin."]},
 ]],
 "oz_degerlendirme": [
  "Okuldaki yerlerin İngilizce adlarını okuyabiliyorum.",
  "Selamlaşma sözlerini cevaplarıyla eşleştirebiliyorum.",
  "Haftanın günlerini sırayla okuyabiliyorum."],
 "ogretmen": {
  "amac": "Öğrenci tema sözcüklerini (okul yerleri, selamlar, günler, millî bayram) görselle destekleyerek okur, kısa tanıtım cümlelerinden ayrıntı bulur ve bir davetiyenin ana bilgisini çıkarır. (ENG.2.1.R1–R4 ve V1 birlikte.)",
  "materyal": ["Kurşun kalem, boya kalemleri", "İsteğe bağlı: gün kartları (7 kart)"],
  "uygulama": [
   "Hazırlık (R1): Resimlere hızla bakın, “Bu sayfada neler var?” diye sorun (R2 göz gezdirme).",
   "1. görevde kelimeleri önce siz okuyun, öğrenciler tekrar etsin; sonra numaraları yazsınlar.",
   "2. görevde konuşmaları iki öğrenciye canlandırtın, sonra eşleştirme yapılsın.",
   "3. görevde kartlardaki ipucu resimlerine (palet, top, kitap, uçurtma) dikkat çekin. Kartlar soldan sağa 1-2, alt sıra 3-4.",
   "5. görevde tablonun ilk sütununun Monday olduğunu hatırlatın; boş günleri birlikte bulun.",
   "6. görevde 29 Ekim 2026’nın perşembeye denk geldiğini söyleyin; davetiyenin konusunu sorun.",
   "7. görev oyunu 3-4 dakika oynatın; günleri karışık okuma (R4) öğrencinin kendi okuması olsun."],
  "farklilastirma": {
   "destek": "1. görevde 3 yerle (classroom, library, garden) sınırlayın; 4. görevde gün kartlarını masaya dizerek eksikleri buldurun.",
   "zengin": "Öğrenci kendi haftası için Kerem’inki gibi bir tablo çizsin ve iki cümle okusun: “On Monday, I …”"},
  "olcme": "Sözcükleri resimle eşleştirirken tahmin mi ediyor, okuyor mu? Günlerin sırasını biliyor mu? Davetiyede gün ve konu bilgisini bulabiliyor mu?"}
})


E.append({
 "dosya": "ENG.2.1_E3", "sinif": S, "no": "03",
 "kod": "ENG.2.1.W1–W6 · G1",
 "kazanim": kaz("ENG.2.1.W2"),
 "baslik": "Write and Say Hello!",
 "sure": "2 ders saati", "bicim": "bireysel",
 "sayfalar": [[
  {"tip": "gorsel", "ikon": "yaz",
   "yonerge": "Copy the greetings under the pictures. · Selamları doğru resmin altına yaz.",
   "alt": [{"tip": "ogeler", "ogeler": ["Good morning", "Good afternoon", "Good evening", "Good night"]}],
   "gyuk": 30, "gsutun": 25, "bos_en": 38,
   "gorseller": B(KS(U, "V03", range(4), 0.22), ["Good morning", "Good afternoon", "Good evening", "Good night"]),
   "cevap": "Good morning · Good afternoon · Good evening · Good night"},
  {"tip": "gorsel", "ikon": "yaz",
   "yonerge": "Kerem and Yusuf meet. Write what they say. · Kerem ile Yusuf tanışıyor. Konuşmayı yaz.",
   "gorsel": Y(U, "V02"), "gyuk": 40,
   "alt": [{"tip": "ogeler", "ogeler": ["Hello!", "Hi!", "I’m Kerem.", "I’m Yusuf.", "Nice to meet you."]},
           {"tip": "tablo", "baslik": ["", "Write · Yaz"], "satir_yuk": 10,
            "satirlar": [["Kerem", {"cevap": "Hello! I’m Kerem."}],
                         ["Yusuf", {"cevap": "Hi! I’m Yusuf. Nice to meet you."}]]}],
   "cevap": "Kerem: Hello! I’m Kerem. · Yusuf: Hi! I’m Yusuf. Nice to meet you."},
  {"tip": "tablo", "ikon": "yaz",
   "yonerge": "Fill in the missing letters. Then write the day. · Eksik harfleri yaz, sonra günün tamamını yaz.",
   "baslik": ["Fill in · Tamamla", "Write · Yaz"], "satir_yuk": 10,
   "satirlar": [["M _ n d a y", {"cevap": "o · Monday"}],
                ["F r _ d a y", {"cevap": "i · Friday"}],
                ["S u n d _ y", {"cevap": "a · Sunday"}]],
   "cevap": "Monday (o) · Friday (i) · Sunday (a)"},
 ], [
  {"tip": "tablo", "ikon": "dusun",
   "yonerge": "Put the words in order. Write the sentence. · Kelimeleri sıraya koy, cümleyi yaz.",
   "baslik": ["Words · Kelimeler", "Sentence · Cümle"], "satir_yuk": 11,
   "satirlar": [["Ece / I’m / Hello,", {"cevap": "Hello, I’m Ece."}],
                ["are / How / you ?", {"cevap": "How are you?"}],
                ["you / to / Nice / meet", {"cevap": "Nice to meet you."}]],
   "cevap": "Hello, I’m Ece. · How are you? · Nice to meet you."},
  {"tip": "gorsel", "genislik": "yarim", "ikon": "boya",
   "yonerge": "Make a Republic Day card. Copy: Happy Republic Day! · Bayram kartı yap. Cümleyi kopyala, bayrak çiz.",
   "gorsel": Y(U, "V12"), "gyuk": 30,
   "alt": [{"tip": "cizim", "yuk": 40, "etiket": "Happy Republic Day!", "cevap": "Kartta “Happy Republic Day!” yazısı ve Türk bayrağı."}],
   "cevap": "Happy Republic Day! (kart çizimi)"},
  {"tip": "gorsel", "genislik": "yarim", "ikon": "yaz",
   "yonerge": "Look at the model card. Write about you. · Örnek karta bak. Kendini yaz.",
   "gorseller": [K(U, "V17", 0)], "gyuk": 22, "gsutun": 60,
   "alt": [{"tip": "metin", "metin": "Hello! I’m **Ece**.<br>I like **painting**."},
           {"tip": "yazi", "satir": 2, "cevap": "Hello! I’m … I like …  (öğrenciye özgü)"}],
   "cevap": "Hello! I’m … I like … (öğrenciye özgü)"},
  {"tip": "cizim", "ikon": "grup", "rozet": "Ailemle",
   "yonerge": "Make a name card at home. Draw your face. Write: Hello! I’m … · Evde ad kartı yap. Yüzünü çiz, adını yaz. Kartı ailene göster.",
   "yuk": 52, "etiket": "Hello! I’m …"},
 ]],
 "oz_degerlendirme": [
  "Selamları örneğe bakarak doğru yazabiliyorum.",
  "Kelimeleri sıraya koyup kısa cümle kurabiliyorum.",
  "Kendimi iki cümleyle yazarak tanıtabiliyorum."],
 "ogretmen": {
  "amac": "Öğrenci selam ve tanışma kalıplarını örnekten kopyalar, kısa cümleleri sıraya koyarak kurar ve kendini iki cümleyle yazılı tanıtır. (ENG.2.1.W1–W6 ve G1 birlikte; 2. sınıfta yazma kopyalama ağırlıklıdır.)",
  "materyal": ["Kurşun kalem, boya kalemleri", "Ev görevi için karton"],
  "uygulama": [
   "Hazırlık (W1): Tahtaya “Good morning” yazın, harfleri birlikte okuyun; büyük harfle başladığını gösterin.",
   "1. görevde önce resimleri sözlü eşleştirin, sonra kelime bankasından kopyalatın (W2).",
   "2. görevde balonlara bakarak kim önce konuşuyor diye sorun; tabloya yazdırın (W3-W4).",
   "3. görevde eksik harfi sesletin: /ʌ/ Monday, /aɪ/ Friday.",
   "4. görev (G1): Kelime kartlarıyla tahtada önce birlikte sıralayın; noktalama işaretine dikkat çekin.",
   "5. ve 6. görevde öğrenci bildiklerini yeni bir yazıya taşır (W5).",
   "7. görevi eve gönderin; kartları panoya asın ve “Kim yazdı?” oyunu oynayın (W6)."],
  "farklilastirma": {
   "destek": "Kelimeleri noktalı yazın, öğrenci üstünden geçsin. 4. görevde yalnız ilk cümleyi yaptırın.",
   "zengin": "Öğrenci 6. görevdeki karta üçüncü cümle eklesin: “I’m seven.”"},
  "olcme": "Kopyalarken harf atlıyor mu? Cümleye büyük harfle başlayıp noktalama koyuyor mu? Kendini tanıtan cümlede adını ve sevdiği şeyi yazabiliyor mu?"}
})


E.append({
 "dosya": "ENG.2.1_E4", "sinif": S, "no": "04",
 "kod": "ENG.2.1.S1–S6",
 "kazanim": kaz("ENG.2.1.S2"),
 "baslik": "Let’s Talk at School!",
 "sure": "2 ders saati", "bicim": "ikili",
 "sayfalar": [[
  {"tip": "gorsel", "ikon": "konus", "rozet": "İkili",
   "yonerge": "Be Kerem and Yusuf. Say the dialogue. Change roles. · Kerem ile Yusuf olun. Konuşmayı söyleyin, sonra rolleri değiştirin.",
   "gorsel": Y(U, "V02"), "gyuk": 38,
   "alt": [{"tip": "metin", "metin": "**A:** Hello! I’m ……… .<br>**B:** Hi! I’m ……… . Nice to meet you.<br>**A:** Nice to meet you, too. How are you?<br>**B:** I’m fine, thank you."}],
   "cevap": "Öğrenciler kendi adlarıyla konuşmayı canlandırır (gözlem)."},
  {"tip": "tablo", "ikon": "grup", "rozet": "Hareketli",
   "yonerge": "Walk in the class. Ask 3 friends: What’s your name? Write the names. · Sınıfta dolaş. Üç arkadaşına adını sor, yaz.",
   "baslik": ["Friend · Arkadaş", "Name · Ad"], "satir_yuk": 10,
   "satirlar": [["1", {"cevap": "…"}], ["2", {"cevap": "…"}], ["3", {"cevap": "…"}]],
   "cevap": "Öğrenciye özgü (What’s your name? — I’m …)"},
  {"tip": "gorsel", "ikon": "konus",
   "yonerge": "Number the pictures. Then tell the story. · Resimleri olay sırasına göre numaralandır. Sonra hikâyeyi anlat.",
   "gyuk": 30, "gsutun": 33, "bos_en": 10,
   "gorseller": B(KS(U, "V14", range(3), 0.2), ["3", "1", "2"]),
   "alt": [{"tip": "metin", "metin": "Goodbye, Mum! → Good morning, teacher! → Hello, friends!"}],
   "cevap": "Sıra: evden çıkış (1), kapıda öğretmeni selamlama (2), sınıfta oturma (3). Resimlerin altına 3 · 1 · 2."},
 ], [
  {"tip": "gorsel", "genislik": "yarim", "ikon": "isaretle",
   "yonerge": "Ayşe is leaving. What does she say? Tick and say. · Ayşe sınıftan çıkıyor. Ne der? İşaretle ve söyle.",
   "gorsel": Y(U, "V04"), "gyuk": 30,
   "alt": [{"tip": "isaretle", "secenekler": [
       {"metin": "Goodbye, teacher!", "dogru": True},
       {"metin": "Good morning!"},
       {"metin": "Nice to meet you."}]}],
   "cevap": "Goodbye, teacher!"},
  {"tip": "gorsel", "genislik": "yarim", "ikon": "konus", "rozet": "İkili",
   "yonerge": "Be Yusuf and the canteen worker. Greet and say goodbye. · Yusuf ve kantinci olun. Selamlaşın, vedalaşın.",
   "gorsel": Y(U, "V08"), "gyuk": 30,
   "alt": [{"tip": "adimlar", "adimlar": ["Good morning!", "Good morning! How are you?", "I’m fine, thank you.", "Goodbye! — See you!"]}],
   "cevap": "Canlandırma (gözlem)."},
  {"tip": "gorsel", "ikon": "grup", "rozet": "Grup",
   "yonerge": "Look at the graph. Then ask your group: Which place do you like? Make tally marks. · Grafiğe bak. Grubuna en sevdiği yeri sor, çetele tut.",
   "gorsel": Y(U, "V15"), "gyuk": 42,
   "alt": [{"tip": "tablo", "baslik": ["library", "garden", "canteen", "art room"], "satir_yuk": 12,
            "satirlar": [[{"cevap": "…"}, {"cevap": "…"}, {"cevap": "…"}, {"cevap": "…"}]]}],
   "cevap": "Grafikte en sevilen yer okul bahçesi (top simgesi), en az sevilen kantin. Grup çetelesi öğrenciye özgü; sonuç “We like the … .” diye söylenir."},
  {"tip": "adimlar", "ikon": "grup", "rozet": "Hareketli",
   "yonerge": "Play “Days Train”. · “Günler treni” oyununu oyna.",
   "adimlar": ["Sıra olun, birinci öğrenci “Monday!” desin.", "Sıradaki bir sonraki günü söylesin: “Tuesday!”", "Yanlış gün söyleyen trenin sonuna geçsin.", "Sunday’den sonra yeniden Monday ile başlayın."]},
 ]],
 "oz_degerlendirme": [
  "Arkadaşımla İngilizce tanışabiliyorum.",
  "Vakte uygun selam ve veda sözünü söyleyebiliyorum.",
  "Grubumda en sevdiğim yeri söyleyebiliyorum."],
 "ogretmen": {
  "amac": "Öğrenci model konuşmayı taklit ederek tanışır, selamlaşır ve vedalaşır; sınıf arkadaşlarından bilgi toplar ve sonucu basit bir cümleyle paylaşır. (ENG.2.1.S1–S6 birlikte.)",
  "materyal": ["Kurşun kalem", "İsteğe bağlı: isim kartları, oyuncak mikrofon"],
  "uygulama": [
   "Hazırlık (S1): 2. resmi tahtaya yansıtın ya da gösterin; balonlarda ne yazabileceğini sorun.",
   "1. görev (S2): Önce siz ve bir öğrenci örnek konuşmayı yapın; ikililer kendi adlarıyla tekrar etsin.",
   "2. görev (S3): 3 dakika süre verin; öğrenciler sınıfta dolaşıp soru sorar.",
   "3. görevde sıralamayı yaptıktan sonra her resim için bir cümle söyletin (S4).",
   "5. görevde canlandırmayı 2-3 ikiliye sınıf önünde yaptırın.",
   "6. görevde grafiği yorumlattıktan sonra grup anketini yaptırın; her grup sonucunu “We like the garden.” diye söylesin (S5).",
   "7. oyunla dersi bitirin; sonunda “Hangi konuşma kolaydı?” diye sorun (S6)."],
  "farklilastirma": {
   "destek": "Konuşma kalıplarını tahtaya yazın; öğrenci okuyarak söyleyebilir. Ankette yalnız iki yerle başlayın.",
   "zengin": "Öğrenci tanışmaya bir cümle eklesin: “I like football.” ve arkadaşına “Do you like football?” diye sorsun."},
  "olcme": "Göz teması kurup selamlaşıyor mu? Kalıpları kendi adıyla doğru kullanıyor mu? Ankette soruyu İngilizce sorabiliyor mu?"}
})



# ───────────────────────── ENG.2.2 ─────────────────────────
U = "ENG.2.2"
E.append({
 "dosya": "ENG.2.2_E1", "sinif": S, "no": "05",
 "kod": "ENG.2.2.L1–L4 · P1",
 "kazanim": kaz("ENG.2.2.L3"),
 "baslik": "Listen and Do!",
 "sure": "2 ders saati", "bicim": "bireysel",
 "sayfalar": [[
  {"tip": "gorsel", "ikon": "dinle",
   "yonerge": "Listen and number. · Öğretmenin yönergeleri söyleyecek. Resmin altına numarasını yaz.",
   "gyuk": 30, "gsutun": 16.6, "bos_en": 10,
   "gorseller": B(KS(U, "V02", range(6), 0.18), ["3", "1", "5", "6", "4", "2"]),
   "cevap": "Ayakta 3 · Oturan 1 · Kapı 5 · Pencere 6 · El kaldıran 4 · Kitap 2"},
  {"tip": "gorsel", "ikon": "dinle",
   "yonerge": "Listen. What is in Kerem’s bag? Tick ✓. · Kerem’in çantasında ne var? Dinle, altına ✓ koy.",
   "gyuk": 22, "gsutun": 25, "bos_en": 9,
   "gorseller": B(KS(U, "V04", range(8), 0.0), ["", "✓", "✓", "✓", "", "", "✓", ""]),
   "cevap": "Kalem, silgi, cetvel, kitap ✓ (çanta, kalemlik, boya kalemi, defter boş)"},
  {"tip": "gorsel", "ikon": "dinle",
   "yonerge": "Listen and number the colours. · Renkleri dinle, numaralarını yaz. İki renk boş kalacak.",
   "gyuk": 18, "gsutun": 12.5, "bos_en": 9,
   "gorseller": B(KS(U, "V07", range(8), 0.0), ["2", "6", "4", "1", "", "3", "", "5"]),
   "cevap": "Kırmızı 2 · Mavi 6 · Sarı 4 · Yeşil 1 · Mor 3 · Kahverengi 5 (turuncu ve pembe boş)"},
 ], [
  {"tip": "gorsel", "ikon": "dinle",
   "yonerge": "Listen and circle. · Dinle. Duyduğun eşyayı daire içine al.",
   "gorsel": Y(U, "V14"), "gyuk": 58,
   "cevap": "Kırmızı çanta (1. sıra solda), mor kitap (öğretmen masasında), yeşil çöp kutusu (kapının yanında) daire içine alınır."},
  {"tip": "gorsel", "genislik": "yarim", "ikon": "isaretle",
   "yonerge": "Listen to the teacher. Who doesn’t open the book? Tick. · Öğretmeni dinle. Kim kitabını açmadı? İşaretle.",
   "gorsel": Y(U, "V11"), "gyuk": 30,
   "alt": [{"tip": "isaretle", "secenekler": [{"metin": "Ece"}, {"metin": "Ayşe"}, {"metin": "Yusuf", "dogru": True}]}],
   "cevap": "Yusuf (kırmızı kitabı kapalı)"},
  {"tip": "metin", "genislik": "yarim", "ikon": "konus", "rozet": "Hareketli",
   "yonerge": "Say the chant and do it! · Tekerlemeyi söyle, hareketlerini yap.",
   "metin": "**Stand** up, **sit** down,<br>**clap**, clap, **clap**!<br>**Open** your book,<br>**tap**, tap, **tap**!<br>**Red**, blue, **yellow**, **green** —<br>**close** your eyes and **count** to **three**!"},
  {"tip": "cizim", "ikon": "grup", "rozet": "Ailemle",
   "yonerge": "Find 3 coloured things at home. Draw them. Say the colours to your family. · Evde üç renkli eşya bul, çiz ve renklerini ailene İngilizce söyle.",
   "yuk": 56, "etiket": "red · blue · yellow …"},
 ]],
 "oz_degerlendirme": [
  "Sınıf yönergelerini duyunca anlıyorum.",
  "Okul eşyalarını ve renkleri dinleyince tanıyorum.",
  "Tekerlemeyi hareketleriyle söyleyebiliyorum."],
 "ogretmen": {
  "amac": "Öğrenci sınıf yönergelerini, okul eşyalarını, sınıf araçlarını ve renkleri dinleyerek tanır; yönergeye uygun hareket eder ve tekerlemeyi doğru ritimle söyler. (ENG.2.2.L1–L4 ve P1 birlikte.)",
  "materyal": ["Kurşun kalem, boya kalemleri", "Dinleme metni (Uygulama bölümünde)"],
  "uygulama": [
   "Hazırlık (L1): Kendiniz birkaç yönerge verin (Stand up! Sit down!) ve öğrenciler yapsın.",
   "1. görev: “1. Sit down, please. 2. Open your book. 3. Stand up. 4. Raise your hand. 5. Open the door. 6. Look at the window.”",
   "2. görev: “I’m Kerem. In my bag, I have a pencil, an eraser, a ruler and a book.”",
   "3. görev: “1. green 2. red 3. purple 4. yellow 5. brown 6. blue”",
   "4. görev: “Find the red bag. Find the purple book. Find the green bin.”",
   "5. görev: Öğretmen rolünde siz söyleyin: “Open your books, please.” Öğrenci resme bakarak kitabını açmayanı bulur.",
   "6. görev (P1): Vurgulu heceleri el çırparak söyleyin; hareketleri birlikte yapın.",
   "7. görevi eve gönderin; ertesi gün “What colour is it?” diye sorun (L4)."],
  "farklilastirma": {
   "destek": "1. görevde metni yaparak okuyun (siz hareketi gösterin). 3. görevde dört renkle sınırlayın.",
   "zengin": "Öğrenci arkadaşına üç yönerge söylesin, arkadaşı yapsın; sonra rol değişsin."},
  "olcme": "Yönergeyi duyunca doğru hareketi yapıyor mu? Renk ve eşya adlarını ayırt ediyor mu? Tekerlemede vurguya uyuyor mu?"}
})


E.append({
 "dosya": "ENG.2.2_E2", "sinif": S, "no": "06",
 "kod": "ENG.2.2.R1–R4 · V1",
 "kazanim": kaz("ENG.2.2.V1"),
 "baslik": "My School Things",
 "sure": "2 ders saati", "bicim": "bireysel",
 "sayfalar": [[
  {"tip": "gorsel", "ikon": "oku",
   "yonerge": "Read the words. Write the number under the picture. · Kelimeleri oku. Resmin altına numarasını yaz.",
   "alt": [{"tip": "ogeler", "ogeler": ["1 · book", "2 · pencil", "3 · bag", "4 · ruler", "5 · eraser", "6 · notebook", "7 · crayons", "8 · pencil case"]}],
   "gyuk": 22, "gsutun": 25, "bos_en": 9,
   "gorseller": B(KS(U, "V04", range(8), 0.0), ["3", "2", "5", "4", "8", "7", "1", "6"]),
   "cevap": "Çanta 3 · Kalem 2 · Silgi 5 · Cetvel 4 · Kalemlik 8 · Boya kalemi 7 · Kitap 1 · Defter 6"},
  {"tip": "gorsel", "ikon": "oku",
   "yonerge": "Read and write the letter. · Kelimeyi oku, doğru resmin harfini yaz.",
   "gyuk": 22, "gsutun": 16.6,
   "gorseller": [dict(x, etiket=e) for x, e in zip(KS(U, "V05", range(6), 0.0), ["A", "B", "C", "D", "E", "F"])],
   "alt": [{"tip": "tablo", "baslik": ["board", "computer", "clock", "tablet", "projector", "calculator"], "satir_yuk": 10,
            "satirlar": [[{"cevap": "A"}, {"cevap": "B"}, {"cevap": "C"}, {"cevap": "D"}, {"cevap": "E"}, {"cevap": "F"}]]}],
   "cevap": "board A · computer B · clock C · tablet D · projector E · calculator F"},
 ], [
  {"tip": "gorsel", "genislik": "yarim", "ikon": "eslestir",
   "yonerge": "Read: an apple is red. Match the colours. · Nesneyi rengiyle çizgiyle eşleştir.",
   "gorsel": Y(U, "V10"), "gyuk": 46,
   "cevap": "Elma–kırmızı · Muz–sarı · Armut–yeşil · Balık–turuncu"},
  {"tip": "gorsel", "genislik": "yarim", "ikon": "oku",
   "yonerge": "Count the crayons. Read. True or false? · Boyaları say. Oku, D ya da Y’yi boya.",
   "gorsel": Y(U, "V16"), "gyuk": 26,
   "alt": [{"tip": "dy", "ifadeler": [
       {"ifade": "Three red crayons.", "cevap": "D"},
       {"ifade": "Four green crayons.", "cevap": "Y"},
       {"ifade": "Four yellow crayons.", "cevap": "D"}]}],
   "cevap": "1. D · 2. Y (1 yeşil) · 3. D"},
  {"tip": "gorsel", "ikon": "oku",
   "yonerge": "Look and read. Write the number. · Resme bak, soruyu oku, sayıyı yaz.",
   "gorsel": Y(U, "V06"), "gyuk": 34,
   "alt": [{"tip": "tablo", "baslik": ["Question · Soru", "Number · Sayı"], "satir_yuk": 8.5,
            "satirlar": [["How many books?", {"cevap": "2"}], ["How many pencils?", {"cevap": "3"}]]}],
   "cevap": "2 kitap · 3 kalem"},
  {"tip": "cizim", "ikon": "boya",
   "yonerge": "Read and draw: a red bag, a blue book and a yellow pencil. · Oku ve çiz: kırmızı çanta, mavi kitap, sarı kalem.",
   "yuk": 26, "cevap": "Kırmızı çanta, mavi kitap, sarı kalem çizilir."},
  {"tip": "metin", "ikon": "grup", "rozet": "İkili · Hareketli",
   "yonerge": "Read a card to your friend. Your friend does it. · Bir kartı arkadaşına oku, o yapsın. Sonra rol değiştirin.",
   "metin": "**1** Stand up.  **2** Touch something red.  **3** Show me a ruler.  **4** Open your book.  **5** Point to the board.  **6** Sit down."},
 ]],
 "oz_degerlendirme": [
  "Okul eşyalarının adlarını okuyabiliyorum.",
  "Renk kelimelerini okuyup doğru rengi bulabiliyorum.",
  "Okuduğum yönergeyi arkadaşıma söyleyebiliyorum."],
 "ogretmen": {
  "amac": "Öğrenci okul eşyası, sınıf aracı ve renk sözcüklerini okur, resimle eşleştirir; How many…? sorusunu okuyup sayarak yanıtlar ve okuduğu yönergeyi uygular. (ENG.2.2.R1–R4 ve V1 birlikte.)",
  "materyal": ["Boya kalemleri", "Gerçek okul eşyaları (isteğe bağlı)"],
  "uygulama": [
   "Hazırlık (R1): Masadaki gerçek eşyaları gösterip adlarını söyleyin; sonra kelime kartlarını okuyun.",
   "1. görevde önce kelimeleri koro hâlinde okuyun, sonra numaraları yazdırın.",
   "2. görevde harfler resimlerin altındadır; öğrenci tablodaki kelimenin altına harfi yazar.",
   "5. görevde boyaları renk renk saydırın (R3 ayrıntı); 6. görevde nesneleri parmakla sayarak cevaplasınlar.",
   "7. görevi bitirenler resimlerini arkadaşına İngilizce anlatsın.",
   "8. görevde kartları ikililer sırayla okusun, öteki yapsın (R4)."],
  "farklilastirma": {
   "destek": "1. görevde dört eşyayla başlayın. Okuma güçlüğünde kelimeyi siz okuyun, öğrenci resmi göstersin.",
   "zengin": "Öğrenci 8. göreve kendi kartını yazsın: “Touch something …”."},
  "olcme": "Kelimeyi görsel ipucu olmadan okuyabiliyor mu? Renk ve sayı bilgisini birlikte kullanabiliyor mu?"}
})


E.append({
 "dosya": "ENG.2.2_E3", "sinif": S, "no": "07",
 "kod": "ENG.2.2.W1–W6 · G1",
 "kazanim": kaz("ENG.2.2.W2"),
 "baslik": "Colours and Classroom Words",
 "sure": "2 ders saati", "bicim": "bireysel",
 "sayfalar": [[
  {"tip": "gorsel", "ikon": "yaz",
   "yonerge": "Copy the colour words. · Renklerin adını altlarına yaz.",
   "alt": [{"tip": "ogeler", "ogeler": ["red", "blue", "yellow", "green", "orange", "purple", "pink", "brown"]}],
   "gyuk": 16, "gsutun": 12.5, "bos_en": 19,
   "gorseller": B(KS(U, "V07", range(8), 0.0), ["red", "blue", "yellow", "green", "orange", "purple", "pink", "brown"]),
   "cevap": "red, blue, yellow, green / orange, purple, pink, brown"},
  {"tip": "gorsel", "ikon": "yaz",
   "yonerge": "Kerem is at the door. Write the dialogue. · Kerem kapıda. Konuşmayı yaz.",
   "gorsel": Y(U, "V12"), "gyuk": 28,
   "alt": [{"tip": "ogeler", "ogeler": ["Good morning, teacher!", "Come in, please.", "Thank you!"]},
           {"tip": "tablo", "baslik": ["", "Write · Yaz"], "satir_yuk": 9,
            "satirlar": [["Kerem", {"cevap": "Good morning, teacher!"}], ["Teacher", {"cevap": "Come in, please."}],
                         ["Kerem", {"cevap": "Thank you!"}]]}],
   "cevap": "Kerem: Good morning, teacher! · Teacher: Come in, please. · Kerem: Thank you!"},
  {"tip": "gorsel", "ikon": "yaz",
   "yonerge": "The door and the window are closed. What does the teacher say? · Kapı ve pencere kapalı (1). Sonra açıldı (2). Öğretmen ne dedi? Yaz.",
   "gorsel": Y(U, "V03"), "gyuk": 30, "satir": 1,
   "cevap": "Open the door and the window, please."},
 ], [
  {"tip": "tablo", "ikon": "dusun",
   "yonerge": "Put the words in order. · Kelimeleri sıraya koy, cümleyi yaz.",
   "baslik": ["Words", "Sentence"], "satir_yuk": 11,
   "satirlar": [["blue / The bag / is", {"cevap": "The bag is blue."}],
                ["your / Open / book", {"cevap": "Open your book."}],
                ["is / red / It", {"cevap": "It is red."}]],
   "cevap": "The bag is blue. · Open your book. · It is red."},
  {"tip": "gorsel", "ikon": "yaz",
   "yonerge": "Look at the graph. Complete. · Grafiğe bak. Cümleleri tamamla.",
   "gorsel": Y(U, "V09"), "gyuk": 32,
   "alt": [{"tip": "metin", "metin": "The class likes ___ most.   ·   ___ is the least.   ·   My favourite colour is ___."}],
   "cevap": "blue (en çok) · purple (en az) · son cümle öğrenciye özgü"},
  {"tip": "cizim", "ikon": "boya",
   "yonerge": "Draw your pencil case. Write two sentences: I have a … It is … · Kalem kutunu çiz. İki cümle yaz.",
   "yuk": 40, "etiket": "I have a … . It is … ."},
  {"tip": "cizim", "ikon": "grup", "rozet": "Ailemle",
   "yonerge": "Make a colour poster with your family. Write 3 colour words. · Ailenle renk afişi yap, üç renk kelimesi yaz.",
   "yuk": 26, "etiket": "My colours"},
 ]],
 "oz_degerlendirme": [
  "Renk kelimelerini doğru kopyalayabiliyorum.",
  "Sınıf yönergelerini yazabiliyorum.",
  "Eşyamı iki kısa cümleyle yazabiliyorum."],
 "ogretmen": {
  "amac": "Öğrenci renk ve sınıf sözcüklerini kopyalar, kısa sınıf diyaloğunu yazar, kelimeleri sıralayarak cümle kurar ve kendi eşyasını iki cümleyle anlatır. (ENG.2.2.W1–W6 ve G1 birlikte.)",
  "materyal": ["Kurşun kalem, boya kalemleri", "Afiş için karton (ev görevi)"],
  "uygulama": [
   "Hazırlık (W1): Tahtaya renk kelimelerini o renkte yazın.",
   "1. görevde kelime bankasından kopyalarken harf harf söylesinler.",
   "2. görevde rolleri sözlü canlandırıp sonra yazdırın.",
   "3. görevde önce/sonra resmini karşılaştırın; “Ne değişti?” diye sorun.",
   "4. görev (G1): büyük harf ve noktayı gösterin.",
   "5. görevde sütun boylarını karşılaştırın (en uzun–en kısa).",
   "6. ve 7. görevlerde öğrenci yazdığını arkadaşına okusun (W6)."],
  "farklilastirma": {
   "destek": "1. görevde dört renk yeterlidir; 4. görevde ilk kelimeyi verin.",
   "zengin": "6. görevde üçüncü cümle: “I have three pencils.”"},
  "olcme": "Kelimeleri doğru yazıyor mu? Cümleye büyük harfle başlayıp noktayla bitiriyor mu?"}
})


E.append({
 "dosya": "ENG.2.2_E4", "sinif": S, "no": "08",
 "kod": "ENG.2.2.S1–S6",
 "kazanim": kaz("ENG.2.2.S3"),
 "baslik": "Simon Says in Class!",
 "sure": "2 ders saati", "bicim": "grup",
 "sayfalar": [[
  {"tip": "gorsel", "genislik": "yarim", "ikon": "isaretle",
   "yonerge": "What does the teacher say? Tick and say. · Öğretmen ne diyor? İşaretle ve söyle.",
   "gorsel": Y(U, "V01"), "gyuk": 30,
   "alt": [{"tip": "isaretle", "secenekler": [{"metin": "Look at the board, please.", "dogru": True}, {"metin": "Open the door, please."}, {"metin": "Stand up, please."}]}],
   "cevap": "Look at the board, please."},
  {"tip": "adimlar", "genislik": "yarim", "ikon": "grup", "rozet": "Hareketli",
   "yonerge": "Play “Simon Says”. · “Simon says” oyununu oyna.",
   "adimlar": ["Bir öğrenci lider olur.", "Lider “Simon says, stand up!” derse herkes yapar.", "“Simon says” demeden “Sit down!” derse kimse yapmaz.", "Yanılan lider olur. Yönergeler: stand up, sit down, open your book, raise your hand, look at the window."]},
  {"tip": "gorsel", "ikon": "konus", "rozet": "İkili",
   "yonerge": "Ask and answer: What colour is the bag? — It’s red. · Sınıf planına bak. Arkadaşınla sor-cevapla, renkleri yaz.",
   "gorsel": Y(U, "V14"), "gyuk": 46,
   "alt": [{"tip": "tablo", "baslik": ["bag", "ball", "bin", "chair", "book"], "satir_yuk": 10,
            "satirlar": [[{"cevap": "red"}, {"cevap": "blue"}, {"cevap": "green"}, {"cevap": "yellow"}, {"cevap": "purple"}]]}],
   "cevap": "bag red · ball blue · bin green · chair yellow · book purple"},
 ], [
  {"tip": "gorsel", "ikon": "konus", "rozet": "İkili",
   "yonerge": "Point and ask: What’s this? Your friend answers: It’s a … Tick ✓ when it’s right. · Gösterip sor, doğru cevapta ✓ koy.",
   "gyuk": 22, "gsutun": 16.6, "bos_en": 9,
   "gorseller": B(KS(U, "V05", range(6), 0.0), ["board", "computer", "clock", "tablet", "projector", "calculator"]),
   "cevap": "It’s a board / computer / clock / tablet / projector / calculator."},
  {"tip": "gorsel", "genislik": "yarim", "ikon": "konus",
   "yonerge": "Ece has balloons. Which colours are NOT there? Tick and say. · Hangi renkler yok? İşaretle ve söyle.",
   "gorsel": Y(U, "V08"), "gyuk": 30,
   "alt": [{"tip": "isaretle", "secenekler": [{"metin": "pink", "dogru": True}, {"metin": "red"}, {"metin": "orange", "dogru": True}, {"metin": "blue"}]}],
   "cevap": "pink, orange (Ece’de kırmızı, mavi, sarı, yeşil, mor balon var)"},
  {"tip": "metin", "genislik": "yarim", "ikon": "konus", "rozet": "İkili",
   "yonerge": "Act it out. · Canlandırın.",
   "metin": "**A:** Knock, knock!<br>**B:** Come in, please.<br>**A:** Good morning, teacher!<br>**B:** Good morning! Sit down, please.<br>**A:** Thank you!"},
  {"tip": "tablo", "ikon": "grup", "rozet": "Hareketli",
   "yonerge": "Ask 4 friends: What’s your favourite colour? Write. Then tell the class. · Dört arkadaşına en sevdiği rengi sor, yaz, sınıfa söyle.",
   "baslik": ["Name · Ad", "Colour · Renk"], "satir_yuk": 9,
   "satirlar": [["", {"cevap": "…"}], ["", {"cevap": "…"}], ["", {"cevap": "…"}], ["", {"cevap": "…"}]],
   "cevap": "Öğrenciye özgü: “Ali’s favourite colour is blue.”"},
 ]],
 "oz_degerlendirme": [
  "Sınıfta yönerge verebiliyorum.",
  "What colour is it? sorusunu sorup cevaplayabiliyorum.",
  "Arkadaşlarımın sevdiği renkleri sınıfa söyleyebiliyorum."],
 "ogretmen": {
  "amac": "Öğrenci sınıf yönergelerini sözlü verir ve uygular, eşya ve renk sorup cevaplar, sınıf içi kısa diyalogları canlandırır ve topladığı bilgiyi paylaşır. (ENG.2.2.S1–S6 birlikte.)",
  "materyal": ["Kurşun kalem", "Renkli kartlar (isteğe bağlı)"],
  "uygulama": [
   "Hazırlık (S1): 1. görev resmindeki öğretmenin hareketini taklit edin, öğrenciler sözü tahmin etsin.",
   "2. görevde oyunu 5 dakika oynatın; lideri her turda değiştirin (S2).",
   "3. görevde ikililer sırayla sorsun: “What colour is the ball?” (S3).",
   "4. görevde soran öğrenci arkadaşının doğru cevabına ✓ koyar.",
   "6. görevde canlandırmayı sınıf kapısında yaptırın (S4).",
   "7. görevde sonucu “Ali’s favourite colour is blue.” biçiminde söyletin (S5); dersi “Hangi oyun hoşuna gitti?” sorusuyla bitirin (S6)."],
  "farklilastirma": {
   "destek": "Soruyu tahtaya yazın; öğrenci cevapta yalnız rengi söyleyebilir.",
   "zengin": "Lider iki yönergeyi birleştirsin: “Simon says, stand up and clap!”"},
  "olcme": "Yönergeyi doğru söylüyor mu? Soru-cevapta kalıbı (It’s …) kullanıyor mu? Arkadaşının cevabını dinleyip doğruluğunu değerlendirebiliyor mu?"}
})


# ───────────────────────── ENG.2.3 ─────────────────────────
U = "ENG.2.3"
E.append({
 "dosya": "ENG.2.3_E1", "sinif": S, "no": "09",
 "kod": "ENG.2.3.L1–L4 · P1",
 "kazanim": kaz("ENG.2.3.L3"),
 "baslik": "Listen: Me and My Clothes",
 "sure": "2 ders saati", "bicim": "bireysel",
 "sayfalar": [[
  {"tip": "gorsel", "genislik": "yarim", "ikon": "dinle",
   "yonerge": "Listen. Write the numbers in the boxes. · Dinle. Vücut bölümünün kutusuna numarasını yaz.",
   "gorsel": Y(U, "V01"), "gyuk": 56,
   "cevap": "1 saç · 2 göz · 3 kol · 4 el · 5 bacak · 6 ayak kutusuna yazılır."},
  {"tip": "gorsel", "genislik": "yarim", "ikon": "dinle",
   "yonerge": "Listen and number. · Dinle, resmin altına numarasını yaz. Bir resim boş kalır.",
   "gyuk": 24, "gsutun": 50, "bos_en": 9,
   "gorseller": B(KS(U, "V03", range(4), 0.15), ["2", "1", "3", ""]),
   "cevap": "Öğretmen-Yusuf 2 · Köpek-kedi 1 · Dede-Kerem 3 · (Ayşe-Ece boş)"},
  {"tip": "gorsel", "ikon": "dinle",
   "yonerge": "Listen. Who is it? Write the names. · Dinle. Kıyafetlerden çocukları bul, adlarını üstteki kutulara yaz.",
   "gorsel": Y(U, "V05"), "gyuk": 62,
   "alt": [{"tip": "ogeler", "ogeler": ["Ece", "Kerem", "Ayşe", "Yusuf"]}],
   "cevap": "Soldan sağa: Kerem · Ayşe · Yusuf · Ece"},
 ], [
  {"tip": "gorsel", "ikon": "dinle",
   "yonerge": "Count the candles. Listen and number. · Mumları say. Dinle, pastanın altına numarasını yaz.",
   "gyuk": 46, "gsutun": 33, "bos_en": 10,
   "gorseller": B(KS(U, "V08", range(3), 0.0), ["2", "3", "1"]),
   "cevap": "7 mum: 2 · 9 mum: 3 · 8 mum: 1"},
  {"tip": "gorsel", "genislik": "yarim", "ikon": "isaretle",
   "yonerge": "Listen. True or false? · Dinle. D ya da Y’yi boya.",
   "gorsel": Y(U, "V07"), "gyuk": 28,
   "alt": [{"tip": "dy", "ifadeler": [
       {"ifade": "Ece is seven.", "cevap": "D"},
       {"ifade": "Kerem has a present.", "cevap": "D"},
       {"ifade": "There is no cake.", "cevap": "Y"}]}],
   "cevap": "1. D (7 mum) · 2. D · 3. Y"},
  {"tip": "metin", "genislik": "yarim", "ikon": "konus", "rozet": "Hareketli",
   "yonerge": "Say and do! · Söyle ve yap!",
   "metin": "**Hands** up, **hands** down,<br>**touch** your **head** and **turn** around!<br>**Eyes**, **ears**, **mouth** and **nose** —<br>**clap** your hands and **touch** your **toes**!"},
  {"tip": "cizim", "ikon": "grup", "rozet": "Ailemle",
   "yonerge": "Ask your family: How old are you? Draw a cake for one person. Draw the candles. · Ailene yaşını sor. Birinin pastasını mumlarıyla çiz.",
   "yuk": 56, "etiket": "Happy birthday, …!"},
 ]],
 "oz_degerlendirme": [
  "Vücut bölümlerini dinleyince gösterebiliyorum.",
  "Kıyafet ve renkleri dinleyip kişiyi bulabiliyorum.",
  "Yaşları dinleyince doğru sayıyı bulabiliyorum."],
 "ogretmen": {
  "amac": "Öğrenci vücut bölümleri, fiziksel özellikler (tall/short, big/small), kıyafetler, yaş ve doğum günü içeriğini dinleyerek görselle eşleştirir; tekerlemeyi hareketle ve doğru vurguyla söyler. (ENG.2.3.L1–L4 ve P1 birlikte.)",
  "materyal": ["Kurşun kalem, boya kalemleri", "Dinleme metni (Uygulama bölümünde)"],
  "uygulama": [
   "Hazırlık (L1): “Touch your head! Touch your nose!” diyerek ısınma yapın.",
   "1. görev: “1. hair 2. eye 3. arm 4. hand 5. leg 6. foot” (her kelimeyi iki kez).",
   "2. görev: “1. The dog is big. The cat is small. 2. The teacher is tall. Yusuf is short. 3. Grandpa is tall. Kerem is short.”",
   "3. görev: “Ece is wearing a pink dress. Kerem is wearing a blue T-shirt. Yusuf is wearing a red sweater. Ayşe is wearing a green cardigan and a brown skirt.”",
   "4. görev: “1. I’m eight. 2. I’m seven. 3. I’m nine.”",
   "5. görev: “It’s Ece’s birthday. Ece is seven. Kerem has a present. There is a big cake.”",
   "6. görev (P1): vurgulu kelimelerde hareket yapılır; hızlanarak üç kez söyleyin.",
   "7. görevi eve gönderin; ertesi gün “How old is your dad?” diye sorun (L4)."],
  "farklilastirma": {
   "destek": "1. görevde 4 bölümle (hair, eye, hand, foot) başlayın; metni gösterip okuyun.",
   "zengin": "Öğrenci 3. görevdeki bir çocuğu anlatsın, arkadaşı tahmin etsin."},
  "olcme": "Vücut bölümlerini duyunca doğru yeri gösteriyor mu? Kıyafet+renk ipucunu birlikte kullanıyor mu? Sayıları (7-9) dinleyerek ayırt ediyor mu?"}
})


E.append({
 "dosya": "ENG.2.3_E2", "sinif": S, "no": "10",
 "kod": "ENG.2.3.R1–R4 · V1",
 "kazanim": kaz("ENG.2.3.V1"),
 "baslik": "Read about Me!",
 "sure": "2 ders saati", "bicim": "bireysel",
 "sayfalar": [[
  {"tip": "gorsel", "genislik": "yarim", "ikon": "oku",
   "yonerge": "Read the words. Write them in the boxes. · Kelimeleri oku, doğru kutuya yaz.",
   "gorsel": Y(U, "V02"), "gyuk": 42,
   "alt": [{"tip": "ogeler", "ogeler": ["hair", "eye", "mouth", "ear", "nose"]}],
   "cevap": "Saç: hair · Göz: eye · Ağız: mouth · Kulak: ear · Burun: nose"},
  {"tip": "gorsel", "genislik": "yarim", "ikon": "oku",
   "yonerge": "Read. Monster A or B? Write. · Oku. Hangi canavar? A ya da B yaz.",
   "gyuk": 26, "gsutun": 50,
   "gorseller": [dict(x, etiket=e) for x, e in zip(KS(U, "V16", range(2), 0.12), ["A", "B"])],
   "alt": [{"tip": "tablo", "baslik": ["Read", "A / B"], "satir_yuk": 7.5,
            "satirlar": [["It has three eyes.", {"cevap": "A"}], ["It has four legs.", {"cevap": "B"}],
                         ["It has four arms.", {"cevap": "A"}], ["It has one eye.", {"cevap": "B"}]]}],
   "cevap": "A · B · A · B"},
  {"tip": "gorsel", "ikon": "oku",
   "yonerge": "Read the words. Write the number under the picture. · Kelimeleri oku. Resmin altına numarasını yaz.",
   "alt": [{"tip": "ogeler", "ogeler": ["1 · hat", "2 · dress", "3 · T-shirt", "4 · shoes", "5 · trousers", "6 · socks", "7 · skirt", "8 · sweater"]}],
   "gyuk": 20, "gsutun": 25, "bos_en": 9,
   "gorseller": B(KS(U, "V04", range(8), 0.0), ["3", "5", "2", "7", "4", "1", "6", "8"]),
   "cevap": "Tişört 3 · Pantolon 5 · Elbise 2 · Etek 7 · Ayakkabı 4 · Şapka 1 · Çorap 6 · Kazak 8"},
 ], [
  {"tip": "gorsel", "ikon": "oku",
   "yonerge": "Look at the table. Read. True or false? · Tabloya bak (çocuklar yukarıdan aşağı 1, 2, 3). Oku, D ya da Y’yi boya.",
   "gorsel": Y(U, "V13"), "gyuk": 40,
   "alt": [{"tip": "dy", "ifadeler": [
       {"ifade": "Child 1 has a hat.", "cevap": "D"},
       {"ifade": "Child 2 has shoes.", "cevap": "Y"},
       {"ifade": "Child 3 has a scarf.", "cevap": "Y"}]}],
   "cevap": "1. D · 2. Y · 3. Y (3. çocukta atkı yok)"},
  {"tip": "gorsel", "genislik": "yarim", "ikon": "oku",
   "yonerge": "Read the invitation. Write. · Davetiyeyi oku, tabloyu doldur.",
   "gorsel": Y(U, "V10"), "gyuk": 22,
   "alt": [{"tip": "metin", "metin": "Hello! I’m **Ayşe**. I’m **eight**.<br>Come to my birthday party!<br>Day: **Saturday**"},
           {"tip": "tablo", "baslik": ["Who?", "How old?", "Day?"], "satir_yuk": 9,
            "satirlar": [[{"cevap": "Ayşe"}, {"cevap": "8"}, {"cevap": "Saturday"}]]}],
   "cevap": "Ayşe · 8 · Saturday"},
  {"tip": "gorsel", "genislik": "yarim", "ikon": "eslestir",
   "yonerge": "Match the body part and the clothes. · Vücut bölümünü kıyafetle eşleştir.",
   "gorsel": Y(U, "V14"), "gyuk": 50,
   "cevap": "Baş–şapka · El/kol–eldiven · Ayak–ayakkabı · Bacak–pantolon"},
  {"tip": "cizim", "ikon": "grup", "rozet": "İkili",
   "yonerge": "Read and draw your monster: It has two heads, three eyes, four arms and two legs. Show your friend. · Oku ve canavarını çiz, arkadaşına göster.",
   "yuk": 34, "cevap": "2 baş, 3 göz, 4 kol, 2 bacak"},
 ]],
 "oz_degerlendirme": [
  "Vücut bölümlerinin adlarını okuyabiliyorum.",
  "Kıyafet kelimelerini okuyup resimle eşleştirebiliyorum.",
  "Kısa bir davetiyeden bilgi bulabiliyorum."],
 "ogretmen": {
  "amac": "Öğrenci vücut bölümü, kıyafet, yaş ve doğum günü sözcüklerini okur; kısa betimlemeleri ve davetiyeyi okuyup ayrıntı bulur. (ENG.2.3.R1–R4 ve V1 birlikte.)",
  "materyal": ["Kurşun kalem, boya kalemleri"],
  "uygulama": [
   "Hazırlık (R1): Kendi yüzünüzü gösterip kelimeleri söyleyin; sonra yazılı hâlini gösterin.",
   "1. görevde kutulara kelime bankasından kopyalarlar.",
   "2. görevde canavarlardaki göz, kol, bacak sayısını önce birlikte sayın.",
   "4. görevde tablo okumayı gösterin: satır çocuk, sütun eşya; ✓ var, ✗ yok demek.",
   "5. görevde davetiyeyi koro hâlinde okuyun, sonra tabloyu doldursunlar.",
   "7. görevde arkadaşlar canavarları karşılaştırsın: “My monster has three eyes.” (R4)."],
  "farklilastirma": {
   "destek": "3. görevde dört kıyafetle sınırlayın; 4. görevde ilk iki ifadeyi birlikte yapın.",
   "zengin": "Öğrenci kendi canavarı için 3 cümle yazsın, arkadaşı okuyup çizsin."},
  "olcme": "Kelimeleri resimsiz okuyabiliyor mu? Tablo ve davetiyeden doğru bilgiyi buluyor mu?"}
})


E.append({
 "dosya": "ENG.2.3_E3", "sinif": S, "no": "11",
 "kod": "ENG.2.3.W1–W6 · G1",
 "kazanim": kaz("ENG.2.3.W3"),
 "baslik": "Write: Birthday and Clothes",
 "sure": "2 ders saati", "bicim": "bireysel",
 "sayfalar": [[
  {"tip": "gorsel", "ikon": "yaz",
   "yonerge": "Look at the wardrobe. Count and write. · Dolaba bak. Say ve yaz.",
   "gorsel": Y(U, "V06"), "gyuk": 44,
   "alt": [{"tip": "tablo", "baslik": ["How many …?", "Write · Yaz"], "satir_yuk": 9,
            "satirlar": [["hats", {"cevap": "three hats"}], ["T-shirts", {"cevap": "two T-shirts"}], ["dresses", {"cevap": "one dress"}]]}],
   "cevap": "three hats · two T-shirts · one dress"},
  {"tip": "tablo", "ikon": "yaz",
   "yonerge": "Look at the picture. Complete. · Resme bak, cümleleri tamamla.",
   "baslik": ["", "Complete · Tamamla"], "satir_yuk": 10,
   "satirlar": [["Kerem is wearing a blue ___ .", {"cevap": "T-shirt"}],
                ["Yusuf is wearing a red ___ .", {"cevap": "sweater"}],
                ["Ece is wearing a pink ___ .", {"cevap": "dress"}]],
   "cevap": "T-shirt · sweater · dress",
   "gorsel": Y(U, "V05"), "gyuk": 30},
 ], [
  {"tip": "gorsel", "genislik": "yarim", "ikon": "yaz",
   "yonerge": "Write what they say. · Ne diyorlar? Yaz.",
   "gorsel": Y(U, "V11"), "gyuk": 30,
   "alt": [{"tip": "ogeler", "ogeler": ["Happy birthday!", "Thank you!"]},
           {"tip": "tablo", "baslik": ["", "Write"], "satir_yuk": 9,
            "satirlar": [["Kerem", {"cevap": "Happy birthday!"}], ["Ece", {"cevap": "Thank you!"}]]}],
   "cevap": "Kerem: Happy birthday! · Ece: Thank you!"},
  {"tip": "tablo", "genislik": "yarim", "ikon": "dusun",
   "yonerge": "Put the words in order. · Kelimeleri sıraya koy.",
   "baslik": ["Words", "Sentence"], "satir_yuk": 11,
   "satirlar": [["seven / I’m", {"cevap": "I’m seven."}], ["is / big / The dog", {"cevap": "The dog is big."}],
                ["a hat / have / I", {"cevap": "I have a hat."}]],
   "cevap": "I’m seven. · The dog is big. · I have a hat."},
  {"tip": "cizim", "ikon": "boya",
   "yonerge": "Make a birthday card for a friend. Write: Happy birthday, …! You are … · Arkadaşına doğum günü kartı yap.",
   "yuk": 50, "etiket": "Happy birthday, …!"},
  {"tip": "metin", "ikon": "grup", "rozet": "Ailemle",
   "yonerge": "Write about you at home. Read it to your family. · Evde kendini yaz, ailene oku.",
   "metin": "I’m ________ . I’m ______ years old.<br>I have ______ hair and ______ eyes."},
 ]],
 "oz_degerlendirme": [
  "Kıyafet ve sayı kelimelerini yazabiliyorum.",
  "Doğum günü kartı yazabiliyorum.",
  "Kendimi kısa cümlelerle yazabiliyorum."],
 "ogretmen": {
  "amac": "Öğrenci kıyafet, sayı, yaş ve doğum günü sözcüklerini kalıp cümlelerde yazar; kelimeleri sıralayarak cümle kurar, kısa bir kart ve kendini tanıtan cümleler yazar. (ENG.2.3.W1–W6 ve G1 birlikte.)",
  "materyal": ["Kurşun kalem, boya kalemleri"],
  "uygulama": [
   "Hazırlık (W1): “three hats” ifadesini tahtaya yazın; çoğul -s ekini renkle gösterin.",
   "1. görevde önce sözlü sayın, sonra yazdırın (W2-W3).",
   "2. görevde resimdeki kıyafet renklerini birlikte söyleyin.",
   "3. ve 4. görevde kalıpları kopyalayıp sıralarlar (G1).",
   "5. görevde kartları sınıfta arkadaşlarına versinler (W5); 6. görevi eve gönderin (W6)."],
  "farklilastirma": {
   "destek": "1. görevde yalnız sayı yazdırın (3, 2, 1); 7. görevde ilk satır yeterli.",
   "zengin": "6. görevdeki karta bir cümle ekletin: “I have a present for you.”"},
  "olcme": "Çoğul -s ekini kullanıyor mu? Kalıp cümleleri doğru tamamlıyor mu? Yazdığını okuyabiliyor mu?"}
})


E.append({
 "dosya": "ENG.2.3_E4", "sinif": S, "no": "12",
 "kod": "ENG.2.3.S1–S6",
 "kazanim": kaz("ENG.2.3.S3"),
 "baslik": "Guess Who? Let’s Talk!",
 "sure": "2 ders saati", "bicim": "grup",
 "sayfalar": [[
  {"tip": "adimlar", "genislik": "yarim", "ikon": "grup", "rozet": "Hareketli",
   "yonerge": "Play “Touch your …”. · “Touch your …” oyununu oyna.",
   "adimlar": ["Lider bir vücut bölümü söyler: “Touch your nose!”", "Herkes dokunur ve tekrar eder: “My nose!”", "Lider yanlış yeri gösterirse kandırmaya çalışır; sözü dinle!", "Üç turdan sonra lider değişir."]},
  {"tip": "gorsel", "genislik": "yarim", "ikon": "konus", "rozet": "İkili",
   "yonerge": "Describe a monster. Your friend says A or B. · Bir canavarı anlat, arkadaşın A mı B mi bulsun.",
   "gyuk": 26, "gsutun": 50,
   "gorseller": [dict(x, etiket=e) for x, e in zip(KS(U, "V16", range(2), 0.12), ["A", "B"])],
   "alt": [{"tip": "metin", "metin": "It has … eyes. It has … legs."}],
   "cevap": "A: three eyes, four arms, two legs · B: one eye, two arms, four legs"},
  {"tip": "gorsel", "ikon": "konus", "rozet": "İkili",
   "yonerge": "Be a child in the table. Say: I have a hat and shoes. Your friend guesses: Child 1! · Tablodan bir çocuk seç, sahip olduklarını söyle. Arkadaşın bulsun, numarasını yazsın.",
   "gorsel": Y(U, "V13"), "gyuk": 38,
   "alt": [{"tip": "tablo", "baslik": ["Round · Tur", "I am … (child number)"], "satir_yuk": 9,
            "satirlar": [["1", {"cevap": "…"}], ["2", {"cevap": "…"}]]}],
   "cevap": "Child 1: hat, scarf, shoes · Child 2: coat, scarf · Child 3: hat, coat, shoes"},
 ], [
  {"tip": "gorsel", "ikon": "konus", "rozet": "İkili",
   "yonerge": "Act it out: It’s Ece’s birthday. · Ece’nin doğum günü. Canlandırın.",
   "gorsel": Y(U, "V07"), "gyuk": 34,
   "alt": [{"tip": "metin", "metin": "**Kerem:** Happy birthday, Ece! This is for you.<br>**Ece:** Thank you, Kerem!<br>**Kerem:** How old are you?<br>**Ece:** I’m seven."}],
   "cevap": "Canlandırma (gözlem)."},
  {"tip": "tablo", "ikon": "grup", "rozet": "Hareketli",
   "yonerge": "Ask 4 friends: How old are you? Write. Then tell the class. · Dört arkadaşına yaşını sor, yaz, sınıfa söyle.",
   "baslik": ["Name · Ad", "Age · Yaş"], "satir_yuk": 9,
   "satirlar": [["", {"cevap": "…"}], ["", {"cevap": "…"}], ["", {"cevap": "…"}], ["", {"cevap": "…"}]],
   "cevap": "Öğrenciye özgü: “Ali is eight.”"},
  {"tip": "gorsel", "ikon": "konus",
   "yonerge": "Point and say: The dog is big. The cat is small. Tick ✓ when you say it. · Gösterip söyle, söylediğin resme ✓ koy.",
   "gyuk": 22, "gsutun": 25, "bos_en": 9,
   "gorseller": B(KS(U, "V03", range(4), 0.15), ["tall / short", "big / small", "tall / short", "tall / short"]),
   "cevap": "The teacher is tall. Yusuf is short. · The dog is big. The cat is small. · Grandpa is tall. Kerem is short. · Ayşe is tall. Ece is short."},
 ]],
 "oz_degerlendirme": [
  "Vücut bölümlerini söyleyebiliyorum.",
  "Doğum günü konuşmasını canlandırabiliyorum.",
  "Arkadaşıma yaşını sorup cevabı söyleyebiliyorum."],
 "ogretmen": {
  "amac": "Öğrenci vücut bölümleri, kıyafetler, fiziksel özellikler ve yaş üzerine konuşur; model diyalogu canlandırır, tahmin oyunlarında betimleme yapar ve topladığı bilgiyi paylaşır. (ENG.2.3.S1–S6 birlikte.)",
  "materyal": ["Kurşun kalem", "Doğum günü şapkası ya da hediye kutusu (isteğe bağlı)"],
  "uygulama": [
   "Hazırlık (S1): 1. oyunla dersi başlatın.",
   "2. görevde model cümleyi gösterin; ikililer sırayla anlatsın (S2-S3).",
   "3. görevde önce tablodaki ✓ ve ✗ işaretlerini birlikte okuyun.",
   "4. görevde canlandırmayı sınıf önünde 2-3 ikiliye yaptırın (S4).",
   "5. görevde sonucu “Ali is eight.” biçiminde söyletin (S5).",
   "6. görevde tall/short, big/small sözlerini karşılaştırmayla kurdurun; dersi “Bugün ne söyledin?” sorusuyla bitirin (S6)."],
  "farklilastirma": {
   "destek": "Kalıpları tahtaya yazın; tahminde yalnız numara söylemesi yeterlidir.",
   "zengin": "Öğrenci kendini anlatsın, sınıf tahmin etsin: “I have brown hair. I’m wearing a blue T-shirt.”"},
  "olcme": "Betimlemede sayı ve vücut bölümünü doğru kullanıyor mu? Soruyu (How old are you?) doğru soruyor mu? Canlandırmada sırasını bekliyor mu?"}
})


if __name__ == "__main__":
    sec = sys.argv[1:]
    for d in E:
        if not sec or d["dosya"] in sec: print(yaz(d))
