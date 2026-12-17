"""6 · T.K.6.6 · Konuşmasında çoklu ortam ögeleriyle içerik oluşturabilme · Test 01 (20) + OYSS 01 (5)."""
import sys; sys.path.insert(0, "/mnt/project-files/ortaokul_turkce/_calisma/gen5")
from ortak5 import *
K = "T.K.6.6"; MET = "Konuşmasında çoklu ortam ögeleriyle içerik oluşturabilme"
H = "3. Tema Farklı Dünyalar · 13-18. hafta · çoklu ortamla içerik oluşturma"
ETIKETLI = {"V02": None}
TARIF = {
 "V01": "Sunum yapan Elif: perdede fiyort görüntüsü ve köşede konum işaretli harita; solda hoparlör ve müzik notası; dinleyen öğrenciler.",
 "V02": "Dört numaralı slayt: 1 yalnız yazı satırlarıyla dolu (çarpı); 2 büyük piramit görseli ve iki kısa satır (tik); 3 üst üste çok sayıda küçük resim (çarpı); 4 basit sütun grafik ve başlık (tik).",
 "V03": "Can elinde telefonla kayıt yapıyor; Zeynep masadaki iglo, kızak ve köpek maketini eliyle gösteriyor.",
 "V04": "Dünya haritası, üç konum işareti; yanlarında oynat düğmesi, gitar ve nota, fotoğraf makinesi simgeleri.",
 "V05": "Yatay sütun grafik: 24 sunumda kullanılan ögeler: fotoğraf 20, harita 11, video 8, müzik 6, grafik 5.",
}
kok, SET, V, W = kur(6, K, TARIF, ETIKETLI)
R = "Görseli inceleyiniz.\n\n"
EL = "Görselde Elif, \"Norveç'in fiyortları\" konulu sunumunu yapmaktadır. Perdede bir fiyort görüntüsü ve köşesinde Norveç'in yerini gösteren konum işaretli küçük bir harita vardır. Sınıfın köşesindeki hoparlörden hafif bir müzik çalmaktadır. Arkadaşları sunumu izlemektedir.\n\n"
SL = "Görselde Emre'nin \"Mısır piramitleri\" sunumu için hazırladığı dört slayt taslağı numaralandırılmıştır: 1. slayt yalnızca uzun yazı satırlarıyla doludur (kırmızı çarpı). 2. slaytta büyük bir piramit görseli ve altında iki kısa satır vardır (yeşil onay). 3. slaytta birbirinin üstüne binmiş çok sayıda küçük resim vardır (kırmızı çarpı). 4. slaytta bir başlık ve basit bir sütun grafik vardır (yeşil onay).\n\n"
VD = "Görselde Can, elindeki telefonla Zeynep'i kaydetmektedir. Zeynep, masadaki iglo, kızak ve kızak köpeği maketlerini eliyle göstererek kutuptaki yaşamı anlatmaktadır. Bu kayıt, okulun internet sayfasında paylaşılacaktır.\n\n"
HR = "Görselde Ada'nın \"Farklı Dünyalar\" sunumu için hazırladığı plan vardır. Dünya haritasında üç ülke işaretlenmiştir ve her birinin yanında kullanılacak ögeyi gösteren bir simge bulunur: Norveç'in yanında oynat düğmesi (kısa video), İspanya'nın yanında gitar ve nota (müzik), Mısır'ın yanında fotoğraf makinesi (fotoğraf).\n\n"
G1 = "Grafikte, bir sınıfta yapılan 24 sunumda hangi çoklu ortam ögesinin kaç sunumda kullanıldığı verilmiştir (bir sunumda birden fazla öge kullanılabilir)."
S = []
S.append(Q("K", ["görselli", "sunum", "öge"], "resim", R + EL + "<b>Elif'in sunumunda kullandığı çoklu ortam ögeleri hangileridir?</b>",
  ["Fotoğraf, harita ve müzik", "Video, grafik ve alt yazı", "Yalnızca yazılı slayt", "Kostüm ve maket"], "A", "Çoklu ortam ögeleri görsel ve işitsel olabilir.", "Perdede görüntü ve harita, hoparlörde müzik vardır.", "Doğru cevap A'dır.",
  {"B": "Doğru ama ilgisiz: görselde yoktur.", "C": "Ters ilişki: görsel ve ses vardır.", "D": "Doğru ama ilgisiz: görselde yoktur."}, beceri="ögeleri belirleme", mantik="K11 öge", **V("V01")))
