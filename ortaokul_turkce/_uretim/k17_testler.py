"""T.K.5.17 · Konuşmasını zenginleştirecek biçimde söz varlığını kullanabilme · Test 01 (20) + OYSS 01 (5)."""
import sys; sys.path.insert(0, "/mnt/project-files/ortaokul_turkce/_calisma/gen5")
from ortak5 import *
K = "T.K.5.17"; MET = "Konuşmasını zenginleştirecek biçimde söz varlığını kullanabilme"
H = "1. Tema Oyun Dünyası · 1-6. hafta · söz varlığı (kalıp sözler)"
GK = "/mnt/project-files/gorseller/turkce/5/T.K.5.17/"
ETIKETLI = {}
TARIF = {
 "V01": "Oturma odasında kolu askıda/sargılı Emre sandalyede oturuyor; Ali ve Zeynep elinde meyve sepetiyle onu ziyarete gelmiş.",
 "V02": "Sokakta turuncu yelekli, baretli bir temizlik görevlisi süpürgeyle yolu süpürüyor; Can okul çantasıyla yanından geçiyor.",
 "V03": "Balonlarla süslenmiş yeni bir dükkânın kapısında önlüklü esnaf kırmızı kurdeleyi gösteriyor; Elif ve annesi önünde.",
 "V04": "Mutfakta masada boş tabaklar ve dumanı tüten tencere; Defne masada oturuyor; annesi tezgâhın yanında.",
 "V05": "Parkta Ali'nin yanında kırmızı kurdeleli yeni bir bisiklet; Emre ve dedesi Ali'ye bakıyor.",
 "V06": "Kapının önünde yaşlı bir nine el sallayarak ayrılıyor; kapıda Zeynep ve annesi onu uğurluyor.",
 "G01": "Sütun grafik: 5-E sınıfında bir haftada en çok kullanılan kalıp sözler: Kolay gelsin 9, Geçmiş olsun 7, Afiyet olsun 5, Hayırlı olsun 3.",
}
kok, SET, V, W = kur(5, K, TARIF, ETIKETLI)
bar(GK + "T5_K17_G01.png", ["Kolay gelsin", "Geçmiş olsun", "Afiyet olsun", "Hayırlı olsun"], [9, 7, 5, 3], "Bir haftada en çok kullanılan kalıp sözler", 10, "Öğrenci sayısı")
R = "Resmi inceleyiniz.\n\n"
G1 = "5-E sınıfındaki 24 öğrenciye bir hafta boyunca en çok kullandıkları kalıp söz soruldu; her öğrenci bir söz belirtti. Sonuçlar grafikte verilmiştir."
S = []
S.append(Q("K", ["görselli", "metin", "kalıp söz"], "resim", R + "Ali ve Zeynep, kolu sargılı arkadaşları Emre'yi ziyarete geldi.\n\n<b>Ali'nin içeri girince Emre'ye söylemesi en uygun söz hangisidir?</b>",
  ["\"Geçmiş olsun Emre, nasılsın?\"", "\"Hayırlı olsun Emre!\"", "\"Kolay gelsin Emre!\"", "\"Afiyet olsun Emre!\""], "A", "Kalıp sözler belli durumlarda kullanılır; hasta ya da yaralıya \"Geçmiş olsun\" denir.", "Emre'nin kolu sargılıdır.", "Doğru cevap A'dır.",
  {"B": "Karıştırılan kavram: yeni bir şey için söylenir.", "C": "Karıştırılan kavram: çalışan birine söylenir.", "D": "Karıştırılan kavram: yemek yiyene söylenir."}, beceri="duruma uygun söz", mantik="K2 belirleme", **V("V01")))
