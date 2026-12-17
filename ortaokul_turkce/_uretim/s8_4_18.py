"""8 · T.8.4.18 · Cümlenin ögeleri."""
import sys; sys.path.insert(0, "/home/user/repo/ortaokul_turkce/_uretim")
from ortak8s import *
K = "T.8.4.18"; MET = "Cümlenin ögelerini ayırt eder."; H = "Yazma · cümlenin ögeleri"
TARIF = plan(K); kok, SET, V, W = kur(8, K, TARIF, {}); D = betim(K)
ILKE = "Yüklem: cümlede iş, oluş, hareket ya da durum bildiren temel ögedir. Özne: yüklemdeki işi yapan ya da oluşa konu olan ögedir; yükleme \"kim, ne\" sorusuyla bulunur; sözde bulunmayıp yüklemin kişi ekinden anlaşılırsa gizli öznedir. Nesne: öznenin yaptığı işten etkilenen ögedir (belirtili: \"neyi, kimi\"; belirtisiz: \"ne\"). Dolaylı tümleç: \"-e, -de, -den\" hâl ekli, yükleme \"nereye, nerede, nereden, kime, kimde, kimden\" sorularıyla bulunan ögedir. Zarf tümleci: yüklemin zamanını, durumunu, miktarını, yönünü bildiren ögedir (\"ne zaman, nasıl, ne kadar, niçin\")."
q, t = yapici(K, ILKE, "cümlenin ögeleri", D, V)
om = lambda z, v, g, tam, kis, tur="resim": M(z, tur, R + D[v].strip(), g, tam, kis, "Yanıt yok.", **W(v))
S = []
S.append(q("K", ["kütüphane"], "V01", "\"Ali, kütüphanede Zeynep'e bir kitap uzattı.\"", "<b>Görseli anlatan bu cümlede \"Zeynep'e\" sözcüğü hangi ögedir?</b>",
  ["Dolaylı tümleç", "Nesne", "Özne", "Zarf tümleci"], "Kime.",
  {"B": "Kitap.", "C": "Ali.", "D": "Değil."}, "K1 dolaylı tümleç"))
S.append(q("O", ["tarla"], "V02", "\"Çiftçi, gün doğarken tarlasını sürüyordu.\"", "<b>Görseli anlatan bu cümlede yükleme sorulan \"ne zaman\" sorusunun cevabı hangisidir?</b>",
  ["gün doğarken", "Çiftçi", "tarlasını", "sürüyordu"], "Zarf tümleci.",
  {"B": "Özne.", "C": "Nesne.", "D": "Yüklem."}, "K2 zarf tümleci"))
S.append(q("Z", ["posta"], "V03", "\"Can, elindeki zarfı posta kutusuna attı.\"", "<b>Bu cümlenin ögeleri sırasıyla hangisinde doğru verilmiştir?</b>",
  ["Özne – Belirtili nesne – Dolaylı tümleç – Yüklem", "Özne – Dolaylı tümleç – Nesne – Yüklem", "Nesne – Özne – Zarf tümleci – Yüklem", "Özne – Belirtisiz nesne – Zarf tümleci – Yüklem"], "Can/zarfı/kutusuna/attı.",
  {"B": "Sıra.", "C": "Yanlış.", "D": "Belirtili."}, "K3 öge sırası"))
S.append(q("K", ["asker"], "V04", "\"Siperdeki asker, ağır mermiyi sırtında taşıdı.\"", "<b>Görseli anlatan bu cümlenin öznesi hangisidir?</b>",
  ["Siperdeki asker", "ağır mermiyi", "sırtında", "taşıdı"], "Kim taşıdı.",
  {"B": "Nesne.", "C": "Dolaylı.", "D": "Yüklem."}, "K4 sıfat tamlamalı özne"))
S.append(q("O", ["kedi"], "V05", "\"Elif, kediye mama verdi.\" / \"Kedi, çantadaki yumağı çekti.\"", "<b>Panellere ait bu iki cümlenin ortak ögeleri hangisidir?</b>",
  ["Özne, nesne ve yüklem", "Özne, dolaylı tümleç ve yüklem", "Nesne ve zarf tümleci", "Yalnızca özne ve yüklem"], "Birinci: dolaylı da var; ortak: Ö-N-Y.",
  {"B": "2.de yok.", "C": "Zarf yok.", "D": "Nesne var."}, "K5 ortak öge"))
S.append(q("Z", ["dört kare"], "V06", "I. Defne sabah servise bindi.\nII. Öğlen kantinde yemek yedi.\nIII. Gece kitap okudu.", "<b>Defne'nin gününü anlatan bu cümlelerden hangilerinde zarf tümleci vardır?</b>",
  ["I, II ve III", "Yalnız I", "I ve III", "II ve III"], "Sabah, öğlen, gece.",
  {"B": "Eksik.", "C": "II.", "D": "I."}, "K6 öncüllü zarf"))
