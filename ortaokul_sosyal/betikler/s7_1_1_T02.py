from s7_1_1_ortak import *
G = {}; S = []; T = "T02"

G[f"{T}_01"] = v04(["Herkes sırayla fikrini söylesin.", "Benim fikrim en iyisi, başkasını dinlemeyelim.", "Elif'in önerisini de not alalım.", "Anlamadığım yeri sorabilir miyim?"])
S.append(Q("Görselde bir grup çalışması sırasında dört öğrencinin söyledikleri verilmiştir.\n\nHangi öğrencinin sözü grup içindeki iletişimi olumsuz etkiler?",
           ["Zeynep", "Ali", "Emre", "Elif"], "A", "kolay", "Tip2b", "görselli + yargı", "konuşma", f"gorseller/{T}_01.svg", "d",
           "Grup çalışmasında herkesin görüşü dinlenmelidir.", "Zeynep yalnızca kendi fikrini doğru kabul edip diğerlerini dinlemek istememektedir; bu, grup içi iletişimi bozar. Cevap A.",
           {"B": "Sırayla konuşmak herkese söz hakkı verir.", "C": "Arkadaşının önerisini not almak ona değer verildiğini gösterir.", "D": "Anlamadığı yeri sormak etkili iletişimin parçasıdır."}, cizim=cz("sahne + balonlar", "Grup çalışması (V04)")))

G[f"{T}_02"] = vv("V06", bant={0: "0", 1: "2", 2: "4", 3: "6", 4: "8", 5: "10", 6: "12", 7: "Söz kesme", 8: "Telefonla ilgilenme", 9: "Dinlememe", 10: "Bağırma", 11: "Alay etme"})
S.append(Q("Grafikte bir sınıfta yapılan \"Arkadaşlarınızla konuşurken en sık hangi sorunu yaşıyorsunuz?\" anketinin sonuçları gösterilmiştir. Her öğrenci yalnızca bir seçenek işaretlemiştir.\n\nSınıf öğretmeni, en sık yaşanan sorunu azaltmak için bir etkinlik düzenleyecektir. Buna göre etkinliğin konusu aşağıdakilerden hangisi olmalıdır?",
           ["Konuşan kişinin sözünü bitirmesini beklemek", "Konuşurken sesini yükseltmemek", "Arkadaşlarıyla alay etmemek", "Konuşurken telefonu bir kenara bırakmak"], "A", "orta", "Tip2c", "görselli + çıkarım", "grafik", f"gorseller/{T}_02.svg", "c",
           "En yüksek sütun, en sık yaşanan sorunu gösterir.", "Grafikte en yüksek sütun 11 öğrenciyle söz kesmedir. Bu sorunu azaltmak için konuşanın sözünü bitirmesini beklemek öğretilmelidir. Cevap A.",
           {"B": "Bağırma 6 öğrenciyle daha az görülen bir sorundur.", "C": "Alay etme 4 öğrenciyle en az görülen sorundur.", "D": "Telefonla ilgilenme 9 öğrenciyle ikinci sıradadır."}, cizim=cz("sütun grafik", "İletişim sorunları anketi (V06)")))

G[f"{T}_03"] = v07("Yarın saat kaçta buluşuyoruz?")
S.append(Q("Görselde Ali ile Can, yanlarından geçen bir kamyonun yanında konuşmaya çalışmaktadır. Konuşmalardan biri balonda verilmiştir; ancak karşıdaki kişi söyleneni anlayamamıştır.\n\nBu iletişimde yaşanan sorunun nedeni aşağıdakilerden hangisidir?",
           ["Çevredeki gürültünün mesajın alıcıya ulaşmasını zorlaştırması", "Konuşanların birbirine önyargıyla yaklaşması", "Konuşanların farklı diller konuşması", "Mesajın yazılı olarak gönderilmesi"], "A", "kolay", "Tip3j", "görselli + neden", "resim", f"gorseller/{T}_03.svg", "d",
           "Gürültü fiziksel bir iletişim engelidir.", "Görselde kamyondan çıkan ses dalgaları gürültüyü göstermektedir. Gürültü, söylenenin karşı tarafa ulaşmasını engeller. Cevap A.",
           {"B": "Görselde önyargıya dair bir ipucu yoktur.", "C": "Balondaki mesaj Türkçedir; dil farkı yoktur.", "D": "Mesaj sözlü olarak iletilmektedir."}, cizim=cz("sahne", "Gürültülü sokak (V07)")))

