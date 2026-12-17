"""8 · T.8.3.17 · Ana fikir / ana duygu."""
import sys; sys.path.insert(0, "/home/user/repo/ortaokul_turkce/_uretim")
from ortak8s import *
K = "T.8.3.17"; MET = "Metnin ana fikrini/ana duygusunu belirler."; H = "2. Tema · ana fikir ve ana duygu"
TARIF = plan(K); kok, SET, V, W = kur(8, K, TARIF, {}); D = betim(K)
ILKE = "Ana fikir, yazarın metin aracılığıyla okura vermek istediği temel iletidir; \"Yazar bize ne demek istiyor?\" sorusunun cevabıdır ve genellikle bir yargı cümlesiyle ifade edilir. Ana duygu, özellikle şiirde baskın olan duygudur (sevgi, özlem, hüzün vb.). Ana fikir konudan ve yardımcı fikirlerden ayrıdır; metnin bütününü kapsar."
q, t = yapici(K, ILKE, "ana fikir ve ana duygu", D, V)
om = lambda z, v, g, tam, kis, tur="resim": M(z, tur, R + D[v].strip(), g, tam, kis, "Yanıt yok.", **W(v))
S = []
S.append(q("K", ["yüzler"], "V01", "\"Yıllardır görmediğim köyümün kokusu burnumda tütüyor; o patika yollara, o çeşme başına bir kez daha dönebilmek için neler vermezdim.\"", "<b>Bu metnin ana duygusu görseldeki yüzlerden hangisiyle ifade edilir?</b>",
  ["Özlem", "Öfke", "Korku", "Şaşkınlık"], "Burnumda tütmek.",
  {"B": "Değil.", "C": "Değil.", "D": "Değil."}, "K1 ana duygu"))
S.append(q("O", ["emek"], "V02", "\"İlkbaharda toprağı sürüp tohumu eken çiftçi, aylarca sabırla bekledi. Yaz geldiğinde tarlası altın sarısı başaklarla doldu.\"", "<b>Görselle de desteklenen bu metnin ana fikri hangisidir?</b>",
  ["Emek ve sabır, sonunda karşılığını verir.", "Buğday yazın sararır.", "Çiftçiler ilkbaharda tohum eker.", "Traktör tarımı kolaylaştırır."], "İleti.",
  {"B": "Ayrıntı.", "C": "Ayrıntı.", "D": "Yok."}, "K2 ana fikir emek"))
S.append(q("Z", ["özlem"], "V03", "\"Nine, solgun ışığın düştüğü salonda, gurbetteki oğlunun fotoğrafını göğsüne bastırdı. Duvardaki saat, sessizliğin içinde ağır ağır çalışıyordu.\"", "<b>Bu metinde sezdirilen ana duygu ve bunu destekleyen ayrıntı hangisidir?</b>",
  ["Özlem; fotoğrafın göğse bastırılması", "Sevinç; solgun ışık", "Öfke; saatin çalışması", "Korku; sessizlik"], "Gurbet.",
  {"B": "Değil.", "C": "Değil.", "D": "Değil."}, "K3 duygu-kanıt"))
S.append(q("K", ["sevinç"], "V04", "", "<b>Görseldeki anı anlatan bir metnin baskın duygusu hangisi olur?</b>",
  ["Başarının getirdiği sevinç", "Kaybetmenin hüznü", "Yalnızlık", "Kıskançlık"], "Kupa.",
  {"B": "Ters.", "C": "Değil.", "D": "Değil."}, "K4 görsel duygu"))
S.append(q("O", ["sütun"], "V05", "", "<b>Grafiğe göre aşağıdakilerden hangisi <u>söylenemez</u>?</b>",
  ["Şiirlerin yarısından fazlasında sevgi duygusu baskındır.", "En az işlenen ana duygu hüzündür.", "Özlem ve umut duygularının toplamı sevgiden fazladır.", "Kitapta dört farklı ana duygu işlenmiştir."], "10/30.",
  {"B": "5.", "C": "15>10.", "D": "Doğru."}, "K5 grafik olumsuz", tur="grafikli"))
