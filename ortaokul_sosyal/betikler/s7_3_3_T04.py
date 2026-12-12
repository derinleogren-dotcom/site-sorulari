from s7_3_3_ortak import *
G = {}; S = []; T = "T04"

G[f"{T}_01"] = v01()
S.append(Q("Görselde bir Osmanlı külliyesinin yukarıdan görünüşü temsilî olarak çizilmiştir. Krokinin üst kısmı kuzeyi göstermektedir. Numaralı yapılar şunlardır: 1 cami, 2 medrese, 3 imaret, 4 darüşşifa, 5 hamam, 6 çarşı.\n\nKrokiye göre caminin tam güneyinde (hemen aşağısında) bulunan yapı hangisidir?",
           ["Çarşı", "Medrese", "Darüşşifa", "İmaret"], "A", "orta", "Tip3j", "görselli + okuma", "kroki", f"gorseller/{T}_01.svg", "a",
           "Krokide yönler bulunarak yapıların yerleri belirlenir.", "Caminin (1) hemen güneyinde, krokinin alt ortasında 6 numaralı yapı yer alır; bu yapı çarşıdır. Cevap A.",
           {"B": "Medrese (2) caminin kuzeybatısındadır.", "C": "Darüşşifa (4) caminin güneybatısındadır.", "D": "İmaret (3) caminin kuzeydoğusundadır."}, cizim=cz("kroki", "Külliye (V01)")))

G[f"{T}_02"] = v03()
S.append(Q("Kartlarda Osmanlı'ya ait bazı vakıf eserleri gösterilmiştir. 2 numaralı kartta sadaka taşı vardır. İhtiyacı olmayanlar bu taşın üstündeki çukura para bırakır, ihtiyacı olanlar da buradan ihtiyacı kadar alırdı.\n\nSadaka taşı uygulaması Osmanlı toplumunun hangi değerini yansıtmaktadır?",
           ["Yardımlaşmayı karşılık beklemeden ve gizlilik içinde yapmayı", "Herkesin vergisini devlete zamanında ödemesini", "Esnafın mallarını pazarlıkla satmasını", "Paranın yalnızca evlerde saklanmasını"], "A", "orta", "Tip2a", "görselli + değer", "kart", f"gorseller/{T}_02.svg", "a",
           "Vakıf eserleri yardımlaşma ve dayanışma değerlerini yansıtır.", "Sadaka taşında yardım eden ve alan birbirini görmez; kimse karşılık beklemez. Bu, gizli ve karşılıksız yardımlaşmayı yansıtır. Cevap A.",
           {"B": "Sadaka taşı vergiyle ilgili değildir.", "C": "Sadaka taşında alışveriş yapılmaz.", "D": "Taşa bırakılan para ihtiyaç sahiplerine ulaşır."}, cizim=cz("kartlar", "Vakıf eserleri (V03)")))

G[f"{T}_03"] = v06()
S.append(Q("Görseldeki akışta bir öğrencinin Osmanlı kültürüyle ilgili ürün hazırlama süreci simgelerle gösterilmiştir: büyüteç (araştırma), kitap (bilgi toplama), boya paleti (ürün oluşturma) ve pano (paylaşma).\n\nBu akışa dayanarak aşağıdakilerden hangisi söylenebilir?",
           ["Ürün, araştırma ve bilgi toplamadan sonra oluşturulup paylaşılmıştır.", "Ürün paylaşıldıktan sonra araştırmaya başlanmıştır.", "Öğrenci ürünü hazırlarken hiç kaynak kullanmamıştır.", "Ürün oluşturulmadan önce panoda sergilenmiştir."], "A", "kolay", "Tip3b", "görselli + çıkarım", "akış", f"gorseller/{T}_03.svg", "b",
           "Ürün oluşturma; araştırma, bilgi toplama, oluşturma ve paylaşma aşamalarından geçer.", "Oklar büyüteçten kitaba, kitaptan palete, paletten panoya gitmektedir. Ürün, araştırma ve bilgi toplamadan sonra oluşturulup paylaşılmıştır. Cevap A.",
           {"B": "Paylaşma son adımdır.", "C": "Kitap simgesi kaynak kullanıldığını gösterir.", "D": "Pano, ürün oluşturulduktan sonra gelir."}, cizim=cz("akış", "Ürün süreci (V06)")))