S.append(Q("O", ["görselli", "metin", "karşılık"], "resim", R + "Ali, Emre'ye \"Geçmiş olsun!\" dedi.\n\n<b>Emre'nin vereceği en uygun karşılık hangisidir?</b>",
  ["\"Sağ ol, ziyaretinize çok sevindim.\"", "\"Size de kolay gelsin.\"", "\"Güle güle kullanın.\"", "\"Elinize sağlık, çok lezzetliydi.\""], "A", "Kalıp sözlerin de kalıplaşmış karşılıkları vardır.", "\"Geçmiş olsun\" sözüne \"Sağ ol\" diye karşılık verilir.", "Doğru cevap A'dır.",
  {"B": "Karıştırılan kavram: başka bir kalıbın karşılığıdır.", "C": "Karıştırılan kavram: yeni eşya alana söylenir.", "D": "Karıştırılan kavram: yemek yapana söylenir."}, beceri="kalıp söze karşılık", mantik="K7 uygulama", **V("V01")))
S.append(Q("K", ["görselli", "metin", "çalışana söz"], "resim", R + "<b>Can'ın temizlik görevlisinin yanından geçerken söylemesi en uygun söz hangisidir?</b>",
  ["\"Kolay gelsin amca!\"", "\"Geçmiş olsun amca!\"", "\"Güle güle kullan amca!\"", "\"Afiyet olsun amca!\""], "A", "Çalışan birine \"Kolay gelsin\" denir.", "Görevli yolu süpürmektedir.", "Doğru cevap A'dır.",
  {"B": "Karıştırılan kavram: hasta için söylenir.", "C": "Karıştırılan kavram: yeni eşya için söylenir.", "D": "Karıştırılan kavram: yemek için söylenir."}, beceri="duruma uygun söz", mantik="K4c görsel ipucu", **V("V02")))
S.append(Q("O", ["görselli", "metin", "etki"], "resim", R + "Can görevliye \"Kolay gelsin!\" dedi.\n\n<b>Can'ın bu sözü kullanmasının konuşmaya en önemli katkısı hangisidir?</b>",
  ["Karşısındakinin emeğine saygı gösterip iletişimi sıcak ve nazik kılması", "Görevlinin işini daha çabuk bitirmesini sağlaması", "Can'ın okula geç kalmasını önlemesi", "Görevliye bir bilgi vermesi"], "A", "Kalıp sözler, konuşmayı nazik ve sıcak kılarak söz varlığını zenginleştirir.", "\"Kolay gelsin\" emeğe saygı bildirir.", "Doğru cevap A'dır.",
  {"B": "Doğru ama ilgisiz: işin hızını değiştirmez.", "C": "Doğru ama ilgisiz: ilgisi yoktur.", "D": "Karıştırılan kavram: bilgi değil, iyi dilektir."}, beceri="kalıp sözün işlevi", mantik="K6 neden", **V("V02")))
S.append(Q("Z", ["görselli", "metin", "olumsuz"], "resim", R + "Elif ve annesi, komşuları esnafın yeni açtığı dükkânın önündeler.\n\n<b>Elif'in annesinin esnafa söylediği sözlerden hangisi duruma <u>uygun değildir</u>?</b>",
  ["\"Geçmiş olsun, umarım çabuk iyileşirsiniz.\"", "\"Hayırlı olsun komşu, bol kazançlar dilerim.\"", "\"Dükkânınız çok güzel olmuş, işleriniz rast gitsin.\"", "\"Yeni işinizde başarılar dilerim.\""], "A", "Yeni açılan bir iş yeri için \"Hayırlı olsun\" gibi iyi dilekler söylenir.", "Esnaf hasta değildir; dükkânını açmaktadır.", "Doğru cevap A'dır.",
  {"B": "Ters ilişki: uygundur.", "C": "Ters ilişki: uygundur.", "D": "Ters ilişki: uygundur."}, beceri="uygunsuz söz", mantik="K3 olumsuz", **V("V03")))
