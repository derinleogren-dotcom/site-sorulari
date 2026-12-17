"""6 · T.K.6.4 · Konuşmasında ön bilgilerinden yararlanabilme · Test 01 (20) + OYSS 01 (5)."""
import sys; sys.path.insert(0, "/mnt/project-files/ortaokul_turkce/_calisma/gen5")
from ortak5 import *
K = "T.K.6.4"; MET = "Konuşmasında ön bilgilerinden yararlanabilme"
H = "2. Tema Millî Kültürümüz · 7-12. hafta · konuşmada ön bilgiden yararlanma"
ETIKETLI = {"V03": None}
TARIF = {
 "V01": "Sınıfta konuşan Can; düşünce balonunda bir anıtın önünde kendisi ve babası; tahtanın yanında takvim yaprağı ve Türk bayrağı; dinleyen arkadaşları.",
 "V02": "Bağlantı haritası: ortada bayrak; sol üstte kitap, sağ üstte dede, sol altta tablet ekranı, sağ altta top (müze); dördünden ortaya oklar; altta mikrofon.",
 "V03": "İki numaralı panel: 1'de Emre kürsüde, üstünde soru işaretleri; 2'de Elif masada albüm ve açık kitaplarla hazırlanıyor.",
 "V04": "Çift sütun grafik: ön bilgisini not edenler akıcılık 4,5 içerik 4,2; not etmeyenler akıcılık 3,1 içerik 2,8 (5 üzerinden).",
 "V05": "Zeynep üç sütunlu tabloyu gösteriyor: ampul sütununda 4 dolu satır, soru işareti sütununda 2 satır, tik sütunu boş.",
}
kok, SET, V, W = kur(6, K, TARIF, ETIKETLI)
R = "Görseli inceleyiniz.\n\n"
CN = "Sınıfta \"Zafer Bayramı\" konusunda sohbet edilmektedir. Can söz almış, konuşmaktadır. Can'ın düşünce balonunda geçen yaz babasıyla birlikte gezdikleri bir zafer anıtı vardır. Tahtanın yanında 30 Ağustos'u gösteren bir takvim yaprağı ve Türk bayrağı asılıdır; arkadaşları Can'ı dinlemektedir.\n\n"
BH = "Görselde Defne'nin \"Kurtuluş Savaşı\" konulu konuşmasına hazırlanırken çizdiği bağlantı haritası vardır. Ortada bayrak simgesi bulunur. Çevresinde Defne'nin bilgilerini aldığı dört kaynak vardır: sol üstte ders kitabı, sağ üstte dedesi (dedesinin anlattıkları), sol altta tablet ekranı (izlediği belgesel), sağ altta eski bir top (gezdiği askerî müze). Dört kaynaktan oklar ortadaki konuya, oradan da alttaki mikrofona uzanmaktadır.\n\n"
HZ = "Görselde iki öğrencinin \"Geleneksel çocuk oyunları\" konulu konuşmaya hazırlığı verilmiştir. 1. panelde Emre hiç hazırlık yapmadan kürsüye çıkmış, başının üstünde soru işaretleri belirmiştir. 2. panelde Elif konuşmasından önce masasında aile fotoğraf albümüne ve açık kitaplara bakarak notlar almaktadır.\n\n"
G1 = "Grafikte, konuşma yapmadan önce konuyla ilgili bildiklerini not eden ve etmeyen öğrencilerin konuşmalarının akıcılık ve içerik bakımından aldığı ortalama puanlar (5 üzerinden) verilmiştir."
BM = "Görselde Zeynep'in \"Türk kahvesi kültürü\" konulu konuşmasına hazırlanırken doldurduğu üç sütunlu tablo vardır. Ampul simgeli \"Biliyorum\" sütununa 4 satır, soru işareti simgeli \"Merak ediyorum\" sütununa 2 satır yazmıştır. Tik simgeli \"Öğrendim\" sütunu henüz boştur.\n\n"
S = []
S.append(Q("K", ["görselli", "deneyim", "ön bilgi"], "resim", R + CN + "<b>Can'ın konuşmasında kullandığı ön bilgi kaynağı hangisidir?</b>",
  ["Kendi yaşadığı bir gezi deneyimi", "Sınıfta okunan bir kitap", "Öğretmeninin verdiği ödev", "İnternetten bulduğu bir haber"], "A", "Ön bilgi; deneyim, okuma, izleme gibi kaynaklardan gelir.", "Düşünce balonunda babasıyla anıt gezisi vardır.", "Doğru cevap A'dır.",
  {"B": "Doğru ama ilgisiz: görselde yoktur.", "C": "Doğru ama ilgisiz: görselde yoktur.", "D": "Doğru ama ilgisiz: görselde yoktur."}, beceri="ön bilgi kaynağı", mantik="K4 kaynak", **V("V01")))
