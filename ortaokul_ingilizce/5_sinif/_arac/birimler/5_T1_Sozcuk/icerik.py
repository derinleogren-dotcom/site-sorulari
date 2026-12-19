# 5. sınıf · Theme 1 School Life · Sözcük (V1) · 20 test + 5 OYSS  (2. aşama: bağlamlı kökler, tekil ve veri taşıyan görseller)
D = "ENG.5.1_Sozcuk/"

T("K6 Eşleştirme", "kolay", "V1",
  "Ali is packing his bag for his first day at his new school. His mother puts a number sticker (1–4) on each of his things.\na) ruler  b) pencil case  c) school bag  d) water bottle\n\n**Which option matches Ali's numbered things with the words?**",
  "1 – c, 2 – b, 3 – a, 4 – d",
  [("1 – c, 2 – a, 3 – b, 4 – d", "Cetvel ile kalemliği karıştırma."), ("1 – d, 2 – b, 3 – a, 4 – c", "Çanta ile matarayı karıştırma."), ("1 – b, 2 – c, 3 – a, 4 – d", "Çanta ile kalemliği karıştırma.")],
  "Her resmi okul eşyası adıyla eşle.", "1 çanta, 2 kalemlik, 3 cetvel, 4 matara.", "1–c, 2–b, 3–a, 4–d.",
  g=ikon_satiri(["okul_cantasi", "kalemlik", "cetvel", "su_matarasi"], ["1", "2", "3", "4"]), cizim="4 okul eşyası kartı (1–4).", uyaran="resim", beceri="okul eşyası sözcükleri")

T("K6 Eşleştirme", "orta", "V1",
  "The school website has a 'Meet our staff' page for new students. Each staff photo has a number (I–VI) and a name, but no job title.\n\n**Which staff photo on the website shows the school doctor?**",
  "III",
  [("I", "Ms. Aydın sınıf öğretmeni (önlük/stetoskop yok)."), ("IV", "Mr. Şahin okul görevlisi."), ("V", "Mr. Öz kantinci (satıcı).")],
  "Meslek adını kıyafet ve araçla eşle: beyaz önlük ve stetoskop doktoru gösterir.", "I öğretmen (Ms. Aydın), II öğretmen (Mr. Kaya), III doktor (Ms. Demir), IV görevli, V kantinci, VI itfaiyeci (ziyaretçi).", "III.",
  g=V.kartlar([dict(baslik="I", avatar="ogrt_k", satirlar=["Ms. Aydın"]), dict(baslik="II", avatar="ogrt_e", satirlar=["Mr. Kaya"]),
               dict(baslik="III", avatar="doktor", satirlar=["Ms. Demir"]), dict(baslik="IV", avatar="hizmetli", satirlar=["Mr. Şahin"]),
               dict(baslik="V", avatar="esnaf", satirlar=["Mr. Öz"]), dict(baslik="VI", avatar="itfaiye", satirlar=["Mr. Tan"])], sutun=3, punto=36),
  cizim="'Meet our staff' sayfası: 6 portre kartı (I–VI), yalnız adlar; meslek yazmaz.", uyaran="resim", beceri="okuldaki kişiler")

T("K2 En uygun", "kolay", "V1",
  "Elif stays in the art room after school. She is standing in front of an empty canvas.\n<i>Elif:</i> I need my ______. I want to paint a picture.\n\n**Which word completes Elif's sentence about the art room?**",
  "paints",
  [("ruler", "Çizgi çizmek için; boyama için değil."), ("ball", "Spor nesnesi."), ("microscope", "Bilim nesnesi.")],
  "Resim yapmak için gereken nesne seçilir.", "Masada boya paleti ve boya kalemleri; Elif tuvalin önünde.", "paints.",
  g=havuz(D + "ING5_T1V_G14.png"), cizim="Resim odasında tuval önünde Elif; masada boya paleti.", uyaran="resim", beceri="kulüp/ders nesneleri")

