from s7_1_1_ortak import *
G = {}; S = []; T = "T01"

G[f"{T}_01"] = vv("V01", isaret=N(2), bant={0: "", 1: ""})
S.append(Q("Görselin 1. panelinde Zeynep ile Ali yüz yüze konuşmaktadır. 2. panelde Zeynep konuşurken Ali öne eğilmiş, telefonuyla ilgilenmektedir.\n\nEtkili iletişimi engelleyen davranış hangi panelde görülmektedir ve bu davranış nedir?",
           ["2. panel; dinleyenin telefonla ilgilenmesi", "1. panel; göz teması kurulması", "2. panel; konuşanın yüz yüze konuşması", "1. panel; dinleyenin karşısındakine dönük durması"], "A", "kolay", "Tip2c", "görselli + karşılaştırma", "resim", f"gorseller/{T}_01.svg", "d",
           "Dinleyenin ilgisini başka bir şeye vermesi iletişimi engeller.", "2. panelde Ali telefona baktığı için Zeynep'i dinlememektedir; bu, iletişimi engeller. Cevap A.",
           {"B": "Göz teması iletişimi güçlendirir.", "C": "Yüz yüze konuşmak iletişimi engellemez.", "D": "Karşısındakine dönük durmak olumlu bir davranıştır."}, cizim=cz("iki panel", "Dinleme (V01)")))

G[f"{T}_02"] = v02("Yarın geziye gidiyoruz.", bant={0: "Gönderici", 1: "Mesaj", 2: "?", 3: "Alıcı", 4: "Geri bildirim"})
S.append(Q("Şemada iletişim sürecinin öğeleri gösterilmiştir. Emre, Defne'ye telefonla \"Yarın geziye gidiyoruz.\" mesajını göndermektedir. Bir öğenin adı soru işaretiyle gösterilmiştir.\n\nSoru işaretli yere aşağıdakilerden hangisi yazılmalıdır?",
           ["Kanal", "Önyargı", "Empati", "Beden dili"], "A", "orta", "Tip3e", "görselli + tamamlama", "şema", f"gorseller/{T}_02.svg", "c",
           "Mesajın iletildiği araç ya da yola kanal denir.", "Mesaj göndericiden alıcıya telefon aracılığıyla ulaşmaktadır. Mesajın iletildiği araca kanal denir. Cevap A.",
           {"B": "Önyargı bir iletişim engelidir.", "C": "Empati karşısındakini anlamaya çalışmaktır.", "D": "Beden dili sözsüz iletişimdir; burada mesaj telefonla iletilmektedir."}, cizim=cz("şema", "İletişim süreci (V02)")))

G[f"{T}_03"] = vv("V03", isaret=N(6), bant={0: "Mektup", 1: "Akıllı telefon", 2: "Radyo", 3: "Gazete", 4: "Televizyon", 5: "Telgraf"})
S.append(Q("Görselde bazı iletişim araçları numaralı kartlarda verilmiştir. Tek yönlü iletişim araçlarında mesaj alıcıya ulaşır; ancak alıcı aynı araçla göndericiye cevap veremez.\n\nHangi kartlardaki araçların üçü de tek yönlü iletişim aracıdır?",
           ["2, 3 ve 4", "1, 2 ve 6", "1, 3 ve 5", "3, 4 ve 5"], "D", "orta", "Tip2d", "görselli + sınıflama", "kart", f"gorseller/{T}_03.svg", "a",
           "Radyo, gazete ve televizyon tek yönlü kitle iletişim araçlarıdır.", "Radyo (3), gazete (4) ve televizyonda (5) dinleyici ya da okuyucu aynı araçla cevap veremez. Cevap D.",
           {"A": "Akıllı telefonla karşılıklı iletişim kurulur.", "B": "Mektup, telefon ve telgrafla cevap verilebilir.", "C": "Mektupla cevap verilebilir."}, cizim=cz("kartlar", "İletişim araçları (V03)")))

