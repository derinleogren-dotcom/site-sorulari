"""T.D.5.2 · Dinlemede/izlemede strateji, yöntem ve teknik seçimlerini yönetebilme · Test 01 (20) + OYSS 01 (5)."""
import sys; sys.path.insert(0, "/mnt/project-files/ortaokul_turkce/_calisma/gen5")
from ortak5 import *
K = "T.D.5.2"; MET = "Dinlemede/izlemede strateji, yöntem ve teknik seçimlerini yönetebilme"
H = "2. Tema Atatürk'ü Tanımak · 7-8. hafta · dinleme/izleme stratejisi ve tekniği seçme"
GK = "/mnt/project-files/gorseller/turkce/5/T.D.5.2/"
ETIKETLI = {"V04": None, "V06": None}
TARIF = {
 "V01": "Konferans salonunda konuşmacı; Emre defterine anahtar kelimeleri kısa satırlarla not alıyor.",
 "V02": "Sınıfta misafir itfaiyeci yangın güvenliğini anlatıyor; Defne parmak kaldırmış, başında soru işareti.",
 "V03": "Tablette deney videosu durdurulmuş, geri sarma oku; Can'ın masasında aynı deney malzemeleri.",
 "V04": "İki panel: 1 Ali konuşan Zeynep'e dönük, göz teması kuruyor, başını sallıyor; 2 Ali telefonuna bakıyor, Zeynep konuşuyor.",
 "V05": "Projeksiyonda belgesel; Elif kavram haritası dolduruyor, ortası dolu, dalları boş.",
 "V06": "Dört simge: 1 kalem-defter, 2 soru işareti, 3 geri sarma oku, 4 göz.",
 "G01": "Sütun grafik: 5-B sınıfının belgesel izlerken kullandığı teknik: not alma 10, soru sorma 6, tekrar izleme 5, kavram haritası 3.",
}
kok, SET, V, W = kur(5, K, TARIF, ETIKETLI)
bar(GK + "T5_D2_G01.png", ["Not alma", "Soru sorma", "Tekrar izleme", "Kavram haritası"], [10, 6, 5, 3], "5-B sınıfının belgesel izlerken kullandığı teknik", 12, "Öğrenci sayısı")
R = "Resmi inceleyiniz.\n\n"; RR = "Resimleri inceleyiniz.\n\n"
G1 = "5-B sınıfındaki 24 öğrenciye bir belgesel izlerken en çok hangi tekniği kullandıkları soruldu. Sonuçlar grafikte verilmiştir."
S = []
S.append(Q("K", ["görselli", "metin", "teknik"], "resim", R + "<b>Emre'nin dinlerken kullandığı teknik hangisidir?</b>",
  ["Not alarak dinleme", "Soru sorarak dinleme", "Durdurup tekrar izleme", "Göz teması kurarak sohbet etme"], "A", "Dinleyicinin davranışı, kullandığı tekniği gösterir.", "Emre deftere anahtar kelimeleri yazıyor.", "Doğru cevap A'dır.",
  {"B": "Grafik okuma hatası: Emre soru sormuyor.", "C": "Doğru ama ilgisiz: konferans canlıdır, durdurulamaz.", "D": "Grafik okuma hatası: Emre deftere bakıyor."}, beceri="teknik belirleme", mantik="K2 belirleme", **V("V01")))
S.append(Q("O", ["görselli", "metin", "katkı"], "resim", R + "<b>Emre'nin kullandığı tekniğin ona sağlayacağı en önemli yarar hangisidir?</b>",
  ["Konuşmadaki önemli bilgileri sonradan hatırlayabilmesi", "Konuşmacıyla tartışabilmesi", "Konuşmayı daha kısa sürede bitirmesi", "Konuşmacının sesini daha yüksek duyması"], "A", "Not almak, dinlenen bilgilerin akılda kalmasını sağlar.", "Anahtar kelimeler, konuşmanın önemli noktalarını hatırlatır.", "Doğru cevap A'dır.",
  {"B": "Doğru ama ilgisiz: not almanın amacı tartışma değildir.", "C": "Ters ilişki: konuşmanın süresi değişmez.", "D": "Doğru ama ilgisiz: ses düzeyiyle ilgisi yoktur."}, beceri="tekniğin yararı", mantik="K4b katkı", **V("V01")))
