from s5_2_3_ortak import *
G = {}; S = []; T = "T03"

G[f"{T}_01"] = vv("V09")
S.append(Q("Görselde bir okulun konferans salonunda yapılan etkinlik verilmiştir.\n\nBu etkinlikte öğrencilerin en çok hangi afet hakkında bilgi edinmesi beklenir?",
           ["Sel", "Yangın", "Heyelan", "Çığ"], "B", "kolay", "Tip4a", "görselli", "resim", f"gorseller/{T}_01.svg", "b",
           "Farkındalık etkinliklerinde konunun uzmanlarından yararlanılabilir.", "Sahnede itfaiye görevlisi ve yanında yangın söndürücü vardır. Etkinlik yangınla ilgilidir. Cevap B.",
           {"A": "Görselde selle ilgili bir öğe yoktur.", "C": "Heyelanla ilgili bir öğe yoktur.", "D": "Çığla ilgili bir öğe yoktur."}, cizim=cz("sahne", "İtfaiye sunumu (V09)")))

G[f"{T}_02"] = vv("V10", bant={0: "İtfaiyeci", 1: "Defne", 2: "Öğretmen", 3: "Can"})
S.append(Q("Görselde okul bahçesinde yapılan bir eğitim etkinliği verilmiştir.\n\nBu etkinlikte öğrencilere kazandırılmak istenen beceri aşağıdakilerden hangisidir?",
           ["İlk yardım çantası hazırlama", "Toplanma alanını bulma", "Küçük bir yangını söndürücüyle söndürme", "Enkaz altındakilere ses duyurma"], "C", "kolay", "Tip4c", "görselli + bağlam", "resim", f"gorseller/{T}_02.svg", "b",
           "Yangın söndürücünün doğru kullanımı küçük yangınların büyümesini önler.", "Defne'nin yanında yangın söndürücü ve önünde küçük bir ateş vardır; itfaiyeci yönlendirme yapmaktadır. Cevap C.",
           {"A": "Görselde ilk yardım çantası yoktur.", "B": "Görselde toplanma alanı tabelası yoktur.", "D": "Görselde düdük ya da enkaz yoktur."}, cizim=cz("sahne", "Söndürücü eğitimi (V10)")))

G[f"{T}_03"] = vv("V11")
S.append(Q("Bir farkındalık etkinliğinden sonra katılanlardan, görüşlerini panoya yapışkan notla bildirmeleri istenmiştir. Yeşil not 'Beğendim', sarı not 'Kısmen beğendim', kırmızı not 'Beğenmedim' anlamına gelmektedir. Görselde panonun son hâli verilmiştir.\n\nPanoya göre not bırakan kişi sayısı ve etkinliği beğenmeyen kişi sayısı aşağıdakilerin hangisinde birlikte verilmiştir?",
           [["13", "2"], ["11", "4"], ["13", "4"], ["7", "2"]], "A", "orta", "Tip5d", "görselli + sayma + sütunlu", "belge", f"gorseller/{T}_03.svg", "c",
           "Görüş panoları etkinliği değerlendirmek için kullanılır.", "Yeşil 7, sarı 4, kırmızı 2 not vardır. 7 + 4 + 2 = 13 kişi not bırakmıştır; beğenmeyen (kırmızı) 2 kişidir. Cevap A.",
           {"B": "Toplam 13 kişidir.", "C": "Beğenmeyen 4 değil 2 kişidir.", "D": "7, yalnızca beğenenlerin sayısıdır."}, sutun=["Not bırakan", "Beğenmeyen"], cizim=cz("değerlendirme panosu", "7-4-2 (V11)")))

G[f"{T}_04"] = vv("V12", bant={0: "Konuyu ve amacı belirle", 1: "Afiş ve broşür hazırla", 2: "Deprem çantasını tanıt", 3: "Toplanma alanını göster", 4: "Velilere sunum yap", 5: "Görüşleri topla"})
S.append(Q("Görselde bir sınıfın farkındalık etkinliği için hazırladığı kontrol listesi verilmiştir. Tamamlanan adımlar işaretlenmiştir.\n\nKontrol listesine göre aşağıdakilerden hangisi söylenebilir?",
           ["Etkinliğin planı henüz yapılmamıştır.", "Afiş ve broşürler hazırlanmamıştır.", "Velilere sunum yapılmıştır.", "Etkinliğin değerlendirmesi henüz yapılmamıştır."], "D", "orta", "Tip3e", "görselli + kontrol listesi", "belge", f"gorseller/{T}_04.svg", "c",
           "Kontrol listeleri, bir etkinliğin hangi adımlarının tamamlandığını izlemeye yarar.", "İlk dört adım işaretlenmiştir. Sunum (5) ve görüşlerin toplanması (6) işaretlenmemiştir; görüş toplamak değerlendirmedir. Cevap D.",
           {"A": "1. adım tamamlanmıştır.", "B": "2. adım tamamlanmıştır.", "C": "5. adım işaretlenmemiştir."}, cizim=cz("kontrol listesi", "6 adım, 4'ü tamam (V12)")))