G[f"{T}_04"] = vv("V05", isaret=N(4), bant={0: "Can", 1: "Defne", 2: "Emre", 3: "Zeynep"})
S.append(Q("Görselde dört öğrencinin, bir arkadaşları kendileriyle konuşurken takındığı duruşlar verilmiştir.\n\nHangi öğrencinin duruşu olumlu beden dili örneğidir?",
           ["Can", "Defne", "Emre", "Zeynep"], "A", "orta", "Tip2b", "görselli + yargı", "resim", f"gorseller/{T}_04.svg", "d",
           "Karşısındakine dönük, dik ve sakin durmak ilgi gösterir.", "Can karşısındakine dönük, sakin ve dik durmaktadır. Defne sırtını dönmüş, Emre parmağıyla işaret ediyor, Zeynep başka yere bakıyor. Cevap A.",
           {"B": "Sırtını dönmek ilgisizlik gösterir.", "C": "Parmakla işaret etmek suçlayıcı bir harekettir.", "D": "Başka yere bakmak dinlemediğini gösterir."}, cizim=cz("kartlar", "Beden dili (V05)")))

G[f"{T}_05"] = tablo_svg(["", "İletişim engeli", "Örnek"], [["1", "Gürültü", "Kamyon sesi yüzünden konuşulanı duyamamak"], ["2", "Dikkat dağınıklığı", "Ders sırasında pencereden dışarıyı izlemek"], ["3", "Yorgunluk", "Çok yorgunken karşısındakini dinleyememek"], ["4", "Empati", "Karşısındakinin duygularını anlamaya çalışmak"]], genis=[50, 280, 560], ust="Ayşe'nin tablosu")
S.append(Q("Ayşe, iletişim engelleriyle ilgili bir tablo hazırlamıştır. Tablonun bir satırına iletişim engeli olmayan bir kavram yazmıştır.\n\nAyşe hangi numaralı satırda hata yapmıştır?",
           ["4", "1", "2", "3"], "A", "orta", "Tip5b", "tablolu + hata bulma", "tablo", f"gorseller/{T}_05.svg", "ç",
           "Empati iletişimi güçlendiren bir davranıştır.", "Empati karşısındakini anlamaya çalışmaktır; iletişimi engellemez, güçlendirir. 4. satır hatalıdır. Cevap A.",
           {"B": "Gürültü fiziksel bir iletişim engelidir.", "C": "Dikkat dağınıklığı iletişimi engeller.", "D": "Yorgunluk dinlemeyi zorlaştırır."}, cizim=cz("tablo", "Ayşe'nin tablosu", "kod (svg)")))

G[f"{T}_06"] = kartlar([("Bir paylaşım", "\"Uzmanlara göre insanlar konuşurken söylenen sözlerin yalnızca yüzde yedisine dikkat eder!\" (Paylaşımda kaynak belirtilmemiştir.)", {})], sutun=1, baslik="Sosyal medyada görülen bir bilgi")
S.append(Q("Selin, iletişimle ilgili bir ödev için bilgi toplarken kartta verilen paylaşımı görmüştür.\n\nSelin'in bu bilgiyi ödevinde kullanmadan önce yapması gereken en uygun davranış aşağıdakilerden hangisidir?",
           ["Bilginin kaynağını araştırıp güvenilir kaynaklarla karşılaştırmak", "Paylaşım çok beğenildiği için bilgiyi doğru kabul etmek", "Bilgiyi hemen arkadaşlarıyla paylaşmak", "Bilgideki sayıyı daha etkileyici bir sayıyla değiştirmek"], "A", "orta", "Tip3k", "görselli + karar", "kart", f"gorseller/{T}_06.svg", "ç",
           "Kaynağı belirsiz bilgiler doğrulanmadan kullanılmamalıdır.", "Kaynağı belirtilmeyen bir bilginin doğruluğu, güvenilir kaynaklarla karşılaştırılarak değerlendirilmelidir. Cevap A.",
           {"B": "Beğeni sayısı bilginin doğruluğunu göstermez.", "C": "Doğrulanmamış bilgiyi yaymak yanlış bilginin yayılmasına yol açar.", "D": "Bilgiyi değiştirmek doğruluğunu bozar."}, cizim=cz("bilgi kartı", "Paylaşım", "kod (svg)")))

S.append(Q("Etkili dinlemeyle ilgili şu davranışlar verilmiştir:\n\nI. Konuşan kişiyle göz teması kurmak\nII. Konuşanın sözünü kesip kendi fikrini söylemek\nIII. Anlamadığı yeri soru sorarak netleştirmek\n\nBu davranışlardan hangileri etkili dinlemeye örnektir?",
           ["Yalnız I", "Yalnız II", "I ve III", "II ve III"], "C", "orta", "Tip1", "öncüllü + bilgi", "metin", None, "d",
           "Etkili dinleyici ilgisini gösterir ve anlamaya çalışır.", "Göz teması kurmak (I) ve soru sorarak anlamaya çalışmak (III) etkili dinlemedir. Söz kesmek (II) iletişimi bozar. Cevap C.",
           {"A": "III de etkili dinlemedir.", "B": "Söz kesmek etkili dinleme değildir.", "D": "II etkili dinleme değildir."}))

