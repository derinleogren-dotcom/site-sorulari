from s6_2_1_ortak import *
G = {}; S = []; T = "T04"
V06B = {0: "40° B", 1: "20° B", 2: "0°", 3: "20° D", 4: "40° D", 5: "40° K", 6: "20° K", 7: "0°", 8: "20° G", 9: "40° G"}

G[f"{T}_01"] = vv("V02", bant={**PAR, **MER}, isaret={i: str(i + 1) for i in range(4)})
S.append(Q("Görselde Türkiye haritası üzerinde paraleller (mavi), meridyenler (kırmızı) ve Türkiye'nin dört uç noktası numaralarla gösterilmiştir.\n\nTürkiye'nin en kuzey ucunu gösteren numara ve bu noktanın yakınından geçen paralel aşağıdakilerin hangisinde birlikte verilmiştir?",
           ["3 · 42° K", "2 · 40° K", "4 · 36° K", "1 · 42° K"], "A", "orta", "Tip2b", "görselli + mutlak konum", "harita", f"gorseller/{T}_01.svg", "a",
           "Türkiye'nin en kuzey ucu Sinop'taki İnceburun'dur ve 42° kuzey paralelinin biraz kuzeyindedir.", "3 numaralı nokta Karadeniz kıyısında, haritanın en kuzeyindedir ve 42° K paralelinin üzerindedir. Cevap A.",
           {"B": "2 numara Türkiye'nin en doğu ucudur.", "C": "4 numara en güney uçtur.", "D": "1 numara en batı uçtur; 40° K'ye yakındır."}, cizim=cz("harita", "Türkiye uç noktaları (V02)")))

G[f"{T}_02"] = vv("V05", bant={0: "1. harita", 1: "", 2: "2. harita", 3: ""})
S.append(Q("Bir öğrenci Türkiye'nin yarım kürelerdeki yerini göstermek için görseldeki iki haritayı hazırlamıştır. Türkiye kırmızı noktayla gösterilmiştir.\n\nTürkiye'nin doğu yarım kürede olduğunu gösteren harita ve bu haritada kullanılan çizgi aşağıdakilerin hangisinde birlikte verilmiştir?",
           ["2. harita · Başlangıç meridyeni", "1. harita · Ekvator", "2. harita · Ekvator", "1. harita · Başlangıç meridyeni"], "A", "orta", "Tip3e", "görselli + görselleştirme", "harita", f"gorseller/{T}_02.svg", "b",
           "Başlangıç meridyeni Dünya'yı doğu ve batı yarım kürelere ayırır.", "2. haritada dikey mavi çizgi Başlangıç meridyenidir; çizginin doğusu gölgelenmiştir ve Türkiye bu taraftadır. Cevap A.",
           {"B": "1. harita Ekvator'la kuzey yarım küreyi gösterir.", "C": "2. haritadaki çizgi dikeydir; Başlangıç meridyenidir.", "D": "1. haritada yatay Ekvator çizgisi vardır."}, cizim=cz("2 harita", "Yarım küreler (V05)")))

G[f"{T}_03"] = vv("V06", bant=V06B)
S.append(Q("Görseldeki koordinat ağında kırmızı yatay çizgi Ekvator'u, kırmızı dikey çizgi Başlangıç meridyenini göstermektedir.\n\nTuruncu noktanın koordinatı aşağıdakilerden hangisidir?",
           ["40° güney, 20° batı", "40° kuzey, 20° batı", "20° güney, 40° batı", "40° güney, 20° doğu"], "A", "orta", "Tip4c", "görselli + koordinat", "şema", f"gorseller/{T}_03.svg", "a",
           "Bir noktanın koordinatı paralel ve meridyen değerleriyle yazılır.", "Turuncu nokta 40° G paraleli ile 20° B meridyeninin kesiştiği yerdedir. Cevap A.",
           {"B": "Nokta Ekvator'un altında, yani güneyindedir.", "C": "Paralel ve meridyen değerleri yer değiştirmiştir.", "D": "Nokta Başlangıç meridyeninin solunda, yani batısındadır."}, cizim=cz("koordinat ağı", "Dört nokta (V06)")))