G[f"{T}_05"] = vv("V17", bant={0: "Zeynep", 1: "Ali", 2: "Elif", 3: "Can", 4: ["Deprem anında pencere ve", "camlardan uzak durmalı,", "başımızı korumalıyız."]})
S.append(Q("Görselde Zeynep'in sınıfta yaptığı sunumdan bir an verilmiştir.\n\nZeynep'in anlattıklarına uygun davranan öğrenci aşağıdakilerden hangisidir?",
           ["Deprem başlayınca camdan dışarı bakmak için pencereye koşan Ahmet", "Deprem anında sıranın yanında çömelip başını kollarıyla koruyan Selin", "Deprem anında merdivenlerden koşarak bahçeye inmeye çalışan Murat", "Deprem anında büyük cam dolabın önünde ayakta bekleyen Esra"], "B", "kolay", "Tip3h", "görselli + karar", "konuşma", f"gorseller/{T}_05.svg", "b",
           "Deprem anında camlardan ve devrilebilecek eşyalardan uzak durulur, baş korunur.", "Selin sıranın yanında çömelip başını korumuştur. Pencereye koşmak, merdivenden koşmak ve cam dolabın önünde durmak tehlikelidir. Cevap B.",
           {"A": "Pencereye yaklaşmak tehlikelidir.", "C": "Sarsıntı sırasında koşmak tehlikelidir.", "D": "Cam dolabın önü tehlikelidir."}, cizim=cz("sahne", "Sınıfta sunum (V17)")))

G[f"{T}_06"] = vv("V23", bant={0: "Görevli", 1: "Nine", 2: "Anne", 3: "Kerem", 4: ["Mahallemizin toplanma alanı", "bu parktır. Afetten sonra", "burada buluşacağız."]})
S.append(Q("Görselde belediye görevlisinin mahalle halkıyla parkta yaptığı bir etkinlik verilmiştir.\n\nBu etkinlikle ilgili aşağıdakilerden hangisi söylenebilir?",
           ["Mahalle halkına toplanma alanı tanıtılmaktadır.", "Parkta yeni oyun alanları yapılmaktadır.", "Mahallede ağaç dikimi yapılmaktadır.", "Halka yangın söndürücü kullanımı öğretilmektedir."], "A", "kolay", "Tip4d", "görselli + bağlam", "konuşma", f"gorseller/{T}_06.svg", "b",
           "Her mahallenin belirlenmiş bir toplanma alanı vardır ve halkın bu alanı bilmesi gerekir.", "Görevli parktaki toplanma alanı tabelasını göstererek afetten sonra burada buluşulacağını söylemektedir. Cevap A.",
           {"B": "Görselde oyun alanı yapımı yoktur.", "C": "Görselde fidan dikimi yoktur.", "D": "Görselde yangın söndürücü yoktur."}, cizim=cz("sahne", "Mahallede toplanma alanı (V23)")))

G[f"{T}_07"] = vv("V18", bant={0: "Esnaf", 1: "Ayşe", 2: "Yusuf", 3: ["Merhaba! Sel tehlikesine karşı", "neler yapılması gerektiğini", "bu broşürde anlattık."]})
S.append(Q("Görselde Ayşe ve Yusuf'un mahallelerindeki esnafa broşür verdiği an gösterilmiştir.\n\nAyşe ve Yusuf'un bu çalışması, farkındalık etkinliğinin hangi aşamasında yapılmıştır?",
           ["Konunun belirlenmesi", "Planlama", "Uygulama", "Değerlendirme"], "C", "kolay", "Tip3b", "görselli + aşama", "konuşma", f"gorseller/{T}_07.svg", "b",
           "Uygulama aşamasında hazırlanan afiş, broşür ve sunumlar hedef kitleyle paylaşılır.", "Ayşe ve Yusuf hazırladıkları broşürü hedef kitleye ulaştırmaktadır; bu, uygulamadır. Cevap C.",
           {"A": "Konu önceden belirlenmiş, broşür hazırlanmıştır.", "B": "Planlama broşür dağıtımından önce yapılır.", "D": "Değerlendirmede etkinliğin sonuçlarına bakılır."}, cizim=cz("sahne", "Broşür dağıtımı (V18)")))

