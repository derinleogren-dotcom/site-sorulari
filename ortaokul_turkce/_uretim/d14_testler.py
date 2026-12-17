"""T.D.5.14 · Dinlediğinin/izlediğinin bölümlerini belirlemeye yönelik çözümleme yapabilme · Test 01 (20) + OYSS 01 (5)."""
import sys; sys.path.insert(0, "/mnt/project-files/ortaokul_turkce/_calisma/gen5")
from ortak5 import *
K = "T.D.5.14"; MET = "Dinlediğinin/izlediğinin bölümlerini belirlemeye yönelik çözümleme yapabilme"
H = "2. Tema Atatürk'ü Tanımak · 7-8. hafta · dinlenen/izlenen metnin bölümleri"
GK = "/mnt/project-files/gorseller/turkce/5/T.D.5.14/"
ETIKETLI = {"V04": None}
TARIF = {
 "V01": "Film şeridi, 3 kare: soldan 1. Zeynep kucağında kediyle eve geliyor; 2. Zeynep direğe kayıp kedi ilanı asıyor; 3. Zeynep bahçede kedisiyle oynuyor.",
 "V02": "Televizyonda belgesel: bilim insanı yanardağ maketini anlatıyor; ilerleme çubuğu üç bölüme ayrılmış, imleç orta bölümde.",
 "V03": "Olay örgüsü eğrisi: başta güneşli ev kartı, tepede şimşekli bulut kartı, sonda gökkuşağı kartı.",
 "V04": "Üç panel: 1 Can bisikletiyle neşeyle gidiyor; 2 lastik patlamış, Can üzgün eğilmiş; 3 babası gelmiş, Can bisikletin yanında.",
 "V05": "Radyo ve üç bölümlü ses şeridi: kısa mavi bölümün üstünde el sallama, uzun turuncu bölümün üstünde ampul, kısa yeşil bölümün üstünde onay işareti.",
 "G01": "Sütun grafik: 5-C sınıfında dinlenen öyküde her bölümü doğru belirleyen öğrenci sayısı: giriş 20, gelişme 12, sonuç 16.",
}
kok, SET, V, W = kur(5, K, TARIF, ETIKETLI)
bar(GK + "T5_D14_G01.png", ["Giriş", "Gelişme", "Sonuç"], [20, 12, 16], "Her bölümü doğru belirleyen öğrenci sayısı", 24, "Öğrenci sayısı")
R = "Resmi inceleyiniz.\n\n"; RR = "Resimleri inceleyiniz.\n\n"
T1 = "Zeynep, sokakta bulduğu yavru kediyi kucağına alıp eve getirdi ve adını Pamuk koydu. Bir sabah Pamuk ortadan kayboldu. Zeynep sokaklara kayıp kedi ilanları astı. Akşamüstü komşusu Pamuk'u bulup getirdi; Zeynep ile Pamuk bahçede yeniden neşeyle oynadı."
T4 = "Can, her sabah bisikletiyle okula giderdi. Bir gün yolda bisikletinin lastiği patladı; Can çok üzüldü, okula geç kalacağını düşündü. O sırada işe giden babası Can'ı gördü ve yanına geldi. Lastiği birlikte tamir ettiler ve Can okula zamanında yetişti."
G1 = "5-C sınıfındaki 24 öğrenci bir öykü dinledi ve öykünün giriş, gelişme ve sonuç bölümlerini belirledi. Grafik, her bölümü doğru belirleyen öğrenci sayısını göstermektedir."
S = []
S.append(Q("K", ["görselli", "metin", "giriş"], "resim", R + "Film şeridindeki kareler, dinlenen şu öyküye aittir:\n\n\"" + T1 + "\"\n\n<b>Soldan kaçıncı kare öykünün sorunun ortaya çıktığı gelişme bölümünü göstermektedir?</b>",
  ["İkinci kare", "Birinci kare", "Üçüncü kare", "Hiçbiri"], "A", "Gelişme bölümünde sorun ortaya çıkar ve çözüm aranır.", "Kedi kaybolunca Zeynep ilan asar; bu soldan ikinci karedir.", "Doğru cevap A'dır.",
  {"B": "Karıştırılan kavram: giriş bölümüdür.", "C": "Karıştırılan kavram: sonuç bölümüdür.", "D": "Ters ilişki: ikinci karedir."}, beceri="gelişme karesi", mantik="K2 belirleme", **V("V01")))
