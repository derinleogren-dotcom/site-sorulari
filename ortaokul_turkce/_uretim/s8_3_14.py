"""8 · T.8.3.14 · Metinle ilgili soruları cevaplama."""
import sys; sys.path.insert(0, "/home/user/repo/ortaokul_turkce/_uretim")
from ortak8s import *
K = "T.8.3.14"; MET = "Metinle ilgili soruları cevaplar."; H = "2. Tema · metinle ilgili sorular"
TARIF = plan(K); kok, SET, V, W = kur(8, K, TARIF, {}); D = betim(K)
ILKE = "Metin içi anlam ilişkisi: cevabı doğrudan metinde yazan ya da metindeki bilgilerden çıkarılan sorular. Metin dışı anlam ilişkisi: metni okurun kendi bilgi ve yaşantısıyla, başka metinlerle ya da günlük hayatla ilişkilendirmesi. Cevaplar metindeki kanıta dayandırılır."
q, t = yapici(K, ILKE, "metinle ilgili sorular", D, V)
om = lambda z, v, g, tam, kis, tur="resim": M(z, tur, R + D[v].strip(), g, tam, kis, "Yanıt yok.", **W(v))
S = []
S.append(q("K", ["süreç"], "V01", "\"Bir kitabın yolculuğu ormanda başlar. Kesilen ağaçlar fabrikada kâğıda dönüşür, kâğıt kitap olur. Okunup eskiyen kâğıtlar geri dönüşümle yeniden kullanılır.\"", "<b>Metne göre kâğıt, kitap olmadan hemen önce nerededir?</b>",
  ["Fabrikada", "Ormanda", "Geri dönüşüm kutusunda", "Kütüphanede"], "Sıra.",
  {"B": "İlk.", "C": "Son.", "D": "Yok."}, "K1 metin içi açık bilgi"))
S.append(q("O", ["zaman"], "V02", "\"İnsanlar yazıyı önce kil tabletlere kazıdı. Sonra papirüs ve parşömen kullanıldı. Matbaanın ardından kitaplar çoğaldı; bugün ise ekranlardan okuyoruz.\"", "<b>Bu metinden hangisi çıkarılabilir?</b>",
  ["Yazının taşındığı malzemeler zamanla daha kolay kullanılır hâle gelmiştir.", "Kil tabletler bugün de en yaygın yazı malzemesidir.", "Papirüs, e-kitaptan sonra icat edilmiştir.", "Matbaa kitap sayısını azaltmıştır."], "Çıkarım.",
  {"B": "Ters.", "C": "Ters.", "D": "Ters."}, "K2 metin içi çıkarım"))
S.append(q("Z", ["sütun"], "V03", "", "<b>Grafiğe göre aşağıdakilerden hangisi <u>söylenemez</u>?</b>",
  ["Sınıfta en az okunan tür şiirdir.", "En çok okunan tür hikâyedir.", "Roman ve bilim kitaplarının toplamı hikâyeden fazladır.", "Sınıf bir ayda toplam 56 kitap okumuştur."], "Gezi 4.",
  {"B": "22.", "C": "24>22.", "D": "56."}, "K3 grafik olumsuz", tur="grafikli"))
S.append(q("K", ["iki panel"], "V04", "", "<b>Zeynep'in iki paneldeki okuma davranışları sırasıyla hangi anlam ilişkisini gösterir?</b>",
  ["Metin içi – metin dışı", "Metin dışı – metin içi", "Metin içi – metin içi", "Metin dışı – metin dışı"], "Satır/yaşantı.",
  {"B": "Ters.", "C": "Değil.", "D": "Değil."}, "K4 iki ilişki ayrımı"))
S.append(q("O", ["anlatı"], "V05", "\"Dedem çınarın altında otururken, 'Bu ağacı benim dedem dikmiş, gölgesinde üç kuşak büyüdü.' dedi. Damdaki leylekler her bahar yuvalarına dönüyordu.\"", "<b>Metne göre çınar ağacı hakkında hangisi kesin olarak söylenebilir?</b>",
  ["Anlatıcının dedesinin dedesi tarafından dikilmiştir.", "Leylekler bu ağaca yuva yapmıştır.", "Ağaç bu yıl kurumuştur.", "Ağacı anlatıcı dikmiştir."], "Benim dedem.",
  {"B": "Damda.", "C": "Yok.", "D": "Değil."}, "K5 kesin bilgi"))
