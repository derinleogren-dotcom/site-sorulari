from s5_2_3_ortak import *
G = {}; S = []; T = "T01"

G[f"{T}_01"] = vv("V01", bant={0: "Öğretmen", 1: "Emre", 2: "Elif", 3: "Can"})
S.append(Q("Görselde bir sınıfta yapılan tatbikat verilmiştir.\n\nBu tatbikat en çok hangi afetin etkilerini azaltmaya yöneliktir?",
           ["Deprem", "Sel", "Orman yangını", "Çığ"], "A", "kolay", "Tip4a", "görselli", "resim", f"gorseller/{T}_01.svg", "b",
           "Deprem anında sıraların yanında ya da altında çök-kapan-tutun hareketi yapılır.", "Öğrenciler sıraların yanında çömelip başlarını korumaktadır. Bu, deprem anında yapılan çök-kapan-tutun hareketidir. Cevap A.",
           {"B": "Selde yüksek ve güvenli bir yere çıkılır.", "C": "Yangında bina hızla boşaltılır, çömelmek yetmez.", "D": "Çığ dağlık ve karlı yerlerde görülür."}, cizim=cz("sahne", "Sınıfta deprem tatbikatı (V01)")))

G[f"{T}_02"] = vv("V03", isaret=N8)
S.append(Q("Görselde bir deprem çantası ve çevresinde numaralandırılmış nesneler verilmiştir.\n\nNumaralı nesnelerden hangileri deprem çantasına konulması GEREKMEYEN nesnelerdir?",
           ["1 ve 4", "2 ve 5", "3 ve 6", "7 ve 8"], "D", "kolay", "Tip3a", "görselli + olumsuz", "resim", f"gorseller/{T}_02.svg", "a",
           "Deprem çantasında su, yiyecek, fener, pil, düdük ve ilk yardım malzemesi bulunur.", "7 numaralı oyuncak araba ve 8 numaralı top afet anında ihtiyaç duyulan nesneler değildir. Matara (1), fener (2), ilk yardım çantası (3), pil (4), konserve (5) ve düdük (6) çantada bulunmalıdır. Cevap D.",
           {"A": "Su ve pil gereklidir.", "B": "Fener ve konserve gereklidir.", "C": "İlk yardım çantası ve düdük gereklidir."}, kok_tipi="olumsuz", cizim=cz("düzenek", "Deprem çantası ve 8 nesne (V03)")))

G[f"{T}_03"] = vv("V05", bant={0: "1. aşama", 1: "2. aşama", 2: "3. aşama", 3: "4. aşama"})
S.append(Q("Görselde bir öğrenci grubunun hazırladığı farkındalık etkinliğinin aşamaları sırasıyla gösterilmiştir.\n\nBuna göre 4. aşamada yapılan iş aşağıdakilerden hangisi olabilir?",
           ["Etkinliğin konusunu ve amacını belirlemek", "Afiş için resim ve yazıları hazırlamak", "Hazırlanan sunumu okul salonunda yapmak", "Katılanların görüşlerini panoda toplamak"], "D", "orta", "Tip3i", "görselli + sıralama", "şema", f"gorseller/{T}_03.svg", "c",
           "Bir etkinlik plan, hazırlık, uygulama ve değerlendirme aşamalarıyla yürütülür.", "1. aşamada kitap (plan), 2. aşamada boya paleti (hazırlık), 3. aşamada sahne (uygulama), 4. aşamada not panosu (değerlendirme) vardır. Panoda görüş toplamak değerlendirmedir. Cevap D.",
           {"A": "Bu iş 1. aşamada (plan) yapılır.", "B": "Bu iş 2. aşamada (hazırlık) yapılır.", "C": "Bu iş 3. aşamada (uygulama) yapılır."}, cizim=cz("akış", "Etkinlik aşamaları (V05)")))

