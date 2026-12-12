from s6_3_1_ortak import *
G = {}; S = []; T = "O2"

G[f"{T}_01"] = vv("V07", bant={0: "Tahta kalıp", 1: "Kâğıda baskı", 2: "Kitap"})
S.append(OQ("Görselde Uygurların kullandığı tahta baskı yönteminin aşamaları gösterilmiştir.\n\nAşağıdaki soruları cevaplayınız.",
            [("a", "Tahta kalıba oyulan bir yazının kâğıda düz (okunur biçimde) çıkması için yazının kalıba nasıl oyulması gerektiğini açıklayınız.", "Ters (ayna görüntüsü gibi) oyulmalıdır (4).", 4, "d"),
             ("b", "Uygurların tahta baskı yöntemiyle ilgili, kaynaklarda cevabını arayabileceğiniz bir soru yazınız.", "Konuyla ilgili (3) ve kaynaklarla cevaplanabilir (3) soru. Örnek: \"Uygurlar tahta kalıpları hangi ağaçtan yapmıştır?\", \"Uygurların bastığı kitaplar hangi konulardaydı?\" Kişisel görüş soran ya da cevabı görselde hazır olan soru puan almaz.", 6, "b"),
             ("c", "Tahta baskının, her kitabı elle yazmaya göre bir üstünlüğünü yazınız.", "Aynı metin kısa sürede çok sayıda basılabilir / daha çok insan esere ulaşabilir / emek ve zaman tasarrufu (4).", 4, "d")],
            "orta", "K14", f"gorseller/{T}_01.svg", "şema", "Tahta baskı yazılı eserlerin çoğaltılmasını kolaylaştırmıştır.", "", cizim=cz("akış", "Tahta baskı (V07)")))

G[f"{T}_02"] = vv("V09", isaret=N(3), bant={0: "", 1: "", 2: ""})
S.append(OQ("Görseldeki tablonun sütunlarında dört alan simgelerle gösterilmiştir: yazı (yazıtlı taş), yönetim (otağ), tarım (buğday), sanat (halı).\n\nBir kaynakta şu bilgiler yer almaktadır:\n\"Uygurlar yerleşik hayata geçerek buğday eker, halı ve kumaş dokuyarak sanatta ilerlerdi. Asya Hunlarında hükümdar kurultayı toplayarak devleti yönetirdi. Kök Türkler de kurultayda devlet işlerini görüşür, kendi alfabeleriyle önemli olayları yazıya geçirirdi.\"\n\nAşağıdaki soruları cevaplayınız.",
            [("a", "Tablonun 1, 2 ve 3 numaralı satırlarına, kuruluş sırasına göre devlet adlarını yazınız.", "1 Asya Hun, 2 Kök Türk, 3 Uygur. Her biri 1 puan.", 3, "c"),
             ("b", "Kaynaktaki bilgilere göre her devletin ilgili sütunlarına ✓ işareti koyunuz.", "Asya Hun: yönetim. Kök Türk: yönetim, yazı. Uygur: tarım, sanat. Her doğru işaret 1 puan; kaynakta olmayan işaret için 1 puan düşülür (en az 0).", 5, "c"),
             ("c", "Tablodan ilk Türk devletleriyle ilgili bir çıkarım yazınız.", "Örnek: kurultay geleneği birden çok devlette sürmüştür; tarım yerleşik hayata geçen Uygurlarda öne çıkmıştır (4).", 4, "d")],
            "orta", "K3", f"gorseller/{T}_02.svg", "tablo", "Kaynaktan toplanan bilgiler tabloya dönüştürülerek düzenlenir.", "", cizim=cz("tablo", "Devlet-alan (V09)")))

