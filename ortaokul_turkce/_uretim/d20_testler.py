"""T.D.5.20 · Dinleme/izleme sürecini değerlendirebilme · Test 01 (20) + OYSS 01 (5)."""
import sys; sys.path.insert(0, "/mnt/project-files/ortaokul_turkce/_calisma/gen5")
from ortak5 import *
K = "T.D.5.20"; MET = "Dinleme/izleme sürecini değerlendirebilme"
H = "3. Tema Duygularımı Tanıyorum · 13-15. hafta · dinleme/izleme sürecini değerlendirme"
GK = "/mnt/project-files/gorseller/turkce/5/T.D.5.20/"
ETIKETLI = {"V02": None}
TARIF = {
 "V01": "Öz değerlendirme formu: dört satır simge (kulak, kalem, soru işareti, saat); her satırda gülen, düz, üzgün yüz; seçilenler: kulak gülen, kalem gülen, soru işareti üzgün, saat düz.",
 "V02": "İki panel: 1 Elif video izlerken masada defter, ekranın üstünde onay; 2 Can video açıkken telefonuna bakıyor, ekranın üstünde çarpı.",
 "V03": "Kütüphanede Zeynep kulaklıkla tablette belgesel izliyor; önünde maddeler yazılı defter.",
 "V04": "Çizgi grafik: 6 hafta boyunca dinleme etkinliklerinde doğru cevap sayısı (10 üzerinden): 4, 5, 5, 7, 8, 9.",
 "V05": "Mantar pano: üç yapışkan not (kulak, saat, kalem); altlarında kutular: ilk ikisi onaylı, kalem boş.",
 "G01": "",
}
kok, SET, V, W = kur(5, K, TARIF, ETIKETLI)
R = "Resmi inceleyiniz.\n\n"; RR = "Resimleri inceleyiniz.\n\n"
F = "Resim, Ece'nin bir belgeseli izledikten sonra doldurduğu öz değerlendirme formudur. Simgeler sırasıyla \"dikkatle dinledim\", \"not aldım\", \"anlamadığımı sordum\" ve \"sonuna kadar izledim\" ölçütlerini; gülen yüz \"iyi\", düz yüz \"orta\", üzgün yüz \"geliştirmeliyim\" anlamına gelir.\n\n"
GR = "Grafik, Arda'nın altı hafta boyunca dinleme etkinliklerinden sonra cevapladığı 10 sorudaki doğru cevap sayısını göstermektedir.\n\n"
P = "Resim, Kerem'in sınıftaki dinleme hedefleri panosudur. Notlar sırasıyla \"dikkatle dinlemek\", \"sonuna kadar dinlemek\" ve \"dinlerken not almak\" hedeflerini gösterir; onaylı kutular ulaşılan hedeflerdir.\n\n"
S = []
S.append(Q("K", ["görselli", "metin", "güçlü yön"], "resim", F + "<b>Forma göre Ece'nin dinleme/izleme sürecindeki güçlü yönleri hangileridir?</b>",
  ["Dikkatle dinlemek ve not almak", "Soru sormak ve sonuna kadar izlemek", "Not almak ve soru sormak", "Dikkatle dinlemek ve soru sormak"], "A", "Gülen yüzle işaretlenen ölçütler güçlü yönlerdir.", "Kulak ve kalem satırlarında gülen yüz seçilmiştir.", "Doğru cevap A'dır.",
  {"B": "Grafik okuma hatası: bu satırlarda üzgün ve düz yüz vardır.", "C": "Grafik okuma hatası: soru satırında üzgün yüz vardır.", "D": "Grafik okuma hatası: soru satırında üzgün yüz vardır."}, beceri="güçlü yön", mantik="K2 belirleme", **V("V01")))
