"""8 · T.8.3.16 · Metnin konusu."""
import sys; sys.path.insert(0, "/home/user/repo/ortaokul_turkce/_uretim")
from ortak8s import *
K = "T.8.3.16"; MET = "Metnin konusunu belirler."; H = "2. Tema · metnin konusu"
TARIF = plan(K); kok, SET, V, W = kur(8, K, TARIF, {}); D = betim(K)
ILKE = "Konu, metinde üzerinde durulan, söz edilen olay, durum ya da düşüncedir; \"Metin neyi anlatıyor?\" sorusunun cevabıdır. Konu çoğunlukla kısa bir söz öbeğiyle ifade edilir; ana fikirden (yazarın iletisi) ve başlıktan ayrıdır; ne çok dar (tek ayrıntı) ne çok geniş olmalıdır."
q, t = yapici(K, ILKE, "metnin konusu", D, V)
om = lambda z, v, g, tam, kis, tur="resim": M(z, tur, R + D[v].strip(), g, tam, kis, "Yanıt yok.", **W(v))
S = []
S.append(q("K", ["kartlar"], "V01", "\"Deprem anında masa altına girmeli, başımızı korumalı ve sarsıntı bitene kadar beklemeliyiz. Ayrıca evde su, fener ve ilk yardım malzemesi bulunan bir çanta hazır tutulmalıdır.\"", "<b>Görseldeki kartlardan hangisi bu metnin konusunu temsil eder?</b>",
  ["Deprem çantası", "İtfaiye aracı ve yangın söndürücü", "Uçan leylek ve bulut", "Kitap yığını"], "Deprem hazırlığı.",
  {"B": "Yangın.", "C": "Göç.", "D": "Okuma."}, "K1 görsel kart-konu"))
S.append(q("O", ["sayfa"], "V02", "\"İnsanlar ilk yazıları kil tabletlere çivi biçiminde kazıdı. Mısırlılar papirüse, Orta Çağ'da ise insanlar hayvan derisinden yapılan parşömene yazdı.\"", "<b>Ders kitabındaki bu metnin konusu hangisidir?</b>",
  ["Yazı malzemelerinin tarihsel gelişimi", "Mısır'ın tarihi", "Hayvan derisinin işlenmesi", "Kil tabletlerin yapımı"], "Kapsayıcı.",
  {"B": "Geniş/kayık.", "C": "Dar.", "D": "Dar."}, "K2 bilgi metni konusu"))
S.append(q("Z", ["kapsayıcı"], "V03", "", "<b>Görseldeki dört öğeyi kapsayan en uygun konu, ortadaki boş daireye hangisi yazılarak verilir?</b>",
  ["Çevreyi korumak", "Güneş enerjisi", "Ağaç dikmek", "Su tasarrufu"], "Kapsayıcı.",
  {"B": "Dar.", "C": "Dar.", "D": "Dar."}, "K3 kapsayıcı konu"))
S.append(q("K", ["sütun"], "V04", "", "<b>Grafiğe göre aşağıdakilerden hangisi <u>söylenemez</u>?</b>",
  ["Dergide en az yer verilen konu spordur.", "Dergide en çok doğa konulu yazı vardır.", "Tarih konulu yazılar spor konulu yazılardan fazladır.", "Dergide toplam 20 yazı bulunmaktadır."], "Sanat 2.",
  {"B": "6.", "C": "4>3.", "D": "20."}, "K4 grafik olumsuz", tur="grafikli"))
S.append(q("O", ["bayram"], "V05", "\"Bayram sabahı ilk iş büyüklerimizi ziyaret ederiz. Dedemizin elini öper, gönlünü alırız; nine de bize şeker ikram eder. Bu ziyaretler aile bağlarımızı güçlendirir.\"", "<b>Bu metnin konusu ile ana fikri sırasıyla hangisidir?</b>",
  ["Bayram ziyaretleri – Bayram ziyaretleri aile bağlarını güçlendirir.", "Aile bağları – Bayram sabahı erken kalkılır.", "Bayram şekeri – Şeker sağlığa zararlıdır.", "El öpmek – Büyükler küçükleri sever."], "Konu/ileti.",
  {"B": "Ters/yanlış.", "C": "Dar.", "D": "Dar."}, "K5 konu-ana fikir ayrımı"))
