"""T.K.5.20 · Konuşmasında beden dilini kullanabilme · Test 01 (20) + OYSS 01 (5)."""
import sys; sys.path.insert(0, "/mnt/project-files/ortaokul_turkce/_calisma/gen5")
from ortak5 import *
K = "T.K.5.20"; MET = "Konuşmasında beden dilini kullanabilme"
H = "1. Tema Oyun Dünyası · 1-6. hafta · beden dili"
GK = "/mnt/project-files/gorseller/turkce/5/T.K.5.20/"
ETIKETLI = {"V01": None, "V02": None, "V03": None, "V04": None, "V05": None, "V06": None}
TARIF = {
 "V01": "İki panel: 1. panelde Ali dik durup dinleyicilere bakıyor (bakış okları dinleyicilere uzanıyor); 2. panelde Ali öne eğilip elindeki kâğıda gömülmüş, dinleyiciler sıkılmış.",
 "V02": "İki panel: 1. panelde Zeynep dik ve rahat duruyor, yeşil tik; 2. panelde Zeynep öne doğru kamburlaşmış, kırmızı çarpı.",
 "V03": "Üç panel: 1. panelde kız eliyle bir yeri işaret ediyor; 2. panelde kollarını iki yana açmış (büyüklük); 3. panelde elini göğsüne koymuş, yanında kalp.",
 "V04": "İki panel: 1. panelde Can sağa sola sallanıyor (bulanık iz); 2. panelde Can sakin duruyor, tek eliyle bir şey gösteriyor.",
 "V05": "İki panel: 1. panelde Emre sırtını dinleyicilere dönüp tahtaya bakarak konuşuyor; 2. panelde Emre yüzü dinleyicilere dönük, eliyle tahtayı gösteriyor.",
 "V06": "İki panel: okul bahçesinde 1. panelde Ali, Elif'e burun buruna yaklaşmış, kırmızı çarpı; 2. panelde aralarında uygun mesafe var, yeşil tik.",
 "V07": "Sınıfta Defne, panodaki sütun grafiği eliyle gösteriyor; dinleyiciler arkadan görünüyor.",
 "V08": "Okul bahçesinde törende Elif kürsüde mikrofonla konuşuyor; yanında Türk bayrağı, önünde sıra hâlinde öğrenciler.",
 "G01": "Sütun grafik: 5-F sınıfında sunumlarda gözlenen beden dili hataları: göz teması kurmama 8, sallanma 6, dinleyiciye sırt dönme 4, kambur durma 2.",
}
kok, SET, V, W = kur(5, K, TARIF, ETIKETLI)
bar(GK + "T5_K20_G01.png", ["Göz teması\nkurmama", "Sallanma", "Sırt dönme", "Kambur\ndurma"], [8, 6, 4, 2], "Sunumlarda gözlenen beden dili hataları", 10, "Öğrenci sayısı")
R = "Resmi inceleyiniz.\n\n"
G1 = "5-F sınıfındaki 20 öğrencinin sunumları izlendi ve her öğrencide en belirgin beden dili hatası kaydedildi. Sonuçlar grafikte verilmiştir."
S = []
S.append(Q("K", ["görselli", "metin", "göz teması"], "resim", R + "<b>Panellere göre Ali'nin hangi panelde beden dilini doğru kullandığı ve bunun gerekçesi hangisidir?</b>",
  ["1. panel; dinleyicilerle göz teması kurmaktadır.", "2. panel; kâğıda bakarak bilgiyi doğru okumaktadır.", "1. panel; elindeki kâğıdı hiç kullanmamaktadır.", "2. panel; dinleyicilerden uzak durmaktadır."], "A", "Göz teması dinleyicinin ilgisini canlı tutar.", "1. panelde bakış okları dinleyicilere uzanır; 2. panelde dinleyiciler sıkılmıştır.", "Doğru cevap A'dır.",
  {"B": "Ters ilişki: dinleyiciler sıkılmıştır.", "C": "Eksik adım: gerekçe yanlıştır, kâğıt elindedir.", "D": "Doğru ama ilgisiz: ipucu yoktur."}, beceri="göz teması", mantik="K4c görsel ipucu", **V("V01")))
