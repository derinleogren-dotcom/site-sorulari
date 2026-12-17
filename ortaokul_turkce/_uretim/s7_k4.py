"""7 · T.K.7.4 · Konuşmada ön bilgilerden yararlanma · Test 01 (20) + OYSS 01 (5)."""
import sys; sys.path.insert(0, "/mnt/project-files/ortaokul_turkce/_calisma/gen5")
from ortak5 import *
K = "T.K.7.4"; MET = "Konuşmasında ön bilgilerinden yararlanabilme"
H = "1. Tema · 1-2. hafta · ön bilgiden yararlanma"
ETIKETLI = {}
TARIF = {
 "V01": "Ali kamp anısını hatırlayarak konuşuyor.", "V02": "BİÖ panosu: biliyorum, istiyorum, öğrendim.", "V03": "Elif fotoğraf albümüyle anlatıyor.",
 "V04": "Kerem önceki dersle bugünü bağlıyor.", "V05": "Yusuf okuduğu öyküden örnek veriyor.", "V06": "Defne'nin kendi zaman çizelgesi.",
 "G01": "Sütun grafik: konuşmalarda kullanılan ön bilgi kaynakları.",
}
kok, SET, V, W = kur(7, K, TARIF, ETIKETLI)
GK = "/mnt/project-files/gorseller/turkce/7/T.K.7.4/"
bar(GK + "T7_K4_G01.png", ["Kişisel yaşantı", "Okunan kitap", "Önceki dersler", "İzlenen belgesel"], [11, 6, 9, 4], "Sınıf konuşmalarında kullanılan ön bilgi kaynakları", 12, "Öğrenci sayısı")
R = "Görseli inceleyiniz.\n\n"
D = {k: "Görselde " + v + "\n\n" for k, v in {
"V01": "Ali kamp konusunda konuşmaktadır; düşünce balonunda geçen yaz ailesiyle kurduğu çadır, ateş ve ay vardır.",
"V02": "üç sütunlu bir pano vardır; başlıklarda tik (biliyorum), soru işareti (öğrenmek istiyorum) ve ampul (öğrendim) simgeleri bulunur. 1. sütunda arı ve çiçek kartları, 2. sütunda arı kovanı kartı vardır; 3. sütun boştur.",
"V03": "Elif sınıfta açık bir fotoğraf albümünü göstermektedir; albümde köy evi, ahır ve nine fotoğrafları vardır.",
"V04": "tahtanın solunda geçen dersin konusu (Dünya), sağında bugünün konusu (Güneş Sistemi) vardır; aralarında kalın bir ok bulunur; Kerem oku göstermektedir.",
"V05": "Yusuf hedef ve azim konusunda konuşmaktadır; konuşma balonunda bir martı, okuduğu öykünün kitap kapağı ve yükselen bir ok vardır.",
"V06": "Defne'nin sunumunda yatay bir zaman çizgisi vardır; duraklarda sırasıyla bebek oyuncağı, bisiklet, okul çantası ve kitap simgeleri bulunur; Defne çizgiyi göstermektedir.",
}.items()}
ILKE = "Konuşmacı; yaşantılarından, okuduklarından, önceki derslerden ve izlediklerinden edindiği ön bilgileri konuşmasına bağlayarak anlatımını zenginleştirir ve dinleyiciyle bağ kurar."
def q(z, kal, v, metin, kok_, o, veri, c, mantik, **k):
    return Q(z, ["görselli"] + kal, "resim", R + D[v] + metin + kok_, o, "A", ILKE, veri, "Doğru cevap A'dır.", c, beceri="ön bilgi", mantik=mantik, **k, **V(v))
def gr(z, kal, kok_, o, veri, c, mantik, **k):
    return Q(z, ["grafikli"] + kal, "grafik", GT + kok_, o, "A", ILKE, veri, "Doğru cevap A'dır.", c, beceri="ön bilgi", mantik=mantik, **k, **V("G01"))