S.append(Q("O", ["görselli", "metin", "ipucu"], "resim", R + "<b>Resimdeki hangi ayrıntı, \"Hayırlı olsun\" sözünün kullanılacağını en açık biçimde gösterir?</b>",
  ["Balonlar ve kesilmeyi bekleyen kurdele", "Esnafın giydiği önlük", "Elif'in sarı kazağı", "Dükkânın penceresi"], "A", "Açılış işaretleri yeni başlangıcı gösterir.", "Balon ve kurdele dükkânın yeni açıldığını gösterir.", "Doğru cevap A'dır.",
  {"B": "Eksik adım: yeni açılışı göstermez.", "C": "Doğru ama ilgisiz: ilgisi yoktur.", "D": "Eksik adım: yeni açılışı göstermez."}, beceri="görsel ipucu", mantik="K4b ipucu", **V("V03")))
S.append(Q("K", ["görselli", "metin", "sıra"], "resim", R + "Defne'nin annesi yemeği tabaklara koydu ve \"Afiyet olsun!\" dedi.\n\n<b>Defne'nin yemekten sonra annesine söylemesi en uygun söz hangisidir?</b>",
  ["\"Elinize sağlık anneciğim, çok lezzetliydi.\"", "\"Geçmiş olsun anneciğim.\"", "\"Hayırlı olsun anneciğim.\"", "\"Güle güle anneciğim.\""], "A", "Yemeği hazırlayana \"Elinize sağlık\" denir.", "Anne yemeği hazırlamıştır.", "Doğru cevap A'dır.",
  {"B": "Karıştırılan kavram: hasta için söylenir.", "C": "Karıştırılan kavram: yeni bir şey için söylenir.", "D": "Karıştırılan kavram: uğurlarken söylenir."}, beceri="yemekle ilgili söz", mantik="K13 içerik üretme", **V("V04")))
S.append(Q("O", ["görselli", "metin", "zenginleştirme"], "resim", R + "<b>Defne'nin yemekten sonra söylediği cümlelerden hangisi söz varlığını en zengin biçimde kullanmaktadır?</b>",
  ["\"Elinize sağlık anneciğim; mis gibi kokan bu çorba içimi ısıttı.\"", "\"Yemek iyiydi.\"", "\"Doydum.\"", "\"Tamam, bitti.\""], "A", "Kalıp sözler ve canlı sözcükler konuşmayı zenginleştirir.", "A, kalıp söz, duyuya dayalı ifade ve duygu içerir.", "Doğru cevap A'dır.",
  {"B": "Eksik adım: sözcük çeşitliliği yoktur.", "C": "Eksik adım: nezaket sözü yoktur.", "D": "Eksik adım: nezaket sözü yoktur."}, beceri="zengin ifade", mantik="K5 cümle seçimi", **V("V04")))
S.append(Q("K", ["görselli", "metin", "yeni eşya"], "resim", R + "Ali'nin yeni bisikleti kurdeleyle süslenmiş.\n\n<b>Emre'nin Ali'ye söylemesi en uygun söz hangisidir?</b>",
  ["\"Güle güle kullan Ali!\"", "\"Kolay gelsin Ali!\"", "\"Geçmiş olsun Ali!\"", "\"Afiyet olsun Ali!\""], "A", "Yeni alınan eşya için \"Güle güle kullan\" denir.", "Kurdele bisikletin yeni olduğunu gösterir.", "Doğru cevap A'dır.",
  {"B": "Karıştırılan kavram: çalışana söylenir.", "C": "Karıştırılan kavram: hasta için söylenir.", "D": "Karıştırılan kavram: yemek için söylenir."}, beceri="yeni eşya sözü", mantik="K11 kavram", **V("V05")))
S.append(Q("Z", ["görselli", "metin", "ayrılık"], "resim", R + "Nine kapıdan çıkarken el sallayıp \"Hoşça kalın!\" diyor.\n\n<b>Zeynep'in vereceği en uygun karşılık hangisidir?</b>",
  ["\"Güle güle ninem, yine bekleriz!\"", "\"Hoş geldin ninem!\"", "\"Kolay gelsin ninem!\"", "\"Afiyet olsun ninem!\""], "A", "\"Hoşça kal\" diyen kişiye \"Güle güle\" diye karşılık verilir.", "Nine ayrılmaktadır.", "Doğru cevap A'dır.",
  {"B": "Ters ilişki: gelen kişiye söylenir.", "C": "Karıştırılan kavram: çalışana söylenir.", "D": "Karıştırılan kavram: yemek için söylenir."}, beceri="uğurlama sözü", mantik="K8 karşılık", **V("V06")))