G[f"{T}_04"] = v08()
S.append(Q("Grafikte bir sınıfta Osmanlı kültürüyle ilgili hazırlanacak ürün türü için yapılan anketin sonuçları gösterilmiştir. Simgeler soldan sağa pano, cami maketi, dijital sunum, kitapçık ve video ürünlerini göstermektedir. Ankete katılan her öğrenci yalnızca bir ürün seçmiştir.\n\nGrafiğe göre ankete kaç öğrenci katılmıştır?",
           ["28", "22", "26", "30"], "A", "kolay", "Tip2b", "grafikli + bilgi", "grafik", f"gorseller/{T}_04.svg", "a",
           "Grafikteki değerler doğru okunarak toplam bulunur.", "9 + 7 + 6 + 4 + 2 = 28. Cevap A.",
           {"B": "Dijital sunumu seçenler eklenmemiştir.", "C": "Videoyu seçenler eklenmemiştir.", "D": "Videoyu seçenler iki kez eklenmiştir."}, cizim=cz("sütun grafik", "Ürün anketi (V08)")))

G[f"{T}_05"] = kartlar([("İpucu 1", "Kâğıt üzerine yapılır.", {}), ("İpucu 2", "Özel kıvamlı su dolu bir teknenin yüzeyine boyalar serpilir.", {}), ("İpucu 3", "Su üzerinde oluşan desen kâğıda aktarılır.", {})], sutun=1, numara=False, baslik="Bilmece kartları")
S.append(Q("Kartlarda Osmanlı'da gelişen bir sanat dalıyla ilgili ipuçları verilmiştir.\n\nİpuçlarında anlatılan sanat dalı aşağıdakilerden hangisidir?",
           ["Ebru", "Tezhip", "Hat", "Minyatür"], "A", "kolay", "Tip4b", "görselli + kavram", "kart", f"gorseller/{T}_05.svg", "a",
           "Ebru, su üzerindeki boyaların kâğıda aktarılmasıyla yapılan sanattır.", "Su yüzeyine boya serpilip desenin kâğıda aktarılması ebrudur. Cevap A.",
           {"B": "Tezhip, altın ve boyalarla süsleme sanatıdır.", "C": "Hat, güzel yazı sanatıdır.", "D": "Minyatür, küçük boyutlu resim sanatıdır."}, cizim=cz("kartlar", "Bilmece", "kod (svg)")))

G[f"{T}_06"] = tablo_svg(["Mimari", "El sanatları", "Müzik"], [["Cami", "Halı", "Mehter"], ["Çeşme", "Çini", "Kervansaray"]], genis=[300, 300, 300], ust="Burak'ın sınıflandırması")
S.append(Q("Burak, Osmanlı kültür unsurlarını ilgili oldukları alanlara göre tabloya yerleştirmiştir. Burak bir unsuru yanlış sütuna yazmıştır.\n\nYanlış sütuna yazılan unsur aşağıdakilerden hangisidir?",
           ["Kervansaray", "Çini", "Çeşme", "Mehter"], "A", "kolay", "Tip3e", "tablolu + sınıflama", "tablo", f"gorseller/{T}_06.svg", "a",
           "Kültür unsurları özelliklerine göre sınıflandırılır.", "Kervansaray bir yapıdır; mimari sütununda olmalıdır, müzikle ilgili değildir. Cevap A.",
           {"B": "Çini bir el sanatıdır.", "C": "Çeşme bir mimari eserdir.", "D": "Mehter bir müzik topluluğudur."}, cizim=cz("tablo", "Burak'ın tablosu", "kod (svg)")))

S.append(Q("Osmanlı kültürüyle ilgili şu bilgiler verilmiştir:\n\nI. Karagöz ve Hacivat bir gölge oyunudur.\nII. Selimiye Camii İstanbul'dadır.\nIII. Çini yapımında pişirilmiş topraktan yararlanılır.\n\nBu bilgilerden hangileri doğrudur?",
           ["Yalnız I", "I ve III", "II ve III", "I, II ve III"], "B", "orta", "Tip1", "öncüllü + doğruluk değerlendirme", "metin", None, "a",
           "Kültür unsurlarının özellikleri doğru bilgilerle ayırt edilir.", "Karagöz ve Hacivat bir gölge oyunudur (I). Selimiye Camii Edirne'dedir (II yanlış). Çini pişirilmiş toprak üzerine yapılır (III). Cevap B.",
           {"A": "III de doğrudur.", "C": "II yanlıştır.", "D": "II yanlıştır."}))

