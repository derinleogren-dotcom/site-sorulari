# İngilizce 7 · E7.5.SP2
def R(cd=None, s=None, **k): return dict(karar="onar", **(s or ({"celdiriciler": cd} if cd else {})), **k)
def N(kg, alan, neden, kok, s, ilke, veri, sonuc, **k): return dict(karar="yenile", kurgu=kg, baglam_alani=alan, neden=neden, kok=kok, **s, ilke=ilke, veri=veri, sonuc=sonuc, **k)
BT = []
BO = []
def _grafik(yol, baslik, xler, ds, birim, ymax, adim, xadi=None, kay=None):
    """Çizgi grafik: ilk nokta eksenden içeride, sayı etiketleri çizgiye değmez (kay: {sıra: (dx, dy)})."""
    W, H, svg, Y = F.W, 820, [], F.Yazi()
    F.baslik_bandi(svg, Y, 50, 20, W - 100, 76, baslik, "#2F7D4F", boy=36)
    svg.append(F.rect(30, 110, W - 60, H - 130, "#FFFFFF", rx=16, sw=2))
    x0, x1, y0, y1 = 170, W - 80, 180, H - (150 if xadi else 110)
    for v in range(0, ymax + 1, adim):
        yy = y1 - (y1 - y0) * v / ymax
        svg.append(F.line(x0, yy, x1, yy, sw=1.2, color="#C9CED6")); Y(60, yy - 20, 95, 40, str(v), boy=30, hiza="sag", dikey="orta")
    Y(60, 122, 500, 40, birim, boy=28, italik=True)
    svg += [F.line(x0, y0 - 10, x0, y1, sw=3), F.line(x0, y1, x1, y1, sw=3)]
    dx = (x1 - x0 - 200) / (len(ds) - 1); N = [(x0 + 100 + i * dx, y1 - (y1 - y0) * d / ymax) for i, d in enumerate(ds)]
    svg.append('<polyline points="%s" fill="none" stroke="#2F6FB5" stroke-width="7" stroke-linejoin="round"/>' % " ".join(f"{a:.1f},{b:.1f}" for a, b in N))
    for i, ((a, b), d) in enumerate(zip(N, ds)):
        kx, ky = (kay or {}).get(i, (0, -42)); svg.append(F.circle(a, b, 12, "#2F6FB5", sw=2.5))
        Y(a + kx - 50, b + ky - 22, 100, 44, str(d), boy=34, kalin=True, hiza="orta", dikey="orta", renk=(31, 78, 130))
        Y(a - 140, y1 + 14, 280, 46, xler[i], boy=32, kalin=True, hiza="orta")
    if xadi: Y(x0, y1 + 62, x1 - x0, 40, xadi, boy=28, italik=True, hiza="orta")
    F.ciz(yol, H, svg, Y)


