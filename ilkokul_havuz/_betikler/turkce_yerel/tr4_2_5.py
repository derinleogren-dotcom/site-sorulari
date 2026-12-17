# T.4.2.5 Sınıf içindeki tartışma ve konuşmalara katılır · 4. sınıf Türkçe · 50 test + 15 OYSS
import sys; sys.path.insert(0, '/home/user/tr4_betik')
from yerel import derle
from sozel3 import S, O
from tr4_ciz import *
KOD = 'T.4.2.5'
G = 'gorseller/turkce/5/'
K1 = G + 'T.K.5.1/T5_K1_V07.png'
K4 = lambda n: G + f'T.K.5.4/T5_K4_V{n:02d}.png'
K20 = G + 'T.K.5.20/T5_K20_V06.png'
K3 = lambda n: G + f'T.K.5.3/T5_K3_V{n:02d}.png'
C = lambda n: f'gorseller/turkce/4/{KOD}/{KOD}_C{n:02d}.png'
B = "<br><b>"; E = "</b>"

not_defteri(C(1), 'Sınıf tartışması kurallarımız', ['Söz almak için el kaldır.', 'Konuşanın sözünü kesme.', 'Görüşünü gerekçesiyle söyle.', 'Farklı düşüncelere saygı göster.', 'Konunun dışına çıkma.'])
diyalog(C(2), [('Öğretmen', 'Bugünkü konumuz: Teneffüsler daha uzun olmalı mı?'),
               ('Ali', 'Bence olmalı, çünkü oyun oynayıp dinleniyoruz ve derse daha dikkatli dönüyoruz.'),
               ('Zeynep', 'Ali, bir dakika, yanlış söylüyorsun, sen hep oyun istiyorsun zaten!'),
               ('Kerem', 'Ali’ye katılmıyorum; teneffüs uzarsa okul geç biter. Ama dinlenmenin önemli olduğunu kabul ediyorum.')], baslik='Sınıf tartışması')
tablo(C(3), ['Öğrenci', 'Söz alma sayısı', 'Sözü kesilen / kesen'], [['Ece', '2', '—'], ['Can', '7', '3 kez söz kesti'], ['Defne', '0', '—'], ['Mert', '3', '—']], baslik='Tartışma gözlem tablosu')

telefon(C(4), [('Ece', 'Sınıf gezisi için müze mi, hayvanat bahçesi mi? Fikirlerinizi yazın.'), ('Can', 'Müze! Başka seçenek kabul etmiyorum!!!'),
               ('Ben', 'Bence hayvanat bahçesi olabilir, çünkü fen dersinde hayvanları işliyoruz.'), ('Nil', 'İkisinin de iyi yanları var; oylama yapalım mı?')], baslik='Sınıf grubu')

