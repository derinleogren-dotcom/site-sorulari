from s7_2_2_ortak import *
G = {}; S = []; T = "O2"

G[f"{T}_01"] = v09("Bölgesel sorun", "Küresel sorun")
S.append(OQ("Görseldeki kartlarda bazı sorunlar gösterilmiştir: 1 yalnızca bir şehri etkileyen sel, 2 fabrika kaynaklı hava kirliliği, 3 savaş nedeniyle kurulan çadır kent, 4 bir köydeki heyelan, 5 dünyanın genelinde sıcaklıkların artması, 6 bir bölgedeki deprem.\n\nAşağıdaki soruları cevaplayınız.",
            [("a", "1, 4, 5 ve 6 numaralı kartların numaralarını görseldeki uygun kutulara yazınız.", "Bölgesel sorun: 1, 4, 6. Küresel sorun: 5. Her doğru yerleştirme 2 puan. Bir sorunun bölgesel ya da küresel olması nedenine göre değil, etkilediği alana göre belirlenir; 1 numaralı kart bölgeseldir.", 8, "b"),
             ("b", "2 numaralı karttaki hava kirliliğinin hangi durumda bölgesel, hangi durumda küresel bir soruna dönüşebileceğini açıklayınız.", "Bölgesel (3): kirlilik yalnızca fabrikanın bulunduğu şehri ya da komşu ülkeleri etkiliyorsa. Küresel (3): dünyadaki pek çok fabrikanın saldığı gazlar birikerek küresel ısınmaya ve iklim değişikliğine katkı sağlıyorsa.", 6, "c")],
            "orta", "K15", f"gorseller/{T}_01.svg", "kart", "Bir sorunun bölgesel ya da küresel olması etki alanına bağlıdır.", "", cizim=cz("sınıflama", "Sorun kartları (V09)")))

G[f"{T}_02"] = v03()
S.append(OQ("Görselde ülkesindeki savaştan kaçan insanlar için kurulmuş bir çadır kent ve yardım kolileri gösterilmiştir. Türkiye, dünyada en çok sığınmacıya ev sahipliği yapan ülkelerden biridir. Bir öğrenci şöyle demiştir:\n\nKerem: \"Sığınmacılara yardım etmek yalnızca insanlara yardım etmek değildir; bölgedeki barışa da katkı sağlar.\"\n\nAşağıdaki soruları cevaplayınız.",
            [("a", "Kerem'in yorumunu destekleyen bir gerekçe yazınız.", "Uygun gerekçe (6): Temel ihtiyaçları karşılanan insanlar güvenli bir ortamda yaşar; açlık, yoksulluk ve çaresizlikten doğabilecek yeni sorunlar ve gerginlikler azalır; ülkeler arasında dostluk ve güven artar. Barışla bağ kurmadan yalnızca 'yardım iyidir' gibi cevap 2 puan.", 6, "c"),
             ("b", "Türkiye'nin sığınmacılara sunduğu İKİ hizmeti yazınız.", "Her uygun hizmet 2 puan: barınma, sağlık, eğitim, gıda ve giyecek yardımı.", 4, "a")],
            "orta", "K13", f"gorseller/{T}_02.svg", "resim", "İnsani yardım bölgesel barışa katkı sağlar.", "", cizim=cz("sahne", "Çadır kent (V03)")))

G[f"{T}_03"] = v07()
S.append(OQ("Görselde Türkiye'nin desteğiyle kurak bir bölgede açılan bir su kuyusu gösterilmiştir.\n\nAşağıdaki soruları cevaplayınız.",
            [("a", "Bu çalışma \"acil yardım\" mı yoksa \"kalıcı çözüm\" mü örneğidir? Seçiminizi gerekçesiyle yazınız.\nSeçimim: ______  Gerekçem: ______", "Kalıcı çözüm (1). Gerekçe (5): kuyu yıllarca kullanılabilir; bölge halkı her seferinde dışarıdan su yardımı beklemeden temiz suya ulaşır. Gerekçe yoksa seçime puan verilmez. 'Acil yardım' seçilip yalnızca suyun hemen sağlandığı gerekçe gösterilirse 2 puan.", 6, "b"),
             ("b", "Bu kuyunun bölge halkının hayatına İKİ etkisini yazınız.", "Her uygun etki 3 puan: temiz suya yakından ulaşma; sudan kaynaklanan hastalıkların azalması; su taşımak için harcanan zamanın azalması (çocukların okula gidebilmesi); tarım ve hayvancılığın gelişmesi; insanların yaşadığı yeri terk etmek zorunda kalmaması.", 6, "a")],
            "kolay", "K4", f"gorseller/{T}_03.svg", "resim", "Kalıcı çözümler uzun süre fayda sağlar.", "", cizim=cz("sahne", "Su kuyusu (V07)")))