S.append(Q("O", ["görselli", "metin", "sonuç"], "resim", R + "<b>2. paneldeki dinleyicilerin durumu Ali'ye hangi bilgiyi verir?</b>",
  ["Kâğıda gömülüp göz teması kurmadığı için dinleyicilerin ilgisini kaybettiğini", "Konuşmasının çok ilgi çekici olduğunu", "Sesinin çok yüksek olduğunu", "Dinleyicilerin konuşmayı ezberlediğini"], "A", "Dinleyicinin tepkisi beden dilinin etkisini gösterir.", "Dinleyiciler sıkılmış görünmektedir.", "Doğru cevap A'dır.",
  {"B": "Ters ilişki: dinleyiciler sıkılmıştır.", "C": "Doğru ama ilgisiz: ipucu yoktur.", "D": "Doğru ama ilgisiz: ipucu yoktur."}, beceri="dinleyici tepkisi", mantik="K8 geri bildirim", **V("V01")))
S.append(Q("K", ["görselli", "metin", "duruş"], "resim", R + "<b>Zeynep'in iki paneldeki duruşuna göre hangi öneri doğrudur?</b>",
  ["Konuşurken dik ve rahat durmalı, öne doğru kamburlaşmamalıdır.", "Konuşurken öne eğilmek daha çok güven verir.", "Duruşun konuşmaya hiçbir etkisi yoktur.", "Konuşurken sürekli yer değiştirmelidir."], "A", "Dik duruş güven ve hazır olma duygusu verir.", "Tik dik duruşta, çarpı kambur duruştadır.", "Doğru cevap A'dır.",
  {"B": "Ters ilişki: çarpı işaretlidir.", "C": "Ters ilişki: duruş önemlidir.", "D": "Doğru ama ilgisiz: resimde yoktur."}, beceri="duruş", mantik="K7 uygulama", **V("V02")))
S.append(Q("Z", ["görselli", "metin", "eşleştirme"], "resim", R + "I. \"Kütüphane şu tarafta.\"\nII. \"Okul bahçemiz kocaman!\"\nIII. \"Bana yardım ettiğiniz için çok teşekkür ederim.\"\n\n<b>Cümleler ile panellerdeki jestlerin doğru eşleştirilmesi hangisidir?</b>",
  ["I: 1. panel · II: 2. panel · III: 3. panel", "I: 2. panel · II: 1. panel · III: 3. panel", "I: 1. panel · II: 3. panel · III: 2. panel", "I: 3. panel · II: 2. panel · III: 1. panel"], "A", "Jestler sözün anlamıyla uyumlu olmalıdır.", "İşaret etme yön, kolları açma büyüklük, el göğüste teşekkür bildirir.", "Doğru cevap A'dır.",
  {"B": "Karıştırılan kavram: I ile II karışmıştır.", "C": "Karıştırılan kavram: II ile III karışmıştır.", "D": "Karıştırılan kavram: I ile III karışmıştır."}, beceri="jest-söz uyumu", mantik="Tip3k eşleştirme", sabit_sira=True, **V("V03")))
S.append(Q("O", ["görselli", "metin", "uyumsuz jest"], "resim", R + "Kız, \"Size çok minicik bir sır vereceğim.\" diyor.\n\n<b>Bu söze en uygun jest hangisidir?</b>",
  ["Başparmağıyla işaret parmağını birbirine yaklaştırarak küçüklüğü göstermek", "2. paneldeki gibi kollarını iki yana açmak", "Elini göğsüne koyup gülümsemek", "Arkasını dönüp pencereyi göstermek"], "A", "Jest, sözün anlamını desteklemelidir.", "\"Minicik\" küçüklük bildirir; kolları açmak büyüklük gösterir.", "Doğru cevap A'dır.",
  {"B": "Ters ilişki: büyüklük gösterir.", "C": "Karıştırılan kavram: teşekkür jestidir.", "D": "Ters ilişki: dinleyiciden kopar."}, beceri="uygun jest seçimi", mantik="K13 içerik üretme", **V("V03")))
