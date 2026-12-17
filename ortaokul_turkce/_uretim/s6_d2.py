"""6 · T.D.6.2 · Dinlemede/izlemede strateji ve yöntem seçimlerini yönetebilme · Test 01 (20) + OYSS 01 (5)."""
import sys; sys.path.insert(0, "/mnt/project-files/ortaokul_turkce/_calisma/gen5")
from ortak5 import *
K = "T.D.6.2"; MET = "Dinlemede/izlemede strateji ve yöntem seçimlerini yönetebilme"
H = "1-2. Tema Dilimizin Zenginliği / Bağımsızlık Yolu · 1-9. hafta · dinleme stratejileri"
GK = "/mnt/project-files/gorseller/turkce/6/T.D.6.2/"
ETIKETLI = {"V06": None, "V07": None, "V08": None}
TARIF = {
 "V01": "Karanlık sınıfta perdede leylek ve göç yolu haritası; Zeynep sırasında, önündeki kâğıtta ortada daire ve dallardan oluşan kavram haritası taslağı.",
 "V02": "Konferans salonu: sahnede bilim insanı gök cisimlerini anlatıyor; salonda öğrenciler; birinin üstünde soru işaretli konuşma balonu.",
 "V03": "Tren istasyonu: tavandaki hoparlörden anons; Ali elinde biletle hoparlöre doğru bakıyor; yanında sohbet eden bir anne-baba; trende bekleyen tren.",
 "V04": "Tablette ceylan videosu duraklatılmış; alt çubukta soldan sağa beş simge: geri sar, oynat/duraklat, kaplumbağa (hız), alt yazı, ses.",
 "V05": "Defne kulaklıkla masal dinlerken kâğıda kale çiziyor; düşünce balonunda kale ve uçan halı; masada boya kalemleri.",
 "V06": "İki numaralı panel: 1'de Can ekranda video oynarken elindeki telefona bakıyor, bildirim balonları; 2'de telefon masada ters, Can ekrana bakıyor, defteri açık.",
 "V07": "Dört numaralı kart: 1 kulak + kalem, 2 kulak + soru işareti, 3 kulak + göz, 4 kulak + fırça.",
 "V08": "Üç numaralı kare: 1'de ekran kapalıyken Ali'nin düşünce balonunda başlık kartı ve soru işareti; 2'de video oynarken Ali not alıyor; 3'te ekran kapalı, Ali ve Elif konuşuyor.",
 "G01": "Sütun grafik: 6-A sınıfında öğrencilerin en çok kullandığı dinleme stratejisi: not alarak 10, soru sorarak 6, izleyerek 5, canlandırarak 3.",
}
kok, SET, V, W = kur(6, K, TARIF, ETIKETLI)
bar(GK + "T6_D2_G01.png", ["Not alarak", "Soru sorarak", "İzleyerek", "Canlandırarak"], [10, 6, 5, 3], "En çok kullanılan dinleme stratejisi", 12, "Öğrenci sayısı")
R = "Görseli inceleyiniz.\n\n"
ZY = "Zeynep sınıfta leyleklerin göç yolunu anlatan bir belgesel izlemektedir. Önündeki kâğıtta ortada bir daire ve ondan çıkan dallar vardır.\n\n"
TR = "Tren istasyonunda tavandaki hoparlörden bir anons yapılmaktadır. Elinde bileti olan Ali başını hoparlöre çevirmiştir; yanında bir anne ve baba kendi aralarında sohbet etmektedir.\n\n"
OY = "Tabletteki video oynatıcının alt çubuğunda soldan sağa beş simge vardır: kıvrık ok (geri sar), oynat/duraklat, kaplumbağa (oynatma hızı), iki çizgili kutu (alt yazı), hoparlör (ses).\n\n"
KT = "Kartlarda 1'de kulak ve kalem, 2'de kulak ve soru işareti, 3'te kulak ve göz, 4'te kulak ve fırça simgesi vardır.\n\n"
KR = "1. karede ekran kapalıyken Ali'nin düşünce balonunda başlık kartı ve soru işareti vardır; 2. karede video oynarken Ali not almaktadır; 3. karede ekran kapanmış, Ali ve Elif konuşmaktadır.\n\n"
G1 = "Grafikte, 6-A sınıfındaki öğrencilerin dinlerken en çok kullandıkları strateji ve öğrenci sayıları verilmiştir."
S = []
S.append(Q("K", ["görselli", "strateji", "belirleme"], "resim", R + ZY + "<b>Zeynep'in belgeseli izlerken kullandığı strateji hangisidir?</b>",
  ["Not alarak izleme", "Soru sorarak dinleme", "Canlandırarak dinleme", "Seçici dinleme"], "A", "Strateji, dinleyicinin davranışından belirlenir.", "Zeynep izlerken kâğıda kavram haritası çıkarmaktadır.", "Doğru cevap A'dır.",
  {"B": "Doğru ama ilgisiz: soru sormamaktadır.", "C": "Karıştırılan kavram: çizim hayal ürünü değildir.", "D": "Karıştırılan kavram: belirli bir bilgiyi ayıklamamaktadır."}, beceri="stratejiyi adlandırma", mantik="K2 belirleme", **V("V01")))