T("K3 Olumsuz kök", "kolay", "V1", kt="olumsuz",
  kok="Ali opens his school bag on his desk and puts his things around it before the first lesson.\n\n**Which object is <u>NOT</u> among Ali's things on the desk?**",
  dogru="an eraser",
  celd=[("a ruler", "Resimde cetvel var."), ("a water bottle", "Resimde matara var."), ("a pencil case", "Resimde kalemlik var.")],
  ilke="Resimdeki nesneleri tek tek adlandır.", veri="Çanta, kitap, kalemlik, cetvel, matara, beslenme çantası.", sonuc="Silgi yok.",
  g=havuz(D + "ING5_T1V_G11.png"), cizim="Açık okul çantası ve etrafında eşyalar.", uyaran="resim", beceri="okul eşyaları")

T("K10 Hata bulma (gruba uymayan)", "orta", "V1",
  "Mr. Kaya writes four word groups on the board for a quick game.\nI. ruler – eraser – pencil – sandwich\nII. library – canteen – lab – guitar\nIII. Türkiye – Japan – Germany – Italy\nIV. teacher – principal – nurse – classroom\n\n**In which of Mr. Kaya's groups is there a word that does <u>NOT</u> belong?**",
  "I, II and IV",
  [("I and II", "IV'teki 'classroom' (yer) sözcüğünü kaçırma."), ("II and III", "III'teki tüm sözcükler ülke; I'i kaçırma."), ("I, II, III and IV", "III grubu tutarlı.")],
  "Her grubun ortak kategorisini bul, uymayanı ara.", "I okul eşyası + yiyecek; II yerler + çalgı; III ülkeler; IV kişiler + yer.", "I, II ve IV.",
  kt="olumsuz", uyaran="metin", beceri="sözcük kategorileri")

T("K8 Boşluk doldurma (harf kutuları)", "orta", "V1",
  "Zeynep is solving a word puzzle in her English book. The number of boxes under each picture shows the number of letters in the word.\n\n**Which word goes in the boxes under picture III of the puzzle?**",
  "globe",
  [("map", "Harita; 3 harf, kutularla uyuşmaz."), ("clock", "IV. resmin adı."), ("ruler", "I. resmin adı.")],
  "Resmin adını bil; harf sayısını kutularla doğrula.", "III küre; 5 kutu.", "globe.",
  g=havuz(D + "ING5_T1V_G05.png"), cizim="4 resim (cetvel, kitap, küre, saat) ve altında harf kutuları.", uyaran="resim", beceri="sözcük yazımı")

T("K1 Öncüllü", "orta", "V1",
  "Class 5/A is getting ready for the Republic Day party. Defne, the class president, makes a checklist with pictures of the things they need.\n\nI. The class has twenty balloons ready.\nII. The cake is not ready yet.\nIII. The ten presents are ready.\n\n**According to Defne's checklist, which of the statements are correct?**",
  "I and II",
  [("I only", "Pastanın satırındaki ✗ işaretini kaçırma."), ("II and III", "Hediyelerin satırında ✗ var; hazır değil."), ("I, II and III", "Hediye satırını okumama.")],
  "Resmi sözcükle eşle, sonra sayı ve ✓/✗ sütununu oku.", "Balonlar 20 ✓, bayrak dizisi 5 ✓, pasta 1 ✗, hediye 10 ✗, davul 1 ✓.", "I ve II doğru.",
  g=V.tablo(["Thing", "How many?", "Ready?"], [["ikon:balonlar", "20", "✓"], ["ikon:bayrak_dizisi", "5", "✓"], ["ikon:kek", "1", "✗"], ["ikon:hediye_kutusu", "10", "✗"], ["ikon:davul_zurna", "1", "✓"]],
            baslik="5/A · Republic Day Party Checklist", renk=V.KIRMIZI, punto=44),
  cizim="Parti kontrol listesi: resim, adet, hazır mı (✓/✗); nesne adları yazmaz.", uyaran="tablo", beceri="kutlama sözcükleri")

