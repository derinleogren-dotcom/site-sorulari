"""8 · T.8.3.26 · Metin türleri."""
import sys; sys.path.insert(0, "/home/user/repo/ortaokul_turkce/_uretim")
from ortak8s import *
K = "T.8.3.26"; MET = "Metin türlerini ayırt eder."; H = "2. Tema · metin türleri"
TARIF = plan(K); kok, SET, V, W = kur(8, K, TARIF, {}); D = betim(K)
ILKE = "Köşe yazısı: gazete/dergide yazarın güncel konularda kişisel görüşlerini paylaştığı yazı. Makale: bir görüşü kanıtlarla, bilimsel ve nesnel biçimde savunan yazı. Deneme: yazarın herhangi bir konuda kesin yargıya varmadan, samimi ve öznel düşüncelerini paylaştığı yazı. Roman: çok olaylı, geniş zamana yayılan, çok kişili uzun anlatı. Destan: bir milletin hayatını derinden etkileyen olayları olağanüstü kahramanlarla anlatan, ilk ürünleri sözlü olan anlatı."
q, t = yapici(K, ILKE, "metin türleri", D, V)
om = lambda z, v, g, tam, kis, tur="resim": M(z, tur, R + D[v].strip(), g, tam, kis, "Yanıt yok.", **W(v))
S = []
S.append(q("K", ["kartlar"], "V01", "", "<b>Görseldeki kartlar sırasıyla (1-5) hangi türleri temsil eder?</b>",
  ["köşe yazısı – makale – deneme – roman – destan", "makale – köşe yazısı – roman – deneme – destan", "köşe yazısı – deneme – makale – destan – roman", "deneme – makale – köşe yazısı – roman – destan"], "Simgeler.",
  {"B": "1-2 ters.", "C": "Değil.", "D": "Değil."}, "K1 kart eşleme"))
S.append(q("O", ["gazete"], "V02", "\"Şehrimizde bisiklet yolları artık bir lüks değil, zorunluluktur. Ben her sabah işe giderken trafikte boğulan insanları gördükçe bunu daha iyi anlıyorum.\"", "<b>Gazete sayfasının sağındaki dar sütunda yer alabilecek bu yazının türü hangisidir?</b>",
  ["Köşe yazısı", "Destan", "Roman", "Makale"], "Güncel, kişisel.",
  {"B": "Değil.", "C": "Değil.", "D": "Kaynak yok."}, "K2 köşe yazısı"))
S.append(q("Z", ["dergi"], "V03", "", "<b>Görseldeki dergi sayfasının makale olduğunu gösteren en güçlü ipucu hangisidir?</b>",
  ["Grafik ve kaynakça ile bilgilerin kanıtlanması", "Sayfanın iki sütun olması", "Başlığının olması", "Yanında bir insan bulunması"], "Kanıt, kaynak.",
  {"B": "Biçim.", "C": "Her türde.", "D": "İlgisiz."}, "K3 makale ipucu"))
S.append(q("K", ["roman"], "V04", "", "<b>Zeynep'in okuduğu kalın kitabın roman olduğu düşünülürse bu türle ilgili hangisi doğrudur?</b>",
  ["Çok sayıda kişi ve olayın geniş bir zamana yayıldığı uzun bir anlatıdır.", "Tek bir olayı kısa bir zaman diliminde anlatır.", "Kanıtlarla bilimsel bir görüş savunur.", "Gazetelerde günlük olarak yayımlanır."], "Roman.",
  {"B": "Öykü.", "C": "Makale.", "D": "Köşe."}, "K4 roman özelliği"))
S.append(q("O", ["destan"], "V05", "\"Ergenekon'dan çıkış yolunu bulamayan Türkler, demir dağı eritti; bir bozkurt onlara yol gösterdi ve oba yeniden bozkıra yayıldı.\"", "<b>Bu metnin destan olduğunu gösteren özellikler hangileridir?</b>",
  ["Milletin hayatını etkileyen bir olayı olağanüstü unsurlarla anlatması", "Yazarın kişisel düşüncelerini samimi bir dille paylaşması", "Bilimsel kaynaklara dayanması", "Güncel bir konuyu ele alması"], "Ergenekon.",
  {"B": "Deneme.", "C": "Makale.", "D": "Köşe."}, "K5 destan özelliği"))