S.append(Q("O", ["görselli", "metin", "gelişmeye açık"], "resim", F + "<b>Ece'nin en çok geliştirmesi gereken yönü hangisidir?</b>",
  ["Anlamadığı yerleri sormak", "Dikkatle dinlemek", "Not almak", "Sonuna kadar izlemek"], "A", "Üzgün yüzle işaretlenen ölçüt, en çok geliştirilmesi gereken yöndür.", "Soru işareti satırında üzgün yüz seçilmiştir.", "Doğru cevap A'dır.",
  {"B": "Ters ilişki: güçlü yönüdür.", "C": "Ters ilişki: güçlü yönüdür.", "D": "Eksik adım: orta düzeydedir, en zayıf değildir."}, beceri="gelişmeye açık yön", mantik="K8 gelişmeye açık", **V("V01")))
S.append(Q("K", ["görselli", "metin", "tedbir"], "resim", F + "<b>Ece'nin en zayıf yönü için alabileceği en uygun tedbir hangisidir?</b>",
  ["İzlerken anlamadığı yerleri not edip izleme bitince öğretmenine ya da arkadaşlarına sormak", "Not almayı bırakıp yalnızca izlemek", "Belgeselleri yarıda bırakmak", "Formu bir daha doldurmamak"], "A", "Tedbir, gelişmeye açık yöne yönelik olmalıdır.", "Zayıf yön soru sormaktır; anlamadığını not edip sormak bunu geliştirir.", "Doğru cevap A'dır.",
  {"B": "Ters ilişki: güçlü yönünü bırakır.", "C": "Ters ilişki: yeni bir sorun yaratır.", "D": "Ters ilişki: değerlendirmeyi bırakır."}, beceri="tedbir", mantik="K7 tedbir", **V("V01")))
S.append(Q("O", ["görselli", "metin", "karşılaştırma"], "resim", RR + "<b>Resimlere göre Elif ile Can'ın izleme süreciyle ilgili hangisi söylenebilir?</b>",
  ["Elif dikkatini videoya verip not alırken Can'ın dikkati telefonla dağılmıştır.", "İkisi de videoyu dikkatle izlemektedir.", "Can not alırken Elif telefonuna bakmaktadır.", "İkisi de videoyu izlemeyi bırakmıştır."], "A", "İzleme davranışları karşılaştırılarak süreç değerlendirilir.", "1'de defter ve onay, 2'de telefon ve çarpı vardır.", "Doğru cevap A'dır.",
  {"B": "Grafik okuma hatası: Can telefona bakıyor.", "C": "Ters ilişki: durumlar yer değiştirilmiştir.", "D": "Grafik okuma hatası: Elif izliyor."}, beceri="süreç karşılaştırma", mantik="K7c karşılaştırma", **V("V02")))
S.append(Q("K", ["görselli", "metin", "sonuç"], "resim", RR + "<b>Can'ın 2 numaralı resimdeki izleme biçiminin en olası sonucu hangisidir?</b>",
  ["Videodaki önemli bilgileri kaçırıp sonra hatırlayamaması", "Videoyu herkesten iyi anlaması", "Videodan sonra ayrıntılı bir özet yazması", "Videodaki bütün soruları doğru cevaplaması"], "A", "Dikkat dağınıklığı, dinleme/izlemenin verimini düşürür.", "Can ekrana değil telefona bakmaktadır.", "Doğru cevap A'dır.",
  {"B": "Ters ilişki: dikkati dağınıktır.", "C": "Ters ilişki: not almamıştır.", "D": "Ters ilişki: dikkati dağınıktır."}, beceri="sürecin sonucu", mantik="K13 sonuç", **V("V02")))
S.append(Q("O", ["görselli", "metin", "çıkarım"], "resim", R + "<b>Resme göre Zeynep'in izleme sürecinde uyguladığı doğru davranışlar hangileridir?</b>",
  ["Kulaklık takarak dikkatini toplaması ve izlerken not alması", "Belgeseli yarıda bırakıp kitap okuması", "Arkadaşlarıyla konuşarak izlemesi", "Ekrana bakmadan yalnızca müzik dinlemesi"], "A", "Etkili izleme davranışları görüntüdeki ipuçlarından belirlenir.", "Zeynep kulaklıklıdır; önündeki defterde maddeler vardır.", "Doğru cevap A'dır.",
  {"B": "Grafik okuma hatası: izlemeye devam ediyor.", "C": "Grafik okuma hatası: yalnızdır.", "D": "Grafik okuma hatası: ekrana bakıyor."}, beceri="etkili davranış", mantik="K4 çıkarım", **V("V03")))
