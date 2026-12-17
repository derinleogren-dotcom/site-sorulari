"""8 · T.8.3.20 · Hikâye unsurları."""
import sys; sys.path.insert(0, "/home/user/repo/ortaokul_turkce/_uretim")
from ortak8s import *
K = "T.8.3.20"; MET = "Okuduğu metinlerdeki hikâye unsurlarını belirler."; H = "2. Tema · hikâye unsurları"
TARIF = plan(K); kok, SET, V, W = kur(8, K, TARIF, {}); D = betim(K)
ILKE = "Hikâye unsurları: olay örgüsü (birbirine bağlı olaylar dizisi; giriş-gelişme-sonuç), mekân (olayın geçtiği yer), zaman (olayın geçtiği vakit), şahıs ve varlık kadrosu (olaya katılan insanlar, hayvanlar, nesneler) ve anlatıcı (birinci kişi 'ben' anlatıcı ya da her şeyi bilen üçüncü kişi anlatıcı)."
q, t = yapici(K, ILKE, "hikâye unsurları", D, V)
om = lambda z, v, g, tam, kis, tur="resim": M(z, tur, R + D[v].strip(), g, tam, kis, "Yanıt yok.", **W(v))
S = []
S.append(q("K", ["kartlar"], "V01", "\"Akşam ezanı okunurken köy evinin önündeki dut ağacının altında dede, torunu Ali ve kedisi Pamuk oturuyordu.\"", "<b>Görseldeki kartlardan hangisi bu cümlede <u>yoktur</u>?</b>",
  ["Zincirleme oklar (olay örgüsü)", "Kişi siluetleri ve kedi", "Köy evi ve ağaç", "Takvim ve saat"], "Tek durum.",
  {"B": "Dede, Ali, kedi.", "C": "Köy evi.", "D": "Akşam."}, "K1 olumsuz unsur"))
S.append(q("O", ["kış"], "V02", "\"Kar taneleri usul usul düşerken nine, elinde fenerle kapının önünde torununu bekliyordu. Can, kızağıyla köpeği Karabaş'ı peşine takıp eve doğru geliyordu.\"", "<b>Görsel ve metne göre bu hikâyenin zamanı ve mekânı hangisidir?</b>",
  ["Kış akşamı – karlı köy", "Yaz sabahı – şehir", "Bahar öğlesi – deniz kıyısı", "Kış sabahı – okul"], "Hilal, kar.",
  {"B": "Değil.", "C": "Değil.", "D": "Akşam."}, "K2 zaman-mekân"))
S.append(q("Z", ["sütun"], "V03", "", "<b>Grafiğe göre öykünün baş kahramanı ve kadrodaki tek varlık (insan dışı) hangisidir?</b>",
  ["Elif – köpek", "Dede – köpek", "Elif – öğretmen", "Can – köpek"], "24.",
  {"B": "15.", "C": "Öğretmen insan.", "D": "6."}, "K3 grafik kahraman", tur="grafikli"))
S.append(q("K", ["anlatıcı"], "V04", "\"Annem mutfakta, Defne'nin karnesini nasıl karşılayacağını düşünüyordu. Defne ise odasında, annesinin kızacağından korkuyordu.\"", "<b>Bu metnin anlatıcısı görseldeki panellerden hangisiyle temsil edilir ve neden?</b>",
  ["Sağ panel; anlatıcı iki kişinin de iç dünyasını bilen üçüncü kişidir.", "Sol panel; anlatıcı 'ben' diyerek kendi başından geçeni anlatır.", "Sol panel; anlatıcı yalnızca gördüklerini aktarır.", "Sağ panel; anlatıcı olayın kahramanıdır."], "Her şeyi bilen.",
  {"B": "Ben yok.", "C": "Değil.", "D": "Kahraman değil."}, "K4 anlatıcı türü"))
S.append(q("O", ["pasta"], "V05", "", "<b>Grafiğe göre aşağıdakilerden hangisi <u>söylenemez</u>?</b>",
  ["Olayların yarısından fazlası köyde geçmektedir.", "Öyküde dört farklı mekân vardır.", "En az yer verilen mekân trendir.", "Okulda geçen bölüm, hastanede geçenden fazladır."], "%45.",
  {"B": "4.", "C": "%10.", "D": "25>20."}, "K5 pasta olumsuz", tur="grafikli"))
