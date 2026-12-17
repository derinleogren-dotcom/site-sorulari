# T.4.1.8 Dinlediklerine/izlediklerine farklı başlıklar önerir · 4. sınıf Türkçe · 50 test + 15 OYSS
import sys; sys.path.insert(0, '/home/user/tr4_betik')
from yerel import derle
from sozel3 import S, O
from tr4_ciz import *
KOD = 'T.4.1.8'
G = 'gorseller/turkce/5/'
K9 = lambda n: G + f'T.K.5.9/T5_K9_V{n:02d}.png'
K6 = lambda n: G + f'T.K.5.6/T5_K6_V{n:02d}.png'
C = lambda n: f'gorseller/turkce/4/{KOD}/{KOD}_C{n:02d}.png'
B = "<br><b>"; E = "</b>"
def M(t): return "<i>Dinleme metni:</i> “" + t + "”"

sutun(C(1), ['Minik\nKahraman', 'Kuş', 'Bir\nCumartesi', 'Ağaçtaki\nYuva'], [12, 2, 3, 9], baslik='Sınıfın başlık oylaması', ybaslik='Oy sayısı')
diyalog(C(2), [('Öğretmen', 'Dinlediğimiz hikâyede Ayşe, okul yolunda bulduğu yavru kediyi sahiplendi ve ona Pamuk adını verdi. Siz bu hikâyeye hangi başlığı koyardınız?'),
               ('Kerem', '“Kedi.” Kısa olsun.'), ('Ece', '“Yolda Bulunan Dost.”'), ('Yusuf', '“Ayşe’nin Okulu.”')], baslik='Başlık önerileri')
kartlar(C(3), [('Giriş', 'Elif’in sınıfı bir köy okuluna mektup yazdı.'), ('Gelişme', 'Köydeki öğrenciler cevap yazdı; mektuplaşma aylarca sürdü.'),
               ('Sonuç', 'Yıl sonunda iki sınıf buluştu ve birlikte fidan diktiler.')], sutun=3, baslik='Dinlenen hikâyenin planı · Başlık: ?', kart_h=150, fs=10.5)
not_defteri(C(4), 'İyi bir başlık nasıl olmalı?', ['Metnin konusunu ya da ana fikrini yansıtmalı.', 'Kısa ve akılda kalıcı olmalı.',
            'Dinleyenin merakını uyandırabilir.', 'Metinde olmayan bir şeyi anlatmamalı.'])

afis(C(5), 'Belgesel Gösterimi', ['Bir plastik şişe, çöpe atıldıktan sonra', 'nereye gider? Fabrikada nasıl yeni bir', 'oyuncağa ya da tişörte dönüşür?', 'Kısa belgeselde bu yolculuğu izleyeceğiz.'], alt='Cuma 10.00 · Okul salonu · Başlık: ?', renk=2)
telefon(C(6), [('Deniz', 'Dün radyoda bir program dinledim. Bir köpek, karda kaybolan sahibini kokusunu izleyerek bulmuş!'), ('Ben', 'Çok etkileyici! Sahibi ne yapmış?'), ('Deniz', 'Köpeğine sarılmış, ona hayatını borçlu olduğunu söylemiş.')], baslik='Sınıf grubu')
kartlar(C(7), [('1. sahne', 'Mahalledeki parkın salıncakları kırık, çimenler kurumuş.'), ('2. sahne', 'Çocuklar ve aileleri hafta sonu toplanıp parkı onarıyor.'), ('3. sahne', 'Park yeniden rengârenk; çocuklar neşeyle oynuyor.')], sutun=3, baslik='İzlenen kısa filmin sahneleri', kart_h=150, fs=10.5)
tablo(C(8), ['Öğrenci', 'Önerdiği başlık', 'Konuyu yansıtıyor mu?', 'Kısa mı?'], [['Aslı', 'Kar Altındaki Dost', 'Evet', 'Evet'], ['Mert', 'Köpek', 'Kısmen', 'Evet'], ['Selin', 'Bir Köpeğin Karda Sahibini Kokusundan Bulup Kurtarması', 'Evet', 'Hayır'], ['Tuna', 'Radyodaki Şarkılar', 'Hayır', 'Evet']], baslik='Başlık önerileri değerlendirme tablosu')

YAG = M("Ali sabah pencereden baktı; gökyüzü kapkaraydı. Annesi ‘Bugün yağmur yağacak, şemsiyeni al.’ dedi. Ali önce dinlemedi. Öğle arasında sağanak başlayınca sırılsıklam oldu. Ertesi gün şemsiyesini hiç unutmadı.")
KIT = M("Elif kütüphanede kapağında eski bir kale olan bir kitap buldu. Kitapta bir kalenin gizli odasında yüzyıllardır saklanan bir haritanın hikâyesi anlatılıyordu. Elif kitabı bir günde bitirdi.")
TOH = M("Can, öğretmeninin verdiği bezelye tohumunu saksıya ekti. Her gün suladı, güneşe koydu. İlk hafta hiçbir şey olmadı. Can sabırla bekledi. Üçüncü hafta saksıda yeşil bir filiz belirdi.")
DON = M("Sıcak bir yaz günü Defne sahilde dondurma aldı. Arkadaşlarıyla konuşmaya dalınca dondurması erimeye başladı. Damlalar kuma düştü, külah boşaldı. Defne bir dahaki sefere sohbetten önce dondurmasını yemeye karar verdi.")
GOC = M("Sonbahar gelmişti. Ağaçların yaprakları sararıyor, kuşlar sürüler hâlinde güneye uçuyordu. Emre kuşları gösterip ‘Onlar sıcak yerlere gidiyor, demek ki kış yaklaşıyor.’ dedi.")
ZAM = "<i>İzlenen çizgi filmde:</i> “Ali, okul müzesindeki renkli halkanın içine adım atınca kendini yüz yıl önce açılan ilk okulun önünde buldu. Eski sınıfları, mürekkep hokkalarını ve taş tahtaları gördü. Geri döndüğünde öğrendiklerini sınıfına anlattı.”"
BUL = M("Emre ile Zeynep çimenlikte uzanmış gökyüzüne bakıyordu. Bir bulut tavşana, bir başkası yelkenli gemiye benziyordu. Rüzgâr esince tavşan uzadı, gemi dağıldı. İkisi saatlerce bulutlardan hikâyeler uydurdu.")
GEZ = M("Zeynep, sınıfa kendi hayal ettiği gezegeni anlattı: ‘Benim gezegenim mor renkli. Çevresinde turuncu bir halka var. Üzerinde ağaçlar ve dev bir şelale bulunuyor. Orada herkes ağaç diker, kimse çöp atmaz.’")

