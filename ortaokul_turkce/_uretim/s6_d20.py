"""6 · T.D.6.20 · Çoklu ortam ögelerine yönelik çözümleme yapabilme · Test 01 (20) + OYSS 01 (5)."""
import sys; sys.path.insert(0, "/mnt/project-files/ortaokul_turkce/_calisma/gen5")
from ortak5 import *
K = "T.D.6.20"; MET = "Çoklu ortam ögelerine yönelik çözümleme yapabilme"
H = "3. Tema Farklı Dünyalar · 13-18. hafta · çoklu ortam ögelerini çözümleme"
ETIKETLI = {"V03": None}
TARIF = {
 "V01": "Belgesel ekranı: üstte siyah başlık bandı; sağ üstte konum işaretli küçük harita; ortada piramitler, palmiye ve Nil; sol altta müzik notası; altta siyah alt yazı şeridi.",
 "V02": "Video düzenleme ekranı: üstte soldan sağa piramit, yel değirmeni, fiyort, iglo kareleri; ortada müzik dalgası, 2. karenin altında yükseliyor; altta 2. karenin altında rüzgâr, 3. karenin altında dalga, 4. karenin altında köpek simgesi; kırmızı oynatma çizgisi 3. karede.",
 "V03": "İki numaralı panel: 1'de karanlık, karlı fırtınada tek başına iglo ve büyük, kalın notalar; 2'de kuzey ışıkları altında kızakla kayan çocuk ve küçük, sıçrayan notalar.",
 "V04": "Etkileşimli sayfa: solda fiyort videosu oynatıcısı; sağda iki sütunlu grafik ve termometre; altta konum işaretli harita; sağ altta hoparlör ve açık kitap düğmeleri.",
 "V05": "Daire grafik: 32 öğrencinin konuyu anlamada en çok yardımcı bulduğu öge: harita animasyonu 12, anlatıcı sesi 8, bilgi grafikleri 5, alt yazı 4, müzik 3.",
}
kok, SET, V, W = kur(6, K, TARIF, ETIKETLI)
R = "Görseli inceleyiniz.\n\n"
EK = "Mısır'ı anlatan bir belgeselin ekranında şu ögeler vardır: üstte boş başlık bandı, sağ üstte konum işaretli küçük bir dünya haritası, ortada piramitler, palmiye ve Nil kıyısı görüntüsü, sol altta müzik notası simgesi, altta alt yazı şeridi.\n\n"
ZC = "Bir belgeselin video düzenleme ekranında üst izde soldan sağa piramit, yel değirmeni, fiyort ve iglo kareleri; orta izde müzik dalgası (2. karenin altında yükselmektedir); alt izde ses efektleri (2. karenin altında rüzgâr, 3. karenin altında deniz dalgası, 4. karenin altında köpek havlaması) vardır. Kırmızı oynatma çizgisi 3. karenin üzerindedir.\n\n"
MZ = "Aynı kutup sahnesi iki farklı biçimde verilmiştir: 1. panelde karanlık renkler, fırtınada tek başına bir iglo ve kalın, alçak notalı bir müzik; 2. panelde aydınlık kuzey ışıkları, kızakla kayan bir çocuk ve ince, sıçrayan notalı bir müzik.\n\n"
ES = "Etkileşimli bir belgesel sayfasında solda fiyort görüntüsü olan bir video oynatıcı, sağda iki sütunlu bir bilgi grafiği ve termometre, altta Norveç'in yerini gösteren konum işaretli bir harita, en altta hoparlör (sesli anlatım) ve açık kitap (sözlük) düğmeleri vardır.\n\n"
G1 = "Daire grafikte, \"Mısır-İspanya-Norveç\" belgeselini izleyen 32 öğrenciye sorulan \"Konuyu anlamanızda en çok hangi öge yardımcı oldu?\" sorusunun cevapları verilmiştir."
S = []
S.append(Q("K", ["görselli", "ekran", "işlev"], "resim", R + EK + "<b>Ekranın sağ üstündeki konum işaretli haritanın izleyiciye sağladığı katkı nedir?</b>",
  ["Anlatılan yerin dünyadaki konumunu göstermek", "Belgeselin süresini göstermek", "Konuşmaları yazıya dökmek", "Duygusal bir hava oluşturmak"], "A", "Her çoklu ortam ögesinin bir işlevi vardır.", "Harita ve konum işareti yerin konumunu gösterir.", "Doğru cevap A'dır.",
  {"B": "Karıştırılan kavram: ilerleme çubuğunun işlevidir.", "C": "Karıştırılan kavram: alt yazının işlevidir.", "D": "Karıştırılan kavram: müziğin işlevidir."}, beceri="öge işlevi", mantik="K6 işlev", **V("V01")))
