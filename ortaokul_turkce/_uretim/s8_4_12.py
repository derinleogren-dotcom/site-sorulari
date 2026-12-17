"""8 · T.8.4.12 · Kısa metinler: haber, günlük, anı."""
import sys; sys.path.insert(0, "/home/user/repo/ortaokul_turkce/_uretim")
from ortak8s import *
K = "T.8.4.12"; MET = "Kısa metinler yazar. Haber metni, günlük ve anı yazmaya teşvik edilir."; H = "Yazma · haber, günlük, anı"
TARIF = plan(K); kok, SET, V, W = kur(8, K, TARIF, {}); D = betim(K)
ILKE = "Günlük: o gün yaşananlar, tarih atılarak birinci kişi ağzından, içten bir dille ve yayımlanma amacı gütmeden yazılır. Anı: geçmişte yaşanmış, unutulmayan olaylar aradan zaman geçtikten sonra birinci kişi ağzından yazılır; gerçek kişi ve olaylara dayanır. Haber: güncel bir olay 5N1K (kim, ne, nerede, ne zaman, nasıl, niçin) sorularını yanıtlayarak nesnel bir dille, en önemli bilgiden ayrıntıya (ters piramit) doğru yazılır; dikkat çekici bir başlığı olur."
q, t = yapici(K, ILKE, "haber, günlük, anı", D, V)
om = lambda z, v, g, tam, kis, tur="resim": M(z, tur, R + D[v].strip(), g, tam, kis, "Yanıt yok.", **W(v))
S = []
S.append(q("K", ["günlük"], "V01", "", "<b>Günlük sayfasının en üstündeki boş banda ne yazılmalıdır?</b>",
  ["Yazının yazıldığı günün tarihi", "Gazetenin adı", "Muhabirin adı", "Haberin manşeti"], "Tarih.",
  {"B": "Haber.", "C": "Haber.", "D": "Haber."}, "K1 günlük tarihi"))
S.append(q("O", ["muhabir"], "V02", "", "<b>Görseldeki muhabirin hazırlayacağı metne en uygun giriş cümlesi hangisidir?</b>",
  ["Mahallemizde yapımı tamamlanan halk kütüphanesi, dün düzenlenen törenle hizmete açıldı.", "Küçükken kütüphaneye ilk gittiğim günü hiç unutmam.", "Sevgili günlüğüm, bugün çok güzel bir gündü.", "Kütüphaneler bence şehrin en güzel yerleridir; herkes gitmeli."], "Haber dili.",
  {"B": "Anı.", "C": "Günlük.", "D": "Görüş."}, "K2 haber girişi"))
S.append(q("Z", ["albüm"], "V03", "", "<b>Dedenin albümdeki fotoğraflardan yola çıkarak yazacağı metin hangi türe örnektir?</b>",
  ["Anı", "Haber", "Günlük", "Kullanım kılavuzu"], "Geçmiş, ben.",
  {"B": "Güncel değil.", "C": "O gün değil.", "D": "Değil."}, "K3 anı türü"))
S.append(q("K", ["sütun"], "V04", "", "<b>Grafiğe göre aşağıdakilerden hangisi <u>söylenemez</u>?</b>",
  ["Anı, en az yazılan türdür.", "En çok yazılan tür günlüktür.", "Haber sayısı anı sayısından 6 fazladır.", "Şiir, mektuptan daha çok yazılmıştır."], "Mektup 9.",
  {"B": "34.", "C": "18-12.", "D": "15>9."}, "K4 grafik olumsuz", tur="grafikli"))
S.append(q("O", ["5N1K"], "V05", "\"Okulumuzun satranç takımı, 12 Mart Cumartesi günü Ankara'da yapılan il turnuvasında birinci oldu.\"", "<b>Bu haber cümlesi görseldeki kartlardan hangilerinin sorusunu <u>yanıtlamamaktadır</u>?</b>",
  ["Dişli ve soru-ampul", "Kişi silueti ve şimşek", "Harita iğnesi ve takvim", "Şimşek ve harita iğnesi"], "Nasıl, niçin yok.",
  {"B": "Var.", "C": "Var.", "D": "Var."}, "K5 5N1K eksik"))
S.append(q("Z", ["pasta"], "V06", "", "<b>Grafiğe göre öğrencilerin günlüklerinde hangisi doğrudur?</b>",
  ["Okul olayları ve aile konuları birlikte günlüklerin yarısından fazlasını oluşturur.", "En az yazılan konu hobilerdir.", "Arkadaşlık, aileden daha çok yazılmıştır.", "Okul olayları günlüklerin yarısını oluşturur."], "%60.",
  {"B": "Diğer 8.", "C": "20<25.", "D": "%35."}, "K6 pasta", tur="grafikli"))
S.append(q("K", ["iki panel"], "V07", "", "<b>Panellere göre günlük ile anı arasındaki ilişki için hangisi söylenebilir?</b>",
  ["Yıllar önce yazılan günlükler, sonradan anı yazmak için kaynak olabilir.", "Günlük ile anı aynı gün yazılır.", "Günlükler başkaları için yazılır.", "Anı yazmak için hiçbir kaynak gerekmez."], "Geçmişe dönüş.",
  {"B": "Değil.", "C": "Değil.", "D": "Değil."}, "K7 günlük-anı ilişkisi"))
