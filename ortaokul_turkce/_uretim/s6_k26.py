"""6 · T.K.6.26 · Konuşma sürecine yönelik öz yansıtma yapabilme/kendini uyarlayabilme · Test 01 (20) + OYSS 01 (5)."""
import sys; sys.path.insert(0, "/mnt/project-files/ortaokul_turkce/_calisma/gen5")
from ortak5 import *
K = "T.K.6.26"; MET = "Konuşma sürecine yönelik öz yansıtma yapabilme/kendini uyarlayabilme"
H = "1. Tema Dilimizin Zenginliği · 1-6. hafta · konuşma sürecine öz yansıtma"
ETIKETLI = {"V04": None}
TARIF = {
 "V01": "Can masada tablette kendi sunum videosunu izliyor; yanında liste kâğıdı; düşünce balonunda ampul.",
 "V02": "Gruplu sütun grafik, üç sunum: ses 3, 4, 5; göz teması 2, 3, 4; süre 4, 3, 5 (5 üzerinden).",
 "V03": "Zeynep ile Ali arasında kart: iki yıldızlı satır ve sihirli değnekli bir satır.",
 "V04": "İki numaralı panel, aynı kürsü: 1'de (pencerede sonbahar yaprağı) başı eğik, kâğıda bakan Emre; 2'de (pencerede kar tanesi) başı dik, eliyle gösteren Emre.",
 "V05": "Üç sütunlu pano: başparmak sütununda ses dalgası ve göz notları; yukarı ok sütununda saat ve el notları; bayrak sütununda göz notu.",
}
kok, SET, V, W = kur(6, K, TARIF, ETIKETLI)
R = "Görseli inceleyiniz.\n\n"
KY = "Görselde Can, odasında masaya oturmuş, tablette kendi sınıf sunumunun video kaydını izlemektedir. Yanında bir öz değerlendirme listesi ve kalem vardır; düşünce balonunda bir ampul yanmaktadır.\n\n"
G1 = "Grafikte Elif'in üç sınıf sunumundan sonra ses, göz teması ve süre ölçütlerinde kendine verdiği puanlar (5 üzerinden) verilmiştir."
AK = "Görselde Zeynep, Ali'nin sunumundan sonra ona bir geri bildirim kartı uzatmaktadır. Kartta iki yıldızlı satır (beğenilen iki yön) ve bir sihirli değnekli satır (bir dilek, yani geliştirilmesi istenen bir yön) vardır.\n\n"
GL = "Görselde Emre aynı kürsüde iki farklı zamanda konuşmaktadır. 1. panelde (pencerede sonbahar yaprağı, eylül) başı eğik, kâğıdından okumakta ve dinleyicilere bakmamaktadır. 2. panelde (pencerede kar tanesi, aralık) başı dik, dinleyicilere bakmakta ve eliyle bir yeri göstermektedir.\n\n"
PN = "Görselde Defne'nin konuşmasından sonra hazırladığı öz yansıtma panosu vardır. Başparmak simgeli \"İyiydi\" sütununda ses dalgası (ses) ve göz (göz teması) notları; yukarı ok simgeli \"Geliştirmeliyim\" sütununda saat (süre) ve el (jest) notları; bayrak simgeli \"Bir dahaki sefere\" sütununda göz notu vardır.\n\n"
S = []
S.append(Q("K", ["görselli", "kayıt", "amaç"], "resim", R + KY + "<b>Can'ın kendi sunum kaydını izlemesinin en önemli amacı nedir?</b>",
  ["Konuşmasının güçlü ve geliştirilmesi gereken yönlerini kendi gözüyle fark etmek", "Videoyu arkadaşlarına göstermek", "Sunumunu ezberlemek", "Tableti denemek"], "A", "Öz yansıtma, kendini gözlemleyip değerlendirmektir.", "Liste ve ampul, değerlendirme ve fark etmeyi gösterir.", "Doğru cevap A'dır.",
  {"B": "Doğru ama ilgisiz: dayanaksızdır.", "C": "Karıştırılan kavram: amaç değerlendirmedir.", "D": "Doğru ama ilgisiz: amaç değildir."}, beceri="öz yansıtmanın amacı", mantik="K2 amaç", **V("V01")))