G[f"{T}_03"] = tablo_svg(["Kaynak", "Yazarı belli mi?", "Kaynak gösteriyor mu?", "Yayın yılı"], [["K: Ansiklopedi", "Evet", "Evet", "2020"], ["L: Sosyal medya paylaşımı", "Hayır", "Hayır", "2024"], ["M: Kişisel blog", "Evet", "Hayır", "2015"], ["N: Müze web sitesi", "Evet", "Evet", "2023"]], genis=[340, 220, 260, 180], ust="Kaynak karşılaştırma tablosu")
S.append(OQ("Bir öğrenci Kök Türklerle ilgili ödevinde kullanacağı kaynakları seçecektir. Kaynak şu üç koşulun hepsini sağlamalıdır:\n\n• Yazarı belli olmalı.\n• Bilgilerin nereden alındığını (kaynağını) göstermeli.\n• 2016 ya da sonrasında yayımlanmış olmalı.\n\nAşağıdaki soruları cevaplayınız.",
            [("a", "Hangi kaynaklar koşulların hepsini sağlar?", "K ve N. Her biri 2 puan; koşulu sağlamayan her kaynak için 1 puan düşülür (en az 0).", 4, "ç"),
             ("b", "Elenen kaynakların hangi koşulları sağlamadığını yazınız.", "L: yazarı belli değil ve kaynak göstermiyor (3). M: kaynak göstermiyor ve 2016'dan önce yayımlanmış (3).", 6, "ç"),
             ("c", "Seçtiğiniz iki kaynakta aynı konu farklı biçimde anlatılıyorsa ne yaparsınız? Açıklayınız.", "Örnek: üçüncü bir güvenilir kaynağa bakarım, öğretmenime danışırım, kaynakların dayandığı belgeleri karşılaştırırım (4).", 4, "ç")],
            "orta", "K10", f"gorseller/{T}_03.svg", "tablo", "Kaynakların güvenilirliği belirli ölçütlerle değerlendirilir.", "", cizim=cz("tablo", "Kaynak ölçütleri", "kod (svg)")))

G[f"{T}_04"] = balonlar([("Zeynep", "Merak ettiğim konu: Kök Türklerin yazısı. Kaynaklara dayanan sorum: \"Kök Türk alfabesinde hangi işaretler kullanılmıştır?\"", dict(kiz=True, giysi=PAL[3], sac=2))])
S.append(OQ("Görselde Zeynep, merak ettiği konuyu ve bu konuda kaynaklara dayanarak cevaplanabilecek bir soruyu yazmıştır. Bu bir model örnektir.\n\nAşağıdaki soruları cevaplayınız.",
            [("a", "Siz de şu konulardan birini seçiniz: Uygur kütüphaneleri, Mete Han'ın ordusu, 12 hayvanlı takvim. Merak ettiğiniz konuyu bir cümleyle tanımlayınız.", "Seçilen konuyla ilgili, açık bir merak cümlesi (4).", 4, "a"),
             ("b", "Bu konuda kaynaklara dayanarak cevaplanabilecek bir soru yazınız.", "Konuyla ilgili (2), kaynaklarla cevaplanabilir (2), yanlış bir bilgiye dayanmayan (2) soru (ör. \"Mete Han takvimi neden icat etti?\" sorusu, takvimi Mete Han'ın icat ettiği yanlışına dayandığı için bu 2 puanı alamaz). Örnek: \"Uygur kütüphanelerinde hangi tür eserler bulunuyordu?\"", 6, "b"),
             ("c", "Sorunuzu cevaplamak için kullanacağınız bir kaynak türünü yazınız.", "Ansiklopedi, ders kitabı, müze sitesi, tarih kitabı vb. (2).", 2, "c")],
            "kolay", "K18", f"gorseller/{T}_04.svg", "konuşma", "Araştırma merak edilen konunun tanımlanması ve soru sorulmasıyla başlar.", "", cizim=cz("konuşma balonu", "Model merak ve soru", "kod (svg)")))

G[f"{T}_05"] = v10_adlar(["Defne", "Emre"])
S.append(OQ("Görselde Defne ve Emre kütüphanede ilk Türk devletlerini araştırmaktadır.\n\nDefne: \"İlk Türk devletlerinin bize bıraktığı en önemli miras yazıdır.\"\n\nAşağıdaki soruları cevaplayınız.",
            [("a", "Defne'nin ifadesini desteklemek için kullanılabilecek İKİ bilgi yazınız.", "Her bilgi 3 puan: Orhun Yazıtları Türkçe yazılmış en eski belgelerdendir; Kök Türk alfabesi; Uygur alfabesi; Uygurların tahta baskı ve kütüphaneleri.", 6, "c"),
             ("b", "Defne'nin ifadesi bir bilgi midir yoksa görüş müdür? Gerekçesiyle açıklayınız.", "Görüştür (2); \"en önemli\" ifadesi kişiden kişiye değişebilen bir değerlendirmedir; başkası kurultayı ya da onlu sistemi daha önemli bulabilir (4).", 6, "ç")],
            "orta", "K13", f"gorseller/{T}_05.svg", "resim", "Görüşler bilgilerle desteklenebilir; bilgi ile görüş ayırt edilmelidir.", "", cizim=cz("sahne", "Kütüphane (V10)")))