T("K9 D/Y dizisi", "orta", "V1",
  "Kerem and Yusuf are playing a memory game in the club room. Four cards are open now.\n1. Two open cards show a guitar.\n2. One open card shows a globe.\n3. One open card shows a chess board.\n4. One open card shows a microscope.\n\n**Which option shows True (T) and False (F) for the sentences about the open cards?**",
  "T – T – T – F",
  [("T – F – T – F", "Küreyi tanımama."), ("T – T – F – T", "Satranç ile mikroskobu karıştırma."), ("F – T – T – F", "İki gitar kartını saymama.")],
  "Açık kartları tek tek adlandır.", "Açık kartlar: gitar, gitar, küre, satranç.", "T – T – T – F.",
  g=havuz(D + "ING5_T1V_G13.png"), cizim="Hafıza oyunu 3×4; dört kart açık.", uyaran="resim", beceri="nesne adları")

T("Görsel seçenek", "kolay", "V1",
  "Ms. Aydın starts the lesson with a riddle: \"You can see very small things with me in the science lab.\"\n\n**Which picture is the answer to Ms. Aydın's riddle?**",
  "III",
  [("I", "Cetvel."), ("II", "Küre."), ("IV", "Boya paleti.")],
  "Bilmecedeki ipuçları (small things, science lab) mikroskobu gösterir.", "I cetvel, II küre, III mikroskop, IV boya paleti.", "III.",
  g=havuz(D + "ING5_T1V_G10.png", [bant(4, 1, 0.16, ["I", "II", "III", "IV"])]), cizim="4 nesne paneli: cetvel, küre, mikroskop, boya paleti.", uyaran="resim", beceri="tanımdan sözcük")

T("K5 Çok sütunlu", "zor", "V1",
  "After a school tour, Can writes six words on sticky notes:\nlibrary – teacher – eraser – canteen – principal – notebook\nHe wants to put them on two posters.\n\n**Which option shows the correct notes for Can's two posters?**",
  ["library, canteen", "teacher, principal"],
  [(["library, eraser", "teacher, principal"], "Silgiyi yer sanma."), (["library, canteen", "teacher, notebook"], "Defteri kişi sanma."), (["canteen, principal", "teacher, library"], "Yer ve kişiyi karıştırma.")],
  "Sözcükleri anlamına göre yer/kişi/eşya diye ayır.", "Yer: library, canteen · Kişi: teacher, principal · Eşya: eraser, notebook.", "Yerler library, canteen; kişiler teacher, principal.",
  sutun=["Places", "People"], uyaran="metin", beceri="sözcük sınıflama")

T("K7 Sıralama", "orta", "V1",
  "Can takes a photo at each stop of his first school tour. His photos (1–5) are in order from left to right.\n\n**Which list of places follows the order of Can's photos?**",
  "school gate – school garden – classroom – canteen – sports field",
  [("school garden – school gate – classroom – canteen – sports field", "İlk iki kutuyu karıştırma."),
   ("school gate – school garden – canteen – classroom – sports field", "Sınıf ile kantini karıştırma."),
   ("school gate – classroom – school garden – canteen – sports field", "Bahçe ile sınıfı karıştırma.")],
  "Her kutudaki yeri adlandır ve sıraya koy.", "1 kapı, 2 bahçe, 3 sınıf, 4 kantin, 5 spor sahası.", "Doğru sıra ilk seçenek.",
  g=havuz(D + "ING5_T1V_G15.png"), cizim="Okla bağlı 5 kutu: okul kapısı, bahçe, sınıf, kantin, spor sahası.", uyaran="resim", beceri="yer sözcükleri")