G[f"{T}_04"] = v10()
S.append(OQ("Görselde ortadaki termometre küresel ısınmayı, çevresindeki kutular ise küresel ısınmanın bazı sonuçlarını göstermektedir: sel, kuraklık ve insanların yaşadıkları yeri terk etmek zorunda kalması. Dördüncü kutu boş bırakılmıştır.\n\nAşağıdaki soruları cevaplayınız.",
            [("a", "Boş kutuya küresel ısınmanın bir sonucunu yazınız.", "Uygun sonuç (3): buzulların erimesi, deniz seviyesinin yükselmesi, orman yangınlarının artması, bazı canlı türlerinin yok olması, tarım ürünlerinin azalması. Görselde zaten verilmiş sonuçlar (sel, kuraklık, göç) puan almaz.", 3, "a"),
             ("b", "Görseldeki modele benzer bir şema çizerek \"bölgesel savaş\" sorununun ÜÇ sonucunu gösteriniz.", "Şema: ortada \"bölgesel savaş\", çevresinde üç sonuç; her uygun sonuç 3 puan: göç ve sığınmacı sorunu, can kayıpları, yıkılan şehirler, ticaretin azalması, gıda sıkıntısı, komşu ülkelerde güvenlik sorunları. Şema çizilmeden yalnızca sonuçlar yazılırsa her sonuç 2 puan.", 9, "a")],
            "orta", "K14", f"gorseller/{T}_04.svg", "şema", "Bir sorunun birden çok sonucu olabilir.", "", cizim=cz("neden-sonuç", "Küresel ısınma (V10)")))

G[f"{T}_05"] = tablo_svg(["Sorun", "Türkiye'nin katkısı"], [["Gıda sıkıntısı", "Tahıl gemilerinin geçişi için arabuluculuk"], ["İklim değişikliği", "Deprem bölgesine arama kurtarma ekibi gönderilmesi"], ["Bir ülkede deprem", "Paris İklim Anlaşması'nın onaylanması"], ["Kuraklık", "Su kuyuları açılması"]], genis=[280, 600], ust="Ozan'ın tablosu")
S.append(OQ("Ozan, bazı sorunları ve Türkiye'nin bu sorunların çözümüne katkısını tabloya yazmıştır. Ancak tabloda İKİ satırın katkıları yer değiştirmiştir.\n\nAşağıdaki soruyu cevaplayınız.",
            [("a", "Hatalı satırları bulunuz ve doğru eşleştirmeyi yazınız.", "İklim değişikliği · Paris İklim Anlaşması'nın onaylanması (bulma 3 + düzeltme 3). Bir ülkede deprem · arama kurtarma ekibi gönderilmesi (bulma 3 + düzeltme 3). Doğru satırlar (gıda sıkıntısı, kuraklık) hatalı gösterilirse her biri için 2 puan düşülür.", 12, "b")],
            "kolay", "K1", f"gorseller/{T}_05.svg", "tablo", "Her katkı, yöneldiği sorunla eşleştirilir.", "", cizim=cz("tablo", "Ozan'ın tablosu", "kod (svg)")))

G[f"{T}_06"] = sutun_grafik("Bir kampanyada sınıfların topladığı battaniye", ["7-A", "7-B", "7-C", "7-D"], [35, 50, 20, 45], eksen="Battaniye sayısı", ymax=60, adim=10, deger_yaz=True)
S.append(OQ("Bir okul, deprem bölgesi için battaniye toplama kampanyası düzenlemiştir. Grafikte sınıfların topladığı battaniye sayısı gösterilmiştir. 40'tan fazla battaniye toplayan sınıflara teşekkür belgesi verilecektir. Okulun hedefi 200 battaniye toplamaktır.\n\nAşağıdaki soruları cevaplayınız.",
            [("a", "En çok ve en az battaniye toplayan sınıflar arasındaki farkı bulunuz.", "50 − 20 = 30 (4). Yalnızca sınıflar doğru yazılırsa 2 puan.", 4, "a"),
             ("b", "Teşekkür belgesi alacak sınıfları yazınız.", "7-B ve 7-D (her biri 2 puan; yanlış sınıf eklenirse 1 puan düşülür).", 4, "b"),
             ("c", "Okulun hedefine ulaşması için kaç battaniye daha toplanması gerektiğini bulunuz.", "Toplam 35 + 50 + 20 + 45 = 150 (2); 200 − 150 = 50 battaniye (2).", 4, "a")],
            "orta", "K10", f"gorseller/{T}_06.svg", "grafik", "Yardım kampanyaları planlı yürütülür.", "", cizim=cz("sütun grafik", "Battaniye kampanyası", "kod (svg)")))

