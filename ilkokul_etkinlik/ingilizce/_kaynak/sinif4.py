"""4. sınıf İngilizce etkinlikleri (1. dönem: E4.1-E4.5), ünite başına 3 etkinlik:
E1 Dinleme (L) · E2 Konuşma (S) · E3 Ünite oyunu ve proje (L + S). 4. sınıf programında yalnız dinleme ve konuşma çıktısı var."""
import sys
sys.path.insert(0, "/mnt/project-files/ilkokul_etkinlik/ingilizce/_kaynak")
from ing import yol, kart, kartlar, cikti, yaz

S = 4
E = []


def Y(u, v): return yol(S, u, v)
def KS(u, v, idx, bant=0.0, **k): return kartlar(S, u, v, idx, bant, **k)
def B(x, cevaplar, **k): return [dict(a, bos=True, cevap=c, **k) for a, c in zip(x, cevaplar)]
def kaz(*kodlar): return " · ".join(m for _, m in cikti(S, list(kodlar)))


def OGR(amac, materyal, uygulama, destek, zengin, olcme):
    return {"amac": amac, "materyal": materyal, "uygulama": uygulama,
            "farklilastirma": {"destek": destek, "zengin": zengin}, "olcme": olcme}


def bayrak():
    return ["Turkey", "America", "Britain", "Germany", "Japan", "Russia", "Pakistan"]


# ───────────────────────── E4.1 Classroom Rules ─────────────────────────
U = "E4.1"
E.append({
 "dosya": "E4.1_E1", "sinif": S, "no": "01", "kod": "E4.1.L1–L4", "kazanim": kaz("E4.1.L1", "E4.1.L2", "E4.1.L3", "E4.1.L4"),
 "baslik": "Listen: Classroom Rules", "sure": "2 ders saati", "bicim": "bireysel",
 "sayfalar": [[
  {"tip": "gorsel", "ikon": "dinle",
   "yonerge": "Listen to the instructions and number the pictures. · Yönergeleri dinle, resimlerin altına numara yaz.",
   "gyuk": 30, "gsutun": 16.6, "bos_en": 9,
   "gorseller": B(KS(U, "V04", range(6), 0.15), ["4", "1", "6", "3", "5", "2"]),
   "cevap": "Tahta 4 · Pencere 1 · Kapı 6 · Işık açık 3 · Işık kapalı 5 · Kitap verme 2"},
  {"tip": "gorsel", "ikon": "dinle",
   "yonerge": "Listen. Who asks for permission? Who makes a request? Write P or R. · Dinle. İzin isteyen resme P, rica eden resme R yaz.",
   "gyuk": 32, "gsutun": 33, "bos_en": 9,
   "gorseller": B([dict(yol=Y(U, v)) for v in ("V01", "V02", "V03")], ["P", "P", "R"]),
   "cevap": "Kerem kapıda: P (May I come in?) · Ayşe el kaldırmış: P (Can I go out?) · Ece cetvel istiyor: R (Give me the ruler, please.)"},
  {"tip": "gorsel", "ikon": "dinle",
   "yonerge": "Listen. Circle the numbers you hear on the bingo card. · Dinle. Duyduğun sayıları tombala kartının halkalı kutularına yaz.",
   "gorsel": Y(U, "V13"), "gyuk": 50,
   "cevap": "Halkalı kutulara sırayla: 12, 19, 27, 34, 41, 50"},
 ], [
  {"tip": "gorsel", "ikon": "dinle",
   "yonerge": "Listen and count the pencils. Write the number. · Dinle, kalemleri say, sayıyı yaz.",
   "gorsel": Y(U, "V06"), "gyuk": 30,
   "alt": [{"tip": "tablo", "baslik": ["Box", "How many pencils?"], "satir_yuk": 9,
            "satirlar": [["1 (top)", {"cevap": "thirty-four (34)"}], ["2 (bottom)", {"cevap": "forty-seven (47)"}]]}],
   "cevap": "34 · 47"},
  {"tip": "gorsel", "genislik": "yarim", "ikon": "isaretle",
   "yonerge": "Listen to the teacher. True or false? · Öğretmeni dinle. D ya da Y.",
   "gorsel": Y(U, "V08"), "gyuk": 28,
   "alt": [{"tip": "dy", "ifadeler": [
       {"ifade": "The bin is full.", "cevap": "Y"},
       {"ifade": "There is paper on the floor.", "cevap": "D"},
       {"ifade": "Yusuf, clean up, please!", "cevap": "D"}]}],
   "cevap": "1. Y (çöp kutusu boş) · 2. D · 3. D"},
  {"tip": "gorsel", "genislik": "yarim", "ikon": "dinle",
   "yonerge": "Listen. Which picture? Write the number. · Dinle. Hangi resim? Numarasını yaz.",
   "gyuk": 22, "gsutun": 50, "bos_en": 9,
   "gorseller": B(KS(U, "V12", range(4), 0.15), ["2", "4", "1", "3"]),
   "cevap": "Kapı açık-ışık kapalı 2 · Kapı kapalı-ışık açık 4 · Kapı açık-ışık açık 1 · Kapı kapalı-ışık kapalı 3"},
  {"tip": "adimlar", "ikon": "grup", "rozet": "Hareketli",
   "yonerge": "Play “Teacher Says”. · “Teacher says” oyununu oyna.",
   "adimlar": ["Öğretmen yönergeyi “Teacher says” ile başlatırsa yap: “Teacher says, stand up!”", "Başlatmazsa yapma: “Sit down!”", "Yanılan bir sayı söyler: “twenty-three!” ve oyuna devam eder.", "Yönergeler: open/close the door, look at the board, turn on/off the light, be quiet."]},
 ]],
 "oz_degerlendirme": ["Sınıf yönergelerini dinleyince anlıyorum.", "İzin ve rica cümlelerini ayırt edebiliyorum.", "1-50 arası sayıları dinleyince tanıyorum."],
 "ogretmen": OGR(
  "Öğrenci rica ve izin içeren kısa sözceleri, sınıf yönergelerini ve 1-50 arası sayıları dinleyerek tanır.",
  ["Kurşun kalem", "Dinleme metni (Uygulama bölümünde)"],
  ["Hazırlık: Sınıfta kapıyı açıp kapatarak “Open/close the door” diyerek ısınma yapın.",
   "1. görev: “1. Open the window, please. 2. Give me the book, please. 3. Turn on the light. 4. Clean the board, please. 5. Turn off the light. 6. Close the door, please.”",
   "2. görev: “Kerem: May I come in? — Teacher: Yes, you can. · Ayşe: Can I go out? — Teacher: Sorry, not right now. · Ece: Give me the ruler, please. — Yusuf: Here you are.”",
   "3. görev: “twelve, nineteen, twenty-seven, thirty-four, forty-one, fifty” (yukarıdan aşağı halka sırasıyla).",
   "4. görev: “In box one, there are thirty-four pencils. In box two, there are forty-seven pencils.” (10’luk desteleri saydırın.)",
   "5. görev: “The bin is empty. There is paper on the floor. Yusuf, clean up, please!”",
   "6. görev: “1. The door is open and the light is on. 2. The door is open and the light is off. 3. The door is closed and the light is off. 4. The door is closed and the light is on.”",
   "7. oyunda yanılan öğrenci 1-50 arası sayı söyler."],
  "Sayıları onluk kartlarla gösterin; 3. görevde üç sayı yeterli.",
  "Öğrenci 1. görevdeki yönergelerden birini söylesin, sınıf yapsın.",
  "İzin (May I …?) ile rica (… please) cümlelerini ayırt ediyor mu? 20-50 arası sayıları (özellikle -teen/-ty) karıştırıyor mu?")
})

