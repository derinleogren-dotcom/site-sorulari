"""6 · T.K.6.7 · Yaratıcı konuşma yapabilme · Test 01 (20) + OYSS 01 (5)."""
import sys; sys.path.insert(0, "/mnt/project-files/ortaokul_turkce/_calisma/gen5")
from ortak5 import *
K = "T.K.6.7"; MET = "Yaratıcı konuşma yapabilme"
H = "2. Tema Millî Kültürümüz · 7-12. hafta · yaratıcı konuşma"
ETIKETLI = {"V04": None}
TARIF = {
 "V01": "Sahnede mikrofon yanında Defne; perdede bir at, atın konuşma balonunda kar tanesi ve Türk bayrağı.",
 "V02": "Üç kart: gözlü ve ağızlı tahta tekerlek; yüzlü madalya; gözlü çadır.",
 "V03": "Can 3x3 simge tablosunu gösteriyor: üst sıra nine, asker, çocuk; orta sıra dağ, köy evi, kale; alt sıra mektup, madalya, sandık; sol sütundaki nine, dağ ve mektup turuncu çerçeveli.",
 "V04": "Üç numaralı panel: 1 çocuk ve ses dalgalı at; 2 çocuk ve rüzgâr çizgileri, kar taneleri; 3 çocuk, patlama yıldızı ve top.",
 "V05": "Yatay sütun grafik: yaratıcı konuşmada özgünlük puanları (10 üzerinden): Can 9, Elif 6, Emre 7, Zeynep 4.",
}
kok, SET, V, W = kur(6, K, TARIF, ETIKETLI)
R = "Görseli inceleyiniz.\n\n"
AT = "Görselde Defne sahnede mikrofonun yanında durmaktadır. Arkasındaki perdede Kurtuluş Savaşı'nda cepheye mühimmat taşıyan bir at resmi vardır; atın ağzından çıkan konuşma balonunda bir kar tanesi ve Türk bayrağı bulunur. Defne konuşmasını \"Ben, karlı dağ yollarında cepheye cephane taşıyan bir atım…\" diye başlatmıştır.\n\n"
NS = "Görselde, yaratıcı konuşmada ağzından konuşulabilecek üç nesne kartı vardır: soldan sağa gözü ve ağzı çizilmiş bir kağnı tekerleği, yüzü çizilmiş eski bir madalya, kapısında gözler olan bir asker çadırı.\n\n"
ZR = "Görselde Can, \"hikâye tablosu\" adlı bir oyunla yaratıcı konuşma hazırlamaktadır. Tablonun üst sırasında kişiler (nine, asker, çocuk), orta sırasında yerler (dağ, köy evi, kale), alt sırasında nesneler (mektup, madalya, sandık) vardır. Can'ın seçtiği ve turuncu çerçeveyle işaretlenen simgeler: nine, dağ ve mektup.\n\n"
SS = "Ali yaratıcı konuşmasında farklı sesler çıkarmaktadır. 1. panelde at kişnemesi (ses dalgası ve at), 2. panelde rüzgâr uğultusu (dalgalı çizgiler ve kar taneleri), 3. panelde top sesi (patlama yıldızı ve top) vardır.\n\n"
G1 = "Grafikte, \"Bir nesnenin ağzından Kurtuluş Savaşı\" konulu yaratıcı konuşma etkinliğinde dört öğrencinin özgünlük puanları (10 üzerinden) verilmiştir."
S = []
S.append(Q("K", ["görselli", "bakış açısı", "teknik"], "resim", R + AT + "<b>Defne'nin konuşmasında kullandığı yaratıcı teknik hangisidir?</b>",
  ["Olayları bir hayvanın gözünden ve ağzından anlatmak", "Olayları tarih kitabından okumak", "Karşı görüşü çürütmek", "Konuyu istatistiklerle açıklamak"], "A", "Yaratıcı konuşmada farklı bakış açıları kullanılır.", "\"Ben… bir atım\" ifadesi atın ağzından anlatımdır.", "Doğru cevap A'dır.",
  {"B": "Karıştırılan kavram: okuma değildir.", "C": "Karıştırılan kavram: münazara tekniğidir.", "D": "Karıştırılan kavram: bilgilendirici tekniktir."}, beceri="bakış açısı", mantik="K7 bakış açısı", **V("V01")))