S.append(Q("O", ["görselli", "strateji", "ipucu"], "resim", R + ZY + "<b>Zeynep'in kâğıdındaki çizimin biçimi, onun nasıl not aldığına ilişkin neyi gösterir?</b>",
  ["Bilgileri ana kavram etrafında dallandırarak düzenlediğini", "Belgeseldeki her cümleyi aynen yazdığını", "Leyleğin resmini çizdiğini", "Hiç not almadığını"], "A", "Kavram haritası, bilgileri bir merkez etrafında düzenler.", "Ortada daire ve ondan çıkan dallar vardır.", "Doğru cevap A'dır.",
  {"B": "Ters ilişki: dallı yapı aynen yazmayı göstermez.", "C": "Karıştırılan kavram: kâğıtta leylek resmi yoktur.", "D": "Ters ilişki: kâğıtta not vardır."}, beceri="not alma biçimi", mantik="K4c görsel ipucu", **V("V01")))
S.append(Q("K", ["görselli", "strateji", "kavram"], "resim", R + "Konferans salonunda sahnedeki bilim insanı gök cisimlerini anlatmaktadır. Salondaki öğrencilerden Emre'nin üzerinde soru işaretli bir konuşma balonu vardır.\n\n<b>Emre'nin kullandığı dinleme stratejisi hangisidir?</b>",
  ["Soru sorarak katılımlı dinleme", "Not alarak dinleme", "Seçici dinleme", "Canlandırarak dinleme"], "A", "Katılımlı dinlemede dinleyici soru sorarak sürece katılır.", "Emre'nin balonunda soru işareti vardır.", "Doğru cevap A'dır.",
  {"B": "Doğru ama ilgisiz: not aldığı görülmez.", "C": "Karıştırılan kavram: belirli bilgiyi ayıklamak değildir.", "D": "Karıştırılan kavram: hayal etme değildir."}, beceri="katılımlı dinleme", mantik="K11 kavram", **V("V02")))
S.append(Q("O", ["görselli", "katılım", "olumsuz"], "resim", R + "Konferans salonunda sahnedeki bilim insanı gök cisimlerini anlatmaktadır. Salondaki öğrencilerden Emre'nin üzerinde soru işaretli bir konuşma balonu vardır.\n\n<b>Emre'nin bu stratejiyi doğru kullanabilmesi için aşağıdakilerden hangisini yapması <u>beklenmez</u>?</b>",
  ["Konuşmacının sözünü keserek hemen sorusunu sormak", "Sorusunu konuyla ilişkili tutmak", "Soru sırasının gelmesini beklemek", "Sorusunu kısa ve anlaşılır sormak"], "A", "Katılımlı dinlemede nezaket kurallarına uyulur.", "Söz kesmek dinleme kurallarına aykırıdır.", "Doğru cevap A'dır.",
  {"B": "Ters ilişki: beklenen davranıştır.", "C": "Ters ilişki: beklenen davranıştır.", "D": "Ters ilişki: beklenen davranıştır."}, beceri="katılım kuralları", mantik="K3 olumsuz", **V("V02")))