def t(z, kal, kok_, o, veri, c, mantik, **k):
    return Q(z, ["metin"] + kal, "metin", kok_, o, "A", ILKE, veri, "Doğru cevap A'dır.", c, beceri="ön bilgi", mantik=mantik, **k)
GT = "Grafikte 30 kişilik bir sınıfta öğrencilerin konuşmalarında en çok yararlandıkları ön bilgi kaynakları verilmiştir; her öğrenci yalnızca bir kaynak belirtmiştir.\n\n"
S = []
S.append(q("K", ["kaynak"], "V01", "", "<b>Ali konuşmasında hangi ön bilgi kaynağından yararlanmaktadır?</b>",
  ["Kişisel yaşantısından", "Okuduğu bir kitaptan", "İzlediği bir belgeselden", "Önceki bir dersten"], "Geçen yaz anısı.",
  {"B": "Yok.", "C": "Yok.", "D": "Yok."}, "K1 yaşantı"))
S.append(q("O", ["etki"], "V01", "", "<b>Ali'nin kendi anısını anlatmasının konuşmaya en önemli katkısı hangisidir?</b>",
  ["Konuşmayı içten ve inandırıcı kılarak dinleyicinin ilgisini artırması", "Konuşmayı bilimsel hâle getirmesi", "Konuşmanın süresini kısaltması", "Dinleyicilerin soru sormasını engellemesi"], "Samimiyet.",
  {"B": "Değil.", "C": "İlgisiz.", "D": "Ters."}, "K2 yaşantının etkisi"))
S.append(q("K", ["BİÖ"], "V02", "", "<b>Panonun 1. sütunundaki kartlar konuşmacının neyini göstermektedir?</b>",
  ["Konu hakkında önceden bildiklerini", "Öğrenmek istediklerini", "Konuşmadan sonra öğrendiklerini", "Dinleyicilerin sorularını"], "Tik.",
  {"B": "2. sütun.", "C": "3. sütun.", "D": "Yok."}, "K3 BİÖ sütunu"))
S.append(q("Z", ["öncüllü"], "V02", "I. Konuşmacı arı ve çiçek hakkında bilgi sahibidir.\nII. Konuşmacı arıların kovanda nasıl yaşadığını araştırmak istemektedir.\nIII. Konuşmacı konuyu araştırmayı tamamlamıştır.\n\n", "<b>Numaralanmış yargılardan hangileri panoya göre doğrudur?</b>",
  ["I ve II", "Yalnız I", "II ve III", "I, II ve III"], "3. sütun boş.", {"B": "II de.", "C": "III yanlış.", "D": "III yanlış."}, "K4 öncüllü BİÖ"))
S.append(q("O", ["fotoğraf"], "V03", "", "<b>Elif'in konuşması için en olası konu hangisidir?</b>",
  ["Ninesinin köyünde geçirdiği günler", "Şehirde trafik sorunu", "Uzay araştırmaları", "Spor müsabakaları"], "Albüm.",
  {"B": "Yok.", "C": "Yok.", "D": "Yok."}, "K5 fotoğraftan konu"))
S.append(q("K", ["bağ kurma"], "V04", "", "<b>Kerem'in tahtadaki okla göstermek istediği hangisidir?</b>",
  ["Yeni konuyu önceden öğrenilen bilgiye bağlayarak anlatması", "Dünya'nın Güneş'ten büyük olduğu", "İki konunun birbiriyle ilgisiz olduğu", "Geçen dersin unutulması gerektiği"], "Ön bilgi köprüsü.",
  {"B": "Yanlış.", "C": "Ters.", "D": "Ters."}, "K6 önceki dersle bağ"))
