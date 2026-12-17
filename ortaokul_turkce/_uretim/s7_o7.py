"""7 · T.O.7.7 · Metnin derin anlamına yönelik basit çıkarımlar · Test 01 (20) + OYSS 01 (5)."""
import sys; sys.path.insert(0, "/mnt/project-files/ortaokul_turkce/_calisma/gen5")
from ortak5 import *
K = "T.O.7.7"; MET = "Metnin derin anlamını belirlemeye yönelik basit çıkarımlar yapabilme"
H = "1. Tema · 1-6. hafta · derin anlam ve çıkarım"
ETIKETLI = {}
TARIF = {
 "V01": "Apartman girişi: damlayan şemsiye, ıslak ayak izleri; pencerede güneş ve gökkuşağı.",
 "V02": "Madalyalı Defne ve antrenörü; kürsü ve konfeti.",
 "V03": "Salonda kırık vazo ve dökülmüş su; koltukta kedi; perde içeri uçuşuyor.",
 "V04": "Çalışma masası: yarım çizim; yerde ve çöpte buruşturulmuş kâğıtlar.",
 "V05": "Kapı önünde çok sayıda ayakkabı, askıda paltolar, şeker kâsesi.",
 "V06": "Dede ve Zeynep; masada sandıktan çıkmış mektuplar, kasket, madalya.",
 "V07": "Ali pencerede, uzaklaşan eskici arabasına bakıyor; boş raf.",
 "V08": "Gece masada uyuklayan Emre; açık kitap; bildirimli telefon; saat 11.30.",
 "V09": "Sahilde kutudaki yaralı martıya bakan Elif; ilk yardım kutusu.",
 "V10": "Teneffüs: grup top oynuyor; bankta tek başına Elif ve yeni çanta.",
 "V11": "Doğum günü sonrası dağınık masa; saat 10.00, pencere karanlık.",
 "V12": "Karlı yolda tekerlek ve ayak izleri köyün dışına, dağ yoluna dönüyor.",
 "G01": "Sütun grafik: Defne'nin haftalık antrenman saatleri 4,5,6,8,9,12.",
}
kok, SET, V, W = kur(7, K, TARIF, ETIKETLI)
GK = "/mnt/project-files/gorseller/turkce/7/T.O.7.7/"
bar(GK + "T7_O7_G01.png", ["1. hf", "2. hf", "3. hf", "4. hf", "5. hf", "6. hf"], [4, 5, 6, 8, 9, 12], "Defne'nin haftalık antrenman süresi", 12, "Saat")
R = "Görseli inceleyiniz.\n\n"
D = {k: "Görselde " + t[0].lower() + t[1:] + "\n\n" for k, t in {
"V01": "bir apartman girişi vardır: kapının yanında ucundan su damlayan kapalı bir şemsiye durmakta, paspastan içeri doğru ıslak ayak izleri uzanmaktadır; pencereden parlayan güneş ve gökkuşağı görünmektedir.",
"V02": "bir yarışın bitişi vardır: boynunda altın madalya olan Defne'nin gözlerinden yaş süzülmekte ama yüzü gülümsemektedir; antrenörü yanında ona bir şey göstermektedir; arkada kürsü ve havada konfetiler vardır.",
"V03": "bir salon vardır: yerde kırık bir vazo ve dağılmış su durmaktadır; koltukta kuyruğu kabarmış bir kedi oturmaktadır; açık pencerenin perdesi rüzgârla içeri doğru uçuşmaktadır.",
"V04": "Can'ın çalışma masası vardır: masada yarım kalmış bir uçak çizimi, kırık uçlu kalemler ve silgi kırıntıları durmaktadır; masanın dibindeki çöp kutusu ve yer, buruşturulmuş kâğıtlarla doludur.",
"V05": "bir evin kapı önü vardır: paspasın yanında aileden olmayan büyük boy ayakkabılarla birlikte çok sayıda ayakkabı dizilmiştir; askıda yabancı paltolar asılıdır; kapının yanında şekerle dolu bir kâse vardır.",
"V06": "dede ile Zeynep bir masada karşılıklı oturmaktadır: masada sandıktan çıkarılmış sararmış mektuplar, eski bir asker kasketi ve bir madalya vardır; Zeynep elindeki eski fotoğrafa bakmaktadır.",
"V07": "Ali odasında pencerenin önünde durmakta, sokağın sonunda uzaklaşan eskici arabasına bakmaktadır; arabanın en üstünde Ali'nin oyuncak ayısı vardır; odadaki oyuncak rafı boştur.",
"V08": "gece saat 11.30'da Emre çalışma masasında sandalyesinde uyuklamaktadır; önünde açık bir kitap durmaktadır; yanındaki telefonun ekranında çok sayıda okunmamış bildirim vardır.",
"V09": "Elif sahilde dizlerinin üstüne çökmüş, karton bir kutunun içindeki kanadı sargılı martıya avucuyla su vermektedir; yanında açılmış bir ilk yardım kutusu vardır.",
"V10": "bir okul bahçesinde teneffüs vardır: Ali, Can, Zeynep ve Defne birlikte top oynamaktadır; kenardaki bankta Elif tek başına oturmuş, kucağında etiketi üstünde yeni bir çanta ile gruba bakmaktadır.",
"V11": "bir salon vardır: masada mumları sönmüş, yarısı yenmiş bir pasta, boş bardaklar ve açılmış hediye paketleri durmaktadır; yerde konfetiler vardır; balonların bir kısmı inmiştir; saat 10.00'ı göstermekte, pencere karanlıktır.",
"V12": "karlı bir köy yolu vardır: yolda iki paralel tekerlek izi, aralarında öküz ayak izleri ve yanında insan ayak izleri görülmektedir; izler köydeki taş eve gitmeyip köyün dışına, dağ yoluna doğru dönmektedir.",
}.items()}
ILKE = "Metindeki ve görseldeki ipuçları birleştirilerek açıkça söylenmeyen anlam çıkarılır."
def q(z, kal, v, kok_, o, veri, c, mantik, **k):
    return Q(z, ["görselli"] + kal, "resim", R + D[v] + kok_, o, "A", ILKE, veri, "Doğru cevap A'dır.", c, beceri="görselden çıkarım", mantik=mantik, **k, **V(v))