S.append(q("Z", ["olay örgüsü"], "V06", "", "<b>Şeritteki olay örgüsüyle ilgili hangisi doğrudur?</b>",
  ["Düğüm, topun cama çarpmasıyla oluşur; Ali'nin hatasını üstlenmesiyle çözülür.", "Olaylar birbirinden bağımsızdır.", "Hikâye cam takılmasıyla başlar.", "Ali hatasını hiç kabul etmez."], "Giriş-gelişme-sonuç.",
  {"B": "Bağlı.", "C": "Sıra.", "D": "Ters."}, "K6 olay örgüsü düğüm-çözüm"))
S.append(q("K", ["zaman"], "V08", "\"Güneş doğarken yola çıktılar; öğle sıcağında bir çeşme başında dinlendiler; güneş batarken köye vardılar ve gece yıldızların altında uyudular.\"", "<b>Bu hikâyede zamanın anlatımıyla ilgili hangisi doğrudur?</b>",
  ["Olaylar bir gün içinde, zaman sırasına göre anlatılmıştır.", "Olaylar birkaç yıla yayılmıştır.", "Zamana hiç değinilmemiştir.", "Olaylar geriye dönüşle anlatılmıştır."], "Sabah-gece.",
  {"B": "Bir gün.", "C": "Var.", "D": "Sıralı."}, "K7 zaman çizgisi"))
S.append(q("O", ["gruplu"], "V09", "", "<b>Grafiğe göre aşağıdakilerden hangisi doğrudur?</b>",
  ["Öykü B'nin şahıs kadrosu, mekânı ve olayları Öykü A'dan daha kalabalıktır.", "Öykü A'da mekân sayısı B'dekinden fazladır.", "İki öykünün olay sayıları eşittir.", "Öykü A'da şahıs sayısı olay sayısından fazladır."], "B hepsinde büyük.",
  {"B": "1<4.", "C": "4-9.", "D": "3<4."}, "K8 gruplu karşılaştırma", tur="grafikli"))
S.append(q("Z", ["masal"], "V10", "\"Kurt, leyleği yemeğe çağırdı; çorbayı düz bir tabakta sundu. Leylek uzun gagasıyla bir yudum bile alamadı. Ertesi gün leylek, kurdu dar boyunlu bir testiden yemeğe davet etti.\"\n\nI. Varlık kadrosu kurt ve leylekten oluşur.\nII. Olaylar arasında neden-sonuç ilişkisi vardır.\nIII. Anlatıcı, olayların içindeki 'ben'dir.", "<b>Yargılardan hangileri doğrudur?</b>",
  ["I ve II", "Yalnız I", "I ve III", "II ve III"], "III yanlış.",
  {"B": "II de.", "C": "III yanlış.", "D": "III yanlış."}, "K9 öncüllü masal"))
S.append(q("K", ["mekân değişimi"], "V11", "", "<b>Görseldeki üç kare bir hikâyede anlatılırsa hangi unsur değişirken hangisi aynı kalır?</b>",
  ["Mekân değişir, kahraman aynı kalır.", "Kahraman değişir, mekân aynı kalır.", "Hem mekân hem kahraman değişir.", "Hiçbir unsur değişmez."], "Zeynep her karede.",
  {"B": "Ters.", "C": "Zeynep aynı.", "D": "Mekân değişir."}, "K10 değişen unsur"))
S.append(q("O", ["çizgi"], "V12", "", "<b>Grafiğe göre romandaki zamanla ilgili hangisi söylenebilir?</b>",
  ["3. ve 4. bölümler arasında birkaç gün atlanmıştır.", "Her bölüm farklı bir yılda geçer.", "2. ve 3. bölüm farklı günlerde geçer.", "Roman tek bir günde geçer."], "2→10.",
  {"B": "Değil.", "C": "Aynı gün.", "D": "11 gün."}, "K11 zaman atlaması", tur="grafikli"))