S.append(Q("O", ["görselli", "metin", "aşırı hareket"], "resim", R + "<b>Can'ın 1. paneldeki davranışı konuşmasını nasıl etkiler?</b>",
  ["Sürekli sallanması dinleyicinin dikkatini dağıtır.", "Sallanması konuşmayı daha anlaşılır kılar.", "Sallanması sesini yükseltir.", "Sallanması dinleyicilere güven verir."], "A", "Aşırı ve amaçsız hareketler dikkati dağıtır.", "1. paneldeki bulanık iz sürekli sallanmayı gösterir.", "Doğru cevap A'dır.",
  {"B": "Ters ilişki: anlaşılırlığı azaltır.", "C": "Doğru ama ilgisiz: sesle ilgisi yoktur.", "D": "Ters ilişki: tedirginlik izlenimi verir."}, beceri="aşırı hareket", mantik="K6 neden", **V("V04")))
S.append(Q("Z", ["görselli", "metin", "yönelim"], "resim", R + "<b>Emre'nin 1. paneldeki davranışı için hangisi söylenemez?</b>",
  ["Dinleyicilerle iletişimini güçlendirmektedir.", "Sırtını dinleyicilere döndüğü için sesi onlara iyi ulaşmayabilir.", "Dinleyicilerin yüz ifadesini göremez.", "2. paneldeki gibi dinleyiciye dönerek tahtayı göstermesi daha doğru olur."], "A", "Dinleyiciye dönük konuşmak iletişimi güçlendirir.", "1. panelde Emre sırtını dönmüştür; iletişim zayıflar.", "Doğru cevap A'dır.",
  {"B": "Ters ilişki: söylenebilir.", "C": "Ters ilişki: söylenebilir.", "D": "Ters ilişki: söylenebilir."}, beceri="yönelim", mantik="K3 olumsuz", **V("V05")))
S.append(Q("K", ["görselli", "metin", "mesafe"], "resim", R + "<b>Ali'nin Elif'le konuşurken 1. paneldeki davranışı neden çarpıyla işaretlenmiştir?</b>",
  ["Kişisel mesafeye uymayıp Elif'e çok yaklaştığı için", "Elif'e hiç bakmadığı için", "Okul bahçesinde konuştuğu için", "Sesini çok yükselttiği için"], "A", "Konuşurken karşıdaki kişinin kişisel alanına saygı gösterilir.", "1. panelde aralarında neredeyse hiç mesafe yoktur.", "Doğru cevap A'dır.",
  {"B": "Grafik okuma hatası: yüz yüzedirler.", "C": "Doğru ama ilgisiz: yer sorun değildir.", "D": "Doğru ama ilgisiz: ses ipucu yoktur."}, beceri="kişisel mesafe", mantik="K4 çıkarım", **V("V06")))
S.append(Q("O", ["görselli", "metin", "gösterme"], "resim", R + "Defne, grafikteki en yüksek sütunu anlatıyor.\n\n<b>Defne'nin bu sırada en uygun davranışı hangisidir?</b>",
  ["Yüzü dinleyicilere dönükken eliyle en yüksek sütunu göstermek", "Grafiğe dönüp sütunları uzun süre sessizce incelemek", "Ellerini ceplerine koyup yalnızca konuşmak", "Grafiğin önüne geçip onu kapatmak"], "A", "Görsel gösterilirken dinleyiciyle bağ korunur.", "Defne yan durmuş, eliyle grafiği göstermektedir.", "Doğru cevap A'dır.",
  {"B": "Ters ilişki: dinleyiciden kopar.", "C": "Eksik adım: gösterme yoktur.", "D": "Ters ilişki: görseli engeller."}, beceri="görsel gösterme", mantik="K2 belirleme", **V("V07")))
