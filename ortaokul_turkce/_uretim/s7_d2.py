"""7 · T.D.7.2 · Dinlemede strateji ve yöntem seçimi · Test 01 (20) + OYSS 01 (5)."""
import sys; sys.path.insert(0, "/mnt/project-files/ortaokul_turkce/_calisma/gen5")
from ortak5 import *
K = "T.D.7.2"; MET = "Dinlemede/izlemede strateji ve yöntem seçimlerini yönetebilme"
H = "1. Tema · 1-2. hafta · dinleme stratejileri"
ETIKETLI = {}
TARIF = {
 "V01": "Zeynep konferansta maddeli not alıyor.", "V02": "Can belgeseli geri sarıyor.", "V03": "Defne dinlerken soru soruyor.",
 "V04": "Elif radyo dinlerken Venn şeması dolduruyor.", "V05": "Kerem dikkat dağıtıcıları kaldırıyor.", "V06": "Ali ve Ayşe eşli dinleme.",
 "G01": "Sütun grafik: dinleme stratejisine göre ortalama hatırlanan bilgi sayısı.",
}
kok, SET, V, W = kur(7, K, TARIF, ETIKETLI)
GK = "/mnt/project-files/gorseller/turkce/7/T.D.7.2/"
bar(GK + "T7_D2_G01.png", ["Yalnız dinleme", "Not alma", "Soru sorma", "Grafik düzenleyici"], [4, 9, 7, 8], "Stratejiye göre ortalama hatırlanan bilgi sayısı", 10, "Bilgi sayısı")
R = "Görseli inceleyiniz.\n\n"
D = {k: "Görselde " + v + "\n\n" for k, v in {
"V01": "konferans salonunda kürsüde bir öğretmen konuşmaktadır. Önde masada oturan Zeynep, defterine maddeler hâlinde notlar almaktadır; defterde üç madde işareti ve bir ok vardır.",
"V02": "tablette dağ ve akarsu konulu bir belgesel açıktır. İlerleme çubuğunun üstündeki geri sarma simgesi büyütülmüştür; Can parmağıyla bu simgeyi göstermektedir, yanında açık bir defter vardır.",
"V03": "sınıfta öğretmen tahtanın önünde konu anlatmaktadır. Defne başını kaldırmış öğretmene bakmaktadır; düşünce balonunda soru işareti ve büyüteç vardır.",
"V04": "masada ses dalgaları çıkan bir radyo vardır. Elif yanındaki defterde kesişen iki daireden oluşan bir şemayı (Venn şeması) doldurmaktadır; iki dairede de birkaç nokta, ortak alanda bir yıldız vardır.",
"V05": "iki kare vardır. 1. karede Kerem televizyonda belgesel izlerken telefonu titremektedir, yan sehpada oyun açık bir tablet vardır, başının üstünde karışık çizgiler görülür. 2. karede telefon masadaki bir kutuya kapatılmış, yalnızca televizyon açıktır; Kerem dik oturmuş, dikkatini ekrana vermiştir.",
"V06": "Ali ve Ayşe masada karşılıklı oturmaktadır; tek tabletten iki kulaklıkla aynı kaydı dinlemektedirler. Sağdaki küçük karede birbirlerine dönüp konuşmaktadırlar.",
}.items()}
ILKE = "Dinleyici; amacına ve materyalin türüne göre not alma, soru sorma, geri sarma, grafik düzenleyici kullanma, dikkat dağıtıcıları kaldırma gibi strateji ve yöntemleri seçip uygular."
def q(z, kal, v, metin, kok_, o, veri, c, mantik, **k):
    return Q(z, ["görselli"] + kal, "resim", R + D[v] + metin + kok_, o, "A", ILKE, veri, "Doğru cevap A'dır.", c, beceri="dinleme stratejisi", mantik=mantik, **k, **V(v))
def gr(z, kal, metin, kok_, o, veri, c, mantik, **k):
    return Q(z, ["grafikli"] + kal, "grafik", metin + kok_, o, "A", ILKE, veri, "Doğru cevap A'dır.", c, beceri="dinleme stratejisi", mantik=mantik, **k, **V("G01"))