T("K1 Öncüllü", "orta", "V1",
  "The school library and the sports hall have new signs (I–IV) on their doors.\n\nI. You can read books.\nII. You can use your phone.\nIII. You can't play ball.\n\n**Which of the statements match the door signs?**",
  "I and III",
  [("I only", "Top yasağını kaçırma."), ("II and III", "Telefon işaretini izin sanma."), ("I, II and III", "Kırmızı çapraz çizgiyi izin sanma.")],
  "Yeşil çember izin, kırmızı çapraz yasak demektir.", "I kitap ✓, II telefon ✗, III su matarası ✓, IV top ✗.", "I ve III doğru.",
  g=havuz(D + "ING5_T1V_G08.png", [kutu(i / 4, 0.82, 0.25, 0.14, r, kalin=True, maks=44) for i, r in enumerate(["I", "II", "III", "IV"])]),
  cizim="İzin/yasak işaretleri: kitap serbest, telefon yasak, matara serbest, top yasak.", uyaran="resim", beceri="kural sözcükleri")

T("K2 En uygun (grafik)", "orta", "V1", grafik=True,
  kok="Ms. Aydın asks the students in 5/A, \"What is your favourite place at school?\" She shows their answers on a chart.\n<i>Ms. Aydın:</i> The ______ is the most popular place, and the ______ is the least popular.\n\n**Which option completes Ms. Aydın's sentence about the chart?**",
  dogru="sports field – lab",
  celd=[("library – lab", "En yüksek sütunu yanlış okuma."), ("sports field – canteen", "En düşük sütunu yanlış okuma."), ("canteen – library", "Sütunları karıştırma.")],
  ilke="Sütun boylarından en çok ve en azı bul, yer adını yaz.", veri="Library 6, canteen 8, sports field 12, lab 4.", sonuc="sports field – lab.",
  g=cubuk([6, 8, 12, 4], ["kitap_yigini", "sandvic", "futbol_topu", "mikroskop"], ["Library", "Canteen", "Sports field", "Lab"], 14, 7),
  cizim="Sütun grafiği: kütüphane 6, kantin 8, spor sahası 12, laboratuvar 4.", uyaran="grafik", beceri="yer sözcükleri ve grafik")

T("K8 Boşluk doldurma", "kolay", "V1",
  "Hans is a new student at Ali's school. They meet in the school garden.\n<i>Hans:</i> Hi, I'm Hans. I'm from Germany.\n<i>Ali:</i> Oh, so you're ______! Welcome to our school.\n\n**Which word completes Ali's reply to Hans?**",
  "German",
  [("Germany", "Ülke adı; milliyet gerekli."), ("English", "Ülke ile uyumsuz milliyet."), ("Japanese", "Ülke ile uyumsuz milliyet.")],
  "Ülke → milliyet dönüşümü.", "from Germany → German.", "German.", uyaran="diyalog", beceri="ülke-milliyet")

T("K6 Eşleştirme", "zor", "V1",
  "The students in 5/C mark the national days on their classroom calendar. Each calendar page (a–d) shows one national day.\n1. Republic Day\n2. National Sovereignty and Children's Day\n3. Commemoration of Atatürk, Youth and Sports Day\n4. Victory Day\n\n**Which option matches the national days with the calendar pages?**",
  "1 – c, 2 – b, 3 – d, 4 – a",
  [("1 – c, 2 – d, 3 – b, 4 – a", "23 Nisan ile 19 Mayıs'ı karıştırma."), ("1 – a, 2 – b, 3 – d, 4 – c", "29 Ekim ile 30 Ağustos'u karıştırma."), ("1 – b, 2 – c, 3 – d, 4 – a", "Cumhuriyet Bayramı ile 23 Nisan'ı karıştırma.")],
  "Millî gün adlarını takvim yapraklarındaki tarihlerle eşle.", "a 30 August, b 23 April, c 29 October, d 19 May.", "1–c, 2–b, 3–d, 4–a.",
  g=V.kartlar([dict(baslik=h, renk=V.KIRMIZI, satirlar=[g_, a_]) for h, g_, a_ in (("a", "30", "AUGUST"), ("b", "23", "APRIL"), ("c", "29", "OCTOBER"), ("d", "19", "MAY"))], punto=90),
  cizim="Dört takvim yaprağı (a–d): 30 August, 23 April, 29 October, 19 May; bayram adı yazmaz.", uyaran="resim", beceri="millî gün adları")