S.append(Q("Aşağıdakilerden hangisi bir külliyenin topluma sunduğu hizmetlerden biri değildir?",
           ["Ordu için top ve tüfek üretmek", "Hastaları tedavi etmek", "Öğrencilere eğitim vermek", "Yoksullara yemek dağıtmak"], "A", "kolay", "Tip3a", "olumsuz + bilgi", "metin", None, "a",
           "Külliyeler sağlık, eğitim, beslenme gibi sosyal hizmetler sunardı.", "Külliyelerde darüşşifa, medrese ve imaret gibi sosyal hizmet yapıları bulunurdu. Silah üretimi külliyenin hizmeti değildir. Cevap A.",
           {"B": "Darüşşifada hastalar tedavi edilirdi.", "C": "Medresede eğitim verilirdi.", "D": "İmarette yemek dağıtılırdı."}, kok_tipi="olumsuz"))

G[f"{T}_09"] = balonlar([("Selin", "Hazırladığımız çini afişini okul panosuna asarak diğer sınıflarla paylaşabiliriz.", dict(kiz=True, giysi=PAL[4], sac=1)),
                         ("Burak", "Ürünü paylaşırken yararlandığımız kaynakları belirtmemize gerek yok.", dict(kiz=False, giysi=PAL[5], sac=2))])
S.append(Q("Görselde iki öğrencinin hazırladıkları ürünü paylaşmayla ilgili düşünceleri verilmiştir.\n\nHangi öğrencinin düşüncesi ürün paylaşmayla ilgili doğru bir davranışı yansıtmaktadır?",
           ["Yalnız Selin'in", "Yalnız Burak'ın", "Hem Selin'in hem Burak'ın", "Hiçbirinin"], "A", "orta", "Tip3k", "görselli + değerlendirme", "konuşma", f"gorseller/{T}_09.svg", "c",
           "Ürün paylaşılırken kaynaklar belirtilir.", "Ürünü okul panosunda paylaşmak doğru bir davranıştır; Selin doğrudur. Ürünü paylaşırken kaynakları belirtmek gerekir; Burak yanlıştır. Cevap A.",
           {"B": "Kaynakları belirtmek gerekir.", "C": "Burak'ın düşüncesi yanlıştır.", "D": "Selin'in düşüncesi doğrudur."}, cizim=cz("konuşma balonu", "Selin ve Burak", "kod (svg)")))

S.append(Q("Osmanlı'da kervansaraylar ticaret yolları üzerinde, birbirine yaklaşık bir günlük yol uzaklıkta kurulurdu. Tüccarlar, yolcular ve hayvanları burada güvenle konaklardı.\n\nKervansaraylar olmasaydı aşağıdakilerden hangisi beklenirdi?",
           ["Tüccarların yolculuğu daha tehlikeli ve zor olurdu.", "Ticaret yolları daha güvenli olurdu.", "Tüccarlar her gece güvenle konaklardı.", "Ticaret daha hızlı gelişirdi."], "A", "orta", "Tip3c", "bağlam + varsayım", "metin", None, "a",
           "Kervansaraylar ticaretin güvenle sürmesini sağlamıştır.", "Kervansaray olmasaydı tüccarlar geceleri güvenli bir yer bulamaz, yolculuk tehlikeli ve zor olurdu. Cevap A.",
           {"B": "Konaklama yeri olmayınca güvenlik azalır.", "C": "Kervansaray olmadan güvenli konaklama zorlaşır.", "D": "Zorlaşan yolculuk ticareti yavaşlatır."}))