T = [
# ---------- C01 kurallar
S('K2 · tek doğru', 'kolay', 'görsel', "Görselde sınıf tartışması kuralları yazılıdır." + B + "Tartışmada konuşmak isteyen öğrenci önce ne yapmalıdır?" + E,
  'El kaldırıp söz istemelidir.', [('Hemen konuşmaya başlamalıdır.', '1. kurala aykırı.'), ('Arkadaşının sözünü kesmelidir.', '2. kurala aykırı.'), ('Sessizce sınıftan çıkmalıdır.', 'İlgisiz.')],
  '1. kural: Söz almak için el kaldır.', gorsel=C(1)),
S('K10 · hata bulma', 'orta', 'görsel', "Tartışmada Duru, “Hayvanat bahçeleri gerekli mi?” konusu konuşulurken dünkü maçı anlatmaya başladı." + B + "Duru defterdeki hangi kurala uymamıştır?" + E,
  '5. kural', [('1. kural', 'Söz alıp almadığı belirtilmemiş.'), ('2. kural', 'Söz kesmemiş.'), ('4. kural', 'Saygısızlık yok.')],
  'Konunun dışına çıkmıştır.', gorsel=C(1)),
S('K6 · neden-sonuç', 'zor', 'görsel', "Defterdeki 3. kural: “Görüşünü gerekçesiyle söyle.”" + B + "Bu kuralın tartışmaya katkısı nedir?" + E,
  'Görüşlerin neden savunulduğu anlaşılır ve tartışma daha verimli olur.', [('Tartışma daha kısa sürer.', 'Amaç bu değil.'), ('Herkes aynı görüşe sahip olur.', 'Gerekçe aynı düşündürmez.'), ('Kimse söz almaz.', 'İlgisiz.')],
  'Gerekçe, düşüncenin anlaşılmasını sağlar.', gorsel=C(1)),
# ---------- C02 diyalog
S('K2 · tek doğru', 'kolay', 'görsel', "Görselde bir sınıf tartışması verilmiştir." + B + "Hangi öğrenci tartışma kurallarına uymamıştır?" + E,
  'Zeynep', [('Ali', 'Gerekçeli görüş bildirmiş.'), ('Kerem', 'Saygılı karşı çıkmış.'), ('Öğretmen', 'Konuyu açmış.')],
  'Zeynep sözü kesip kişiyi suçlamıştır.', gorsel=C(2)),
S('K13 · görüş', 'orta', 'görsel', "Tartışmadaki Kerem’in konuşması için:<br>Ece: “Kerem, Ali’ye katılmasa da onun haklı yönünü kabul etmiş.”<br>Can: “Kerem, Ali’ye tamamen katılmıştır.”" + B + "Hangisi doğrudur?" + E,
  'Yalnız Ece’nin', [('Yalnız Can’ın', 'Kerem “katılmıyorum” diyor.'), ('İkisinin de', 'Can yanılıyor.'), ('Hiçbirinin', 'Ece haklı.')],
  'Kerem farklı görüşünü saygıyla, karşı görüşün haklı yönünü kabul ederek söylüyor.', gorsel=C(2)),
S('US · uzun şıklı', 'zor', 'görsel', "Tartışmadaki Zeynep, Ali’ye katılmıyor ama kurallara uygun konuşmak istiyor." + B + "Zeynep’in söylemesi gereken söz hangisidir?" + E,
  'Ali’nin sözü bitince el kaldırıp “Ben farklı düşünüyorum; teneffüs uzarsa ders süresi kısalır.” demelidir.',
  [('Ali konuşurken araya girip “Yanlış söylüyorsun!” diye bağırmalıdır.', 'Söz kesme.'), ('Hiç konuşmayıp tartışma bitince Ali’ye küsmelidir.', 'Katılım yok.'), ('Ali’nin oyun sevmesiyle alay ederek görüşünü söylemelidir.', 'Saygısız.')],
  'Söz alma, gerekçe ve saygı kuralları uygulanır.', gorsel=C(2)),
# ---------- C03 gözlem tablosu
S('GR · tablo okuma', 'kolay', 'görsel', "Tabloda bir tartışmada öğrencilerin söz alma durumları gösterilmiştir." + B + "Tartışmaya hiç katılmayan öğrenci kimdir?" + E,
  'Defne', [('Ece', '2 kez söz aldı.'), ('Can', '7 kez.'), ('Mert', '3 kez.')],
  'Defne’nin söz alma sayısı 0’dır.', gorsel=C(3)),
S('K10 · hata bulma', 'orta', 'görsel', "Tabloya göre Can en çok söz alan öğrencidir." + B + "Can’ın tartışmadaki davranışıyla ilgili sorun nedir?" + E,
  'Arkadaşlarının sözünü kesmiş, başkalarına yeterince söz bırakmamıştır.', [('Hiç konuşmamıştır.', '7 kez konuşmuş.'), ('Görüşü yanlıştır.', 'Tablo bunu göstermez.'), ('Söz almıştır.', 'Söz almak sorun değil.')],
  'Tablo 3 kez söz kestiğini gösterir.', gorsel=C(3)),
S('T3k · karar', 'zor', 'görsel', "Öğretmen tabloya bakarak bir sonraki tartışmayı daha dengeli yapmak istiyor." + B + "En uygun karar hangisidir?" + E,
  'Her öğrenciye sırayla söz verip Defne gibi sessiz kalanları da katılmaya cesaretlendirmek', [('Yalnızca Can’ın konuşmasına izin vermek', 'Dengesiz.'), ('Tartışmaları tamamen kaldırmak', 'Çözüm değil.'), ('Defne’yi konuşmadığı için cezalandırmak', 'Uygun değil.')],
  'Söz hakkı adil dağıtılmalıdır.', gorsel=C(3)),
# ---------- K1 V07 yuvarlak masa
S('GS · resim okuma', 'kolay', 'görsel', "Görselde öğrenciler yuvarlak masa çevresinde tartışıyor; iki konuşma balonu üst üste binmiş, bir kız elini kaldırmış bekliyor." + B + "Elini kaldıran kız ne yapıyor?" + E,
  'Söz almak için sırasını bekliyor.', [('Sınıftan çıkmak istiyor.', 'Tartışmada söz bekliyor.'), ('Arkadaşını selamlıyor.', 'İlgisiz.'), ('Konuşanların sözünü kesiyor.', 'Bekliyor.')],
  'El kaldırmak söz istemektir.', gorsel=K1),
S('K6 · neden-sonuç', 'orta', 'görsel', "Görselde iki konuşma balonu birbirinin üstüne binmiştir." + B + "Bu durumun tartışmaya etkisi nedir?" + E,
  'Aynı anda konuşulduğu için söylenenler anlaşılmaz.', [('Tartışma daha düzenli olur.', 'Ters.'), ('Herkes daha iyi duyar.', 'Ters.'), ('Konu netleşir.', 'Ters.')],
  'Aynı anda konuşmak iletişimi bozar.', gorsel=K1),
S('K9 · doğru-yanlış', 'zor', 'görsel', "Görselle ilgili şu yargılar yazılmıştır:<br>1. Bazı öğrenciler aynı anda konuşmaktadır.<br>2. Bir öğrenci söz hakkı beklemektedir.<br>3. Tartışma kurallara tamamen uygun yürümektedir." + B + "Yargıların doğru (D) ya da yanlış (Y) olma sırası hangisidir?" + E,
  'D, D, Y', [('D, Y, Y', 'Kız el kaldırıp bekliyor.'), ('Y, D, Y', 'Balonlar çakışıyor.'), ('D, D, D', 'Aynı anda konuşmak kurala aykırı.')],
  'Çakışan balonlar kural ihlalini gösterir.', gorsel=K1),
# ---------- K4 V01 röportaj
S('GS · resim okuma', 'orta', 'görsel', "Görselde bir öğrenci buğday tarlasında çiftçiye soru soruyor; arkada traktör var." + B + "Öğrencinin sorabileceği konuya uygun soru hangisidir?" + E,
  '“Buğdayı ne zaman ekip ne zaman hasat ediyorsunuz?”', [('“En sevdiğiniz çizgi film hangisi?”', 'Konuya uygun değil.'), ('“Uzaya gittiniz mi?”', 'İlgisiz.'), ('“Neden traktörünüz kırmızı değil?”', 'Traktör kırmızı; anlamsız.')],
  'Soru ortama ve kişinin uzmanlığına uygun olmalıdır.', gorsel=K4(1)),
S('K8 · boşluk doldurma', 'zor', 'görsel', "Görseldeki öğrenci çiftçiye soru sorarken önce şöyle dedi: “İyi günler, ben 4. sınıf öğrencisiyim. ...... birkaç soru sorabilir miyim?”" + B + "Boşluğa hangisi gelmelidir?" + E,
  'Size buğday tarımıyla ilgili', [('Hemen bana', 'Kaba.'), ('Traktörünüzü almak için', 'Amaç değil.'), ('Sınıfımızın teneffüsüyle ilgili', 'Çiftçiyle ilgisiz.')],
  'Konuyu ve amacı nazikçe belirtmek gerekir.', gorsel=K4(1)),
# ---------- K4 V02 müze
S('K2 · tek doğru', 'kolay', 'görsel', "Görselde müzede rehber piramit maketini anlatıyor; bir kız parmağını kaldırmış." + B + "Kız ne zaman soru sormalıdır?" + E,
  'Rehber ona söz verdiğinde', [('Rehber konuşurken araya girerek', 'Söz kesmek.'), ('Hiç sormamalıdır.', 'Soru sormak öğrenmeyi destekler.'), ('Müzeden çıktıktan sonra bağırarak', 'Uygun değil.')],
  'Söz verildiğinde sorulur.', gorsel=K4(2)),
S('BG · bilgi', 'orta', 'görsel', "Görseldeki müze gezisinde sorulan bir soru: “Piramitler ne kadar sürede yapılmış?”" + B + "Bu soru hangi amaçla sorulmuştur?" + E,
  'Bilgi edinmek', [('Rehberi eleştirmek', 'Eleştiri yok.'), ('Konudan sapmak', 'Konu piramit.'), ('Şaka yapmak', 'Ciddi bir soru.')],
  'Konuyla ilgili bilgi isteyen bir soru.', gorsel=K4(2)),
# ---------- K4 V03 doktor
S('K13 · görüş', 'orta', 'görsel', "Görselde hastanede bir çocuk doktora soru soruyor, annesi yanında." + B + "Çocuğun doktora soru sormasıyla ilgili hangisi doğrudur?" + E,
  'Merak ettiğini sormak, durumunu anlamasına yardım eder.', [('Çocuklar doktora soru soramaz.', 'Sorabilir.'), ('Sadece annesi konuşmalıdır.', 'Çocuk da katılabilir.'), ('Soru sormak saygısızlıktır.', 'Uygun dille sorulursa değildir.')],
  'Konuşmalara uygun biçimde katılmak her yerde değerlidir.', gorsel=K4(3)),
S('US · uzun şıklı', 'zor', 'görsel', "Görseldeki çocuk doktora ilacıyla ilgili bir şey sormak istiyor." + B + "En uygun soru hangisidir?" + E,
  '“Bu ilacı günde kaç kez ve yemekten önce mi sonra mı içmeliyim?”',
  [('“İlaç, ilaç, ilaç... Ne yapacağım şimdi bilmiyorum, söyleyin işte!”', 'Dağınık ve kaba.'), ('“Siz doktor musunuz, emin misiniz, başka doktora gitsem mi?”', 'Saygısız.'), ('“Hastanenin kantininde hangi yiyecekler satılıyor?”', 'Konu dışı.')],
  'Açık, kısa, konuya uygun ve nazik soru.', gorsel=K4(3)),
# ---------- K4 V04 bilim insanı
S('GS · resim okuma', 'kolay', 'görsel', "Görselde sınıfa gelen bir bilim insanı teleskobun yanında; öğrenciler ona doğru ellerini uzatmış." + B + "Öğrenciler büyük olasılıkla ne yapmak istiyor?" + E,
  'Bilim insanına soru sormak', [('Teneffüse çıkmak', 'İlgisiz.'), ('Teleskobu kırmak', 'İlgisiz.'), ('Sınıfı terk etmek', 'İlgisiz.')],
  'Konuk konuşmacıya soru sormak için söz istiyorlar.', gorsel=K4(4)),
S('K7 · sıralama', 'orta', 'görsel', "Görseldeki öğrencilerin hepsi aynı anda soru sormak istiyor." + B + "Konuşmanın düzenli olması için hangi sıra izlenmelidir?" + E,
  'Bilim insanı birini seçer → o öğrenci sorar → cevap dinlenir → sıradaki öğrenciye geçilir', [('Herkes aynı anda sorar → cevap beklenir', 'Karışıklık.'), ('Cevap verilir → sonra soru sorulur', 'Ters.'), ('Öğrenciler kendi aralarında konuşur → bilim insanı bekler', 'Saygısız.')],
  'Söz sırasıyla konuşulur.', gorsel=K4(4)),
S('K3 · olumsuz kök', 'zor', 'görsel', "Görseldeki konuk bilim insanıyla yapılan konuşmada hangisi <u>uygun değildir</u>?" + B + "Doğru cevap hangisidir?" + E,
  'Başka bir arkadaşın sorduğu soruyu hemen ardından aynen tekrar sormak', [('Teleskopla ilgili merak edilen bir şeyi sormak', 'Uygun.'), ('Cevabı dikkatle dinlemek', 'Uygun.'), ('Konuşma sonunda teşekkür etmek', 'Uygun.')],
  'Dinlemediğini gösterir ve zamanı boşa harcar.', gorsel=K4(4)),
# ---------- K4 V05 telefon nine
S('K2 · tek doğru', 'orta', 'görsel', "Görselin solunda bir kız telefonla konuşuyor, sağında köy evinde hasta görünen ninesi telefonu kulağında tutuyor." + B + "Kızın ninesiyle konuşmasında en uygun soru hangisidir?" + E,
  '“Nineciğim, nasılsın? İlaçlarını alabiliyor musun?”', [('“Neden hep hastasın?”', 'Kırıcı.'), ('“Bana ne zaman hediye alacaksın?”', 'Duruma uygun değil.'), ('“Telefonu kapatıyorum.”', 'İlgisiz.')],
  'Kişinin durumuna uygun, ilgili bir soru.', gorsel=K4(5)),
S('K6 · neden-sonuç', 'kolay', 'görsel', "Görseldeki kız ninesine hâlini hatırını sordu." + B + "Bunun ninesi üzerindeki olası etkisi nedir?" + E,
  'Önemsendiğini hissedip sevinir.', [('Daha çok hastalanır.', 'İlgisiz.'), ('Kızar.', 'Sevgi gösterisi kızdırmaz.'), ('Telefonu kapatır.', 'İlgisiz.')],
  'İlgi göstermek ilişkileri güçlendirir.', gorsel=K4(5)),
# ---------- K4 V06 kütüphane
S('BG · bilgi', 'kolay', 'görsel', "Görselde bir çocuk kütüphanede elindeki listeyi görevliye göstererek bir şey soruyor." + B + "Çocuğun kütüphanede konuşurken dikkat etmesi gereken nedir?" + E,
  'Alçak sesle ve nazikçe konuşmak', [('Yüksek sesle konuşmak', 'Kütüphane sessiz bir yer.'), ('Görevliye hiç bakmamak', 'Göz teması kurulmalı.'), ('Selam vermeden soru sormak', 'Nezaket gereği selam verilir.')],
  'Kütüphanede alçak ses kullanılır.', gorsel=K4(6)),
S('T3k · karar', 'orta', 'görsel', "Görseldeki çocuğun listesindeki kitap kütüphanede yok." + B + "Görevli bunu söyleyince çocuğun en uygun tepkisi hangisidir?" + E,
  '“Peki, benzer bir kitap önerebilir misiniz? Teşekkür ederim.”', [('“Bu kütüphane hiçbir işe yaramıyor!”', 'Kaba.'), ('Hiçbir şey demeden çıkıp gitmek', 'Nezaketsiz.'), ('Görevliye kitabı bulana kadar bağırmak', 'Uygun değil.')],
  'Nazik ve çözüm arayan bir tepki.', gorsel=K4(6)),
# ---------- K20 V06 mesafe
S('GS · resim okuma', 'kolay', 'görsel', "Görselin solunda iki öğrenci birbirine çok yakın durmuş (çarpı işareti), sağında aralarında mesafe var (onay işareti)." + B + "Görselin mesajı nedir?" + E,
  'Konuşurken karşımızdakiyle uygun bir mesafe bırakmalıyız.', [('Konuşurken çok yaklaşmalıyız.', 'Çarpı işaretli.'), ('Konuşurken birbirimize sırtımızı dönmeliyiz.', 'Görselde yok.'), ('Mesafenin önemi yoktur.', 'Görsel önemli olduğunu gösterir.')],
  'Uygun kişisel mesafe karşıdakini rahatsız etmez.', gorsel=K20),
S('K10 · hata bulma', 'zor', 'görsel', "Tartışma sırasında Okan, görselin sol panelindeki gibi arkadaşının yüzüne çok yaklaşarak konuştu." + B + "Bu davranışın sorunu nedir?" + E,
  'Karşısındakini rahatsız eder ve baskı kuruyormuş gibi algılanır.', [('Sesi duyulmaz.', 'Yakınlık sesi engellemez.'), ('Görüşü gerekçesiz olur.', 'İlgisiz.'), ('Konu dışına çıkar.', 'İlgisiz.')],
  'Kişisel alana saygı gösterilmelidir.', gorsel=K20),
# ---------- K3 V01 amaçlar
S('K9 · doğru-yanlış', 'orta', 'görsel', "Görseldeki dört panelde farklı amaçlarla konuşan öğrenciler vardır. Şu yargılar yazılmıştır:<br>1. Küreyi gösteren öğrenci bilgi vermektedir.<br>2. Dinleyicilerin karşısında konuşan çocuk eğlendiriyor olabilir.<br>3. Bütün panellerdeki konuşmaların amacı aynıdır." + B + "Yargıların doğru (D) ya da yanlış (Y) olma sırası hangisidir?" + E,
  'D, D, Y', [('D, Y, Y', '2. yargı olasıdır.'), ('Y, D, Y', 'Küre bilgi vermeyi simgeler.'), ('D, D, D', 'Amaçlar farklıdır.')],
  'Konuşmalar farklı amaçlarla yapılır.', gorsel=K3(1)),
# ---------- K3 V02 betimleme
S('K2 · tek doğru', 'orta', 'görsel', "Görselde bir öğrenci şövaledeki manzara resmini arkadaşlarına anlatıyor; arkadaşları resme bakıyor." + B + "Dinleyen bir arkadaşın konuşmaya katılırken sorabileceği uygun soru hangisidir?" + E,
  '“Resimdeki gölü neden mavinin farklı tonlarıyla boyadın?”', [('“Resim yapmak sıkıcı değil mi?”', 'Kırıcı.'), ('“Yarın hava nasıl olacak?”', 'Konu dışı.'), ('“Senin resmin benimkinden kötü.”', 'Kaba.')],
  'Soru konuyla ilgili ve saygılıdır.', gorsel=K3(2)),
# ---------- K3 V04 kitap tanıtımı
S('K13 · görüş', 'zor', 'görsel', "Görselde bir öğrenci sınıfa bir kitabı tanıtıyor; panoda kitabın kapağı ve beş yıldız var.<br>Ayşe: “Ben bu kitabı sevmedim, ama tanıtımın çok düzenliydi.”<br>Yusuf: “Kitabı beğenmeyen konuşmamalı.”" + B + "Hangisi sınıf konuşmalarına katılma kurallarına uygundur?" + E,
  'Ayşe’nin tutumu', [('Yusuf’un tutumu', 'Farklı görüşler de söylenebilir.'), ('İkisinin de tutumu', 'Yusuf’un görüşü kurala aykırı.'), ('Hiçbirinin tutumu', 'Ayşe uygun.')],
  'Farklı görüş saygıyla söylenebilir.', gorsel=K3(4)),
# ---------- K3 V05 kurbağa
S('K8 · boşluk doldurma', 'orta', 'görsel', "Görselde bir öğrenci kurbağanın yaşam döngüsünü anlatıyor. Bir arkadaşı söz alıp: “Yumurtadan sonra gelen ...... aşamasını biraz daha açıklar mısın?” dedi." + B + "Boşluğa hangisi gelmelidir?" + E,
  'iribaş', [('kelebek', 'Kurbağanın döngüsünde yok.'), ('koza', 'Kelebekte olur.'), ('tohum', 'Bitkide olur.')],
  'Kurbağa: yumurta → iribaş → yavru → ergin.', gorsel=K3(5)),
# ---------- sözel
S('K3 · olumsuz kök', 'kolay', 'sözel', "Sınıf tartışmasına katılırken hangisi <u>yapılmamalıdır</u>?" + B + "Doğru cevap hangisidir?" + E,
  'Arkadaşımızın görüşüyle alay etmek', [('Söz alarak konuşmak', 'Yapılmalı.'), ('Görüşü gerekçelendirmek', 'Yapılmalı.'), ('Konuşanı dinlemek', 'Yapılmalı.')],
  'Farklı görüşlere saygı gösterilir.'),
S('K8 · boşluk doldurma', 'kolay', 'sözel', "Ece arkadaşının görüşüne katılmadığında şöyle dedi: “Düşüncene ...... duyuyorum ama ben farklı düşünüyorum.”" + B + "Boşluğa hangisi gelmelidir?" + E,
  'saygı', [('öfke', 'Uygun değil.'), ('korku', 'Anlamsız.'), ('özlem', 'Anlamsız.')],
  'Saygılı karşı çıkma ifadesi.'),
S('K7 · sıralama', 'kolay', 'sözel', "Bir tartışmaya katılırken: 1. Görüşünü gerekçesiyle söyle 2. El kaldırıp söz al 3. Konuşanı sonuna kadar dinle" + B + "Doğru sıra hangisidir?" + E,
  '3 → 2 → 1', [('1 → 2 → 3', 'Önce dinlenir.'), ('2 → 1 → 3', 'Önce dinlemek gerekir.'), ('1 → 3 → 2', 'Söz almadan konuşulmaz.')],
  'Dinle → söz al → görüş bildir.'),
S('US · uzun şıklı', 'kolay', 'sözel', "Sınıfta “Okulda cep telefonu kullanılmalı mı?” konusu tartışılıyor." + B + "Hangisi tartışmaya uygun bir katılımdır?" + E,
  'Bence kullanılmamalı, çünkü derste dikkatimizi dağıtabilir.',
  [('Dün yeni bir oyun indirdim, çok güzel, herkese öneririm.', 'Konu dışı.'), ('Bu konu çok saçma, tartışmaya gerek yok.', 'Saygısız.'), ('Bilmiyorum, ne derseniz o.', 'Görüş yok.')],
  'Görüş + gerekçe.'),
S('GR · tablo okuma', 'orta', 'sözel', "Bir tartışmada oylama yapıldı: “Sınıf kütüphanesi kurulsun” 18, “Kurulmasın” 6, “Kararsız” 4." + B + "Tartışmaya katılan öğrenci sayısı kaçtır?" + E,
  '28', [('24', 'Kararsızlar eklenmemiş.'), ('18', 'Yalnız evet diyenler.'), ('22', 'Yanlış toplama.')],
  '18 + 6 + 4 = 28.'),
S('K6 · neden-sonuç', 'orta', 'sözel', "Tartışmada Mert, kendi görüşünün yanlış olduğunu anlayınca “Haklısın, bu konuda yanılmışım.” dedi." + B + "Bu davranış neyi gösterir?" + E,
  'Açık fikirli olduğunu ve başkalarının görüşlerini dikkate aldığını', [('Tartışmayı kaybettiğini ve üzüldüğünü', 'Olumsuz değil.'), ('Hiç dinlemediğini', 'Dinlemiş.'), ('Kaba olduğunu', 'Nazik.')],
  'Yanlışını kabul etmek olgun bir tutumdur.'),
S('BG · bilgi', 'zor', 'sözel', "Tartışma sonunda öğretmen, farklı görüşlerin ortak noktalarını özetledi." + B + "Bunun amacı nedir?" + E,
  'Tartışmadan ortak bir sonuç çıkarmak', [('Kazananı ilan etmek', 'Amaç ortak sonuç.'), ('Tartışmayı uzatmak', 'Ters.'), ('Öğrencileri susturmak', 'İlgisiz.')],
  'Tartışma ortak sonuca ulaşmayı amaçlar.'),
S('K2 · tek doğru', 'zor', 'sözel', "Sessiz bir öğrenci olan Defne, tartışmada konuşmak istiyor ama çekiniyor." + B + "Arkadaşlarının en uygun davranışı hangisidir?" + E,
  'Ona söz sırası verip dikkatle dinlemek', [('Defne yerine konuşmak', 'Söz hakkını elinden alır.'), ('Defne konuşurken gülmek', 'Kırıcı.'), ('Defne’ye hiç söz vermemek', 'Adil değil.')],
  'Herkesin katılımı desteklenmelidir.'),
S('K9 · doğru-yanlış', 'zor', 'sözel', "Tartışmayla ilgili şu yargılar yazılmıştır:<br>1. Tartışmada amaç her zaman karşımızdakini yenmektir.<br>2. Gerekçeli görüş daha ikna edicidir.<br>3. Söz kesmek tartışmayı düzenler." + B + "Yargıların doğru (D) ya da yanlış (Y) olma sırası hangisidir?" + E,
  'Y, D, Y', [('D, D, Y', 'Amaç yenmek değil, fikir alışverişidir.'), ('Y, D, D', 'Söz kesmek düzeni bozar.'), ('Y, Y, Y', 'Gerekçeli görüş ikna edicidir.')],
  'Tartışma, saygılı fikir alışverişidir.'),
S('T3k · karar', 'kolay', 'sözel', "Sınıfta konuşma sırası Kaan’a geldi ama o konuyu dinlemediği için ne diyeceğini bilmiyor." + B + "Kaan ne yapmalıdır?" + E,
  'Dürüstçe konuyu kaçırdığını söyleyip kısaca anlatılmasını istemeli', [('Rastgele bir şey söylemeli', 'Konu dışı olur.'), ('Arkadaşına kızmalı', 'Uygun değil.'), ('Sınıftan çıkmalı', 'Çözüm değil.')],
  'Dürüstlük ve dinleme önemlidir.'),
S('BG · bilgi', 'kolay', 'görsel', "Görselde sınıf grubunda gezi yeri tartışılıyor." + B + "Tartışmanın konusu nedir?" + E,
  'Sınıf gezisinin nereye yapılacağı', [('Sınavın tarihi', 'Yazışmada yok.'), ('Teneffüs süresi', 'Yazışmada yok.'), ('Okul kıyafeti', 'Yazışmada yok.')],
  'Ece müze mi, hayvanat bahçesi mi diye soruyor.', gorsel=C(4)),
S('K10 · hata bulma', 'orta', 'görsel', "Yazışmadaki Can’ın mesajı incelenmiştir." + B + "Can’ın mesajındaki sorun nedir?" + E,
  'Farklı görüşlere kapalıdır ve gerekçe göstermemiştir.', [('Konu dışıdır.', 'Konuyla ilgili.'), ('Çok uzundur.', 'Kısa.'), ('Oylama önermiştir.', 'Oylamayı Nil önerdi.')],
  '“Başka seçenek kabul etmiyorum” saygısızdır, gerekçe de yok.', gorsel=C(4)),
S('K13 · görüş', 'zor', 'görsel', "Yazışmadaki Nil’in mesajı için:<br>Ada: “Nil iki görüşü de dikkate alıp ortak karar için yol önermiş.”<br>Efe: “Nil tartışmadan kaçmış, kendi görüşünü saklamış.”" + B + "Hangi değerlendirme daha yerindedir?" + E,
  'Ada’nın', [('Efe’nin', 'Nil çözüm öneriyor, kaçmıyor.'), ('İkisinin de', 'Efe yanılıyor.'), ('Hiçbirinin', 'Ada haklı.')],
  'Oylama önerisi uzlaşmacı bir katılımdır.', gorsel=C(4)),
S('T3k · karar', 'kolay', 'görsel', "Görseldeki öğrenci manzara resmini anlatırken arkadaşlarından biri bir şey sormak istiyor." + B + "Bu arkadaş ne zaman sormalıdır?" + E,
  'Anlatım bitince ya da konuşmacı soru istediğinde', [('Konuşmacı tam konuşurken araya girerek', 'Söz kesmek.'), ('Hiç sormamalı', 'Katılım önemli.'), ('Ertesi gün bağırarak', 'Uygun değil.')],
  'Soru, uygun zamanda sorulur.', gorsel=K3(2)),
S('K6 · neden-sonuç', 'zor', 'görsel', "Görseldeki kitap tanıtımının sonunda dinleyiciler sorular sordu, tanıtım yapan öğrenci cevapladı." + B + "Bu soru-cevap bölümünün yararı nedir?" + E,
  'Dinleyiciler merak ettiklerini öğrenir, konuşma karşılıklı ve canlı olur.', [('Tanıtım gereksiz uzar.', 'Amaç bu değil.'), ('Dinleyiciler sıkılır.', 'Genellikle ilgi artar.'), ('Kitap kötü görünür.', 'İlgisiz.')],
  'Konuşmaya katılım karşılıklı iletişim sağlar.', gorsel=K3(4)),
S('US · uzun şıklı', 'orta', 'görsel', "Görseldeki kurbağa sunumunu dinleyen Selin, bir şeyi anlamadığını fark etti." + B + "Selin’in sunuma en uygun katılımı hangisidir?" + E,
  'Sunum bitince el kaldırıp “İribaş nasıl kurbağaya dönüşüyor, biraz açıklar mısın?” diye sormak.',
  [('Sunumun ortasında “Anlamadım, baştan anlat!” diye bağırmak.', 'Söz kesme.'), ('Hiçbir şey sormadan sunumu anlamamış olarak bitirmek.', 'Katılım yok.'), ('Yanındaki arkadaşına sunum boyunca fısıldayarak sormak.', 'Dikkati dağıtır.')],
  'Uygun zamanda, açık ve nazik soru.', gorsel=K3(5)),
S('K2 · tek doğru', 'zor', 'görsel', "Görseldeki öğrenci çiftçiyle konuşurken çiftçi hasat zamanını anlattı; öğrenci cevabı tam anlamadı." + B + "Öğrencinin konuşmaya katılırken yapacağı en uygun şey hangisidir?" + E,
  '“Anladığım kadarıyla buğdayı yazın biçiyorsunuz, doğru mu?” diye anladığını kontrol etmek', [('Anlamış gibi başını sallayıp geçmek', 'Yanlış anlama sürer.'), ('Konuyu değiştirmek', 'Sorun çözülmez.'), ('Çiftçiye kötü anlattığını söylemek', 'Kaba.')],
  'Anladığını özetleyip sormak etkin katılımdır.', gorsel=K4(1)),
S('K7 · sıralama', 'orta', 'görsel', "Görseldeki hastanede çocuk doktorla konuşuyor." + B + "Konuşmanın doğru sırası hangisidir?" + E,
  'Selam vermek → sorusunu sormak → cevabı dinlemek → teşekkür etmek', [('Teşekkür etmek → selam vermek → soru sormak', 'Teşekkür sonda.'), ('Soru sormak → selam vermek → çıkmak', 'Selam önce.'), ('Cevabı dinlemek → soru sormak → selam vermek', 'Ters.')],
  'Nezaket kurallarına uygun konuşma sırası.', gorsel=K4(3)),
S('K3 · olumsuz kök', 'zor', 'sözel', "Bir sınıf tartışmasında öğretmen Arda’nın görüşünü sordu. Arda’nın konuşmasında hangisi <u>bulunmamalıdır</u>?" + B + "Doğru cevap hangisidir?" + E,
  'Kendisinden farklı düşünen arkadaşına lakap takmak', [('“Bence” diyerek görüşünü belirtmek', 'Bulunabilir.'), ('Görüşünü bir örnekle desteklemek', 'Bulunabilir.'), ('Önceki konuşmacının haklı yönünü kabul etmek', 'Bulunabilir.')],
  'Kişiye yönelik saygısızlık tartışmada yer almaz.'),
]