T("K3 Olumsuz kök", "orta", "V1", kt="olumsuz",
  kok="Emre plays an odd-one-out game on his tablet. Each row has four pictures, and one picture in each row does not belong to the group.\n\n**Which word does <u>NOT</u> name an odd picture in Emre's game?**",
  dogru="ruler",
  celd=[("pizza", "Okul eşyaları sırasındaki farklı resim."), ("bread", "Kulüp nesneleri sırasındaki farklı resim."), ("microscope", "Kutlama nesneleri sırasındaki farklı resim.")],
  ilke="Her sıranın kategorisini bul ve farklı olanı adlandır.", veri="Farklı olanlar: pizza, ekmek, mikroskop, gitar.", sonuc="Cetvel kendi sırasına uyar; farklı değildir.",
  g=havuz(D + "ING5_T1V_G04.png"), cizim="4×4 tek çıkanı bul: pizza, ekmek, mikroskop, gitar farklı.", uyaran="resim", beceri="kategori ve sözcük")

T("K13 Görüş değerlendirme", "zor", "V1", kt="görüş",
  kok="Four students write about their classroom photo for the school blog.\n<i>Ece:</i> There is a globe on a desk.\n<i>Kerem:</i> There is a clock on the wall.\n<i>Yusuf:</i> I can see a microscope in the classroom.\n<i>Ayşe:</i> I can see a board and desks.\n\n**According to the classroom photo, whose sentences are correct?**",
  dogru="Ece, Kerem and Ayşe",
  celd=[("Ece and Yusuf", "Mikroskobu sınıfta sanma."), ("Kerem and Yusuf", "Küreyi görmeme."), ("Ece, Kerem, Yusuf and Ayşe", "Yusuf'un cümlesini sınamama.")],
  ilke="Her cümledeki nesneyi resimde ara.", veri="Resimde tahta, saat, sıralar, bir sırada küre; mikroskop yok.", sonuc="Ece, Kerem ve Ayşe doğru.",
  g=sahne(dict(bg="ap_sinif", masa=[(0.55, 0.68, 0.35)], nesneler=[("kure", 0.72, 0.685, 0.2), ("saat_duvar", 0.15, 0.2, 0.15, "merkez")], kisiler=[("ogrt_k", "yan_duz", 0.4, 0.75)])),
  cizim="Sınıf: öğretmen masasında küre, duvarda saat, tahta ve sıralar; mikroskop yok.", uyaran="resim", beceri="sınıf nesneleri")

T("K2 En uygun", "zor", "V1", uzun=True,
  kok="Tom, your new e-pal from England, sends you a message: \"What is a canteen? We don't have one at my school.\"\n\n**Which reply explains the word for Tom best?**",
  dogru="It's a place at school. You can buy sandwiches, fruit juice and other food there at break time.",
  celd=[("It's a place at school. You can borrow books there and read them quietly.", "Kütüphanenin tanımı."),
        ("It's a room at school. You can do experiments with microscopes there.", "Laboratuvarın tanımı."),
        ("It's a place at school. You can run, play football and do sports there.", "Spor sahasının tanımı.")],
  ilke="Sözcüğü işleviyle tanımla.", veri="canteen = yiyecek-içecek alınan yer.", sonuc="İlk tanım doğru.", uyaran="durum", beceri="sözcüğü tanımlama")