S.append(q("Z", ["iş birliği"], "V06", "\"Can, koliyi ne kadar zorlasa da yerinden kıpırdatamadı. Emre ile Ali yanına gelince koli tüy gibi hafifledi.\"", "<b>Bu metnin ana fikri hangisidir?</b>",
  ["Birlikte çalışmak zor işleri kolaylaştırır.", "Koliler çok ağırdır.", "Can çok güçsüzdür.", "Taşınma zahmetli bir iştir."], "İleti.",
  {"B": "Ayrıntı.", "C": "Yargı yanlış.", "D": "Konu."}, "K6 ana fikir dayanışma"))
S.append(q("K", ["paylaşma"], "V07", "\"Ali yağmurda şemsiyesiz kalan Elif'i görünce hiç düşünmeden şemsiyesini onunla paylaştı. İkisi de biraz ıslandı ama yüzlerindeki gülümseme hiç eksilmedi.\"\n\nI. Paylaşmak insanı mutlu eder.\nII. Yağmurda şemsiye taşımak gerekir.\nIII. Yardımlaşma, küçük zorlukları önemsiz kılar.", "<b>Metinden çıkarılabilecek ana fikir ifadeleri hangileridir?</b>",
  ["I ve III", "Yalnız I", "I ve II", "II ve III"], "II ayrıntı/öğüt dışı.",
  {"B": "III de.", "C": "II değil.", "D": "II değil."}, "K7 öncüllü ana fikir"))
S.append(q("O", ["pasta"], "V08", "", "<b>Grafiğe göre öğrencilerin ana fikri bulurken en çok yararlandığı ipucu ve bunun nedeni hangisi olabilir?</b>",
  ["Son paragraf; yazarlar sonuç bölümünde iletiyi çoğunlukla toparlayarak verir.", "Başlık; ana fikir her zaman başlıkta yazar.", "İlk paragraf; metnin ana fikri her zaman ilk cümledir.", "Tekrar eden sözcükler; en sık kullanılan ipucudur."], "%40.",
  {"B": "%20; her zaman değil.", "C": "%25.", "D": "%15."}, "K8 pasta neden", tur="grafikli"))
S.append(q("Z", ["gerilim"], "V09", "\"Fenerin titrek ışığı ağaçların arasında kayboluyordu. Can'ın kalbi küt küt atıyor, her çıtırtıda irkiliyordu. Karanlığın içinden iki parlak göz ona bakıyordu.\"", "<b>Bu metnin ana duygusu hangisidir?</b>",
  ["Korku", "Sevinç", "Özlem", "Hayranlık"], "Kalp, irkilme.",
  {"B": "Değil.", "C": "Değil.", "D": "Değil."}, "K9 ana duygu korku"))
S.append(q("K", ["sabır"], "V10", "", "<b>Görseldeki aşamaları anlatan bir metnin ana fikri en uygun biçimde hangisi olur?</b>",
  ["Büyük başarılar zamanla ve sabırla elde edilir.", "Kum saati zamanı ölçer.", "Ağaçlar saksıda yetiştirilir.", "Tohumlar çabuk filizlenir."], "Kum saati+büyüme.",
  {"B": "Ayrıntı.", "C": "Ayrıntı.", "D": "Ters."}, "K10 görsel ana fikir"))
S.append(q("O", ["masa"], "V11", "", "<b>Görseldeki masa benzetmesiyle ana fikir ve yardımcı fikirler hakkında anlatılmak istenen hangisidir?</b>",
  ["Yardımcı fikirler ana fikri destekleyip ayakta tutar.", "Ana fikir, yardımcı fikirlerden biridir.", "Yardımcı fikirler ana fikirden bağımsızdır.", "Bir metinde yalnızca bir yardımcı fikir olur."], "Ayaklar.",
  {"B": "Değil.", "C": "Ters.", "D": "Dört ayak."}, "K11 benzetme yorum"))
S.append(q("Z", ["vatan"], "V12", "\"Dedem tepedeki bayrağa bakarken gözleri doldu: 'Bu toprakları bize bırakanlar canlarını verdi evlat; sen de onu korumak için çalışacaksın.' dedi.\"", "<b>Bu metnin ana duygusu ve ana fikri sırasıyla hangisidir?</b>",
  ["Vatan sevgisi – Vatanı korumak her neslin görevidir.", "Hüzün – Bayraklar rüzgârda dalgalanır.", "Korku – Tepeler tehlikelidir.", "Özlem – Dedeler eskiyi özler."], "Duygu+ileti.",
  {"B": "Ayrıntı.", "C": "Değil.", "D": "Değil."}, "K12 duygu ve fikir birlikte"))