E.append({
 "dosya": "E4.1_E2", "sinif": S, "no": "02", "kod": "E4.1.S1–S4", "kazanim": kaz("E4.1.S1", "E4.1.S2", "E4.1.S3", "E4.1.S4"),
 "baslik": "Talk: May I Come In?", "sure": "2 ders saati", "bicim": "ikili",
 "sayfalar": [[
  {"tip": "gorsel", "ikon": "konus", "rozet": "İkili",
   "yonerge": "Act it out. Ask for permission. · Canlandırın. İzin isteyin, cevap verin.",
   "gorsel": Y(U, "V01"), "gyuk": 36,
   "alt": [{"tip": "metin", "metin": "**Kerem:** Knock, knock! May I come in?<br>**Teacher:** Yes, you can. / Sure, come in. / Sorry, not right now.<br>**Kerem:** Thank you!"}],
   "cevap": "Canlandırma (gözlem)."},
  {"tip": "gorsel", "ikon": "konus", "rozet": "İkili",
   "yonerge": "Make requests. Point to an object and ask your friend. · Arkadaşından bir eşya rica et. Kartlardaki kalıbı kullan.",
   "gorsel": Y(U, "V03"), "gyuk": 32,
   "alt": [{"tip": "ogeler", "ogeler": ["eraser", "ruler", "pencil sharpener", "pencil case", "book"]},
           {"tip": "metin", "metin": "**A:** Give me the ………, please.<br>**B:** Sure. Here you are. / Sorry, I need it.<br>**A:** Thank you!"}],
   "cevap": "Örnek: Give me the ruler, please. — Here you are."},
  {"tip": "gorsel", "ikon": "konus", "rozet": "İkili",
   "yonerge": "Give instructions for each picture. Your friend does it. Tick ✓. · Her resim için yönerge ver, arkadaşın yapsın, ✓ koy.",
   "gyuk": 26, "gsutun": 16.6, "bos_en": 9,
   "gorseller": B(KS(U, "V04", range(6), 0.15), ["Clean the board.", "Open the window.", "Close the door.", "Turn on the light.", "Turn off the light.", "Give me the book."]),
   "cevap": "Clean the board · Open the window · Close the door · Turn on the light · Turn off the light · Give me the book, please."},
 ], [
  {"tip": "gorsel", "genislik": "yarim", "ikon": "konus",
   "yonerge": "It’s dark. What does Ayşe say? Tick and say. · Sınıf karanlık. Ayşe ne der? İşaretle ve söyle.",
   "gorsel": Y(U, "V05"), "gyuk": 24,
   "alt": [{"tip": "isaretle", "secenekler": [{"metin": "May I turn on the light?", "dogru": True}, {"metin": "Close the window, please."}, {"metin": "Be quiet, please."}]}],
   "cevap": "May I turn on the light?"},
  {"tip": "gorsel", "genislik": "yarim", "ikon": "konus", "rozet": "İkili",
   "yonerge": "In the library. Act it out. · Kütüphanede canlandırın.",
   "gorsel": Y(U, "V11"), "gyuk": 24,
   "alt": [{"tip": "metin", "metin": "**Ece:** Can I take this book, please?<br>**Librarian:** Of course. Here you are.<br>**Ece:** Thank you!"}],
   "cevap": "Canlandırma (gözlem)."},
  {"tip": "gorsel", "ikon": "konus", "rozet": "Grup",
   "yonerge": "Count the children in each class. Say the numbers. · Her sınıftaki öğrenciyi say (1 yüz = 5 öğrenci). Sayıları söyle ve yaz.",
   "gorsel": Y(U, "V10"), "gyuk": 32,
   "alt": [{"tip": "tablo", "baslik": ["4A", "4B", "4C"], "satir_yuk": 9,
            "satirlar": [[{"cevap": "thirty (30)"}, {"cevap": "twenty-five (25)"}, {"cevap": "thirty-five (35)"}]]}],
   "cevap": "4A 30 · 4B 25 · 4C 35 (beşer sayarak: five, ten, fifteen …)"},
  {"tip": "adimlar", "ikon": "grup", "rozet": "Hareketli",
   "yonerge": "Count to fifty in a circle. · Çember olun, elliye kadar sayın.",
   "adimlar": ["Herkes sırayla bir sayı söyler: one, two, three …", "5 ve 5’in katlarında sayı yerine el çırpılır.", "Yanılan çemberin ortasına geçer ve bir yönerge verir: “Stand up, please!”", "Fifty’ye ulaşınca tersine sayın."]},
 ]],
 "oz_degerlendirme": ["İzin isteyip izin verebiliyorum.", "Arkadaşımdan nazikçe bir şey rica edebiliyorum.", "Elliye kadar sayabiliyorum."],
 "ogretmen": OGR(
  "Öğrenci kısa sözcelerle izin ister ve verir, basit ricalarda bulunur, sınıf yönergeleri verir ve uygular, elliye kadar sayar.",
  ["Okul eşyaları (silgi, cetvel, kalemtıraş, kalem kutusu)"],
  ["Hazırlık: Kapıyı çalıp “May I come in?” diye kendiniz canlandırın.",
   "1. görevde üç cevap seçeneğini de denetin (Yes, you can / Sure / Sorry, not right now).",
   "2. görevde gerçek eşyalarla oynatın.",
   "3. görevde yönerge veren “please” eklesin.",
   "6. görevde beşer saymayı tahtada gösterin.",
   "7. oyunda yanılan öğrenci sınıfa yönerge verir."],
  "Kalıpları kartlara yazıp masaya koyun; cevapta “Yes/No” yeterli.",
  "Öğrenci kendi sınıf kurallarını söyleyerek sınıfa yönerge versin.",
  "İzin ve ricada uygun kalıbı ve “please / thank you” sözlerini kullanıyor mu? Sayarken onluk geçişlerde (29-30, 39-40) takılıyor mu?")
})

E.append({
 "dosya": "E4.1_E3", "sinif": S, "no": "03", "kod": "E4.1.L1–L4 · S1–S4", "kazanim": kaz("E4.1.S3", "E4.1.L4"),
 "baslik": "Project: Our Class Rules", "sure": "2 ders saati", "bicim": "grup",
 "sayfalar": [[
  {"tip": "gorsel", "ikon": "grup", "rozet": "Grup",
   "yonerge": "Make your class rules poster. Say a rule for each picture. Copy it on the poster. · Grup olarak sınıf kuralları afişi yapın; her simge için kural söyleyin ve yazın.",
   "gorsel": Y(U, "V07"), "gyuk": 50,
   "alt": [{"tip": "ogeler", "ogeler": ["Clean up, please.", "Don’t be late.", "Open your books.", "Raise your hand.", "Be kind and quiet."]}],
   "cevap": "Çöp kutusu: Clean up, please. · Saat: Don’t be late. · Kitap: Open your books. · El kaldıran çocuk: Raise your hand. · Gülen yüz: Be kind and quiet."},
  {"tip": "gorsel", "ikon": "konus",
   "yonerge": "Put the story in order. Then act it out. · Hikâyeyi sırala, sonra canlandır.",
   "gyuk": 30, "gsutun": 33, "bos_en": 10,
   "gorseller": B(KS(U, "V09", range(3), 0.2), ["3", "1", "2"]),
   "cevap": "Kapıyı çalıyor (1) → öğretmen içeri çağırıyor (2) → masasında oturuyor (3). Resimlerin altına 3 · 1 · 2."},
 ], [
  {"tip": "gorsel", "ikon": "grup", "rozet": "Grup · Hareketli",
   "yonerge": "Play Bingo! Write 6 numbers (1-50) in the circles. Listen to the caller. · Halkalara 1-50 arası 6 sayı yaz. Sayıları dinle, duyduğunu işaretle.",
   "gorsel": Y(U, "V13"), "gyuk": 50,
   "cevap": "Öğrenciye özgü; altı sayısı söylenen ilk öğrenci “Bingo!” der."},
  {"tip": "gorsel", "ikon": "konus", "rozet": "İkili",
   "yonerge": "The teacher shows a picture. The light is off. Ask for permission and make a request. · Öğretmen ışığı kapattı. İzin ve rica cümlesi söyleyin.",
   "gorsel": Y(U, "V14"), "gyuk": 34,
   "alt": [{"tip": "metin", "metin": "Örnek: Ayşe: **May I** open the window? — Teacher: Sorry, not right now.<br>Kerem: **Say that again, please.**"}],
   "cevap": "Örnek: May I turn on the light? / Can I go out? / Say that again, please."},
 ]],
 "oz_degerlendirme": ["Grubumla sınıf kurallarını İngilizce söyleyebiliyorum.", "Tombalada sayıları dinleyip bulabiliyorum.", "Bir hikâyeyi sıralayıp canlandırabiliyorum."],
 "ogretmen": OGR(
  "Öğrenci ünitedeki yönerge, rica, izin ve sayı dilini bir afiş projesi, tombala oyunu ve canlandırmayla birlikte kullanır (dinleme ve konuşma bütünleşik).",
  ["Karton, boya kalemleri (afiş)", "Tombala için sayı kartları 1-50"],
  ["1. görevde gruplar afişi hazırlayıp sınıfa sunsun; afiş panoya asılır.",
   "2. görevde sıralamayı yaptıktan sonra ikililer canlandırsın.",
   "3. görevde siz sayıları çekip okuyun; öğrenciler dinleyip işaretler (L4).",
   "4. görevde “Say that again, please.” kalıbını da kullandırın."],
  "Afişte yalnız iki kuralı yazdırın; tombalada 1-20 ile sınırlayın.",
  "Sayıları çekme görevini öğrenci üstlensin (S4).",
  "Grupta herkes en az bir kural söyledi mi? Tombalada sayıları doğru tanıyor mu?")
})

