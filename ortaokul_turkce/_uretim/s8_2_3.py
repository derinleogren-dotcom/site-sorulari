"""8 · T.8.2.3 · Konuşma stratejileri."""
import sys; sys.path.insert(0, "/home/user/repo/ortaokul_turkce/_uretim")
from ortak8s import *
K = "T.8.2.3"; MET = "Konuşma stratejilerini uygular."; H = "1. Tema · konuşma stratejileri"
TARIF = plan(K); kok, SET, V, W = kur(8, K, TARIF, {}); D = betim(K)
ILKE = "Konuşma stratejileri: yaratıcı (hayal gücüyle), güdümlü (verilen yönergeye göre), empati kurarak (karşıdakinin duygusunu gözeterek), tartışma (karşıt görüşleri kurallara uyarak savunma), ikna etme (gerekçe ve kanıtla etkileme) ve eleştirel (sorgulayarak değerlendirme) konuşmadır."
q, t = yapici(K, ILKE, "konuşma stratejileri", D, V)
om = lambda z, v, g, tam, kis, tur="resim": M(z, tur, R + D[v].strip(), g, tam, kis, "Yanıt yok.", **W(v))
S = []
S.append(q("K", ["yaratıcı"], "V01", "", "<b>Ali'nin uyguladığı konuşma stratejisi hangisidir?</b>",
  ["Yaratıcı konuşma", "Güdümlü konuşma", "Eleştirel konuşma", "Tartışma"], "Hayal ürünü.",
  {"B": "Yönerge yok.", "C": "Değil.", "D": "Değil."}, "K1 yaratıcı"))
S.append(q("O", ["güdümlü"], "V02", "", "<b>Elif'in konuşmasını öğretmenin kartlarındaki sıraya göre yapması hangi stratejiye örnektir?</b>",
  ["Güdümlü konuşma", "Yaratıcı konuşma", "Empati kurarak konuşma", "İkna edici konuşma"], "Yönerge.",
  {"B": "Değil.", "C": "Değil.", "D": "Değil."}, "K2 güdümlü"))
S.append(q("K", ["empati"], "V03", "", "<b>Zeynep'in Emre'ye söyleyebileceği, empati kurarak konuşmaya en uygun cümle hangisidir?</b>",
  ["\"Uçurtman kırıldığı için üzüldüğünü anlıyorum; istersen birlikte onarabiliriz.\"", "\"Ne var bunda, bir uçurtma işte.\"", "\"Dikkatli olsaydın kırılmazdı.\"", "\"Benim uçurtmam seninkinden daha güzel.\""], "Duygu + destek.",
  {"B": "Küçümseme.", "C": "Suçlama.", "D": "Kıyas."}, "K3 empatik cümle"))
S.append(q("Z", ["münazara"], "V04", "", "<b>Münazarada moderatörün önündeki kum saatinin işlevi hangisidir?</b>",
  ["Tarafların eşit ve sınırlı sürede konuşmasını sağlamak", "Kazananı belirlemek", "Dinleyicileri susturmak", "Konuyu değiştirmek"], "Süre.",
  {"B": "Değil.", "C": "Değil.", "D": "Değil."}, "K4 münazara kuralı"))
S.append(q("O", ["ikna"], "V05", "", "<b>Afişin altındaki boş banda yazılabilecek, ikna edici konuşmaya en uygun slogan hangisidir?</b>",
  ["\"Bir fidan dik, geleceğe nefes ol!\"", "\"Fidanlar yeşildir.\"", "\"Ağaçlar yaprak döker.\"", "\"Güneş her sabah doğar.\""], "Çağrı.",
  {"B": "Bilgi.", "C": "İlgisiz.", "D": "İlgisiz."}, "K5 ikna sloganı"))
S.append(q("Z", ["eleştirel"], "V06", "", "<b>Emre'nin grafiğin üstündeki soru işaretiyle yaptığı konuşma hangi stratejiye örnektir?</b>",
  ["Eleştirel konuşma", "Yaratıcı konuşma", "Güdümlü konuşma", "Empati kurarak konuşma"], "Sorgulama.",
  {"B": "Değil.", "C": "Değil.", "D": "Değil."}, "K6 eleştirel"))
S.append(q("O", ["sütun"], "V07", "", "<b>Grafiğe göre dönem boyunca en az kullanılan strateji ve kullanılma sayısı hangisidir?</b>",
  ["Eleştirel – 4", "Empati – 5", "Tartışma – 7", "Güdümlü – 9"], "En az.",
  {"B": "İkinci.", "C": "Değil.", "D": "Değil."}, "K7 sütun en az", tur="grafikli"))
S.append(q("K", ["kart"], "V08", "", "<b>Dördüncü karttaki karşılıklı iki farklı renk balon ve terazi hangi stratejiyi temsil eder?</b>",
  ["Tartışma", "Yaratıcı konuşma", "Güdümlü konuşma", "Empati kurarak konuşma"], "Karşıt görüş.",
  {"B": "1. kart.", "C": "2. kart.", "D": "3. kart."}, "K8 kart simgesi"))
