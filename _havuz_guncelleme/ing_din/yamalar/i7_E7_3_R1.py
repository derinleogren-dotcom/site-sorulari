# İngilizce 7 · E7.3.R1
def yen(kurgu, alan, neden, kok, s, ilke, veri, sonuc, g=None, uyaran="metin", islev=None, zorluk=None, tip=None, istem=None, **k):
    d = dict(karar="yenile", kurgu=kurgu, baglam_alani=alan, neden=neden, kok=kok, **s, ilke=ilke, veri=veri, sonuc=sonuc, uyaran=uyaran,
             gorsel_kaynak=None, cizim_tarif=None, tip=tip or ("Görselli · " if g else "Bağlam · ") + alan, kok_tipi="olumlu", **k)
    if g: d.update(g=g, gorsel_islev=islev)
    else: d["gorsel"] = None
    if zorluk: d["zorluk"] = zorluk
    if istem: d["istem"] = istem
    return d
def onar(a, b, c, harf, **k): return dict(karar="onar", celdiriciler=dict(zip([h for h in "ABCD" if h != harf], (a, b, c))), **k)
BT = []
BO = []
T = {
1: onar("Yazıdaki ilk yılı alır; 1946 doğduğu yıldır.", "Doktora yılını üniversiteden mezun olduğu yılla karıştırır.", "En çok bilinen yılı seçer; 2015 ödül yılıdır.", "B",
  veri="Yazıda 'He studied medicine at İstanbul University and graduated in 1969' cümlesi vardır; 1977 doktora yılıdır."),
2: onar("Aziz Sancar'ın okuduğu kurumu kişi adı gibi alır.", "Doğduğu yerin adlarını kişi adı sanır.", "Kartta hiç geçmeyen öğretmenlerini kendisi ekler.", "A"),
3: yen("KG15", "şişedeki mektup", "1 ve O1 ile aynı Aziz Sancar metni",
  "Zehra found a bottle on the beach on 9 August 2019. There was a letter in it. Zehra wants to write to Tom, but first she calculates how old he was on the day she found the letter.\n\n**How old was Tom when Zehra found his letter?**",
  sec("C", "35 years old", [("10 years old", "Mektubun yazıldığı gündeki yaşı bulunduğu günün yaşı sanır."), ("25 years old", "İki tarih arasındaki yirmi beş yılı doğrudan yaş diye alır."), ("45 years old", "Aradan geçen yılı yanlış sayar; on yıl fazla ekler.")]),
  "İki tarih arasındaki süre, mektuptaki yaşa eklenir.", "Mektup: 9 August 1994, 'I'm ten years old today'. Bulunma: 9 August 2019 → 25 yıl sonra.", "10 + 25 = 35 yaşındaydı.",
  lambda y: F.belge(y, "To the person who finds this bottle", "My name is Tom Reed. I'm ten years old today, and I'm on a ship with my parents. I'm throwing this bottle into the sea. Please write to me!", ust="9 August 1994", boy=42, renk="#3A7CA5"), "mektup", "Mektubun tarihi ve Tom'un yaşı yalnız mektuptadır."),
4: yen("KG8", "ikinci el kitapçı", "5 ve O2 ile aynı Cahit Arf bilgileri",
  "Rüya collects old children's books. She writes to a second-hand bookshop: \"I'm looking for a book for my collection. It must be from before 1950, and it must have pictures. I already have all the books by Ada Wells.\" The bookseller checks this list.\n\n**Which book should the bookseller send to Rüya?**",
  sec("B", "The Little Boat", [("The Blue Island", "Tarihi ve resimleri uygun bulur, yazarının Ada Wells olduğunu görmez."), ("Winter Stories", "Resimli ve başka yazardan ama 1950'den sonra çıkmıştır."), ("The Last Lamp", "Tarihi ve yazarı uygundur ama kitapta resim yoktur.")]),
  "Mesajdaki üç koşul listedeki her kitaba uygulanır.", "Koşullar: 1950'den önce, resimli, Ada Wells'in olmayan. The Little Boat: 1938, resimli, Jon Berg.", "Üç koşula uyan tek kitap The Little Boat'tur.",
  lambda y: F.tablo(y, "OLD PAGES BOOKSHOP", ["Book", "Year", "Writer", "Pictures"], [["The Blue Island", "1946", "Ada Wells", "Y"], ["The Little Boat", "1938", "Jon Berg", "Y"], ["Winter Stories", "1957", "Mary Hill", "Y"], ["The Last Lamp", "1941", "Paul Lane", "N"]], renk="#7B3F61", boy=38), "tablo", "Kitapların yılı, yazarı ve resimleri yalnız listededir.", "zor"),
5: onar("III. cümleyi yanlış sanır; ölüm 1997, banknot 2009 yılındadır.", "Profesörlüğü çocukluğunda yaşadığı İzmir'e yerleştirir; metin İstanbul der.", "Bütün yer adlarını doğru sayar, II'deki şehri denetlemez.", "A"),
6: onar("Doğum yılının son iki rakamını yaş sanır.", "Çıkarma işleminde on yıl fazla sayar.", "Ölüm yılının son iki rakamını yaş sanır.", "A"),
7: yen("KG17", "köprünün adı", "6, 18 ve O5 ile aynı Barış Manço metni",
  "There is a short text on the wall of a village café:\n\n<i>In the winter of 1987, a storm broke our old bridge. The children couldn't go to school because the school was on the other side of the river. Mr Usta was a fisherman. Every day for two years, he took the children across the river in his boat. The new bridge opened in 1989, and we called it Usta Bridge.</i>\n\n**Why does the new bridge have Mr Usta's name?**",
  sec("B", "Because he helped the children go to school.", [("Because he broke the old bridge in 1987.", "Köprüyü yıkanın fırtına olduğunu kaçırır."), ("Because he built the new bridge in 1989.", "Köprünün açıldığı yılı görüp onu Mr Usta'nın yaptığını sanır."), ("Because he was the first teacher in the village.", "Okul sözcüğünden onun öğretmen olduğunu çıkarır; metinde balıkçıdır.")]),
  "Metinde olaylar neden–sonuç sırasıyla bağlanır.", "Köprü yıkıldı → çocuklar okula gidemedi → Mr Usta iki yıl tekneyle taşıdı → köprüye adı verildi.", "Adın nedeni çocukların okula gitmesine yardım etmesidir."),
8: onar("Havaalanının bulunduğu şehri doğum yeri sanır; doğum yeri Bursa'dır.", "Metinde geçmeyen bir meslek seçer; o bir pilottur.", "1913'ün son iki rakamının yerini değiştirip okur.", "D",
  veri="Yazıda 'born in Bursa on 22 March 1913' ve 'the first Turkish female military pilot' bilgileri vardır."),
9: onar("Günlüğü yazan kişiyi yarışmayı kazanan sanır.", "Karneleri veren öğretmenin adını kazanan sanır.", "Akşam evine gidilen arkadaşın adını seçer.", "B",
  veri="Günlükte 'My best friend Ece won the drawing competition!' yazar; öteki adlar başka olaylarla ilgilidir."),
10: onar("Karnelerin verildiği 09.00 fotoğrafına bakar.", "Akşam 19.00 fotoğrafındaki olayı öğle saatine yerleştirir.", "15.00'teki resim yarışmasını hem yarış hem öğle olayı sanır.", "C"),
11: yen("KG4", "ilk konser haberi", "9, 10 ve O3 ile aynı günlük metni",
  "Mete's mother was in a school band. Mete finds the poster of their first concert and writes this for the school newspaper:\n\n<i>(I) The Red Stars gave their first concert on 14 May 2005. (II) The concert was in the school garden. (III) It started at half past seven in the evening. (IV) Nil Acar was the singer of the band.</i>\n\n**Which sentence does NOT match the poster?**",
  sec("B", "Sentence II", [("Sentence I", "Afişteki tarih ile cümledeki tarihin aynı olduğunu görmez."), ("Sentence III", "'Half past seven' ile 19.30'un aynı saat olduğunu bilmez."), ("Sentence IV", "Nil Acar'ın adının yanındaki 'singer' sözcüğünü görmez.")]),
  "Haberdeki her cümle afişteki tarih, yer, saat ve ad bilgisiyle karşılaştırılır.", "Afiş: 14 May 2005; 19.30; Town Theatre; Singer: Nil Acar. II. cümle 'school garden' der.", "Yeri yanlış veren cümle II'dir.",
  lambda y: F.afis(y, "THE RED STARS", [("First concert", "14 May 2005"), ("Time", "19.30"), ("Place", "Town Theatre"), ("Singer", "Nil Acar")], ana_ikon="gitar", renk="#B03A3A", alt="Tickets: 5 TL", boy=42), "afiş", "Konserin yeri, saati ve tarihi yalnız afiştedir."),
12: onar("Haberde yazılı bir sayıyı alır; 35, 2024 yılına aittir.", "Haberin son cümlesindeki 2026 sayısını seçer.", "Grafiğin ilk sütununa bakar; o sütun 2023'tür.", "D",
  veri="Haberde 2025 için sayı yoktur, 'the highest' yazar; grafikte en yüksek sütun 45'tir."),
13: onar("Murat'ın 'Children' satırında olduğunu görmez.", "Selin'in 'Children' satırında olduğunu görmez.", "Kemal'in 'Children' satırında olduğunu görmez.", "C"),
14: yen("KG13", "tarihsiz fotoğraf", "13 ve O4 ile aynı dede metni",
  "The city archive has an old street photo, but there is no date on it. In the photo, you can see a tram, Bozkurt Bakery and a little girl, Emine. The archive worker makes these notes to find the date.\n\n**When did someone take this photo?**",
  sec("D", "between 1960 and 1966", [("before 1958", "Fırının daha açılmadığı yılları seçer."), ("between 1958 and 1960", "Fırına bakar ama Emine'nin 1960'ta doğduğunu unutur."), ("after 1966", "Tramvayın 1966'dan sonra o sokakta olmadığını atlar.")]),
  "Fotoğraftaki üç ayrıntının aynı anda bulunabileceği yıllar aranır.", "Fırın 1958'de açıldı, Emine 1960'ta doğdu, son tramvay 1966'da geçti.", "Üçü birden yalnız 1960–1966 arasında olabilir.",
  lambda y: F.zaman(y, "NOTES FOR PHOTO 118", [("1958", "Bozkurt Bakery opened"), ("1960", "Emine was born"), ("1966", "the last tram")]), "tablo", "Olayların yılları yalnız arşiv notundadır.", "zor",
  istem="An old faded brown-toned photograph of a small town street around the early 1960s. A tram stands on the left, a small bakery with bread in the window is on the right, and a 4-year-old girl with short dark hair in a light dress stands in front of the bakery holding a loaf of bread. The bakery sign is blank. No writing, no numbers, no date."),
15: onar("Yedi yıl eklemeden çizelgenin ilk olayını seçer.", "1987 yerine bir sonraki olay olan 1994'ü okur.", "Okulun bittiğini kendisi ekler; çizelgede böyle bir olay yoktur.", "D"),
16: onar("Atatürk adını görür, afişte çocukluğundan söz edildiğini sanır.", "Tören duyurusunu bir spor etkinliği sanır.", "29 Ekim'i 23 Nisan'daki bayramla karıştırır.", "A",
  secenekler=["the start of the Turkish Republic", "the childhood of Atatürk", "a famous sports event at school", "Children's Day in Türkiye"]),
17: yen("KG7", "elli yaşında pilot", "16 ile aynı 29 Ekim 1923 bilgisi",
  "A magazine has a short story about Nesrin Er:\n\n<i>Nesrin Er worked in a bank until 2005. In 2008, she became a pilot. Before that, she took flying lessons for two years. Four years after she became a pilot, she flew around the world with her daughter.</i>\n\n**Which order shows Nesrin's story correctly?**",
  sec("D", "2006: first lesson – 2008: became a pilot – 2012: flew around the world", [
    ("2005: first lesson – 2008: became a pilot – 2012: flew around the world", "Bankadan ayrıldığı yılı ilk ders yılı sanır; ders iki yıl sürmüştür."),
    ("2006: became a pilot – 2008: first lesson – 2012: flew around the world", "'Before that' ifadesini kaçırıp ilk iki olayın yerini değiştirir."),
    ("2006: first lesson – 2008: became a pilot – 2009: flew around the world", "'Four years after' süresini bankadan ayrıldığı yıla ekler.")]),
  "Metindeki 'before that' ve 'four years after' ifadeleri 2008'e göre hesaplanır.", "Pilot oldu: 2008. İki yıl ders: 2008 − 2 = 2006. Dünya turu: 2008 + 4 = 2012.", "Üç olayı doğru yılla sıralayan D'dir."),
18: yen("KG10", "yarışmanın genç kazananları", "6, 7 ve O5 ile aynı Barış Manço metni",
  "Bora reads this list on the website of the national spelling competition:\n\n<i>2021: Ada Kurt (born in 2010)\n2022: Can Er (born in 2009)\n2023: Su Ak (born in 2008)\n2024: Efe Ay (born in 2010)</i>\n\nBora says, \"I'm only eleven, so I can't win. Every winner was older than twelve.\" His sister reads the list again and says, \"No, you are wrong!\"\n\n**Which winner shows that Bora is wrong?**",
  sec("A", "Ada Kurt", [("Can Er", "2022'den 2009'u çıkarmaz; o kişi on üç yaşındaydı."), ("Su Ak", "2023'ten 2008'i çıkarmaz; o kişi on beş yaşındaydı."), ("Efe Ay", "Ada ile aynı yıl doğduğunu görür, 2024'te on dört yaşında olduğunu hesaplamaz.")]),
  "'Every winner' diyen bir genellemeyi, koşula uymayan tek bir kişi çürütür.", "Kazandıkları yaş: Ada 2021 − 2010 = 11; Can 13; Su 15; Efe 14.", "On iki yaşından küçükken kazanan kişi Ada Kurt'tur.",
  zorluk="zor"),
19: onar("Konuşmanın konusu olan kişiyi konuşmacı sanır.", "Konuşmayı dinleyecek kişileri konuşmacı sanır.", "Davetiyede hiç geçmeyen bir görevliyi seçer.", "C",
  veri="Davetiyede 'Speaker' satırında Mr Demir yazar; Mimar Sinan 'Talk' satırındaki konudur."),
20: yen("KG2", "okulun dünü ve bugünü", "19 ile aynı davetiye metni",
  "Asya finds an old school magazine from 1965. It says:\n\n<i>Our school has ninety students. Lessons start at nine o'clock. The students wear green uniforms. Our headteacher is Mr Oral.</i>\n\nThen Asya looks at the school's website from today.\n\n**What is still the same at Asya's school?**",
  sec("C", "the colour of the uniforms", [("the number of students", "Doksan sayısının altı yüz yirmi olduğunu görmez."), ("the start time of the lessons", "Derslerin dokuzda değil sekiz buçukta başladığını fark etmez."), ("the name of the headteacher", "Mr Oral'ın adını bugünkü müdürün adıyla karşılaştırmaz.")]),
  "Dergideki her bilgi web sayfasındaki karşılığıyla eşleştirilir; değişmeyen aranır.", "Öğrenci 90 → 620; saat 9.00 → 8.30; müdür Mr Oral → Ms Tunç; üniforma green → green.", "Değişmeyen bilgi üniformanın rengidir.",
  lambda y: F.afis(y, "OUR SCHOOL", [("Students", "620"), ("Lessons start", "8.30 a.m."), ("Uniform", "green"), ("Headteacher", "Ms Tunç")], ana_ikon="eski_kitap", renk="#4A6FA5", alt="www.ourschool.edu", boy=42), "web sayfası", "Okulun bugünkü bilgileri yalnız web sayfasındadır."),
}
O = {
1: dict(karar="yenile", kurgu="KG15", baglam_alani="Ay'a ilk yolculuk", gorsel_kaynak=None, gorsel_islev="Hangi aracın Dünya'ya dönebildiği yalnız karttadır; Collins'in görevinin önemi bununla açıklanır.",
  g=lambda y: F.tablo(y, "APOLLO 11 · the crew", ["Name", "Job"], [["Neil Armstrong", "captain"], ["Buzz Aldrin", "pilot of the Eagle, the small spacecraft for the Moon"], ["Michael Collins", "pilot of the Columbia, the main spacecraft"]], renk="#26364F", boy=38, ilk_gen=420, not_="Only the Columbia could come back to the Earth."), neden="T1 ve T2 ile aynı Aziz Sancar bilgileri", uyaran="metin",
  kok="A space magazine for children has a short text and a card about the first people on the Moon.\n\n<i>On 16 July 1969, three astronauts left the Earth: Neil Armstrong, Buzz Aldrin and Michael Collins. Four days later, Armstrong and Aldrin landed on the Moon. Collins stayed in the Columbia and flew around the Moon alone. The three men came back to the Earth on 24 July.</i>",
  parts=[
  ("Write the names of the two astronauts who landed on the Moon.", "Neil Armstrong and Buzz Aldrin.", 2, (1, "İki addan yalnız birini yazan cevap 1 puan alır.")),
  ("Write the date when they landed on the Moon.", "On 20 July 1969.", 3, (1, "\"16 July\" ya da \"24 July\" yazıp yılı doğru veren cevap 1 puan alır.")),
  ("A student says, \"Collins didn't walk on the Moon, so his job wasn't important.\" Do you agree? Explain with the text and the card.", "I don't agree. He flew the Columbia alone, and only the Columbia could come back to the Earth. The other two needed it.", 5, (3, "Görüşünü yazıp yalnız \"he stayed in the Columbia\" bilgisini aktarıp dönüşle bağ kurmayan cevap 3 puan alır."))]),
2: dict(karar="yenile", kurgu="KG17", baglam_alani="kuşaktan kuşağa tarif", neden="T5 ile aynı Cahit Arf metni", uyaran="belge",
  kok="Ege finds an old recipe card in the kitchen. Three people in his family wrote on this card.",
  parts=[
  ("Write the name of the person who wrote the first note, and the year.", "Hacer, in 1971.", 2, (1, "Ad ile yıldan yalnız birini yazan cevap 1 puan alır.")),
  ("Write what Filiz changed in 1998 and why.", "She used less salt because her father was ill.", 4, (2, "Değişikliği yazıp nedenini belirtmeyen cevap 2 puan alır.")),
  ("Ege wants to add a note today. Write his note with the date, one change and a reason.", "22 December 2026: I added lemon because my sister loves it. – Ege", 4, (2, "Tarih, değişiklik ve nedenden yalnız ikisini yazan cevap 2 puan alır."))],
  gorsel_islev="Tarifi kimin, ne zaman ve neden değiştirdiği yalnız karttadır.",
  g=lambda y: F.belge(y, "Grandma's soup", "3 February 1971: I cooked this soup for my sister's wedding. – Hacer\n12 March 1998: I used less salt because my father was ill. – Filiz\n5 May 2015: I added more tomatoes. It was too white! – Murat", ust="Family recipe card", boy=38, renk="#C46A2B")),
3: dict(karar="yenile", kurgu="KG3", baglam_alani="kütüphane kitabının ödünç kartı", neden="T9 ile kelimesi kelimesine aynı günlük", uyaran="metin",
  kok="Kerem takes an old book from the city library. There is a card in the book with the names of its first readers:\n\n<i>Jale Su: 4 May 1984 – 15 May 1984\nMurat Ay: 9 October 1986 – 20 October 1986\nSelma Koç: 2 March 1991 – 25 March 1991</i>\n\nKerem's father is Murat Ay. He was born in June 1974.",
  parts=[
  ("Write the date when Murat Ay took the book.", "On 9 October 1986.", 2, None),
  ("Calculate how old Kerem's father was on that day.", "He was twelve years old (1986 − 1974).", 3, (1, "İki yılı doğru yazıp yaşı yanlış hesaplayan cevap 1 puan alır.")),
  ("The library says, \"You can keep a book for fourteen days.\" Decide which reader brought the book back late. Explain with the dates.", "Selma Koç was late. She took it on 2 March and brought it back on 25 March.", 5, (3, "Selma Koç'u bulup iki tarihi ya da gün sayısını yazmayan cevap 3 puan alır."))]),
4: dict(karar="onar", kurgu="KG15", parts=[
  ("Write the year when Mehmet Yılmaz got married.", "In 1975.", 2, None),
  ("Calculate how old he was when he retired. Show the two years.", "He was sixty years old (2008 − 1948).", 4, (2, "İki yılı doğru yazıp çıkarmayı yanlış yapan cevap 2 puan alır.")),
  ("Ahmet writes, \"My grandpa became a fisherman after he got married.\" Decide if this sentence is correct. Explain with the years.", "It isn't correct. He started in 1968 (2008 − 40), but he got married in 1975.", 4, (2, "Cümlenin yanlış olduğunu yazıp 1968 yılını bulmayan cevap 2 puan alır."))]),
5: dict(karar="onar", kurgu="KG4", parts=[
  ("Correct this sentence with the article: \"Barış Manço was born in Ankara.\"", "Barış Manço was born in İstanbul.", 2, None),
  ("Correct this sentence with the article: \"He became famous for his songs, and later he started his first band.\"", "He started his first band in high school, and later he became famous for his songs.", 4, (2, "Grubun lisede kurulduğunu yazıp olayların sırasını düzeltmeyen cevap 2 puan alır.")),
  ("Explain why \"7'den 77'ye\" is a good name for his TV programme. Give your own opinion.", "It means \"from 7 to 77\", so the programme was for children and for old people.", 4, (2, "Adın anlamını yazıp izleyicilerin yaşıyla ilişkisini kurmayan cevap 2 puan alır."))]),
}
