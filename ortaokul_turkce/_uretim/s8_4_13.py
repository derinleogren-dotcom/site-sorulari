"""8 · T.8.4.13 · İçeriğe uygun başlık."""
import sys; sys.path.insert(0, "/home/user/repo/ortaokul_turkce/_uretim")
from ortak8s import *
K = "T.8.4.13"; MET = "Yazdıklarının içeriğine uygun başlık belirler."; H = "Yazma · başlık belirleme"
TARIF = plan(K); kok, SET, V, W = kur(8, K, TARIF, {}); D = betim(K)
ILKE = "Başlık, metnin konusunu ya da ana fikrini yansıtır; kısa, öz, dikkat çekici ve metnin bütününü kapsayıcı olur. Metin türüne uygun seçilir: haberde olayı özetleyen bilgilendirici manşet, hikâyede merak uyandıran başlık, bilgilendirici metinde konuyu açıkça bildiren başlık. Ara başlıklar alt bölümlerin konusunu verir ve ana başlığın kapsamında kalır."
q, t = yapici(K, ILKE, "başlık belirleme", D, V)
om = lambda z, v, g, tam, kis, tur="resim": M(z, tur, R + D[v].strip(), g, tam, kis, "Yanıt yok.", **W(v))
S = []
S.append(q("K", ["arı"], "V01", "\"Arılar çiçekten çiçeğe konarak polen taşır; bu sayede bitkiler tozlaşır ve meyve oluşur. Arılar olmasaydı sofralarımızdaki pek çok meyve ve sebze yok olurdu.\"", "<b>Görseldeki sayfada yer alan bu metne en uygun başlık hangisidir?</b>",
  ["Sofralarımızın Görünmez Kahramanları: Arılar", "Bal Nasıl Yapılır?", "Çiçeklerin Renkleri", "Böceklerden Korkmayın"], "Ana fikir.",
  {"B": "Dar.", "C": "Yan.", "D": "İlgisiz."}, "K1 ana fikir başlığı"))
S.append(q("O", ["dört kart"], "V02", "", "<b>Kartlardan hangisine \"Göç Yolunda Bir Konuk\" başlığı uygundur?</b>",
  ["Damdaki leylek", "Kurt ve ceylan", "Fırından çıkan ekmek", "Fırlayan roket"], "Göçmen kuş.",
  {"B": "Değil.", "C": "Değil.", "D": "Değil."}, "K2 resim-başlık"))
S.append(q("Z", ["sel"], "V03", "", "<b>Gazetenin ön sayfasındaki habere en uygun manşet hangisidir?</b>",
  ["Sağanak Yağış Sokakları Sular Altında Bıraktı", "Yağmurun Ardından Gökkuşağı", "Su Hayattır", "Bir Yaz Günü Anısı"], "Olay.",
  {"B": "Değil.", "C": "Genel.", "D": "Tür."}, "K3 manşet"))
S.append(q("K", ["kitap kapağı"], "V04", "", "<b>Kapaktaki resme göre bu kitaba en uygun başlık hangisidir?</b>",
  ["Karlı Dağların Bozkurdu", "Deniz Kenarında Bir Yaz", "Şehir Kedileri", "Uzaya Yolculuk"], "Bozkurt, dağ.",
  {"B": "Değil.", "C": "Değil.", "D": "Değil."}, "K4 kapak başlığı"))
S.append(q("O", ["sütun"], "V05", "", "<b>Grafiğe göre aşağıdakilerden hangisi <u>söylenemez</u>?</b>",
  ["Konuyla ilgisiz başlık, başlıksız yazılarla aynı oranda okunmuştur.", "İlgi çekici ve konuya uygun başlıklı yazılar en çok okunmuştur.", "Sıradan başlıklı yazılar, başlıksız yazıların iki katından fazla okunmuştur.", "En az okunan yazılar başlıksız olanlardır."], "20≠15.",
  {"B": "75.", "C": "40>30.", "D": "15."}, "K5 grafik olumsuz", tur="grafikli"))
S.append(q("Z", ["seçim"], "V06", "\"Zeynep'in yazısı: Babaannesinin köyde ona ekmek yapmayı öğrettiği yazı anlatıyor.\"", "<b>Zeynep'in tik koyduğu başlık hangisi olmalıdır?</b>",
  ["Babaannemin Ekmek Teknesi", "Ekmeğin Tarihi", "Şehirde Bir Gün", "Fırınların Çalışma Saatleri"], "İçerik.",
  {"B": "Bilgi.", "C": "Ters.", "D": "İlgisiz."}, "K6 içerik-başlık"))
S.append(q("K", ["afiş"], "V07", "", "<b>Afişin başlık bandına yazılacak en uygun başlık hangisidir?</b>",
  ["Bir Fidan da Sen Dik!", "Okulumuzun Spor Takımı", "Kitap Okuma Haftası", "Bilim Şenliği Sonuçları"], "Fidan.",
  {"B": "Değil.", "C": "Değil.", "D": "Değil."}, "K7 afiş başlığı"))
