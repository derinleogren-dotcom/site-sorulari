"""T.K.5.21 · Konuşma sürecini değerlendirebilme · Test 01 (20) + OYSS 01 (5)."""
import sys; sys.path.insert(0, "/mnt/project-files/ortaokul_turkce/_calisma/gen5")
from ortak5 import *
K = "T.K.5.21"; MET = "Konuşma sürecini değerlendirebilme"
H = "3. Tema Duygularımı Tanıyorum · 13-15. hafta · konuşma sürecini değerlendirme"
GK = "/mnt/project-files/gorseller/turkce/5/T.K.5.21/"
ETIKETLI = {}
TARIF = {
 "V01": "Evde Elif konuşma provası yapıyor; karşısında üç ayaklı sehpaya kurulmuş, kırmızı kayıt ışığı yanan bir fotoğraf makinesi.",
 "V02": "Ali elinde not kartlarıyla boy aynasının karşısında duruyor; aynada yansıması görünüyor.",
 "V03": "Konuşma değerlendirme formu: dört satır; satır simgeleri sırasıyla göz (göz teması), ses dalgası (ses), saat (süre), el (beden dili). İşaretli yüzler: göz teması mutlu, ses orta (düz yüz), süre üzgün, beden dili mutlu.",
 "V04": "Sınıfta Defne kürsüde sunumunu bitirmiş; dinleyicilerden Zeynep yeşil kart, Can sarı kart kaldırmış.",
 "V05": "Sütun grafik: Elif'in dört sunumundaki konuşma süreleri (dakika): 1. sunum 6, 2. sunum 4,5, 3. sunum 3,5, 4. sunum 3; 3 dakikada kesikli hedef çizgisi.",
}
kok, SET, V, W = kur(5, K, TARIF, ETIKETLI)
R = "Resmi inceleyiniz.\n\n"
G1 = "Elif, hedef süresi 3 dakika olan sunumunu dört kez yaptı ve her seferinde süresini ölçtü. Sonuçlar grafikte verilmiştir; kesikli çizgi hedef süreyi göstermektedir."
F = "Defne, sunumundan sonra kendini resimdeki formla değerlendirdi. Formda gülen yüz \"iyi\", düz yüz \"geliştirilmeli\", üzgün yüz \"yetersiz\" anlamına gelmektedir.\n\n"
S = []
S.append(Q("K", ["görselli", "metin", "kayıt"], "resim", R + "<b>Elif'in konuşma provasını kaydetmesinin en önemli amacı hangisidir?</b>",
  ["Kaydı izleyerek konuşmasının güçlü ve geliştirilmesi gereken yönlerini görmek", "Kaydı arkadaşlarına göstererek övgü almak", "Konuşmasını ezberlemek zorunda kalmamak", "Fotoğraf makinesini denemek"], "A", "Kendi konuşmasını izlemek öz değerlendirme sağlar.", "Kayıt ışığı yanmaktadır; Elif prova yapmaktadır.", "Doğru cevap A'dır.",
  {"B": "Doğru ama ilgisiz: amaç değerlendirmedir.", "C": "Doğru ama ilgisiz: ezberle ilgisi yoktur.", "D": "Doğru ama ilgisiz: amaç konuşmadır."}, beceri="kaydın amacı", mantik="K6 neden", **V("V01")))
S.append(Q("O", ["görselli", "metin", "izleme"], "resim", R + "Elif kaydını izlerken konuşmasının başında sürekli \"şey\" dediğini fark etti.\n\n<b>Elif'in bir sonraki provada yapması gereken en uygun davranış hangisidir?</b>",
  ["Girişini önceden planlayıp \"şey\" demeden, kısa duraklamalarla konuşmak", "Kaydı silip bu durumu unutmak", "Konuşmasını daha hızlı yapıp \"şey\"leri gizlemek", "Konuşmanın girişini tamamen atlamak"], "A", "Değerlendirme sonucunda belirlenen eksik giderilir.", "Fark edilen sorun dolgu sözdür; plan ve duraklama çözümdür.", "Doğru cevap A'dır.",
  {"B": "Ters ilişki: gelişme engellenir.", "C": "Eksik adım: hız sorunu büyütür.", "D": "Eksik adım: giriş gereklidir."}, beceri="eksikliği giderme", mantik="K7 uygulama", **V("V01")))
