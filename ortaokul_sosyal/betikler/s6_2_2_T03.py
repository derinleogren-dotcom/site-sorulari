from s6_2_2_ortak import *
G = {}; S = []; T = "T03"
IKLIM = {0: "Karadeniz iklimi", 1: "Akdeniz iklimi", 2: "Geçiş iklimi", 3: "Karasal iklim"}

G[f"{T}_01"] = vv("V01", bant=IKLIM, isaret=N(4))
S.append(Q("Haritada Türkiye'deki iklim tipleri renklerle, bazı yerler de numaralarla gösterilmiştir.\n\n4 numaralı yerin bulunduğu iklim tipinde aşağıdaki doğal bitki örtülerinden hangisi yaygındır?",
           ["Bozkır", "Gür ormanlar", "Maki", "Kızılçam ormanları"], "A", "orta", "Tip4b", "görselli + yorum", "harita", f"gorseller/{T}_01.svg", "b",
           "Karasal iklimde yaz kuraklığı nedeniyle bozkır yaygındır.", "4 numaralı yer krem renkli karasal iklim alanındadır. Yazlar kurak geçtiği için ilkbaharda yeşerip yazın kuruyan bozkır yaygındır. Cevap A.",
           {"B": "Gür ormanlar her mevsim yağışlı Karadeniz ikliminde görülür.", "C": "Maki Akdeniz ikliminin bitki örtüsüdür.", "D": "Kızılçam ormanları Akdeniz kıyılarında yaygındır."}, cizim=cz("harita", "İklim tipleri (V01)")))

G[f"{T}_02"] = vv("V09", isaret=N(8), bant={0: "Doğal çevre", 1: "Beşerî çevre"})
S.append(Q("Görselde bazı çevre ögeleri numaralı kartlarla verilmiştir.\n\nKartlardaki ögelerden hangisi insanların ulaşım ihtiyacını karşılamak için yaptığı bir beşerî ögedir?",
           ["4", "1", "3", "8"], "A", "kolay", "Tip2a", "görselli + tanıma", "kart", f"gorseller/{T}_02.svg", "a",
           "Ulaşım araçları ve yolları insanların yaptığı beşerî ögelerdir.", "4 numaralı kartta tren vardır; insanlar ulaşım için yapmıştır. Cevap A.",
           {"B": "1 numaralı kartta doğal bir öge olan dağ vardır.", "C": "Akarsu doğal bir ögedir; insan yapımı değildir.", "D": "Cami beşerîdir ama ibadet için yapılmıştır."}, cizim=cz("kartlar", "Çevre ögeleri (V09)")))

G[f"{T}_03"] = vv("V05", isaret={0: "1", 1: "2", 2: "3", 3: "K", 4: "L", 5: "M"}, bant={0: "", 1: "", 2: ""})
S.append(Q("Görselde 1 numaralı kartta ahşap ev, 2 numaralı kartta taş ev, 3 numaralı kartta cumbalı konak gösterilmiştir. Haritada da bazı yerler K, L ve M harfleriyle işaretlenmiştir.\n\nOrmanların geniş yer kapladığı yerde yaygın olan konut türü ve bu yerin harita üzerindeki harfi aşağıdakilerin hangisinde birlikte verilmiştir?",
           ["1 · K", "2 · M", "2 · K", "3 · L"], "A", "orta", "Tip2c", "görselli + eşleştirme", "resim", f"gorseller/{T}_03.svg", "b",
           "Konut yapımında çevrede kolay bulunan malzeme kullanılır.", "K harfi Doğu Karadeniz'dedir; burada ormanlar geniştir ve ahşap evler (1) yaygındır. Cevap A.",
           {"B": "Ormanlık yerlerde taş ev değil ahşap ev yaygındır.", "C": "Taş ev ağacın az, taşın bol olduğu yerlerde yaygındır.", "D": "L İç Anadolu ile Doğu Anadolu arasındadır; geniş ormanlar yoktur."}, cizim=cz("kartlar + harita", "Konut türleri (V05)")))