S.append(Q("O", ["görselli", "metin", "tören"], "resim", R + "Elif, törende Cumhuriyet Bayramı konuşması yapıyor.\n\n<b>Elif'in bu ortama en uygun beden dili hangisidir?</b>",
  ["Dik durmak, kürsüye tutunmadan sakin jestler kullanmak ve dinleyicilere bakmak", "Kürsüye yaslanıp başını öne eğmek", "Konuşurken sürekli saçıyla oynamak", "Kâğıttan başını hiç kaldırmadan okumak"], "A", "Resmî ortamlarda ciddi, dik ve sakin bir beden dili kullanılır.", "Tören resmî bir ortamdır.", "Doğru cevap A'dır.",
  {"B": "Ters ilişki: özensiz duruştur.", "C": "Ters ilişki: dikkati dağıtır.", "D": "Eksik adım: göz teması yoktur."}, beceri="ortama uygun beden dili", mantik="K11 kavram", **V("V08")))
S.append(Q("K", ["grafikli", "metin", "veri"], "grafik", G1 + "\n\n<b>Grafiğe göre en sık gözlenen beden dili hatası hangisidir?</b>",
  ["Göz teması kurmama", "Sallanma", "Sırt dönme", "Kambur durma"], "A", "En uzun sütun en çok değeri gösterir.", "Göz teması kurmama 8 ile en uzundur.", "Doğru cevap A'dır.",
  {"B": "Grafik okuma hatası: 6'dır.", "C": "Grafik okuma hatası: 4'tür.", "D": "Ters ilişki: en az gözlenendir."}, beceri="grafik okuma", mantik="K12 grafik", **V("G01")))
S.append(Q("O", ["grafikli", "metin", "hesap"], "grafik", G1 + "\n\n<b>Sallanma ve sırt dönme hatası yapan öğrenci sayısı toplam kaçtır?</b>",
  ["10", "8", "12", "14"], "A", "İlgili sütunlar toplanır.", "6 + 4 = 10", "Doğru cevap A'dır.",
  {"B": "Karıştırılan kavram: göz teması sütunudur.", "C": "Karıştırılan kavram: göz teması ve sırt dönme toplamıdır.", "D": "Karıştırılan kavram: göz teması ve sallanma toplamıdır."}, beceri="grafik hesap", mantik="K15 hesap", **V("G01")))
S.append(Q("Z", ["grafikli", "metin", "öncüllü"], "grafik", G1 + "\n\nI. Göz teması kurmayanlar, kambur duranların dört katıdır.\nII. Sallanma ya da sırt dönme hatası yapanların toplamı 10 kişidir.\nIII. Sallanma hatası yapanlar, göz teması kurmayanlardan fazladır.\n\n<b>Hangileri grafikle desteklenir?</b>",
  ["I ve II", "Yalnız I", "II ve III", "I, II ve III"], "A", "Yargılar grafik değerleriyle sınanır.", "8 = 4 × 2 (I doğru). 6 + 4 = 10 (II doğru). 6 < 8 (III yanlış).", "Doğru olanlar I ve II'dir.",
  {"B": "Eksik adım: II de doğrudur.", "C": "Aşırı genelleme: III yanlıştır.", "D": "Aşırı genelleme: III yanlıştır."}, beceri="grafik yorumu", mantik="K1 öncüllü", sabit_sira=True, **V("G01")))
