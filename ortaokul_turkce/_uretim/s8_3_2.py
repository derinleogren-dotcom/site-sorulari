"""8 · T.8.3.2 · Metni türün özelliklerine uygun okuma."""
import sys; sys.path.insert(0, "/home/user/repo/ortaokul_turkce/_uretim")
from ortak8s import *
K = "T.8.3.2"; MET = "Metni türün özelliklerine uygun biçimde okur."; H = "1. Tema · türe uygun okuma"
TARIF = plan(K); kok, SET, V, W = kur(8, K, TARIF, {}); D = betim(K)
ILKE = "Her metin türü kendine uygun okunur: şiir ritim ve duyguyla, haber açık ve tarafsız tonla, masal ve hikâye anlatıcı ve canlı, tiyatro karakterin ruh hâline uygun, bilimsel metin dikkatle ve not alınarak, mektup samimi bir tonla okunur."
q, t = yapici(K, ILKE, "türe uygun okuma", D, V)
om = lambda z, v, g, tam, kis, tur="resim": M(z, tur, R + D[v].strip(), g, tam, kis, "Yanıt yok.", **W(v))
S = []
S.append(q("K", ["şiir"], "V02", "", "<b>Elif'in şiiri okurken öncelikle dikkat etmesi gereken özellik hangisidir?</b>",
  ["Ritim, vurgu ve şiirin duygusunu yansıtan tonlama", "Tarafsız ve düz bir ses", "Hızlı ve duraksamadan okuma", "Not alarak sessiz okuma"], "Şiir.",
  {"B": "Haber.", "C": "Yanlış.", "D": "Bilimsel."}, "K1 şiir okuma"))
S.append(q("O", ["haber"], "V03", "", "<b>Spikerin haberi okurken kullanması gereken ses tonu hangisidir?</b>",
  ["Açık, anlaşılır ve tarafsız", "Coşkulu ve abartılı", "Fısıltılı ve gizemli", "Hüzünlü ve titrek"], "Haber.",
  {"B": "Uygunsuz.", "C": "Uygunsuz.", "D": "Uygunsuz."}, "K2 haber okuma"))
S.append(q("K", ["tiyatro"], "V04", "", "<b>Tiyatro metni okuyan öğrencilerin masadaki maskeler dikkate alındığında yapması gereken hangisidir?</b>",
  ["Karakterlerin duygularını sesleriyle canlandırarak okumak", "Bütün replikleri aynı tonla okumak", "Yalnızca sahne açıklamalarını okumak", "Metni sessizce okumak"], "Rol.",
  {"B": "Tekdüze.", "C": "Eksik.", "D": "Sesli olmalı."}, "K3 tiyatro okuma"))
S.append(q("Z", ["sütun"], "V05", "", "<b>Grafiğe göre öğrencinin şiiri en yavaş okumasının en olası nedeni hangisidir?</b>",
  ["Şiirin ritmine, dizelerine ve duygusuna uygun okumak için duraklamalar yapması", "Şiirin en uzun metin olması", "Şiiri sessiz okuması", "Şiirde noktalama işareti bulunmaması"], "80, tür özelliği.",
  {"B": "Bilgi yok.", "C": "Sesli.", "D": "Bilgi yok."}, "K4 sütun yorumu", tur="grafikli"))
S.append(q("O", ["sayfa düzeni"], "V06", "", "<b>İki sayfa karşılaştırıldığında birinci sayfadaki metnin türü ve okunma biçimi hangisidir?</b>",
  ["Şiir; dize sonlarında uygun duraklamalarla ve ritimle", "Haber; tarafsız ve düz bir tonla", "Mektup; samimi bir tonla", "Bilimsel metin; not alarak"], "Dize, dörtlük.",
  {"B": "Düzyazı.", "C": "Düzyazı.", "D": "Düzyazı."}, "K5 sayfa düzeni"))
S.append(q("Z", ["pasta"], "V07", "", "<b>Grafiğe göre sınıfın sesli okumayı en az sevdiği tür ve bu türün okunurken dikkat edilmesi gereken özelliği hangisidir?</b>",
  ["Haber; açık ve tarafsız okunması", "Şiir; ritimle okunması", "Tiyatro; rollerin canlandırılması", "Masal/hikâye; anlatıcı tonuyla okunması"], "%15.",
  {"B": "En çok.", "C": "%20.", "D": "%30."}, "K6 pasta en az", tur="grafikli"))
S.append(q("O", ["masal"], "V08", "", "<b>Ninenin masalı okurken balonundaki işaretlerin gösterdiği okuma biçimi hangisidir?</b>",
  ["Olayların heyecanını yansıtan canlı ve değişken tonla okuma", "Haber gibi tarafsız okuma", "Hiç duraksamadan hızlı okuma", "Fısıldayarak okuma"], "Heyecan.",
  {"B": "Uygunsuz.", "C": "Yanlış.", "D": "Yanlış."}, "K7 masal okuma"))