S.append(Q("O", ["görselli", "kayıt", "uygulama"], "resim", R + KY + "Can videoyu izlerken sürekli \"ııı\" dediğini ve ellerini cebinde tuttuğunu fark etmiştir.\n\n<b>Can'ın bir sonraki sunumu için kendini uyarlaması en uygun olan hangisidir?</b>",
  ["Prova yaparken dolgu seslerinden kaçınıp ellerini konuşmasını destekleyecek biçimde kullanmayı çalışmak", "Bir dahaki sunuma hiç çıkmamak", "Aynı biçimde konuşmaya devam etmek", "Videoyu silip unutmak"], "A", "Öz yansıtma uyarlamayla sonuçlanmalıdır.", "Tespit edilen iki sorun için çalışma yapılır.", "Doğru cevap A'dır.",
  {"B": "Ters ilişki: gelişme olmaz.", "C": "Ters ilişki: uyarlama yoktur.", "D": "Ters ilişki: öğrenme kaybolur."}, beceri="kendini uyarlama", mantik="K7 uyarlama", **V("V01")))
S.append(Q("Z", ["grafikli", "öz puan", "veri"], "grafik", G1 + "\n\n<b>Grafiğe göre Elif'in üç sunum boyunca en çok geliştiğini düşündüğü ölçüt hangisidir?</b>",
  ["Ses ve göz teması (eşit)", "Yalnızca süre", "Yalnızca ses", "Yalnızca göz teması"], "A", "İlk ve son değer arasındaki fark karşılaştırılır.", "Ses 3→5 (+2), göz teması 2→4 (+2), süre 4→5 (+1).", "Doğru cevap A'dır.",
  {"B": "İşlem hatası: süre +1'dir.", "C": "Eksik adım: göz teması da +2'dir.", "D": "Eksik adım: ses de +2'dir."}, beceri="grafik hesap", mantik="K15 hesap", sabit_sira=True, **V("V02")))
S.append(Q("K", ["grafikli", "öz puan", "öncüllü"], "grafik", G1 + "\n\nI. Elif ses ölçütünde her sunumda kendine daha yüksek puan vermiştir.\nII. Elif 2. sunumda süre bakımından kendini 1. sunumdakinden daha düşük değerlendirmiştir.\nIII. Elif göz teması ölçütünde hiçbir sunumda kendine tam puan vermemiştir.\n\n<b>Numaralanmış yargılardan hangileri grafikle desteklenir?</b>",
  ["I, II ve III", "Yalnız I", "I ve II", "II ve III"], "A", "Yargılar grafikle sınanır.", "3-4-5 (I); 4→3 (II); en yüksek 4 (III).", "Üç yargı da doğrudur.",
  {"B": "Eksik adım: II ve III de doğrudur.", "C": "Eksik adım: III de doğrudur.", "D": "Eksik adım: I de doğrudur."}, beceri="grafik yorumu", mantik="K1 öncüllü", sabit_sira=True, **V("V02")))
S.append(Q("O", ["grafikli", "öz puan", "hedef"], "grafik", G1 + "\n\n<b>Grafiğe göre Elif'in dördüncü sunumu için koyabileceği en uygun hedef hangisidir?</b>",
  ["Göz teması puanını tam puana yükseltmek", "Ses puanını düşürmek", "Süreye hiç dikkat etmemek", "Öz değerlendirme yapmayı bırakmak"], "A", "Hedef, en düşük puanlı ölçüte yönelir.", "Göz teması 3. sunumda en düşük ölçüttür (4).", "Doğru cevap A'dır.",
  {"B": "Ters ilişki: gerilemedir.", "C": "Ters ilişki: süre önemlidir.", "D": "Ters ilişki: gelişimi durdurur."}, beceri="hedef belirleme", mantik="K13 hedef", **V("V02")))
