"""T.O.5.22 · Okuma sürecini değerlendirebilme · Test 01 (20) + OYSS 01 (5).
a) güçlü ve gelişmeye açık yönlerini belirler b) tedbir alır, güçlü yönleri sonraki çalışmalara aktarır."""
from ortak5 import *
K = "T.O.5.22"; MET = "Okuma sürecini değerlendirebilme"
H = "1. Tema Oyun Dünyası · 1-6. hafta · okuma sürecini değerlendirme"
ETIKETLI = {}
TARIF = {
 "V01": "Bir aylık okuma takvimi; okunan günlerde yeşil işaret; ikinci haftada art arda 4 gün boş; son hafta her gün işaretli.",
 "V02": "Grafik: Ali'nin haftalık okuduğu sayfa sayısı: 1. hafta 60, 2. hafta 80, 3. hafta 110, 4. hafta 90, 5. hafta 120, 6. hafta 130; 100 sayfalık hedef çizgisi.",
 "V03": "Simgeli öz değerlendirme kartı: anlama, okuma hızı, sözcük bilgisi, sesli okuma satırları; her satırda mutlu-orta-üzgün yüz, biri işaretli.",
 "V04": "Okuma günlüğü sayfası: orman resimli kitap kapağı, beş yıldızdan dördü dolu, özet satırları, saat simgesi.",
 "V05": "Kütüphanede yuvarlak masa: Zeynep, Emre, Defne ve Can kitaplarını gösterip konuşuyor; biri yıldızlı kart tutuyor.",
 "V06": "Daire grafik: Elif'in bu dönem okuduğu kitapların türleri: masal 5, macera 4, bilim 1, biyografi 1.",
}
kok, SET, V, W = kur(5, K, TARIF, ETIKETLI)
from gorsel_bag import bagla as _b
R = "Resmi inceleyiniz.\n\n"
TK = "Takvim, Ece'nin bir ay boyunca kitap okuduğu günleri göstermektedir. İşaretli günler, okuma yapılan günlerdir."
GA = "Grafik, Ali'nin altı haftada okuduğu sayfa sayılarını göstermektedir. Ali'nin haftalık hedefi 100 sayfadır."
GE = "Grafik, Elif'in bu dönem okuduğu kitapların türlerini göstermektedir."
KART = "Kart, Kaan'ın okuma öz değerlendirmesini göstermektedir. Kaan; anlama ve sesli okuma satırlarında mutlu yüzü, okuma hızı satırında üzgün yüzü, sözcük bilgisi satırında orta yüzü işaretlemiştir."
S = []
S.append(Q("K", ["görselli", "metin", "gelişmeye açık"], "resim", R + TK + "\n\n<b>Takvime göre Ece'nin okuma sürecinde gelişmeye açık yönü aşağıdakilerden hangisidir?</b>",
  ["Ayın ikinci haftasında art arda birkaç gün okumaya ara vermesi", "Son hafta her gün okuması", "Okuduğu günleri takvime işaretlemesi", "Okuma takvimi tutması"], "A", "Gelişmeye açık yön, okuma sürecinde aksayan ve iyileştirilmesi gereken durumdur.", "İkinci haftada art arda 4 gün boş kalmıştır; düzenli okuma bozulmuştur.", "Doğru cevap A'dır.",
  {"B": "Ters ilişki: güçlü yöndür.", "C": "Ters ilişki: güçlü yöndür.", "D": "Ters ilişki: güçlü yöndür."}, beceri="gelişmeye açık yön", mantik="K2 belirleme", **V("V01")))
S.append(Q("O", ["görselli", "metin", "tedbir"], "resim", R + TK + "\n\n<b>Ece'nin önümüzdeki ay benzer bir aksamayı önlemek için alabileceği en uygun tedbir hangisidir?</b>",
  ["Her gün belirli bir saatte en az birkaç sayfa okumayı plan yapıp takvime yazmak", "Okumayı yalnızca hafta sonlarına bırakmak", "Takvim tutmayı bırakmak", "Okumadığı günleri takvimde işaretlememek"], "A", "Gelişmeye açık yönler için alınan tedbir, sorunun nedenine yönelik olmalıdır.", "Sorun okumaya ara vermektir; günlük plan düzenli okumayı destekler.", "Doğru cevap A'dır.",
  {"B": "Ters ilişki: okuma daha da seyrekleşir.", "C": "Ters ilişki: süreci izleme aracı kaybolur.", "D": "Ters ilişki: değerlendirme yanıltıcı olur."}, beceri="tedbir alma", mantik="K7 tedbir", **V("V01")))