def t(z, kal, kok_, o, veri, c, mantik, **k):
    return Q(z, ["metin"] + kal, "metin", kok_, o, "A", ILKE, veri, "Doğru cevap A'dır.", c, beceri="dinleme stratejisi", mantik=mantik, **k)
GT = "Grafikte bir sınıftaki öğrencilerin farklı stratejilerle dinledikleri bir sunumdan sonra hatırladıkları ortalama bilgi sayısı verilmiştir.\n\n"
S = []
S.append(q("K", ["strateji adı"], "V01", "", "<b>Zeynep'in kullandığı dinleme stratejisi hangisidir?</b>",
  ["Not alarak dinleme", "Tahmin ederek dinleme", "Eşli dinleme", "Geri sararak dinleme"], "Maddeli not.", {"B": "Görselde yok.", "C": "Tek kişi.", "D": "Canlı konuşma."}, "K1 not alma"))
S.append(q("O", ["öncüllü"], "V01", "I. Zeynep, konuşmacının sözlerinin tamamını kelimesi kelimesine yazmaktadır.\nII. Zeynep, ana noktaları maddeler hâlinde kaydetmektedir.\nIII. Defterdeki ok, fikirler arasındaki ilişkiyi göstermek için kullanılmış olabilir.\n\n", "<b>Numaralanmış yargılardan hangileri görsele uygundur?</b>",
  ["II ve III", "Yalnız I", "Yalnız II", "I ve III"], "Maddeli not; ok ilişki.", {"B": "Madde var.", "C": "III de.", "D": "I yanlış."}, "K2 öncüllü not alma"))
S.append(q("K", ["yöntem"], "V02", "", "<b>Can'ın kullandığı yöntemin, dinleyerek izlemede sağladığı kolaylık hangisidir?</b>",
  ["Kaçırdığı ya da anlamadığı bölümü yeniden izleyebilmesi", "Belgeselin süresini kısaltması", "Belgeseli başkasıyla paylaşması", "Belgeselin sesini açması"], "Geri sarma.", {"B": "Kısalmaz.", "C": "İlgisiz.", "D": "İlgisiz."}, "K3 geri sarma"))
S.append(q("O", ["sınırlılık"], "V02", "", "<b>Can'ın kullandığı yöntem aşağıdaki dinleme durumlarından hangisinde kullanılamaz?</b>",
  ["Okulda yapılan canlı bir konferansı dinlerken", "Kayıtlı bir sesli kitabı dinlerken", "İnternetteki bir eğitim videosunu izlerken", "Kaydedilmiş bir radyo programını dinlerken"], "Canlı geri sarılmaz.", {"B": "Sarılır.", "C": "Sarılır.", "D": "Sarılır."}, "K4 yöntemin sınırı"))
S.append(q("K", ["soru sorma"], "V03", "", "<b>Defne'nin düşünce balonundaki simgeler hangi dinleme stratejisini göstermektedir?</b>",
  ["Dinlerken anlamadığı noktaları sorgulayıp soru oluşturma", "Konuşmacıyı taklit etme", "Dinlerken resim çizme", "Konuşmayı kayda alma"], "Soru + büyüteç.", {"B": "Yok.", "C": "Yok.", "D": "Yok."}, "K5 soru sorarak dinleme"))
S.append(q("O", ["uygun zaman"], "V03", "", "<b>Defne'nin sorusunu ne zaman sorması en uygundur?</b>",
  ["Öğretmenin söz verdiği ya da konuşmasına ara verdiği anda", "Öğretmen cümlesini tamamlamadan hemen", "Ders bittikten bir hafta sonra", "Arkadaşına fısıldayarak, ders sırasında"], "Nezaket ve akış.", {"B": "Sözü keser.", "C": "Geç.", "D": "Dikkat dağıtır."}, "K6 soru zamanlaması"))