S.append(Q("Z", ["görselli", "geri bildirim", "işlev"], "resim", R + AK + "<b>Kartta iki yıldız ve bir dilek bulunmasının geri bildirime katkısı nedir?</b>",
  ["Önce güçlü yönleri takdir edip ardından bir gelişim önerisi sunarak geri bildirimi dengeli ve yapıcı kılmak", "Yalnızca hataları sıralamak", "Ali'yi diğer arkadaşlarıyla karşılaştırmak", "Konuşmayı puanlamamak için bahane bulmak"], "A", "Yapıcı geri bildirim dengeli olmalıdır.", "İki takdir ve bir öneri vardır.", "Doğru cevap A'dır.",
  {"B": "Ters ilişki: yıldızlar takdirdir.", "C": "Doğru ama ilgisiz: karşılaştırma yoktur.", "D": "Doğru ama ilgisiz: dayanaksızdır."}, beceri="geri bildirim türü", mantik="K6 işlev", **V("V03")))
S.append(Q("K", ["görselli", "geri bildirim", "uygulama"], "resim", R + AK + "<b>Zeynep'in kartın \"dilek\" satırına yazabileceği en uygun cümle hangisidir?</b>",
  ["\"Bir dahaki sunumunda arka sıradakilere de bakmanı dilerim.\"", "\"Sunumun çok kötüydü.\"", "\"Sesin çok güzeldi.\"", "\"Konunu çok iyi seçmiştin.\""], "A", "Dilek, yapıcı bir gelişim önerisidir.", "A somut ve nazik bir öneridir.", "Doğru cevap A'dır.",
  {"B": "Ters ilişki: kırıcıdır.", "C": "Karıştırılan kavram: yıldız satırına uygundur.", "D": "Karıştırılan kavram: yıldız satırına uygundur."}, beceri="yapıcı öneri yazma", mantik="K7b öneri", **V("V03")))
S.append(Q("O", ["görselli", "geri bildirim", "tepki"], "resim", R + AK + "<b>Ali'nin bu geri bildirimi aldıktan sonra yapması en uygun olan hangisidir?</b>",
  ["Kartı dikkatle okuyup dilek satırındaki öneriyi bir sonraki konuşmasında uygulamaya çalışmak", "Zeynep'e kızıp kartı yırtmak", "Yalnızca yıldızları okuyup dileği görmezden gelmek", "Bir daha konuşma yapmamaya karar vermek"], "A", "Geri bildirim öz yansıtma ve uyarlama için kullanılır.", "Öneri uygulanarak gelişim sağlanır.", "Doğru cevap A'dır.",
  {"B": "Ters ilişki: saygısızdır.", "C": "Eksik adım: öneri yok sayılır.", "D": "Ters ilişki: gelişim durur."}, beceri="geri bildirimi kullanma", mantik="K11 tepki", **V("V03")))
S.append(Q("Z", ["görselli", "gelişim", "karşılaştırma"], "resim", R + GL + "<b>İki panel karşılaştırıldığında Emre'nin eylülden aralığa gelişimiyle ilgili hangisi söylenebilir?</b>",
  ["Kâğıda bağımlı konuşmaktan dinleyiciyle göz teması kuran ve jest kullanan bir konuşmaya geçmiştir.", "Konuşması eylülden daha kötüye gitmiştir.", "İki konuşması arasında hiçbir fark yoktur.", "Aralıkta kâğıttan okumaya başlamıştır."], "A", "Öz yansıtma gelişimin fark edilmesini sağlar.", "Baş dik, göz teması ve jest aralıkta vardır.", "Doğru cevap A'dır.",
  {"B": "Ters ilişki: gelişme vardır.", "C": "Ters ilişki: fark vardır.", "D": "Ters ilişki: eylülde okumaktadır."}, beceri="gelişim karşılaştırması", mantik="K5 karşılaştırma", **V("V04")))