S.append(q("Z", ["iki panel"], "V06", "", "<b>İki paneli birlikte anlatan bir yazının konusu en uygun biçimde hangisidir?</b>",
  ["Ekmek israfı", "Buğday hasadı", "Çöp kutuları", "Tarım makineleri"], "Emek-israf.",
  {"B": "Tek panel.", "C": "Ayrıntı.", "D": "Yok."}, "K6 iki panel konu"))
S.append(q("K", ["yangın"], "V07", "\"İtfaiye eri, söndürücünün pimini çekip hortumu ateşin dibine doğrultmamız gerektiğini anlattı. Ayrıca yangın anında asansör kullanılmaması gerektiğini vurguladı.\"", "<b>Bu metnin konusu hangisidir?</b>",
  ["Yangın anında yapılması gerekenler", "İtfaiye binasının tarihi", "Asansörlerin bakımı", "Okul bahçesinin düzeni"], "Konu.",
  {"B": "Yok.", "C": "Dar.", "D": "Yok."}, "K7 bilgilendirici konu"))
S.append(q("O", ["pasta"], "V08", "", "<b>Grafiğe göre okul dergisinin bir sonraki sayısının kapak konusu öğrencilerin isteklerine göre seçilecekse hangisi seçilmelidir?</b>",
  ["Bir macera öyküsü", "Bir spor haberi", "Bir tarih yazısı", "Bir doğa belgeseli tanıtımı"], "%30.",
  {"B": "%10.", "C": "%15.", "D": "%20."}, "K8 pasta karar", tur="grafikli"))
S.append(q("Z", ["büyüteç"], "V09", "\"Arılar, nektar toplamak için çiçekten çiçeğe konarken bacaklarına yapışan çiçek tozlarını taşır. Böylece bitkilerin döllenmesine ve meyve vermesine yardımcı olurlar.\"\n\nI. Arıların bitkilerin tozlaşmasındaki rolü\nII. Bal yapımında kullanılan aletler\nIII. Arıların bitkilere katkısı", "<b>Bu metnin konusu olarak numaralı ifadelerden hangileri kullanılabilir?</b>",
  ["I ve III", "Yalnız I", "I ve II", "II ve III"], "II yok.",
  {"B": "III de.", "C": "II yok.", "D": "II yok."}, "K9 öncüllü konu"))
S.append(q("K", ["deprem"], "V10", "\"Düdük çalınca hepimiz sıraların yanına çömelip başımızı kollarımızla koruduk. Öğretmenimiz tatbikatın sonunda deprem çantasının içindekileri tek tek gösterdi.\"", "<b>Bu metnin konusu hangisidir?</b>",
  ["Okulda yapılan deprem tatbikatı", "Düdüğün sesi", "Öğretmenin çantası", "Sınıftaki sıralar"], "Olay.",
  {"B": "Ayrıntı.", "C": "Ayrıntı.", "D": "Ayrıntı."}, "K10 olay metni konusu"))
S.append(q("O", ["gece"], "V11", "\"Gece yarısını geçmesine rağmen Emre hâlâ telefon ekranına bakıyordu. Ertesi sabah okulda gözleri kapanıyor, öğretmeni anlatırken dikkatini toplayamıyordu.\"", "<b>Bu metnin konusu için en uygun ifade hangisidir?</b>",
  ["Gece geç saatlere kadar ekran kullanmanın etkileri", "Telefonların teknik özellikleri", "Okulda yapılan dersler", "Duvar saatleri"], "Neden-sonuç.",
  {"B": "Yok.", "C": "Dar.", "D": "İlgisiz."}, "K11 dolaylı konu"))