S.append(Q("O", ["görselli", "bakış açısı", "içerik"], "resim", R + AT + "<b>Atın balonundaki simgelere göre Defne'nin konuşmasında yer vermesi en uygun olan hangisidir?</b>",
  ["Karlı ve soğuk yollarda vatan için zorluklara katlanılması", "Atın yarış pistinde kazandığı ödüller", "Yaz tatilinde deniz kenarında yapılan gezinti", "Atın en sevdiği yemekler"], "A", "Ögeler konuşmanın içeriğine yön verir.", "Kar tanesi soğuk ve zorluğu, bayrak vatanı gösterir.", "Doğru cevap A'dır.",
  {"B": "Doğru ama ilgisiz: simgelerle ilgisizdir.", "C": "Ters ilişki: kar soğuğu gösterir.", "D": "Doğru ama ilgisiz: konu dışıdır."}, beceri="ipuçlarından içerik", mantik="K6 içerik", **V("V01")))
S.append(Q("Z", ["görselli", "kişileştirme", "seçim"], "resim", R + NS + "Ece, \"cepheye yük taşıyan kadınların yolculuğu\"nu bir nesnenin ağzından anlatmak istemektedir.\n\n<b>Ece'nin hangi kartı seçmesi en uygundur?</b>",
  ["Kağnı tekerleği", "Madalya", "Asker çadırı", "Üçü de aynı derecede uygundur."], "A", "Kişileştirilecek nesne anlatılacak olayla ilgili seçilir.", "Kağnı, cepheye yük taşıyan kadınların aracıdır.", "Doğru cevap A'dır.",
  {"B": "Eksik adım: yolculukla doğrudan ilgili değildir.", "C": "Eksik adım: yolculuğu yaşamaz.", "D": "Aşırı genelleme: en uygunu kağnıdır."}, beceri="kişileştirme seçimi", mantik="K11 seçim", sabit_sira=True, **V("V02")))
S.append(Q("K", ["görselli", "kişileştirme", "kavram"], "resim", R + NS + "<b>Kartlardaki nesnelere göz ve ağız çizilmesi yaratıcı konuşmada hangi anlatım tekniğini düşündürür?</b>",
  ["Kişileştirme", "Karşılaştırma", "Tanımlama", "Örneklendirme"], "A", "İnsan dışı varlıklara insan özellikleri vermek kişileştirmedir.", "Nesneler konuşacak biçimde çizilmiştir.", "Doğru cevap A'dır.",
  {"B": "Karıştırılan kavram: benzerlik-farklılıktır.", "C": "Karıştırılan kavram: ne olduğunu açıklamaktır.", "D": "Karıştırılan kavram: örnek vermektir."}, beceri="kişileştirme", mantik="K8 kavram", **V("V02")))
S.append(Q("O", ["görselli", "hikâye tablosu", "kurgu"], "resim", R + ZR + "<b>Can'ın seçtiği simgelere göre kurabileceği hikâyenin en uygun başlangıcı hangisidir?</b>",
  ["\"Dağ köyündeki nine, cepheden oğlunun mektubunu yıllarca saklamıştı…\"", "\"Kaledeki asker madalyasını cebine koydu…\"", "\"Köy evindeki çocuk sandığı açtı…\"", "\"Asker dağda bir madalya buldu…\""], "A", "Kurgu, seçilen kişi, yer ve nesneyle kurulur.", "Nine, dağ ve mektup birlikte kullanılmıştır.", "Doğru cevap A'dır.",
  {"B": "Karıştırılan kavram: seçilmeyen simgelerdir.", "C": "Karıştırılan kavram: seçilmeyen simgelerdir.", "D": "Eksik adım: yalnız dağ seçilmiştir."}, beceri="kurgu ögeleri", mantik="Tip2 kurgu", **V("V03")))