S.append(Q("O", ["görselli", "ekran", "eşleştirme"], "resim", R + EK + "I. Alt yazı şeridi   a) Duygusal etki ve atmosfer oluşturur.\nII. Müzik simgesi   b) Konuşmaları yazılı olarak verir.\nIII. Başlık bandı   c) Belgeselin ya da bölümün adını duyurur.\n\n<b>Ögeler işlevleriyle doğru eşleştirildiğinde hangisi elde edilir?</b>",
  ["I-b, II-a, III-c", "I-a, II-b, III-c", "I-c, II-a, III-b", "I-b, II-c, III-a"], "A", "Ögeler işlevleriyle eşleştirilir.", "Alt yazı yazılı metin, müzik atmosfer, başlık ad bilgisi verir.", "Doğru cevap A'dır.",
  {"B": "Karıştırılan kavram: I ve II yer değiştirmiştir.", "C": "Karıştırılan kavram: işlevler karışmıştır.", "D": "Karıştırılan kavram: II ve III karışmıştır."}, beceri="öge-işlev eşleştirme", mantik="Tip3k eşleştirme", sabit_sira=True, **V("V01")))
S.append(Q("Z", ["görselli", "ekran", "olumsuz"], "resim", R + EK + "<b>İşitme engelli bir izleyicinin belgeseli anlaması için ekrandaki ögelerden hangisi <u>en az</u> yardımcı olur?</b>",
  ["Müzik", "Alt yazı", "Konum işaretli harita", "Piramit ve Nil görüntüsü"], "A", "Ögelerin işlevi izleyicinin ihtiyacına göre değerlendirilir.", "Müzik işitsel bir ögedir.", "Doğru cevap A'dır.",
  {"B": "Ters ilişki: konuşmaları yazıya döker.", "C": "Ters ilişki: görsel bilgi verir.", "D": "Ters ilişki: görsel bilgi verir."}, beceri="ihtiyaca göre öge", mantik="K3 olumsuz", **V("V01")))
S.append(Q("O", ["görselli", "zaman çizelgesi", "okuma"], "resim", R + ZC + "<b>Oynatma çizgisinin bulunduğu anda izleyici hangi görüntüyü görür ve hangi sesi duyar?</b>",
  ["Fiyort görüntüsü ve deniz dalgası sesi", "Yel değirmeni görüntüsü ve rüzgâr sesi", "İglo görüntüsü ve köpek havlaması", "Piramit görüntüsü ve deniz dalgası sesi"], "A", "Zaman çizelgesinde aynı dikey hizadaki ögeler birlikte oynar.", "Çizgi 3. karededir: fiyort ve dalga.", "Doğru cevap A'dır.",
  {"B": "Karıştırılan kavram: 2. karedir.", "C": "Karıştırılan kavram: 4. karedir.", "D": "Karıştırılan kavram: görüntü 1. karedir."}, beceri="zaman çizelgesi okuma", mantik="K10 çizelge", **V("V02")))
