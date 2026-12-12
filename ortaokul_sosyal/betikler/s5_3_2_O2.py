from s5_3_2_ortak import *
G = {}; S = []; T = "O2"

G[f"{T}_01"] = vv("V08", isaret=N6)
S.append(OQ("Görselde ilk yerleşimlerde bulunan altı eser numaralandırılmıştır: 1 obsidyen, 2 çömlek, 3 buğday, 4 kemik iğne, 5 kilden heykelcik, 6 damga mühür.\n\nAşağıdaki soruları cevaplayınız.",
            [("a", "Numaralı eserleri aşağıdaki gruplara yerleştiriniz.\n\nBeslenme: ____  Giyim: ____  Alet yapımı: ____  İnanç ve süsleme: ____", "Beslenme: 2, 3 · Giyim: 4 · Alet yapımı: 1 · İnanç ve süsleme: 5, 6. Her doğru yerleştirme 1 puan. Mührün eşya işaretleme amacıyla başka gruba gerekçeyle konması da kabul edilir.", 6, "a"),
             ("b", "Çatalhöyük'te bulunan obsidyenin, çok uzaktaki Kapadokya'nın volkanik dağlarından getirildiği bilinmektedir. Bu bilgiden çıkarılabilecek İKİ sonuç yazınız.", "Yerleşimler arasında değiş tokuş yapılmıştır; farklı topluluklar arasında ilişki vardır; obsidyen değerli bir hammaddedir; uzak yollar yürünerek ürün taşınmıştır. Her sonuç 3 puan.", 6, "a")],
            "orta", "K3", f"gorseller/{T}_01.svg", "görsel", "Buluntular gruplandırılarak gündelik hayat yorumlanır.", "", cizim=cz("kartlar", "Altı buluntu (V08)")))

G[f"{T}_02"] = vv("V09", bant=V09K)
S.append(OQ("Görselde öğretmen, müzedeki Çatalhöyük maketini öğrencilere anlatmaktadır. Maketi inceleyen Ali şöyle demiştir:\n\n\"Bu evlerin hiçbirinde kapı yok. Maketi yapanlar kapıları koymayı unutmuş olmalı.\"\n\nAşağıdaki soruları cevaplayınız.",
            [("a", "Ali'nin yorumu doğru mudur? Gerekçesiyle açıklayınız.", "Doğru değildir (2). Çatalhöyük'te evlerin dış duvarlarında kapı yoktu; evlere damdaki açıklıktan merdivenle girilirdi. Maket gerçeğe uygundur (4).", 6, "c"),
             ("b", "Evlerin kapısız yapılmasının İKİ olası nedenini yazınız.", "Yabani hayvanlardan korunma; dış tehlikelere karşı güvenlik; sellere karşı korunma; ısının korunması; bitişik evlerde yer darlığı. Her neden 3 puan.", 6, "c")],
            "orta", "K2", f"gorseller/{T}_02.svg", "görsel", "Bir yorum, kaynaklardaki bilgilerle sınanır.", "", cizim=cz("sahne", "Müzede maket (V09)")))

G[f"{T}_03"] = vv("V10", bant={0: "Avcılık ve toplayıcılık", 1: "Tarım", 2: "Yerleşik hayat", 3: "Zanaat", 4: "Değiş tokuş"})
S.append(OQ("Görselde insanların yaşayışındaki değişim ok yönüne göre sıralanmıştır.\n\nAşağıdaki soruyu cevaplayınız.",
            [("a", "Şemadaki DÖRT okun her birinin gösterdiği geçişi birer cümleyle açıklayınız.", "1. ok: Avcı-toplayıcılar besin üretmek için toprağı ekmeye başlamıştır. 2. ok: Tarlalarının yakınında kalmak için evler yapıp yerleşmişlerdir. 3. ok: Yerleşik hayatta çömlek, dokuma gibi zanaatlar gelişmiştir. 4. ok: Fazla üretilen ürünler başka ürünlerle değiş tokuş edilmiştir. Her doğru açıklama 3 puan.", 12, "b")],
            "orta", "K7", f"gorseller/{T}_03.svg", "şema", "Tarihsel gelişmeler neden-sonuç zinciriyle açıklanır.", "", cizim=cz("akış", "Avcılıktan değiş tokuşa (V10)")))

