import sys; sys.path.insert(0, "/mnt/project-files/ilkokul_etkinlik/turkce/_kaynak")
from h import *
SEC = [a for a in sys.argv[1:] if not a.startswith("-")]
def yap(k): return not SEC or k in SEC
HK = dict(sure="1 ders saati")
NOT = "Hatırlatma haftası etkinliğidir; 2. sınıf kazanımını 3. sınıf düzeyinde tekrar eder."

# ---------------- T.O.2.1 ----------------
if yap("T.O.2.1"): E(3, "T.O.2.1", None, "Hatırlayalım: Okumaya Başlarken", [
 [
  resim("Ayşe kitabı iki farklı şekilde tutuyor. Hangisi doğru? Neden?", "2/T.O.2.1/V01", gyuk=26, satir=1,
        cevap="1. resim doğru; kitap gözden uygun uzaklıkta tutulmalı, çok yakın tutmak gözleri yorar."),
  resimler("Yazının geçmişten bugüne yolculuğu: Okuma araçlarını eskiden yeniye sırala.", [
   ("2/T.O.2.1/V05", "", "4", [0, 0, .25, 1]), ("2/T.O.2.1/V05", "", "1", [.25, 0, .5, 1]),
   ("2/T.O.2.1/V05", "", "3", [.5, 0, .75, 1]), ("2/T.O.2.1/V05", "", "2", [.75, 0, 1, 1])], gyuk=22, sutun=25, bos_en=10,
   cevap="Kil tablet 1, papirüs 2, eski kitap 3, e-kitap 4"),
  resim("Yusuf kapağa bakıp tahmin yürütüyor. Kitap ne hakkında olabilir? Düşünce balonuna yaz.", "2/T.O.2.1/V07", gyuk=24, satir=1, ikon="dusun",
        cevap="Kurt ile koyunun hikâyesi; bir masal olabilir."),
 ],
 [
  resim("Grafiğe göre kim en çok kitap okumuş? Kim en az? Yaz.", "2/T.O.2.1/V12", gyuk=26, ikon="gozle", alt=[
   T(["En çok okuyan", "En az okuyan", "Toplam kitap"], [["?Ayşe (5)", "?Kerem (2)", "?14"]], yuk=10)], cevap="Ayşe 5 · Kerem 2 · toplam 14"),
  isaret("Okumadan önce neler yaparım?", [("Kapağa ve başlığa bakarım.", 1), ("Işığı ve oturuşumu ayarlarım.", 1), ("Televizyonu açarım.", 0)]),
  adim("Sınıf kitaplığından bir kitap seç. Kapağına bakıp tahmin et, sonra ilk sayfayı oku.", ["Tahminini arkadaşına söyle.", "Tahminin doğru çıktı mı, konuşun."],
       rozet="İkili", alt=[Y(1)], cevap="Öğrenciye özgü."),
 ]],
 ["Okumak için doğru oturur, kitabı doğru tutarım.", "Okumadan önce tahminde bulunurum.", "Farklı okuma araçlarını tanırım."],
 amac="Öğrenci okumaya uygun duruş ve ortamı hatırlar, okuma öncesinde tahminde bulunur, okuma araçlarını tanır. " + NOT,
 materyal=["Etkinlik sayfası", "Sınıf kitaplığı"], uygulama=["2. görevde yazının tarihini kısaca anlatın.", "6. görevi ikili yaptırın."],
 destek="Doğru duruşu öğretmen göstersin, öğrenci taklit etsin.", zengin="Okuduğu kitap için bir ayraç tasarlasın.",
 olcme="Tahmininde kapak ipuçlarını kullanıyor mu?", **HK)