S.append(Q("K", ["görselli", "zaman çizelgesi", "çıkarım"], "resim", R + ZC + "<b>Müziğin 2. karede yükselmesinin ve aynı anda rüzgâr sesinin duyulmasının amacı en çok nedir?</b>",
  ["Yel değirmeni sahnesini canlı ve etkileyici kılmak", "Belgeseli kısaltmak", "İzleyiciyi uyutmak", "Fiyort görüntüsünü tanıtmak"], "A", "Ses ve müzik görüntüyü destekleyecek biçimde kullanılır.", "Rüzgâr yel değirmenini döndürür; yükselen müzik sahneyi vurgular.", "Doğru cevap A'dır.",
  {"B": "Doğru ama ilgisiz: süreyle ilgisizdir.", "C": "Ters ilişki: müzik yükselmektedir.", "D": "Karıştırılan kavram: 3. karedir."}, beceri="ses-görüntü uyumu", mantik="K2 neden", **V("V02")))
S.append(Q("Z", ["görselli", "müzik", "karşılaştırma"], "resim", R + MZ + "<b>İki panel karşılaştırıldığında müziğin izleyici üzerindeki etkisiyle ilgili hangi sonuca ulaşılır?</b>",
  ["Aynı yer, kullanılan müzik ve renklere göre gerilimli ya da neşeli algılanabilir.", "Müzik görüntünün anlamını hiç etkilemez.", "İki panel de aynı duyguyu verir.", "Kalın notalar her zaman neşe verir."], "A", "Müzik ve renk, görüntünün algılanışını değiştirir.", "1. panel gerilim, 2. panel neşe uyandırır.", "Doğru cevap A'dır.",
  {"B": "Ters ilişki: etkilemektedir.", "C": "Ters ilişki: duygular farklıdır.", "D": "Ters ilişki: kalın notalar gerilim vermiştir."}, beceri="müziğin etkisi", mantik="Tip2 karşılaştırma", **V("V03")))
S.append(Q("O", ["görselli", "müzik", "uygulama"], "resim", R + MZ + "<b>Kutupta yaşamın zorluklarını anlatan bir bölüm için hangi panelin müzik ve renk seçimi daha uygundur?</b>",
  ["1. panel; karanlık renkler ve alçak notalar zorluğu ve gerilimi hissettirir.", "2. panel; parlak renkler zorluğu anlatır.", "2. panel; çocuğun kızakla kayması zorluğu gösterir.", "1. panel; çünkü iglo görünmektedir."], "A", "Çoklu ortam ögeleri içeriğin duygusuna uygun seçilir.", "Zorluk, gerilim ve karanlık havayla desteklenir.", "Doğru cevap A'dır.",
  {"B": "Ters ilişki: parlaklık neşe verir.", "C": "Ters ilişki: neşeli bir andır.", "D": "Eksik adım: iglo iki panelde de vardır."}, beceri="içeriğe uygun öge", mantik="K7 uygulama", sabit_sira=True, **V("V03")))
S.append(Q("K", ["görselli", "etkileşimli", "ihtiyaç"], "resim", R + ES + "<b>Belgeselde geçen \"fiyort\" sözcüğünün anlamını bilmeyen bir öğrenci sayfadaki hangi düğmeyi kullanmalıdır?</b>",
  ["Açık kitap (sözlük) düğmesi", "Hoparlör düğmesi", "Haritadaki konum işareti", "Termometre"], "A", "Etkileşimli ögeler ihtiyaca göre kullanılır.", "Sözlük düğmesi bilinmeyen sözcüğün anlamını verir.", "Doğru cevap A'dır.",
  {"B": "Karıştırılan kavram: sesli anlatımdır.", "C": "Karıştırılan kavram: konum bilgisidir.", "D": "Karıştırılan kavram: sıcaklık bilgisidir."}, beceri="ihtiyaca göre öge", mantik="K8 etkileşim", **V("V04")))
