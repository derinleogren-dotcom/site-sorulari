from s6_2_2_ortak import *
G = {}; S = []; T = "T06"

G[f"{T}_01"] = vv("V04", isaret=N(4), bant={0: "", 1: "", 2: "", 3: ""})
S.append(Q("Görseldeki numaralı panellerde farklı yerler gösterilmiştir.\n\nHangi panelde insanların doğal çevreyi en çok değiştirdiği görülmektedir?",
           ["4", "1", "2", "3"], "A", "orta", "Tip3e", "görselli + kavram", "resim", f"gorseller/{T}_01.svg", "b",
           "Şehirleşme ve sanayi doğal çevreyi büyük ölçüde değiştirir.", "4 numaralı panelde doğal çevrenin yerini apartmanlar ve fabrika almıştır; değişim en fazladır. Cevap A.",
           {"B": "1 numaralı panelde tek bir ev ve otlayan koyunlar vardır; doğal çevre büyük ölçüde korunmuştur.", "C": "2 numaralı panelde tarla vardır ama çevre kırsal görünümünü korumuştur.", "D": "3 numaralı panelde kıyı ve deniz doğal görünümünü korumaktadır."}, cizim=cz("2x2 panel", "Dört ortam (V04)")))

G[f"{T}_02"] = vv("V09", isaret=N(8), bant={0: "Doğal çevre", 1: "Beşerî çevre"})
S.append(Q("Görselde bazı çevre ögeleri numaralı kartlarla verilmiştir. Bir öğrenci, elektrik üretmek için üzerine baraj yapılabilecek doğal bir ögeyi seçecektir.\n\nÖğrenci hangi kartı seçmelidir?",
           ["3", "6", "4", "8"], "A", "kolay", "Tip2a", "görselli + tanıma", "kart", f"gorseller/{T}_02.svg", "b",
           "Akarsuların önüne barajlar yapılarak elektrik üretilir.", "3 numaralı kartta akarsu vardır; akarsuların önüne baraj yapılarak elektrik üretilir. Cevap A.",
           {"B": "6 numaralı kartta apartman vardır; beşerî bir ögedir.", "C": "4 numaralı kartta tren vardır; beşerî bir ögedir.", "D": "8 numaralı kartta cami vardır; beşerî bir ögedir."}, cizim=cz("kartlar", "Çevre ögeleri (V09)")))

G[f"{T}_03"] = vv("V05", isaret={0: "1", 1: "2", 2: "3", 3: "K", 4: "L", 5: "M"}, bant={0: "", 1: "", 2: ""})
S.append(Q("Görselde 1 numaralı kartta ahşap ev, 2 numaralı kartta taş ev, 3 numaralı kartta cumbalı konak gösterilmiştir. Haritadaki K, L ve M harfleri bu evlerin görüldüğü bazı yerleri göstermektedir.\n\n2 numaralı kartta gösterilen evlerin yaygın olduğu yerlerde aşağıdaki doğal koşullardan hangisi beklenir?",
           ["Ağacın az, taşın bol bulunması", "Ormanların çok geniş yer kaplaması", "Her mevsim bol yağış alınması", "Kıyıların uzun kumsallarla kaplı olması"], "A", "orta", "Tip4b", "görselli + yorum", "resim", f"gorseller/{T}_03.svg", "b",
           "Konutlar çevrede kolay bulunan malzemeyle yapılır.", "Taş evler ağacın az, taşın bol olduğu yerlerde yaygındır. Cevap A.",
           {"B": "Ormanlık yerlerde ahşap evler yaygındır.", "C": "Her mevsim yağışlı yerlerde ormanlar ve ahşap evler yaygındır.", "D": "Kumsal, ev yapım malzemesini açıklamaz."}, cizim=cz("kartlar + harita", "Konut türleri (V05)")))