S.append(Q("K", ["grafikli", "metin", "veri"], "grafik", GA + "\n\n<b>Ali kaç hafta hedefine ulaşmış ya da hedefini aşmıştır?</b>",
  ["3", "2", "4", "6"], "A", "Hedefe ulaşma, değerin hedef çizgisine eşit ya da üstünde olmasıdır.", "110, 120 ve 130 sayfa 100'ün üstündedir: 3. 5. ve 6. haftalar.", "Doğru cevap 3'tür.",
  {"B": "Eksik adım: bir hafta atlanmıştır.", "C": "Grafik okuma hatası: 90 hedefin altındadır.", "D": "Aşırı genelleme: ilk haftalar hedefin altındadır."}, beceri="grafik okuma", mantik="K15 hesap", **V("V02")))
S.append(Q("Z", ["grafikli", "metin", "öncüllü"], "grafik", GA + "\n\nI. Ali'nin okuduğu sayfa sayısı genel olarak artmıştır.\nII. 4. haftada okuduğu sayfa sayısı bir önceki haftaya göre azalmıştır.\nIII. Ali, okumaya başladığı ilk haftadan itibaren hedefini hep aşmıştır.\n\n<b>Hangileri grafikle desteklenir?</b>",
  ["Yalnız I", "I ve II", "II ve III", "I, II ve III"], "B", "Okuma sürecini değerlendirirken veriler dikkatle yorumlanır.", "60'tan 130'a artış vardır (I). 110'dan 90'a düşüş vardır (II). İlk iki hafta hedefin altındadır (III yanlış).", "Doğru olanlar I ve II'dir.",
  {"A": "Eksik adım: II de doğrudur.", "C": "Grafik okuma hatası: III yanlıştır.", "D": "Grafik okuma hatası: III yanlıştır."}, beceri="grafik yorumu", mantik="K1 öncüllü", sabit_sira=True, **V("V02")))
S.append(Q("O", ["grafikli", "metin", "güçlü yön"], "grafik", GA + "\n\n<b>Ali'nin bu grafiğe göre güçlü yönü ve bunu sonraki çalışmalarına aktarma yolu aşağıdakilerin hangisinde birlikte doğru verilmiştir?</b>",
  ["Okuma miktarını giderek artırması · son haftalardaki düzenini sürdürüp hedefini yavaş yavaş yükseltmek", "İlk hafta az okuması · daha da az okumak", "4. haftadaki düşüş · düşüşü her hafta tekrarlamak", "Hedef koymaması · hedef koymadan okumak"], "A", "Güçlü yönler belirlenip sonraki çalışmalara aktarılırsa okur kimliği gelişir.", "Grafikte genel bir artış vardır; Ali bu düzeni sürdürmelidir.", "Doğru cevap A'dır.",
  {"B": "Ters ilişki: gelişmeye açık yöndür.", "C": "Ters ilişki: gelişmeye açık yöndür.", "D": "Grafik okuma hatası: Ali'nin hedefi vardır."}, beceri="güçlü yönü aktarma", mantik="K5 çok sütunlu", **V("V02")))
S.append(Q("K", ["görselli", "metin", "öz değerlendirme"], "resim", R + KART + "\n\n<b>Kaan'ın öz değerlendirmesine göre en çok geliştirmesi gereken yönü hangisidir?</b>",
  ["Okuma hızı", "Anlama", "Sesli okuma", "Sözcük bilgisi"], "A", "Öz değerlendirmede en düşük işaretlenen alan, öncelikle geliştirilmesi gereken yöndür.", "Üzgün yüz yalnızca okuma hızı satırında işaretlenmiştir.", "Doğru cevap A'dır.",
  {"B": "Ters ilişki: güçlü yönüdür.", "C": "Ters ilişki: güçlü yönüdür.", "D": "Eksik adım: orta düzeydedir, öncelik değildir."}, beceri="öz değerlendirme", mantik="K4 çıkarım", **V("V03")))