S.append(Q("K", ["görselli", "gelişim", "çıkarım"], "resim", R + GL + "<b>Emre'nin bu gelişimi göstermesinin en olası nedeni hangisidir?</b>",
  ["Her konuşmasından sonra kendini değerlendirip eksiklerini düzenli çalışmasıyla gidermesi", "Kürsünün değişmesi", "Mevsimin değişmesi", "Dinleyicilerin azalması"], "A", "Gelişim öz yansıtma ve çalışmayla olur.", "Kürsü aynıdır; değişen Emre'nin becerisidir.", "Doğru cevap A'dır.",
  {"B": "Ters ilişki: kürsü aynıdır.", "C": "Doğru ama ilgisiz: mevsim neden değildir.", "D": "Doğru ama ilgisiz: dayanaksızdır."}, beceri="gelişimin nedeni", mantik="K4 neden", **V("V04")))
S.append(Q("O", ["görselli", "pano", "okuma"], "resim", R + PN + "<b>Panoya göre Defne'nin bir sonraki konuşmasında geliştirmesi gereken yönler hangileridir?</b>",
  ["Süre ve jest kullanımı", "Ses ve göz teması", "Yalnızca ses", "Yalnızca göz teması"], "A", "Pano sütunları okunur.", "\"Geliştirmeliyim\" sütununda saat ve el vardır.", "Doğru cevap A'dır.",
  {"B": "Karıştırılan kavram: \"İyiydi\" sütunudur.", "C": "Karıştırılan kavram: iyi bulduğu yöndür.", "D": "Eksik adım: geliştirmesi gerekenler süre ve jesttir."}, beceri="panoyu okuma", mantik="K10 okuma", sabit_sira=True, **V("V05")))
S.append(Q("Z", ["görselli", "pano", "çelişki"], "resim", R + PN + "<b>Panoda dikkat çeken durum ve bunun en uygun yorumu hangisidir?</b>",
  ["Göz teması hem \"İyiydi\" hem \"Bir dahaki sefere\" sütunundadır; Defne iyi olduğu bu yönü daha da güçlendirmek istemektedir.", "Ses hem iyi hem kötü bulunmuştur.", "Panoda hiçbir hedef yoktur.", "Süre iyi bulunmuş ve hedef olarak seçilmiştir."], "A", "Öz yansıtmada güçlü yönler de geliştirilebilir.", "Göz notu iki sütunda yer almaktadır.", "Doğru cevap A'dır.",
  {"B": "Ters ilişki: ses yalnız \"İyiydi\" sütunundadır.", "C": "Ters ilişki: bayrak sütununda hedef vardır.", "D": "Ters ilişki: süre geliştirilecek yöndür."}, beceri="panoyu yorumlama", mantik="K13b yorum", **V("V05")))
S.append(Q("K", ["görselli", "pano", "olumsuz"], "resim", R + PN + "<b>Defne'nin panosuyla ilgili hangisi <u>söylenemez</u>?</b>",
  ["Defne konuşmasında hiçbir güçlü yön bulamamıştır.", "Defne sesini iyi kullandığını düşünmektedir.", "Defne süreyi daha iyi yönetmesi gerektiğini fark etmiştir.", "Defne bir sonraki konuşması için hedef belirlemiştir."], "A", "Pano güçlü ve gelişecek yönleri gösterir.", "\"İyiydi\" sütununda iki not vardır.", "Doğru cevap A'dır.",
  {"B": "Ters ilişki: panoda vardır.", "C": "Ters ilişki: panoda vardır.", "D": "Ters ilişki: panoda vardır."}, beceri="panoyla çelişeni bulma", mantik="K3 olumsuz", **V("V05")))