S.append(Q("O", ["görselli", "seçici dinleme", "neden"], "resim", R + TR + "<b>Ali'nin çevredeki sohbete değil anonsa yönelmesinin nedeni en çok hangisidir?</b>",
  ["Yolculuğuyla ilgili gerekli bilgiyi kaçırmamak", "Anne ile babanın sohbetini sevmemesi", "Anonsun sesinin çok yüksek olması", "Treni hiç beklememesi"], "A", "Seçici dinlemede amaca uygun bilgiye odaklanılır.", "Ali'nin elinde bilet vardır; anons yolculukla ilgilidir.", "Doğru cevap A'dır.",
  {"B": "Doğru ama ilgisiz: görselde ipucu yoktur.", "C": "Karıştırılan kavram: gerekçe ses düzeyi değildir.", "D": "Ters ilişki: elinde bileti vardır."}, beceri="seçici dinlemenin amacı", mantik="K6 neden", **V("V03")))
S.append(Q("Z", ["görselli", "seçici dinleme", "çıkarım"], "resim", R + TR + "<b>Ali'nin anonsu dinlerken en çok dikkat etmesi gereken bilgi hangisidir?</b>",
  ["Treninin hangi perondan ve saat kaçta kalkacağı", "İstasyon binasının ne zaman yapıldığı", "Anonsu yapan kişinin ses tonu", "Diğer yolcuların nereye gittiği"], "A", "Seçici dinlemede amaçla ilgili bilgi ayıklanır.", "Bilet sahibi bir yolcu için peron ve saat önemlidir.", "Doğru cevap A'dır.",
  {"B": "Doğru ama ilgisiz: yolculuğu etkilemez.", "C": "Doğru ama ilgisiz: bilgi değildir.", "D": "Doğru ama ilgisiz: Ali'yi ilgilendirmez."}, beceri="ayıklanacak bilgi", mantik="K4 çıkarım", **V("V03")))
S.append(Q("K", ["görselli", "oynatıcı", "uygulama"], "resim", R + OY + "<b>Videoda kaçırdığı bir cümleyi yeniden dinlemek isteyen bir öğrenci önce soldan kaçıncı simgeyi kullanmalıdır?</b>",
  ["1.", "2.", "3.", "5."], "A", "Oynatıcı denetimleri dinleme amacına göre kullanılır.", "Kıvrık ok (geri sar) soldan 1. simgedir.", "Doğru cevap A'dır.",
  {"B": "Karıştırılan kavram: yalnızca durdurur ya da başlatır.", "C": "Karıştırılan kavram: hızı değiştirir.", "D": "Karıştırılan kavram: sesi ayarlar."}, beceri="denetimi kullanma", mantik="K7 uygulama", sabit_sira=True, **V("V04")))
S.append(Q("Z", ["görselli", "oynatıcı", "eşleştirme"], "resim", R + OY + "I. Konuşmacı çok hızlı konuşuyor.\nII. Ortam gürültülü, sözcükler tam anlaşılmıyor.\nIII. Not almak için zaman gerekiyor.\n\n<b>Durumlar, kullanılması en uygun simgelerle eşleştirildiğinde hangisi elde edilir?</b>",
  ["I-kaplumbağa, II-alt yazı, III-duraklat", "I-alt yazı, II-kaplumbağa, III-ses", "I-geri sar, II-duraklat, III-kaplumbağa", "I-duraklat, II-ses, III-alt yazı"], "A", "Her sorun için uygun denetim seçilir.", "Hız için kaplumbağa, anlaşılmayan sözcük için alt yazı, not için duraklat.", "Doğru cevap A'dır.",
  {"B": "Karıştırılan kavram: I ve II yer değiştirmiştir.", "C": "Karıştırılan kavram: işlevler karışmıştır.", "D": "Karıştırılan kavram: işlevler karışmıştır."}, beceri="durum-denetim eşleştirme", mantik="Tip3k eşleştirme", sabit_sira=True, **V("V04")))
