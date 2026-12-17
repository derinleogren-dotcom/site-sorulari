"""8 · T.8.3.9 · Fiilimsiler."""
import sys; sys.path.insert(0, "/home/user/repo/ortaokul_turkce/_uretim")
from ortak8s import *
K = "T.8.3.9"; MET = "Fiilimsilerin cümledeki işlevlerini kavrar."; H = "2. Tema · fiilimsiler"
TARIF = plan(K); kok, SET, V, W = kur(8, K, TARIF, {}); D = betim(K, {"V09": "Görsel: Gruplanmış sütun grafiği — kompozisyonlarda kullanılan fiilimsi sayıları. Ali: isim-fiil 4, sıfat-fiil 2, zarf-fiil 1. Zeynep: isim-fiil 2, sıfat-fiil 5, zarf-fiil 3. Emre: isim-fiil 3, sıfat-fiil 3, zarf-fiil 5.", "V10": "Görsel: Daire grafiği — bir hikâyedeki 12 fiilimsinin dağılımı: isim-fiil 3, sıfat-fiil 6, zarf-fiil 3."})
ILKE = "Fiilimsiler fiil kök ve gövdelerinden türeyip cümlede isim (isim-fiil: okumak, okuma, okuyuş), sıfat (sıfat-fiil: okuyan, okunan, okuyacak, okuduğu) ya da zarf (zarf-fiil: okuyunca, okuyarak, okurken, okuyup) görevinde kullanılan sözcüklerdir; türü, cümlede üstlendiği işleve bakılarak belirlenir."
q, t = yapici(K, ILKE, "fiilimsiler", D, V)
om = lambda z, v, g, tam, kis, tur="resim": M(z, tur, R + D[v].strip(), g, tam, kis, "Yanıt yok.", **W(v))
S = []
S.append(q("K", ["sıfat-fiil"], "V01", "\"Bankta oturan dede, uçurtmaya bakan çocuğu gülümseyerek izliyordu.\"", "<b>Bu cümlede varlıkları niteleyen fiilimsiler hangileridir?</b>",
  ["oturan, bakan", "gülümseyerek, izliyordu", "oturan, gülümseyerek", "bakan, izliyordu"], "Sıfat görevi.",
  {"B": "Zarf-fiil/yüklem.", "C": "Zarf-fiil.", "D": "Yüklem."}, "K1 sıfat-fiil bulma"))
S.append(q("O", ["süreç"], "V02", "\"Ağaçların kesilmesi, kâğıdın serüveninin ilk adımıdır.\"", "<b>Bu cümlede \"kesilmesi\" sözcüğünün türü ve görevi hangisidir?</b>",
  ["İsim-fiil; isim gibi kullanılarak özne öbeğinde yer almıştır.", "Sıfat-fiil; ağaçları nitelemiştir.", "Zarf-fiil; yüklemin zamanını bildirmiştir.", "Çekimli fiil; yüklemdir."], "Kesilme+si.",
  {"B": "Değil.", "C": "Değil.", "D": "Yüklem 'adımıdır'."}, "K2 isim-fiil işlevi"))
S.append(q("Z", ["zaman çizgisi"], "V03", "\"Kil tabletlere yazan insanlar, zamanla papirüse geçerek yazıyı daha kolay taşınır hâle getirdi.\"", "<b>Bu cümledeki fiilimsiler sırasıyla hangi türdendir?</b>",
  ["yazan: sıfat-fiil; geçerek: zarf-fiil", "yazan: isim-fiil; geçerek: sıfat-fiil", "yazan: zarf-fiil; geçerek: isim-fiil", "yazan: sıfat-fiil; geçerek: isim-fiil"], "Niteleme/durum.",
  {"B": "Değil.", "C": "Değil.", "D": "Geçerek zarf."}, "K3 iki fiilimsi tür"))
S.append(q("K", ["mutfak"], "V04", "\"Zeynep, fırından yeni çıkmış keki, kaynayan çaydanlığı ve dilimlenmiş ekmeği masaya taşıdı.\"", "<b>Bu cümlede kaç sıfat-fiil vardır?</b>",
  ["3", "1", "2", "4"], "çıkmış, kaynayan, dilimlenmiş.",
  {"B": "Eksik.", "C": "Eksik.", "D": "Fazla."}, "K4 sayma"))