S.append(Q("O", ["görselli", "deneyim", "katkı"], "resim", R + CN + "<b>Can'ın gezi anısını konuşmasına katmasının en önemli katkısı nedir?</b>",
  ["Konuşmasını kişisel ve somut bir örnekle zenginleştirerek dinleyicilerin ilgisini çekmek", "Konuşmasını konudan uzaklaştırmak", "Konuşmasının süresini kısaltmak", "Arkadaşlarının konuşmasını engellemek"], "A", "Deneyimler konuşmayı canlı ve inandırıcı kılar.", "Gerçek anı, konuyu somutlaştırır.", "Doğru cevap A'dır.",
  {"B": "Ters ilişki: konuyla ilgilidir.", "C": "Doğru ama ilgisiz: süreyle ilgisizdir.", "D": "Ters ilişki: sohbet sürmektedir."}, beceri="ön bilginin katkısı", mantik="K6 katkı", **V("V01")))
S.append(Q("Z", ["görselli", "deneyim", "cümle"], "resim", R + CN + "<b>Can'ın ön bilgisinden yararlanarak kurduğu cümle hangisi olabilir?</b>",
  ["\"Geçen yaz babamla zafer anıtını gezdiğimde, askerlerimizin ne büyük fedakârlık yaptığını orada daha iyi anladım.\"", "\"Bence en güzel mevsim yazdır.\"", "\"Tahtadaki bayrak biraz yamuk asılmış.\"", "\"Benim en sevdiğim ders beden eğitimidir.\""], "A", "Ön bilgi konuyla ilişkilendirilerek kullanılır.", "Anı ile Zafer Bayramı bağlanmıştır.", "Doğru cevap A'dır.",
  {"B": "Doğru ama ilgisiz: konu dışıdır.", "C": "Doğru ama ilgisiz: konu dışıdır.", "D": "Doğru ama ilgisiz: konu dışıdır."}, beceri="ön bilgiyi konuya bağlama", mantik="K7 uygulama", **V("V01")))
S.append(Q("K", ["görselli", "bağlantı haritası", "eşleştirme"], "resim", R + BH + "I. \"Dedem, kendi dedesinin cepheden yazdığı mektupları anlatırdı.\"\nII. \"Müzede gördüğüm toplar savaşın ne kadar zor geçtiğini gösteriyordu.\"\nIII. \"İzlediğim belgeselde Sakarya Savaşı'nın haritası vardı.\"\n\n<b>Cümleler, Defne'nin haritasındaki kaynaklarla doğru eşleştirildiğinde hangisi elde edilir?</b>",
  ["I-sağ üst, II-sağ alt, III-sol alt", "I-sol üst, II-sağ alt, III-sol alt", "I-sağ üst, II-sol alt, III-sağ alt", "I-sol alt, II-sağ üst, III-sol üst"], "A", "Her bilgi kaynağıyla ilişkilendirilir.", "Dede sağ üst, top sağ alt, tablet sol alttadır.", "Doğru cevap A'dır.",
  {"B": "Karıştırılan kavram: sol üst kitaptır.", "C": "Karıştırılan kavram: II ve III karışmıştır.", "D": "Karıştırılan kavram: hepsi karışmıştır."}, beceri="kaynak eşleştirme", mantik="Tip2 eşleştirme", sabit_sira=True, **V("V02")))