# ───────────────────────── E4.2 Nationality ─────────────────────────
U = "E4.2"
E.append({
 "dosya": "E4.2_E1", "sinif": S, "no": "04", "kod": "E4.2.L1–L2", "kazanim": kaz("E4.2.L1", "E4.2.L2"),
 "baslik": "Listen: Where Are You From?", "sure": "2 ders saati", "bicim": "bireysel",
 "sayfalar": [[
  {"tip": "gorsel", "ikon": "dinle",
   "yonerge": "Listen and number the flags. · Dinle, bayrakların altına numara yaz.",
   "gyuk": 22, "gsutun": 25, "bos_en": 9,
   "gorseller": B(KS(U, "V01", range(7), 0.0), ["4", "2", "6", "1", "3", "7", "5"]),
   "cevap": "Turkey 4 · America 2 · Britain 6 · Germany 1 · Japan 3 · Russia 7 · Pakistan 5"},
  {"tip": "gorsel", "ikon": "dinle",
   "yonerge": "Listen to the pen friends. Write their names on the cards. · Mektup arkadaşlarını dinle, adlarını kartlara yaz.",
   "gorsel": Y(U, "V05"), "gyuk": 50,
   "alt": [{"tip": "ogeler", "ogeler": ["Tom", "Kenji", "Lucy", "Ivan"]}],
   "cevap": "Birleşik Krallık kartı: Tom · Japonya: Kenji · ABD: Lucy · Rusya: Ivan"},
 ], [
  {"tip": "gorsel", "ikon": "dinle",
   "yonerge": "Listen. Who has which flag? Write the countries. · Dinle. Çocukların tuttuğu bayrağın ülkesini yaz.",
   "gorsel": Y(U, "V04"), "gyuk": 36,
   "alt": [{"tip": "tablo", "baslik": ["Ece", "Kerem", "Ayşe", "Yusuf"], "satir_yuk": 9,
            "satirlar": [[{"cevap": "Japan"}, {"cevap": "Turkey"}, {"cevap": "Germany"}, {"cevap": "Britain"}]]}],
   "cevap": "Ece Japan · Kerem Turkey · Ayşe Germany · Yusuf Britain"},
  {"tip": "gorsel", "genislik": "yarim", "ikon": "isaretle",
   "yonerge": "Listen to Kerem and Ece at the airport. True or false? · Havalimanında Kerem ve Ece’yi dinle. D ya da Y.",
   "gorsel": Y(U, "V08"), "gyuk": 26,
   "alt": [{"tip": "dy", "ifadeler": [
       {"ifade": "Kerem goes to Germany.", "cevap": "D"},
       {"ifade": "Ece goes to Russia.", "cevap": "Y"},
       {"ifade": "Ece’s suitcase is purple.", "cevap": "D"}]}],
   "cevap": "1. D · 2. Y (Japonya) · 3. D"},
  {"tip": "gorsel", "genislik": "yarim", "ikon": "dinle",
   "yonerge": "Listen. Where are the cities? Write the city names in the circles. · Dinle. Şehirleri haritadaki halkalara yaz.",
   "gorsel": Y(U, "V03"), "gyuk": 30,
   "alt": [{"tip": "ogeler", "ogeler": ["Samsun", "Antalya", "Van", "İzmir"]}],
   "cevap": "Kuzey: Samsun · Güney: Antalya · Doğu: Van · Batı: İzmir"},
  {"tip": "metin", "ikon": "konus", "rozet": "Hareketli",
   "yonerge": "Listen and move! North, south, east, west. · Dinle ve yönüne dön!",
   "metin": "Öğretmen sınıfın duvarlarını **north / south / east / west** diye etiketler. “**Samsun!**” denince kuzeye, “**Antalya!**” denince güneye, “**Van!**” denince doğuya, “**İzmir!**” denince batıya dön ve yönü söyle: “**It’s in the north!**”"},
 ]],
 "oz_degerlendirme": ["Ülke ve millet adlarını dinleyince tanıyorum.", "Bir kişinin nereli olduğunu dinleyerek bulabiliyorum.", "Şehirlerin yönünü dinleyerek gösterebiliyorum."],
 "ogretmen": OGR(
  "Öğrenci kısa konuşmalarda kişiler hakkındaki bilgiyi tanır ve kişilerin milliyetlerini belirler; şehirlerin konumunu dinleyerek eşleştirir.",
  ["Kurşun kalem", "Dinleme metni (Uygulama bölümünde)", "Yön kartları (5. görev)"],
  ["Hazırlık: Bayrakları gösterip “Which country?” diye sorun.",
   "1. görev: “1. Germany 2. America 3. Japan 4. Turkey 5. Pakistan 6. Britain 7. Russia” (bayraklar: Türkiye, ABD, Birleşik Krallık, Almanya / Japonya, Rusya, Pakistan).",
   "2. görev: “Hi! I’m Tom. I’m from Britain. I’m British. · I’m Kenji. I’m from Japan. I’m Japanese. · My name is Lucy. I’m American. · Hello, I’m Ivan. I’m from Russia.”",
   "3. görev: “Ece has the flag of Japan. Kerem has the Turkish flag. Ayşe has the flag of Germany. Yusuf has the British flag.”",
   "4. görev: “Kerem: I go to Germany! — Ece: I go to Japan. My suitcase is purple.”",
   "5. görev: “Where is Samsun? It’s in the north. Where is Antalya? It’s in the south. Where is Van? It’s in the east. Where is İzmir? It’s in the west.”",
   "6. oyunda yönleri sınıf duvarlarına asın."],
  "1. görevde dört bayrakla başlayın; ülke adlarını tahtaya yazın.",
  "Öğrenci bir mektup arkadaşı uydursun, sınıf dinleyip ülkesini bulsun.",
  "Country (Japan) ile nationality (Japanese) ayrımını duyunca yapabiliyor mu? Yön sözcüklerini doğru eşleştiriyor mu?")
})

E.append({
 "dosya": "E4.2_E2", "sinif": S, "no": "05", "kod": "E4.2.S1–S2", "kazanim": kaz("E4.2.S1", "E4.2.S2"),
 "baslik": "Talk: Countries and Cities", "sure": "2 ders saati", "bicim": "ikili",
 "sayfalar": [[
  {"tip": "gorsel", "ikon": "konus", "rozet": "İkili",
   "yonerge": "Point to a flag on the map. Ask and answer. · Haritada bir bayrak göster, sor-cevapla.",
   "gorsel": Y(U, "V02"), "gyuk": 40,
   "alt": [{"tip": "metin", "metin": "**A:** Where is he from? **B:** He is from Japan. He is Japanese.<br>**A:** Is she British? **B:** No, she isn’t. She is German. / I think so. / Maybe."}],
   "cevap": "Örnek: She is from Pakistan. She is Pakistani."},
  {"tip": "gorsel", "ikon": "konus", "rozet": "İkili",
   "yonerge": "Be one of the children on the map. Your friend asks. · Haritadaki bir çocuk ol. Arkadaşın sorsun, sen cevapla.",
   "gorsel": Y(U, "V11"), "gyuk": 40,
   "alt": [{"tip": "metin", "metin": "**A:** Where are you from? **B:** I’m from Van.<br>**A:** Where is Van? **B:** It’s in the east."}],
   "cevap": "Kerem Samsun (north) · Ayşe Antalya (south) · Yusuf Van (east) · Ece İzmir (west)"},
 ], [
  {"tip": "gorsel", "genislik": "yarim", "ikon": "konus",
   "yonerge": "Match the flag and the country shape. Then say. · Bayrağı ülke şekliyle eşleştir, söyle: “This is Japan.”",
   "gorsel": Y(U, "V06"), "gyuk": 40,
   "cevap": "Türkiye–Türkiye haritası · Japonya–Japonya · Birleşik Krallık–Britanya adası · Almanya–Almanya"},
  {"tip": "gorsel", "genislik": "yarim", "ikon": "konus", "rozet": "İkili",
   "yonerge": "Yusuf and Ayşe look at the board. Act it out. · Panodaki bayraklar için konuşmayı canlandırın.",
   "gorsel": Y(U, "V09"), "gyuk": 28,
   "alt": [{"tip": "metin", "metin": "**Yusuf:** Is this the flag of Russia?<br>**Ayşe:** Yes, it is. And this is Pakistan.<br>**Yusuf:** Is Ahmet Pakistani? **Ayşe:** I think so!"}],
   "cevap": "Canlandırma (gözlem)."},
  {"tip": "tablo", "ikon": "grup", "rozet": "Hareketli",
   "yonerge": "Take a “passport” card from the teacher. Walk and ask 4 friends. Write. · Öğretmenden bir “pasaport” kartı al. Dört arkadaşına sor, yaz.",
   "baslik": ["Name", "Where are you from?", "Nationality"], "satir_yuk": 8.5,
   "satirlar": [["", {"cevap": "…"}, {"cevap": "…"}]] * 4,
   "cevap": "Karta göre: Britain–British, Germany–German, Japan–Japanese …"},
 ]],
 "oz_degerlendirme": ["Ülkeleri ve milletleri söyleyebiliyorum.", "Birine nereli olduğunu sorabiliyorum.", "Bir şehrin yönünü söyleyebiliyorum."],
 "ogretmen": OGR(
  "Öğrenci ülke ve milletler hakkında konuşur, nereli olduğunu sorar ve yanıtlar, Türkiye’deki şehirlerin konumunu yön sözcükleriyle anlatır.",
  ["Pasaport kartları: ülke adı ve bayrak (5. görev)"],
  ["Hazırlık: Kendinizi bir ülkeden geliyormuş gibi tanıtın.",
   "1. görevde “I think so / Maybe” cevaplarını da kullandırın.",
   "2. görevde haritadaki pusulayı gösterip yönleri hatırlatın.",
   "4. görevde canlandırmayı sınıf önünde yaptırın.",
   "5. görevde öğrenciler kartlarındaki ülkeye göre cevap verir."],
  "Kalıpları tahtaya yazın; ülke adını söylemesi yeterli.",
  "Öğrenci kendi şehrinin yönünü söylesin: “I’m from Konya. It’s in the …”",
  "Ülke-millet eşleştirmesini doğru yapıyor mu? Soru-cevapta tonlama doğru mu?")
})