S.append(Q("K", ["görselli", "metin", "ayna"], "resim", R + "<b>Ali'nin ayna karşısında prova yaparken en kolay gözlemleyebileceği konu hangisidir?</b>",
  ["Duruşu, jestleri ve yüz ifadesi", "Sesinin kayıttan nasıl duyulduğu", "Dinleyicilerin ona verdiği puanlar", "Konuşmasının yazım yanlışları"], "A", "Ayna, görsel ögeleri (beden dili) değerlendirmeye yardım eder.", "Ali aynada kendi yansımasını görmektedir.", "Doğru cevap A'dır.",
  {"B": "Karıştırılan kavram: kayıt gerekir.", "C": "Doğru ama ilgisiz: dinleyici yoktur.", "D": "Karıştırılan kavram: yazmayla ilgilidir."}, beceri="aynanın işlevi", mantik="K4 çıkarım", **V("V02")))
S.append(Q("O", ["görselli", "metin", "not kartı"], "resim", R + "Ali provada, not kartlarına bakmadan konuşamadığını fark etti.\n\n<b>Ali'nin bu durumu düzeltmek için yapabileceği en uygun şey hangisidir?</b>",
  ["Kartlara yalnızca anahtar sözcükleri yazıp konuşmayı birkaç kez prova etmek", "Kartlara konuşmanın tamamını yazıp sunumda okumak", "Kartları evde bırakıp hiç hazırlanmadan konuşmak", "Kartları yüzüne yakın tutup aynaya bakmamak"], "A", "Anahtar sözcükler ve prova, notlara bağımlılığı azaltır.", "Sorun notlara aşırı bakmaktır.", "Doğru cevap A'dır.",
  {"B": "Ters ilişki: bağımlılık artar.", "C": "Aşırı genelleme: hazırlık gereklidir.", "D": "Ters ilişki: değerlendirme yapılamaz."}, beceri="gelişim önlemi", mantik="K13 içerik üretme", **V("V02")))
S.append(Q("K", ["görselli", "şema", "form"], "resim", R + F + "<b>Forma göre Defne'nin en çok geliştirmesi gereken yönü hangisidir?</b>",
  ["Süreyi kullanma", "Göz teması", "Beden dili", "Ses"], "A", "Üzgün yüz, yetersiz olan yönü gösterir.", "Saat satırında üzgün yüz işaretlidir.", "Doğru cevap A'dır.",
  {"B": "Grafik okuma hatası: gülen yüzdür.", "C": "Grafik okuma hatası: gülen yüzdür.", "D": "Grafik okuma hatası: düz yüzdür, yetersiz değildir."}, beceri="form okuma", mantik="K12b şema", **V("V03")))
S.append(Q("O", ["görselli", "metin", "güçlü yön"], "resim", R + F + "<b>Forma göre Defne'nin güçlü yönleri hangileridir?</b>",
  ["Göz teması ve beden dili", "Ses ve süre", "Göz teması ve süre", "Beden dili ve ses"], "A", "Gülen yüzler güçlü yönleri gösterir.", "Göz ve el satırlarında gülen yüz işaretlidir.", "Doğru cevap A'dır.",
  {"B": "Ters ilişki: geliştirilmesi gereken yönlerdir.", "C": "Grafik okuma hatası: süre üzgün yüzdür.", "D": "Grafik okuma hatası: ses düz yüzdür."}, beceri="güçlü yönleri belirleme", mantik="K4c görsel ipucu", **V("V03")))
S.append(Q("Z", ["görselli", "metin", "hedef"], "resim", R + F + "<b>Defne'nin bu değerlendirmeye dayanarak kendine koyabileceği en uygun hedef hangisidir?</b>",
  ["\"Bir sonraki sunumda süreyi aşmamak için konuşmamı saat tutarak prova edeceğim; sesimin tonunu da değiştirmeye çalışacağım.\"", "\"Göz temasım iyi olduğu için bir daha sunum yapmama gerek yok.\"", "\"Beden dilimi tamamen değiştireceğim.\"", "\"Form yanlış doldurulmuş, hiçbir şeyi değiştirmeyeceğim.\""], "A", "Değerlendirme sonuçları somut hedeflere dönüştürülür.", "Süre yetersiz, ses geliştirilmeli işaretlenmiştir.", "Doğru cevap A'dır.",
  {"B": "Aşırı genelleme: eksikler göz ardı edilmiştir.", "C": "Ters ilişki: beden dili güçlü yöndür.", "D": "Ters ilişki: değerlendirme reddedilmiştir."}, beceri="hedef belirleme", mantik="K5 cümle seçimi", **V("V03")))
