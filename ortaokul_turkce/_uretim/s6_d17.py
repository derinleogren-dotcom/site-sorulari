"""6 · T.D.6.17 · Bilgilendirici metinde düşünceyi geliştirme yollarını belirlemeye yönelik çözümleme yapabilme (dinleme) · Test 01 (20) + OYSS 01 (5)."""
import sys; sys.path.insert(0, "/mnt/project-files/ortaokul_turkce/_calisma/gen5")
from ortak5 import *
K = "T.D.6.17"; MET = "Bilgilendirici metinde düşünceyi geliştirme yollarını belirlemeye yönelik çözümleme yapabilme"
H = "3. Tema Farklı Dünyalar · 13-18. hafta · dinlediği metinde düşünceyi geliştirme yolları"
ETIKETLI = {"V01": None}
TARIF = {
 "V01": "Dört numaralı kare: 1 iglonun kesit çizimi; 2 iglo ile köy evi yan yana, üstte terazi; 3 düşük gösteren termometre ve kar tanesi; 4 yaşlı bir adam mikrofona konuşuyor, çocuk dinliyor.",
 "V02": "Çizgi grafik (°C): kutup kasabası Ocak -35, Nisan -20, Temmuz 5, Ekim -15; ova kasabası Ocak 10, Nisan 19, Temmuz 34, Ekim 22.",
 "V03": "Üstte iglo ile ikiye kesilmiş portakal yarısı arasında ≈ işareti; altta beyaz bir blok ile kırmızı tuğla arasında ≈ işareti.",
 "V04": "Televizyonda laboratuvarda konuşan önlüklü bilim insanı; arkasında buzul dağları çizimi olan pano; köşede kayıt işareti.",
 "V05": "Şema: üstte kar tanesinden insana ok olan ana kart; aşağı inen üç okla kar ayakkabısı, iglo, köpekli kızak kartları.",
}
kok, SET, V, W = kur(6, K, TARIF, ETIKETLI)
R = "Görseli inceleyiniz.\n\n"
KR = "Kutup yaşamını anlatan bir belgeselden dört kare verilmiştir: 1'de iglonun içini gösteren kesit çizimi, 2'de iglo ile köy evi yan yana ve üstlerinde terazi, 3'te -40 dereceyi gösteren termometre, 4'te mikrofona konuşan yaşlı bir avcı.\n\n"
G1 = "Belgeselde anlatıcı, kutup kasabası ile bir ova kasabasının aylık ortalama sıcaklıklarını (°C) çizgi grafikle göstermiştir."
BZ = "Belgeselde anlatıcı şöyle der: \"İglo, ikiye kesilmiş bir portakal gibi yarım küre biçimindedir. Eskimolar kar bloklarını, bizim tuğlaları kullandığımız gibi üst üste dizerler.\" Ekranda üstte iglo ile yarım portakal, altta kar bloğu ile tuğla arasında ≈ işareti görülür.\n\n"
UZ = "Videoda laboratuvarda bir bilim insanı konuşmaktadır: \"Ben otuz yıldır kutup buzullarını inceliyorum. Ölçümlerimiz, son yıllarda buzulların her yıl biraz daha eridiğini gösteriyor.\" Arkasındaki panoda buzul dağları çizimi vardır.\n\n"
OR = "Belgeselde anlatıcı şöyle der: \"İnsanlar en zorlu iklimlere bile uyum sağlar. Örneğin Eskimolar karda batmamak için kar ayakkabısı giyer, soğuktan korunmak için iglo yapar, buz üzerinde köpekli kızakla yolculuk eder.\" Ekrandaki şemada üstte kar tanesinden insana uzanan ok, altta üç kart vardır: kar ayakkabısı, iglo, köpekli kızak.\n\n"
S = []
S.append(Q("K", ["görselli", "kareler", "eşleştirme"], "resim", R + KR + "<b>Karelerde gösterilen düşünceyi geliştirme yolları sırasıyla hangisidir?</b>",
  ["Tanımlama - karşılaştırma - sayısal verilerden yararlanma - tanık gösterme", "Karşılaştırma - tanımlama - tanık gösterme - benzetme", "Örnekleme - benzetme - tanımlama - karşılaştırma", "Tanımlama - benzetme - örnekleme - sayısal verilerden yararlanma"], "A", "Görseller düşünceyi geliştirme yollarını simgeler.", "Kesit tanımı, terazi karşılaştırmayı, termometre sayıyı, avcının sözü tanığı gösterir.", "Doğru cevap A'dır.",
  {"B": "Karıştırılan kavram: sıra karışmıştır.", "C": "Karıştırılan kavram: yollar karışmıştır.", "D": "Karıştırılan kavram: yollar karışmıştır."}, beceri="kare-yol eşleştirme", mantik="Tip3k eşleştirme", sabit_sira=True, **V("V01")))