S.append(q("O", ["gazete"], "V08", "", "<b>Okul gazetesindeki habere en uygun manşet hangisidir?</b>",
  ["Öğrencilerden Okul Bahçesine 50 Fidan", "Sevgili Günlüğüm", "Çocukluğumun Bahçesi", "Ağaçlar Hakkında Düşüncelerim"], "Haber başlığı.",
  {"B": "Günlük.", "C": "Anı.", "D": "Deneme."}, "K8 haber başlığı"))
S.append(q("Z", ["türler tablosu"], "V09", "", "<b>Tabloda gazete simgeli satır ile dünya küresi (herkes) sütununun kesiştiği hücrenin işaretlenmesi neyi gösterir?</b>",
  ["Haberin herkese yönelik, kamuya açık olarak yazıldığını", "Haberin yalnızca yazarın kendisi için yazıldığını", "Haberin geçmiş anıları anlattığını", "Haberin kilitli bir deftere yazıldığını"], "Kamu.",
  {"B": "Günlük.", "C": "Anı.", "D": "Günlük."}, "K9 okur kitlesi"))
S.append(q("K", ["çizgi"], "V10", "", "<b>Grafiğe göre Emre'nin günlük yazma alışkanlığı için hangisi söylenebilir?</b>",
  ["Üçüncü haftaya kadar artmış, dördüncü haftada azalmıştır.", "Her hafta düzenli olarak artmıştır.", "Dört hafta boyunca aynı kalmıştır.", "En çok birinci haftada yazmıştır."], "2-5-6-4.",
  {"B": "Düşüş.", "C": "Değişir.", "D": "En az."}, "K10 çizgi eğilim", tur="grafikli"))
S.append(q("O", ["anı kutusu"], "V11", "", "<b>Ninenin kutudaki madalyayı görünce anlatmaya başladığı yazıya en uygun ilk cümle hangisidir?</b>",
  ["Bu madalyayı yıllar önce, köyümüzdeki koşu yarışında kazanmıştım.", "Madalyalar genellikle metalden yapılır.", "Bugün okulda madalya töreni yapılacak.", "Yarın yarışa katılacağım için heyecanlıyım."], "Anı.",
  {"B": "Bilgi.", "C": "Haber.", "D": "Günlük."}, "K11 anı girişi"))
S.append(q("Z", ["gruplu"], "V12", "", "<b>Grafiğe göre günlük ve anı metinlerinin zaman ifadeleri için hangisi doğrudur?</b>",
  ["Günlüklerde \"bugün\", anılarda \"o gün\" ve \"yıllar önce\" ifadeleri öne çıkmaktadır.", "Anılarda \"bugün\" ifadesi en çok kullanılandır.", "Günlüklerde \"yıllar önce\" sık kullanılmıştır.", "İki türde de tarih bilgisi hiç kullanılmamıştır."], "6; 5-4.",
  {"B": "0.", "C": "0.", "D": "1-2."}, "K12 gruplu zaman ifadesi", tur="grafikli"))
S.append(q("K", ["ters piramit"], "V13", "", "<b>Ters piramidin en üstteki geniş bandına haberin hangi bölümü yerleştirilir?</b>",
  ["Olayın en önemli bilgilerini veren giriş", "Olayla ilgili ek ayrıntılar", "Muhabirin kişisel duyguları", "Okurların yorumları"], "Önemli→ayrıntı.",
  {"B": "Alt.", "C": "Nesnellik.", "D": "Değil."}, "K13 haber yapısı"))
S.append(t("O", ["öncüllü"], "\"I. Birinci kişi ağzından yazılır.\nII. Güncel bir olayı nesnel dille aktarır.\nIII. Tarih atılarak o gün yaşananlar yazılır.\"\n\n<b>Bunlardan hangileri günlüğün özelliğidir?</b>",
  ["I ve III", "Yalnız II", "I ve II", "II ve III"], "II haber.",
  {"B": "Haber.", "C": "II.", "D": "II."}, "K14 öncüllü günlük"))
S.append(t("Z", ["nesnellik"], "<b>Bir haber metninde bulunmaması gereken cümle hangisidir?</b>",
  ["Bence bu yarışma okulumuzun gelmiş geçmiş en güzel etkinliğiydi.", "Yarışmaya 12 okuldan 80 öğrenci katıldı.", "Ödüller, il millî eğitim müdürü tarafından verildi.", "Etkinlik okul spor salonunda yapıldı."], "Öznel.",
  {"B": "Nesnel.", "C": "Nesnel.", "D": "Nesnel."}, "K15 haberde öznellik"))
S.append(t("K", ["olumsuz"], "<b>Anı yazarken aşağıdakilerden hangisi <u>yapılmamalıdır</u>?</b>",
  ["Yaşanmamış olayları gerçekmiş gibi uydurarak anlatmak", "Geçmişte yaşanan olayı birinci kişi ağzından anlatmak", "Olayın yaşandığı yeri ve zamanı belirtmek", "O anki duygularını aktarmak"], "Gerçeklik.",
  {"B": "Yapılır.", "C": "Yapılır.", "D": "Yapılır."}, "K16 olumsuz anı"))