def t(z, kal, kok_, o, veri, c, mantik, **k):
    return Q(z, kal, "metin", kok_, o, "A", ILKE, veri, "Doğru cevap A'dır.", c, beceri="metinden çıkarım", mantik=mantik, **k)
S = []
S.append(q("K", ["çıkarım"], "V01", "<b>Görseldeki ipuçlarına göre aşağıdakilerden hangisi söylenebilir?</b>",
  ["Eve gelen kişi yağmura yakalanmış, yağmur ise az önce dinmiştir.", "Dışarıda şu anda sağanak yağmur yağmaktadır.", "Şemsiye uzun zamandır kullanılmamaktadır.", "Evde kimse yaşamamaktadır."], "Islak iz + damlayan şemsiye + gökkuşağı.",
  {"B": "Görsel yanlış okunmuş: güneş ve gökkuşağı var.", "C": "Görsel yanlış okunmuş: şemsiye ıslak.", "D": "Dayanaksız yorum: içeri izler var."}, "K1 ipucu birleştirme"))
S.append(q("K", ["duygu"], "V02", "<b>Defne'nin gözyaşlarının anlamıyla ilgili en doğru çıkarım hangisidir?</b>",
  ["Defne, emeğinin karşılığını almanın sevinciyle ağlamaktadır.", "Defne yarışı kaybettiği için üzülmektedir.", "Defne sakatlandığı için acı çekmektedir.", "Defne antrenörüne kırılmıştır."], "Altın madalya + gülümseme + konfeti.",
  {"B": "Görsel yanlış okunmuş: altın madalya var.", "C": "Dayanaksız yorum.", "D": "Görsel yanlış okunmuş: antrenör yanında."}, "K2 duygu çıkarımı"))
S.append(q("O", ["öncüllü"], "V03", "I. Vazoyu rüzgârın ya da kedinin devirmiş olması mümkündür.\nII. Vazo kesinlikle kedi tarafından kırılmıştır.\nIII. Olay pencere açıkken gerçekleşmiştir.\n\n<b>Görselden yola çıkılarak yapılan çıkarımlardan hangileri kanıtlarla desteklenir?</b>",
  ["I ve III", "Yalnız II", "II ve III", "I, II ve III"], "Kabarmış kedi + uçuşan perde: iki olası neden; kesinlik yok.",
  {"B": "Aşırı genelleme: kesinlik yok.", "C": "Aşırı genelleme: II kesin değil.", "D": "Aşırı genelleme: II kesin değil."}, "K3 kanıt-kesinlik", sabit_sira=True))
