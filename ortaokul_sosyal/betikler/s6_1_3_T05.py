from s6_1_3_ortak import *
G = {}; S = []; T = "T05"

G[f"{T}_01"] = vv("V01", isaret=N4, bant={0: "Papatya Sokak"})
S.append(Q("Görselde bir sokakta fark edilen dört sorun numaralarla gösterilmiştir.\n\nBu sorunlardan hangisi sokakta yaşayanların dinlenme ve uyku düzenini en çok etkiler?",
           ["3", "1", "2", "4"], "A", "kolay", "Tip2b", "görselli + kodlama", "resim", f"gorseller/{T}_01.svg", "a",
           "Toplumsal sorunlar insanların günlük yaşamını farklı biçimlerde etkiler.", "3 numarada bir apartmandan yayılan gürültü gösterilmiştir. Gürültü, insanların dinlenmesini ve uykusunu en çok etkileyen sorundur. Cevap A.",
           {"B": "Çöp torbaları kirlilik ve koku sorunudur.", "C": "Kamyon yaya güvenliğini tehdit eder.", "D": "Aç kedi sokak hayvanlarıyla ilgili bir sorundur."}, cizim=cz("sahne", "Sokakta dört sorun (V01)")))

G[f"{T}_02"] = vv("V04", bant={0: ["1. Okul önünde", "hız kesici yok."], 1: ["2. Sürücüler hız", "sınırına uymuyor."], 2: ["3. Yaya geçidinin", "boyası silinmiş."]})
S.append(Q("Görselde muhtarlıkta okul önündeki trafik kazası riski hakkında yapılan toplantı gösterilmiştir. Katılımcılar sorunun nedenleri hakkında balonlardaki görüşleri dile getirmiştir.\n\nHangi görüş ya da görüşler sorunun nedenini insanların davranışına bağlamaktadır?",
           ["2", "1", "3", "1 ve 3"], "A", "orta", "Tip4c", "görselli + bakış açısı", "resim", f"gorseller/{T}_02.svg", "b",
           "Bir sorunun nedenleri; insan davranışları, eksik düzenlemeler gibi farklı açılardan açıklanabilir.", "İkinci görüş sorunu sürücülerin hız sınırına uymamasına, yani insanların davranışına bağlar. Birinci ve üçüncü görüş yoldaki eksikliklerden söz eder. Cevap A.",
           {"B": "Hız kesici eksikliği bir düzenleme eksikliğidir.", "C": "Silik boya bir bakım eksikliğidir.", "D": "İki görüş de yoldaki eksikliklerle ilgilidir."}, cizim=cz("sahne", "Muhtarlık toplantısı (V04)")))

G[f"{T}_03"] = vv("V07", bant={i: f"{i + 1}. adım" for i in range(5)})
S.append(Q("Görselde bir toplumsal sorunu çözmek için izlenebilecek beş adım simgelerle gösterilmiştir: büyüteç sorunu fark etmeyi, konuşma balonu tartışmayı, ampul çözüm üretmeyi, sandık oylamayı, fidan seçilen çözümü uygulamayı simgeler.\n\nAşağıdakilerden hangisi akıştaki 5. adıma örnektir?",
           ["Meclisin seçtiği geri dönüşüm kutularının bahçeye yerleştirilmesi", "Öğrencilerin bahçedeki çöplerin çokluğunu fark etmesi", "Sınıflarda çöp sorununun nedenlerinin konuşulması", "Öğrencilerin hazırlanan önerilere oy vermesi"], "A", "orta", "Tip3i", "görselli + örnekleme", "şema", f"gorseller/{T}_03.svg", "c",
           "Seçilen çözüm önerisi uygulanarak sorun çözülmeye çalışılır.", "5. adımdaki fidan, seçilen çözümün uygulanmasını simgeler. Seçilen kutuların bahçeye yerleştirilmesi uygulama adımıdır. Cevap A.",
           {"B": "Fark etmek 1. adımdır (büyüteç).", "C": "Nedenleri konuşmak 2. adımdır (balon).", "D": "Oy vermek 4. adımdır (sandık)."}, cizim=cz("akış", "Beş adım (V07)")))

