from s6_1_1_ortak import *
G = {}; S = []; T = "O3"

G[f"{T}_01"] = akis([("1972", "Marangoz atölyesinde çırak oldu."), ("1985", "Usta oldu."), ("1992", "Kendi atölyesini açtı."), ("2024", "Emekli oldu, mahalle derneğine başkan seçildi.")], yon='yatay')
S.append(OQ("Görseldeki akışta Ahmet Bey'in çalışma hayatından bazı olaylar verilmiştir. Ahmet Bey 2024'te ilk torunu doğduğunda dede olmuştur.\n\nAşağıdaki soruları cevaplayınız.",
            [("a", "Akışa göre Ahmet Bey'in marangozluk mesleğindeki rollerini sırasıyla yazınız.", "Çırak → usta → atölye sahibi (işveren, usta). Her doğru rol 2 puan.", 6, "b"),
             ("b", "Bu değişim, bir gruptaki rollerin zamanla nasıl değiştiğini gösterir? Açıklayınız.", "Kişi aynı meslek grubunda deneyim kazandıkça daha fazla sorumluluk gerektiren rollere geçer. 4 puan.", 4, "d"),
             ("c", "2024'te Ahmet Bey'in kazandığı İKİ yeni rolü ve bu rollerin hangi gruplarda olduğunu yazınız.", "Dede – aile (2); dernek başkanı – mahalle derneği (2). Emekli rolü de kabul.", 4, "c")],
            "orta", "K10", f"gorseller/{T}_01.svg", "şema", "Aynı grupta deneyim kazandıkça roller değişir; hayat evreleri yeni roller getirir.", "", cizim=cz("akış", "Ahmet Bey'in çalışma hayatı", "kod (svg)")))

G[f"{T}_02"] = tablo_svg(["Değişiklik", "Değişikliğin türü"], [["Yüzme takımını bırakmak", "Yeni bir gruba katılma"], ["Kulübün başkanı seçilmek", "Aynı grupta rolün değişmesi"], ["Başka bir okula geçmek", "Bir gruptan ayrılıp yenisine katılma"], ["Kardeşin doğması", "Bir gruptan ayrılma"]], genis=[440, 560], ust="Bora'nın tablosu")
S.append(OQ("Bora, gruplarda olan bazı değişiklikleri ve bu değişikliklerin türlerini tabloya yazmıştır. Öğretmeni iki satırda hata olduğunu söylemiştir.\n\nAşağıdaki soruları cevaplayınız.",
            [("a", "Hatalı iki satırı belirleyiniz ve doğru türü yazınız.", "Yüzme takımını bırakmak – bir gruptan ayrılma (5); kardeşin doğması – aynı grupta rolün değişmesi (ailede abla/ağabey rolü kazanılır; \"yeni bir gruba katılma\" kabul edilmez) (5). Satırı bulma 2, düzeltme 3 puan.", 10, "c"),
             ("b", "Tabloya \"yeni bir gruba katılma\" türüne uygun bir değişiklik örneği ekleyiniz.", "İzci grubuna yazılmak, bir kulübe üye olmak, gönüllü kuruluşa katılmak vb. 4 puan.", 4, "b")],
            "kolay", "K1", f"gorseller/{T}_02.svg", "tablo", "Gruplardaki değişiklikler katılma, ayrılma ve rol değişmesi biçiminde olur.", "", cizim=cz("tablo", "Hatalı değişiklik türleri", "kod (svg)")))

G[f"{T}_03"] = kartlar([("Nine", "Gençken terziydi; şimdi emekli ve torunlarına bakıyor.", {}), ("Anne", "Önce öğretmendi; bu yıl okul müdürü oldu.", {}), ("Defne", "Geçen yıl takımda oyuncuydu; bu yıl kaptan.", {}), ("Kerem", "Geçen ay izci grubuna katıldı.", {})], sutun=2, numara=False, baslik="Bir ailenin rollerindeki değişiklikler")
S.append(OQ("Görseldeki kartlarda bir ailenin dört üyesinin rollerindeki değişiklikler verilmiştir.\n\nAşağıdaki soruyu cevaplayınız.",
            [("a", "Kartlardaki bilgileri \"Kişi | Sona eren ya da geride kalan rol | Yeni kazanılan rol | Grubu\" başlıklı bir tabloya aktarınız. Ardından kartlardan aynı grupta kalarak rolü değişen İKİ kişiyi yazınız.", "Nine: terzi (meslek grubu) → emekli; aile içinde torunlarına bakan nine; anne: öğretmen → müdür (okul); Defne: oyuncu → kaptan (takım); Kerem: — → izci (izci grubu, yeni grup). Her satır 2 puan (8). Aynı grupta rolü değişen: anne, Defne (3 + 3).", 14, "c")],
            "orta", "K3", f"gorseller/{T}_03.svg", "kart", "Aile üyelerinin her biri farklı gruplarda farklı değişimler yaşar.", "", cizim=cz("kartlar", "Dört aile üyesi", "kod (svg)")))