S.append(Q("K", ["görselli", "metin", "olumsuz"], "resim", R + "<b>Aşağıdakilerden hangisi Zeynep'in etkili izlediğini gösteren bir kanıt <u>değildir</u>?</b>",
  ["Kütüphane raflarındaki kitapların renkli olması", "Kulaklık takmış olması", "Defterine maddeler yazmış olması", "Gözünü ekrana dikmiş olması"], "A", "Değerlendirmede süreçle ilgili kanıtlar kullanılır.", "Kitapların rengi Zeynep'in izleme davranışıyla ilgili değildir.", "Doğru cevap A'dır.",
  {"B": "Ters ilişki: dikkati gösterir.", "C": "Ters ilişki: not almayı gösterir.", "D": "Ters ilişki: dikkati gösterir."}, beceri="kanıt seçme", mantik="K3 olumsuz", **V("V03")))
S.append(Q("K", ["grafikli", "metin", "eğilim"], "grafik", GR + "<b>Grafiğe göre Arda'nın dinleme başarısıyla ilgili hangisi söylenebilir?</b>",
  ["Altı hafta boyunca genel olarak artmıştır.", "Her hafta azalmıştır.", "Hiç değişmemiştir.", "Önce artmış, sonra sürekli azalmıştır."], "A", "Çizgi grafikte genel eğilim baştan sona değerlendirilir.", "Doğru sayısı 4'ten 9'a çıkmıştır.", "Doğru cevap A'dır.",
  {"B": "Ters ilişki: artmıştır.", "C": "Grafik okuma hatası: değişmiştir.", "D": "Grafik okuma hatası: azalma yoktur."}, beceri="genel eğilim", mantik="K12 grafik", **V("V04")))
S.append(Q("O", ["grafikli", "metin", "zaman"], "grafik", GR + "<b>Arda'nın doğru cevap sayısı hangi iki hafta arasında değişmemiştir?</b>",
  ["2. ve 3. haftalar", "1. ve 2. haftalar", "4. ve 5. haftalar", "5. ve 6. haftalar"], "A", "Çizginin yatay olduğu bölüm değişmeyen değeri gösterir.", "2. ve 3. haftada doğru sayısı 5'tir.", "Doğru cevap A'dır.",
  {"B": "Grafik okuma hatası: 4'ten 5'e çıkmıştır.", "C": "Grafik okuma hatası: 7'den 8'e çıkmıştır.", "D": "Grafik okuma hatası: 8'den 9'a çıkmıştır."}, beceri="değişmeyen dönem", mantik="K10 zaman", **V("V04")))
S.append(Q("Z", ["grafikli", "metin", "hesap"], "grafik", GR + "<b>Arda'nın doğru cevap sayısındaki en büyük artış hangi iki hafta arasında ve kaç sorudur?</b>",
  ["3. ve 4. hafta arasında, 2 soru", "1. ve 2. hafta arasında, 1 soru", "5. ve 6. hafta arasında, 1 soru", "1. ve 6. hafta arasında, 5 soru"], "A", "Ardışık haftalar arasındaki farklar hesaplanıp karşılaştırılır.", "4→5 (+1), 5→5 (0), 5→7 (+2), 7→8 (+1), 8→9 (+1).", "Doğru cevap A'dır.",
  {"B": "Eksik adım: artış 1'dir.", "C": "Eksik adım: artış 1'dir.", "D": "Karıştırılan kavram: ardışık haftalar değildir."}, beceri="artış hesaplama", mantik="K15 hesap", **V("V04")))