G[f"{T}_04"] = vv("V10")
S.append(Q("Bir okulda çevre sorunlarına yönelik öneriler oylanmıştır. Görseldeki çetele tablosunda satırlar yukarıdan aşağıya geri dönüşüm, bisikletle gelme, toplu taşıma kullanma ve ağaç dikme önerilerini göstermektedir.\n\nToplu taşıma önerisini savunan bir öğrenci, çeteleye dayanarak aşağıdakilerden hangisini doğru olarak söyleyebilir?",
           ["Toplu taşıma önerisi bisiklet önerisinden 2 oy fazla almıştır.", "Toplu taşıma önerisi en çok oyu alan öneri olmuştur.", "Toplu taşıma önerisi geri dönüşüm önerisinden 5 oy fazla almıştır.", "Toplu taşıma önerisi ağaç dikme önerisiyle eşit oy almıştır."], "A", "orta", "Tip5c", "tablolu + karşılaştırma", "tablo", f"gorseller/{T}_04.svg", "d",
           "Öneriler savunulurken veriler doğru kullanılmalıdır.", "Çetelelere göre geri dönüşüm 12, bisiklet 7, toplu taşıma 9, ağaç dikme 4 oy almıştır. 9 − 7 = 2; toplu taşıma bisikletten 2 oy fazladır. Cevap A.",
           {"B": "En çok oyu geri dönüşüm almıştır.", "C": "Geri dönüşüm toplu taşımadan 3 oy fazladır.", "D": "Ağaç dikme 4 oy almıştır."}, cizim=cz("çetele", "Oylama çetelesi (V10)")))

G[f"{T}_05"] = vv("V12", bant={0: "Emre", 1: "Kaan", 2: "Öğretmen", 3: "Elif", 4: "Zeynep", 5: ["Ev ödevleri", "azaltılmalı."], 6: ["Ev ödevleri", "sürdürülmeli."]})
S.append(Q("Görselde bir sınıfta \"Ev ödevleri\" konusunda yapılan münazara gösterilmiştir. Öğretmen münazarada yönetici (moderatör) olarak görev almıştır.\n\nÖğretmenin bu münazarada yapması gereken davranış aşağıdakilerden hangisidir?",
           ["İki gruba eşit söz hakkı verip görüşlerin saygıyla dinlenmesini sağlamak", "Yalnızca kendi düşüncesine yakın olan grubun konuşmasına izin vermek", "Münazarayı başlatmadan sonucu açıklayıp öğrencileri dinlememek", "Grupların gerekçe sunmasını engelleyip yalnızca oylama yaptırmak"], "A", "kolay", "Tip4b", "görselli + rol", "resim", f"gorseller/{T}_05.svg", "ç",
           "Müzakere ve münazarada taraflara eşit söz hakkı verilir.", "Moderatör tarafsız olmalı, iki gruba da eşit söz hakkı vermeli ve görüşlerin saygıyla dinlenmesini sağlamalıdır. Cevap A.",
           {"B": "Moderatör tarafsız olmalıdır.", "C": "Münazara görüşleri dinlemek için yapılır.", "D": "Münazarada gerekçe sunmak esastır."}, cizim=cz("sahne", "Sınıf münazarası (V12)")))

G[f"{T}_06"] = sutun_grafik("Boş alana ne yapılsın?", ["Oyun alanı", "Spor aletleri", "Kamelya", "Otopark"], [40, 25, 20, 15], eksen="Kişi sayısı", ymax=50, adim=10, deger_yaz=True)
S.append(Q("Bir mahallede boş alanın nasıl kullanılacağı konusunda 100 kişiyle anket yapılmıştır. Sonuçlar grafikte verilmiştir.\n\nGrafiğe göre aşağıdakilerden hangisi doğrudur?",
           ["Otopark isteyenler ankete katılanların en küçük grubunu oluşturmaktadır.", "Ankete katılanların yarısından fazlası oyun alanı istemektedir.", "Spor aletleri isteyenler kamelya isteyenlerin iki katıdır.", "Ankete katılanların hepsi aynı öneriyi seçmiştir."], "A", "orta", "Tip5d", "grafikli + yorum", "grafik", f"gorseller/{T}_06.svg", "ç",
           "Çözüm önerileri düzenlenirken farklı istekler veriye dayanarak değerlendirilir.", "Otopark 15 kişiyle en düşük sütundur. Oyun alanını 40 kişi (yarıdan az) istemiştir; spor aletleri 25, kamelya 20'dir. Cevap A.",
           {"B": "40 kişi 100'ün yarısından azdır.", "C": "25, 20'nin iki katı değildir.", "D": "Dört farklı öneri seçilmiştir."}, cizim=cz("sütun grafiği", "40-25-20-15", "kod (svg)")))