G[f"{T}_04"] = vv("V07", isaret=N(4))
S.append(Q("Şemada doğal ortamlar ile bu ortamlardan yararlanılarak yapılan ekonomik faaliyetler eşleştirilmiştir. 4 numaralı satırdaki boş kutu tamamlanacaktır.\n\nBoş kutuya aşağıdakilerden hangisi yazılmalıdır?",
           ["Kerestecilik", "Balıkçılık", "Seracılık", "Deniz taşımacılığı"], "A", "kolay", "Tip3i", "görselli + tamamlama", "şema", f"gorseller/{T}_04.svg", "b",
           "Ormanlar kereste ve mobilya için hammadde sağlar.", "4 numaralı satırda orman vardır. Ormandan elde edilen ağaçlar kerestecilikte kullanılır. Cevap A.",
           {"B": "Balıkçılık deniz, göl ve akarsularda yapılır.", "C": "Seracılık ılık kıyılarda yapılır.", "D": "Deniz taşımacılığı kıyılarla ilgilidir; 3. satırda gösterilmiştir."}, cizim=cz("şema", "Ortam-faaliyet (V07)")))

G[f"{T}_05"] = tablo_svg(["İl", "Yükselti", "Ocak ayı sıcaklığı", "Nüfus"], [["K", "10 m", "9 °C", "Yoğun"], ["L", "1100 m", "0 °C", "Orta"], ["M", "1900 m", "−10 °C", "Seyrek"]], genis=[160, 260, 320, 260], ust="Üç ilin bazı özellikleri")
S.append(Q("Tabloda K, L ve M illerinin yükseltisi, ocak ayı ortalama sıcaklığı ve nüfus durumu verilmiştir.\n\nTabloya göre aşağıdakilerden hangisi söylenebilir?",
           ["Yükselti arttıkça kış sıcaklığı ve nüfus yoğunluğu azalmaktadır.", "Yükselti arttıkça nüfus yoğunluğu da artmaktadır.", "Kış sıcaklığı yükseltiden hiç etkilenmemektedir.", "En yüksek ilde nüfus en yoğundur."], "A", "orta", "Tip5c", "tablolu + çıkarım", "tablo", f"gorseller/{T}_05.svg", "b",
           "Yükselti arttıkça sıcaklık düşer; sert iklim nüfusu azaltır.", "K'den M'ye yükselti artarken ocak sıcaklığı 9 °C'den −10 °C'ye düşmüş, nüfus yoğundan seyreğe geçmiştir. Cevap A.",
           {"B": "Yükselti arttıkça nüfus seyrekleşmiştir.", "C": "Yükselti arttıkça sıcaklık düşmüştür.", "D": "En yüksek il M'dir ve nüfusu seyrektir."}, cizim=cz("tablo", "Yükselti-sıcaklık-nüfus", "kod (svg)")))

G[f"{T}_06"] = balonlar([("Zeynep", "Bizim ilçede kışlar ılık geçer. Seralarda domates ve biber yetiştiririz.", dict(kiz=True, giysi=PAL[1], sac=2)),
                         ("Kaan", "Bizim köyde kar aylarca yerde kalır. Geçimimizi hayvancılıkla sağlarız.", dict(giysi=PAL[0], sac=1))])
S.append(Q("Görselde Zeynep ve Kaan'ın yaşadıkları yerleri anlattıkları konuşmalar verilmiştir.\n\nBu konuşmalara göre aşağıdakilerden hangisi söylenebilir?",
           ["Zeynep Akdeniz kıyısında, Kaan Doğu Anadolu'da yaşıyor olabilir.", "Zeynep Doğu Anadolu'da, Kaan Akdeniz kıyısında yaşıyor olabilir.", "İkisinin yaşadığı yerin iklimi aynıdır.", "Kaan'ın köyünde seracılık yaygındır."], "A", "orta", "Tip3k", "görselli + çıkarım", "konuşma", f"gorseller/{T}_06.svg", "b",
           "İklim, yapılan ekonomik faaliyeti etkiler.", "Ilık kış ve seracılık Akdeniz kıyılarına; uzun süren kar ve hayvancılık Doğu Anadolu'ya uygundur. Cevap A.",
           {"B": "Yerler yer değiştirmiştir.", "C": "Biri ılık, diğeri karlı kışlardan söz etmektedir.", "D": "Kaan hayvancılık yaptıklarını söylemiştir."}, cizim=cz("konuşma balonu", "İki farklı yer", "kod (svg)")))