S.append(q("O", ["cümle"], "V04", "", "<b>Kerem'in konuşmasına en uygun giriş cümlesi hangisidir?</b>",
  ["\"Geçen derste yaşadığımız gezegen Dünya'yı tanımıştık; bugün Dünya'nın da içinde bulunduğu Güneş Sistemi'ni öğreneceğiz.\"", "\"Bugün sizlere en sevdiğim yemeği anlatacağım.\"", "\"Güneş Sistemi'nde sekiz gezegen vardır.\"", "\"Geçen ders çok sıkıcıydı, unutalım.\""], "Bağ cümlesi.",
  {"B": "İlgisiz.", "C": "Bağ yok.", "D": "Ters."}, "K7 bağ kuran giriş"))
S.append(q("K", ["okuma"], "V05", "", "<b>Yusuf'un konuşmasında kullandığı ön bilgi kaynağı hangisidir?</b>",
  ["Okuduğu bir öykü", "Kişisel bir anısı", "Bir gazete haberi", "Bir televizyon dizisi"], "Kitap kapağı.",
  {"B": "Yok.", "C": "Yok.", "D": "Yok."}, "K8 kitaptan yararlanma"))
S.append(q("Z", ["işlev"], "V05", "", "<b>Yusuf'un öyküdeki martıyı örnek göstermesinin konuşmasına katkısı hangisidir?</b>",
  ["Soyut bir değer olan azmi somut bir karakter üzerinden anlaşılır kılması", "Konuşmayı kuşlar hakkında bilgilendirici yapması", "Konuşmanın konusunu değiştirmesi", "Dinleyicileri eğlendirmek için şaka yapması"], "Somutlaştırma.",
  {"B": "Konu azim.", "C": "Değiştirmez.", "D": "Amaç değil."}, "K9 örneğin işlevi"))
S.append(q("O", ["zaman çizelgesi"], "V06", "", "<b>Defne'nin sunumunun konusu en çok hangisi olabilir?</b>",
  ["Bebeklikten bugüne kendi gelişim hikâyesi", "Oyuncakların tarihi", "Bisiklet çeşitleri", "Okul çantası seçimi"], "Kişisel zaman çizgisi.",
  {"B": "Dar.", "C": "Dar.", "D": "Dar."}, "K10 zaman çizelgesi"))
S.append(q("Z", ["sıralama"], "V06", "", "<b>Zaman çizelgesindeki simgelerin sırası Defne'nin hangi dönemlerini göstermektedir?</b>",
  ["Bebeklik – küçük çocukluk – okula başlama – okuma alışkanlığı kazanma", "Okula başlama – bebeklik – kitap – bisiklet", "Kitap – bisiklet – bebeklik – okul", "Bisiklet – bebeklik – kitap – okul"], "Sıralı.",
  {"B": "Ters.", "C": "Ters.", "D": "Ters."}, "K11 kronoloji"))
S.append(gr("K", ["sütun"], "<b>Grafiğe göre öğrencilerin en çok yararlandığı ön bilgi kaynağı hangisidir?</b>",
  ["Kişisel yaşantı", "Okunan kitap", "Önceki dersler", "İzlenen belgesel"], "11.", {"B": "6.", "C": "9.", "D": "4."}, "K12 grafik en çok"))
S.append(gr("O", ["hesaplama"], "<b>Okunan kitaplardan ve izlenen belgesellerden yararlanan öğrenci sayısı toplam kaçtır?</b>",
  ["10", "15", "20", "6"], "6+4.", {"B": "Yanlış.", "C": "Yanlış.", "D": "Tek."}, "K13 grafik toplam"))
S.append(gr("Z", ["öneri"], "<b>Grafiğe göre öğretmenin öğrencileri en çok hangi kaynağı kullanmaya teşvik etmesi uygun olur?</b>",
  ["İzlenen belgeseller", "Kişisel yaşantı", "Önceki dersler", "Okunan kitaplar ve kişisel yaşantı eşit"], "En az kullanılan.",
  {"B": "Zaten çok.", "C": "9.", "D": "Eşit değil."}, "K14 grafikten öneri"))