S.append(Q("Z", ["görselli", "metin", "tedbir-eşleştirme"], "resim", R + KART + "\n\n<b>Kaan'ın gelişmeye açık yönleri ve alabileceği tedbirler aşağıdakilerin hangisinde doğru eşleştirilmiştir?</b>",
  ["Okuma hızı: aynı metni birkaç kez süre tutarak okumak · Sözcük bilgisi: bilmediği sözcükleri sözlükten bulup not etmek", "Anlama: hızlı okumak · Sesli okuma: sessiz okumak", "Okuma hızı: sözlük kullanmak · Sözcük bilgisi: süre tutmak", "Sesli okuma: kitap okumayı bırakmak · Anlama: resimlere bakmak"], "A", "Tedbir, gelişmeye açık yönün niteliğine uygun olmalıdır.", "Okuma hızı tekrarlı ve süreli okumayla, sözcük bilgisi sözlük kullanımıyla gelişir.", "Doğru cevap A'dır.",
  {"B": "Karıştırılan kavram: anlama ve sesli okuma güçlü yönlerdir.", "C": "Karıştırılan kavram: tedbirler yer değiştirmiştir.", "D": "Ters ilişki: okumayı bırakmak tedbir değildir."}, beceri="tedbir eşleştirme", mantik="K6 eşleştirme", **V("V03")))
S.append(Q("O", ["görselli", "metin", "günlük"], "resim", R + "Resim, Defne'nin okuma günlüğünden bir sayfayı göstermektedir.\n\n<b>Defne'nin okuma günlüğü tutması okuma sürecini değerlendirmesine nasıl katkı sağlar?</b>",
  ["Okuduğu kitabı, ona verdiği puanı ve okuma süresini kaydederek gelişimini izlemesini sağlar.", "Kitabı okumadan özetini yazmasını sağlar.", "Kitapları kapak resimlerine göre seçmesini sağlar.", "Okuma süresini kısaltmasını sağlar."], "A", "Okuma günlüğü, okurun kendi okuma sürecini izlemesine yarayan bir araçtır.", "Sayfada kitap kapağı, yıldız puanı, özet satırları ve saat simgesi vardır.", "Doğru cevap A'dır.",
  {"B": "Ters ilişki: özet okuduktan sonra yazılır.", "C": "Doğru ama ilgisiz: günlüğün amacı değildir.", "D": "Doğru ama ilgisiz: amaç süreyi kaydetmektir."}, beceri="izleme aracı", mantik="K4b amaç", **V("V04")))
S.append(Q("K", ["görselli", "metin", "kulüp"], "resim", R + "Zeynep, Emre, Defne ve Can her hafta kütüphanede buluşup okudukları kitapları konuşuyor.\n\n<b>Bu kitap kulübü çalışmasının öğrencilerin okur kimliğine en önemli katkısı aşağıdakilerden hangisidir?</b>",
  ["Okudukları hakkında düşüncelerini paylaşarak yeni kitaplar tanımaları ve okumaya istekli olmaları", "Kitapları kimin daha hızlı bitirdiğini yarıştırmaları", "Kütüphanede ders çalışmaları", "Kitap okumadan konuşmaları"], "A", "Okuma deneyimini paylaşmak, okur kimliğini geliştirir.", "Öğrenciler kitaplarını gösterip konuşmaktadır; birbirlerine kitap tanıtırlar.", "Doğru cevap A'dır.",
  {"B": "Doğru ama ilgisiz: amaç yarış değildir.", "C": "Doğru ama ilgisiz: resimde ders çalışma yoktur.", "D": "Ters ilişki: kitaplarını okumuşlardır."}, beceri="okur kimliği", mantik="K4 çıkarım", **V("V05")))
S.append(Q("O", ["grafikli", "metin", "tür çeşitliliği"], "grafik", GE + "\n\n<b>Elif'in okuma sürecini değerlendirirken ulaşabileceği en doğru sonuç aşağıdakilerden hangisidir?</b>",
  ["Daha çok masal ve macera okuduğu için bilim ve biyografi gibi farklı türlere de yer vermelidir.", "Bütün türlerden eşit sayıda kitap okumuştur.", "En çok bilim kitabı okumuştur.", "Bu dönem hiç masal okumamıştır."], "A", "Okumada tür çeşitliliği, okurun gelişimini destekler.", "Masal 5, macera 4, bilim 1, biyografi 1'dir; türler dengesizdir.", "Doğru cevap A'dır.",
  {"B": "Grafik okuma hatası: sayılar farklıdır.", "C": "Grafik okuma hatası: bilim 1'dir.", "D": "Grafik okuma hatası: masal 5'tir."}, beceri="tür çeşitliliği", mantik="K12 grafik yorum", **V("V06")))