S.append(Q("O", ["görselli", "kareler", "uygulama"], "resim", R + KR + "Anlatıcı şöyle der: \"Iglo, sıkıştırılmış kar bloklarından yapılan, yarım küre biçiminde, girişi tünel gibi alçak bir kardan evdir.\"\n\n<b>Bu cümle hangi karede gösterilen düşünceyi geliştirme yoluyla ilgilidir?</b>",
  ["1", "2", "3", "4"], "A", "Tanımlama bir kavramın ne olduğunu açıklar.", "Cümle iglonun ne olduğunu tanımlar; kesit çizimi 1. karededir.", "Doğru cevap A'dır.",
  {"B": "Karıştırılan kavram: karşılaştırmadır.", "C": "Karıştırılan kavram: sayısal veridir.", "D": "Karıştırılan kavram: tanık göstermedir."}, beceri="tanımlamayı belirleme", mantik="K7 uygulama", sabit_sira=True, **V("V01")))
S.append(Q("Z", ["görselli", "kareler", "olumsuz"], "resim", R + KR + "<b>Bu dört karede gösterilen yollar arasında aşağıdakilerden hangisi <u>yoktur</u>?</b>",
  ["Benzetme", "Tanımlama", "Karşılaştırma", "Tanık gösterme"], "A", "Görsellerde olmayan yol bulunur.", "Karelerde ≈ işaretiyle benzetme gösterilmemiştir.", "Doğru cevap A'dır.",
  {"B": "Ters ilişki: 1. karededir.", "C": "Ters ilişki: 2. karededir.", "D": "Ters ilişki: 4. karededir."}, beceri="olmayan yolu bulma", mantik="K3 olumsuz", **V("V01")))
S.append(Q("K", ["grafikli", "sayısal veri", "okuma"], "grafik", G1 + "\n\n<b>Grafiğe göre kutup kasabasında sıcaklığın sıfırın üstüne çıktığı ay hangisidir?</b>",
  ["Temmuz", "Nisan", "Ekim", "Ocak"], "A", "Sıfır çizgisinin üstündeki değer bulunur.", "Kutup kasabasında Temmuz 5 °C'dir.", "Doğru cevap A'dır.",
  {"B": "Grafik okuma hatası: -20'dir.", "C": "Grafik okuma hatası: -15'tir.", "D": "Ters ilişki: en soğuktur."}, beceri="grafik okuma", mantik="K12 grafik", **V("V02")))
S.append(Q("O", ["grafikli", "sayısal veri", "hesap"], "grafik", G1 + "\n\n<b>Ocak ayında iki kasaba arasındaki sıcaklık farkı kaç derecedir?</b>",
  ["45", "25", "35", "10"], "A", "Negatif ve pozitif değer arasındaki fark bulunur.", "10 - (-35) = 45", "Doğru cevap A'dır.",
  {"B": "İşlem hatası: 35 - 10 yapılmıştır.", "C": "Karıştırılan kavram: tek değerdir.", "D": "Karıştırılan kavram: tek değerdir."}, beceri="grafik hesap", mantik="K15 hesap", **V("V02")))
S.append(Q("Z", ["grafikli", "sayısal veri", "öncüllü"], "grafik", G1 + "\n\nI. Her ayda ova kasabası kutup kasabasından daha sıcaktır.\nII. Anlatıcı, kutupta yaşamın zorluğunu sayısal verilerle desteklemiştir.\nIII. Grafik, tanık gösterme yolunun kullanıldığını gösterir.\n\n<b>Numaralanmış yargılardan hangileri doğrudur?</b>",
  ["I ve II", "Yalnız I", "II ve III", "I, II ve III"], "A", "Yargılar grafikle ve kavram bilgisiyle sınanır.", "Ova her ay daha sıcaktır (I); grafik sayısal veridir (II); tanık gösterme değildir (III).", "Doğru olanlar I ve II'dir.",
  {"B": "Eksik adım: II de doğrudur.", "C": "Karıştırılan kavram: III yanlıştır.", "D": "Karıştırılan kavram: III yanlıştır."}, beceri="grafik ve yol", mantik="K1 öncüllü", sabit_sira=True, **V("V02")))
