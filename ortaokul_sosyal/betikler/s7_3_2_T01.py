from s7_3_2_ortak import *
G = {}; S = []; T = "T01"

G[f"{T}_01"] = v01()
S.append(Q("Haritada Hindistan'dan Avrupa'ya uzanan iki ticaret yolu gösterilmiştir. Kırmızı yol Osmanlı topraklarından geçen eski ticaret yoludur. Mavi yol ise Coğrafi Keşifler sonucunda bulunan ve Afrika'nın güneyini dolaşan deniz yoludur. 3 numaralı nokta Ümit Burnu'dur.\n\nHaritaya dayanarak aşağıdaki çıkarımlardan hangisi yapılabilir?",
           ["Mavi yolun kullanılmasıyla Hindistan'dan Avrupa'ya giden malların bir kısmı artık Osmanlı topraklarından geçmemeye başlamıştır.", "Mavi yol Osmanlı topraklarının ortasından geçmektedir.", "Kırmızı yol Afrika'nın güneyini dolaşmaktadır.", "İki yol da Amerika kıtasına ulaşmaktadır."], "A", "orta", "Tip2c", "harita + çıkarım", "harita", f"gorseller/{T}_01.svg", "b",
           "Ticaret yollarının yer değiştirmesi, yolların geçtiği ülkelerin gelirlerini etkiler.", "Mavi yol Afrika'nın güneyinden dolaşarak Hindistan'a ulaşır ve Osmanlı topraklarına uğramaz. Bu yol kullanıldıkça malların bir kısmı Osmanlı topraklarından geçmemeye başlamıştır. Cevap A.",
           {"B": "Mavi yol Osmanlı topraklarından geçmez; Afrika'yı dolaşır.", "C": "Afrika'yı dolaşan yol mavi yoldur.", "D": "Haritadaki yollar Hindistan ile Avrupa arasındadır; Amerika gösterilmemiştir."}, cizim=cz("harita", "Eski ve yeni ticaret yolu (V01)")))

G[f"{T}_02"] = v02(("Önce: Elle yazılan kitaplar", "Sonra: Baskı makinesi (1727)"))
S.append(Q("Görselin 1. bölümünde kitapların elle yazıldığı dönem, 2. bölümünde ise Osmanlı Devleti'nde 1727'de kurulan matbaa temsilî olarak gösterilmiştir.\n\nBu yeniliğin en önemli sonucu aşağıdakilerden hangisidir?",
           ["Kitaplar daha kısa sürede ve daha çok sayıda basılarak bilginin yayılması kolaylaşmıştır.", "Kitap yazmak tamamen yasaklanmıştır.", "İnsanlar okuma yazma öğrenmeyi bırakmıştır.", "Kitaplar daha pahalı ve daha az sayıda üretilmeye başlanmıştır."], "A", "kolay", "Tip2b", "görselli + sonuç", "resim", f"gorseller/{T}_02.svg", "ç",
           "Matbaa, bilginin hızlı ve ucuz çoğaltılmasını sağlamıştır.", "Elle yazılan bir kitap aylar sürerken baskı makinesi aynı kitabın çok sayıda kopyasını kısa sürede çıkarabilir. Böylece bilgi daha kolay yayılmıştır. Cevap A.",
           {"B": "Matbaa yazıyı yasaklamamış, çoğaltmıştır.", "C": "Kitap çoğaldıkça okuma ihtiyacı artar.", "D": "Baskı, kitabı daha ucuz ve daha çok sayıda üretmeyi sağlar."}, cizim=cz("önce/sonra", "El yazması ve matbaa (V02)")))