G[f"{T}_04"] = vv("V12", bant={0: "1", 1: "2", 2: "3", 3: "4"})
S.append(Q("Görselde Dünya'dan Ankara iline doğru yaklaşan dört harita verilmiştir.\n\nTürkiye'nin çevresindeki kıtalara ve denizlere göre konumunu en iyi gösteren harita hangisidir?",
           ["2", "1", "3", "4"], "A", "kolay", "Tip3b", "görselli + çıkarım", "dizi", f"gorseller/{T}_04.svg", "b",
           "Göreceli konum, bir yerin çevresiyle birlikte gösterildiği haritalarda daha iyi görülür.", "2. haritada Türkiye çevresindeki Avrupa, Asya, Afrika ve denizlerle birlikte gösterilmiştir. Cevap A.",
           {"B": "1. harita bütün Dünya'yı gösterir; Türkiye çok küçük görünür.", "C": "3. harita yalnızca Türkiye'yi gösterir.", "D": "4. harita yalnızca Ankara ilini gösterir."}, cizim=cz("dizi", "Yakınlaştırma (V12)")))

G[f"{T}_05"] = tablo_svg(["Ülke", "Bulunduğu yarım küreler"], [["Türkiye", "Kuzey ve doğu"], ["Avustralya", "Güney ve doğu"], ["Kanada", "Kuzey ve batı"], ["Japonya", "Güney ve doğu"]], genis=[400, 600], ust="Elif'in tablosu")
S.append(Q("Elif bazı ülkelerin bulunduğu yarım küreleri görseldeki tabloya yazmıştır.\n\nTablodaki hangi satır yanlıştır?",
           ["Japonya", "Türkiye", "Avustralya", "Kanada"], "A", "orta", "Tip5b", "tablolu + hata bulma", "tablo", f"gorseller/{T}_05.svg", "a",
           "Bir ülkenin yarım küresi Ekvator ve Başlangıç meridyenine göre belirlenir.", "Japonya, Asya'nın doğusunda ve Ekvator'un kuzeyindedir; kuzey ve doğu yarım kürededir. Cevap A.",
           {"B": "Türkiye kuzey ve doğu yarım kürededir.", "C": "Avustralya güney ve doğu yarım kürededir.", "D": "Kanada kuzey ve batı yarım kürededir."}, cizim=cz("tablo", "Yarım küre tablosu", "kod (svg)")))

G[f"{T}_06"] = kartlar([("1", "Asya'nın batısında, Afrika'nın kuzeyinde yer alır.", {}), ("2", "Afrika ile Okyanusya arasında, Asya'nın güneyindedir.", {}), ("3", "Kuzey Amerika'nın güneyinde, Atlas ile Pasifik okyanusları arasındadır.", {})], sutun=3, numara=False, baslik="Neresi?")
S.append(Q("Görseldeki kartlarda üç yerin göreceli konumu anlatılmıştır.\n\nKartlarda anlatılan yerler aşağıdakilerin hangisinde doğru sıralanmıştır?",
           ["Avrupa · Hint Okyanusu · Güney Amerika", "Afrika · Atlas Okyanusu · Güney Amerika", "Avrupa · Pasifik Okyanusu · Kuzey Amerika", "Asya · Hint Okyanusu · Antarktika"], "A", "orta", "Tip2c", "görselli + eşleştirme", "kart", f"gorseller/{T}_06.svg", "a",
           "Kıta ve okyanuslar çevrelerindeki yerlere göre tanımlanabilir.", "Asya'nın batısında ve Afrika'nın kuzeyinde Avrupa; Afrika ile Okyanusya arasında Hint Okyanusu; Kuzey Amerika'nın güneyinde Güney Amerika vardır. Cevap A.",
           {"B": "Afrika, Avrupa'nın güneyindedir; Atlas Afrika'nın batısındadır.", "C": "Pasifik, Asya ile Amerika arasındadır.", "D": "Asya en doğudaki büyük kıtadır; Antarktika güney kutbundadır."}, cizim=cz("kartlar", "Üç tanım", "kod (svg)")))

S.append(Q("Ekvator ile ilgili bazı bilgiler şunlardır:\n\nI. Dünya'yı kuzey ve güney yarım kürelere ayırır.\nII. En büyük paraleldir.\nIII. Londra yakınındaki Greenwich'ten geçer.\n\nBu bilgilerden hangileri doğrudur?",
           ["Yalnız I", "I ve II", "I ve III", "I, II ve III"], "B", "kolay", "Tip1", "öncüllü + bilgi", "metin", None, "a",
           "Ekvator en büyük paraleldir ve Dünya'yı kuzey-güney yarım kürelere ayırır.", "Ekvator kuzey ve güney yarım küreleri ayırır ve en büyük paraleldir. Greenwich'ten geçen Başlangıç meridyenidir. Cevap B.",
           {"A": "II de doğrudur.", "C": "III Başlangıç meridyeniyle ilgilidir.", "D": "III yanlıştır."}))