S.append(q("Z", ["birinci kişi"], "V13", "\"Tren yavaşladığında pencereden dağların ardındaki köyümü gördüm. Günlüğüme 'Sonunda evdeyim.' diye yazdım ve biletimi cebime koydum.\"", "<b>Bu metnin anlatıcısıyla ilgili hangisi doğrudur?</b>",
  ["Olayları yaşayan kahraman, birinci kişi ağzından anlatmaktadır.", "Her şeyi bilen üçüncü kişi anlatıcıdır.", "Anlatıcı olaylara tanıklık etmeyen bir yazardır.", "Metinde anlatıcı yoktur."], "Gördüm, yazdım.",
  {"B": "Ben var.", "C": "Değil.", "D": "Var."}, "K12 birinci kişi"))
S.append(q("K", ["ilişki"], "V14", "\"Elif'in en büyük destekçisi dedesiydi. Öğretmeni Gül Hanım ona kitap okuma sevgisi aşılamıştı. Sınıf arkadaşı Can ise Elif'in yarışmadaki rakibiydi.\"", "<b>Bu metne göre kişiler arasındaki ilişkilerle ilgili hangisi <u>yanlıştır</u>?</b>",
  ["Can, Elif'in en büyük destekçisidir.", "Dede, Elif'i desteklemektedir.", "Öğretmen, Elif'e okuma sevgisi kazandırmıştır.", "Can ile Elif yarışmada rakiptir."], "Destekçi dede.",
  {"B": "Doğru.", "C": "Doğru.", "D": "Doğru."}, "K13 ilişki şeması olumsuz"))
S.append(t("O", ["unsur bulma"], "\"1923 yılının sonbaharında İzmir'in bir mahallesinde küçük Hasan, babasının savaştan dönmesini bekliyordu.\"\n\n<b>Bu cümlede aşağıdaki hikâye unsurlarından hangisi verilmemiştir?</b>",
  ["Birinci kişi (ben) anlatıcı", "Zaman", "Mekân", "Şahıs"], "Üçüncü kişi.",
  {"B": "1923.", "C": "İzmir.", "D": "Hasan."}, "K14 cümlede unsur"))
S.append(t("Z", ["varlık"], "\"Eski saat, duvarda yıllardır aynı yerde duruyordu. Ailenin bütün sevinçlerine ve hüzünlerine tanıklık etmişti.\"\n\n<b>Bu metinle ilgili hangisi doğrudur?</b>",
  ["Saat, kişileştirilerek varlık kadrosunda yer almıştır.", "Saat yalnızca mekânı belirtir.", "Metinde hiç varlık yoktur.", "Saat anlatıcıdır."], "Tanıklık.",
  {"B": "Değil.", "C": "Var.", "D": "Değil."}, "K15 nesne varlık"))
S.append(t("K", ["sıralama"], "\"(1) Kaybolan köpek bulunur ve aile sevinir. (2) Bir aile köpeğiyle pikniğe gider. (3) Köpek bir tavşanın peşinden koşup kaybolur. (4) Aile bütün ormanı arar.\"\n\n<b>Olay örgüsüne göre doğru sıralama hangisidir?</b>",
  ["2 – 3 – 4 – 1", "1 – 2 – 3 – 4", "2 – 4 – 3 – 1", "3 – 2 – 4 – 1"], "Giriş-düğüm-çözüm.",
  {"B": "Sonuç başta.", "C": "4-3 ters.", "D": "Giriş yok."}, "K16 olay sıralama"))
S.append(t("O", ["olumsuz"], "<b>Hikâye unsurlarıyla ilgili hangisi <u>yanlıştır</u>?</b>",
  ["Bir hikâyede yalnızca insanlar şahıs kadrosunda yer alabilir.", "Mekân olayların geçtiği yerdir.", "Olay örgüsü birbirine bağlı olaylardan oluşur.", "Anlatıcı birinci ya da üçüncü kişi olabilir."], "Varlık da.",
  {"B": "Doğru.", "C": "Doğru.", "D": "Doğru."}, "K17 olumsuz genel"))