# ---------------- T.O.2.2 ----------------
if yap("T.O.2.2"): E(3, "T.O.2.2", None, "Hatırlayalım: Okuduğumu Anlarım", [
 [
  resim("Davetiyeyi oku. Soruları cevapla.", "2/T.O.2.2/V02", gyuk=26, ikon="oku", alt=[
   M("Sevgili Kerem, 10 Ekim Cumartesi saat 15.00'te evimizde doğum günü partim var. Gelirsen çok sevinirim. Adres: Çınar Sokak No: 5. Sevgilerle, Ayşe"),
   T(["Kim davet ediyor?", "Ne zaman?", "Nerede?"], [["?Ayşe", "?10 Ekim Cumartesi, 15.00", "?Çınar Sokak No: 5"]], yuk=10)],
   cevap="Ayşe · 10 Ekim Cumartesi 15.00 · Çınar Sokak No: 5"),
  resim("Tarif kartını oku. Kek yapmak için önce ne yapılır?", "2/T.O.2.2/V04", gyuk=22, ikon="oku", alt=[
   M("1. Yumurta ile şekeri çırp. 2. Süt ve unu ekleyip karıştır. 3. Elmaları doğrayıp ekle. 4. Kalıba dök, fırında pişir.")], satir=1,
   cevap="Önce yumurta ile şeker çırpılır."),
 ],
 [
  resim("Kroki üzerinde Ece'nin yerini bul. Ece okula gitmek için hangi yöne dönmeli? Yaz.", "2/T.O.2.2/V08", gyuk=24, satir=1,
        cevap="Krokide okulun bulunduğu yöne (öğretmen krokiye göre kontrol eder)."),
  esl("Okuduğun metinlerdeki kelimeleri anlamlarıyla eşleştir.", ["davetiye", "tarif", "kalıp"], ["Yemeğin nasıl yapıldığını anlatan yazı", "Keki pişirdiğimiz kap", "Birini bir yere çağırmak için yazılan kart"],
      "davetiye → çağırma kartı · tarif → yapılışı anlatan yazı · kalıp → pişirme kabı"),
  dy("Metinlere göre doğru mu, yanlış mı?", [("Parti pazar günü.", "Y"), ("Keke elma eklenir.", "D"), ("Davetiyeyi Kerem yazmış.", "Y")], duz="1. Cumartesi. 3. Ayşe yazmış."),
  adim("Arkadaşına kendi doğum günü davetiyeni sözlü oku; o da kim, ne zaman, nerede sorularını cevaplasın.", ["Davetiyeyi oku.", "Arkadaşın soruları cevaplasın."],
       rozet="İkili", ikon="konus", cevap="Gözlem."),
 ]],
 ["Davetiye, tarif gibi metinleri okuyup anlarım.", "Kim, ne zaman, nerede sorularını cevaplarım.", "Bilmediğim kelimenin anlamını bulurum."],
 amac="Öğrenci günlük hayattaki metinleri (davetiye, tarif, kroki) okuyarak anlam oluşturur. " + NOT,
 materyal=["Etkinlik sayfası"], uygulama=["Metinleri önce sessiz okutun.", "3. görevde krokiyi tahtaya yansıtın."], destek="Soruları sözlü sorun.",
 zengin="Kendi davetiyesini yazsın.", olcme="Bilgiyi metinden doğru buluyor mu?", **HK)