S.append(Q("Z", ["grafikli", "metin", "öncüllü"], "grafik", GR + "I. Arda 6. haftada 10 sorunun 9'unu doğru cevaplamıştır.\nII. Arda'nın doğru sayısı 1. haftadan 6. haftaya iki katından fazla artmıştır.\nIII. Arda'nın doğru sayısı hiçbir hafta azalmamıştır.\n\n<b>Hangileri grafikle desteklenir?</b>",
  ["I, II ve III", "Yalnız I", "I ve II", "I ve III"], "A", "Yargılar grafik değerleriyle sınanır.", "6. hafta 9'dur (I). 4'ün iki katı 8'dir; 9 > 8 (II). Değerler hiç düşmemiştir (III).", "Doğru olanlar I, II ve III'tür.",
  {"B": "Eksik adım: II ve III de doğrudur.", "C": "Eksik adım: III de doğrudur.", "D": "Eksik adım: II de doğrudur."}, beceri="grafik yorumu", mantik="K1 öncüllü", sabit_sira=True, **V("V04")))
S.append(Q("K", ["görselli", "metin", "hedef"], "resim", P + "<b>Panoya göre Kerem'in henüz ulaşamadığı dinleme hedefi hangisidir?</b>",
  ["Dinlerken not almak", "Dikkatle dinlemek", "Sonuna kadar dinlemek", "Hepsine ulaşmıştır."], "A", "Boş kutu, ulaşılmamış hedefi gösterir.", "Kalem simgeli notun altındaki kutu boştur.", "Doğru cevap A'dır.",
  {"B": "Grafik okuma hatası: kutusu onaylıdır.", "C": "Grafik okuma hatası: kutusu onaylıdır.", "D": "Grafik okuma hatası: bir kutu boştur."}, beceri="hedef izleme", mantik="K12b şema okuma", **V("V05")))
S.append(Q("O", ["görselli", "metin", "sonraki adım"], "resim", P + "<b>Kerem'in panoyla ilgili atması gereken en uygun sonraki adım hangisidir?</b>",
  ["Not alma hedefi için çalışmayı sürdürmek; ulaştığı hedefleri uygulamaya devam etmek", "Ulaştığı hedefleri panodan atıp bir daha uygulamamak", "Panoyu kaldırıp hedef belirlemeyi bırakmak", "Bütün hedefleri tamamlanmış gibi işaretlemek"], "A", "Değerlendirme sonrasında ulaşılmayan hedefe çalışılır, kazanılanlar sürdürülür.", "Not alma hedefi boştur; diğer ikisi kazanılmıştır.", "Doğru cevap A'dır.",
  {"B": "Ters ilişki: kazanımlar sürdürülmelidir.", "C": "Ters ilişki: değerlendirme bırakılır.", "D": "Ters ilişki: gerçeği yansıtmaz."}, beceri="hedef sonrası adım", mantik="K4b sonraki adım", **V("V05")))
S.append(Q("Z", ["metin", "bağlam", "uzun şıklı"], "metin", "Defne, sınıfta izlenen \"Kutup ayıları\" belgeselinden sonra kendi izleme sürecini değerlendirdi.\n\n<b>Aşağıdakilerden hangisi Defne'nin süreci en doğru biçimde değerlendirdiğini gösterir?</b>",
  ["\"Belgeseli sonuna kadar dikkatle izledim ve anahtar kelimeleri not aldım; ama anlamadığım 'buzul' sözcüğünü sormadım. Bir dahaki sefere anlamadıklarımı not edip soracağım.\"", "\"Belgesel çok güzeldi, kutup ayılarını çok sevdim.\"", "\"Belgesel uzundu, bir dahaki sefere daha kısa bir belgesel izlenmeli.\"", "\"Arkadaşlarım belgeseli iyi izlemedi, sınıfta çok gürültü vardı.\""], "A", "Süreç değerlendirmesi güçlü yön, gelişmeye açık yön ve tedbir içerir.", "A'da güçlü yönler (dikkat, not alma), gelişmeye açık yön (soru sormama) ve tedbir vardır.", "Doğru cevap A'dır.",
  {"B": "Eksik adım: süreç değil beğeni belirtilmiştir.", "C": "Eksik adım: kendi süreci değerlendirilmemiştir.", "D": "Eksik adım: başkaları değerlendirilmiştir."}, beceri="öz değerlendirme", mantik="K5b gerekçe"))
