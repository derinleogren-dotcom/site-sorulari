# v3 (10.12.2026, Mert kuralları): %60+ görselli, uzun kök (Maarif), zorluk 4/4/4, kalıplar: görselli, öncüllü, bağlam, grafikli, uzun şıklı (G12), tablolu. Görseller Gemini.
import json,sys,os
dst,kuyruk=sys.argv[1],sys.argv[2]
OC="SB.5.1.1 Dâhil olduğu gruplar ve bu gruplardaki rolleri arasındaki ilişkileri çözümleyebilme"
def q(no,bil,uy,zor,kt,kalip,kok,sec,cev,ilke,veri,sonuc,cel,gem=None,**kw):
    d={"no":no,"ogrenme_ciktisi":OC,"surec_bileseni":bil,"beceri":"KB2.4 çözümleme","zorluk":zor,"uyaran":uy,"uyaranlar":[],
       "baglam":True,"kok_tipi":kt,"kalip":kalip,"kok":kok,"secenekler":sec,"cevap":cev,"ilke":ilke,"veri":veri,"sonuc":sonuc,"celdiriciler":cel,"surum":3}
    if gem:
        kod,tur,tarif=gem
        d["cizim"]={"tur":tur,"tarif":tarif,"kaynak":"Gemini","istem":f"gemini_kuyruk/sosyal/{kod}.txt","sizdirma":"yok"}
        if os.path.exists(os.path.join(kuyruk,kod+".png")): d["gorsel"]=f"gorseller/{kod}.png"
    d.update(kw); return d
S=[]
S.append(q(1,"a","resim","kolay","olumsuz","görselli",
 "Elif, sosyal bilgiler dersinde \"Bir Günüm\" başlıklı bir çizgi roman hazırlamıştır. Çizgi romanın dört karesinde sabahtan hafta sonuna kadar yer aldığı ortamları ve bu ortamlarda yaptıklarını göstermiştir. Öğretmeni, Elif'ten çizgi romandaki gruplarını sınıfa tanıtmasını istemiştir.\n\nGörsele göre aşağıdakilerden hangisi Elif'in dâhil olduğu gruplardan biri <u>değildir</u>?",
 ["Aile","Sınıf","Satranç kulübü","Spor takımı"],"D",
 "Kişinin dâhil olduğu gruplar, içinde yer aldığı ve görev üstlendiği topluluklardır.",
 "Karelerde aile (anne, kardeş), sınıf (nöbetçi), satranç kulübü ve gönüllü grubu görülür.",
 "Hiçbir karede spor takımı yoktur; cevap D.",
 {"A":"İlk karede ailesine yardım eder.","B":"İkinci karede sınıfının nöbetçisidir.","C":"Üçüncü karede satranç kulübündedir."},
 gem=("SB.5.1.1_T01","dört kareli çizgi roman","Sabah: evde annesine yardım, kardeşini servise bindirir. Okulda: nöbetçi kolluğuyla pencere açar. Öğleden sonra: Satranç Kulübü. Hafta sonu: gönüllü yeleğiyle parkta fidan sular. Spor takımı yok.")))
S.append(q(2,"a","şema","kolay","olumlu","görselli",
 "Kerem, öğretmeninin isteği üzerine dâhil olduğu grupları ve bu gruplardaki rollerini gösteren bir zihin haritası hazırlamıştır. Haritanın ortasına kendi adını yazmış, her dala bir grubunu ve o gruptaki rolünü yerleştirmiştir. Kerem, haritasını sınıf panosuna asmadan önce arkadaşlarından kontrol etmelerini istemiştir.\n\nZihin haritasına göre aşağıdaki grup–rol eşleştirmelerinden hangisi doğrudur?",
 ["Aile – Sınıf başkanı","Basketbol takımı – Kaptan","Okul korosu – Ağabey","5/B sınıfı – Solist"],"B",
 "Rol, kişinin bir grupta üstlendiği görevdir; her rol kendi grubuyla eşleşir.",
 "Haritada Aile → ağabey, 5/B sınıfı → sınıf başkanı, Basketbol takımı → kaptan, Okul korosu → solist.",
 "Doğru eşleştirme Basketbol takımı – Kaptan; cevap B.",
 {"A":"Sınıf başkanlığı 5/B sınıfındaki roldür.","C":"Ağabeylik aile içindeki roldür.","D":"Solistlik korodaki roldür."},
 gem=("SB.5.1.1_T02","zihin haritası","Ortada Kerem; dört dal: Aile → ağabey, 5/B sınıfı → sınıf başkanı, Basketbol takımı → kaptan, Okul korosu → solist.")))