S.append(q("O", ["karakter"], "V04", "<b>Görseldeki ipuçlarına göre Can'ın kişiliği hakkında hangisi söylenebilir?</b>",
  ["Mükemmeliyetçidir; istediği sonuca ulaşana kadar defalarca yeniden dener.", "Resim yapmayı hiç sevmez.", "Masasını her zaman düzenli tutar.", "İşini aceleyle bitirip hemen bırakır."], "Çok sayıda buruşturulmuş deneme + yarım çizim.",
  {"B": "Dayanaksız yorum: emek gösteriyor.", "C": "Görsel yanlış okunmuş: masa dağınık.", "D": "Görsel yanlış okunmuş: denemeler çok."}, "K4 karakter çıkarımı"))
S.append(q("O", ["durum"], "V05", "<b>Görseldeki ipuçlarına göre evde ne olduğu en doğru biçimde hangisiyle açıklanır?</b>",
  ["Bayram nedeniyle eve misafirler gelmiştir.", "Ev halkı tatile gitmiştir.", "Evde ayakkabı satışı yapılmaktadır.", "Ev yeni taşınılmış, henüz boştur."], "Yabancı ayakkabı ve paltolar + şeker kâsesi.",
  {"B": "Görsel yanlış okunmuş: ayakkabılar kapıda.", "C": "Dayanaksız yorum.", "D": "Dayanaksız yorum."}, "K5 durum çıkarımı"))
S.append(q("Z", ["bağlam", "uzun şıklı"], "V06", "<b>Görseldeki nesnelere göre dedenin Zeynep'le paylaştığı şey en doğru hangisiyle açıklanır?</b>",
  ["Dede, sandıkta sakladığı mektup, kasket ve madalyayla torununa geçmişte yaşadığı askerlik yıllarını ve bu yılların hatıralarını aktarmaktadır.", "Dede, sandığı satmak istediği için içindekileri torununa göstererek eşyaların fiyatını belirlemeye çalışmaktadır.", "Dede, Zeynep'in okul ödevi için yeni aldığı malzemeleri masaya dizmiş ve ona bunları nasıl kullanacağını öğretmektedir.", "Dede, torununa mektup yazmayı öğretmek için masaya boş kâğıtlar koymuş ve ilk mektubu birlikte yazmaya başlamışlardır."], "Sararmış mektuplar, asker kasketi, madalya, eski fotoğraf.",
  {"B": "Dayanaksız yorum.", "C": "Görsel yanlış okunmuş: eşyalar eski.", "D": "Görsel yanlış okunmuş: mektuplar sararmış."}, "K6 nesneden geçmiş"))
S.append(q("O", ["duygu"], "V07", "<b>Ali'nin içinde bulunduğu durumla ilgili en doğru çıkarım hangisidir?</b>",
  ["Oyuncaklarının eskiciye verilmesine içten içe üzülmektedir.", "Eskiciden yeni oyuncaklar satın almıştır.", "Oyuncaklarını kendi isteğiyle sevinerek vermiştir.", "Eskiciyi daha önce hiç görmemiştir."], "Boş raf + arabanın üstünde ayısı + camdan bakan Ali.",
  {"B": "Görsel yanlış okunmuş: raf boş.", "C": "Dayanaksız yorum: pencereden gidişi izliyor.", "D": "Dayanaksız yorum."}, "K7 sessiz duygu"))
S.append(q("Z", ["neden-sonuç"], "V08", "<b>Görseldeki ipuçlarına göre Emre'nin ders çalışamamasının nedeni en doğru hangisidir?</b>",
  ["Telefonla geç saate kadar oyalanıp yorulmuş olması", "Kitabının elinde olmaması", "Odasının çok aydınlık olması", "Sabah çok erken uyanmış olması"], "Saat 11.30, çok sayıda bildirim, açık kitap.",
  {"B": "Görsel yanlış okunmuş: kitap açık.", "C": "Görsel yanlış okunmuş: gece, loş.", "D": "Dayanaksız yorum."}, "K8 neden çıkarımı"))
S.append(q("K", ["karakter"], "V09", "<b>Görsele göre Elif için hangisi söylenebilir?</b>",
  ["Merhametli ve sorumluluk sahibi biridir.", "Hayvanlardan korkan biridir.", "Denizde yüzmeyi seven biridir.", "Martıyı evcil hayvan olarak satın almıştır."], "Yaralı martıya su, sargı, ilk yardım kutusu.",
  {"B": "Görsel yanlış okunmuş: martıya yakın.", "C": "Dayanaksız yorum.", "D": "Dayanaksız yorum."}, "K9 davranıştan kişilik"))