G[f"{T}_04"] = vv("V07", isaret=N(4))
S.append(Q("Şemada doğal ortamlar ile bu ortamlarda yapılan ekonomik faaliyetler eşleştirilmiştir. 1 numaralı satırda dağlık alan ile hayvancılık eşleştirilmiştir.\n\nBu eşleştirmenin nedeni aşağıdakilerden hangisidir?",
           ["Engebeli yerlerde tarım alanı az, otlaklar geniştir.", "Dağlık yerlerde düz ve geniş tarlalar bulunur.", "Dağlık yerlerde büyük limanlar kurulur.", "Dağlık yerlerde kışlar çok ılık geçer."], "A", "kolay", "Tip3b", "görselli + çıkarım", "şema", f"gorseller/{T}_04.svg", "b",
           "Engebeli ve yüksek yerlerde otlaklara dayalı hayvancılık yaygındır.", "Dağlık alanlarda düz tarım alanı azdır; geniş otlaklar hayvan beslemeye uygundur. Cevap A.",
           {"B": "Düz ve geniş tarlalar ovalarda bulunur.", "C": "Limanlar kıyılarda kurulur.", "D": "Yükselti arttıkça kışlar soğuklaşır."}, cizim=cz("şema", "Ortam-faaliyet (V07)")))

G[f"{T}_05"] = vv("V11", bant=V11B, kutu=[(1350, 232, 220, 50, "Şehir", True, 38), (1350, 502, 220, 50, "Köy", True, 38)])
S.append(Q("Grafikte Türkiye'de şehirlerde (turuncu) ve köylerde (yeşil) yaşayanların toplam nüfus içindeki yaklaşık oranları gösterilmiştir.\n\nGrafiğe göre köylerde yaşayanların oranı 1950'de yaklaşık yüzde kaçtı ve 2023'te yüzde kaça düştü?",
           ["%75'ten %7'ye", "%25'ten %93'e", "%75'ten %35'e", "%65'ten %7'ye"], "A", "orta", "Tip5a", "grafikli + okuma", "grafik", f"gorseller/{T}_05.svg", "a",
           "Köyde yaşayanların oranı, 100'den şehirde yaşayanların oranı çıkarılarak bulunur.", "Yeşil bölüm 1950'de yaklaşık %75 (100 − 25), 2023'te yaklaşık %7'dir (100 − 93). Cevap A.",
           {"B": "Bunlar şehirde yaşayanların oranlarıdır.", "C": "%35, 2000 yılındaki köy oranıdır.", "D": "%65, 2000 yılındaki şehir oranıdır."}, cizim=cz("yığılmış sütun", "Şehir-köy nüfusu (V11)")))

G[f"{T}_06"] = tablo_svg(["Şehir", "Yükselti", "Ocak ayı ortalama sıcaklığı"], [["Erzurum", "Yaklaşık 1850 m", "Yaklaşık −9 °C"], ["İzmir", "Yaklaşık 25 m", "Yaklaşık 9 °C"]], genis=[240, 340, 420], ust="İki şehrin karşılaştırılması")
S.append(Q("Tabloda Erzurum ve İzmir'in yükseltisi ile ocak ayı ortalama sıcaklığı verilmiştir.\n\nTabloya göre iki şehir arasındaki sıcaklık farkının en önemli nedeni aşağıdakilerden hangisidir?",
           ["Erzurum'un yükseltisinin çok fazla olması", "İzmir'in yükseltisinin Erzurum'dan fazla olması", "Erzurum'un deniz kıyısında bulunması", "İzmir'de kışların karlı geçmesi"], "A", "orta", "Tip5c", "tablolu + çıkarım", "tablo", f"gorseller/{T}_06.svg", "b",
           "Yükselti arttıkça sıcaklık düşer.", "Erzurum'un yükseltisi yaklaşık 1850 m, İzmir'inki 25 m'dir. Yükseltinin fazla olması Erzurum'un çok soğuk olmasına yol açar. Cevap A.",
           {"B": "İzmir'in yükseltisi daha azdır.", "C": "Erzurum kıyıda değildir.", "D": "İzmir'de ocak ortalaması 9 °C'dir; kışlar ılıktır."}, cizim=cz("tablo", "Erzurum-İzmir", "kod (svg)")))

S.append(Q("Bir akarsuyun kenarına kurulan şehirle ilgili şu ifadeler verilmiştir:\n\nI. Su ihtiyacı kolayca karşılanabilir.\nII. Aşırı yağışlarda sel tehlikesi yaşanabilir.\nIII. Akarsu kenarında olduğu için kar yağışı hiç görülmez.\n\nBu ifadelerden hangileri doğrudur?",
           ["Yalnız I", "Yalnız III", "I ve II", "II ve III"], "C", "orta", "Tip1", "öncüllü + ilişki", "metin", None, "b",
           "Akarsular yerleşmeye su sağlar ama sel tehlikesi de oluşturabilir.", "Akarsu su sağlar (I); aşırı yağışta taşabilir (II). Kar yağışı akarsuya değil iklime bağlıdır (III yanlış). Cevap C.",
           {"A": "II de doğrudur.", "B": "Kar yağışı akarsuya bağlı değildir.", "D": "III yanlıştır."}))