S.append(Q("O", ["metin", "olumsuz", "değerlendirme değil"], "metin", "Dört öğrenci, bir radyo programını dinledikten sonra şunları söyledi:\n\nEge: \"Programın başında dikkatim dağıldı, ortasından sonra toparlandım.\"\nNil: \"Not aldığım için önemli bilgileri hatırlıyorum.\"\nBerk: \"Programın sunucusunun sesi çok güzeldi.\"\nAda: \"Anlamadığım bir sözcüğü sözlükten bakmayı unuttum.\"\n\n<b>Hangi öğrencinin sözü kendi dinleme sürecini değerlendirme <u>değildir</u>?</b>",
  ["Berk", "Ege", "Nil", "Ada"], "A", "Süreç değerlendirmesi, dinleyicinin kendi davranışlarına yöneliktir.", "Berk sunucunun sesini değerlendirmiştir; kendi dinlemesini değil.", "Doğru cevap A'dır.",
  {"B": "Ters ilişki: kendi dikkatini değerlendirmiştir.", "C": "Ters ilişki: not almasını değerlendirmiştir.", "D": "Ters ilişki: kendi eksiğini değerlendirmiştir."}, beceri="süreç değerlendirmesi", mantik="K3b yanlış seçim", baglam=False))
S.append(Q("O", ["metin", "sıralama", "süreç"], "metin", "Ozan, dinleme sürecini değerlendirirken şu adımları izleyecek; adımlar karışık verilmiştir:\n1. Bir sonraki dinlemede hedefine ulaşıp ulaşmadığını kontrol eder.\n2. Dinleme sonrasında öz değerlendirme formunu doldurur.\n3. Gelişmeye açık yönü için bir hedef belirler.\n4. Formdaki sonuçlara göre güçlü ve gelişmeye açık yönlerini belirler.\n\n<b>Doğru sıralama hangisidir?</b>",
  ["2 - 4 - 3 - 1", "4 - 2 - 3 - 1", "2 - 3 - 4 - 1", "2 - 4 - 1 - 3"], "A", "Form, yönleri belirleme, hedef ve kontrol sırası izlenir.", "Form (2), yönler (4), hedef (3), kontrol (1).", "Doğru cevap A'dır.",
  {"B": "Eksik adım: önce form doldurulur.", "C": "Eksik adım: hedef, yönlerden sonra belirlenir.", "D": "Ters ilişki: kontrol hedeften sonradır."}, beceri="değerlendirme süreci", mantik="K14 sıralama", baglam=False))
S.append(Q("K", ["metin", "düzeltme", "yanlış düşünce"], "metin", "Kaan şöyle diyor: \"Dinleme sürecimi değerlendirmek öğretmenimin işidir; benim bir şey yapmama gerek yok.\"\n\n<b>Kaan'ın düşüncesi hangi biçimde düzeltilirse doğru olur?</b>",
  ["\"Kendi dinleme sürecimi ben de değerlendirmeliyim; güçlü ve gelişmeye açık yönlerimi bilirsem kendimi geliştirebilirim.\"", "\"Dinleme sürecimi yalnızca arkadaşlarım değerlendirmelidir.\"", "\"Dinleme süreci değerlendirilmez.\"", "\"Yalnızca sınav notlarıma bakmam yeterlidir.\""], "A", "Öz değerlendirme, öğrencinin kendi gelişimini yönetmesini sağlar.", "A, öğrencinin kendi sürecini değerlendirmesini önerir.", "Doğru cevap A'dır.",
  {"B": "Eksik adım: öğrenci yine sürece katılmaz.", "C": "Ters ilişki: değerlendirme gereklidir.", "D": "Eksik adım: süreç değil sonuçtur."}, beceri="öz değerlendirme tutumu", mantik="Tip3d düzeltme", baglam=False))
