from s7_2_2_ortak import *
G = {}; S = []; T = "O3"

G[f"{T}_01"] = v04()
S.append(OQ("Görselde, depremden etkilenen bir ülkeye Türkiye'den gönderilen arama kurtarma ekibi gösterilmiştir. Bir öğrenci şöyle demiştir:\n\nMelis: \"Arama kurtarma ekiplerinin yurt dışına gönderilmesi, ülkeler arasındaki dostluğu güçlendirir.\"\n\nAşağıdaki soruları cevaplayınız.",
            [("a", "Görselde arama kurtarma çalışmasıyla ilgili ÜÇ öğe belirleyiniz ve her birinin çalışmadaki işlevini yazınız.", "Her öğe ve işlevi 3 puan (öğe 1, işlev 2): arama kurtarma görevlileri (hasarlı binayı kontrol eder, enkazda arama yapar, insanları kurtarır); arama köpeği (koku alarak enkaz altındakileri bulur); koruyucu kask ve giysiler (görevlileri korur); Türk bayrağı (ekibin Türkiye'den geldiğini gösterir); hasarlı bina (çalışmanın yapıldığı yer).", 9, "a"),
             ("b", "Melis'in yorumunu destekleyen bir gerekçe yazınız.", "Uygun gerekçe (6): Zor gününde yardım gören ülkenin halkı yardım eden ülkeye karşı minnet ve güven duyar; bu da iki ülke arasındaki ilişkileri ve iş birliğini güçlendirir (5). Yalnızca 'yardım edilince dost olunur' gibi gerekçesiz cevap 2 puan.", 5, "c")],
            "orta", "K13", f"gorseller/{T}_01.svg", "resim", "İnsani yardım ülkeler arası dostluğu güçlendirir.", "", cizim=cz("sahne", "Arama kurtarma (V04)")))

G[f"{T}_02"] = v05()
S.append(OQ("Görselde aralarında anlaşmazlık bulunan iki ülkenin temsilcileri ile Türkiye'nin temsilcisi bir masa etrafında gösterilmiştir. Turuncu bayrakçık Türkiye'yi temsil etmektedir.\n\nAşağıdaki soruları cevaplayınız.",
            [("a", "Türkiye'nin temsilcisini gösteren harfi yazınız ve nasıl anladığınızı açıklayınız.", "B (1); turuncu bayrakçık B'nin önündedir ve B tarafların ortasında durmaktadır (1). Bayrakçık gerekçesi tek başına yeterlidir.", 2, "a"),
             ("b", "Bir arabulucunun taşıması gereken İKİ özelliği yazınız.", "Her uygun özellik 3 puan (tarafsızlık ile iki tarafa eşit davranma tek özellik sayılır): tarafsız olmak; iki tarafın da güvenini kazanmış olmak; sabırlı ve iyi bir dinleyici olmak; barışçıl çözüm önerileri sunabilmek.", 6, "a"),
             ("c", "Bu görüşme başarıyla sonuçlanırsa iki ülkenin halkının hayatında ortaya çıkabilecek İKİ olumlu değişimi yorumlayınız.", "Her uygun değişim 3 puan: güvenlik ve barış ortamı oluşur; insanlar göç etmek zorunda kalmaz; ticaret ve ekonomik ilişkiler gelişir; sınır bölgelerinde yaşayanlar rahat eder.", 6, "c")],
            "orta", "K15", f"gorseller/{T}_02.svg", "resim", "Arabuluculuk tarafsızlık ve güven gerektirir.", "", cizim=cz("sahne", "Barış görüşmesi (V05)")))

G[f"{T}_03"] = v08()
S.append(OQ("Görselde, önünde farklı ülkeleri temsil eden bayrakların dalgalandığı uluslararası bir kuruluşun binası gösterilmiştir. Türkiye; Birleşmiş Milletler, NATO ve Avrupa Konseyi gibi birçok uluslararası kuruluşun üyesidir.\n\nAşağıdaki soruyu cevaplayınız.",
            [("a", "Türkiye'nin uluslararası kuruluşlarda yer almasının Türkiye'ye İKİ, dünyaya İKİ katkısını yazınız.", "Türkiye'ye katkılar: her biri 3 puan (görüşlerini dünyaya duyurma, ortak kararlara katılma, güvenliğini güçlendirme, diğer ülkelerle iş birliği ve ticaret imkânı). Dünyaya katkılar: her biri 4 puan (barış görevlerine katılma, insani yardımda iş birliği, arabuluculuk, çevre anlaşmalarına destek).", 14, "a")],
            "orta", "K7", f"gorseller/{T}_03.svg", "resim", "Uluslararası kuruluşlar iş birliğinin zeminidir.", "", cizim=cz("sahne", "Uluslararası kuruluş (V08)")))