E.append({
 "dosya": "E4.2_E3", "sinif": S, "no": "06", "kod": "E4.2.L1–L2 · S1–S2", "kazanim": kaz("E4.2.L2", "E4.2.S1"),
 "baslik": "Game: Around the World", "sure": "2 ders saati", "bicim": "grup",
 "sayfalar": [[
  {"tip": "gorsel", "ikon": "grup", "rozet": "Grup",
   "yonerge": "Follow the trip! Listen and number the stops. Then tell the trip. · Yolculuğu dinle, durakları numaralandır, sonra anlat.",
   "gorsel": Y(U, "V13"), "gyuk": 40,
   "alt": [{"tip": "metin", "metin": "First, we are in **Turkey**. Then we go to ……… . Then ……… . Last, we are in ……… ."}],
   "cevap": "1 Türkiye → 2 Almanya → 3 Birleşik Krallık → 4 ABD"},
  {"tip": "gorsel", "ikon": "konus", "rozet": "İkili",
   "yonerge": "Read the table. Ask and answer: Does Child 1 have a pen friend from Japan? · Tabloya bakarak sor-cevapla, sonra kendi tablonu doldur.",
   "gorsel": Y(U, "V14"), "gyuk": 36,
   "cevap": "Çocuk 1: America, Germany · Çocuk 2: Japan, Germany, Britain · Çocuk 3: America, Japan"},
 ], [
  {"tip": "gorsel", "ikon": "konus",
   "yonerge": "Look at the graph. Say which country has the most pen friends. · Grafiğe bak. En çok ve en az mektup arkadaşı hangi ülkeden? Söyle.",
   "gorsel": Y(U, "V10"), "gyuk": 34,
   "alt": [{"tip": "isaretle", "secenekler": [{"metin": "Most pen friends are American.", "dogru": True}, {"metin": "Most pen friends are Japanese."}, {"metin": "The fewest pen friends are Russian.", "dogru": True}]}],
   "cevap": "Most: American (ABD) · Fewest: Russian"},
  {"tip": "gorsel", "ikon": "grup", "rozet": "Grup · Hareketli",
   "yonerge": "Play “Suitcase Guess”. · “Valiz tahmini” oyununu oynayın.",
   "gorsel": Y(U, "V12"), "gyuk": 30,
   "alt": [{"tip": "adimlar", "adimlar": ["Bir öğrenci valizdeki bir bayrağı aklında tutar.", "Grup sorar: “Is it the flag of Germany?”", "Cevap: “Yes, it is.” / “No, it isn’t.”", "Bilen öğrenci millet adını söyler: “You are German!” ve sıra ona geçer."]}],
   "cevap": "Valizde: ABD, Birleşik Krallık, Almanya, Japonya, Pakistan, Rusya bayrakları."},
 ]],
 "oz_degerlendirme": ["Bir yolculuğu ülke adlarıyla anlatabiliyorum.", "Tablo ve grafikten bilgi söyleyebiliyorum.", "Oyunda Is it …? sorusunu kullanabiliyorum."],
 "ogretmen": OGR(
  "Öğrenci ünitedeki ülke, millet ve yer bilgisini dinleme, tahmin oyunu ve kısa anlatımla birlikte kullanır.",
  ["Dünya haritası ya da küre (isteğe bağlı)"],
  ["1. görev metni: “We start in Turkey. Then we fly to Germany. Then we go to Britain. Last, we fly to America.”",
   "2. görevde tablo okumayı gösterin (✓ var, ✗ yok).",
   "3. görevde sütun boylarını karşılaştırın.",
   "4. oyunda her gruptan bir kişi oyunu yönetsin."],
  "1. görevde ülkeleri tahtada sırayla gösterin.",
  "Gruplar kendi hayalî yolculuklarını planlayıp sınıfa anlatsın.",
  "Yolculuğu dinleyerek doğru sıralıyor mu? Tahmin oyununda soru kalıbını kullanıyor mu?")
})

# ───────────────────────── E4.3 Cartoon Characters ─────────────────────────
U = "E4.3"
E.append({
 "dosya": "E4.3_E1", "sinif": S, "no": "07", "kod": "E4.3.L1–L2", "kazanim": kaz("E4.3.L1", "E4.3.L2"),
 "baslik": "Listen: Super Abilities", "sure": "2 ders saati", "bicim": "bireysel",
 "sayfalar": [[
  {"tip": "gorsel", "ikon": "dinle",
   "yonerge": "Listen to Kerem. What can he do? Tick ✓ or cross ✗. · Kerem’i dinle. Yapabildiklerine ✓, yapamadıklarına ✗ koy.",
   "gyuk": 22, "gsutun": 25, "bos_en": 9,
   "gorseller": B(KS(U, "V01", range(8), 0.0), ["✓", "✗", "✓", "✓", "✗", "✓", "✗", "✓"]),
   "cevap": "Bisiklet ✓ · Piyano ✗ · Yüzme ✓ · Ağaca tırmanma ✓ · Gitar ✗ · Satranç ✓ · İp atlama ✗ · Futbol ✓"},
  {"tip": "gorsel", "ikon": "dinle",
   "yonerge": "Listen. Which robot is it? Write the names in the bands. · Dinle. Robotların adlarını bantlara yaz.",
   "gorsel": Y(U, "V03"), "gyuk": 38,
   "alt": [{"tip": "ogeler", "ogeler": ["Zip", "Bolt", "Max"]}],
   "cevap": "Tekerlekli robot: Max · Pervaneli robot: Zip · Uzun kollu robot: Bolt"},
 ], [
  {"tip": "gorsel", "ikon": "dinle",
   "yonerge": "Listen. Whose is it? Match the children and the things. · Dinle. Çocukları eşyalarıyla eşleştir.",
   "gorsel": Y(U, "V06"), "gyuk": 40,
   "cevap": "1. çocuk–gitar · 2. çocuk–kamera · 3. çocuk–bisiklet · 4. çocuk–satranç"},
  {"tip": "gorsel", "genislik": "yarim", "ikon": "isaretle",
   "yonerge": "Listen to the teacher. Tick. · Öğretmeni dinle. Doğru olanları işaretle.",
   "gorsel": Y(U, "V07"), "gyuk": 26,
   "alt": [{"tip": "isaretle", "secenekler": [{"metin": "The guitar is Ece’s.", "dogru": True}, {"metin": "The camera is Ayşe’s."}, {"metin": "The ball is Kerem’s.", "dogru": True}]}],
   "cevap": "The guitar is Ece’s. · The ball is Kerem’s."},
  {"tip": "gorsel", "genislik": "yarim", "ikon": "dinle",
   "yonerge": "Listen. True or false? · Dinle. D ya da Y.",
   "gorsel": Y(U, "V12"), "gyuk": 22,
   "alt": [{"tip": "dy", "ifadeler": [
       {"ifade": "Kerem can play the piano.", "cevap": "Y"},
       {"ifade": "Ece can swim.", "cevap": "D"},
       {"ifade": "Yusuf can climb a tree.", "cevap": "Y"}]}],
   "cevap": "1. Y · 2. D · 3. Y"},
  {"tip": "metin", "ikon": "konus", "rozet": "Hareketli",
   "yonerge": "Listen and act! · Dinle ve hareketi yap!",
   "metin": "Öğretmen söyler: “**I can jump!**” → zıpla. “**I can swim!**” → yüzme hareketi. “**I can’t fly!**” → kollarını indir, başını salla. “**Can you ride a bike?**” → pedal çevir ve “**Yes, I can!**” de."},
 ]],
 "oz_degerlendirme": ["Yetenek cümlelerinin ana fikrini anlayabiliyorum.", "Can / can’t sözlerini dinleyince ayırt edebiliyorum.", "Bir eşyanın kime ait olduğunu dinleyerek bulabiliyorum."],
 "ogretmen": OGR(
  "Öğrenci kendisinin ve başkalarının yetenekleriyle ilgili basit bir sözlü metnin ana fikrini anlar; kısa ve yavaş metinde başkalarının eşyalarını tanır.",
  ["Kurşun kalem", "Dinleme metni (Uygulama bölümünde)"],
  ["Hazırlık: “Can you swim?” diye sorup el kaldırtın.",
   "1. görev: “I’m Kerem. I can ride a bike. I can’t play the piano. I can swim and I can climb a tree. I can’t play the guitar. I can play chess. I can’t skip a rope, but I can play football.”",
   "2. görev: “This is Zip. Zip can fly. · This is Bolt. Bolt can carry boxes. · This is Max. Max has wheels. Max can’t jump.”",
   "3. görev: “Whose guitar is this? It’s child one’s. The camera is child two’s. The bike is child three’s. The chess set is child four’s.”",
   "4. görev: “Teacher: Whose guitar is this? — Ece: It’s my guitar! — Teacher: Whose ball is this? — Kerem: It’s mine!”",
   "5. görev: “Kerem can’t play the piano. Ece can swim. Ayşe can ride a bike. Yusuf can’t climb a tree.”",
   "6. oyunda ‘can’t’ duyunca hareket yapılmaz."],
  "1. görevde dört resimle sınırlayın; can/can’t ayrımını el işaretleriyle gösterin.",
  "Öğrenci bir robot uydursun, iki cümleyle anlatsın; sınıf dinleyip çizsin.",
  "Can ile can’t’ı dinleyerek ayırt ediyor mu? “’s” iyelik ekini duyunca sahibi buluyor mu?")
})

E.append({
 "dosya": "E4.3_E2", "sinif": S, "no": "08", "kod": "E4.3.S1–S2", "kazanim": kaz("E4.3.S1", "E4.3.S2"),
 "baslik": "Talk: My Hero Can …", "sure": "2 ders saati", "bicim": "ikili",
 "sayfalar": [[
  {"tip": "gorsel", "ikon": "konus", "rozet": "İkili",
   "yonerge": "Ask and answer about the table. · Tabloya bakarak sor-cevapla (çocuklar yukarıdan aşağı 1-4).",
   "gorsel": Y(U, "V02"), "gyuk": 44,
   "alt": [{"tip": "metin", "metin": "**A:** Can child 3 swim? **B:** No, he/she can’t. But he/she can ride a bike.<br>**A:** Who can do everything? **B:** Child 4!"}],
   "cevap": "1: swim, bike · 2: swim, climb · 3: bike, piano · 4: hepsi"},
  {"tip": "gorsel", "ikon": "konus", "rozet": "İkili",
   "yonerge": "Point to a thing in Kerem’s room. Ask: Whose … is this? · Kerem’in odasındaki bir eşyayı göster ve sor.",
   "gorsel": Y(U, "V08"), "gyuk": 38,
   "alt": [{"tip": "metin", "metin": "**A:** Whose guitar is this? **B:** It’s Kerem’s guitar.<br>**A:** Is this your ball? **B:** No, it isn’t. It’s his ball."}],
   "cevap": "Gitar, top, satranç, kamera, uçurtma Kerem’in."},
 ], [
  {"tip": "gorsel", "ikon": "konus",
   "yonerge": "Prepare a short speech about a character. Use the cards. · Bir karakter kartı seç, hazırlan ve kısa bir konuşma yap.",
   "gorsel": Y(U, "V13"), "gyuk": 40,
   "alt": [{"tip": "metin", "metin": "This is my hero, ……… . He/She can ……… . He/She can’t ……… . He/She is great!"}],
   "cevap": "Robot: can climb, can’t fly · Pelerinli kahraman: can fly, can swim · Kanatlı canavar: can fly, can’t play the piano"},
  {"tip": "cizim", "ikon": "boya",
   "yonerge": "Draw your own cartoon character. Then tell the class 3 things about it. · Kendi çizgi karakterini çiz, sınıfa üç cümleyle tanıt.",
   "yuk": 48, "etiket": "My cartoon character can … / can’t …"},
 ]],
 "oz_degerlendirme": ["Yeteneklerim hakkında konuşabiliyorum.", "Bir eşyanın kime ait olduğunu sorup söyleyebiliyorum.", "Hazırlanarak kısa bir konuşma yapabiliyorum."],
 "ogretmen": OGR(
  "Öğrenci kendisinin ve başkalarının eşyaları hakkında konuşur; hazırlık yaparak yetenekler hakkında basit, kısa bir konuşma sunar.",
  ["Boya kalemleri"],
  ["Hazırlık: Kendi eşyanızı gösterip “This is my bag. Is this your pencil?” diye sorun.",
   "1. görevde ikililer sırayla sorsun; “but” ile birleştirmeyi gösterin.",
   "2. görevde iyelik sözcüklerini (my, your, his, her, Kerem’s) vurgulayın.",
   "3. görevde öğrencilere 2 dakika hazırlık süresi verin, sonra sunsunlar.",
   "4. görevde çizimleri panoya asın; her öğrenci karakterini 3 cümleyle tanıtsın."],
  "Konuşma kalıbını kartta verin; iki cümle yeterli.",
  "Konuşmaya “but” ile karşılaştırma ekletin: “He can fly, but I can’t.”",
  "Can/can’t’ı doğru kullanıyor mu? İyelik sözcüklerini (his/her) doğru seçiyor mu? Sunumda hazırlıklı ve anlaşılır mı?")
})