S.append(q("K", ["eğri"], "V13", "", "<b>Grafiğe göre hikâyede kahramanın duygu durumuyla ilgili hangisi doğrudur?</b>",
  ["Hikâye mutlu başlar, ortada üzücü olaylar yaşanır ve en mutlu biçimde sona erer.", "Kahraman baştan sona üzgündür.", "Kahramanın en mutsuz olduğu bölüm son bölümdür.", "Kahramanın duygusu hiç değişmez."], "4,2,-3,-4,1,5.",
  {"B": "Değil.", "C": "4. bölüm.", "D": "Değişir."}, "K13 duygu eğrisi", tur="grafikli"))
S.append(t("O", ["yer"], "\"(I) Kitaplar insanı farklı dünyalara götürür. (II) Bir romanla Afrika'nın çöllerinde dolaşabilir, bir bilim kitabıyla uzaya çıkabiliriz. (III) Şiirler ise duygularımızı zenginleştirir. (IV) Kısacası okumak, insanın ufkunu genişletir.\"\n\n<b>Bu metnin ana fikri numaralı cümlelerden hangisinde verilmiştir?</b>",
  ["IV", "I", "II", "III"], "Kısacası.",
  {"B": "Giriş.", "C": "Örnek.", "D": "Yardımcı."}, "K14 ana fikir cümlesi yeri"))
S.append(t("Z", ["yardımcı fikir"], "\"Spor yapmak sağlığımız için çok önemlidir. Spor kaslarımızı güçlendirir, kalbimizi korur. Ayrıca stresimizi azaltır ve uykumuzu düzenler.\"\n\n<b>Bu metinde aşağıdakilerden hangisi ana fikir değil, yardımcı fikirdir?</b>",
  ["Spor stresi azaltır.", "Spor yapmak sağlık için çok önemlidir.", "Düzenli spor yapmak gerekir.", "Sağlıklı bir yaşam için spor şarttır."], "Destek.",
  {"B": "Ana fikir.", "C": "Ana fikre yakın.", "D": "Ana fikre yakın."}, "K15 yardımcı fikir ayrımı"))
S.append(t("K", ["olumsuz"], "\"Bir damla su küçücüktür; ama damlalar birleştiğinde dereleri, ırmakları, denizleri oluşturur. İnsanların küçük iyilikleri de birleştiğinde dünyayı güzelleştirir.\"\n\n<b>Bu metnin ana fikri aşağıdakilerden hangisi <u>olamaz</u>?</b>",
  ["Denizler ırmaklardan oluşur.", "Küçük iyilikler birleşince büyük etkiler yaratır.", "Her iyilik, ne kadar küçük olursa olsun, değerlidir.", "Birlikte yapılan küçük işler dünyayı güzelleştirir."], "Bilgi, ileti değil.",
  {"B": "Olur.", "C": "Olur.", "D": "Olur."}, "K16 olumsuz ana fikir"))
S.append(t("O", ["şiir"], "\"Annemin elleri, sıcacık bir yuva / Saçlarında bahar, gözlerinde dua / Ne zaman üşüsem, sarar beni / Annem, en güzel sığınak dünyada\"\n\n<b>Bu dizelerde baskın olan ana duygu hangisidir?</b>",
  ["Anne sevgisi", "Kıskançlık", "Pişmanlık", "Korku"], "Sevgi.",
  {"B": "Değil.", "C": "Değil.", "D": "Değil."}, "K17 şiirde ana duygu"))
S.append(t("Z", ["atasözü"], "\"Oğuz, sınava bir gün kala çalışmaya başladı; ancak konuların çokluğu karşısında çaresiz kaldı. Ödevlerini her gün düzenli yapan Ayşe ise sınava rahatça girdi.\"\n\n<b>Bu metnin ana fikrini en iyi karşılayan atasözü hangisidir?</b>",
  ["Bugünün işini yarına bırakma.", "Bir elin nesi var, iki elin sesi var.", "Sütten ağzı yanan yoğurdu üfleyerek yer.", "Komşu komşunun külüne muhtaçtır."], "Erteleme.",
  {"B": "Değil.", "C": "Değil.", "D": "Değil."}, "K18 ana fikir-atasözü"))