S.append(q("Z", ["yatay sütun"], "V13", "", "<b>Grafiğe göre kütüphaneye yeni kitap alınırken sayısı en az olan konuya öncelik verilecekse hangi konu seçilir?</b>",
  ["Sanat", "Şiir", "Tarih", "Bilim"], "60.",
  {"B": "90.", "C": "150.", "D": "180."}, "K12 yatay sütun en az", tur="grafikli"))
S.append(q("K", ["aynı konu"], "V14", "", "<b>Görseldeki iki sayfa için hangisi doğrudur?</b>",
  ["İkisi de güneş konusunu işler; ancak biri bilgilendirici, diğeri şiir türündedir.", "İkisinin konusu ve türü tamamen farklıdır.", "İkisinin de türü şiirdir.", "İkisi de yalnızca deprem konusunu işler."], "Aynı konu farklı tür.",
  {"B": "Konu aynı.", "C": "Değil.", "D": "Değil."}, "K13 konu-tür ayrımı"))
S.append(t("O", ["dar-geniş"], "\"Ankara'nın başkent oluşu, Kurtuluş Savaşı yıllarında Anadolu'nun ortasında güvenli bir merkeze duyulan ihtiyaçtan kaynaklanır. Ankara, demir yolu bağlantısıyla da ulaşım için elverişliydi.\"\n\n<b>Bu metnin konusu hangisidir?</b>",
  ["Ankara'nın başkent olarak seçilme nedenleri", "Türkiye'nin şehirleri", "Demir yolu tarihi", "Kurtuluş Savaşı'nın bütün cepheleri"], "Uygun genişlik.",
  {"B": "Geniş.", "C": "Dar.", "D": "Geniş."}, "K14 uygun genişlik"))
S.append(t("Z", ["şiir"], "\"Bir ağacın gölgesinde / Dinlenir yorgun yolcu / Dalında kuşlar şakır / Ağaç, dostudur insanın\"\n\n<b>Bu dizelerin konusu hangisidir?</b>",
  ["Ağacın insana ve canlılara sağladıkları", "Yolculuğun zorlukları", "Kuşların göçü", "Ormanların yanması"], "Ağaç.",
  {"B": "Ayrıntı.", "C": "Yok.", "D": "Yok."}, "K15 şiir konusu"))
S.append(t("K", ["olumsuz"], "\"Kahvaltı günün en önemli öğünüdür. Güne enerjik başlamamızı sağlar ve dikkatimizi artırır. Kahvaltı yapmayan öğrenciler derste daha çabuk yorulur.\"\n\n<b>Bu metnin konusu aşağıdakilerden hangisi <u>olamaz</u>?</b>",
  ["Öğle yemeğinde yenmesi gerekenler", "Kahvaltının önemi", "Kahvaltının öğrencilere etkisi", "Güne kahvaltıyla başlamanın yararları"], "Değil.",
  {"B": "Olur.", "C": "Olur.", "D": "Olur."}, "K16 olumsuz konu"))
S.append(t("O", ["başlık-konu"], "<b>Konu ile başlık arasındaki ilişkiyle ilgili hangisi doğrudur?</b>",
  ["Başlık çoğu zaman konuyu yansıtır, ancak dikkat çekmek için mecazlı da olabilir; konu ise metnin neyi anlattığıdır.", "Başlık ile konu her zaman kelimesi kelimesine aynıdır.", "Konunun başlıkla hiçbir ilgisi olmaz.", "Başlığı olmayan metnin konusu da olmaz."], "İlişki.",
  {"B": "Yanlış.", "C": "Yanlış.", "D": "Yanlış."}, "K17 başlık-konu ilişkisi"))
S.append(t("Z", ["soru"], "<b>Bir metnin konusunu belirlemek için kendimize sormamız gereken soru hangisidir?</b>",
  ["Bu metin neyi anlatıyor?", "Bu metni kim yazdı?", "Bu metin kaç sayfadır?", "Bu metin hangi yıl yayımlandı?"], "Konu sorusu.",
  {"B": "Yazar.", "C": "Uzunluk.", "D": "Tarih."}, "K18 konu sorusu"))