S.append(Q("K", ["grafikli", "sayısal veri", "işlev"], "grafik", G1 + "\n\n<b>Anlatıcının bu grafiği kullanmasının dinleyiciye en önemli katkısı nedir?</b>",
  ["İki yerin iklim farkını somut ve ölçülebilir biçimde göstermesi", "Belgeseli daha renkli yapması", "Kutuptaki hayvanları tanıtması", "Bir uzmanın görüşünü aktarması"], "A", "Sayısal veriler anlatımı somutlaştırır ve inandırıcılığı artırır.", "Değerler iki yerin farkını açıkça gösterir.", "Doğru cevap A'dır.",
  {"B": "Doğru ama ilgisiz: estetik değildir.", "C": "Doğru ama ilgisiz: grafikte hayvan yoktur.", "D": "Karıştırılan kavram: tanık göstermedir."}, beceri="sayısal verinin işlevi", mantik="K6 işlev", **V("V02")))
S.append(Q("O", ["görselli", "benzetme", "belirleme"], "resim", R + BZ + "<b>Anlatıcının bu sözlerinde kullandığı düşünceyi geliştirme yolu hangisidir?</b>",
  ["Benzetme", "Tanık gösterme", "Sayısal verilerden yararlanma", "Tanımlama"], "A", "Benzetmede \"gibi\" ile ortak özellik kurulur.", "İglo portakala, kar blokları tuğlaya benzetilmiştir.", "Doğru cevap A'dır.",
  {"B": "Karıştırılan kavram: alıntı yoktur.", "C": "Karıştırılan kavram: sayı yoktur.", "D": "Karıştırılan kavram: kavram tanımlanmamıştır."}, beceri="benzetmeyi belirleme", mantik="K2 belirleme", **V("V03")))
S.append(Q("Z", ["görselli", "benzetme", "işlev"], "resim", R + BZ + "<b>Kar bloklarının tuğlalara benzetilmesinin dinleyiciye katkısı nedir?</b>",
  ["Dinleyicinin bilmediği bir yapıyı, bildiği bir malzemeyle zihninde canlandırmasını sağlar.", "Kar bloklarının sayısını öğretir.", "Iglonun kaç yılda yapıldığını gösterir.", "Bir uzmanın görüşünü aktarır."], "A", "Benzetme, bilinmeyeni bilinene yaklaştırır.", "Tuğla herkesin bildiği bir yapı malzemesidir.", "Doğru cevap A'dır.",
  {"B": "Karıştırılan kavram: sayısal veridir.", "C": "Doğru ama ilgisiz: bilgi yoktur.", "D": "Karıştırılan kavram: tanık göstermedir."}, beceri="benzetmenin işlevi", mantik="K11 kavram", **V("V03")))
S.append(Q("K", ["görselli", "tanık", "belirleme"], "resim", R + UZ + "<b>Bilim insanının konuşmasının belgeselde kullanılma amacı en çok hangisidir?</b>",
  ["Buzulların eridiği bilgisini bir uzmanın sözüyle güvenilir kılmak", "İzleyiciyi eğlendirmek", "Laboratuvarı tanıtmak", "Buzul dağlarının resmini göstermek"], "A", "Tanık gösterme, uzman sözüyle düşünceyi destekler.", "Otuz yıllık uzman, ölçüm sonuçlarını aktarmaktadır.", "Doğru cevap A'dır.",
  {"B": "Doğru ama ilgisiz: amaç bu değildir.", "C": "Doğru ama ilgisiz: ortam ayrıntısıdır.", "D": "Doğru ama ilgisiz: görsel ayrıntıdır."}, beceri="tanık göstermenin amacı", mantik="K6b amaç", **V("V04")))
S.append(Q("O", ["görselli", "tanık", "ipucu"], "resim", R + UZ + "<b>Bilim insanının hangi sözü, onun güvenilir bir tanık olduğunu en çok gösterir?</b>",
  ["\"Ben otuz yıldır kutup buzullarını inceliyorum.\"", "\"Ölçümlerimiz\" demesi", "Laboratuvarda durması", "Arkasında pano olması"], "A", "Tanığın güvenilirliği uzmanlığından gelir.", "Otuz yıllık inceleme deneyimi uzmanlığı gösterir.", "Doğru cevap A'dır.",
  {"B": "Eksik adım: deneyimi göstermez.", "C": "Doğru ama ilgisiz: görsel ayrıntıdır.", "D": "Doğru ama ilgisiz: görsel ayrıntıdır."}, beceri="tanığın güvenilirliği", mantik="K4b ipucu", sabit_sira=True, **V("V04")))