S.append(Q("O", ["görselli", "metin", "akran"], "resim", R + "Resimde kartları kaldıran kız Zeynep, erkek Can'dır. Yeşil kart \"Çok iyiydi\", sarı kart \"Geliştirilebilir\" anlamına gelmektedir.\n\n<b>Resme göre hangisi söylenebilir?</b>",
  ["Zeynep sunumu çok iyi bulmuş, Can ise geliştirilebilecek yönler görmüştür.", "İki dinleyici de sunumu yetersiz bulmuştur.", "Zeynep geliştirilebilir, Can çok iyi demiştir.", "Dinleyiciler sunumu değerlendirmemiştir."], "A", "Akran geri bildirimi farklı görüşler içerebilir.", "Zeynep yeşil, Can sarı kart kaldırmıştır.", "Doğru cevap A'dır.",
  {"B": "Grafik okuma hatası: yeşil kart vardır.", "C": "Ters ilişki: kartlar yer değiştirmiştir.", "D": "Ters ilişki: kartlar kaldırılmıştır."}, beceri="akran kartlarını okuma", mantik="K2 belirleme", **V("V04")))
S.append(Q("K", ["görselli", "metin", "tutum"], "resim", R + "Can, sarı kartını gösterip \"Sesin arka sıraya pek ulaşmadı.\" dedi.\n\n<b>Defne'nin bu geri bildirime vereceği en uygun karşılık hangisidir?</b>",
  ["\"Teşekkür ederim Can, bir sonraki sunumda sesimi daha yüksek tutmaya çalışacağım.\"", "\"Sen de hiç iyi dinlemedin zaten!\"", "\"Benim sesim gayet iyiydi, sen yanılıyorsun.\"", "\"Bir daha sunum yapmayacağım.\""], "A", "Geri bildirim açık fikirlilikle karşılanır ve gelişim için kullanılır.", "A, teşekkür eder ve somut bir hedef koyar.", "Doğru cevap A'dır.",
  {"B": "Ters ilişki: saldırgan tutumdur.", "C": "Ters ilişki: geri bildirim reddedilmiştir.", "D": "Ters ilişki: gelişimden kaçmaktır."}, beceri="geri bildirime tutum", mantik="K8 geri bildirim", **V("V04")))
S.append(Q("Z", ["görselli", "metin", "olumsuz"], "resim", R + "<b>Zeynep ve Can'ın Defne'ye sözlü geri bildirim verirken yapması <u>uygun olmayan</u> davranış hangisidir?</b>",
  ["Defne'nin sunumunu diğer sınıflarla alay ederek kıyaslamak", "Önce sunumun güzel yönlerini söylemek", "Geliştirilecek yönü somut bir örnekle belirtmek", "Nazik ve yapıcı bir dil kullanmak"], "A", "Akran geri bildirimi saygılı ve yapıcı olmalıdır.", "Alay etmek kırıcıdır.", "Doğru cevap A'dır.",
  {"B": "Ters ilişki: uygundur.", "C": "Ters ilişki: uygundur.", "D": "Ters ilişki: uygundur."}, beceri="yapıcı geri bildirim", mantik="K3 olumsuz", **V("V04")))
S.append(Q("K", ["grafikli", "metin", "veri"], "grafik", G1 + "\n\n<b>Elif hedef süreyi hangi sunumda yakalamıştır?</b>",
  ["4. sunum", "1. sunum", "2. sunum", "3. sunum"], "A", "Hedef çizgisiyle aynı yükseklikteki sütun hedefi yakalar.", "4. sunum 3 dakikadır.", "Doğru cevap A'dır.",
  {"B": "Ters ilişki: hedefi en çok aşan sunumdur.", "C": "Grafik okuma hatası: 4,5 dakikadır.", "D": "Grafik okuma hatası: 3,5 dakikadır."}, beceri="grafik okuma", mantik="K12 grafik", **V("V05")))
S.append(Q("O", ["grafikli", "metin", "hesap"], "grafik", G1 + "\n\n<b>Elif'in 1. sunumu, hedef süreyi kaç dakika aşmıştır?</b>",
  ["3", "1,5", "2,5", "6"], "A", "Değer ile hedef arasındaki fark alınır.", "6 - 3 = 3", "Doğru cevap A'dır.",
  {"B": "Karıştırılan kavram: 2. sunumun farkıdır.", "C": "Karıştırılan kavram: 1. ve 3. sunum farkıdır.", "D": "Karıştırılan kavram: sürenin kendisidir."}, beceri="grafik hesap", mantik="K15 hesap", **V("V05")))