S.append(Q("Dünya'da beş okyanus bulunur.\n\nAşağıdakilerden hangisi bir okyanus DEĞİLDİR?",
           ["Akdeniz", "Atlas", "Hint", "Pasifik"], "A", "kolay", "Tip3a", "olumsuz + kavram", "metin", None, "a",
           "Okyanuslar: Pasifik (Büyük), Atlas, Hint, Güney ve Arktik okyanuslarıdır.", "Akdeniz, Avrupa, Asya ve Afrika arasında yer alan bir denizdir; okyanus değildir. Cevap A.",
           {"B": "Atlas bir okyanustur.", "C": "Hint bir okyanustur.", "D": "Pasifik en büyük okyanustur."}, kok_tipi="olumsuz"))

G[f"{T}_09"] = balonlar([("Emre", "Türkiye 36°–42° kuzey paralelleri arasındadır. Kuzeyinde Karadeniz, güneyinde Ege Denizi vardır. Asya ile Avrupa arasında yer alır.", dict(giysi=PAL[0], sac=1))])
S.append(Q("Görselde Emre'nin Türkiye'nin konumunu özetleyen konuşması verilmiştir.\n\nEmre'nin özetindeki yanlış bilgi aşağıdakilerden hangisidir?",
           ["Güneyinde Ege Denizi vardır.", "36°–42° kuzey paralelleri arasındadır.", "Kuzeyinde Karadeniz vardır.", "Asya ile Avrupa arasında yer alır."], "A", "orta", "Tip3k", "görselli + özet değerlendirme", "konuşma", f"gorseller/{T}_09.svg", "c",
           "Türkiye'nin kuzeyinde Karadeniz, batısında Ege Denizi, güneyinde Akdeniz vardır.", "Ege Denizi Türkiye'nin batısındadır; güneyinde Akdeniz vardır. Cevap A.",
           {"B": "Türkiye 36°–42° kuzey paralelleri arasındadır.", "C": "Karadeniz kuzeydedir.", "D": "Türkiye Asya ile Avrupa arasındadır."}, cizim=cz("konuşma balonu", "Emre'nin özeti", "kod (svg)")))

S.append(Q("Süveyş Kanalı, Akdeniz'i Kızıldeniz'e bağlar. Kızıldeniz de Hint Okyanusu'na açılır. Avrupa'dan Asya'nın güneyine giden gemiler bu kanalı kullanır.\n\nSüveyş Kanalı olmasaydı Avrupa'dan Hint Okyanusu'na giden gemiler için aşağıdakilerden hangisi beklenirdi?",
           ["Afrika'nın çevresini dolaşmak zorunda kalarak yolun uzaması", "Pasifik Okyanusu'na hiç ulaşamamaları", "Karadeniz'den doğrudan Hint Okyanusu'na geçebilmeleri", "Yolculuk süresinin kısalması"], "A", "orta", "Tip3c", "bağlam + varsayım", "metin", None, "a",
           "Kanal ve boğazlar kıtalar arası deniz yolunu kısaltır.", "Kanal olmasaydı gemiler Atlas Okyanusu'ndan Afrika'nın güneyini dolaşarak Hint Okyanusu'na gitmek zorunda kalırdı; yol uzardı. Cevap A.",
           {"B": "Okyanuslar birbirine bağlıdır; Pasifik'e başka yollarla ulaşılır.", "C": "Karadeniz'in Hint Okyanusu'yla doğrudan bağlantısı yoktur.", "D": "Yol uzayacağı için süre artardı."}))

S.append(Q("Bir öğrenci Türkiye'nin göreceli konumunu anlatmak için şu notları almıştır: Türkiye'nin Anadolu toprakları Asya'da, Trakya toprakları Avrupa'dadır. Kuzeyinde Karadeniz, batısında Ege Denizi, güneyinde Akdeniz bulunur. İstanbul ve Çanakkale boğazları, Marmara Denizi ile birlikte Karadeniz'i Ege Denizi'ne bağlar. Güneyinde Afrika kıtası yer alır.\n\nBu notları en iyi özetleyen cümle aşağıdakilerden hangisidir?",
           ["Türkiye iki kıtada toprakları olan, üç tarafı denizlerle çevrili, boğazlara sahip ve Afrika'ya yakın bir ülkedir.", "Türkiye yalnızca Asya kıtasında toprakları olan, üç tarafı denizlerle çevrili, boğazlara sahip ve Afrika'ya yakın bir ülkedir.", "Türkiye iki kıtada toprakları olan, üç tarafı denizlerle çevrili, boğazı bulunmayan ve Afrika'dan uzak bir ülkedir.", "Türkiye 36°–42° kuzey paralelleri ile 26°–45° doğu meridyenleri arasında yer alan bir ülkedir."], "A", "zor", "Tip3f", "uzun şıklı + özetleme", "metin", None, "c",
           "Göreceli konum, çevredeki kıta ve denizlere göre özetlenir.", "Notlarda iki kıtada toprak, üç tarafın denizlerle çevrili olması, boğazlar ve Afrika'ya yakınlık anlatılmıştır; A bunların hepsini kapsar. D doğru bir bilgidir ama mutlak konumdur ve notlarda yoktur. Cevap A.",
           {"B": "Notlara göre Türkiye'nin Trakya toprakları Avrupa'dadır; yalnızca Asya'da değildir.", "C": "Notlarda boğazlardan ve Afrika'nın güneyde yer aldığından söz edilmektedir.", "D": "Bu mutlak konumdur; notlardaki göreceli konum bilgilerini özetlemez."}))