S.append(Q("O", ["görselli", "sunum", "işlev"], "resim", R + EL + "<b>Elif'in perdenin köşesine konum işaretli harita koymasının amacı nedir?</b>",
  ["Fiyortların bulunduğu Norveç'in dünyadaki yerini göstermek", "Sunumu süslemek", "Dinleyicilerin dikkatini dağıtmak", "Müziğin sesini ayarlamak"], "A", "Her öge belli bir amaçla kullanılır.", "Konum işareti yeri gösterir.", "Doğru cevap A'dır.",
  {"B": "Doğru ama ilgisiz: amaç bilgi vermektir.", "C": "Ters ilişki: destekler.", "D": "Karıştırılan kavram: hoparlörle ilgilidir."}, beceri="öge-amaç", mantik="K8 amaç", **V("V01")))
S.append(Q("Z", ["görselli", "sunum", "olumsuz"], "resim", R + EL + "<b>Elif'in kullandığı müzikle ilgili hangisi <u>yanlış</u> bir uygulama olur?</b>",
  ["Müziğin sesini Elif'in konuşmasını bastıracak kadar açmak", "Fiyortların sakin havasına uygun bir müzik seçmek", "Müziği konuşma sırasında kısık tutmak", "Müziği sunumun başında ve sonunda kullanmak"], "A", "Ses ögesi konuşmayı desteklemeli, bastırmamalıdır.", "Yüksek müzik anlatımı duyulmaz kılar.", "Doğru cevap A'dır.",
  {"B": "Ters ilişki: doğru uygulamadır.", "C": "Ters ilişki: doğru uygulamadır.", "D": "Ters ilişki: doğru uygulamadır."}, beceri="ögenin yanlış kullanımı", mantik="K3 olumsuz", **V("V01")))
S.append(Q("K", ["görselli", "slayt", "değerlendirme"], "resim", R + SL + "<b>2. ve 4. slaytların doğru kabul edilmesinin ortak nedeni nedir?</b>",
  ["Bilgiyi sade, az yazılı ve dikkat çekici bir görselle sunmaları", "Çok sayıda resim içermeleri", "Uzun paragraflardan oluşmaları", "Hiç başlık içermemeleri"], "A", "İyi slayt sade ve görsel ağırlıklıdır.", "İkisinde de tek görsel ve az yazı vardır.", "Doğru cevap A'dır.",
  {"B": "Karıştırılan kavram: 3. slaydın sorunudur.", "C": "Karıştırılan kavram: 1. slaydın sorunudur.", "D": "Ters ilişki: 4. slaytta başlık vardır."}, beceri="slayt değerlendirme", mantik="K13b değerlendirme", **V("V02")))
S.append(Q("O", ["görselli", "slayt", "düzeltme"], "resim", R + SL + "<b>3. slaydın düzeltilmesi için yapılması en uygun olan hangisidir?</b>",
  ["Konuyla ilgili bir ya da iki resmi seçip büyük ve düzenli yerleştirmek", "Resim sayısını artırmak", "Resimlerin üzerine uzun yazılar eklemek", "Slaydı tamamen siyah bırakmak"], "A", "Görseller seçici kullanılır.", "Kalabalık resimler dikkati dağıtır.", "Doğru cevap A'dır.",
  {"B": "Ters ilişki: kalabalığı artırır.", "C": "Ters ilişki: karmaşıklaştırır.", "D": "Ters ilişki: bilgi vermez."}, beceri="slayt düzeltme", mantik="K9 düzeltme", **V("V02")))
S.append(Q("Z", ["görselli", "slayt", "öncüllü"], "resim", R + SL + "I. 1. slayt, dinleyicinin konuşmacıyı dinlemek yerine yazı okumasına yol açar.\nII. 3. slayttaki resimlerin çokluğu dikkati dağıtır.\nIII. 4. slayttaki grafik sayısal bilgiyi daha anlaşılır kılar.\n\n<b>Numaralanmış yargılardan hangileri doğrudur?</b>",
  ["I, II ve III", "Yalnız I", "I ve II", "II ve III"], "A", "Slaytlar işlevlerine göre değerlendirilir.", "Üç yargı da slaytların özelliklerine uygundur.", "Doğru cevap A'dır.",
  {"B": "Eksik adım: II ve III de doğrudur.", "C": "Eksik adım: III de doğrudur.", "D": "Eksik adım: I de doğrudur."}, beceri="slayt yorumu", mantik="K1 öncüllü", sabit_sira=True, **V("V02")))
