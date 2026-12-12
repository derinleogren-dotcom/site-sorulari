from s7_3_3_ortak import *
G = {}; S = []; T = "O1"

G[f"{T}_01"] = v01()
S.append(OQ("Görselde bir Osmanlı külliyesinin yukarıdan görünüşü temsilî olarak çizilmiştir. Numaralı yapılar şunlardır: 1 cami, 2 medrese, 3 imaret, 4 darüşşifa, 5 hamam, 6 çarşı.\n\nAşağıdaki soruları cevaplayınız.",
            [("a", "Caminin külliyenin ortasında yer almasından yola çıkarak bir çıkarım yazınız.", "Uygun çıkarım (5): Cami külliyenin ve çevresindeki şehir hayatının merkeziydi; diğer hizmet yapıları caminin çevresinde toplanmıştır; ibadet, eğitim, sağlık gibi hizmetler bir arada düşünülmüştür. Yalnızca 'cami ortadadır' yazılırsa puan verilmez.", 5, "a"),
             ("b", "Külliyedeki yapılardan cami dışında İKİSİNİ seçiniz ve her birinin toplumun hangi ihtiyacını karşıladığını yazınız.", "Her yapı 4 puan (yapı 1 + ihtiyaç 3): medrese-eğitim; imaret-yoksullara, öğrencilere yemek; darüşşifa-sağlık, hastaların tedavisi; hamam-temizlik ve sosyalleşme; çarşı-ticaret, alışveriş, vakfa gelir.", 8, "a")],
            "orta", "K5", f"gorseller/{T}_01.svg", "kroki", "Külliyeler, toplumun birçok ihtiyacını bir arada karşılayan yapı topluluklarıdır.", "", cizim=cz("kroki", "Külliye (V01)")))

G[f"{T}_02"] = v02()
S.append(OQ("Kartlarda Osmanlı sanatına ait eserler numaralarla gösterilmiştir: 1 süslü levha çerçevesi, 2 tezhip deseni, 3 ebru, 4 çini tabak, 5 halı, 6 vazo. Bir öğrenci şöyle demiştir:\n\nZehra: \"Osmanlı sanatçıları süslemelerinde doğadan, özellikle çiçeklerden çok etkilenmiştir.\"\n\nAşağıdaki soruları cevaplayınız.",
            [("a", "Kartlardaki eserlerden İKİSİNİ kanıt olarak göstererek Zehra'nın görüşünü destekleyiniz.", "Her kanıt 3 puan (eser numarası 1 + gerekçe 2): 3 numaralı ebruda lale; 4 numaralı çini tabakta lale ve çiçekler; 2 numaralı tezhip deseninde çiçek ve yaprak motifleri; 6 numaralı vazoda bitkisel desenler.", 6, "a"),
             ("b", "Zehra'nın görüşünü sınıf arkadaşlarınıza anlatmak için hazırlayabileceğiniz bir ürün fikri yazınız.", "Uygun ürün fikri (4): ürün türü (afiş, sunum, pano, sergi, ebru çalışması vb.) ve içeriği (çiçek motifli eserlerin resimleri ve açıklamaları) belirtilmiş olmalı. Yalnızca ürün türü yazılırsa 2 puan.", 4, "b")],
            "orta", "K13", f"gorseller/{T}_02.svg", "kart", "Sanat eserleri, dönemin anlayışına ilişkin kanıtlardır.", "", cizim=cz("kartlar", "Sanat eserleri (V02)")))

