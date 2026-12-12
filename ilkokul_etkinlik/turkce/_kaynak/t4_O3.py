import sys; sys.path.insert(0, "/mnt/project-files/ilkokul_etkinlik/turkce/_kaynak")
from h import *
SEC = [a for a in sys.argv[1:] if not a.startswith("-")]
def yap(k): return not SEC or k in SEC

# ---------------- T.4.3.31 ----------------
if yap("T.4.3.31"): E(4, "T.4.3.31", None, "Metinleri Karşılaştırıyorum", [
 [
  metin("İki metni oku.", "<b>1. Metin (Bilgi kartı):</b> Ceylan, ince bacaklı ve çok hızlı koşan bir hayvandır. Bozkırlarda sürüler hâlinde yaşar. Ot ve yaprakla beslenir.<br>"
        "<b>2. Metin (Masal):</b> Bir zamanlar Ceylan Pırıl, ormanın en hızlı koşucusuydu. Bir gün yarışta tavşana yenildi, çünkü yolda durup çiçek koklamıştı. "
        "Pırıl o gün acele etmemenin de güzel olduğunu anladı.", gorsel_ekle=("3/T.K.3.2/V11", 18)),
  tablo("İki metni karşılaştır.", ["", "1. Metin", "2. Metin"], [["Türü", "?Bilgi kartı", "?Masal"], ["Amacı", "?Bilgi vermek", "?Eğlendirmek, ders vermek"],
   ["Gerçek mi, hayal mi?", "?Gerçek", "?Hayal ögeleri var"]], yuk=9, ikon="dusun"),
  isaret("İki metnin ortak yönü nedir?", [("İkisi de ceylanı anlatır.", 1), ("İkisi de bilgi verir.", 0), ("İkisi de ceylanın hızından söz eder.", 1)]),
 ],
 [
  resimler("Aynı konuyu anlatan iki görsel: Hangisi bilgi kartına, hangisi masala uygun?", [("3/T.O.3.3/V12", "", "Bilgi kartı", None), ("3/T.O.3.3/V05", "", "Masal", None)],
   gyuk=22, sutun=50, bos_en=34, cevap="Kuş kartları → bilgi kartı · Gece ormanda kurt ve ceylan → masal"),
  esl("Metinlerde geçen kelimeleri eşleştir.", ["bozkır", "sürü", "yarış"], ["Birlikte yaşayan hayvan topluluğu", "Ağaçsız, geniş düzlük", "Kimin daha iyi olduğunu görmek için yapılan yarışma"],
      "bozkır → ağaçsız düzlük · sürü → hayvan topluluğu · yarış → yarışma"),
  yazi("Hangi metni okumaktan daha çok hoşlandın? Neden?", "Öğrenciye özgü gerekçeli cevap.", satir=1, ikon="dusun", rozet="İkili", gorsel_ekle=("3/T.O.3.1/V11", 16)),
 ]],
 ["Metinleri tür, amaç ve konu yönünden karşılaştırabiliyorum.", "Metinlerin benzer ve farklı yönlerini bulabiliyorum.", "Tercihimi gerekçelendirebiliyorum."],
 amac="Öğrenci metinler arasında tür, konu ve amaç bakımından karşılaştırma yapar.", materyal=["Etkinlik sayfası"], uygulama=["Karşılaştırmayı tahtada tabloyla modelleyin."],
 destek="Tek ölçütle (gerçek/hayal) karşılaştırsın.", zengin="Aynı konuda iki farklı türde metin yazsın.", olcme="Karşılaştırma ölçütlerini doğru kullanıyor mu?", bicim="ikili")