S.append(Q("K", ["görselli", "video", "katkı"], "resim", R + VD + "<b>Zeynep'in anlatımının videoya kaydedilmesinin en önemli katkısı nedir?</b>",
  ["Sözlü sunumun okul dışındaki kişilerce de izlenebilecek kalıcı bir içeriğe dönüşmesi", "Zeynep'in maketleri unutması", "Sunumun hiç izlenmemesi", "Anlatımın yazılı bir metne dönüşmesi"], "A", "Video, konuşmayı kalıcı ve paylaşılabilir kılar.", "Kayıt internet sayfasında paylaşılacaktır.", "Doğru cevap A'dır.",
  {"B": "Doğru ama ilgisiz: dayanaksızdır.", "C": "Ters ilişki: paylaşılacaktır.", "D": "Karıştırılan kavram: video yazı değildir."}, beceri="videonun katkısı", mantik="K6 katkı", **V("V03")))
S.append(Q("O", ["görselli", "video", "uygulama"], "resim", R + VD + "<b>Kayıttan önce Zeynep ve Can'ın dikkat etmesi gereken en önemli nokta hangisidir?</b>",
  ["Sessiz ve aydınlık bir ortamda, maketlerin ve konuşmacının net göründüğü bir açıdan çekim yapmak", "Kalabalık ve gürültülü bir ortam seçmek", "Kamerayı yalnızca tavana çevirmek", "Maketleri kaldırıp yalnızca konuşmak"], "A", "Video çekiminde ses, ışık ve açı önemlidir.", "Net görüntü ve ses gereklidir.", "Doğru cevap A'dır.",
  {"B": "Ters ilişki: ses bozulur.", "C": "Ters ilişki: içerik görünmez.", "D": "Ters ilişki: görsel destek kaybolur."}, beceri="kayıt ilkeleri", mantik="K7 uygulama", **V("V03")))
S.append(Q("Z", ["görselli", "plan", "eşleştirme"], "resim", R + HR + "<b>Ada'nın planına göre ülkeler ve kullanılacak ögeler doğru eşleştirildiğinde hangisi elde edilir?</b>",
  ["Norveç-video, İspanya-müzik, Mısır-fotoğraf", "Norveç-müzik, İspanya-video, Mısır-fotoğraf", "Norveç-fotoğraf, İspanya-müzik, Mısır-video", "Norveç-video, İspanya-fotoğraf, Mısır-müzik"], "A", "Plan simgelerle okunur.", "Oynat düğmesi video, gitar müzik, makine fotoğraftır.", "Doğru cevap A'dır.",
  {"B": "Karıştırılan kavram: Norveç ve İspanya karışmıştır.", "C": "Karıştırılan kavram: Norveç ve Mısır karışmıştır.", "D": "Karıştırılan kavram: İspanya ve Mısır karışmıştır."}, beceri="plan okuma", mantik="Tip2 eşleştirme", sabit_sira=True, **V("V04")))
S.append(Q("K", ["görselli", "plan", "gerekçe"], "resim", R + HR + "<b>Ada'nın İspanya için müzik seçmesi en çok hangi amaca uygundur?</b>",
  ["Flamenko gibi ülkenin kültürünü sesle hissettirmek", "Ülkenin yüz ölçümünü göstermek", "Ülkenin haritadaki yerini göstermek", "Ülkenin nüfusunu karşılaştırmak"], "A", "Öge, aktarılacak içeriğe göre seçilir.", "Müzik, kültürün işitsel yönünü yansıtır.", "Doğru cevap A'dır.",
  {"B": "Karıştırılan kavram: sayısal bilgidir.", "C": "Karıştırılan kavram: haritanın işidir.", "D": "Karıştırılan kavram: grafiğin işidir."}, beceri="öge seçim gerekçesi", mantik="K2 gerekçe", **V("V04")))
S.append(Q("O", ["grafikli", "öge", "veri"], "grafik", G1 + "\n\n<b>Grafiğe göre fotoğraf kullanmayan sunum sayısı kaçtır?</b>",
  ["4", "20", "11", "5"], "A", "Toplamdan kullanan çıkarılır.", "24 − 20 = 4", "Doğru cevap A'dır.",
  {"B": "Ters ilişki: kullananların sayısıdır.", "C": "Karıştırılan kavram: harita sayısıdır.", "D": "Karıştırılan kavram: grafik sayısıdır."}, beceri="grafik hesap", mantik="K15 hesap", **V("V05")))