S.append(q("Z", ["pasta"], "V09", "", "<b>Grafiğe göre münazarada kararsız kalmayan dinleyicilerin oranı yüzde kaçtır?</b>",
  ["80", "45", "35", "20"], "45+35.",
  {"B": "A.", "C": "B.", "D": "Kararsız."}, "K9 pasta toplam", tur="grafikli"))
S.append(q("O", ["telefon"], "V10", "", "<b>Ali'nin hastanedeki arkadaşı Can'la telefonda konuşurken öncelikle kullanması gereken strateji hangisidir?</b>",
  ["Empati kurarak konuşma", "Tartışma", "Eleştirel konuşma", "Güdümlü konuşma"], "Hasta arkadaş.",
  {"B": "Uygunsuz.", "C": "Uygunsuz.", "D": "Yönerge yok."}, "K10 durum-strateji"))
S.append(q("Z", ["çizgi"], "V12", "", "<b>Grafiğe göre münazarada A grubunun stratejisinin etkisi için en doğru yargı hangisidir?</b>",
  ["A grubu turlar ilerledikçe dinleyicileri giderek daha çok ikna etmiştir.", "B grubu her turda desteğini artırmıştır.", "İki grubun desteği değişmemiştir.", "Açılışta A grubu B grubundan daha çok destek almıştır."], "40→62.",
  {"B": "Ters.", "C": "Değişti.", "D": "40<45."}, "K11 çizgi ikna", tur="grafikli"))
S.append(q("K", ["seçim"], "V13", "", "<b>Okul meclisi seçiminde Can'ın konuşmasında öncelikle kullanması gereken strateji hangisidir?</b>",
  ["İkna etme", "Güdümlü konuşma", "Yaratıcı konuşma", "Empati kurarak konuşma"], "Oy isteme.",
  {"B": "Değil.", "C": "Değil.", "D": "İkincil."}, "K12 seçim konuşması"))
S.append(q("O", ["kitap kulübü"], "V15", "", "<b>Kitap kulübünde Defne ile Emre'nin balonlarından anlaşılan durum hangisidir?</b>",
  ["Kitap hakkında farklı görüşte olup tartıştıkları", "İkisinin de kitabı beğendiği", "İkisinin de kitabı okumadığı", "Kitabın adını bilmedikleri"], "Tik/çarpı.",
  {"B": "Çarpı var.", "C": "Bilgi yok.", "D": "Bilgi yok."}, "K13 farklı görüş"))
S.append(t("K", ["durum"], "\"Öğretmen, 'Yüz yıl sonra okullar nasıl olacak? Hayal edip anlatınız.' dedi.\"\n\n<b>Öğrencilerin bu etkinlikte kullanacağı strateji hangisidir?</b>",
  ["Yaratıcı konuşma", "Tartışma", "Eleştirel konuşma", "Empati kurarak konuşma"], "Hayal.",
  {"B": "Değil.", "C": "Değil.", "D": "Değil."}, "K14 strateji belirleme"))
S.append(t("O", ["hatalı"], "\"Münazarada Kerem, karşı grubun konuşmacısı konuşurken sürekli araya girip 'Saçmalıyorsun!' diye bağırdı.\"\n\n<b>Kerem'in davranışı tartışma stratejisinin hangi kuralına aykırıdır?</b>",
  ["Söz sırasına uyma ve karşı görüşe saygı gösterme", "Konuyla ilgili konuşma", "Kanıt kullanma", "Süreyi doldurma"], "Saygı.",
  {"B": "Değil.", "C": "Değil.", "D": "Değil."}, "K15 tartışma kuralı"))
S.append(t("Z", ["öncüllü"], "\"Okul bahçesine kütüphane köşesi yapılmasını isteyen Selin, müdürü ikna etmek için: (I) Öğrencilerin yüzde 70'inin bunu istediğini gösteren anket sonucunu sundu. (II) 'Siz zaten hiçbir şeyi önemsemiyorsunuz.' dedi. (III) Benzer bir köşenin başka okulda okuma oranını artırdığını örnek verdi.\"\n\n<b>Selin'in hangi davranışları ikna edici konuşmaya uygundur?</b>",
  ["I ve III", "Yalnız II", "I ve II", "II ve III"], "II saldırı.",
  {"B": "Yanlış.", "C": "II.", "D": "II."}, "K16 öncüllü ikna"))
S.append(t("O", ["eleştirel"], "<b>Aşağıdaki cümlelerin hangisi eleştirel konuşmaya örnektir?</b>",
  ["\"Haberde verilen sayılar birbiriyle çelişiyor; bu bilgilerin kaynağını sorgulamalıyız.\"", "\"Uzayda yaşayan bir kedi düşünün.\"", "\"Çok üzüldüğünü anlıyorum.\"", "\"Önce birinci kartı, sonra ikinci kartı anlatacağım.\""], "Sorgulama.",
  {"B": "Yaratıcı.", "C": "Empati.", "D": "Güdümlü."}, "K17 eleştirel cümle"))