G[f"{T}_04"] = v10({0: "1. Sakinleş", 1: "2. Dinle, anlat", 2: "3. Çözüm öner", 3: "4. Uzlaş"})
S.append(Q("Görselde iki arkadaş arasındaki bir anlaşmazlığı çözmenin adımları gösterilmiştir. Arkadaşlar ortak ödevi kimin yapacağı konusunda anlaşamamıştır.\n\nAşağıdaki sözlerden hangisi 3. adımda söylenmeye en uygundur?",
           ["Ödevi ikiye bölüp birer bölümünü yapsak ne dersin?", "Biraz bekleyelim, önce ikimiz de sakinleşelim.", "Sen ne düşünüyorsun, anlat; seni dinliyorum.", "Tamam, anlaştık; ödevi böyle yapıyoruz."], "A", "orta", "Tip2a", "görselli + eşleştirme", "şema", f"gorseller/{T}_04.svg", "d",
           "Çözüm önermek, sorunu ortadan kaldıracak bir yol göstermektir.", "3. adım çözüm önermektir. \"Ödevi ikiye bölüp birer bölümünü yapsak ne dersin?\" sözü bir çözüm önerisidir. Cevap A.",
           {"B": "Bu söz 1. adıma (sakinleşmek) uygundur.", "C": "Bu söz 2. adıma (dinlemek ve anlatmak) uygundur.", "D": "Bu söz 4. adıma (uzlaşmak) uygundur."}, cizim=cz("akış", "Anlaşmazlık çözme (V10)")))

G[f"{T}_05"] = karsilastir(("Sözlü iletişim", ["Telefonda konuşmak", "Sınıfta sunum yapmak", "Radyoda haber okumak"]), ("Sözsüz iletişim", ["Gülümsemek", "El sallamak", "?"]))
S.append(Q("Görselde bazı iletişim örnekleri sözlü ve sözsüz iletişim olarak gruplandırılmıştır. Sözsüz iletişim grubunda bir yer boş bırakılmıştır.\n\nBoş bırakılan yere aşağıdakilerden hangisi yazılabilir?",
           ["Onaylamak için başını sallamak", "Arkadaşına bir fıkra anlatmak", "Telefonda annesine ödevini anlatmak", "Sınıfta yüksek sesle şiir okumak"], "A", "orta", "Tip4c", "görselli + sınıflama", "tablo", f"gorseller/{T}_05.svg", "a",
           "Sözsüz iletişimde jest, mimik ve hareketler kullanılır.", "Baş sallamak, söz kullanmadan bir mesaj (onay) iletir; sözsüz iletişimdir. Cevap A.",
           {"B": "Fıkra anlatmak sözlü iletişimdir.", "C": "Telefonda anlatmak sözlü iletişimdir.", "D": "Şiir okumak sözlü iletişimdir."}, cizim=cz("karşılaştırma", "Sözlü ve sözsüz iletişim", "kod (svg)")))

G[f"{T}_06"] = kartlar([("Merak ettiğim konu", "Dedemin çocukluğunda insanlar uzaktaki yakınlarıyla nasıl haberleşirdi?", {}), ("Soracağım soru", "?", {}), ("Bilgi toplama yolum", "Dedemle görüşme yapmak", {})], sutun=1, baslik="Duru'nun araştırma planı")
S.append(Q("Duru, merak ettiği bir konuyu araştırmak için kartlardaki planı hazırlamıştır. Planın ikinci kartı boş bırakılmıştır.\n\nDuru'nun ikinci karta yazacağı en uygun soru aşağıdakilerden hangisidir?",
           ["Dedeciğim, sen çocukken uzaktaki akrabalarınıza nasıl haber gönderirdiniz?", "Dedeciğim, en sevdiğin yemek hangisidir?", "Dedeciğim, yarın hava nasıl olacak?", "Dedeciğim, akıllı telefonların en yeni modeli hangisidir?"], "A", "kolay", "Tip3e", "görselli + tamamlama", "kart", f"gorseller/{T}_06.svg", "b",
           "Araştırma soruları merak edilen konuyla ilgili olmalıdır.", "Duru'nun merak ettiği konu eskiden haberleşmenin nasıl yapıldığıdır. Buna uygun soru, dedesinin uzaktaki akrabalarına nasıl haber gönderdiğidir. Cevap A.",
           {"B": "Soru haberleşmeyle ilgili değildir.", "C": "Soru geçmişteki haberleşmeyle ilgili değildir.", "D": "Soru dedenin çocukluğuyla ilgili değildir."}, cizim=cz("kartlar", "Araştırma planı", "kod (svg)")))

