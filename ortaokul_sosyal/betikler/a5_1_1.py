import json,sys
OC="SB.5.1.1 Dâhil olduğu gruplar ve bu gruplardaki rolleri arasındaki ilişkileri çözümleyebilme"
def a(no,bil,uy,zor,kok,parts,ilke,sonuc,**kw):
    d={"no":no,"tur":"açık uçlu","ogrenme_ciktisi":OC,"surec_bileseni":bil,"beceri":"KB2.4 çözümleme","zorluk":zor,"uyaran":uy,"uyaranlar":[],
       "baglam":True,"kok_tipi":"olumlu","kok":kok,"parts":parts,"puan":sum(p["puan"] for p in parts),"ilke":ilke,"veri":"","sonuc":sonuc,"surum":1}
    d.update(kw)
    if no in (3,4): d["surum"]=2
    return d
P=lambda l,k,b,p:{"label":l,"kok":k,"beklenen":b,"puan":p}
S=[]
S.append(a(1,"a","metin","kolay",
 "Yusuf sabahları dedesinin ilaçlarını hazırlamasına yardım eder. Okulda sınıfının kütüphane sorumlusudur. Hafta sonu mahallesindeki basketbol takımında oyun kurucu olarak oynar. Ayda bir kez de bir derneğin fidan dikme etkinliğine gönüllü olarak katılır.\n\nMetne göre aşağıdaki soruları cevaplayınız.",
 [P("a","Yusuf'un dâhil olduğu gruplardan üç örnek yazınız.","Aile, sınıf/okul, basketbol takımı, dernek (gönüllü grubu); herhangi üçü.",9),
  P("b","Yazdığınız gruplardan ikisinde Yusuf'un rolünü yazınız.","Ailede torun; sınıfta kütüphane sorumlusu; takımda oyun kurucu; dernekte gönüllü (grubu ile doğru eşleşen herhangi ikisi).",8),
  P("c","Yusuf'un rollerinden birinin ona yüklediği bir sorumluluğu yazınız.","Örnek: kütüphane sorumlusu olarak kitapların kaydını tutmak; torun olarak dedesine yardım etmek; oyun kurucu olarak antrenmanlara katılmak. Rolüyle uyumlu her cevap kabul edilir.",8)],
 "Grup, rol ve sorumluluk metinden ayrıştırılır.","Gruplar metinde açıkça geçer; rol her grubun içinde verilmiştir."))
S.append(a(2,"b","tablo","orta",
 "Tabloda bazı gruplar ve bu gruplardaki roller verilmiştir. Boş bırakılan hücreleri doldurunuz.",
 [P("a","1. satırdaki boş hücreye bu rolün bir sorumluluğunu yazınız.","Sınıfın istek ve önerilerini öğretmene iletmek, sınıfı temsil etmek, sınıf düzenine yardım etmek vb.",8),
  P("b","2. satırdaki boş hücreye uygun bir grup adı yazınız.","Futbol/hentbol takımı gibi kalecinin bulunduğu bir spor takımı.",8),
  P("c","3. satırdaki boş hücreye gönüllü rolünün bir sorumluluğunu yazınız.","Barınaktaki hayvanlara mama ve su vermek, temizliğe yardım etmek vb.",9)],
 "Grup, rol ve sorumluluk arasındaki ilişki tablo üzerinden kurulur.","Her satırda rol grubuna, sorumluluk rolüne uygun olmalıdır.",
 tablo={"baslik":["Satır","Grup","Rol","Sorumluluk"],"satirlar":[["1","Sınıf","Sınıf başkanı","……………"],["2","……………","Kaleci","Takımın kalesini korumak"],["3","Hayvan koruma derneği","Gönüllü","……………"]]}))
S.append(a(3,"a, b","şema","orta",
 "Şemada bu yıl ortaokula başlayan Ayşe'nin ilkokuldaki ve ortaokuldaki grupları ile rolleri verilmiştir.\n\nŞemaya göre aşağıdaki soruları cevaplayınız.",
 [P("a","Ayşe'nin ortaokula başlayınca dâhil olduğu yeni gruplardan iki örnek yazınız.","Yeni sınıfı (ortaokul sınıfı) ve satranç kulübü.",8),
  P("b","Ayşe'nin ortaokulda üstlendiği yeni rolleri yazınız.","Sınıf temsilcisi ve kulüp (satranç kulübü) üyesi.",7),
  P("c","Ayşe örneğinden yola çıkarak gruplar ile roller arasındaki ilişkiye dair bir çıkarım yazınız.","Kişi yeni bir gruba katıldığında yeni roller üstlenir; gruplar değiştikçe roller de değişebilir.",10)],
 "Yeni gruba katılan kişi yeni rol ve sorumluluklar üstlenir.","Ortaokul yeni sınıf ve kulüp grubunu, sınıf temsilciliği yeni rolü getirir.",
 gorsel="gorseller/3.svg",cizim={"tur":"önce–sonra şeması","tarif":"Solda İlkokulda (4. sınıf): Grup 4/A sınıfı, Rol nöbetçi öğrenci; ok; sağda Ortaokulda (5. sınıf): Gruplar 5/C sınıfı, satranç kulübü; Roller sınıf temsilcisi, kulüp üyesi","sizdirma":"yok"}))
S.append(a(4,"b","metin","zor",
 "Okul korosunun solisti Melis, cumartesi günü koronun konserine katılacaktır. Aynı gün ailesi, en büyük çocukları olan Melis'ten kuzeninin doğum günü hazırlığına yardım etmesini istemektedir.\n\nBu duruma göre aşağıdaki soruları cevaplayınız.",
 [P("a","Melis'in bu durumda yer aldığı iki grubu ve bu gruplardaki rollerini yazınız.","Okul korosu – solist; aile – ailenin en büyük çocuğu (abla / evlat da kabul edilir).",8),
  P("b","Melis'in iki rolünün sorumluluklarını birlikte yerine getirebilmesi için bir öneri yazınız.","Örnek: Konser saatini ailesine bildirip hazırlığa konserden önce ya da sonra yardım etmek; görevleri planlamak.",9),
  P("c","Melis'in koro konserine katılmaması koro grubunu nasıl etkileyebilir? Açıklayınız.","Solist olmadığı için konser aksayabilir, grup arkadaşları zor durumda kalabilir; rolün sorumluluğu yerine getirilmezse grup olumsuz etkilenir.",8)],
 "Farklı gruplardaki roller aynı anda sorumluluk getirebilir; planlama gerekir.","Rolün sorumluluğu yerine getirilmezse grup etkilenir."))
d={"kademe":"ortaokul","ders":"Sosyal Bilgiler","ders_kod":"sosyal","sinif":5,"program":"maarif",
 "baslik":"Sosyal Bilgiler 5 · SB.5.1.1 Gruplar ve Roller · Yazılıya Hazırlık (Açık Uçlu)","sinav_profili":"ortak sınav","sorular":S}
json.dump(d,open(sys.argv[1],'w'),ensure_ascii=False,indent=1)