S.append(Q("K", ["görselli", "metin", "amaç"], "resim", R + "<b>Defne'nin bu davranışının amacı en çok hangisidir?</b>",
  ["Anlamadığı ya da merak ettiği bir noktayı konuşmacıya sorarak öğrenmek", "Konuşmayı bitirip sınıftan çıkmak", "Arkadaşlarının dikkatini dağıtmak", "Konuşmacının yerine konuyu anlatmak"], "A", "Soru sorarak dinleme, etkileşimli ortamlarda anlamayı derinleştirir.", "Defne parmak kaldırmış, başında soru işareti vardır.", "Doğru cevap A'dır.",
  {"B": "Ters ilişki: dinlemeyi sürdürmek istiyor.", "C": "Ters ilişki: amacı öğrenmektir.", "D": "Karıştırılan kavram: soru sormak, anlatmak değildir."}, beceri="soru sorarak dinleme", mantik="K4c amaç", **V("V02")))
S.append(Q("O", ["görselli", "metin", "çıkarım"], "resim", R + "<b>Can'ın videoyu durdurup geri sarmasının nedeni en çok hangisi olabilir?</b>",
  ["Deneyin adımlarını kaçırmadan kendi malzemeleriyle uygulamak", "Videonun sonunu daha önce görmek", "Tabletin şarjını korumak", "Videodaki sesi kapatmak"], "A", "Kayıtlı içeriklerde durdurup tekrar izleme, ayrıntıları kaçırmamayı sağlar.", "Can'ın masasında videodakiyle aynı deney malzemeleri vardır.", "Doğru cevap A'dır.",
  {"B": "Ters ilişki: geri sarıyor.", "C": "Doğru ama ilgisiz: amaç şarj değildir.", "D": "Doğru ama ilgisiz: sesle ilgisi yoktur."}, beceri="durdur-tekrar izle", mantik="K4 çıkarım", **V("V03")))
S.append(Q("O", ["görselli", "metin", "olumsuz"], "resim", R + "<b>Can'ın kullandığı teknik aşağıdaki durumların hangisinde <u>kullanılamaz</u>?</b>",
  ["Okul salonundaki canlı bir söyleşiyi dinlerken", "İnternetten indirilmiş bir yemek tarifi videosunu izlerken", "Tablete kaydedilmiş bir belgeseli izlerken", "Telefondaki bir sesli kitabı dinlerken"], "A", "Durdurup tekrar izleme yalnızca kayıtlı içeriklerde uygulanabilir.", "Canlı söyleşi kayıtlı değildir; geri sarılamaz.", "Doğru cevap A'dır.",
  {"B": "Ters ilişki: kayıtlıdır.", "C": "Ters ilişki: kayıtlıdır.", "D": "Ters ilişki: kayıtlıdır."}, beceri="tekniğin sınırı", mantik="K3 olumsuz", **V("V03")))
S.append(Q("K", ["görselli", "metin", "karşılaştırma"], "resim", RR + "<b>Resimlere göre Ali'nin dinleme davranışıyla ilgili hangisi doğrudur?</b>",
  ["Birinci resimde etkin dinleme yapmakta, ikinci resimde dinlememektedir.", "İki resimde de etkin dinleme yapmaktadır.", "Birinci resimde dinlememekte, ikinci resimde etkin dinleme yapmaktadır.", "İki resimde de not alarak dinlemektedir."], "A", "Etkin dinlemede göz teması kurulur, konuşmacıya ilgi gösterilir.", "1'de Ali Zeynep'e bakıyor ve başını sallıyor; 2'de telefona bakıyor.", "Doğru cevap A'dır.",
  {"B": "Grafik okuma hatası: 2'de telefona bakıyor.", "C": "Ters ilişki: durumlar yer değiştirilmiştir.", "D": "Grafik okuma hatası: not yoktur."}, beceri="etkin dinleme", mantik="K7c karşılaştırma", **V("V04")))