G[f"{T}_07"] = kartlar([("YARDIM KAMPANYASI DUYURUSU", "Deprem bölgesi için yardım topluyoruz. · Kabul edilen ürünler: battaniye, kışlık mont, konserve gıda, şişe su · Kabul edilmeyen ürünler: ambalajı açılmış gıda, kullanılmış ilaç · Tarih: 3-14 Şubat · Teslim yeri: okul spor salonu", {})], sutun=1, numara=False, baslik="Okul panosu")
S.append(OQ("Görselde bir okulun panosuna asılan yardım kampanyası duyurusu verilmiştir. Ayşe kampanyaya şu ürünleri getirmiştir: ambalajı açılmış bir paket bisküvi, bir battaniye, kullanılmış bir kutu ilaç, iki şişe su.\n\nAşağıdaki soruları cevaplayınız.",
            [("a", "Ayşe'nin getirdiği ürünlerden hangilerinin kabul edileceğini yazınız.", "Battaniye ve şişe su (her biri 2 puan; kabul edilmeyen ürün eklenirse 1 puan düşülür).", 4, "b"),
             ("b", "Ambalajı açılmış gıdaların ve kullanılmış ilaçların neden kabul edilmediğini açıklayınız.", "Uygun açıklama (4): bozulmuş ya da kirlenmiş olabilirler; afet bölgesindeki insanların sağlığına zarar verebilirler.", 4, "a"),
             ("c", "Kampanyada neden battaniye ve kışlık mont istendiğini kampanya tarihini dikkate alarak açıklayınız.", "Kampanya şubat ayında, yani kış mevsiminde yapılmaktadır; afet bölgesindeki insanların soğuktan korunması gerekir (4). Yalnızca 'soğuk olduğu için' yazılırsa 2 puan.", 4, "c")],
            "kolay", "K8", f"gorseller/{T}_07.svg", "belge", "Yardım kampanyalarında ihtiyaca uygun ve güvenli ürünler toplanır.", "", cizim=cz("belge", "Kampanya duyurusu", "kod (svg)")))

S.append(OQ("Aşağıda bir olaydan yola çıkılarak Türkiye'nin rolüne ilişkin yapılmış bir yorum model olarak verilmiştir.\n\nModel: Olay: \"Türkiye, 2023'te selden etkilenen Libya'ya sahra hastanesi taşıyan gemiler gönderdi.\" · Yorum: \"Türkiye, başka ülkelerde yaşanan afetlerde sağlık desteği vererek insani sorunların çözümüne katkı sağlamaktadır.\"\n\nOlay 1: \"Türkiye ve Finlandiya'nın öncülüğünde 2010'da Birleşmiş Milletlerde, anlaşmazlıkların konuşarak çözülmesini destekleyen ülkelerden oluşan Arabuluculuk Dostları Grubu kuruldu.\"\nOlay 2: \"Birleşmiş Milletler, Türkiye'nin de öncülük ettiği bir kararla 30 Mart'ı Uluslararası Sıfır Atık Günü ilan etti.\"\n\nAşağıdaki soruyu cevaplayınız.",
            [("a", "Siz de modele uygun olarak Olay 1 ve Olay 2 için birer yorum yazınız.", "Her yorum 8 puan: olaydaki bilgiyle uyum (3), Türkiye'nin rolünü (arabuluculuk / çevre koruma) doğru adlandırma (3), abartısız ve nesnel dil (2). Örnek 1: \"Türkiye, anlaşmazlıkların barışçıl yollarla çözülmesini uluslararası düzeyde desteklemektedir.\" Örnek 2: \"Türkiye, atıkların azaltılması konusunda dünyada farkındalık oluşturulmasına öncülük ederek küresel çevre sorunlarının çözümüne katkı sağlamaktadır.\" Olayı aynen tekrarlayan cevap 2 puan alır.", 16, "c")],
            "zor", "K18", None, "metin", "Olaylardan yola çıkarak bir ülkenin rolü yorumlanabilir.", ""))

yaz_set(KAZ, T, BAS + "OYSS 2", OC, S, G, oyss=True)
