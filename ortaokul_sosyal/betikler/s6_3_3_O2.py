from s6_3_3_ortak import *
G = {}; S = []; T = "O2"

G[f"{T}_01"] = v02_bos("?", isaret=N(4), fs=70)
S.append(OQ("Görselde Türklerin İslamiyet'i kabul etmeden önceki (solda) ve sonraki (sağda) hayatlarından örnekler numaralı satırlarda eşleştirilmiştir. 4. satırın sağındaki kutu boş bırakılmıştır.\n\nAşağıdaki soruları cevaplayınız.",
            [("a", "4. satırdaki boş kutuya yazılması gereken yapıyı yazınız.", "Kümbet ya da türbe (3).", 3, "ç"),
             ("b", "1. ve 3. satırlardaki değişimlerin her birinin hangi alanla ilgili olduğunu yazınız ve kısaca açıklayınız.", "1. satır: yazı / bilgiyi kaydetme; yazıtlı taşın yerini kitaplar almıştır (3). 3. satır: konaklama ve ticaret; çadırın yerini yolcu ve tüccarların konakladığı kervansaray almıştır (3).", 6, "a"),
             ("c", "Satırlardan hangisinin Türklerin yerleşik hayata geçişini en açık biçimde gösterdiğini yazınız ve nedenini açıklayınız.", "2. ya da 3. satır kabul edilir (1). Taşınabilir otağ ve çadırın yerini kalıcı cami ya da kervansaray yapılarının alması yerleşik hayatı gösterir (2).", 3, "ç")],
            "orta", "K15", f"gorseller/{T}_01.svg", "şema", "Önceki ve sonraki durumlar karşılaştırılarak değişim bulunur.", "", cizim=cz("önce-sonra", "Değişim satırları (V02)")))

G[f"{T}_02"] = vv("V05", isaret={0: "1", 1: "2"}, bant={0: "İslamiyet'ten önce", 1: "İslamiyet'ten sonra"})
S.append(OQ("Görselde Türklerin İslamiyet'i kabul etmeden önceki ve sonraki yaşam alanları temsilî olarak gösterilmiştir. Bu görselle ilgili iki öğrencinin yorumu şöyledir:\n\nAyşe: \"Görsel, Türkler arasında kalıcı yapılarla şehir hayatının yaygınlaştığını gösterir.\"\nBurak: \"Görsel, Türklerin hayvancılığı tamamen bıraktığını gösterir.\"\n\nAşağıdaki soruları cevaplayınız.",
            [("a", "Görsel hangi öğrencinin yorumunu destekler? Nedenini açıklayınız.", "Ayşe (2). Önceki bölümde taşınabilir otağ ve çadır, sonraki bölümde cami ve kervansaray gibi kalıcı yapılar vardır (2). Görselde hayvancılığın bırakıldığına dair bir bilgi yoktur; hayvancılık sürmüştür (2).", 6, "a"),
             ("b", "Görselin İslamiyet'ten sonraki bölümüne eklenebilecek, dönemine uygun bir yapı daha yazınız ve işlevini açıklayınız.", "Uygun yapı (3): medrese, kümbet, imaret, darüşşifa, hamam, çarşı. İşlev (3): örneğin medrese eğitim verir, darüşşifa hastaları tedavi eder.", 6, "ç")],
            "orta", "K13", f"gorseller/{T}_02.svg", "resim", "Görselden çıkarılan yorum görseldeki ipuçlarına dayanmalıdır.", "", cizim=cz("önce-sonra", "Yaşam alanları (V05)")))