S.append(Q("Z", ["grafikli", "metin", "hesap"], "grafik", GE + "\n\n<b>Elif'in bu dönem okuduğu kitapların kaçta kaçı masaldır?</b>",
  ["11'de 5'i", "10'da 5'i", "11'de 4'ü", "5'te 1'i"], "A", "Bir türün oranı, o türün sayısının toplama bölünmesiyle bulunur.", "Toplam 5 + 4 + 1 + 1 = 11; masal 5'tir.", "Doğru cevap A'dır.",
  {"B": "İşlem hatası: toplam yanlış hesaplanmıştır.", "C": "Karıştırılan kavram: maceranın sayısıdır.", "D": "Karıştırılan kavram: tür sayısı ile kitap sayısı karışmıştır."}, beceri="grafik hesap", mantik="K15b oran", **V("V06")))
S.append(Q("O", ["metin", "paragraf", "güçlü yön"], "metin", "Berk okuma sürecini şöyle değerlendirdi: \"Okurken anlamını bilmediğim sözcükleri hemen sözlükten buluyorum, bu sayede metni iyi anlıyorum. Ama uzun kitaplarda sıkılıp yarıda bırakıyorum.\"\n\n<b>Berk'in güçlü ve gelişmeye açık yönleri aşağıdakilerin hangisinde birlikte doğru verilmiştir?</b>",
  ["Güçlü: sözlük kullanarak metni anlaması · Gelişmeye açık: uzun kitapları bitirememesi", "Güçlü: uzun kitapları bitirmesi · Gelişmeye açık: sözlük kullanması", "Güçlü: sıkılması · Gelişmeye açık: metni anlaması", "Güçlü: kitapları yarıda bırakması · Gelişmeye açık: sözlük kullanmaması"], "A", "Değerlendirmede güçlü ve gelişmeye açık yönler ayrı ayrı belirlenir.", "Sözlük kullanımı anlamayı güçlendirir; uzun kitapları yarıda bırakmak gelişmeye açık yöndür.", "Doğru cevap A'dır.",
  {"B": "Ters ilişki: yönler yer değiştirmiştir.", "C": "Ters ilişki: sıkılmak güçlü yön değildir.", "D": "Ters ilişki: Berk sözlük kullanmaktadır."}, beceri="güçlü-gelişmeye açık", mantik="K5 çok sütunlu", baglam=False))
S.append(Q("K", ["metin", "paragraf", "tedbir"], "metin", "Berk uzun kitapları sıkılıp yarıda bıraktığını fark etti.\n\n<b>Berk'in bu durumu düzeltmek için alabileceği en uygun tedbir hangisidir?</b>",
  ["Kitabı bölümlere ayırıp her gün bir bölüm okumak ve bitirdiği bölümleri işaretlemek", "Uzun kitap okumayı tamamen bırakmak", "Kitabın yalnızca son sayfasını okumak", "Her gün farklı bir kitaba başlamak"], "A", "Tedbir, sorunu çözmeye yönelik ve uygulanabilir olmalıdır.", "Kitabı küçük parçalara bölmek, sıkılmadan ilerlemeyi ve bitirmeyi sağlar.", "Doğru cevap A'dır.",
  {"B": "Ters ilişki: kaçınmaktır, tedbir değildir.", "C": "Ters ilişki: metin anlaşılmaz.", "D": "Ters ilişki: kitap yine bitmez."}, beceri="tedbir alma", mantik="K7 tedbir", baglam=False))
