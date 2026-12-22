# İngilizce 5 · Tema 3 · Dil Bilgisi ve Sesletim
KN = {"KG1": "Karşılaştırma", "KG2": "Değişen ve değişmeyen", "KG3": "Çıkarım", "KG4": "Hatayı bulma", "KG5": "Koşul değişince", "KG6": "Sonuçtan başa", "KG7": "Temsil değiştirme",
      "KG8": "Ölçütlere göre karar", "KG9": "Gerekli bilgi", "KG10": "Çürüten örnek", "KG13": "Sınır koşulu", "KG14": "Kuralı uygulama", "KG15": "İki kaynağı birleştirme", "KG17": "Neden-sonuç", "KG18": "Kanıt seçme"}
def yen(kurgu, alan, neden, kok, s, ilke, veri, sonuc, g=None, uyaran="metin", islev=None, **k):
    d = dict(karar="yenile", kurgu=kurgu, baglam_alani=alan, beceri=alan, tip=KN[kurgu], neden=neden, kok=kok, **s, ilke=ilke, veri=veri, sonuc=sonuc, uyaran=uyaran, baglam=True, kok_tipi="olumlu",
             belge=None, tablo=None, secenek_sutun=None, uzun_sikli=max(len(x) for x in s["secenekler"]) > 60)
    if g: d.update(g=g, gorsel_islev=islev)
    else: d["gorsel"] = None
    d.update(k); return d