# ---------------- T.O.2.3 ----------------
if yap("T.O.2.3"): E(3, "T.O.2.3", None, "Hatırlayalım: Metni İnceliyorum", [
 [
  metin("Hikâyeyi oku.", "<b>Fidan</b><br>İlkbaharda Kerem, bahçeye küçük bir tohum ekti. Her gün suladı. Bir sabah topraktan minik bir filiz çıktığını gördü. "
        "Yaz gelince bitki büyüdü ve rengârenk çiçekler açtı. Kerem sevinçle annesine koştu: “Anne, sabrımın meyvesini aldım!”",
        gorsel_ekle=("2/T.O.2.3/V05", 24)),
  tablo("Hikâyenin bölümlerini yaz.", ["Giriş", "Gelişme", "Sonuç"], [["?Kerem tohum ekti.", "?Her gün suladı, filiz çıktı.", "?Çiçekler açtı, Kerem sevindi."]], yuk=13),
 ],
 [
  resim("Hangisi gerçek, hangisi hayal? Resimlerin altına yaz.", "2/T.O.2.3/V07", gyuk=24, satir=1, cevap="1. resim gerçek (kedi süt içer), 2. resim hayal (şapkalı, konuşan kedi)."),
  esl("Zıt anlamlıları eşleştir.", ["yaşlı", "sıcak", "açık", "uzun"], ["kısa", "kapalı", "genç", "soğuk"], "yaşlı-genç · sıcak-soğuk · açık-kapalı · uzun-kısa",
      gorsel_ekle=("2/T.O.2.3/V04", 18)),
  yazi("Kerem neden “Sabrımın meyvesini aldım.” dedi?", "Her gün emek verip beklediği için bitkisi çiçek açtı.", satir=1, ikon="dusun"),
  adim("Hikâyeyi üç kişi canlandırın: anlatıcı, Kerem, anne.", ["Giriş, gelişme, sonucu sırayla gösterin."], rozet="Grup", ikon="grup", cevap="Gözlem."),
 ]],
 ["Hikâyenin giriş, gelişme ve sonucunu bulurum.", "Gerçek ve hayali ayırırım.", "Zıt anlamlı kelimeleri bilirim."],
 amac="Öğrenci okuduğu metnin bölümlerini, gerçek-hayal ögelerini ve kelime ilişkilerini çözümler. " + NOT,
 materyal=["Etkinlik sayfası"], uygulama=["Metni sesli okutun.", "6. görevi gruplarla yaptırın."], destek="Bölümleri resimle eşleştirsin.",
 zengin="Hikâyeye yeni bir son yazsın.", olcme="Bölümleri doğru ayırıyor mu?", **HK)

# ---------------- T.O.2.4 ----------------
if yap("T.O.2.4"): E(3, "T.O.2.4", None, "Hatırlayalım: Okurken Ne Etkiler?", [
 [
  resim("Ece aydınlık ve karanlık odada okuyor. Hangisinde daha rahat okur? Neden?", "2/T.O.2.1/V02", gyuk=26, satir=1,
        cevap="Aydınlık odada; karanlıkta gözleri yorulur, harfleri zor seçer."),
  resim("Okuma köşesinde Ece ve Ayşe. Bu köşeyi okuma için uygun yapan neler? Üç şey yaz.", "2/T.O.2.1/V09", gyuk=26, satir=1, ikon="gozle",
        cevap="Kitaplık, rahat halı, sessizlik, aydınlık."),
  sinif("Okumayı kolaylaştıran ve zorlaştıran durumları ayır.", [("Kolaylaştırır", "A, C, E"), ("Zorlaştırır", "B, D")],
        ogeler=["A. Sevdiğim konu", "B. Yüksek sesli müzik", "C. Kısa ve resimli metin", "D. Çok yorgun olmak", "E. Rahat oturmak"], yuk=12),
 ],
 [
  resim("Bu levhalar okuma ortamında ne anlatıyor? Yaz.", "2/T.O.2.1/V10", gyuk=20, ikon="gozle", alt=[
   T(["1", "2", "3", "4"], [["?Radyo yasak", "?Yiyecek yasak", "?Kitaplar burada", "?Zamanına dikkat et"]], yuk=10)], cevap="Radyo yasak · yiyecek yasak · kitaplar · süre"),
  dy("Kendini düşün. Sana uyanları D, uymayanları Y ile işaretle.", [("Okurken dikkatim çabuk dağılır.", "-"), ("Uzun metinlerde sıkılırım.", "-"), ("Resimli kitapları severim.", "-")],
     duz="Öğrenciye özgü."),
  adim("Sınıfın okuma köşesini birlikte düzenleyin.", ["Kitapları türlerine göre dizin.", "Okuma kurallarını yazıp asın."], rozet="Grup", ikon="grup", cevap="Gözlem."),
 ]],
 ["Okumamı etkileyen durumları fark ederim.", "Okumak için uygun ortamı seçerim.", "Dikkatimi toplamanın yollarını bilirim."],
 amac="Öğrenci okuma sürecini etkileyen ortam, ilgi ve dikkat gibi durumları gözden geçirir. " + NOT,
 materyal=["Etkinlik sayfası"], uygulama=["5. görevde cevaplar kişiseldir.", "6. görevi sınıfça yapın."], destek="Durumları resimlerle konuşun.",
 zengin="Evinde kendine bir okuma köşesi planlasın.", olcme="Kendi okuma engellerini tanıyor mu?", **HK)