S.append(Q("Z", ["metin", "paragraf", "olumsuz"], "metin", "Öğretmen, öğrencilerden okuma süreçlerini değerlendirmelerini istedi.\n\n<b>Aşağıdaki öğrenci sözlerinden hangisi okuma sürecini değerlendirmeye yönelik <u>değildir</u>?</b>",
  ["\"En sevdiğim renk mavidir.\"", "\"Sesli okurken noktalama işaretlerine dikkat etmeyi öğrendim.\"", "\"Bu ay geçen aydan iki kitap fazla okudum.\"", "\"Okurken dikkatim çabuk dağılıyor, sessiz bir yerde okumalıyım.\""], "A", "Okuma sürecini değerlendirmek, okumadaki gelişmeleri ve sorunları fark etmektir.", "B, C ve D okumayla ilgili gözlemlerdir; A okumayla ilgisizdir.", "Doğru cevap A'dır.",
  {"B": "Doğru görünen yanlış sanma: güçlü yön belirtir.", "C": "Doğru görünen yanlış sanma: gelişimi gösterir.", "D": "Doğru görünen yanlış sanma: gelişmeye açık yön ve tedbirdir."}, beceri="değerlendirme ayırt etme", mantik="K3 olumsuz", baglam=False))
S.append(Q("O", ["metin", "paragraf", "görüş"], "metin", "Selin: \"Okuduğum kitapları bir deftere yazıyorum.\"\nKaan: \"Okuma sürecimi değerlendirmek gereksiz; önemli olan çok kitap okumak.\"\nDefne: \"Geçen ay zorlandığım sözcükleri bu ay daha kolay anlıyorum; bu benim gelişimim.\"\n\n<b>Hangi öğrencilerin söyledikleri okuma sürecini değerlendirmeye uygundur?</b>",
  ["Selin ve Defne", "Yalnız Defne", "Kaan ve Defne", "Selin, Kaan ve Defne"], "A", "Okuma sürecini izlemek ve gelişimi fark etmek değerlendirmenin parçasıdır.", "Selin okumalarını kaydediyor, Defne gelişimini fark ediyor. Kaan değerlendirmeyi gereksiz görüyor.", "Doğru cevap A'dır.",
  {"B": "Eksik adım: Selin'in kaydı da değerlendirmeye yardım eder.", "C": "Ters ilişki: Kaan'ın görüşü uygun değildir.", "D": "Ters ilişki: Kaan'ın görüşü uygun değildir."}, beceri="değerlendirme tutumu", mantik="K13 görüş", sabit_sira=True, baglam=False))
S.append(Q("K", ["metin", "uzun şıklı", "karar"], "metin", "Ece, okuma sürecini değerlendiren bir paragraf yazacak.\n\n<b>Aşağıdakilerden hangisi bu amaca en uygun paragraftır?</b>",
  ["Bu ay dört kitap okudum ve okuduklarımı özetlerken zorlanmadım; bu benim güçlü yönüm. Ancak okurken bilmediğim sözcükleri atlıyorum. Bundan sonra yanımda sözlük bulunduracak ve yeni sözcükleri defterime yazacağım.", "Bu ay okuduğum kitapların hepsi çok güzeldi. En çok macera kitabını sevdim çünkü kahraman çok cesurdu. Arkadaşlarıma da bu kitabı önerdim ve onlar da çok beğendi.", "Kütüphanemizde yüzlerce kitap var. Kitaplar türlerine göre raflara dizilmiş. Kütüphaneci her hafta yeni kitaplar getiriyor ve öğrencilerin okumasını istiyor.", "Kitap okumak çok önemlidir. Kitaplar bize yeni dünyalar açar, hayal gücümüzü geliştirir. Bu yüzden herkes her gün kitap okumalıdır."], "A",
  "Okuma sürecini değerlendirmek; güçlü yönü, gelişmeye açık yönü ve tedbiri birlikte içerir.", "A'da güçlü yön (özetleme), gelişmeye açık yön (sözcük atlama) ve tedbir (sözlük) vardır.", "Doğru cevap A'dır.",
  {"B": "Doğru ama ilgisiz: kitap hakkında görüştür.", "C": "Doğru ama ilgisiz: kütüphaneyi tanıtır.", "D": "Doğru ama ilgisiz: genel bir düşüncedir."}, beceri="değerlendirme yazma", mantik="Tip3k karar", baglam=False))