S.append(Q("O", ["görselli", "metin", "tedbir"], "resim", RR + "<b>İkinci resimdeki Ali'ye yapılabilecek en uygun öneri hangisidir?</b>",
  ["\"Telefonunu bırakıp Zeynep'e dön, göz teması kurarak onu dinle.\"", "\"Zeynep'e telefonundaki videoyu göster.\"", "\"Zeynep konuşurken onun sözünü kes.\"", "\"Telefonundan Zeynep'e mesaj yaz.\""], "A", "Dinlemeyi engelleyen davranış bırakılıp etkin dinleme tekniği uygulanır.", "Telefona bakmak dikkati dağıtır; göz teması etkin dinlemenin parçasıdır.", "Doğru cevap A'dır.",
  {"B": "Ters ilişki: dikkat yine dağılır.", "C": "Ters ilişki: kaba bir davranıştır.", "D": "Ters ilişki: dinlemeyi engeller."}, beceri="etkin dinleme önerisi", mantik="K7 tedbir", **V("V04")))
S.append(Q("K", ["görselli", "metin", "grafik düzenleyici"], "resim", R + "<b>Elif'in belgeseli izlerken kullandığı yöntem hangisidir?</b>",
  ["Duyduklarını kavram haritası gibi bir grafik düzenleyiciye yerleştirmek", "Belgeseli sessize alıp izlemek", "Belgeseli izlemeden özetini yazmak", "Belgeseldeki konuşmacıya soru sormak"], "A", "Grafik düzenleyiciler, dinlenen bilgileri düzenlemeye yardım eder.", "Elif'in önünde ortası dolu, dalları boş bir kavram haritası var.", "Doğru cevap A'dır.",
  {"B": "Doğru ama ilgisiz: sesle ilgisi yoktur.", "C": "Ters ilişki: izliyor.", "D": "Karıştırılan kavram: belgeselde soru sorulamaz."}, beceri="grafik düzenleyici", mantik="K12b şema okuma", **V("V05")))
S.append(Q("O", ["görselli", "metin", "uygulama"], "resim", R + "Elif'in izlediği belgeselin konusu \"Arılar\"dır ve kavram haritasının ortasına bu sözcüğü yazmıştır.\n\n<b>Elif boş dallara en uygun olarak hangilerini yazmalıdır?</b>",
  ["Belgeselde arılarla ilgili duyduğu temel bilgileri: yaşadıkları yer, beslenmeleri, bal yapmaları", "Belgeselin kaç dakika sürdüğünü", "Belgeseli kimlerle izlediğini", "Belgeselden sonra ne yapacağını"], "A", "Kavram haritasının dalları, ana konuya bağlı temel bilgileri taşır.", "Ana kavram \"Arılar\" olduğuna göre dallar arılarla ilgili bilgilerdir.", "Doğru cevap A'dır.",
  {"B": "Doğru ama ilgisiz: içerik bilgisi değildir.", "C": "Doğru ama ilgisiz: içerik bilgisi değildir.", "D": "Doğru ama ilgisiz: içerik bilgisi değildir."}, beceri="grafik düzenleyici", mantik="K7b uygulama", **V("V05")))