S.append(Q("Z", ["görselli", "hikâye tablosu", "işlev"], "resim", R + ZR + "<b>Bu tablonun yaratıcı konuşmaya en önemli katkısı nedir?</b>",
  ["Beklenmedik ögeleri bir araya getirerek özgün bir hikâye kurmayı kolaylaştırması", "Konuşmanın süresini belirlemesi", "Dinleyicileri oylamaya çağırması", "Konuşmayı ezberlemeyi sağlaması"], "A", "Yaratıcı konuşma özgün bağlantılar kurmaktır.", "Kişi, yer ve nesne bir araya getirilir.", "Doğru cevap A'dır.",
  {"B": "Doğru ama ilgisiz: süreyle ilgisizdir.", "C": "Doğru ama ilgisiz: oylama yoktur.", "D": "Ters ilişki: kurgu doğaçlamaya dayanır."}, beceri="tekniğin katkısı", mantik="K2 katkı", **V("V03")))
S.append(Q("K", ["görselli", "ses", "eşleştirme"], "resim", R + SS + "I. \"Gece boyunca dağın tepesinde fırtına esti.\"\nII. \"Atlar yükleri sırtlayıp yola koyuldu.\"\nIII. \"Cephede ilk atış yapıldı.\"\n\n<b>Ali'nin konuşmasındaki cümleler, panellerdeki seslerle doğru eşleştirildiğinde hangisi elde edilir?</b>",
  ["I-2, II-1, III-3", "I-1, II-2, III-3", "I-3, II-1, III-2", "I-2, II-3, III-1"], "A", "Ses taklidi, anlatılan olayla uyumlu olmalıdır.", "Fırtına rüzgâr, atlar kişneme, atış top sesidir.", "Doğru cevap A'dır.",
  {"B": "Karıştırılan kavram: I ve II karışmıştır.", "C": "Karıştırılan kavram: I ve III karışmıştır.", "D": "Karıştırılan kavram: II ve III karışmıştır."}, beceri="ses-olay eşleştirme", mantik="K10 eşleştirme", sabit_sira=True, **V("V04")))
S.append(Q("O", ["görselli", "ses", "etki"], "resim", R + SS + "<b>Ali'nin ses taklitleri yapmasının dinleyiciler üzerindeki etkisi en çok nedir?</b>",
  ["Olayları canlandırarak dinleyicilerin kendilerini hikâyenin içinde hissetmesini sağlar.", "Dinleyicilerin konuyu unutmasına yol açar.", "Konuşmayı gereksiz yere uzatır.", "Dinleyicilerin dikkatini dağıtır."], "A", "Ses kullanımı konuşmayı canlı kılar.", "Sesler sahneyi dinleyicinin zihninde canlandırır.", "Doğru cevap A'dır.",
  {"B": "Ters ilişki: konuyu destekler.", "C": "Doğru ama ilgisiz: amaç uzatmak değildir.", "D": "Ters ilişki: ilgiyi artırır."}, beceri="sesin etkisi", mantik="K4 etki", **V("V04")))
S.append(Q("Z", ["görselli", "ses", "olumsuz"], "resim", R + SS + "<b>Ali'nin ses taklitlerini kullanırken yapmaması gereken hangisidir?</b>",
  ["Sesleri konuşmasının her cümlesinde, olayla ilgisi olmadan sürekli tekrarlamak", "Sesleri olayın geçtiği anda kullanmak", "Sesleri kısa ve anlaşılır tutmak", "Sesleri dinleyicileri korkutmayacak düzeyde yapmak"], "A", "Ses ögesi yerinde ve ölçülü kullanılır.", "Aşırı ve ilgisiz kullanım konuşmayı bozar.", "Doğru cevap A'dır.",
  {"B": "Ters ilişki: doğrudur.", "C": "Ters ilişki: doğrudur.", "D": "Ters ilişki: doğrudur."}, beceri="ölçülü kullanım", mantik="K3 olumsuz", **V("V04")))