S.append(Q("O", ["metin", "bağlam", "uzun şıklı"], "metin", "Sınıfta \"Türkçenin zenginliği\" konulu konuşmasını yapan Ozan, konuşmasından sonra şöyle demiştir: \"Konuşmamın girişini iyi planladığım için arkadaşlarımın ilgisini çektim. Ancak heyecanlandığımda çok hızlı konuştum ve son bölümü yetiştiremedim. Bir dahaki sefere prova yaparken süre tutacağım ve her bölüme ne kadar zaman ayıracağımı önceden belirleyeceğim. Ayrıca öğretmenimin önerdiği gibi, heyecanımı azaltmak için konuşmadan önce derin nefes alacağım.\"\n\n<b>Ozan'ın öz yansıtmasıyla ilgili en kapsamlı değerlendirme hangisidir?</b>",
  ["Güçlü yönünü ve sorununu nedeniyle birlikte belirlemiş, somut uyarlama adımları planlamış ve aldığı geri bildirimden de yararlanmıştır.", "Yalnızca güçlü yönlerini sıralamış, hiçbir eksikliğini fark etmemiş ve hedef belirlememiştir.", "Konuşmasındaki sorunun nedenini arkadaşlarında aramış, kendisiyle ilgili hiçbir değerlendirme yapmamıştır.", "Sorununu fark etmiş ama bir dahaki konuşmada neyi değiştireceğine dair hiçbir plan yapmamıştır."], "A", "Öz yansıtma; güçlü yön, sorun, neden, uyarlama ve geri bildirimi kapsar.", "Ozan bunların hepsini yapmıştır.", "Doğru cevap A'dır.",
  {"B": "Ters ilişki: eksiğini fark etmiştir.", "C": "Ters ilişki: kendini değerlendirmiştir.", "D": "Ters ilişki: somut plan yapmıştır."}, beceri="öz yansıtmayı değerlendirme", mantik="K14 uzun şıklı", baglam=True))
S.append(Q("Z", ["metin", "bağlam", "boşluk"], "metin", "\"Konuşmamızdan sonra 'Neyi iyi yaptım, neyi geliştirmeliyim?' diye kendimize sorarız; bulduğumuz eksikliklere göre bir sonraki konuşmamızı ---- .\"\n\n<b>Bu cümlede boş bırakılan yere hangisi getirilmelidir?</b>",
  ["yeniden düzenleriz", "aynen tekrarlarız", "iptal ederiz", "ezberleriz"], "A", "Öz yansıtma uyarlamayla sonuçlanır.", "Eksiklere göre değişiklik yapılır.", "Doğru cevap A'dır.",
  {"B": "Ters ilişki: değişiklik yapılmaz.", "C": "Ters ilişki: konuşma sürmelidir.", "D": "Karıştırılan kavram: uyarlama değildir."}, beceri="kavram", mantik="K8b boşluk", baglam=True))
S.append(Q("K", ["metin", "öz yansıtma", "ayırt etme"], "metin", "<b>Aşağıdaki cümlelerden hangisi bir konuşmacının öz yansıtmasıdır?</b>",
  ["\"Konuşmanın ortasında konuyu dağıttım; bir dahaki sefere ana başlıklarımı kartlara yazacağım.\"", "\"Arkadaşım konuşmasını çok güzel yaptı.\"", "\"Sınıfın ışıkları çok parlaktı.\"", "\"Konuşmanın konusu Türk mutfağıydı.\""], "A", "Öz yansıtma kişinin kendi konuşmasını değerlendirmesidir.", "A, kendi hatasını ve çözümünü içerir.", "Doğru cevap A'dır.",
  {"B": "Karıştırılan kavram: başkasını değerlendirir.", "C": "Doğru ama ilgisiz: ortam bilgisidir.", "D": "Doğru ama ilgisiz: içerik bilgisidir."}, beceri="öz yansıtmayı ayırt etme", mantik="Tip3d ayırt etme"))