S.append(Q("\"Osmanlı döneminde İznik, çini üretiminin en önemli merkezi oldu. Lale, karanfil ve sümbül gibi çiçek desenleri çinilerde sıkça kullanıldı. Bu çiniler camilerin, sarayların ve türbelerin duvarlarını süsledi.\"\n\nBu metinden yapılabilecek en uygun çıkarım aşağıdakilerden hangisidir?",
           ["Çiçek desenleri Osmanlı çini sanatında önemli bir yer tutmuştur.", "İznik çinileri yalnızca tabak yapımında kullanılmıştır.", "Çinilerdeki desenler Avrupa'dan getirilmiş olabilir; çünkü çiniler çok renklidir.", "Çiniler yalnızca evlerin mutfaklarında kullanılmıştır."], "A", "zor", "Tip3f", "uzun şıklı + çıkarım", "metin", None, "a",
           "Doğadan alınan motifler Osmanlı süsleme sanatının temel öğeleridir.", "Metinde lale, karanfil ve sümbül gibi çiçek desenlerinin çinilerde sıkça kullanıldığı yazmaktadır. Cevap A.",
           {"B": "Metinde çinilerin cami, saray ve türbe duvarlarını süslediği yazmaktadır.", "C": "Metinde desenlerin nereden geldiğine dair bilgi yoktur. Bu ihtimal metne dayanmaz.", "D": "Metinde çinilerin büyük yapılarda kullanıldığı yazmaktadır."}))

S.append(Q("Hat sanatıyla uğraşan, yazıyı güzel ve kurallı biçimde yazan sanatçıya ne ad verilir?",
           ["Hattat", "Nakkaş", "Mimar", "Meddah"], "A", "kolay", "Tip4a", "kavram", "metin", None, "a",
           "Hattatlar, Osmanlı kitap sanatlarının önemli ustalarıdır.", "Hat sanatıyla uğraşan sanatçı hattattır. Cevap A.",
           {"B": "Nakkaş, minyatür ve süsleme sanatçısıdır.", "C": "Mimar, yapıları tasarlayan kişidir.", "D": "Meddah, hikâye anlatan halk sanatçısıdır."}))

G[f"{T}_13"] = sutun_grafik("Okul gezisinde görülen eserler", ["Cami", "Çeşme", "Hamam", "Kervansaray"], [4, 7, 2, 3], eksen="Eser sayısı", ymax=8, adim=2, deger_yaz=True)
S.append(Q("Grafikte bir sınıfın Osmanlı eserlerini görmek için yaptığı okul gezisinde gördüğü eserlerin sayısı gösterilmiştir.\n\nGezide toplam kaç eser görülmüştür?",
           ["16", "9", "12", "14"], "A", "kolay", "Tip5a", "grafikli + işlem", "grafik", f"gorseller/{T}_13.svg", "a",
           "Grafikteki bütün değerler toplanarak toplam bulunur.", "4 + 7 + 2 + 3 = 16. Cevap A.",
           {"B": "Çeşme dışındaki eserlerin toplamıdır.", "C": "Cami sayısı eklenmemiştir.", "D": "Hamam sayısı eklenmemiştir."}, cizim=cz("sütun grafik", "Gezi eserleri", "kod (svg)")))

G[f"{T}_14"] = akis([("1", "Sunum konusu belirlenir"), ("2", "Bilgi ve görseller toplanır"), ("3", "Sunum dosyası hazırlanır"), ("4", "?")], yon='yatay')
S.append(Q("Görseldeki akışta, bir öğrencinin Osmanlı mimarisiyle ilgili sunum hazırlama adımları gösterilmiştir. Dördüncü kutu boş bırakılmıştır.\n\nBoş kutuya aşağıdakilerden hangisi yazılmalıdır?",
           ["Sunum sınıfa yapılır, sorular cevaplanır", "Sunumun konusu yeniden belirlenir", "Kütüphaneden kaynak kitap alınır", "Sunum için görseller aranır"], "A", "kolay", "Tip3i", "görselli + sıralama", "şema", f"gorseller/{T}_14.svg", "c",
           "Ürün oluşturulduktan sonra paylaşılır.", "Sunum dosyası hazırlandıktan sonra sunum sınıfa yapılarak paylaşılır. Cevap A.",
           {"B": "Konu 1. adımda belirlenmiştir.", "C": "Kaynak bulma 2. adımın içindedir.", "D": "Görseller 2. adımda toplanmıştır."}, cizim=cz("akış", "Sunum hazırlama", "kod (svg)")))

anahtar_s(S, 3764, {6: "B"})
yaz_set(KAZ, T, BAS + "Test 04", OC, S, G)