S.append(Q("Hava kirliliği sorunuyla ilgili bazı ifadeler şunlardır:\n\nI. Evlerde kömürle ısınılması\nII. Araçlardan çıkan egzoz gazları\nIII. Solunum yolu hastalıklarının artması\n\nBu ifadelerden hangileri hava kirliliğinin nedenleri arasında yer alır?",
           ["Yalnız I", "I ve II", "I ve III", "II ve III"], "B", "kolay", "Tip1", "öncüllü + neden", "metin", None, "a",
           "Bir sorunun nedenleri ile sonuçları birbirinden ayırt edilmelidir.", "Kömürle ısınma ve egzoz gazları havayı kirletir; nedendir. Solunum yolu hastalıklarının artması ise hava kirliliğinin sonucudur. Cevap B.",
           {"A": "Egzoz gazları da bir nedendir.", "C": "III bir sonuçtur.", "D": "III bir sonuçtur."}))

S.append(Q("Bir sınıfta sınıf kitaplığının nasıl düzenleneceği müzakere edilmiş ve oylama sonunda bir karar alınmıştır.\n\nAşağıdakilerden hangisi bu süreçte öğrencilerden beklenen bir davranış DEĞİLDİR?",
           ["Kendi önerisi seçilmediği için alınan karara uymamak", "Alınan kararın uygulanmasına katkı vermek", "Kararın sonuçlarını bir süre sonra birlikte değerlendirmek", "Kararla ilgili yeni önerilerini uygun bir zamanda dile getirmek"], "A", "kolay", "Tip3a", "olumsuz + davranış", "metin", None, "ç",
           "Müzakere ve oylamayla alınan kararlara herkes uyar.", "Kendi önerisi seçilmediği için karara uymamak, ortak karara saygısızlıktır. Diğer davranışlar müzakere sürecine uygundur. Cevap A.",
           {"B": "Uygulamaya katkı beklenen bir davranıştır.", "C": "Sonuçları değerlendirmek süreci geliştirir.", "D": "Yeni öneriler uygun zamanda sunulabilir."}, kok_tipi="olumsuz"))

G[f"{T}_09"] = balonlar([("Ece", "Kantinde yalnızca sağlıklı yiyecekler satılsın.", dict(kiz=True, giysi=PAL[1], sac=2)),
                         ("Kaan", "Ama öğrenciler başka ürünler de istiyor. Hepsi kaldırılırsa kantine kimse gitmez.", dict(giysi=PAL[0], sac=1))])
S.append(Q("Görselde okul meclisinde kantin konusunda konuşan iki öğrencinin görüşleri verilmiştir.\n\nEce, Kaan'ın görüşünü dikkate alarak önerisini aşağıdakilerden hangisi gibi düzenlerse uygun olur?",
           ["Kantinde sağlıklı yiyecekler artırılsın ve ön raflara konsun, diğer ürünler de satılmaya devam etsin.", "Kantinde yalnızca sağlıklı yiyecekler satılsın, diğer bütün ürünler hemen kaldırılsın.", "Kantin tamamen kapatılsın ve öğrenciler yiyeceklerini evden getirsin.", "Kantinde öğrencilerin en çok aldığı ürünler satılsın, sağlıklı yiyecekler ise raflardan kaldırılsın."], "A", "orta", "Tip3k", "görselli + düzenleme", "konuşma", f"gorseller/{T}_09.svg", "ç",
           "Öneriler karşı görüşler dikkate alınarak düzenlenebilir.", "Sağlıklı yiyeceklerin artırılması Ece'nin amacını, diğer ürünlerin satılmaya devam etmesi Kaan'ın kaygısını karşılar. Cevap A.",
           {"B": "Kaan'ın kaygısını dikkate almaz.", "C": "İki görüşü de dikkate almaz.", "D": "Ece'nin amacını yok sayar."}, cizim=cz("konuşma balonları", "Ece ve Kaan", "kod (svg)")))