S.append(Q("O", ["görselli", "yaratıcı dinleme", "değerlendirme"], "resim", R + "Defne kulaklıkla bir masal dinlerken dinlediklerini kâğıda çizmektedir. Düşünce balonunda bir kale ve uçan halı vardır; masada boya kalemleri durmaktadır.\n\n<b>Defne'nin dinleme biçimiyle ilgili en doğru değerlendirme hangisidir?</b>",
  ["Dinlediklerini zihninde canlandırıp çizerek anlamını derinleştirmektedir.", "Dinlemeyi bırakıp resim yapmaya geçmiştir.", "Masalı ezberlemeye çalışmaktadır.", "Konuşmacıya soru sorarak dinlemektedir."], "A", "Canlandırarak dinlemede dinlenen zihinde görselleştirilir.", "Balondaki sahne çizdiği resimle aynıdır.", "Doğru cevap A'dır.",
  {"B": "Ters ilişki: kulaklık takılıdır, dinlemektedir.", "C": "Doğru ama ilgisiz: ezber ipucu yoktur.", "D": "Karıştırılan kavram: kayıttan dinlemektedir."}, beceri="canlandırarak dinleme", mantik="K13b değerlendirme", **V("V05")))
S.append(Q("Z", ["görselli", "dikkat", "karşılaştırma"], "resim", R + "1. panelde Can, ekranda video oynarken elindeki telefona bakmakta ve telefona bildirimler gelmektedir. 2. panelde telefon masada ters çevrilmiş, Can ekrana bakmakta ve defteri açıktır.\n\n<b>İki panel arasındaki temel fark hangisidir?</b>",
  ["1. panelde dikkat dağıtıcıya yönelmiş, 2. panelde dikkat dağıtıcıyı uzaklaştırıp izlemeye odaklanmıştır.", "1. panelde not almakta, 2. panelde not almamaktadır.", "1. panelde video kapalı, 2. panelde açıktır.", "İki panelde de aynı biçimde izlemektedir."], "A", "Dikkat yönetimi, dikkat dağıtıcıları kontrol etmektir.", "Telefon 2. panelde ters çevrilmiştir.", "Doğru cevap A'dır.",
  {"B": "Ters ilişki: defter 2. paneldedir.", "C": "Ters ilişki: iki panelde de video vardır.", "D": "Ters ilişki: davranış değişmiştir."}, beceri="dikkat yönetimini karşılaştırma", mantik="Tip2 karşılaştırma", **V("V06")))
S.append(Q("O", ["görselli", "dikkat", "amaç"], "resim", R + "1. panelde Can, ekranda video oynarken elindeki telefona bakmakta ve telefona bildirimler gelmektedir. 2. panelde telefon masada ters çevrilmiş, Can ekrana bakmakta ve defteri açıktır.\n\n<b>Can'ın 2. paneldeki davranışı hangi amaca yöneliktir?</b>",
  ["İzlediğini daha iyi anlamak için dikkatini toplamak", "Telefonunun şarjını korumak", "Videoyu daha hızlı bitirmek", "Arkadaşlarından gelen mesajları saklamak"], "A", "Strateji seçimi anlamayı artırmaya yöneliktir.", "Dikkat dağıtıcıyı uzaklaştırıp defterini açmıştır.", "Doğru cevap A'dır.",
  {"B": "Doğru ama ilgisiz: amaç bu değildir.", "C": "Doğru ama ilgisiz: hızla ilgisi yoktur.", "D": "Doğru ama ilgisiz: amaç bu değildir."}, beceri="davranışın amacı", mantik="K6b amaç", **V("V06")))
S.append(Q("K", ["görselli", "kartlar", "ipucu"], "resim", R + KT + "<b>Konuşmacının jest ve mimiklerini de takip ederek dinleyen bir öğrencinin stratejisi hangi kartla gösterilmiştir?</b>",
  ["3", "1", "2", "4"], "A", "Kart simgeleri stratejiyi gösterir.", "Kulak ve göz, dinlerken izlemeyi gösterir.", "Doğru cevap A'dır.",
  {"B": "Karıştırılan kavram: not almadır.", "C": "Karıştırılan kavram: soru sormadır.", "D": "Karıştırılan kavram: canlandırmadır."}, beceri="kart-strateji", mantik="K4b ipucu", sabit_sira=True, **V("V07")))