G[f"{T}_03"] = v03(("Önce: Köyde el tezgâhı", "Sonra: Fabrika, buharlı gemi, lokomotif"))
S.append(Q("Görselde 18. yüzyılın sonlarında önce Avrupa'da başlayan, sonra Osmanlı şehirlerine de ulaşan değişim temsilî olarak gösterilmiştir. 1. bölümde ürünler el tezgâhlarında, 2. bölümde ise buhar gücüyle çalışan makinelerle üretilmektedir.\n\nBu görselden aşağıdaki bilgilerden hangisi toplanabilir?",
           ["Üretimde el emeğinin yerini makineler almaya başlamıştır.", "Fabrikalarda yüzlerce işçi çalışmaktadır.", "El tezgâhında dokunan halılar fabrika ürünlerinden daha pahalıdır.", "Buharlı gemi İstanbul limanına gitmektedir."], "A", "kolay", "Tip2d", "görselli + bilgi toplama", "resim", f"gorseller/{T}_03.svg", "b",
           "Sanayi İnkılabı ile üretimde makineler kullanılmaya başlanmıştır.", "1. bölümde elle, 2. bölümde makineyle üretim yapılmaktadır. Görsel, üretimde makinelerin el emeğinin yerini almaya başladığını gösterir. Cevap A.",
           {"B": "Görselde işçi sayısı gösterilmemiştir.", "C": "Görselde fiyat bilgisi yoktur.", "D": "Görselde geminin gideceği liman gösterilmemiştir."}, cizim=cz("önce/sonra", "El tezgâhı ve fabrika (V03)")))

G[f"{T}_04"] = v05()
S.append(Q("Kartlarda 19. yüzyılda Osmanlı Devleti'nde kullanılmaya başlanan bazı yenilikler numaralarla gösterilmiştir.\n\nKartlardaki yeniliklerden hangileri doğrudan haberleşme alanıyla ilgilidir?",
           ["2, 4 ve 6", "1, 3 ve 5", "1, 2 ve 3", "3, 5 ve 6"], "A", "orta", "Tip2a", "görselli + sınıflama", "kart", f"gorseller/{T}_04.svg", "b",
           "Yenilikler etkiledikleri alanlara göre sınıflandırılabilir.", "Telgraf (2), gazete (4) ve mektup (6) haberleşmeyle ilgilidir. Lokomotif (1), buharlı gemi (3) ve istasyon (5) ise ulaşımla ilgilidir. Cevap A.",
           {"B": "Lokomotif, buharlı gemi ve istasyon ulaşımla ilgilidir.", "C": "Lokomotif ve buharlı gemi ulaşımla ilgilidir.", "D": "Buharlı gemi ve istasyon ulaşımla ilgilidir."}, cizim=cz("kartlar", "Ulaşım ve haberleşme (V05)")))

G[f"{T}_05"] = tablo_svg(["", "Yenilik", "Yıl"], [["1", "İlk Türk matbaasının kurulması", "1727"], ["2", "Nizam-ı Cedit ordusunun kurulması", "1793"], ["3", "Tanzimat Fermanı'nın ilanı", "1876"], ["4", "Kanun-ı Esasi'nin ilanı", "1876"]], genis=[50, 500, 140], ust="Selin'in tablosu")
S.append(Q("Selin, Osmanlı Devleti'nde yapılan bazı yenilikleri ve yıllarını tabloya yazmıştır. Öğretmeni tablodaki bir satırda yanlış bilgi olduğunu söylemiştir.\n\nTablodaki hangi numaralı satırda yanlış bilgi vardır?",
           ["3", "1", "2", "4"], "A", "orta", "Tip5b", "tablolu + hata bulma", "tablo", f"gorseller/{T}_05.svg", "ç",
           "Bilgiler güvenilir kaynaklarla karşılaştırılarak doğrulanır.", "Tanzimat Fermanı 1839'da ilan edilmiştir; 1876 Kanun-ı Esasi'nin ilan edildiği yıldır. 3. satır yanlıştır. Cevap A.",
           {"B": "İlk Türk matbaası 1727'de kurulmuştur.", "C": "Nizam-ı Cedit ordusu 1793'te kurulmuştur.", "D": "Kanun-ı Esasi 1876'da ilan edilmiştir."}, cizim=cz("tablo", "Selin'in tablosu", "kod (svg)")))

