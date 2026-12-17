# T.4.2.6 Konuşmalarında yabancı dillerden alınmış, dilimize henüz yerleşmemiş kelimelerin Türkçelerini kullanır · 4. sınıf · 50 test + 15 OYSS
import sys; sys.path.insert(0, '/home/user/tr4_betik')
from yerel import derle
from sozel3 import S, O
from tr4_ciz import *
KOD = 'T.4.2.6'
C = lambda n: f'gorseller/turkce/4/{KOD}/{KOD}_C{n:02d}.png'
B = "<br><b>"; E = "</b>"

tabelalar(C(1), [('Giyim mağazası', 'SALE %50'), ('Kırtasiye kapısı', 'OPEN'), ('Köşedeki dükkân', 'COFFEE SHOP'), ('Spor mağazası', 'CLOSED')], baslik='Sokaktaki tabelalar')
telefon(C(2), [('Ece', 'Okul gezisinde çok güzel bir selfie çektim!'), ('Ben', 'Gönder de görelim.'), ('Ece', 'Akşam post olarak paylaşırım, like atmayı unutmayın!'), ('Can', 'Okey, hemen bakarım.')], baslik='Sınıf grubu')
diyalog(C(3), [('Defne', 'Öğretmenimiz ödevi e-mail ile göndermemizi istedi.'), ('Ali', 'Ben dün online derste dinledim, dosyayı download ettim.'), ('Defne', 'Linki bana da atar mısın?')], baslik='Teneffüste')
tablo(C(4), ['Yabancı kelime', 'Türkçesi'], [['selfie', 'özçekim'], ['online', '?'], ['download', 'indirmek'], ['password', '?']], baslik='Kelime karşılıkları tablosu')
afis(C(5), 'Çocuk Workshop’u', ['Robotik ve resim workshop’ları başlıyor!', 'Kayıtlar online yapılacaktır.', 'Ticket fiyatı: 20 TL', 'Show saati: 14.00'], alt='Kültür Merkezi', renk=2)
kartlar(C(6), [('Kerem', 'Bu oyunda level atladım!'), ('Zeynep', 'Mersi, çok naziksin.'), ('Mert', 'Pardon, geç kaldım.'), ('Ayşe', 'Bilgisayarın mouse’u bozulmuş.')], sutun=2, baslik='Öğrencilerin konuşmalarından', kart_h=100, fs=11.5)
not_defteri(C(7), 'Kelime avım (yabancı → Türkçe)', ['chat → sohbet', 'store → mağaza', 'show → gösteri', 'workshop → ......'])
tabelalar(C(8), [('Oyun ekranı', 'START'), ('Oyun ekranı', 'PAUSE'), ('Oyun ekranı', 'LEVEL UP'), ('Oyun ekranı', 'GAME OVER')], baslik='Bilgisayar oyunundaki yazılar')
sutun(C(9), ['okey', 'selfie', 'online', 'like'], [12, 9, 7, 5], baslik='Sınıfımızda en çok kullanılan yabancı kelimeler', ybaslik='Kullanan öğrenci sayısı')
diyalog(C(10), [('Sunucu', 'Sevgili dinleyiciler, şimdi en hit şarkıları çalıyoruz!'), ('Sunucu', 'Hafta sonu konserinin ticket’ları online satışta.'), ('Sunucu', 'Fast food yerine evde sağlıklı yemekler yemeyi unutmayın.')], baslik='Radyo programından')

kartlar(C(11), [('SAVE', 'Belgeyi saklar.'), ('DELETE', 'Seçileni ortadan kaldırır.'), ('PRINT', 'Belgeyi kâğıda basar.'), ('SEARCH', 'Bir şeyi bulmaya yarar.')], sutun=2, baslik='Bilgisayardaki düğmeler', kart_h=100, fs=11.5)
tabelalar(C(12), [('Koridorun sonu', 'EXIT'), ('Giriş holü', 'INFO'), ('Bahçe kapısı', 'PARKING'), ('Spor salonu', 'WELCOME')], baslik='Bir binadaki yönlendirme yazıları')
diyalog(C(13), [('Ayşe', 'Maçtan önce warm-up yaptık.'), ('Ayşe', 'Sonra coach bize oyun planını anlattı.'), ('Ayşe', 'Team olarak çok iyi oynadık, final’e kaldık!')], baslik='Ayşe maçı anlatıyor')