S.append(q("K", ["mektup"], "V09", "", "<b>Defne'nin okuduğu metnin türüne uygun okuma biçimi hangisidir?</b>",
  ["Yazan kişiyle konuşuyormuş gibi samimi bir tonla okumak", "Resmî ve tarafsız bir tonla okumak", "Şiir gibi ritimle okumak", "Bilimsel metin gibi not alarak okumak"], "Mektup.",
  {"B": "Haber.", "C": "Şiir.", "D": "Bilimsel."}, "K8 mektup okuma"))
S.append(q("Z", ["çizgi"], "V10", "", "<b>Grafiğe göre birinci şiirin okunuşu için hangisi söylenebilir?</b>",
  ["Dizelerdeki eşit hece sayısı düzenli bir ritimle okunmasını sağlar.", "Dizeler çok farklı uzunlukta olduğu için düzensiz okunur.", "Şiir düzyazı gibi okunmalıdır.", "Şiirde hiç ölçü yoktur."], "11'li ölçü.",
  {"B": "2. şiir.", "C": "Yanlış.", "D": "Ters."}, "K9 hece ölçüsü", tur="grafikli"))
S.append(q("O", ["ses kaydı"], "V11", "", "<b>Görseldeki iki ses kaydının hangi türlere ait olduğu sırasıyla hangisidir?</b>",
  ["Haber – şiir", "Şiir – haber", "Masal – haber", "Haber – haber"], "Düz/dalgalı.",
  {"B": "Ters.", "C": "Değil.", "D": "Alt şiir."}, "K10 ses kaydı türü"))
S.append(q("K", ["bilimsel"], "V12", "", "<b>Zeynep'in okuduğu metnin türüne uygun okuma davranışı hangisidir?</b>",
  ["Kavramlara dikkat ederek yavaş okumak ve not almak", "Coşkulu bir sesle okumak", "Rolleri canlandırmak", "Ritimle okumak"], "Bilimsel.",
  {"B": "Uygunsuz.", "C": "Tiyatro.", "D": "Şiir."}, "K11 bilimsel metin okuma"))
S.append(q("Z", ["radyo tiyatrosu"], "V15", "", "<b>Radyo tiyatrosunda okuyucuların görsel öge olmadan izleyiciyi etkileyebilmesi için en çok neye dikkat etmeleri gerekir?</b>",
  ["Ses tonu, vurgu ve duygu yansıtma", "Kostüm ve maske", "Sahne dekoru", "El hareketleri"], "Yalnız ses.",
  {"B": "Görünmez.", "C": "Görünmez.", "D": "Görünmez."}, "K12 radyo tiyatrosu"))
S.append(q("O", ["tür kartı"], "V01", "", "<b>Kartlardaki simgelerden hangisi okunurken anlatıcı ve kahraman seslerinin farklılaştırılması gereken, olağanüstü olaylar içeren türü gösterir?</b>",
  ["Kale surları", "Gazete", "Zarf", "Şiir sayfası ve kalp"], "Masal.",
  {"B": "Haber.", "C": "Mektup.", "D": "Şiir."}, "K13 tür kartı"))
S.append(t("K", ["eşleştirme"], "<b>Aşağıdaki tür–okuma biçimi eşleştirmelerinden hangisi <u>yanlıştır</u>?</b>",
  ["Haber – coşkulu ve abartılı tonla", "Şiir – ritim ve duyguyla", "Tiyatro – karakterlere uygun seslerle", "Bilimsel metin – dikkatle ve not alarak"], "Haber tarafsız.",
  {"B": "Doğru.", "C": "Doğru.", "D": "Doğru."}, "K14 yanlış eşleştirme"))
S.append(t("O", ["metin"], "\"Sevgili dedeciğim, seni çok özledim. Yaz tatilinde köye gelmek için sabırsızlanıyorum.\"\n\n<b>Bu metin hangi türe aittir ve nasıl okunmalıdır?</b>",
  ["Mektup; samimi ve sıcak bir tonla", "Haber; tarafsız bir tonla", "Bilimsel metin; not alarak", "Tiyatro; rol yaparak"], "Hitap.",
  {"B": "Değil.", "C": "Değil.", "D": "Değil."}, "K15 tür ve okuma"))
S.append(t("Z", ["öncüllü"], "\"Bir haber metnini sesli okuyan Selin: (I) Önemli bilgileri anlaşılır biçimde vurguladı. (II) Habere kendi duygularını katıp ağlamaklı bir sesle okudu. (III) Akıcı ve tarafsız bir tonla okudu.\"\n\n<b>Selin'in hangi davranışları türe uygundur?</b>",
  ["I ve III", "Yalnız II", "I ve II", "II ve III"], "II uygunsuz.",
  {"B": "Uygunsuz.", "C": "II.", "D": "II."}, "K16 öncüllü haber okuma"))