S.append(q("O", ["bağlam"], "V10", "<b>Görseldeki ipuçlarına göre Elif hakkında en doğru çıkarım hangisidir?</b>",
  ["Okula yeni gelmiş ve henüz arkadaş edinememiştir.", "Top oynamayı hiç sevmemektedir.", "Arkadaşlarına küsmüştür.", "Ceza aldığı için bankta oturmaktadır."], "Etiketi üstünde yeni çanta + tek başına + gruba bakış.",
  {"B": "Dayanaksız yorum: gruba bakıyor.", "C": "Dayanaksız yorum.", "D": "Dayanaksız yorum."}, "K10 yeni öğrenci"))
S.append(q("K", ["zaman"], "V11", "<b>Görseldeki ipuçlarına göre hangisi söylenebilir?</b>",
  ["Doğum günü kutlaması sona ermiş, misafirler gitmiştir.", "Kutlama henüz başlamak üzeredir.", "Pasta hiç kesilmemiştir.", "Kutlama sabah yapılmaktadır."], "Sönmüş mum, yarım pasta, inen balonlar, saat 10.00 ve karanlık.",
  {"B": "Görsel yanlış okunmuş: mumlar sönmüş.", "C": "Görsel yanlış okunmuş: yarısı yenmiş.", "D": "Görsel yanlış okunmuş: pencere karanlık."}, "K11 zaman çıkarımı"))
S.append(q("Z", ["iz sürme"], "V12", "<b>Görseldeki izlere göre hangisi söylenebilir?</b>",
  ["Bir kişi öküzün çektiği bir arabayla köyden ayrılıp dağ yoluna gitmiştir.", "Bir kişi yalnız başına yürüyerek taş eve girmiştir.", "Yoldan yalnızca bir otomobil geçmiştir.", "İzler kar yağmadan önce oluşmuştur."], "Tekerlek + öküz izi + insan izi; dağ yoluna dönüş; karda iz.",
  {"B": "Görsel yanlış okunmuş: izler eve gitmiyor.", "C": "Görsel yanlış okunmuş: öküz izi var.", "D": "Dayanaksız yorum: iz karın üstünde."}, "K12 iz okuma"))
S.append(Q("O", ["grafikli", "öncüllü"], "grafik", "Grafikte Defne'nin yarıştan önceki altı haftadaki antrenman süreleri verilmiştir: 1. hafta 4, 2. hafta 5, 3. hafta 6, 4. hafta 8, 5. hafta 9, 6. hafta 12 saat.\n\nI. Defne her hafta bir önceki haftadan daha fazla çalışmıştır.\nII. Defne'nin madalyası şans eseri gelmiştir.\nIII. En büyük artış 5. haftadan 6. haftaya olmuştur.\n\n<b>Grafiğe göre numaralanmış yargılardan hangileri desteklenir?</b>",
  ["I ve III", "Yalnız II", "II ve III", "I, II ve III"], "A", ILKE, "Süre her hafta artıyor; artışlar 1,1,2,1,3: en büyüğü 5→6. hafta.", "Doğru cevap A'dır.",
  {"B": "Dayanaksız yorum: düzenli emek görülüyor.", "C": "Dayanaksız yorum: II desteklenmez.", "D": "Dayanaksız yorum: II desteklenmez."}, beceri="grafikten çıkarım", mantik="K13 grafik", sabit_sira=True, **V("G01")))
S.append(t("K", ["metin", "bağlam"], "Annem sofraya tabakları koyarken bir an durdu, sonra dördüncü tabağı sessizce dolaba geri kaldırdı. Babamın sandalyesine kimse oturmadı.\n\n<b>Bu metinden aşağıdakilerden hangisi çıkarılabilir?</b>",
  ["Aileden biri o akşam evde değildir.", "Annenin tabakları kırılmıştır.", "Aile yemeği dışarıda yiyecektir.", "Annenin misafir beklediği anlaşılmaktadır."], "Dördüncü tabak kaldırılıyor + boş sandalye.",
  {"B": "Dayanaksız yorum.", "C": "Metin yanlış okunmuş: sofra kuruluyor.", "D": "Metin yanlış okunmuş: tabak azaltılıyor."}, "K14 eksik kişi"))