G[f"{T}_06"] = kartlar([("1. kaynak", "1727'den sonra İstanbul'da basılmış bir kitap ve onun baskı kaydı", {}), ("2. kaynak", "Bir Osmanlı tersanesinde yapılmış kadırganın çizimi", {}), ("3. kaynak", "Günümüzde çekilmiş bir köprü fotoğrafı", {})], sutun=1, baslik="Kaynak kartları")
S.append(Q("Bir öğrenci, matbaanın Osmanlı Devleti'nde kitap sayısını nasıl etkilediğini araştırmaktadır. Kartlarda ulaşabileceği bazı kaynaklar verilmiştir.\n\nÖğrencinin araştırması için en uygun kaynak hangisidir?",
           ["1. kaynak", "2. kaynak", "3. kaynak", "2. ve 3. kaynak"], "A", "kolay", "Tip3k", "görselli + kaynak seçme", "kart", f"gorseller/{T}_06.svg", "b",
           "Araştırmada konuyla doğrudan ilgili kaynak seçilir.", "Matbaanın etkisini araştıran öğrenci için matbaada basılmış kitap ve baskı kaydı doğrudan bilgi verir. Cevap A.",
           {"B": "Kadırga çizimi denizcilikle ilgilidir.", "C": "Günümüze ait köprü fotoğrafı matbaayla ilgili değildir.", "D": "Bu iki kaynak matbaayla ilgili değildir."}, cizim=cz("kartlar", "Kaynaklar", "kod (svg)")))

S.append(Q("Osmanlı Devleti'nde yapılan yeniliklerle ilgili şu bilgiler verilmiştir:\n\nI. III. Selim, Avrupa ordularıyla baş edebilmek için Nizam-ı Cedit adlı yeni bir ordu kurmuştur.\nII. Tanzimat Fermanı ile herkesin can ve mal güvenliğinin devlet güvencesinde olduğu ilan edilmiştir.\nIII. Kanun-ı Esasi, Osmanlı Devleti'nin ilk anayasasıdır.\n\nBu bilgilerden hangileri doğrudur?",
           ["Yalnız I", "I ve II", "II ve III", "I, II ve III"], "D", "orta", "Tip1", "öncüllü + bilgi", "metin", None, "ç",
           "Osmanlı yenilikleri askerî, hukuki ve siyasi alanları kapsamıştır.", "III. Selim Nizam-ı Cedit ordusunu kurmuştur (I). Tanzimat Fermanı can ve mal güvenliğini güvence altına almıştır (II). Kanun-ı Esasi Osmanlı'nın ilk anayasasıdır (III). Üçü de doğrudur. Cevap D.",
           {"A": "II ve III de doğrudur.", "B": "III de doğrudur.", "C": "I de doğrudur."}))

S.append(Q("Aşağıdakilerden hangisi 18 ve 19. yüzyıllarda Osmanlı Devleti'ni yenilik yapmaya yönelten nedenlerden biri değildir?",
           ["Osmanlı ordusunun Avrupa ordularını her savaşta kolayca yenmesi", "Avrupa'da sanayinin gelişip Osmanlı el üretiminin rekabet edememesi", "Ticaret yollarının değişmesiyle gelirlerin azalması", "Fransız İhtilali'nin yaydığı fikirlerin devletteki farklı toplulukları etkilemesi"], "A", "kolay", "Tip3a", "olumsuz + neden", "metin", None, "a",
           "Osmanlı yenilikleri, Avrupa karşısında gerilemeyi durdurma amacı taşır.", "Osmanlı ordusu bu dönemde Avrupa orduları karşısında yenilgiler almıştır. Ordunun her savaşı kolayca kazanması yenilik nedeni olamaz; zaten doğru da değildir. Cevap A.",
           {"B": "Sanayide geri kalmak yenilik nedenidir.", "C": "Gelirlerin azalması yenilik nedenidir.", "D": "Milliyetçilik fikirlerinin yayılması yenilik nedenidir."}, kok_tipi="olumsuz"))