S.append(Q("Türkiye'de nüfusun yoğun olduğu yerlerle ilgili şu bilgiler verilmiştir:\n\nI. Ulaşım olanakları gelişmiştir.\nII. Yükselti çok fazladır.\nIII. İş olanakları fazladır.\n\nBu bilgilerden hangileri doğrudur?",
           ["Yalnız I", "I ve II", "II ve III", "I ve III"], "D", "orta", "Tip1", "öncüllü + ilişki", "metin", None, "b",
           "Nüfus, ulaşımın kolay ve iş olanaklarının fazla olduğu yerlerde yoğunlaşır.", "Kolay ulaşım (I) ve iş olanakları (III) nüfusu çeker. Yükseltinin fazla olması (II) nüfusu azaltır. Cevap D.",
           {"A": "III de doğrudur.", "B": "II nüfusu azaltan bir etkendir.", "C": "II nüfusu azaltan bir etkendir."}))

S.append(Q("Karadeniz kıyılarında dağlar kıyıya paralel uzanır ve yağış bol olur.\n\nAşağıdakilerden hangisi Karadeniz kıyılarının doğal çevre özelliklerinden biri DEĞİLDİR?",
           ["Yazların sıcak ve kurak geçmesi", "Her mevsim yağış alması", "Geniş ormanlarla kaplı olması", "Dağların kıyıya yakın uzanması"], "A", "kolay", "Tip3a", "olumsuz + bilgi", "metin", None, "a",
           "Karadeniz ikliminde her mevsim yağış görülür.", "Karadeniz kıyılarında yazlar da yağışlıdır; sıcak ve kurak yaz Akdeniz iklimine aittir. Cevap A.",
           {"B": "Karadeniz kıyıları her mevsim yağış alır.", "C": "Bol yağış ormanları geliştirmiştir.", "D": "Dağlar kıyıya paralel ve yakındır."}, kok_tipi="olumsuz"))

G[f"{T}_09"] = kartlar([("1", "Deprem → Binaları depreme dayanıklı yapmak", {}), ("2", "Sel → Evleri dere yataklarından uzağa kurmak", {}), ("3", "Heyelan → Yamaçlara ağaç dikmek", {}), ("4", "Çığ → Evleri karlı ve dik yamaçların altına kurmak", {})], sutun=2, numara=False, baslik="Doğal afet → Önlem")
S.append(Q("Görseldeki kartlarda bazı doğal afetler ve bu afetlere karşı alınabilecek önlemler verilmiştir.\n\nHangi kartta önerilen önlem yanlıştır?",
           ["4", "1", "2", "3"], "A", "orta", "Tip3h", "görselli + hata bulma", "kart", f"gorseller/{T}_09.svg", "b",
           "Yerleşme yerleri doğal afet tehlikesi dikkate alınarak seçilmelidir.", "Çığ karlı ve dik yamaçlardan kopan kar kütlesidir. Evleri bu yamaçların altına kurmak tehlikeyi artırır. Cevap A.",
           {"B": "Dayanıklı binalar depremde can kaybını azaltır.", "C": "Dere yatağından uzak durmak selden korur.", "D": "Ağaç kökleri toprağı tutar, heyelanı azaltır."}, cizim=cz("kartlar", "Afet-önlem kartları", "kod (svg)")))

S.append(Q("Akdeniz kıyılarında kışlar ılık geçtiği için seracılık ve turunçgil tarımı yaygındır.\n\nAkdeniz kıyılarında kışlar soğuk ve karlı geçseydi aşağıdakilerden hangisi beklenirdi?",
           ["Seracılığın ve turunçgil tarımının gerilemesi", "Çay tarımının yaygınlaşması", "Yaz aylarında deniz turizminin bitmesi", "Deniz taşımacılığının artması"], "A", "orta", "Tip3c", "bağlam + varsayım", "metin", None, "b",
           "Tarım ürünleri belirli sıcaklık koşullarında yetişir.", "Turunçgiller dona dayanıksızdır; soğuk kışlar bu ürünleri ve seracılığı zorlaştırır. Cevap A.",
           {"B": "Çay için bol ve her mevsime dağılmış yağış gerekir.", "C": "Kışın soğuk olması yaz turizmini bitirmez.", "D": "Deniz taşımacılığı kış sıcaklığına bağlı değildir."}))