# ---------------- T.4.3.32 ----------------
if yap("T.4.3.32"): E(4, "T.4.3.32", None, "Dijital Mesajlar", [
 [
  resim("Mesajlaşmayı oku ve soruları cevapla.", "3/T.O.3.2/V15", gyuk=22, ikon="oku", alt=[
   M("<b>Öğretmen:</b> Yarınki gezi saat 9.00'da. Yanınıza su ve şapka alın.<br><b>Ece:</b> Öğle yemeği verilecek mi?<br><b>Öğretmen:</b> Hayır, beslenmenizi getirin.<br><b>Kerem:</b> Tamam öğretmenim, anlaşıldı."),
   T(["Gezi saat kaçta?", "Ne getirilmeli?", "Kerem ne cevap verdi?"], [["?9.00", "?Su, şapka, beslenme", "?Anladığını söyledi."]], yuk=11)],
   cevap="9.00 · su, şapka, beslenme · onaylıyor"),
  resim("Mesajlardaki yüz simgeleri ne anlatıyor? Yaz.", "4/T.4.3.22/V06", gyuk=20, satir=1, cevap="Mutluluk, üzüntü, şaşkınlık gibi duyguları gösterir."),
  esl("Tablet simgelerini anlamlarıyla eşleştir.", ["Kitap simgesi", "Kamera simgesi", "Saat simgesi"], ["Fotoğraf çekmek", "E-kitap okumak", "Zamanı görmek, alarm kurmak"],
      "Kitap → e-kitap · Kamera → fotoğraf · Saat → zaman/alarm", gorsel_ekle=("4/T.4.3.22/V14", 16)),
 ],
 [
  dy("Dijital mesajlarla ilgili doğru mu?", [("Tanımadığım kişilerin mesajlarına cevap vermem.", "D"), ("Şifremi arkadaşlarımla paylaşırım.", "Y"), ("Mesajlarımda nazik bir dil kullanırım.", "D")],
     duz="2. Şifre kimseyle paylaşılmaz."),
  yazi("Öğretmenine kısa ve kibar bir mesaj yaz: Yarın hasta olduğun için okula gelemeyeceksin.", "Örnek: İyi akşamlar öğretmenim, yarın hasta olduğum için okula gelemeyeceğim. Ece", satir=2,
       gorsel_ekle=("3/T.K.3.3/V15", 16)),
  adim("Eşinle kâğıt üzerinde “mesajlaşın”: Hafta sonu için buluşma planı yapın.", ["Saat ve yeri belirleyin.", "Kısa ve anlaşılır yazın."], rozet="İkili", alt=[Y(2)], cevap="Öğrenciye özgü."),
 ]],
 ["Kısa dijital metinlerdeki mesajı anlayabiliyorum.", "Simgelerin anlamını biliyorum.", "Güvenli ve nazik mesajlaşırım."],
 amac="Öğrenci kısa ve basit dijital metinlerdeki mesajı kavrar.", materyal=["Etkinlik sayfası"], uygulama=["Dijital güvenliği konuşun."], destek="Mesajları sesli okuyun.",
 zengin="Sınıf için dijital görgü kuralları listesi yazsın.", olcme="Mesajdaki bilgiyi doğru çıkarıyor mu?", bicim="ikili")