S.append(Q("O", ["görselli", "metin", "sıralama"], "resim", R + "Film şeridindeki kareler, dinlenen şu öyküye aittir:\n\n\"" + T1 + "\"\n\n<b>Soldan sağa kareler öykünün hangi bölümlerini sırasıyla göstermektedir?</b>",
  ["Giriş - gelişme - sonuç", "Sonuç - gelişme - giriş", "Gelişme - giriş - sonuç", "Giriş - sonuç - gelişme"], "A", "Kareler giriş, gelişme ve sonuç sırasına göre okunur.", "Kediyi eve getirme (giriş), ilan (gelişme), yeniden oyun (sonuç).", "Doğru cevap A'dır.",
  {"B": "Ters ilişki: sıra terstir.", "C": "Ters ilişki: sorun girişten önce gelmez.", "D": "Eksik adım: ilan sonuçtan önce gelir."}, beceri="bölüm sırası", mantik="K14 sıralama", **V("V01")))
S.append(Q("K", ["görselli", "metin", "sorun"], "resim", R + "Film şeridi, dinlenen şu öyküye aittir:\n\n\"" + T1 + "\"\n\n<b>Öykünün gelişme bölümünde ortaya çıkan sorun nedir?</b>",
  ["Pamuk'un kaybolması", "Zeynep'in kediyi eve getirmesi", "Komşunun kediyi getirmesi", "Zeynep ile Pamuk'un yeniden oynaması"], "A", "Gelişme bölümünde sorun ortaya çıkar ve çözüm aranır.", "\"Bir sabah Pamuk ortadan kayboldu\" sorunu başlatır; Zeynep ilan asar.", "Doğru cevap A'dır.",
  {"B": "Karıştırılan kavram: giriştir.", "C": "Karıştırılan kavram: sonuçtur.", "D": "Karıştırılan kavram: sonuçtur."}, beceri="gelişme bölümü", mantik="K4 çıkarım", **V("V01")))
S.append(Q("O", ["görselli", "metin", "ilerleme çubuğu"], "resim", R + "Belgeselin ilerleme çubuğu giriş, gelişme ve sonuç olmak üzere üç bölüme ayrılmıştır.\n\n<b>İmlecin bulunduğu yere göre izleyici şu anda belgeselin hangi bölümündedir?</b>",
  ["Gelişme", "Giriş", "Sonuç", "Belgesel bitmiştir."], "A", "Bölümler, içeriğin başı, ortası ve sonuna karşılık gelir.", "İmleç üç bölümlü çubuğun ortasındaki bölümdedir.", "Doğru cevap A'dır.",
  {"B": "Grafik okuma hatası: imleç ilk bölümde değildir.", "C": "Grafik okuma hatası: imleç son bölümde değildir.", "D": "Ters ilişki: çubuk dolmamıştır."}, beceri="bölüm konumu", mantik="K12b şema okuma", **V("V02")))
S.append(Q("K", ["görselli", "metin", "beklenti"], "resim", R + "Belgeselin girişinde bilim insanı, \"Bugün yanardağların nasıl oluştuğunu ve nasıl püskürdüğünü öğreneceğiz.\" demiştir.\n\n<b>İmlecin bulunduğu bölümde en çok ne anlatılıyor olması beklenir?</b>",
  ["Yanardağların oluşumu ve püskürmesine ilişkin ayrıntılar", "İzleyicilere hoş geldiniz denmesi", "Bir sonraki belgeselin duyurulması", "Belgeselin kısa bir özeti ve vedalaşma"], "A", "Gelişme bölümünde konu ayrıntılarıyla açıklanır.", "İmleç gelişmededir; girişte tanıtılan konu burada açıklanır.", "Doğru cevap A'dır.",
  {"B": "Karıştırılan kavram: giriş bölümüdür.", "C": "Karıştırılan kavram: sonuç bölümüdür.", "D": "Karıştırılan kavram: sonuç bölümüdür."}, beceri="bölüm içeriği", mantik="K13 tahmin", **V("V02")))
