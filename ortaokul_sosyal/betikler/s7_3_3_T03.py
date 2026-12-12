from s7_3_3_ortak import *
G = {}; S = []; T = "T03"

G[f"{T}_01"] = v08()
S.append(Q("Grafikte bir sınıfın Osmanlı kültürüyle ilgili hazırlamak istediği ürün türleri için yapılan anketin sonuçları gösterilmiştir. Sütunların altındaki simgeler soldan sağa pano, cami maketi, dijital sunum, kitapçık ve video ürünlerini göstermektedir.\n\nGrafiğe göre aşağıdakilerden hangisi söylenebilir?",
           ["Pano ve cami maketini seçenlerin toplamı, diğer üç ürünü seçenlerin toplamından fazladır.", "En az öğrenci dijital sunum hazırlamayı seçmiştir.", "Kitapçık ve videoyu seçenlerin toplamı, cami maketini seçenlerden fazladır.", "Her ürün türünü eşit sayıda öğrenci seçmiştir."], "A", "orta", "Tip2a", "grafikli + yorum", "grafik", f"gorseller/{T}_01.svg", "a",
           "Grafikteki veriler karşılaştırılarak yorum yapılır.", "Pano 9, cami maketi 7, dijital sunum 6, kitapçık 4, video 2'dir. Pano + maket = 16; diğerleri 6 + 4 + 2 = 12. 16, 12'den fazladır. Cevap A.",
           {"B": "En az öğrenci videoyu (2) seçmiştir.", "C": "Kitapçık + video = 6; maket 7'dir.", "D": "Sütunların boyları farklıdır."}, cizim=cz("sütun grafik", "Ürün anketi (V08)")))

G[f"{T}_02"] = v09()
S.append(Q("Görselde bir Osmanlı çeşmesinin bölümleri 1, 2, 3 ve 4 numaralarla işaretlenmiştir. Osmanlı çeşmelerinde yapım tarihi ve çeşmeyi yaptıran kişinin adı genellikle ön yüzde, taşa oyulmuş bir yazı levhasına yazılırdı.\n\nBu bilgilere göre yapım tarihi hangi numaralı bölüme yazılmış olabilir?",
           ["1", "2", "3", "4"], "A", "orta", "Tip2b", "görselli + bilgi", "resim", f"gorseller/{T}_02.svg", "a",
           "Mimari eserlerin kitabeleri, eser hakkında bilgi veren kanıtlardır.", "1 numaralı bölüm, çeşmenin ön yüzündeki yazı levhasıdır (kitabe). Yapım tarihi buraya yazılır. Cevap A.",
           {"B": "2 numaralı bölüm saçaktır; çeşmeyi yağmurdan korur.", "C": "3 numaralı bölüm suyun aktığı musluktur.", "D": "4 numaralı bölüm akan suyun biriktiği yalaktır."}, cizim=cz("detay", "Çeşme (V09)")))

G[f"{T}_03"] = v11()
S.append(Q("Ece, Osmanlı sanatıyla ilgili bir afiş hazırlamaktadır. Görseldeki afiş şablonunda en üstte sarı bir başlık alanı, ortada bir cami resmi ile çini tabak resmi, altta metin satırları ve iki kutu bulunmaktadır.\n\nAfişteki resimler dikkate alındığında başlık alanına yazılabilecek en uygun başlık aşağıdakilerden hangisidir?",
           ["Camilerimizi Süsleyen Sanat: Çini", "Mehter Müziğinin Çalgıları", "Osmanlı Ordusunun Savaşları", "Kervansaraylarda Bir Gece"], "A", "orta", "Tip5c", "görselli + yorum", "şablon", f"gorseller/{T}_03.svg", "b",
           "Bir üründe başlık, görseller ve metin birbiriyle uyumlu olmalıdır.", "Afişte cami ve çini tabak resimleri vardır. Bu resimlerle uyumlu başlık, camileri süsleyen çini sanatını anlatan başlıktır. Cevap A.",
           {"B": "Afişte mehter çalgısı yoktur.", "C": "Afişte savaşla ilgili resim yoktur.", "D": "Afişte kervansaray resmi yoktur."}, cizim=cz("şablon", "Afiş şablonu (V11)")))