G[f"{T}_03"] = vv("V09", isaret=N(7), bant={0: ""})
S.append(OQ("Haritada Semerkant'tan Konya'ya uzanan bir ticaret yolu gösterilmiştir. Şehirler Semerkant 1, Buhara 2, Merv 3, Nişabur 4, Rey 5, Bağdat 6, Konya 7 olarak numaralandırılmıştır. Yol üzerindeki yapılar kervansaraylardır.\n\nAşağıdaki soruları cevaplayınız.",
            [("a", "Semerkant'tan yola çıkan bir kervan Bağdat'a varmadan önce sırasıyla hangi şehirlerden geçer? Şehirlerin adlarını yazınız.", "Buhara, Merv, Nişabur, Rey (her biri 1 puan; sıra yanlışsa en çok 2 puan).", 4, "a"),
             ("b", "Kervansarayların bu yol üzerinde yapılmasının nedenini açıklayınız.", "Uzun yolculuk yapan tüccar ve yolcuların güvenle konaklaması, hayvanlarının ve mallarının korunması için (4).", 4, "ç"),
             ("c", "Bu ticaret yolunun yol üzerindeki şehirlere etkisini açıklayınız.", "Ticaret canlanmış, tüccar ve zanaatkârlar yerleşmiş, şehirler büyümüş, farklı kültürler arasında etkileşim artmıştır (4).", 4, "b")],
            "orta", "K5", f"gorseller/{T}_03.svg", "harita", "Ticaret yolları şehirlerin gelişmesinde etkilidir.", "", cizim=cz("harita", "Ticaret yolu (V09)")))

G[f"{T}_04"] = v12_adlar()
S.append(OQ("Görselde Ali ve Elif bir sikkenin kopyasını büyüteçle incelemektedir. Sikkenin üzerinde Arap harfleriyle hükümdarın adı ve \"es-Sultan\" unvanı yazılıdır.\n\nAşağıdaki soruları cevaplayınız.",
            [("a", "Sikkenin Türklerin İslamiyet'i kabul etmesinden önceki döneme mi, sonraki döneme mi ait olduğunu tahmin ediniz. Tahmininizi iki ipucuyla gerekçelendiriniz.\nTahminim: ______  Dayandığım ipuçları: ______", "Sonraki döneme aittir (2). İpuçları (her biri 2): Arap harflerinin kullanılması; sultan unvanının kullanılması (İslamiyet'ten önce kağan unvanı kullanılırdı).", 6, "a"),
             ("b", "Ali ve Elif'in sikkeden elde ettiği bilgilerin doğruluğunu nasıl kontrol edebileceklerini açıklayınız.", "Bilgileri başka kaynaklarla (yazılı eserler, başka sikkeler, müze kayıtları) karşılaştırmak (4); bir uzmana ya da tarihçiye danışmak (2).", 6, "a")],
            "orta", "K4", f"gorseller/{T}_04.svg", "resim", "Sikkeler, basıldığı dönemin yazısı ve yönetimi hakkında bilgi verir.", "", cizim=cz("sahne", "Sikke inceleme (V12)")))

G[f"{T}_05"] = tablo_svg(["Alan", "İslamiyet'ten önce", "İslamiyet'ten sonra"], [["Yazı", "", ""], ["Takvim", "", ""], ["Hükümdar unvanı", "", ""], ["Eğitim", "", ""]], genis=[260, 340, 340], ust="Değişim tablosu")
S.append(OQ("Aşağıdaki metni okuyunuz.\n\n\"İslamiyet'i kabul etmeden önce Türkler Kök Türk alfabesini ve 12 Hayvanlı Türk Takvimi'ni kullanıyor, hükümdarlarına kağan diyordu. Çocuklar bilgi ve becerileri aile içinde ve obada öğreniyordu. İslamiyet'in kabulünden sonra Arap alfabesi yaygınlaştı, Hicri takvim de kullanılmaya başlandı. Hükümdarlar sultan unvanını kullandı. Şehirlerde kurulan medreselerde düzenli eğitim verildi.\"\n\nAşağıdaki soruyu cevaplayınız.",
            [("a", "Metindeki bilgileri kullanarak tablodaki boş hücreleri doldurunuz.", "Her satır 3 puan (iki hücre de doğruysa 3, yalnız biri doğruysa 1). Yazı: Kök Türk alfabesi / Arap alfabesi. Takvim: 12 Hayvanlı Türk Takvimi / Hicri takvim. Hükümdar unvanı: Kağan / Sultan. Eğitim: Aile ve oba içinde / Medrese.", 12, "a")],
            "kolay", "K3", f"gorseller/{T}_05.svg", "tablo", "Metindeki bilgiler tabloya aktarılarak karşılaştırılır.", "", cizim=cz("tablo", "Değişim tablosu", "kod (svg)")))