T("Tip3k Karar", "orta", "V1",
  "Defne wants to join an after-school club. She can't stay at school on Mondays, and she wants to paint with a palette in her club. She checks the club table on the school website.\n\n**According to the club table, on which day does Defne go to her club?**",
  "on Tuesday",
  [("on Monday", "Müzik kulübü; ayrıca Defne pazartesi kalamıyor."), ("on Wednesday", "Mikroskop simgesi bilim kulübünü gösterir."), ("on Thursday", "Satranç tahtası satranç kulübünü gösterir.")],
  "Sözcüğü (palette) tablodaki resimle eşle, sonra günü oku; koşulu (Monday değil) denetle.", "Monday: gitar · Tuesday: boya paleti · Wednesday: mikroskop · Thursday: satranç.", "Salı (on Tuesday).",
  g=V.tablo(["Club", "Day", "Room", "Bring"], [["Club A", "Monday", "Room 4", "ikon:gitar"], ["Club B", "Tuesday", "Room 7", "ikon:boya_paleti"], ["Club C", "Wednesday", "Lab", "ikon:mikroskop"], ["Club D", "Thursday", "Room 2", "ikon:satranc"]],
            baslik="After-School Clubs · 3:30 – 4:30 pm", renk=V.MOR, punto=42),
  cizim="Kulüp tablosu: kulüp (A–D), gün, oda, getirilecek eşya resmi; kulüp adları yazmaz.", uyaran="tablo", beceri="kulüp sözcükleri", grafik=False)

T("K10 Hata bulma", "orta", "V1", kt="olumsuz",
  kok="Can writes notes about his school for a new student. He uses the school map, but one of his notes is wrong.\n(I) We borrow books in Room 1.\n(II) We eat sandwiches in Room 4.\n(III) We do experiments in Room 6.\n(IV) We sing songs in Room 7.\n\n**Which of Can's notes does <u>NOT</u> match the school map?**",
  dogru="III",
  celd=[("I", "Room 1 kitaplar: kütüphane."), ("II", "Room 4 sandviç: kantin."), ("IV", "Room 7 gitar: müzik odası.")],
  ilke="Etkinliği haritadaki odanın resmiyle eşle.", veri="Room 1 kitap, 2 mikroskop, 3 palet, 4 sandviç, 5 bilgisayar, 6 top, 7 gitar, 8 kalem.", sonuc="Deney Room 2'de (lab) yapılır; III yanlış.",
  g=V.kat_plani([("Room 1", "kitap_yigini"), ("Room 2", "mikroskop"), ("Room 3", "boya_paleti"), ("Room 4", "sandvic"), ("Room 5", "bilgisayar"), ("Room 6", "futbol_topu"), ("Room 7", "gitar"), ("Room 8", "kalem")], baslik="Our School · Ground Floor"),
  cizim="Okul kat planı: 8 oda, oda numarası ve içindeki eşya resmi; oda adı yazmaz.", uyaran="resim", beceri="yer-etkinlik sözcükleri")

# ---------------- OYSS
O("kolay", "V1", "The school puts the things from the lost and found box on a board. Each card shows a thing (1–4) and the place where a teacher found it.",
  [("Write the names of things 1 and 2.", "1 lunch box, 2 pencil", 4, None),
   ("Write the name of thing 3 and the place where the teacher found it.", "coloured pencils – the art room", 4, None)],
  "Resimdeki okul eşyalarını adlandırma ve karttan bilgi bulma.",
  g=V.kartlar([dict(baslik="1", ikon="beslenme_cantasi", satirlar=["**Found in:** canteen"]), dict(baslik="2", ikon="kalem", satirlar=["**Found in:** library"]),
               dict(baslik="3", ikon="boya_kalemi", satirlar=["**Found in:** art room"]), dict(baslik="4", ikon="kitap_acik", satirlar=["**Found in:** garden"])], punto=34),
  cizim="Kayıp eşya panosu: 4 kart (beslenme çantası, kalem, boya kalemleri, kitap) ve bulunduğu yer.", uyaran="resim", beceri="okul eşyaları")
O("orta", "V1", "Your school prepares a photo guide for new students. The photos (1–4) show four places at the school.",
  [("Write the name of each place.", "library, canteen, lab, music room", 4, None),
   ("Write one thing you can do in the library.", "You can read/borrow books.", 2, None)],
  "Yer adı ve işlevi.", g=panel([dict(bg="ap_kutuphane"), dict(zemin_renk=K.P["acik_gri"], arka_nesne=[("kantin_tezgah", 0.5, 0.9, 0.6)]), dict(bg="ap_lab"), dict(bg="ap_sinif", nesneler=[("gitar", 0.5, 0.6, 0.4, "merkez")])], 4, 1, ["1", "2", "3", "4"], H=520, bant_oran=0.2),
  cizim="4 okul yeri paneli.", uyaran="resim", beceri="yer sözcükleri")