S.append(Q("O", ["metin", "tablo", "sıralama"], "metin", "Can okuma sürecini değerlendirmek için şu adımları izleyecek, ancak adımlar karışık verilmiştir:\n1. Gelişmeye açık yönü için bir tedbir belirler.\n2. Okuma günlüğündeki kayıtlarını inceler.\n3. Güçlü ve gelişmeye açık yönlerini belirler.\n4. Bir ay sonra tedbirin işe yarayıp yaramadığını kontrol eder.\n\n<b>Doğru sıralama aşağıdakilerden hangisidir?</b>",
  ["2 - 3 - 1 - 4", "3 - 2 - 1 - 4", "1 - 2 - 3 - 4", "2 - 1 - 3 - 4"], "A", "Değerlendirme; kanıtları incelemek, yönleri belirlemek, tedbir almak ve izlemek biçiminde ilerler.", "Önce kayıtlar incelenir (2), yönler belirlenir (3), tedbir alınır (1), sonuç izlenir (4).", "Doğru cevap A'dır.",
  {"B": "Eksik adım: önce kayıtlar incelenmelidir.", "C": "Eksik adım: yönler belirlenmeden tedbir alınamaz.", "D": "Eksik adım: tedbir yönlerden sonra gelir."}, beceri="değerlendirme süreci", mantik="K14 sıralama", baglam=False))
S.append(Q("Z", ["görselli", "metin", "karşılaştırma"], "resim", R + TK + "\n\n<b>Takvime göre Ece'nin okuma alışkanlığındaki değişim aşağıdakilerden hangisidir?</b>",
  ["İkinci haftadaki aradan sonra son haftada her gün okuyarak düzenini güçlendirmiştir.", "Ay boyunca her gün okumuştur.", "Son haftada hiç okumamıştır.", "Ayın başında her gün okumuş, sonra okumayı bırakmıştır."], "A", "Değerlendirmede süreç başından sonuna izlenir.", "İkinci haftada art arda 4 gün boşluk, son haftada her gün işaret vardır.", "Doğru cevap A'dır.",
  {"B": "Grafik okuma hatası: boş günler vardır.", "C": "Ters ilişki: son hafta her gün okumuştur.", "D": "Ters ilişki: son hafta düzenlidir."}, beceri="süreç izleme", mantik="K12b şema okuma", **V("V01")))
S.append(Q("K", ["görselli", "metin", "yıldız"], "resim", R + "Resim, Defne'nin okuma günlüğünden bir sayfayı göstermektedir. Defne kitaba beş üzerinden puan vermiştir.\n\n<b>Defne'nin bu kitaba verdiği puan ve bu puanın okuma sürecine katkısı aşağıdakilerin hangisinde birlikte doğru verilmiştir?</b>",
  ["4 · Hangi tür kitapları sevdiğini fark etmesine ve sonraki kitaplarını seçmesine yardım eder.", "5 · Kitabı bir daha okumamasını sağlar.", "4 · Kitabın sayfa sayısını gösterir.", "3 · Okuma hızını ölçer."], "A", "Okura ait puanlar, ilgi alanlarının farkına varmayı sağlar.", "Beş yıldızdan dördü doludur; puanlar okurun zevkini gösterir ve seçimlerine yön verir.", "Doğru cevap A'dır.",
  {"B": "Grafik okuma hatası: dört yıldız doludur.", "C": "Karıştırılan kavram: puan sayfa sayısı değildir.", "D": "Grafik okuma hatası: dört yıldız doludur."}, beceri="izleme aracı", mantik="K5b çok sütunlu", **V("V04")))

S.append(Q("O", ["görselli", "metin", "boşluk"], "resim", R + "Kitap kulübünde Can şöyle dedi: \"Eskiden yalnızca macera kitabı okuyordum. Arkadaşlarımın önerileriyle bilim kitapları da okumaya başladım. ________\"\n\n<b>Can'ın sözlerini okuma sürecini değerlendirecek biçimde tamamlayan cümle hangisidir?</b>",
  ["Böylece hem farklı türleri tanıdım hem de bilgim arttı; bu türleri okumaya devam edeceğim.", "Kütüphanemiz çok büyüktür.", "Bilim kitaplarının kapakları renklidir.", "Macera kitaplarında kahramanlar çok cesurdur."], "A", "Değerlendirme cümlesi, okurun kendi gelişimini ve sonraki adımını içerir.", "A, değişimin kazancını (tür çeşitliliği) ve sonraki adımı belirtir.", "Doğru cevap A'dır.",
  {"B": "Doğru ama ilgisiz: değerlendirme içermez.", "C": "Doğru ama ilgisiz: değerlendirme içermez.", "D": "Doğru ama ilgisiz: değerlendirme içermez."}, beceri="değerlendirme cümlesi", mantik="K8 tamamlama", **V("V05")))