S.append(q("Z", ["deneme"], "V06", "\"Ağaçlara bakınca hep düşünürüm: Onlar da bizim gibi yaşlanıyor mu, yoksa her bahar yeniden mi doğuyorlar? Belki de bilmemek daha güzeldir.\"", "<b>Bu metnin türü ve buna kanıt olan özellik hangisidir?</b>",
  ["Deneme; yazar kesin yargıya varmadan kişisel düşüncelerini samimi bir dille paylaşıyor.", "Makale; görüş bilimsel kanıtlarla savunuluyor.", "Destan; olağanüstü kahramanlar var.", "Roman; çok sayıda olay ve kişi var."], "Belki.",
  {"B": "Kanıt yok.", "C": "Yok.", "D": "Yok."}, "K6 deneme özelliği"))
S.append(q("K", ["sütun"], "V07", "", "<b>Grafiğe göre aşağıdakilerden hangisi <u>söylenemez</u>?</b>",
  ["Destan, en az ödünç alınan türdür.", "En çok roman türünde kitap ödünç alınmıştır.", "Deneme, makale derlemesinden daha çok ödünç alınmıştır.", "Toplam 210 kitap ödünç alınmıştır."], "Köşe 15.",
  {"B": "120.", "C": "30>20.", "D": "210."}, "K7 grafik olumsuz", tur="grafikli"))
S.append(q("O", ["pasta"], "V08", "", "<b>Grafiğe göre okul gazetesinde kişisel düşüncelere dayanan yazılar (köşe yazısı ve deneme) toplamda ne kadar yer tutar?</b>",
  ["%45", "%35", "%20", "%55"], "25+20.",
  {"B": "Haber.", "C": "Tek tür.", "D": "Yanlış."}, "K8 pasta toplam", tur="grafikli"))
S.append(q("Z", ["ozan"], "V10", "\"Ozan, sazını çalarak dedelerin kahramanlıklarını kuşaktan kuşağa anlatıyordu.\"\n\nI. Destanların ilk ürünleri sözlü olarak oluşmuştur.\nII. Destanlar ozanlar aracılığıyla nesilden nesile aktarılmıştır.\nIII. Destanlar ilk olarak gazetelerde yayımlanmıştır.", "<b>Görsel ve metinden hangi yargılara ulaşılabilir?</b>",
  ["I ve II", "Yalnız I", "I ve III", "II ve III"], "III yanlış.",
  {"B": "II de.", "C": "III yanlış.", "D": "III yanlış."}, "K9 öncüllü destan"))
S.append(q("K", ["bilim insanı"], "V11", "", "<b>Görseldeki bilim insanının yazacağı metin büyük olasılıkla hangi türdedir ve hangi özelliği taşır?</b>",
  ["Makale; görüşünü verilerle ve kaynaklarla kanıtlar.", "Deneme; kesin yargıya varmadan samimi bir dille konuşur.", "Destan; olağanüstü kahramanları anlatır.", "Roman; geniş bir zamana yayılan olayları anlatır."], "Grafik, kaynak.",
  {"B": "Değil.", "C": "Değil.", "D": "Değil."}, "K10 görselden tür"))
S.append(q("O", ["kapaklar"], "V12", "", "<b>Rafta kurt silueti olan kapağın temsil ettiği türle ilgili hangisi doğrudur?</b>",
  ["Milletin ortak geçmişine ait olağanüstü olayları anlatır.", "Günlük gazete yazılarından oluşur.", "Bilimsel verilere dayanır.", "Yazarın kişisel düşüncelerinden oluşur."], "Destan.",
  {"B": "Köşe.", "C": "Makale.", "D": "Deneme."}, "K11 kapaktan tür"))