S.append(q("K", ["market"], "V07", "\"Esnaf, nineye dolu bir sepet uzattı.\"", "<b>Bu cümlede \"dolu bir sepet\" ögesi için hangisi söylenebilir?</b>",
  ["Hâl eki almadığı için belirtisiz nesnedir.", "Belirtili nesnedir.", "Dolaylı tümleçtir.", "Öznedir."], "Ne uzattı.",
  {"B": "Ek yok.", "C": "Değil.", "D": "Esnaf."}, "K7 belirtisiz nesne"))
S.append(q("O", ["mutfak"], "V08", "\"Hamuru birlikte yoğurduk.\"", "<b>Görseli anlatan bu cümlenin öznesi için hangisi söylenebilir?</b>",
  ["Yüklemin kişi ekinden anlaşılan gizli öznedir (biz).", "Özne \"hamuru\" sözcüğüdür.", "Özne \"birlikte\" sözcüğüdür.", "Cümlede özne yoktur."], "-k: biz.",
  {"B": "Nesne.", "C": "Zarf.", "D": "Gizli var."}, "K8 gizli özne"))
S.append(q("Z", ["kağnı"], "V09", "\"Dedemle Can, kağnıyla harmana gidiyor.\"", "<b>Bu cümlede \"harmana\" sözcüğü yükleme sorulan hangi soruya cevap verir?</b>",
  ["Nereye", "Nasıl", "Kimi", "Ne zaman"], "Dolaylı tümleç.",
  {"B": "Kağnıyla.", "C": "Nesne.", "D": "Zarf."}, "K9 öge sorusu"))
S.append(q("K", ["ödül"], "V10", "\"Öğretmenimiz, başarılı öğrenciye hediyeyi sınıfta verdi.\"", "<b>Bu cümlede bulunmayan öge hangisidir?</b>",
  ["Zarf tümleci", "Özne", "Belirtili nesne", "Dolaylı tümleç"], "Sınıfta/öğrenciye dolaylı.",
  {"B": "Var.", "C": "Var.", "D": "Var."}, "K10 eksik öge"))
S.append(q("O", ["sütun"], "V11", "", "<b>Grafiğe göre aşağıdakilerden hangisi <u>söylenemez</u>?</b>",
  ["Öğrenciler nesneyi bulmakta özneden daha çok zorlanmıştır.", "En çok yanlış zarf tümlecinde yapılmıştır.", "En az yanlış yüklemde yapılmıştır.", "Dolaylı tümleçteki yanlış sayısı, nesnedekinin iki katıdır."], "6<9.",
  {"B": "15.", "C": "2.", "D": "12=2×6."}, "K11 grafik olumsuz", tur="grafikli"))
S.append(q("Z", ["pasta"], "V12", "", "<b>Grafiğe göre Elif'in cümleleri için hangisi doğrudur?</b>",
  ["Cümlelerin %40'ında özne yüklemin kişi ekinden anlaşılmaktadır.", "Cümlelerin yarısında gizli özne vardır.", "Açık özneli cümleler 8 tanedir.", "Hiçbir cümlede gizli özne yoktur."], "8/20.",
  {"B": "8≠10.", "C": "12.", "D": "8."}, "K12 pasta", tur="grafikli"))
S.append(q("K", ["şemsiye"], "V13", "\"Emre, yağmurda şemsiyesini dedeye uzattı.\"", "<b>Bu cümlede altı çizilebilecek dolaylı tümleç ve nesne sırasıyla hangisidir?</b>",
  ["dedeye – şemsiyesini", "yağmurda – dedeye", "Emre – şemsiyesini", "şemsiyesini – yağmurda"], "Kime/neyi.",
  {"B": "Yağmurda zarf.", "C": "Özne.", "D": "Ters."}, "K13 iki öge"))
S.append(t("O", ["yüklem"], "\"Yarın sabah erkenden köye gideceğiz.\"\n\n<b>Bu cümlenin yüklemi hangisidir?</b>",
  ["gideceğiz", "Yarın sabah", "erkenden", "köye"], "Yüklem.",
  {"B": "Zarf.", "C": "Zarf.", "D": "Dolaylı."}, "K14 yüklem"))
S.append(t("Z", ["belirtili-belirtisiz"], "<b>Hangi cümlede belirtili nesne vardır?</b>",
  ["Kitabı masaya bıraktım.", "Annem pazardan meyve aldı.", "Çocuklar bahçede oynuyor.", "Ali dün okula gelmedi."], "-ı.",
  {"B": "Belirtisiz.", "C": "Nesne yok.", "D": "Nesne yok."}, "K15 belirtili nesne"))
S.append(t("K", ["olumsuz"], "\"Kardeşim akşamları odasında ders çalışır.\"\n\n<b>Bu cümlenin ögeleriyle ilgili hangisi <u>yanlıştır</u>?</b>",
  ["\"ders\" belirtili nesnedir.", "\"Kardeşim\" öznedir.", "\"akşamları\" zarf tümlecidir.", "\"odasında\" dolaylı tümleçtir."], "Ders çalışır: birleşik yüklem/belirtisiz.",
  {"B": "Doğru.", "C": "Doğru.", "D": "Doğru."}, "K16 olumsuz öge"))