E.append({
 "dosya": "E4.3_E3", "sinif": S, "no": "09", "kod": "E4.3.L1–L2 · S1–S2", "kazanim": kaz("E4.3.L1", "E4.3.S2"),
 "baslik": "Game: Talent Show", "sure": "2 ders saati", "bicim": "grup",
 "sayfalar": [[
  {"tip": "gorsel", "ikon": "grup", "rozet": "Grup",
   "yonerge": "Our class talent show! Look at the stage. Plan your show. · Sınıf yetenek gösterisi. Grubunla bir gösteri planla.",
   "gorsel": Y(U, "V11"), "gyuk": 40,
   "alt": [{"tip": "tablo", "baslik": ["Name", "I can …", "I need …"], "satir_yuk": 9,
            "satirlar": [["", {"cevap": "…"}, {"cevap": "…"}]] * 3}],
   "cevap": "Öğrenciye özgü: I can play the guitar. I need my guitar."},
  {"tip": "gorsel", "ikon": "konus",
   "yonerge": "Look at the graph. Say: Most children can … · Grafiğe bak ve sonuçları söyle.",
   "gorsel": Y(U, "V09"), "gyuk": 34,
   "alt": [{"tip": "isaretle", "secenekler": [{"metin": "Most children can ride a bike.", "dogru": True}, {"metin": "Most children can play the piano."}, {"metin": "Few children can play the piano.", "dogru": True}]}],
   "cevap": "Most: ride a bike · Few: play the piano"},
 ], [
  {"tip": "gorsel", "ikon": "grup", "rozet": "Hareketli",
   "yonerge": "Play “Can You …?” Find a friend for each picture. · Her resim için bunu yapabilen bir arkadaş bul, adını yaz.",
   "gyuk": 22, "gsutun": 25, "bos_en": 20,
   "gorseller": B(KS(U, "V01", range(8), 0.0), ["…"] * 8),
   "cevap": "Öğrenciye özgü (Can you play chess? — Yes, I can.)"},
  {"tip": "gorsel", "ikon": "konus", "rozet": "İkili",
   "yonerge": "Look at the two monsters. Compare. · İki canavarı karşılaştırarak anlat.",
   "gorsel": Y(U, "V10"), "gyuk": 30,
   "alt": [{"tip": "metin", "metin": "Monster 1 can ……… , but it can’t ……… . Monster 2 can ……… ."}],
   "cevap": "Kanatlı canavar uçabilir, yüzemez; yüzgeçli canavar yüzebilir, uçamaz."},
 ]],
 "oz_degerlendirme": ["Grubumla bir gösteri planlayabiliyorum.", "Arkadaşlarıma Can you …? diye sorabiliyorum.", "İki karakteri yetenekleriyle karşılaştırabiliyorum."],
 "ogretmen": OGR(
  "Öğrenci ünitedeki yetenek ve iyelik dilini yetenek gösterisi planı, sınıf anketi ve karşılaştırmayla bütünleşik kullanır.",
  ["Gösteri için basit malzemeler (isteğe bağlı)"],
  ["1. görevde gruplar 1 dakikalık mini gösteri hazırlasın ve sunsun.",
   "2. görevde sütun boylarına göre cümle kurdurun.",
   "3. görevde öğrenciler dolaşıp soru sorar; her resme farklı bir ad.",
   "4. görevde “but” bağlacını kullandırın."],
  "3. görevde dört resimle sınırlayın.",
  "Gruplar gösteriyi sunarken sunucu rolü üstlensin: “This is Ali. He can …”",
  "Gösteri sunumunda can/can’t ve iyelik sözcüklerini doğru kullanıyor mu? Ankette soruyu sorup cevabı dinliyor mu?")
})

# ───────────────────────── E4.4 Free Time ─────────────────────────
U = "E4.4"
E.append({
 "dosya": "E4.4_E1", "sinif": S, "no": "10", "kod": "E4.4.L1", "kazanim": kaz("E4.4.L1"),
 "baslik": "Listen: Likes and Dislikes", "sure": "2 ders saati", "bicim": "bireysel",
 "sayfalar": [[
  {"tip": "gorsel", "ikon": "dinle",
   "yonerge": "Listen to Ayşe. Draw a happy face for likes and a sad face for dislikes. · Ayşe’yi dinle. Sevdiklerine gülen, sevmediklerine üzgün yüz çiz.",
   "gyuk": 20, "gsutun": 20, "bos_en": 9,
   "gorseller": B(KS(U, "V01", range(10), 0.0), ["like", "like", "", "dislike", "", "dislike", "like", "", "", "like"]),
   "cevap": "Sever: resim, uçurtma, çizgi roman, yüzme · Sevmez: satranç, futbol · Diğerleri boş"},
  {"tip": "gorsel", "ikon": "dinle",
   "yonerge": "Listen. Write the names. · Dinle. Çocukların adlarını yaz.",
   "gorsel": Y(U, "V07"), "gyuk": 40,
   "alt": [{"tip": "tablo", "baslik": ["Child 1", "Child 2", "Child 3", "Child 4"], "satir_yuk": 9,
            "satirlar": [[{"cevap": "Ece"}, {"cevap": "Kerem"}, {"cevap": "Ayşe"}, {"cevap": "Yusuf"}]]}],
   "cevap": "Ece (misket ✗) · Kerem (resim ✗) · Ayşe (futbol ✗) · Yusuf (satranç ✗)"},
 ], [
  {"tip": "gorsel", "ikon": "dinle",
   "yonerge": "Listen. Fill in the weekend plan. · Dinle. Hafta sonu planını doldur.",
   "gorsel": Y(U, "V05"), "gyuk": 40,
   "alt": [{"tip": "tablo", "baslik": ["", "Saturday", "Sunday"], "satir_yuk": 9,
            "satirlar": [["10 o’clock", {"cevap": "table tennis"}, {"cevap": "riding a bike"}], ["3 o’clock", {"cevap": "watching cartoons"}, {"cevap": "flying a kite"}]]}],
   "cevap": "Sat 10 table tennis · Sat 3 cartoons · Sun 10 bike · Sun 3 kite"},
  {"tip": "gorsel", "genislik": "yarim", "ikon": "isaretle",
   "yonerge": "Listen. True or false? · Dinle. D ya da Y.",
   "gorsel": Y(U, "V04"), "gyuk": 24,
   "alt": [{"tip": "dy", "ifadeler": [
       {"ifade": "Kerem likes watching cartoons.", "cevap": "D"},
       {"ifade": "Ece dislikes drawing.", "cevap": "Y"},
       {"ifade": "Ece likes drawing.", "cevap": "D"}]}],
   "cevap": "1. D · 2. Y · 3. D"},
  {"tip": "gorsel", "genislik": "yarim", "ikon": "dinle",
   "yonerge": "Listen. Who likes what? Write E (Ece), K (Kerem) or B (both). · Dinle, Venn şemasına göre E, K ya da B yaz.",
   "gorsel": Y(U, "V12"), "gyuk": 22,
   "alt": [{"tip": "tablo", "baslik": ["chess", "bike", "football"], "satir_yuk": 9,
            "satirlar": [[{"cevap": "E"}, {"cevap": "B"}, {"cevap": "K"}]]}],
   "cevap": "chess E · bike B · football K"},
 ]],
 "oz_degerlendirme": ["Sevilen ve sevilmeyen etkinlikleri dinleyince ayırt edebiliyorum.", "Bir plandan genel bilgiyi dinleyerek çıkarabiliyorum.", "Like / dislike cümlelerini anlayabiliyorum."],
 "ogretmen": OGR(
  "Öğrenci sevdikleri ve sevmedikleri hakkındaki sözlü bir metnin genel bilgisini anlar.",
  ["Kurşun kalem", "Dinleme metni (Uygulama bölümünde)"],
  ["Hazırlık: Kendi hobilerinizi “I like … / I dislike …” ile anlatın.",
   "1. görev: “Hi, I’m Ayşe. I like drawing. I like flying a kite. I dislike playing chess. I dislike football. I like reading comics and I like swimming.”",
   "2. görev: “Ece dislikes playing with marbles. Kerem dislikes drawing. Ayşe dislikes football. Yusuf dislikes playing chess.” (Çocuklar soldan sağa.)",
   "3. görev: “On Saturday at 10, I play table tennis. At 3, I watch cartoons. On Sunday at 10, I ride my bike. At 3, I fly a kite.”",
   "4. görev: “Kerem likes watching cartoons. Ece likes drawing.”",
   "5. görev: “Ece likes drawing and chess. Kerem likes football and marbles. They both like riding a bike.”"],
  "1. görevde beş kart yeterli; yüz yerine ✓ / ✗ kabul edin.",
  "Öğrenci kendi hobilerini anlatsın; arkadaşı 1. görevdeki gibi işaretlesin.",
  "Like ve dislike’ı ayırt ediyor mu? Plandaki gün ve saat bilgisini doğru yerleştiriyor mu?")
})