S.append(Q("O", ["görselli", "metin", "olay eğrisi"], "resim", R + "Eğri, bir öykünün olay akışını göstermektedir.\n\n<b>Eğrinin en yüksek noktasındaki şimşekli bulut kartı neyi temsil eder?</b>",
  ["Sorunun en büyüdüğü, merakın en yüksek olduğu anı", "Öykünün başladığı sakin anı", "Sorunun çözüldüğü mutlu sonu", "Öykünün başlığını"], "A", "Olay eğrisinin tepesi, gelişmedeki en gergin andır.", "Şimşekli bulut sorunu ve gerginliği simgeler.", "Doğru cevap A'dır.",
  {"B": "Karıştırılan kavram: güneşli ev kartıdır.", "C": "Karıştırılan kavram: gökkuşağı kartıdır.", "D": "Doğru ama ilgisiz: eğride başlık yoktur."}, beceri="olay eğrisi", mantik="K11 kavram", **V("V03")))
S.append(Q("K", ["görselli", "metin", "sonuç simgesi"], "resim", R + "Eğri, bir öykünün olay akışını göstermektedir.\n\n<b>Eğrinin sonundaki gökkuşağı kartı, öykünün sonuç bölümüyle ilgili neyi anlatmaktadır?</b>",
  ["Sorunun çözüldüğünü ve olayın mutlu bittiğini", "Sorunun yeni başladığını", "Öyküye yeni kişilerin katıldığını", "Olayın yağmurlu bir günde geçtiğini"], "A", "Sonuç bölümünde sorun çözülür, olay sonlanır.", "Gökkuşağı fırtınadan sonra gelir; çözümü ve rahatlamayı simgeler.", "Doğru cevap A'dır.",
  {"B": "Ters ilişki: sonuçta sorun biter.", "C": "Doğru ama ilgisiz: simge bunu göstermez.", "D": "Aşırı genelleme: simge mecazdır."}, beceri="simge yorumlama", mantik="K4b simge", **V("V03")))
S.append(Q("O", ["görselli", "metin", "bölüm"], "resim", RR + "Resimler, dinlenen şu öyküye aittir:\n\n\"" + T4 + "\"\n\n<b>2 numaralı resim öykünün hangi bölümüne aittir?</b>",
  ["Gelişme", "Giriş", "Sonuç", "Başlık"], "A", "Sorunun ortaya çıktığı yer gelişme bölümüdür.", "2'de lastik patlamış, Can üzgündür; sorun burada ortaya çıkar.", "Doğru cevap A'dır.",
  {"B": "Karıştırılan kavram: 1 numaralı resimdir.", "C": "Karıştırılan kavram: 3 numaralı resimdir.", "D": "Karıştırılan kavram: başlık bölüm değildir."}, beceri="panel-bölüm", mantik="K8 bölüm", **V("V04")))
S.append(Q("K", ["görselli", "metin", "olumsuz"], "resim", RR + "Resimler, dinlenen şu öyküye aittir:\n\n\"" + T4 + "\"\n\n<b>Aşağıdakilerden hangisi öykünün sonuç bölümünde <u>yer almaz</u>?</b>",
  ["Can'ın bisikletinin lastiğinin patlaması", "Lastiğin tamir edilmesi", "Can'ın okula zamanında yetişmesi", "Babasının Can'a yardım etmesi"], "A", "Her olay ait olduğu bölüme yerleştirilir.", "Lastiğin patlaması gelişmede yer alır.", "Doğru cevap A'dır.",
  {"B": "Ters ilişki: sonuçtadır.", "C": "Ters ilişki: sonuçtadır.", "D": "Ters ilişki: çözüme götüren olaydır."}, beceri="bölüm dışı olay", mantik="K3 olumsuz", **V("V04")))