G[f"{T}_04"] = v12()
S.append(Q("Görselde Defne, Osmanlı cami mimarisiyle ilgili hazırladığı sunumu tahtaya yansıtarak Ali ve Zeynep'e anlatmaktadır.\n\nDefne'nin yaptığı çalışma, ürün hazırlama sürecinin hangi aşamasıdır?",
           ["Oluşturduğu ürünü paylaşma", "Araştırma konusunu belirleme", "Kaynaklardan bilgi toplama", "Ürünün taslağını çizme"], "A", "kolay", "Tip2c", "görselli + süreç", "resim", f"gorseller/{T}_04.svg", "c",
           "Ürün sunum, sergi gibi yollarla başkalarıyla paylaşılır.", "Defne hazırladığı sunumu arkadaşlarına anlatmaktadır. Bu, ürünü paylaşma aşamasıdır. Cevap A.",
           {"B": "Konu belirleme sürecin başındadır; Defne'nin sunumu hazırdır.", "C": "Bilgi toplama sunum hazırlanmadan önce yapılır.", "D": "Taslak çizme ürün oluşturma aşamasındadır."}, cizim=cz("sahne", "Sunum (V12)")))

G[f"{T}_05"] = tablo_svg(["Yapı", "İşlevi"], [["İmaret", "Yoksullara ve öğrencilere yemek verilmesi"], ["Darüşşifa", "Hastaların tedavi edilmesi"], ["Medrese", "Öğrencilerin eğitim görmesi"], ["Kervansaray", "Yolcuların konaklaması"]], genis=[220, 680], ust="Vakıf yapıları")
S.append(Q("Tabloda Osmanlı'da vakıflarca yaşatılan bazı yapılar ve işlevleri verilmiştir.\n\nTablodaki bilgileri anlamını değiştirmeden en doğru biçimde ifade eden cümle aşağıdakilerden hangisidir?",
           ["İmarette yemek verilir, darüşşifada hasta tedavi edilir, medresede eğitim görülür, kervansarayda yolcu konaklar.", "İmarette hasta tedavi edilir, darüşşifada yemek verilir, medresede eğitim görülür, kervansarayda yolcu konaklar.", "İmarette yemek verilir, darüşşifada eğitim görülür, medresede hasta tedavi edilir, kervansarayda yolcu konaklar.", "İmarette yolcu konaklar, darüşşifada hasta tedavi edilir, medresede eğitim görülür, kervansarayda yemek verilir."], "A", "orta", "Tip5d", "tablolu + yeniden ifade", "tablo", f"gorseller/{T}_05.svg", "a",
           "Tablodaki bilgiler anlamı korunarak cümleye dönüştürülebilir.", "Tabloya göre imaret-yemek, darüşşifa-tedavi, medrese-eğitim, kervansaray-konaklama eşleşmektedir. Cevap A.",
           {"B": "İmaret ile darüşşifanın işlevleri yer değiştirmiştir.", "C": "Darüşşifa ile medresenin işlevleri yer değiştirmiştir.", "D": "İmaret ile kervansarayın işlevleri yer değiştirmiştir."}, cizim=cz("tablo", "Vakıf yapıları", "kod (svg)")))

G[f"{T}_06"] = kartlar([("1. kart", "Mehter çalgılarının seslerini dinletip resimlerini gösteren dijital sunum", {}), ("2. kart", "Bir caminin kartondan maketi", {}), ("3. kart", "Osmanlı yemeklerinin tariflerini içeren kitapçık", {})], sutun=1, numara=False, baslik="Ürün fikirleri")
S.append(Q("Bir öğrenci, mehter müziğini sınıf arkadaşlarına tanıtmak için bir ürün hazırlayacaktır. Kartlarda üç ürün fikri verilmiştir.\n\nÖğrencinin amacına en uygun ürün fikri hangisidir?",
           ["1. kart", "2. kart", "3. kart", "2. ve 3. kart"], "A", "kolay", "Tip3k", "görselli + seçme", "kart", f"gorseller/{T}_06.svg", "b",
           "Ürün, anlatılmak istenen konuya ve amaca uygun seçilmelidir.", "Mehter müziğini tanıtmak için çalgıların seslerini dinletip resimlerini gösteren dijital sunum en uygundur. Cevap A.",
           {"B": "Cami maketi mimariyle ilgilidir.", "C": "Yemek kitapçığı mutfak kültürüyle ilgilidir.", "D": "Bu iki fikir müzikle ilgili değildir."}, cizim=cz("kartlar", "Ürün fikirleri", "kod (svg)")))