S.append(q(3,"a","resim","kolay","olumlu","görselli",
 "Öğretmen, grup ve rol kavramlarını tekrar etmek için tahtaya numaralı altı kart asmıştır. Öğrencilerden kartları iki kümeye ayırmalarını istemiştir. Birinci kümeye bir grubun adını taşıyan kartlar, ikinci kümeye ise bir grupta üstlenilen rolü gösteren kartlar konulacaktır.\n\nBuna göre birinci kümeye konulması gereken kartlar hangileridir?",
 ["1, 3 ve 6","2, 4 ve 5","1, 2 ve 4","3, 5 ve 6"],"B",
 "Grup, ortak amaç için bir araya gelen insanlardır; rol ise kişinin grupta üstlendiği görevdir.",
 "Torun, kaleci ve nöbetçi öğrenci rol; izci grubu, aile ve okul meclisi gruptur.",
 "Grup adları 2, 4 ve 5 numaralı kartlardadır; cevap B.",
 {"A":"1, 3 ve 6 rol kartlarıdır.","C":"1 numaralı kart (torun) roldür.","D":"3 ve 6 numaralı kartlar roldür."},
 gem=("SB.5.1.1_T03","tahta ve kartlar","Tahtada iki sıra kart: 1 Torun, 2 İzci grubu, 3 Kaleci / 4 Aile, 5 Okul meclisi, 6 Nöbetçi öğrenci.")))
S.append(q(4,"a","resim","orta","olumlu","görselli",
 "Okulda düzenlenen \"Rollerimiz\" sergisinde dört öğrenci, okul içinde ve dışında üstlendikleri görevleri gösteren yaka kartları takmıştır. Kartlarda her öğrencinin rolü ve bu rolü üstlendiği grubun adı yazmaktadır. Öğretmen, kartlardan yalnızca birinin bir sivil toplum kuruluşunda (STK) üstlenilen bir role ait olduğunu söylemiştir.\n\nBu kart hangisidir?",
 ["1","2","3","4"],"C",
 "STK; devletten bağımsız, gönüllülerin kurduğu dernek ve vakıflardır.",
 "1 okul kütüphanesi, 2 mahalle futbol takımı, 3 Yeşil Doğa Derneği, 4 okul korosu kartıdır.",
 "Dernek bir STK'dir; gönüllülük rolü 3 numaralı karttadır. Cevap C.",
 {"A":"Okul kütüphanesi okulun bir parçasıdır.","B":"Mahalle futbol takımı bir spor/arkadaş grubudur.","D":"Okul korosu okul grubudur."},
 gem=("SB.5.1.1_T04","yaka kartları","1 Kütüphane Görevlisi – Okul Kütüphanesi; 2 Takım Kaptanı – Mahalle Futbol Takımı; 3 Gönüllü – Yeşil Doğa Derneği; 4 Koro Üyesi – Okul Korosu.")))
S.append(q(5,"b","metin","orta","olumlu","uzun şıklı (G12)",
 "Zeynep, yapılan seçimle 5/A sınıfının başkanı olmuştur. Zeynep aynı zamanda ailesinin en büyük çocuğudur ve okul korosunda şarkı söylemektedir. Öğretmeni, seçimden sonra Zeynep'e yeni rolünün sınıfa karşı bazı sorumluluklar getirdiğini hatırlatmıştır.\n\nZeynep'in sınıf başkanı olarak üstlendiği sorumluluk ve bu sorumluluğun nedeni aşağıdakilerin hangisinde doğru verilmiştir?",
 ["Sınıfın önerilerini öğretmene iletmek; çünkü sınıf başkanı sınıfını öğretmen karşısında temsil eder.",
  "Sınıfın önerilerini öğretmene iletmek; çünkü bu görevi sınıfta en yüksek notu alan öğrenci üstlenir.",
  "Teneffüste tahtayı silmek; çünkü sınıfın düzenini sağlamak bütün öğrencilerin ortak görevidir.",
  "Ailesinin alışverişine yardım etmek; çünkü seçimle gelen roller aileye karşı da görev getirir."],"A",
 "Her rol, bulunduğu gruba özgü sorumluluk getirir; sorumluluğun nedeni rolün grup içindeki işlevidir.",
 "Sınıf başkanı seçimle belirlenir ve sınıfı temsil eder.",
 "Doğru sorumluluk ve doğru neden A'dadır.",
 {"B":"Sorumluluk doğru ama gerekçe yanlış: başkan not ile değil seçimle belirlenir.","C":"Tahtayı silmek nöbetçinin görevidir; gerekçe doğru görünse de sonuç yanlıştır.","D":"Hem sonuç hem gerekçe yanlıştır; aile rolü sınıf seçimiyle gelmez."}))
