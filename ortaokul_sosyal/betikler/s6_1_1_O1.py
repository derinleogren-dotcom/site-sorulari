from s6_1_1_ortak import *
G = {}; S = []; T = "O1"

G[f"{T}_01"] = vv("V01", bant=EVRE)
S.append(OQ("Görsel, bir insanın hayat evrelerini ve her evreyi simgeleyen birer nesneyi göstermektedir: oyuncak araba, okul çantası, kitap yığını ve satranç takımı.\n\nAşağıdaki soruları cevaplayınız.",
            [("a", "Her evrede bu kişinin dâhil olabileceği birer grubu ve o gruptaki rolünü yazınız.", "Örnek: çocukluk – aile/oyun grubu, evlat/oyun arkadaşı; okul çağı – okul, öğrenci; yetişkinlik – iş yeri/kendi ailesi, çalışan/anne-baba; yaşlılık – emekliler derneği/geniş aile, emekli/dede-nine. Kitap yığını yetişkinlik için üniversite öğrencisi olarak yorumlanırsa da kabul. Evreye uygun her grup-rol çifti 2 puan.", 8, "b"),
             ("b", "Hangi evreden hangisine geçerken bu kişinin gruplarında en çok değişiklik olur? Gerekçesiyle yazınız.", "Okul çağından yetişkinliğe geçiş (okul biter; iş, kendi ailesi, komşuluk gibi yeni gruplar başlar) ya da gerekçesi uygun başka bir geçiş. Geçiş 1, gerekçe 3 puan.", 4, "d")],
            "orta", "K10", f"gorseller/{T}_01.svg", "resim", "Hayat evreleri değiştikçe gruplar ve roller de değişir.", "", cizim=cz("zaman şeridi", "Hayat evreleri (V01)")))

G[f"{T}_02"] = vv("V05", bant={0: "Üniversite", 1: "Hastane", 2: "Gönüllü kuruluş", 3: "Kendi ailesi"})
S.append(OQ("Şemada Can ile gelecekte dâhil olabileceği dört grup kesik çizgilerle birbirine bağlanmıştır.\n\nAşağıdaki soruları cevaplayınız.",
            [("a", "Şemadaki her grup için Can'ın üstlenebileceği bir rolü yazınız.", "Üniversite – öğrenci; hastane – doktor, hemşire ya da sağlık çalışanı (hasta da kabul, 1 puan); gönüllü kuruluş – gönüllü; kendi ailesi – eş ya da baba/ebeveyn. Her doğru rol 2 puan.", 8, "ç"),
             ("b", "Şemaya Can'ın gelecekte dâhil olabileceği bir grup daha ekleyiniz (boş bir dal çiziniz) ve bu gruptaki rolünü yazınız.", "Uygun bir grup (spor kulübü, meslek odası, apartman yönetimi, sivil toplum kuruluşu vb.) 2, bu gruba uygun rol 2 puan.", 4, "ç")],
            "orta", "K15", f"gorseller/{T}_02.svg", "şema", "Kişi gelecekte yeni gruplara katılarak yeni roller üstlenebilir.", "", cizim=cz("şema", "Can'ın gelecekteki grupları (V05)")))

G[f"{T}_03"] = tablo_svg(["Rol", "Nasıl kazanılır?", "Zamanla değişebilir mi?"], [["Torun", "Sonradan", "Hayır"], ["Öğrenci", "Sonradan", "Evet"], ["Takım kaptanı", "Doğuştan", "Evet"], ["Kız evlat", "Doğuştan", "Hayır"]], genis=[300, 330, 370], ust="Elif'in tablosu")
S.append(OQ("Elif bazı rollerin nasıl kazanıldığını ve zamanla değişip değişemeyeceğini tabloya yazmıştır. Öğretmeni \"Nasıl kazanılır?\" sütununda iki hata olduğunu söylemiştir.\n\nAşağıdaki soruları cevaplayınız.",
            [("a", "Hatalı iki satırı belirleyiniz ve doğru biçimde yazınız.", "Torun – doğuştan (4); takım kaptanı – sonradan (seçimle ya da görevlendirmeyle) (4). Satırı bulma 2, düzeltme 2 puan.", 8, "b"),
             ("b", "\"Zamanla değişebilir mi?\" sütununda \"Hayır\" yazılan rollerin ortak özelliğini yazınız.", "İkisi de doğuştan kazanılan aile rolleridir; hayat boyu sürer. 4 puan.", 4, "c")],
            "kolay", "K1", f"gorseller/{T}_03.svg", "tablo", "Doğuştan kazanılan aile rolleri hayat boyu sürer; sonradan kazanılan roller değişebilir.", "", cizim=cz("tablo", "Hatalı rol tablosu", "kod (svg)")))

S.append(OQ("Arda şöyle demiştir:\n\n\"Ailemizdeki roller hiç değişmez; çünkü aileye doğuştan dâhil oluruz.\"\n\nAşağıdaki soruları cevaplayınız.",
            [("a", "Arda'nın görüşü doğru mudur? Gerekçesiyle açıklayınız.", "Doğru değildir ya da kısmen doğrudur (2). Aileye doğuştan dâhil olunur ve evlat olmak sürer; ama aileye yeni üyeler katıldıkça ya da kişi büyüdükçe yeni aile rolleri kazanılır (4).", 6, "d"),
             ("b", "Aile içinde zamanla kazanılan İKİ rol yazınız ve her birinin hangi olayla kazanıldığını belirtiniz.", "Örnek: abla/ağabey – kardeş doğması; eş – evlenmek; anne/baba – çocuk sahibi olmak; dede/nine – torun sahibi olmak; hala/teyze/amca/dayı – yeğen doğması. Her rol-olay çifti 3 puan.", 6, "b")],
            "kolay", "K2", None, "metin", "Aile grubu sürer ama aile içindeki roller zamanla değişebilir.", ""))