S.append(Q("Z", ["görselli", "metin", "eşleştirme"], "resim", R + "I. Kayıtlı bir deney videosundaki adımı kaçırmak\nII. Sınıfa gelen bir yazara merak ettiğini öğrenmek\nIII. Arkadaşına onu dinlediğini hissettirmek\n\n<b>Durumlarla resimdeki simgelerin doğru eşleştirilmesi hangisidir?</b>",
  ["I: 3 · II: 2 · III: 4", "I: 1 · II: 2 · III: 4", "I: 3 · II: 4 · III: 2", "I: 2 · II: 3 · III: 1"], "A", "Her durum, ona uygun teknikle eşleştirilir.", "Kaçırılan adım: geri sarma (3); yazara sorma: soru işareti (2); dinlediğini hissettirme: göz (4).", "Doğru cevap A'dır.",
  {"B": "Karıştırılan kavram: I'de geri sarma gerekir.", "C": "Karıştırılan kavram: II ile III karışmıştır.", "D": "Karıştırılan kavram: hepsi karışmıştır."}, beceri="durum-teknik eşleştirme", mantik="Tip3k eşleştirme", sabit_sira=True, **V("V06")))
S.append(Q("K", ["görselli", "metin", "durum"], "resim", R + "Ayşe, radyodaki canlı bir programda konuşmacının sıraladığı tarihleri unutmak istemiyor.\n\n<b>Ayşe'nin kullanması gereken tekniğin simgesi hangisidir?</b>",
  ["1 numaralı simge", "2 numaralı simge", "3 numaralı simge", "4 numaralı simge"], "A", "Bilgiyi unutmamak için not alınır.", "Canlı radyo geri sarılamaz; tarihleri kaydetmek için kalem-defter (1) gerekir.", "Doğru cevap A'dır.",
  {"B": "Karıştırılan kavram: radyoda soru sorulmaz.", "C": "Karıştırılan kavram: canlı yayın geri sarılamaz.", "D": "Karıştırılan kavram: göz teması bilgiyi kaydetmez."}, beceri="duruma göre teknik", mantik="K8 durum", sabit_sira=True, **V("V06")))
S.append(Q("K", ["grafikli", "metin", "veri"], "grafik", G1 + "\n\n<b>Grafiğe göre en az kullanılan teknik hangisidir?</b>",
  ["Kavram haritası", "Not alma", "Soru sorma", "Tekrar izleme"], "A", "En kısa sütun en az kullanılanı gösterir.", "Kavram haritası 3 ile en kısadır.", "Doğru cevap A'dır.",
  {"B": "Grafik okuma hatası: en çok kullanılandır.", "C": "Grafik okuma hatası: 6'dır.", "D": "Grafik okuma hatası: 5'tir."}, beceri="grafik okuma", mantik="K12 grafik", **V("G01")))
S.append(Q("O", ["grafikli", "metin", "hesap"], "grafik", G1 + "\n\n<b>Not almayı seçen öğrenci sayısı, soru sormayı ve tekrar izlemeyi seçenlerin toplamından kaç azdır?</b>",
  ["1", "2", "4", "11"], "A", "Önce toplam bulunur, sonra fark alınır.", "6 + 5 = 11; 11 − 10 = 1", "Doğru cevap A'dır.",
  {"B": "Eksik adım: işlem hatası.", "C": "Karıştırılan kavram: not alma-soru sorma farkıdır.", "D": "Eksik adım: yalnızca toplam bulunmuştur."}, beceri="grafik hesap", mantik="K15 hesap", **V("G01")))
S.append(Q("Z", ["grafikli", "metin", "öncüllü"], "grafik", G1 + "\n\nI. Öğrencilerin yarısından azı not alarak izlemiştir.\nII. Soru sormayı seçenler, kavram haritasını seçenlerin iki katıdır.\nIII. Tekrar izlemeyi seçenler, öğrencilerin dörtte birinden fazladır.\n\n<b>Hangileri grafikle desteklenir?</b>",
  ["I ve II", "Yalnız I", "II ve III", "I, II ve III"], "A", "Yargılar grafik değerleriyle sınanır.", "10 < 12 (I doğru). 6 = 2 × 3 (II doğru). 24'ün dörtte biri 6'dır; 5 bundan azdır (III yanlış).", "Doğru olanlar I ve II'dir.",
  {"B": "Eksik adım: II de doğrudur.", "C": "Aşırı genelleme: III yanlıştır.", "D": "Aşırı genelleme: III yanlıştır."}, beceri="grafik yorumu", mantik="K1 öncüllü", sabit_sira=True, **V("G01")))