S.append(t("O", ["dönüştürme"], "\"Defne mektubu yazdı.\"\n\n<b>Bu cümleye hangi sözcük eklenirse cümlede zarf tümleci oluşur?</b>",
  ["özenle", "dedesine", "uzun", "kendi"], "Nasıl.",
  {"B": "Dolaylı.", "C": "Sıfat.", "D": "Zamir."}, "K17 öge ekleme"))
S.append(t("Z", ["öge sayısı"], "\"Küçük kedi, sabahleyin bahçedeki ağaca tırmandı.\"\n\n<b>Bu cümle kaç ögeden oluşmaktadır?</b>",
  ["Dört", "Üç", "Beş", "İki"], "Ö-Z-D-Y.",
  {"B": "Eksik.", "C": "Fazla.", "D": "Eksik."}, "K18 öge sayısı"))
S.append(t("K", ["sıralama"], "\"Nine, bayramda torunlarına şeker dağıttı.\"\n\n<b>Bu cümledeki ögeler cümledeki sırasına göre hangisinde doğru verilmiştir?</b>",
  ["Özne – Zarf tümleci – Dolaylı tümleç – Belirtisiz nesne – Yüklem", "Özne – Dolaylı tümleç – Zarf tümleci – Belirtili nesne – Yüklem", "Özne – Zarf tümleci – Nesne – Dolaylı tümleç – Yüklem", "Zarf tümleci – Özne – Dolaylı tümleç – Nesne – Yüklem"], "Sıra.",
  {"B": "Sıra/belirtili.", "C": "Sıra.", "D": "Sıra."}, "K19 beşli sıra"))
S.append(t("O", ["uzun şıklı"], "<b>Bir cümlenin ögelerini doğru ayıran öğrencinin izlediği yol hangisidir?</b>",
  ["Önce iş, oluş ya da durum bildiren yüklemi bulur; ardından yükleme \"kim, ne\" sorusunu sorarak özneyi, \"neyi, kimi, ne\" ile nesneyi, \"nereye, nerede, nereden, kime\" ile dolaylı tümleci, \"ne zaman, nasıl, niçin, ne kadar\" ile zarf tümlecini belirler; birlikte anlam taşıyan sözcük gruplarını tek öge olarak alır.", "Her sözcüğü ayrı bir öge sayar.", "Özneyi bulmak için cümlenin ilk sözcüğünü seçer.", "Soruları özneye sorar."], "Süreç.",
  {"B": "Grup.", "C": "Yanlış.", "D": "Yükleme sorulur."}, "K20 öge bulma yöntemi"))
O = []
O.append(om("K", "V14", [("a", "Görseli anlatan, özne, nesne, zarf tümleci ve yüklemden oluşan bir cümle yazınız.", "Uygun", 8), ("b", "Cümlenizin ögelerini altına yazınız.", "Uygun", 4)], "a ve b doğru: 12 puan.", "a 8; b 4."))
O.append(om("O", "V15", [("a", "Görseldeki iki ayrı eylemi iki cümleyle anlatınız.", "Uygun", 6), ("b", "Cümlelerinizdeki dolaylı tümleçleri ve nesneleri belirtiniz.", "Nineye, dedenin elini vb.", 6)], "a ve b doğru: 12 puan.", "a 6; b 6."))
O.append(om("O", "V13", [("a", "Görseli anlatan, gizli özneli bir cümle yazınız.", "Uygun", 6), ("b", "Gizli özneyi ve nasıl anlaşıldığını yazınız.", "Kişi eki", 6)], "a ve b doğru: 12 puan.", "a 6; b 6."))
O.append(om("Z", "V11", [("a", "En çok ve en az yanlış yapılan ögeleri sayılarıyla yazınız.", "Zarf 15, yüklem 2", 5), ("b", "Zarf tümleci ile dolaylı tümleci ayırt etmek için bir ipucu yazınız.", "Hâl eki ve soru farkı", 6)], "a ve b doğru: 11 puan.", "a 5; b 6.", tur="grafik"))
O.append(M("Z", "metin", "Hafta sonunuzu anlatan beş cümlelik bir paragraf yazınız. Paragrafınızda en az bir gizli özne, bir belirtili nesne, bir dolaylı tümleç ve bir zarf tümleci kullanınız; her cümlenin ögelerini altına yazınız.",
  [], "Ölçütlerin tamamı: 53 puan.", "Paragraf (13); dört öge türünün kullanımı (20); öge çözümlemesi (15); yazım (5).", "Metin yok.",
  puan=53, beklenen="Ögeleri çözümlenmiş beş cümlelik paragraf.", cevap_mm=140))
bitir(8, K, MET, H, "T8_4_18", "Cümlenin ögeleri", S, O, kok)