O("orta", "V1", "Mert is preparing a table for the International Day at school, but some cells are still empty.",
  [("Write the nationality for Türkiye and Japan.", "Turkish, Japanese", 4, None),
   ("Write the country for \"German\" and \"Italian\".", "Germany, Italy", 4, None)],
  "Ülke-milliyet eşlemesi.", tablo=dict(baslik=["Country", "Nationality"], satirlar=[["Türkiye", "……"], ["Japan", "……"], ["……", "German"], ["……", "Italian"]]), uyaran="tablo", beceri="ülke-milliyet")
O("zor", "V1", "The students of 5/B bring things to class for the Republic Day party. The photos (I–VI) show these things.",
  [("Write the names of three things in the photos.", "balloons, flags (bunting), present, cake, confetti, drum …", 3, None),
   ("Write the date of one national day and its name.", "29 October – Republic Day / 23 April – National Sovereignty and Children's Day", 3, None)],
  "Kutlama sözcükleri ve millî günler.", g=havuz(D + "ING5_T1V_G06.png"), cizim="Kutlama nesneleri ızgarası.", uyaran="resim", beceri="kutlama sözcükleri")
O("zor", "V1", "A new student, Hans, reads the staff board near the school entrance. The board shows four people (I–IV), their names and their rooms.",
  [("Write the jobs of person I and person III.", "I a teacher (English teacher), III a doctor/nurse", 4, None),
   ("Write one sentence about person IV. Use a word for his job.", "Mr. Kaya is the principal (of the school). (Uygun cümle 3 puan.)", 3, None)],
  "Okul çalışanları sözcükleri; panodaki ipuçlarından meslek çıkarma.",
  g=V.kartlar([dict(baslik="I", avatar="ogrt_k", satirlar=["**Ms. Ak**", "Room 5A", "English lessons"]), dict(baslik="II", avatar="hizmetli", satirlar=["**Mr. Er**", "Halls and garden", "Keeps the school clean"]),
               dict(baslik="III", avatar="doktor", satirlar=["**Ms. Uz**", "Health room", "Helps sick students"]), dict(baslik="IV", avatar="ogrt_e", satirlar=["**Mr. Kaya**", "Principal's office", "Manages the school"])], punto=30),
  cizim="Personel panosu: 4 portre kartı, ad, oda ve görev cümlesi; meslek adı yazmaz.", uyaran="resim", beceri="kişi sözcükleri")

_KISMI = {(1, 1): "'lunch box' ya da 'pencil'den yalnız biri doğru: 2 puan.", (1, 2): "Yalnız eşyanın adı (coloured pencils) ya da yalnız yer (art room) doğru: 2 puan.",
          (2, 1): 'Dört yerden (library, canteen, lab, music room) iki ya da üçü doğru: 2 puan.', (3, 1): "'Turkish' ya da 'Japanese'den yalnız biri doğru: 2 puan.",
          (3, 2): "'Germany' ya da 'Italy'den yalnız biri doğru: 2 puan.", (4, 1): 'Resimdeki kutlama nesnelerinden iki tanesi doğru: 2 puan; biri doğru: 1 puan.',
          (4, 2): 'Yalnız tarihi (29 October / 23 April) ya da yalnız bayramın adını yazar: 1 puan.', (5, 1): 'I (teacher) ya da III (doctor/nurse) için yalnız biri doğru: 2 puan.',
          (5, 2): "'principal' sözcüğünü doğru kullanır ama cümle hatalı: 1 puan."}
for (_i, _j), _k in _KISMI.items():
    _p = O_LIST[_i - 1]["parts"][_j - 1]
    O_LIST[_i - 1]["parts"][_j - 1] = (_p[0], _p[1], _p[2], _k)