S.append(q("K", ["grafik düzenleyici"], "V04", "", "<b>Elif'in kullandığı şemaya en uygun dinleme metni hangisidir?</b>",
  ["İki hayvanın benzer ve farklı özelliklerini anlatan bir program", "Bir olayın oluş sırasını anlatan bir masal", "Bir yemeğin tarifini adım adım anlatan program", "Tek bir şehri tanıtan bir program"], "Venn = karşılaştırma.", {"B": "Akış şeması.", "C": "Sıralama.", "D": "Karşılaştırma yok."}, "K7 Venn şeması"))
S.append(q("Z", ["yorum"], "V04", "", "<b>Şemanın ortak alanındaki yıldız, Elif'in hangi bilgiyi kaydettiğini gösterir?</b>",
  ["Karşılaştırılan iki varlığın ortak özelliğini", "Yalnız birinci varlığa ait özelliği", "Yalnız ikinci varlığa ait özelliği", "Programın yayın saatini"], "Kesişim.", {"B": "Sol daire.", "C": "Sağ daire.", "D": "İlgisiz."}, "K8 kesişim yorumu"))
S.append(q("O", ["karşılaştırma"], "V05", "", "<b>Kerem'in iki kare arasındaki davranış değişikliği hangi stratejiyi gösterir?</b>",
  ["Dikkat dağıtıcıları ortadan kaldırarak dinleme/izleme ortamını düzenleme", "İzlediklerini başkasına anlatma", "Belgeseli hızlandırarak izleme", "Not alarak izleme"], "Ortam düzenleme.", {"B": "Yok.", "C": "Yok.", "D": "Defter yok."}, "K9 ortam düzenleme"))
S.append(q("Z", ["çıkarım"], "V05", "", "<b>1. karedeki karışık çizgilerle anlatılmak istenen durum hangisidir?</b>",
  ["Aynı anda birden çok uyarana yönelen dikkatin dağılması", "Belgeselin çok sıkıcı olması", "Kerem'in uykusunun gelmesi", "Televizyonun bozuk olması"], "Çoklu uyaran.", {"B": "Neden değil.", "C": "İpucu yok.", "D": "İpucu yok."}, "K10 dikkat dağınıklığı"))
S.append(q("K", ["eşli"], "V06", "", "<b>Ali ve Ayşe'nin dinledikten sonra konuşmalarının dinlemeye katkısı nedir?</b>",
  ["Anladıklarını karşılaştırıp eksiklerini tamamlamak", "Kaydı daha hızlı bitirmek", "Kulaklıkları değiştirmek", "Kaydın sesini ayarlamak"], "Eşli dinleme.", {"B": "İlgisiz.", "C": "İlgisiz.", "D": "İlgisiz."}, "K11 eşli dinleme"))
S.append(gr("K", ["sütun"], GT, "<b>Grafiğe göre en etkili ve en az etkili stratejiler sırasıyla hangileridir?</b>",
  ["Not alma – yalnız dinleme", "Grafik düzenleyici – soru sorma", "Soru sorma – yalnız dinleme", "Not alma – soru sorma"], "9 ve 4.", {"B": "8 ve 7.", "C": "7.", "D": "Soru 7."}, "K12 grafik en çok-en az"))
S.append(gr("O", ["hesaplama"], GT, "<b>Not alarak dinleyen öğrenciler, yalnız dinleyenlerden ortalama kaç bilgi fazla hatırlamıştır?</b>",
  ["5", "4", "3", "9"], "9-4.", {"B": "Yanlış.", "C": "Yanlış.", "D": "Toplam."}, "K13 grafik fark"))
S.append(gr("Z", ["çıkarım"], GT, "<b>Grafikten çıkarılabilecek en doğru yargı hangisidir?</b>",
  ["Dinlerken etkin bir strateji kullanmak, hatırlanan bilgi miktarını artırır.", "Soru sormak, dinlemeyi olumsuz etkiler.", "Grafik düzenleyici, en etkili stratejidir.", "Strateji kullanmak hatırlamayı değiştirmez."], "Hepsi > 4.",
  {"B": "7 > 4.", "C": "Not alma 9.", "D": "Değiştirir."}, "K14 grafik genelleme"))