G[f"{T}_04"] = vv("V07", isaret=N4, bant={0: "Deprem", 1: "Sel", 2: "Heyelan", 3: "Orman yangını"})
S.append(Q("Görselde bazı afetler numaralandırılmıştır. Aşağıda bu afetlerin etkilerini azaltmak için alınabilecek önlemler harflerle verilmiştir.\n\na) Yamaçları ağaçlandırmak\nb) Ormanda ateş yakmamak\nc) Binaları sağlam zemine ve dayanıklı yapmak\nd) Dere yataklarına konut yapmamak\n\nAfetler ile önlemlerin eşleştirilmesi aşağıdakilerin hangisinde doğru verilmiştir?",
           ["1-a, 2-d, 3-c, 4-b", "1-c, 2-b, 3-a, 4-d", "1-c, 2-d, 3-a, 4-b", "1-d, 2-c, 3-b, 4-a"], "C", "orta", "Tip2c", "görselli + eşleştirme", "resim", f"gorseller/{T}_04.svg", "a",
           "Her afet için farklı önlemler alınır.", "Deprem (1) için dayanıklı bina (c), sel (2) için dere yataklarına konut yapmamak (d), heyelan (3) için ağaçlandırma (a), orman yangını (4) için ateş yakmamak (b). Cevap C.",
           {"A": "Ağaçlandırma heyelanla, dayanıklı bina depremle ilgilidir.", "B": "Ateş yakmamak yangınla, dere yatağı selle ilgilidir.", "D": "Eşleşmelerin hepsi yanlıştır."}, cizim=cz("2×2", "Afet türleri (V07)")))

G[f"{T}_05"] = vv("V15", bant={0: "Elif", 1: "Emre", 2: "Öğretmen"})
S.append(Q("Görselde Elif ve Emre'nin hazırladıkları afişi okul panosuna astıkları an verilmiştir.\n\nAfişteki simgelere göre bu afişte,\nI. deprem çantası hazırlamanın önemi,\nII. toplanma alanının ne işe yaradığı,\nIII. sel anında yüksek yerlere çıkılması gerektiği\n\nbilgilerinden hangilerine yer verilmiş olabilir?",
           ["Yalnız I", "I ve II", "II ve III", "I, II ve III"], "B", "orta", "Tip4b", "görselli + öncüllü", "resim", f"gorseller/{T}_05.svg", "b",
           "Farkındalık afişleri kısa yazılar ve simgelerle bilgi verir.", "Afişte deprem çantası (I) ve toplanma alanı tabelası (II) simgeleri vardır; selle ilgili bir simge yoktur. Cevap B.",
           {"A": "Toplanma alanı simgesi de vardır.", "C": "Afişte selle ilgili simge yoktur.", "D": "III için afişte simge yoktur."}, cizim=cz("sahne", "Panoya afiş asma (V15)")))

G[f"{T}_06"] = vv("V21", isaret=N4, bant={0: "Afiş hazırlama", 1: "Tatbikat", 2: "Sunum", 3: "Fidan dikimi"})
S.append(Q("Görselde okullarda yapılabilecek dört farkındalık etkinliği numaralandırılmıştır.\n\nBir köyde yamaçlardan toprak kayması tehlikesi vardır. Bu tehlikenin zararını doğrudan azaltmaya yönelik etkinlik hangisidir?",
           ["1", "2", "3", "4"], "D", "kolay", "Tip4c", "görselli + bağlam", "resim", f"gorseller/{T}_06.svg", "a",
           "Ağaç kökleri toprağı tutarak heyelan tehlikesini azaltır.", "Toprak kayması heyelandır. Fidan dikimi (4) yamaçtaki toprağı tutar. Diğerleri bilgilendirme ve deprem hazırlığıdır. Cevap D.",
           {"A": "Afiş bilgilendirir ama toprağı tutmaz.", "B": "Tatbikat deprem içindir.", "C": "Sunum bilgilendirir ama toprağı tutmaz."}, cizim=cz("2×2", "Etkinlik türleri (V21)")))