T = [
# ---------- C01 tabelalar
S('K2 · tek doğru', 'kolay', 'görsel', "Görselde sokaktaki bazı tabelalar verilmiştir." + B + "“SALE” yazan tabelada bu kelimenin Türkçesi hangisidir?" + E,
  'indirim', [('açık', '“open” kelimesinin karşılığı.'), ('kapalı', '“closed” kelimesinin karşılığı.'), ('kahve', '“coffee” kelimesinin karşılığı.')],
  'Sale, indirim anlamına gelir.', gorsel=C(1)),
S('K8 · boşluk doldurma', 'orta', 'görsel', "Görseldeki tabelalar Türkçe yazılmak isteniyor: Kırtasiyenin kapısına “......”, spor mağazasının kapısına “KAPALI” yazılacak." + B + "Boşluğa hangisi gelmelidir?" + E,
  'AÇIK', [('İNDİRİM', '“sale” karşılığı.'), ('KAPALI', 'Bu spor mağazası için.'), ('KAHVE EVİ', '“coffee shop” karşılığı.')],
  '“Open” açık demektir.', gorsel=C(1)),
S('K10 · hata bulma', 'zor', 'görsel', "Görseldeki köşedeki dükkânın önünde Ali, arkadaşına: “Hadi coffee shop’ta bir şey içelim.” dedi." + B + "Ali’nin sözü Türkçe kullanılarak nasıl düzeltilir?" + E,
  '“Hadi kahve evinde bir şey içelim.”', [('“Hadi shop’ta bir şey içelim.”', 'Yine yabancı kelime.'), ('“Hadi coffee’de bir şey içelim.”', 'Yine yabancı kelime.'), ('“Hadi sale’de bir şey içelim.”', 'Anlam değişir.')],
  'Coffee shop yerine “kahve evi” denebilir.', gorsel=C(1)),
# ---------- C02 telefon
S('BG · bilgi', 'kolay', 'görsel', "Görselde sınıf grubundaki yazışma verilmiştir." + B + "Ece’nin kullandığı “selfie” kelimesinin Türkçesi hangisidir?" + E,
  'özçekim', [('gönderi', '“post” karşılığı.'), ('beğeni', '“like” karşılığı.'), ('tamam', '“okey” karşılığı.')],
  'Selfie yerine “özçekim” kullanılır.', gorsel=C(2)),
S('K9 · doğru-yanlış', 'orta', 'görsel', "Yazışmadaki kelimeler için şu eşleştirmeler yapılmıştır:<br>1. post → gönderi<br>2. like → beğeni<br>3. okey → hayır" + B + "Eşleştirmelerin doğru (D) ya da yanlış (Y) olma sırası hangisidir?" + E,
  'D, D, Y', [('D, Y, Y', 'Like beğenidir.'), ('Y, D, Y', 'Post gönderidir.'), ('D, D, D', 'Okey “tamam” demektir.')],
  'Okey’in karşılığı “tamam”dır.', gorsel=C(2)),
S('US · uzun şıklı', 'zor', 'görsel', "Ece mesajını yabancı kelimeler kullanmadan yeniden yazmak istiyor." + B + "Ece’nin ikinci mesajının en doğru Türkçe biçimi hangisidir?" + E,
  'Akşam gönderi olarak paylaşırım, beğenmeyi unutmayın!',
  [('Akşam post olarak paylaşırım, beğeni atmayı unutmayın!', '“Post” kalmış.'), ('Akşam gönderi olarak paylaşırım, like atmayı unutmayın!', '“Like” kalmış.'), ('Akşam selfie olarak paylaşırım, okey mi?', 'Yeni yabancı kelimeler eklenmiş.')],
  'Post → gönderi, like → beğeni.', gorsel=C(2)),
# ---------- C03 diyalog
S('K2 · tek doğru', 'kolay', 'görsel', "Görseldeki konuşmada Defne “e-mail” kelimesini kullanmıştır." + B + "Bu kelimenin Türkçesi hangisidir?" + E,
  'e-posta', [('bağlantı', '“link” karşılığı.'), ('indirmek', '“download” karşılığı.'), ('çevrim içi', '“online” karşılığı.')],
  'E-mail yerine e-posta denir.', gorsel=C(3)),
S('K3 · olumsuz kök', 'orta', 'görsel', "Konuşmadaki yabancı kelimeler ve önerilen karşılıkları verilmiştir." + B + "Hangi eşleştirme <u>yanlıştır</u>?" + E,
  'link → şifre', [('online → çevrim içi', 'Doğru.'), ('download → indirmek', 'Doğru.'), ('e-mail → e-posta', 'Doğru.')],
  'Link’in karşılığı “bağlantı”dır.', gorsel=C(3)),
S('K7 · sıralama', 'zor', 'görsel', "Ali’nin cümlesi Türkçeleştirilecek: “Ben dün online derste dinledim, dosyayı download ettim.”" + B + "Cümlenin doğru Türkçe biçimi hangisidir?" + E,
  'Ben dün çevrim içi derste dinledim, dosyayı indirdim.', [('Ben dün online derste dinledim, dosyayı indirdim.', '“Online” kalmış.'), ('Ben dün çevrim içi derste dinledim, dosyayı download ettim.', '“Download” kalmış.'), ('Ben dün çevrim dışı derste dinledim, dosyayı yükledim.', 'Anlam değişmiş.')],
  'Online → çevrim içi, download etmek → indirmek.', gorsel=C(3)),
# ---------- C04 tablo
S('GR · tablo okuma', 'kolay', 'görsel', "Tabloda bazı yabancı kelimeler ve Türkçeleri verilmiş, bazıları boş bırakılmıştır." + B + "“online” satırına ne yazılmalıdır?" + E,
  'çevrim içi', [('özçekim', 'selfie karşılığı.'), ('indirmek', 'download karşılığı.'), ('şifre', 'password karşılığı.')],
  'Online = çevrim içi.', gorsel=C(4)),
S('K8 · boşluk doldurma', 'orta', 'görsel', "Tablodaki “password” satırı tamamlanacaktır." + B + "Bu satıra hangisi yazılmalıdır?" + E,
  'şifre', [('bağlantı', 'link karşılığı.'), ('gönderi', 'post karşılığı.'), ('beğeni', 'like karşılığı.')],
  'Password = şifre (parola).', gorsel=C(4)),
S('K6 · neden-sonuç', 'zor', 'görsel', "Tablodaki gibi yabancı kelimelerin Türkçe karşılıklarını öğrenen bir öğrencinin konuşmalarında ne değişir?" + B + "Doğru cevap hangisidir?" + E,
  'Herkesin anlayabileceği, Türkçe kelimelerle konuşur.', [('Daha çok yabancı kelime kullanır.', 'Ters.'), ('Hiç konuşmaz.', 'İlgisiz.'), ('Konuşmaları anlaşılmaz olur.', 'Ters.')],
  'Türkçe karşılıklar anlaşılırlığı artırır, dilimizi korur.', gorsel=C(4)),
# ---------- C05 afiş
S('GS · resim okuma', 'kolay', 'görsel', "Görselde bir etkinlik afişi verilmiştir." + B + "Afişteki “ticket” kelimesinin Türkçesi hangisidir?" + E,
  'bilet', [('gösteri', 'show karşılığı.'), ('atölye', 'workshop karşılığı.'), ('çevrim içi', 'online karşılığı.')],
  'Ticket = bilet.', gorsel=C(5)),
S('K10 · hata bulma', 'orta', 'görsel', "Afişteki yabancı kelimeler sayılmıştır." + B + "Afişin başlığında ve satırlarında kaç farklı yabancı kelime vardır?" + E,
  '4', [('2', 'Eksik sayılmış.'), ('3', 'Eksik sayılmış.'), ('5', 'Fazla sayılmış.')],
  'workshop, online, ticket, show.', gorsel=C(5)),
S('US · uzun şıklı', 'zor', 'görsel', "Afiş, yabancı kelimeler yerine Türkçeleri kullanılarak yeniden yazılacak." + B + "Hangisi doğru Türkçe biçimdir?" + E,
  'Çocuk Atölyesi: Kayıtlar çevrim içi yapılacaktır. Bilet fiyatı: 20 TL. Gösteri saati: 14.00',
  [('Çocuk Workshop’u: Kayıtlar çevrim içi yapılacaktır. Bilet fiyatı: 20 TL. Show saati: 14.00', 'İki yabancı kelime kalmış.'), ('Çocuk Atölyesi: Kayıtlar online yapılacaktır. Ticket fiyatı: 20 TL. Gösteri saati: 14.00', 'İki yabancı kelime kalmış.'), ('Çocuk Atölyesi: Kayıtlar çevrim dışı yapılacaktır. Bilet fiyatı: 20 TL. Oyun saati: 14.00', 'Anlam değişmiş.')],
  'Workshop → atölye, online → çevrim içi, ticket → bilet, show → gösteri.', gorsel=C(5)),
# ---------- C06 kartlar
S('K2 · tek doğru', 'orta', 'görsel', "Görselde öğrencilerin konuşmalarından cümleler vardır." + B + "Zeynep’in cümlesinde “mersi” yerine hangisini kullanması gerekir?" + E,
  'teşekkürler', [('özür dilerim', '“pardon” karşılığı.'), ('tamam', '“okey” karşılığı.'), ('merhaba', 'Anlam farklı.')],
  'Mersi = teşekkürler.', gorsel=C(6)),
S('K13 · görüş', 'zor', 'görsel', "Kerem’in cümlesi için:<br>Ela: “‘level’ yerine ‘düzey’ ya da ‘seviye’ demeliydi.”<br>Tan: “‘level’ Türkçe bir kelimedir, değiştirmeye gerek yok.”" + B + "Hangisi doğrudur?" + E,
  'Yalnız Ela’nın görüşü', [('Yalnız Tan’ın görüşü', 'Level İngilizcedir.'), ('İkisinin de görüşü', 'Tan yanılıyor.'), ('Hiçbirinin görüşü', 'Ela haklı.')],
  'Level yerine “düzey/seviye” kullanılır.', gorsel=C(6)),
S('BG · bilgi', 'orta', 'görsel', "Görseldeki Ayşe’nin cümlesinde “mouse” kelimesi geçmektedir." + B + "Bu kelime yerine hangisi kullanılır?" + E,
  'fare', [('ekran', 'Monitör anlamı.'), ('klavye', 'Farklı bir araç.'), ('kablo', 'Farklı bir nesne.')],
  'Bilgisayar faresi.', gorsel=C(6)),
# ---------- C07 not defteri
S('K8 · boşluk doldurma', 'kolay', 'görsel', "Görseldeki kelime avı listesinin son satırı boş bırakılmıştır." + B + "“workshop” kelimesinin karşılığı olarak boşluğa hangisi yazılmalıdır?" + E,
  'atölye', [('mağaza', 'store karşılığı.'), ('gösteri', 'show karşılığı.'), ('sohbet', 'chat karşılığı.')],
  'Workshop = atölye (çalışma).', gorsel=C(7)),
S('K3 · olumsuz kök', 'orta', 'görsel', "Görseldeki listeye bakan Mert şu cümleleri kurdu." + B + "Hangisinde listedeki Türkçe karşılık <u>yanlış</u> kullanılmıştır?" + E,
  'Mağazada arkadaşlarımla uzun bir gösteri yaptık.', [('Akşam arkadaşımla sohbet ettik.', 'Doğru kullanım.'), ('Yeni açılan mağazadan ayakkabı aldık.', 'Doğru kullanım.'), ('Okulda sihirbaz gösterisi izledik.', 'Doğru kullanım.')],
  '“Gösteri yapmak” sohbet anlamında kullanılamaz; cümle anlamsızdır.', gorsel=C(7)),
S('K6 · neden-sonuç', 'zor', 'görsel', "Görseldeki öğrenci bir “kelime avı” listesi hazırlamıştır." + B + "Bu çalışmanın öğrenciye en önemli katkısı nedir?" + E,
  'Günlük konuşmalarında yabancı kelimeler yerine Türkçelerini kullanma alışkanlığı kazanır.', [('Yabancı dil sınavına hazırlanır.', 'Amaç bu değil.'), ('Daha çok yabancı kelime ezberler.', 'Amaç Türkçe karşılık.'), ('Defterini süsler.', 'İlgisiz.')],
  'Kelime avı Türkçe karşılıkları pekiştirir.', gorsel=C(7)),
# ---------- C08 oyun ekranı
S('GS · resim okuma', 'kolay', 'görsel', "Görselde bir bilgisayar oyununun ekran yazıları vardır." + B + "Oyunu başlatmak için hangi yazının Türkçesi kullanılmalıdır?" + E,
  'START → Başla', [('PAUSE → Başla', 'Pause duraklat demektir.'), ('GAME OVER → Başla', 'Oyun bitti demektir.'), ('LEVEL UP → Başla', 'Düzey atla demektir.')],
  'Start = başla.', gorsel=C(8)),
S('K7 · sıralama', 'orta', 'görsel', "Oyun ekranındaki yazılar Türkçeleştirilecek." + B + "Hangisi doğru eşleştirmedir?" + E,
  'START: Başla, PAUSE: Duraklat, LEVEL UP: Düzey atla, GAME OVER: Oyun bitti', [('START: Bitir, PAUSE: Başla, LEVEL UP: Düş, GAME OVER: Devam', 'Karışık.'), ('START: Başla, PAUSE: Oyun bitti, LEVEL UP: Duraklat, GAME OVER: Düzey atla', 'Yanlış eşleştirme.'), ('START: Duraklat, PAUSE: Başla, LEVEL UP: Düzey atla, GAME OVER: Oyun bitti', 'İlk ikisi ters.')],
  'Her yazı Türkçe karşılığıyla eşleşmelidir.', gorsel=C(8)),
S('T3k · karar', 'zor', 'görsel', "Kardeşi Can’a oyunu anlatırken “Pause’a bas, sonra level up olunca start’a tıkla.” dedi." + B + "Can bu cümleyi küçük kardeşine Türkçe kelimelerle nasıl anlatmalıdır?" + E,
  '“Duraklata bas, sonra düzey atlayınca başla düğmesine tıkla.”', [('“Pause’a bas, sonra düzey atlayınca start’a tıkla.”', 'İki yabancı kelime kalmış.'), ('“Oyun bitti’ye bas, sonra başla.”', 'Anlam değişmiş.'), ('“Bir şeye bas, sonra bir şeye tıkla.”', 'Anlam kaybolmuş.')],
  'Pause → duraklat, level up → düzey atlamak, start → başla.', gorsel=C(8)),
# ---------- C09 grafik
S('GR · grafik okuma', 'kolay', 'görsel', "Grafikte bir sınıfta en çok kullanılan yabancı kelimeler gösterilmiştir." + B + "En çok kullanılan yabancı kelime ve Türkçesi hangisidir?" + E,
  'okey → tamam', [('selfie → özçekim', '9 kişi.'), ('online → çevrim içi', '7 kişi.'), ('like → beğeni', '5 kişi.')],
  'Okey 12 kişiyle en çok kullanılandır.', gorsel=C(9)),
S('K9 · doğru-yanlış', 'zor', 'görsel', "Grafikle ilgili şu yargılar yazılmıştır:<br>1. “özçekim” yerine “selfie” diyen 9 öğrenci vardır.<br>2. En az kullanılan kelimenin Türkçesi “beğeni”dir.<br>3. “online” kelimesini kullanan öğrenci sayısı “okey”i kullananlardan fazladır." + B + "Yargıların doğru (D) ya da yanlış (Y) olma sırası hangisidir?" + E,
  'D, D, Y', [('D, Y, Y', 'Like (beğeni) 5 ile en az.'), ('Y, D, Y', 'Selfie 9 kişi.'), ('D, D, D', 'Online 7, okey 12.')],
  'Grafikteki sayılar okunur.', gorsel=C(9)),
S('T3k · karar', 'orta', 'görsel', "Öğretmen grafiğe bakarak sınıfta bir “Türkçe kelime haftası” düzenleyecek." + B + "Önce hangi kelimenin Türkçesini yaygınlaştırmaya çalışmalıdır?" + E,
  '“okey” yerine “tamam”', [('“like” yerine “beğeni”', 'En az kullanılan.'), ('“online” yerine “çevrim içi”', 'Daha az kullanılıyor.'), ('“selfie” yerine “özçekim”', 'İkinci sırada.')],
  'En çok kullanılan yabancı kelime öncelikli olmalıdır.', gorsel=C(9)),
# ---------- C10 radyo
S('K2 · tek doğru', 'orta', 'görsel', "Görselde bir radyo sunucusunun sözleri verilmiştir." + B + "Sunucunun kullandığı “hit” kelimesi yerine hangisi söylenebilir?" + E,
  'sevilen', [('yavaş', 'Anlam farklı.'), ('eski', 'Anlam farklı.'), ('kısa', 'Anlam farklı.')],
  'Hit şarkı = çok sevilen, beğenilen şarkı.', gorsel=C(10)),
S('K10 · hata bulma', 'zor', 'görsel', "Sunucunun son cümlesindeki “fast food” kelimesi incelenmiştir." + B + "Bu kelime yerine hangisi kullanılmalıdır?" + E,
  'hazır yemek', [('ev yemeği', 'Cümlede zaten ev yemekleri öneriliyor; anlam ters olur.'), ('sağlıklı yemek', 'Anlam ters olur.'), ('tatlı', 'Anlam farklı.')],
  'Fast food, “hazır yemek/ayaküstü yemek” demektir.', gorsel=C(10)),
S('K13 · görüş', 'orta', 'görsel', "Radyo sunucusunun konuşması için:<br>Duru: “Sunucular dinleyicilere örnek olmalı, Türkçe karşılıkları kullanmalı.”<br>Kaan: “Radyoda yabancı kelime kullanmak daha havalıdır.”" + B + "Hangi görüş kazanımla uyumludur?" + E,
  'Duru’nun görüşü', [('Kaan’ın görüşü', 'Türkçe karşılıklar tercih edilmeli.'), ('İkisinin de', 'Kaan’ın görüşü uyumsuz.'), ('Hiçbirinin', 'Duru’nun görüşü uyumlu.')],
  'Konuşmalarda dilimize yerleşmemiş yabancı kelimelerin Türkçesi kullanılmalıdır.', gorsel=C(10)),
# ---------- sözel
S('K2 · tek doğru', 'kolay', 'sözel', "“Annem markette ödeme yaparken ‘Pardon, sırayı kaçırdım.’ dedi.”" + B + "“Pardon” yerine hangisi kullanılmalıdır?" + E,
  'Özür dilerim', [('Teşekkür ederim', 'Mersi karşılığı.'), ('Tamam', 'Okey karşılığı.'), ('Merhaba', 'Anlam farklı.')],
  'Pardon = özür dilerim.'),
S('K3 · olumsuz kök', 'kolay', 'sözel', "Hangi eşleştirme <u>yanlıştır</u>?" + B + "Doğru cevap hangisidir?" + E,
  'chat → bilet', [('chat → sohbet', 'Doğru.'), ('like → beğeni', 'Doğru.'), ('sale → indirim', 'Doğru.')],
  'Chat, sohbet demektir; bilet “ticket” karşılığıdır.'),
S('K8 · boşluk doldurma', 'kolay', 'sözel', "Ali arkadaşına: “Akşam seninle internette ...... edelim.” dedi. (chat yerine)" + B + "Boşluğa hangisi gelmelidir?" + E,
  'sohbet', [('gösteri', 'Show karşılığı.'), ('indirim', 'Sale karşılığı.'), ('beğeni', 'Like karşılığı.')],
  'Chat = sohbet.'),
S('K9 · doğru-yanlış', 'kolay', 'sözel', "Şu yargılar yazılmıştır:<br>1. “Okey” yerine “tamam” demeliyiz.<br>2. “E-mail” yerine “e-posta” demeliyiz.<br>3. “Teşekkürler” yerine “mersi” demeliyiz." + B + "Yargıların doğru (D) ya da yanlış (Y) olma sırası hangisidir?" + E,
  'D, D, Y', [('D, Y, Y', 'E-posta doğru.'), ('Y, D, Y', 'Tamam doğru.'), ('D, D, D', 'Mersi yabancıdır.')],
  'Türkçe karşılıklar tercih edilmelidir.'),
S('US · uzun şıklı', 'orta', 'sözel', "Elif, arkadaşına şöyle dedi: “Bugün okulda super bir show vardı, herkes çok happy oldu.”" + B + "Elif’in cümlesinin doğru Türkçe biçimi hangisidir?" + E,
  'Bugün okulda harika bir gösteri vardı, herkes çok mutlu oldu.',
  [('Bugün okulda super bir gösteri vardı, herkes çok happy oldu.', 'İki yabancı kelime kalmış.'), ('Bugün okulda harika bir show vardı, herkes çok mutlu oldu.', '“Show” kalmış.'), ('Bugün okulda kötü bir gösteri vardı, herkes çok üzgün oldu.', 'Anlam değişmiş.')],
  'Super → harika, show → gösteri, happy → mutlu.'),
S('K6 · neden-sonuç', 'orta', 'sözel', "Dede, torununun “Online oyunda level atladım, çok cool’du.” sözünü anlamadı." + B + "Bunun nedeni nedir?" + E,
  'Torununun dilimize yerleşmemiş yabancı kelimeler kullanması', [('Dedenin kulaklarının duymaması', 'Metinde böyle bir şey yok.'), ('Torunun çok yavaş konuşması', 'Metinde yok.'), ('Oyunun Türkçe olması', 'İlgisiz.')],
  'Yabancı kelimeler iletişimi zorlaştırır.'),
S('BG · bilgi', 'zor', 'sözel', "Aşağıdaki kelimelerden hangisi dilimize yerleşmiş bir kelimedir ve Türkçe karşılık aramaya gerek yoktur?" + B + "Doğru cevap hangisidir?" + E,
  'televizyon', [('selfie', 'Yerleşmemiş; karşılığı özçekim.'), ('download', 'Yerleşmemiş; karşılığı indirmek.'), ('password', 'Yerleşmemiş; karşılığı şifre.')],
  'Televizyon dilimize yerleşmiş, yazımı Türkçeleşmiş bir kelimedir.'),
S('K7 · sıralama', 'zor', 'sözel', "Bir öğrencinin cümlesi: “Message attım ama sen offline’dın.”" + B + "Cümlenin doğru Türkçe biçimi hangisidir?" + E,
  'İleti gönderdim ama sen çevrim dışıydın.', [('Message gönderdim ama sen çevrim dışıydın.', '“Message” kalmış.'), ('İleti gönderdim ama sen offline’dın.', '“Offline” kalmış.'), ('İleti gönderdim ama sen çevrim içiydin.', 'Anlam ters.')],
  'Message → ileti, offline → çevrim dışı.'),
S('K13 · görüş', 'kolay', 'sözel', "Ece: “Konuşurken ‘okey’ yerine ‘tamam’ diyorum.”<br>Can: “Ben de ‘mersi’ yerine ‘teşekkürler’ diyorum.”" + B + "Hangi öğrenci Türkçe karşılık kullanmaktadır?" + E,
  'İkisi de', [('Yalnız Ece', 'Can da doğru.'), ('Yalnız Can', 'Ece de doğru.'), ('Hiçbiri', 'İkisi de doğru.')],
  'İkisi de yabancı kelimenin Türkçesini kullanıyor.'),
S('GS · resim okuma', 'zor', 'sözel', "Bir mağazanın vitrininde “NEW SEASON – SALE” yazısı var. Ayşe annesine bunu Türkçe anlatmak istiyor." + B + "Ayşe ne demelidir?" + E,
  '“Anne, yeni sezon ürünlerinde indirim varmış.”', [('“Anne, new season’da sale varmış.”', 'Yabancı kelimeler kalmış.'), ('“Anne, mağaza kapanmış.”', 'Anlam farklı.'), ('“Anne, eski ürünler pahalanmış.”', 'Anlam ters.')],
  'New season → yeni sezon, sale → indirim.'),
S('T3k · karar', 'kolay', 'sözel', "Arkadaşı Mert’e “Bana linki at.” dedi. Mert, Türkçe karşılığı kullanarak cevap vermek istiyor." + B + "Mert’in cevabı hangisi olmalıdır?" + E,
  '“Tamam, bağlantıyı hemen gönderiyorum.”', [('“Okey, linki hemen atıyorum.”', 'Yabancı kelimeler.'), ('“Tamam, linki hemen atıyorum.”', '“Link” kalmış.'), ('“Okey, bağlantıyı hemen gönderiyorum.”', '“Okey” kalmış.')],
  'Okey → tamam, link → bağlantı.'),
S('K2 · tek doğru', 'kolay', 'görsel', "Görselde bilgisayardaki bazı düğmeler ve görevleri verilmiştir." + B + "“SAVE” düğmesinin Türkçesi hangisidir?" + E,
  'Kaydet', [('Sil', 'DELETE.'), ('Yazdır', 'PRINT.'), ('Ara', 'SEARCH.')],
  'Belgeyi saklayan düğme “Kaydet”tir.', gorsel=C(11)),
S('K8 · boşluk doldurma', 'orta', 'görsel', "Görseldeki düğmeler Türkçeleştiriliyor: “Belgeyi kâğıda basmak için ...... düğmesine tıklayın.”" + B + "Boşluğa hangisi gelmelidir?" + E,
  'Yazdır', [('Kaydet', 'Saklamak içindir.'), ('Sil', 'Kaldırmak içindir.'), ('Ara', 'Bulmak içindir.')],
  'PRINT = yazdır.', gorsel=C(11)),
S('K10 · hata bulma', 'zor', 'görsel', "Can kardeşine: “Yanlış yazdığın kelimeyi delete et, sonra save’e bas.” dedi." + B + "Can’ın cümlesinin Türkçe karşılıklarla söylenişi hangisidir?" + E,
  '“Yanlış yazdığın kelimeyi sil, sonra kaydet düğmesine bas.”', [('“Yanlış yazdığın kelimeyi yazdır, sonra ara düğmesine bas.”', 'Anlam değişmiş.'), ('“Yanlış yazdığın kelimeyi delete et, sonra kaydet düğmesine bas.”', '“Delete” kalmış.'), ('“Yanlış yazdığın kelimeyi sil, sonra save’e bas.”', '“Save” kalmış.')],
  'Delete → sil, save → kaydet.', gorsel=C(11)),
S('GS · resim okuma', 'kolay', 'görsel', "Görselde bir binadaki yönlendirme yazıları verilmiştir." + B + "Koridorun sonundaki “EXIT” yazısı yerine hangisi yazılmalıdır?" + E,
  'ÇIKIŞ', [('GİRİŞ', 'Ters anlam.'), ('BİLGİ', 'INFO karşılığı.'), ('OTOPARK', 'PARKING karşılığı.')],
  'Exit = çıkış.', gorsel=C(12)),
S('K3 · olumsuz kök', 'orta', 'görsel', "Görseldeki yazılar için Türkçe karşılıklar önerilmiştir." + B + "Hangi öneri <u>yanlıştır</u>?" + E,
  'WELCOME → Hoşça kalın', [('INFO → Bilgi', 'Doğru.'), ('PARKING → Otopark', 'Doğru.'), ('EXIT → Çıkış', 'Doğru.')],
  'Welcome “hoş geldiniz” demektir.', gorsel=C(12)),
S('K6 · neden-sonuç', 'zor', 'görsel', "Görseldeki binaya gelen yaşlı bir ziyaretçi yazıları anlamadığı için çıkışı bulamadı." + B + "Bu durumdan çıkarılacak en doğru sonuç hangisidir?" + E,
  'Yönlendirme yazılarında herkesin anlayacağı Türkçe kelimeler kullanılmalıdır.', [('Yaşlıların binalara gelmemesi gerekir.', 'Yanlış sonuç.'), ('Yazılar daha küçük yazılmalıdır.', 'Sorun dilde.'), ('Bütün tabelalar kaldırılmalıdır.', 'Çözüm değil.')],
  'Yabancı kelimeler iletişimi engelleyebilir.', gorsel=C(12)),
S('BG · bilgi', 'orta', 'görsel', "Görselde Ayşe maçı anlatıyor." + B + "Ayşe’nin kullandığı “warm-up” kelimesinin Türkçesi hangisidir?" + E,
  'ısınma', [('takım', 'Team karşılığı.'), ('mola', 'Anlam farklı.'), ('kazanma', 'Anlam farklı.')],
  'Warm-up = ısınma.', gorsel=C(13)),
S('US · uzun şıklı', 'orta', 'görsel', "Ayşe son cümlesini yabancı kelime kullanmadan söylemek istiyor." + B + "Hangisi doğrudur?" + E,
  'Takım olarak çok iyi oynadık, son maça (finale) kaldık!',
  [('Team olarak çok iyi oynadık, finale kaldık!', '“Team” kalmış.'), ('Takım olarak çok kötü oynadık, elendik!', 'Anlam ters.'), ('Team olarak çok iyi oynadık, final’e kaldık!', 'Değişiklik yok.')],
  'Team → takım.', gorsel=C(13)),
S('K7 · sıralama', 'zor', 'görsel', "Ayşe’nin anlattıkları olay sırasına göre Türkçe kelimelerle özetlenecek." + B + "Doğru özet hangisidir?" + E,
  'Önce ısındılar, sonra antrenör oyun planını anlattı, en sonunda takım finale kaldı.', [('Önce finale kaldılar, sonra ısındılar.', 'Sıra ters.'), ('Önce warm-up yaptılar, sonra coach plan anlattı.', 'Yabancı kelimeler kalmış.'), ('Önce antrenör geldi, sonra maç iptal oldu.', 'Metinde yok.')],
  'Sıra ve Türkçe karşılıklar birlikte korunmuştur.', gorsel=C(13)),
]