S.append(t("K", ["bağlam"], "\"Ecem, öğretmeninin anlattığı bir deneyin aşamalarını dinleyecek ve sonra deneyi kendisi yapacaktır.\"\n\n<b>Ecem'in kullanması gereken en uygun strateji hangisidir?</b>",
  ["Aşamaları sırasıyla numaralandırarak not almak", "Dinlerken gözlerini kapatıp hayal kurmak", "Yalnızca ilk aşamayı aklında tutmak", "Deneyin sonucunu tahmin edip dinlemeyi bırakmak"], "Sıralı not.", {"B": "Ayrıntı kaybolur.", "C": "Eksik.", "D": "Dinlemeyi bırakır."}, "K15 amaca göre strateji"))
S.append(t("O", ["eşleştirme"], "I. Bir şiir dinletisi\nII. Bir tarih belgeseli\nIII. İki ülkenin karşılaştırıldığı bir program\n\na. Olay sırası çizelgesi doldurma\nb. Venn şeması doldurma\nc. Duygu ve imgeleri zihinde canlandırma\n\n<b>Dinleme metinleriyle stratejilerin doğru eşleştirilmesi hangisidir?</b>",
  ["I-c, II-a, III-b", "I-a, II-b, III-c", "I-b, II-c, III-a", "I-c, II-b, III-a"], "Türüne göre.", {"B": "Yanlış.", "C": "Yanlış.", "D": "II-III ters."}, "K16 tür-strateji eşleme"))
S.append(t("Z", ["öncüllü"], "\"Burak, sınıfta yapılan bir sunumu dinlerken şu yöntemleri kullanmıştır:\nI. Konuşmacının vurguladığı sözcükleri not aldı.\nII. Sunum sırasında telefonundaki mesajlara baktı.\nIII. Anlamadığı yeri sunum sonunda sordu.\nIV. Dinlerken arkadaşıyla konuştu.\"\n\n<b>Burak'ın kullandığı yöntemlerden hangileri etkili dinlemeye uygundur?</b>",
  ["I ve III", "I ve II", "II ve IV", "III ve IV"], "Etkin yöntemler.", {"B": "II dağıtıcı.", "C": "İkisi de dağıtıcı.", "D": "IV dağıtıcı."}, "K17 öncüllü etkin yöntem"))
S.append(t("O", ["uzun şıklı"], "<b>Aşağıdaki öğrencilerden hangisi dinleme stratejisini amacına uygun seçmiştir?</b>",
  ["Bir röportajdan alıntı yapacak olan Ece, önemli cümleleri tırnak içinde aynen not aldı.", "Bir masalı keyif için dinleyen Ali, her cümleyi kelimesi kelimesine yazmaya çalıştı.", "Bir tarif videosunu izleyen Can, malzemeleri yazmadan yalnızca sonucu izledi ve yemeği yapmaya başladı.", "Bir haber bültenini dinleyen Defne, haberleri kendi yorumuyla değiştirerek not aldı."], "Alıntı → aynen.",
  {"B": "Keyif için gereksiz.", "C": "Malzeme gerek.", "D": "Bilgi bozulur."}, "K18 amaca uygun strateji"))
S.append(t("Z", ["öz değerlendirme"], "\"Mehmet, bir belgeseli izledikten sonra hiçbir şey hatırlamadığını fark etmiş ve bir sonraki belgesel için plan yapmıştır.\"\n\n<b>Aşağıdakilerden hangisi Mehmet'in stratejisini yönettiğini gösteren en uygun plandır?</b>",
  ["İzlemeden önce konuyla ilgili sorular yazmak, izlerken cevaplarını not almak ve sonunda özetlemek", "Belgeseli daha yüksek sesle izlemek", "Belgeseli hızlandırarak daha kısa sürede bitirmek", "Belgesel izlemeyi bırakmak"], "Önce-sırası-sonra.",
  {"B": "Etkisiz.", "C": "Anlama azalır.", "D": "Kaçınma."}, "K19 strateji planı"))