# ---------------- T.Y.2.1 ----------------
if yap("T.Y.2.1"): E(3, "T.Y.2.1", None, "Hatırlayalım: Yazmaya Hazırım", [
 [
  resim("Kerem iki farklı şekilde yazıyor. Hangisi doğru? Neden?", "2/T.Y.2.1/V01", gyuk=24, satir=1, cevap="1. resim; oturarak, dik ve rahat yazmak gerekir."),
  resim("Defterleri karşılaştır. Düzenli bir defter için neler gerekir?", "2/T.Y.2.1/V11", gyuk=24, satir=2, cevap="Düz satırlar, okunaklı yazı, temizlik, kenar boşluğu."),
  esl("Yazı araçlarını işleviyle eşleştir.", ["Cetvel", "Silgili kalem", "Boya kalemi"], ["Resmi renklendiririm.", "Düz çizgi çizerim.", "Yanlışı düzeltirim."],
      "Cetvel → düz çizgi · Silgili kalem → düzeltme · Boya → renklendirme", gorsel_ekle=("2/T.Y.2.1/V12", 20)),
 ],
 [
  resim("Yazma planına bak: Düşün, yaz, kontrol et. Sen de nineni anlatan iki cümle yaz ve kontrol et.", "2/T.Y.2.1/V04", gyuk=18, satir=2, ikon="yaz",
        cevap="Öğrenciye özgü."),
  isaret("Yazdıktan sonra kontrol ederim:", [("Cümle başında büyük harf var mı?", 1), ("Sonunda nokta var mı?", 1), ("Kelimeler arasında boşluk var mı?", 1)]),
  adim("Arkadaşına küçük bir not yaz ve ver.", ["Neden yazdığını düşün.", "Notu yaz.", "Arkadaşın okusun ve cevap yazsın."], rozet="İkili", ikon="yaz", cevap="Öğrenciye özgü.",
       gorsel_ekle=("2/T.Y.2.1/V10", 16)),
 ]],
 ["Yazarken doğru otururum.", "Yazmadan önce düşünür, plan yaparım.", "Yazdığımı kontrol ederim."],
 amac="Öğrenci yazma duruşu, araçları ve yazma planını (düşün-yaz-kontrol et) hatırlar. " + NOT,
 materyal=["Etkinlik sayfası"], uygulama=["Doğru duruşu sınıfça gösterin.", "6. görevde notları eşler değiştirsin."], destek="Tek cümle yazsın.",
 zengin="Notunu süsleyip karta dönüştürsün.", olcme="Kontrol adımlarını uyguluyor mu?", **HK)