S.append(Q("\"Ben dili\", kişinin karşısındakini suçlamadan kendi duygu ve düşüncelerini anlatmasıdır.\n\nAşağıdakilerden hangisi ben diliyle kurulmuş bir ifade değildir?",
           ["Sen hep geç kalıyorsun, sana hiç güvenilmez!", "Geç kaldığında endişeleniyorum.", "Sözüm kesildiğinde üzülüyorum.", "Yüksek sesle konuşunca seni anlamakta zorlanıyorum."], "A", "orta", "Tip3a", "olumsuz + kavram", "metin", None, "d",
           "Ben dili duyguyu anlatır, sen dili suçlar.", "\"Sen hep geç kalıyorsun, sana hiç güvenilmez!\" ifadesi karşıdakini suçlayan bir sen dili örneğidir. Cevap A.",
           {"B": "Konuşan kendi duygusunu (endişe) anlatmaktadır.", "C": "Konuşan kendi duygusunu (üzüntü) anlatmaktadır.", "D": "Konuşan kendi yaşadığı zorluğu anlatmaktadır."}, kok_tipi="olumsuz"))

G[f"{T}_09"] = balonlar([("Kerem", "İyi iletişim kurmak için yalnızca güzel konuşmak yeterlidir.", dict(kiz=False, giysi=PAL[0], sac=1))])
S.append(Q("Görselde Kerem'in iletişimle ilgili düşüncesi verilmiştir. Kerem'in düşüncesi eksiktir.\n\nKerem'in düşüncesini düzeltmek için aşağıdakilerden hangisi söylenmelidir?",
           ["Etkili iletişim için konuşmak kadar dinlemek, beden dilini doğru kullanmak ve karşısındakini anlamaya çalışmak da gerekir.", "İyi iletişim için hiç konuşmamak gerekir.", "İletişimde yalnızca yazılı mesajlar önemlidir.", "İletişimde karşıdakinin ne düşündüğü önemli değildir."], "A", "orta", "Tip3d", "görselli + düzeltme", "konuşma", f"gorseller/{T}_09.svg", "d",
           "İletişim karşılıklı bir süreçtir.", "İletişim yalnızca konuşmak değildir; dinlemek, beden dili ve empati de etkili iletişimin parçasıdır. Cevap A.",
           {"B": "Konuşmak da iletişimin parçasıdır.", "C": "Sözlü ve sözsüz iletişim de önemlidir.", "D": "Karşıdakini anlamak etkili iletişimin temelidir."}, cizim=cz("konuşma balonu", "Kerem'in düşüncesi", "kod (svg)")))

S.append(Q("Bir sınıfta öğrenciler gruplar hâlinde bir proje hazırlamaktadır. Bu grupların başarısı, üyelerin birbirini dinlemesine ve fikirlerini açıkça paylaşmasına bağlıdır.\n\nGrup üyeleri birbirini dinlemeseydi aşağıdakilerden hangisi beklenirdi?",
           ["Görev dağılımı yapmak ve ortak karar almak zorlaşırdı.", "Proje hiç hazırlanmazdı ve okul kapanırdı.", "Grup üyeleri birbirini daha iyi anlardı.", "Herkes aynı fikirde olurdu."], "A", "orta", "Tip3c", "bağlam + varsayım", "metin", None, "d",
           "Grup çalışmasında dinlemek ortak karar almayı sağlar.", "Metne göre grubun başarısı dinlemeye bağlıdır. Dinlenmezse görev paylaşımı ve ortak karar zorlaşır. Cevap A.",
           {"B": "Bu aşırı bir genellemedir.", "C": "Dinlemeyen kişiler birbirini daha az anlar.", "D": "Dinlemek olmadan ortak görüşe varmak zorlaşır."}))