G[f"{T}_09"] = balonlar([("Kerem", "Osmanlı Devleti yalnızca orduda yenilik yaptı; eğitim, haberleşme ve yönetim alanlarında hiçbir değişiklik olmadı.", dict(kiz=False, giysi=PAL[0], sac=1))])
S.append(Q("Görselde Kerem'in düşüncesi verilmiştir. Kerem'in düşüncesi yanlıştır.\n\nKerem'in düşüncesini düzeltmek için aşağıdakilerden hangisi söylenmelidir?",
           ["Ordunun yanında eğitim, haberleşme ve yönetimde de yenilikler yapılmıştır.", "Yenilikler orduda değil, yalnızca eğitim ve haberleşmede yapılmıştır.", "Yenilikler yalnızca haberleşmede yapılmış, telgraf ve posta kurulmuştur.", "Yeniliklerin hepsi 20. yüzyılda, Cumhuriyet döneminde yapılmıştır."], "A", "orta", "Tip3d", "görselli + düzeltme", "konuşma", f"gorseller/{T}_09.svg", "b",
           "Osmanlı yenilikleri birçok alanı etkilemiştir.", "Osmanlı Devleti ordunun yanında eğitim (yeni okullar), haberleşme (telgraf, posta) ve yönetim (Tanzimat, Kanun-ı Esasi) alanlarında da yenilik yapmıştır. Cevap A.",
           {"B": "Nizam-ı Cedit gibi askerî yenilikler de yapılmıştır.", "C": "Yenilikler ordu, eğitim ve yönetimde de yapılmıştır.", "D": "Yenilikler 18. yüzyılda başlamıştır."}, cizim=cz("konuşma balonu", "Kerem'in düşüncesi", "kod (svg)")))

S.append(Q("1855'te Osmanlı Devleti'nde telgraf kullanılmaya başlanmıştır. Telgrafla İstanbul'dan gönderilen bir haber uzak şehirlere aynı gün ulaşabilmiştir. Daha önce aynı haber atlı ulaklarla günler, hatta haftalar sonra ulaşabiliyordu.\n\nTelgraf kullanılmasaydı aşağıdakilerden hangisi beklenirdi?",
           ["Merkezin uzak bölgelerdeki olaylardan haberdar olması gecikirdi.", "Haberler uzak şehirlere daha hızlı ulaşırdı.", "Atlı ulaklara hiç ihtiyaç kalmazdı.", "Devlet uzak bölgeleri daha kolay yönetirdi."], "A", "orta", "Tip3c", "bağlam + varsayım", "metin", None, "c",
           "Haberleşme yenilikleri devletin geniş toprakları yönetmesini kolaylaştırmıştır.", "Telgraf olmasaydı haberler yine atlı ulaklarla günler sonra ulaşır, merkez uzak bölgelerdeki olaylardan geç haberdar olurdu. Cevap A.",
           {"B": "Telgraf olmasaydı haberler yavaş ulaşırdı.", "C": "Telgraf olmasaydı ulaklara yine ihtiyaç olurdu.", "D": "Haberleşme yavaşlayınca yönetmek zorlaşır."}))

S.append(Q("\"Avrupa'da fabrikalarda üretilen ucuz kumaşlar 19. yüzyılda Osmanlı pazarlarına yoğun olarak girdi. Elle dokuma yapan pek çok Osmanlı zanaatkârı bu ucuz kumaşlarla rekabet edemedi. Bazı tezgâhlar kapandı. Osmanlı Devleti de bu dönemde kendi fabrikalarını kurmaya çalıştı.\"\n\nBu metinden yapılabilecek en uygun çıkarım aşağıdakilerden hangisidir?",
           ["Avrupa'daki sanayileşme Osmanlı'daki el üretimini olumsuz etkilemiştir.", "Osmanlı'daki bütün zanaatkârlar işini kaybetmiş, ülkede hiç kumaş dokunmamıştır.", "Osmanlı'nın kurduğu fabrikalar kısa sürede Avrupa fabrikalarından daha çok üretim yapmış olabilir; çünkü devlet bu işe önem vermiştir.", "Avrupa kumaşları Osmanlı pazarlarına hiç girmemiştir."], "A", "zor", "Tip3f", "uzun şıklı + çıkarım", "metin", None, "c",
           "Sanayi İnkılabı, sanayileşemeyen ülkelerin üretimini olumsuz etkilemiştir.", "Metinde ucuz Avrupa kumaşlarıyla rekabet edemeyen zanaatkârların tezgâhlarının kapandığı anlatılmaktadır. Bu, sanayileşmenin Osmanlı el üretimini olumsuz etkilediğini gösterir. Cevap A.",
           {"B": "Metin \"pek çok\" ve \"bazı\" der; \"bütün\" ve \"hiç\" ifadeleri metne dayanmaz.", "C": "Metinde Osmanlı fabrikalarının üretim miktarına dair bilgi yoktur. Bu ihtimal metne dayanmaz.", "D": "Metinde Avrupa kumaşlarının yoğun olarak girdiği yazmaktadır."}))