S.append(Q("Z", ["metin", "bağlam", "uzun şıklı"], "metin", "Zeynep, internetten kaydettiği bir kek tarifi videosunu izleyip keki annesiyle birlikte yapmak istiyor. Videoda malzemeler çok hızlı sayılıyor.\n\n<b>Zeynep'in videoyu izlerken izleyeceği en uygun yol hangisidir?</b>",
  ["Malzemelerin sayıldığı yerde videoyu durdurup malzemeleri not almak, emin olamadığı adımları geri sarıp tekrar izlemek", "Videoyu bir kez hızlıca izleyip hatırladıklarıyla keki yapmaya başlamak", "Videoyu sesi kapalı izleyip yalnızca görüntülerden malzemeleri tahmin etmek", "Videodaki aşçıya soru sorup cevabını beklemek"], "A", "Kayıtlı içerikte durdurma, not alma ve tekrar izleme birlikte kullanılabilir.", "Malzemeler hızlı sayıldığı için durdurup not almak, kaçırılan yeri tekrar izlemek gerekir.", "Doğru cevap A'dır.",
  {"B": "Eksik adım: hızlı sayılan malzemeler kaçırılır.", "C": "Eksik adım: malzeme miktarları duyulmadan bilinemez.", "D": "Karıştırılan kavram: kayıtlı videoya soru sorulamaz."}, beceri="teknik birleştirme", mantik="K5b gerekçe"))
S.append(Q("O", ["metin", "olumsuz", "yanlış seçim"], "metin", "Dört öğrencinin dinleme/izleme sırasında yaptıkları şöyledir:\n\nEge: Kayıtlı belgeselde anlamadığı yeri geri sarıp tekrar izledi.\nNil: Söyleşide konuşmacıya merak ettiği soruyu sordu.\nKerem: Söyleşide konuşmacının her sözcüğünü deftere yazmaya çalıştı, konuşmanın büyük bölümünü kaçırdı.\nAda: Arkadaşını dinlerken ona dönüp göz teması kurdu.\n\n<b>Hangi öğrencinin tekniği uygulama biçimi <u>yanlıştır</u>?</b>",
  ["Kerem", "Ege", "Nil", "Ada"], "A", "Not alırken her sözcük değil, anahtar kelimeler yazılır.", "Kerem her sözcüğü yazmaya çalıştığı için dinlemeyi kaçırmıştır.", "Doğru cevap A'dır.",
  {"B": "Ters ilişki: doğru uygulamıştır.", "C": "Ters ilişki: doğru uygulamıştır.", "D": "Ters ilişki: doğru uygulamıştır."}, beceri="yanlış uygulama", mantik="K3b yanlış seçim", baglam=False))
S.append(Q("O", ["metin", "sıralama", "süreç"], "metin", "Bora, bir belgesel izlerken kullanacağı tekniği şu adımlarla seçecek; adımlar karışık verilmiştir:\n1. Seçtiği tekniği belgeseli izlerken uygular.\n2. Belgeseli ne amaçla izleyeceğini belirler.\n3. Teknik işe yaramazsa başka bir teknik dener.\n4. Amacına uygun tekniği seçer.\n\n<b>Doğru sıralama hangisidir?</b>",
  ["2 - 4 - 1 - 3", "4 - 2 - 1 - 3", "2 - 1 - 4 - 3", "2 - 4 - 3 - 1"], "A", "Amaç, seçim, uygulama ve gerekirse değiştirme sırası izlenir.", "Amaç (2), seçim (4), uygulama (1), değiştirme (3).", "Doğru cevap A'dır.",
  {"B": "Eksik adım: önce amaç belirlenir.", "C": "Eksik adım: uygulamadan önce seçilir.", "D": "Ters ilişki: değiştirme uygulamadan sonra olur."}, beceri="seçim süreci", mantik="K14 sıralama", baglam=False))