S.append(Q("Osmanlı'daki bazı vakıf eserleriyle ilgili şu bilgiler verilmiştir:\n\nI. Çeşmeler vakıflar ve hayırseverler tarafından yaptırılırdı.\nII. Sadaka taşı, yardımlaşmayı gizli tutmak için kullanılırdı.\nIII. Osmanlı'da çeşmelerden su almak için ücret ödenirdi.\n\nBu bilgilerden hangileri doğrudur?",
           ["Yalnız I", "Yalnız III", "I ve II", "I, II ve III"], "C", "orta", "Tip1", "öncüllü + doğruluk değerlendirme", "metin", None, "a",
           "Vakıf eserleri toplumsal yardımlaşmayı yansıtır.", "Çeşmeleri vakıflar ve hayırseverler yaptırırdı (I). Sadaka taşı yardımın gizli yapılmasını sağlardı (II). Vakıf çeşmelerinden herkes ücretsiz su alırdı (III yanlış). Cevap C.",
           {"A": "II de doğrudur.", "B": "III yanlıştır.", "D": "III yanlıştır."}))

S.append(Q("Aşağıdakilerden hangisi Osmanlı'da gelişen kitap ve süsleme sanatlarından biri değildir?",
           ["Heykel yapımı", "Hat", "Tezhip", "Minyatür"], "A", "orta", "Tip3a", "olumsuz + sınıflama", "metin", None, "a",
           "Osmanlı'da kitap sanatları hat, tezhip, minyatür ve cilt gibi dallardan oluşur.", "Hat, tezhip ve minyatür Osmanlı kitap ve süsleme sanatlarıdır. Heykel yapımı Osmanlı'da gelişmiş bir sanat dalı değildir. Cevap A.",
           {"B": "Hat, güzel yazı sanatıdır.", "C": "Tezhip, altın ve boyalarla süsleme sanatıdır.", "D": "Minyatür, küçük boyutlu resim sanatıdır."}, kok_tipi="olumsuz"))

G[f"{T}_09"] = balonlar([("Kerem", "Bir ürün hazırlamak için kaynak araştırmaya gerek yok; aklıma gelenleri yazarım, yeterli olur.", dict(kiz=False, giysi=PAL[2], sac=1))])
S.append(Q("Görselde Kerem'in ürün hazırlamayla ilgili düşüncesi verilmiştir. Kerem'in düşüncesi yanlıştır.\n\nKerem'in düşüncesini düzeltmek için aşağıdakilerden hangisi söylenmelidir?",
           ["Ürün, güvenilir kaynaklardan toplanan bilgilere dayanmalıdır.", "Ürün, yalnızca resimlerden oluşmalı, hiç yazı içermemelidir.", "Ürün, yalnızca arkadaşlardan duyulanlarla hazırlanmalıdır.", "Ürün, sınıfa sunulmadan önce hemen atılmalıdır."], "A", "kolay", "Tip3d", "görselli + düzeltme", "konuşma", f"gorseller/{T}_09.svg", "b",
           "Ürün, kanıtlara ve doğru bilgilere dayanarak oluşturulur.", "Bir ürünün doğru ve inandırıcı olması için güvenilir kaynaklardan toplanan bilgilere dayanması gerekir. Cevap A.",
           {"B": "Ürünlerde yazı ve görsel birlikte kullanılabilir.", "C": "Duyulan bilgiler doğrulanmadan kullanılmamalıdır.", "D": "Ürün paylaşılmak için hazırlanır."}, cizim=cz("konuşma balonu", "Kerem'in düşüncesi", "kod (svg)")))

S.append(Q("Osmanlı şehirlerinde mahallelere çeşmeler yapılmıştı. Evlerin çoğunda akan su olmadığından halk içme ve kullanma suyunu bu çeşmelerden alırdı.\n\nÇeşmeler yapılmasaydı aşağıdakilerden hangisi beklenirdi?",
           ["Halkın temiz suya ulaşması zorlaşırdı.", "Evlerdeki su ihtiyacı azalırdı.", "Mahallelerde su daha kolay bulunurdu.", "İnsanlar suyu daha yakından taşırdı."], "A", "kolay", "Tip3c", "bağlam + varsayım", "metin", None, "a",
           "Çeşmeler, Osmanlı şehir hayatında temel bir ihtiyacı karşılamıştır.", "Çeşmeler olmasaydı evlerinde su olmayan halk temiz suya ulaşmakta zorlanırdı. Cevap A.",
           {"B": "Su ihtiyacı azalmaz.", "C": "Çeşme olmayınca su bulmak zorlaşır.", "D": "Çeşme olmayınca su daha uzaktan taşınır."}))