S.append(Q("O", ["görselli", "metin", "giriş işlevi"], "resim", R + "Resim, bir radyo programının ses şeridini üç bölüm hâlinde göstermektedir.\n\n<b>El sallama simgesinin bulunduğu ilk bölümde sunucunun en çok ne yapması beklenir?</b>",
  ["Dinleyicileri selamlayıp programın konusunu tanıtması", "Konuyu ayrıntılı örneklerle açıklaması", "Programı özetleyip vedalaşması", "Reklamları okuması"], "A", "Giriş bölümünde selamlama ve konu tanıtımı yapılır.", "El sallama selamlamayı simgeler.", "Doğru cevap A'dır.",
  {"B": "Karıştırılan kavram: gelişme bölümüdür.", "C": "Karıştırılan kavram: sonuç bölümüdür.", "D": "Doğru ama ilgisiz: simge bunu göstermez."}, beceri="giriş işlevi", mantik="K5 özellik", **V("V05")))
S.append(Q("K", ["görselli", "metin", "karşılaştırma"], "resim", R + "Resim, bir radyo programının ses şeridini üç bölüm hâlinde göstermektedir.\n\n<b>Şeride göre en uzun süren bölüm ve bunun nedeni hangisidir?</b>",
  ["Ampullü bölüm; çünkü konu bu bölümde ayrıntılarıyla anlatılır.", "El sallamalı bölüm; çünkü selamlaşma uzun sürer.", "Onay işaretli bölüm; çünkü vedalaşma en uzun bölümdür.", "Üç bölüm de eşit uzunluktadır."], "A", "Bölümlerin uzunluğu, işlevleriyle ilişkilidir.", "Turuncu ampullü bölüm en geniştir; gelişmede konu açıklanır.", "Doğru cevap A'dır.",
  {"B": "Grafik okuma hatası: kısa bölümdür.", "C": "Grafik okuma hatası: kısa bölümdür.", "D": "Grafik okuma hatası: uzunlukları farklıdır."}, beceri="bölüm uzunluğu", mantik="K7c karşılaştırma", **V("V05")))
S.append(Q("Z", ["görselli", "metin", "eşleştirme"], "resim", R + "Radyo programından alınan cümleler:\nI. \"Bir sonraki programda görüşmek üzere, hoşça kalın!\"\nII. \"Merhaba sevgili dinleyiciler, bugün sağlıklı beslenmeyi konuşacağız.\"\nIII. \"Uzmanımıza göre günde beş porsiyon sebze ve meyve yemeliyiz.\"\n\n<b>Cümleler ile şeritteki bölümlerin doğru eşleştirilmesi hangisidir?</b>",
  ["I: onay işaretli · II: el sallamalı · III: ampullü", "I: el sallamalı · II: onay işaretli · III: ampullü", "I: onay işaretli · II: ampullü · III: el sallamalı", "I: ampullü · II: el sallamalı · III: onay işaretli"], "A", "Her cümle işlevine göre bölümüyle eşleştirilir.", "Vedalaşma sonuç (onay); selamlama giriş (el); bilgi gelişme (ampul).", "Doğru cevap A'dır.",
  {"B": "Karıştırılan kavram: giriş ile sonuç karışmıştır.", "C": "Karıştırılan kavram: giriş ile gelişme karışmıştır.", "D": "Karıştırılan kavram: sonuç ile gelişme karışmıştır."}, beceri="cümle-bölüm eşleştirme", mantik="Tip3k eşleştirme", sabit_sira=True, **V("V05")))
S.append(Q("K", ["grafikli", "metin", "veri"], "grafik", G1 + "\n\n<b>Grafiğe göre öğrencilerin belirlemekte en çok zorlandığı bölüm hangisidir?</b>",
  ["Gelişme", "Giriş", "Sonuç", "Üçü eşit zorlukta"], "A", "En az doğru belirlenen bölüm en zor olandır.", "Gelişme 12 ile en kısa sütundur.", "Doğru cevap A'dır.",
  {"B": "Ters ilişki: en kolay olandır.", "C": "Grafik okuma hatası: 16'dır.", "D": "Grafik okuma hatası: değerler farklıdır."}, beceri="grafik okuma", mantik="K12 grafik", **V("G01")))