S.append(Q("O", ["metin", "öz yansıtma", "sıralama"], "metin", "I. Konuşmayı yapmak\nII. Konuşmadan sonra güçlü ve zayıf yönleri belirlemek\nIII. Konuşma için hedef ve plan belirlemek\nIV. Belirlenen eksikliklere göre yeni bir çalışma yapmak\n\n<b>Konuşma sürecine öz yansıtmanın adımları doğru sırayla hangisidir?</b>",
  ["III - I - II - IV", "I - III - II - IV", "III - II - I - IV", "II - III - I - IV"], "A", "Öz yansıtma; planlama, uygulama, değerlendirme, uyarlamadır.", "Plan, konuşma, değerlendirme, çalışma.", "Doğru cevap A'dır.",
  {"B": "Ters ilişki: plan önce yapılır.", "C": "Ters ilişki: değerlendirme konuşmadan sonradır.", "D": "Ters ilişki: değerlendirme başta olmaz."}, beceri="süreç sıralama", mantik="K9 sıralama", sabit_sira=True))
S.append(Q("Z", ["metin", "öz yansıtma", "durum"], "metin", "Selin, konuşmasından sonra arkadaşlarının \"Sesin çok kısıktı, arkadan duyamadık.\" dediğini duymuştur; oysa kendisi sesinin yeterli olduğunu düşünmektedir.\n\n<b>Selin'in yapması en uygun olan hangisidir?</b>",
  ["Arkadaşlarının gözlemini dikkate alıp bir sonraki provada arka sıradan duyulup duyulmadığını denemek", "Arkadaşlarının yanıldığını düşünüp hiçbir şey değiştirmemek", "Arkadaşlarına küsmek", "Bir daha konuşma yapmamak"], "A", "Öz yansıtmada başkalarının geri bildirimi de değerlendirilir.", "Kendi algısı ile dışarıdan gözlem farklı olabilir.", "Doğru cevap A'dır.",
  {"B": "Ters ilişki: geri bildirim yok sayılır.", "C": "Ters ilişki: yapıcı değildir.", "D": "Ters ilişki: gelişim durur."}, beceri="geri bildirimi değerlendirme", mantik="K12 durum", baglam=True))
S.append(Q("K", ["metin", "öz yansıtma", "soru"], "metin", "<b>Bir öğrencinin konuşmasından sonra öz yansıtma için kendine sorması <u>uygun olmayan</u> soru hangisidir?</b>",
  ["\"Benden daha kötü konuşan kim vardı?\"", "\"Dinleyicilerin ilgisini nerede kaybettim?\"", "\"Süremi iyi kullanabildim mi?\"", "\"Bir dahaki sefere neyi farklı yapacağım?\""], "A", "Öz yansıtma kişinin kendi sürecine odaklanır.", "A başkalarıyla kıyas yapar.", "Doğru cevap A'dır.",
  {"B": "Ters ilişki: uygun sorudur.", "C": "Ters ilişki: uygun sorudur.", "D": "Ters ilişki: uygun sorudur."}, beceri="uygun olmayan soru", mantik="K3b soru"))
S.append(Q("O", ["metin", "öz yansıtma", "çıkarım"], "metin", "Batu: \"İlk sunumumda çok heyecanlanmıştım ve sesim titriyordu. Her sunumdan sonra neyi iyi yaptığımı not ettim. Şimdi o notlara baktığımda kendime güvenimin arttığını görüyorum.\"\n\n<b>Batu'nun sözlerinden çıkarılabilecek en doğru sonuç hangisidir?</b>",
  ["Düzenli öz yansıtma yalnızca becerileri değil, konuşmacının özgüvenini de geliştirebilir.", "Batu sunum yapmayı bırakmıştır.", "Batu'nun sesi hâlâ titremektedir.", "Not almak Batu'nun heyecanını artırmıştır."], "A", "Öz yansıtmanın etkisi geniştir.", "Notlar güven artışını göstermektedir.", "Doğru cevap A'dır.",
  {"B": "Ters ilişki: sunumlara devam etmiştir.", "C": "Doğru ama ilgisiz: dayanaksızdır.", "D": "Ters ilişki: güven artmıştır."}, beceri="sonuç çıkarma", mantik="K4b çıkarım"))