S.append(Q("O", ["görselli", "etkileşimli", "sınıflama"], "resim", R + ES + "<b>Sayfadaki ögelerden hangileri bilgiyi görsel olarak, hangisi işitsel olarak sunar?</b>",
  ["Görsel: bilgi grafiği, harita · İşitsel: sesli anlatım düğmesi", "Görsel: sesli anlatım düğmesi · İşitsel: harita", "Görsel: yalnızca sözlük · İşitsel: bilgi grafiği", "Hepsi yalnızca işitseldir."], "A", "Çoklu ortam ögeleri duyu türüne göre sınıflandırılır.", "Grafik ve harita göze, sesli anlatım kulağa hitap eder.", "Doğru cevap A'dır.",
  {"B": "Ters ilişki: tersi doğrudur.", "C": "Karıştırılan kavram: grafik görseldir.", "D": "Ters ilişki: görsel ögeler vardır."}, beceri="ögeleri sınıflama", mantik="K5 sınıflama", **V("V04")))
S.append(Q("Z", ["görselli", "etkileşimli", "değerlendirme"], "resim", R + ES + "<b>Bu etkileşimli sayfanın, yalnızca videodan oluşan bir sayfaya göre üstünlüğü hangisidir?</b>",
  ["Farklı öğrenme ihtiyaçlarına göre bilgiyi görüntü, ses, grafik, harita ve sözlükle birlikte sunması", "Daha kısa sürmesi", "Hiç görüntü içermemesi", "Yalnızca müzikle anlatım yapması"], "A", "Çoklu ortam, bilgiyi birden çok kanaldan sunar.", "Sayfa farklı ögeleri bir arada sunmaktadır.", "Doğru cevap A'dır.",
  {"B": "Doğru ama ilgisiz: süre bilgisi yoktur.", "C": "Ters ilişki: görüntü vardır.", "D": "Ters ilişki: müzik ögesi yoktur."}, beceri="çoklu ortamı değerlendirme", mantik="K13b değerlendirme", **V("V04")))
S.append(Q("K", ["grafikli", "öge", "veri"], "grafik", G1 + "\n\n<b>Grafiğe göre öğrencilerin konuyu anlamada en az yardımcı bulduğu öge hangisidir?</b>",
  ["Müzik", "Alt yazı", "Bilgi grafikleri", "Anlatıcı sesi"], "A", "En küçük dilim okunur.", "Müzik 3'tür.", "Doğru cevap A'dır.",
  {"B": "Grafik okuma hatası: 4'tür.", "C": "Grafik okuma hatası: 5'tir.", "D": "Grafik okuma hatası: 8'dir."}, beceri="grafik okuma", mantik="K12 grafik", **V("V05")))
S.append(Q("O", ["grafikli", "öge", "hesap"], "grafik", G1 + "\n\n<b>Görsel ögeleri (harita animasyonu, bilgi grafikleri, alt yazı) en yararlı bulan öğrenciler kaç kişidir?</b>",
  ["21", "12", "17", "29"], "A", "İlgili dilimler toplanır.", "12 + 5 + 4 = 21", "Doğru cevap A'dır.",
  {"B": "Eksik adım: yalnız harita alınmıştır.", "C": "Eksik adım: alt yazı eklenmemiştir.", "D": "İşlem hatası: anlatıcı sesi de eklenmiştir."}, beceri="grafik hesap", mantik="K15 hesap", **V("V05")))
S.append(Q("Z", ["grafikli", "öge", "öncüllü"], "grafik", G1 + "\n\nI. Harita animasyonu, öğrencilerin en çok yararlandığı ögedir.\nII. Anlatıcı sesini seçen öğrenci sayısı, müzik ve alt yazıyı seçenlerin toplamından fazladır.\nIII. Öğrencilerin yarısından fazlası müziği en yararlı öge olarak görmüştür.\n\n<b>Numaralanmış yargılardan hangileri grafikle desteklenir?</b>",
  ["I ve II", "Yalnız I", "II ve III", "I, II ve III"], "A", "Yargılar grafik değerleriyle sınanır.", "12 en büyük (I); 8 > 3 + 4 = 7 (II); müzik 3 (III yanlış).", "Doğru olanlar I ve II'dir.",
  {"B": "Eksik adım: II de doğrudur.", "C": "Aşırı genelleme: III yanlıştır.", "D": "Aşırı genelleme: III yanlıştır."}, beceri="grafik yorumu", mantik="K1 öncüllü", sabit_sira=True, **V("V05")))