E.append({
 "dosya": "E4.4_E2", "sinif": S, "no": "11", "kod": "E4.4.S1–S3", "kazanim": kaz("E4.4.S1", "E4.4.S2", "E4.4.S3"),
 "baslik": "Talk: Do You Like …?", "sure": "2 ders saati", "bicim": "ikili",
 "sayfalar": [[
  {"tip": "gorsel", "ikon": "konus", "rozet": "İkili",
   "yonerge": "Ask and answer about the table. · Tabloya bakarak sor-cevapla (çocuklar 1-4).",
   "gorsel": Y(U, "V03"), "gyuk": 44,
   "alt": [{"tip": "metin", "metin": "**A:** Does child 1 like football? **B:** Yes! Child 1 likes football.<br>**A:** Do you like playing chess? **B:** No, I don’t. I like drawing."}],
   "cevap": "1: football, painting · 2: chess, football · 3: chess, painting · 4: painting, marbles"},
  {"tip": "gorsel", "ikon": "konus", "rozet": "İkili",
   "yonerge": "It’s noisy! Ask for clarification. Act it out. · Ortam gürültülü! Anlamadığında ne dersin? Canlandır.",
   "gorsel": Y(U, "V08"), "gyuk": 36,
   "alt": [{"tip": "ogeler", "ogeler": ["Pardon me?", "Can you say that again, please?", "Slowly, please.", "Say that again, please."]},
           {"tip": "metin", "metin": "**Ece:** Do you like reading comics?<br>**Yusuf:** Pardon me? Slowly, please.<br>**Ece:** Do – you – like – reading – comics?<br>**Yusuf:** Oh! Yes, I do!"}],
   "cevap": "Canlandırma (gözlem)."},
 ], [
  {"tip": "tablo", "ikon": "grup", "rozet": "Hareketli",
   "yonerge": "Class survey: Do you like …? Ask 5 friends. Write ✓ or ✗. · Beş arkadaşına sor, işaretle.",
   "baslik": ["Name", "chess", "football", "drawing", "swimming"], "satir_yuk": 8.5,
   "satirlar": [["", {"cevap": ""}, {"cevap": ""}, {"cevap": ""}, {"cevap": ""}]] * 5,
   "cevap": "Öğrenciye özgü"},
  {"tip": "gorsel", "ikon": "konus",
   "yonerge": "Compare Ayşe’s room and Yusuf’s room. Say what they like. · İki odayı karşılaştır, ne sevdiklerini söyle.",
   "gorsel": Y(U, "V09"), "gyuk": 30,
   "alt": [{"tip": "metin", "metin": "Ayşe likes ……… and ……… . Yusuf likes ……… and ……… ."}],
   "cevap": "Ayşe: drawing, reading · Yusuf: chess, football, riding a bike, table tennis"},
  {"tip": "cizim", "ikon": "konus",
   "yonerge": "Draw your favourite free time activity. Tell your friend: I like … I dislike … · En sevdiğin etkinliği çiz, arkadaşına anlat.",
   "yuk": 34, "etiket": "I like …"},
 ]],
 "oz_degerlendirme": ["Sevdiğim ve sevmediğim şeyleri söyleyebiliyorum.", "Do you like …? diye sorup cevaplayabiliyorum.", "Anlamadığımda tekrar etmesini isteyebiliyorum."],
 "ogretmen": OGR(
  "Öğrenci sevdikleri ve sevmedikleri hakkında konuşur, basit soru-cevap konuşmaları yapar ve anlamadığında açıklama ister.",
  ["Kurşun kalem, boya kalemleri"],
  ["Hazırlık: Kısık sesle bir şey söyleyip öğrencilerin “Pardon me?” demesini bekleyin.",
   "1. görevde tablo okumayı (gülen yüz = likes) gösterin.",
   "2. görevde dört açıklama isteme kalıbını da kullandırın (S3).",
   "3. görevde sonuçları “Three friends like football.” diye söyletin.",
   "5. görevde çizimlerini sunarken dinleyiciler bir soru sorsun."],
  "Soru kalıbını tahtada bırakın; Yes/No cevabı yeterli.",
  "Öğrenci arkadaşına “Why?” sorusuyla devam etsin: “Because it’s fun!”",
  "Like/dislike yapısını -ing ile kullanıyor mu? Anlamadığında açıklama isteme kalıbını kullanıyor mu?")
})

E.append({
 "dosya": "E4.4_E3", "sinif": S, "no": "12", "kod": "E4.4.L1 · S1–S3", "kazanim": kaz("E4.4.L1", "E4.4.S2"),
 "baslik": "Game: Free Time Club", "sure": "2 ders saati", "bicim": "grup",
 "sayfalar": [[
  {"tip": "gorsel", "ikon": "grup", "rozet": "Grup",
   "yonerge": "Look at the graph. Choose a club for your class. Say why. · Grafiğe bak. Sınıfınız için bir kulüp seçin, nedenini söyleyin.",
   "gorsel": Y(U, "V06"), "gyuk": 36,
   "alt": [{"tip": "isaretle", "secenekler": [{"metin": "Football club — most children like football.", "dogru": True}, {"metin": "Chess club — most children like chess."}]}],
   "cevap": "Football (en uzun sütun); en az: chess"},
  {"tip": "gorsel", "ikon": "konus", "rozet": "Grup",
   "yonerge": "Look at the pie chart. Talk about it. · Daire grafiğine bakarak konuşun.",
   "gorsel": Y(U, "V11"), "gyuk": 34,
   "alt": [{"tip": "metin", "metin": "Many children like ……… . Some children like ……… . A few children like ……… ."}],
   "cevap": "Many: football · Some: drawing, cartoons · A few: flying a kite"},
 ], [
  {"tip": "gorsel", "ikon": "konus", "rozet": "İkili",
   "yonerge": "Make a Venn diagram with your friend. Ask and draw. · Arkadaşınla Venn şeması yap: sor, ortak sevdiklerinizi ortaya yaz.",
   "gorsel": Y(U, "V12"), "gyuk": 30,
   "alt": [{"tip": "cizim", "yuk": 40, "etiket": "Me  |  Both  |  My friend"}],
   "cevap": "Öğrenciye özgü"},
  {"tip": "adimlar", "ikon": "grup", "rozet": "Hareketli",
   "yonerge": "Play “Find Your Club”. · “Kulübünü bul” oyununu oynayın.",
   "adimlar": ["Herkes bir hobi kartı çeker ama kimseye göstermez.", "Sınıfta dolaşıp sorar: “Do you like playing chess?”", "Aynı hobiyi seven arkadaşları bulunca kulüp olurlar.", "Her kulüp sınıfa söyler: “We like playing chess!”"]},
 ]],
 "oz_degerlendirme": ["Grafik ve şemadan sevilen etkinlikleri söyleyebiliyorum.", "Arkadaşımla ortak sevdiklerimizi bulabiliyorum.", "Oyunda Do you like …? sorusunu kullanabiliyorum."],
 "ogretmen": OGR(
  "Öğrenci ünitedeki like/dislike dilini grafik yorumlama, Venn şeması ve kulüp oyunuyla bütünleşik kullanır.",
  ["Hobi kartları (4. görev)"],
  ["1. görevde sütunları karşılaştırıp karar verdirin.",
   "2. görevde many / some / a few sözcüklerini dilim büyüklüğüyle gösterin.",
   "3. görevde ikililer sırayla sorup şemayı doldursun.",
   "4. oyunda kartlar: chess, football, drawing, swimming, marbles, cartoons."],
  "Grafik yorumunda tek cümle yeterli.",
  "Kulüpler bir kulüp afişi tasarlayıp tanıtsın.",
  "Grafikten çıkarım yapıp gerekçe söylüyor mu? Venn şemasında ortak alanı doğru buluyor mu?")
})