S.append(Q("O", ["grafikli", "metin", "hesap"], "grafik", G1 + "\n\n<b>Gelişme bölümünü doğru belirleyemeyen öğrenci sayısı kaçtır?</b>",
  ["12", "8", "4", "20"], "A", "Doğru belirleyenler sınıf mevcudundan çıkarılır.", "24 − 12 = 12", "Doğru cevap A'dır.",
  {"B": "Karıştırılan kavram: sonuç için bulunan değerdir.", "C": "Karıştırılan kavram: giriş için bulunan değerdir.", "D": "Karıştırılan kavram: girişi doğru belirleyenlerdir."}, beceri="grafik hesap", mantik="K15 hesap", **V("G01")))
S.append(Q("Z", ["grafikli", "metin", "öncüllü"], "grafik", G1 + "\n\nI. Sınıfın yarısı gelişme bölümünü doğru belirlemiştir.\nII. Sonucu doğru belirleyenler, girişi doğru belirleyenlerden 4 azdır.\nIII. Bütün öğrenciler giriş bölümünü doğru belirlemiştir.\n\n<b>Hangileri grafikle desteklenir?</b>",
  ["I ve II", "Yalnız I", "II ve III", "I, II ve III"], "A", "Yargılar grafik değerleriyle sınanır.", "24'ün yarısı 12'dir (I doğru). 20 − 16 = 4 (II doğru). Girişi 20 kişi bulmuştur, 24 değil (III yanlış).", "Doğru olanlar I ve II'dir.",
  {"B": "Eksik adım: II de doğrudur.", "C": "Aşırı genelleme: III yanlıştır.", "D": "Aşırı genelleme: III yanlıştır."}, beceri="grafik yorumu", mantik="K1 öncüllü", sabit_sira=True, **V("G01")))
S.append(Q("Z", ["metin", "bağlam", "uzun şıklı"], "metin", "Okul radyosunda şu öykü dinlendi: \"(1) Ece, okulun resim yarışmasına katılmaya karar verdi. (2) Resmini bitirmek üzereyken kardeşi yanlışlıkla resmin üstüne su döktü. (3) Ece önce çok üzüldü, sonra kalan iki günde resmi yeniden çizmeye başladı. (4) Yarışma günü, yeni resmi sergide en çok beğenilen resimlerden biri oldu.\"\n\n<b>Öykünün bölümleriyle ilgili hangi açıklama doğrudur?</b>",
  ["Birinci cümle giriştir; ikinci ve üçüncü cümleler sorunun çıktığı ve çözüm arandığı gelişmedir; dördüncü cümle sonuçtur.", "Birinci ve ikinci cümleler giriştir; üçüncü cümle sonuçtur; dördüncü cümle gelişmedir.", "Bütün cümleler gelişme bölümüne aittir; öykünün girişi ve sonucu yoktur.", "Birinci cümle sonuçtur; çünkü Ece yarışmaya katılmaya karar vermiştir."], "A", "Giriş durumu tanıtır, gelişmede sorun çıkar ve çözüm aranır, sonuçta olay biter.", "Yarışma kararı (giriş), su dökülmesi ve yeniden çizme (gelişme), sergide beğenilme (sonuç).", "Doğru cevap A'dır.",
  {"B": "Karıştırılan kavram: sorun giriş değildir.", "C": "Aşırı genelleme: üç bölüm de vardır.", "D": "Karıştırılan kavram: karar başlangıçtır."}, beceri="bölümleri gerekçeyle belirleme", mantik="K5b gerekçe"))
S.append(Q("O", ["metin", "olumsuz", "yanlış belirleme"], "metin", "Dinlenen öykü: \"Ali, dedesinin köyüne yaz tatiline gitti. Bir gün dedesinin kuzusu ağıldan kaçtı. Ali ile dedesi bütün gün kuzuyu aradı. Akşam kuzuyu derenin kenarında buldular ve ağıla geri getirdiler.\" Dört öğrenci bölümleri şöyle belirledi:\n\nEge: Giriş, Ali'nin köye gitmesidir.\nNil: Gelişmede kuzu kaçar ve aranır.\nBerk: Sonuç, kuzunun ağıldan kaçmasıdır.\nAda: Sonuçta kuzu bulunup ağıla getirilir.\n\n<b>Hangi öğrencinin belirlemesi <u>yanlıştır</u>?</b>",
  ["Berk", "Ege", "Nil", "Ada"], "A", "Sorunun başladığı yer gelişme, çözüldüğü yer sonuçtur.", "Kuzunun kaçması gelişmededir; sonuç değildir.", "Doğru cevap A'dır.",
  {"B": "Ters ilişki: doğrudur.", "C": "Ters ilişki: doğrudur.", "D": "Ters ilişki: doğrudur."}, beceri="yanlış belirleme", mantik="K3b yanlış seçim", baglam=False))