G[f"{T}_03"] = v06()
S.append(OQ("Görseldeki akışta Osmanlı kültürüyle ilgili bir ürün hazırlama süreci simgelerle gösterilmiştir: büyüteç, kitap, boya paleti ve pano.\n\nAşağıdaki soruları cevaplayınız.",
            [("a", "Akıştaki boya paleti simgesini daire içine alınız ve bu aşamada ne yapıldığını açıklayınız.", "Palet işaretlenmiş (1). Açıklama (4): toplanan bilgi ve kanıtlardan yararlanarak ürün (afiş, maket, sunum, broşür vb.) oluşturulur; başlık, görsel ve metinler düzenlenir.", 5, "b"),
             ("b", "Pano aşamasında ürünü paylaşmanın İKİ farklı yolunu ve paylaşırken dikkat edilmesi gereken BİR kuralı yazınız.", "Her madde 3 puan. Yollar: okul panosunda sergilemek, sınıfta sunum yapmak, okul dergisi ya da gazetesinde yayımlamak, okul sergisi düzenlemek, öğretmen denetiminde okulun dijital ortamında paylaşmak. Kural: kaynakları belirtmek, anlaşılır dil kullanmak, soruları cevaplamak, eleştirilere açık olmak, başkasının emeğini kendi eseri gibi göstermemek.", 9, "c")],
            "orta", "K15", f"gorseller/{T}_03.svg", "akış", "Ürün araştırma, bilgi toplama, oluşturma ve paylaşma aşamalarından geçer.", "", cizim=cz("akış", "Ürün süreci (V06)")))

G[f"{T}_04"] = v12()
S.append(OQ("Görselde Defne, Osmanlı cami mimarisiyle ilgili hazırladığı ürünü sınıfta sunum yaparak paylaşmaktadır.\n\nAşağıdaki soruyu cevaplayınız.",
            [("a", "Osmanlı camileriyle ilgili bir ürün hazırladığınızı düşününüz. Ürününüzü hangi yolla paylaşırdınız? Seçiminizi yazınız ve İKİ gerekçeyle açıklayınız.\nSeçimim: ______", "Seçim (2): sunum, sergi, pano, okul dergisi, maket sergisi vb. Her uygun gerekçe 5 puan; gerekçe seçilen yolla ve konuyla ilgili olmalıdır. Örnek: sunumda caminin bölümlerini görsellerle tek tek anlatabilirim; arkadaşlarımın sorularını hemen cevaplayabilirim. Sergide maketi herkes yakından inceleyebilir; okulun tamamı görebilir. Gerekçesiz seçim 2 puan.", 12, "c")],
            "orta", "K4", f"gorseller/{T}_04.svg", "resim", "Ürün, amaca ve kitleye uygun bir yolla paylaşılır.", "", cizim=cz("sahne", "Sunum (V12)")))

G[f"{T}_05"] = tablo_svg(["Kültür unsuru", "Alanı", "Bilgi"], [["Mehter", "Müzik", "Davul, zurna, kös ve zil kullanılır."], ["Ebru", "Mimari", "Su üzerindeki boyalar kâğıda aktarılır."], ["Karagöz ve Hacivat", "Halk eğlencesi", "Bir gölge oyunudur."], ["Selimiye Camii", "Mimari", "İstanbul'da bulunur."]], genis=[270, 200, 430], ust="Nil'in tablosu")
S.append(OQ("Nil, Osmanlı kültür unsurlarını tabloya yazmıştır. Ancak tabloda İKİ yanlış bilgi vardır.\n\nAşağıdaki soruyu cevaplayınız.",
            [("a", "Tablodaki iki yanlış bilgiyi bulunuz ve doğrusunu yazınız.", "Ebru'nun alanı yanlıştır; doğrusu süsleme sanatı ya da kâğıt sanatı (bulma 3 + düzeltme 3). Selimiye Camii'nin bulunduğu şehir yanlıştır; doğrusu Edirne (bulma 3 + düzeltme 3). Doğru hücreler yanlış gösterilirse her biri için 2 puan düşülür; puan 0'ın altına düşmez.", 12, "a")],
            "orta", "K1", f"gorseller/{T}_05.svg", "tablo", "Kültür unsurlarına ilişkin bilgiler kanıtlarla doğrulanır.", "", cizim=cz("tablo", "Nil'in tablosu", "kod (svg)")))