# ───────────────────────── E4.5 My Day ─────────────────────────
U = "E4.5"
E.append({
 "dosya": "E4.5_E1", "sinif": S, "no": "13", "kod": "E4.5.L1–L2", "kazanim": kaz("E4.5.L1", "E4.5.L2"),
 "baslik": "Listen: What Time Is It?", "sure": "2 ders saati", "bicim": "bireysel",
 "sayfalar": [[
  {"tip": "gorsel", "ikon": "dinle",
   "yonerge": "Listen and number the clocks. · Saatleri dinle, numaralarını yaz.",
   "gyuk": 22, "gsutun": 25, "bos_en": 9,
   "gorseller": B(KS(U, "V01", range(8), 0.0), ["3", "7", "1", "5", "8", "2", "6", "4"]),
   "cevap": "7 → 3 · 8 → 7 · 12 → 1 · 3 → 5 · 5 → 8 · 6 → 2 · 9 → 6 · 10 → 4"},
  {"tip": "gorsel", "ikon": "dinle",
   "yonerge": "Listen to Kerem’s day. Write the times. · Kerem’in gününü dinle, saatleri yaz.",
   "gyuk": 26, "gsutun": 33, "bos_en": 22,
   "gorseller": B(KS(U, "V02", range(6), 0.15), ["7 o’clock", "8 o’clock", "9 o’clock", "12 o’clock", "6 o’clock", "10 o’clock"]),
   "cevap": "Wake up 7 · Breakfast 8 · School 9 · Lunch 12 · Homework 6 · Bed 10"},
 ], [
  {"tip": "gorsel", "ikon": "dinle",
   "yonerge": "Listen. Morning, noon, afternoon or night? Write the number. · Dinle. Günün hangi vakti? Numarasını yaz.",
   "gyuk": 24, "gsutun": 25, "bos_en": 9,
   "gorseller": B(KS(U, "V04", range(4), 0.15), ["3", "4", "1", "2"]),
   "cevap": "Öğleden sonra 3 · Gece 4 · Sabah 1 · Öğle 2"},
  {"tip": "gorsel", "genislik": "yarim", "ikon": "isaretle",
   "yonerge": "Listen. True or false? · Dinle. D ya da Y.",
   "gorsel": Y(U, "V06"), "gyuk": 22,
   "alt": [{"tip": "dy", "ifadeler": [
       {"ifade": "Ece goes shopping on Saturdays.", "cevap": "D"},
       {"ifade": "Ece goes to school on Sundays.", "cevap": "Y"},
       {"ifade": "Ece has breakfast with her family on Sundays.", "cevap": "D"}]}],
   "cevap": "1. D · 2. Y · 3. D"},
  {"tip": "gorsel", "genislik": "yarim", "ikon": "dinle",
   "yonerge": "Listen. Who is it? Write E (Ece) or K (Kerem). · Dinle. Ece mi Kerem mi?",
   "gorsel": Y(U, "V11"), "gyuk": 26,
   "alt": [{"tip": "tablo", "baslik": ["1", "2", "3"], "satir_yuk": 9, "satirlar": [[{"cevap": "E"}, {"cevap": "K"}, {"cevap": "K"}]]}],
   "cevap": "1. “I wake up at seven.” E · 2. “I go to school at nine.” K · 3. “I go to bed at ten.” K"},
  {"tip": "metin", "ikon": "konus", "rozet": "Hareketli",
   "yonerge": "Listen and act out your day! · Dinle, günlük işi hareketle göster!",
   "metin": "Öğretmen saat söyler: “**It’s seven o’clock!**” → uyanma hareketi. “**Eight o’clock!**” → kahvaltı. “**Nine!**” → okula yürü. “**Ten at night!**” → uyuma hareketi. Yanlış hareket yapan saati söyleyerek oyunu sürdürür."},
 ]],
 "oz_degerlendirme": ["Günlük işleri dinleyince anlayabiliyorum.", "Dinlediğim saatleri tanıyabiliyorum.", "Morning, afternoon, night sözcüklerini ayırt edebiliyorum."],
 "ogretmen": OGR(
  "Öğrenci günlük rutinlerle ilgili kısa sözlü metnin genel ve özel bilgisini anlar, metindeki saatleri tanır.",
  ["Kurşun kalem", "Oyuncak saat (isteğe bağlı)", "Dinleme metni (Uygulama bölümünde)"],
  ["Hazırlık: Oyuncak saatle tam saatleri gösterip söyleyin.",
   "1. görev: “1. twelve o’clock 2. six o’clock 3. seven o’clock 4. ten o’clock 5. three o’clock 6. nine o’clock 7. eight o’clock 8. five o’clock” (kartlar: 7, 8, 12, 3 / 5, 6, 9, 10).",
   "2. görev: “I wake up at seven. I have breakfast at eight. I go to school at nine. I have lunch at twelve. I do my homework at six. I go to bed at ten.”",
   "3. görev: “1. It’s morning. 2. It’s noon. 3. It’s afternoon. 4. It’s night.”",
   "4. görev: “I’m Ece. I go to school from Monday to Friday. I go shopping with my mom on Saturdays. I have breakfast with my family on Sundays.”",
   "5. görev: tablodaki saatlere göre üç cümleyi okuyun (Ece: 7, 8, 9 · Kerem: 8, 9, 10).",
   "6. oyunda saat söyleme sırası öğrenciye geçer."],
  "1. görevde dört saatle başlayın; akrep-yelkovanı birlikte okuyun.",
  "Öğrenci kendi gününden üç cümle söylesin, arkadaşı saatleri yazsın.",
  "Saatleri dinleyerek doğru eşleştiriyor mu? Günlük işi ve saati birlikte çıkarabiliyor mu?")
})

E.append({
 "dosya": "E4.5_E2", "sinif": S, "no": "14", "kod": "E4.5.S1–S2", "kazanim": kaz("E4.5.S1", "E4.5.S2"),
 "baslik": "Talk: My Daily Routine", "sure": "2 ders saati", "bicim": "ikili",
 "sayfalar": [[
  {"tip": "gorsel", "ikon": "konus", "rozet": "İkili",
   "yonerge": "Ask and answer: What time is it? · Saatleri göstererek sor-cevapla, ✓ koy.",
   "gyuk": 22, "gsutun": 25, "bos_en": 9,
   "gorseller": B(KS(U, "V01", range(8), 0.0), ["7", "8", "12", "3", "5", "6", "9", "10"]),
   "cevap": "It’s 7 / 8 / 12 / 3 / 5 / 6 / 9 / 10 o’clock."},
  {"tip": "gorsel", "ikon": "konus", "rozet": "İkili",
   "yonerge": "Talk about your day. Fill in the times and say. · Kendi gününü konuş: saatleri yaz, arkadaşına anlat.",
   "gorsel": Y(U, "V05"), "gyuk": 48,
   "alt": [{"tip": "metin", "metin": "I wake up at ……… . I have breakfast at ……… . I go to school at ……… . I have lunch at ……… . I play in the afternoon. I go to bed at ……… ."}],
   "cevap": "Öğrenciye özgü"},
 ], [
  {"tip": "gorsel", "genislik": "yarim", "ikon": "konus",
   "yonerge": "What time is it? What does Kerem do? Say. · Saat kaç? Kerem ne yapıyor? Söyle.",
   "gorsel": Y(U, "V07"), "gyuk": 26,
   "alt": [{"tip": "metin", "metin": "It’s ……… o’clock. Kerem has ……… ."}],
   "cevap": "It’s eight o’clock. Kerem has breakfast."},
  {"tip": "gorsel", "genislik": "yarim", "ikon": "konus",
   "yonerge": "What time is it? What does Ayşe do? Say. · Saat kaç? Ayşe ne yapıyor? Söyle.",
   "gorsel": Y(U, "V09"), "gyuk": 26,
   "alt": [{"tip": "metin", "metin": "It’s ……… o’clock. Ayşe does her ……… ."}],
   "cevap": "It’s six o’clock. Ayşe does her homework."},
  {"tip": "tablo", "ikon": "grup", "rozet": "Hareketli",
   "yonerge": "Ask 4 friends: What time do you go to bed? What do you do in the afternoon? · Dört arkadaşına sor, yaz, sınıfa söyle.",
   "baslik": ["Name", "Bedtime", "In the afternoon"], "satir_yuk": 8.5,
   "satirlar": [["", {"cevap": "…"}, {"cevap": "…"}]] * 4,
   "cevap": "Öğrenciye özgü: “Ali goes to bed at nine.”"},
  {"tip": "gorsel", "ikon": "konus",
   "yonerge": "Look at the graph. Say: Most children go to bed at … · Grafiğe bak ve söyle.",
   "gorsel": Y(U, "V12"), "gyuk": 26,
   "cevap": "Most children go to bed at nine o’clock. (8’de 5, 9’da 12, 10’da 7)"},
 ]],
 "oz_degerlendirme": ["Günlük işlerimi saatleriyle anlatabiliyorum.", "Saati sorup söyleyebiliyorum.", "Arkadaşlarıma rutinlerini sorabiliyorum."],
 "ogretmen": OGR(
  "Öğrenci günlük rutinlerini ve saatleri konuşarak anlatır, arkadaşlarına rutinlerini sorar.",
  ["Oyuncak saat (isteğe bağlı)"],
  ["Hazırlık: Kendi gününüzü saatlerle anlatın.",
   "1. görevde ikililer sırayla saat sorar.",
   "2. görevde önce saatleri yazdırın, sonra konuşturun.",
   "3. ve 4. görevde duvar saatlerini okutun (Kerem 8, Ayşe 6).",
   "5. görevde sonuçları sınıfa söyletin.",
   "6. görevde sütun boylarını karşılaştırın."],
  "Kalıpları tahtaya yazın; saat ve tek fiil yeterli.",
  "Öğrenci hafta sonu gününü anlatsın: “On Saturdays, I …”",
  "Saat kalıbını (at … o’clock) doğru kullanıyor mu? Rutin fiillerini (wake up, have breakfast, go to bed) doğru seçiyor mu?")
})