S.append(Q("K", ["grafikli", "metin", "veri"], "grafik", G1 + "\n\n<b>Grafiğe göre en çok kullanılan kalıp söz hangisidir?</b>",
  ["Kolay gelsin", "Geçmiş olsun", "Afiyet olsun", "Hayırlı olsun"], "A", "En uzun sütun en çok değeri gösterir.", "Kolay gelsin 9 ile en uzundur.", "Doğru cevap A'dır.",
  {"B": "Grafik okuma hatası: 7'dir.", "C": "Grafik okuma hatası: 5'tir.", "D": "Ters ilişki: en az kullanılandır."}, beceri="grafik okuma", mantik="K12 grafik", **V("G01")))
S.append(Q("O", ["grafikli", "metin", "hesap"], "grafik", G1 + "\n\n<b>Geçmiş olsun ve Afiyet olsun sözlerini belirten öğrenci sayısı toplam kaçtır?</b>",
  ["12", "10", "14", "16"], "A", "İlgili sütunlar toplanır.", "7 + 5 = 12", "Doğru cevap A'dır.",
  {"B": "Karıştırılan kavram: geçmiş olsun ve hayırlı olsun toplamıdır.", "C": "Karıştırılan kavram: kolay gelsin ve afiyet olsun toplamıdır.", "D": "Karıştırılan kavram: kolay gelsin ve geçmiş olsun toplamıdır."}, beceri="grafik hesap", mantik="K15 hesap", **V("G01")))
S.append(Q("Z", ["grafikli", "metin", "öncüllü"], "grafik", G1 + "\n\nI. Kolay gelsin diyenler, Hayırlı olsun diyenlerin üç katıdır.\nII. Geçmiş olsun diyenler, Afiyet olsun diyenlerden 2 kişi fazladır.\nIII. Öğrencilerin yarısından fazlası Kolay gelsin demiştir.\n\n<b>Hangileri grafikle desteklenir?</b>",
  ["I ve II", "Yalnız I", "II ve III", "I, II ve III"], "A", "Yargılar grafik değerleriyle sınanır.", "9 = 3 × 3 (I doğru). 7 - 5 = 2 (II doğru). 24'ün yarısı 12; 9 < 12 (III yanlış).", "Doğru olanlar I ve II'dir.",
  {"B": "Eksik adım: II de doğrudur.", "C": "Aşırı genelleme: III yanlıştır.", "D": "Aşırı genelleme: III yanlıştır."}, beceri="grafik yorumu", mantik="K1 öncüllü", sabit_sira=True, **V("G01")))
S.append(Q("Z", ["metin", "bağlam", "uzun şıklı"], "metin", "Bayramda büyükannesini ziyarete giden Arda, kapıda büyükannesiyle karşılaşıyor, içeride ikram edilen tatlıyı yiyor ve akşam evden ayrılıyor.\n\n<b>Arda'nın bu ziyaret boyunca kalıp sözleri sırasıyla en uygun biçimde kullandığı seçenek hangisidir?</b>",
  ["Kapıda \"İyi bayramlar büyükanneciğim\" demek, tatlıdan sonra \"Elinize sağlık\" demek, ayrılırken \"Hoşça kalın\" demek", "Kapıda \"Güle güle\" demek, tatlıdan sonra \"Geçmiş olsun\" demek, ayrılırken \"Hoş geldiniz\" demek", "Kapıda \"Kolay gelsin\" demek, tatlıdan sonra \"Hayırlı olsun\" demek, ayrılırken \"Afiyet olsun\" demek", "Hiçbir kalıp söz kullanmadan içeri girmek, tatlıyı yiyip sessizce evden ayrılmak"], "A", "Kalıp sözler durumun sırasına ve amacına uygun kullanılır.", "A'da kutlama, teşekkür ve vedalaşma sözleri yerindedir.", "Doğru cevap A'dır.",
  {"B": "Ters ilişki: sözler yer değiştirmiştir.", "C": "Karıştırılan kavram: sözler duruma uymaz.", "D": "Eksik adım: nezaket sözleri yoktur."}, beceri="sıralı durumlar", mantik="K5b gerekçe"))