S.append(Q("K", ["grafikli", "özgünlük", "veri"], "grafik", G1 + "\n\n<b>Grafiğe göre en yüksek ve en düşük özgünlük puanı arasındaki fark kaçtır?</b>",
  ["5", "3", "2", "9"], "A", "En büyük ile en küçük değer çıkarılır.", "9 − 4 = 5", "Doğru cevap A'dır.",
  {"B": "İşlem hatası: 9 − 6 alınmıştır.", "C": "İşlem hatası: 9 − 7 alınmıştır.", "D": "Grafik okuma hatası: en yüksek değerdir."}, beceri="grafik hesap", mantik="K15 hesap", sabit_sira=True, **V("V05")))
S.append(Q("O", ["grafikli", "özgünlük", "öncüllü"], "grafik", G1 + "\n\nI. Emre'nin puanı Elif'inkinden yüksektir.\nII. Zeynep'in puanı, puanların en düşüğüdür.\nIII. Can ile Zeynep'in puanları toplamı, Elif ile Emre'nin puanları toplamından fazladır.\n\n<b>Numaralanmış yargılardan hangileri grafikle desteklenir?</b>",
  ["I ve II", "Yalnız II", "II ve III", "I, II ve III"], "A", "Yargılar grafikle sınanır.", "7 > 6 (I); 4 en düşük (II); 9 + 4 = 13 = 6 + 7 (III yanlış).", "Doğru olanlar I ve II'dir.",
  {"B": "Eksik adım: I de doğrudur.", "C": "İşlem hatası: toplamlar eşittir.", "D": "İşlem hatası: III yanlıştır."}, beceri="grafik yorumu", mantik="K1 öncüllü", sabit_sira=True, **V("V05")))
S.append(Q("Z", ["grafikli", "özgünlük", "öneri"], "grafik", G1 + "\n\nZeynep, konuşmasında Kurtuluş Savaşı'nı ders kitabındaki cümleleri tekrar ederek anlatmıştır.\n\n<b>Zeynep'in özgünlük puanını artırması için en uygun öneri hangisidir?</b>",
  ["Olayı bir nesnenin ya da hayvanın gözünden, kendi hayal gücüyle yeniden kurgulayarak anlatmak", "Ders kitabındaki cümleleri daha hızlı okumak", "Konuşmasını kısaltmak", "Başka bir arkadaşının konuşmasını aynen tekrar etmek"], "A", "Özgünlük, hayal gücü ve farklı bakışla artar.", "Tekrar, özgünlüğü düşürmüştür.", "Doğru cevap A'dır.",
  {"B": "Ters ilişki: yine tekrar olur.", "C": "Doğru ama ilgisiz: süreyle ilgisizdir.", "D": "Ters ilişki: özgün değildir."}, beceri="özgünlük önerisi", mantik="K12 grafik", **V("V05")))
S.append(Q("K", ["görselli", "hikâye tablosu", "değiştirme"], "resim", R + ZR + "Can, hikâyesindeki mektubun yerine tablodaki madalyayı koymaya karar vermiştir.\n\n<b>Bu değişiklik Can'ın hikâyesini en çok nasıl etkiler?</b>",
  ["Hikâyenin odağı özlem ve haberleşmeden kahramanlık ve ödüle kayar.", "Hikâyenin yeri dağdan kaleye değişir.", "Hikâyenin kahramanı nineden askere dönüşür.", "Hikâye hiç değişmez."], "A", "Kurgu ögelerinden birinin değişmesi hikâyeyi değiştirir.", "Mektup özlem, madalya kahramanlık çağrıştırır.", "Doğru cevap A'dır.",
  {"B": "Karıştırılan kavram: yer değişmemiştir.", "C": "Karıştırılan kavram: kişi değişmemiştir.", "D": "Ters ilişki: odak değişir."}, beceri="kurgu değişikliği", mantik="K5 değişim", **V("V03")))