S.append(Q("Z", ["metin", "eşleştirme", "sorun-tedbir"], "metin", "Sorunlar:\nI. İzlerken dikkatim telefona kayıyor.\nII. Dinlediğim önemli bilgileri unutuyorum.\nIII. Anlamadığım yerler kalıyor.\n\nTedbirler: dinlerken not almak, telefonu başka odaya bırakmak, anlamadığım yerleri sormak\n\n<b>Sorunlar ile tedbirlerin doğru eşleştirilmesi hangisidir?</b>",
  ["I: telefonu başka odaya bırakmak · II: dinlerken not almak · III: anlamadığım yerleri sormak", "I: dinlerken not almak · II: telefonu başka odaya bırakmak · III: anlamadığım yerleri sormak", "I: telefonu başka odaya bırakmak · II: anlamadığım yerleri sormak · III: dinlerken not almak", "I: anlamadığım yerleri sormak · II: dinlerken not almak · III: telefonu başka odaya bırakmak"], "A", "Her sorun, onu doğrudan gideren tedbirle eşleştirilir.", "Dikkat dağınıklığı: telefonu uzaklaştırmak; unutma: not almak; anlamama: sormak.", "Doğru cevap A'dır.",
  {"B": "Karıştırılan kavram: I ile II karışmıştır.", "C": "Karıştırılan kavram: II ile III karışmıştır.", "D": "Karıştırılan kavram: I ile III karışmıştır."}, beceri="sorun-tedbir eşleştirme", mantik="Tip3k eşleştirme", sabit_sira=True, baglam=False))
S.append(Q("K", ["metin", "ayırt etme", "ölçülebilir hedef"], "metin", "<b>Aşağıdakilerden hangisi dinleme süreci için belirlenmiş, izlenebilir bir hedeftir?</b>",
  ["\"Her dinlemede en az üç anahtar kelime not alacağım.\"", "\"Daha iyi bir dinleyici olacağım.\"", "\"Dinlemeyi seveceğim.\"", "\"Her şeyi anlayacağım.\""], "A", "İyi bir hedef açık ve izlenebilir olmalıdır.", "A'da ne yapılacağı ve ne kadar yapılacağı bellidir.", "Doğru cevap A'dır.",
  {"B": "Eksik adım: neyin yapılacağı belli değildir.", "C": "Eksik adım: izlenemez.", "D": "Aşırı genelleme: ölçülemez."}, beceri="hedef belirleme", mantik="K9 ayırt etme", baglam=False))
S.append(Q("O", ["metin", "öncüllü", "kural"], "metin", "I. Dinleme sürecini değerlendirmek, güçlü ve gelişmeye açık yönleri görmeyi sağlar.\nII. Gelişmeye açık yönler için tedbir alınır.\nIII. Güçlü yönler belirlendikten sonra bir daha uygulanmaz.\n\n<b>Hangileri doğrudur?</b>",
  ["I ve II", "Yalnız I", "I ve III", "II ve III"], "A", "Değerlendirme gelişim için yapılır.", "I ve II doğrudur; güçlü yönler sonraki dinlemelerde sürdürülür (III yanlış).", "Doğru olanlar I ve II'dir.",
  {"B": "Eksik adım: II de doğrudur.", "C": "Karıştırılan kavram: III yanlıştır.", "D": "Karıştırılan kavram: III yanlıştır."}, beceri="değerlendirme bilgisi", mantik="K1b öncüllü", sabit_sira=True, baglam=False))

O = []
O.append(M("K", "resim", F,
  [("a", "Ece'nin güçlü yönlerini ve en çok geliştirmesi gereken yönü yazınız.", "Güçlü: dikkatle dinleme, not alma · Geliştirmeli: anlamadığını sorma", 6),
   ("b", "Ece'nin orta düzeyde kalan yönü için bir tedbir yazınız.", "Sonuna kadar izleme: izlemeden önce yeterli zaman ayırmak, dikkat dağıtıcıları uzaklaştırmak", 6)],
  "a ve b doğru: 12 puan.", "a'da her yön 2; b 6 puan.", "Yönler belirlenememiş.", **W("V01")))