G[f"{T}_08"] = tablo_svg(["Afet türü", "Son 10 yılda görülme sayısı"], [["Sel", "6"], ["Heyelan", "3"], ["Orman yangını", "1"], ["Çığ", "0"]], genis=[450, 550], ust="Bir ilde yaşanan afetler")
S.append(Q("Tabloda bir ilde son 10 yılda yaşanan bazı afetlerin görülme sayıları verilmiştir. Bu ildeki bir okul, afet farkındalık etkinliği planlamaktadır.\n\nTabloya göre,\nI. Etkinlikte öncelikle sel konusunun ele alınması uygundur.\nII. Çığ konulu bir etkinlik bu il için öncelikli değildir.\nIII. Bu ilde son 10 yılda hiç heyelan yaşanmamıştır.\n\nyargılarından hangilerine ulaşılabilir?",
           ["I ve II", "I ve III", "II ve III", "I, II ve III"], "A", "orta", "Tip5a", "öncüllü + tablolu", "tablo", f"gorseller/{T}_08.svg", "a",
           "Farkındalık etkinliği, yaşanılan ilde görülebilecek afetler dikkate alınarak planlanır.", "Sel en çok görülen afettir (I). Çığ hiç görülmemiştir; öncelikli değildir (II). Heyelan 3 kez görülmüştür; III yanlıştır. Cevap A.",
           {"B": "III yanlıştır.", "C": "III yanlıştır.", "D": "III yanlıştır."}, cizim=cz("tablo", "İldeki afetler", "kod (svg)")))

G[f"{T}_09"] = sutun_grafik("Dağıtılan broşür sayısı", ["Pazartesi", "Salı", "Çarşamba", "Perşembe"], [40, 60, 25, 75], eksen="Broşür sayısı", ymax=80, adim=10)
S.append(Q("Bir sınıf, mahallede 250 broşür dağıtmayı hedeflemiştir. Grafikte sınıfın dört günde dağıttığı broşür sayıları verilmiştir.\n\nGrafiğe göre sınıfın hedefe ulaşması için daha kaç broşür dağıtması gerekir?",
           ["25", "40", "75", "50"], "D", "orta", "Tip5c", "grafikli + işlem", "grafik", f"gorseller/{T}_09.svg", "c",
           "Değerlendirmede, etkinliğin hedefine ne ölçüde ulaştığı belirlenir.", "Dağıtılan toplam broşür: 40 + 60 + 25 + 75 = 200. Hedefe ulaşmak için 250 − 200 = 50 broşür daha dağıtılmalıdır. Cevap D.",
           {"A": "Bu, çarşamba günü dağıtılan sayıdır.", "B": "Bu, pazartesi günü dağıtılan sayıdır.", "C": "Bu, perşembe günü dağıtılan sayıdır."}, cizim=cz("sütun grafiği", "40-60-25-75", "kod (svg)")))

S.append(Q("Bir sınıf, afet farkındalık etkinliğini planlarken önce etkinliğin kimlere yönelik olacağını belirlemiştir.\n\nSınıfın hedef kitleyi önceden belirlemesinin en önemli nedeni aşağıdakilerden hangisidir?",
           ["Etkinliğin hangi gün yapılacağını sınıf başkanının tek başına seçebilmesi", "Anlatımın, araçların ve dilin dinleyecek kişilere uygun hazırlanabilmesi", "Etkinlikte kullanılacak malzemelerin okul dışından satın alınabilmesi", "Etkinliğin sonunda sınıf arkadaşlarına not verilebilmesi"], "B", "orta", "Tip3c", "uzun şıklı + neden", "metin", None, "a",
           "Hedef kitleye uygun hazırlanan etkinlik amacına daha kolay ulaşır.", "Küçük çocuklar, yaşlılar ya da esnaf için farklı anlatım ve araçlar gerekir. Hedef kitle bilinirse etkinlik onlara uygun hazırlanır. Cevap B.",
           {"A": "Tarih belirlemek hedef kitleyle ilgili değildir.", "C": "Malzeme satın almak hedef kitleyle ilgili değildir.", "D": "Not vermek etkinliğin amacı değildir."}))

S.append(Q("Bir farkındalık etkinliğinin amacına ulaşıp ulaşmadığını anlamak için değerlendirme yapılır.\n\nAşağıdakilerden hangisi bir etkinliği değerlendirmek için kullanılan yöntemlerden biri DEĞİLDİR?",
           ["Katılanlara kısa bir anket uygulamak", "Görüşlerin yazıldığı bir pano hazırlamak", "Etkinliğin afişini okul panosuna asmak", "Katılanlardan birkaçıyla kısa görüşme yapmak"], "C", "kolay", "Tip3a", "olumsuz + bağlam", "metin", None, "c",
           "Anket, görüş panosu ve görüşme değerlendirme yöntemleridir.", "Afiş asmak etkinliği duyurmaya ya da uygulamaya yöneliktir; değerlendirme yöntemi değildir. Cevap C.",
           {"A": "Anket bir değerlendirme yöntemidir.", "B": "Görüş panosu bir değerlendirme yöntemidir.", "D": "Görüşme bir değerlendirme yöntemidir."}, kok_tipi="olumsuz"))