S.append(Q("O", ["metin", "bağlam", "uzun şıklı"], "metin", "Öğretmen, \"Millî Kültürümüz\" temasında öğrencilerden bir el sanatını yaratıcı bir konuşmayla tanıtmalarını istemiştir. Selim, \"Ben bir halıyım. Ninem beni üç kış boyunca ilmek ilmek dokudu; her motifime bir dilek sakladı…\" diye başlamış, konuşması boyunca halının yaşadıklarını anlatmış, sonunda da \"Üzerime basmadan önce bir an durup motiflerimi okuyun.\" diyerek bitirmiştir.\n\n<b>Selim'in yaratıcı konuşmasıyla ilgili en kapsamlı değerlendirme hangisidir?</b>",
  ["Halıyı kişileştirerek konuşturmuş, el sanatının emeğini ve anlamını duygusal bir anlatımla aktarmış, konuşmasını dinleyiciyi düşündüren etkileyici bir sözle bitirmiştir.", "Halıyla ilgili yalnızca sayısal bilgiler vermiş, kendi hayal gücünü hiç kullanmamış ve konuşmasını aniden kesmiştir.", "Konuşmasında el sanatlarından hiç söz etmemiş, yalnızca ninesinin hayat hikâyesini anlatmıştır.", "Konuşmasının başında ve sonunda konu dışı fıkralar anlatmış, halıyı ise yalnızca bir cümleyle tanıtmıştır."], "A", "Yaratıcı konuşma; özgün bakış, duygu ve etkili kapanış içerir.", "Kişileştirme, duygu ve etkili kapanış birlikte vardır.", "Doğru cevap A'dır.",
  {"B": "Ters ilişki: hayal gücü kullanılmıştır.", "C": "Ters ilişki: halı anlatılmıştır.", "D": "Ters ilişki: fıkra yoktur."}, beceri="yaratıcı konuşmayı değerlendirme", mantik="K14 uzun şıklı", baglam=True))
S.append(Q("Z", ["metin", "bağlam", "boşluk"], "metin", "\"Yaratıcı konuşmada bildiğimiz bir konuyu ---- anlatırız; örneğin bir köprüyü konuşturarak üzerinden geçen insanların hikâyelerini dinleyicilere aktarabiliriz.\"\n\n<b>Bu cümlede boş bırakılan yere hangisi getirilmelidir?</b>",
  ["hayal gücümüzü kullanarak farklı bir bakış açısıyla", "ders kitabındaki gibi aynen", "yalnızca sayılar vererek", "kısaca tanımlayarak"], "A", "Yaratıcılık, farklı bakış ve hayal gücüdür.", "Köprünün konuşturulması hayal ürünüdür.", "Doğru cevap A'dır.",
  {"B": "Ters ilişki: özgün değildir.", "C": "Karıştırılan kavram: bilgilendirici anlatımdır.", "D": "Karıştırılan kavram: tanımlamadır."}, beceri="yaratıcılık kavramı", mantik="K8b boşluk", baglam=True))
S.append(Q("K", ["metin", "yaratıcı", "ayırt etme"], "metin", "<b>Aşağıdaki konuşma başlangıçlarından hangisi yaratıcı konuşmaya örnek <u>değildir</u>?</b>",
  ["\"Kurtuluş Savaşı 1919'da başlayıp 1922'de sona ermiştir.\"", "\"Ben, ninemin sandığında yüz yıldır bekleyen bir mektubum…\"", "\"Bir sabah uyandığımda Türkçedeki bütün sözcüklerin renklere dönüştüğünü gördüm…\"", "\"Eğer bir kağnı konuşabilseydi size neler anlatırdı, hiç düşündünüz mü?\""], "A", "Yaratıcı konuşma hayal ve özgün bakış içerir.", "A, nesnel bir bilgi cümlesidir.", "Doğru cevap A'dır.",
  {"B": "Ters ilişki: kişileştirmedir.", "C": "Ters ilişki: hayal ürünüdür.", "D": "Ters ilişki: hayal sorusudur."}, beceri="yaratıcı olmayanı ayırt etme", mantik="Tip3d ayırt etme"))