S.append(q(6,"b","tablo","orta","olumlu","tablolu",
 "Sosyal bilgiler öğretmeni, öğrencilerinden yakın çevrelerindeki rolleri inceleyerek bir tablo hazırlamalarını istemiştir. Eda'nın hazırladığı tabloda her satırda bir rol, bu rolün ait olduğu grup ve rolün getirdiği bir sorumluluk yer almaktadır. Öğretmen, tabloyu incelediğinde bir satırda yazılan sorumluluğun o rol ve grupla uyuşmadığını fark etmiştir.\n\nÖğretmenin fark ettiği hata tablonun hangi satırındadır?",
 ["1","2","3","4"],"C",
 "Sorumluluk, rolün ait olduğu grubun işleyişine katkı sağlar.",
 "Kaleci kaleyi korur; nöbetçi sınıf düzenini sağlar; gönüllü barınaktaki hayvanlara bakar. Okul meclisinde sınıfı temsil etmek torunluk rolüne ve aile grubuna ait değildir.",
 "Hata 3. satırdadır; cevap C.",
 {"A":"Kaleci ile kaleyi korumak uyumludur.","B":"Nöbetçi öğrenci ile sınıf düzeni uyumludur.","D":"Gönüllü ile barınak bakımı uyumludur."},
 tablo={"baslik":["Satır","Rol","Grup","Sorumluluk"],"satirlar":[["1","Kaleci","Futbol takımı","Kaleyi korumak"],["2","Nöbetçi öğrenci","Sınıf","Teneffüste sınıfın düzenini sağlamak"],["3","Torun","Aile","Okul meclisinde sınıfını temsil etmek"],["4","Gönüllü","Hayvan koruma derneği","Barınaktaki hayvanların bakımına yardım etmek"]]}))
S.append(q(7,"b","resim","orta","öncüllü","öncüllü + görselli",
 "Görselde Ali'nin bir hafta içinde farklı ortamlarda yaptıkları gösterilmiştir. Ali evde kardeşinin ödevine yardım etmekte, okulda nöbetçi olduğu gün tahtayı silmekte, hafta sonu ise mahallesindeki futbol takımında kaleye geçmektedir.\n\nBuna göre,\nI. Bir kişi aynı anda birden fazla grupta yer alabilir.\nII. Bir kişinin farklı gruplardaki rolleri birbirinden farklı olabilir.\nIII. Kişi dâhil olduğu her grupta aynı sorumlulukları üstlenir.\n\nyargılarından hangilerine ulaşılabilir?",
 ["Yalnız I","I ve II","I ve III","II ve III"],"B",
 "Kişi birden çok grupta yer alır ve her grupta farklı rol ile sorumluluk üstlenir.",
 "Ali aile, okul ve takımda ağabey, nöbetçi ve kaleci rollerini üstlenir.",
 "I ve II doğru; III yanlıştır, çünkü rollerin sorumlulukları farklıdır. Cevap B.",
 {"A":"II de görselden çıkar.","C":"III'te roller aynı sorumluluğu getirmez.","D":"III yanlış; I eksik."},
 gem=("SB.5.1.1_T07","üç kareli resim","Evde: ağabey (kardeşine ödevde yardım); Okulda: nöbetçi öğrenci (tahtayı siler); Mahallede: kaleci.")))
