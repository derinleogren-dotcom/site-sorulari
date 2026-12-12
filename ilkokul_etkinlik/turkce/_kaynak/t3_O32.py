import sys; sys.path.insert(0, "/mnt/project-files/ilkokul_etkinlik/turkce/_kaynak")
from h import *

E(3, "T.O.3.2", None, "Afiş, Kart ve Mesaj Okuyorum", [
 [
  resim("Afişi oku. Afişteki bilgileri tabloya yaz.", "3/T.O.3.2/V03", gyuk=40, ikon="oku", alt=[
   M("<b>AĞAÇ DİKME ŞENLİĞİ</b><br>14 Kasım Cumartesi, saat 10.00'da buluşuyoruz. "
     "Fidanınızı ve küçük bir küreğinizi getirmeyi unutmayın."),
   T(["Ne yapılacak?", "Nerede?", "Ne zaman?", "Ne getirmeli?"],
     [["?Ağaç (fidan) dikilecek", "?Okul bahçesinde", "?14 Kasım Cumartesi, 10.00", "?Fidan ve küçük kürek"]], yuk=14)],
   cevap="Ağaç dikilecek · okul bahçesi · 14 Kasım Cumartesi saat 10.00 · fidan ve küçük kürek"),
  resim("Bilgi kartını oku. Sonra D ya da Y ile işaretle.", "3/T.O.3.2/V06", gyuk=34, ikon="oku", gen="yarim", cevap="Kartı okur; bilgiler 3. görevde kullanılır.", alt=[
   M("Leylekler yuvalarını çatılara ve bacalara yapar. Göl kenarında kurbağa ve balık yakalar. Sonbaharda sıcak ülkelere göç eder.")]),
  dy("Karttaki bilgilere göre işaretle.", [
   ("Leylekler yuvasını ağaç kovuğuna yapar.", "Y"),
   ("Leylekler balık ve kurbağa ile beslenir.", "D"),
   ("Leylekler kışı bizim köyde geçirir.", "Y"),
   ("Leylekler sonbaharda göç eder.", "D")],
   duz="1. Yuvalarını çatılara ve bacalara yapar. 3. Sonbaharda sıcak ülkelere göç eder.", gen="yarim"),
 ],
 [
  resimler("Kelebeğin hayatını anlatan metni oku. Resimlerin altındaki kutulara sıra numarası yaz.", [
   ("3/T.O.3.2/V10", "", "1", [0, 0, .25, 1]), ("3/T.O.3.2/V10", "", "2", [.25, 0, .5, 1]),
   ("3/T.O.3.2/V10", "", "3", [.5, 0, .7, 1]), ("3/T.O.3.2/V10", "", "4", [.7, 0, 1, 1])],
   gyuk=26, sutun=25, alt=[M("Kelebek, yaprağa küçük yumurtalar bırakır. Yumurtadan tırtıl çıkar ve yaprakları yiyerek büyür. "
     "Tırtıl kendini bir kozanın içine kapatır. Günler sonra kozadan rengârenk bir kelebek çıkar.")],
   cevap="Yumurta 1, tırtıl 2, koza 3, kelebek 4", ikon="oku"),
  resim("Arkadaşınla mesajları karşılıklı sesli okuyun. Soruları cevaplayın.", "3/T.O.3.2/V15", gyuk=26, ikon="oku", rozet="İkili", alt=[
   M("<b>Ayşe:</b> Yarın kütüphaneye gidiyor muyuz?<br><b>Kerem:</b> Evet ama saat 2'de değil, 3'te. Dişçiye gideceğim.<br>"
     "<b>Ayşe:</b> Tamam. Ödünç aldığım leylek kitabını getireceğim.<br><b>Kerem:</b> Ben de defterimi getiririm. Görüşürüz!"),
   T(["Soru", "Cevap"], [["Kütüphaneye saat kaçta gidecekler?", "?Saat 3'te"],
                         ["Kerem neden saati değiştirdi?", "?Dişçiye gideceği için"],
                         ["Ayşe yanında ne getirecek?", "?Leylek kitabını"]], yuk=9)],
   cevap="Saat 3 · Kerem dişçiye gidecek · Ayşe leylek kitabını getirecek"),
  yazi("Ece'nin düşüncesine katılıyor musun? Afişteki bilgiyi kullanarak açıkla.",
       "Katılmıyorum. Afişte şenliğin 14 Kasım Cumartesi günü olduğu yazıyor.",
       satir=1, balon="Ece: “Şenlik pazar günü. Hemen fidanımızı alalım!”", ikon="dusun"),
 ]],
 ["Okuduğum metinden önemli bilgileri bulabiliyorum.",
  "Olayları metindeki sıraya göre dizebiliyorum.",
  "Okuduklarımla ilgili sorulara cevap verebiliyorum."],
 amac="Öğrenci afiş, bilgi kartı, bilgilendirici metin ve dijital mesaj gibi farklı metinleri okuyarak ne, nerede, ne zaman, neden sorularına cevap verir; kelime anlamını bağlamdan çıkarır ve olay sırasını belirler.",
 materyal=["Etkinlik sayfası", "Okul panosundaki bir duyuru ya da afiş", "Renkli kalem"],
 uygulama=["Derse “Bir afişe bakınca ilk neyi ararsınız?” sorusuyla başlayın.",
           "1-3. görevlerde önce metni sessiz okutun, sonra bir öğrenciye sesli okutun. Cevabın metindeki yerini parmakla göstermelerini isteyin.",
           "4. görevde kelebek metnindeki önce, sonra, günler sonra gibi sıra bildiren sözcüklerin altını çizdirin.",
                      "5. görevi ikili yaptırın: biri Ayşe, biri Kerem olsun. Ödev olarak okul panosundaki bir duyuruyu okuyup ne, nerede, ne zaman bilgilerini yazmalarını isteyin."],
 destek="Metni sizinle birlikte okusun. Tablodaki soruları tek tek sorun, cevabın geçtiği cümleyi işaretlemesine yardım edin.",
 zengin="Sınıfın bir sonraki etkinliği için kendi afişini hazırlasın: başlık, ne, nerede, ne zaman bilgilerini eksiksiz yazsın.",
 olcme="Öğrenci bilgiyi metinde doğru yerde buluyor mu? Kendi tahminini metindeki bilgiyle karıştırıyor mu (ör. Ece'nin pazar yanılgısı)? Kelime anlamını cümleden çıkarabiliyor mu?",
 bicim="bireysel")