S.append(q("Z", ["yatay"], "V13", "", "<b>Grafiğe göre okuma süresiyle ilgili en doğru çıkarım hangisidir?</b>",
  ["Uzun anlatı türleri en çok okuma süresi gerektirirken köşe yazısı en kısa sürede okunur.", "Makale okumak romandan uzun sürer.", "Deneme ile köşe yazısının okuma süresi eşittir.", "Destan en kısa sürede okunan türdür."], "600/5.",
  {"B": "Ters.", "C": "15/5.", "D": "120."}, "K12 yatay çıkarım", tur="grafikli"))
S.append(q("K", ["kahvaltı"], "V14", "\"Babam her sabah ilk iş, gazetenin arka sayfasındaki sevdiği yazarın yazısını okur; yazarın o günkü olaylara bakışını merak eder.\"", "<b>Babanın okuduğu yazının türü hangisidir?</b>",
  ["Köşe yazısı", "Destan", "Roman", "Deneme kitabı"], "Gazete, güncel.",
  {"B": "Değil.", "C": "Değil.", "D": "Gazete."}, "K13 bağlamdan tür"))
S.append(t("O", ["makale-deneme"], "<b>Makale ile deneme arasındaki temel fark hangisidir?</b>",
  ["Makalede görüş kanıtlarla savunulur; denemede yazar kesin yargıya varmadan kişisel düşüncelerini paylaşır.", "Makale şiir biçiminde yazılır, deneme düzyazıdır.", "Deneme yalnızca gazetelerde yayımlanır.", "İkisi arasında hiçbir fark yoktur."], "Kanıt/samimiyet.",
  {"B": "Yanlış.", "C": "Yanlış.", "D": "Yanlış."}, "K14 makale-deneme farkı"))
S.append(t("Z", ["metin"], "\"Yapılan araştırmalar, günde 30 dakika yürüyüşün kalp hastalığı riskini %20 azalttığını göstermektedir (Sağlık Bakanlığı, 2022). Bu nedenle düzenli yürüyüş, sağlıklı yaşamın vazgeçilmez bir parçası olmalıdır.\"\n\n<b>Bu metnin türü hangisidir?</b>",
  ["Makale", "Destan", "Deneme", "Roman"], "Kaynak, veri.",
  {"B": "Değil.", "C": "Kanıt var.", "D": "Değil."}, "K15 metinden makale"))
S.append(t("K", ["olumsuz"], "<b>Romanla ilgili aşağıdakilerden hangisi <u>yanlıştır</u>?</b>",
  ["Genellikle tek bir olayı birkaç saatlik bir zaman diliminde anlatır.", "Çok sayıda kişi ve olay içerir.", "Olaylar geniş bir zamana yayılır.", "Uzun bir anlatı türüdür."], "Ters.",
  {"B": "Doğru.", "C": "Doğru.", "D": "Doğru."}, "K16 olumsuz roman"))
S.append(t("O", ["deneme cümle"], "\"Mutluluk nedir? Bence küçük şeylerdedir; bir fincan çayda, bir dostun gülümsemesinde... Ama siz başka türlü düşünebilirsiniz, buna da saygım var.\"\n\n<b>Bu metnin deneme türünde olduğunu gösteren ifade hangisidir?</b>",
  ["\"Ama siz başka türlü düşünebilirsiniz, buna da saygım var.\"", "\"Mutluluk nedir?\"", "\"bir fincan çayda\"", "\"bir dostun gülümsemesinde\""], "Kesin yargı yok.",
  {"B": "Soru.", "C": "Örnek.", "D": "Örnek."}, "K17 deneme ipucu"))
S.append(t("Z", ["köşe-makale"], "<b>Köşe yazısını makaleden ayıran özellik hangisidir?</b>",
  ["Güncel konuları yazarın kişisel bakışıyla, daha samimi bir dille ele alması", "Her zaman bilimsel kaynakça içermesi", "Olağanüstü kahramanları anlatması", "Yüzlerce sayfadan oluşması"], "Güncel, kişisel.",
  {"B": "Makale.", "C": "Destan.", "D": "Roman."}, "K18 köşe-makale farkı"))