S.append(t("O", ["metin", "uzun şıklı"], "Kerem karnesini alınca koşarak eve gitmedi. Yolda her vitrinin önünde durdu, parkta salıncakta uzun uzun sallandı. Eve vardığında zili çalmadan önce karnesini çantasının en dibine yerleştirdi.\n\n<b>Bu metinden Kerem'le ilgili hangisi çıkarılabilir?</b>",
  ["Karnesindeki notlardan memnun olmadığı için eve gitmeyi geciktirmiş ve karnesini ailesinden saklamak istemiştir.", "Karnesindeki notlar çok yüksek olduğu için ailesine sürpriz yapmak amacıyla karnesini saklamaya karar vermiştir.", "Parkta arkadaşlarıyla buluşacağı için eve uğramadan önce bir süre oyun oynamayı ve dinlenmeyi tercih etmiştir.", "Alışveriş yapması gerektiği için vitrinlere bakmış, ihtiyacı olan şeyleri bulunca da eve dönmeye karar vermiştir."], "Gecikme + karneyi en dibe saklama.",
  {"B": "Dayanaksız yorum: oyalanma isteksizlik.", "C": "Metin yanlış okunmuş: arkadaş yok.", "D": "Metin yanlış okunmuş: alışveriş yok."}, "K15 davranıştan duygu"))
S.append(t("Z", ["metin", "öncüllü"], "Nine, torununun her yaz geldiği köy evinde, pencerenin önüne iki çay bardağı koydu. Yolu gözledi, akşam olunca bardaklardan birini içti, diğerini çaydanlığa geri boşalttı.\n\nI. Nine birini beklemiştir.\nII. Beklenen kişi o gün gelmemiştir.\nIII. Nine çayı sevmemektedir.\n\n<b>Metinden hangileri çıkarılabilir?</b>",
  ["I ve II", "Yalnız III", "II ve III", "I, II ve III"], "İki bardak + yol gözleme + ikinci çayın boşaltılması.",
  {"B": "Dayanaksız yorum: çayını içti.", "C": "Dayanaksız yorum: III yanlış.", "D": "Dayanaksız yorum: III yanlış."}, "K16 bekleyiş", sabit_sira=True))
S.append(t("O", ["metin", "mecaz"], "\"Sınıfın kapısını açtığında kırk çift göz ona döndü. Yanakları kızardı, adımları birbirine dolandı.\"\n\n<b>Bu cümlelerde anlatılan kişinin duygusu hangisidir?</b>",
  ["Utanç ve heyecan", "Öfke", "Özlem", "Hayal kırıklığı"], "Kızaran yanaklar, dolanan adımlar, herkesin bakışı.",
  {"B": "Dayanaksız yorum.", "C": "Dayanaksız yorum.", "D": "Dayanaksız yorum."}, "K17 beden dili"))
S.append(t("Z", ["metin", "bağlam"], "Ressam yıllarca yalnızca gri tonlarla çalıştı. Kızı doğduktan sonraki ilk tablosunda tuvalin köşesine küçük, sarı bir güneş yerleştirdi.\n\n<b>Metinde sarı güneşle sezdirilen anlam hangisidir?</b>",
  ["Kızının doğumu ressamın hayatına umut ve neşe getirmiştir.", "Ressam gri boyasını bitirmiştir.", "Ressam artık yalnızca doğa resmi yapacaktır.", "Kızı ressama boya hediye etmiştir."], "Gri → sarı güneş, doğumdan sonra.",
  {"B": "Dayanaksız yorum: sembol anlam.", "C": "Aşırı genelleme.", "D": "Dayanaksız yorum: kız yeni doğmuş."}, "K18 simge"))
S.append(t("O", ["metin", "uzun şıklı"], "Okul müdürü, törende ödül alan öğrencilerin adlarını okurken bir an durdu ve gözlüğünü düzeltti: \"Bu yıl en çok gelişme gösteren öğrencimiz… Ayşe Kara!\" Salonda kısa bir sessizlik oldu, ardından arka sıralardan başlayan alkış bütün salonu sardı.\n\n<b>Metne göre hangisi çıkarılabilir?</b>",
  ["Ayşe'nin ödül alması beklenmeyen bir durumdu; ancak arkadaşları onun başarısını gönülden kutlamıştır.", "Ayşe her yıl okulun en başarılı öğrencisi seçildiği için kimse bu ödüle şaşırmamış, alkış da kısa sürmüştür.", "Müdür, Ayşe'nin adını okurken yanlışlık yaptığını fark ettiği için duraklamış ve gözlüğünü düzeltmiştir.", "Salondakiler Ayşe'nin ödül almasını haksız buldukları için önce sessiz kalmış, sonra istemeye istemeye alkışlamıştır."], "Kısa sessizlik (şaşkınlık) + yayılan alkış.",
  {"B": "Metin yanlış okunmuş: sessizlik var.", "C": "Dayanaksız yorum.", "D": "Dayanaksız yorum: alkış salonu sarıyor."}, "K19 tepkiden çıkarım"))