S.append(q("O", ["zarf-fiil"], "V05", "\"Ali, yağmurda koşarak eve geldi; kapıyı açınca annesi ona havlu uzattı.\"", "<b>Bu cümledeki zarf-fiillerin yüklemlere kattığı anlamlar sırasıyla hangisidir?</b>",
  ["koşarak: durum (nasıl); açınca: zaman (ne zaman)", "koşarak: zaman; açınca: durum", "koşarak: neden; açınca: yer", "koşarak: miktar; açınca: durum"], "Nasıl/ne zaman.",
  {"B": "Ters.", "C": "Değil.", "D": "Değil."}, "K5 zarf-fiil anlamı"))
S.append(q("Z", ["sıralama"], "V06", "\"Saatini kapatıp kalkan Zeynep, kahvaltı ettikten sonra okula yürüyerek gitti.\"", "<b>Görseldeki olayların doğru sırası ve cümledeki \"kapatıp\" sözcüğünün işlevi hangisidir?</b>",
  ["Uyanma, kahvaltı, okul yolu, sınıf; \"kapatıp\" iki eylemi bağlayan zarf-fiildir.", "Kahvaltı, uyanma, sınıf, okul yolu; \"kapatıp\" sıfat-fiildir.", "Sınıf, okul yolu, kahvaltı, uyanma; \"kapatıp\" isim-fiildir.", "Uyanma, okul yolu, kahvaltı, sınıf; \"kapatıp\" çekimli fiildir."], "Sıra ve -ıp.",
  {"B": "Değil.", "C": "Ters.", "D": "Sıra yanlış."}, "K6 sıra ve bağlama"))
S.append(q("K", ["adlaşmış"], "V07", "\"Elif okunanları rafa yerleştirdi, Emre ise okunacakları inceledi.\"", "<b>Bu cümledeki \"okunanları\" ve \"okunacakları\" sözcükleriyle ilgili hangisi doğrudur?</b>",
  ["Nitelediği isim düşmüş, adlaşmış sıfat-fiillerdir.", "İsim-fiildir.", "Zarf-fiildir.", "Çekimli fiildir."], "Adlaşma.",
  {"B": "Değil.", "C": "Değil.", "D": "Değil."}, "K7 adlaşmış sıfat-fiil"))
S.append(q("O", ["umut"], "V08", "\"Emre'nin en büyük isteği, ektiği tohumun çiçek açmasını görmekti.\"", "<b>Bu cümlede hangi fiilimsi türleri birlikte kullanılmıştır?</b>",
  ["Sıfat-fiil ve isim-fiil", "Yalnız isim-fiil", "Zarf-fiil ve sıfat-fiil", "Yalnız zarf-fiil"], "ektiği; açmasını, görmek.",
  {"B": "Ektiği.", "C": "Zarf yok.", "D": "Yok."}, "K8 karma tür"))
S.append(q("Z", ["gruplu sütun"], "V09", "", "<b>Grafiğe göre anlatımında olayları en çok \"nasıl, ne zaman\" sorularıyla ayrıntılandıran öğrenci ve kullandığı toplam fiilimsi sayısı hangisidir?</b>",
  ["Emre – 11", "Zeynep – 10", "Ali – 7", "Emre – 10"], "Zarf-fiil 5; 3+3+5.",
  {"B": "Sıfat-fiil.", "C": "İsim-fiil.", "D": "Toplam hatalı."}, "K9 grafik işlev-tür", tur="grafikli"))
S.append(q("K", ["daire"], "V10", "", "<b>Grafiğe göre hikâyedeki fiilimsilerle ilgili aşağıdakilerden hangisi <u>söylenemez</u>?</b>",
  ["Zarf-fiiller, isim-fiillerden fazladır.", "Fiilimsilerin yarısı sıfat-fiildir.", "İsim-fiil ve zarf-fiil sayıları eşittir.", "Varlıkları niteleyen fiilimsiler en çok kullanılandır."], "3=3.",
  {"B": "6/12.", "C": "Doğru.", "D": "Doğru."}, "K10 daire olumsuz", tur="grafikli"))
S.append(q("O", ["rota"], "V11", "\"Okuldan çıkıp köprüden geçerek parka varan Defne, fırının önünden dönünce kütüphaneyi gördü.\"", "<b>Bu cümlede kaç zarf-fiil vardır?</b>",
  ["3", "2", "4", "1"], "çıkıp, geçerek, dönünce.",
  {"B": "Eksik.", "C": "Varan sıfat.", "D": "Eksik."}, "K11 zarf-fiil sayma"))