S.append(Q("Z", ["görselli", "örnekleme", "belirleme"], "resim", R + OR + "<b>Şemadaki alt kartlar anlatıcının hangi düşünceyi geliştirme yolunu kullandığını gösterir?</b>",
  ["Örnekleme", "Karşılaştırma", "Tanımlama", "Benzetme"], "A", "Örneklemede ana düşünce somut örneklerle desteklenir.", "\"Örneğin\" sözüyle üç örnek verilmiştir.", "Doğru cevap A'dır.",
  {"B": "Karıştırılan kavram: iki öge kıyaslanmamıştır.", "C": "Karıştırılan kavram: tanım yoktur.", "D": "Karıştırılan kavram: \"gibi\" yoktur."}, beceri="örneklemeyi belirleme", mantik="K5 sınıflama", **V("V05")))
S.append(Q("K", ["görselli", "örnekleme", "ana düşünce"], "resim", R + OR + "<b>Şemanın üst kartında gösterilen ve örneklerle desteklenen ana düşünce hangisidir?</b>",
  ["İnsanlar zorlu iklimlere uyum sağlar.", "Köpekler kızak çekmeyi sever.", "Kar ayakkabıları çok hafiftir.", "Kutupta hiç insan yaşamaz."], "A", "Örnekler ana düşünceyi destekler.", "Kar tanesinden insana uzanan ok, iklime uyumu gösterir.", "Doğru cevap A'dır.",
  {"B": "Doğru ama ilgisiz: tek örneğin ayrıntısıdır.", "C": "Doğru ama ilgisiz: ayrıntıdır.", "D": "Ters ilişki: Eskimolar yaşamaktadır."}, beceri="ana düşünceyi bulma", mantik="K4 çıkarım", **V("V05")))
S.append(Q("O", ["görselli", "örnekleme", "üretme"], "resim", R + OR + "<b>Şemaya dördüncü bir örnek kartı eklenecek olsa aşağıdakilerden hangisi en uygun olur?</b>",
  ["Hayvan kürkünden yapılmış kalın giysiler", "Yaz tatilinde kullanılan güneş şapkası", "Ova kasabasındaki taş evler", "Pamuk tarlasındaki traktör"], "A", "Eklenen örnek ana düşünceyi desteklemelidir.", "Kürk giysiler soğuğa uyumu gösterir.", "Doğru cevap A'dır.",
  {"B": "Ters ilişki: sıcak iklime uygundur.", "C": "Karıştırılan kavram: kutupla ilgisizdir.", "D": "Karıştırılan kavram: kutupla ilgisizdir."}, beceri="örnek üretme", mantik="K13 içerik üretme", **V("V05")))
S.append(Q("Z", ["metin", "bağlam", "uzun şıklı"], "metin", "Bir radyo programında şunlar dinlenir: \"(I) Çöl, yıllık yağış miktarı 250 milimetreden az olan kurak bölgedir. (II) Sahra Çölü'nde gündüz sıcaklık 50 dereceye çıkabilir. (III) Çölde yaşayan bir rehber, 'Burada su altından değerlidir.' der. (IV) Develer, çölün gemileri gibidir; günlerce susuz yol alabilirler.\"\n\n<b>Bu bölümdeki cümlelerde kullanılan düşünceyi geliştirme yolları sırasıyla en doğru biçimde hangisinde verilmiştir?</b>",
  ["Tanımlama - sayısal verilerden yararlanma - tanık gösterme - benzetme", "Sayısal verilerden yararlanma - tanımlama - benzetme - tanık gösterme", "Tanımlama - örnekleme - karşılaştırma - benzetme", "Tanık gösterme - sayısal verilerden yararlanma - tanımlama - örnekleme"], "A", "Her cümlenin yolu ayrı ayrı belirlenir.", "I tanım, II sayı, III alıntı, IV \"gibi\" ile benzetmedir.", "Doğru cevap A'dır.",
  {"B": "Karıştırılan kavram: sıra karışmıştır.", "C": "Karıştırılan kavram: II ve III yanlış adlandırılmıştır.", "D": "Karıştırılan kavram: sıra karışmıştır."}, beceri="cümle-yol eşleştirme", mantik="K14 uzun şıklı", baglam=True, sabit_sira=True))