S.append(q("Z", ["fırın"], "V06", "\"Sabahın ilk ışıklarıyla fırının önünde kuyruk oluşmuştu. Fırıncı küreğiyle sıcak ekmekleri tezgâha dizerken Emre, harçlığından biriktirdiği bozuk paraları uzattı.\"", "<b>Bu metinle ilgili hangisi metin dışı bir sorudur?</b>",
  ["Sen hiç sabah erkenden ekmek almaya gittin mi, neler hissettin?", "Fırının önünde ne zaman kuyruk oluşmuştu?", "Fırıncı ekmekleri neyle tezgâha diziyordu?", "Emre parayı nereden biriktirmişti?"], "Yaşantı.",
  {"B": "Metin içi.", "C": "Metin içi.", "D": "Metin içi."}, "K6 metin dışı soru seçme"))
S.append(q("K", ["pasta"], "V07", "", "<b>Grafiğe göre öğrencilerin en çok zorlandığı soru türü için en uygun çalışma önerisi hangisidir?</b>",
  ["Metindeki ipuçlarını birleştirerek açıkça yazılmayan anlamları bulma alıştırmaları yapmak", "Sözlükten kelime ezberlemek", "Grafik çizmeyi öğrenmek", "Metni hızlıca göz gezdirerek okumak"], "Çıkarım %45.",
  {"B": "%15.", "C": "%20.", "D": "Ters."}, "K7 grafik öneri", tur="grafikli"))
S.append(q("O", ["masal"], "V08", "\"Kurt, ağacın ardından ceylanı izliyordu. Daldaki serçe tehlikeyi görünce cıvıldayarak kanat çırptı. Ceylan başını kaldırdı ve bir sıçrayışta ormanın derinliklerinde kayboldu.\"", "<b>Metne göre ceylanın kurtulmasının nedeni hangisidir?</b>",
  ["Serçenin tehlikeyi fark edip onu uyarması", "Kurdun uyuyakalması", "Ceylanın kurdu önceden görmesi", "Avcıların gelmesi"], "Cıvıldama.",
  {"B": "Yok.", "C": "Serçe sayesinde.", "D": "Yok."}, "K8 neden-sonuç"))
S.append(q("Z", ["çizgi"], "V09", "", "<b>Grafiğe göre Defne'nin okuduğu sayfa sayısı hangi haftalar arasında azalmıştır?</b>",
  ["2. ve 3. haftalar", "1. ve 2. haftalar", "4. ve 5. haftalar", "5. ve 6. haftalar"], "55→50.",
  {"B": "Artış.", "C": "Artış.", "D": "Artış."}, "K9 çizgi azalış", tur="grafikli"))
S.append(q("K", ["kütüphane"], "V10", "\"Elif rafların arasında dolaşıp kapağı en eski görünen kitabı seçti. Masada not alan Ali ona 'Saat beşte kütüphane kapanıyor, acele et.' diye fısıldadı. Elif kol saatine baktı: beşe çeyrek vardı.\"\n\nI. Kütüphanenin kapanmasına on beş dakika vardır.\nII. Ali, Elif'ten önce kütüphaneye gelmiştir.\nIII. Elif eski görünümlü bir kitap seçmiştir.", "<b>Metne göre yargılardan hangileri kesinlikle doğrudur?</b>",
  ["I ve III", "Yalnız III", "I ve II", "I, II ve III"], "II belirtilmemiş.",
  {"B": "I de doğru.", "C": "II belirsiz.", "D": "II belirsiz."}, "K10 öncüllü kesinlik"))
S.append(q("O", ["mektup"], "V11", "\"Nine, yıllar önce göç eden oğlunun mektubunu okurken gözleri doldu. Masadaki fotoğrafa uzun uzun baktı.\"", "<b>Okurun bu metni kendi yaşantısıyla ilişkilendirmesine örnek olan düşünce hangisidir?</b>",
  ["\"Ben de yurt dışındaki teyzemi özlediğimde onun fotoğraflarına bakarım.\"", "\"Nine mektubu pencere kenarında okuyor.\"", "\"Mektubu ninenin oğlu yazmış.\"", "\"Masada bir fotoğraf var.\""], "Yaşantı.",
  {"B": "Metin içi.", "C": "Metin içi.", "D": "Metin içi."}, "K11 metin dışı ilişki"))