S.append(Q("K", ["metin", "düzeltme", "yanlış düşünce"], "metin", "Deniz şöyle diyor: \"Not alırken konuşmacının söylediği her şeyi kelimesi kelimesine yazarım.\"\n\n<b>Deniz'in düşüncesi hangi biçimde düzeltilirse doğru olur?</b>",
  ["\"Not alırken önemli bilgileri ve anahtar kelimeleri kısaca yazarım.\"", "\"Not alırken hiçbir şey yazmam, yalnızca dinlerim.\"", "\"Not alırken yalnızca konuşmacının adını yazarım.\"", "\"Not alırken konuşmayı durdururum.\""], "A", "Not alma, anahtar kelimeleri kısaca kaydetmektir.", "Her sözcüğü yazmak dinlemeyi engeller.", "Doğru cevap A'dır.",
  {"B": "Ters ilişki: not almak değildir.", "C": "Eksik adım: içerik kaydedilmez.", "D": "Karıştırılan kavram: canlı konuşma durdurulamaz."}, beceri="not alma", mantik="Tip3d düzeltme", baglam=False))
S.append(Q("K", ["metin", "sonuç", "tahmin"], "metin", "Barış, öğretmeninin sınıfta izlettiği belgesel boyunca sırasının altında telefonuyla oyun oynadı.\n\n<b>Bu davranışın en olası sonucu hangisidir?</b>",
  ["Belgeseldeki önemli bilgileri kaçırması", "Belgeseli herkesten iyi anlaması", "Belgeselde not alması", "Belgeseli tekrar izlemeden özetleyebilmesi"], "A", "Dikkati dağıtan davranışlar dinlemeyi/izlemeyi engeller.", "Barış'ın dikkati telefondadır.", "Doğru cevap A'dır.",
  {"B": "Ters ilişki: dikkati dağılmıştır.", "C": "Ters ilişki: not almamıştır.", "D": "Ters ilişki: izlememiştir."}, beceri="sonuç tahmini", mantik="K13 sonuç", baglam=False))
S.append(Q("O", ["metin", "öncüllü", "kural"], "metin", "I. Kayıtlı bir video izlenirken durdurup tekrar izleme tekniği kullanılabilir.\nII. Kayıtlı bir videodaki konuşmacıya soru sorulup hemen cevap alınabilir.\nIII. Not alırken anahtar kelimeler kısaca yazılır.\n\n<b>Hangileri doğrudur?</b>",
  ["I ve III", "Yalnız I", "I ve II", "II ve III"], "A", "Teknikler, materyalin özelliğine uygun seçilir.", "Kayıtlı video durdurulabilir (I). Kayıtlı videoya soru sorulamaz (II yanlış). Not alırken anahtar kelimeler yazılır (III).", "Doğru olanlar I ve III'tür.",
  {"B": "Eksik adım: III de doğrudur.", "C": "Karıştırılan kavram: II yanlıştır.", "D": "Karıştırılan kavram: II yanlıştır."}, beceri="teknik bilgisi", mantik="K1b öncüllü", sabit_sira=True, baglam=False))

O = []
O.append(M("K", "resim", RR + "Resimlerde Ali'nin Zeynep'i dinlediği iki durum görülmektedir.",
  [("a", "Hangi resimde etkin dinleme yapıldığını ve bunu gösteren iki davranışı yazınız.", "Birinci resim; göz teması kurmak, başını sallamak", 6),
   ("b", "İkinci resimdeki Ali'ye iki öneri yazınız.", "Telefonu bırakmak; Zeynep'e dönüp göz teması kurmak; anlamadığını sormak (herhangi ikisi)", 6)],
  "a ve b doğru: 12 puan.", "a'da resim 2, her davranış 2; b'de her öneri 3 puan.", "Etkin dinleme belirlenememiş.", **W("V04")))