S.append(Q("Bir mahallede sık yaşanan su baskınlarının nedenleri konuşulurken yalnızca bir kişinin görüşü dinlenmiş, diğer sakinlere söz verilmemiştir.\n\nBu toplantıda farklı görüşlerin dinlenmemesi aşağıdakilerden hangisine yol açabilir?",
           ["Sorunun bazı nedenlerinin gözden kaçmasına", "Sorunun bütün nedenlerinin ortaya çıkmasına", "Sakinlerin karara daha çok katılmasına", "Daha çok çözüm önerisi üretilmesine"], "A", "orta", "Tip3c", "bağlam + varsayım", "metin", None, "b",
           "Farklı bakış açıları bir sorunun farklı nedenlerini görmeyi sağlar.", "Her kişi sorunun farklı bir yönünü görebilir. Yalnızca bir kişi dinlenirse diğerlerinin fark ettiği nedenler gözden kaçabilir. Cevap A.",
           {"B": "Tek görüşle bütün nedenler ortaya çıkmaz.", "C": "Söz verilmeyenler karara katılamaz.", "D": "Daha az öneri üretilir."}))

S.append(Q("Bir okulda servislerin sabahları geç kalması sorunu konuşulmuştur. Veliler servis şoförlerinin geç yola çıktığını, şoförler okul önündeki trafik yüzünden okula yaklaşamadıklarını, okul yönetimi ise bütün servislerin aynı saatte geldiğini belirtmiştir. Sonunda servislere okulun arka tarafında ayrı bir yanaşma yeri yapılmasına ve servislerin okula beşer dakika arayla gelmesine karar verilmiştir.\n\nBu süreçle ilgili aşağıdakilerden hangisi söylenebilir?",
           ["Farklı taraflar farklı nedenler söylemiş ve bu nedenlere yönelik ortak bir çözüm bulunmuştur.", "Sorunun tek nedeni şoförlerin geç yola çıkması kabul edilmiş ve bütün şoförler görevden alınmıştır.", "Toplantıda yalnızca velilerin görüşü dinlenmiş ve şoförlerin anlattıkları hiç dikkate alınmamıştır.", "Servislerin geliş saatleri düzenlenmiş ama şoförlerin anlattığı okul önü trafiğine yönelik bir şey yapılmamıştır."], "A", "zor", "Tip3f", "uzun şıklı + bağlam", "metin", None, "b",
           "Farklı bakış açıları karşılaştırılarak sorunun asıl nedenlerine yönelik çözüm üretilir.", "Veliler, şoförler ve okul yönetimi farklı nedenler söylemiştir. Ayrı yanaşma yeri okul önündeki trafiğe, beşer dakika arayla gelme aynı saatte gelme sorununa yöneliktir. Cevap A.",
           {"B": "Şoförler görevden alınmamıştır; başka nedenler de dikkate alınmıştır.", "C": "Şoförlerin ve okulun görüşü de dikkate alınmıştır.", "D": "Ayrı yanaşma yeri okul önü trafiğine yöneliktir."}))

S.append(Q("Bir sorunun çözümü için hazırlanan öneriler arasından hangisinin uygulanacağına, çoğunluğun tercihini belirlemek amacıyla herkesin oy kullanarak karar vermesine ne ad verilir?",
           ["Oylama", "Münazara", "Kampanya", "Dilekçe"], "A", "kolay", "Tip4a", "bağlam + kavram", "metin", None, "ç",
           "Oylama, çoğunluğun tercihini belirleyerek ortak karar almayı sağlar.", "Herkesin oy kullanarak çoğunluğun tercihini belirlemesi oylamadır. Cevap A.",
           {"B": "Münazara, iki grubun bir konuyu karşılıklı tartışmasıdır.", "C": "Kampanya, bir amaç için insanları harekete geçirmedir.", "D": "Dilekçe, bir isteğin yazılı olarak bildirilmesidir."}))