S.append(t("O", ["masal"], "\"Bir varmış bir yokmuş, evvel zaman içinde, kalbur saman içinde...\"\n\n<b>Bu girişle başlayan metin nasıl okunmalıdır?</b>",
  ["Dinleyiciyi masal dünyasına çeken, merak uyandıran bir anlatıcı tonuyla", "Haber spikeri gibi tarafsız bir tonla", "Bilimsel bir rapor gibi", "Bir dilekçe gibi resmî bir tonla"], "Tekerleme.",
  {"B": "Uygunsuz.", "C": "Uygunsuz.", "D": "Uygunsuz."}, "K17 masal tekerlemesi"))
S.append(t("K", ["amaç"], "<b>Metni türün özelliklerine uygun okumanın en önemli yararı hangisidir?</b>",
  ["Metnin anlamını ve etkisini dinleyiciye doğru aktarması", "Okumanın daha kısa sürmesi", "Noktalamanın gereksiz olması", "Bütün metinlerin aynı okunması"], "Etki.",
  {"B": "Değil.", "C": "Yanlış.", "D": "Ters."}, "K18 türe uygun okumanın yararı"))
S.append(t("Z", ["uzun şıklı"], "<b>Aşağıdaki öğrencilerden hangisi okuduğu metni türün özelliklerine en uygun biçimde okumuştur?</b>",
  ["Nehir, bir tiyatro metnindeki üzgün karakterin repliğini titrek ve alçak bir sesle, öfkeli karakterin repliğini yükselen bir tonla okudu; sahne açıklamalarını ise sade bir sesle okudu.", "Kaan, bir şiiri haber okur gibi düz bir sesle okudu.", "Ece, bilimsel bir metni masal anlatır gibi heyecanla okudu.", "Umut, bir mektubu resmî bir dilekçe gibi okudu."], "Tam.",
  {"B": "Uygunsuz.", "C": "Uygunsuz.", "D": "Uygunsuz."}, "K19 türe uygun okuyan"))
S.append(t("O", ["dizeler"], "\"Ağaç yaşken eğilir, / Yaşlı ağaç kırılır.\"\n\n<b>Bu dizeler sesli okunurken \"/\" işaretinin bulunduğu yerde nasıl davranılmalıdır?</b>",
  ["Dize sonu olduğu için kısa bir duraklama yapılmalıdır.", "Ses yükseltilip soru sorulmalıdır.", "Hiç durulmamalıdır.", "Okumaya son verilmelidir."], "Dize sonu.",
  {"B": "Soru değil.", "C": "Yanlış.", "D": "Bitmedi."}, "K20 dize sonu"))
O = []
O.append(om("K", "V13", [("a", "Tablonun üç sütununu 'Tür', 'Ses tonu', 'Hız' olarak düşünüp dört satırı doldurunuz.", "Şiir, haber, masal, tiyatro için uygun", 8), ("b", "En zorlandığınız türü gerekçesiyle yazınız.", "Gerekçe", 4)], "a ve b doğru: 12 puan.", "a 8; b 4."))
O.append(om("O", "V14", [("a", "Gülen ve ağlayan maskeli karakterlerin repliklerinin nasıl okunacağını yazınız.", "Neşeli/hüzünlü ton", 6), ("b", "Tiyatro metni okurken sahne açıklamalarının nasıl okunacağını yazınız.", "Sade, açıklayıcı", 6)], "a ve b doğru: 12 puan.", "a 6; b 6."))
O.append(om("O", "V06", [("a", "İki sayfadaki metinlerin türlerini yazınız.", "Şiir; düzyazı", 4), ("b", "Bu türlerin okunuşundaki iki farkı açıklayınız.", "Ritim/dize; paragraf/akıcılık", 8)], "a ve b doğru: 12 puan.", "a 4; b 8."))
O.append(om("Z", "V05", [("a", "Türleri okuma hızına göre yavaştan hızlıya sıralayınız.", "Şiir, bilimsel, haber, hikâye", 5), ("b", "Bilimsel metnin neden yavaş okunduğunu açıklayınız.", "Kavramlar, anlama", 6)], "a ve b doğru: 11 puan.", "a 5; b 6.", tur="grafik"))
O.append(M("Z", "metin", "Okulunuzda düzenlenecek bir okuma gününde bir şiir, bir haber ve bir masal okunacaktır. Bu üç metni okuyacak arkadaşlarınız için bir okuma rehberi yazınız. Rehberinizde her türün ses tonu, hızı, vurgusu ve duraklamaları için ne yapılması gerektiğini açıklayınız ve her tür için kısa bir örnek cümle veriniz.",
  [], "Ölçütlerin tamamı: 53 puan.", "Üç tür için doğru okuma ölçütleri (30); örnek cümleler (12); yazım (11).", "Metin yok.",
  puan=53, beklenen="Şiir, haber ve masal için türe uygun okuma rehberi.", cevap_mm=140))
bitir(8, K, MET, H, "T8_3_2", "Türe uygun okuma", S, O, kok)