G[f"{T}_04"] = v11()
S.append(OQ("Aşağıdaki metni okuyunuz.\n\n\"Deprem haberini alan bir yardım kuruluşu önce bölgedeki ihtiyaçları belirledi. Ardından bağış kampanyası başlattı. Toplanan yardım kolileri kamyonlarla havalimanına taşındı ve uçağa yüklendi. Uçak afet bölgesine indikten sonra koliler ihtiyaç sahiplerine dağıtıldı.\"\n\nAşağıdaki soruları cevaplayınız.",
            [("a", "Metindeki yardım sürecinin BEŞ aşamasını sırasıyla bir tablo çizerek gösteriniz (Sıra · Aşama).", "1 İhtiyaçların belirlenmesi, 2 bağış kampanyası, 3 kolilerin kamyonla havalimanına taşınması, 4 uçağa yükleme ve bölgeye uçuş, 5 kolilerin dağıtılması. Her doğru sırada yer alan aşama 2 puan (en çok 10). Sıra doğru olduğu sürece aşamaların farklı bölünmesi kabul edilir. Tablo çizilmeden yalnızca sıralı liste yazılırsa en çok 8 puan.", 10, "b"),
             ("b", "Görselin metindeki hangi aşamayı gösterdiğini yazınız ve görseldeki bir öğeyle gerekçelendiriniz.", "Kolilerin havalimanına taşınıp uçağa yüklenmesi aşaması (2); gerekçe: kamyonun yanındaki koliler ve pistteki uçak (2). Görseldeki öğeyle gerekçelendirilirse 'uçağın bölgeye inmesi ve kolilerin dağıtıma götürülmesi' aşaması da tam puan alır.", 4, "a")],
            "kolay", "K3", f"gorseller/{T}_04.svg", "resim", "Yardım süreci planlı aşamalardan oluşur.", "", cizim=cz("sahne", "Yardım uçağı (V11)")))

G[f"{T}_05"] = sutun_grafik("Bir sahra hastanesinde tedavi edilen hasta sayısı", ["1. hafta", "2. hafta", "3. hafta", "4. hafta"], [120, 180, 150, 90], eksen="Hasta sayısı", ymax=200, adim=50, deger_yaz=True)
S.append(OQ("Türkiye, sel felaketi yaşanan bir ülkede sahra hastanesi kurmuştur. Grafikte hastanede haftalara göre tedavi edilen hasta sayısı gösterilmiştir.\n\nAşağıdaki soruları cevaplayınız.",
            [("a", "En çok ve en az hastanın tedavi edildiği haftaları ve aradaki farkı yazınız.", "En çok 2. hafta (1), en az 4. hafta (1); fark 180 − 90 = 90 (2).", 4, "a"),
             ("b", "150'den fazla hastanın tedavi edildiği haftayı yazınız.", "2. hafta (4). 3. hafta eklenirse 2 puan düşülür (150, 150'den fazla değildir).", 4, "b"),
             ("c", "4. haftada hasta sayısının azalmasının olası İKİ nedenini yorumlayınız.", "Her uygun neden 3 puan: sel bölgesindeki durumun iyileşmeye başlaması; yaralıların büyük bölümünün tedavisinin tamamlanması; bölgedeki diğer hastanelerin yeniden çalışmaya başlaması; başka ülkelerin de sağlık desteği göndermesi.", 6, "c")],
            "orta", "K10", f"gorseller/{T}_05.svg", "grafik", "Veriler yorumlanırken olası nedenler düşünülür.", "", cizim=cz("sütun grafik", "Sahra hastanesi", "kod (svg)")))

S.append(OQ("Kural: \"Bir sorunun etkisi birden çok ülkeye yayılıyorsa, o sorunun çözümü de ülkelerin iş birliğini gerektirir.\"\n\nAşağıdaki soruyu cevaplayınız.",
            [("a", "Bu kuralı örnekleyen İKİ cümle yazınız. Her cümlede bir sorun ve o sorunun çözümü için ülkelerin yapabileceği bir iş birliği yer almalıdır.", "Her cümle 8 puan: birden çok ülkeyi etkileyen uygun sorun (3), uygun iş birliği yolu (3), anlamlı ve kurala uygun cümle (2). Örnek: \"Salgın hastalıklar birçok ülkeye yayıldığı için ülkeler aşı ve ilaç çalışmalarını paylaşmalıdır.\" \"Okyanuslardaki plastik kirliliği birçok ülkenin kıyısına ulaştığı için ülkeler ortak temizlik ve geri dönüşüm anlaşmaları yapmalıdır.\" Tek bir ülkeyi etkileyen sorunla kurulan cümle en çok 3 puan alır.", 16, "c")],
            "zor", "K17", None, "metin", "Küresel sorunlar iş birliği gerektirir.", ""))

G[f"{T}_07"] = balonlar([("Ece", "Türkiye'nin başka ülkelere yaptığı yardımlar yalnızca yardım alan ülkeye yarar sağlar; Türkiye'ye hiçbir yararı yoktur.", dict(kiz=True, giysi=PAL[4], sac=1))])
S.append(OQ("Görselde Ece'nin düşüncesi verilmiştir.\n\nAşağıdaki soruları cevaplayınız.",
            [("a", "Ece'nin düşüncesindeki hatayı açıklayınız.", "Uygun açıklama (6): Yardımlar yalnızca yardım alan ülkeye değil, yardım eden ülkeye de dolaylı yararlar sağlar; sorunların büyüyüp çevre ülkelere yayılmasını önler.", 6, "c"),
             ("b", "Ülkeler arasındaki dostluğun güçlenmesi dışında, yardımların Türkiye'ye sağlayabileceği İKİ yararı yazınız.", "Her uygun yarar 4 puan: Türkiye zor durumda kaldığında başka ülkelerin de yardıma gelmesi; Türkiye'nin uluslararası saygınlığının artması; bölgede barış ve istikrar sağlanarak göç baskısının azalması; ticari ve kültürel ilişkilerin gelişmesi.", 8, "a")],
            "orta", "K2", f"gorseller/{T}_07.svg", "konuşma", "İnsani yardım hem yardım alana hem yardım edene yarar sağlar.", "", cizim=cz("konuşma balonu", "Ece'nin düşüncesi", "kod (svg)")))

yaz_set(KAZ, T, BAS + "OYSS 3", OC, S, G, oyss=True)