S.append(Q("O", ["görselli", "bağlantı haritası", "çıkarım"], "resim", R + BH + "<b>Haritadaki okların mikrofona uzanması en çok neyi anlatır?</b>",
  ["Farklı kaynaklardan edinilen ön bilgilerin bir araya getirilip konuşmada kullanılacağını", "Konuşmanın yalnızca kitaptan okunacağını", "Defne'nin konuşma yapmaktan vazgeçtiğini", "Kaynakların birbiriyle çeliştiğini"], "A", "Ön bilgiler birleştirilerek konuşmaya aktarılır.", "Dört kaynak tek konuya, oradan mikrofona bağlanır.", "Doğru cevap A'dır.",
  {"B": "Aşırı daraltma: dört kaynak vardır.", "C": "Ters ilişki: konuşmaya hazırlanmaktadır.", "D": "Doğru ama ilgisiz: çelişki yoktur."}, beceri="haritayı yorumlama", mantik="K13b yorum", **V("V02")))
S.append(Q("Z", ["görselli", "bağlantı haritası", "olumsuz"], "resim", R + BH + "<b>Defne'nin haritasındaki kaynaklardan hangisi bir \"yaşantı\" yoluyla edinilmiş ön bilgi <u>değildir</u>?</b>",
  ["Ders kitabı", "Gezdiği müze", "Dedesinin anlattıklarını dinlemesi", "Ailesiyle konuşması"], "A", "Ön bilgi; okuma ya da yaşantı yoluyla edinilir.", "Ders kitabı okuma yoluyla edinilen bilgidir.", "Doğru cevap A'dır.",
  {"B": "Ters ilişki: gezi yaşantıdır.", "C": "Ters ilişki: dinleme yaşantısıdır.", "D": "Ters ilişki: yaşantıdır."}, beceri="kaynak türünü ayırt etme", mantik="K3 olumsuz", **V("V02")))
S.append(Q("K", ["görselli", "hazırlık", "karşılaştırma"], "resim", R + HZ + "<b>İki panel karşılaştırıldığında hangi sonuca ulaşılır?</b>",
  ["Konuşmadan önce ön bilgileri gözden geçirmek, konuşmanın daha akıcı ve dolu olmasını sağlar.", "Hazırlık yapmak konuşmayı zorlaştırır.", "Fotoğraf albümü konuşmayla ilgili bilgi vermez.", "İki öğrenci de aynı biçimde hazırlanmıştır."], "A", "Ön bilgi taraması konuşmayı güçlendirir.", "Emre şaşkın, Elif hazırlıklıdır.", "Doğru cevap A'dır.",
  {"B": "Ters ilişki: kolaylaştırır.", "C": "Ters ilişki: eski oyunlara dair bilgi verir.", "D": "Ters ilişki: farklıdır."}, beceri="hazırlık karşılaştırması", mantik="K5 karşılaştırma", **V("V03")))
S.append(Q("O", ["görselli", "hazırlık", "öneri"], "resim", R + HZ + "<b>Emre'nin bir sonraki konuşmasında başarılı olması için en uygun öneri hangisidir?</b>",
  ["Konuyla ilgili bildiklerini, okuduklarını ve yaşadıklarını önceden not etmesi", "Konuşmasını daha hızlı yapması", "Kürsüye hiç çıkmaması", "Arkadaşının notlarını okuması"], "A", "Ön bilgi taraması hazırlığın ilk adımıdır.", "Emre'nin sorunu hazırlıksızlıktır.", "Doğru cevap A'dır.",
  {"B": "Doğru ama ilgisiz: sorun hız değildir.", "C": "Ters ilişki: sorunu çözmez.", "D": "Ters ilişki: kendi ön bilgisi kullanılmaz."}, beceri="hazırlık önerisi", mantik="K7b öneri", **V("V03")))