S.append(Q("O", ["metin", "bağlam", "uzun şıklı"], "metin", "Bir okul belgeseli hazırlayan öğrenciler şu ögeleri kullanmıştır: belgeselin başında okulun havadan çekilmiş görüntüsü, arkada hafif ve neşeli bir müzik; öğretmenlerle yapılan söyleşilerde ekranın altında konuşmacının adı ve görevi; okulun kuruluş yılını gösteren eski bir fotoğraf ve tarih yazısı; sonda ise öğrenci sayısındaki artışı gösteren bir grafik.\n\n<b>Bu belgeselde kullanılan çoklu ortam ögeleri ve işlevleriyle ilgili en kapsamlı değerlendirme hangisidir?</b>",
  ["Görüntü, müzik, yazı, fotoğraf ve grafik birlikte kullanılarak hem duygusal bir hava oluşturulmuş hem de bilgiler açık, güvenilir ve somut biçimde sunulmuştur.", "Belgeselde yalnızca müzik kullanılmış, bilgi veren hiçbir öge yer almamıştır.", "Ekranın altındaki yazılar müziğin yerine kullanılmış, grafik ise yalnızca süs amacıyla eklenmiştir.", "Belgeselde hiç görüntü kullanılmamış, bütün bilgiler sesli anlatımla verilmiştir."], "A", "Çoklu ortam ögeleri işlevleriyle birlikte değerlendirilir.", "Müzik atmosfer, yazı kimlik, fotoğraf tarih, grafik sayısal bilgi verir.", "Doğru cevap A'dır.",
  {"B": "Ters ilişki: bilgi veren ögeler vardır.", "C": "Karıştırılan kavram: işlevler yanlış verilmiştir.", "D": "Ters ilişki: görüntü vardır."}, beceri="ögeleri bütüncül değerlendirme", mantik="K14 uzun şıklı", baglam=True))
S.append(Q("K", ["metin", "bağlam", "boşluk"], "metin", "\"Belgeselde Norveç'teki kutup gecesi anlatılırken ekrandaki sayaç, güneşin kaç gün doğmadığını gösteriyordu. Bu öge, anlatılan bilgiyi ---- sunmuştu.\"\n\n<b>Bu cümlede boş bırakılan yere hangisi getirilmelidir?</b>",
  ["sayısal ve somut biçimde", "yalnızca müzikle", "duygusal bir şarkıyla", "bulanık ve belirsiz biçimde"], "A", "Sayaç ve grafik gibi ögeler sayısal bilgi sunar.", "Gün sayısı somut bir veridir.", "Doğru cevap A'dır.",
  {"B": "Ters ilişki: görsel bir ögedir.", "C": "Doğru ama ilgisiz: şarkı yoktur.", "D": "Ters ilişki: açık bilgidir."}, beceri="öge işlevi", mantik="K8b boşluk", baglam=True))
S.append(Q("Z", ["metin", "öge", "ayırt etme"], "metin", "I. Alt yazı\nII. Arka plan müziği\nIII. Bilgi grafiği\nIV. Belgeselin yayımlandığı televizyonun markası\n\n<b>Numaralanmış maddelerden hangisi bir belgeselin çoklu ortam ögesi <u>değildir</u>?</b>",
  ["IV", "I", "II", "III"], "A", "Çoklu ortam ögeleri içeriğin parçasıdır.", "Televizyonun markası içeriğe ait değildir.", "Doğru cevap A'dır.",
  {"B": "Ters ilişki: ögedir.", "C": "Ters ilişki: ögedir.", "D": "Ters ilişki: ögedir."}, beceri="ögeyi ayırt etme", mantik="Tip3d ayırt etme", sabit_sira=True))