S.append(t("O", ["tür belirleme"], "\"14 Kasım, Perşembe\nBugün matematik sınavım vardı. Sabah çok heyecanlıydım ama sorular kolay geldi. Akşam annemle kek yaptık.\"\n\n<b>Bu metin hangi türe örnektir?</b>",
  ["Günlük", "Anı", "Haber", "Biyografi"], "Tarih, bugün.",
  {"B": "Bugün.", "C": "Öznel.", "D": "Değil."}, "K17 tür belirleme"))
S.append(t("Z", ["haber düzeltme"], "\"Okulumuzda bir etkinlik yapıldı ve çok güzeldi.\"\n\n<b>Bu haber cümlesini 5N1K'ye göre en iyi geliştiren seçenek hangisidir?</b>",
  ["Okulumuz öğrencileri, 3 Mayıs Cuma günü spor salonunda düzenlenen kitap şenliğinde, kütüphaneye destek amacıyla 500 kitap topladı.", "Okulumuzda çok güzel bir etkinlik yapıldı, herkes çok mutlu oldu.", "Etkinlik çok güzeldi; bence her yıl yapılmalı.", "Bir etkinlik yapıldı ve bitti."], "5N1K.",
  {"B": "Öznel.", "C": "Görüş.", "D": "Eksik."}, "K18 haber geliştirme"))
S.append(t("K", ["anı-günlük farkı"], "<b>Anıyı günlükten ayıran en belirgin özellik hangisidir?</b>",
  ["Olayların üzerinden zaman geçtikten sonra yazılması", "Birinci kişi ağzından yazılması", "Gerçek olaylara dayanması", "Yazarın duygularını içermesi"], "Zaman.",
  {"B": "Ortak.", "C": "Ortak.", "D": "Ortak."}, "K19 tür farkı"))
S.append(t("O", ["uzun şıklı"], "<b>Haber, günlük ve anı yazarken doğru tutumu bir arada veren seçenek hangisidir?</b>",
  ["Haberde güncel olayı 5N1K'ye göre nesnel dille ve en önemli bilgiden başlayarak yazar; günlükte tarih atarak o gün yaşadıklarını içtenlikle anlatır; anıda geçmişte yaşadığı gerçek bir olayı, zaman geçtikten sonra birinci kişi ağzından duygularıyla aktarır.", "Üç türü de aynı biçimde, kişisel görüşlerle yazar.", "Haberi birinci kişi ağzından, günlüğü nesnel dille yazar.", "Anıda uydurma olaylar kullanır."], "Tür bilinci.",
  {"B": "Ayrım yok.", "C": "Ters.", "D": "Uydurma."}, "K20 türlere göre yazma"))
O = []
O.append(om("K", "V14", [("a", "Karelerden Defne'nin gezi anısıyla ilgili olanları doğru sıraya koyunuz.", "2-3-4", 4), ("b", "Bu gezi için Defne'nin ağzından üç cümlelik bir anı yazınız.", "Uygun", 8)], "a ve b doğru: 12 puan.", "a 4; b 8."))
O.append(om("O", "V15", [("a", "Okul sitesindeki habere uygun bir manşet yazınız.", "Uygun", 3), ("b", "Görseldeki olayı 5N1K sorularını yanıtlayan bir haber girişiyle yazınız.", "Uygun", 9)], "a ve b doğru: 12 puan.", "a 3; b 9."))
O.append(om("O", "V11", [("a", "Kutudaki nesnelerden birini seçerek ninenin ağzından kısa bir anı yazınız.", "Uygun", 9), ("b", "Anınızda kullandığınız iki zaman ifadesini belirtiniz.", "Yıllar önce, o gün vb.", 3)], "a ve b doğru: 12 puan.", "a 9; b 3."))
O.append(om("Z", "V04", [("a", "En çok ve en az yazılan türleri sayılarıyla yazınız.", "Günlük 34, mektup 9", 5), ("b", "Günlüğün en çok yazılmasının nedenine ilişkin görüşünüzü yazınız.", "Kişisel, kolay, her gün", 6)], "a ve b doğru: 11 puan.", "a 5; b 6.", tur="grafik"))
O.append(M("Z", "metin", "Okulunuzda yakın zamanda yapılan bir etkinliği önce okul gazetesi için kısa bir haber (başlık ve 5N1K ile), ardından aynı günü kendi günlüğünüze yazar gibi iki ayrı metin olarak yazınız.",
  [], "Ölçütlerin tamamı: 53 puan.", "Haber: başlık ve 5N1K (16), nesnel dil (8); günlük: tarih ve birinci kişi (10), içten anlatım (8); yazım (11).", "Metin yok.",
  puan=53, beklenen="Aynı olayın haber ve günlük biçimleri.", cevap_mm=140))
bitir(8, K, MET, H, "T8_4_12", "Haber, günlük, anı", S, O, kok)