S.append(Q("Z", ["grafikli", "ön bilgi", "veri"], "grafik", G1 + "\n\n<b>Grafiğe göre ön bilgisini not etmeyenlerin içerik puanı, not edenlerin içerik puanından kaç puan düşüktür?</b>",
  ["1,4", "1,1", "0,3", "1,7"], "A", "İki değer arasındaki fark bulunur.", "4,2 − 2,8 = 1,4", "Doğru cevap A'dır.",
  {"B": "İşlem hatası: 4,2 − 3,1 alınmıştır.", "C": "İşlem hatası: 3,1 − 2,8 alınmıştır.", "D": "İşlem hatası: 4,5 − 2,8 alınmıştır."}, beceri="grafik hesap", mantik="K15 hesap", **V("V04")))
S.append(Q("K", ["grafikli", "ön bilgi", "öncüllü"], "grafik", G1 + "\n\nI. Ön bilgisini not eden öğrencilerin her iki ölçütteki puanı da daha yüksektir.\nII. Not etmeyenlerin en düşük puanı içerik ölçütündedir.\nIII. Ön bilgisini not edenlerin içerik puanı, akıcılık puanından yüksektir.\n\n<b>Numaralanmış yargılardan hangileri grafikle desteklenir?</b>",
  ["I ve II", "Yalnız I", "II ve III", "I, II ve III"], "A", "Yargılar grafikle sınanır.", "4,5 > 3,1, 4,2 > 2,8 (I); 2,8 < 3,1 (II); 4,2 < 4,5 (III yanlış).", "Doğru olanlar I ve II'dir.",
  {"B": "Eksik adım: II de doğrudur.", "C": "Grafik okuma hatası: III yanlıştır.", "D": "Grafik okuma hatası: III yanlıştır."}, beceri="grafik yorumu", mantik="K1 öncüllü", sabit_sira=True, **V("V04")))
S.append(Q("O", ["grafikli", "ön bilgi", "sonuç"], "grafik", G1 + "\n\n<b>Grafikten çıkarılabilecek en doğru sonuç hangisidir?</b>",
  ["Konuşmadan önce ön bilgileri not etmek, hem akıcılığı hem içeriği olumlu etkiler.", "Ön bilgiyi not etmek yalnızca akıcılığı etkiler.", "Ön bilgiyi not etmeyenler daha iyi konuşur.", "Not almanın konuşmaya hiçbir etkisi yoktur."], "A", "Sonuç, verilerin bütününden çıkarılır.", "İki ölçütte de not edenler öndedir.", "Doğru cevap A'dır.",
  {"B": "Aşırı daraltma: içerik de etkilenir.", "C": "Ters ilişki: puanları düşüktür.", "D": "Ters ilişki: fark vardır."}, beceri="veriden sonuç", mantik="K12 grafik", **V("V04")))
S.append(Q("Z", ["görselli", "BİL-MERAK-ÖĞREN", "işlev"], "resim", R + BM + "<b>Zeynep'in tablonun ilk sütununu doldurmasının konuşma hazırlığındaki işlevi nedir?</b>",
  ["Konu hakkında zaten bildiklerini ortaya çıkarıp konuşmasının temelini oluşturmak", "Öğrendiklerini değerlendirmek", "Konuşmasını bitirmek", "Dinleyicilerin sorularını yanıtlamak"], "A", "İlk sütun ön bilgiyi gösterir.", "Ampul simgeli sütun \"Biliyorum\" sütunudur.", "Doğru cevap A'dır.",
  {"B": "Karıştırılan kavram: üçüncü sütunun işlevidir.", "C": "Ters ilişki: hazırlık sürmektedir.", "D": "Doğru ama ilgisiz: hazırlık aşamasıdır."}, beceri="tablonun işlevi", mantik="K6b işlev", **V("V05")))
S.append(Q("K", ["görselli", "BİL-MERAK-ÖĞREN", "aşama"], "resim", R + BM + "<b>Tablonun durumuna göre Zeynep'in bundan sonra yapması gereken hangisidir?</b>",
  ["Merak ettiği iki soruyu araştırıp öğrendiklerini üçüncü sütuna yazmak", "Konuşmasına hemen başlamak", "İlk sütundaki bilgileri silmek", "Tabloyu bir kenara bırakmak"], "A", "Tablo sırayla doldurulur.", "Öğrendim sütunu boştur.", "Doğru cevap A'dır.",
  {"B": "Eksik adım: araştırma tamamlanmamıştır.", "C": "Ters ilişki: ön bilgi gereklidir.", "D": "Ters ilişki: süreç yarımdır."}, beceri="sonraki adım", mantik="K10 aşama", **V("V05")))
