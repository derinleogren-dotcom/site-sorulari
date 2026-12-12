import json,sys
OC="SB.5.1.1 Dâhil olduğu gruplar ve bu gruplardaki rolleri arasındaki ilişkileri çözümleyebilme"
def q(no,bil,uy,zor,kt,kok,sec,cev,ilke,veri,sonuc,cel,**kw):
    d={"no":no,"ogrenme_ciktisi":OC,"surec_bileseni":bil,"beceri":"KB2.4 çözümleme","zorluk":zor,"uyaran":uy,"uyaranlar":[],
       "baglam":kw.pop("baglam",True),"kok_tipi":kt,"kok":kok,"secenekler":sec,"cevap":cev,"ilke":ilke,"veri":veri,"sonuc":sonuc,"celdiriciler":cel,"surum":1}
    d.update(kw)
    if no in (6,8,12): d["surum"]=2
    return d
S=[]
S.append(q(1,"a","metin","kolay","olumsuz",
 "Elif sabahları annesine kahvaltı hazırlamada yardım eder, küçük kardeşini servise bindirir. Okulda bu hafta sınıfının nöbetçi öğrencisidir. Öğleden sonra okulun satranç kulübünde turnuvaya hazırlanır. Hafta sonları mahallesindeki gönüllü grubuyla parktaki fidanları sular.\n\nBuna göre aşağıdakilerden hangisi Elif'in dâhil olduğu gruplardan biri <u>değildir</u>?",
 ["Aile","Sınıf","Satranç kulübü","Spor takımı"],"D",
 "Kişinin dâhil olduğu gruplar, metinde içinde yer aldığı ve görev üstlendiği topluluklardır.",
 "Metinde aile (anne, kardeş), sınıf (nöbetçi öğrenci), satranç kulübü ve gönüllü grubu geçer.",
 "Spor takımından söz edilmez; cevap D.",
 {"A":"Annesine yardım etmesi ve kardeşi aile grubunu gösterir.","B":"Nöbetçi öğrenci olması sınıf grubunu gösterir.","C":"Turnuvaya hazırlandığı satranç kulübü metinde geçer."}))
S.append(q(2,"a","şema","kolay","olumlu",
 "Kerem'in dâhil olduğu gruplar ve bu gruplardaki rolleri şemada gösterilmiştir.\n\nŞemaya göre aşağıdaki grup–rol eşleştirmelerinden hangisi doğrudur?",
 ["Aile – Sınıf başkanı","Basketbol takımı – Kaptan","Okul korosu – Ağabey","5/B sınıfı – Solist"],"B",
 "Rol, kişinin bir grupta üstlendiği görevdir; her rol kendi grubuyla eşleşir.",
 "Şemada Aile → ağabey, 5/B sınıfı → sınıf başkanı, Basketbol takımı → kaptan, Okul korosu → solist eşleşir.",
 "Doğru eşleştirme Basketbol takımı – Kaptan; cevap B.",
 {"A":"Sınıf başkanlığı 5/B sınıfındaki roldür.","C":"Ağabeylik aile içindeki roldür.","D":"Solistlik korodaki roldür."},
 gorsel="gorseller/2.svg",
 cizim={"tur":"zihin haritası","tarif":"Ortada 'Kerem' yazan daire; dört dal: Aile → ağabey, 5/B sınıfı → sınıf başkanı, Basketbol takımı → kaptan, Okul korosu → solist","etiketler":["Kerem","Aile","ağabey","5/B sınıfı","sınıf başkanı","Basketbol takımı","kaptan","Okul korosu","solist"],"sizdirma":"yok"}))
S.append(q(3,"a","tablo","kolay","olumlu",
 "Bir sosyal bilgiler dersinde tahtaya altı kart asılmıştır.\n\nKartlardan hangileri bir grubun adıdır?",
 ["1, 3 ve 6","2, 4 ve 5","1, 2 ve 4","3, 5 ve 6"],"B",
 "Grup, ortak amaç için bir araya gelen insanlardır; rol ise kişinin grupta üstlendiği görevdir.",
 "Torun, kaleci ve nöbetçi öğrenci rol; izci grubu, aile ve okul meclisi gruptur.",
 "Grup adları 2, 4 ve 5 numaralı kartlardadır; cevap B.",
 {"A":"1, 3 ve 6 rollerdir.","C":"1 numaralı kart (torun) roldür.","D":"3 ve 6 numaralı kartlar roldür."},
 baglam=False,tablo={"baslik":["Kart","İfade"],"satirlar":[["1","Torun"],["2","İzci grubu"],["3","Kaleci"],["4","Aile"],["5","Okul meclisi"],["6","Nöbetçi öğrenci"]]}))