G[f"{T}_13"] = kartlar([("1", "Ders kitaplarının yıl sonunda çöpe atılması", {}), ("2", "Koridorlarda koşulduğu için kazalar olması", {}), ("3", "Kantinde çok uzun kuyruk oluşması", {}), ("4", "Okul bahçesinde hiç gölge olmaması", {})], sutun=2, numara=False, baslik="Okulumuzdaki sorunlar")
S.append(Q("Görselde bir okuldaki dört sorun numaralandırılmıştır. Aşağıda ise çözüm önerileri harflerle verilmiştir.\n\na) Kitap paylaşım rafı kurmak\nb) Koridorlarda nöbetçi öğrenci görevlendirmek\nc) Kantinde ikinci bir satış masası açmak\nç) Bahçeye ağaç dikmek ve gölgelik yapmak\n\nSorunlar ile çözüm önerileri aşağıdakilerin hangisinde doğru eşleştirilmiştir?",
           ["1-a, 2-b, 3-c, 4-ç", "1-b, 2-a, 3-c, 4-ç", "1-a, 2-c, 3-b, 4-ç", "1-ç, 2-b, 3-c, 4-a"], "A", "kolay", "Tip2c", "görselli + eşleştirme", "kart", f"gorseller/{T}_13.svg", "c",
           "Her çözüm önerisi belirli bir soruna yöneliktir.", "Kitapların atılmasına paylaşım rafı (a), koridor kazalarına nöbetçi öğrenci (b), kantin kuyruğuna ikinci satış masası (c), gölge olmamasına ağaç ve gölgelik (ç) çözümdür. Cevap A.",
           {"B": "1 ile 2 yer değiştirmiştir.", "C": "2 ile 3 yer değiştirmiştir.", "D": "1 ile 4 yer değiştirmiştir."}, cizim=cz("kartlar", "Dört sorun", "kod (svg)")))

G[f"{T}_14"] = karsilastir(("Uygulamadan önce (bir hafta)", ["Toplanan çöp: 2000 kg", "Geri dönüşüme giden: 100 kg"]), ("Uygulamadan sonra (bir hafta)", ["Toplanan çöp: 2000 kg", "Geri dönüşüme giden: 600 kg"]))
S.append(Q("Bir mahallede \"Kapınıza kadar geri dönüşüm\" uygulaması başlatılmıştır. Görselde uygulamadan önceki ve sonraki birer haftada toplanan atıklar verilmiştir.\n\nBu bilgilere göre aşağıdakilerden hangisi söylenebilir?",
           ["Uygulama, atıkların daha büyük bir bölümünün geri dönüşüme gitmesini sağlamıştır.", "Uygulamadan sonra mahallede toplanan çöp miktarı yarı yarıya azalmıştır.", "Uygulamadan önce geri dönüşüme hiç atık gönderilmemiştir.", "Uygulamadan sonra mahallede hiç çöp toplanmamıştır."], "A", "orta", "Tip3b", "görselli + çıkarım", "kart", f"gorseller/{T}_14.svg", "a",
           "Çözümlerin etkisi önceki ve sonraki durum karşılaştırılarak değerlendirilir.", "Toplanan çöp iki haftada da 2000 kg'dır; ama geri dönüşüme giden atık 100 kg'dan 600 kg'a çıkmıştır. Cevap A.",
           {"B": "Toplanan çöp iki haftada da 2000 kg'dır.", "C": "Önceden de 100 kg gönderilmiştir.", "D": "İki haftada da 2000 kg çöp toplanmıştır."}, cizim=cz("karşılaştırma", "Önce-sonra", "kod (svg)")))

anahtar(S, "ADBCDACBCADBDA")
yaz_set(KAZ, T, BAS + "Test 05", OC, S, G)