T = [
# ---------- K9 V01 yağmur
S('K2 · tek doğru', 'kolay', 'görsel', YAG + B + "Bu metne en uygun başlık hangisidir?" + E,
  'Unutulan Şemsiye', [('Güneşli Bir Gün', 'Metinde yağmur yağıyor.'), ('Annemin Mutfağı', 'Metin mutfağı anlatmıyor.'), ('Okulda Spor Günü', 'Metinde spor yok.')],
  'Metin, şemsiyesini almayan Ali’nin ıslanmasını anlatıyor.', gorsel=K9(1)),
S('K13 · görüş', 'orta', 'görsel', YAG + "<br>Ece: “Başlık ‘Sırılsıklam Bir Öğle’ olabilir.”<br>Kerem: “Başlık ‘Annemi Dinlemeliydim’ olabilir.”" + B + "Hangi öğrencinin önerisi metne uygundur?" + E,
  'İkisinin de', [('Yalnız Ece', 'Kerem’in başlığı da metnin ana fikrini yansıtır.'), ('Yalnız Kerem', 'Ece’nin başlığı da metindeki olayı yansıtır.'), ('Hiçbirinin', 'İki başlık da metinle ilgili.')],
  'Bir metne farklı başlıklar önerilebilir: biri olayı, biri ana fikri öne çıkarıyor.', gorsel=K9(1)),
S('K10 · hata bulma', 'zor', 'görsel', YAG + "<br>Yusuf bu metne “Pencereden Bakan Çocuk” başlığını önerdi." + B + "Yusuf’un başlığının eksikliği nedir?" + E,
  'Metnin asıl olayını değil, başındaki küçük bir ayrıntıyı yansıtmaktadır.', [('Çok uzun bir başlıktır.', 'Başlık üç kelimedir.'), ('Metinde hiç geçmeyen bir şeyi anlatmaktadır.', 'Ali pencereden bakıyor; bu metinde var.'), ('Başlıkta yazım yanlışı vardır.', 'Yazım doğru.')],
  'Pencereden bakmak bir ayrıntıdır; metin şemsiyeyi almayıp ıslanmayı anlatıyor.', gorsel=K9(1)),
# ---------- K9 V02 kale kitabı
S('K2 · tek doğru', 'orta', 'görsel', KIT + B + "Elif’in okuduğu kitaba hangi başlık uygun olur?" + E,
  'Kaledeki Gizli Harita', [('Kütüphanede Bir Gün', 'Bu, Elif’in kitabı bulduğu yeri anlatır; kitabın konusunu değil.'), ('Yaz Tatili', 'Kitapta tatil yok.'), ('Kayıp Kedi', 'Kitapta kedi yok.')],
  'Kitapta kalenin gizli odasındaki haritanın hikâyesi anlatılıyor.', gorsel=K9(2)),
S('K8 · boşluk doldurma', 'kolay', 'görsel', KIT + "<br>Elif kitabın konusunu yansıtan bir başlık önerdi: “Kalenin ...... Odası”" + B + "Boşluğa hangisi gelmelidir?" + E,
  'Gizli', [('Kalabalık', 'Metinde kalabalık bir oda yok.'), ('Aydınlık', 'Metinde odanın aydınlığından söz edilmiyor.'), ('Küçük', 'Odanın boyutundan söz edilmiyor.')],
  'Metinde “gizli oda” ifadesi geçiyor.', gorsel=K9(2)),
# ---------- K9 V03 tohum
S('US · uzun şıklı', 'orta', 'görsel', TOH + B + "Bu metne ana fikrini yansıtan bir başlık konacak. Hangisi en uygundur?" + E,
  'Sabrın Yeşil Meyvesi',
  [('Bezelye Nasıl Pişirilir?', 'Metin yemek tarifini anlatmıyor.'), ('Öğretmenimin Masası', 'Masa metinde geçmiyor.'), ('Kışın Saksı Bakımı', 'Metinde mevsimden söz edilmiyor.')],
  'Can’ın sabırla bekleyip filizi görmesi “sabır” ana fikrini veriyor.', gorsel=K9(3)),
S('K3 · olumsuz kök', 'zor', 'görsel', TOH + B + "Aşağıdakilerden hangisi bu metne başlık olarak <u>uygun değildir</u>?" + E,
  'Bezelye Çorbası', [('Saksıdaki Filiz', 'Metnin sonucunu yansıtıyor.'), ('Can’ın Tohumu', 'Metnin kahramanını ve konusunu yansıtıyor.'), ('Bekledikçe Büyüyen Umut', 'Ana fikri yansıtıyor.')],
  'Metinde yemek yapılmıyor; bezelye çorbası metinle ilgili değil.', gorsel=K9(3)),
# ---------- K9 V04 dondurma
S('K2 · tek doğru', 'kolay', 'görsel', DON + B + "Bu metne en uygun başlık hangisidir?" + E,
  'Eriyen Dondurma', [('Denizde Yüzme', 'Metinde yüzme yok.'), ('Kumdan Kale', 'Metinde kale yapılmıyor.'), ('Kış Tatili', 'Olay yaz günü geçiyor.')],
  'Metnin olayı dondurmanın erimesidir.', gorsel=K9(4)),
S('K6 · eşleştirme', 'orta', 'görsel', DON + "<br>1. Olayı yansıtan başlık<br>2. Yeri yansıtan başlık<br>3. Ana fikri yansıtan başlık<br>a. Sahilde Bir Gün<br>b. Önce Dondurma, Sonra Sohbet<br>c. Damla Damla Eriyen Külah" + B + "Başlık türleri önerilerle nasıl eşleşir?" + E,
  '1-c, 2-a, 3-b', [('1-a, 2-c, 3-b', '“Sahilde” bir yer bildirir.'), ('1-b, 2-a, 3-c', 'Ana fikir, Defne’nin çıkardığı derstir.'), ('1-c, 2-b, 3-a', 'Yer başlığı “Sahilde Bir Gün”dür.')],
  'Eriyen külah olayı, sahil yeri, “önce dondurma” ise çıkarılan dersi yansıtır.', gorsel=K9(4)),
# ---------- K9 V05 göç
S('K2 · tek doğru', 'orta', 'görsel', GOC + B + "Bu metne hangi başlık uygun olur?" + E,
  'Kuşlar Kışı Haber Veriyor', [('Yaz Geldi', 'Sonbahar anlatılıyor; kış yaklaşıyor.'), ('Emre’nin Bisikleti', 'Metinde bisiklet yok.'), ('Ormanda Yangın', 'Metinde yangın yok.')],
  'Emre, güneye uçan kuşlara bakıp kışın yaklaştığını söylüyor.', gorsel=K9(5)),
S('K9 · doğru-yanlış', 'zor', 'görsel', GOC + "<br>1. “Sonbahar Göçü” bu metne uygun bir başlıktır.<br>2. “Emre ve Kuşlar” bu metne uygun bir başlıktır.<br>3. “Yazın Gelişi” bu metne uygun bir başlıktır." + B + "Yargıların doğru (D) ya da yanlış (Y) olma sırası hangisidir?" + E,
  'D, D, Y', [('D, D, D', 'Metin yazın değil, kışın gelişini anlatıyor.'), ('D, Y, Y', '“Emre ve Kuşlar” metnin kişisini ve konusunu yansıtır.'), ('Y, D, Y', 'Kuşların sonbaharda göçü metinde anlatılıyor.')],
  'İlk iki başlık uygun; yaz metinde yok.', gorsel=K9(5)),
S('GS · resim okuma', 'kolay', 'görsel', GOC + B + "Görseldeki düşünce balonunda kar yağışı vardır. Bu ayrıntıdan yararlanılarak hangi başlık önerilebilir?" + E,
  'Kış Kapıda', [('Sıcak Yaz Günleri', 'Kar, yazı değil kışı gösterir.'), ('Bahar Çiçekleri', 'Kar baharı göstermez.'), ('Deniz Kıyısında', 'Görselde deniz yok.')],
  'Kar yağışı kışın yaklaştığını düşündürür.', gorsel=K9(5)),
# ---------- K6 V01 zaman makinesi
S('K2 · tek doğru', 'orta', 'görsel', ZAM + B + "Çizgi filme uygun başlık hangisidir?" + E,
  'Geçmişe Açılan Kapı', [('Uzaya Yolculuk', 'Ali uzaya değil, geçmişe gidiyor.'), ('Okulda Spor Şenliği', 'Çizgi filmde spor yok.'), ('Denizin Altındaki Şehir', 'Çizgi filmde deniz yok.')],
  'Renkli halka Ali’yi yüz yıl öncesine götürüyor.', gorsel=K6(1)),
S('US · uzun şıklı', 'zor', 'görsel', ZAM + " Öğretmen, çizgi filme hem merak uyandıran hem de konuyu yansıtan bir başlık önerilmesini istedi." + B + "Hangisi bu iki özelliği birlikte taşır?" + E,
  'Yüz Yıl Önceki Okulda Bir Gün',
  [('Ali', 'Konuyu yansıtmaz, merak uyandırmaz.'), ('Mürekkep Hokkası', 'Yalnızca bir ayrıntıyı yansıtır.'), ('Okul Müzesinin Kapı Saatleri', 'Çizgi filmde böyle bir bilgi yok.')],
  'Başlık, olayın zamanını ve yerini söyleyerek merak uyandırıyor.', gorsel=K6(1)),
S('BG · bağlam', 'kolay', 'görsel', ZAM + " Görselde Ali, içinde eski bir bina ve bir asker görünen renkli halkaya doğru yürüyor." + B + "Görsele bakarak çizgi filme hangi başlık önerilebilir?" + E,
  'Zaman Halkası', [('Renkli Balonlar', 'Halka bir balon değildir.'), ('Bahçede Oyun', 'Görselde bahçe yok.'), ('Kayıp Kalem', 'Görselde kalem yok.')],
  'Ali’yi geçmişe götüren renkli halka, “zaman halkası” başlığını düşündürür.', gorsel=K6(1)),
# ---------- K6 V04 bulutlar
S('K2 · tek doğru', 'zor', 'görsel', BUL + B + "Metne en uygun başlık hangisidir?" + E,
  'Bulutlardaki Hikâyeler', [('Tavşanın Havucu', 'Tavşan bir buluttur; havuç yok.'), ('Yelkenli Gemi Yarışı', 'Gemi bir buluttur; yarış yok.'), ('Çimleri Biçmek', 'Metinde çim biçilmiyor.')],
  'İki çocuk bulutlara bakarak hikâyeler uyduruyor.', gorsel=K6(4)),
S('K7 · sıralama', 'orta', 'görsel', BUL + "<br>Öğrenciler başlık önerdi:<br>1. Rüzgârın Dağıttığı Gemi<br>2. Gökyüzündeki Tavşan<br>3. Emre ile Zeynep" + B + "Başlıklar metnin bütününü yansıtma bakımından en çoktan en aza nasıl sıralanır?" + E,
  '3, 2, 1', [('1, 2, 3', 'Gemi yalnız bir bulut; en az yansıtan başlıktır.'), ('2, 3, 1', 'Kişi adları metnin tamamını kapsıyor.'), ('3, 1, 2', 'Tavşan, dağılan gemiye göre daha çok anlatılıyor.')],
  'Kişileri söyleyen başlık bütünü kapsar; tavşan ve gemi tek tek ayrıntıdır, gemi en kısa anılır.', gorsel=K6(4)),
# ---------- K6 V05 hayalî gezegen
S('K2 · tek doğru', 'kolay', 'görsel', GEZ + B + "Zeynep’in anlatımına uygun başlık hangisidir?" + E,
  'Benim Hayal Gezegenim', [('Dünyamızın Haritası', 'Zeynep gerçek bir yer anlatmıyor.'), ('Şelalede Piknik', 'Şelale yalnızca bir ayrıntı.'), ('Mor Boyalar', 'Renk ayrıntıdır.')],
  'Zeynep hayal ettiği gezegeni anlatıyor.', gorsel=K6(5)),
S('K13 · görüş', 'zor', 'görsel', GEZ + "<br>Ayşe: “‘Ağaç Diken Gezegen’ başlığı, anlatımın mesajını da yansıtır.”<br>Yusuf: “‘Turuncu Halka’ başlığı, anlatımın bütününü yansıtır.”" + B + "Hangi öğrencinin söylediği doğrudur?" + E,
  'Yalnız Ayşe', [('Yalnız Yusuf', 'Halka yalnızca bir ayrıntıdır.'), ('İkisinin de', 'Yusuf’un başlığı bütünü yansıtmaz.'), ('Hiçbirinin', 'Ayşe’nin başlığı doğaya saygı mesajını yansıtır.')],
  'Anlatımın sonunda herkesin ağaç diktiği söyleniyor; bu bir mesajdır.', gorsel=K6(5)),
# ---------- C01 oylama
S('GR · grafik', 'kolay', 'grafik', M("Küçük bir serçe, fırtınada ağaçtan düşen yavru kuşları korumak için bütün gece kanatlarını açıp bekledi.") + " Sınıf bu metne önerilen başlıkları oyladı." + B + "En çok oyu alan başlık hangisidir?" + E,
  'Minik Kahraman', [('Ağaçtaki Yuva', '9 oyla ikinci.'), ('Bir Cumartesi', 'Yalnız 3 oy aldı.'), ('Kuş', 'En az oyu aldı.')],
  'Minik Kahraman 12 oyla en yüksek sütundur.', gorsel=C(1)),
S('GR · grafik', 'orta', 'grafik', "Sınıf, fırtınada yavrularını koruyan serçeyi anlatan metne önerilen başlıkları oyladı." + B + "Grafiğe göre oylamaya kaç öğrenci katılmıştır?" + E,
  '26', [('24', 'Toplam 12 + 2 + 3 + 9 = 26.'), ('21', 'Bütün sütunlar toplanmalı.'), ('12', 'Bu yalnız en çok oy alan başlığın oyudur.')],
  '12 + 2 + 3 + 9 = 26.', gorsel=C(1)),
S('K10 · hata bulma', 'zor', 'grafik', "Sınıf, fırtınada yavrularını koruyan serçeyi anlatan metne önerilen başlıkları oyladı. Öğretmen “Bir Cumartesi” başlığının neden az oy aldığını sordu." + B + "Bu başlığın en önemli eksikliği nedir?" + E,
  'Metnin konusunu ya da mesajını yansıtmaması', [('Çok uzun olması', 'İki kelimelik kısa bir başlık.'), ('Yazım yanlışı içermesi', 'Yazımı doğru.'), ('Kahramanın adını içermesi', 'Başlıkta kahraman adı yok.')],
  'Metinde cumartesiden söz edilmiyor; başlık konuyla ilgisiz.', gorsel=C(1)),
# ---------- C02 diyalog
S('K13 · görüş', 'kolay', 'görsel', "Öğretmen dinlenen hikâye için başlık istedi; öğrenciler önerilerini söyledi." + B + "Hangi öğrencinin önerisi hikâyeyi en iyi yansıtır?" + E,
  'Ece', [('Kerem', '“Kedi” kısa ama hikâyenin olayını yansıtmıyor.'), ('Yusuf', 'Hikâye okulu anlatmıyor.'), ('Hiçbiri', 'Ece’nin önerisi hikâyeyi yansıtıyor.')],
  '“Yolda Bulunan Dost” bulunan kediyi ve dostluğu yansıtır.', gorsel=C(2)),
S('T3k · karar', 'orta', 'görsel', "Öğretmen dinlenen hikâye için başlık istedi; öğrenciler önerilerini söyledi. Kerem, başlığını geliştirmek istiyor." + B + "Kerem başlığını nasıl değiştirirse hikâyeye daha uygun olur?" + E,
  '“Pamuk’un Yeni Evi”', [('“Kediler ve Köpekler”', 'Hikâyede köpek yok.'), ('“Bir Kedi Daha”', 'Hikâyenin olayını yansıtmıyor.'), ('“Ayşe’nin Çantası”', 'Çanta hikâyede yok.')],
  'Kedinin adı ve sahiplenilmesi başlıkta yer alıyor.', gorsel=C(2)),
S('K3 · olumsuz kök', 'orta', 'görsel', "Öğretmen dinlenen hikâye için başlık istedi; öğrenciler önerilerini söyledi." + B + "Aşağıdaki başlıklardan hangisi bu hikâyeye <u>uygun değildir</u>?" + E,
  'Ayşe’nin Okulu', [('Yolda Bulunan Dost', 'Hikâyeyi yansıtıyor.'), ('Pamuk Artık Yalnız Değil', 'Sahiplenmeyi yansıtıyor.'), ('Bir Yavru Kedi Buldum', 'Olayı yansıtıyor.')],
  'Hikâye okulu değil, bulunan kediyi anlatıyor.', gorsel=C(2)),
# ---------- C03 plan
S('K2 · tek doğru', 'orta', 'görsel', "Görselde başlığı boş bırakılmış bir hikâyenin planı var." + B + "Hikâyeye en uygun başlık hangisidir?" + E,
  'Mektuplarla Gelen Dostluk', [('Köyde Tatil', 'Hikâye tatili anlatmıyor.'), ('Fidan Nasıl Dikilir?', 'Fidan dikmek yalnız sonuçtaki bir olay.'), ('Postacının Çantası', 'Postacıdan söz edilmiyor.')],
  'Mektuplaşma ve buluşma dostluğu anlatıyor.', gorsel=C(3)),
S('K8 · boşluk doldurma', 'zor', 'görsel', "Görselde başlığı boş bırakılmış bir hikâyenin planı var. Elif şu başlığı önerdi: “İki Sınıf, Bir ......”" + B + "Hikâyenin sonucunu da yansıtması için boşluğa hangisi gelmelidir?" + E,
  'Orman', [('Kalem', 'Sonuçta kalemle ilgili bir olay yok.'), ('Teneffüs', 'Sonuçta teneffüs yok.'), ('Sınav', 'Sonuçta sınav yok.')],
  'İki sınıf birlikte fidan dikiyor; “orman” başlığı bunu yansıtır.', gorsel=C(3)),
S('K9 · doğru-yanlış', 'orta', 'görsel', "Görselde başlığı boş bırakılmış bir hikâyenin planı var.<br>1. “Köydeki Mektup Arkadaşlarım” girişi ve gelişmeyi yansıtır.<br>2. “Fidanlar ve Dostlar” sonucu yansıtır.<br>3. “Şehirde Trafik” hikâyeye uygundur." + B + "Yargıların doğru (D) ya da yanlış (Y) olma sırası hangisidir?" + E,
  'D, D, Y', [('D, D, D', 'Hikâyede trafik yok.'), ('D, Y, Y', 'Fidan dikmek sonuçta var.'), ('Y, D, Y', 'Mektuplaşma girişte ve gelişmede var.')],
  'İlk iki başlık farklı bölümleri yansıtır; üçüncüsü ilgisizdir.', gorsel=C(3)),
# ---------- C04 başlık ölçütleri
S('K6 · eşleştirme', 'zor', 'görsel', "Görselde iyi bir başlığın özellikleri yazılıdır. Dinlenen bir metin, dedesinden saz çalmayı öğrenen bir çocuğu anlatıyor. Öğrenciler şu başlıkları önerdi:<br>1. “Dedemin Sazından Ilk Notam”<br>2. “Dedemin Sazından Öğrendiğim ve Bütün Ailemin Toplanıp Dinlediği O Uzun Kış Akşamı”<br>3. “Piyano Dersim”<br>a. Metinde olmayan bir şeyi anlatıyor.<br>b. Uygun ve kısa.<br>c. Çok uzun, akılda kalmıyor." + B + "Başlıklar değerlendirmelerle nasıl eşleşir?" + E,
  '1-b, 2-c, 3-a', [('1-c, 2-b, 3-a', '1. başlık kısadır.'), ('1-b, 2-a, 3-c', 'Piyano metinde yok.'), ('1-a, 2-c, 3-b', '1. başlık metne uygundur.')],
  'Kısa ve uygun, çok uzun, metin dışı.', gorsel=C(4)),
S('K10 · hata bulma', 'orta', 'görsel', "Görselde iyi bir başlığın özellikleri yazılıdır. Yusuf, arıların bal yapmasını anlatan bir belgesele “Arılar Neden Kışın Göç Eder?” başlığını önerdi." + B + "Yusuf karttaki hangi özelliğe uymamıştır?" + E,
  'Metinde olmayan bir şeyi anlatmamalı.', [('Kısa ve akılda kalıcı olmalı.', 'Başlık kısa sayılır; asıl sorun içerik.'), ('Dinleyenin merakını uyandırabilir.', 'Soru biçimi merak uyandırır.'), ('Hiçbirine uymamıştır.', 'Kısa ve merak uyandırıcıdır.')],
  'Belgeselde göç anlatılmıyor.', gorsel=C(4)),
S('BG · bağlam', 'kolay', 'görsel', "Görselde iyi bir başlığın özellikleri yazılıdır. Ayşe, okulda yapılan bilim şenliğini anlatan bir videoya başlık arıyor." + B + "Karttaki özelliklere en uygun başlık hangisidir?" + E,
  'Okulumuzda Bilim Şenliği', [('Okulumuzda Yapılan, Pek Çok Sınıfın Katıldığı ve Herkesin Çok Eğlendiği Bilim Şenliği', 'Çok uzun.'), ('Okulumuzda Futbol Maçı', 'Videoda maç yok.'), ('Bir Gün', 'Konuyu yansıtmıyor.')],
  'Kısa ve konuyu yansıtan başlık seçilmeli.', gorsel=C(4)),
# ---------- sözel
S('K2 · tek doğru', 'zor', 'sözel', M("Kerem, maçta takımı kaybedince çok üzüldü. Antrenörü, ‘Kaybetmek de oyunun bir parçası. Önemli olan ne öğrendiğin.’ dedi. Kerem bir sonraki maça kadar her gün çalıştı.") + B + "Ana fikri yansıtan başlık hangisidir?" + E,
  'Yenilgiden Ders Çıkarmak', [('Kerem’in Ayakkabıları', 'Metinde ayakkabıdan söz edilmiyor.'), ('Futbol Sahası', 'Yer ayrıntıdır.'), ('Antrenörün Düdüğü', 'Metinde düdük yok.')],
  'Metin, yenilgiden öğrenip çalışmayı anlatıyor.'),
S('US · uzun şıklı', 'kolay', 'sözel', M("Okulumuzun kütüphanesine bu yıl yüz yeni kitap geldi. Kitapları öğrenciler etiketleyip raflara dizdi. Artık her teneffüste kütüphane dolup taşıyor.") + B + "Metne en uygun başlık hangisidir?" + E,
  'Kütüphanemize Yeni Kitaplar Geldi',
  [('Teneffüste Futbol Oynayan Çocuklar', 'Metinde futbol yok.'), ('Yüz Yaşındaki Okul', '“Yüz” kitap sayısıdır.'), ('Etiket Nasıl Yapılır?', 'Etiketleme ayrıntıdır.')],
  'Metin yeni gelen kitapları ve kütüphanenin dolmasını anlatıyor.'),
S('K7 · sıralama', 'kolay', 'sözel', "Ece, dinlediği bir masala başlık bulmak için şunları yaptı:<br>1. Birkaç başlık yazıp en uygununu seçti.<br>2. Masalı dikkatle dinledi.<br>3. Masalın konusunu ve ana fikrini düşündü." + B + "Doğru sıralama hangisidir?" + E,
  '2, 3, 1', [('1, 2, 3', 'Başlık, dinledikten sonra seçilir.'), ('3, 2, 1', 'Konu, dinlendikten sonra düşünülür.'), ('2, 1, 3', 'Önce konu ve ana fikir düşünülür.')],
  'Dinle → konu/ana fikir → başlık önerileri.'),
S('K8 · boşluk doldurma', 'orta', 'sözel', M("Nasreddin Hoca bir gün eşeğine ters binmiş. Görenler ‘Hocam, neden ters bindin?’ diye sormuş. Hoca da ‘Ben ters binmedim, eşek ters duruyor!’ demiş.") + "<br>Fıkraya şu başlık önerildi: “Ters Duran ......”" + B + "Boşluğa hangisi gelmelidir?" + E,
  'Eşek', [('Hoca', 'Hoca, eşeğin ters durduğunu söylüyor.'), ('Köylüler', 'Köylüler soruyu soranlardır.'), ('Kapı', 'Fıkrada kapı yok.')],
  'Fıkranın esprisi Hoca’nın “eşek ters duruyor” cevabıdır.'),
S('K9 · doğru-yanlış', 'kolay', 'sözel', "Başlıkla ilgili şu yargılar yazılmıştır:<br>1. Bir metne birden fazla uygun başlık önerilebilir.<br>2. Başlık, metnin konusuyla ilgili olmalıdır.<br>3. Başlık mutlaka metnin ilk cümlesi olmalıdır." + B + "Yargıların doğru (D) ya da yanlış (Y) olma sırası hangisidir?" + E,
  'D, D, Y', [('D, D, D', 'Başlık ilk cümle olmak zorunda değil.'), ('Y, D, Y', 'Farklı başlıklar önerilebilir.'), ('D, Y, Y', 'Başlık konuyla ilgili olmalı.')],
  'Bir metne konusuna uygun farklı başlıklar önerilebilir.'),
S('T3k · karar', 'zor', 'sözel', "Okul gazetesine, kantinde sağlıklı yiyeceklerin satılmaya başladığını anlatan bir haber yazılacak. Editör, okuyucunun hem konuyu hemen anlamasını hem de haberi merak etmesini istiyor." + B + "Editör hangi başlığı seçmelidir?" + E,
  'Kantinde Yeni Dönem: Meyve Var, Cips Yok!', [('Kantin', 'Konu anlaşılmıyor, merak uyandırmıyor.'), ('Bugün Hava Güzel', 'Haberle ilgisi yok.'), ('Kantinde Satılan Bütün Yiyeceklerin Fiyat Listesi ve Saatler', 'Çok uzun ve konuyu yansıtmıyor.')],
  'Başlık kısa, konuyu söylüyor ve merak uyandırıyor.'),
S('K13 · görüş', 'kolay', 'sözel', M("Arılar çiçekten çiçeğe uçarak nektar toplar. Topladıkları nektarı kovanda bala dönüştürürler. Bir kilo bal için milyonlarca çiçeği dolaşırlar.") + "<br>Kerem: “‘Çalışkan Arılar’ başlığı uygundur.”<br>Ece: “‘Balın Yolculuğu’ başlığı uygundur.”" + B + "Hangi öğrencinin önerisi metne uygundur?" + E,
  'İkisinin de', [('Yalnız Kerem', 'Ece’nin başlığı da balın oluşumunu yansıtır.'), ('Yalnız Ece', 'Kerem’in başlığı da arıların çalışkanlığını yansıtır.'), ('Hiçbirinin', 'İki başlık da metinle ilgili.')],
  'Metne farklı ama uygun başlıklar önerilebilir.'),
S('GS · resim okuma', 'zor', 'sözel', "Bir videonun dört sahnesi şöyle anlatılıyor: 1. Bir çocuk parkta yere çöp atıyor. 2. Rüzgâr çöpü dereye sürüklüyor. 3. Çöp denize ulaşıyor. 4. Bir kaplumbağa çöpe dolanıyor." + B + "Videoya en uygun başlık hangisidir?" + E,
  'Bir Çöpün Uzun Yolculuğu', [('Parkta Oyun Zamanı', 'Video oyunu anlatmıyor.'), ('Kaplumbağaların Yuvası', 'Kaplumbağa yalnız son sahnede.'), ('Rüzgârlı Hava', 'Rüzgâr bir ayrıntı.')],
  'Sahneler çöpün parktan denize yolculuğunu anlatıyor.'),
S('GR · grafik-afiş okuma', 'kolay', 'görsel', "Afişte tanıtılan belgeselin başlığı silinmiştir." + B + "Belgesele en uygun başlık hangisidir?" + E,
  'Şişenin Yeni Hayatı', [('Okul Salonunda Cuma', 'Gösterimin yerini ve gününü anlatır; belgeselin konusunu değil.'), ('Denizde Yüzen Balıklar', 'Belgesel balıkları anlatmıyor.'), ('Oyuncak Dükkânı', 'Oyuncak yalnızca bir örnek.')],
  'Belgesel bir plastik şişenin geri dönüşümle yeni bir eşyaya dönüşmesini anlatıyor.', gorsel=C(5)),
S('GS · resim okuma', 'orta', 'görsel', "Afişteki belgeseli izleyen Ayşe, belgeselin ana fikrini yansıtan bir başlık önermek istiyor." + B + "Ayşe hangi başlığı önermelidir?" + E,
  'Çöp Değil, Yeniden Kullanılabilir Hazine', [('Cuma Sabahı Toplantısı', 'Belgeselin konusu değil, gösterim zamanı.'), ('Plastik Şişe Nasıl Açılır?', 'Belgesel şişe açmayı anlatmıyor.'), ('Tişört Modelleri', 'Tişört yalnızca dönüşüm örneği.')],
  'Belgesel atıkların geri dönüşümle değer kazandığını gösteriyor.', gorsel=C(5)),
S('K10 · hata bulma', 'zor', 'görsel', "Mert, afişteki belgesele “Okul Salonu” başlığını önerdi." + B + "Mert’in önerisindeki sorun nedir?" + E,
  'Belgeselin konusunu değil, gösterileceği yeri yansıtmaktadır.', [('Başlık çok uzundur.', 'Başlık iki kelimedir.'), ('Başlık merak uyandıran bir sorudur.', 'Başlıkta soru yok.'), ('Başlıkta belgeselin ana fikri vardır.', 'Ana fikir yansıtılmamıştır; asıl sorun budur.')],
  'Başlık, metnin ya da filmin konusunu veya ana fikrini yansıtmalıdır.', gorsel=C(5)),
S('BG · bilgi', 'kolay', 'görsel', "Deniz, dinlediği radyo programını mesajla anlatıyor." + B + "Deniz’in anlattığı olaya en uygun başlık hangisidir?" + E,
  'Karda Gelen Kurtarıcı', [('Radyonun Sesi', 'Olay radyoyu değil köpeği anlatıyor.'), ('Yaz Tatilinde Deniz', 'Olay karda geçiyor.'), ('Kedimin Oyunları', 'Olayda kedi yok.')],
  'Köpek karda kaybolan sahibini bulup kurtarıyor.', gorsel=C(6)),
S('US · uzun şıklı', 'zor', 'görsel', "Mesajlarda anlatılan olaya ana fikri yansıtan bir başlık konacak." + B + "Aşağıdakilerden hangisi en uygundur?" + E,
  'Vefalı Bir Dostun Burnu Hayat Kurtardı',
  [('Kış Aylarında Kar Yağışı Neden Artar?', 'Olay kar yağışını açıklamıyor.'), ('Radyo Programları Hangi Saatte Başlar?', 'Programın saati konu değil.'), ('Sınıf Grubunda Yazışma Kuralları', 'Yazışma kuralları anlatılmıyor.')],
  'Köpeğin kokusunu izleyerek sahibini kurtarması sadakati ve dostluğu öne çıkarıyor.', gorsel=C(6)),
S('BG · bilgi', 'orta', 'görsel', "Deniz’in anlattığı olaya Aslı, Mert, Selin ve Tuna başlık önermiş; öneriler tabloda değerlendirilmiştir." + B + "Tabloya göre hangi öğrencinin başlığı hem konuyu yansıtıyor hem de kısadır?" + E,
  'Aslı', [('Mert', 'Başlığı konuyu yalnızca kısmen yansıtıyor.'), ('Selin', 'Başlığı kısa değil.'), ('Tuna', 'Başlığı konuyu yansıtmıyor.')],
  'İki ölçütte de “Evet” alan yalnız Aslı’dır.', gorsel=C(8)),
S('K3 · olumsuz kök', 'zor', 'görsel', "Tablodaki başlık önerileri incelenmiştir." + B + "Hangi öğrencinin başlığı dinlenen olayla <u>ilgili değildir</u>?" + E,
  'Tuna', [('Aslı', 'Kar ve dost, olayı yansıtıyor.'), ('Mert', 'Köpek olayın kahramanı.'), ('Selin', 'Uzun ama olayla ilgili.')],
  'Olayda şarkılardan söz edilmiyor.', gorsel=C(8)),
S('K6 · neden-sonuç', 'orta', 'görsel', "Tabloda Selin’in başlığı “Kısa mı?” ölçütünden “Hayır” almıştır." + B + "Selin başlığını nasıl düzeltirse iki ölçütü de karşılar?" + E,
  'Kokusuyla Sahibini Bulan Köpek', [('Bir Köpek, Karda Kaybolan Sahibini Kokusundan Bulup Kurtardı ve Sahibi de Ona Sarıldı', 'Daha da uzamış.'), ('Kar', 'Kısa ama konuyu yansıtmıyor.'), ('Radyo', 'Konuyla ilgisiz.')],
  'Başlık hem kısa hem de olayı anlatır olmalı.', gorsel=C(8)),
S('GS · resim okuma', 'kolay', 'görsel', "Görselde izlenen kısa filmin sahneleri verilmiştir." + B + "Filme en uygun başlık hangisidir?" + E,
  'Parkımız Yeniden Güldü', [('Kırık Salıncak', 'Yalnızca ilk sahneyi yansıtıyor.'), ('Hafta Sonu Pikniği', 'Filmde piknik yapılmıyor.'), ('Yağmurlu Bir Gün', 'Filmde yağmur yok.')],
  'Film parkın onarılıp yeniden neşeyle dolmasını anlatıyor.', gorsel=C(7)),
S('T3k · karar', 'zor', 'görsel', "Öğretmen, kısa film için “Birlikte Başardık” başlığını önerdi ve “Bu başlık filmin neyini öne çıkarıyor?” diye sordu." + B + "Hangisi doğru cevaptır?" + E,
  'Yardımlaşma ana fikrini', [('Parkın yerini', 'Başlıkta yer bildirilmiyor.'), ('İlk sahnedeki kırık salıncakları', 'Başlık sorunu değil çözümü vurguluyor.'), ('Çocukların isimlerini', 'Başlıkta isim yok.')],
  'Mahalleliler birlikte çalışarak parkı onardı; başlık yardımlaşmayı vurguluyor.', gorsel=C(7)),
S('K7 · sıralama', 'orta', 'görsel', "Ece, filme olayın sonucunu yansıtan bir başlık koymak istiyor." + B + "Ece hangi sahneden yararlanmalıdır?" + E,
  '3. sahneden', [('1. sahneden', 'Bu sahne sorunu gösteriyor.'), ('2. sahneden', 'Bu sahne çözüm sürecini gösteriyor.'), ('Hiçbir sahneden', 'Sonuç 3. sahnede.')],
  'Sonuç, parkın rengârenk olup çocukların oynadığı son sahnedir.', gorsel=C(7)),
]