S.append(Q("O", ["metin", "olumsuz", "yanlış seçim"], "metin", "Dört öğrenci kalıp sözleri şu durumlarda kullandı:\n\nEge: Sınav kazanan ablasına \"Tebrik ederim, gözün aydın!\" dedi.\nNil: Hastaneden çıkan dedesine \"Geçmiş olsun dedeciğim.\" dedi.\nBerk: Bahçede çalışan bahçıvana \"Afiyet olsun!\" dedi.\nAda: Yeni ayakkabı alan arkadaşına \"Güle güle giy!\" dedi.\n\n<b>Hangi öğrenci kalıp sözü duruma <u>uygun olmayan</u> biçimde kullanmıştır?</b>",
  ["Berk", "Ege", "Nil", "Ada"], "A", "Çalışana \"Kolay gelsin\" denir.", "Berk, çalışana yemekle ilgili söz söylemiştir.", "Doğru cevap A'dır.",
  {"B": "Ters ilişki: uygundur.", "C": "Ters ilişki: uygundur.", "D": "Ters ilişki: uygundur."}, beceri="yanlış kullanım", mantik="K3b yanlış seçim", baglam=False))
S.append(Q("Z", ["metin", "eşleştirme", "söz-durum"], "metin", "I. \"Başınız sağ olsun.\"\nII. \"Yolun açık olsun.\"\nIII. \"Gözün aydın.\"\n\n<b>Kalıp sözler ile kullanıldıkları durumların doğru eşleştirilmesi hangisidir?</b>",
  ["I: bir yakınını kaybedene · II: yolculuğa çıkana · III: sevindirici bir haber alana", "I: yolculuğa çıkana · II: bir yakınını kaybedene · III: sevindirici bir haber alana", "I: bir yakınını kaybedene · II: sevindirici bir haber alana · III: yolculuğa çıkana", "I: sevindirici bir haber alana · II: yolculuğa çıkana · III: bir yakınını kaybedene"], "A", "Her kalıp söz belli bir durum için kullanılır.", "Başsağlığı, yolculuk dileği ve müjde sözleri eşleşir.", "Doğru cevap A'dır.",
  {"B": "Karıştırılan kavram: I ile II karışmıştır.", "C": "Karıştırılan kavram: II ile III karışmıştır.", "D": "Karıştırılan kavram: I ile III karışmıştır."}, beceri="söz-durum eşleştirme", mantik="Tip3k eşleştirme", sabit_sira=True, baglam=False))
S.append(Q("K", ["metin", "düzeltme", "yanlış düşünce"], "metin", "Kerem şöyle diyor: \"Kalıp sözler gereksizdir; konuşurken yalnızca bilgi vermek yeterlidir.\"\n\n<b>Kerem'in düşüncesi hangi biçimde düzeltilirse doğru olur?</b>",
  ["\"Kalıp sözler konuşmamı nazik ve sıcak kılar, söz varlığımı zenginleştirir.\"", "\"Kalıp sözleri her durumda aynı biçimde kullanırım.\"", "\"Kalıp sözleri yalnızca yazarken kullanırım.\"", "\"Kalıp sözlerin anlamını bilmesem de kullanırım.\""], "A", "Kalıp sözler toplumsal ilişkileri güçlendirir.", "A, kalıp sözlerin işlevini doğru açıklar.", "Doğru cevap A'dır.",
  {"B": "Aşırı genelleme: durum farkı gözetilmelidir.", "C": "Karıştırılan kavram: konuşmada da kullanılır.", "D": "Ters ilişki: anlam bilinmelidir."}, beceri="yanlış düşünceyi düzeltme", mantik="Tip3d düzeltme", baglam=False))