S.append(Q("O", ["metin", "yaratıcı", "sıralama"], "metin", "I. Seçtiği bakış açısıyla olayları kurgulamak\nII. Konuşmanın konusunu belirlemek\nIII. Ses, jest ve mimiklerle konuşmayı canlandırarak sunmak\nIV. Hangi kişi, hayvan ya da nesnenin ağzından konuşacağını seçmek\n\n<b>Yaratıcı konuşma hazırlığının adımları doğru sırayla hangisidir?</b>",
  ["II - IV - I - III", "IV - II - I - III", "II - I - IV - III", "III - II - IV - I"], "A", "Yaratıcı konuşma planlı hazırlanır.", "Konu, bakış açısı, kurgu, sunum.", "Doğru cevap A'dır.",
  {"B": "Ters ilişki: önce konu belirlenir.", "C": "Karıştırılan kavram: bakış açısı kurgudan önce seçilir.", "D": "Ters ilişki: sunum sondadır."}, beceri="hazırlık sırası", mantik="K9 sıralama", sabit_sira=True))
S.append(Q("Z", ["metin", "yaratıcı", "dönüştürme"], "metin", "Bilgi cümlesi: \"Çanakkale Savaşı'nda askerler siperlerde zor koşullarda savaştı.\"\n\n<b>Bu cümlenin yaratıcı konuşmaya en uygun biçimde dönüştürülmüş hâli hangisidir?</b>",
  ["\"Ben bir siperim; yağmurda çamura, gece soğuğa döndüm ama üzerimde vatanını bekleyen yürekleri hiç yalnız bırakmadım.\"", "\"Çanakkale Savaşı 1915 yılında yapılmıştır.\"", "\"Askerler siperlerde savaştı, koşullar zordu.\"", "\"Çanakkale, Türkiye'nin kuzeybatısındadır.\""], "A", "Bilgi, hayal gücüyle yaratıcı anlatıma dönüştürülür.", "Siper kişileştirilmiş, duygu katılmıştır.", "Doğru cevap A'dır.",
  {"B": "Karıştırılan kavram: tarih bilgisidir.", "C": "Ters ilişki: aynı bilgi tekrar edilmiştir.", "D": "Doğru ama ilgisiz: konum bilgisidir."}, beceri="yaratıcı dönüştürme", mantik="K13 dönüştürme", baglam=True))
S.append(Q("K", ["metin", "yaratıcı", "çıkarım"], "metin", "Tuğba, yaratıcı konuşmasını \"…ve o günden sonra köydeki çeşme, her su içene ninelerin masallarını fısıldamaya başladı.\" cümlesiyle bitirmiştir.\n\n<b>Bu kapanışla ilgili hangisi söylenebilir?</b>",
  ["Dinleyicinin hayal gücünde iz bırakan, düşündürücü ve özgün bir kapanıştır.", "Konuşmanın konusunu tamamen değiştirmiştir.", "Bilgi veren nesnel bir kapanıştır.", "Dinleyicilere bir soru yöneltmiştir."], "A", "Yaratıcı kapanış dinleyicide iz bırakır.", "Fısıldayan çeşme, hayal ürünüdür.", "Doğru cevap A'dır.",
  {"B": "Doğru ama ilgisiz: dayanaksızdır.", "C": "Ters ilişki: hayal ürünüdür.", "D": "Ters ilişki: soru yoktur."}, beceri="kapanışı yorumlama", mantik="K4b çıkarım"))
S.append(Q("O", ["metin", "yaratıcı", "durum"], "metin", "Yaratıcı konuşma etkinliğinde Arda'ya \"bir yorgan\" konusu çıkmıştır; ancak Arda ne anlatacağını bilememektedir.\n\n<b>Arda'nın yaratıcı bir konuşma kurması için kendine sorabileceği en yararlı soru hangisidir?</b>",
  ["\"Bu yorgan konuşabilseydi hangi evlerde, kimlerin hangi gecelerini anlatırdı?\"", "\"Yorgan kaç kilogramdır?\"", "\"Yorgan hangi mağazada satılır?\"", "\"Yorganın Türkçe sözlükteki anlamı nedir?\""], "A", "Hayal sorusu yaratıcı kurguyu başlatır.", "Kişileştirici soru hikâye kurdurur.", "Doğru cevap A'dır.",
  {"B": "Doğru ama ilgisiz: nesnel bilgidir.", "C": "Doğru ama ilgisiz: nesnel bilgidir.", "D": "Karıştırılan kavram: tanımdır."}, beceri="yaratıcılığı başlatma", mantik="K7b soru"))