S.append(q(4,"a","resim","kolay","olumlu",
 "Görselde dört öğrencinin yaka kartları verilmiştir.\n\nBu kartlardan hangisi bir sivil toplum kuruluşunda (STK) üstlenilen bir rolü gösterir?",
 ["1","2","3","4"],"C",
 "STK; devletten bağımsız, gönüllülerin kurduğu dernek ve vakıflardır.",
 "1 okul kütüphanesi, 2 mahalle futbol takımı, 3 Yeşil Doğa Derneği, 4 okul korosu kartıdır.",
 "Dernek bir STK'dir; gönüllülük rolü 3 numaralı karttadır. Cevap C.",
 {"A":"Okul kütüphanesi okulun bir parçasıdır, STK değildir.","B":"Mahalle futbol takımı bir arkadaş/spor grubudur.","D":"Okul korosu okul grubudur."},
 gorsel="gorseller/4.svg",
 cizim={"tur":"yaka kartları","tarif":"Dört yaka kartı yan yana: 1 Kütüphane Görevlisi – Okul Kütüphanesi (kitap simgesi); 2 Takım Kaptanı – Mahalle Futbol Takımı (top); 3 Gönüllü – Yeşil Doğa Derneği (fidan); 4 Koro Üyesi – Okul Korosu (nota)","sizdirma":"yok"}))
S.append(q(5,"b","metin","orta","olumlu",
 "Zeynep, yapılan seçimle 5/A sınıfının başkanı olmuştur.\n\nAşağıdakilerden hangisi Zeynep'in bu rolü nedeniyle üstlendiği bir sorumluluktur?",
 ["Akşamları ailesiyle sofrayı kurmak","Futbol takımının antrenmanlarına katılmak","Kardeşine ödevlerinde yardım etmek","Sınıf arkadaşlarının önerilerini öğretmene iletmek"],"D",
 "Her rol, bulunduğu gruba özgü sorumluluklar getirir.",
 "Sınıf başkanlığı sınıf grubundaki bir roldür.",
 "Sınıfın önerilerini öğretmene iletmek bu rolün sorumluluğudur; cevap D.",
 {"A":"Aile grubundaki bir sorumluluktur.","B":"Spor takımındaki bir sorumluluktur.","C":"Aile içindeki abla rolüne aittir."}))
S.append(q(6,"b","tablo","orta","olumlu",
 "Tabloda bazı roller, bu rollerin ait olduğu gruplar ve getirdiği sorumluluklar verilmiştir.\n\nTablonun hangi satırında yazılan sorumluluk, rol ve grupla uyumsuzdur?",
 ["1","2","3","4"],"C",
 "Sorumluluk, rolün ait olduğu grubun işleyişine katkı sağlar.",
 "Kaleci kaleyi korur; nöbetçi sınıf düzenini sağlar; gönüllü barınaktaki hayvanlara bakar. Torunun okul meclisinde sınıfı temsil etmesi aile grubuna ait değildir.",
 "Uyumsuzluk 3. satırdadır; cevap C.",
 {"A":"Kaleci ile kaleyi korumak uyumludur.","B":"Nöbetçi öğrenci ile sınıf düzeni uyumludur.","D":"Gönüllü ile barınak bakımı uyumludur."},
 tablo={"baslik":["Satır","Rol","Grup","Sorumluluk"],"satirlar":[["1","Kaleci","Futbol takımı","Kaleyi korumak"],["2","Nöbetçi öğrenci","Sınıf","Teneffüste sınıfın düzenini sağlamak"],["3","Torun","Aile","Okul meclisinde sınıfını temsil etmek"],["4","Gönüllü","Hayvan koruma derneği","Barınaktaki hayvanların bakımına yardım etmek"]]}))