S.append(Q("O", ["metin", "öge", "kavram"], "metin", "<b>\"Çoklu ortam\" kavramı en doğru biçimde hangisiyle açıklanır?</b>",
  ["Bilginin yazı, görüntü, ses, müzik, animasyon gibi birden fazla ögeyle birlikte sunulması", "Bilginin yalnızca yazıyla sunulması", "Bir metnin birçok kez okunması", "Bir belgeselin birçok kanalda yayımlanması"], "A", "Çoklu ortam, birden fazla sunum ögesini birleştirir.", "Farklı ögeler bir arada kullanılır.", "Doğru cevap A'dır.",
  {"B": "Ters ilişki: tek ögedir.", "C": "Doğru ama ilgisiz: tekrardır.", "D": "Karıştırılan kavram: yayın kanalıdır."}, beceri="kavramı tanımlama", mantik="K11 kavram"))
S.append(Q("Z", ["metin", "öge", "sıralama"], "metin", "Bir öğrenci, \"Mısır Piramitleri\" konulu kısa bir sunum videosu hazırlayacaktır.\nI. Görüntüleri sıraya koyup anlatım metnini kaydetmek\nII. Konuya uygun görüntü, harita ve bilgileri toplamak\nIII. Anlatıma uygun müzik ve alt yazı eklemek\nIV. Videoyu izleyip eksikleri düzeltmek\n\n<b>Öğrencinin izleyeceği adımlar doğru sırayla hangisidir?</b>",
  ["II - I - III - IV", "I - II - III - IV", "II - III - I - IV", "IV - II - I - III"], "A", "Çoklu ortam ürünü planlı adımlarla hazırlanır.", "Malzeme toplanır, kurgulanır, ses ve yazı eklenir, kontrol edilir.", "Doğru cevap A'dır.",
  {"B": "Ters ilişki: malzeme önce toplanır.", "C": "Karıştırılan kavram: müzik kurgudan sonra eklenir.", "D": "Ters ilişki: kontrol en sonda yapılır."}, beceri="adımları sıralama", mantik="K9 sıralama", sabit_sira=True))
S.append(Q("K", ["metin", "öge", "üretme"], "metin", "Bir öğrenci, İspanya'daki flamenko dansını tanıtan bir video hazırlamaktadır.\n\n<b>Bu videoda izleyicinin dansın havasını hissetmesini sağlamak için en uygun çoklu ortam ögesi hangisidir?</b>",
  ["Dansa eşlik eden gitar müziği", "İspanya'nın nüfus grafiği", "Siyah beyaz bir harita", "Sessiz bir slayt gösterisi"], "A", "Öge, içeriğin amacına uygun seçilir.", "Müzik, dansın ritmini ve havasını aktarır.", "Doğru cevap A'dır.",
  {"B": "Doğru ama ilgisiz: amaçla ilgisizdir.", "C": "Doğru ama ilgisiz: havayı aktarmaz.", "D": "Ters ilişki: ses yoktur."}, beceri="amaca uygun öge seçme", mantik="K13 içerik üretme", baglam=True))
S.append(Q("O", ["metin", "öge", "çıkarım"], "metin", "Bir belgeselin yönetmeni, bir sahnede tüm sesleri kesip yalnızca rüzgârın uğultusunu bırakmış, ekranı da yavaşça karartmıştır.\n\n<b>Yönetmenin bu tercihi izleyicide en çok hangi duyguyu uyandırmak içindir?</b>",
  ["Yalnızlık ve ıssızlık", "Neşe ve coşku", "Öfke", "Merak ve heyecanla gülme"], "A", "Ses ve ışık tercihleri duygu oluşturur.", "Sessizlik, uğultu ve kararan ekran ıssızlığı hissettirir.", "Doğru cevap A'dır.",
  {"B": "Ters ilişki: tercih kasvetlidir.", "C": "Doğru ama ilgisiz: ipucu yoktur.", "D": "Ters ilişki: tercih kasvetlidir."}, beceri="ögelerden duygu çıkarımı", mantik="K4 çıkarım", baglam=True))