O = []
O.append(M("K", "resim", R + AT.strip(),
  [("a", "Defne'nin konuşmasındaki bakış açısını ve buna yol açan ipuçlarını yazınız.", "Atın gözünden (birinci ağızdan) anlatım; \"Ben… bir atım\" sözü ve atın konuşma balonu", 6),
   ("b", "Atın ağzından söylenebilecek, balondaki simgelere uygun bir cümle yazınız.", "Örnek: \"Karlı yollarda üşüdüm ama sırtımdaki cephane bayrağımız için olduğu için hiç durmadım.\"", 6)],
  "a ve b doğru: 12 puan.", "a 6; b 6 puan.", "Bakış açısı belirlenememiş.", **W("V01")))
O.append(M("O", "resim", R + ZR.strip(),
  [("a", "Can'ın seçtiği kişi, yer ve nesneyi yazınız.", "Kişi: nine · Yer: dağ · Nesne: mektup", 6),
   ("b", "Bu ögelerle bir hikâyenin ilk iki cümlesini yazınız.", "Örnek: \"Dağ köyündeki nine, her sabah yolu gözlerdi. Bir gün postacı, cepheden gelen bir mektup getirdi.\"", 6)],
  "a ve b doğru: 12 puan.", "a'da her öge 2; b 6 puan.", "Ögeler belirlenememiş.", **W("V03")))
O.append(M("O", "grafik", G1,
  [("a", "Özgünlük puanı en yüksek ve en düşük öğrencileri puanlarıyla yazınız.", "En yüksek: Can (9) · En düşük: Zeynep (4)", 6),
   ("b", "Özgün bir yaratıcı konuşmanın iki özelliğini yazınız.", "Farklı bir bakış açısı kullanır · hayal gücüyle yeni bir kurgu oluşturur · ezber cümle içermez", 6)],
  "a ve b doğru: 12 puan.", "a'da her bilgi 3; b'de her özellik 3.", "Grafik okunamamış.", **W("V05")))
O.append(M("Z", "resim", R + SS.strip(),
  [("a", "Ali'nin üç panelde taklit ettiği sesleri yazınız.", "1: at kişnemesi · 2: rüzgâr uğultusu · 3: top sesi", 5),
   ("b", "Ses taklidinin yaratıcı konuşmaya katkısını açıklayınız.", "Olayları canlandırır, dinleyicinin kendini hikâyenin içinde hissetmesini sağlar.", 6)],
  "a ve b doğru: 11 puan.", "a 5; b 6 puan.", "Sesler belirlenememiş.", **W("V04")))
O.append(M("Z", "metin", "Millî kültürümüze ait bir nesneyi (kilim, semaver, çeşme, kağnı, saz, dede yadigârı bir saat vb.) seçiniz. Bu nesnenin ağzından yaratıcı bir konuşma metni yazınız. Metninizde nesneyi kişileştiriniz; onun yaşadığı ya da tanık olduğu olayları hayal gücünüzle kurgulayınız; dinleyiciyi etkileyecek bir giriş ve düşündürücü bir kapanış kullanınız. Yazınız en az 8 cümle olsun.",
  [], "Ölçütlerin tamamı: 53 puan.", "Nesne seçimi ve kişileştirme 10; özgün kurgu 15; etkileyici giriş 8; düşündürücü kapanış 8; kültürel öge 4; en az 8 cümle 3; yazım-noktalama 5.", "Metin yazılmamış.",
  puan=53, beklenen="Kültürel bir nesnenin ağzından, kişileştirme ve özgün kurguyla, etkili giriş ve kapanışı olan en az 8 cümlelik yaratıcı konuşma metni.", cevap_mm=120))
bitir(6, K, MET, H, "T6_K7", "Yaratıcı Konuşma", S, O, kok)