G[f"{T}_06"] = kartlar([("Model", "Kanıt: Sadaka taşında yardım eden ile yardım alan birbirini görmezdi. → Çıkarım: Osmanlı'da yardımlaşma, alanı incitmeden ve gizlilik içinde yapılırdı.", {}), ("1. kanıt", "Kervansaraylar ticaret yolları üzerinde, birbirine yaklaşık bir günlük yol uzaklıkta yapılırdı.", {}), ("2. kanıt", "Külliyelerde caminin yanında darüşşifa ve imaret de bulunurdu.", {})], sutun=1, numara=False, baslik="Model ve kanıtlar")
S.append(OQ("Görselde bir kanıttan yola çıkılarak yapılmış bir çıkarım model olarak verilmiştir.\n\nAşağıdaki soruyu cevaplayınız.",
            [("a", "Siz de modele uygun olarak 1. ve 2. kanıt için birer çıkarım yazınız.", "Her çıkarım 6 puan: kanıta dayanması (3) + genel bir özelliği ifade etmesi (3). 1: Osmanlı ticaretin güvenle sürmesine önem vermiş, tüccarların yolculuğu planlı biçimde kolaylaştırılmıştır. 2: Külliyeler ibadetin yanında sağlık ve beslenme gibi sosyal ihtiyaçları da karşılardı; Osmanlı'da sosyal yardım önemsenirdi. Kanıtı tekrar eden cevap 1 puan.", 12, "a")],
            "orta", "K18", f"gorseller/{T}_06.svg", "kart", "Kanıtlardan hareketle kültürün temel özellikleri çıkarılır.", "", cizim=cz("kartlar", "Model", "kod (svg)")))

G[f"{T}_07"] = balonlar([("Efe", "Osmanlı çinileriyle ilgili bir afiş hazırladım ama kimseye göstermeyeceğim; ürünü paylaşmanın hiçbir yararı yok.", dict(kiz=False, giysi=PAL[2], sac=1))])
S.append(OQ("Görselde Efe'nin hazırladığı ürünle ilgili düşüncesi verilmiştir. Efe'nin düşüncesinde bir hata vardır.\n\nAşağıdaki soruyu cevaplayınız.",
            [("a", "Efe'nin hatasını belirtiniz ve ürünü paylaşmanın İKİ yararını yazınız.", "Hata (4): ürün paylaşılmadığında amacına ulaşmaz; paylaşmak gereklidir. Her uygun yarar 4 puan: bilgilerin başkalarına ulaşması; kültürel mirasın tanıtılması ve korunmasına katkı; arkadaşlardan geri bildirim alıp ürünü geliştirme; emeğin görünür olması ve özgüven kazanma; başkalarının da ilgisini çekip araştırmaya yöneltme.", 12, "c")],
            "orta", "K2", f"gorseller/{T}_07.svg", "konuşma", "Oluşturulan ürün paylaşıldığında değer kazanır.", "", cizim=cz("konuşma balonu", "Efe'nin düşüncesi", "kod (svg)")))

S.append(OQ("Osmanlı kültür ve medeniyetine ait unsurlardan biriyle ilgili görüşünüzü yansıtan bir ürün tasarlayacaksınız.\n\nAşağıdaki soruyu cevaplayınız.",
            [("a", "Ürün tasarımınızı ÜÇ maddede yazınız: (1) seçtiğiniz kültür unsuru ve onunla ilgili görüşünüz, (2) görüşünüzü destekleyen bir kanıt, (3) ürünün türü ve görüşünüzü üründe nasıl göstereceğiniz.", "Her madde 5 puan. (1) Osmanlı kültürüne ait bir unsur (2) + açıkça ifade edilmiş görüş (3); örnek: \"Vakıflar Osmanlı toplumunda dayanışmanın temeliydi.\" (2) Görüşle ilgili doğru bir kanıt (5); örnek: imaretlerde ücretsiz yemek verilmesi, sadaka taşı. (3) Ürün türü (2) + görüşün üründe nasıl yansıtılacağı (3); örnek: başlık, görsel seçimi, açıklama metni. Maddeler birbiriyle ilgisizse toplamdan 3 puan düşülür.", 15, "b")],
            "zor", "K7", None, "metin", "Ürün, kanıtlara dayanan bir görüşü yansıtacak biçimde oluşturulur.", ""))

yaz_set(KAZ, T, BAS + "OYSS 1", OC, S, G, oyss=True)