# ---------------- T.4.3.34 ----------------
if yap("T.4.3.34"): E(4, "T.4.3.34", None, "Grafik ve Tablo Okuyorum", [
 [
  resim("Sınıfın en sevdiği yiyecekleri gösteren grafiği incele.", "4/T.4.3.34/V01", gyuk=26, ikon="gozle", alt=[
   T(["En çok sevilen?", "En az sevilen?", "Toplam kaç öğrenci?"], [["?8 kişinin seçtiği yiyecek", "?3 kişinin seçtiği yiyecek", "?22"]], yuk=11)],
   cevap="8, 3, 6, 5 → en çok 8, en az 3, toplam 22"),
  resim("Çetele tablosunu oku: Hangi hayvanı kaç kişi seçmiş?", "4/T.4.3.34/V03", gyuk=20, ikon="gozle", alt=[T(["Kedi", "Köpek", "Serçe"], [["?7", "?4", "?9"]], yuk=10)],
        cevap="Kedi 7 · köpek 4 · serçe 9"),
  yazi("Bitkinin boyu haftalara göre nasıl değişmiş? Yaz.", "Her hafta uzamış: 1, 2, 4, 5, 8 cm. En çok son hafta uzamış.", satir=1, ikon="gozle", gorsel_ekle=("4/T.4.3.34/V06", 20)),
 ],
 [
  resim("Grafikte bir sütun eksik. Toplam 20 hayvan sayıldıysa köpek kaç tanedir?", "4/T.4.3.34/V13", gyuk=20, satir=1, cevap="20 - (5 + 7 + 2) = 6 köpek"),
  dy("Hava durumu çizelgesine göre doğru mu?", [("Hafta boyunca her gün güneşli.", "Y"), ("Çizelge bir haftayı gösteriyor.", "D")], gorsel_ekle=("4/T.4.3.34/V09", 18),
     duz="1. Çizelgede farklı hava durumları var."),
  adim("Sınıf anketi yapın: “En sevdiğin mevsim hangisi?” Sonuçları tabloya yazın.", ["Her öğrenciye sorun.", "Çetele tutun.", "Sonucu söyleyin."], rozet="Grup",
       alt=[T(["İlkbahar", "Yaz", "Sonbahar", "Kış"], [["?", "?", "?", "?"]], yuk=10)], cevap="Öğrenciye özgü anket sonuçları."),
 ]],
 ["Grafik ve tabloları okuyabiliyorum.", "Grafikteki bilgileri karşılaştırabiliyorum.", "Topladığım bilgileri tabloya yazabiliyorum."],
 amac="Öğrenci grafik, tablo ve çizelgelerle ilgili soruları cevaplar.", materyal=["Etkinlik sayfası"], uygulama=["Grafik okumayı adım adım modelleyin (başlık, eksen, değer)."],
 destek="Sütunların üstüne sayıları yazdırın.", zengin="Anket sonuçlarını sütun grafiğine dönüştürsün.", olcme="Grafikten doğru veri okuyor mu?", bicim="grup")

# ---------------- T.4.3.36 ----------------
if yap("T.4.3.36"): E(4, "T.4.3.36", None, "Bu Bilgi Güvenilir mi?", [
 [
  resim("Kütüphanede kaynak arayan Ayşe'ye bak. Bir ödev için hangi kaynaklar güvenilirdir?", "3/T.Y.3.1/V06", gyuk=22, satir=1,
        cevap="Ansiklopedi, ders kitabı, uzmanların yazdığı kitaplar, resmî kurumların siteleri."),
  sinif("Kaynakları ayır.", [("Güvenilir", "A, C, E"), ("Kontrol edilmeli", "B, D")], ogeler=["A. Ansiklopedi", "B. Tanımadığım birinin paylaşımı", "C. Ders kitabı",
        "D. Yazarı belli olmayan site", "E. Bilim insanının kitabı"], yuk=12, gorsel_ekle=("3/T.O.3.1/V01", 16)),
  metin("Paylaşımı oku.", "“DİKKAT! Kediler 30 metreden atlasa bile hiç yaralanmaz! Bunu herkese gönderin!”", alt=[M("Bu bilgiye güvenir misin? Neden?"), Y(1)],
        cevap="Güvenmem; kaynak belli değil, abartılı ve doğru değil."),
 ],
 [
  isaret("Bir bilginin güvenilir olup olmadığını anlamak için ne yaparım?", [("Kimin yazdığına bakarım.", 1), ("Başka kaynaklarla karşılaştırırım.", 1), ("Büyük harfle yazıldıysa inanırım.", 0),
         ("Öğretmenime ya da aileme sorarım.", 1)], gorsel_ekle=("4/T.4.3.22/V14", 16)),
  dy("Doğru mu?", [("İnternetteki her bilgi doğrudur.", "Y"), ("Haberlerin kaynağını sorgulamalıyız.", "D")], duz="1. İnternetteki bilgiler kontrol edilmelidir."),
  adim("Bilgi dedektifi: Grubunuzla “Leylekler kışın nereye gider?” sorusunun cevabını iki farklı kaynaktan bulun.", ["İki kaynak seçin.", "Bilgileri karşılaştırın.", "Aynı mı, farklı mı?"],
       rozet="Grup", alt=[Y(1)], cevap="Afrika'ya göç ederler (iki kaynak karşılaştırılır).", gorsel_ekle=("4/T.4.1.1/V07", 14)),
 ]],
 ["Bilgi kaynaklarının güvenilirliğini sorgulayabiliyorum.", "Güvenilir kaynakları tanıyorum.", "Bilgiyi farklı kaynaklarla karşılaştırabiliyorum."],
 amac="Öğrenci bilgi kaynaklarının güvenilirliğini sorgular.", materyal=["Etkinlik sayfası", "Ansiklopedi, kitaplar"], uygulama=["Yanlış bilgi örneklerini sınıfta konuşun."],
 destek="Kaynak kartlarını iki gruba ayırsın.", zengin="Güvenilir kaynak listesi hazırlasın.", olcme="Kaynağı ve kanıtı sorguluyor mu?", bicim="grup")