S.append(Q("Kitle iletişim araçlarıyla ilgili şu ifadeler verilmiştir:\n\nI. Haberlere kısa sürede ulaşmayı sağlar.\nII. Çok sayıda insana aynı anda bilgi ulaştırır.\nIII. Ulaştırdığı bütün bilgilerin doğru olmasını garanti eder.\n\nBu ifadelerden hangileri doğrudur?",
           ["Yalnız I", "I ve II", "I ve III", "I, II ve III"], "B", "orta", "Tip1", "öncüllü + değerlendirme", "metin", None, "ç",
           "Kitle iletişim araçlarındaki bilgiler de doğrulanmalıdır.", "Kitle iletişim araçları haberleri hızlı (I) ve çok sayıda kişiye aynı anda (II) ulaştırır. Ancak her bilginin doğru olduğunu garanti etmez (III yanlış). Cevap B.",
           {"A": "II de doğrudur.", "C": "III yanlıştır; yanlış bilgi de yayılabilir.", "D": "III yanlıştır."}))

S.append(Q("Bir bilginin doğruluğunu değerlendirmek isteyen bir öğrenci için aşağıdakilerden hangisi bir ölçüt değildir?",
           ["Bilgiyi paylaşan hesabın çok takipçisi olması", "Bilginin kaynağının belli olması", "Bilginin farklı güvenilir kaynaklarla karşılaştırılması", "Bilginin ne zaman yayımlandığının belli olması"], "A", "orta", "Tip3a", "olumsuz + ölçüt", "metin", None, "ç",
           "Takipçi ya da beğeni sayısı bir bilginin doğruluğunu göstermez.", "Kaynak, karşılaştırma ve tarih doğruluğu değerlendirmede kullanılır. Bir hesabın çok takipçisi olması bilginin doğru olduğunu göstermez. Cevap A.",
           {"B": "Kaynağın belli olması önemli bir ölçüttür.", "C": "Farklı kaynaklarla karşılaştırmak doğrulamayı sağlar.", "D": "Bilginin güncel olup olmadığını anlamak için tarih önemlidir."}, kok_tipi="olumsuz"))

G[f"{T}_09"] = balonlar([("Can", "Bence bu kitap çok sıkıcıydı.", dict(kiz=False, giysi=PAL[2], sac=0)), ("Ece", "Düşüncene saygı duyuyorum ama ben kitabı çok beğendim, özellikle sonunu.", dict(kiz=True, giysi=PAL[1], sac=1))])
S.append(Q("Görselde Can ile Ece'nin okudukları bir kitap hakkındaki konuşması verilmiştir.\n\nEce'nin cevabı aşağıdakilerden hangisine örnektir?",
           ["Farklı düşüncelere saygı göstererek kendi fikrini ifade etmeye", "Karşısındakinin fikrini değiştirmesi için onu suçlamaya", "Kendi fikrinden vazgeçip karşısındakine hak vermeye", "Konuyu değiştirerek tartışmadan kaçmaya"], "A", "orta", "Tip3b", "görselli + yorum", "konuşma", f"gorseller/{T}_09.svg", "d",
           "Farklı görüşlere saygı olumlu iletişimin temelidir.", "Ece, Can'ın düşüncesine saygı duyduğunu söylemiş ve kendi fikrini kırıcı olmadan anlatmıştır. Cevap A.",
           {"B": "Ece Can'ı suçlamamıştır.", "C": "Ece kendi fikrini korumuştur.", "D": "Ece kitap hakkında konuşmayı sürdürmüştür."}, cizim=cz("konuşma balonu", "Can ve Ece", "kod (svg)")))

S.append(Q("Günümüzde telefon, internet ve televizyon gibi iletişim araçları sayesinde bir olay kısa sürede dünyanın her yerinde duyulabilmektedir.\n\nİletişim araçları bu kadar gelişmeseydi aşağıdakilerden hangisi beklenirdi?",
           ["Uzak yerlerdeki insanlara haber ulaştırmak daha uzun sürerdi.", "İnsanlar birbiriyle hiçbir şekilde iletişim kuramazdı.", "Haberler dünyaya daha hızlı yayılırdı.", "Yüz yüze iletişim tamamen ortadan kalkardı."], "A", "orta", "Tip3c", "bağlam + varsayım", "metin", None, "c",
           "İletişim araçları haberleşmeyi hızlandırmıştır.", "İletişim araçları haberleşmeyi hızlandırdığına göre, bu araçlar olmasaydı haberler uzak yerlere daha geç ulaşırdı. Cevap A.",
           {"B": "İnsanlar mektup, haberci ya da yüz yüze konuşmayla yine iletişim kurabilirdi.", "C": "Araçlar gelişmeseydi haberler daha yavaş yayılırdı.", "D": "Yüz yüze iletişim araçlardan bağımsızdır."}))