S.append(Q("O", ["metin", "bağlam", "uzun şıklı"], "metin", "Kerem, \"Millî kültürümüzde misafirperverlik\" konulu bir konuşma yapacaktır. Konuşmasına hazırlanırken şunları hatırlamıştır: köydeki ninesinin her gelen misafire tarhana çorbası ikram etmesi, Türkçe dersinde okudukları Dede Korkut hikâyesindeki şölen sahnesi ve izlediği bir belgeselde göçebe Türklerin çadırlarını yolculara açması.\n\n<b>Kerem'in ön bilgilerinden yararlanmasıyla ilgili en kapsamlı değerlendirme hangisidir?</b>",
  ["Kendi yaşantısından, okuduklarından ve izlediklerinden gelen bilgileri bir araya getirerek konuşmasını farklı ve zengin örneklerle destekleyebilir.", "Yalnızca ninesinden duyduklarını anlatmalı, okuduğu ve izlediği bilgileri konuşmasına hiç katmamalıdır.", "Hatırladığı bilgilerin hiçbirini kullanmamalı, konuyu yalnızca ansiklopediden okumalıdır.", "Belgeseldeki bilgileri kullanmamalıdır çünkü izlenen bilgiler ön bilgi sayılmaz."], "A", "Ön bilgi farklı kaynaklardan gelir ve konuşmayı zenginleştirir.", "Yaşantı, okuma ve izleme birlikte kullanılabilir.", "Doğru cevap A'dır.",
  {"B": "Aşırı daraltma: diğer kaynaklar dışarıda kalır.", "C": "Ters ilişki: ön bilgi yok sayılır.", "D": "Ters ilişki: izlenenler de ön bilgidir."}, beceri="ön bilgileri birleştirme", mantik="K14 uzun şıklı", baglam=True))
S.append(Q("Z", ["metin", "bağlam", "boşluk"], "metin", "\"Bir konuda konuşmadan önce o konuyla ilgili daha önce okuduklarımızı, gördüklerimizi ve yaşadıklarımızı hatırlarız. Bu bilgilere ---- denir.\"\n\n<b>Bu cümlede boş bırakılan yere hangisi getirilmelidir?</b>",
  ["ön bilgi", "ana düşünce", "kanıt", "özet"], "A", "Ön bilgi, kişinin bir konuda önceden sahip olduğu bilgidir.", "Okunan, görülen, yaşanan bilgiler ön bilgidir.", "Doğru cevap A'dır.",
  {"B": "Karıştırılan kavram: metnin özüdür.", "C": "Karıştırılan kavram: savı destekleyen veridir.", "D": "Karıştırılan kavram: kısaltılmış anlatımdır."}, beceri="kavram", mantik="K8b boşluk", baglam=True))
S.append(Q("K", ["metin", "ön bilgi", "ayırt etme"], "metin", "I. \"Geçen bayram dedemlerde mangal başında anlatılan masalları dinlemiştim.\"\nII. \"Sınıfça gittiğimiz etnografya müzesinde eski kilimleri görmüştük.\"\nIII. \"Konuşmamın sonunda size teşekkür ederim.\"\nIV. \"Kitapta okuduğum Keloğlan masalında da bir kilim vardı.\"\n\n<b>Numaralanmış cümlelerden hangisi konuşmacının ön bilgisinden yararlandığını göstermez?</b>",
  ["III", "I", "II", "IV"], "A", "Ön bilgi; deneyim, gözlem ve okumayla edinilir.", "III bir kapanış cümlesidir.", "Doğru cevap A'dır.",
  {"B": "Ters ilişki: yaşantıdır.", "C": "Ters ilişki: gözlemdir.", "D": "Ters ilişki: okumadır."}, beceri="ön bilgiyi ayırt etme", mantik="Tip3d ayırt etme", sabit_sira=True))