S.append(Q("İnsanlar ihtiyaçlarını karşılamak için zaman zaman doğal çevreyi değiştirir.\n\nAşağıdakilerden hangisi doğal çevreyi değiştiren bir insan etkinliği DEĞİLDİR?",
           ["Kışın kalın giysiler giymek", "Orman alanlarını yerleşime açmak", "Akarsuların önüne baraj yapmak", "Dağları delerek tünel açmak"], "A", "kolay", "Tip3a", "olumsuz + kavram", "metin", None, "b",
           "Doğal çevreyi değiştirme, çevrenin görünümünü ve yapısını değiştirmektir.", "Kalın giysi giymek iklime uyumdur; doğal çevreyi değiştirmez. Cevap A.",
           {"B": "Ormanları yerleşime açmak doğal çevreyi değiştirir.", "C": "Baraj akarsuyu ve vadiyi değiştirir.", "D": "Tünel dağın yapısını değiştirir."}, kok_tipi="olumsuz"))

G[f"{T}_09"] = balonlar([("Ece", "Bir yerin kalabalık olması yalnızca doğal koşullara bağlıdır.", dict(kiz=True, giysi=PAL[1], sac=2)),
                         ("Can", "Nüfusun dağılışında doğal koşulların yanında sanayi ve ulaşım gibi beşerî etkenler de etkilidir.", dict(giysi=PAL[0], sac=1))])
S.append(Q("Görselde Ece ve Can'ın nüfusun dağılışı hakkındaki görüşleri verilmiştir.\n\nHangi öğrencinin görüşü doğrudur ve aşağıdaki örneklerden hangisi bu görüşü destekler?",
           ["Can · İstanbul'un kalabalık olmasında sanayi ve ticaretin etkili olması", "Ece · İstanbul'un kalabalık olmasında sanayi ve ticaretin etkili olması", "Ece · Zonguldak'ın madencilik sayesinde kalabalık olması", "Can · Yüksek dağların nüfusu çok artırması"], "A", "orta", "Tip4d", "görselli + değerlendirme", "konuşma", f"gorseller/{T}_09.svg", "b",
           "Nüfus dağılışında hem doğal hem beşerî etkenler rol oynar.", "Can'ın görüşü doğrudur. İstanbul'un kalabalık olmasında sanayi ve ticaret gibi beşerî etkenler etkilidir. Cevap A.",
           {"B": "Bu örnek Ece'yi değil, Can'ı destekler.", "C": "Madencilik beşerî bir etkendir; Ece'nin görüşünü çürütür.", "D": "Yüksek dağlar nüfusu azaltır."}, cizim=cz("konuşma balonu", "Nüfus görüşleri", "kod (svg)")))

S.append(Q("Doğu Anadolu'da yazın yüksek yerlerdeki gür otlaklarda büyükbaş ve küçükbaş hayvanlar otlatılır.\n\nBu yaz otlakları olmasaydı aşağıdakilerden hangisi beklenirdi?",
           ["Hayvancılığın gerilemesi", "Seracılığın gelişmesi", "Kışların ılımanlaşması", "Nüfusun hızla artması"], "A", "orta", "Tip3c", "bağlam + varsayım", "metin", None, "b",
           "Doğal kaynaklar ekonomik faaliyetlerin temelidir.", "Hayvancılık otlaklara bağlıdır; otlaklar olmasaydı hayvancılık gerilerdi. Cevap A.",
           {"B": "Seracılık için ılık kış gerekir.", "C": "Otlaklar iklimi değiştirmez.", "D": "Geçim kaynağının azalması nüfusu artırmaz."}))

