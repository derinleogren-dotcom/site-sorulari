# İngilizce 7 · E7.3.L1
def yen(kurgu, alan, neden, kok, s, ilke, veri, sonuc, g=None, uyaran="metin", islev=None, zorluk=None, tip=None, istem=None, **k):
    d = dict(karar="yenile", kurgu=kurgu, baglam_alani=alan, neden=neden, kok=kok, **s, ilke=ilke, veri=veri, sonuc=sonuc, uyaran=uyaran,
             gorsel_kaynak=None, cizim_tarif=None, tip=tip or ("Görselli · " if g else "Bağlam · ") + alan, kok_tipi="olumlu", **k)
    if g: d.update(g=g, gorsel_islev=islev)
    else: d["gorsel"] = None
    if zorluk: d["zorluk"] = zorluk
    if istem: d["istem"] = istem
    return d
def onar(a, b, c, harf, **k): return dict(karar="onar", celdiriciler=dict(zip([h for h in "ABCD" if h != harf], (a, b, c))), **k)
BT = [3, 13]
BO = []
T = {
1: onar("Çizelgedeki ilk yılı alır; 1946 Aziz Sancar'ın doğum yılıdır.", "Doktorasını bitirdiği yılı ödül yılı sanır.", "Tıp fakültesinden mezun olduğu yılı ödülle karıştırır.", "B",
  veri="Çizelgede 'won the Nobel Prize in Chemistry' yazısının üstünde 2015 vardır; öteki yıllar doğum ve okul yıllarıdır."),
2: yen("KG15", "kasabanın eski yapıları", "1, 3, 8, 9, 15 ve 16 ile aynı yaşam zaman çizelgesi",
  "A guide is showing some visitors around a small town:\n\n<i>\"Our town library is on the left. Next to it, you can see the old cinema. It opened ten years before the library. My parents met there! It closed in 1990, and now it is a café.\"</i>\n\nOne of the visitors has got an information sheet, but a year is missing.\n\n**Which year is missing on the sheet?**",
  sec("B", "1952", [("1962", "Kütüphanenin açıldığı yılı sinemanın yılı sanır."), ("1972", "'Before' sözcüğünü 'after' gibi anlar ve on yıl ekler."), ("1990", "Sinemanın kapandığı yılı açıldığı yıl diye alır.")]),
  "Metindeki süre, belgedeki yıla uygulanır; 'before' önceki bir yılı gösterir.", "Belge: Library opened in 1962. Metin: the cinema opened ten years before the library.", "1962 − 10 = 1952.",
  lambda y: F.tablo(y, "OLD BUILDINGS OF OUR TOWN", ["Building", "Opened", "Today"], [["Library", "1962", "still a library"], ["Cinema", "?", "a café"], ["Train station", "1931", "a museum"]], renk="#8A5A33", boy=40), "tablo", "Kütüphanenin açılış yılı yalnız bilgi kâğıdındadır."),
4: yen("KG8", "müze dedektifi", "5, 12 ve O4 ile aynı ünlü kişi bilgi kartı",
  "In a radio play, Detective Mira is talking to the museum guard:\n\n<i>\"Someone took the gold coin yesterday at three o'clock. This person arrived before two o'clock and left after three. The camera shows a person in a red coat.\"</i>\n\nThe guard gives her yesterday's visitor list.\n\n**Who should the detective talk to?**",
  sec("C", "Mr Sel", [("Mr Kara", "Yalnız geliş saatine ve paltoya bakar; o kişi 2.45'te, saat üçten önce çıkmıştır."), ("Ms Ova", "Çıkış saatini ve paltoyu uygun bulur, ikiden sonra geldiğini fark etmez."), ("Ms Tan", "İki saati de uygun bulur ama paltonun rengini dinlemez.")]),
  "Metindeki üç koşul listedeki her kişiye tek tek uygulanır.", "Koşullar: ikiden önce geldi, üçten sonra çıktı, kırmızı palto. Mr Sel: 1.15, 3.30, red.", "Üç koşulu birden sağlayan kişi Mr Sel'dir.",
  lambda y: F.tablo(y, "CITY MUSEUM · Yesterday's visitors", ["Name", "Arrived", "Left", "Coat"], [["Mr Kara", "1.30 p.m.", "2.45 p.m.", "red"], ["Ms Ova", "2.15 p.m.", "4.00 p.m.", "red"], ["Mr Sel", "1.15 p.m.", "3.30 p.m.", "red"], ["Ms Tan", "12.40 p.m.", "3.45 p.m.", "blue"]], renk="#34495E", boy=38), "tablo", "Ziyaretçilerin saatleri ve palto renkleri yalnız listededir.", "zor"),
5: onar("Karttaki yer adını okur; İstanbul onun doğduğu şehirdir.", "Kartın başlığını program adı sanır; bu, kişinin adıdır.", "Kartta geçmeyen bir ödülün adını seçer.", "C",
  veri="Kartta 'TV show' satırında 7'den 77'ye (1988 – 1998) yazar; bu da on yıl eder."),
6: onar("Kişiyi doğru bulur ama yapımın başladığı yılı seçer.", "Bitiş yılını bulur, konuşan kişinin babasını mimar sanır.", "Başlangıç yılını alır, mimarın seksen yaşını geçtiğini dinlemez.", "D"),
7: yen("KG17", "göle düşen telefon", "6 ile kelimesi kelimesine aynı dinleme metni",
  "Derya gets a voice message from her cousin Naz on Monday evening:\n\n<i>\"Hi Derya! Sorry I didn't call you on Sunday. On Saturday we went to the lake. I tried to take a photo of a duck, and my phone fell into the water! I was at school all day today, but after school I bought a new phone. Is your number still the same?\"</i>\n\n**Why didn't Naz call Derya on Sunday?**",
  sec("A", "Because she didn't have a phone that day.", [("Because she was at school all day.", "Pazartesi gününe ait bilgiyi pazar gününün nedeni sanır."), ("Because she was at the lake that day.", "Göle cumartesi gidildiğini kaçırır; gün adlarını karıştırır."), ("Because she didn't know Derya's number.", "Mesajın sonundaki soruyu neden gibi alır; o soru arayamama nedeni değildir.")]),
  "Olaylar günlere yerleştirilir: cumartesi, pazar, pazartesi.", "Saturday: telefon suya düştü. Monday: yeni telefon aldı.", "Pazar günü telefonu yoktu; bu yüzden arayamadı."),
8: yen("KG7", "bisikletle Türkiye turu", "1, 3 ve 15 ile aynı 'yıl + süre' zaman çizelgesi",
  "You hear this news on the radio:\n\n<i>\"Cyclist Defne Alp finished her long journey yesterday. She started in İzmir on 3 May. She arrived in Ankara on 12 May and rested there for two days. She got to Kayseri on 18 May, and finally she arrived in Van on 5 June.\"</i>\n\n**Which note shows Defne's journey correctly?**",
  sec("C", "İzmir: 3 May – Ankara: 12 May – Kayseri: 18 May – Van: 5 June", [
    ("İzmir: 3 May – Ankara: 14 May – Kayseri: 18 May – Van: 5 June", "Ankara'ya varış yerine oradan ayrıldığı günü yazar."),
    ("İzmir: 3 May – Kayseri: 12 May – Ankara: 18 May – Van: 5 June", "Ankara ile Kayseri'nin sırasını değiştirir."),
    ("İzmir: 5 May – Ankara: 12 May – Kayseri: 18 May – Van: 3 June", "İlk ve son günün sayılarını birbirine karıştırır.")]),
  "Haberde her şehir bir tarihle birlikte söylenir; şehir–tarih çiftleri nota aktarılır.", "started in İzmir on 3 May; arrived in Ankara on 12 May; got to Kayseri on 18 May; arrived in Van on 5 June.", "Dört çifti de doğru gösteren not C'dir."),
9: yen("KG6", "okul bahçesindeki zaman kutusu", "1, 3, 8, 15 ve 16 ile aynı yaşam zaman çizelgesi",
  "The students find an old box under a tree in the school garden. The headteacher tells the story of the box:\n\n<i>\"Your parents' class put this box here. Look at the note on it! We forgot about the box, so you are opening it two years late. Today is 14 May 2026.\"</i>\n\n**When did the parents' class put the box there?**",
  sec("D", "in 2004", [("in 2026", "Kutunun açıldığı yılı konulduğu yıl sanır."), ("in 2024", "Yalnız iki yıllık gecikmeyi çıkarır, nottaki yirmi yılı unutur."), ("in 2006", "Yalnız yirmi yılı çıkarır; iki yıllık gecikmeyi hesaba katmaz.")]),
  "Son durumdan geriye gidilir: önce gecikme, sonra nottaki süre çıkarılır.", "Kutu 2026'da, iki yıl geç açıldı → açılması gereken yıl 2024. Not: 'open after twenty years'.", "2024 − 20 = 2004.",
  lambda y: F.afis(y, "TIME CAPSULE", ["Photos, letters and a school newspaper", "Please open this box after TWENTY years!"], ana_ikon="kum_saati", renk="#7A5C3E", alt="From class 7-A", boy=44), "belge", "Yirmi yıl bilgisi yalnız kutunun üstündeki nottadır.", "zor"),
10: onar("Dedenin doğduğu yılı taşındığı yıl olarak alır.", "On yaş yerine beş yaş eklenmiş gibi hesaplar.", "On yıl yerine yirmi yıl ekler.", "A",
  veri="Dede 1955'te doğdu ve 'when he was ten' yani on yaşındayken İstanbul'a taşındı: 1955 + 10."),
11: onar("Heykelin bulunduğu yılı yapıldığı yıl sanır; 1904 bulunma yılıdır.", "Salon numarasını yanlış okur; heykel 3 numaralı salondadır.", "Malzeme satırına bakmaz; heykel mermerden yapılmıştır.", "A",
  secenekler=["People made the statue about 2,000 years ago.", "People made the statue in Ephesus in 1904.", "Visitors can see the statue in Room 5.", "People made the statue of wood."]),
12: yen("KG18", "yazarın pes etmeyişi", "4 ve 5 ile aynı ünlü kişi bilgi kartı; harf A'dan C'ye alındı (10-11-12 art arda A idi)",
  "A podcast tells the story of the writer Derya Ak:\n\n<i>\"Derya wrote her first children's book in 2001. Nine companies read it and said no. She worked on the story again, and in 2004 she sent it to a tenth company. The book came out in 2005. Today children in thirty countries read it.\"</i>\n\n**Which information shows that Derya didn't give up?**",
  sec("C", "She sent her book to a tenth company in 2004.", [("She wrote her first children's book in 2001.", "İşe başlamayı pes etmemenin kanıtı sanır; henüz bir güçlük yoktur."), ("Nine companies read her book and said no.", "Yaşadığı güçlüğü söyler ama Derya'nın bundan sonra ne yaptığını göstermez."), ("Children in thirty countries read her book today.", "Sonuçtaki başarıyı seçer; çabasını gösteren davranışı değil.")]),
  "'Didn't give up' olumsuz bir yanıttan sonra yeniden denemeyi anlatır; kanıt bir davranış olmalıdır.", "Dokuz yayınevi 'no' dedi; Derya öyküyü yeniden yazdı ve onuncu yayınevine gönderdi.", "Yeniden denediğini gösteren bilgi C'dir."),
14: onar("Derslerin başlama saatini okula başladığı yıl yerine yazar.", "'When' sorusuna evet/hayır cevabı vermeye çalışır.", "Kartta okulun bulunduğu şehri okur; soru zaman sorar.", "D"),
15: onar("1972'deki okul bitirme olayını iş kurma sanır.", "1980'deki hediye resmine bakar; o resim düğünü gösterir.", "Çizelgede bulunmayan bir işi köy sözcüğünden çıkarır.", "C",
  veri="Düğün 1980'dedir; beş yıl sonrası 1985'tir ve orada 'opened a bakery' yazar."),
16: yen("KG9", "kayıp eşya bürosu", "1, 3 ve 15 ile aynı aile büyüğü zaman çizelgesi",
  "Suna calls the lost property office of the bus company:\n\n<i>\"Hello! My name is Suna Er. I lost my bag on the bus yesterday afternoon. It's a small green bag, and there was a book in it. Can you help me?\"</i>\n\nThe officer writes her answers on this form.\n\n**Which question should the officer ask Suna to complete the form?**",
  sec("B", "Which bus were you on?", [("When did you lose the bag?", "Suna 'yesterday afternoon' diyerek zamanı zaten söylemiştir."), ("What colour was the bag?", "Çantanın yeşil olduğunu dinlememiş olur."), ("What was there in the bag?", "Çantada kitap olduğu bilgisini kaçırır.")]),
  "Dinlenen bilgiler formdaki satırlara yerleştirilir; boş kalan satır için soru sorulur.", "Name: Suna Er; item: small green bag; inside: a book; lost: yesterday afternoon. Bus number söylenmedi.", "Eksik bilgi otobüs numarasıdır: Which bus were you on?",
  lambda y: F.belge(y, "LOST PROPERTY FORM", "Name: ______________________\nLost item and colour: ______________________\nThings inside: ______________________\nDay and time: ______________________\nBus number: ______________________", ust="City Buses", renk="#C0563B", boy=40), "form", "Görevlinin hangi bilgilere gerek duyduğu yalnız formdadır."),
17: onar("Mart sütununda bir değil iki kitap vardır.", "Mayıs sütununda bir değil üç kitap vardır.", "Defne'nin en çok kitap okuduğu ayı seçer.", "C",
  veri="Grafikte tek kitabı gösteren sütun eylüldür; okulun açılması da bu ayla uyumludur."),
18: onar("Doğum yılını ilk madalya yılı sanır; 1967'de doğmuştur.", "Bütün altınları ilk şehirde sanır; tabloda üç ayrı şehir vardır.", "İlk altın madalya yılını doğum yılıyla karıştırır.", "B"),
19: onar("Geçmişteki bir doğumu geniş zamandaki 'is' ile anlatır.", "'Born' sözcüğünü yardımcı fiil olmadan kullanır.", "'She' tekil öznesiyle çoğul 'were' kullanır.", "D",
  kok="A podcast for students tells the life stories of scientists. The presenter says:\n\n<i>\"Marie Curie was a great scientist. She ______ in 1867 in Warsaw, Poland. She won two Nobel Prizes.\"</i>\n\n**Which words complete the presenter's sentence?**",
  ilke="Doğum bilgisi geçmiş zamanda 'was / were born' ile verilir.", veri="Özne 'She' tekildir ve olay 1867'de, geçmişte olmuştur; bu yüzden 'was' gerekir.", sonuc="She was born in 1867."),
20: onar("Emre eski bir telefondan söz eder; bilgisayar hiç geçmez.", "'Science museum' sözünden bir bilim insanıyla karşılaştığını sanır.", "'With my class' sözünü sergilenen fotoğraflar sanır.", "D",
  veri="Emre 'We saw an old telephone. It was from 1876!' der; gördüğü eşya eski bir telefondur."),
}
O = {
1: dict(karar="onar", kurgu="KG15", parts=[
  ("Write the year when Kerem Yıldız was born.", "In 1975.", 2, None),
  ("Calculate Kerem's age when he climbed Mount Everest. Show the two years.", "He was twenty-six years old (2001 − 1975).", 4, (2, "İki yılı doğru yazıp yaşı yanlış hesaplayan cevap 2 puan alır.")),
  ("The website says, \"Kerem opened his climbing school before he climbed Mount Ağrı.\" Decide if this is correct. Give a reason with the years.", "It isn't correct because he climbed Mount Ağrı in 1993 and opened the school in 2010.", 4, (2, "Yanlış olduğunu yazıp iki yılı karşılaştırmayan cevap 2 puan alır."))]),
2: dict(karar="yenile", kurgu="KG17", baglam_alani="Titanic'in ilk yolculuğu", neden="O4 ile aynı kişi ve aynı bilgiler", uyaran="metin",
  kok="In a history podcast, the presenter tells the story of a famous ship:\n\n<i>\"The Titanic started its first journey on 10 April 1912 from Southampton, England. It was on its way to New York. On the night of 14 April, the ship hit an iceberg. It sank early the next morning. A ship called the Carpathia took about seven hundred people from the sea to New York.\"</i>",
  parts=[
  ("Write the city where the Titanic started its journey.", "Southampton.", 2, None),
  ("Write the date when the Titanic sank.", "On 15 April 1912.", 3, (1, "\"14 April\" yazan cevap 1 puan alır; bu, buz dağına çarptığı gecedir.")),
  ("A boy finds a postcard on the internet: \"New York, 20 April 1912. We arrived here on the Titanic!\" Decide if the postcard is real. Explain your answer.", "It isn't real because the Titanic sank on 15 April. It never arrived in New York.", 5, (3, "Kartın gerçek olmadığını yazıp batma tarihini ya da New York'a varamadığını belirtmeyen cevap 3 puan alır."))]),
3: dict(karar="yenile", kurgu="KG8", baglam_alani="aynı günü farklı hatırlayan kardeşler", neden="O1 ile aynı yaşam zaman çizelgesi", uyaran="belge",
  kok="Ada and Efe are talking about an old family trip:\n\n<i>Ada: We went to the zoo in 2022. It was a Sunday.\nEfe: No, it was in 2023, and it was a Saturday.\nAda: The tickets were fifty lira.\nEfe: I think they were forty lira.</i>\n\nThen their mother finds the ticket.",
  parts=[
  ("Write the name of the child who remembers the year correctly.", "Efe.", 2, None),
  ("Write two things that Ada remembers correctly.", "The day (Sunday) and the ticket price (fifty lira).", 4, (2, "Gün ile bilet fiyatından yalnız birini yazan cevap 2 puan alır.")),
  ("Write a correct sentence about the trip with the full date. Use \"went\".", "They went to the zoo on Sunday, 7 May 2023.", 4, (2, "Tarihi doğru yazıp geçmiş zaman yapısını yanlış kuran cevap 2 puan alır."))],
  gorsel_islev="Gezinin doğru tarihi ve fiyatı yalnız biletin üstündedir.",
  g=lambda y: F.afis(y, "CITY ZOO · TICKET", [("Date", "7 May 2023"), ("Day", "Sunday"), ("Price", "50 TL"), ("Gate", "North Gate")], ana_ikon="kamera", renk="#4E8C57", boy=42)),
4: dict(karar="onar", kurgu="KG18", parts=[
  ("Write Sabiha Gökçen's date of birth.", "22 March 1913.", 2, (1, "Yalnız yılı yazan cevap 1 puan alır.")),
  ("Explain why an airport in İstanbul has her name. Write one sentence.", "Because she was the first Turkish female military pilot.", 4, (2, "Yalnız pilot olduğunu yazıp ilk kadın savaş pilotu olduğunu belirtmeyen cevap 2 puan alır.")),
  ("The history club wants to write one more line on the card. Choose the best line and give a reason: \"She liked tea.\" or \"She started flying in 1935.\"", "\"She started flying in 1935\" is better because the card is about her job as a pilot.", 4, (2, "Doğru satırı seçip kartın konusuyla ilgili gerekçe yazmayan cevap 2 puan alır."))]),
5: dict(karar="onar", kurgu="KG7", parts=[
  ("Write three sentences about important dates in your life. Use \"was born\", \"started\" and one more past verb.", "I was born in 2013. I started school in 2019. I went to Ankara in 2022.", 6, (4, "Üç cümleden yalnız ikisini doğru geçmiş zamanla ve tarihle yazan cevap 4 puan alır.")),
  ("Choose the most important date from your sentences. Explain why it is important for you.", "2019 is the most important because I met my best friend at school that year.", 4, (2, "Tarihi seçip nedenini kendi yaşamından bir bilgiyle açıklamayan cevap 2 puan alır."))]),
}