S.append(q(7,"b","metin","orta","öncüllü",
 "Ali evde ağabey, okulda nöbetçi öğrenci, mahallesindeki futbol takımında ise kalecidir.\n\nBu bilgilere göre,\nI. Bir kişi aynı anda birden fazla grupta yer alabilir.\nII. Bir kişinin farklı gruplardaki rolleri birbirinden farklı olabilir.\nIII. Kişi dâhil olduğu her grupta aynı sorumlulukları üstlenir.\n\nyargılarından hangilerine ulaşılabilir?",
 ["Yalnız I","I ve II","I ve III","II ve III"],"B",
 "Kişi birden çok grupta yer alır ve her grupta farklı rol ile sorumluluk üstlenir.",
 "Ali üç grupta (aile, okul, takım) üç farklı rol üstlenir.",
 "I ve II doğru; III yanlıştır çünkü ağabeylik ile kalecilik farklı sorumluluklar getirir. Cevap B.",
 {"A":"II de bilgilerden çıkar.","C":"III'te roller aynı sorumluluğu getirmez.","D":"III yanlış; I eksik."}))
S.append(q(8,"b","şema","orta","olumlu",
 "Zaman şeridinde Defne'nin hayatındaki bazı olaylar ve bu olaylarla üstlendiği roller gösterilmiştir.\n\nBuna göre Defne ile ilgili aşağıdakilerden hangisi söylenebilir?",
 ["2024'ten itibaren ailesinde yeni bir rol üstlenmiştir.","Ortaokula başlamadan önce okul gazetesi kulübündeydi.","Ortaokula başlayınca ailesindeki abla rolü sona ermiştir.","İlkokul yıllarında muhabirlik yapmıştır."],"A",
 "Kişinin grupları ve rolleri zamanla değişebilir; yeni rol eskilerini ortadan kaldırmaz.",
 "2022 ilkokul (öğrenci), 2024 kardeşi doğdu (abla), Eylül 2026 ortaokul (5/C öğrencisi), Ekim 2026 okul gazetesi kulübü (muhabir).",
 "2024'te abla olmuştur; cevap A.",
 {"B":"Kulübe Ekim 2026'da, ortaokula başladıktan sonra katılmıştır.","C":"Ablalık rolü sürmektedir; şeritte sona erdiğine dair bilgi yoktur.","D":"Muhabirlik 2026'da, ortaokulda başlamıştır."},
 gorsel="gorseller/8.svg",
 cizim={"tur":"zaman şeridi","tarif":"Dikey ok üzerinde dört nokta: 2022 İlkokula başladı → öğrenci; 2024 Kardeşi doğdu → abla; Eylül 2026 Ortaokula başladı → 5/C öğrencisi; Ekim 2026 Okul gazetesi kulübüne girdi → muhabir","sizdirma":"yok"}))
S.append(q(9,"b","belge","orta","olumsuz",
 "Bir sınıfın panosunda aşağıdaki çizelge asılıdır.\n\nÇizelgeye göre aşağıdakilerden hangisi <u>yanlıştır</u>?",
 ["Arda'nın görevi atık kutularını boşaltmaktır.","Ece'nin görevi sınıf ile öğretmen arasındaki iletişimi kolaylaştırır.","Can ve Mina aynı rolü paylaşmaktadır.","Selin'in rolü sınıfın temizliğine katkı sağlar."],"A",
 "Her rolün görevi çizelgede yazılıdır; sorumluluk role göre belirlenir.",
 "Arda kütüphane sorumlusudur, kitapların kaydını tutar. Atık kutularını Selin boşaltır.",
 "A yanlıştır; cevap A.",
 {"B":"Ece önerileri öğretmene iletir; doğrudur.","C":"İkisi de nöbetçi öğrencidir; doğrudur.","D":"Atık kutularını boşaltmak temizliğe katkıdır; doğrudur."},
 belge={"tur":"ilan","baslik":"5/B SINIFI HAFTALIK GÖREV ÇİZELGESİ","satirlar":["Sınıf başkanı (Ece): Sınıfın istek ve önerilerini öğretmene iletir.","Nöbetçi öğrenciler (Can, Mina): Teneffüste pencereleri açar, tahtayı siler.","Kütüphane sorumlusu (Arda): Sınıf kitaplığındaki kitapların kaydını tutar.","Geri dönüşüm sorumlusu (Selin): Atık kutularını haftada bir boşaltır."]}))