S.append(Q("Bir okulda bir hafta boyunca \"Önce dinle, sonra konuş\" etkinliği yapılmıştır. Etkinlikten sonra öğretmenler, öğrenciler arasındaki tartışmaların azaldığını gözlemlemiştir.\n\nBu gözleme dayanarak yapılabilecek en uygun çıkarım aşağıdakilerden hangisidir?",
           ["Olumlu iletişim, insanlar arasındaki anlaşmazlıkları azaltarak birlikte yaşamayı kolaylaştırabilir.", "Tartışmaların azalmasının tek nedeni bu etkinliktir; başka hiçbir etken bu sonucu etkilemiş olamaz.", "Bu etkinlik öğrencilerin sınav notlarının yükselmesini de sağlamış olabilir; çünkü tartışmaların azalması ders başarısını artırır.", "İletişim kurmak yerine hiç konuşmadan durmak, anlaşmazlıkları çözmenin en etkili ve kalıcı yoludur."], "A", "zor", "Tip3f", "uzun şıklı + çıkarım", "metin", None, "d",
           "Bir gözlemden ölçülü bir çıkarım yapılır.", "Dinlemeye önem verilince tartışmaların azalması, olumlu iletişimin anlaşmazlıkları azaltabileceğini gösterir. Cevap A.",
           {"B": "Bir gözlemden kesin ve tek neden çıkarılamaz; başka etkenler de olabilir.", "C": "Metinde sınav notlarıyla ilgili bir bilgi yoktur; bu çıkarım metne dayanmaz.", "D": "Konuşmamak anlaşmazlıkları çözmez."}))

S.append(Q("Bir kişi ya da grup hakkında yeterli bilgi sahibi olmadan, önceden olumsuz bir yargıya varmaya ne ad verilir?",
           ["Önyargı", "Empati", "Hoşgörü", "Geri bildirim"], "A", "orta", "Tip4a", "bağlam + kavram", "metin", None, "a",
           "Önyargı iletişimi engelleyen bir tutumdur.", "Yeterli bilgi olmadan önceden varılan yargıya önyargı denir. Cevap A.",
           {"B": "Empati karşısındakini anlamaya çalışmaktır.", "C": "Hoşgörü farklılıklara saygı göstermektir.", "D": "Geri bildirim alıcının mesaja verdiği tepkidir."}))

G[f"{T}_13"] = sutun_grafik("Öğrencilerin en çok tercih ettiği iletişim yolu", ["Yüz yüze", "Telefonla", "Mesajla", "E-postayla"], [14, 8, 6, 2], eksen="Öğrenci sayısı", ymax=16, adim=2, deger_yaz=True)
S.append(Q("Grafikte bir sınıftaki öğrencilerin en çok tercih ettiği iletişim yolu gösterilmiştir.\n\nYüz yüze iletişimi tercih eden öğrenci sayısı, mesajla iletişimi tercih edenlerden kaç fazladır?",
           ["8", "6", "20", "12"], "A", "kolay", "Tip5a", "grafikli + işlem", "grafik", f"gorseller/{T}_13.svg", "c",
           "Fark çıkarma işlemiyle bulunur.", "Yüz yüze 14, mesajla 6; 14 − 6 = 8. Cevap A.",
           {"B": "Yüz yüze ile telefon arasındaki farktır.", "C": "İki değerin toplamıdır.", "D": "Yüz yüze ile e-posta arasındaki farktır."}, cizim=cz("sütun grafik", "İletişim yolu", "kod (svg)")))

G[f"{T}_14"] = akis([("1", "Sakinleşmek"), ("2", "Karşı tarafı dinlemek"), ("3", "?"), ("4", "Uzlaşmak")], yon='yatay')
S.append(Q("Görseldeki akışta bir anlaşmazlığı çözmenin adımları gösterilmiştir. Üçüncü kutu boş bırakılmıştır.\n\nBoş kutuya aşağıdakilerden hangisi yazılmalıdır?",
           ["Birlikte çözüm önerileri geliştirmek", "Karşı tarafı suçlamak", "Konuşmayı yarıda bırakıp gitmek", "Sesini yükselterek haklı olduğunu söylemek"], "A", "orta", "Tip3i", "görselli + sıralama", "şema", f"gorseller/{T}_14.svg", "d",
           "Anlaşmazlık çözümünde dinledikten sonra çözüm aranır.", "Taraflar sakinleşip birbirini dinledikten sonra birlikte çözüm önerileri geliştirir ve uzlaşır. Cevap A.",
           {"B": "Suçlamak anlaşmazlığı büyütür.", "C": "Konuşmayı bırakmak uzlaşmayı engeller.", "D": "Ses yükseltmek anlaşmazlığı büyütür."}, cizim=cz("akış", "Anlaşmazlık çözümü", "kod (svg)")))

anahtar_s(S, 3501, {6: "C"})
yaz_set(KAZ, T, BAS + "Test 01", OC, S, G)