O.append(M("O", "resim", R + "Can, tabletteki deney videosunu durdurup geri sarıyor.",
  [("a", "Can'ın kullandığı tekniği ve bu tekniği neden kullandığını yazınız.", "Durdurup tekrar izleme; deneyin adımlarını kaçırmadan uygulamak için.", 6),
   ("b", "Bu tekniğin kullanılamayacağı bir durum yazıp nedenini açıklayınız.", "Canlı söyleşi/canlı yayın; kayıtlı olmadığı için geri sarılamaz.", 6)],
  "a ve b doğru: 12 puan.", "a'da teknik 3, neden 3; b'de durum 3, neden 3 puan.", "Teknik belirlenememiş.", **W("V03")))
O.append(M("O", "grafik", G1,
  [("a", "En çok ve en az kullanılan tekniği sayılarıyla yazınız.", "En çok: not alma (10) · En az: kavram haritası (3)", 6),
   ("b", "Belgesel izlerken kavram haritası kullanmanın bir yararını yazınız.", "Bilgileri düzenli görmeyi, ana konuyla ilişkilerini kurmayı sağlar.", 6)],
  "a ve b doğru: 12 puan.", "a'da her bilgi 3; b 6 puan.", "Grafik okunamamış.", **W("G01")))
O.append(M("Z", "resim", R + "Resimde dört teknik simgesi vardır: 1 kalem-defter, 2 soru işareti, 3 geri sarma oku, 4 göz.",
  [("a", "Her simgenin hangi tekniği gösterdiğini yazınız.", "1 not alma · 2 soru sorma · 3 tekrar izleme · 4 göz teması (etkin dinleme)", 5),
   ("b", "Okulunuza gelen bir yazarın söyleşisinde bu tekniklerden hangi ikisini kullanacağınızı gerekçesiyle yazınız.", "Örnek: Not alma (önemli bilgileri unutmamak için) ve soru sorma (merak ettiklerimi öğrenmek için).", 6)],
  "a ve b doğru: 11 puan.", "a'da 4 simge 5; b'de her teknik ve gerekçesi 3 puan.", "Simgeler tanınamamış.", **W("V06")))
O.append(M("Z", "metin", "Okulunuzda bir bilim insanının \"Uzay yolculuğu\" konulu söyleşisi yapılacak ve ardından kayıtlı bir belgesel izleyeceksiniz. Bu iki etkinlikte hangi dinleme/izleme tekniklerini kullanacağınızı anlatan, en az 8 cümlelik bir yazı yazınız. Yazınızda her etkinlik için amacınızı, seçtiğiniz teknikleri ve gerekçelerini, bir tekniğin söyleşide kullanılıp belgeselde kullanılamamasının ya da tersinin nedenini ve seçtiğiniz teknik işe yaramazsa ne yapacağınızı belirtiniz. Yazınıza bir başlık koyunuz.",
  [], "Ölçütlerin tamamı: 53 puan.", "Başlık 3; her etkinlik için amaç 4+4; söyleşi teknikleri ve gerekçeleri 10; belgesel teknikleri ve gerekçeleri 10; etkileşimli/kayıtlı farkı 8; değiştirme planı 6; en az 8 cümle 4; yazım-noktalama 4.", "Yazı yazılmamış.",
  puan=53, beklenen="Söyleşide not alma, soru sorma, göz teması; belgeselde durdurup tekrar izleme, kavram haritası gibi teknikleri amaçlarıyla seçip gerekçelendiren; söyleşide geri sarılamayacağını, kayıtlı belgeselde soru sorulamayacağını belirten; teknik işe yaramazsa değiştireceğini söyleyen, başlıklı, en az 8 cümlelik yazı.", cevap_mm=130))

bitir(5, K, MET, H, "T5_D2", "Dinleme/İzleme Stratejisi ve Tekniği", S, O, kok)