O = []
O.append(M("K", "resim", R + EK.strip(),
  [("a", "Ekrandaki beş ögeyi ve her birinin işlevini yazınız.", "Başlık: ad · Harita: konum · Görüntü: yer tanıtımı · Müzik: atmosfer · Alt yazı: yazılı metin", 6),
   ("b", "Bu belgesele eklemek istediğiniz bir ögeyi ve katkısını yazınız.", "Örnek: Piramitlerin yüksekliğini gösteren bir grafik; bilgiyi somutlaştırır.", 6)],
  "a ve b doğru: 12 puan.", "a'da her öge yaklaşık 1; b 6 puan.", "Ögeler belirlenememiş.", **W("V01")))
O.append(M("O", "resim", R + MZ.strip(),
  [("a", "İki panelin uyandırdığı duyguları ve buna yol açan ögeleri yazınız.", "1: gerilim/yalnızlık; karanlık renk, alçak notalar · 2: neşe; aydınlık renk, sıçrayan notalar", 6),
   ("b", "Müziğin belgeseldeki işlevini bir cümleyle açıklayınız.", "Müzik, görüntünün duygusunu güçlendirir ve izleyicinin sahneyi nasıl algılayacağını etkiler.", 6)],
  "a ve b doğru: 12 puan.", "a'da her panel 3; b 6 puan.", "Karşılaştırma yapılamamış.", **W("V03")))
O.append(M("O", "grafik", G1,
  [("a", "En çok ve en az yararlı bulunan ögeleri öğrenci sayılarıyla yazınız.", "En çok: Harita animasyonu (12) · En az: Müzik (3)", 6),
   ("b", "Harita animasyonunun neden en yararlı bulunduğunu açıklayınız.", "Üç ülkenin yerini ve aralarındaki mesafeyi görsel olarak gösterdiği için konuyu anlamayı kolaylaştırır.", 6)],
  "a ve b doğru: 12 puan.", "a'da her bilgi 3; b 6 puan.", "Grafik okunamamış.", **W("V05")))
O.append(M("Z", "resim", R + ES.strip(),
  [("a", "Sayfadaki ögeleri görsel ve işitsel olarak sınıflandırınız.", "Görsel: video, bilgi grafiği, termometre, harita, sözlük · İşitsel: sesli anlatım (videonun sesi)", 5),
   ("b", "Sesli anlatım düğmesinin hangi izleyicilere yararlı olacağını yazınız.", "Okumakta zorlanan ya da görme güçlüğü olan izleyicilere", 6)],
  "a ve b doğru: 11 puan.", "a 5; b 6 puan.", "Sınıflama yapılamamış.", **W("V04")))
O.append(M("Z", "metin", "\"Farklı Dünyalar\" temasında bir ülkeyi tanıtan kısa bir belgesel hazırlayacağınızı düşününüz. Belgeselinizin planını yazınız. Planınızda hangi ülkeyi tanıtacağınızı, kullanacağınız en az dört çoklu ortam ögesini (görüntü, müzik, harita, grafik, alt yazı, ses efekti vb.) ve her ögeyi hangi amaçla, belgeselin hangi bölümünde kullanacağınızı açıklayınız. Yazınız en az 8 cümle olsun.",
  [], "Ölçütlerin tamamı: 53 puan.", "Ülke ve konunun tanıtılması 5; dört öge (her biri 5) 20; ögelerin amaçları 12; bölümlere yerleştirme 8; en az 8 cümle 3; yazım-noktalama 5.", "Plan yazılmamış.",
  puan=53, beklenen="Bir ülkeyi tanıtan belgesel için en az dört çoklu ortam ögesini amaçları ve kullanılacakları bölümlerle açıklayan en az 8 cümlelik plan.", cevap_mm=120))
bitir(6, K, MET, H, "T6_D20", "Çoklu Ortam Ögelerini Çözümleme", S, O, kok)