O = []
O.append(M("K", "resim", R + KY.strip(),
  [("a", "Kendi konuşma kaydını izlemenin iki yararını yazınız.", "Hatalarını kendi gözüyle görür · güçlü yönlerini fark eder · gelişimini takip eder", 6),
   ("b", "Can'ın öz değerlendirme listesinde bulunabilecek üç ölçüt yazınız.", "Örnek: ses, göz teması, süre, beden dili, konuya bağlılık", 6)],
  "a ve b doğru: 12 puan.", "a'da her yarar 3; b'de her ölçüt 2.", "Yararlar yazılmamış.", **W("V01")))
O.append(M("O", "grafik", G1,
  [("a", "Elif'in 1. ve 3. sunumdaki göz teması puanlarını ve farkı yazınız.", "1. sunum 2, 3. sunum 4; fark 2", 6),
   ("b", "Elif'in süre puanının 2. sunumda düşmesinin olası bir nedenini ve çözümünü yazınız.", "Örnek: Konuyu genişletip süreyi aşmış olabilir; prova yaparken süre tutmalıdır.", 6)],
  "a ve b doğru: 12 puan.", "a'da her değer 2; b'de neden 3, çözüm 3.", "Grafik okunamamış.", **W("V02")))
O.append(M("O", "resim", R + GL.strip(),
  [("a", "Emre'nin eylül ve aralıktaki konuşmalarının farklarını yazınız.", "Eylül: başı eğik, kâğıttan okuyor, göz teması yok · Aralık: başı dik, dinleyicilere bakıyor, jest kullanıyor", 6),
   ("b", "Emre'nin bu gelişimi sağlamak için yapmış olabileceği iki çalışmayı yazınız.", "Örnek: Kaydını izleyip eksiklerini not etmek · ayna karşısında prova yapmak · not kartı kullanmak", 6)],
  "a ve b doğru: 12 puan.", "a 6; b'de her çalışma 3.", "Farklar belirlenememiş.", **W("V04")))
O.append(M("Z", "resim", R + PN.strip(),
  [("a", "Panodaki üç sütunu ve notlarını yazınız.", "İyiydi: ses, göz teması · Geliştirmeliyim: süre, jest · Bir dahaki sefere: göz teması", 5),
   ("b", "\"Geliştirmeliyim\" sütunundaki bir yön için somut bir uyarlama planı yazınız.", "Örnek: Süre için her bölüme dakika ayırıp prova yaparken kronometre kullanacağım.", 6)],
  "a ve b doğru: 11 puan.", "a 5; b 6 puan.", "Pano okunamamış.", **W("V05")))
O.append(M("Z", "metin", "Sınıfta yaptığınız ya da yapacağınızı düşündüğünüz bir konuşmayı (sunum, tartışma, tanıtım vb.) ele alınız. Bu konuşmaya yönelik bir öz yansıtma yazısı yazınız. Yazınızda konuşmanızdan önce nasıl hazırlandığınızı, konuşmanızdaki iki güçlü yönünüzü, bir geliştirmeniz gereken yönünüzü ve bunun nedenini, bir arkadaşınızdan aldığınız (ya da alabileceğiniz) geri bildirimi ve bir sonraki konuşmanızda kendinizi nasıl uyarlayacağınızı açıklayınız. Yazınız en az 8 cümle olsun.",
  [], "Ölçütlerin tamamı: 53 puan.", "Hazırlık 6; iki güçlü yön (her biri 5) 10; geliştirilecek yön ve neden 10; geri bildirim 7; somut uyarlama planı 12; en az 8 cümle 3; yazım-noktalama 5.", "Yazı yazılmamış.",
  puan=53, beklenen="Hazırlık, güçlü ve geliştirilecek yönler, geri bildirim ve somut uyarlama planını içeren en az 8 cümlelik öz yansıtma yazısı.", cevap_mm=120))
bitir(6, K, MET, H, "T6_K26", "Konuşmaya Öz Yansıtma", S, O, kok)