S.append(q("Z", ["öncüllü"], "V12", "\"Hat yazmak, sabır isteyen bir sanattır; dede kamış kalemi mürekkebe batırarak harfleri özenle çizdi.\"\n\nI. \"yazmak\" isim-fiildir.\nII. \"isteyen\" sıfat-fiildir.\nIII. \"batırarak\" isim-fiildir.", "<b>Yargılardan hangileri doğrudur?</b>",
  ["I ve II", "Yalnız I", "II ve III", "I, II ve III"], "III zarf-fiil.",
  {"B": "II de doğru.", "C": "III yanlış.", "D": "III yanlış."}, "K12 öncüllü tür"))
S.append(q("K", ["sınıf"], "V13", "\"Parmak kaldıran Defne, öğretmenin gösterdiği soruyu çözmek istedi.\"", "<b>Bu cümledeki fiilimsilerin türleri sırasıyla hangisidir?</b>",
  ["sıfat-fiil, sıfat-fiil, isim-fiil", "zarf-fiil, sıfat-fiil, isim-fiil", "sıfat-fiil, isim-fiil, zarf-fiil", "isim-fiil, sıfat-fiil, sıfat-fiil"], "kaldıran, gösterdiği, çözmek.",
  {"B": "Kaldıran sıfat.", "C": "Değil.", "D": "Değil."}, "K13 sıralı tür"))
S.append(t("O", ["fiilimsi değil"], "<b>Aşağıdaki cümlelerin hangisinde kalın yazılmış sözcük fiilimsi <u>değildir</u>?</b>",
  ["Annem bana yeni bir <b>dondurma</b> aldı.", "Kitap <b>okumak</b> en sevdiğim etkinliktir.", "<b>Gülerek</b> içeri girdi.", "<b>Gelen</b> misafirleri karşıladık."], "Kalıcı ad.",
  {"B": "İsim-fiil.", "C": "Zarf-fiil.", "D": "Sıfat-fiil."}, "K14 kalıcı isim tuzağı"))
S.append(t("Z", ["yüklem tuzağı"], "\"Okumak, insanı geliştirir. Babam her akşam okumaktadır.\"\n\n<b>\"okumak\" sözcüğüyle ilgili hangisi doğrudur?</b>",
  ["Birinci cümlede isim-fiil, ikincide çekimli fiilin parçasıdır.", "İki cümlede de isim-fiildir.", "İki cümlede de çekimli fiildir.", "Birincide sıfat-fiil, ikincide zarf-fiildir."], "-makta.",
  {"B": "İkinci çekimli.", "C": "Birinci isim.", "D": "Değil."}, "K15 çekimli fiilden ayırma"))
S.append(t("K", ["dönüştürme"], "\"Yorulduğu için Ece dinlendi.\"\n\n<b>Bu cümle anlam korunarak zarf-fiille nasıl yazılır?</b>",
  ["Ece yorulunca dinlendi.", "Yorulan Ece dinlendi.", "Ece'nin yorulması dinlendirdi.", "Ece dinlenmek istedi."], "-ınca.",
  {"B": "Sıfat-fiil.", "C": "İsim-fiil.", "D": "Anlam değişir."}, "K16 dönüştürme"))
S.append(t("O", ["işlev"], "<b>Fiilimsilerin cümleye kattığı işlevle ilgili hangisi <u>yanlıştır</u>?</b>",
  ["Fiilimsiler cümlede her zaman yüklem olur.", "Sıfat-fiiller varlıkları niteleyerek anlatımı ayrıntılandırır.", "Zarf-fiiller eylemin zamanını ya da durumunu bildirir.", "İsim-fiiller eylemi bir varlık adı gibi kullanmayı sağlar."], "Yüklem olmaz.",
  {"B": "Doğru.", "C": "Doğru.", "D": "Doğru."}, "K17 olumsuz işlev"))