S.append(t("K", ["tür"], "\"Merve, 'Su tasarrufu' konulu konuşmasında 'Geçen yaz mahallemizde iki gün su kesildiğinde suyun ne kadar değerli olduğunu anladım.' demiştir.\"\n\n<b>Merve konuşmasında hangi ön bilgisinden yararlanmıştır?</b>",
  ["Kişisel yaşantısından", "Okuduğu bir romandan", "Bir bilim insanının sözünden", "Bir istatistikten"], "Anı.",
  {"B": "Yok.", "C": "Yok.", "D": "Yok."}, "K15 yaşantı tanıma"))
S.append(t("O", ["uygunluk"], "\"Tarık, 'Deprem bilinci' konulu konuşmasına ön bilgilerinden yararlanarak bir örnek eklemek istemektedir.\"\n\n<b>Aşağıdakilerden hangisi bu konuşma için en uygun ön bilgi kullanımıdır?</b>",
  ["Okulda yapılan deprem tatbikatında öğrendiği \"çök-kapan-tutun\" hareketini anlatmak", "Geçen hafta izlediği bir komedi filmini anlatmak", "En sevdiği futbol takımının maç sonuçlarını söylemek", "Tatilde yediği yemekleri saymak"], "İlgili ön bilgi.",
  {"B": "İlgisiz.", "C": "İlgisiz.", "D": "İlgisiz."}, "K16 ilgili ön bilgi"))
S.append(t("Z", ["öncüllü"], "\"Ece, 'Kurtuluş Savaşı'nda kadınlar' konulu konuşmasında şunları yapmıştır: (I) Tarih dersinde öğrendiği Şerife Bacı'nın hikâyesini anlattı. (II) Okuduğu bir romandan bir bölüm aktardı. (III) Konuyla hiç ilgisi olmayan bir doğum günü anısını anlattı.\"\n\n<b>Numaralanmış davranışlardan hangileri ön bilgiden yerinde yararlanmaya örnektir?</b>",
  ["I ve II", "Yalnız I", "II ve III", "I, II ve III"], "III ilgisiz.", {"B": "II de.", "C": "III ilgisiz.", "D": "III ilgisiz."}, "K17 öncüllü yerinde kullanım"))
S.append(t("O", ["uzun şıklı"], "<b>Aşağıdaki öğrencilerden hangisi konuşmasında ön bilgilerinden en etkili biçimde yararlanmıştır?</b>",
  ["Sinan, geri dönüşüm konusunu anlatırken fen dersinde öğrendiği maddelerin ayrışma sürelerini ve evde atıkları ayırma deneyimini birleştirdi.", "Zehra, konuşmasında yalnızca internetten bulduğu bir metni okudu.", "Okan, konuşma konusu hakkında hiçbir şey bilmediğini söyleyip konuşmayı bitirdi.", "Nil, konuşmasında konu dışı birçok anısını art arda anlattı."], "Ders + yaşantı.",
  {"B": "Ön bilgi yok.", "C": "Kullanım yok.", "D": "İlgisiz."}, "K18 etkili kullanım"))
S.append(t("K", ["dinleyici bağı"], "<b>Konuşmacının dinleyicilerin de bildiği ortak bir deneyime değinmesinin en önemli yararı hangisidir?</b>",
  ["Dinleyicilerle ortak bir zemin kurarak konuşmayı daha anlaşılır ve ilgi çekici hâle getirmesi", "Konuşmanın süresini uzatması", "Konuşmacının hazırlık yapmasına gerek bırakmaması", "Dinleyicilerin konuşmayı dinlemesini gereksiz kılması"], "Ortak zemin.",
  {"B": "Amaç değil.", "C": "Ters.", "D": "Ters."}, "K19 ortak deneyim"))