S.append(q(10,"b","metin","zor","olumlu",
 "Okul futbol takımının kaptanı Emir, cuma günü sınıfın nöbetçi öğrencisidir. Aynı gün öğle arasında takımın antrenmanı vardır. Emir önce nöbet görevlerini tamamlar. Antrenmana biraz geç kalacağını da önceden antrenörüne bildirir.\n\nEmir'in bu davranışı aşağıdakilerden hangisini en iyi şekilde gösterir?",
 ["Takımdaki rolünü sınıftaki rolünden daha önemli gördüğünü","Bir kişinin aynı anda yalnızca bir grupta yer alabileceğini","Nöbet görevini başkasına bırakmak istediğini","Farklı gruplardaki rollerinin sorumluluklarını dengeli biçimde yerine getirdiğini"],"D",
 "Birden çok grupta yer alan kişi, rollerinin sorumluluklarını planlayarak birlikte yürütür.",
 "Emir nöbeti aksatmaz, takımına da haber vererek antrenmana katılır.",
 "İki rolün sorumluluğunu da yerine getirmiştir; cevap D.",
 {"A":"Önce nöbeti tamamlamıştır; takımı öne almamıştır.","B":"Emir iki grupta birden yer almaktadır.","C":"Nöbeti kendisi tamamlamıştır."}))
S.append(q(11,"a","grafik","zor","olumlu",
 "Grafikte 24 öğrencinin bulunduğu 5/A sınıfında, okul gruplarına üye olan öğrenci sayıları verilmiştir.\n\nBuna göre aşağıdakilerden hangisine kesin olarak ulaşılabilir?",
 ["Her öğrenci yalnızca bir gruba üyedir.","Spor kulübündeki öğrenciler koroya üye değildir.","Bazı öğrenciler birden fazla gruba üyedir.","Gönüllü grubundaki öğrencilerin hepsi izcidir."],"C",
 "Grup üyeliklerinin toplamı sınıf mevcudunu aşıyorsa bazı öğrenciler birden fazla gruptadır.",
 "Üyelikler: 12 + 6 + 8 + 4 = 30; sınıf mevcudu 24.",
 "30 > 24 olduğundan en az 6 üyelik ikinci bir gruba aittir; cevap C.",
 {"A":"Toplam 30, mevcut 24; herkes tek grupta olamaz.","B":"Grafik kimin hangi iki grupta olduğunu göstermez.","D":"Grafikten bu ilişki çıkarılamaz."},
 gorsel="gorseller/11.svg",
 cizim={"tur":"sütun grafiği","tarif":"Başlık: 5/A sınıfında gruplara üye öğrenci sayısı. Sütunlar: Spor kulübü 12, Okul korosu 8, İzci grubu 6, Gönüllü grubu 4. Dikey eksen: öğrenci sayısı 0–14.","veri":{"Spor kulübü":12,"Okul korosu":8,"İzci grubu":6,"Gönüllü grubu":4},"sizdirma":"yok"}))
S.append(q(12,"b","metin","zor","olumlu",
 "Bir rol, kişiye hem hak hem sorumluluk kazandırır. Hak, rolün kişiye tanıdığı imkândır. Sorumluluk ise kişinin rolü gereği yapmak zorunda olduğu görevdir. Can, sınıf başkanı seçilmiştir.\n\nBuna göre aşağıdakilerden hangisi Can'ın sınıf başkanı olarak sahip olduğu bir <b>hak</b>tır?",
 ["Sınıf başkanları toplantısında söz alıp oy verebilmek","Arkadaşlarının önerilerini öğretmene iletmek","Ders başında öğretmene sınıf mevcudunu bildirmek","Sınıfın düzeni için arkadaşlarını uyarmak"],"A",
 "Hak, rolün kişiye sağladığı imkândır; sorumluluk ise rol gereği yapılması gereken görevdir.",
 "B, C ve D Can'ın başkan olarak yapması gereken görevlerdir.",
 "Toplantıya katılıp oy kullanmak başkanlık rolünün sağladığı haktır; cevap A.",
 {"B":"İletmek bir görevdir (sorumluluk).","C":"Mevcudu bildirmek bir görevdir.","D":"Düzen için uyarmak bir görevdir."}))
test={"kademe":"ortaokul","ders":"Sosyal Bilgiler","ders_kod":"sosyal","sinif":5,"program":"maarif",
 "baslik":"Sosyal Bilgiler 5 · SB.5.1.1 Gruplar ve Roller · Kazanım Testi","sinav_profili":"okul","sorular":S}
json.dump(test,open(sys.argv[1],'w'),ensure_ascii=False,indent=1)