S.append(Q("O", ["metin", "sıralama", "bölümleri dizme"], "metin", "Bir radyo öyküsünün cümleleri karışık verilmiştir:\n1. Sonunda kuşu kafesine koyup pencerenin önüne astılar.\n2. Defne, bir gün bahçede kanadı kırık bir serçe buldu.\n3. Defne ile annesi kuşu veterinere götürüp tedavi ettirdi.\n4. Serçe uçamıyor, korkuyla titriyordu.\n\n<b>Cümlelerin giriş, gelişme ve sonuç sırasına göre dizilişi hangisidir?</b>",
  ["2 - 4 - 3 - 1", "4 - 2 - 3 - 1", "2 - 3 - 4 - 1", "2 - 4 - 1 - 3"], "A", "Bölümler giriş, gelişme ve sonuç sırasıyla dizilir.", "Kuşu bulma (2), kuşun durumu (4), tedavi (3), kafese koyma (1).", "Doğru cevap A'dır.",
  {"B": "Ters ilişki: önce kuş bulunur.", "C": "Eksik adım: kuşun durumu tedaviden önce verilir.", "D": "Ters ilişki: sonuç tedaviden sonradır."}, beceri="bölüm sıralama", mantik="K14b dizme", baglam=False))
S.append(Q("K", ["metin", "düzeltme", "yanlış düşünce"], "metin", "Kaan şöyle diyor: \"Bir öyküyü dinlerken yalnızca sonuç bölümünü dinlemem yeterlidir; giriş ve gelişme önemli değildir.\"\n\n<b>Kaan'ın düşüncesi hangi biçimde düzeltilirse doğru olur?</b>",
  ["\"Öyküyü anlamak için giriş, gelişme ve sonuç bölümlerini birbirine bağlı olarak dinlemeliyim.\"", "\"Öyküyü anlamak için yalnızca giriş bölümünü dinlemeliyim.\"", "\"Öyküyü anlamak için yalnızca gelişme bölümünü dinlemeliyim.\"", "\"Öyküyü anlamak için bölümlerin sırası önemli değildir.\""], "A", "Bölümler birbirine bağlıdır; sonuç, giriş ve gelişme bilinmeden anlaşılmaz.", "A, bölümlerin bütünlüğünü vurgular.", "Doğru cevap A'dır.",
  {"B": "Eksik adım: yine tek bölümdür.", "C": "Eksik adım: yine tek bölümdür.", "D": "Ters ilişki: sıra önemlidir."}, beceri="bölümlerin bütünlüğü", mantik="Tip3d düzeltme", baglam=False))
S.append(Q("O", ["metin", "öncüllü", "kural"], "metin", "I. Giriş bölümünde genellikle kişiler, yer ve zaman tanıtılır.\nII. Gelişme bölümünde sorun ortaya çıkar ve çözüm aranır.\nIII. Sonuç bölümünde öyküye yeni ve ana kişiler katılır.\n\n<b>Hangileri doğrudur?</b>",
  ["I ve II", "Yalnız I", "I ve III", "II ve III"], "A", "Her bölümün kendine özgü işlevi vardır.", "I ve II doğrudur; sonuçta olay biter, yeni ana kişiler tanıtılmaz (III yanlış).", "Doğru olanlar I ve II'dir.",
  {"B": "Eksik adım: II de doğrudur.", "C": "Karıştırılan kavram: III yanlıştır.", "D": "Karıştırılan kavram: III yanlıştır."}, beceri="bölüm işlevleri", mantik="K1b öncüllü", sabit_sira=True, baglam=False))