S.append(q("Z", ["sınav"], "V12", "", "<b>Görseldeki öğrencinin metne dayalı bir soruyu doğru cevaplamak için izlemesi gereken en uygun yol hangisidir?</b>",
  ["Soruyu dikkatle okuyup cevabın kanıtını metinde aramak", "Metni okumadan seçeneklere göre tahmin yürütmek", "Yalnızca metnin başlığına bakmak", "İlk seçeneği işaretlemek"], "Kanıt.",
  {"B": "Değil.", "C": "Eksik.", "D": "Değil."}, "K12 kanıta dayalı cevaplama"))
S.append(q("K", ["radyo"], "V14", "\"Radyodaki program, 1950'lerde bir köy okulunun nasıl kurulduğunu anlatıyordu. Dedem dinlerken 'Bizim okulumuz da tam böyleydi.' dedi; Defne ise programı not aldı.\"", "<b>Dedenin tepkisi hangi anlam ilişkisine örnektir?</b>",
  ["Metni kendi yaşantısıyla ilişkilendirme (metin dışı)", "Metinde açıkça yazanı bulma (metin içi)", "Kelimenin anlamını bağlamdan çıkarma", "Metnin başlığını belirleme"], "Yaşantı.",
  {"B": "Değil.", "C": "Değil.", "D": "Değil."}, "K13 dinleme-metin dışı"))
S.append(t("O", ["ana fikir"], "\"Okumak, yalnızca harfleri seslendirmek değildir. İyi bir okur, yazarın ne demek istediğini anlar, metni sorgular ve okuduklarını hayatıyla bağdaştırır.\"\n\n<b>Bu metnin ana düşüncesi hangisidir?</b>",
  ["Gerçek okuma; anlama, sorgulama ve hayatla ilişkilendirme becerisi ister.", "Harfleri doğru seslendirmek yeterlidir.", "Yazarlar okurları sorgulamalıdır.", "Okumak zaman kaybıdır."], "Ana fikir.",
  {"B": "Ters.", "C": "Değil.", "D": "Ters."}, "K14 ana düşünce"))
S.append(t("Z", ["olumsuz"], "\"Kaplumbağalar yüz yılı aşkın yaşayabilir. Kabukları onları düşmanlarından korur. Kara kaplumbağaları otla, deniz kaplumbağaları ise denizanası ve yosunla beslenir.\"\n\n<b>Bu metinde aşağıdaki soruların hangisinin cevabı <u>yoktur</u>?</b>",
  ["Kaplumbağalar kaç yumurta bırakır?", "Kaplumbağalar ne kadar yaşayabilir?", "Kabuk ne işe yarar?", "Deniz kaplumbağaları neyle beslenir?"], "Yumurta yok.",
  {"B": "Var.", "C": "Var.", "D": "Var."}, "K15 cevabı olmayan soru"))
S.append(t("K", ["başlık"], "\"Göçmen kuşlar, binlerce kilometrelik yolculuklarında yönlerini güneşe, yıldızlara ve Dünya'nın manyetik alanına göre bulur.\"\n\n<b>Bu metne en uygun başlık hangisidir?</b>",
  ["Kuşların Yön Bulma Yolları", "Yıldızların Gizemi", "Manyetik Alan Nedir?", "Kuşların Tüy Renkleri"], "Konu.",
  {"B": "Dar.", "C": "Dar.", "D": "İlgisiz."}, "K16 başlık"))
S.append(t("O", ["metinler arası"], "\"Okuduğum öyküde, ormanı yangından kurtarmak için gagasıyla su taşıyan küçük bir kuş vardı.\"\n\n<b>Bu öyküyü başka bir metinle ilişkilendiren düşünce hangisidir?</b>",
  ["\"Bu kuş, Damlaya damlaya göl olur atasözünü hatırlattı; küçük çabalar da değerlidir.\"", "\"Kuş gagasıyla su taşıyordu.\"", "\"Orman yanıyordu.\"", "\"Kuş küçüktü.\""], "Atasözü bağı.",
  {"B": "Metin içi.", "C": "Metin içi.", "D": "Metin içi."}, "K17 metinler arası"))