S.append(Q("O", ["metin", "öncüllü", "kural"], "metin", "I. Kalıp sözler, toplumda belli durumlarda kullanılan ve sözcükleri değiştirilmeyen sözlerdir.\nII. Kalıp sözlerin bazılarına kalıplaşmış karşılıklar verilir.\nIII. Kalıp sözler her durumda birbirinin yerine kullanılabilir.\n\n<b>Hangileri doğrudur?</b>",
  ["I ve II", "Yalnız I", "I ve III", "II ve III"], "A", "Her kalıp söz kendi durumuna özgüdür.", "I ve II doğrudur; III yanlıştır.", "Doğru olanlar I ve II'dir.",
  {"B": "Eksik adım: II de doğrudur.", "C": "Karıştırılan kavram: III yanlıştır.", "D": "Karıştırılan kavram: III yanlıştır."}, beceri="kalıp söz bilgisi", mantik="K1b öncüllü", sabit_sira=True, baglam=False))
S.append(Q("O", ["metin", "boşluk", "deyim"], "metin", "Ece, sınıf başkanlığı seçimini kazanan arkadaşına şöyle dedi: \"Seçimi kazandığını duyunca ---- ; çok sevindim, tebrik ederim!\"\n\n<b>Boş bırakılan yere hangi söz gelirse konuşma en çok zenginleşir?</b>",
  ["ağzım kulaklarıma vardı", "ağzım açık kaldı", "burnum sürtüldü", "elim ayağım buz kesti"], "A", "Deyimler, duyguları canlı biçimde anlatarak konuşmayı zenginleştirir.", "\"Ağzı kulaklarına varmak\" çok sevinmek demektir.", "Doğru cevap A'dır.",
  {"B": "Karıştırılan kavram: şaşırmak demektir.", "C": "Ters ilişki: zorluk çekmek demektir.", "D": "Ters ilişki: korkmak demektir."}, beceri="deyimle zenginleştirme", mantik="K9 boşluk doldurma", baglam=False))
S.append(Q("K", ["metin", "ayırt etme", "zenginlik"], "metin", "<b>Aşağıdaki cümlelerin hangisinde söz varlığı konuşmayı zenginleştirecek biçimde kullanılmıştır?</b>",
  ["\"Maçı kazanınca sevinçten havalara uçtuk; hocamız da 'Emeğinize sağlık çocuklar!' dedi.\"", "\"Maçı kazandık. Sevindik. Hoca bir şey dedi.\"", "\"Maç oldu, kazandık, bitti.\"", "\"Maç güzeldi, güzel oynadık, güzel bitti.\""], "A", "Deyim ve kalıp sözler anlatımı canlandırır.", "A'da \"havalara uçmak\" deyimi ve \"Emeğinize sağlık\" kalıp sözü vardır.", "Doğru cevap A'dır.",
  {"B": "Eksik adım: söz çeşitliliği yoktur.", "C": "Eksik adım: söz çeşitliliği yoktur.", "D": "Eksik adım: aynı sözcük tekrarlanmıştır."}, beceri="zengin anlatımı ayırt etme", mantik="K10 ayırt etme", baglam=False))
O = []
O.append(M("K", "resim", R + "Resimde Ali ve Zeynep, kolu sargılı Emre'yi meyve sepetiyle ziyaret ediyor.",
  [("a", "Ziyaretçilerin söylemesi gereken kalıp sözü ve Emre'nin vereceği karşılığı yazınız.", "Geçmiş olsun · Sağ olun / Sağ ol", 6),
   ("b", "Ali'nin, ziyaret sonunda ayrılırken söyleyebileceği, kalıp söz içeren bir cümle yazınız.", "Örnek: Hoşça kal Emre, tekrar geçmiş olsun; çabuk iyileş.", 6)],
  "a ve b doğru: 12 puan.", "a'da söz 3, karşılık 3; b 6 puan.", "Kalıp söz belirlenememiş.", **W("V01")))