O = []
O.append(M("K", "resim", RR + "Resimler, dinlenen şu öyküye aittir:\n\n\"" + T4 + "\"",
  [("a", "Her resmin öykünün hangi bölümüne ait olduğunu yazınız.", "1 giriş · 2 gelişme · 3 sonuç", 6),
   ("b", "Öyküdeki sorunu ve sorunun nasıl çözüldüğünü yazınız.", "Sorun: lastiğin patlaması · Çözüm: babasıyla lastiği tamir etmeleri", 6)],
  "a ve b doğru: 12 puan.", "a'da her bölüm 2; b'de sorun 3, çözüm 3 puan.", "Bölümler belirlenememiş.", **W("V04")))
O.append(M("O", "resim", R + "Film şeridindeki kareler, dinlenen şu öyküye aittir:\n\n\"" + T1 + "\"",
  [("a", "Her karenin öykünün hangi bölümünü gösterdiğini ve o bölümde ne olduğunu yazınız.", "1 giriş: kediyi eve getirir · 2 gelişme: kedi kaybolur, ilan asar · 3 sonuç: kedi bulunur, birlikte oynarlar", 6),
   ("b", "Öykünün sonuç bölümünü değiştirerek yeni bir sonuç yazınız.", "Örnek: Pamuk, ilanı gören bir çocuk tarafından bulunup eve getirildi.", 6)],
  "a ve b doğru: 12 puan.", "a 6; b'de sonuca uygun ve öyküyle tutarlı yeni son 6 puan.", "Sıralama yapılamamış.", **W("V01")))
O.append(M("O", "grafik", G1,
  [("a", "Her bölümü doğru belirleyen öğrenci sayısını yazınız.", "Giriş 20 · Gelişme 12 · Sonuç 16", 6),
   ("b", "Gelişme bölümünü belirlemenin neden daha zor olabileceğini açıklayınız.", "Gelişme en uzun bölümdür; sorun ve çözüm arayışı birçok olayı içerir, başlangıcı ve bitişi ayırt etmek zordur.", 6)],
  "a ve b doğru: 12 puan.", "a'da her değer 2; b 6 puan.", "Grafik okunamamış.", **W("G01")))
O.append(M("Z", "resim", R + "Resim, bir radyo programının ses şeridini üç bölüm hâlinde göstermektedir: el sallama (giriş), ampul (gelişme), onay işareti (sonuç).",
  [("a", "Her bölümde sunucunun ne yaptığını yazınız.", "Giriş: selamlar, konuyu tanıtır · Gelişme: konuyu ayrıntılarıyla açıklar · Sonuç: özetler, vedalaşır", 5),
   ("b", "\"Okulda geri dönüşüm\" konulu bir radyo programının giriş bölümü için iki cümle yazınız.", "Örnek: Merhaba sevgili dinleyiciler! Bugün okulumuzda geri dönüşümü nasıl yapabileceğimizi konuşacağız.", 6)],
  "a ve b doğru: 11 puan.", "a 5; b'de selamlama 3, konu tanıtımı 3 puan.", "Bölümler açıklanamamış.", **W("V05")))
O.append(M("Z", "metin", "Dinlediğiniz ya da izlediğiniz bir öyküyü, masalı veya çizgi filmi düşününüz. Bu öyküyü bölümlerine ayırarak anlatan en az 8 cümlelik bir yazı yazınız. Yazınızda giriş bölümünde kişileri ve ortamı; gelişme bölümünde ortaya çıkan sorunu ve çözüm arayışını; sonuç bölümünde olayın nasıl bittiğini anlatınız. Her bölümün nerede başlayıp bittiğini nasıl anladığınızı da belirtiniz. Yazınıza bir başlık koyunuz.",
  [], "Ölçütlerin tamamı: 53 puan.", "Başlık 3; giriş 9; gelişme (sorun ve çözüm arayışı) 12; sonuç 9; bölüm sınırlarını açıklama 10; en az 8 cümle 5; yazım-noktalama 5.", "Yazı yazılmamış.",
  puan=53, beklenen="Dinlediği/izlediği bir öyküyü giriş (kişi, ortam), gelişme (sorun, çözüm arayışı) ve sonuç (olayın bitişi) bölümlerine ayırarak anlatan; bölüm sınırlarını nasıl belirlediğini açıklayan, başlıklı, en az 8 cümlelik yazı.", cevap_mm=130))

bitir(5, K, MET, H, "T5_D14", "Dinlenen Metnin Bölümleri", S, O, kok)