O_ = [
O('yağmur', 'kolay', YAG,
  [("Metne bir başlık öneriniz.", 2, 'Unutulan Şemsiye', 'Uygun başlık 2 p.'),
   ("Başlığınızın metnin hangi olayını yansıttığını yazınız.", 2, 'Ali’nin şemsiye almayıp ıslanması.', 'Uygun açıklama 2 p.')], gorsel=K9(1)),
O('tohum', 'kolay', TOH,
  [("Metnin konusunu yansıtan bir başlık yazınız.", 2, 'Can’ın Bezelyesi', 'Uygun başlık 2 p.'),
   ("Metnin ana fikrini yansıtan başka bir başlık yazınız.", 2, 'Sabreden Kazanır', 'Uygun başlık 2 p.')], gorsel=K9(3)),
O('dondurma', 'kolay', DON,
  [("Olayı yansıtan bir başlık yazınız.", 2, 'Eriyen Dondurma', 'Uygun başlık 2 p.'),
   ("Defne’nin aldığı kararı yansıtan bir başlık yazınız.", 2, 'Önce Dondurma, Sonra Sohbet', 'Uygun başlık 2 p.')], gorsel=K9(4)),
O('gezegen', 'kolay', GEZ,
  [("Zeynep’in anlatımına iki farklı başlık öneriniz.", 4, 'Mor Gezegen; Kimsenin Çöp Atmadığı Yer', 'Her uygun başlık 2 p.')], gorsel=K6(5)),
O('oylama', 'kolay', "Sınıf, fırtınada yavrularını koruyan serçeyi anlatan metne önerilen başlıkları oyladı.",
  [("En çok ve en az oy alan başlıkları yazınız.", 2, 'Minik Kahraman; Kuş.', 'Her doğru 1 p.'),
   ("“Minik Kahraman” başlığının neden beğenildiğini yazınız.", 2, 'Serçenin cesaretini yansıtıyor, merak uyandırıyor.', 'Uygun açıklama 2 p.')], gorsel=C(1)),
O('kale', 'orta', KIT,
  [("Kitaba merak uyandıran bir başlık öneriniz.", 2, 'Kalenin Sırrı', 'Uygun başlık 2 p.'),
   ("Başlığınızın neden merak uyandırdığını açıklayınız.", 2, 'Sır sözcüğü, ne olduğunu öğrenmek istetir.', 'Uygun açıklama 2 p.'),
   ("“Kütüphane” kitap için uygun bir başlık mıdır? Nedenini yazınız.", 2, 'Hayır; kitabın konusu kütüphane değil.', 'Karar 1 p., neden 1 p.')], gorsel=K9(2)),
O('zaman halkası', 'orta', ZAM,
  [("Çizgi filme iki farklı başlık öneriniz.", 4, 'Zaman Halkası; Yüz Yıl Önceki Okul', 'Her uygun başlık 2 p.'),
   ("Hangi başlığı daha çok beğendiniz? Nedenini yazınız.", 2, 'Seçim ve gerekçe.', 'Uygun gerekçe 2 p.')], gorsel=K6(1)),
O('plan', 'orta', "Görselde başlığı boş bırakılmış bir hikâyenin planı var.",
  [("Hikâyeye bir başlık öneriniz.", 2, 'Mektup Arkadaşları', 'Uygun başlık 2 p.'),
   ("Başlığınız hikâyenin hangi bölümlerini yansıtıyor? Yazınız.", 2, 'Giriş ve gelişme.', 'Uygun cevap 2 p.'),
   ("Sonucu yansıtan başka bir başlık yazınız.", 2, 'Birlikte Diktiğimiz Fidanlar', 'Uygun başlık 2 p.')], gorsel=C(3)),
O('kedi', 'orta', "Öğretmen dinlenen hikâye için başlık istedi; öğrenciler önerilerini söyledi.",
  [("Yusuf’un önerisinin neden uygun olmadığını yazınız.", 2, 'Hikâye okulu anlatmıyor.', 'Uygun açıklama 2 p.'),
   ("Kerem’in önerisini geliştiriniz.", 2, 'Kedim Pamuk', 'Uygun başlık 2 p.'),
   ("Kendi başlık önerinizi yazınız.", 1, 'Yolda Bulduğum Arkadaş', 'Uygun başlık 1 p.')], gorsel=C(2)),
O('ölçütler', 'orta', "Görselde iyi bir başlığın özellikleri yazılıdır. Dinlenen metin, bir köpeğin karda kaybolan bir çocuğu bulmasını anlatıyor.",
  [("Metne karttaki özelliklere uygun bir başlık yazınız.", 2, 'Kardaki Kahraman', 'Uygun başlık 2 p.'),
   ("Başlığınızın karttaki hangi iki özelliğe uyduğunu yazınız.", 2, 'Kısa; konuyu yansıtıyor.', 'Her doğru 1 p.'),
   ("Bu metne uygun olmayan bir başlık örneği yazınız.", 1, 'Yaz Tatili', 'Uygun örnek 1 p.')], gorsel=C(4)),
O('antrenör', 'zor', M("Kerem, maçta takımı kaybedince çok üzüldü. Antrenörü, ‘Kaybetmek de oyunun bir parçası. Önemli olan ne öğrendiğin.’ dedi. Kerem bir sonraki maça kadar her gün çalıştı."),
  [("Konuyu yansıtan bir başlık yazınız.", 2, 'Kaybedilen Maç', 'Uygun başlık 2 p.'),
   ("Ana fikri yansıtan bir başlık yazınız.", 2, 'Yenilgiden Öğrenmek', 'Uygun başlık 2 p.'),
   ("İki başlık arasındaki farkı açıklayınız.", 2, 'Biri olayı, diğeri verilen mesajı yansıtıyor.', 'Uygun açıklama 2 p.')]),
O('bulutlar', 'zor', BUL,
  [("Metne merak uyandıran bir başlık yazınız.", 2, 'Gökyüzündeki Tavşan Nereye Gitti?', 'Uygun başlık 2 p.'),
   ("“Rüzgâr” başlığı bu metin için neden yetersizdir? Yazınız.", 2, 'Rüzgâr yalnız bir ayrıntı; metin bulut hikâyelerini anlatıyor.', 'Uygun açıklama 2 p.'),
   ("Başlık seçerken dikkat ettiğiniz iki şeyi yazınız.", 2, 'Kısa olması, konuyu yansıtması.', 'Her doğru 1 p.')], gorsel=K6(4)),
O('fıkra', 'zor', M("Nasreddin Hoca bir gün eşeğine ters binmiş. Görenler ‘Hocam, neden ters bindin?’ diye sormuş. Hoca da ‘Ben ters binmedim, eşek ters duruyor!’ demiş."),
  [("Fıkraya güldüren yanını yansıtan bir başlık yazınız.", 3, 'Ters Duran Eşek', 'Uygun başlık 3 p.'),
   ("Fıkraya farklı bir başlık daha öneriniz.", 2, 'Hoca’nın Cevabı', 'Uygun başlık 2 p.')]),
O('video', 'zor', "Bir videonun dört sahnesi: 1. Bir çocuk parkta yere çöp atıyor. 2. Rüzgâr çöpü dereye sürüklüyor. 3. Çöp denize ulaşıyor. 4. Bir kaplumbağa çöpe dolanıyor.",
  [("Videoya bir başlık öneriniz.", 2, 'Bir Çöpün Yolculuğu', 'Uygun başlık 2 p.'),
   ("Videonun mesajını yansıtan başka bir başlık yazınız.", 2, 'Çöpünü Yere Atma!', 'Uygun başlık 2 p.'),
   ("Hangi başlığı okul panosuna asardınız? Nedenini yazınız.", 2, 'Seçim ve gerekçe.', 'Uygun gerekçe 2 p.')]),
O('kendi metnin', 'zor', "Son izlediğiniz bir çizgi filmi ya da dinlediğiniz bir hikâyeyi düşününüz.",
  [("Gerçek adını yazınız ve ona yeni bir başlık öneriniz.", 3, 'Ad + yeni başlık.', 'Ad 1 p., uygun başlık 2 p.'),
   ("Yeni başlığınızın neden uygun olduğunu açıklayınız.", 2, 'Konuyu ya da ana fikri yansıtması.', 'Uygun açıklama 2 p.')]),
]

derle(kod=KOD, cikti='Dinlediklerine/izlediklerine farklı başlıklar önerir.', ders='Türkçe', ders_kod='turkce',
      ders_klasor='turkce', konu='Farklı başlık önerme', T=T, O_=O_, seed=4118, gorsel_hedef=0.6, sinif=4,
      not_='4. sınıf, 2019 programı; 4 şık. Dinleme/izleme metinleri kökte verilmiştir.')