S.append(Q("O", ["metin", "ön bilgi", "sıralama"], "metin", "I. Konuyla ilgili bildiklerimi listelemek\nII. Merak ettiklerimi araştırmak\nIII. Konuşmamda bildiklerimi ve öğrendiklerimi örneklerle kullanmak\nIV. Neyi merak ettiğimi belirlemek\n\n<b>Ön bilgiden yararlanarak konuşmaya hazırlanma adımları doğru sırayla hangisidir?</b>",
  ["I - IV - II - III", "II - IV - I - III", "I - II - IV - III", "III - I - IV - II"], "A", "Bil, merak et, araştır, kullan.", "Önce bilinen, sonra merak edilen belirlenir.", "Doğru cevap A'dır.",
  {"B": "Ters ilişki: merak belirlenmeden araştırılmaz.", "C": "Ters ilişki: merak belirlenmeden araştırılmaz.", "D": "Ters ilişki: konuşma sondadır."}, beceri="hazırlık sırası", mantik="K9 sıralama", sabit_sira=True))
S.append(Q("Z", ["metin", "ön bilgi", "değerlendirme"], "metin", "Sude, \"Ebru sanatı\" konulu konuşmasında şöyle demiştir: \"Annem ebru yapar; ben de onunla birlikte su üzerine boya serptim. Boyaların suda nasıl dağıldığını kendi gözlerimle gördüm.\"\n\n<b>Sude'nin bu sözleriyle ilgili en doğru değerlendirme hangisidir?</b>",
  ["Yaşantısından gelen ön bilgiyi kullanarak konuşmasını inandırıcı kılmıştır.", "Konunun dışına çıkmıştır.", "Yalnızca kitaptan öğrendiklerini aktarmıştır.", "Dinleyicilere soru yöneltmiştir."], "A", "Yaşantı, konuşmaya inandırıcılık katar.", "Sude bizzat yaptığı deneyimi anlatmıştır.", "Doğru cevap A'dır.",
  {"B": "Ters ilişki: konu ebrudur.", "C": "Ters ilişki: yaşantıdır.", "D": "Doğru ama ilgisiz: soru yoktur."}, beceri="ön bilgi kullanımını değerlendirme", mantik="K13 değerlendirme", baglam=True))
S.append(Q("K", ["metin", "ön bilgi", "durum"], "metin", "Burak, \"Karagöz ve Hacivat\" konusunda konuşacaktır ama bu konuda hiçbir şey bilmediğini düşünmektedir. Sonra küçükken bir bayram şenliğinde gölge oyunu izlediğini hatırlamıştır.\n\n<b>Burak'ın bu hatırladığını konuşmasında nasıl kullanması en uygundur?</b>",
  ["İzlediği gölge oyununu kısaca anlatıp konuya giriş yapmak", "Hatırladığı anıyı konuyla ilgisiz bularak unutmak", "Konuşmasını yalnızca bu anıdan ibaret tutmak", "Anıyı konuşmanın sonuna eklenmiş ayrı bir konu gibi anlatmak"], "A", "Ön bilgi, konuşmaya giriş ve bağlantı için kullanılabilir.", "Anı, dinleyicinin ilgisini çeken bir giriş olur.", "Doğru cevap A'dır.",
  {"B": "Ters ilişki: konuyla doğrudan ilgilidir.", "C": "Aşırı daraltma: bilgi de verilmelidir.", "D": "Ters ilişki: bağlantısız kalır."}, beceri="ön bilgiyi yerleştirme", mantik="K11 durum", baglam=True))
S.append(Q("O", ["metin", "ön bilgi", "olumsuz"], "metin", "<b>Konuşmasında ön bilgilerinden yararlanan bir öğrencinin yapması <u>uygun olmayan</u> hangisidir?</b>",
  ["Emin olmadığı bilgileri kesin bilgi gibi sunmak", "Yaşadığı bir olayı konuyla ilişkilendirmek", "Daha önce okuduğu bir kitaptan örnek vermek", "İzlediği bir belgeselden bilgi aktarmak"], "A", "Ön bilgiler doğruluğu kontrol edilerek kullanılır.", "Emin olunmayan bilgi kontrol edilmelidir.", "Doğru cevap A'dır.",
  {"B": "Ters ilişki: uygundur.", "C": "Ters ilişki: uygundur.", "D": "Ters ilişki: uygundur."}, beceri="ön bilgi kullanım hatası", mantik="K3b olumsuz"))