G[f"{T}_06"] = tablo_svg(["Müze bilgi kartı"], [["Eser: Kül Tigin Yazıtı (kopya)"], ["Dönem: Kök Türk, 732"], ["Aslının bulunduğu yer: Orhun Vadisi, Moğolistan"], ["Yazı: Kök Türk alfabesi"], ["Konu: Kök Türk tarihi ve önemli olaylar"]], genis=[760])
S.append(OQ("Görselde bir müzede sergilenen eserin bilgi kartı verilmiştir.\n\nAşağıdaki soruları cevaplayınız.",
            [("a", "Eser yazılı kaynak mıdır, sözlü kaynak mıdır? Karttaki bir bilgiyle gerekçelendiriniz.", "Yazılı kaynak (2); gerekçe: Kök Türk alfabesiyle yazılmış bir yazıttır (2). \"Yazıt / kitabe\", \"birinci el kaynak\" ya da \"tarihî eser\" diyip yazılı olduğunu gerekçelendiren cevap da tam puan alır.", 4, "c"),
             ("b", "Karttaki bilgilere dayanarak, bu eserle ilgili kaynaklarda araştırabileceğiniz İKİ soru yazınız.", "Her uygun soru 3 puan. Örnek: Yazıtta hangi olaylar anlatılmaktadır? Yazıt neden dikilmiştir? Cevabı kartta hazır verilen soru puan almaz. Yazıtı kim diktirmiştir?", 6, "b"),
             ("c", "Karttaki bir bilginin doğruluğunu nasıl kontrol edersiniz? Açıklayınız.", "Bir bilgiyi seçip ansiklopedi, ders kitabı ya da başka güvenilir bir kaynakla karşılaştırmak (2).", 2, "ç")],
            "orta", "K8", f"gorseller/{T}_06.svg", "belge", "Müze kartları gibi belgeler kaynaktan bilgi toplamaya yardımcı olur.", "", cizim=cz("belge", "Müze kartı", "kod (svg)")))

S.append(OQ("Uygurlar hakkında şu bilgiler toplanmıştır:\n\n• Uygurlar şehirler kurmuştur.\n• Uygur şehirlerinde kütüphaneler vardı.\n• Uygurlar kâğıt kullanmış ve tahta baskı yapmıştır.\n\nAşağıdaki soruyu cevaplayınız.",
            [("a", "Bu bilgilerden yola çıkarak İKİ çıkarım yazınız. Her çıkarımın hangi bilgiye dayandığını belirtiniz.", "Her çıkarım 4, dayandığı bilgi 2 puan. Örnek: Uygurlar yazılı kültüre önem vermiştir (kütüphaneler, tahta baskı). Uygurlarda okuma yazma bilen kişi sayısı artmış olabilir (kütüphaneler, tahta baskı). Verilen bilgiyi yalnızca tekrarlayan cümle çıkarım puanı almaz.", 12, "d")],
            "orta", "K7", None, "metin", "Çıkarım, toplanan bilgilere dayanarak yapılır.", ""))

S.append(OQ("Ece ödevine şu notları yazmıştır:\n\n\"Mete Han, Kök Türk Devleti'nin hükümdarıdır. Uygurlar hiçbir zaman yerleşik hayata geçmemiş, hep göçebe yaşamıştır.\"\n\nAşağıdaki soruları cevaplayınız.",
            [("a", "Ece'nin notlarındaki iki hatayı bulunuz ve doğrusunu yazınız.", "Mete Han Asya Hun hükümdarıdır; Kök Türklerin bir hükümdarını (Bumin, İstemi, Bilge Kağan vb.) doğru veren düzeltme de kabul edilir (bulma 2 + düzeltme 2). Uygurlar yerleşik hayata geçen ilk Türk devletidir (bulma 2 + düzeltme 2).", 8, "ç"),
             ("b", "Ece'nin bu tür hatalardan kaçınmak için bilgi toplarken yapması gereken bir şey yazınız.", "Güvenilir kaynak kullanmak, birden fazla kaynağı karşılaştırmak, notlarına kaynak yazmak (4).", 4, "ç")],
            "kolay", "K2", None, "metin", "Toplanan bilgilerin doğruluğu değerlendirilmelidir.", ""))

yaz_set(KAZ, T, BAS + "OYSS 2", OC, S, G, oyss=True)