S.append(Q("Eski çağlardan beri insanlar köy ve şehirleri genellikle akarsu kenarlarına ve verimli ovalara kurmuştur.\n\nBunun nedeni en iyi hangi seçenekte açıklanmıştır?",
           ["Akarsular içme ve sulama suyu sağlamış, verimli ovalar da tarım yapmayı ve beslenmeyi kolaylaştırmıştır.", "Akarsular su sağlamış ve ovalar tarıma uygun olmuştur; ayrıca bu yerlerde hiçbir zaman sel ya da taşkın yaşanmamıştır.", "Ovalarda yükselti fazla olduğu için kışlar soğuk geçmiş, bu da hayvancılık için uygun bir ortam oluşturmuştur.", "Akarsu kenarlarında ormanlar çok geniş olduğu için evler yalnızca ağaçtan yapılabilmiş ve bu yerler tercih edilmiştir."], "A", "zor", "Tip3f", "uzun şıklı + bağlam", "metin", None, "b",
           "Su ve verimli toprak yerleşmeyi çeken doğal etkenlerdir.", "Akarsular su ihtiyacını karşılar; verimli ovalar tarıma uygundur. Bu yüzden yerleşmeler buralarda kurulmuştur. Cevap A.",
           {"B": "İlk bölüm doğrudur ama akarsu kenarlarında sel ve taşkın yaşanabilir.", "C": "Ovalar alçak ve düzdür.", "D": "Bu yerleri çekici kılan, orman değil su ve verimli topraktır."}))

S.append(Q("Bir yerin deniz seviyesine göre ne kadar yüksekte olduğu bir kavramla ifade edilir.\n\nBu kavram aşağıdakilerden hangisidir?",
           ["Yükselti", "Eğim", "Engebe", "Kıyı"], "A", "kolay", "Tip4a", "bağlam + kavram", "metin", None, "a",
           "Yükselti, deniz seviyesine göre yüksekliktir.", "Bir yerin deniz seviyesinden yüksekliği yükseltidir. Cevap A.",
           {"B": "Eğim, arazinin dikliğidir.", "C": "Engebe, arazinin inişli çıkışlı olmasıdır.", "D": "Kıyı, kara ile denizin birleştiği yerdir."}))

G[f"{T}_13"] = sutun_grafik("Bir dağ köyünün nüfusu", ["1980", "2000", "2020"], [900, 600, 250], eksen="Kişi sayısı", ymax=1000, adim=200, deger_yaz=True)
S.append(Q("Grafikte Doğu Anadolu'daki bir dağ köyünün nüfusu verilmiştir.\n\nGrafikteki değişimin en olası nedeni aşağıdakilerden hangisidir?",
           ["İş olanaklarının az olması nedeniyle şehirlere göç edilmesi", "Köye çok sayıda fabrika kurulması", "Köyün ikliminin her yıl daha da ılımanlaşması", "Köye yeni bir üniversite açılması"], "A", "orta", "Tip5a", "grafikli + yorum", "grafik", f"gorseller/{T}_13.svg", "b",
           "İş olanaklarının az olduğu yerlerden şehirlere göç edilir.", "Köy nüfusu 900'den 250'ye düşmüştür. Engebeli ve soğuk dağ köylerinde iş olanakları azdır; insanlar şehirlere göç etmiştir. Cevap A.",
           {"B": "Fabrika iş olanağı yaratır, nüfusu artırır.", "C": "Ilıman iklim nüfusu azaltmaz.", "D": "Üniversite nüfusu artırır."}, cizim=cz("sütun grafiği", "Köy nüfusu", "kod (svg)")))

G[f"{T}_14"] = kavram("Yaylacılık", [("Yer şekli", "Yüksek dağ yamaçları"), ("Mevsim", "Yaz"), ("Ekonomik faaliyet", "Hayvancılık"), ("Konut", "?")])
S.append(Q("Görseldeki kavram haritasında yaylacılıkla ilgili bilgiler verilmiştir. \"Konut\" dalı boş bırakılmıştır.\n\nBu dala aşağıdakilerden hangisi yazılmalıdır?",
           ["Geçici yayla evleri ve çadırlar", "Çok katlı apartmanlar", "Seralar", "Fabrika lojmanları"], "A", "kolay", "Tip3g", "görselli + tamamlama", "şema", f"gorseller/{T}_14.svg", "b",
           "Yaylacılık, yazın hayvanların yüksek ve serin otlaklara çıkarılmasıdır.", "Yaylada yalnızca yaz aylarında kalındığı için kalıcı yapılar yerine geçici yayla evleri ve çadırlar kullanılır. Cevap A.",
           {"B": "Apartmanlar şehirlerde yapılır.", "C": "Seralar ılık kıyılarda tarım için kurulur.", "D": "Lojmanlar fabrikaların yanında yapılır."}, cizim=cz("kavram haritası", "Yaylacılık", "kod (svg)")))

anahtar(S, oto_anahtar(2203, {6: "D"}))
yaz_set(KAZ, T, BAS + "Test 03", OC, S, G)