S.append(Q("O", ["metin", "bağlam", "boşluk"], "metin", "\"Belgeselde anlatıcı, kutup ayısı ile kahverengi ayıyı ele aldı; kutup ayısının beyaz, kahverengi ayının koyu tüylü olduğunu, birinin buzda, diğerinin ormanda yaşadığını anlattı. Anlatıcı burada ---- yolunu kullanmıştır.\"\n\n<b>Bu cümlede boş bırakılan yere hangisi getirilmelidir?</b>",
  ["karşılaştırma", "tanık gösterme", "tanımlama", "sayısal verilerden yararlanma"], "A", "Karşılaştırmada iki varlığın benzer ve farklı yönleri verilir.", "İki ayı renk ve yaşam alanı yönünden kıyaslanmıştır.", "Doğru cevap A'dır.",
  {"B": "Karıştırılan kavram: alıntı yoktur.", "C": "Karıştırılan kavram: tanım yoktur.", "D": "Karıştırılan kavram: sayı yoktur."}, beceri="yolu adlandırma", mantik="K8 boşluk", baglam=True))
S.append(Q("K", ["metin", "yol", "ayırt etme"], "metin", "I. \"Penguenler kuş olmalarına rağmen uçamaz.\"\nII. \"Bir imparator pengueni yaklaşık 120 santimetre boyundadır.\"\nIII. \"Penguenler buzun üstünde küçük birer garson gibi yürür.\"\nIV. \"Bir kutup araştırmacısı, 'Penguenler en sadık kuşlardır.' der.\"\n\n<b>Dinlenen cümlelerden hangisinde sayısal verilerden yararlanılmıştır?</b>",
  ["II", "I", "III", "IV"], "A", "Sayısal veri, ölçülebilir bilgi içerir.", "II'de 120 santimetre bilgisi vardır.", "Doğru cevap A'dır.",
  {"B": "Karıştırılan kavram: bilgi cümlesidir.", "C": "Karıştırılan kavram: benzetmedir.", "D": "Karıştırılan kavram: tanık göstermedir."}, beceri="sayısal veriyi ayırt etme", mantik="Tip3d ayırt etme", sabit_sira=True))
S.append(Q("Z", ["metin", "yol", "amaç"], "metin", "<b>Bilgilendirici bir belgeselde tanık gösterme yolunun kullanılmasının temel amacı hangisidir?</b>",
  ["Anlatılan bilginin inandırıcılığını artırmak", "Belgeseli uzatmak", "İzleyiciyi korkutmak", "Konuyu belirsiz bırakmak"], "A", "Tanık gösterme, uzman ya da tanığın sözüyle düşünceyi destekler.", "Uzman sözü güveni artırır.", "Doğru cevap A'dır.",
  {"B": "Doğru ama ilgisiz: amaç süre değildir.", "C": "Ters ilişki: amaç bu değildir.", "D": "Ters ilişki: açıklığı artırır."}, beceri="yolun amacı", mantik="K9 amaç"))
S.append(Q("O", ["metin", "yol", "tamamlama"], "metin", "Bir öğrenci, dinlediği belgeselden şu notu almıştır: \"Kutupta kış altı ay sürer. ---- Bu yüzden kutupta yaşam çok zordur.\"\n\n<b>Öğrencinin notuna eklenecek cümlelerden hangisi sayısal verilerden yararlanma yoluyla düşünceyi en iyi destekler?</b>",
  ["Kışın sıcaklık -50 dereceye kadar düşebilir.", "Kutupta kış çok soğuktur.", "Kutup, buzdan bir kale gibidir.", "Bir Eskimo, 'Kış bizim için zor bir mevsimdir.' der."], "A", "Sayısal veri ölçülebilir bilgi içerir.", "-50 derece ölçülebilir bir veridir.", "Doğru cevap A'dır.",
  {"B": "Eksik adım: sayı yoktur.", "C": "Karıştırılan kavram: benzetmedir.", "D": "Karıştırılan kavram: tanık göstermedir."}, beceri="sayısal veri ekleme", mantik="K10 tamamlama", baglam=True))