S.append(Q("Z", ["grafikli", "öge", "yorum"], "grafik", G1 + "\n\n<b>Grafiğe göre sınıfa yapılacak en uygun öneri hangisidir?</b>",
  ["\"Sayısal bilgi verirken sunumlarınızda grafikleri daha çok kullanabilirsiniz.\"", "\"Fotoğraf kullanmayı bırakın.\"", "\"Harita kullanmaya gerek yok.\"", "\"Sunumlarda hiçbir öge kullanmayın.\""], "A", "Öneri, az kullanılan yararlı ögeye yöneliktir.", "Grafik en az kullanılan ögedir.", "Doğru cevap A'dır.",
  {"B": "Ters ilişki: yararlı ögedir.", "C": "Ters ilişki: yararlı ögedir.", "D": "Ters ilişki: amaçla çelişir."}, beceri="veriye dayalı öneri", mantik="K12 grafik", **V("V05")))
S.append(Q("K", ["görselli", "slayt", "uygulama"], "resim", R + SL + "Emre, piramitlerin yüksekliğini dünyanın başka ünlü yapılarıyla karşılaştırmak istemektedir.\n\n<b>Bu amaçla taslaklardan hangisinin biçimini kullanması en uygundur?</b>",
  ["4", "1", "2", "3"], "A", "Karşılaştırma için grafik uygundur.", "Sütun grafik yükseklikleri karşılaştırır.", "Doğru cevap A'dır.",
  {"B": "Ters ilişki: yazı kalabalığıdır.", "C": "Eksik adım: tek görsel karşılaştırma sağlamaz.", "D": "Ters ilişki: karmaşıktır."}, beceri="amaca uygun öge", mantik="K7b seçim", sabit_sira=True, **V("V02")))
S.append(Q("O", ["metin", "bağlam", "uzun şıklı"], "metin", "Burcu, \"Japonya'da kiraz çiçeği bayramı\" konulu konuşması için çoklu ortam ögeleri hazırlamıştır: açan kiraz ağaçlarının fotoğrafları, bayramda çalınan geleneksel bir müzik, Japonya'nın yerini gösteren harita ve bayramın kaç günde kutlandığını gösteren bir çizelge. Ancak her slayda bu ögelerin hepsini birden koymayı düşünmektedir.\n\n<b>Burcu'nun çoklu ortamla içerik oluşturmasıyla ilgili en doğru değerlendirme hangisidir?</b>",
  ["Ögeleri iyi seçmiştir ancak her ögeyi konuşmanın ilgili bölümünde ayrı ayrı kullanmalı, slaytları kalabalıklaştırmamalıdır.", "Ögelerin hiçbiri konusuyla ilgili değildir, bu yüzden hepsini çıkarmalı ve yalnızca konuşmalıdır.", "Her slayda bütün ögeleri koyması dinleyicinin dikkatini artıracağı için doğru bir karardır.", "Yalnızca müziği kullanmalı, fotoğraf, harita ve çizelgeyi konuşmasından çıkarmalıdır."], "A", "Ögeler doğru seçilmeli ve yerinde kullanılmalıdır.", "Ögeler uygundur; sorun hepsinin bir arada kullanılmasıdır.", "Doğru cevap A'dır.",
  {"B": "Ters ilişki: ögeler konuyla ilgilidir.", "C": "Ters ilişki: kalabalık dikkati dağıtır.", "D": "Aşırı daraltma: yararlı ögeler kaybolur."}, beceri="ögeleri yerinde kullanma", mantik="K14 uzun şıklı", baglam=True))
S.append(Q("Z", ["metin", "bağlam", "boşluk"], "metin", "\"Konuşmamızda kullandığımız fotoğraf, video ve müzik gibi ögeler konuşmamızın ---- ; asıl mesajı veren her zaman konuşmacının kendisidir.\"\n\n<b>Bu cümlede boş bırakılan yere hangisi getirilmelidir?</b>",
  ["yerini tutmaz, onu destekler", "yerine geçer", "konusunu belirler", "süresini kısaltır"], "A", "Çoklu ortam ögeleri destekleyicidir.", "Asıl mesaj konuşmacıdadır.", "Doğru cevap A'dır.",
  {"B": "Ters ilişki: cümlenin devamıyla çelişir.", "C": "Karıştırılan kavram: konuyu konuşmacı belirler.", "D": "Doğru ama ilgisiz: süreyle ilgisizdir."}, beceri="ögelerin yeri", mantik="K8b boşluk", baglam=True))
