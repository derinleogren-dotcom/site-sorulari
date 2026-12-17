# T.4.3.1 Noktalama işaretlerine dikkat ederek sesli ve sessiz okur · 4. sınıf Türkçe · 50 test (4 şık) + 15 OYSS
from tr4o import *
K = 'T.4.3.1'
o2 = B5 + 'T.O.5.2/T5_O2_'; o3 = B5 + 'T.O.5.3/T5_O3_'
DUR, TON, SESLI, SESSIZ, DURUS = o2 + 'V05.png', o2 + 'V03.png', o3 + 'V01.png', o3 + 'V02.png', o2 + 'V01.png'
if '--ciz' in sys.argv:
    ciz(gd(K, 'V01'), [('baslik', 'Bahçedeki Misafir'), ('p', 'Ece pencereden bahçeye baktı. Çitin dibinde küçük, gri bir kedi titriyordu.'),
        ('p', '– Anne, çabuk gel! Kedi çok üşüyor, dedi.'), ('p', 'Annesi koşarak geldi:'), ('p', '– Ona bir battaniye ve biraz süt götürelim mi?'),
        ('p', 'Ece sevinçle başını salladı. Kedi sütünü içti, battaniyeye kıvrıldı ve uyudu...')], 'kitap')
    ciz(gd(K, 'V02'), [('baslik', 'Aynı Kelimeler, Farklı İşaretler', 44), ('kartlar', ['Yarın pikniğe gidiyoruz.', 'Yarın pikniğe gidiyor muyuz?', 'Yarın pikniğe gidiyoruz!', 'Yarın pikniğe gidiyoruz...'], 2, 38, ['1', '2', '3', '4'])], 'mavi')
    ciz(gd(K, 'V03'), [('baslik', 'Noktalama Kartları', 44), ('kartlar', ['**.**', '**,**', '**?**', '**!**', '**:**', '**...**'], 3, 70, ['1', '2', '3', '4', '5', '6'])], 'yesil')
    ciz(gd(K, 'V04'), [('baslik', 'KİTAP ŞENLİĞİ', 60), ('orta', 'Sevgili öğrenciler, cuma günü okul bahçesinde kitap şenliği var!'),
        ('p', 'Yanınızda getirmeniz gerekenler: bir kitap, bir kalem ve bir defter.'), ('p', 'Şenlikte neler mi olacak? Masal saati, kitap değişimi ve yazarla söyleşi.'),
        ('orta', '**Hepinizi bekliyoruz!**')], 'afis')
    ciz(gd(K, 'V05'), [('baslik', 'Yusuf’un Sesli Okuması', 44), ('p', '**Metin:** Kerem okuldan geldi, çantasını bıraktı ve mutfağa koştu. Masada ne vardı? Annesinin yaptığı sıcak börek!'),
        ('cizgi',), ('p', '**Yusuf’un okuyuşu** ( / işaretleri Yusuf’un durduğu yerlerdir):'),
        ('p', 'Kerem okuldan / geldi çantasını bıraktı ve / mutfağa koştu masada ne / vardı annesinin yaptığı sıcak börek.', 'sans', 38, '#B03A2E')], 'beyaz')
    ciz(gd(K, 'V06'), [('baslik', 'Sesli Okuma Kontrol Listesi', 44), ('tablo', ['Davranış', 'Ece', 'Kerem'], [
        ['Noktada durdum, sesimi alçalttım.', '✔', '✔'], ['Virgülde kısa durdum.', '✔', '✘'], ['Soru cümlesini soru tonuyla okudum.', '✘', '✔'],
        ['Ünlem cümlesinde duyguyu sesime yansıttım.', '✔', '✘'], ['Konuşma çizgisinden sonra kişinin ağzından okudum.', '✔', '✔']], 32, [3, 1, 1])], 'beyaz')
    ciz(gd(K, 'V07'), [('baslik', '“Kar Tatili” Öyküsündeki Noktalama İşaretleri', 40), ('cubuk', [('Nokta', 12), ('Virgül', 9), ('Soru işareti', 5), ('Ünlem', 3)], 'İşaret sayısı', 14, 2)], 'beyaz')
    ciz(gd(K, 'V08'), [('baslik', 'Mesajlar', 40), ('mesaj', [('Ayşe', 'babacığım yarın okulda gösterimiz var gelebilir misin', False),
        ('Babası', 'Tabii ki geleceğim, kızım!', True), ('Ayşe', 'Çok sevindim. Saat ondan önce orada ol, olur mu?', False)])], 'ekran')
    ciz(gd(K, 'V09'), [('baslik', 'Çalışkan Arılar'), ('p', 'Arılar çiçeklerden nektar toplar. Bu nektarı kovanlarına taşır, peteklere koyar ve bala dönüştürür. Bir kavanoz bal için arılar binlerce çiçeği dolaşır. Peki, arılar olmasaydı sofralarımızda bal olur muydu?')], 'yesil')
    sys.exit()