S.append(Q("Z", ["görselli", "kartlar", "öncüllü"], "resim", R + KT + "I. Zeynep'in belgeseli izlerken kavram haritası çıkarması 1. kartla gösterilir.\nII. Defne'nin dinlediği masalı çizmesi 4. kartla gösterilir.\nIII. Ali'nin istasyonda yalnızca anonsa odaklanması 2. kartla gösterilir.\n\n<b>Numaralanmış eşleştirmelerden hangileri doğrudur?</b>",
  ["I ve II", "Yalnız I", "II ve III", "I, II ve III"], "A", "Durumlar kart simgeleriyle eşleştirilir.", "Kalem not almayı (I), fırça canlandırmayı (II) gösterir; seçici dinleme soru işaretiyle gösterilmez (III).", "Doğru olanlar I ve II'dir.",
  {"B": "Eksik adım: II de doğrudur.", "C": "Karıştırılan kavram: III yanlıştır.", "D": "Karıştırılan kavram: III yanlıştır."}, beceri="durum-kart eşleştirme", mantik="K1 öncüllü", sabit_sira=True, **V("V07")))
S.append(Q("O", ["görselli", "süreç", "sıralama"], "resim", R + KR + "<b>Karelerde gösterilen dinleme aşamaları ve Ali'nin her aşamada yaptığı iş sırasıyla hangisinde doğru verilmiştir?</b>",
  ["Öncesi: tahmin etme - Sırası: not alma - Sonrası: dinlediklerini konuşma", "Öncesi: not alma - Sırası: tahmin etme - Sonrası: konuşma", "Öncesi: konuşma - Sırası: not alma - Sonrası: tahmin etme", "Öncesi: tahmin etme - Sırası: konuşma - Sonrası: not alma"], "A", "Dinleme öncesi, sırası ve sonrası farklı stratejiler gerektirir.", "Ekran kapalıyken tahmin, video oynarken not, sonra konuşma.", "Doğru cevap A'dır.",
  {"B": "Karıştırılan kavram: sıra karışmıştır.", "C": "Ters ilişki: sıra terstir.", "D": "Karıştırılan kavram: 2 ve 3 karışmıştır."}, beceri="aşama sıralama", mantik="K9 sıralama", sabit_sira=True, **V("V08")))
S.append(Q("Z", ["görselli", "süreç", "üretme"], "resim", R + KR + "<b>3. karede Ali'nin Elif'e söyleyebileceği, dinleme sonrası stratejisine en uygun cümle hangisidir?</b>",
  ["\"Videodan önce yaptığım tahminle izlediklerimizi karşılaştıralım; sence en önemli bilgi neydi?\"", "\"Videoyu daha açmadık, sence ne anlatacak?\"", "\"Şimdi sessiz ol, konuşmacıyı dinliyorum.\"", "\"Videonun sesini biraz kısalım.\""], "A", "Dinleme sonrasında değerlendirme ve tartışma yapılır.", "3. karede ekran kapanmış, ikisi konuşmaktadır.", "Doğru cevap A'dır.",
  {"B": "Karıştırılan kavram: dinleme öncesidir.", "C": "Karıştırılan kavram: dinleme sırasıdır.", "D": "Karıştırılan kavram: dinleme sırasıdır."}, beceri="sonrası etkinliği", mantik="K13 içerik üretme", **V("V08")))
S.append(Q("K", ["grafikli", "strateji", "veri"], "grafik", G1 + "\n\n<b>Grafiğe göre en az kullanılan strateji hangisidir?</b>",
  ["Canlandırarak", "İzleyerek", "Soru sorarak", "Not alarak"], "A", "En kısa sütun okunur.", "Canlandırarak 3'tür.", "Doğru cevap A'dır.",
  {"B": "Grafik okuma hatası: 5'tir.", "C": "Grafik okuma hatası: 6'dır.", "D": "Ters ilişki: en çok kullanılandır."}, beceri="grafik okuma", mantik="K12 grafik", **V("G01")))