# ---------------- T.4.3.37 ----------------
if yap("T.4.3.37"): E(4, "T.4.3.37", None, "Olaylar Hakkında Düşüncem", [
 [
  metin("Metni oku.", "Okulda kütüphane için kitap kampanyası başladı. Yusuf en sevdiği iki kitabını getirdi. Kerem ise “Benim kitaplarım bana lazım.” diyerek kitap getirmedi. "
        "Bir hafta sonra kütüphane yüzlerce kitapla doldu. Kerem kütüphaneden ödünç aldığı kitabı okurken Yusuf'un bağışladığı kitap olduğunu gördü.", gorsel_ekle=("4/T.4.3.16/V15", 20)),
  yazi("Yusuf'un davranışı hakkında ne düşünüyorsun? Neden?", "Öğrenciye özgü (ör. Doğru yapmış; paylaşmak herkesin okumasını sağlar).", satir=2, ikon="dusun"),
  yazi("Kerem'in yerinde olsaydın ne yapardın?", "Öğrenciye özgü.", satir=1, ikon="dusun", gorsel_ekle=("4/T.4.3.16/V11", 16)),
 ],
 [
  sinif("Cümleleri ayır.", [("Olay", "A, C"), ("Düşünce (görüş)", "B, D")], ogeler=["A. Yusuf iki kitap getirdi.", "B. Bence Kerem de getirmeliydi.", "C. Kütüphane kitapla doldu.",
        "D. Bu kampanya çok güzel bir fikir."], yuk=12),
  resim("Metne uygun duygu yüzünü seç: Kerem son sahnede ne hissetmiş olabilir?", "4/T.4.3.17/V15", gyuk=18, satir=1, cevap="Şaşkın / mahcup; çünkü kitap vermediği hâlde Yusuf'un kitabını okuyordu."),
  adim("Görüş çemberi: Grupça “Kitap bağışlamak gerekli mi?” sorusunu tartışın.", ["Her biriniz düşüncesini söylesin.", "“Katılıyorum çünkü…” ya da “Katılmıyorum çünkü…” deyin."],
       rozet="Grup", cevap="Gözlem."),
 ]],
 ["Metindeki olaylar hakkında düşüncemi söyleyebiliyorum.", "Düşüncemi gerekçelendirebiliyorum.", "Olay ile görüşü ayırt edebiliyorum."],
 amac="Öğrenci okuduğu metindeki olaylara ilişkin düşüncelerini ifade eder.", materyal=["Etkinlik sayfası"], uygulama=["Farklı görüşlere saygıyı vurgulayın."],
 destek="Görüş kalıbını verin.", zengin="Metne farklı bir son yazıp görüşünü açıklasın.", olcme="Görüşünü metindeki olaylarla destekliyor mu?", bicim="grup")
