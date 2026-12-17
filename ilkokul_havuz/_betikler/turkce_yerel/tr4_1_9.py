# T.4.1.9 Dinledikleriyle/izledikleriyle ilgili görüşlerini ifade eder · 4. sınıf Türkçe · 50 test + 15 OYSS
import sys; sys.path.insert(0, '/home/user/tr4_betik')
from yerel import derle
from sozel3 import S, O
from tr4_ciz import *
KOD = 'T.4.1.9'
G = 'gorseller/turkce/5/'
D1 = lambda n: G + f'T.D.5.1/T5_D1_V{n:02d}.png'
D18 = lambda n: G + f'T.D.5.18/T5_D18_V{n:02d}.png'
C = lambda n: f'gorseller/turkce/4/{KOD}/{KOD}_C{n:02d}.png'
B = "<br><b>"; E = "</b>"
def M(t): return "<i>Dinleme metni:</i> “" + t + "”"

kartlar(C(1), [('Ali', 'Film 90 dakika sürüyor.'), ('Ece', 'Bence filmin müziği çok etkileyiciydi çünkü sahnelere heyecan katıyordu.'),
               ('Can', 'Film güzeldi.'), ('Defne', 'Filmin sonunda bisiklet gökyüzüne yükseliyor.')], sutun=2, baslik='“Uçan Bisiklet” filmi için yazılan yorum kartları', kart_h=120, fs=11)
tablo(C(2), ['Öğrenci', 'Verdiği puan (5 üzerinden)', 'Gerekçesi'],
      [['Zeynep', '5', 'Hayvanlar çok yakından gösterilmiş.'], ['Emre', '3', 'Bazı bölümler fazla uzundu.'],
       ['Ayşe', '4', 'Anlatıcının sesi açık ve anlaşılırdı.'], ['Kerem', '2', 'Konuyu ilgimi çekmedi.']], baslik='“Ormanın Gizli Sakinleri” belgeselini değerlendirme', sutun_en=[1, 1.3, 2.6])
diyalog(C(3), [('Ali', 'Bence radyo programı çok faydalıydı. Uzman, ekran ışığının uykuyu nasıl etkilediğini örneklerle anlattı.'),
               ('Zeynep', 'Sana katılmıyorum, çok saçma bir programdı!'),
               ('Kerem', 'Düşüncene saygı duyuyorum Ali ama bana göre örnekler biraz azdı.'),
               ('Elif', 'Programı beğendim ama sonu aceleye gelmiş gibiydi.')], baslik='Radyo programı üzerine sohbet')
sutun(C(4), ['Çok\nbeğendim', 'Beğendim', 'Kararsızım', 'Beğenmedim'], [14, 8, 3, 2], baslik='“Akıllı Tavşan” masalı · beğeni anketi', ybaslik='Öğrenci sayısı')
telefon(C(5), [('Deniz', 'Dün “Uzaydan Haberler” adlı sesli yayını dinledim. Ay’da su izleri bulunmuş.'),
               ('Ben', 'Yayın hakkında ne düşünüyorsun?'),
               ('Deniz', 'Bence çok öğreticiydi çünkü anlatıcı zor kelimeleri hep açıkladı.'),
               ('Mert', 'Bana göre biraz kısaydı, daha çok gezegen anlatılmalıydı.')], baslik='Sınıf grubu')
not_defteri(C(6), 'Görüş bildirirken', ['“Bence, bana göre, kanımca” gibi ifadeler kullan.', 'Görüşünü bir gerekçeyle destekle.',
            'Farklı görüşlere saygı göster.', 'Dinlediğin metinden örnek ver.'])
afis(C(7), 'Okul Tiyatrosu: “Paylaşmayı Öğrenen Ayı”', ['Oyunda, kış için topladığı balı kimseyle', 'paylaşmak istemeyen bir ayının,', 'zor günde arkadaşlarının yardımıyla', 'paylaşmanın değerini öğrenmesi anlatılıyor.'], alt='İzledikten sonra görüşlerinizi panoya yazınız.', renk=1)

KUS = M("Göçmen leylekler her sonbaharda binlerce kilometre uçarak Afrika’ya gider. Yolda dinlenmek için göllerde ve sulak alanlarda konaklarlar. Son yıllarda sulak alanların kuruması leylekleri zor durumda bırakıyor.")
ROB = M("Okulumuzda bir robotik kulübü kuruldu. Öğrenciler her cuma toplanıp basit robotlar yapıyor. Geçen hafta yaptıkları robot, sınıftaki çöpleri toplayıp kutuya attı.")
MAS = M("Tembel ağustosböceği bütün yaz şarkı söylemiş, karınca ise kış için yiyecek toplamış. Kış gelince aç kalan ağustosböceği karıncanın kapısını çalmış.")
PAZ = M("Pazar günü sahilde temizlik etkinliği düzenlendi. Yüzlerce gönüllü üç saatte iki kamyon çöp topladı. Etkinliğe en çok çocuklar katıldı.")