S.append(Q("Z", ["grafikli", "metin", "öncüllü"], "grafik", G1 + "\n\nI. Elif'in konuşma süresi her sunumda bir öncekinden kısalmıştır.\nII. 2. sunum ile 3. sunum arasındaki fark 1 dakikadır.\nIII. Elif ilk üç sunumda hedef süreyi tutturmuştur.\n\n<b>Hangileri grafikle desteklenir?</b>",
  ["I ve II", "Yalnız I", "II ve III", "I, II ve III"], "A", "Yargılar grafik değerleriyle sınanır.", "6 > 4,5 > 3,5 > 3 (I doğru). 4,5 - 3,5 = 1 (II doğru). İlk üç sunum 3 dakikayı aşmıştır (III yanlış).", "Doğru olanlar I ve II'dir.",
  {"B": "Eksik adım: II de doğrudur.", "C": "Aşırı genelleme: III yanlıştır.", "D": "Aşırı genelleme: III yanlıştır."}, beceri="grafik yorumu", mantik="K1 öncüllü", sabit_sira=True, **V("V05")))
S.append(Q("Z", ["metin", "bağlam", "uzun şıklı"], "metin", "Sena, sınıfta yaptığı bir sunumdan sonra konuşma sürecini değerlendirmek istiyor.\n\n<b>Sena'nın değerlendirme yaklaşımlarından hangisi en uygundur?</b>",
  ["Sunumun kaydını izleyip bir form üzerinde güçlü ve zayıf yönlerini işaretlemek, arkadaşlarından geri bildirim almak ve bunlara göre bir sonraki sunum için somut hedefler belirlemek", "Sunum bittiği için hiçbir şey düşünmeden bir sonraki konuya geçmek", "Yalnızca arkadaşlarının övgülerini dinleyip eleştirileri görmezden gelmek", "Sunumun yalnızca kötü yönlerine odaklanıp bir daha sunum yapmamaya karar vermek"], "A", "Değerlendirme; öz değerlendirme, akran geri bildirimi ve hedef belirlemeyi kapsar.", "A, üç ögeyi de içerir.", "Doğru cevap A'dır.",
  {"B": "Eksik adım: değerlendirme yapılmamıştır.", "C": "Eksik adım: eleştiri göz ardı edilmiştir.", "D": "Aşırı genelleme: güçlü yönler yok sayılmıştır."}, beceri="değerlendirme yaklaşımı", mantik="K5b gerekçe"))
S.append(Q("O", ["metin", "olumsuz", "yanlış seçim"], "metin", "Dört öğrenci sunumlarını şöyle değerlendirdi:\n\nEge: \"Göz temasım iyiydi ama biraz hızlı konuştum.\"\nNil: \"Örneklerim konuyu açıkladı; sonucu daha güçlü yapabilirim.\"\nBerk: \"Sunumum mükemmeldi, hiçbir eksiğim yoktu; geri bildirime gerek yok.\"\nAda: \"Arkadaşlarım sesimin kısık olduğunu söyledi, buna çalışacağım.\"\n\n<b>Hangi öğrencinin değerlendirmesi uygun <u>değildir</u>?</b>",
  ["Berk", "Ege", "Nil", "Ada"], "A", "Değerlendirme güçlü ve geliştirilecek yönleri birlikte görmeyi gerektirir.", "Berk eksiklerini ve geri bildirimi reddetmiştir.", "Doğru cevap A'dır.",
  {"B": "Ters ilişki: dengelidir.", "C": "Ters ilişki: dengelidir.", "D": "Ters ilişki: açık fikirlidir."}, beceri="uygunsuz değerlendirme", mantik="K3b yanlış seçim", baglam=False))
S.append(Q("O", ["metin", "sıralama", "süreç"], "metin", "Konuşma sürecini değerlendirme adımları karışık verilmiştir:\n1. Belirlediği hedefe göre yeni konuşmasını yapar.\n2. Konuşmasını yapar ve kaydeder.\n3. Kaydı izleyip güçlü ve zayıf yönlerini belirler.\n4. Zayıf yönleri için bir hedef koyar.\n\n<b>Doğru sıralama hangisidir?</b>",
  ["2 - 3 - 4 - 1", "3 - 2 - 4 - 1", "2 - 4 - 3 - 1", "2 - 3 - 1 - 4"], "A", "Konuşma, inceleme, hedef ve yeni uygulama sırası izlenir.", "Konuşma (2), inceleme (3), hedef (4), yeni konuşma (1).", "Doğru cevap A'dır.",
  {"B": "Eksik adım: önce konuşma yapılır.", "C": "Ters ilişki: hedef incelemeden sonra gelir.", "D": "Ters ilişki: yeni konuşma hedeften sonradır."}, beceri="değerlendirme süreci", mantik="K14 sıralama", baglam=False))