S.append(Q("O", ["grafikli", "strateji", "hesap"], "grafik", G1 + "\n\n<b>Not alarak dinleyen öğrenci sayısı, canlandırarak dinleyenlerden kaç fazladır?</b>",
  ["7", "4", "5", "13"], "A", "Değerler çıkarılır.", "10 - 3 = 7", "Doğru cevap A'dır.",
  {"B": "Karıştırılan kavram: soru sorarak ile farktır.", "C": "Karıştırılan kavram: izleyerek ile farktır.", "D": "İşlem hatası: toplanmıştır."}, beceri="grafik hesap", mantik="K15 hesap", **V("G01")))
S.append(Q("Z", ["metin", "bağlam", "uzun şıklı"], "metin", "Elif, Türkçedeki ikilemeleri anlatan 20 dakikalık bir söyleşiyi dinleyecek ve ertesi gün sınıfa kısa bir sunum yapacaktır. Söyleşide konuşmacı hızlı konuşmaktadır ve sonunda soru-cevap bölümü bulunmaktadır.\n\n<b>Elif'in bu dinleme için seçtiği stratejilerden hangisi durumuna en uygundur?</b>",
  ["Dinlemeden önce konuyla ilgili tahmin yapmak, dinlerken anahtar sözcükleri not almak, soru-cevap bölümünde anlamadığı yeri sormak", "Söyleşiyi baştan sona hiç not almadan dinlemek, sunumu yalnızca hatırladıklarıyla hazırlamak ve soru sormamak", "Söyleşiyi dinlerken telefonundan mesajlaşmak, sunumdan önce arkadaşından notlarını istemek", "Konuşmacının söylediği her cümleyi aynen yazmaya çalışmak, yetişemediği yerleri boş bırakıp soru sormamak"], "A", "Strateji; amaç, konuşma hızı ve dinleme ortamına göre seçilir.", "Sunum hazırlığı not almayı, soru-cevap bölümü katılımı gerektirir.", "Doğru cevap A'dır.",
  {"B": "Ters ilişki: amaca uygun değildir.", "C": "Ters ilişki: dikkat dağıtıcıdır.", "D": "Karıştırılan kavram: hızlı konuşmada aynen yazmak verimsizdir."}, beceri="duruma uygun strateji", mantik="K14 uzun şıklı", baglam=True))
S.append(Q("O", ["metin", "bağlam", "boşluk"], "metin", "\"Belgeselde yalnızca kutup ayılarının beslenmesiyle ilgili bilgileri arıyordum; bu yüzden ---- .\"\n\n<b>Bu cümlede boş bırakılan yere aşağıdakilerden hangisi getirilmelidir?</b>",
  ["dikkatimi yalnızca beslenmeyle ilgili bölümlere verdim", "belgeselin bütün bölümlerini aynı dikkatle not aldım", "belgeseli izlemeden kapattım", "belgeseldeki müziği dinledim"], "A", "Seçici dinlemede amaçla ilgili bilgiye odaklanılır.", "Amaç beslenme bilgisidir.", "Doğru cevap A'dır.",
  {"B": "Ters ilişki: seçici değildir.", "C": "Ters ilişki: amaca aykırıdır.", "D": "Doğru ama ilgisiz: amaçla ilgisizdir."}, beceri="seçici dinleme cümlesi", mantik="K8 boşluk", baglam=True))
S.append(Q("K", ["metin", "strateji", "ayırt etme"], "metin", "I. Dinlerken anahtar sözcükleri not almak\nII. Anlamadığı yeri uygun zamanda sormak\nIII. Dinlerken başka bir işle uğraşmak\nIV. Dinledikleri zihninde canlandırmak\n\n<b>Numaralanmış davranışlardan hangisi bir dinleme stratejisi <u>değildir</u>?</b>",
  ["III", "I", "II", "IV"], "A", "Dinleme stratejileri anlamayı artırır.", "Başka işle uğraşmak dikkati dağıtır.", "Doğru cevap A'dır.",
  {"B": "Ters ilişki: stratejidir.", "C": "Ters ilişki: stratejidir.", "D": "Ters ilişki: stratejidir."}, beceri="stratejiyi ayırt etme", mantik="Tip3d ayırt etme", sabit_sira=True))