S.append(Q("K", ["metin", "yol", "karşılaştırma"], "metin", "Dinlenen iki cümle: \"Kutupta kış altı ay sürerken bizim ülkemizde yaklaşık üç ay sürer.\" ve \"Kutupta güneş, kışın aylarca doğmaz.\"\n\n<b>Bu iki cümle karşılaştırıldığında hangisi söylenebilir?</b>",
  ["Birincisinde karşılaştırma yapılmış, ikincisinde yalnızca bilgi verilmiştir.", "İki cümlede de benzetme kullanılmıştır.", "Birincisinde tanık gösterilmiş, ikincisinde tanım yapılmıştır.", "İki cümlede de aynı yol kullanılmıştır."], "A", "Cümlelerdeki yollar karşılaştırılır.", "Birincisi iki yeri kıyaslar; ikincisi tek bir yer hakkında bilgi verir.", "Doğru cevap A'dır.",
  {"B": "Ters ilişki: \"gibi\" yoktur.", "C": "Karıştırılan kavram: alıntı ve tanım yoktur.", "D": "Ters ilişki: yollar farklıdır."}, beceri="cümleleri karşılaştırma", mantik="Tip2 karşılaştırma", baglam=True))
O = []
O.append(M("K", "resim", R + KR.strip(),
  [("a", "Dört karenin simgelediği düşünceyi geliştirme yollarını sırasıyla yazınız.", "Tanımlama, karşılaştırma, sayısal verilerden yararlanma, tanık gösterme", 6),
   ("b", "2. kareye uygun, iglo ile köy evini karşılaştıran bir cümle yazınız.", "Örnek: Iglo kardan yapılırken köy evi taş ve ahşaptan yapılır.", 6)],
  "a ve b doğru: 12 puan.", "a'da her yol 1,5; b 6 puan.", "Yollar belirlenememiş.", **W("V01")))
O.append(M("O", "grafik", G1,
  [("a", "Kutup ve ova kasabasının en sıcak aylarını ve sıcaklıklarını yazınız.", "Kutup: Temmuz 5 °C · Ova: Temmuz 34 °C", 6),
   ("b", "Grafiği kullanarak sayısal verilerden yararlanan bir cümle yazınız.", "Örnek: Ocak'ta kutup kasabası -35, ova kasabası 10 derecedir; aralarında 45 derece fark vardır.", 6)],
  "a ve b doğru: 12 puan.", "a'da her bilgi 3; b 6 puan.", "Grafik okunamamış.", **W("V02")))
O.append(M("O", "resim", R + BZ.strip(),
  [("a", "Belgeseldeki iki benzetmeyi yazınız.", "İglo yarım portakal gibidir; kar blokları tuğla gibidir.", 6),
   ("b", "Kutupla ilgili kendi benzetme cümlenizi yazınız.", "Örnek: Kutup, uçsuz bucaksız beyaz bir çarşaf gibidir.", 6)],
  "a ve b doğru: 12 puan.", "a'da her benzetme 3; b 6 puan.", "Benzetme belirlenememiş.", **W("V03")))
O.append(M("Z", "resim", R + OR.strip(),
  [("a", "Şemadaki ana düşünceyi ve örnekleri yazınız.", "Ana düşünce: İnsanlar zorlu iklimlere uyum sağlar · Örnekler: kar ayakkabısı, iglo, köpekli kızak", 5),
   ("b", "Çölde yaşayan insanlar için aynı ana düşünceyi destekleyen iki örnek yazınız.", "Örnek: Güneşten korunmak için başlarını örterler; deveyle yolculuk ederler.", 6)],
  "a ve b doğru: 11 puan.", "a 5; b'de her örnek 3 puan.", "Örnekleme belirlenememiş.", **W("V05")))
O.append(M("Z", "metin", "\"Farklı Dünyalar\" temasında dinlediğiniz ya da izlediğiniz bir belgeseli düşününüz. Bu belgeselde kullanılan düşünceyi geliştirme yollarını çözümleyen bir yazı yazınız. Yazınızda en az dört farklı yolu (tanımlama, örnekleme, karşılaştırma, sayısal verilerden yararlanma, benzetme, tanık gösterme) belgeseldeki birer örnekle gösteriniz ve her yolun anlatıma katkısını açıklayınız. Yazınız en az 8 cümle olsun.",
  [], "Ölçütlerin tamamı: 53 puan.", "Belgeselin tanıtılması 5; dört yol ve örnekleri (her biri 6) 24; yolların katkısının açıklanması 12; en az 8 cümle 4; yazım-noktalama 8.", "Yazı yazılmamış.",
  puan=53, beklenen="Bir belgeselde kullanılan en az dört düşünceyi geliştirme yolunu örnekleriyle gösteren ve katkılarını açıklayan en az 8 cümlelik yazı.", cevap_mm=120))
bitir(6, K, MET, H, "T6_D17", "Dinlediği Metinde Düşünceyi Geliştirme Yolları", S, O, kok)