S.append(t("Z", ["dönüştürme"], "\"Ben o gün okula geç kaldım.\"\n\n<b>Bu cümle üçüncü kişi anlatıcıya göre nasıl yazılır?</b>",
  ["Mehmet o gün okula geç kaldı.", "Ben o gün okula erken gittim.", "Biz o gün okula geç kaldık.", "Sen o gün okula geç kaldın."], "O.",
  {"B": "Birinci.", "C": "Birinci çoğul.", "D": "İkinci."}, "K18 anlatıcı dönüştürme"))
S.append(t("K", ["zaman ipucu"], "\"Leylekler yeniden damdaki yuvalarına dönmüş, erik ağaçları beyaz çiçeklerle donanmıştı.\"\n\n<b>Bu cümlede sezdirilen zaman hangisidir?</b>",
  ["İlkbahar", "Kış", "Sonbahar", "Yaz sonu"], "Leylek, çiçek.",
  {"B": "Değil.", "C": "Değil.", "D": "Değil."}, "K19 sezdirilen zaman"))
S.append(t("O", ["uzun şıklı"], "<b>Okuduğu bir hikâyenin unsurlarını belirleyen öğrencinin izlemesi gereken en uygun yol hangisidir?</b>",
  ["Olayları başlangıç, gelişme ve sonuç olarak sıralayıp olay örgüsünü çıkarır; olayların nerede ve ne zaman geçtiğini metindeki ipuçlarından bulur; olaya katılan insan ve varlıkları listeler; anlatıcının 'ben' mi yoksa her şeyi bilen biri mi olduğunu kişi eklerinden belirler.", "Yalnızca kahramanın adını yazar.", "Hikâyenin başlığını mekân olarak kabul eder.", "Hikâyenin yazarını anlatıcı sayar."], "Süreç.",
  {"B": "Eksik.", "C": "Yanlış.", "D": "Karıştırma."}, "K20 unsur belirleme yolu"))
O = []
O.append(om("K", "V07", [("a", "Okuduğunuz iki öykü için tablodaki beş unsuru doldurunuz.", "Uygun", 8), ("b", "İki öyküyü bir unsur bakımından karşılaştırınız.", "Uygun", 4)], "a ve b doğru: 12 puan.", "a 8; b 4."))
O.append(om("O", "V15", [("a", "Sahnedeki tiyatro uyarlamasının şahıs ve varlık kadrosunu yazınız.", "Dede, Can, koyun", 6), ("b", "Zeynep'in rolünün hikâyenin hangi unsuruna karşılık geldiğini açıklayınız.", "Anlatıcı", 6)], "a ve b doğru: 12 puan.", "a 6; b 6."))
O.append(om("O", "V06", [("a", "Şeritteki olay örgüsünü giriş, gelişme, sonuç olarak üç cümlede yazınız.", "Uygun", 9), ("b", "Hikâyenin mekânını belirtiniz.", "Okul bahçesi", 3)], "a ve b doğru: 12 puan.", "a 9; b 3."))
O.append(om("Z", "V12", [("a", "Romanın kaç günlük bir zaman dilimini anlattığını yazınız.", "11 gün", 5), ("b", "Yazarın neden bazı günleri atlamış olabileceğini açıklayınız.", "Önemsiz olayları anlatmamak", 6)], "a ve b doğru: 11 puan.", "a 5; b 6.", tur="grafik"))
O.append(M("Z", "metin", "Birinci kişi anlatıcının ağzından kısa bir hikâye yazınız. Hikâyenizde olay örgüsünü (giriş, gelişme, sonuç), mekânı, zamanı ve en az bir insan ile bir varlığı içeren şahıs kadrosunu açıkça kullanınız. Hikâyenin altına bu unsurları madde hâlinde yazınız.",
  [], "Ölçütlerin tamamı: 53 puan.", "Olay örgüsü (14); mekân ve zaman (10); kadro (10); birinci kişi anlatıcı (8); unsur listesi ve yazım (11).", "Metin yok.",
  puan=53, beklenen="Beş unsuru içeren birinci kişi anlatıcılı hikâye.", cevap_mm=140))
bitir(8, K, MET, H, "T8_3_20", "Hikâye unsurları", S, O, kok)