S.append(Q("\"Osmanlı'da minyatür sanatçıları (nakkaşlar) savaşları, şenlikleri ve şehirleri küçük boyutlu, renkli resimlerle anlatırdı. Matrakçı Nasuh'un çizdiği şehir minyatürleri, o dönemdeki şehirlerin görünümü hakkında bilgi verir.\"\n\nBu metinden yapılabilecek en uygun çıkarım aşağıdakilerden hangisidir?",
           ["Minyatürler, Osmanlı dönemi hakkında bilgi edinmemizi sağlayan kaynaklardandır.", "Minyatürler yalnızca süs amacıyla yapılmış, hiçbir bilgi vermez.", "Matrakçı Nasuh fotoğraf makinesi kullanmış olabilir; çünkü şehirleri ayrıntılı çizmiştir.", "Minyatürlerde yalnızca hayvan resimleri çizilir, insanlar çizilmezdi."], "A", "zor", "Tip3f", "uzun şıklı + çıkarım", "metin", None, "a",
           "Sanat eserleri, geçmişi anlamamızı sağlayan kanıtlardır.", "Metinde minyatürlerin savaşları, şenlikleri ve şehirleri anlattığı, şehirlerin görünümü hakkında bilgi verdiği yazmaktadır. Cevap A.",
           {"B": "Metinde minyatürlerin bilgi verdiği yazmaktadır.", "C": "Fotoğraf makinesi o dönemde yoktu; metinde de böyle bir bilgi yoktur. Bu ihtimal metne dayanmaz.", "D": "Metinde savaşların ve şenliklerin çizildiği yazmaktadır."}))

S.append(Q("Osmanlı camilerinin avlusunda bulunan, abdest almak için kullanılan, üstü çoğunlukla kubbeli ve çevresi musluklu yapıya ne ad verilir?",
           ["Şadırvan", "Sebil", "Kitabe", "Minare"], "A", "orta", "Tip4a", "kavram", "metin", None, "a",
           "Şadırvan, Osmanlı cami avlularının önemli bir öğesidir.", "Cami avlusunda abdest almak için yapılan musluklu yapı şadırvandır. Cevap A.",
           {"B": "Sebil, gelip geçenlere su ve şerbet dağıtılan yapıdır.", "C": "Kitabe, eserin bilgilerinin yazıldığı levhadır.", "D": "Minare, ezan okunan yüksek kuledir."}))

G[f"{T}_13"] = sutun_grafik("Sergide en beğenilen eser oylaması", ["Cami maketi", "Çini", "Ebru", "Hat"], [12, 9, 7, 4], eksen="Oy sayısı", ymax=14, adim=2, deger_yaz=True)
S.append(Q("Grafikte bir okul sergisinde ziyaretçilerin en beğendikleri eserler için verdikleri oyların sayısı gösterilmiştir. Her ziyaretçi yalnızca bir oy kullanmıştır.\n\nGrafiğe göre oylamaya kaç ziyaretçi katılmıştır?",
           ["32", "21", "28", "36"], "A", "kolay", "Tip5a", "grafikli + işlem", "grafik", f"gorseller/{T}_13.svg", "c",
           "Grafikteki bütün değerler toplanarak toplam bulunur.", "12 + 9 + 7 + 4 = 32. Cevap A.",
           {"B": "Cami maketine verilen oylar eklenmemiştir.", "C": "Hat için verilen oylar eklenmemiştir.", "D": "Hat için verilen oylar iki kez eklenmiştir."}, cizim=cz("sütun grafik", "Oylama", "kod (svg)")))

G[f"{T}_14"] = akis([("1", "Afişin konusu ve başlığı belirlenir"), ("2", "Konuyla ilgili görseller seçilir"), ("3", "?"), ("4", "Afiş okul panosuna asılır")], yon='yatay')
S.append(Q("Görseldeki akışta, bir öğrencinin Osmanlı kültürüyle ilgili afiş hazırlama adımları gösterilmiştir. Üçüncü kutu boş bırakılmıştır.\n\nBoş kutuya aşağıdakilerden hangisi yazılmalıdır?",
           ["Kısa ve doğru bilgi metinleri yazılır", "Afişin konusu yeniden seçilir", "Afiş hakkında görüşler toplanır", "Afiş panodan indirilir"], "A", "orta", "Tip3i", "görselli + sıralama", "şema", f"gorseller/{T}_14.svg", "b",
           "Ürün, başlık, görsel ve bilgi metinleriyle tamamlanır.", "Konu, başlık ve görseller belirlendikten sonra kısa ve doğru bilgi metinleri yazılarak afiş tamamlanır; sonra panoya asılır. Cevap A.",
           {"B": "Konu 1. adımda seçilmiştir.", "C": "Görüşler afiş paylaşıldıktan sonra toplanır.", "D": "Afiş henüz panoya asılmamıştır."}, cizim=cz("akış", "Afiş hazırlama", "kod (svg)")))

anahtar_s(S, 3763, {6: "C"})
yaz_set(KAZ, T, BAS + "Test 03", OC, S, G)