E.append({
 "dosya": "E4.5_E3", "sinif": S, "no": "15", "kod": "E4.5.L1–L2 · S1–S2", "kazanim": kaz("E4.5.L1", "E4.5.S1"),
 "baslik": "Project: A Day in My Life", "sure": "2 ders saati", "bicim": "grup",
 "sayfalar": [[
  {"tip": "gorsel", "ikon": "konus",
   "yonerge": "Put Kerem’s day in order. Then tell the story with times. · Kerem’in gününü sırala, saatlerle anlat.",
   "gyuk": 26, "gsutun": 25, "bos_en": 10,
   "gorseller": B(KS(U, "V03", range(4), 0.2), ["3", "1", "4", "2"]),
   "cevap": "Uyanma 1 → okula gitme 2 → ödev 3 → uyku 4 (resimlerin altına 3 · 1 · 4 · 2)"},
  {"tip": "gorsel", "ikon": "grup", "rozet": "Grup",
   "yonerge": "Who is it? Listen to your friend and point. · Arkadaşın bir resimdeki kişi olur ve gününü anlatır. Dinle, doğru resmi göster.",
   "gyuk": 30, "gsutun": 50,
   "gorseller": [dict(yol=Y(U, v)) for v in ("V08", "V10")],
   "alt": [{"tip": "metin", "metin": "“It’s four o’clock in the afternoon. I play in the park.” → 1<br>“It’s ten o’clock at night. I go to bed.” → 2"}],
   "cevap": "1: parkta oyun (saat 4) · 2: yatma (saat 10)"},
 ], [
  {"tip": "cizim", "ikon": "boya", "rozet": "Proje",
   "yonerge": "Make a comic: “A Day in My Life”. Draw 4 pictures with clocks. Present it to the class. · “Bir Günüm” çizgi romanı yap: saatli 4 resim çiz, sınıfa sun.",
   "yuk": 70, "etiket": "1 · morning      2 · noon      3 · afternoon      4 · night"},
  {"tip": "adimlar", "ikon": "grup", "rozet": "Hareketli",
   "yonerge": "Play “What Time Is It, Mr Wolf?” · “Saat kaç, Bay Kurt?” oyununu oynayın.",
   "adimlar": ["Bir öğrenci kurt olur, sırtı sınıfa dönük durur.", "Sınıf sorar: “What time is it, Mr Wolf?”", "Kurt saat söyler: “It’s three o’clock!” Sınıf üç adım atar.", "Kurt “It’s dinner time!” derse herkes yerine koşar."]},
 ]],
 "oz_degerlendirme": ["Bir günü olay sırasına ve saatlere göre anlatabiliyorum.", "Arkadaşımın anlattığı günü dinleyip anlayabiliyorum.", "Projemi sınıfa sunabiliyorum."],
 "ogretmen": OGR(
  "Öğrenci ünitedeki rutin ve saat dilini sıralama, dinle-göster oyunu ve “Bir Günüm” çizgi roman projesiyle bütünleşik kullanır.",
  ["Boya kalemleri", "Oyun için geniş alan (bahçe ya da koridor)"],
  ["1. görevde “First, … Then, … At night, …” bağlaçlarını gösterin.",
   "2. görevde ikililer sırayla anlatıp dinlesin.",
   "3. projede öğrenciler 4 kareyi çizip her kare için bir cümle söyler; sunumları sınıfta yapın.",
   "4. oyunla dersi bitirin."],
  "Projede iki kare yeterli; saatleri birlikte çizin.",
  "Öğrenci projeye hafta sonu sayfası eklesin.",
  "Sunumda olayları doğru sırada ve saatleriyle anlatıyor mu? Dinlerken doğru resmi buluyor mu?")
})



# ── Ek görevler (her etkinlikte en az 6 görev kuralı) ──
def ISR(yon, dogru, yanlis, **k):
    ops = [{"metin": m, "dogru": True} for m in dogru] + [{"metin": m} for m in yanlis]
    ops.sort(key=lambda x: x["metin"])
    return dict({"tip": "isaretle", "ikon": "isaretle", "yonerge": yon, "secenekler": ops}, **k)


EK = {
 "E4.1_E3": (1, [
   {"tip": "kutular", "genislik": "yarim", "ikon": "konus", "yonerge": "Count in tens and say. Fill in. · Onar onar say, boşlukları doldur.",
    "satirlar": [{"degerler": ["10", "20", {"cevap": "30"}, "40", {"cevap": "50"}], "ok": True}], "cevap": "thirty · fifty"},
   ISR("Tick the polite sentences. Say them. · Kibar cümleleri işaretle ve söyle.", ["May I go out, please?", "Give me the eraser, please."], ["Give me that!"], genislik="yarim")],
   "Ek görevler: onar sayma (S4) ve kibar rica/izin cümlelerini seçip söyleme."),
 "E4.2_E2": (1, [
   {"tip": "tablo", "ikon": "konus", "yonerge": "Say and write the nationality. · Milleti söyle ve yaz.",
    "baslik": ["Japan", "Germany", "Britain", "America"], "satir_yuk": 9,
    "satirlar": [[{"cevap": "Japanese"}, {"cevap": "German"}, {"cevap": "British"}, {"cevap": "American"}]]}],
   "Ek görev: ülke → millet adı (Japan → Japanese)."),
 "E4.2_E3": (1, [
   {"tip": "tablo", "genislik": "yarim", "ikon": "konus", "yonerge": "Where is it? Say. · Şehir nerede? Söyle, yaz.",
    "baslik": ["City", "It’s in the …"], "satir_yuk": 8,
    "satirlar": [["Samsun", {"cevap": "north"}], ["Antalya", {"cevap": "south"}], ["Van", {"cevap": "east"}], ["İzmir", {"cevap": "west"}]]},
   ISR("Is she Japanese? Tick the right answers. · Doğru cevapları işaretle.", ["Yes, she is.", "No, she isn’t. She’s German.", "I think so."], ["Yes, she does."], genislik="yarim")],
   "Ek görevler: şehir yönleri ve Is she …? sorusuna uygun cevaplar."),
 "E4.3_E2": (1, [
   ISR("Whose bike is this? Tick the right answers. · Doğru cevapları işaretle.", ["It’s Ahmet’s bike.", "It’s my bike."], ["It’s Ahmet bike.", "It’s me bike."], genislik="yarim"),
   {"tip": "tablo", "genislik": "yarim", "ikon": "konus", "rozet": "İkili", "yonerge": "Show 2 things. Say: This is my … / These are my … · İki eşyanı göster, söyle.",
    "baslik": ["This is my …", "These are my …"], "satir_yuk": 10, "satirlar": [[{"cevap": "…"}, {"cevap": "…"}]], "cevap": "Öğrenciye özgü"}],
   "Ek görevler: iyelik ’s yapısını seçme; kendi eşyalarını this/these ile tanıtma."),
 "E4.3_E3": (1, [
   ISR("Tick the right sentences. · Doğru cümleleri işaretle.", ["He can swim.", "Can she ride a bike?"], ["He cans swim.", "She can rides a bike."], genislik="yarim"),
   {"tip": "tablo", "genislik": "yarim", "ikon": "konus", "rozet": "İkili", "yonerge": "Ask your partner. Write. · Arkadaşına sor, yaz.",
    "baslik": ["My partner can …", "My partner can’t …"], "satir_yuk": 10, "satirlar": [[{"cevap": "…"}, {"cevap": "…"}]], "cevap": "Öğrenciye özgü"}],
   "Ek görevler: can yapısını doğru seçme; arkadaşının yapabildiklerini sorup söyleme."),
 "E4.4_E1": (1, [
   ISR("Listen to Kerem. What does he like? Tick. · Kerem’i dinle, sevdiklerini işaretle.", ["swimming", "riding a bike"], ["playing chess", "drawing"])],
   "Ek görev metni: “I’m Kerem. I like swimming. I dislike playing chess. I like riding a bike, but I don’t like drawing.”"),
 "E4.4_E2": (1, [
   {"tip": "adimlar", "ikon": "grup", "rozet": "Hareketli", "yonerge": "Play “Stand Up If …”. · “Seviyorsan ayağa kalk” oyununu oyna.",
    "adimlar": ["Bir öğrenci söyler: “Stand up if you like swimming!”", "Seven öğrenciler kalkar ve “I like swimming!” der.", "Sevmeyenler oturur ve “I dislike swimming.” der.", "Sıra bir sonraki öğrenciye geçer."]}],
   "Ek görev: “Stand up if you like …” oyunu."),
 "E4.4_E3": (1, [
   {"tip": "tablo", "genislik": "yarim", "ikon": "grup", "yonerge": "Plan your club. · Kulübünüzü planlayın.",
    "baslik": ["Club", "Day", "Time"], "satir_yuk": 10, "satirlar": [[{"cevap": "…"}, {"cevap": "…"}, {"cevap": "…"}]], "cevap": "Öğrenciye özgü (Chess club · Friday · 3 o’clock)"},
   ISR("Your friend speaks fast. What can you say? Tick. · Arkadaşın hızlı konuşuyor. Ne dersin?", ["Pardon me?", "Slowly, please."], ["Be quiet!"], genislik="yarim")],
   "Ek görevler: kulüp planı ve açıklama isteme kalıpları."),
 "E4.5_E3": (1, [
   {"tip": "kutular", "genislik": "yarim", "ikon": "konus", "yonerge": "Say the times of Kerem’s day. Fill in. · Kerem’in gününün saatlerini söyle, doldur.",
    "satirlar": [{"degerler": ["7", "8", {"cevap": "9"}, "12", {"cevap": "6"}, "10"], "ok": True}], "cevap": "9 (school) · 6 (homework)"},
   {"tip": "tablo", "genislik": "yarim", "ikon": "konus", "rozet": "İkili", "yonerge": "Ask: What do you do at noon / at night? · Sor, yaz.",
    "baslik": ["at noon", "at night"], "satir_yuk": 10, "satirlar": [[{"cevap": "…"}, {"cevap": "…"}]], "cevap": "Öğrenciye özgü (I have lunch at school. / I go to bed.)"}],
   "Ek görevler: saat dizisi ve “What do you do at noon?” soru-cevabı."),
}
for d in E:
    if d["dosya"] in EK:
        sayfa, gorevler, not_ = EK[d["dosya"]]
        d["sayfalar"][sayfa].extend(gorevler)
        d["ogretmen"]["uygulama"].append(not_ + " (Sayfa " + str(sayfa + 1) + "’in sonundaki görevler.)")


if __name__ == "__main__":
    sec = sys.argv[1:]
    for d in E:
        if not sec or d["dosya"] in sec: print(yaz(d))