T = [
# ---------- C01 yorum kartları
S('K2 · tek doğru', 'kolay', 'görsel', "Görselde öğrencilerin izledikleri film hakkında yazdıkları kartlar verilmiştir." + B + "Hangi öğrenci görüşünü bir gerekçeyle desteklemiştir?" + E,
  'Ece', [('Ali', 'Ali yalnızca filmin süresini, yani bir bilgiyi söylemiştir.'), ('Can', 'Can görüş bildirmiş ama gerekçe göstermemiştir.'), ('Defne', 'Defne filmdeki bir olayı aktarmıştır.')],
  'Ece “bence” diyerek görüşünü söylemiş, “çünkü” ile gerekçesini eklemiştir.', gorsel=C(1)),
S('K3 · olumsuz kök', 'orta', 'görsel', "Görseldeki yorum kartları incelenmiştir." + B + "Hangi öğrencilerin kartlarında bir görüş <u>yoktur</u>?" + E,
  'Ali ve Defne', [('Ece ve Can', 'İkisi de değerlendirme yapmıştır.'), ('Yalnız Can', '“Güzeldi” bir değerlendirmedir.'), ('Ece ve Defne', 'Ece müziği beğendiğini söylüyor.')],
  'Ali filmin süresini, Defne filmdeki bir olayı aktarmıştır; ikisi de görüş değildir.', gorsel=C(1)),
S('K10 · hata bulma', 'zor', 'görsel', "Öğretmen, Can’ın kartını okuyunca “Görüşün güzel ama eksik.” dedi." + B + "Can kartını nasıl düzeltirse öğretmenin uyarısını dikkate almış olur?" + E,
  'Film güzeldi çünkü kahramanın cesareti beni çok etkiledi.', [('Film 90 dakika sürüyordu.', 'Görüş yerine bilgi yazmış olur.'), ('Film çok çok çok güzeldi.', 'Vurgu artar ama gerekçe yoktur.'), ('Filmi herkes izlemeli.', 'Yine gerekçe yoktur.')],
  'Can’ın kartında eksik olan, görüşün gerekçesidir.', gorsel=C(1)),
# ---------- C02 puan tablosu
S('BG · bilgi', 'kolay', 'görsel', "Tabloda öğrencilerin izledikleri belgesele verdikleri puanlar ve gerekçeleri yer almaktadır." + B + "Belgeseli en çok beğenen öğrenci kimdir?" + E,
  'Zeynep', [('Emre', '3 puan vermiştir.'), ('Ayşe', '4 puan vermiştir.'), ('Kerem', '2 puan vermiştir.')],
  'En yüksek puanı (5) Zeynep vermiştir.', gorsel=C(2)),
S('GR · tablo okuma', 'orta', 'görsel', "Tablodaki gerekçeler incelenmiştir." + B + "Hangi öğrencinin gerekçesi belgeselin anlatımıyla (sesle) ilgilidir?" + E,
  'Ayşe', [('Zeynep', 'Zeynep görüntülerden söz ediyor.'), ('Emre', 'Emre bölümlerin uzunluğundan söz ediyor.'), ('Kerem', 'Kerem kendi ilgisinden söz ediyor.')],
  'Ayşe anlatıcının sesinin açık ve anlaşılır olduğunu söylüyor.', gorsel=C(2)),
S('K6 · neden-sonuç', 'zor', 'görsel', "Tabloya göre Emre belgesele 3 puan vermiştir." + B + "Emre’nin puanı düşürmesinin nedeni nedir?" + E,
  'Bazı bölümleri fazla uzun bulması', [('Hayvanları yakından görememesi', 'Bu, Zeynep’in gerekçesinin tersidir; Emre böyle bir şey söylemiyor.'), ('Anlatıcının sesini anlayamaması', 'Emre sesle ilgili bir şey söylemiyor.'), ('Konuyu hiç ilgi çekici bulmaması', 'Bu, Kerem’in gerekçesidir.')],
  'Emre’nin gerekçesi “Bazı bölümler fazla uzundu.” biçimindedir.', gorsel=C(2)),
# ---------- C03 diyalog
S('K2 · tek doğru', 'orta', 'görsel', "Görselde dört arkadaş dinledikleri radyo programı hakkında konuşuyor." + B + "Hangi öğrenci karşı görüşünü kaba bir dille ifade etmiştir?" + E,
  'Zeynep', [('Ali', 'Ali görüşünü örnekle destekliyor.'), ('Kerem', 'Kerem saygılı bir dille karşı çıkıyor.'), ('Elif', 'Elif görüşünü kibarca söylüyor.')],
  '“Çok saçma” ifadesi kaba ve gerekçesizdir.', gorsel=C(3)),
S('K13 · görüş', 'zor', 'görsel', "Sohbetteki konuşmalar incelenmiştir." + B + "Aşağıdakilerden hangisi Kerem’in konuşmasıyla ilgili doğru bir değerlendirmedir?" + E,
  'Ali’den farklı düşünse de görüşünü saygılı bir dille ifade etmiştir.', [('Ali’nin görüşüne tamamen katılmıştır.', 'Kerem “ama” diyerek farklı düşündüğünü belirtiyor.'), ('Programı hiç dinlemeden konuşmuştur.', 'Kerem programdaki örneklerden söz ediyor.'), ('Görüşünü bildirirken kaba sözler kullanmıştır.', 'Kerem “saygı duyuyorum” diyor.')],
  'Kerem farklı görüşünü saygıyla dile getiriyor.', gorsel=C(3)),
S('K7 · sıralama', 'orta', 'görsel', "Sohbette görüşünü dinlediği programdan bir örnekle destekleyen öğrenci kimdir?" + B + "Doğru cevap hangisidir?" + E,
  'Ali', [('Zeynep', 'Zeynep örnek vermiyor.'), ('Kerem', 'Kerem örneklerin az olduğunu söylüyor ama örnek vermiyor.'), ('Elif', 'Elif yalnızca sonun aceleye geldiğini söylüyor.')],
  'Ali, uzmanın ekran ışığının uykuya etkisini anlattığını örnek veriyor.', gorsel=C(3)),
# ---------- C04 grafik
S('GR · grafik okuma', 'kolay', 'görsel', "Grafikte sınıfın dinlediği masalla ilgili görüşleri gösterilmiştir." + B + "Masal hakkında en çok hangi görüş bildirilmiştir?" + E,
  'Çok beğendim', [('Beğendim', '8 kişi.'), ('Kararsızım', '3 kişi.'), ('Beğenmedim', '2 kişi.')],
  '“Çok beğendim” diyen 14 öğrenci vardır.', gorsel=C(4)),
S('K8 · boşluk doldurma', 'orta', 'görsel', "Grafiğe göre şu cümle yazılacaktır: “Masalı beğenen öğrenci sayısı (çok beğenenler dahil) ...... kişidir.”" + B + "Boşluğa hangisi gelmelidir?" + E,
  '22', [('14', 'Yalnızca “çok beğendim” diyenler.'), ('8', 'Yalnızca “beğendim” diyenler.'), ('25', 'Kararsızlar da eklenmiş.')],
  '14 + 8 = 22.', gorsel=C(4)),
S('T3k · karar', 'zor', 'görsel', "Öğretmen, grafikteki “Beğenmedim” diyen öğrencilerden görüşlerini açıklamalarını istedi." + B + "Öğrencilerden biri hangi açıklamayı yaparsa görüşünü en iyi ifade etmiş olur?" + E,
  'Masalı beğenmedim çünkü tavşanın arkadaşını kandırması bana doğru gelmedi.', [('Beğenmedim, o kadar.', 'Gerekçe yok.'), ('Herkes beğendi diye ben de beğenmeliyim.', 'Kendi görüşünü bildirmiyor.'), ('Masal on dakika sürdü.', 'Bilgi veriyor, görüş değil.')],
  'Görüş, gerekçesi ve metinden bir ayrıntıyla birlikte açıklanmalıdır.', gorsel=C(4)),
# ---------- C05 telefon
S('BG · bilgi', 'kolay', 'görsel', "Görselde öğrencilerin dinledikleri sesli yayın hakkındaki yazışmaları verilmiştir." + B + "Mert’in yayınla ilgili görüşü nedir?" + E,
  'Yayının biraz kısa olduğunu düşünüyor.', [('Yayını çok uzun buluyor.', 'Tersini söylüyor.'), ('Anlatıcının kelimeleri açıklamadığını düşünüyor.', 'Bunu söylemiyor.'), ('Yayını hiç dinlemediğini söylüyor.', 'Böyle bir ifade yok.')],
  'Mert “Bana göre biraz kısaydı.” diyor.', gorsel=C(5)),
S('K9 · doğru-yanlış', 'orta', 'görsel', "Yazışmaya göre şu yargılar yazılmıştır:<br>1. Deniz’in ilk mesajı yayından aktarılan bir bilgidir.<br>2. Deniz, görüşünü bir gerekçeyle desteklemiştir.<br>3. Mert ile Deniz yayın hakkında aynı görüştedir." + B + "Yargıların doğru (D) ya da yanlış (Y) olma sırası hangisidir?" + E,
  'D, D, Y', [('D, Y, Y', 'Deniz “çünkü” ile gerekçe vermiştir.'), ('Y, D, Y', 'Ay’da su izi bulunması yayından aktarılan bilgidir.'), ('D, D, D', 'Mert yayını kısa bulmuştur; görüşleri farklıdır.')],
  'Deniz bilgi aktarıp gerekçeli görüş bildirmiş; Mert farklı düşünmüştür.', gorsel=C(5)),
S('US · uzun şıklı', 'zor', 'görsel', "Yazışmada “Ben” olarak gösterilen öğrenci de yayın hakkındaki görüşünü yazacaktır." + B + "Aşağıdakilerden hangisi gerekçeli bir görüş bildirir?" + E,
  'Bence yayın merak uyandırıcıydı çünkü Ay’daki su izlerinin nasıl bulunduğunu adım adım anlattı.',
  [('Yayında Ay’da su izleri bulunduğu söylendi, ardından başka haberlere geçildi.', 'Görüş değil, içerik aktarımı.'), ('Deniz yayını beğenmiş, Mert ise kısa bulmuş; ben de onlar gibi düşünüyorum.', 'Gerekçe yok, başkalarının görüşü aktarılmış.'), ('Uzaydan Haberler adlı yayın her hafta salı günleri yayımlanıyormuş.', 'Bilgi veriyor.')],
  'Görüş “bence” ile başlıyor ve “çünkü” ile metinden bir gerekçeye dayanıyor.', gorsel=C(5)),
# ---------- C06 kurallar
S('K13 · görüş', 'kolay', 'görsel', "Defterde görüş bildirirken dikkat edilecekler yazılıdır.<br>Selin: “Bence hikâyedeki kahraman çok cesurdu.”" + B + "Selin hangi kurala uymuştur?" + E,
  '1. kural', [('2. kural', 'Selin gerekçe göstermemiştir.'), ('3. kural', 'Selin’in sözünde farklı görüşlere yer yok.'), ('4. kural', 'Selin metinden örnek vermemiştir.')],
  'Selin “bence” ifadesini kullanmıştır.', gorsel=C(6)),
S('K6 · neden-sonuç', 'orta', 'görsel', "Defterdeki 3. kural: “Farklı görüşlere saygı göster.”" + B + "Bu kurala uyulmasının en önemli sonucu hangisidir?" + E,
  'Sohbet kırgınlık olmadan sürer ve herkes düşüncesini rahatça söyler.', [('Herkes aynı görüşü savunmak zorunda kalır.', 'Saygı, aynı düşünmeyi gerektirmez.'), ('Konuşmalar daha kısa sürer.', 'Kuralın amacı bu değildir.'), ('Kimse görüş bildirmez.', 'Tersine, görüş bildirmek kolaylaşır.')],
  'Saygı, farklı düşüncelerin rahatça paylaşılmasını sağlar.', gorsel=C(6)),
S('K10 · hata bulma', 'zor', 'görsel', "Okan dinlediği masal için şöyle dedi: “Bence masal sıkıcıydı.”" + B + "Okan, defterdeki hangi iki kurala uymamıştır?" + E,
  '2. ve 4. kurallara', [('1. ve 2. kurallara', 'Okan “bence” ifadesini kullanmıştır.'), ('1. ve 3. kurallara', '“Bence” kullanılmış; farklı görüşe saygısızlık yok.'), ('3. ve 4. kurallara', 'Saygısız bir ifade yok.')],
  'Okan gerekçe göstermemiş ve masaldan örnek vermemiştir.', gorsel=C(6)),
# ---------- C07 afiş
S('GS · resim okuma', 'kolay', 'görsel', "Afişte okul tiyatrosunda sahnelenen oyun tanıtılmıştır." + B + "Oyunu izleyen bir öğrencinin görüşü hangisi olabilir?" + E,
  'Bence oyunda paylaşmanın önemi çok güzel anlatılmış.', [('Oyunda bir ayı vardır.', 'Bu bir bilgidir.'), ('Oyun okul tiyatrosunda sahnelendi.', 'Bu bir bilgidir.'), ('Ayı kış için bal topladı.', 'Olay aktarımıdır.')],
  'Görüş, kişinin değerlendirmesini içerir.', gorsel=C(7)),
S('K3 · olumsuz kök', 'zor', 'görsel', "Oyunu izleyen öğrenciler görüşlerini panoya yazdı." + B + "Hangisi oyunla ilgili bir görüş <u>değildir</u>?" + E,
  'Ayı, zor günde arkadaşlarından yardım aldı.', [('Ayının değişimi bence çok inandırıcıydı.', 'Değerlendirme içeriyor.'), ('Bana göre oyunun sonu çok duygusaldı.', 'Görüş bildiriyor.'), ('Kostümler oyunu daha eğlenceli yapmış.', 'Değerlendirme içeriyor.')],
  'Arkadaşlarından yardım alması oyundaki bir olaydır; görüş değil.', gorsel=C(7)),
S('K2 · tek doğru', 'orta', 'görsel', "Afişte oyunun konusu anlatılmıştır." + B + "Oyunu izleyen hangi öğrencinin görüşü oyunun ana mesajıyla ilgilidir?" + E,
  'Duru: “Bence oyun, paylaştıkça mutlu olacağımızı çok iyi gösterdi.”', [('Batu: “Bence ayının kostümü çok tüylüydü.”', 'Kostüm, ana mesaj değildir.'), ('Sena: “Bana göre salon biraz soğuktu.”', 'Salonla ilgilidir.'), ('Arda: “Bence oyun çok kısa sürdü.”', 'Süreyle ilgilidir.')],
  'Oyunun ana mesajı paylaşmanın değeridir.', gorsel=C(7)),
# ---------- D1 V01 materyaller
S('GS · resim okuma', 'kolay', 'görsel', "Görselde dört farklı dinleme/izleme ortamı gösterilmiştir." + B + "Hangi öğrencinin sözü bu ortamlardan biriyle ilgili bir görüştür?" + E,
  'Ela: “Bence canlı söyleşi en heyecanlısı çünkü konuşmacıyı karşımda görüyorum.”', [('Tan: “Radyonun düğmeleri vardır.”', 'Bilgi veriyor.'), ('Su: “Telefonla kulaklık kullanılabilir.”', 'Bilgi veriyor.'), ('Efe: “Televizyon ekranı mavidir.”', 'Gözlem; görüş değil.')],
  'Ela tercihini ve gerekçesini söylüyor.', gorsel=D1(1)),
S('T3k · karar', 'orta', 'görsel', "Görseldeki dinleme/izleme ortamlarından biri hakkında görüş bildirilecek." + B + "Hangisi gerekçesiyle birlikte verilmiş bir görüştür?" + E,
  'Bana göre kulaklıkla sesli kitap dinlemek daha iyi çünkü başkalarını rahatsız etmiyorum.', [('Radyo eski bir araçtır.', 'Gerekçeli görüş değil.'), ('Televizyonda belgesel izledim.', 'Olay aktarımı.'), ('Söyleşide bir konuşmacı vardı.', 'Bilgi.')],
  'Görüş “bana göre” ile verilip “çünkü” ile desteklenmiştir.', gorsel=D1(1)),
S('K9 · doğru-yanlış', 'zor', 'görsel', "Görseldeki ortamlarla ilgili şu cümleler yazılmıştır:<br>1. Bence radyo dinlemek hayal gücümü geliştiriyor.<br>2. Görselde bir radyo vardır.<br>3. Bana göre canlı söyleşiler daha öğreticidir." + B + "Görüş bildiren cümleler (G), bilgi veren cümleler (B) ile gösterilirse sıralama hangisi olur?" + E,
  'G, B, G', [('B, B, G', '1. cümle kişisel düşüncedir.'), ('G, G, G', '2. cümle görselde görülebilen bir bilgidir.'), ('G, B, B', '3. cümle “bana göre” ile görüş bildirir.')],
  '“Bence/bana göre” içeren cümleler görüş, görselde doğrulanabilen cümle bilgidir.', gorsel=D1(1)),
# ---------- D1 V02 söyleşi / video
S('GS · resim okuma', 'orta', 'görsel', "Görselin solunda bir öğrenci söyleşide konuşmacıya el kaldırmış, sağında evde video izliyor." + B + "Hangi görüş görseldeki iki durumu karşılaştırarak bildirilmiştir?" + E,
  'Bence söyleşi daha iyi çünkü merak ettiğimi konuşmacıya hemen sorabiliyorum.', [('Kütüphanede kitaplar var.', 'Bilgi veriyor, karşılaştırma yok.'), ('Video izlemek için ekran gerekir.', 'Bilgi.'), ('Konuşmacı beyaz önlük giymiş.', 'Gözlem.')],
  'Görüş iki durumu karşılaştırıyor ve gerekçe içeriyor.', gorsel=D1(2)),
S('K13 · görüş', 'zor', 'görsel', "Görseldeki iki durum hakkında iki öğrenci görüş bildirdi.<br>Ayşe: “Söyleşi daha iyi, çünkü soru sorabiliyorum.”<br>Yusuf: “Video daha iyi, çünkü anlamadığım yeri tekrar izleyebiliyorum.”" + B + "Bu görüşlerle ilgili hangisi doğrudur?" + E,
  'İkisi de görüşünü gerekçelendirmiştir.', [('Yalnız Ayşe’nin görüşü doğrudur.', 'Görüşlerde tek doğru yoktur; ikisi de gerekçelidir.'), ('Yalnız Yusuf gerekçe göstermiştir.', 'Ayşe de gerekçe göstermiştir.'), ('İkisi de bilgi vermiştir.', 'İkisi de tercihlerini söylüyor.')],
  'Farklı görüşler gerekçeli olduğu sürece değerlidir.', gorsel=D1(2)),
S('K7 · sıralama', 'kolay', 'görsel', "Görselin solundaki öğrenci söyleşide elini kaldırmıştır." + B + "Bu öğrenci büyük olasılıkla ne yapmak istemektedir?" + E,
  'Konuşmacıya soru sormak ya da görüşünü söylemek', [('Söyleşiden çıkmak', 'El kaldırma söz istemektir.'), ('Kitap almak', 'Görselde böyle bir durum yok.'), ('Video açmak', 'Sol panelde video yok.')],
  'El kaldırmak söz istemenin işaretidir.', gorsel=D1(2)),
# ---------- D1 V03 kısa / uzun video
S('BG · bilgi', 'orta', 'görsel', "Tablette biri kısa, biri uzun süren iki video gösterilmiştir. Teneffüs 10 dakikadır." + B + "Hangi öğrencinin görüşü bu duruma uygun bir gerekçeye dayanır?" + E,
  'Ceren: “Bence kısa videoyu izlemeliyiz çünkü teneffüste uzun video bitmez.”', [('Barış: “Bence uzun videoyu izleyelim çünkü rengi mavi.”', 'Renk uygun bir gerekçe değil.'), ('Nil: “Video izlemek güzeldir.”', 'Gerekçe yok.'), ('Kaan: “Tabletin ekranı büyük.”', 'Görüş değil, gözlem.')],
  'Ceren süre bilgisine dayanan bir gerekçe göstermiştir.', gorsel=D1(3)),
S('K10 · hata bulma', 'zor', 'görsel', "Görseldeki videolar için Barış şöyle dedi: “Uzun video kesinlikle daha iyidir, başka türlü düşünen yanılıyor.”" + B + "Barış’ın konuşmasındaki sorun nedir?" + E,
  'Görüşünü tek doğru gibi sunmuş, farklı görüşlere saygı göstermemiştir.', [('Görüşünü çok kısa söylemiştir.', 'Asıl sorun kısalık değildir.'), ('Videoların süresini yanlış söylemiştir.', 'Süre söylememiştir.'), ('Görselle ilgisi olmayan bir şey söylemiştir.', 'Videolardan söz ediyor.')],
  '“Başka türlü düşünen yanılıyor” ifadesi farklı görüşlere saygısızlıktır.', gorsel=D1(3)),
S('K8 · boşluk doldurma', 'kolay', 'görsel', "Görseldeki videolardan biri kısa, diğeri uzundur.<br>Lale: “...... kısa video bize daha uygun çünkü teneffüs yakında bitecek.”" + B + "Lale’nin görüş bildirdiğini gösteren hangi ifade boşluğa gelmelidir?" + E,
  'Bana göre', [('Görselde', 'Görüş değil, yer bildirir.'), ('Dün', 'Zaman bildirir.'), ('Tablette', 'Yer bildirir.')],
  '“Bana göre” görüş bildiren bir ifadedir.', gorsel=D1(3)),
# ---------- D1 V05 altyazılı belgesel
S('K2 · tek doğru', 'kolay', 'görsel', "Görselde dede televizyonda kedilerle ilgili altyazılı bir belgesel izliyor." + B + "Dedenin belgesel hakkındaki görüşü hangisi olabilir?" + E,
  '“Altyazı olunca belgeseli daha rahat anladım, bence çok faydalı.”', [('“Belgesel televizyonda yayımlanıyor.”', 'Bilgi.'), ('“Ekranda bir kedi var.”', 'Gözlem.'), ('“Odada bir kanepe bulunuyor.”', 'Belgeselle ilgili değil.')],
  'Görüş, değerlendirme ve gerekçe içerir.', gorsel=D1(5)),
S('US · uzun şıklı', 'orta', 'görsel', "Görseldeki dede belgeseli izledikten sonra torununa görüşünü anlatıyor." + B + "Hangisi belgeselin içeriğine yönelik gerekçeli bir görüştür?" + E,
  'Bence belgesel çok öğreticiydi çünkü kedilerin karanlıkta nasıl gördüğünü ilk kez öğrendim.',
  [('Belgesel akşam yedide başladı ve tam bir saat sürdü, ardından haberler geldi.', 'Zaman bilgisi.'), ('Televizyonun yanında bir kanepe ve bir kitaplık bulunuyordu.', 'Ortam betimlemesi.'), ('Belgeselde kediler gösterildi ve ekranın altında yazılar vardı.', 'Bilgi aktarımı.')],
  'Görüş belgeselin içeriğinden bir gerekçeye dayanıyor.', gorsel=D1(5)),
S('K6 · neden-sonuç', 'zor', 'görsel', "Görseldeki dedenin torunu: “Dedem bu belgeseli çok beğendi çünkü altyazı sayesinde anlatılanları kaçırmadı.” dedi." + B + "Torunun sözünde dedenin görüşünün gerekçesi nedir?" + E,
  'Altyazı sayesinde anlatılanları kaçırmaması', [('Kedileri sevmesi', 'Böyle bir gerekçe söylenmiyor.'), ('Belgeselin uzun olması', 'Söylenmiyor.'), ('Televizyonun büyük olması', 'Söylenmiyor.')],
  '“Çünkü”den sonra gelen bölüm gerekçedir.', gorsel=D1(5)),
# ---------- D18 V04 eğitim videosu
S('GS · resim okuma', 'orta', 'görsel', "Görselde öğretmenin anlattığı bir eğitim videosu ve ekranda bir sütun grafik yer almaktadır." + B + "Videoyu izleyen öğrencinin hangi görüşü görseldeki bir özelliğe dayanır?" + E,
  'Bence grafikteki ok, en önemli bilgiyi fark etmemi kolaylaştırdı.', [('Bence öğretmen çok uzun boyluydu.', 'Görselde öğretmenin boyu anlaşılmıyor.'), ('Bence videoda müzik çok güzeldi.', 'Müzikten söz edilmiyor.'), ('Bence video siyah beyazdı.', 'Görsel renklidir.')],
  'Ok, grafiğin en yüksek sütununu gösteriyor.', gorsel=D18(4)),
S('T3k · karar', 'zor', 'görsel', "Görseldeki eğitim videosunu izleyen iki öğrenci şöyle dedi:<br>Ada: “Grafik olmasa anlamakta zorlanırdım.”<br>Tuna: “Bence grafik gereksizdi, öğretmenin anlatması yeterliydi.”" + B + "Bu iki görüş hakkında hangisi söylenebilir?" + E,
  'Farklı görüşlerdir ve ikisi de videonun aynı ögesiyle ilgilidir.', [('İkisi de aynı görüştedir.', 'Biri grafiği yararlı, diğeri gereksiz buluyor.'), ('Yalnız Ada görüş bildirmiştir.', 'Tuna da “bence” diyerek görüş bildiriyor.'), ('İkisi de videonun süresiyle ilgilidir.', 'Grafikle ilgilidir.')],
  'İki öğrenci grafik hakkında farklı düşünüyor.', gorsel=D18(4)),
S('K9 · doğru-yanlış', 'kolay', 'görsel', "Görseldeki eğitim videosu için şu cümleler yazılmıştır:<br>1. Ekranda bir sütun grafik vardır.<br>2. Videonun köşesinde öğretmen görünmektedir.<br>3. Bence bu video çok sıkıcıdır." + B + "Hangi cümle görüş bildirir?" + E,
  'Yalnız 3', [('Yalnız 1', 'Görselde görülen bir bilgidir.'), ('Yalnız 2', 'Görselde görülen bir bilgidir.'), ('1 ve 3', '1. cümle bilgidir.')],
  '“Bence” ile başlayan 3. cümle kişisel değerlendirmedir.', gorsel=D18(4)),
# ---------- sözel
S('K2 · tek doğru', 'kolay', 'sözel', KUS + B + "Bu metni dinleyen bir öğrencinin görüşü hangisi olabilir?" + E,
  'Bence sulak alanları korumak için hepimiz çaba göstermeliyiz.', [('Leylekler Afrika’ya gider.', 'Metindeki bilgi.'), ('Leylekler göllerde konaklar.', 'Metindeki bilgi.'), ('Göç sonbaharda olur.', 'Metindeki bilgi.')],
  'Görüş, öğrencinin kendi değerlendirmesidir.'),
S('K3 · olumsuz kök', 'orta', 'sözel', KUS + B + "Aşağıdakilerden hangisi bu metinle ilgili bir görüş <u>değildir</u>?" + E,
  'Leylekler dinlenmek için sulak alanlarda konaklar.', [('Bence leylekler çok dayanıklı kuşlar.', 'Görüş.'), ('Bana göre göller kurursa leylekler yollarını değiştirir.', 'Görüş/tahmin.'), ('Kanımca sulak alanlar için kampanya yapılmalı.', 'Görüş.')],
  'Bu cümle metinde geçen bir bilgidir.'),
S('US · uzun şıklı', 'zor', 'sözel', ROB + B + "Bu haberi dinleyen öğrencilerden hangisi görüşünü haberden bir ayrıntıyla desteklemiştir?" + E,
  'Bence robotik kulübü çok yararlı; robotun çöpleri toplaması teknolojinin hayatı kolaylaştırdığını gösteriyor.',
  [('Kulüp her cuma toplanıyor ve öğrenciler orada robot yapıyor, bunu herkes biliyor.', 'Bilgi aktarımı.'), ('Ben de bir gün robot yapmak isterim, robotlar çok güzel oyuncaklardır.', 'Haberden ayrıntı yok.'), ('Robotlar pahalıdır, okulumuzda kulüp kurulmamalıydı diye düşünüyorum.', 'Gerekçe haberden değil.')],
  'Görüş, haberdeki robotun çöp toplaması ayrıntısına dayanıyor.'),
S('K13 · görüş', 'orta', 'sözel', ROB + "<br>Ali: “Bence kulüp her gün toplanmalı.”<br>Ece: “Bana göre cuma yeterli, ders çalışmaya da zaman kalmalı.”" + B + "Hangisi doğrudur?" + E,
  'İki öğrenci farklı görüş bildirmiştir; Ece gerekçe de göstermiştir.', [('İki öğrenci aynı görüştedir.', 'Biri her gün, biri cuma diyor.'), ('Yalnız Ali gerekçe göstermiştir.', 'Ali gerekçe göstermemiştir.'), ('İkisi de bilgi vermiştir.', 'İkisi de görüş bildiriyor.')],
  'Ece “ders çalışmaya zaman kalmalı” gerekçesini ekliyor.'),
S('K7 · sıralama', 'zor', 'sözel', MAS + "<br>Öğretmen, masalla ilgili görüşünü söyleyecek öğrencinin şu adımları izlemesini istiyor: görüşünü söyle → gerekçe göster → masaldan örnek ver." + B + "Hangi konuşma bu sıraya uygundur?" + E,
  'Bence karınca haklıydı; çünkü çalışan kazanır. Nitekim karınca yazın topladıklarıyla kışı rahat geçirdi.', [('Karınca yiyecek topladı. Bence karınca haklıydı.', 'Gerekçe yok, sıra farklı.'), ('Çünkü çalışan kazanır. Bence karınca haklıydı.', 'Sıra ters ve örnek yok.'), ('Masalda ağustosböceği şarkı söyledi.', 'Görüş yok.')],
  'Görüş → gerekçe → örnek sırası izlenmiştir.'),
S('K8 · boşluk doldurma', 'orta', 'sözel', MAS + "<br>Kerem: “Bence karınca ağustosböceğine yardım etmeli ...... herkes hata yapabilir.”" + B + "Boşluğa Kerem’in gerekçesini bağlayacak hangi sözcük gelmelidir?" + E,
  'çünkü', [('ama', 'Karşıtlık bildirir.'), ('veya', 'Seçenek bildirir.'), ('sonra', 'Zaman bildirir.')],
  '“Çünkü” gerekçe bildirir.'),
S('BG · bilgi', 'zor', 'sözel', PAZ + B + "Bu haberi dinleyen öğrencilerden hangisi görüş bildirmiştir?" + E,
  'Ayça: “Bence çocukların katılması diğer insanlara da örnek olmuştur.”', [('Mete: “Etkinlik pazar günü yapıldı.”', 'Bilgi.'), ('Sude: “İki kamyon çöp toplandı.”', 'Bilgi.'), ('Onur: “Etkinlik üç saat sürdü.”', 'Bilgi.')],
  'Ayça’nın sözü kişisel değerlendirmedir.'),
S('K2 · tek doğru', 'orta', 'sözel', PAZ + "<br>Burak: “Bu etkinlik gereksizdi.”" + B + "Burak görüşünü daha iyi ifade etmek için ne yapmalıdır?" + E,
  'Görüşünün gerekçesini açıklamalıdır.', [('Daha yüksek sesle söylemelidir.', 'Ses görüşü güçlendirmez.'), ('Başkalarının görüşünü tekrar etmelidir.', 'Kendi görüşü olmaz.'), ('Haberdeki sayıları ezberlemelidir.', 'Görüşü desteklemez.')],
  'Gerekçesiz görüş eksiktir.'),
S('K6 · neden-sonuç', 'kolay', 'sözel', M("Bir çocuk, parkta düşen yaşlı bir adama hemen yardım etmiş ve onu bankta dinlendirmiş.") + "<br>Ece: “Bence çocuk çok iyi davranmış çünkü zor durumdaki birine yardım etmiş.”" + B + "Ece’nin görüşünün gerekçesi nedir?" + E,
  'Çocuğun zor durumdaki birine yardım etmesi', [('Parkın büyük olması', 'Söylenmiyor.'), ('Adamın yaşlı olması', 'Gerekçe bu değil.'), ('Bankın rahat olması', 'Söylenmiyor.')],
  '“Çünkü”den sonraki bölüm gerekçedir.'),
S('K10 · hata bulma', 'orta', 'sözel', M("Kardelen çiçeği karların arasından çıkan ilk çiçeklerdendir. Soğuğa dayanıklıdır.") + "<br>Arda: “Bence kardelen yazın açan bir çiçektir.”" + B + "Arda’nın sözündeki sorun nedir?" + E,
  'Metindeki bir bilgiyi görüş gibi sunmuş ve yanlış aktarmıştır.', [('Gerekçesini çok uzun anlatmıştır.', 'Gerekçe yok.'), ('Farklı görüşlere saygısızlık etmiştir.', 'Saygısızlık yok.'), ('Görüşünü metinden örnekle desteklemiştir.', 'Örnek yok; bilgi de yanlış.')],
  'Bilgi kanıtlanabilir; görüş kişiseldir. Arda yanlış bilgiyi görüş gibi söylüyor.'),
S('K9 · doğru-yanlış', 'kolay', 'sözel', "Görüş bildirmeyle ilgili şu yargılar yazılmıştır:<br>1. Görüşler kişiden kişiye değişebilir.<br>2. Görüş bildirirken gerekçe göstermek gerekir.<br>3. Bizden farklı düşünenlerle alay edebiliriz." + B + "Yargıların doğru (D) ya da yanlış (Y) olma sırası hangisidir?" + E,
  'D, D, Y', [('D, Y, Y', 'Gerekçe göstermek gerekir.'), ('Y, D, Y', 'Görüşler kişiden kişiye değişir.'), ('D, D, D', 'Farklı görüşlerle alay edilmez.')],
  'Görüşler farklı olabilir, gerekçelendirilmeli, saygıyla karşılanmalıdır.'),
S('US · uzun şıklı', 'kolay', 'sözel', M("Dinlediğimiz şiirde şair, annesinin elini tutup çarşıda gezdiği çocukluk günlerini özlemle anlatıyor.") + B + "Bu şiiri dinleyen öğrencinin görüşü hangisi olabilir?" + E,
  'Şiir bana kendi annemi ve onunla geçirdiğim güzel günleri hatırlattı.',
  [('Şiir, şairin çocukluk günlerini anlatan dizelerden oluşuyor.', 'Bilgi.'), ('Şair, annesiyle birlikte çarşıda gezdiğini söylüyor.', 'İçerik aktarımı.'), ('Şiirde çarşı ve anne sözcükleri geçiyor.', 'Bilgi.')],
  'Görüş, şiirin dinleyende uyandırdığı kişisel düşünce/duygudur.'),
S('T3k · karar', 'kolay', 'sözel', "Sınıfta izlenen bir çizgi film hakkında konuşulurken Elif, Can’ın görüşüne katılmıyor." + B + "Elif ne demelidir?" + E,
  '“Senin düşünceni anlıyorum ama ben farklı düşünüyorum çünkü...”', [('“Sen hiçbir şey anlamamışsın!”', 'Kaba.'), ('“Sus, ben konuşacağım!”', 'Saygısız.'), ('“Seninle konuşmuyorum.”', 'İletişimi koparır.')],
  'Karşı görüş saygıyla ve gerekçeyle bildirilir.'),
S('K2 · tek doğru', 'zor', 'sözel', "Sınıfta dinlenen “Su Damlasının Yolculuğu” adlı metin hakkında öğrenciler görüş bildirdi." + B + "Hangi görüş dinlenen metinle ilgili değildir?" + E,
  'Bence teneffüsler daha uzun olmalı.', [('Bence metin suyun döngüsünü çok güzel anlatmış.', 'Metinle ilgili.'), ('Bana göre damlanın konuşması metni eğlenceli yapmış.', 'Metinle ilgili.'), ('Bence metinden sonra su israfına daha çok dikkat edeceğim.', 'Metinle ilgili.')],
  'Teneffüs süresi metinle ilgili değildir.'),
]