S.append(Q("Bir okulda kantin kuralları belirlenirken okul meclisi aracılığıyla öğrencilerin görüşleri alınmıştır. Öğrenciler önerilerini anlatmış, öneriler sınıflarda tartışılmıştır. Kurallar uygulanmaya başladıktan sonra kurallara uyan öğrenci sayısı önceki yıla göre artmıştır.\n\nBu bilgilerden yapılabilecek en uygun çıkarım aşağıdakilerden hangisidir?",
           ["Görüşlerin dinlendiği ortak kararlar, kişilerin bu kararları benimsemesini kolaylaştırabilir.", "Kurallara uyulmasının tek nedeni görüş alınmasıdır; kuralların içeriğinin ve okulun diğer çalışmalarının bu sonuçta hiçbir etkisi olamaz.", "Kantindeki ürünlerin fiyatları da düşmüş olabilir; çünkü kurallara uyan öğrenci sayısı önceki yıla göre artmıştır.", "Öğrencilere danışılmadan alınan kararlar her zaman daha hızlı uygulanır ve daha çok benimsenir."], "A", "zor", "Tip3f", "uzun şıklı + çıkarım", "metin", None, "d",
           "Bir durumdan ölçülü bir çıkarım yapılır.", "Görüşleri dinlenen öğrenciler kurallara daha çok uymuştur. Bu, ortak ve katılımlı kararların daha kolay benimsenebileceğini gösterir. Cevap A.",
           {"B": "Görüş almanın etkisi vardır; ancak tek neden olduğunu söylemek aşırı genellemedir.", "C": "Metinde fiyatlarla ilgili bir bilgi yoktur; bu çıkarım metne dayanmaz.", "D": "Metindeki durum bunun tersini göstermektedir."}))

S.append(Q("Kişinin kendini karşısındakinin yerine koyarak onun duygu ve düşüncelerini anlamaya çalışmasına ne ad verilir?",
           ["Empati", "Önyargı", "Geri bildirim", "Kanal"], "A", "kolay", "Tip4a", "bağlam + kavram", "metin", None, "d",
           "Empati, olumlu iletişimin temel öğelerinden biridir.", "Kendini karşısındakinin yerine koyarak onu anlamaya çalışmaya empati denir. Cevap A.",
           {"B": "Önyargı, yeterli bilgi olmadan önceden yargıya varmaktır.", "C": "Geri bildirim, alıcının mesaja verdiği tepkidir.", "D": "Kanal, mesajın iletildiği yoldur."}))

G[f"{T}_13"] = sutun_grafik("Okul dilek kutusuna atılan öneri sayısı", ["Ekim", "Kasım", "Aralık", "Ocak"], [12, 18, 9, 15], eksen="Öneri sayısı", ymax=20, adim=2, deger_yaz=True)
S.append(Q("Bir okulda öğrenciler görüşlerini yazılı olarak dilek kutusuna atmaktadır. Grafikte dört ayda kutuya atılan öneri sayıları gösterilmiştir.\n\nEn çok öneri atılan ay ile en az öneri atılan ay arasındaki fark kaçtır?",
           ["9", "6", "3", "27"], "A", "kolay", "Tip5a", "grafikli + işlem", "grafik", f"gorseller/{T}_13.svg", "c",
           "En büyük değerden en küçük değer çıkarılır.", "En çok öneri Kasım (18), en az öneri Aralık (9) ayındadır. 18 − 9 = 9. Cevap A.",
           {"B": "Kasım ile Ekim arasındaki farktır.", "C": "Kasım ile Ocak arasındaki farktır.", "D": "İki değerin toplamıdır."}, cizim=cz("sütun grafik", "Dilek kutusu", "kod (svg)")))

G[f"{T}_14"] = akis([("1", "Merak ettiği konuyu belirlemek"), ("2", "Konuyla ilgili sorular sormak"), ("3", "?"), ("4", "Bilgiyi doğrulamak")], yon='yatay')
S.append(Q("Görseldeki akışta bir konuyu araştırırken izlenebilecek adımlar gösterilmiştir. Üçüncü kutu boş bırakılmıştır.\n\nBoş kutuya aşağıdakilerden hangisi yazılmalıdır?",
           ["Farklı kaynaklardan bilgi toplamak", "Araştırmayı bitirip sonucu açıklamak", "Yalnızca bir arkadaşın söylediğini kabul etmek", "Konuyu değiştirmek"], "A", "orta", "Tip3i", "görselli + sıralama", "şema", f"gorseller/{T}_14.svg", "c",
           "Sorulardan sonra cevap için bilgi toplanır.", "Sorular sorulduktan sonra bu soruların cevabı için farklı kaynaklardan bilgi toplanır; ardından bilgiler doğrulanır. Cevap A.",
           {"B": "Bilgi toplanmadan sonuç açıklanamaz.", "C": "Tek bir kişinin söylediği yeterli değildir; farklı kaynaklar kullanılmalıdır.", "D": "Konuyu değiştirmek araştırmayı yarıda bırakır."}, cizim=cz("akış", "Araştırma basamakları", "kod (svg)")))

anahtar_s(S, 3502, {6: "B"})
yaz_set(KAZ, T, BAS + "Test 02", OC, S, G)