T = {
1: R({"A": "Çizelgede bir sonraki günü okur; müze üçüncü gündedir.", "C": "Yolculuğun başladığı ilk günü okur.", "D": "Çizelgenin son noktasını okur; dönüş dördüncü gündedir."}, kurgu="KG7"),
2: N("KG7", "drone uçuşu", "1, 3, 6 ve O1 ile aynı tatil zaman çizelgesi",
  "Kerem's drone had its first flight yesterday. The drone's program drew a graph of the flight. Kerem describes it to his friend.\n\n**Which sentence describes the flight?**",
  sec("D", "It went up, stayed at the same height and came down.", [("It went up, came down and then went up again.", "Düz çizgiyi inip çıkma sanır; ikinci bir yükseliş yoktur."), ("It stayed on the ground and then went up slowly.", "Çizginin başındaki sıfırı uzun bir bekleyiş sanır."), ("It went up slowly and never came down again.", "Son iki noktayı okumaz; yükseklik yeniden sıfır olur.")]),
  "Grafikte çizginin yönü hareketi anlatır: yukarı, düz, aşağı.", "0, 20, 40, 40, 40, 10, 0 metre.", "Drone yükselmiş, aynı yükseklikte kalmış ve inmiştir.",
  uyaran="grafik", gorsel_islev="Uçuşun yüksekliği yalnız çizgi grafikte görülür.",
  g=lambda y: _grafik(y, "Kerem's drone", ["0", "1", "2", "3", "4", "5", "6"], [0, 20, 40, 40, 40, 10, 0], "height (metres)", 50, 10, xadi="time (minutes)", kay={0: (-34, -34), 1: (-46, -18), 5: (46, -18), 6: (34, -34)})),
3: R({"A": "'Travelled' sözcüğünü çizelgede bulamaz; ilk günde tren yazılıdır.", "B": "Müze gününü deniz günüyle karıştırır; üçüncü günde yüzmüştür.", "C": "Cümlede gün yazmadığı için yanlış sayar; müze ikinci gündedir."}, kurgu="KG7"),
4: R({"A": "Günün son satırını okur; kitap 20.00'dedir.", "B": "Sabah 11.00 satırını okur; soru öğleden sonrayı soruyor.", "D": "Günlüğün ilk satırını okur; kahvaltı 09.00'dadır."},
  ilke="'Three o'clock' öğleden sonra 15.00 demektir ve günlükte bu satır aranır.", veri="Günlük: 15.00 cartoon.", sonuc="Ali saat üçte çizgi film izlemiştir.", kurgu="KG7"),
5: N("KG18", "mutfakta bir saat", "4 ve O2 ile aynı saatli günlük sayfası",
  "Nobody was at home between nine and ten, but the kitchen changed. Selin describes what happened with the help of her two notes.\n\n**Which sentence is probably true?**",
  sec("C", "The cat ate the fish and pushed the glass.", [("The cat slept on the chair for an hour.", "Yalnız dokuzdaki notu okur; onda kedi masadadır."), ("Mum cooked the fish and washed the glass.", "Balığın yok olmasını yemek yapmakla açıklar; evde kimse yoktu."), ("The dog opened the door and took the fish.", "Kendi tahminini ekler; notlarda köpekten söz edilmez.")]),
  "İki not karşılaştırılır; her değişiklik evde bulunan tek canlıyla açıklanır.", "Dokuzda balık tabakta, bardak masada. Onda tabak boş, bardak yerde, kedi masada.", "Balığı yiyen ve bardağı düşüren büyük olasılıkla kedidir.",
  uyaran="kart", gorsel_islev="Mutfağın dokuzdaki ve ondaki hâli yalnız notlarda yazılıdır.",
  g=lambda y: K8.kartlar(y, [("At nine", "elif", "The cat was on the chair. There was a fish on the plate. The glass was on the table."), ("At ten", "elif", "The cat was on the table. The plate was empty. The glass was on the floor.")], sutun=2, etiket=False, boy=36)),
6: R({"A": "İki programın yerini değiştirir; belgesel öğleden sonradır.", "C": "Çizgi filmi doğru bulur ama her sabahki alışkanlığı anlatır.", "D": "'In the morning' ifadesini gecenin geç saatiyle karıştırır; uyku 21.30'dadır."}, kurgu="KG7"),
7: N("KG17", "kaçırılan son otobüs", "8, 13 ve 16 ile aynı 'boşluğa fiil' sorusu",
  "Can tells his friends about Saturday night, but one sentence is missing.\n\n<i>\"We came out of the theatre very late. The last bus left at eleven, and we missed it. ______ We got home at midnight, and my feet hurt!\"</i>\n\n**Which sentence completes Can's story?**",
  sec("D", "There were no taxis, so we walked.", [("The bus was full, so we stood.", "Ayakların acımasını ayakta durmaya bağlar; otobüsü kaçırdılar."), ("The play was long, so we slept.", "Tiyatro ayrıntısına döner; eve nasıl gittiklerini anlatmaz."), ("Dad drove fast, so we got home early.", "Eve gidişi anlatır ama gece yarısı varış ve ayak ağrısıyla çelişir.")]),
  "Eksik cümle, önceki olayın sonucu ve sonraki olayın nedeni olmalıdır.", "Önce: otobüs kaçtı. Sonra: gece yarısı varış ve ağrıyan ayaklar.", "İkisini bağlayan olay eve yürümektir.",
  uyaran="metin"),
8: N("KG7", "dağcının kısa notları", "7, 13 ve 16 ile aynı düzensiz fiil sorusu",
  "A mountain climber wrote only short notes on a stormy day: <i>\"6.00 start. 7.00 storm! Stop. Tent. Hot tea. 10.00 sun. Go!\"</i> In the evening, she told her family about that morning.\n\n**Which sentence did she say?**",
  sec("A", "We waited in the tent because of the storm.", [("We walked for four hours in the storm.", "6.00 ile 10.00 arasını yürüyüş sanır; 'Stop. Tent.' notunu atlar."), ("We started at ten because we got up late.", "10.00'daki 'Go!' sözcüğünü günün başlangıcı sanır."), ("We drank tea and then the storm began.", "Olayların sırasını ters kurar; çay fırtınadan sonradır.")]),
  "Kısa notlar sırası bozulmadan geçmiş zamanlı cümlelere çevrilir.", "7.00 fırtına, dur, çadır, sıcak çay; 10.00 güneş, yola devam.", "Fırtına yüzünden çadırda beklemişlerdir.",
  uyaran="metin"),
9: R({"A": "'But' ile karşıtlık kurar; evde kalmak yağmurun beklenen sonucudur.", "B": "Neden ile sonucun yerini değiştirir; 'because' nedeni getirir.", "C": "İki seçenek arandığını sanır; cümlede olay ve sonucu vardır."},
  ilke="Önce neden, sonra sonuç söyleniyorsa iki cümle 'so' ile bağlanır.", veri="Neden: yağmur yağdı. Sonuç: evde kalıp film izlediler.", sonuc="Boşluğa 'so' gelir.", kurgu="KG17"),
10: R({"A": "'Then' kartıyla başlar; öncesinde bir olay anlatılmamıştır.", "B": "Akşam yemeğini ödevden önce koyar; 'Then' eve gelişi izler.", "D": "'Finally' kartını sona bırakmaz; uykudan sonra yarışma izlenmez."}, kurgu="KG17"),
11: R({"A": "'Helped Grandpa' cümlesini görmez; III de doğrudur.", "C": "'Didn't watch TV at all' cümlesindeki olumsuzluğu kaçırır.", "D": "'Every' sözcüğünü televizyonla eşler; her sabah çay bahçesine gitmiştir."}, kurgu="KG15"),
12: R({"B": "'Every day' ifadesinin alışkanlık bildirdiğini gözden kaçırır.", "C": "Oyuncuyla ilgili cümleyi arar; 'tomorrow' geleceği gösterir.", "D": "'Meeting' sözcüğünü geçmiş sanır; 'now' şimdiki zamanı gösterir."},
  ilke="Geçmiş zaman, fiilin ikinci hâli ve zaman ifadesiyle anlaşılır.", veri="'Met' ve 'two years ago' geçmişi gösterir.", sonuc="Geçmişi anlatan cümle A'dır."),
13: N("KG3", "hafta sonu neredeydim oyunu", "7, 8 ve 16 ile aynı 'boşluğa fiil' sorusu",
  "In the English lesson, students play \"Where was I last Saturday?\". Bilge says: <i>\"I took off my shoes and sat on a big cushion. Everybody was very quiet. I met pirates and a talking parrot! Then I took them home for two weeks.\"</i>\n\n**Where was Bilge last Saturday?**",
  sec("C", "at the library", [("at the cinema", "Korsanlı film düşünür; film eve iki haftalığına götürülmez."), ("at the pet shop", "Konuşan papağanı gerçek sanır; korsanlar açıklanamaz."), ("at the theatre", "Sessiz izleyicileri düşünür; oyun kişileri eve götürülmez.")]),
  "Bütün ipuçlarını birlikte açıklayan yer aranır.", "Sessizlik, minder, korsanlı öykü ve iki haftalık ödünç alma.", "Korsanlar ve papağan ödünç alınan kitaptadır; yer kütüphanedir.",
  uyaran="metin"),
14: R({"A": "Soruyu doğru anlar ama geniş zamanla cevap verir.", "C": "Sinema ayrıntısı aynı olduğu için seçer; gelecek planını anlatır.", "D": "Hafta sonu yerine genel beğenisini söyler."}),
15: R({"A": "Giriş cümlesini gereksiz sanır; geziyi başlatan cümledir.", "B": "Sunucuyla tanışmayı ayrı konu sanır; stüdyodaki olaydır.", "C": "Duygu cümlesini konu dışı sayar; günü değerlendirir."}, kurgu="KG4",
  ilke="Bir olay yazısındaki her cümle aynı konuyu ve aynı günü anlatmalıdır.", veri="(3) her günkü kahvaltı alışkanlığını geniş zamanla anlatır.", sonuc="Stüdyo gezisiyle ilgisi olmayan cümle (3) numaralıdır."),
16: N("KG10", "elektrik kesildi özrü", "7, 8 ve 13 ile aynı 'boşluğa fiil' sorusu",
  "Doruk tells his teacher: <i>\"I didn't finish my homework because the electricity went off at six and we had no light until the morning.\"</i> His sister tells a friend about the same evening.\n\n**Which of his sister's sentences shows that Doruk's story isn't true?**",
  sec("A", "He played a game on TV at eight.", [("He had dinner with candles at seven.", "Mumu özre karşı kanıt sanır; mum elektriğin olmadığını gösterir."), ("He couldn't find his torch at nine.", "Olumsuz cümleyi çelişki sanır; fener karanlıkta aranır."), ("He went to bed early in the dark.", "Erken yatmayı bahane sanır; karanlık, Doruk'un sözüyle uyumludur.")]),
  "Bir öyküyü çürüten bilgi, onun doğru olması durumunda gerçekleşemeyecek bir olaydır.", "Altıdan sonra elektrik yoksa televizyon sekizde çalışmaz.", "Sekizde televizyonda oyun oynaması öyküyle çelişir.",
  uyaran="metin"),
17: R({"B": "Tatil fotoğrafı deyince denizi düşünür; fotoğrafta çimen ve ağaçlar vardır.", "C": "Aile etkinliğini evle ilişkilendirir; fotoğraf açık havadadır.", "D": "Hafta sonu gezisini müze sanır; fotoğrafta park görülür."},
  ilke="Fotoğraftaki yer ve etkinlik, geçmiş zamanlı bir cümleyle anlatılır.", veri="Fotoğrafta park, ağaçlar ve bir yiyecek sepeti görülür.", sonuc="Ailenin parkta piknik yaptığını söyleyen cümle uygundur."),
18: N("KG15", "karlı kasabada kardan adam", "17 ile aynı 'fotoğrafa uygun cümle' işi",
  "Zehra spent four days in a mountain town. She tells her friend: <i>\"In the morning it snowed, and we made a snowman. In the afternoon the sun came out, and our poor snowman became very small!\"</i>\n\n**Which day does Zehra talk about?**",
  sec("B", "Saturday", [("Friday", "Sabahki karı bulur; öğleden sonra da kar yağdığını atlar."), ("Sunday", "Güneş ile karın sırasını ters okur."), ("Monday", "Öğleden sonraki güneşi bulur; sabah yağmur yağmıştır.")]),
  "Anlatılan günün hem sabahı hem öğleden sonrası tabloyla eşleşmelidir.", "Saturday: sabah snowy, öğleden sonra sunny.", "İki bilgiye birden uyan gün cumartesidir.",
  uyaran="tablo", gorsel_islev="Dört günün hava durumu yalnız tablodadır.",
  g=lambda y: K8.tablo(y, "THE WEATHER · FRIDAY TO MONDAY", ["Day", "Morning", "Afternoon"], [["Friday", "snowy", "snowy"], ["Saturday", "snowy", "sunny"], ["Sunday", "sunny", "snowy"], ["Monday", "rainy", "sunny"]], renk="mavi", H=780)),
19: R(s=sec("A", "It was in May. My friends came to my house, and we ate cake and played games.", [("It is in May. My friends always come to my house, and we eat cake and play games.", "Aynı bilgileri verir ama her yılki alışkanlığı anlatır."), ("It is next May. My friends are going to come to my house and we are going to eat cake.", "Doğum günü planını anlatır; soru geçen yılı soruyor."), ("I love birthdays. My friends give me presents, and I like eating cake and playing games.", "Konuyu doğru bulur ama belirli bir günü anlatmaz, beğeni bildirir.")]), kurgu="KG8",
  ilke="'Last birthday' geçmişteki belirli bir gündür; cevap baştan sona geçmiş zamanla anlatılır.", veri="'Was', 'came', 'ate', 'played': bütün fiiller geçmiş zamandadır.", sonuc="Geçen doğum gününü anlatan cevap A'dır."),
20: N("KG7", "okul koşusu", "Haftalık televizyon süresi grafiği; L1 biriminde de var",
  "Yağız ran in the school race last Friday. There were ten runners and four laps. The table shows his place after each lap.\n\n**How can Yağız describe his race?**",
  sec("C", "I started slowly, but I won the race.", [("I was first in all four laps of the race.", "Yalnız son satırı okur ve bütün turlara geneller."), ("I started very well, but I finished eighth.", "Tabloyu aşağıdan yukarı okur; başlangıçta sekizincidir."), ("I was third in lap two and stayed there.", "Orta satırlarda durur; son turda birinciliğe çıkmıştır.")]),
  "Tablodaki sıra numarası küçüldükçe koşucu öne geçer.", "1. tur 8., 2. tur 5., 3. tur 3., 4. tur 1.", "Arkadan başlamış ama yarışı kazanmıştır.",
  uyaran="tablo", gorsel_islev="Her turdaki sıra yalnız tablodadır.",
  g=lambda y: F.tablo(y, "SCHOOL RACE · Yağız", ["Lap", "His place"], [["1", "8th"], ["2", "5th"], ["3", "3rd"], ["4 (finish)", "1st"]], renk="#B23A48", boy=42)),
}
O = {
1: dict(karar="yenile", kurgu="KG18", baglam_alani="sınıfın bahçe projesi", neden="T1, T2, T3 ile aynı tatil zaman çizelgesi", uyaran="tablo",
  kok="Class 7-A changed the empty place behind their school. The table shows the place before and after their project.",
  parts=[("Write three sentences about what the students did.", "They cleaned the rubbish. They planted tomatoes. They made two bird houses.", 6, (4, "İki doğru geçmiş zaman cümlesi 4, bir doğru cümle 2 puan alır.")),
  ("Describe the first day when birds came. Write one sentence about the students' feelings and a reason.", "They were very happy because the birds used the houses that they made.", 4, (2, "Duyguyu yazıp nedenini tablodaki bir değişikliğe bağlamayan cevap 2 puan alır."))],
  gorsel_islev="Yerin önceki ve sonraki hâli yalnız tablodadır; yapılan işler farktan çıkarılır.",
  g=lambda y: F.tablo(y, "BEHIND OUR SCHOOL", ["In March", "In June"], [["rubbish everywhere", "clean ground"], ["no plants", "thirty tomato plants"], ["no birds", "two bird houses, a lot of birds"], ["an old broken bench", "a blue bench"]], renk="#3C7D5A", boy=40)),
2: dict(karar="onar", kurgu="KG17", parts=[
  ("Write what Emre did. Use \"first\", \"then\", \"after that\" and \"finally\".", "First, he had breakfast. Then, he cleaned his room. After that, he visited his grandma. Finally, he watched a quiz show.", 6, (3, "Olayları doğru yazıp sıralama sözcüklerini kullanmayan ya da fiilleri geçmişe çevirmeyen cevap 3 puan alır.")),
  ("Emre's grandma tells a neighbour about his visit. Write two sentences for her.", "My grandson visited me on Sunday. We drank tea and talked.", 4, (2, "Bir uygun cümle yazan ya da olayı Emre'nin ağzından anlatan cevap 2 puan alır."))]),
3: dict(karar="yenile", kurgu="KG4", baglam_alani="hatalı sinema anısı", neden="Parantezdeki fiili geçmişe çevirme alıştırması",
  kok="Selin wrote about last Friday, but she wrote it too fast.\n<i>\"Last Friday, I <u>go</u> to the cinema with my cousin. We <u>buyed</u> a big box of popcorn. The film started at six. We arrived at half past five, so we missed the beginning. But we liked the end!\"</i>",
  parts=[("Correct the two underlined verbs.", "go: went. buyed: bought.", 4, (2, "İki fiilden yalnız birini doğru düzelten cevap 2 puan alır.")),
  ("One sentence isn't logical. Write it correctly and explain the problem.", "We arrived at half past six, so we missed the beginning. Half past five is before six, so they couldn't miss it.", 4, (2, "Yanlış cümleyi gösterip saatle açıklamayan ya da düzeltmeyen cevap 2 puan alır.")),
  ("Write one more sentence for the end of the story.", "After the film, we walked home and talked about it.", 2, (1, "Konuya uygun ama fiili geçmiş zamanda olmayan cümle 1 puan alır."))]),
4: dict(karar="onar", kurgu="KG3", parts=[
  ("Write two sentences about what Ece's family did.", "They walked in the forest. They had a picnic.", 6, (3, "Yalnız bir fotoğrafı geçmiş zamanla doğru anlatan cevap 3 puan alır.")),
  ("Imagine one more photo from the same day. Write a sentence about it and tell where it is in the album.", "They came home by car in the evening. It is the last photo.", 4, (2, "Uygun bir cümle yazıp fotoğrafın yerini belirtmeyen cevap 2 puan alır."))]),
5: dict(karar="onar", kurgu="KG8", parts=[
  ("Write 4–5 sentences about your day: when it was, what you did and how you felt.", "Last year, I went to a TV studio with my class. We saw the cameras and met a presenter. We also watched a live show. I felt very excited.", 7, (4, "Olayı anlatıp zamanı ya da duyguyu yazmayan metin 4 puan alır.")),
  ("Write a title for your story and explain your choice.", "\"Three, Two, One… Live!\" because the presenter said these words.", 3, (1, "Yalnız başlık yazıp seçimini açıklamayan cevap 1 puan alır."))]),
}