O = []
O.append(M("K", "resim", R + KT.strip(),
  [("a", "Dört kartın simgelediği stratejileri sırasıyla yazınız.", "Not alarak, soru sorarak, izleyerek (beden dilini takip ederek), canlandırarak dinleme", 6),
   ("b", "Bir belgesel izlerken hangi iki kartı birlikte kullanacağınızı gerekçesiyle yazınız.", "Örnek: 1 ve 3; görüntüleri izlerken önemli bilgileri not alırım.", 6)],
  "a ve b doğru: 12 puan.", "a'da her strateji 1,5; b 6 puan.", "Stratejiler belirlenememiş.", **W("V07")))
O.append(M("O", "resim", R + OY.strip(),
  [("a", "Hızlı konuşan bir konuşmacıyı anlamak için kullanılacak iki simgeyi yazınız.", "Kaplumbağa (hızı düşürme) ve alt yazı", 6),
   ("b", "Not alırken duraklat simgesini nasıl kullanacağınızı açıklayınız.", "Önemli bir bilgide videoyu duraklatır, notumu yazar, sonra devam ettiririm.", 6)],
  "a ve b doğru: 12 puan.", "a'da her simge 3; b 6 puan.", "Simgeler belirlenememiş.", **W("V04")))
O.append(M("O", "grafik", G1,
  [("a", "En çok ve en az kullanılan stratejileri öğrenci sayılarıyla yazınız.", "En çok: Not alarak (10) · En az: Canlandırarak (3)", 6),
   ("b", "Canlandırarak dinlemenin hangi tür metinlerde yararlı olacağını bir örnekle açıklayınız.", "Örnek: Masal ve hikâyelerde olayları zihnimizde canlandırmak anlamayı kolaylaştırır.", 6)],
  "a ve b doğru: 12 puan.", "a'da her bilgi 3; b 6 puan.", "Grafik okunamamış.", **W("G01")))
O.append(M("Z", "resim", R + KR.strip(),
  [("a", "Karelerdeki dinleme aşamalarını ve Ali'nin her aşamadaki işini yazınız.", "Öncesi: tahmin · Sırası: not alma · Sonrası: konuşma/değerlendirme", 5),
   ("b", "Dinleme sonrası aşamasında yapılabilecek bir etkinlik daha öneriniz.", "Örnek: Dinlediklerinin özetini yazmak.", 6)],
  "a ve b doğru: 11 puan.", "a 5; b 6 puan.", "Aşamalar belirlenememiş.", **W("V08")))
O.append(M("Z", "metin", "Okulunuzda yapılacak \"Dilimizin Zenginliği\" konulu bir söyleşiyi dinleyeceğinizi düşününüz. Bu söyleşi için bir dinleme planı yazınız. Planınızda dinleme öncesinde, sırasında ve sonrasında kullanacağınız stratejileri, dikkatinizi nasıl yöneteceğinizi ve bu stratejileri neden seçtiğinizi açıklayınız. Yazınız en az 8 cümle olsun.",
  [], "Ölçütlerin tamamı: 53 puan.", "Öncesi stratejisi 8; sırası stratejisi 10; sonrası stratejisi 8; dikkat yönetimi 8; seçim gerekçeleri 9; en az 8 cümle 4; yazım-noktalama 6.", "Plan yazılmamış.",
  puan=53, beklenen="Dinleme öncesi, sırası ve sonrası stratejilerini, dikkat yönetimini ve seçim gerekçelerini içeren en az 8 cümlelik dinleme planı.", cevap_mm=120))
bitir(6, K, MET, H, "T6_D2", "Dinleme Stratejileri", S, O, kok)