O_ = [
O('tabelalar', 'kolay', "Görseldeki tabelaları inceleyiniz.", [("Dört tabelayı Türkçe yazınız.", 4, '%50 İNDİRİM, AÇIK, KAHVE EVİ, KAPALI', 'Her biri 1 p.')], gorsel=C(1)),
O('yazışma', 'kolay', "Yazışmayı inceleyiniz.", [("Yazışmadaki yabancı kelimeleri yazınız.", 2, 'selfie, post, like, okey', '2 p.'), ("Türkçelerini yazınız.", 2, 'özçekim, gönderi, beğeni, tamam', '2 p.')], gorsel=C(2)),
O('teneffüs', 'kolay', "Konuşmayı inceleyiniz.", [("Ali’nin cümlesini Türkçe karşılıklarla yazınız.", 4, 'Ben dün çevrim içi derste dinledim, dosyayı indirdim.', 'Her doğru kelime 2 p.')], gorsel=C(3)),
O('tablo', 'kolay', "Tabloyu inceleyiniz.", [("Boş satırları doldurunuz.", 2, 'çevrim içi, şifre', 'Her biri 1 p.'), ("Tabloya iki yeni satır ekleyiniz.", 2, 'link-bağlantı, chat-sohbet', '2 p.')], gorsel=C(4)),
O('afiş', 'kolay', "Afişi inceleyiniz.", [("Afişi Türkçe karşılıklarla yeniden yazınız.", 4, 'Çocuk Atölyesi... çevrim içi... bilet... gösteri', 'Her kelime 1 p.')], gorsel=C(5)),
O('kartlar', 'orta', "Kartlardaki cümleleri inceleyiniz.", [("Her cümledeki yabancı kelimenin Türkçesini yazınız.", 4, 'düzey, teşekkürler, özür dilerim, fare', 'Her biri 1 p.')], gorsel=C(6)),
O('kelime avı', 'orta', "Listeyi inceleyiniz.", [("Boşluğu doldurunuz.", 1, 'atölye', '1 p.'), ("Listeye üç kelime daha ekleyiniz.", 3, 'Açık uçlu', 'Her biri 1 p.')], gorsel=C(7)),
O('oyun', 'orta', "Oyun ekranını inceleyiniz.", [("Dört yazının Türkçesini yazınız.", 4, 'Başla, Duraklat, Düzey atla, Oyun bitti', 'Her biri 1 p.')], gorsel=C(8)),
O('grafik', 'orta', "Grafiği inceleyiniz.", [("Grafikteki kelimelerin Türkçelerini yazınız.", 2, 'tamam, özçekim, çevrim içi, beğeni', '2 p.'), ("Sınıfınızda bu kelimelerin Türkçelerini yaygınlaştırmak için bir öneri yazınız.", 2, 'Açık uçlu', '2 p.')], gorsel=C(9)),
O('radyo', 'orta', "Radyo sunucusunun sözlerini inceleyiniz.", [("Yabancı kelimeleri ve Türkçelerini yazınız.", 4, 'hit-sevilen, ticket-bilet, online-çevrim içi, fast food-hazır yemek', 'Her biri 1 p.')], gorsel=C(10)),
O('mesaj', 'zor', "“Message attım ama sen offline’dın, okey?”", [("Cümleyi Türkçe yazınız.", 3, 'İleti gönderdim ama sen çevrim dışıydın, tamam mı?', 'Her kelime 1 p.'), ("Bu kelimelerin yabancı olduğunu nasıl anladınız?", 1, 'Türkçe yazılışa uymuyor', '1 p.')]),
O('dede', 'zor', "Dedeniz “Online oyunda level atladım.” sözünü anlamadı.", [("Dedenize nasıl anlatırsınız?", 2, 'Çevrim içi oyunda düzey atladım.', '2 p.'), ("Yabancı kelime kullanmanın iletişime etkisini yazınız.", 2, 'Anlaşılmaz', '2 p.')]),
O('happy', 'zor', "“Bugün super bir show vardı, herkes happy oldu.”", [("Cümleyi Türkçeleştiriniz.", 3, 'Bugün harika bir gösteri vardı, herkes mutlu oldu.', 'Her kelime 1 p.'), ("Bir yabancı kelime daha bulup Türkçesini yazınız.", 1, 'Açık uçlu', '1 p.')]),
O('vitrin', 'zor', "Vitrinde “NEW SEASON – SALE” yazıyor.", [("Yazının Türkçesini yazınız.", 2, 'Yeni sezon – indirim', '2 p.'), ("Esnafa Türkçe tabela önerinizi yazınız.", 2, 'YENİ SEZON İNDİRİMİ', '2 p.')]),
O('günlük', 'zor', "Gün içinde kullandığınız yabancı kelimeleri düşününüz.", [("İki yabancı kelime ve Türkçelerini yazınız.", 2, 'Açık uçlu', '2 p.'), ("Bu kelimelerle birer Türkçe cümle kurunuz.", 2, 'Açık uçlu', '2 p.')]),
]

derle(kod=KOD, cikti='Konuşmalarında yabancı dillerden alınmış, dilimize henüz yerleşmemiş kelimelerin Türkçelerini kullanır.', ders='Türkçe', ders_kod='turkce',
      ders_klasor='turkce', konu='Yabancı kelimelerin Türkçeleri', T=T, O_=O_, seed=426, gorsel_hedef=0.6, sinif=4,
      not_='4. sınıf, 2019 programı; 4 şık.')