S.append(t("K", ["ikna ögesi"], "<b>İkna edici konuşmanın en güçlü dayanağı aşağıdakilerden hangisidir?</b>",
  ["Gerekçe, kanıt ve örnekler", "Sesi sürekli yükseltmek", "Karşı tarafı küçümsemek", "Aynı cümleyi defalarca tekrarlamak"], "Kanıt.",
  {"B": "Değil.", "C": "Saygısız.", "D": "Etkisiz."}, "K18 ikna dayanağı"))
S.append(t("Z", ["uzun şıklı"], "<b>Aşağıdaki öğrencilerden hangisi konuşma stratejisini duruma en uygun biçimde seçmiştir?</b>",
  ["Nehir, sınavdan düşük not alıp üzülen arkadaşıyla konuşurken önce onun duygularını anladığını söyledi, ardından birlikte çalışmayı önerdi.", "Kaan, okul gezisi için müdürü ikna etmeye çalışırken hiçbir gerekçe göstermeden sadece 'Lütfen' dedi.", "Ece, öğretmenin verdiği yönergeleri dinlemeden konuşmasını istediği sırayla yaptı.", "Umut, cenaze evinde yaratıcı bir hayal hikâyesi anlattı."], "Empati uygun.",
  {"B": "Gerekçesiz.", "C": "Yönerge ihlali.", "D": "Uygunsuz."}, "K19 duruma uygun strateji"))
S.append(t("O", ["dönüşüm"], "\"Ödevlerimizi zamanında yapmalıyız.\"\n\n<b>Bu cümleyi ikna edici bir konuşmaya dönüştürmek için eklenebilecek en uygun ifade hangisidir?</b>",
  ["\"Çünkü zamanında yapılan ödevler konuyu pekiştirir ve sınav öncesi stresimizi azaltır.\"", "\"Ödevler bazen sıkıcıdır.\"", "\"Arkadaşım dün ödevini unuttu.\"", "\"Ödev defterim mavi renklidir.\""], "Gerekçe.",
  {"B": "Zayıflatır.", "C": "İlgisiz.", "D": "İlgisiz."}, "K20 ikna cümlesi"))
O = []
O.append(om("K", "V11", [("a", "Tablonun sütun başlıklarını 'Strateji' ve 'Kullanılacağı bir durum' olarak düşünüp altı satırı doldurunuz.", "Altı strateji ve durumu", 9), ("b", "En sık kullandığınız stratejiyi belirtiniz.", "Uygun cevap", 3)], "a ve b doğru: 12 puan.", "a 9; b 3."))
O.append(om("O", "V14", [("a", "Röportajda sunucunun ve Zeynep'in kullandığı konuşma stratejilerini yazınız.", "Güdümlü soru-cevap", 6), ("b", "Zeynep'in cevaplarını etkili kılmak için iki öneri yazınız.", "Açık, gerekçeli", 6)], "a ve b doğru: 12 puan.", "a 6; b 6."))
O.append(om("O", "V03", [("a", "Zeynep'in Emre'ye empati kurarak söyleyebileceği iki cümle yazınız.", "Uygun cümleler", 8), ("b", "Empati kurarak konuşmanın arkadaşlığa katkısını yazınız.", "Güven, destek", 4)], "a ve b doğru: 12 puan.", "a 8; b 4."))
O.append(om("Z", "V12", [("a", "Açılıştan kapanışa A ve B gruplarının destek oranlarındaki değişimi yazınız.", "A +22; B -15", 5), ("b", "A grubunun başarısının olası nedenini ikna stratejisiyle ilişkilendiriniz.", "Kanıtlı ikna", 6)], "a ve b doğru: 11 puan.", "a 5; b 6.", tur="grafik"))
O.append(M("Z", "metin", "Okulunuzda \"Teneffüs süreleri uzatılmalı mı?\" konulu bir münazara yapılacaktır. Seçtiğiniz grup adına yapacağınız konuşmanın metnini yazınız. Metninizde görüşünüzü açıkça belirtiniz; en az iki gerekçe ve bir kanıtla ikna edici konuşma yapınız, karşı görüşü saygılı bir dille eleştirel biçimde değerlendiriniz ve sözünüzü etkili bir çağrıyla bitiriniz.",
  [], "Ölçütlerin tamamı: 53 puan.", "Görüş (6); iki gerekçe ve kanıt (18); karşı görüşün eleştirel değerlendirmesi (12); saygılı dil (6); çağrı ve yazım (11).", "Metin yok.",
  puan=53, beklenen="İkna, tartışma ve eleştirel stratejileri birlikte kullanan münazara konuşması.", cevap_mm=140))
bitir(8, K, MET, H, "T8_2_3", "Konuşma stratejileri", S, O, kok)