S.append(OQ("Öğretmen, Ahmet Yesevi'nin öğütlerinin göçebe Türkler tarafından neden kolay anlaşıldığını sormuştur. Mehmet şöyle cevap vermiştir:\n\nMehmet: \"Ahmet Yesevi öğütlerini Arapça yazdığı için halk onu kolayca anladı.\"\n\nAşağıdaki soruları cevaplayınız.",
            [("a", "Mehmet'in cevabı doğru mudur? Gerekçenizle açıklayınız.", "Hayır (2). Ahmet Yesevi öğütlerini halkın anladığı sade Türkçeyle, hikmet adı verilen şiirlerle anlatmıştır (4).", 6, "a"),
             ("b", "Ahmet Yesevi'nin bu yolu seçmesinin İslamiyet'in Türkler arasında yayılmasına etkisini açıklayınız.", "Öğütler kolay anlaşıldığı için İslamiyet özellikle göçebe Türkler arasında hızla yayılmış ve benimsenmiştir (4); Türkçenin edebiyat dili olarak gelişmesine de katkı sağlamıştır (2).", 6, "ç")],
            "orta", "K2", None, "metin", "Halkın anladığı dilde anlatılan düşünceler daha kolay yayılır.", ""))

S.append(OQ("Yusuf Has Hacib, Kutadgu Bilig'de iyi bir yöneticinin nasıl olması gerektiğini anlatmıştır.\n\nAşağıdaki soruları cevaplayınız.",
            [("a", "Kutadgu Bilig'de yöneticilere verilen İKİ öğüt yazınız.", "Her öğüt 3 puan: adaletli olmak, bilgili ve akıllı olmak, halkı gözetmek / halkın refahını düşünmek, kanunlara uymak, danışarak karar vermek.", 6, "a"),
             ("b", "Yazdığınız öğütlerden birini günümüzdeki yönetim anlayışıyla karşılaştırınız.", "Uygun karşılaştırma (6): adalet günümüzde hukuk devleti ve eşitlik ilkeleriyle sürer; danışma günümüzde meclis ve seçimlerle sağlanır; halkı gözetme günümüzde sosyal devlet anlayışında görülür.", 6, "c")],
            "orta", "K7", None, "metin", "Geçmişteki yönetim öğütleri günümüz ilkeleriyle karşılaştırılabilir.", ""))

G[f"{T}_08"] = kartlar([("Vakfiye (sadeleştirilmiş)", "Ben Hacı Ömer, şehirdeki dükkânlarımın gelirini şu işler için ayırdım: Medresedeki öğrencilerin yemeği karşılansın. Mahalledeki çeşme her yıl onarılsın. Kervansaraya gelen yolcular üç gün ücretsiz konaklasın. Bu hizmetler benden sonra da sürsün.", {})], sutun=1, baslik="Bir vakfiye")
S.append(OQ("Kartta bir vakıf kurucusunun hazırladığı vakfiye (vakıf belgesi) sadeleştirilerek verilmiştir.\n\nAşağıdaki soruları cevaplayınız.",
            [("a", "Vakfiyeye göre bu vakfın hizmet verdiği ÜÇ grubu yazınız.", "Her grup 2 puan: medrese öğrencileri, mahalle halkı (çeşmeyi kullananlar), yolcular / tüccarlar.", 6, "a"),
             ("b", "Vakıfların Türk-İslam toplumunda dayanışmaya etkisini açıklayınız.", "Zenginlerin gelirleri toplumun ihtiyaçlarına harcanmış, yoksullar, öğrenciler ve yolcular desteklenmiş, yardımlaşma güçlenmiştir (5).", 5, "ç"),
             ("c", "Günümüzde vakıflara benzer hizmet veren bir kurum ya da uygulama yazınız ve vakfiyedeki bir hizmetle karşılaştırınız.", "Uygun örnek (2): vakıflar, dernekler, burs veren kuruluşlar, belediyelerin aşevleri ve yurtları. Karşılaştırma (3): örneğin bugün burs veren vakıflar da medrese öğrencilerinin yemeğinin karşılanması gibi öğrencileri destekler.", 5, "c")],
            "orta", "K8", f"gorseller/{T}_08.svg", "kart", "Vakıflar toplumsal dayanışmanın kurumlarıdır.", "", cizim=cz("belge kartı", "Vakfiye", "kod (svg)")))

yaz_set(KAZ, T, BAS + "OYSS 2", OC, S, G, oyss=True)