O.append(M("O", "resim", R + "Resimde Elif ve annesi, balonlarla süslenmiş yeni dükkânın önünde esnafla konuşuyor.",
  [("a", "Elif'in annesinin esnafa söylemesi gereken kalıp sözü yazınız ve neden bu sözün seçildiğini açıklayınız.", "Hayırlı olsun; dükkân yeni açılmıştır, yeni başlangıçlar için iyi dilek bildirir.", 6),
   ("b", "Esnafın bu söze vereceği uygun bir karşılık yazınız.", "Örnek: Sağ olun, teşekkür ederim; sizi de bekleriz.", 6)],
  "a ve b doğru: 12 puan.", "a'da söz 3, gerekçe 3; b 6 puan.", "Kalıp söz belirlenememiş.", **W("V03")))
O.append(M("O", "grafik", G1,
  [("a", "En çok ve en az kullanılan kalıp sözleri sayılarıyla yazınız.", "En çok: Kolay gelsin (9) · En az: Hayırlı olsun (3)", 6),
   ("b", "\"Hayırlı olsun\" sözünün kullanılabileceği iki farklı durum yazınız.", "Yeni dükkân/iş yeri açılınca; yeni eve taşınınca; yeni araba alınınca (herhangi ikisi)", 6)],
  "a ve b doğru: 12 puan.", "a'da her bilgi 3; b'de her durum 3 puan.", "Grafik okunamamış.", **W("G01")))
O.append(M("Z", "resim", R + "Resimde Defne masada oturuyor; annesi tencereden yemek koymaya hazırlanıyor.",
  [("a", "Annenin yemek koyarken söyleyebileceği kalıp sözü ve Defne'nin yemekten sonra söylemesi gereken sözü yazınız.", "Anne: Afiyet olsun · Defne: Elinize sağlık", 5),
   ("b", "Defne'nin yemekten sonra söyleyeceği, kalıp söz ve bir deyim içeren bir cümle yazınız.", "Örnek: Elinize sağlık anneciğim, yemek o kadar güzeldi ki parmaklarımı yedim.", 6)],
  "a ve b doğru: 11 puan.", "a'da her söz 2,5; b'de kalıp söz 3, deyim 3 puan.", "Kalıp söz belirlenememiş.", **W("V04")))
O.append(M("Z", "metin", "Okulunuzun bahçesinde düzenlenen bir oyun şenliğinde bir gün geçirdiğinizi düşününüz. Bu günü sınıf arkadaşlarınıza anlatacağınız bir konuşma metni yazınız. Metniniz en az 8 cümleden oluşsun. Konuşmanızda en az üç farklı kalıp sözü (örneğin Kolay gelsin, Geçmiş olsun, Elinize sağlık, Güle güle) yerinde kullanınız; en az iki deyim kullanınız. Kullandığınız kalıp sözlerin hangi durumda söylendiği konuşmanızdan anlaşılsın. Konuşmanızı giriş, gelişme ve sonuç düzeninde yazınız.",
  [], "Ölçütlerin tamamı: 53 puan.", "Üç kalıp söz yerinde 18; durumun anlaşılması 9; iki deyim 10; giriş-gelişme-sonuç düzeni 8; en az 8 cümle 4; yazım-noktalama 4.", "Yazı yazılmamış.",
  puan=53, beklenen="Oyun şenliği gününü anlatan; en az üç kalıp sözü durumuyla birlikte yerinde, en az iki deyimi anlamına uygun kullanan, giriş-gelişme-sonuç düzeninde en az 8 cümlelik konuşma metni.", cevap_mm=130))
bitir(5, K, MET, H, "T5_K17", "Söz Varlığını Kullanma", S, O, kok)