G[f"{T}_04"] = vv("V11", bant=V11N)
S.append(OQ("Görselde bir kazı alanındaki toprak katmanları yukarıdan aşağıya 1'den 5'e kadar numaralandırılmıştır. 1–4 numaralı katmanlarda farklı dönemlere ait buluntular vardır; 5. katmanda buluntu yoktur.\n\nAşağıdaki soruları cevaplayınız.",
            [("a", "En yeni ve en eski buluntuların bulunduğu katmanların numaralarını yazınız.", "En yeni: 1 (meyve suyu bardağı) (2). En eski: 4 (taş balta ve obsidyen) (2). 5. katmanda buluntu yoktur.", 4, "b"),
             ("b", "Katmanların sırası, buluntuların zamanı hakkında bize ne söyler? Açıklayınız.", "Toprak katmanları üst üste birikir; aşağıdaki katman daha önce oluşmuştur. Bu yüzden derindeki buluntular daha eskidir.", 4, "b"),
             ("c", "Bugün toprağa gömülen bir plastik şişe binlerce yıl sonra bir kazıda bulunursa hangi katmanların üstünde yer alır? Nedenini açıklayınız.", "En üst katmanlarda, şimdiki 1. katmanın da üstünde ya da yakınında bulunur (2); çünkü en son oluşan katmandadır, en yeni buluntudur (2).", 4, "b")],
            "orta", "K15", f"gorseller/{T}_04.svg", "görsel", "Katman sırası, buluntuların zaman sırasını gösterir.", "", cizim=cz("kesit", "Toprak katmanları (V11)")))

G[f"{T}_05"] = vv("V12", bant={0: ["Göbeklitepe'yi", "tarım yapan köylüler", "yapmıştır."], 1: ["Göbeklitepe'yi", "avcı-toplayıcılar", "yapmıştır."], 2: ["Göbeklitepe'de", "büyük şölenler", "yapılmış olabilir."]})
S.append(OQ("Görselde soldan sağa Ali, Zeynep ve Emre, Göbeklitepe hakkındaki yorumlarını söylemektedir. Öğretmenleri onlara şu kaynağı okumuştur:\n\n\"Göbeklitepe'de evcil bitki ve hayvan kalıntısına pek rastlanmamıştır. Buna karşılık çok sayıda yabani hayvan kemiği ve büyük taş kaplar bulunmuştur.\"\n\nAşağıdaki soruları cevaplayınız.",
            [("a", "Kaynak hangi öğrencilerin yorumunu destekler? Her biri için gerekçesini yazınız.", "Zeynep (2): evcil bitki ve hayvan yok, yabani hayvan kemikleri avcı-toplayıcılığı gösterir (2). Emre (2): çok sayıda hayvan kemiği ve büyük kaplar kalabalık yemekleri düşündürür (2).", 8, "c"),
             ("b", "Kaynağın desteklemediği yorumu, kaynağa uygun olacak biçimde yeniden yazınız.", "Ali'nin yorumu (1). Örnek: \"Göbeklitepe'yi tarım yaygınlaşmadan önce avlanarak ve toplayarak yaşayan topluluklar yapmıştır.\" (3)", 4, "c")],
            "zor", "K13", f"gorseller/{T}_05.svg", "görsel", "Yorumlar kaynaklarla desteklendiğinde geçerlidir.", "", cizim=cz("görüş balonları", "Üç öğrenci (V12)")))