G[f"{T}_07"] = vv("V14", isaret=N8, bant={0: "Okulun zemin katının tahliye krokisi"}, yazi=KZ14)
S.append(Q("Görselde bir okulun zemin katının tahliye krokisi verilmiştir. Krokideki oklar tahliye yolunu göstermektedir.\n\nKrokiye göre tahliye sırasında öğrenciler koridorda hangi yöne doğru ilerler ve nereye ulaşır?",
           [["Batıya", "Sınıflara"], ["Doğuya", "Toplanma alanına"], ["Kuzeye", "Merdivenlere"], ["Güneye", "Okul bahçesinin arkasına"]], "B", "orta", "Tip3k", "görselli + yön + sütunlu", "şema", f"gorseller/{T}_07.svg", "b",
           "Tahliye krokileri, binadan güvenle çıkış yolunu ve toplanma alanını gösterir.", "Pusulaya göre kuzey yukarıdadır. Oklar koridorda sağa, yani doğuya doğru ilerler ve çıkıştan toplanma alanına ulaşır. Cevap B.",
           {"A": "Oklar batıya değil doğuya yöneliktir.", "C": "Koridor doğu-batı yönündedir.", "D": "Oklar güneye yönelmez."}, sutun=["Yön", "Ulaşılan yer"], cizim=cz("kroki", "Tahliye krokisi (V14)")))

G[f"{T}_08"] = tablo_svg(["Plan başlığı", "Sınıfın yazdıkları"], [["Etkinliğin amacı", "Okuldaki herkesi depreme karşı bilinçlendirmek"], ["Kimlere yönelik?", "Okuldaki öğrenciler ve veliler"], ["Görevler", "Afiş: Ayşe, Sunum: Ali, Broşür: Can"], ["Gerekli malzemeler", "Karton, boya, bilgisayar"]], genis=[340, 660], ust="5-B sınıfının etkinlik planı")
S.append(Q("Tabloda 5-B sınıfının hazırladığı deprem farkındalık etkinliği planı verilmiştir. Öğretmen planın eksik olduğunu söylemiştir.\n\nBu plana aşağıdakilerden hangisinin eklenmesi gerekir?",
           ["Etkinliğin ne zaman ve nerede yapılacağı", "Depremin nasıl oluştuğunun ayrıntılı açıklaması", "Sınıftaki öğrencilerin yaş ortalaması", "Okulun hangi yıl yapıldığı"], "A", "orta", "Tip5d", "tablolu + bağlam", "tablo", f"gorseller/{T}_08.svg", "a",
           "Bir etkinlik planında amaç, hedef kitle, görevler, malzemeler, zaman ve yer bulunur.", "Planda amaç, hedef kitle, görev dağılımı ve malzemeler vardır; etkinliğin tarihi ve yeri yoktur. Cevap A.",
           {"B": "Bu bilgi plan için gerekli değildir.", "C": "Yaş ortalaması plan için gerekli değildir.", "D": "Okulun yapılış yılı planla ilgili değildir."}, cizim=cz("tablo", "Etkinlik planı", "kod (svg)")))