S.append(Q("K", ["metin", "öge", "seçim"], "metin", "Koray, Kapadokya'daki peri bacalarının nasıl oluştuğunu anlatacaktır.\n\n<b>Bu oluşum sürecini adım adım göstermek için en uygun öge hangisidir?</b>",
  ["Oluşumun aşamalarını gösteren kısa bir canlandırma (animasyon)", "Peri bacalarının önünde çekilmiş bir hatıra fotoğrafı", "Bölgeye ait yöresel bir türkü", "Türkiye'nin nüfus grafiği"], "A", "Süreç anlatımına hareketli görüntü uygundur.", "Animasyon aşamaları sırayla gösterir.", "Doğru cevap A'dır.",
  {"B": "Eksik adım: süreci göstermez.", "C": "Doğru ama ilgisiz: oluşumu açıklamaz.", "D": "Doğru ama ilgisiz: konu dışıdır."}, beceri="amaca uygun öge", mantik="K6b seçim", baglam=True))
S.append(Q("O", ["metin", "öge", "ayırt etme"], "metin", "I. Sunuma konu dışı eğlenceli videolar eklemek\nII. Kullanılan fotoğrafların kaynağını belirtmek\nIII. Görsellerin konuyla ilgili ve net olmasına dikkat etmek\nIV. Sunumdan önce ögelerin çalışıp çalışmadığını denemek\n\n<b>Numaralanmış davranışlardan hangisi çoklu ortamla içerik oluştururken yapılmamalıdır?</b>",
  ["I", "II", "III", "IV"], "A", "Ögeler konuya hizmet etmelidir.", "Konu dışı video dikkati dağıtır.", "Doğru cevap A'dır.",
  {"B": "Ters ilişki: doğru davranıştır.", "C": "Ters ilişki: doğru davranıştır.", "D": "Ters ilişki: doğru davranıştır."}, beceri="yanlış uygulamayı ayırt etme", mantik="Tip3d ayırt etme", sabit_sira=True))
S.append(Q("Z", ["metin", "öge", "sıralama"], "metin", "I. Ögeleri konuşmanın uygun bölümlerine yerleştirmek\nII. Konuşmanın amacını ve içeriğini belirlemek\nIII. Amaca uygun fotoğraf, video, müzik gibi ögeleri seçmek\nIV. Prova yaparak ögelerin konuşmayla uyumunu denetlemek\n\n<b>Çoklu ortam ögeleriyle konuşma hazırlama adımları doğru sırayla hangisidir?</b>",
  ["II - III - I - IV", "III - II - I - IV", "II - I - III - IV", "IV - II - III - I"], "A", "Hazırlık planlı adımlarla yapılır.", "Amaç, seçim, yerleştirme, prova.", "Doğru cevap A'dır.",
  {"B": "Ters ilişki: amaç önce belirlenir.", "C": "Karıştırılan kavram: seçilmeden yerleştirilemez.", "D": "Ters ilişki: prova sondadır."}, beceri="hazırlık sırası", mantik="K10 sıralama", sabit_sira=True))
S.append(Q("K", ["metin", "öge", "etik"], "metin", "Nazlı, sunumunda internetten bulduğu bir fotoğrafçının fotoğraflarını kullanacaktır.\n\n<b>Nazlı'nın yapması gereken en doğru davranış hangisidir?</b>",
  ["Fotoğrafların altına fotoğrafçının adını ve kaynağı yazmak", "Fotoğrafları kendisi çekmiş gibi sunmak", "Fotoğrafların üzerine kendi adını yazmak", "Kaynağı sorulursa hatırlamadığını söylemek"], "A", "Başkasının ürünü kaynak gösterilerek kullanılır.", "Kaynak belirtmek emeğe saygıdır.", "Doğru cevap A'dır.",
  {"B": "Ters ilişki: emeğe saygısızlıktır.", "C": "Ters ilişki: sahiplenmedir.", "D": "Ters ilişki: kaynak gizlenir."}, beceri="kaynak gösterme", mantik="K4 etik", baglam=True))