def onar(harf, a, b, c, **k): return dict(karar="onar", celdiriciler=dict(zip([h for h in "ABCD" if h != harf], (a, b, c))), **k)
BT = [2, 3, 5, 8, 10, 14, 15, 16, 17, 18]
BO = [3, 5]
T = {
1: yen("KG14", "kukla atölyesi", "cevap karttaki 'two pigtails' satırından okunuyordu; süs görsel",
  "Kerem makes a puppet for the school theatre. Its name is Bobo. Ms. Kaya gives him two model sentences:\n\n<i>\"Lulu <b>has got</b> a small nose. Lulu <b>has got</b> long arms.\"</i>\n\nKerem writes about Bobo in the same way.\n\n**Which sentence is correct for Bobo?**",
  sec("C", "Bobo has got short legs.", [
    ("Bobo have got green hair.", "Bilgi doğru ama tekil 'Bobo' ile 'have' kullanır."),
    ("Bobo is got blue eyes.", "Bilgi doğru ama 'got' önüne 'is' getirir."),
    ("Bobo has got long arms.", "Lulu'nun model cümlesini Bobo'nun kartına bakmadan kopyalar.")]),
  "Tekil bir kişi ya da varlık anlatılırken 'has got' kullanılır; bilgi de karta uymalıdır.", "Kart: yeşil saç, mavi göz, kısa kol, kısa bacak. Yalnız C hem 'has got' ile kurulmuş hem doğrudur.", "Doğru cümle 'Bobo has got short legs.' cümlesidir.",
  lambda y: K8.tablo(y, "PUPPET CARD · Bobo", ["Body part", "Bobo"], [["hair", "green"], ["eyes", "blue"], ["arms", "short"], ["legs", "short"]], renk="turuncu", H=760), "tablo", "Bobo'nun özellikleri yalnız karttadır."),
4: yen("KG2", "hemşire ve düğün", "12 ile aynı 'fotoğrafı betimle' işi",
  "Sevgi is a nurse. She wears a blue uniform at work from Monday to Friday. Today is Saturday, and she sends this message to her friend.\n\n**Which sentence is correct for Sevgi now?**",
  sec("A", "She is wearing a green dress.", [
    ("She is wearing a blue uniform.", "Hafta içi giydiği formayı şu anki giysisi sanır."),
    ("She wears a green dress every day.", "Yalnız bugün giydiği elbiseyi her günkü alışkanlık yapar."),
    ("She are wearing a green dress.", "Bilgiyi doğru bulur ama 'she' ile 'are' kullanır.")]),
  "Şu anda olan için 'is wearing', her zaman yapılan için 'wears' kullanılır.", "Mesaj: 'I'm at a wedding now. My dress is green.' Forma yalnız iş günlerinde giyilir.", "Sevgi şu anda yeşil elbise giyiyor.",
  lambda y: K8.telefon(y, "Sevgi", [("sol", "Hi Derya! I'm at a wedding now. My dress is green. I love it!", "19:20"), ("sag", "Great! Send me a photo, please.", "19:22")], avatar_ad="ogrt_k"), "belge", "Sevgi'nin bugün nerede olduğu ve ne giydiği yalnız mesajdadır."),
6: onar("B", "Cümleye fiille başlar; özneyi (Ali) ikinci sıraya koyar.", "'Gets up' sözcüklerini ters sıralar, 'up gets' yazar.", "Zaman ifadesini 'gets' ile 'up' arasına koyar."),
7: onar("C", "Resimde Ece yemek yiyor; cümledeki 'teeth' sözcüğüne bakmaz.", "Resimde Ece uyuyor; gece mesajı olduğu için uyku resmini seçer.", "Resimde Ece bisiklet sürüyor; 'brushing' sözcüğünü 'biking' ile karıştırır."),
9: yen("KG10", "kuralı bozan fiil", "12 ile aynı 'fotoğrafı betimle' işi; dört öğrenci yorumu kalıbı",
  "Can writes a rule in his notebook:\n\n<i>\"With he, she and it, I add only the letter <b>-s</b> to the verb.\"</i>\n\nMs. Kaya says, \"Your rule is good, but it isn't correct for every verb.\" Then she writes a sentence.\n\n**Which sentence does Ms. Kaya write?**",
  sec("A", "My brother washes his face.", [
    ("My brother gets up at seven.", "'Get' fiiline yalnız -s eklenir; bu cümle kuralı destekler."),
    ("My brother wears black shoes.", "'Wear' fiiline yalnız -s eklenir; cümle kurala uyar."),
    ("My brother drinks cold milk.", "'Drink' fiiline yalnız -s eklenir; istisna değildir.")]),
  "Sonu -sh, -ch, -s, -x olan fiillere -es eklenir.", "gets, wears, drinks: yalnız -s. wash → washes: -es.", "Can'ın kuralına uymayan örnek 'washes' geçen cümledir."),
11: yen("KG5", "ikiz kardeş tanıtımı", "O3 ile aynı e-postadaki hata; yalnız 'get/gets' ezberi",
  "Defne and Deniz are twins. Defne writes about herself for the school board. Her brother Deniz has got the same eyes and the same routine. Defne wants to write about <b>him</b>.\n\n**Which text should Defne write about Deniz?**",
  sec("B", "He gets up at seven. He has got brown eyes.", [
    ("He gets up at seven. He have got brown eyes.", "'Gets' yapısını kurar ama 'have got'u değiştirmeyi unutur."),
    ("He get up at seven. He has got brown eyes.", "'Has got'u doğru yazar, 'get' fiiline -s eklemez."),
    ("She gets up at seven. She has got brown eyes.", "Fiilleri doğru yazar ama erkek kardeş için 'she' kullanır.")]),
  "'I' yerine 'he' gelince fiil -s alır, 'have got' da 'has got' olur.", "I get up → He gets up. I have got → He has got.", "İki değişikliği de yapan metin B'dir.",
  lambda y: F.belge(y, "ABOUT ME", "My name is Defne.\nI get up at seven.\nI have got brown eyes.", avatar_ad="defne", boy=44), "belge", "Değiştirilecek cümleler yalnız Defne'nin yazısındadır."),
12: onar("A", "'Defne have got' yazar; tekil özneyle 'has got' kullanılacağını atlar.", "Dil bilgisi doğrudur ama saç, kazak ve etek fotoğrafa uymaz.", "'She are wearing' yazar; 'she' ile 'is' kullanılacağını atlar."),
13: yen("KG6", "yüzücüyle röportaj", "tek boşluklu mesaj; birimde üç kez var",
  "Yusuf interviews a young swimmer for the school TV. The answers are on the screen, but one question is missing.\n\n**What is the missing question?**",
  sec("D", "What time do you get up?", [
    ("What time does you get up?", "Doğru soru sözcüğünü bulur ama 'you' ile 'does' kullanır."),
    ("What time are you get up?", "Geniş zaman sorusunda 'do' yerine 'are' kullanır."),
    ("What time you get up?", "Yardımcı fiili atlar, düz cümle sırası kurar.")]),
  "Cevap saat bildirdiği için soru 'What time' ile başlar; 'you' ile 'do' kullanılır.", "Cevap: 'At five o'clock. It's very early!' Dizilim: What time + do + you + get up.", "Eksik soru 'What time do you get up?' olmalıdır.",
  lambda y: K8.ekran(y, "SCHOOL TV · A Young Swimmer", [("Yusuf", "_________________________ ?"), ("Swimmer", "At five o'clock. It's very early!"), ("Yusuf", "Do you have breakfast first?"), ("Swimmer", "Yes, I do. I eat eggs and bread.")], H=900), "belge", "Sorunun cevabı yalnız ekrandadır."),
19: onar("C", "'Hair' sözcüğündeki /eə/ sesini 'eye' ile aynı sanır.", "'Ear' ve 'eye' benzer yazıldığı için ikisini aynı okur.", "'Leg' sözcüğündeki kısa /e/ sesini /aɪ/ ile karıştırır.",
  ilke="Yazıma değil, sözcük söylenince duyulan ünlü sese bakılır.", veri="eye /aɪ/, nine /naɪn/, hair /heə/, ear /ɪə/, leg /leg/.", sonuc="'eye' ile aynı ünlü sesi taşıyan sözcük 'nine'dır."),
20: yen("KG7", "alışveriş merkezi anonsu", "2 ve O2 ile aynı saatli rutin şeridi",
  "A little girl can't find her family in a shopping centre. The information desk writes about her on the screen. The short form <b>'s</b> means \"is\" or \"has\".\n\n**Which is the correct long form of 's in sentences 1–4?**",
  sec("C", "has – is – is – has", [
    ("is – is – is – is", "Kısa biçim 's'nin her zaman 'is' olduğunu sanır."),
    ("has – has – is – has", "'She's wearing' yapısında 's'yi 'has' diye açar."),
    ("is – has – has – is", "'got' önündeki 's'yi 'is', '-ing' önündekini 'has' sanır.")]),
  "'s'den sonra 'got' gelirse 'has', '-ing' ya da yaş gelirse 'is' diye açılır.", "1 has got, 2 is wearing, 3 is five, 4 has got.", "Doğru sıra has – is – is – has'tır.",
  lambda y: K8.ekran(y, "CAN YOU HELP THIS GIRL?", [("1", "She's got short brown hair."), ("2", "She's wearing a red skirt."), ("3", "She's five years old."), ("4", "She's got a small yellow bag.")], tur="kiosk", H=900), "belge", "Dört cümle yalnız bilgi ekranındadır."),
}
O = {
1: dict(karar="onar", kurgu="KG14", parts=[
  ("Complete the sentence with one word: Ece ______ got two pigtails.", "has", 2, None),
  ("Write two sentences about Ece. Use 'has got' and 'is wearing'.", "She has got brown hair. She is wearing a pink dress.", 4, (2, "'has got' ya da 'is wearing' ile kurulan cümlelerden yalnız biri doğru ve resme uygunsa 2 puan.")),
  ("Your friend says, \"Ece have got long hair.\" Explain the grammar mistake in this sentence. You can write in Turkish.", "Ece = she olduğu için 'have' değil 'has' kullanılır: Ece has got long hair.", 4, (2, "Yalnız doğru cümleyi yazıp öznenin tekil olduğunu açıklamayan cevap 2 puan alır."))]),
2: dict(karar="onar", kurgu="KG7", parts=[
  ("Write two sentences about Mum's day. Use the times on the timeline.", "She gets up at six o'clock. She goes to work at eight o'clock.", 4, (2, "Tek doğru cümle ya da saatleri doğru, fiilleri -s eksik iki cümle (\"She get up at six\") 2 puan alır.")),
  ("Compare your day with Mum's day. Write one sentence with 'but'.", "Mum gets up at six, but I get up at seven.", 4, (2, "Kendi saatini doğru yazıp annenin saatiyle 'but' kullanarak bağlamayan cevap 2 puan alır."))]),
4: dict(karar="onar", kurgu="KG14", parts=[
  ("Write the three words that rhyme with 'hair'.", "chair, bear, pear", 3, (2, "Üç sözcükten ikisi doğruysa 2, yalnız biri doğruysa 1 puan; 'hat' yazılırsa o sözcük sayılmaz.")),
  ("Write the stressed part of these words in capital letters: trousers, jumper, umbrella.", "TROUsers, JUMper, umBRELla", 3, (2, "Üç vurgudan ikisi doğruysa 2, yalnız biri doğruysa 1 puan.")),
  ("Kerem says, \"'Bear' and 'ear' rhyme because they end with the same letters.\" Is he right? Explain. You can write in Turkish.", "No. Yazımları benzer ama sesleri farklıdır: bear /beə/, ear /ɪə/.", 4, (1, "\"No\" yazıp sesin yazımdan farklı olduğunu belirtmeyen cevap 1 puan alır."))]),
}