G[f"{T}_09"] = sutun_grafik("Toplanma alanının yerini bilen öğrenci sayısı", ["5-A", "5-B", "5-C", "5-D"], [9, 11, 24, 10], eksen="Öğrenci sayısı", ymax=28, adim=4)
S.append(Q("Grafikte bir okuldaki dört sınıfta toplanma alanının yerini bilen öğrenci sayıları verilmiştir. Her sınıfta 26 öğrenci vardır. Bu sınıflardan yalnızca birinde, toplanma alanını tanıtan bir farkındalık etkinliği yapılmıştır.\n\nGrafiğe göre etkinliğin yapıldığı sınıf ve bu sınıfta toplanma alanının yerini hâlâ bilmeyen öğrenci sayısı aşağıdakilerin hangisinde birlikte verilmiştir?",
           [["5-A", "17"], ["5-B", "15"], ["5-C", "2"], ["5-D", "16"]], "C", "zor", "Tip5c", "grafikli + çözüm + sütunlu", "grafik", f"gorseller/{T}_09.svg", "c",
           "Etkinliğin başarısı, katılanların bilgi düzeyindeki artışla değerlendirilebilir.", "5-C'de toplanma alanını bilen öğrenci sayısı (24) diğer sınıflardan çok fazladır; etkinlik burada yapılmıştır. 26 − 24 = 2 öğrenci hâlâ bilmemektedir. Cevap C.",
           {"A": "5-A'da bilen sayısı azdır.", "B": "5-B'de bilen sayısı diğerlerine yakındır.", "D": "5-D'de bilen sayısı azdır."}, sutun=["Sınıf", "Bilmeyen"], cizim=cz("sütun grafiği", "9-11-24-10", "kod (svg)")))

S.append(Q("Ece'nin sınıfı, okulda sel tehlikesine karşı bir farkındalık etkinliği yapmıştır. Etkinlik bittikten sonra öğretmen, etkinliği değerlendirmelerini istemiştir.\n\nAşağıdakilerden hangisi etkinliğin değerlendirilmesi için yapılan bir çalışmadır?",
           ["Etkinlikte kimin hangi görevi üstleneceğini belirleyip bir listeye yazmak", "Katılanlara etkinlikten ne öğrendiklerini soran kısa bir anket uygulamak", "Sel konusunda afiş hazırlamak için okul kütüphanesinden kaynak bulmak", "Etkinliğin hangi gün ve saatte yapılacağını okul idaresiyle kararlaştırmak"], "B", "orta", "Tip3c", "uzun şıklı + bağlam", "metin", None, "c",
           "Değerlendirme aşamasında etkinliğin amacına ulaşıp ulaşmadığı ölçülür.", "Anketle katılanların ne öğrendiği ölçülür; bu, değerlendirmedir. Görev dağılımı, kaynak bulma ve tarih belirleme plan ve hazırlık işleridir. Cevap B.",
           {"A": "Görev dağılımı plan aşamasıdır.", "C": "Kaynak bulmak hazırlık aşamasıdır.", "D": "Tarih belirlemek plan aşamasıdır."}))

S.append(Q("Arda, yaşadığı ilde orman yangınlarına karşı bir farkındalık etkinliği yapmak istemektedir. Arda'nın aklına gelen bazı düşünceler şunlardır:\n\nI. Etkinliği ormana yakın köylerdeki aileler için yapmalıyım.\nII. Etkinlikte ormanda ateş yakmanın tehlikelerini anlatmalıyım.\nIII. Etkinliğin ardından ailelere düşüncelerini sormalıyım.\n\nArda'nın bu düşüncelerinden hangileri etkinliğin planlanması aşamasıyla ilgilidir?",
           ["Yalnız I", "I ve II", "II ve III", "I, II ve III"], "B", "orta", "Tip1", "öncüllü + bağlam", "metin", None, "a",
           "Planlama aşamasında hedef kitle, konu ve yöntem belirlenir.", "Hedef kitleyi (I) ve anlatılacak konuyu (II) belirlemek planlamadır. Etkinlikten sonra görüş sormak (III) değerlendirmedir. Cevap B.",
           {"A": "II de plan aşamasında belirlenir.", "C": "III değerlendirme aşamasıdır.", "D": "III değerlendirme aşamasıdır."}))