O.append(M("O", "resim", RR + "1 numaralı resimde Elif video izlerken not alıyor; 2 numaralı resimde Can video açıkken telefonuna bakıyor.",
  [("a", "İki öğrencinin izleme sürecini karşılaştırınız.", "Elif dikkatle izleyip not alıyor; Can'ın dikkati telefonla dağılmış.", 6),
   ("b", "Can'ın kendi izleme sürecini değerlendirirken yazabileceği bir gelişmeye açık yönü ve tedbiri yazınız.", "Gelişmeye açık: dikkatim telefona kaydı · Tedbir: izlerken telefonu başka odaya bırakmak", 6)],
  "a ve b doğru: 12 puan.", "a 6; b'de yön 3, tedbir 3 puan.", "Karşılaştırma yapılamamış.", **W("V02")))
O.append(M("O", "grafik", GR,
  [("a", "Arda'nın birinci ve altıncı haftadaki doğru sayılarını ve aradaki farkı yazınız.", "1. hafta 4, 6. hafta 9; fark 5", 6),
   ("b", "Arda'nın 3. haftadan 4. haftaya en büyük artışı göstermesinin olası bir nedenini yazınız.", "Örnek: O hafta not alarak dinlemeye başlamış olabilir.", 6)],
  "a ve b doğru: 12 puan.", "a'da her değer 2; b 6 puan.", "Grafik okunamamış.", **W("V04")))
O.append(M("Z", "resim", P,
  [("a", "Kerem'in ulaştığı ve henüz ulaşamadığı hedefleri yazınız.", "Ulaştığı: dikkatle dinlemek, sonuna kadar dinlemek · Ulaşamadığı: dinlerken not almak", 5),
   ("b", "Kerem'in ulaşamadığı hedefi için bir hafta içinde yapabileceği iki çalışmayı yazınız.", "Her dinlemede en az üç anahtar kelime yazmak; dinledikten sonra notlarıyla kısa özet çıkarmak (uygun herhangi ikisi)", 6)],
  "a ve b doğru: 11 puan.", "a 5; b'de her çalışma 3 puan.", "Hedefler belirlenememiş.", **W("V05")))
O.append(M("Z", "metin", "Bu dönem dinlediğiniz ya da izlediğiniz içerikleri (belgesel, radyo programı, öykü, sunum vb.) düşününüz. Dinleme/izleme sürecinizi değerlendiren en az 8 cümlelik bir yazı yazınız. Yazınızda en az iki güçlü yönünüzü ve iki gelişmeye açık yönünüzü örneklerle açıklayınız. Gelişmeye açık her yön için bir tedbir ve izlenebilir bir hedef belirleyiniz; güçlü yönlerinizi sonraki dinlemelerde nasıl sürdüreceğinizi yazınız. Yazınıza bir başlık koyunuz.",
  [], "Ölçütlerin tamamı: 53 puan.", "Başlık 3; iki güçlü yön ve örnek 10; iki gelişmeye açık yön ve örnek 10; tedbirler 8; izlenebilir hedefler 8; güçlü yönleri sürdürme 6; en az 8 cümle 4; yazım-noktalama 4.", "Yazı yazılmamış.",
  puan=53, beklenen="Kendi dinleme/izleme deneyimlerine dayanarak dikkat, not alma, soru sorma gibi ölçütlerde iki güçlü ve iki gelişmeye açık yönünü örneklerle açıklayan; tedbir ve izlenebilir hedef belirleyen, güçlü yönlerini sürdürme planını yazan, başlıklı, en az 8 cümlelik yazı.", cevap_mm=130))

bitir(5, K, MET, H, "T5_D20", "Dinleme/İzleme Sürecini Değerlendirme", S, O, kok)