S.append(Q("Z", ["metin", "bağlam", "uzun şıklı"], "metin", "Mete, sınıfta \"En sevdiğim oyun\" konulu bir sunum yapacak ve heyecanlandığında ellerini nereye koyacağını bilemiyor.\n\n<b>Mete'ye verilebilecek en uygun beden dili önerisi hangisidir?</b>",
  ["Dik ve rahat durmasını, dinleyicilerin farklı yerlerine sırayla bakmasını, ellerini oyunun kurallarını anlatırken sözlerine uygun, sakin jestlerle kullanmasını", "Ellerini ceplerine sokup tüm sunum boyunca tahtaya bakarak konuşmasını", "Heyecanını gizlemek için sınıfta sürekli bir uçtan öbür uca yürüyüp kollarını sallamasını", "Kâğıdını yüzüne siper edip dinleyicilerin onu görmemesini sağlamasını"], "A", "Etkili beden dilinde duruş, göz teması ve jestler birlikte kullanılır.", "A, üç ögeyi de içerir.", "Doğru cevap A'dır.",
  {"B": "Eksik adım: göz teması ve jest yoktur.", "C": "Aşırı genelleme: aşırı hareket dikkati dağıtır.", "D": "Ters ilişki: iletişim kopar."}, beceri="beden dili önerisi", mantik="K5b gerekçe"))
S.append(Q("O", ["metin", "olumsuz", "yanlış seçim"], "metin", "Dört öğrenci sunum yaparken şöyle davrandı:\n\nEge: Önemli bir bilgiyi söylerken başını hafifçe sallayarak onayladı.\nNil: Sevindirici bir haberi gülümseyerek verdi.\nBerk: Üzücü bir olayı anlatırken kahkaha attı.\nAda: Soru soran arkadaşına dönüp onu dikkatle dinledi.\n\n<b>Hangi öğrencinin beden dili sözleriyle <u>uyumsuzdur</u>?</b>",
  ["Berk", "Ege", "Nil", "Ada"], "A", "Yüz ifadesi anlatılan duyguyla uyumlu olmalıdır.", "Üzücü olay anlatılırken kahkaha atmak uyumsuzdur.", "Doğru cevap A'dır.",
  {"B": "Ters ilişki: uyumludur.", "C": "Ters ilişki: uyumludur.", "D": "Ters ilişki: uyumludur."}, beceri="uyumsuz beden dili", mantik="K3b yanlış seçim", baglam=False))
S.append(Q("K", ["metin", "düzeltme", "yanlış düşünce"], "metin", "Irmak şöyle diyor: \"Konuşmada yalnızca söylediklerim önemlidir; yüz ifadem ve el kol hareketlerim dinleyiciyi etkilemez.\"\n\n<b>Irmak'ın düşüncesi hangi biçimde düzeltilirse doğru olur?</b>",
  ["\"Yüz ifadem, duruşum ve jestlerim sözlerimi destekleyerek dinleyiciyi etkiler.\"", "\"Konuşurken ellerimi hiç kıpırdatmamalıyım.\"", "\"Konuşurken yalnızca yere bakmalıyım.\"", "\"Beden dili yalnızca tiyatroda kullanılır.\""], "A", "Beden dili sözlü iletişimi destekler.", "A, beden dilinin etkisini doğru açıklar.", "Doğru cevap A'dır.",
  {"B": "Aşırı genelleme: uygun jestler gereklidir.", "C": "Ters ilişki: göz teması gerekir.", "D": "Karıştırılan kavram: her konuşmada kullanılır."}, beceri="yanlış düşünceyi düzeltme", mantik="Tip3d düzeltme", baglam=False))
S.append(Q("O", ["metin", "öncüllü", "kural"], "metin", "I. Jestler ve mimikler sözün anlamıyla uyumlu olmalıdır.\nII. Konuşurken dinleyicilerle göz teması kurmak ilgiyi artırır.\nIII. Konuşurken sürekli kollarını sallamak konuşmayı güçlendirir.\n\n<b>Hangileri doğrudur?</b>",
  ["I ve II", "Yalnız I", "I ve III", "II ve III"], "A", "Aşırı hareketler dikkati dağıtır.", "I ve II doğrudur; III yanlıştır.", "Doğru olanlar I ve II'dir.",
  {"B": "Eksik adım: II de doğrudur.", "C": "Karıştırılan kavram: III yanlıştır.", "D": "Karıştırılan kavram: III yanlıştır."}, beceri="beden dili bilgisi", mantik="K1b öncüllü", sabit_sira=True, baglam=False))