S.append(Q("Padişahın yanında, halkın seçtiği temsilcilerin de yer aldığı bir meclisin bulunduğu yönetim şekline ne ad verilir?",
           ["Meşrutiyet", "Tanzimat", "Nizam-ı Cedit", "Lale Devri"], "A", "kolay", "Tip4a", "kavram", "metin", None, "ç",
           "Meşrutiyet, padişahın yanında halkın temsilcilerinin de yönetime katıldığı düzendir.", "Padişahın yanında halkın temsilcilerinden oluşan meclisin de yer aldığı düzen meşrutiyettir. Osmanlı'da I. Meşrutiyet 1876'da ilan edilmiştir. Cevap A.",
           {"B": "Tanzimat, 1839'da ilan edilen fermanla başlayan yenilik dönemidir.", "C": "Nizam-ı Cedit, III. Selim'in kurduğu ordudur.", "D": "Lale Devri, 1718-1730 arasındaki dönemdir."}))

G[f"{T}_13"] = sutun_grafik("İlk Türk matbaasında basılan kitaplar (temsilî)", ["Sözlük", "Tarih", "Coğrafya", "Dil bilgisi"], [3, 9, 3, 2], eksen="Kitap sayısı", ymax=10, adim=2, deger_yaz=True)
S.append(Q("Grafikte bir öğrencinin ilk Türk matbaasında basılan kitaplarla ilgili hazırladığı temsilî veriler konularına göre gösterilmiştir.\n\nGrafiğe göre tarih kitaplarının sayısı, diğer konulardaki kitapların toplamından kaç fazladır?",
           ["1", "0", "6", "9"], "A", "orta", "Tip5a", "grafikli + işlem", "grafik", f"gorseller/{T}_13.svg", "b",
           "Grafikteki veriler toplanıp karşılaştırılabilir.", "Diğer konular: 3 + 3 + 2 = 8. Tarih: 9. 9 − 8 = 1. Cevap A.",
           {"B": "Tarih kitaplarının sayısı 8 sanılırsa bulunur.", "C": "Tarih ile sözlük kitaplarının farkıdır.", "D": "Tarih kitaplarının sayısıdır."}, cizim=cz("sütun grafik", "Basılan kitaplar", "kod (svg)")))

G[f"{T}_14"] = akis([("1", "Avrupa orduları güçlenir"), ("2", "Osmanlı ordusu yenilgiler alır"), ("3", "?"), ("4", "Avrupa'dan uzmanlar getirilir")], yon='yatay')
S.append(Q("Görseldeki akışta, Osmanlı Devleti'nin askerî alanda yenilik yapma sürecine ait adımlar gösterilmiştir. Üçüncü kutu boş bırakılmıştır.\n\nBoş kutuya aşağıdakilerden hangisi yazılmalıdır?",
           ["Orduyu yeni düzene göre yenileme kararı alınır", "Yeni ordu bütün savaşları kazanır", "Osmanlı ordusu Avrupa ordularını yener", "Ordu tamamen dağıtılır"], "A", "orta", "Tip3i", "görselli + sıralama", "şema", f"gorseller/{T}_14.svg", "a",
           "Askerî yenilgiler, Osmanlı'yı orduyu yenilemeye yöneltmiştir.", "Yenilgiler sonrasında orduyu yenileme kararı alınır; bu kararı uygulamak için de Avrupa'dan uzmanlar getirilir. Cevap A.",
           {"B": "Yeni ordunun bütün savaşları kazanması kesin değildir; ayrıca yeni ordu, uzmanlar getirilmeden kurulamaz.", "C": "Yenilgiden sonra doğrudan zafer adımı gelmez.", "D": "Amaç orduyu dağıtmak değil, yenilemektir."}, cizim=cz("akış", "Askerî yenilik süreci", "kod (svg)")))

anahtar_s(S, 3751, {6: "D"})
yaz_set(KAZ, T, BAS + "Test 01", OC, S, G)