# ---------------- T.Y.2.2 ----------------
if yap("T.Y.2.2"): E(3, "T.Y.2.2", None, "Hatırlayalım: Ne Yazsam?", [
 [
  resim("Kardan adamın hikâyesini resimlere bakarak yaz.", "2/T.Y.2.2/V01", gyuk=24, ikon="yaz", satir=3,
        cevap="Örnek: Kar yağdı. Çocuklar kardan adam yaptı. Kardan adam tamamlandı. Güneş çıkınca eridi."),
  resim("Hikâyenin sonu boş. Ne olabilir? Çiz ve bir cümleyle yaz.", "2/T.Y.2.2/V03", gyuk=22, ikon="ciz", alt=[C(22)], satir=1,
        cevap="Örnek: Dedesi uzun bir sopayla topu indirdi."),
 ],
 [
  resim("Ceylanı betimleyen üç cümle yaz.", "2/T.Y.2.2/V10", gyuk=22, satir=2, ikon="gozle", cevap="Örnek: Ceylanın ince bacakları var. Çok hızlı koşar. Gözleri iri ve parlaktır."),
  sinif("Bu yazılar hangi türe uyar?", [("Davetiye", "B"), ("Mektup", "A"), ("Liste", "C")], ogeler=["A. Sevgili Ninem, seni çok özledim…", "B. Cumartesi partime gel!",
        "C. Süt, ekmek, elma"], yuk=12),
  dy("Doğru mu?", [("Bir hikâyede olaylar sırayla yazılır.", "D"), ("Betimleme yaparken sadece rengi yazarız.", "Y")]),
  yazi("Arkadaşınla birlikte bir davetiye metni yazın.", "Öğrenciye özgü (kim, ne, ne zaman, nerede).", satir=2, rozet="İkili", gorsel_ekle=("2/T.Y.2.2/V04", 16)),
 ]],
 ["Resimlerden hikâye yazabilirim.", "Bir varlığı betimleyebilirim.", "Davetiye, mektup gibi yazılar yazabilirim."],
 amac="Öğrenci görsellerden hareketle olay yazısı ve betimleme yazar, yazı türlerine uygun içerik oluşturur. " + NOT,
 materyal=["Etkinlik sayfası"], uygulama=["1. görevi önce sözlü yaptırın."], destek="Cümle başlatıcıları verin.", zengin="Hikâyeye başlık yazsın.",
 olcme="Cümleleri sıralı ve resimle uyumlu mu?", **HK)

# ---------------- T.Y.2.3 ----------------
if yap("T.Y.2.3"): E(3, "T.Y.2.3", None, "Hatırlayalım: Yazı Kuralları", [
 [
  resim("İki sayfayı karşılaştır. Düzenli sayfada neler var? Yaz.", "2/T.Y.2.3/V02", gyuk=24, satir=2, cevap="Başlık ortada, paragraf başı içeride, satırlar düz, kenar boşluğu var."),
  resim("Sözcükler arası boşluğu incele. Hangi satır doğru yazılmış?", "2/T.Y.2.3/V07", gyuk=20, satir=1, cevap="1. satır; sözcükler arasında düzenli boşluk var."),
  dy("Büyük harf kurallarına göre doğru mu?", [("Kedimin adı Pamuk.", "D"), ("ankara başkentimizdir.", "Y"), ("Ece ile parka gittik.", "D")], duz="2. Ankara."),
 ],
 [
  resim("Zarfa adres yazarken gönderen ve alıcı nereye yazılır? Yaz.", "2/T.Y.2.3/V05", gyuk=22, satir=1, cevap="Gönderen sol üste, alıcı sağ alta yazılır."),
  esl("İşaretleri cümlelerle eşleştir.", ["Bugün hava çok güzel", "Kaç yaşındasın", "Eyvah, yangın var"], ["!", ".", "?"], "1 → . · 2 → ? · 3 → !"),
  adim("Dikte oyunu: Arkadaşın bir cümle söylesin, sen yaz; sonra yer değiştirin.", ["Büyük harfe ve noktaya dikkat edin.", "Birbirinizin yazısını kontrol edin."],
       rozet="İkili", alt=[Y(2)], cevap="Öğrenciye özgü.", gorsel_ekle=("2/T.Y.2.3/V14", 16)),
 ]],
 ["Sayfa düzenine dikkat ederim.", "Büyük harf ve noktalama işaretlerini doğru kullanırım.", "Sözcükler arasında boşluk bırakırım."],
 amac="Öğrenci sayfa düzeni, büyük harf, noktalama ve sözcük aralığı kurallarını uygular. " + NOT,
 materyal=["Etkinlik sayfası", "Zarf (isteğe bağlı)"], uygulama=["6. görevi eşlerle yaptırın."], destek="Noktalama işaretlerini kartla gösterin.",
 zengin="Bir mektup zarfını gerçek gibi doldursun.", olcme="Kuralları kendi yazısında uyguluyor mu?", **HK)