O_ = [
O('belgesel', 'kolay', "Görseldeki dede belgeseli izlemiştir.", [("Belgesel hakkında dedenin söyleyebileceği bir görüş yazınız.", 2, 'Bence altyazı çok faydalıydı.', 'Görüş 2 p.'), ("Bu görüşe bir gerekçe ekleyiniz.", 2, 'Çünkü sesi duyamadığım yerleri okuyarak anladım.', 'Gerekçe 2 p.')], gorsel=D1(5)),
O('film yorumu', 'kolay', "Yorum kartlarını inceleyiniz.", [("Bilgi veren iki kartı yazınız.", 2, 'Ali, Defne', 'Her biri 1 p.'), ("Can’ın kartını gerekçeli bir görüşe dönüştürünüz.", 2, 'Film güzeldi çünkü ...', 'Gerekçe 2 p.')], gorsel=C(1)),
O('puan tablosu', 'kolay', "Tabloyu inceleyiniz.", [("Belgesele en düşük puanı kim vermiştir?", 1, 'Kerem', '1 p.'), ("Siz bu belgesele kaç puan verirdiniz? Gerekçesiyle yazınız.", 3, 'Gerekçeli puan', 'Puan 1 p., gerekçe 2 p.')], gorsel=C(2)),
O('saygılı karşı görüş', 'kolay', "Sohbeti inceleyiniz.", [("Zeynep’in sözünü saygılı biçimde yeniden yazınız.", 3, 'Sana katılmıyorum çünkü...', 'Saygılı dil 2 p., gerekçe 1 p.')], gorsel=C(3)),
O('anket', 'kolay', "Grafiği inceleyiniz.", [("Masalı beğenmeyen kaç öğrenci vardır?", 1, '2', '1 p.'), ("Kararsız bir öğrenci görüşünü nasıl açıklayabilir? Bir cümle yazınız.", 2, 'Bazı bölümleri beğendim ama...', '2 p.')], gorsel=C(4)),
O('sesli yayın', 'orta', "Yazışmayı inceleyiniz.", [("Deniz ve Mert’in görüşleri arasındaki farkı yazınız.", 2, 'Deniz öğretici, Mert kısa buluyor.', '2 p.'), ("Siz bu yayını dinleseydiniz neyi merak ederdiniz? Görüşünüzle yazınız.", 2, 'Açık uçlu', '2 p.')], gorsel=C(5)),
O('kurallar', 'orta', "Defterdeki kuralları inceleyiniz.", [("Dört kurala da uyan bir görüş cümlesi yazınız (dinlediğiniz bir masal hakkında).", 4, 'Bence ... çünkü ... Örneğin ...', 'Her kural 1 p.')], gorsel=C(6)),
O('tiyatro', 'orta', "Afişteki oyunu izlediğinizi düşününüz.", [("Oyun hakkında bir görüşünüzü gerekçesiyle yazınız.", 2, 'Bence ... çünkü ...', '2 p.'), ("Oyunun mesajına katılıyor musunuz? Neden?", 2, 'Evet, paylaşmak...', '2 p.')], gorsel=C(7)),
O('söyleşi-video', 'orta', "Görseldeki iki durumu inceleyiniz.", [("Hangisini tercih edersiniz? Gerekçesiyle yazınız.", 2, 'Açık uçlu', '2 p.'), ("Sizinle farklı düşünen bir arkadaşınıza saygılı bir cevap yazınız.", 2, 'Seni anlıyorum ama...', '2 p.')], gorsel=D1(2)),
O('kısa-uzun', 'orta', "Görseldeki iki videoyu ve teneffüs süresini düşününüz.", [("Teneffüste hangi videoyu izlemek daha uygundur? Görüşünüzü gerekçesiyle yazınız.", 3, 'Kısa video, çünkü süre yetmez.', 'Seçim 1 p., gerekçe 2 p.')], gorsel=D1(3)),
O('materyal', 'zor', "Görseldeki dört dinleme/izleme ortamını inceleyiniz.", [("En çok tercih ettiğiniz ortam hakkında görüşünüzü gerekçe ve örnekle yazınız.", 4, 'Bence ... çünkü ... örneğin ...', 'Görüş 1, gerekçe 2, örnek 1 p.')], gorsel=D1(1)),
O('eğitim videosu', 'zor', "Görseldeki eğitim videosunu izlediğinizi düşününüz.", [("Grafiğin videoya katkısı hakkında görüşünüzü yazınız.", 2, 'Bence grafik ... kolaylaştırdı.', '2 p.'), ("Videonun geliştirilmesi için bir öneride bulununuz.", 2, 'Açık uçlu', '2 p.')], gorsel=D18(4)),
O('leylekler', 'zor', KUS, [("Metinle ilgili bir bilgi ve bir görüş cümlesi yazınız.", 2, 'Bilgi: Leylekler Afrika’ya gider. Görüş: Bence...', 'Her biri 1 p.'), ("Sulak alanların korunmasıyla ilgili görüşünüzü gerekçesiyle yazınız.", 2, 'Açık uçlu', '2 p.')]),
O('masal', 'zor', MAS, [("Karınca ağustosböceğine yardım etmeli mi? Görüşünüzü gerekçe ve masaldan örnekle yazınız.", 4, 'Açık uçlu', 'Görüş 1, gerekçe 2, örnek 1 p.')]),
O('temizlik', 'zor', PAZ, [("Habere bir görüş bildiriniz.", 2, 'Bence ...', '2 p.'), ("“Bu etkinlik gereksizdi.” diyen bir arkadaşınıza saygılı ve gerekçeli bir cevap yazınız.", 2, 'Seni anlıyorum ama ... çünkü ...', '2 p.')]),
]

derle(kod=KOD, cikti='Dinledikleriyle/izledikleriyle ilgili görüşlerini ifade eder.', ders='Türkçe', ders_kod='turkce',
      ders_klasor='turkce', konu='Görüş ifade etme', T=T, O_=O_, seed=419, gorsel_hedef=0.6, sinif=4,
      not_='4. sınıf, 2019 programı; 4 şık. Dinleme/izleme metinleri kökte verilmiştir.')