G[f"{T}_06"] = vv("V14", bant={0: "Can (1,5 m)"})
S.append(OQ("Görselde boyu 1,5 metre olan Can, Göbeklitepe'deki dikilitaşların bir benzerinin yanında durmaktadır.\n\nAşağıdaki soruları cevaplayınız.",
            [("a", "Görseldeki dikilitaşın boyunu tahmin ediniz.\n\nTahminim: ________ metre\nDayandığım ipucu: ________", "Tahmin: yaklaşık 2–3 metre (bu aralıktaki her tahmin kabul) (3). İpucu: taşın Can'ın boyunun bir buçuk katı kadar olması ya da Can'la karşılaştırma (3).", 6, "a"),
             ("b", "Göbeklitepe'deki en büyük dikilitaşların 5 metreyi aştığı bilinmektedir. Bu taşları oyup dikebilmek için toplulukların nelere ihtiyaç duyduğunu İKİ madde hâlinde yazınız.", "Çok sayıda insanın iş birliği; iş bölümü; plan yapma ve ustalık; taş işleme becerisi; uzun süre birlikte çalışma. Her madde 3 puan.", 6, "a")],
            "orta", "K4", f"gorseller/{T}_06.svg", "görsel", "Anıtsal yapılar topluluk iş birliğinin kanıtıdır.", "", cizim=cz("sahne", "Dikilitaş ve Can (V14)")))

G[f"{T}_07"] = sutun_grafik("Kazı sezonlarına göre bulunan obsidyen alet sayısı", ["2021", "2022", "2023", "2024"], [40, 55, 70, 85], eksen="Alet sayısı", ymax=100, adim=10, deger_yaz=True)
S.append(OQ("Grafikte bir ilk yerleşim yerinde, dört kazı sezonunda bulunan obsidyen alet sayıları verilmiştir.\n\nAşağıdaki soruları cevaplayınız.",
            [("a", "En çok obsidyen aletin bulunduğu yılı ve sayısını yazınız.", "2024, 85 alet.", 3, "a"),
             ("b", "Bulunan alet sayısı her yıl bir önceki yıla göre kaç artmıştır?", "Her yıl 15 artmıştır.", 4, "a"),
             ("c", "Artış aynı biçimde sürerse 2025 yılında kaç alet bulunması beklenir?", "85 + 15 = 100.", 4, "a"),
             ("d", "Dört sezonda bulunan toplam obsidyen alet sayısı kaçtır?", "40 + 55 + 70 + 85 = 250.", 3, "a")],
            "orta", "K10", f"gorseller/{T}_07.svg", "grafik", "Grafikteki veriler çok adımlı işlemlerle yorumlanır.", "", cizim=cz("sütun grafiği", "40-55-70-85", "kod (svg)")))

S.append(OQ("Bir öğrencinin bir buluntu hakkında yazdığı örnek aşağıda verilmiştir:\n\nBuluntu: Kemik iğne\nBilgi: Çatalhöyük'te kemikten yapılmış iğneler bulunmuştur.\nBenim yorumum: Bence bu insanlar deri ve kumaşları dikerek giysi yapıyordu.\n\nAşağıdaki soruyu cevaplayınız.",
            [("a", "Siz de obsidyen ayna, duvar resmi, damga mühür ya da öğütme taşından birini seçerek aynı düzende (Buluntu – Bilgi – Benim yorumum) üç satır yazınız.", "Buluntu adı doğru (2). Buluntuya ait doğru bilgi (4). Bilgiye dayanan, o dönemin koşullarına uygun yorum (6). Yorum \"bence\", \"olabilir\" gibi ifadelerle görüş olarak sunulmuşsa (2). Örnek: Öğütme taşı – tahılları ezmek için kullanılan taş – Bence bu insanlar buğdayı öğütüp un hâline getiriyordu.", 14, "c")],
            "orta", "K18", None, "metin", "Bilgi ile yorum ayrılarak bakış açısı yapılandırılır.", ""))

yaz_set(KAZ, T, BAS + "OYSS 2", OC, S, G, oyss=True)