G[f"{T}_05"] = karsilastir(("Dedemin 12 yaşı (1970)", ["Aile", "Köy okulu", "Köyün harman zamanı yardımlaşma grubu", "Köydeki oyun arkadaşları"]), ("Benim 12 yaşım (bugün)", ["Aile", "Ortaokul", "Robotik kodlama kulübü", "İnternetteki satranç grubu"]))
S.append(OQ("Görselde Kerem'in, dedesinin 12 yaşındayken dâhil olduğu gruplarla kendi gruplarını karşılaştırdığı bilgiler verilmiştir.\n\nBir öğrenci şu yorumu yapmıştır: \"Toplum değiştikçe çocukların dâhil olduğu gruplar da değişir.\"\n\nAşağıdaki soruları cevaplayınız.",
            [("a", "Bu yorumu destekleyen İKİ kanıtı görselden yazınız.", "Dedenin döneminde harman yardımlaşması ve köydeki oyun arkadaşları varken bugün robotik kulübü ve internetteki satranç grubu vardır; köy okulu yerine ortaokul vardır. Her kanıt 4 puan (karşılaştırma içermeyen tek liste ögesi 2).", 8, "c"),
             ("b", "Yirmi yıl sonra çocukların dâhil olabileceği yeni bir grup önerisinde bulununuz ve gerekçesini yazınız.", "Teknoloji, çevre, uzay, yapay zekâ gibi alanlarda ortaya çıkabilecek uygun ve gerekçeli bir grup 4 puan.", 4, "ç")],
            "orta", "K13", f"gorseller/{T}_05.svg", "kart", "Toplumsal ve teknolojik değişmeler grupları değiştirir.", "", cizim=cz("karşılaştırma", "Dede ve Kerem 12 yaşında", "kod (svg)")))

G[f"{T}_06"] = akis([("1996", "İlkokula başladı."), ("2008", "Üniversiteye girdi."), ("2013", "Hemşire oldu."), ("2018", "Anne oldu.")], yon='yatay')
S.append(OQ("Görseldeki akışta Tülay Hanım'ın hayatından bazı olaylar verilmiştir.\n\nAşağıdaki soruları cevaplayınız.",
            [("a", "Akıştaki bilgileri \"Yıl | Dâhil olduğu grup | Kazandığı rol\" başlıklı bir tabloya aktarınız.", "1996 ilkokul – öğrenci; 2008 üniversite – üniversite öğrencisi; 2013 hastane – hemşire; 2018 kendi ailesi – anne. Her doğru satır 2 puan (grup 1, rol 1).", 8, "b"),
             ("b", "Tülay Hanım'ın bu rollerinden hangileri bugün de sürüyor olabilir? Gerekçesiyle yazınız.", "Anne (hayat boyu sürer), hemşire (emekli olmadıysa); akışta olmayan kız evlat rolü de kabul. İki doğru rol 2, gerekçe 2 puan.", 4, "d")],
            "orta", "K3", f"gorseller/{T}_06.svg", "şema", "Bazı roller sona erer, bazıları sürer.", "", cizim=cz("akış", "Tülay Hanım'ın hayatı", "kod (svg)")))

S.append(OQ("Gelecekte dâhil olmak istediğiniz bir grubu aşağıdakilerden seçiniz:\n\nÜniversitede bir öğrenci topluluğu · Gönüllü bir yardım kuruluşu · Bir meslek grubu · Bir spor kulübü\n\nAşağıdaki soruyu cevaplayınız.",
            [("a", "Seçimim: ________\nBu grupta üstlenmeyi tahmin ettiğim rol: ________\nBu rolü neden seçtim (İKİ gerekçe): ________\nBu role hazırlanmak için bugün yapabileceğim bir şey: ________", "Seçim puanlanmaz. Gruba uygun rol (4); ilgi, yetenek, topluma katkı gibi iki gerekçe (3 + 3); bugünkü gruplarla ilişkili somut bir hazırlık, örneğin ilgili okul kulübüne katılmak (4).", 14, "ç")],
            "orta", "K4", None, "metin", "Bugünkü gruplar ve ilgiler gelecekte dâhil olunacak grupları hazırlar.", ""))

S.append(OQ("Ece'nin yazdığı örnek aşağıda verilmiştir:\n\n\"Beş yıl önce ilkokul öğrencisiydim ve mahalledeki oyun grubundaydım. Bugün ortaokul öğrencisiyim ve satranç kulübünün üyesiyim. On yıl sonra üniversite öğrencisi ve bir gönüllü kuruluşun üyesi olabilirim.\"\n\nAşağıdaki soruyu cevaplayınız.",
            [("a", "Siz de kendi gruplarınız ve rolleriniz için geçmiş, bugün ve gelecek olmak üzere aynı düzende üç cümle yazınız. Ardından bugünkü rollerinizden hangisinin ilk değişeceğini gerekçesiyle belirtiniz.", "Geçmiş (3), bugün (3) ve gelecek (3) cümlelerinin her biri grup ve rol içermeli. İlk değişecek rol, örneğin sınıf öğrenciliği ya da kulüp üyeliği (2) ve uygun gerekçe, örneğin her yıl sınıf değişir (3).", 14, "c")],
            "zor", "K18", None, "metin", "Kişinin grupları ve rolleri geçmişten geleceğe değişir.", ""))

yaz_set(KAZ, T, BAS + "OYSS 1", OC, S, G, oyss=True)