S.append(Q("K", ["metin", "düzeltme", "yanlış düşünce"], "metin", "Batu şöyle diyor: \"Konuşmamı değerlendirmek yalnızca öğretmenin işidir; benim kendimi değerlendirmeme gerek yok.\"\n\n<b>Batu'nun düşüncesi hangi biçimde düzeltilirse doğru olur?</b>",
  ["\"Kendi konuşmamı değerlendirmek, eksiklerimi görüp gelişmemi sağlar.\"", "\"Konuşmamı yalnızca arkadaşlarım değerlendirmelidir.\"", "\"Konuşmamı hiç kimse değerlendirmemelidir.\"", "\"Değerlendirmeyi yalnızca not almak için yaparım.\""], "A", "Öz değerlendirme, konuşma becerisini geliştirir.", "A, öz değerlendirmenin değerini vurgular.", "Doğru cevap A'dır.",
  {"B": "Eksik adım: öz değerlendirme yine yoktur.", "C": "Ters ilişki: gelişim engellenir.", "D": "Karıştırılan kavram: amaç gelişimdir."}, beceri="yanlış düşünceyi düzeltme", mantik="Tip3d düzeltme", baglam=False))
S.append(Q("O", ["metin", "öncüllü", "kural"], "metin", "I. Konuşmayı değerlendirirken güçlü yönler de belirtilmelidir.\nII. Değerlendirme sonuçları bir sonraki konuşma için hedef belirlemede kullanılır.\nIII. Arkadaş geri bildirimi her zaman görmezden gelinmelidir.\n\n<b>Hangileri doğrudur?</b>",
  ["I ve II", "Yalnız I", "I ve III", "II ve III"], "A", "Akran geri bildirimi gelişime katkı sağlar.", "I ve II doğrudur; III yanlıştır.", "Doğru olanlar I ve II'dir.",
  {"B": "Eksik adım: II de doğrudur.", "C": "Karıştırılan kavram: III yanlıştır.", "D": "Karıştırılan kavram: III yanlıştır."}, beceri="değerlendirme bilgisi", mantik="K1b öncüllü", sabit_sira=True, baglam=False))
S.append(Q("Z", ["metin", "eşleştirme", "araç-amaç"], "metin", "I. Ses kaydı\nII. Ayna\nIII. Kronometre\n\n<b>Değerlendirme araçları ile en çok yardımcı oldukları konuların doğru eşleştirilmesi hangisidir?</b>",
  ["I: sesin tonu ve vurgu · II: duruş ve jestler · III: konuşma süresi", "I: duruş ve jestler · II: sesin tonu ve vurgu · III: konuşma süresi", "I: sesin tonu ve vurgu · II: konuşma süresi · III: duruş ve jestler", "I: konuşma süresi · II: duruş ve jestler · III: sesin tonu ve vurgu"], "A", "Her araç farklı bir ögeyi değerlendirmeye yarar.", "Ses kaydı sesi, ayna beden dilini, kronometre süreyi gösterir.", "Doğru cevap A'dır.",
  {"B": "Karıştırılan kavram: I ile II karışmıştır.", "C": "Karıştırılan kavram: II ile III karışmıştır.", "D": "Karıştırılan kavram: I ile III karışmıştır."}, beceri="araç-amaç eşleştirme", mantik="Tip3k eşleştirme", sabit_sira=True, baglam=False))
S.append(Q("K", ["metin", "ayırt etme", "yapıcı"], "metin", "<b>Aşağıdaki geri bildirimlerden hangisi yapıcıdır?</b>",
  ["\"Örneklerin çok ilginçti; sonuç bölümünde ana düşünceni bir kez daha söylersen daha etkili olur.\"", "\"Hiç beğenmedim.\"", "\"Çok kötüydü, sıkıldım.\"", "\"Güzeldi işte.\""], "A", "Yapıcı geri bildirim güçlü yönü ve somut bir öneriyi içerir.", "A, övgü ve somut öneri içerir.", "Doğru cevap A'dır.",
  {"B": "Eksik adım: gerekçe ve öneri yoktur.", "C": "Ters ilişki: kırıcıdır.", "D": "Eksik adım: somut değildir."}, beceri="yapıcı geri bildirimi ayırt etme", mantik="K10 ayırt etme", baglam=False))