O = []
O.append(M("K", "grafik", GA,
  [("a", "Ali'nin hedefine ulaşamadığı haftaları yazınız.", "1. hafta (60), 2. hafta (80), 4. hafta (90)", 6),
   ("b", "Ali'nin 4. haftadaki düşüşü için alabileceği bir tedbiri yazınız.", "Örnek: Her gün belirli bir saatte en az 15 sayfa okumayı planlamak.", 5)],
  "a ve b doğru: 11 puan.", "a'da her hafta 2; b 5 puan.", "Grafik okunamamış.", **W("V02")))
O.append(M("O", "resim", R + KART,
  [("a", "Kaan'ın güçlü yönlerini ve gelişmeye açık yönlerini ayrı ayrı yazınız.", "Güçlü: anlama, sesli okuma · Gelişmeye açık: okuma hızı (ve sözcük bilgisi)", 6),
   ("b", "Kaan'ın okuma hızı için alabileceği iki tedbiri yazınız.", "Tekrarlı okuma yapmak; süre tutarak okumak; her gün düzenli okumak (herhangi ikisi)", 6)],
  "a ve b doğru: 12 puan.", "a'da her grup 3; b'de her tedbir 3 puan.", "Yönler belirlenememiş.", **W("V03")))
O.append(M("O", "grafik", GE,
  [("a", "Elif'in en çok ve en az okuduğu türleri yazınız.", "En çok: masal (5) · En az: bilim ve biyografi (1'er)", 5),
   ("b", "Elif'e gelecek dönem için okuma önerisinde bulununuz ve gerekçesini yazınız.", "Örnek: Bilim ve biyografi kitaplarına daha çok yer vermeli; böylece farklı türleri tanıyıp bilgisini genişletir.", 6)],
  "a ve b doğru: 11 puan.", "a 5; b'de öneri 3, gerekçe 3 puan.", "Grafik yorumlanamamış.", **W("V06")))
O.append(M("Z", "resim", R + TK,
  [("a", "Ece'nin okuma sürecindeki bir güçlü ve bir gelişmeye açık yönünü takvimden yararlanarak yazınız.", "Güçlü: son hafta her gün okuması / takvim tutması · Gelişmeye açık: ikinci haftada 4 gün ara vermesi", 6),
   ("b", "Ece'nin güçlü yönünü önümüzdeki aya nasıl aktarabileceğini yazınız.", "Örnek: Son haftadaki gibi her gün okuma saatini sürdürür, takvimini işaretlemeye devam eder.", 5)],
  "a ve b doğru: 11 puan.", "a'da her yön 3; b 5 puan.", "Değerlendirme yapılamamış.", **W("V01")))
O.append(M("Z", "metin", "Bu dönem kendi okuma sürecinizi değerlendiren, en az 8 cümlelik bir yazı yazınız. Yazınızda okuduğunuz kitap sayısını ve türlerini, okuma sürecinizdeki en az iki güçlü yönü ve iki gelişmeye açık yönü belirtiniz. Her gelişmeye açık yönünüz için bir tedbir yazınız. Son olarak güçlü yönlerinizi gelecek dönem nasıl sürdüreceğinizi açıklayınız. Yazınıza bir başlık koyunuz.",
  [], "Ölçütlerin tamamı: 55 puan.", "Başlık 3; kitap sayısı ve türleri 6; iki güçlü yön 10; iki gelişmeye açık yön 10; her biri için uygun tedbir 12; güçlü yönleri sürdürme planı 6; en az 8 cümle 3; yazım-noktalama 5.", "Yazı yazılmamış.",
  puan=55, beklenen="Okuma deneyimine dayanan; örneğin düzenli okuma ve iyi anlama gibi güçlü yönleri, okuma hızı ve tür çeşitliliği gibi gelişmeye açık yönleri ve bunlara uygun tedbirleri (tekrarlı okuma, farklı türlerden kitap seçme) içeren, başlıklı, en az 8 cümlelik yazı.", cevap_mm=130))

bitir(5, K, MET, H, "T5_O22", "Okuma Sürecini Değerlendirme", S, O, kok)