S.append(t("Z", ["kısaltma"], "\"Bir kitap okudum. Kitap beni çok etkiledi.\"\n\n<b>Bu iki cümle bir sıfat-fiil kullanılarak tek cümlede nasıl birleştirilir?</b>",
  ["Okuduğum kitap beni çok etkiledi.", "Kitap okumak beni çok etkiledi.", "Kitabı okuyunca çok etkilendim.", "Kitap okudum ve etkilendim."], "-duğu.",
  {"B": "İsim-fiil.", "C": "Zarf-fiil.", "D": "Bağlaç."}, "K18 birleştirme"))
S.append(t("K", ["tür eşleme"], "\"(1) Sabah erkenden kalkmak zor gelir. (2) Kalkınca pencereyi açarım. (3) Esen rüzgâr yüzümü okşar.\"\n\n<b>Numaralı cümlelerdeki fiilimsiler sırasıyla hangi türdendir?</b>",
  ["isim-fiil – zarf-fiil – sıfat-fiil", "sıfat-fiil – zarf-fiil – isim-fiil", "isim-fiil – sıfat-fiil – zarf-fiil", "zarf-fiil – isim-fiil – sıfat-fiil"], "kalkmak, kalkınca, esen.",
  {"B": "Değil.", "C": "2-3 ters.", "D": "Değil."}, "K19 cümle-tür eşleme"))
S.append(t("O", ["uzun şıklı"], "<b>Bir hikâye yazan öğrencinin fiilimsileri en işlevsel kullandığı plan hangisidir?</b>",
  ["Kişileri ve nesneleri ayrıntılı betimlemek için sıfat-fiillerden, olayların ne zaman ve nasıl gerçekleştiğini anlatmak için zarf-fiillerden, eylemleri bir kavram gibi ele almak için isim-fiillerden yararlanmak", "Hikâyede yalnızca çekimli fiiller kullanmak", "Her cümleyi fiilimsiyle bitirmek", "Fiilimsileri anlamına bakmadan rastgele yerleştirmek"], "İşlevsel.",
  {"B": "Yoksun.", "C": "Yanlış.", "D": "Rastgele."}, "K20 yazı planı"))
O = []
O.append(om("K", "V14", [("a", "Görseldeki dört kişi/varlığı sıfat-fiillerle niteleyen birer söz öbeği yazınız.", "Kale yapan Can, koşan köpek vb.", 8), ("b", "Bir zarf-fiil içeren cümle kurunuz.", "Uygun", 4)], "a ve b doğru: 12 puan.", "a 8; b 4."))
O.append(om("O", "V15", [("a", "Görseli anlatan bir isim-fiil, bir sıfat-fiil ve bir zarf-fiil içeren üç cümle yazınız.", "Uygun cümleler", 9), ("b", "Kullandığınız fiilimsilerin altını çiziniz.", "Doğru", 3)], "a ve b doğru: 12 puan.", "a 9; b 3."))
O.append(om("O", "V11", [("a", "Okuldan kütüphaneye giden rotayı zarf-fiillerle tek cümlede anlatınız.", "Okuldan çıkıp köprüden geçerek...", 8), ("b", "Kullandığınız zarf-fiil sayısını yazınız.", "Doğru sayı", 4)], "a ve b doğru: 12 puan.", "a 8; b 4."))
O.append(om("Z", "V09", [("a", "Her öğrencinin en çok kullandığı fiilimsi türünü yazınız.", "Ali isim-fiil, Zeynep sıfat-fiil, Emre zarf-fiil", 6), ("b", "Zeynep'in kompozisyonunun hangi yönden daha ayrıntılı olabileceğini açıklayınız.", "Betimleme/niteleme", 5)], "a ve b doğru: 11 puan.", "a 6; b 5.", tur="grafik"))
O.append(M("Z", "metin", "\"Okula ilk gidişim\" konulu kısa bir paragraf yazınız. Paragrafınızda en az ikişer isim-fiil, sıfat-fiil ve zarf-fiil kullanınız. Paragrafın altına kullandığınız fiilimsileri türlerine göre ayırarak her birinin cümlede hangi işlevi üstlendiğini yazınız.",
  [], "Ölçütlerin tamamı: 53 puan.", "Konuya uygun paragraf (13); altı fiilimsi doğru (18); işlev açıklaması (15); yazım (7).", "Metin yok.",
  puan=53, beklenen="Üç fiilimsi türünü işlevleriyle içeren paragraf.", cevap_mm=140))
bitir(8, K, MET, H, "T8_3_9", "Fiilimsiler", S, O, kok)