S.append(q("O", ["gönderi"], "V08", "", "<b>Gönderideki fotoğrafa en uygun ve dikkat çekici başlık hangisidir?</b>",
  ["Minik Patilerin İlk Günü", "Kediler Hakkında Bilmeniz Gereken Her Şey", "Evcil Hayvan Mamaları", "Köpek Eğitimi"], "Yavrular.",
  {"B": "Kapsam geniş.", "C": "Değil.", "D": "Değil."}, "K8 gönderi başlığı"))
S.append(q("Z", ["pasta"], "V09", "", "<b>Grafiğe göre hangisi doğrudur?</b>",
  ["Başlıkların yaklaşık yarısı yazının ana fikrini vermektedir.", "En az kullanılan başlık türü soru biçimindedir.", "Kişi ya da yer adı içeren başlıklar alıntı başlıklardan azdır.", "Soru biçiminde başlık, ana fikri veren başlıktan fazladır."], "%45.",
  {"B": "%15.", "C": "20>15.", "D": "Ters."}, "K9 pasta", tur="grafikli"))
S.append(q("K", ["kapsayıcı"], "V10", "", "<b>Orman, fabrika ve kitap yığını ara başlıklarını kapsayan en uygun ana başlık hangisidir?</b>",
  ["Ağaçtan Kitaba: Kâğıdın Yolculuğu", "Ormanlarımızdaki Hayvanlar", "Fabrika İşçileri", "En Sevdiğim Kitap"], "Kapsayıcı.",
  {"B": "Dar.", "C": "Dar.", "D": "Dar."}, "K10 kapsayıcı başlık"))
S.append(q("O", ["film afişi"], "V11", "", "<b>Can ve Defne'nin baktığı film afişine en uygun başlık hangisidir?</b>",
  ["Yıldızlara Yolculuk", "Denizlerin Derinliklerinde", "Çöldeki Kervan", "Köy Düğünü"], "Roket, gezegen.",
  {"B": "Değil.", "C": "Değil.", "D": "Değil."}, "K11 afiş-başlık"))
S.append(q("Z", ["çizgi"], "V12", "", "<b>Grafikten başlık yazacak bir öğrenci için çıkarılabilecek en uygun sonuç hangisidir?</b>",
  ["Kısa başlıklar okurun aklında daha çok kalır.", "Başlık uzadıkça hatırlanma oranı artar.", "Başlık uzunluğu hatırlamayı etkilemez.", "On sözcüklü başlık en etkilidir."], "80→30.",
  {"B": "Ters.", "C": "Etkiler.", "D": "30."}, "K12 çizgi sonuç", tur="grafikli"))
S.append(q("K", ["spor dergisi"], "V13", "I. Şampiyonluk Kupası Evine Döndü\nII. Genç Yıldızlar Sahnede\nIII. Mutfakta Kolay Tarifler", "<b>Bunlardan hangileri dergi kapağındaki ara başlık bantlarına uygundur?</b>",
  ["I ve II", "Yalnız III", "I ve III", "II ve III"], "Spor.",
  {"B": "Tarif.", "C": "III.", "D": "III."}, "K13 öncüllü ara başlık"))
S.append(t("O", ["hikâye"], "\"Kaybolan defterini günlerce arayan Elif, sonunda onu küçük kardeşinin oyuncak kutusunda, resimlerle dolu bulur.\"\n\n<b>Bu hikâyeye merak uyandıran en uygun başlık hangisidir?</b>",
  ["Oyuncak Kutusundaki Sır", "Defterler ve Kalemler", "Elif'in Okulu", "Kardeşler Arasındaki Kavgalar"], "Merak.",
  {"B": "Genel.", "C": "İlgisiz.", "D": "Yan."}, "K14 merak başlığı"))
S.append(t("Z", ["kısalık"], "<b>Aşağıdakilerden hangisi başlık olarak en az uygundur?</b>",
  ["Okulumuzun Bahçesine Geçen Hafta Salı Günü Öğrenciler ve Öğretmenler Tarafından Fidan Dikildi", "Bahçemize Fidan Diktik", "Okulumuz Yeşilleniyor", "Yeşil Bir Gelecek İçin"], "Uzun.",
  {"B": "Kısa.", "C": "Kısa.", "D": "Kısa."}, "K15 uzunluk"))
S.append(t("K", ["olumsuz"], "<b>Başlık belirlerken aşağıdakilerden hangisi <u>yapılmamalıdır</u>?</b>",
  ["Metnin yalnızca bir ayrıntısını yansıtan, bütünü kapsamayan başlık seçmek", "Ana fikri yansıtan başlık seçmek", "Kısa ve dikkat çekici olmasına özen göstermek", "Metin türüne uygun başlık seçmek"], "Kapsayıcılık.",
  {"B": "Yapılır.", "C": "Yapılır.", "D": "Yapılır."}, "K16 olumsuz"))