S.append(Q("Dünya'yı doğu ve batı yarım kürelere ayıran, Londra yakınındaki Greenwich'ten geçen meridyene ne ad verilir?",
           ["Başlangıç meridyeni", "Ekvator", "Kuzey Kutup Dairesi", "Yengeç Dönencesi"], "A", "kolay", "Tip4a", "bağlam + kavram", "metin", None, "a",
           "Başlangıç meridyeni 0° meridyenidir.", "Greenwich'ten geçen ve doğu-batı yarım küreleri ayıran meridyen Başlangıç meridyenidir. Cevap A.",
           {"B": "Ekvator kuzey ve güney yarım küreleri ayıran paraleldir.", "C": "Kuzey Kutup Dairesi bir paraleldir.", "D": "Yengeç Dönencesi bir paraleldir."}))

G[f"{T}_13"] = yatay_grafik("Türkiye'nin kara sınırlarının yaklaşık uzunluğu", ["Suriye", "İran", "Irak", "Ermenistan", "Gürcistan", "Bulgaristan", "Yunanistan", "Azerbaycan"], [910, 560, 380, 330, 275, 270, 210, 18], eksen="Kilometre", xmax=1000, adim=200)
S.append(Q("Grafikte Türkiye'nin kara komşularıyla olan sınırlarının yaklaşık uzunlukları verilmiştir. Azerbaycan ile sınır, bu ülkeye bağlı Nahçıvan Özerk Cumhuriyeti üzerindendir.\n\nGrafiğe göre Türkiye'nin en uzun ve en kısa kara sınırı hangi ülkelerledir?",
           ["En uzun Suriye, en kısa Azerbaycan", "En uzun İran, en kısa Yunanistan", "En uzun Suriye, en kısa Yunanistan", "En uzun Irak, en kısa Azerbaycan"], "A", "kolay", "Tip5a", "grafikli + okuma", "grafik", f"gorseller/{T}_13.svg", "a",
           "Türkiye'nin en uzun kara sınırı Suriye, en kısa kara sınırı Azerbaycan (Nahçıvan) iledir.", "Suriye yaklaşık 910 km ile en uzun, Azerbaycan yaklaşık 18 km ile en kısa sınırdır. Cevap A.",
           {"B": "İran ikinci sıradadır; en kısa Azerbaycan'dır.", "C": "Yunanistan sınırı Azerbaycan'dan uzundur.", "D": "Irak üçüncü sıradadır."}, cizim=cz("sütun grafiği", "Kara sınırları", "kod (svg)")))

G[f"{T}_14"] = akis([("1", "Dünya"), ("2", "Asya ve Avrupa"), ("3", "Türkiye"), ("4", "?"), ("5", "İzmir")], yon='yatay')
S.append(Q("Görseldeki akışta İzmir'in konumu genelden özele doğru gösterilmektedir. Dördüncü kutu boş bırakılmıştır.\n\nBoş kutuya aşağıdakilerden hangisi yazılmalıdır?",
           ["Ege Bölgesi", "Karadeniz Bölgesi", "Afrika", "Hint Okyanusu"], "A", "kolay", "Tip3i", "görselli + tamamlama", "şema", f"gorseller/{T}_14.svg", "b",
           "Bir yerin konumu büyük alandan küçük alana doğru sıralanarak gösterilebilir.", "İzmir, Türkiye'nin batısındaki Ege Bölgesi'nde yer alır. Cevap A.",
           {"B": "İzmir Karadeniz Bölgesi'nde değildir.", "C": "Afrika ayrı bir kıtadır.", "D": "Hint Okyanusu Türkiye'den uzaktadır."}, cizim=cz("akış", "Dünya → İzmir", "kod (svg)")))

anahtar(S, "ADCBDABACBDCAB")
yaz_set(KAZ, T, BAS + "Test 04", OC, S, G)