S.append(Q("K", ["metin", "mimik", "anlam"], "metin", "Öğretmen, Kaan'ın sunumunu dinlerken kaşlarını kaldırıp gözlerini açtı ve \"Gerçekten mi?\" dedi.\n\n<b>Öğretmenin bu mimiği en çok hangi duyguyu anlatır?</b>",
  ["Şaşkınlık", "Öfke", "Uykusuzluk", "Üzüntü"], "A", "Mimikler duyguları yansıtır.", "Kaşları kaldırıp gözleri açmak ve \"Gerçekten mi?\" demek şaşkınlık bildirir.", "Doğru cevap A'dır.",
  {"B": "Karıştırılan kavram: kaşlar çatılırdı.", "C": "Ters ilişki: gözler açıktır.", "D": "Karıştırılan kavram: mimik uyuşmaz."}, beceri="mimiği yorumlama", mantik="K10 ayırt etme", baglam=False))
S.append(Q("O", ["metin", "sıralama", "hazırlık"], "metin", "Nehir, sunumundaki beden dilini geliştirmek için şu adımları izleyecek; adımlar karışık verilmiştir:\n1. Sunumu ayna karşısında prova ederek jestlerini gözlemler.\n2. Sunumda hangi sözlerde hangi jestleri kullanacağını belirler.\n3. Sunumunu sınıfta yapar.\n4. Provada fark ettiği gereksiz hareketleri düzeltir.\n\n<b>Doğru sıralama hangisidir?</b>",
  ["2 - 1 - 4 - 3", "1 - 2 - 4 - 3", "2 - 4 - 1 - 3", "2 - 1 - 3 - 4"], "A", "Planlama, prova, düzeltme ve uygulama sırası izlenir.", "Belirleme (2), prova (1), düzeltme (4), sunum (3).", "Doğru cevap A'dır.",
  {"B": "Eksik adım: önce jestler belirlenir.", "C": "Ters ilişki: düzeltme provadan sonra gelir.", "D": "Ters ilişki: sunum en sondadır."}, beceri="hazırlık süreci", mantik="K14 sıralama", baglam=False))
S.append(Q("K", ["metin", "boşluk", "kavram"], "metin", "\"Konuşurken yüzümüzde beliren gülümseme, kaş çatma gibi hareketlere ---- denir.\"\n\n<b>Boş bırakılan yere hangisi getirilmelidir?</b>",
  ["mimik", "jest", "vurgu", "tonlama"], "A", "Mimik yüz hareketleri, jest el-kol hareketleridir.", "Gülümseme ve kaş çatma yüz hareketidir.", "Doğru cevap A'dır.",
  {"B": "Karıştırılan kavram: el ve kol hareketidir.", "C": "Karıştırılan kavram: sesle ilgilidir.", "D": "Karıştırılan kavram: sesle ilgilidir."}, beceri="mimik kavramı", mantik="K9 boşluk doldurma", baglam=False))
O = []
O.append(M("K", "resim", R + "Resimde 1. panelde Ali dinleyicilere bakarak, 2. panelde elindeki kâğıda gömülerek konuşuyor; 2. paneldeki dinleyiciler sıkılmış.",
  [("a", "İki paneldeki Ali'nin beden dilini göz teması açısından karşılaştırınız.", "1. panelde dinleyicilerle göz teması kurar; 2. panelde kâğıda bakar, göz teması kurmaz.", 6),
   ("b", "2. paneldeki Ali'ye iki öneri yazınız.", "Başını kaldırıp dinleyicilere bakmak; kâğıda yalnızca kısa notlar için göz atmak; dik durmak (herhangi ikisi)", 6)],
  "a ve b doğru: 12 puan.", "a'da her panel 3; b'de her öneri 3 puan.", "Karşılaştırma yapılamamış.", **W("V01")))