S.append(t("O", ["bilgilendirici"], "\"Deprem çantasında su, el feneri, düdük, ilk yardım malzemesi ve kimlik fotokopisi bulunmalıdır. Çanta kolay ulaşılabilir bir yerde tutulmalıdır.\"\n\n<b>Bu bilgilendirici metne en uygun başlık hangisidir?</b>",
  ["Deprem Çantasında Neler Olmalı?", "Korkunç Bir Gece", "Fenerin İcadı", "Çantamı Kaybettim"], "Konu.",
  {"B": "Hikâye.", "C": "Yan.", "D": "İlgisiz."}, "K17 bilgilendirici başlık"))
S.append(t("Z", ["tarif"], "<b>Doğum günü pastası yapımını adım adım anlatan bir tarif kartına en uygun başlık hangisidir?</b>",
  ["Kolay Doğum Günü Pastası", "Unutulmaz Bir Doğum Günü Anım", "Mumların Tarihi", "Pastaneler Neden Pahalı?"], "Tarif.",
  {"B": "Anı.", "C": "Yan.", "D": "Görüş."}, "K18 tarif başlığı"))
S.append(t("K", ["ana fikir"], "\"Emre küçükken bir fidan dikti, yıllarca suladı. Yıllar sonra o ağacın gölgesinde dedesi kitap okuyordu.\"\n\n<b>Bu hikâyenin ana fikrini yansıtan başlık hangisidir?</b>",
  ["Bugün Dikilen Fidan, Yarının Gölgesi", "Kitap Okumanın Yararları", "Emre'nin Bahçe Aletleri", "Yağmurlu Bir Gün"], "Emek-gelecek.",
  {"B": "Yan.", "C": "Ayrıntı.", "D": "İlgisiz."}, "K19 ana fikir hikâye"))
S.append(t("O", ["uzun şıklı"], "<b>Yazısına başlık belirleyen bir öğrencinin izlemesi gereken en uygun yol hangisidir?</b>",
  ["Yazısının konusunu ve ana fikrini belirler; metin türüne uygun, metnin bütününü kapsayan, kısa, öz ve dikkat çekici birkaç başlık önerisi yazar; bunları karşılaştırıp içeriği en iyi yansıtanı seçer, gerekiyorsa ara başlıkları ana başlığa uygun düzenler.", "İlk aklına gelen sözcüğü başlık yapar.", "Başlığı metinle ilgisi olmasa da ilgi çekici olsun diye seçer.", "Metnin ilk cümlesini olduğu gibi başlık yapar."], "Süreç.",
  {"B": "Plansız.", "C": "İlgisiz.", "D": "Uzun."}, "K20 başlık belirleme süreci"))
O = []
O.append(om("K", "V14", [("a", "Tarif kartına uygun bir başlık yazınız.", "Uygun", 4), ("b", "Başlığınızın metin türüne neden uygun olduğunu açıklayınız.", "Konuyu açıkça bildirir", 8)], "a ve b doğru: 12 puan.", "a 4; b 8."))
O.append(om("O", "V15", [("a", "Hikâye haritasındaki olaylara uygun, ana fikri yansıtan bir başlık yazınız.", "Uygun", 6), ("b", "Merak uyandıran ikinci bir başlık öneriniz.", "Uygun", 6)], "a ve b doğru: 12 puan.", "a 6; b 6."))
O.append(om("O", "V10", [("a", "Üç alt bölüme ara başlık yazınız.", "Uygun", 6), ("b", "Bunları kapsayan bir ana başlık yazınız.", "Uygun", 6)], "a ve b doğru: 12 puan.", "a 6; b 6."))
O.append(om("Z", "V12", [("a", "En çok ve en az hatırlanan başlık uzunluklarını oranlarıyla yazınız.", "2 sözcük 80, 10 sözcük 30", 5), ("b", "Grafikten yola çıkarak başlık yazma için bir öneri yazınız.", "Kısa tut", 6)], "a ve b doğru: 11 puan.", "a 5; b 6.", tur="grafik"))
O.append(M("Z", "metin", "\"Okulumuzda bir gün\" konulu kısa bir yazı yazınız. Yazınız için üç başlık önerisi oluşturup içeriğe en uygun olanını seçiniz ve seçiminizin gerekçesini yazınızın sonunda bir cümleyle belirtiniz.",
  [], "Ölçütlerin tamamı: 53 puan.", "Yazı (20); üç başlık önerisi (12); uygun seçim (11); gerekçe (10).", "Metin yok.",
  puan=53, beklenen="Yazı, üç başlık önerisi ve gerekçeli seçim.", cevap_mm=140))
bitir(8, K, MET, H, "T8_4_13", "Başlık belirleme", S, O, kok)