O = []
O.append(M("K", "resim", R + "Resimde Elif, karşısında kayıt yapan bir fotoğraf makinesiyle konuşma provası yapıyor.",
  [("a", "Elif'in kaydını izlerken değerlendirebileceği iki konuşma ögesini yazınız.", "Ses tonu, konuşma hızı, beden dili, göz teması, süre (herhangi ikisi)", 6),
   ("b", "Kayıt yöntemiyle değerlendirmenin bir yararını yazınız.", "Kişi kendini dinleyicinin gözüyle görür, fark etmediği hataları yakalar.", 6)],
  "a ve b doğru: 12 puan.", "a'da her öge 3; b 6 puan.", "Değerlendirme ögesi yazılamamış.", **W("V01")))
O.append(M("O", "resim", R + F.strip(),
  [("a", "Forma göre Defne'nin güçlü bir yönünü ve geliştirmesi gereken bir yönünü yazınız.", "Güçlü: göz teması ya da beden dili · Geliştirilmeli: süre ya da ses", 6),
   ("b", "Defne'nin süre konusundaki eksikliği için bir hedef cümlesi yazınız.", "Örnek: Bir sonraki sunumumu saat tutarak prova edip verilen sürede bitireceğim.", 6)],
  "a ve b doğru: 12 puan.", "a'da her yön 3; b 6 puan.", "Form okunamamış.", **W("V03")))
O.append(M("O", "grafik", G1,
  [("a", "Elif'in hedef süreyi yakaladığı sunumu ve ilk sunumdaki aşım miktarını yazınız.", "4. sunum · 6 - 3 = 3 dakika", 6),
   ("b", "Grafikteki değişime dayanarak Elif'in değerlendirme sürecinden nasıl yararlandığını yorumlayınız.", "Her sunumdan sonra süresini değerlendirip kısaltmış, sonunda hedefe ulaşmıştır.", 6)],
  "a ve b doğru: 12 puan.", "a'da her bilgi 3; b 6 puan.", "Grafik okunamamış.", **W("V05")))
O.append(M("Z", "resim", R + "Resimde Defne'nin sunumundan sonra Zeynep yeşil (çok iyi), Can sarı (geliştirilebilir) kart kaldırmış.",
  [("a", "Can'ın sarı kartını açıklayan yapıcı bir sözlü geri bildirim cümlesi yazınız.", "Örnek: Konun çok ilgi çekiciydi; sesini biraz daha yükseltirsen arka sıradakiler de rahat duyar.", 5),
   ("b", "Defne'nin bu geri bildirime vermesi gereken uygun karşılığı yazınız.", "Örnek: Teşekkür ederim, bir sonraki sunumda sesimi yükselteceğim.", 6)],
  "a ve b doğru: 11 puan.", "a 5; b 6 puan.", "Geri bildirim yazılamamış.", **W("V04")))
O.append(M("Z", "metin", "Sınıfta yaptığınız bir sunumu ya da konuşmayı düşününüz (gerçek ya da hayalî olabilir). Bu konuşmanızı değerlendiren bir yazı yazınız. Yazınız en az 8 cümleden oluşsun. Önce konuşmanın konusunu kısaca belirtiniz. Ardından en az iki güçlü yönünüzü ve en az iki geliştirmeniz gereken yönünüzü (ses, beden dili, süre, içerik, bağlantı ifadeleri gibi) örnekle açıklayınız. Bir arkadaşınızdan aldığınız (ya da alabileceğiniz) bir geri bildirimi yazınız. Son olarak bir sonraki konuşmanız için iki somut hedef belirleyiniz.",
  [], "Ölçütlerin tamamı: 53 puan.", "Konu 3; iki güçlü yön örnekle 12; iki geliştirilecek yön örnekle 12; akran geri bildirimi 6; iki somut hedef 10; en az 8 cümle 4; yazım-noktalama 3; düzen 3.", "Yazı yazılmamış.",
  puan=53, beklenen="Konuşmanın konusunu belirten; iki güçlü ve iki geliştirilecek yönü örneklerle açıklayan; bir akran geri bildirimi ve iki somut hedef içeren en az 8 cümlelik öz değerlendirme yazısı.", cevap_mm=130))
bitir(5, K, MET, H, "T5_K21", "Konuşma Sürecini Değerlendirme", S, O, kok)