S.append(Q("Çukurova, Akdeniz kıyısında nüfusu yoğun bir yerdir.\n\nÇukurova'da nüfusun yoğun olmasının nedenini en iyi açıklayan ifade aşağıdakilerden hangisidir?",
           ["Geniş ve verimli ovası, ılıman iklimi ve tarıma dayalı sanayisi iş olanağı yaratmış, nüfusu çekmiştir.", "Yükseltisinin çok fazla olması ve kışların uzun geçmesi nedeniyle tarım yapılamamış, insanlar sanayide çalışmıştır.", "Her mevsim yağışlı olması nedeniyle çay ve fındık tarımı gelişmiş, bu da bölgeye çok sayıda insan çekmiştir.", "Geniş ve verimli ovası tarımı geliştirmiştir; ancak ovada hiç sanayi kuruluşu olmadığı için nüfus yalnızca tarımla artmıştır."], "A", "zor", "Tip3f", "uzun şıklı + bağlam", "metin", None, "b",
           "Verimli ova, uygun iklim ve sanayi nüfusu çeker.", "Çukurova geniş ve verimli bir ovadır, iklimi ılımandır. Tarım ve tarıma dayalı sanayi (örneğin pamuk-tekstil) iş olanağı yaratmıştır. Cevap A.",
           {"B": "Çukurova alçak bir ovadır; kışları ılıktır.", "C": "Çay ve fındık Karadeniz'de yetişir.", "D": "Verimli ova doğru bir etkendir ama Çukurova'da tarıma dayalı sanayi de gelişmiştir."}))

S.append(Q("İnsanların toplu olarak yaşadığı köy, kasaba ve şehir gibi yerler bir kavramla ifade edilir.\n\nBu kavram aşağıdakilerden hangisidir?",
           ["Yerleşme", "Göç", "Bitki örtüsü", "İklim"], "A", "kolay", "Tip4a", "bağlam + kavram", "metin", None, "a",
           "Yerleşme, insanların yaşadığı köy, kasaba ve şehirlerdir.", "Köy, kasaba ve şehir yerleşme türleridir. Cevap A.",
           {"B": "Göç, insanların yer değiştirmesidir.", "C": "Bitki örtüsü doğal çevre ögesidir.", "D": "İklim uzun süreli hava koşullarıdır."}))

G[f"{T}_13"] = sutun_grafik("Bir ovada sulanan tarım alanı", ["2000", "2010", "2020"], [40, 90, 150], eksen="Bin dekar", ymax=160, adim=40, deger_yaz=True)
S.append(Q("Grafikte bir ovada sulanan tarım alanının yıllara göre değişimi verilmiştir.\n\nGrafikteki artışın en olası nedeni aşağıdakilerden hangisidir?",
           ["Yakındaki akarsu üzerine baraj ve sulama kanalları yapılması", "Ovada yağışın tamamen kesilmesi", "Ovanın yükseltisinin zamanla artması", "Ovadaki tarlaların fabrikalara dönüştürülmesi"], "A", "orta", "Tip5d", "grafikli + yorum", "grafik", f"gorseller/{T}_13.svg", "b",
           "İnsanlar barajlar ve kanallarla doğal çevreyi değiştirerek tarımı geliştirir.", "Sulanan alan 40'tan 150 bin dekara çıkmıştır. Bu artış baraj ve sulama kanallarıyla mümkün olur. Cevap A.",
           {"B": "Yağış kesilirse sulama için su bulmak zorlaşır.", "C": "Yükselti kısa sürede değişmez.", "D": "Tarlaların fabrikaya dönüşmesi tarım alanını azaltır."}, cizim=cz("sütun grafiği", "Sulanan alan", "kod (svg)")))

G[f"{T}_14"] = akis([("1", "Bol yağış"), ("2", "Eğimli yamaç"), ("3", "?"), ("4", "Evler zarar görür")], yon='yatay')
S.append(Q("Görseldeki akışta bir doğal afetin oluşumu ve sonucu gösterilmiştir. Üçüncü kutu boş bırakılmıştır.\n\nBoş kutuya aşağıdakilerden hangisi yazılmalıdır?",
           ["Heyelan", "Kuraklık", "Deprem", "Kum fırtınası"], "A", "kolay", "Tip3i", "görselli + tamamlama", "şema", f"gorseller/{T}_14.svg", "b",
           "Heyelan, bol yağışla ıslanan eğimli yamaçlarda toprağın kaymasıdır.", "Bol yağış ve eğimli yamaç birlikte toprak kaymasına, yani heyelana yol açar; heyelan evlere zarar verir. Cevap A.",
           {"B": "Kuraklık yağışın az olmasıyla ilgilidir.", "C": "Deprem yağışla oluşmaz.", "D": "Kum fırtınası kurak yerlerde görülür."}, cizim=cz("akış", "Heyelan oluşumu", "kod (svg)")))

anahtar(S, oto_anahtar(2206, {6: "C"}))
yaz_set(KAZ, T, BAS + "Test 06", OC, S, G)