S.append(t("K", ["paragraf"], "\"Kediler, temizliğe çok önem veren hayvanlardır. Günün büyük bölümünü tüylerini yalayarak geçirirler. Bu davranış hem temizlenmelerini hem de vücut ısılarını dengelemelerini sağlar.\"\n\n<b>Bu paragrafın konusu hangisidir?</b>",
  ["Kedilerin temizlik alışkanlığı", "Kedilerin beslenmesi", "Evcil hayvanların bakımı", "Hayvanların vücut ısısı"], "Tam.",
  {"B": "Yok.", "C": "Geniş.", "D": "Geniş."}, "K19 paragraf konusu"))
S.append(t("O", ["uzun şıklı"], "<b>Bir metnin konusunu belirleyen öğrencinin izlemesi gereken en uygun yol hangisidir?</b>",
  ["Metni baştan sona okuyup üzerinde en çok durulan olay ya da düşünceyi belirler, \"Metin neyi anlatıyor?\" sorusuna kısa bir söz öbeğiyle cevap verir; bu cevabın ne tek bir ayrıntı kadar dar ne de metni aşacak kadar geniş olmamasına dikkat eder.", "Yalnızca metnin ilk kelimesine bakar.", "Metnin başlığını hiç düşünmeden konu olarak yazar.", "Metindeki en uzun cümleyi konu olarak seçer."], "Süreç.",
  {"B": "Eksik.", "C": "Yanlış.", "D": "Yanlış."}, "K20 konu bulma yolu"))
O = []
O.append(om("K", "V12", [("a", "Görseli anlatan üç cümlelik bir paragraf yazınız.", "Uygun", 6), ("b", "Paragrafınızın konusunu kısa bir söz öbeğiyle belirtiniz.", "Ayrılık/yolculuk", 6)], "a ve b doğru: 12 puan.", "a 6; b 6."))
O.append(om("O", "V15", [("a", "Görseldeki durumun konusunu yazınız.", "Yardımlaşma/yaşlılara saygı", 6), ("b", "Bu konuyla ilgili bir ana fikir cümlesi yazınız.", "Uygun", 6)], "a ve b doğru: 12 puan.", "a 6; b 6."))
O.append(om("O", "V03", [("a", "Dört görselin her birinin alt konusunu yazınız.", "Su tasarrufu, ağaç, geri dönüşüm, yenilenebilir enerji", 8), ("b", "Bunları kapsayan genel konuyu yazınız.", "Çevre koruma", 4)], "a ve b doğru: 12 puan.", "a 8; b 4."))
O.append(om("Z", "V13", [("a", "Roman ve hikâye ile bilim kitapları arasındaki farkı yazınız.", "240", 5), ("b", "Kütüphane için bir konu önerisi yapıp gerekçelendiriniz.", "Uygun", 6)], "a ve b doğru: 11 puan.", "a 5; b 6.", tur="grafik"))
O.append(M("Z", "metin", "Seçtiğiniz bir konuda (örneğin dijital bağımlılık, kitap okuma, doğa sevgisi) üç paragraflık kısa bir yazı yazınız. Yazınızın altına konusunu, ana fikrini ve uygun bir başlığı ayrı ayrı belirtiniz; konu ile ana fikir arasındaki farkı bir cümleyle açıklayınız.",
  [], "Ölçütlerin tamamı: 53 puan.", "Konuya bağlı yazı (20); konu-ana fikir-başlık doğru (18); fark açıklaması (8); yazım (7).", "Metin yok.",
  puan=53, beklenen="Konusu, ana fikri ve başlığı ayrımlı kısa yazı.", cevap_mm=140))
bitir(8, K, MET, H, "T8_3_16", "Metnin konusu", S, O, kok)