M1 = "Görseldeki metni okuyunuz.<br>"
T = [
# --- V01 metin
Q('K2', 'k', M1 + "Metinde heyecanla, sesi yükselterek okunması gereken cümle hangisidir?", 'Anne, çabuk gel!',
  'Annesi koşarak geldi.|Nokta ile biten bildirme cümlesidir, sakin okunur.;;Ece sevinçle başını salladı.|Nokta ile biten bildirme cümlesidir.;;Ece pencereden bahçeye baktı.|Nokta ile biten bildirme cümlesidir.',
  'Ünlem işareti heyecan ve seslenme bildirir; “Anne, çabuk gel!” cümlesi heyecanla okunur.', g='V01'),
Q('K8', 'o', M1 + "Metindeki “Ona bir battaniye ve biraz süt götürelim mi?” cümlesini okurken sesimiz cümlenin sonunda ne olmalıdır?", 'Soru sorar gibi yükselmeli',
  'Hiç değişmemeli|Soru işareti soru tonu ister.;;Alçalıp kesilmeli|Bu, nokta ile biten cümlenin okunuşudur.;;Bağırır gibi çok yükselmeli|Soru cümlesi bağırarak okunmaz.',
  'Soru işaretiyle biten cümleyi soru tonuyla, sonunda sesi yükselterek okuruz.', g='V01'),
Q('K3', 'z', M1 + "Metindeki konuşma çizgileri (–) ile ilgili söylenenlerden hangisi <u>yanlıştır</u>?", 'Konuşma çizgisini görünce okumayı bitiririz.',
  'Konuşma çizgisi bir kişinin konuşmaya başladığını gösterir.|Bu doğru bir bilgidir.;;Çizgiden sonraki sözleri konuşan kişinin duygusuyla okuruz.|Bu doğru bir bilgidir.;;Metinde iki yerde konuşma çizgisi kullanılmıştır.|Metinde iki konuşma çizgisi vardır; bu doğrudur.',
  'Konuşma çizgisi okumayı bitirmeyi değil, bir kişinin konuşmasının başladığını gösterir.', g='V01'),
# --- V02 dört kart
Q('K6', 'k', "Görseldeki dört kartta aynı kelimeler farklı işaretlerle yazılmıştır.<br>Kartları okunuşlarıyla eşleştiriniz.<br>a. Soru sorar gibi<br>b. Sevinçle, heyecanla<br>c. Sözü yarım bırakır gibi<br>Hangi eşleştirme doğrudur?",
  '2-a, 3-b, 4-c', '2-b, 3-a, 4-c|2. kart soru işaretiyle biter, soru tonuyla okunur.;;2-a, 3-c, 4-b|3. kart ünlemle biter, heyecanla okunur.;;2-c, 3-b, 4-a|4. kart üç noktayla biter, söz yarım kalır gibi okunur.',
  'Soru işareti soru tonu, ünlem heyecan, üç nokta yarım kalan söz anlamı verir.', g='V02'),
Q('K2', 'o', "Görseldeki kartları inceleyiniz.<br>Annesi Ece’ye pikniğe gidip gitmeyeceklerini bilmediğini söyledi. Ece öğrenmek için hangi kartı okumalıdır?", '2',
  '1|Bu kart bilgi verir, soru sormaz.;;3|Bu kart sevinç bildirir.;;4|Bu kart sözü yarım bırakır.', 'Bir şeyi öğrenmek için soru cümlesi kurarız; soru işaretli kart 2. karttır.', g='V02'),
Q('K13', 'z', "Görseldeki kartları inceleyiniz.<br>Kerem: “1. ve 3. kartları aynı tonla okumalıyız çünkü kelimeleri aynıdır.”<br>Ayşe: “1. kartı sakin, 3. kartı sevinçle okumalıyız çünkü işaretleri farklıdır.”<br>Kimin görüşü doğrudur?",
  'Yalnız Ayşe', 'Yalnız Kerem|Kelimeler aynı olsa da işaret farklı olduğu için ton değişir.;;İkisi de|Kerem’in görüşü yanlıştır.;;Hiçbiri|Ayşe’nin görüşü doğrudur.',
  'Okuma tonunu kelimeler değil, cümle sonundaki işaret belirler.', g='V02'),
# --- V03 kartlar
Q('K2', 'k', "Görseldeki noktalama kartlarını inceleyiniz.<br>Sesli okurken kısa bir süre durup hemen devam etmemizi sağlayan işaret hangi karttadır?", '2',
  '1|Noktada cümle biter, daha uzun dururuz.;;3|Soru işareti soru tonu ister.;;5|İki noktadan sonra açıklama ya da konuşma gelir.', 'Virgül kısa durak işaretidir.', g='V03'),
Q('K6', 'o', "Görseldeki kartları inceleyiniz.<br>Hangi kartlar cümlenin sonunda kullanılıp okurken cümlenin bittiğini bize gösterebilir?", '1, 3 ve 4',
  '1, 2 ve 5|Virgül ve iki nokta cümleyi bitirmez.;;2, 3 ve 6|Virgül cümleyi bitirmez.;;3, 5 ve 6|İki nokta cümleyi bitirmez.', 'Nokta, soru işareti ve ünlem cümle sonunda kullanılır.', g='V03'),
Q('K10', 'z', "Görseldeki kartları inceleyiniz.<br>Ece kartları şöyle açıkladı:<br>1. kart: Cümle bitince dururuz.<br>3. kart: Soru sorar gibi okuruz.<br>5. kart: Bu işareti görünce okumayı bitiririz.<br>6. kart: Söz yarım kalmış gibi okuruz.<br>Ece hangi kartı yanlış açıklamıştır?", '5',
  '1|Noktada cümle biter; açıklama doğrudur.;;3|Soru işareti soru tonu ister; doğrudur.;;6|Üç nokta yarım kalan söz anlamı verir; doğrudur.', 'İki noktadan sonra açıklama, örnek ya da konuşma gelir; okuma bitmez.', g='V03'),
# --- V04 afiş
Q('K2', 'k', "Görseldeki afişi okuyunuz.<br>Afişteki “Yanınızda getirmeniz gerekenler:” ifadesinden sonra ne gelmiştir?", 'Getirilecek eşyaların sıralanması',
  'Bir soru cümlesi|İki noktadan sonra eşyalar sıralanmıştır.;;Şenliğin günü|Gün ilk cümlede geçer.;;Bir kişinin konuşması|Afişte konuşma yoktur.', 'İki nokta, kendisinden sonra açıklama ya da örnek geleceğini gösterir.', g='V04'),
Q('K9', 'o', "Görseldeki afişi okuyunuz.<br>Afişle ilgili yargıları doğru (D) ya da yanlış (Y) olarak işaretleyiniz.<br>• “bir kitap, bir kalem ve bir defter” bölümünde virgül eşyaları birbirinden ayırmıştır.<br>• “Şenlikte neler mi olacak?” cümlesi soru tonuyla okunur.<br>• “Hepinizi bekliyoruz!” cümlesi sakin ve alçak sesle okunur.<br>Doğru sıralama hangisidir?",
  'D, D, Y', 'D, Y, Y|İkinci yargı doğrudur; soru işareti vardır.;;Y, D, D|Virgül eşyaları ayırır; ünlemli cümle coşkuyla okunur.;;D, D, D|Ünlemli cümle sakin okunmaz.', 'Virgül sıralanan kelimeleri ayırır; soru işareti soru tonu, ünlem coşku ister.', g='V04'),
Q('US', 'z', "Görseldeki afişi okuyunuz.<br>Okul radyosunda bu afişi sesli okuyacak bir öğrencinin yapması gereken en uygun davranış hangisidir?",
  'Başlığı ve son cümleyi coşkuyla, soru cümlesini soru tonuyla, virgüllerde kısa durarak okumak',
  'Bütün cümleleri aynı tonla, hiç durmadan hızlıca okuyup bitirmek|Noktalama işaretlerine uyulmamıştır.;;Yalnızca başlığı okuyup geri kalan bölümü sessizce gözden geçirmek|Afişin tamamı sesli okunmalıdır.;;Soru cümlesini bildirme cümlesi gibi alçalan sesle okuyup virgülleri atlamak|Soru tonu ve virgüldeki durak atlanmıştır.',
  'Sesli okumada her işaretin istediği tona ve durağa uyulur.', g='V04'),
# --- V05 Yusuf
Q('K10', 'k', "Görselde bir metin ve Yusuf’un bu metni nasıl okuduğu verilmiştir.<br>Yusuf’un okumasındaki hata nedir?", 'Noktalama işaretlerine uymadan, yanlış yerlerde durması',
  'Çok yavaş okuması|Görselde okuma hızıyla ilgili bilgi yoktur.;;Kelimeleri yanlış söylemesi|Kelimeler doğru yazılmıştır, sorun duraklardadır.;;Metni sessiz okuması|Yusuf sesli okumuştur.',
  'Yusuf virgül ve noktada durmamış, cümle ortasında durmuştur.', g='V05'),
Q('K8', 'o', "Görseldeki metni ve Yusuf’un okuyuşunu karşılaştırınız.<br>Yusuf “geldi” kelimesinden sonra virgüle dikkat etseydi ne yapardı?", 'Kısa bir süre durup sonra devam ederdi',
  'Sesini yükseltip soru sorardı|Bu, soru işaretinin okunuşudur.;;Okumayı bitirirdi|Virgül okumayı bitirmez.;;Hiç durmadan okumayı sürdürürdü|Virgül kısa bir durak ister.', 'Virgülde kısa durulur.', g='V05'),
Q('BG', 'z', "Görseldeki metni ve Yusuf’un okuyuşunu karşılaştırınız.<br>Yusuf “Annesinin yaptığı sıcak börek” bölümünü nokta varmış gibi düz bir sesle okumuştur. Metinde bu bölümün sonunda hangi işaret vardır ve nasıl okunmalıdır?",
  'Ünlem; sevinç ve şaşkınlıkla', 'Nokta; düz ve sakin bir sesle|Metinde bu bölüm ünlemle biter.;;Soru işareti; soru tonuyla|Soru işareti bir önceki cümlenin sonundadır.;;Virgül; kısa durarak|Bu bölümün sonunda virgül yoktur.',
  'Metinde “sıcak börek!” ünlemle biter; Kerem’in sevincini ve şaşkınlığını yansıtarak okunur.', g='V05'),
# --- V06 kontrol listesi
Q('GR', 'k', "Görseldeki kontrol listesini inceleyiniz.<br>Kerem hangi davranışı yapmamıştır?", 'Virgülde kısa durmak',
  'Noktada durmak|Kerem bunu yapmıştır.;;Soru cümlesini soru tonuyla okumak|Kerem bunu yapmıştır.;;Konuşma çizgisinden sonra kişinin ağzından okumak|Kerem bunu yapmıştır.', 'Kerem’in satırında virgül ve ünlem davranışları çarpı ile işaretlenmiştir.', g='V06'),
Q('GR', 'o', "Görseldeki kontrol listesini inceleyiniz.<br>Ece ile Kerem’in ikisinin de yapamadığı bir davranış var mıdır?", 'Hayır, her davranışı en az biri yapmıştır.',
  'Evet, ikisi de virgülde durmamıştır.|Ece virgülde durmuştur.;;Evet, ikisi de soru tonunu kullanmamıştır.|Kerem soru tonunu kullanmıştır.;;Evet, ikisi de ünlemde duyguyu yansıtmamıştır.|Ece ünlemde duyguyu yansıtmıştır.', 'Her satırda en az bir onay işareti vardır.', g='V06'),
Q('T3k', 'z', "Görseldeki kontrol listesini inceleyiniz.<br>Öğretmen Kerem’e hangi cümleyi okuyarak çalışmasını önerirse Kerem’in eksiklerini en iyi giderir?", 'Eyvah, yağmur başladı, şemsiye, mont ve bot almadım!',
  'Bugün hava çok güzel.|Bu cümlede virgül ve ünlem yoktur.;;Yarın sinemaya gidecek misin?|Kerem soru tonunu zaten başarmıştır.;;Kitabımı masaya bıraktım.|Bu cümlede virgül ve ünlem yoktur.',
  'Kerem’in eksikleri virgül ve ünlemdir; ikisini birlikte içeren cümle en iyi çalışmadır.', g='V06'),
# --- V07 grafik
Q('GR', 'k', "Görseldeki grafiği inceleyiniz.<br>“Kar Tatili” öyküsünde soru tonuyla okunacak kaç cümle vardır?", '5',
  '3|3, ünlem sayısıdır.;;9|9, virgül sayısıdır.;;12|12, nokta sayısıdır.', 'Soru tonu soru işaretiyle biten cümlelerde kullanılır; grafikte 5 soru işareti vardır.', g='V07'),
Q('K7', 'o', "Görseldeki grafiği inceleyiniz.<br>Öyküdeki işaretler en çok kullanılandan en az kullanılana doğru nasıl sıralanır?", 'nokta, virgül, soru işareti, ünlem',
  'virgül, nokta, ünlem, soru işareti|Nokta virgülden çok kullanılmıştır.;;nokta, soru işareti, virgül, ünlem|Virgül soru işaretinden çok kullanılmıştır.;;ünlem, soru işareti, virgül, nokta|Bu, en azdan en çoğa sıralamadır.', 'Grafiğe göre 12 > 9 > 5 > 3.', g='V07'),
# --- V08 mesaj
Q('K10', 'o', "Görseldeki mesajları okuyunuz.<br>Ayşe’nin ilk mesajındaki yazım hatası hangisidir?", 'Hiç büyük harf ve noktalama işareti kullanmaması',
  'Mesajı çok kısa yazması|Mesajın uzunluğu sorun değildir.;;“okulda” kelimesini yanlış yazması|Kelime doğru yazılmıştır.;;Babasına soru sorması|Soru sormak hata değildir.', 'Mesaj küçük harfle başlamış; virgül ve soru işareti yoktur.', g='V08'),
Q('K8', 'z', "Görseldeki mesajları okuyunuz.<br>Ayşe’nin ilk mesajı doğru yazılsaydı hangisi gibi olurdu?", 'Babacığım, yarın okulda gösterimiz var. Gelebilir misin?',
  'Babacığım yarın, okulda gösterimiz var gelebilir misin.|Virgül yanlış yerde, soru cümlesinde nokta var.;;Babacığım! yarın okulda gösterimiz var, gelebilir misin!|Soru cümlesi ünlemle bitmez.;;babacığım, yarın okulda gösterimiz var? Gelebilir misin.|Büyük harf yok, işaretler yer değiştirmiş.',
  'Hitaptan sonra virgül, bildirme cümlesinden sonra nokta, soru cümlesinden sonra soru işareti gelir.', g='V08'),
Q('K9', 'k', "Görseldeki mesajları okuyunuz.<br>Yargıları doğru (D) ya da yanlış (Y) olarak işaretleyiniz.<br>• Babasının mesajı sevinçle okunmalıdır.<br>• Ayşe’nin son mesajında bir soru vardır.<br>• Ayşe’nin ilk mesajında hiç noktalama işareti yoktur.<br>Doğru sıralama hangisidir?",
  'D, D, D', 'D, Y, D|Son mesaj “olur mu?” sorusuyla biter.;;Y, D, D|Babasının mesajı ünlemle biter, sevinçle okunur.;;D, D, Y|İlk mesajda hiç işaret yoktur.', 'Üç yargı da görseldeki mesajlarla uyumludur.', g='V08'),
# --- V09 arılar (sessiz okuma)
Q('K2', 'o', "Görseldeki metni sessiz okuyunuz.<br>Metnin son cümlesindeki soru işareti okuyucuya ne yaptırmak ister?", 'Arıların önemi üzerine düşünmesini',
  'Okumayı hemen bırakmasını|Soru işareti okumayı bıraktırmaz.;;Arılardan korkmasını|Metinde korkutucu bir anlam yoktur.;;Metni sesli okumasını|Soru işareti okuma türünü belirlemez.', 'Son cümle okuyucuyu düşündürmek için soru biçiminde yazılmıştır.', g='V09'),
Q('K6', 'z', "Görseldeki metni okuyunuz.<br>“Bu nektarı kovanlarına taşır, peteklere koyar ve bala dönüştürür.” cümlesindeki virgül neyi ayırmıştır?", 'Arıların sırayla yaptığı işleri',
  'Arıların adlarını|Cümlede arı adı yoktur.;;Bir soruyu ve cevabını|Cümlede soru yoktur.;;Konuşan kişileri|Cümlede konuşma yoktur.', 'Virgül “taşır” ve “koyar” işlerini birbirinden ayırmıştır.', g='V09'),
Q('K13', 'o', "Görseldeki metni Ece sessiz, Kerem sesli okuyacaktır.<br>Ece: “Sessiz okurken noktalama işaretlerine dikkat etmem gerekmez.”<br>Kerem: “Sessiz okurken de işaretlere dikkat edersek metni daha iyi anlarız.”<br>Kimin görüşü doğrudur?",
  'Yalnız Kerem', 'Yalnız Ece|Sessiz okumada da işaretler anlamı belirler.;;İkisi de|Ece’nin görüşü yanlıştır.;;Hiçbiri|Kerem’in görüşü doğrudur.', 'Noktalama işaretleri sesli okumada tonu, sessiz okumada anlamı yönlendirir.', g='V09'),
# --- ödünç: duraklama sayfası
Q('K2', 'k', "Görseldeki sayfada öğretmen, öğrencilerin okurken duracağı yerleri işaretlemiştir. Mavi tek çizgi kısa durağı, kırmızı çift çizgi uzun durağı gösterir.<br>Kırmızı çift çizgilerin olduğu yerlerde metinde büyük olasılıkla hangi işaret vardır?", 'Nokta',
  'Virgül|Virgül kısa durak ister, tek çizgiyle gösterilir.;;Kesme işareti|Kesme işaretinde durulmaz.;;Kısa çizgi|Kısa çizgide durak işaretlenmez.', 'Cümle sonundaki noktada uzun dururuz.', g=DUR),
Q('K3', 'z', "Görseldeki sayfada mavi tek çizgi kısa durağı, kırmızı çift çizgi uzun durağı gösterir.<br>Buna göre hangisi <u>söylenemez</u>?", 'Sayfadaki bütün duraklar aynı uzunluktadır.',
  'Sayfada hem kısa hem uzun duraklar vardır.|Görselde iki tür çizgi vardır; söylenebilir.;;Kısa duraklar virgülleri gösterebilir.|Virgülde kısa durulur; söylenebilir.;;Uzun duraklar cümle sonlarını gösterebilir.|Noktada uzun durulur; söylenebilir.',
  'İki farklı çizgi kullanıldığı için duraklar aynı uzunlukta değildir.', g=DUR),
# --- ödünç: tonlama okları
Q('K6', 'o', "Görselde aynı kız üç farklı cümle okuyor. Okların biçimi sesinin nasıl değiştiğini gösteriyor: 1. resimde ok sonda yükseliyor, 2. resimde inip çıkıyor, 3. resimde sonda alçalıyor.<br>Hangi eşleştirme doğrudur?",
  '1. Okula geldin mi? 2. Ne güzel bir gün! 3. Okula geldim.', '1. Okula geldim. 2. Okula geldin mi? 3. Ne güzel bir gün!|Bildirme cümlesinde ses alçalır, yükselmez.;;1. Ne güzel bir gün! 2. Okula geldim. 3. Okula geldin mi?|Soru cümlesinde ses sonda yükselir.;;1. Okula geldin mi? 2. Okula geldim. 3. Ne güzel bir gün!|Ünlemli cümlede ses inip çıkar, düz alçalmaz.',
  'Soru cümlesinde ses yükselir, ünlemde dalgalanır, bildirme cümlesinde alçalır.', g=TON),
Q('K7', 'z', "Görseldeki okları inceleyiniz: 1. resimde ses sonda yükseliyor, 2. resimde inip çıkıyor, 3. resimde sonda alçalıyor.<br>“Kapıyı kim çaldı? Eyvah, misafir gelmiş! Hemen kapıyı açtım.” metni okunurken resimler hangi sırayla izlenir?",
  '1, 2, 3', '3, 2, 1|İlk cümle soru, son cümle bildirmedir.;;2, 1, 3|İlk cümle ünlem değil, sorudur.;;1, 3, 2|İkinci cümle ünlemle biter.', 'Soru (1), ünlem (2), bildirme (3) sırası izlenir.', g=TON),
# --- ödünç: sesli/sessiz/duruş
Q('K2', 'k', "Görselde sınıfta bir öğrenci kitabı yüksek sesle okuyor, arkadaşları ve öğretmeni dinliyor.<br>Bu öğrencinin okuması için hangisi en doğrudur?", 'Herkesin duyacağı açıklıkta, işaretlere uyarak okumalı',
  'Fısıldayarak okumalı|Dinleyenler duyamaz.;;Hiç durmadan, çok hızlı okumalı|Durak işaretleri atlanır.;;Dudaklarını kıpırdatmadan okumalı|Bu sessiz okumadır.', 'Sesli okumada ses dinleyicilere göre ayarlanır, işaretlere uyulur.', g=SESLI),
Q('K9', 'o', "Görselde kütüphanede öğrenciler kitap okuyor. Duvarda üstü çizili hoparlör levhası var.<br>Yargıları doğru (D) ya da yanlış (Y) olarak işaretleyiniz.<br>• Bu ortamda sessiz okuma yapılmalıdır.<br>• Sessiz okurken dudaklarımızı kıpırdatırız.<br>• Sessiz okurken de soru cümlesini soru olarak anlarız.<br>Doğru sıralama hangisidir?",
  'D, Y, D', 'D, D, D|Sessiz okumada dudak kıpırdatılmaz.;;Y, Y, D|Levha ses çıkarmamayı ister.;;D, Y, Y|Sessiz okumada da işaretler anlamı belirler.', 'Kütüphanede sessiz okunur; dudak kıpırdatılmaz ama işaretlere dikkat edilir.', g=SESSIZ),
Q('K10', 'z', "Görselde kütüphanede öğrenciler okuyor, duvarda üstü çizili hoparlör levhası var.<br>Bu kütüphanede okuyan Kerem, okuduğu öyküdeki ünlem cümlelerini yüksek sesle bağırarak okumaya başladı. Kerem’in hatası nedir?", 'Sessiz okunması gereken yerde sesli okuması',
  'Ünlem cümlelerini anlaması|Anlamak hata değildir.;;Kütüphanede kitap okuması|Kütüphanede kitap okunur.;;Öyküdeki işaretlere dikkat etmesi|İşaretlere dikkat etmek doğrudur.', 'Ünlemi sessiz okumada içimizden duyguyla okuruz; kütüphanede ses çıkarmayız.', g=SESSIZ),
Q('K2', 'z', "Görselde iki panel var: Solda bir çocuk masada dik oturuyor, sağda masaya doğru kapanmış duruyor.<br>Sesli okumada hangi panel doğru davranışı gösterir ve neden?", 'Sol panel; dik oturmak nefesi rahat kullanıp duraklarda nefes almayı kolaylaştırır.',
  'Sağ panel; kitaba yakın olmak sesi güzelleştirir.|Kapanmak nefesi zorlaştırır.;;Sol panel; dik oturan çocuk hiç durmadan okuyabilir.|Dik oturmak durmamayı değil, rahat nefesi sağlar.;;İkisi de; duruş okumayı etkilemez.|Duruş nefesi ve sesi etkiler.',
  'Dik duruş nefes almayı kolaylaştırır; nefes, nokta ve virgüllerde alınır.', g=DURUS),
# --- sözel
Q('K2', 'k', "“Kesme işareti (’)” ile ilgili hangisi doğrudur?", 'Okurken kesme işaretinde durmayız.',
  'Kesme işaretinde uzun dururuz.|Kesme işareti durak bildirmez.;;Kesme işareti soru tonu ister.|Soru tonunu soru işareti ister.;;Kesme işareti cümlenin bittiğini gösterir.|Cümle sonunda nokta, soru ya da ünlem olur.', 'Kesme işareti özel adlara gelen ekleri ayırır; okurken durulmaz: Ankara’ya.'),
Q('K8', 'k', "“Dedem bana şöyle dedi ...... ‘Kitap en iyi arkadaştır.’” cümlesinde boşluğa hangi işaret gelmelidir?", 'İki nokta (:)',
  'Nokta (.)|Cümle bitmemiştir.;;Soru işareti (?)|Cümle soru değildir.;;Virgül (,)|Konuşmadan önce iki nokta kullanılır.', 'Aktarılan sözden önce iki nokta konur.'),
Q('K8', 'o', "“Annem pazardan elma ...... armut ve üzüm aldı.” cümlesinde boşluğa hangisi gelmelidir?", 'Virgül (,)',
  'Nokta (.)|Cümle ortasında nokta kullanılmaz.;;Soru işareti (?)|Cümle soru değildir.;;Ünlem (!)|Sıralamada ünlem kullanılmaz.', 'Sıralanan eş görevli kelimeler virgülle ayrılır.'),
Q('K7', 'k', "Sesli okuma yaparken hangi sıra doğrudur?<br>1. Metne göz gezdirip noktalama işaretlerini fark ederim.<br>2. Dinleyicilere dönüp işaretlere uygun tonla okurum.<br>3. Okuduklarımı anlayıp anlamadığımı kontrol ederim.", '1, 2, 3',
  '2, 1, 3|Önce metne göz gezdirilir.;;3, 2, 1|Kontrol, okumadan sonra yapılır.;;2, 3, 1|Hazırlık okumadan önce yapılır.', 'Önce hazırlanır, sonra okunur, en sonda değerlendirilir.'),
Q('K7', 'o', "“Eyvah! Otobüsü kaçırdım. Şimdi ne yapacağım?” metnini okurken sesimizin değişimi hangi sırayla olur?",
  'Şaşkın ve heyecanlı → düz ve alçalan → soru sorar gibi yükselen', 'Soru sorar gibi → heyecanlı → düz|İlk cümle ünlemdir, soru değildir.;;Düz → düz → düz|Cümlelerin işaretleri farklıdır.;;Düz ve alçalan → soru sorar gibi → heyecanlı|Sıra işaretlere uymuyor.',
  'Ünlem, nokta ve soru işareti sırasıyla tonu belirler.'),
Q('BG', 'k', "Öğretmen tahtaya şu cümleyi yazdı: “Ali, kapıyı kapat.” Burada “Ali” kelimesinden sonra virgül niçin kullanılmıştır?", 'Ali’ye seslenildiğini göstermek için',
  'Ali’nin soru sorduğunu göstermek için|Cümlede soru yoktur.;;Cümlenin bittiğini göstermek için|Cümle virgülle bitmez.;;Ali’nin adını sıralamak için|Sıralanan başka ad yoktur.', 'Seslenme sözünden sonra virgül konur ve okurken kısa durulur.'),
Q('BG', 'o', "Ece arkadaşına “Gel, oynayalım.” yerine “Gel oynayalım.” diye yazılmış bir not okudu. Ece bu notu sesli okurken neyi atlamış olur?", '“Gel” kelimesinden sonraki kısa durağı',
  'Cümle sonundaki soru tonunu|Cümle soru değildir.;;Cümlenin başındaki ünlem tonunu|Cümlede ünlem yoktur.;;İki noktadan sonraki açıklamayı|Notta iki nokta yoktur.', 'Virgül yazılmayınca okurken verilmesi gereken kısa durak kaybolur.'),
Q('BG', 'z', "Kerem tiyatro metnini okurken şu satırı gördü: “– Yardım edin! Köprü yıkılıyor...”. Kerem bu satırı en doğru nasıl okumalıdır?", 'Korku ve heyecanla, son bölümde sesini yavaşça keserek',
  'Sakin ve neşeli bir sesle, hiç durmadan|Ünlem korku ve heyecan bildirir.;;Soru sorar gibi sesini yükselterek|Satırda soru işareti yoktur.;;Konuşma çizgisini atlayıp metni anlatıcı gibi okuyarak|Konuşma çizgisi kişinin ağzından okumayı ister.', 'Ünlem heyecan, üç nokta yarım kalan söz; konuşma çizgisi kişinin ağzından okunacağını gösterir.'),
Q('US', 'k', "Sessiz okuma ile ilgili hangisi doğrudur?", 'Gözümüzle okur, noktalama işaretlerini içimizden dikkate alarak anlamaya çalışırız.',
  'Sesli okur gibi dudaklarımızı kıpırdatır, kelimeleri fısıldarız.|Sessiz okumada dudak kıpırdatılmaz.;;Noktalama işaretlerini atlar, yalnızca kelimelere bakarak çok hızlı okuruz.|İşaretler sessiz okumada da anlamı belirler.;;Her satırı parmağımızla izler, her kelimede bir süre dururuz.|Bu, akıcı sessiz okumayı yavaşlatır.',
  'Sessiz okuma gözle yapılır; işaretler anlamı kavramamıza yardım eder.'),
Q('US', 'o', "Sınıfta bir masalı sesli okuyacak Ayşe’ye öğretmeninin verdiği en uygun öneri hangisidir?", 'Konuşma çizgilerinde masal kahramanının duygusuna bürün, nokta ve virgüllerde nefes al.',
  'Masalı olabildiğince hızlı oku ki arkadaşların sıkılmasın.|Hız, işaretlere uymaktan önemli değildir.;;Bütün cümleleri aynı tonla oku ki karışıklık olmasın.|İşaretler farklı ton ister.;;Soru cümlelerini atla çünkü cevapları masalda yoktur.|Soru cümleleri de okunur.',
  'Sesli okumada konuşmalar canlandırılır, duraklarda nefes alınır.'),
Q('US', 'z', "Hangisi noktalama işaretlerine dikkat etmeden okumanın sonucuna örnektir?", 'Can “Dur, gitme!” yerine “Dur gitme” diye okuyunca arkadaşı ne demek istediğini anlayamadı.',
  'Elif kütüphanede kitabını sessizce okuyup bitirdi.|Bu doğru bir davranıştır.;;Ayşe şiiri okurken dizelerin sonunda kısa duraklar verdi.|Bu doğru bir davranıştır.;;Mert soru cümlesini sesini yükselterek okudu.|Bu doğru bir davranıştır.',
  'Virgül ve ünlem okunmayınca cümlenin anlamı ve duygusu kaybolur.'),
Q('K13', 'k', "Yusuf: “Nokta gördüğümde biraz durur, sonra yeni cümleye geçerim.”<br>Ece: “Soru işareti gördüğümde sesimi alçaltırım.”<br>Kimin söylediği doğrudur?", 'Yalnız Yusuf',
  'Yalnız Ece|Soru cümlesinde ses yükselir.;;İkisi de|Ece’nin söylediği yanlıştır.;;Hiçbiri|Yusuf’un söylediği doğrudur.', 'Noktada durulur; soru işaretinde ses yükselir.'),
Q('K10', 'o', "Ayşe defterine şöyle yazdı: “Bahçede kedi, köpek, kuş, vardı.” Ayşe’nin cümlesindeki hata nedir?", '“kuş” kelimesinden sonra virgül kullanması',
  '“kedi” kelimesinden sonra virgül kullanması|Bu virgül doğrudur.;;Cümleyi büyük harfle başlatması|Cümle büyük harfle başlar.;;Cümlenin sonuna nokta koyması|Bildirme cümlesi noktayla biter.', 'Sıralamanın son kelimesinden sonra virgül konmaz.'),
Q('K2', 'z', "“Kardeşim seslendi: Abla, bak! Kar yağıyor.” cümlesinde iki noktadan sonra ne gelmiştir?", 'Kardeşin söylediği söz',
  'Bir sıralama|Sıralanan kelimeler yoktur.;;Bir soru|Söz soru değildir.;;Cümlenin sonu|İki noktadan sonra söz devam eder.', 'Konuşma aktarılmadan önce iki nokta kullanılır.'),
Q('K3', 'o', "Ünlem işaretiyle ilgili hangisi <u>yanlıştır</u>?", 'Ünlemli cümleyi okurken ses hiç değişmez.',
  'Sevinç ve şaşkınlık bildiren cümlelerin sonunda kullanılır.|Doğru bir bilgidir.;;Seslenme sözlerinden sonra kullanılabilir.|Doğru bir bilgidir: “Ey Türk gençliği!”;;Okurken duyguyu sesimize yansıtırız.|Doğru bir bilgidir.', 'Ünlemli cümlede ses duyguya göre değişir.'),
Q('K9', 'z', "Yargıları doğru (D) ya da yanlış (Y) olarak işaretleyiniz.<br>• Üç nokta, sözün yarım bırakıldığını gösterebilir.<br>• İki nokta, cümlenin sonunda kullanılır.<br>• Virgülde noktadan daha kısa dururuz.<br>Doğru sıralama hangisidir?", 'D, Y, D',
  'D, D, D|İki nokta cümle sonunda kullanılmaz.;;Y, Y, D|Üç nokta yarım kalan sözü gösterir.;;D, Y, Y|Virgülde kısa dururuz.', 'Üç nokta yarım söz, iki nokta açıklama öncesi, virgül kısa durak bildirir.'),
]
O_ = [
OY('Noktalamaya uygun okuma', 'k', M1, [("Metindeki ünlem işaretiyle biten cümleyi yazınız ve nasıl okunacağını açıklayınız.", 3, 'Anne, çabuk gel! — heyecanla, sesi yükselterek', 'Cümle 1 p., açıklama 2 p.'), ("Metindeki soru cümlesini bulup yazınız.", 2, 'Ona bir battaniye ve biraz süt götürelim mi?', '2 p.')], g='V01'),
OY('Konuşma çizgisi', 'o', "“– Anne, çabuk gel! Kedi çok üşüyor, dedi.<br>Annesi koşarak geldi:<br>– Ona bir battaniye ve biraz süt götürelim mi?<br>Ece sevinçle başını salladı. Kedi sütünü içti, battaniyeye kıvrıldı ve uyudu...”", [("Metinde konuşma çizgisi kaç kez kullanılmıştır? Bu çizgiler okurken bize ne anlatır?", 3, '2 kez; bir kişinin konuşmaya başladığını, onun ağzından okunacağını', 'Sayı 1 p., açıklama 2 p.'), ("Son cümledeki üç noktanın okunuşa etkisini yazınız.", 3, 'Ses yavaşça kesilir, okuyucu düşünmeye/devamını hayal etmeye çağrılır.', 'Uygun açıklama 3 p.')]),
OY('Aynı cümle, farklı ton', 'k', "Görseldeki kartları inceleyiniz.", [("1. ve 2. kartların okunuşundaki farkı yazınız.", 3, '1. kart düz, ses sonda alçalır; 2. kart soru tonuyla, ses sonda yükselir.', 'Her kart 1,5 p.'), ("4. karttaki üç nokta okuyucuya nasıl bir duygu verir?", 2, 'Sözün yarım kaldığı, devamının merak edildiği duygusu', '2 p.')], g='V02'),
OY('Noktalama kartları', 'o', "Görseldeki noktalama kartlarını inceleyiniz.", [("2. ve 5. kartlardaki işaretlerin adlarını yazınız.", 2, 'virgül, iki nokta', 'Her biri 1 p.'), ("Bu iki işareti de kullanarak bir cümle yazınız.", 4, 'Çantama şunları koydum: kalem, silgi, defter.', 'İki nokta 2 p., virgül 2 p.')], g='V03'),
OY('Afişi sesli okuma', 'o', "Görseldeki afişi okuyunuz.", [("Afişte iki nokta işaretinden sonra ne sıralanmıştır?", 2, 'bir kitap, bir kalem ve bir defter', '2 p.'), ("Afişi okul radyosunda okuyacak bir arkadaşınıza iki öneri yazınız.", 4, 'Soru cümlesini soru tonuyla oku; son cümleyi coşkuyla oku; virgüllerde kısa dur vb.', 'Her öneri 2 p.')], g='V04'),
OY('Okuma hatasını düzeltme', 'z', "Görselde bir metin ve Yusuf’un okuyuşu verilmiştir.", [("Yusuf’un okuyuşundaki iki hatayı yazınız.", 4, 'Cümle ortasında durdu; virgül ve noktalarda durmadı; soru ve ünlem tonlarını kullanmadı.', 'Her hata 2 p.'), ("“Masada ne vardı?” cümlesi nasıl okunmalıdır?", 2, 'Soru tonuyla, ses sonda yükselerek', '2 p.')], g='V05'),
OY('Kontrol listesi', 'k', "Görseldeki kontrol listesini inceleyiniz.", [("Ece’nin eksik kaldığı davranışı yazınız.", 2, 'Soru cümlesini soru tonuyla okumak', '2 p.'), ("Ece’nin bu eksiğini gidermek için okuyabileceği bir cümle yazınız.", 3, 'Herhangi bir soru cümlesi: Yarın parka gelecek misin?', 'Soru işaretli doğru cümle 3 p.')], g='V06'),
OY('Grafik okuma', 'k', "Görseldeki grafiği inceleyiniz.", [("Öyküde ses yükselterek okunacak kaç cümle vardır? Nedenini yazınız.", 3, '5; soru işaretiyle biten cümleler soru tonuyla okunur.', 'Sayı 1 p., gerekçe 2 p.'), ("Öyküde en az kullanılan işaret hangisidir?", 1, 'ünlem', '1 p.')], g='V07'),
OY('Mesajı düzeltme', 'z', "Görseldeki mesajları okuyunuz.", [("Ayşe’nin ilk mesajını büyük harf ve noktalama işaretlerine uygun olarak yeniden yazınız.", 4, 'Babacığım, yarın okulda gösterimiz var. Gelebilir misin?', 'Büyük harf 1 p., virgül 1 p., nokta 1 p., soru işareti 1 p.'), ("Babasının cevabı hangi duyguyla okunmalıdır?", 2, 'Sevinç, istek (ünlemden dolayı)', '2 p.')], g='V08'),
OY('Sessiz okuma', 'o', "Görseldeki metni sessiz okuyunuz.", [("Metinde virgülle ayrılmış işleri sırasıyla yazınız.", 3, 'kovana taşır, peteklere koyar, bala dönüştürür', 'Her iş 1 p.'), ("Sessiz okurken dikkat ettiğiniz iki kuralı yazınız.", 2, 'Dudak kıpırdatmamak; noktalama işaretlerine dikkat etmek vb.', 'Her kural 1 p.')], g='V09'),
OY('Duraklar', 'z', "Görseldeki sayfada mavi tek çizgi kısa durağı, kırmızı çift çizgi uzun durağı gösterir.", [("Kısa ve uzun duraklar hangi noktalama işaretlerinde verilir?", 2, 'Kısa: virgül; uzun: nokta (soru, ünlem)', 'Her biri 1 p.'), ("Aşağıdaki cümleyi kısa durağı “/”, uzun durağı “//” ile işaretleyiniz: “Sabah kalktım, yüzümü yıkadım. Sonra kahvaltı yaptım.”", 4, 'Sabah kalktım, / yüzümü yıkadım. // Sonra kahvaltı yaptım. //', 'Her doğru işaret 1-2 p.')], g=DUR),
OY('Tonlama okları', 'z', "Görselde sesin değişimini gösteren üç ok vardır: yükselen, inip çıkan ve alçalan.", [("Her ok için birer cümle yazınız.", 6, 'Yükselen: Geldin mi? İnip çıkan: Ne güzel! Alçalan: Eve geldim.', 'Her uygun cümle 2 p.')], g=TON),
OY('Sesli mi, sessiz mi?', 'k', "Aşağıdaki durumları okuyunuz.<br>a) Kütüphanede ödev için kitap okumak<br>b) Sınıfta arkadaşlarına şiir okumak<br>c) Otobüste dergi okumak", [("Her durumda sesli mi sessiz mi okunması gerektiğini yazınız.", 3, 'a) sessiz b) sesli c) sessiz', 'Her biri 1 p.'), ("Sessiz okumayı seçtiğiniz bir durum için nedenini açıklayınız.", 2, 'Başkalarını rahatsız etmemek için', '2 p.')]),
OY('Noktalama ekleme', 'o', "“eyvah yağmur başladı şemsiyemi almadım ne yapacağım” metnini okuyunuz.", [("Metni büyük harf ve noktalama işaretlerine uygun yeniden yazınız.", 4, 'Eyvah! Yağmur başladı. Şemsiyemi almadım. Ne yapacağım?', 'Her doğru işaret/harf 1 p.'), ("Yazdığınız metindeki ilk cümle nasıl okunmalıdır?", 2, 'Şaşkınlık ve heyecanla', '2 p.')]),
OY('İşaret ve anlam', 'z', "“Ali, Veli’ye bak.” ve “Ali Veli’ye bak.” cümlelerini okuyunuz.", [("İki cümle arasındaki anlam farkını açıklayınız.", 4, 'Birincide Ali’ye seslenilip Veli’ye bakması isteniyor; ikincide Ali Veli adlı kişiye bakılması isteniyor.', 'Her cümle 2 p.'), ("Bu örnekten noktalama işaretleriyle ilgili çıkardığınız sonucu yazınız.", 2, 'Noktalama işaretleri anlamı değiştirir; dikkatli okumalıyız.', '2 p.')]),
]
bitir(K, 'Noktalama işaretlerine dikkat ederek sesli ve sessiz okur.', 'Noktalama işaretlerine dikkat ederek okuma', T, O_, 4301)