S.append(Q("Bir sınıf, okul salonunda deprem farkındalık sunumu yapmıştır. Sunuma 300 kişilik salonda yalnızca 15 kişi katılmıştır. Değerlendirmede, birçok öğrencinin sunumdan haberi olmadığı anlaşılmıştır.\n\nSınıfın bir sonraki etkinlikte bu sorunu çözmek için yapması gereken en uygun çalışma aşağıdakilerden hangisidir?",
           ["Sunumu daha küçük bir sınıfta yapmak", "Sunumun konusunu değiştirmek", "Sunumun süresini uzatmak", "Etkinliği önceden afiş ve duyurularla tanıtmak"], "D", "orta", "Tip3f", "problem + bağlam", "metin", None, "c",
           "Değerlendirme sonuçları bir sonraki etkinliği iyileştirmek için kullanılır.", "Sorunun nedeni etkinliğin duyurulmamasıdır. Önceden afiş ve duyuru yapılırsa daha çok kişi katılır. Cevap D.",
           {"A": "Sorun salonun büyüklüğü değildir.", "B": "Sorun konu değildir.", "C": "Süreyi uzatmak katılımı artırmaz."}))

S.append(Q("Deprem çantasındaki bazı malzemeler ve görevleri eşleştirilecektir.\n\nMalzemeler: 1. Düdük  2. Fener  3. Radyo  4. Su\nGörevler: a) Karanlıkta görmeyi sağlar.  b) Haberleri ve duyuruları dinlemeyi sağlar.  c) Sesle yerini bildirmeyi sağlar.  ç) Temel bir ihtiyacı karşılar.\n\nEşleştirme aşağıdakilerin hangisinde doğru verilmiştir?",
           ["1-a, 2-c, 3-b, 4-ç", "1-c, 2-a, 3-b, 4-ç", "1-c, 2-b, 3-a, 4-ç", "1-b, 2-a, 3-ç, 4-c"], "B", "kolay", "Tip2b", "eşleştirme + bağlam", "metin", None, "a",
           "Deprem çantasındaki her malzemenin bir görevi vardır.", "Düdük sesle yer bildirir (c), fener aydınlatır (a), radyo haber dinletir (b), su temel ihtiyaçtır (ç). Cevap B.",
           {"A": "Düdük ile fenerin görevleri karışmıştır.", "C": "Fener ile radyonun görevleri karışmıştır.", "D": "Düdük, radyo ve suyun görevleri yanlıştır."}))

G[f"{T}_14"] = karsilastir(("Ece'nin planı", ["Konu: Heyelan", "Hedef kitle: Köydeki aileler", "Etkinlik: Fidan dikimi ve sunum", "Tarih ve yer: 12 Mart, köy okulu", "Değerlendirme: Anket"]), ("Kaan'ın planı", ["Konu: Heyelan", "Etkinlik: Afiş hazırlama", "Değerlendirme: Yok"]))
S.append(Q("Görselde Ece ve Kaan'ın heyelan farkındalık etkinliği için hazırladığı planlar verilmiştir. Öğretmen, Ece'nin planını daha uygun bulmuştur.\n\nÖğretmenin bu kararının gerekçesi aşağıdakilerden hangisi olabilir?",
           ["Ece'nin planında konunun farklı olması", "Kaan'ın planında etkinlik türü belirtilmemesi", "Ece'nin planında hedef kitle, zaman, yer ve değerlendirmenin de bulunması", "Kaan'ın planının daha çok malzeme gerektirmesi"], "C", "zor", "Tip3k", "görselli + karşılaştırma", "belge", f"gorseller/{T}_14.svg", "a",
           "Bir etkinlik planında konu, hedef kitle, etkinlik türü, zaman, yer ve değerlendirme yöntemi bulunmalıdır.", "Kaan'ın planında hedef kitle, tarih, yer ve değerlendirme yoktur. Ece'nin planı bunları içerir. Cevap C.",
           {"A": "İki planın konusu da heyelandır.", "B": "Kaan'ın planında etkinlik türü (afiş) vardır.", "D": "Malzeme bilgisi iki planda da yoktur."}, cizim=cz("karşılaştırma", "İki etkinlik planı", "kod (svg)")))

yaz_set(KAZ, T, BAS + "Test 03", OC, S, G)