O = []
O.append(M("K", "resim", R + CN.strip(),
  [("a", "Can'ın konuşmasında kullandığı ön bilgiyi ve kaynağını yazınız.", "Babasıyla zafer anıtını gezmesi; kaynak: kendi yaşantısı (gezi)", 6),
   ("b", "Can'ın bu ön bilgiyle kurabileceği bir cümle yazınız.", "Örnek: \"Anıtı gezdiğimde Zafer Bayramı'nın ne büyük fedakârlıklarla kazanıldığını anladım.\"", 6)],
  "a ve b doğru: 12 puan.", "a 6; b 6 puan.", "Ön bilgi belirlenememiş.", **W("V01")))
O.append(M("O", "resim", R + BH.strip(),
  [("a", "Defne'nin dört ön bilgi kaynağını yazınız.", "Ders kitabı · dedesinin anlattıkları · izlediği belgesel · gezdiği müze", 6),
   ("b", "Farklı kaynaklardan gelen bilgileri kullanmanın konuşmaya katkısını açıklayınız.", "Konuşma farklı örneklerle zenginleşir, inandırıcı ve ilgi çekici olur.", 6)],
  "a ve b doğru: 12 puan.", "a'da her kaynak 1,5; b 6 puan.", "Kaynaklar belirlenememiş.", **W("V02")))
O.append(M("O", "grafik", G1,
  [("a", "İki grubun akıcılık ve içerik puanlarını yazınız.", "Not edenler: 4,5 ve 4,2 · Not etmeyenler: 3,1 ve 2,8", 6),
   ("b", "Grafiğe dayanarak arkadaşlarınıza bir öneri yazınız.", "Konuşmadan önce konuyla ilgili bildiklerinizi not edin; böylece daha akıcı ve dolu konuşursunuz.", 6)],
  "a ve b doğru: 12 puan.", "a'da her değer 1,5; b 6 puan.", "Grafik okunamamış.", **W("V04")))
O.append(M("Z", "resim", R + BM.strip(),
  [("a", "Tablonun üç sütununun işlevini yazınız.", "Biliyorum: ön bilgi · Merak ediyorum: araştırılacak sorular · Öğrendim: araştırma sonuçları", 5),
   ("b", "Türk kahvesi kültürü konusunda \"Merak ediyorum\" sütununa yazılabilecek iki soru yazınız.", "Örnek: Türk kahvesi ne zamandan beri içilir? · Kahvenin yanında neden su ikram edilir?", 6)],
  "a ve b doğru: 11 puan.", "a 5; b'de her soru 3.", "Tablo yorumlanamamış.", **W("V05")))
O.append(M("Z", "metin", "\"Millî Kültürümüz\" temasında bir gelenek, yemek, oyun ya da el sanatı hakkında konuşma yapacağınızı düşününüz. Konuşmanızın metnini yazınız. Metninizde konuyla ilgili en az bir yaşantınızı, okuduğunuz ya da izlediğiniz bir bilgiyi ve bir büyüğünüzden duyduğunuz bir bilgiyi kullanınız; bu ön bilgileri konuşmanızın uygun yerlerine yerleştiriniz. Yazınız en az 8 cümle olsun.",
  [], "Ölçütlerin tamamı: 53 puan.", "Konu ve giriş 6; yaşantıdan ön bilgi 10; okuma/izlemeden ön bilgi 10; büyükten duyulan bilgi 10; ön bilgilerin konuya bağlanması 7; en az 8 cümle 5; yazım-noktalama 5.", "Metin yazılmamış.",
  puan=53, beklenen="Yaşantı, okuma/izleme ve bir büyükten duyulan bilgiyi konuya bağlayarak kullanan en az 8 cümlelik konuşma metni.", cevap_mm=120))
bitir(6, K, MET, H, "T6_K4", "Konuşmada Ön Bilgiden Yararlanma", S, O, kok)