S.append(q(8,"a, b","şema","zor","olumlu","görselli",
 "Defne, ilkokuldan ortaokula geçişini anlatan bir zaman şeridi hazırlamıştır. Şeritte hayatındaki önemli olayları ve bu olaylarla birlikte üstlendiği rolleri göstermiştir. Defne şeridi sınıfta sunarken \"Büyüdükçe hayatıma yeni gruplar ve yeni roller eklendi.\" demiştir.\n\nZaman şeridine göre Defne ile ilgili aşağıdakilerden hangisi kesin olarak söylenebilir?",
 ["Kardeşi doğunca okuldaki öğrencilik rolü sona ermiştir.","Ortaokula başladığı için ailesindeki abla rolünü bırakmıştır.","Muhabirlik rolü, kulübe girmeden önce başlamıştır.","Ekim 2026'da hem ailesinde hem okulunda birer rolü vardır."],"D",
 "Kişinin grupları ve rolleri zamanla değişebilir; yeni rol eskilerini ortadan kaldırmaz.",
 "2022 ilkokul (öğrenci), 2024 kardeşi doğdu (abla), Eylül 2026 ortaokul (5/C öğrencisi), Ekim 2026 okul gazetesi kulübü (muhabir).",
 "Ekim 2026'da ailede abla, okulda 5/C öğrencisi ve muhabirdir; cevap D.",
 {"A":"Kardeşin doğması okuldaki rolü bitirmez; şeritte öğrencilik sürer.","B":"Yeni rol eski rolü ortadan kaldırmaz.","C":"Muhabirlik, kulübe girdiği Ekim 2026'da başlar."},
 gem=("SB.5.1.1_T08","zaman şeridi","Dikey ok: 2022 İlkokula başladı → öğrenci; 2024 Kardeşi doğdu → abla; Eylül 2026 Ortaokula başladı → 5/C öğrencisi; Ekim 2026 Okul gazetesi kulübüne girdi → muhabir.")))
S.append(q(9,"b","resim","kolay","olumsuz","görselli",
 "5/B sınıfında her hafta öğrencilere farklı görevler verilmekte ve bu görevler sınıf panosuna asılmaktadır. Böylece her öğrenci sırayla sınıfın düzenine katkı sağlamaktadır. Bu haftanın görev çizelgesi görselde verilmiştir.\n\nÇizelgeye göre aşağıdakilerden hangisi <u>yanlıştır</u>?",
 ["Arda'nın görevi atık kutularını boşaltmaktır.","Ece'nin görevi sınıf ile öğretmen arasındaki iletişimi kolaylaştırır.","Can ve Mina aynı rolü paylaşmaktadır.","Selin'in görevi sınıfın temizliğine katkı sağlar."],"A",
 "Her rolün görevi çizelgede yazılıdır; sorumluluk role göre belirlenir.",
 "Arda kütüphane sorumlusudur, kitapların kaydını tutar. Atık kutularını Selin boşaltır.",
 "A yanlıştır; cevap A.",
 {"B":"Ece önerileri öğretmene iletir; doğrudur.","C":"İkisi de nöbetçidir; doğrudur.","D":"Atık kutularını boşaltmak temizliğe katkıdır; doğrudur."},
 gem=("SB.5.1.1_T09","sınıf panosu","5/B SINIFI GÖREV ÇİZELGESİ: Ece sınıf başkanı (öneriler); Can, Mina nöbetçi (pencere, tahta); Arda kütüphane sorumlusu (kitap kaydı); Selin geri dönüşüm sorumlusu (atık kutuları).")))
B=("Can, 5/A sınıfının başkanı ve okul futbol takımının kaptanıdır. Cuma günü hem sınıfın nöbetçisidir hem de öğle arasında takımın antrenmanı vardır. "
   "Can önce nöbet görevlerini tamamlar, antrenmana geç kalacağını da antrenörüne önceden bildirir. Ertesi hafta okulun sınıf başkanları toplantısına katılır ve sınıfının önerdiği \"kitap köşesi\" fikrini oylamaya sunar.")