S.append(t("K", ["metin"], "Bahçedeki eski ceviz ağacı kesildikten sonra dedem bir daha o pencerenin önüne oturmadı.\n\n<b>Bu cümleden hangisi çıkarılabilir?</b>",
  ["Dedenin ceviz ağacıyla duygusal bir bağı vardır.", "Dede pencereden hiç hoşlanmaz.", "Ağacı dede kesmiştir.", "Dede ceviz yemeyi bırakmıştır."], "Ağaç kesilince pencere bırakılıyor.",
  {"B": "Dayanaksız yorum.", "C": "Metin yanlış okunmuş: kim kestiği yok.", "D": "Dayanaksız yorum."}, "K20 bağ"))
O = []
O.append(M("K", "resim", R + D["V04"].strip(),
  [("a", "Görseldeki üç ipucunu yazınız.", "Buruşturulmuş kâğıtlar, kırık uçlu kalemler, silgi kırıntıları/yarım çizim", 6),
   ("b", "Bu ipuçlarından Can hakkında bir çıkarım yazınız.", "Çok çalışan, vazgeçmeyen, mükemmeliyetçi", 6)],
  "a ve b doğru: 12 puan.", "a her ipucu 2; b 6.", "İpucu belirlenmemiş.", **W("V04")))
O.append(M("O", "resim", R + D["V12"].strip(),
  [("a", "İzlerden kimlerin/nelerin geçtiğini yazınız.", "Öküz arabası (tekerlek + öküz) ve bir insan", 6),
   ("b", "İzlere dayanarak kısa bir olay tahmini yazınız.", "Biri köyden ayrılıp dağa doğru (odun vb.) gitmiş", 6)],
  "a ve b doğru: 12 puan.", "a 6; b 6.", "İzler okunamamış.", **W("V12")))
O.append(M("O", "metin", "Nine, torununun her yaz geldiği köy evinde, pencerenin önüne iki çay bardağı koydu. Yolu gözledi, akşam olunca bardaklardan birini içti, diğerini çaydanlığa geri boşalttı.",
  [("a", "Metinde açıkça söylenmeyen ama sezdirilen iki bilgiyi yazınız.", "Nine torununu bekliyor; torun gelmedi", 6),
   ("b", "Ninenin duygusunu yazıp bunu metindeki bir ayrıntıyla destekleyiniz.", "Özlem/hayal kırıklığı; ikinci çayı geri boşaltması", 6)],
  "a ve b doğru: 12 puan.", "a 6; b duygu 3, kanıt 3.", "Çıkarım yapılmamış."))
O.append(M("Z", "resim", R + D["V10"].strip(),
  [("a", "Elif'in durumuna ilişkin bir çıkarımı ipucuyla yazınız.", "Okula yeni gelmiş; etiketi üstündeki çanta, yalnızlık", 5),
   ("b", "Gruptaki bir öğrencinin yapabileceği bir davranışı yazınız.", "Elif'i oyuna çağırmak vb.", 6)],
  "a ve b doğru: 11 puan.", "a 5; b 6.", "Çıkarım yapılmamış.", **W("V10")))
O.append(M("Z", "metin", "Bir olayı doğrudan söylemeden, yalnızca ipuçlarıyla sezdiren kısa bir hikâye yazınız. Örneğin bir karakterin sevincini, üzüntüsünü ya da bir şeyi saklamasını hiç adını koymadan davranışlarla ve nesnelerle anlatınız. Hikâyenin sonunda okurun hangi çıkarımı yapmasını istediğinizi ayrı bir cümleyle belirtiniz. Hikâyeniz en az 8 cümle olsun.",
  [], "Ölçütlerin tamamı: 53 puan.", "Duygu/durumun adı konmadan sezdirilmesi 15; en az üç ipucu (her biri 6) 18; olay örgüsü tutarlılığı 6; hedef çıkarımın belirtilmesi 3; en az 8 cümle 3; yazım-noktalama 8.", "Hikâye yazılmamış.",
  puan=53, beklenen="İpuçlarıyla sezdirilen bir duygu/durum içeren en az 8 cümlelik hikâye ve hedef çıkarım.", cevap_mm=120))
bitir(7, K, MET, H, "T7_O7", "Derin Anlam ve Çıkarım", S, O, kok)