G[f"{T}_12"] = kavram("Sel farkındalık etkinliği", [("Amaç", "Halkı bilinçlendirmek"), ("Hedef kitle", "Dere kenarındakiler"), ("Uygulama", "Broşür dağıtıldı"), ("Değerlendirme", "Afişler panoya asıldı")])
S.append(Q("Görselde bir öğrencinin sel farkındalık etkinliği için hazırladığı kavram haritası verilmiştir. Haritadaki bilgilerden biri yanlış başlığın altına yazılmıştır.\n\nYanlış yazılan bilgi ve yazılması gereken başlık aşağıdakilerin hangisinde birlikte verilmiştir?",
           [["Halkı bilinçlendirmek", "Uygulama"], ["Dere kenarındakiler", "Amaç"], ["Broşür dağıtıldı", "Değerlendirme"], ["Afişler panoya asıldı", "Uygulama"]], "D", "zor", "Tip3d", "görselli + düzeltme + sütunlu", "şema", f"gorseller/{T}_12.svg", "c",
           "Uygulama aşamasında etkinlik yapılır, değerlendirme aşamasında sonuçları incelenir.", "Afiş asmak etkinliğin uygulanmasıdır; değerlendirme başlığı altında olmamalıdır. Cevap D.",
           {"A": "Bu bilgi amaçtır, doğru yerdedir.", "B": "Bu bilgi hedef kitledir, doğru yerdedir.", "C": "Broşür dağıtmak uygulamadır, doğru yerdedir."}, sutun=["Yanlış bilgi", "Doğru başlık"], cizim=cz("kavram haritası", "Sel etkinliği", "kod (svg)")))

S.append(Q("Bir sınıf, depremin etkilerini azaltmak için okulda farkındalık etkinliği planlamaktadır.\n\nBu sınıfın etkinliği planlarken aşağıdakilerden hangisine dikkat etmesi GEREKMEZ?",
           ["Etkinliğin okuldaki herkesin anlayabileceği bir dille hazırlanmasına", "Görevlerin sınıftaki öğrenciler arasında paylaştırılmasına", "Etkinlik için en pahalı malzemelerin satın alınmasına", "Etkinliğin okulun ders saatlerini aksatmayacak bir zamanda yapılmasına"], "C", "kolay", "Tip3g", "olumsuz + bağlam", "metin", None, "a",
           "İyi bir etkinlik planı anlaşılır, uygulanabilir ve iş birliğine dayalıdır.", "Etkinliğin başarısı malzemenin pahalı olmasına bağlı değildir; eldeki imkânlarla yapılabilir. Cevap C.",
           {"A": "Anlaşılır dil önemlidir.", "B": "Görev paylaşımı önemlidir.", "D": "Uygun zaman seçmek önemlidir."}, kok_tipi="olumsuz"))

G[f"{T}_14"] = akis([("1", "Alarm çalar."), ("2", "Çök, kapan, tutun."), ("3", "Sırayla binadan çıkılır."), ("4", "Toplanma alanında yoklama alınır.")])
S.append(Q("Görselde bir okulda yapılan deprem tatbikatının aşamaları verilmiştir. Tatbikatın 4. aşamasında Ali, sınıf arkadaşı Burak'ın toplanma alanında olmadığını fark etmiştir.\n\nAli'nin bu durumda yapması gereken en doğru davranış aşağıdakilerden hangisidir?",
           ["Durumu hemen öğretmenine bildirmek", "Burak'ı aramak için tek başına binaya geri dönmek", "Tatbikat bitene kadar kimseye bir şey söylememek", "Burak'ın evine gidip gitmediğini öğrenmek için okuldan ayrılmak"], "A", "kolay", "Tip3h", "görselli + karar", "şema", f"gorseller/{T}_14.svg", "b",
           "Tatbikat ve afet anında toplanma alanından ayrılmadan görevlilere haber verilir.", "Eksik kişi görevliye bildirilir; arama işini görevliler yapar. Binaya dönmek ya da alandan ayrılmak tehlikelidir. Cevap A.",
           {"B": "Binaya tek başına dönmek tehlikelidir.", "C": "Eksik kişi hemen bildirilmelidir.", "D": "Toplanma alanından ayrılmak yanlıştır."}, cizim=cz("akış", "Tatbikat aşamaları", "kod (svg)")))

yaz_set(KAZ, T, BAS + "Test 01", OC, S, G)