S.append(q(10,"b","metin","zor","olumlu","bağlam",
 B+"\n\nCan'ın cuma günkü davranışı aşağıdakilerden hangisini en iyi şekilde gösterir?",
 ["Takımdaki rolünü sınıftaki rolünden daha önemli gördüğünü","Bir kişinin aynı anda yalnızca bir grupta yer alabileceğini","Nöbet görevini başkasına bırakmak istediğini","Farklı gruplardaki rollerinin sorumluluklarını dengeli biçimde yerine getirdiğini"],"D",
 "Birden çok grupta yer alan kişi, rollerinin sorumluluklarını planlayarak birlikte yürütür.",
 "Can nöbeti aksatmaz, antrenörüne haber verip antrenmana katılır.",
 "İki rolün sorumluluğunu da yerine getirmiştir; cevap D.",
 {"A":"Önce nöbeti tamamlamıştır; takımı öne almamıştır.","B":"Can birden çok grupta yer almaktadır.","C":"Nöbeti kendisi tamamlamıştır."},
 baglam_seti={"ad":"Can'ın haftası","sorular":[10,12]}))
S.append(q(11,"a","grafik","zor","olumlu","grafikli",
 "Okulun rehberlik servisi, öğrencilerin okul gruplarına katılımını incelemek için 5/A sınıfında bir anket yapmıştır. Ankette her öğrenci üye olduğu bütün grupları işaretlemiştir. Sınıfta 24 öğrenci vardır ve anketin sonuçları grafikte gösterilmiştir.\n\nGrafiğe göre aşağıdakilerden hangisine kesin olarak ulaşılabilir?",
 ["Her öğrenci yalnızca bir gruba üyedir.","Spor kulübündeki öğrenciler koroya üye değildir.","Bazı öğrenciler birden fazla gruba üyedir.","Gönüllü grubundaki öğrencilerin hepsi izcidir."],"C",
 "Grup üyeliklerinin toplamı sınıf mevcudunu aşıyorsa bazı öğrenciler birden fazla gruptadır.",
 "Üyelikler 12 + 8 + 6 + 4 = 30; sınıf mevcudu 24.",
 "30 > 24 olduğundan en az 6 üyelik ikinci bir gruba aittir; cevap C.",
 {"A":"Toplam 30, mevcut 24; herkes tek grupta olamaz.","B":"Grafik kimin hangi iki grupta olduğunu göstermez.","D":"Grafikten bu ilişki çıkarılamaz."},
 gem=("SB.5.1.1_T11","sütun grafiği","Başlık: 5/A sınıfında gruplara üye öğrenci sayısı. Spor kulübü 12, Okul korosu 8, İzci grubu 6, Gönüllü grubu 4. Eksen 0–14.")))
S.append(q(12,"b","metin","zor","olumlu","bağlam",
 B+"\n\nHak, bir rolün kişiye tanıdığı imkândır. Buna göre metinde Can'ın sınıf başkanı olarak kullandığı hak aşağıdakilerden hangisidir?",
 ["Toplantıda sınıfının önerisini oylamaya sunmak","Nöbet görevlerini tamamlamak","Antrenöre geç kalacağını bildirmek","Takımın antrenmanına katılmak"],"A",
 "Hak, rolün kişiye sağladığı imkândır; sorumluluk ise rol gereği yapılması gereken görevdir.",
 "Sınıf başkanları toplantısında öneriyi oylamaya sunmak başkanlık rolünün tanıdığı imkândır.",
 "Cevap A.",
 {"B":"Nöbetçi rolünün sorumluluğudur.","C":"Takımdaki rolünün sorumluluğudur.","D":"Takımdaki rolüne aittir, başkanlıkla ilgili değildir."},
 baglam_seti={"ad":"Can'ın haftası","sorular":[10,12]}))
d={"kademe":"ortaokul","ders":"Sosyal Bilgiler","ders_kod":"sosyal","sinif":5,"program":"maarif",
 "baslik":"Sosyal Bilgiler 5 · SB.5.1.1 Gruplar ve Roller · Kazanım Testi","sinav_profili":"okul",
 "surum_notu":"v3: görselli 8/12 (%67); kolay 4 / orta 4 / zor 4; kalıplar: görselli, öncüllü, bağlam (10–12), grafikli, tablolu, uzun şıklı G12. Görseller Gemini.","sorular":S}
json.dump(d,open(dst,'w'),ensure_ascii=False,indent=1)