O_ = [
O('kurallar', 'kolay', "Defterdeki kuralları inceleyiniz.", [("En önemli bulduğunuz kuralı ve nedenini yazınız.", 2, 'Açık uçlu', '2 p.'), ("Listeye eklemek istediğiniz bir kural yazınız.", 2, 'Göz teması kur.', '2 p.')], gorsel=C(1)),
O('tartışma', 'kolay', "Görseldeki tartışmayı inceleyiniz.", [("Zeynep’in hatasını yazınız.", 2, 'Söz kesti, suçladı', '2 p.'), ("Konu hakkında kendi görüşünüzü gerekçesiyle yazınız.", 2, 'Açık uçlu', '2 p.')], gorsel=C(2)),
O('gözlem', 'kolay', "Tabloyu inceleyiniz.", [("Hiç konuşmayan öğrenci kim?", 1, 'Defne', '1 p.'), ("Can’a bir öneride bulununuz.", 3, 'Söz kesme, sıra bekle', '3 p.')], gorsel=C(3)),
O('yuvarlak masa', 'kolay', "Görseldeki tartışmayı inceleyiniz.", [("Görseldeki kural ihlalini yazınız.", 2, 'Aynı anda konuşma', '2 p.'), ("Doğru davranan öğrenciyi açıklayınız.", 2, 'El kaldıran kız', '2 p.')], gorsel=K1),
O('röportaj', 'kolay', "Görseldeki çiftçiyle konuştuğunuzu düşününüz.", [("Ona soracağınız iki soru yazınız.", 2, 'Açık uçlu', '2 p.'), ("Konuşmayı nasıl bitirirsiniz?", 2, 'Teşekkür ederim.', '2 p.')], gorsel=K4(1)),
O('müze', 'orta', "Görseldeki müze gezisini düşününüz.", [("Rehbere sorabileceğiniz bir soru yazınız.", 2, 'Açık uçlu', '2 p.'), ("Soru sormak için hangi kurala uyarsınız?", 2, 'El kaldırıp beklemek', '2 p.')], gorsel=K4(2)),
O('bilim insanı', 'orta', "Görseldeki konuk bilim insanını düşününüz.", [("Teleskopla ilgili bir soru yazınız.", 2, 'Açık uçlu', '2 p.'), ("Herkes aynı anda sorarsa ne olur?", 2, 'Karışıklık', '2 p.')], gorsel=K4(4)),
O('kütüphane', 'orta', "Görseldeki kütüphane sahnesini düşününüz.", [("Görevliyle yapacağınız kısa konuşmayı yazınız.", 4, 'Merhaba... teşekkürler', 'Selam 1, soru 2, teşekkür 1 p.')], gorsel=K4(6)),
O('mesafe', 'orta', "Görseldeki iki paneli inceleyiniz.", [("Hangi panel doğrudur? Neden?", 2, 'Sağ; uygun mesafe', '2 p.'), ("Çok yakın konuşmak neden rahatsız eder?", 2, 'Kişisel alan', '2 p.')], gorsel=K20),
O('resim', 'orta', "Görseldeki resim anlatımını dinlediğinizi düşününüz.", [("Konuşmacıya bir soru yazınız.", 2, 'Açık uçlu', '2 p.'), ("Konuşmacıya olumlu bir geri bildirim yazınız.", 2, 'Açık uçlu', '2 p.')], gorsel=K3(2)),
O('kitap', 'zor', "Görseldeki kitap tanıtımını düşününüz.", [("Kitabı beğenmeyen biri görüşünü nasıl söylemeli? Bir cümle yazınız.", 2, 'Saygılı karşı görüş', '2 p.'), ("Tanıtım yapan arkadaşa bir soru yazınız.", 2, 'Açık uçlu', '2 p.')], gorsel=K3(4)),
O('telefon', 'zor', "Sınıfta “Okulda cep telefonu kullanılmalı mı?” tartışılıyor.", [("Görüşünüzü iki gerekçeyle yazınız.", 3, 'Açık uçlu', 'Görüş 1, gerekçe 2 p.'), ("Karşı görüşe bir cevap yazınız.", 1, 'Açık uçlu', '1 p.')]),
O('oylama', 'zor', "Oylama: Kurulsun 18, Kurulmasın 6, Kararsız 4.", [("Katılan sayısını yazınız.", 1, '28', '1 p.'), ("Kararsızları ikna etmek için bir konuşma cümlesi yazınız.", 3, 'Açık uçlu', '3 p.')]),
O('yanılma', 'zor', "Tartışmada görüşünüzün yanlış olduğunu anladınız.", [("Ne dersiniz?", 2, 'Haklısın, yanılmışım.', '2 p.'), ("Bu davranış neden değerlidir?", 2, 'Açık fikirlilik', '2 p.')]),
O('sessiz arkadaş', 'zor', "Arkadaşınız tartışmada çekiniyor.", [("Onu nasıl cesaretlendirirsiniz?", 2, 'Söz veririz, dinleriz.', '2 p.'), ("Herkesin katılımı tartışmaya ne katar?", 2, 'Farklı bakış açıları', '2 p.')]),
]

derle(kod=KOD, cikti='Sınıf içindeki tartışma ve konuşmalara katılır.', ders='Türkçe', ders_kod='turkce',
      ders_klasor='turkce', konu='Tartışma ve konuşmalara katılma', T=T, O_=O_, seed=425, gorsel_hedef=0.6, sinif=4,
      not_='4. sınıf, 2019 programı; 4 şık.')