O.append(M("O", "resim", R + "Resimde üç panelde bir kız; 1. panelde bir yeri işaret ediyor, 2. panelde kollarını iki yana açıyor, 3. panelde elini göğsüne koyuyor.",
  [("a", "2. ve 3. paneldeki jestlerle birlikte söylenebilecek birer cümle yazınız.", "2. panel: Denizi o kadar büyüktü ki! · 3. panel: Yardımınız için çok teşekkür ederim.", 6),
   ("b", "Jestlerin sözle uyumlu olmasının neden önemli olduğunu açıklayınız.", "Uyumlu jestler sözün anlamını güçlendirir; uyumsuz jestler dinleyicinin kafasını karıştırır.", 6)],
  "a ve b doğru: 12 puan.", "a'da her cümle 3; b 6 puan.", "Jest-söz ilişkisi kurulamamış.", **W("V03")))
O.append(M("O", "grafik", G1,
  [("a", "En sık ve en az gözlenen beden dili hatalarını sayılarıyla yazınız.", "En sık: göz teması kurmama (8) · En az: kambur durma (2)", 6),
   ("b", "En sık gözlenen hatayı yapan bir arkadaşınıza iki öneri yazınız.", "Dinleyicilerin farklı yerlerine sırayla bakmak; notlara kısa göz atmak; prova yapmak (herhangi ikisi)", 6)],
  "a ve b doğru: 12 puan.", "a'da her bilgi 3; b'de her öneri 3 puan.", "Grafik okunamamış.", **W("G01")))
O.append(M("Z", "resim", R + "Resimde Elif, okul bahçesindeki törende kürsüde mikrofonla konuşuyor; önünde sıra hâlinde öğrenciler var.",
  [("a", "Elif'in tören konuşmasında duruş ve göz teması açısından nasıl davranması gerektiğini yazınız.", "Dik ve ciddi durmalı; sıra hâlindeki öğrencilerin farklı yerlerine bakarak göz teması kurmalıdır.", 5),
   ("b", "Elif'in törende yapmaması gereken iki davranış yazınız.", "Kürsüye yaslanmak; saçıyla oynamak; sürekli kâğıda bakmak; gülüp şakalaşmak (herhangi ikisi)", 6)],
  "a ve b doğru: 11 puan.", "a'da duruş 2, göz teması 3; b'de her davranış 3 puan.", "Beden dili açıklanamamış.", **W("V08")))
O.append(M("Z", "metin", "Sınıfınızda \"En sevdiğim oyun\" konulu 2 dakikalık bir sunum yapacağınızı düşününüz. Önce sunumunuzun metnini en az 6 cümleyle yazınız. Ardından en az 4 cümleyle beden dilinizi nasıl kullanacağınızı açıklayınız: duruşunuzu, göz temasınızı, en az iki jestinizi (hangi cümlede hangi jesti kullanacağınızı belirterek) ve yüz ifadenizi anlatınız. Son olarak sunumda kaçınacağınız iki beden dili hatasını yazınız.",
  [], "Ölçütlerin tamamı: 53 puan.", "Sunum metni (en az 6 cümle, konuya uygun) 12; duruş 6; göz teması 6; cümleyle eşleştirilmiş iki jest 12; yüz ifadesi 5; kaçınılacak iki hata 6; yazım-noktalama 3; düzen 3.", "Yazı yazılmamış.",
  puan=53, beklenen="Oyunu tanıtan en az 6 cümlelik sunum metni; duruş, göz teması, cümlelerle eşleştirilmiş en az iki jest ve yüz ifadesini anlatan açıklama; kaçınılacak iki beden dili hatası.", cevap_mm=130))
bitir(5, K, MET, H, "T5_K20", "Beden Dili", S, O, kok)