S.append(t("Z", ["yazar amacı"], "\"Her gün ortalama bir saatimizi sosyal medyada harcıyoruz. Bu sürenin yarısını kitap okumaya ayırsak, yılda en az on kitap bitirebiliriz.\"\n\n<b>Yazarın bu metni yazma amacı hangisidir?</b>",
  ["Okuru zamanını daha verimli kullanıp kitap okumaya yönlendirmek", "Sosyal medyanın tarihini anlatmak", "Bir kitabın özetini vermek", "Okuru sosyal medyayı daha çok kullanmaya teşvik etmek"], "Yönlendirme.",
  {"B": "Değil.", "C": "Değil.", "D": "Ters."}, "K18 yazarın amacı"))
S.append(t("K", ["sıra-düşünme"], "\"Can, bisikletiyle okula gidiyordu. Yolda patlayan lastiğini fark edince bisikletten indi. Yanındaki tamir çantasını açtı ve lastiği yamadı.\"\n\n<b>Bu metinden Can'la ilgili hangi çıkarım yapılabilir?</b>",
  ["Olası sorunlara karşı hazırlıklı davranan biridir.", "Bisiklete binmeyi bilmez.", "Okula hiç gitmemiştir.", "Tamir çantasını yolda bulmuştur."], "Çanta yanında.",
  {"B": "Ters.", "C": "Yok.", "D": "Yok."}, "K19 karakter çıkarımı"))
S.append(t("O", ["uzun şıklı"], "<b>Okuduğu bir metinle ilgili soruları cevaplayan öğrencinin en etkili yaklaşımı hangisidir?</b>",
  ["Önce soruları okuyup amacını belirler, metni dikkatle okuyarak cevapların kanıtını metinde işaretler; açıkça yazmayan bilgileri ipuçlarından çıkarır, metni kendi yaşantısı ve başka metinlerle ilişkilendirerek cevaplarını gerekçelendirir.", "Metni hiç okumadan soruları cevaplamaya başlar.", "Yalnızca metnin ilk cümlesini okuyup tüm soruları ona göre cevaplar.", "Cevapları metne değil, yalnızca kendi tahminine dayandırır."], "Tam süreç.",
  {"B": "Okumuyor.", "C": "Eksik.", "D": "Kanıtsız."}, "K20 strateji"))
O = []
O.append(om("K", "V13", [("a", "Okuma çemberinde okunan bir metin için iki metin içi soru yazınız.", "Uygun sorular", 6), ("b", "Aynı metin için iki metin dışı soru yazınız.", "Uygun sorular", 6)], "a ve b doğru: 12 puan.", "a 6; b 6."))
O.append(om("O", "V15", [("a", "Görseldeki iki okuma ortamını karşılaştırınız.", "Basılı/dijital", 6), ("b", "Kendi okuma alışkanlığınızla ilişkilendiriniz.", "Uygun", 6)], "a ve b doğru: 12 puan.", "a 6; b 6."))
O.append(om("O", "V06", [("a", "Görseli anlatan üç cümlelik bir metin yazınız.", "Uygun", 6), ("b", "Metniniz için bir metin içi ve bir metin dışı soru yazıp cevaplayınız.", "Uygun", 6)], "a ve b doğru: 12 puan.", "a 6; b 6."))
O.append(om("Z", "V09", [("a", "Defne'nin 6 haftada okuduğu toplam sayfa sayısını yazınız.", "440", 5), ("b", "Grafiğe dayanarak Defne'nin okuma alışkanlığı hakkında bir yorum yapınız.", "Genel artış", 6)], "a ve b doğru: 11 puan.", "a 5; b 6.", tur="grafik"))
O.append(M("Z", "metin", "\"Bir köyde yaşayan yaşlı bir adam, her sabah köy meydanındaki çeşmenin başına bir fidan dikermiş. Gençler ona, 'Bu fidanlar ağaç olduğunda sen olmayacaksın, neden uğraşıyorsun?' diye sorarmış. Adam gülümser, 'Ben de başkalarının diktiği ağaçların gölgesinde büyüdüm.' dermiş.\"\n\nBu metinle ilgili iki metin içi soru ve iki metin dışı soru yazıp cevaplayınız. Metin dışı sorulardan birinde metni kendi yaşantınızla ilişkilendiriniz.",
  [], "Ölçütlerin tamamı: 53 puan.", "İki metin içi soru-cevap (16); iki metin dışı soru-cevap (20); yaşantı bağlantısı (10); yazım (7).", "Metin yok.",
  puan=53, beklenen="Metin içi/dışı ayrımını doğru yapan soru-cevaplar.", cevap_mm=140))
bitir(8, K, MET, H, "T8_3_14", "Metinle ilgili sorular", S, O, kok)