S.append(t("K", ["konu-fikir"], "\"Teknolojinin hızla gelişmesi hayatımızı kolaylaştırdı. Ancak ekran başında geçirdiğimiz uzun saatler, ailemizle ve arkadaşlarımızla yüz yüze iletişimimizi azalttı.\"\n\n<b>Bu metnin konusu ve ana fikri sırasıyla hangisidir?</b>",
  ["Teknolojinin sosyal hayata etkisi – Teknoloji kolaylık sağlasa da yüz yüze iletişimi zayıflatmaktadır.", "Ekranlar – Ekranlar büyüktür.", "Aile – Aileler kalabalıktır.", "Teknolojinin tarihi – Teknoloji eskidir."], "Ayrım.",
  {"B": "Yanlış.", "C": "Yanlış.", "D": "Yanlış."}, "K19 konu-ana fikir çifti"))
S.append(t("O", ["uzun şıklı"], "<b>Bir metnin ana fikrini belirlemeye çalışan öğrencinin izlemesi gereken en uygun yol hangisidir?</b>",
  ["Metni bütünüyle okuyup konusunu belirler; ardından \"Yazar bu konuyla bize ne söylemek istiyor?\" sorusunu sorar, giriş ve sonuç paragraflarındaki yargılara, tekrar eden düşüncelere dikkat ederek metnin bütününü kapsayan bir iletiyi tek cümlede ifade eder.", "Yalnızca metnin başlığını ana fikir olarak yazar.", "Metindeki ilk örneği ana fikir sayar.", "En uzun cümleyi seçer."], "Süreç.",
  {"B": "Eksik.", "C": "Yardımcı.", "D": "Rastgele."}, "K20 ana fikir bulma yolu"))
O = []
O.append(om("K", "V14", [("a", "İki paneli karşılaştıran iki cümle yazınız.", "Uygun", 6), ("b", "Bu karşılaştırmadan çıkan ana fikri yazınız.", "Birlikte zaman geçirmek ekrandan değerlidir", 6)], "a ve b doğru: 12 puan.", "a 6; b 6."))
O.append(om("O", "V15", [("a", "Görseli anlatan üç cümlelik bir paragraf yazınız.", "Uygun", 6), ("b", "Paragrafınızın ana fikrini yazınız.", "Okumak ufku genişletir", 6)], "a ve b doğru: 12 puan.", "a 6; b 6."))
O.append(om("O", "V11", [("a", "\"Ağaç dikmenin önemi\" konusunda masanın tablasına bir ana fikir yazınız.", "Uygun", 4), ("b", "Masanın dört ayağına bu ana fikri destekleyen dört yardımcı fikir yazınız.", "Oksijen, gölge, toprak, canlılar", 8)], "a ve b doğru: 12 puan.", "a 4; b 8."))
O.append(om("Z", "V13", [("a", "Kahramanın en mutsuz ve en mutlu olduğu bölümleri yazınız.", "4. bölüm, 6. bölüm", 5), ("b", "Grafiğe uygun bir ana fikir öneriniz.", "Zorluklardan sonra mutluluk gelir", 6)], "a ve b doğru: 11 puan.", "a 5; b 6.", tur="grafik"))
O.append(M("Z", "metin", "\"Dürüstlük\" konusunda bir ana fikir belirleyiniz ve bu ana fikri en az iki yardımcı fikirle destekleyen üç paragraflık bir yazı yazınız. Yazınızda ana fikri hangi paragrafta ve hangi cümlede verdiğinizi belirtiniz; yazınızda baskın olan duyguyu da yazınız.",
  [], "Ölçütlerin tamamı: 53 puan.", "Açık ana fikir (14); iki yardımcı fikir (14); ana fikir yeri ve duygu (12); bütünlük ve yazım (13).", "Metin yok.",
  puan=53, beklenen="Ana fikri belirgin, yardımcı fikirlerle desteklenmiş yazı.", cevap_mm=140))
bitir(8, K, MET, H, "T8_3_17", "Ana fikir ve ana duygu", S, O, kok)