S.append(Q("O", ["metin", "öge", "durum"], "metin", "Sunum sırasında Tuna'nın göstermek istediği video teknik bir sorun nedeniyle açılmamıştır.\n\n<b>Tuna'nın yapması en uygun olan hangisidir?</b>",
  ["Videoda gösterilecekleri kısaca kendi sözleriyle anlatıp sunumuna devam etmek", "Sunumu yarıda bırakıp sınıftan çıkmak", "Video açılana kadar dakikalarca sessizce beklemek", "Dinleyicilere videonun önemsiz olduğunu söyleyip konuyu değiştirmek"], "A", "Konuşmacı teknik sorunlara hazırlıklı olmalıdır.", "Asıl mesaj konuşmacıdadır.", "Doğru cevap A'dır.",
  {"B": "Ters ilişki: sunum yarım kalır.", "C": "Ters ilişki: dinleyici sıkılır.", "D": "Ters ilişki: konu dağılır."}, beceri="teknik soruna çözüm", mantik="K13 durum", baglam=True))
O = []
O.append(M("K", "resim", R + EL.strip(),
  [("a", "Elif'in kullandığı çoklu ortam ögelerini ve işlevlerini yazınız.", "Fiyort görüntüsü: yeri tanıtır · Harita: konumu gösterir · Müzik: atmosfer oluşturur", 6),
   ("b", "Elif'in sunumuna ekleyebileceği bir ögeyi ve katkısını yazınız.", "Örnek: Fiyortun nasıl oluştuğunu gösteren kısa bir animasyon; süreci somutlaştırır.", 6)],
  "a ve b doğru: 12 puan.", "a'da her öge 2; b 6 puan.", "Ögeler belirlenememiş.", **W("V01")))
O.append(M("O", "resim", R + SL.strip(),
  [("a", "1. ve 3. slaytların sorunlarını yazınız.", "1: yazı kalabalığı, dinleyici okumaya yönelir · 3: çok sayıda küçük resim dikkati dağıtır", 6),
   ("b", "İyi bir slaytın iki özelliğini yazınız.", "Az ve öz yazı · konuyla ilgili büyük ve net görsel · sade tasarım", 6)],
  "a ve b doğru: 12 puan.", "a 6; b'de her özellik 3.", "Slaytlar değerlendirilememiş.", **W("V02")))
O.append(M("O", "grafik", G1,
  [("a", "En çok ve en az kullanılan ögeleri sayılarıyla yazınız.", "En çok: fotoğraf (20) · En az: grafik (5)", 6),
   ("b", "Video ögesinin hangi tür konuları anlatmak için daha uygun olduğunu açıklayınız.", "Hareket, süreç ya da olay anlatan konular; örneğin bir dansın ya da doğa olayının gösterilmesi.", 6)],
  "a ve b doğru: 12 puan.", "a'da her bilgi 3; b 6 puan.", "Grafik okunamamış.", **W("V05")))
O.append(M("Z", "resim", R + HR.strip(),
  [("a", "Ada'nın her ülke için seçtiği ögeyi yazınız.", "Norveç: kısa video · İspanya: müzik · Mısır: fotoğraf", 5),
   ("b", "Seçilen ögelerden birinin neden uygun olduğunu açıklayınız.", "Örnek: Norveç için video uygundur; fiyortların büyüklüğü ve doğası hareketli görüntüyle daha iyi anlaşılır.", 6)],
  "a ve b doğru: 11 puan.", "a 5; b 6 puan.", "Plan okunamamış.", **W("V04")))
O.append(M("Z", "metin", "\"Farklı Dünyalar\" temasında bir ülkenin kültürünü tanıtan çoklu ortam destekli bir sunum hazırlayacağınızı düşününüz. Sunumunuzun planını yazınız. Planınızda tanıtacağınız ülkeyi, sunumun giriş-gelişme-sonuç bölümlerinde kullanacağınız en az üç çoklu ortam ögesini (fotoğraf, video, müzik, harita, grafik vb.), her ögenin amacını ve teknik bir sorun çıkarsa ne yapacağınızı açıklayınız. Yazınız en az 8 cümle olsun.",
  [], "Ölçütlerin tamamı: 53 puan.", "Ülke ve konu 5; üç öge (her biri 5) 15; ögelerin amaçları 12; bölümlere yerleştirme 8; teknik sorun planı 5; en az 8 cümle 3; yazım-noktalama 5.", "Plan yazılmamış.",
  puan=53, beklenen="Bir ülkeyi tanıtan, en az üç çoklu ortam ögesini amaç ve bölümleriyle ve teknik sorun planıyla açıklayan en az 8 cümlelik plan.", cevap_mm=120))
bitir(6, K, MET, H, "T6_K6", "Çoklu Ortamla İçerik Oluşturma", S, O, kok)