G[f"{T}_04"] = kartlar([("1", "Torun", {}), ("2", "Öğrenci", {}), ("3", "Takım kaptanı", {}), ("4", "Kız evlat", {}), ("5", "Eş", {}), ("6", "Emekli", {})], sutun=3, numara=False, baslik="Roller")
S.append(OQ("Görseldeki kartlarda altı rol numaralandırılmıştır.\n\nKural: Doğuştan kazanılan roller \"D\", sonradan kazanılan roller \"S\" harfiyle kodlanır.\n\nAşağıdaki soruları cevaplayınız.",
            [("a", "Kurala göre altı rolü kodlayınız.", "1 D, 2 S, 3 S, 4 D, 5 S, 6 S. Her doğru kod 1 puan.", 6, "b"),
             ("b", "\"D\" ile kodladığınız rollerin zaman içinde değişip değişmeyeceğini gerekçesiyle değerlendiriniz.", "Değişmez, hayat boyu sürer (2); çünkü kişinin aile üyeleriyle doğuştan gelen bağına dayanır (2).", 4, "d"),
             ("c", "\"S\" ile kodladığınız rollerden İKİSİNİN nasıl kazanıldığını yazınız.", "Öğrenci – okula başlamakla; takım kaptanı – seçimle ya da görevlendirmeyle; eş – evlenmekle; emekli – çalışma hayatını bitirmekle. Her doğru açıklama 2 puan.", 4, "b")],
            "kolay", "K9", f"gorseller/{T}_04.svg", "kart", "Doğuştan kazanılan roller sürer; sonradan kazanılanlar değişebilir.", "", cizim=cz("kartlar", "Altı rol", "kod (svg)")))

G[f"{T}_05"] = sutun_grafik("Bir ilçedeki gönüllü kuruluş üyesi sayısı", ["2005", "2015", "2025"], [200, 450, 900], eksen="Üye sayısı", ymax=1000, adim=200, deger_yaz=True)
S.append(OQ("Grafikte bir ilçedeki gönüllü kuruluşlara (çevre, yardım, hayvan koruma) üye olan kişi sayısı yıllara göre verilmiştir.\n\nBir öğrenci şu yorumu yapmıştır: \"İnsanlar zaman içinde yeni gruplara katılarak yeni roller üstlenmektedir.\"\n\nAşağıdaki soruları cevaplayınız.",
            [("a", "Bu yorumu grafikteki verilerle destekleyiniz.", "Üye sayısı 200'den 450'ye, sonra 900'e çıkmıştır (3); her dönem daha fazla kişi gönüllü kuruluşlara katılıp gönüllü rolünü üstlenmiştir (3).", 6, "d"),
             ("b", "Siz gelecekte hangi gönüllü kuruluşta hangi rolü üstlenmek istersiniz? Bu rolün topluma bir katkısını yazınız.", "Uygun bir kuruluş ve rol (örneğin AFAD gönüllüsü, çevre kulübünde ağaç dikim sorumlusu) (4); rolün topluma uygun bir katkısı (4).", 8, "ç")],
            "orta", "K13", f"gorseller/{T}_05.svg", "grafik", "Toplumda yeni grup türlerine katılım zamanla artabilir.", "", cizim=cz("sütun grafiği", "200-450-900", "kod (svg)")))

G[f"{T}_06"] = kartlar([("A", "Abla", {}), ("B", "6. sınıf öğrencisi", {}), ("C", "Satranç kulübü üyesi", {}), ("Ç", "6/B sınıf başkanı", {}), ("D", "Komşu", {})], sutun=3, numara=False, baslik="Elif'in bugünkü rolleri")
S.append(OQ("Görseldeki kartlarda Elif'in bugünkü rolleri verilmiştir.\n\nAşağıdaki soruları cevaplayınız.",
            [("a", "On yıl sonra kesinlikle sona ermiş olacak İKİ rolü görsel üzerinde daire içine alınız ve nedenini yazınız.", "B: on yıl sonra 6. sınıfta olmayacaktır; Ç: 6/B sınıfı ve o yılın başkanlığı sona erecektir. Her rol için daire 1, neden 3 puan. A, C ya da D daire içine alınırsa her biri için 2 puan düşülür.", 8, "a"),
             ("b", "On yıl sonra sürmesi en olası rol hangisidir? Gerekçesiyle yazınız.", "Abla (2): kardeşi olduğu sürece bu aile rolü sürer (2).", 4, "d"),
             ("c", "Sürüp sürmemesi Elif'in ya da ailesinin kararlarına bağlı olan bir rolü yazınız.", "Satranç kulübü üyesi (ayrılabilir) ya da komşu (taşınabilir). 3 puan.", 3, "a")],
            "orta", "K15", f"gorseller/{T}_06.svg", "kart", "Bazı roller kesin olarak sona erer, bazıları sürer, bazıları kişinin kararlarına bağlıdır.", "", cizim=cz("kartlar", "Elif'in rolleri", "kod (svg)")))

S.append(OQ("Ece'nin yazdığı örnek aşağıda verilmiştir:\n\n\"Annem önce üniversite öğrencisiydi. Sonra hemşire oldu. Bugün hastanede başhemşiredir. Başhemşire olunca diğer hemşirelerin çalışma düzenini hazırlama sorumluluğu da ona verildi.\"\n\nAşağıdaki soruyu cevaplayınız.",
            [("a", "Siz de tanıdığınız bir yetişkinin (aile büyüğü, komşu, öğretmen vb.) rollerinin zaman içinde nasıl değiştiğini en az üç aşamada, aynı düzende yazınız. Ardından bu değişimin o kişiye getirdiği yeni bir sorumluluğu belirtiniz.", "Kişi ve grup (2); en az üç aşamalı, zaman sırasına uygun rol değişimi (3 + 3 + 3); yeni role uygun bir sorumluluk (4).", 15, "c")],
            "zor", "K18", None, "metin", "Yeni roller yeni sorumluluklar getirir.", ""))

yaz_set(KAZ, T, BAS + "OYSS 3", OC, S, G, oyss=True)