S.append(t("K", ["sıralama"], "I. Dinlediklerini özetleme\nII. Dinleme amacını belirleme\nIII. Dinlerken not alma\nIV. Konuyla ilgili ön bilgileri hatırlama\n\n<b>Dinleme sürecinin doğru sıralaması hangisidir?</b>",
  ["II – IV – III – I", "IV – III – II – I", "III – II – IV – I", "II – III – I – IV"], "Öncesi-sırası-sonrası.", {"B": "Amaç önce.", "C": "Not sırasında.", "D": "Ön bilgi önce."}, "K20 süreç sırası"))
O = []
O.append(M("K", "resim", R + D["V01"].strip(),
  [("a", "Zeynep'in kullandığı stratejiyi adlandırınız.", "Not alarak dinleme", 6),
   ("b", "Bu stratejiyi etkili kullanmak için iki öneri yazınız.", "Ana noktaları kısa yazmak, kısaltma/simge kullanmak vb.", 6)],
  "a ve b doğru: 12 puan.", "a 6; b 6.", "Yanıt yok.", **W("V01")))
O.append(M("O", "resim", R + D["V04"].strip(),
  [("a", "Elif'in kullandığı şemanın adı ve işlevi nedir?", "Venn şeması; benzerlik ve farklılıkları gösterir", 6),
   ("b", "Bu şemayla dinlenebilecek bir program konusu önerip ortak alana yazılabilecek bir bilgi örneği veriniz.", "Örn. kedi-köpek; ikisi de memeli", 6)],
  "a ve b doğru: 12 puan.", "a 6; b 6.", "Yanıt yok.", **W("V04")))
O.append(M("O", "resim", R + D["V05"].strip(),
  [("a", "1. karedeki iki dikkat dağıtıcıyı yazınız.", "Telefon, oyun açık tablet", 6),
   ("b", "Kerem'in 2. karedeki davranışının dinlemeye etkisini açıklayınız.", "Dikkat tek uyarana yönelir, anlama artar", 6)],
  "a ve b doğru: 12 puan.", "a 6; b 6.", "Yanıt yok.", **W("V05")))
O.append(M("Z", "grafik", GT + "Değerler: yalnız dinleme 4, not alma 9, soru sorma 7, grafik düzenleyici 8.",
  [("a", "En etkili iki stratejiyi ve aralarındaki farkı yazınız.", "Not alma 9, grafik düzenleyici 8; fark 1", 5),
   ("b", "Grafiğe dayanarak sınıfa bir dinleme önerisi yazınız.", "Dinlerken not almak ya da şema kullanmak", 6)],
  "a ve b doğru: 11 puan.", "a 5; b 6.", "Grafik okunamamış.", **W("G01")))
O.append(M("Z", "metin", "Okulunuzda \"Kuşların göç yolları\" konulu bir konferans düzenlenecektir; konferans kayda alınmayacak ve sonunda soru-cevap bölümü olacaktır. Bu konferansı dinlemek için bir strateji planı yazınız. Planınızda dinleme öncesinde, sırasında ve sonrasında kullanacağınız en az birer stratejiyi gerekçeleriyle açıklayınız ve konferansın kayda alınmamasının strateji seçiminizi nasıl etkilediğini belirtiniz.",
  [], "Ölçütlerin tamamı: 53 puan.", "Öncesi (12); sırası (14); sonrası (12); kayıt yokluğunun etkisi (10); düzen ve yazım (5).", "Plan yazılmamış.",
  puan=53, beklenen="Öncesi, sırası, sonrası stratejilerini gerekçelendiren ve canlı dinleme koşulunu dikkate alan plan.", cevap_mm=140))
bitir(7, K, MET, H, "T7_D2", "Dinleme Stratejileri", S, O, kok)