S.append(t("K", ["tür eşleme"], "\"(1) Oğuz Kağan'ın doğumu ve fetihleri (2) Gazetedeki 'Şehrin Gündemi' sütunu (3) Çalıkuşu (4) 'İklim Değişikliğinin Tarıma Etkileri' başlıklı kaynakçalı yazı\"\n\n<b>Numaralı metinlerin türleri sırasıyla hangisidir?</b>",
  ["destan – köşe yazısı – roman – makale", "roman – köşe yazısı – destan – makale", "destan – makale – roman – köşe yazısı", "destan – köşe yazısı – makale – roman"], "Sıra.",
  {"B": "1-3 ters.", "C": "2-4 ters.", "D": "3-4 ters."}, "K19 dörtlü eşleme"))
S.append(t("O", ["uzun şıklı"], "<b>Okuduğu bir metnin türünü belirlemeye çalışan öğrencinin izlemesi gereken en uygun yol hangisidir?</b>",
  ["Metnin amacına (bilgi verme, görüş savunma, düşünce paylaşma, olay anlatma), yayımlandığı yere, uzunluğuna, kanıt ve kaynak kullanıp kullanmadığına, dilinin öznel ya da nesnel oluşuna ve olayların olağan ya da olağanüstü olmasına bakarak türün özellikleriyle karşılaştırır.", "Yalnızca metnin başlığına bakar.", "Metnin uzunluğu ne olursa olsun her metni roman sayar.", "Metnin yazarının adını öğrenmekle yetinir."], "Süreç.",
  {"B": "Eksik.", "C": "Yanlış.", "D": "Eksik."}, "K20 tür belirleme yolu"))
O = []
O.append(om("K", "V09", [("a", "Tablonun sütunlarını 'Amaç', 'Dil', 'Yayımlandığı yer' olarak düşünüp beş türden üçünü doldurunuz.", "Uygun", 8), ("b", "İki türün temel farkını bir cümleyle yazınız.", "Uygun", 4)], "a ve b doğru: 12 puan.", "a 8; b 4."))
O.append(om("O", "V15", [("a", "Zaman şeridindeki dört aşamanın temsil ettiği türleri yazınız.", "Destan, roman, köşe yazısı, blog", 6), ("b", "Metin türlerinin değişiminde iletişim araçlarının etkisini açıklayınız.", "Sözlü → matbu → gazete → dijital", 6)], "a ve b doğru: 12 puan.", "a 6; b 6."))
O.append(om("O", "V06", [("a", "Görseldeki dede gibi bir deneme yazarı olarak \"ağaçlar\" konusunda iki cümle yazınız.", "Samimi, öznel", 6), ("b", "Yazdığınız cümlelerin deneme özelliklerini gösteren iki ipucunu belirtiniz.", "Ben dili, kesin yargı yok", 6)], "a ve b doğru: 12 puan.", "a 6; b 6."))
O.append(om("Z", "V07", [("a", "En çok ve en az ödünç alınan türleri sayılarıyla yazınız.", "Roman 120, köşe yazısı 15", 5), ("b", "Romanın en çok tercih edilmesinin olası nedenini açıklayınız.", "Olay örgüsü, sürükleyicilik", 6)], "a ve b doğru: 11 puan.", "a 5; b 6.", tur="grafik"))
O.append(M("Z", "metin", "\"Okumak\" konusunu iki farklı türde ele alınız: önce bir deneme paragrafı, ardından bir köşe yazısı paragrafı yazınız. Ardından iki paragrafınızı dil, amaç ve yayımlanacağı yer bakımından karşılaştırınız.",
  [], "Ölçütlerin tamamı: 53 puan.", "Deneme paragrafı (14); köşe yazısı paragrafı (14); karşılaştırma (15); yazım (10).", "Metin yok.",
  puan=53, beklenen="Aynı konuda deneme ve köşe yazısı ile karşılaştırma.", cevap_mm=140))
bitir(8, K, MET, H, "T8_3_26", "Metin türleri", S, O, kok)