S.append(t("Z", ["dönüştürme"], "\"Ayşe'nin konuşma metninden: 'Kitap okumak önemlidir.'\"\n\n<b>Bu cümle ön bilgiden yararlanılarak hangi biçimde daha etkili hâle getirilebilir?</b>",
  ["\"Geçen yıl okuduğum 'Martı' öyküsü, bana hayallerimden vazgeçmemeyi öğretti; kitap okumak işte bu yüzden önemli.\"", "\"Kitap okumak çok çok önemlidir.\"", "\"Kitap okumak önemlidir, herkes okumalıdır.\"", "\"Bence kitap okumak önemli olabilir.\""], "Ön bilgi + gerekçe.",
  {"B": "Tekrar.", "C": "Genel.", "D": "Zayıf."}, "K20 ön bilgiyle zenginleştirme"))
O = []
O.append(M("K", "resim", R + D["V02"].strip(),
  [("a", "Panonun üç sütununun işlevini yazınız.", "Biliyorum, öğrenmek istiyorum, öğrendim", 6),
   ("b", "3. sütuna konuşmacının araştırma sonrası yazabileceği iki bilgi yazınız.", "Arılar kovanda kraliçe, işçi… petekte bal üretir", 6)],
  "a ve b doğru: 12 puan.", "a 6; b 6.", "Yanıt yok.", **W("V02")))
O.append(M("O", "resim", R + D["V04"].strip(),
  [("a", "Kerem'in kullandığı ön bilgi kaynağını yazınız.", "Önceki ders", 6),
   ("b", "Yeni konuyu önceki derse bağlayan bir giriş cümlesi yazınız.", "Geçen derste Dünya'yı öğrendik; bugün…", 6)],
  "a ve b doğru: 12 puan.", "a 6; b 6.", "Yanıt yok.", **W("V04")))
O.append(M("O", "resim", R + D["V06"].strip(),
  [("a", "Zaman çizelgesindeki duraklara uygun dört dönem adı yazınız.", "Bebeklik, çocukluk, okula başlama, okuma", 6),
   ("b", "Bu çizelgeyle yapılacak bir konuşma için uygun bir başlık öneriniz.", "Benim Büyüme Hikâyem", 6)],
  "a ve b doğru: 12 puan.", "a 6; b 6.", "Yanıt yok.", **W("V06")))
O.append(M("Z", "grafik", GT + "Değerler: kişisel yaşantı 11, okunan kitap 6, önceki dersler 9, izlenen belgesel 4.",
  [("a", "En çok ve en az kullanılan kaynakları ve aralarındaki farkı yazınız.", "Yaşantı 11, belgesel 4; fark 7", 5),
   ("b", "Belgeselden yararlanmanın konuşmaya bir katkısını yazınız.", "Güncel, görsel bilgiyle konuşmayı zenginleştirir", 6)],
  "a ve b doğru: 11 puan.", "a 5; b 6.", "Grafik okunamamış.", **W("G01")))
O.append(M("Z", "metin", "\"Doğayı korumak\" konulu kısa bir konuşma metni yazınız. Metninizde en az üç farklı ön bilgi kaynağından (kişisel yaşantı, okuduğunuz bir kitap/öykü, önceki bir ders, izlediğiniz bir belgesel vb.) yararlanınız; her ön bilgiyi konunuzla anlamlı biçimde ilişkilendiriniz ve kullandığınız kaynağın türünü ilgili cümlenin sonunda ayraç içinde belirtiniz.",
  [], "Ölçütlerin tamamı: 53 puan.", "Üç farklı kaynak (18); konuyla ilişkilendirme (18); kaynak türünü belirtme (6); bütünlük ve yazım (11).", "Metin yok.",
  puan=53, beklenen="Üç farklı ön bilgi kaynağını konuyla ilişkilendiren konuşma metni.", cevap_mm=140))
bitir(7, K, MET, H, "T7_K4", "Ön Bilgiden Yararlanma", S, O, kok)
