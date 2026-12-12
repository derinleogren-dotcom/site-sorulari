import sys; sys.path.insert(0,"/mnt/project-files/ilkokul_etkinlik/turkce/_kaynak_hat2")
from h import *
E=[]
def T2(k,n): return T(2,k,n)
E.append(dict(sinif=2,kod="T.K.2.1",no="07",kazanim="Konuşmalarını yönetebilme",baslik="Konuşmaya Hazırlanıyorum",
sayfalar=[[
 G("Yusuf sınıfta konuşma yapacak. Nasıl hazırlandı? Her resmin altına ne yaptığını yaz.",T2("T.K.2.1",3),ikon="yaz",gyuk=40,cevap="Not aldı · Annesine prova yaptı · Sınıfta anlattı"),
 G("Kime nasıl seslenirsin? Her kişinin altına uygun hitabı yaz.",T2("T.K.2.1",4),ikon="konus",gyuk=36,cevap="Dede: Dedeciğim · Öğretmen: Öğretmenim · Arkadaş: adıyla (Kerem) · Doktor: Doktor Bey/Hanım"),
 G("Ayşe okulun ilk günü öğretmenine kendini tanıtıyor. Balona ne yazar? Yaz.",T2("T.K.2.1",8),ikon="konus",gyuk=42,genislik="yarim",satir=2,cevap="Ör. Merhaba öğretmenim, benim adım Ayşe. Yedi yaşındayım."),
 G("Ece sahnede, Ayşe dedesiyle konuşuyor. Kim daha yüksek sesle konuşmalı? Neden? Yaz.",T2("T.K.2.1",10),ikon="dusun",gyuk=42,genislik="yarim",satir=2,cevap="Sahnedeki Ece; dinleyiciler kalabalık ve uzakta."),
],[
 G("Kerem kendini tanıtmak için bir plan yaptı. Kutulara bak. Plana göre Kerem’in konuşmasını yaz.",T2("T.K.2.1",7),ikon="yaz",gyuk=32,satir=3,cevap="Ör. Benim adım Kerem. Futbol oynamayı çok severim. Evimde annem, babam ve kardeşimle yaşıyorum."),
 G("Hangi konuyu anlatırken hangisini kullanırsın? Altlarına yaz: **ülkeler**, **Dünya**, **masal**, **küçük canlılar**.",T2("T.K.2.1",9),ikon="yaz",gyuk=32,cevap="Harita: ülkeler · Küre: Dünya · Kitap: masal · Mikroskop: küçük canlılar"),
 TAB("Kendini tanıtma planını yap.",["Adım","Sevdiğim şey","Ailem"],[["?","?","?"]],satir_yuk=20,cevap="Öğrenciye özgü"),
 ADIM("Bir dakika sahnesi",["Planına bakarak sınıfa kendini bir dakika tanıt.","Sınıfa bak, sesini herkes duysun.","Bitince “Dinlediğiniz için teşekkürler.” de."],rozet="Grup",cevap="Gözlem: plana bağlı kalır, sesi ve bakışı uygundur."),
]],
oz_degerlendirme=["Konuşmadan önce plan yapıyorum.","Dinleyiciye uygun hitap kullanıyorum.","Sesimi dinleyicilere göre ayarlıyorum."],
ogretmen=dict(amac="Öğrenci konuşmasını önceden planlar, dinleyiciye uygun hitap ve ses düzeyi seçer, konuşmasını materyalle destekler.",
 materyal=["Varsa harita, küre, büyüteç"],
 uygulama=["1. görevde konuşmaya hazırlığın aşamalarını konuşun: not alma, prova, sunum.","5. görevde plan kutuları: Kerem, futbol topu, ev.","7. görevdeki planı 8. görevde kullanın; her öğrenciye bir dakika verin.","Sunumlarda ses ve göz temasına dair olumlu geri bildirim verin."],
 farklilastirma=dict(destek="Konuşmayı üç cümleyle sınırlayın; plan kutularına resim çizdirin.",zengin="Konuşmasına bir nesne getirip onu tanıtsın."),
 olcme="Konuşması plana uygun ve sıralı mı? Hitap ve ses düzeyi dinleyiciye uygun mu? Göz teması kuruyor mu?")))
E.append(dict(sinif=2,kod="T.K.2.2",no="08",kazanim="Konuşmalarında içerik oluşturabilme",baslik="Anlatırken Neler Söylerim?",
sayfalar=[[
 G("Ekmek sofraya nasıl geldi? Resimlere bakarak anlat. Sonra her resmin altına bir sözcük yaz.",T2("T.K.2.2",1),ikon="konus",gyuk=36,cevap="buğday (tarla) · un (fabrika) · fırın · ekmek (sofra)"),
 G("Kediyi anlat. Rengini, tüylerini, kuyruğunu söyle. Sonra iki cümle yaz.",T2("T.K.2.2",2),ikon="konus",gyuk=42,genislik="yarim",satir=3,cevap="Ör. Kedi turuncu renkli ve tüylüdür. Uzun bir kuyruğu var, oturuyor."),
 G("Köy ile şehri karşılaştır. Bir benzerlik, bir farklılık yaz.",T2("T.K.2.2",8),ikon="dusun",gyuk=34,genislik="yarim",satir=3,cevap="Ör. İkisinde de evler var. Şehir daha kalabalık, köyde tarlalar var."),
 G("Ece’nin hikâyesi karışmış. Resimleri sırala, sonra hikâyeyi anlat.",T2("T.K.2.2",7),ikon="yaz",gyuk=38,cevap="1. resim (köpeğe kavuşma): 3 · 2. resim (üzgün Ece): 1 · 3. resim (ilan asma): 2"),
],[
 G("Yaz ve kış resimlerine bak. Hangisini anlatmak istersin? Seçtiğin mevsimi iki cümleyle anlat.",T2("T.K.2.2",5),ikon="konus",gyuk=36,genislik="yarim",cevap="Öğrenciye özgü"),
 G("",T2("T.K.2.2",6),ikon="gozle",gyuk=36,genislik="yarim",satir=2,yonerge="Kış resmi",cevap="Ör. Kışın kar yağar. Yusuf ve annesi kalın giyinmiş."),
 G("Kerem ne hayal ediyor? Onun hayalini bir arkadaşına anlatır gibi yaz.",T2("T.K.2.2",14),ikon="dusun",gyuk=36,satir=2,cevap="Ör. Kerem bir roketle Ay’a gitmeyi hayal ediyor."),
 ADIM("Hikâye zarı",["Altı resim kartını (kedi, uçurtma, ağaç, yağmur, süt, hediye) masaya koy.","Zar at; gelen sayıdaki kartı al.","Üç kart topla. Üç kartla kısa bir hikâye uydur ve grubuna anlat."],rozet="Grup",cevap="Gözlem: kartları anlamlı bir olay örgüsünde birleştirir."),
]],
oz_degerlendirme=["Bir varlığı özellikleriyle anlatabiliyorum.","Olayları sırasıyla anlatıyorum.","İki şeyi karşılaştırarak anlatabiliyorum."],
ogretmen=dict(amac="Öğrenci betimleme, sıralama, karşılaştırma ve hayal kurma yoluyla konuşmasında zengin içerik oluşturur.",
 materyal=["Zar","Altı resim kartı (T.K.2.2 V04 görselinden çıktı alınabilir)"],
 uygulama=["1. görevde süreç sözcüklerini kullandırın: önce, sonra, daha sonra, en sonunda.","2. görevde betimleme için renk, biçim, büyüklük, duruş sorularını sorun.","5-6. görevlerde öğrenci bir mevsim seçer; seçmediği resim için yalnız bakar.","8. görevde gruplar 4 kişilik olsun."],
 farklilastirma=dict(destek="Cümle başları verin: “Bu kedi …”, “Köyde …, şehirde …”.",zengin="Ekmeğin yolculuğunu buğdayın ağzından anlatsın."),
 olcme="Betimlemede kaç farklı özellik kullanıyor? Olayları zaman sözcükleriyle bağlıyor mu? Karşılaştırmada benzerlik ve farkı ayırıyor mu?")))
E.append(dict(sinif=2,kod="T.K.2.3",no="09",kazanim="Konuşma kurallarını uygulayabilme",baslik="Nazik Konuşuyorum",
sayfalar=[[
 G("Hangi resimde Yusuf kurala uyuyor? Diğerinde ne yanlış? Yaz.",T2("T.K.2.3",2),ikon="dusun",gyuk=38,satir=2,cevap="2. resimde dinliyor (kurala uyuyor). 1. resimde Ece konuşurken araya giriyor."),
 G("Söz alma sırası karışmış. Resimleri sırala. Altlarına 1, 2, 3 yaz.",T2("T.K.2.3",9),ikon="yaz",gyuk=36,cevap="Konuşuyor 3 · El kaldırıyor 1 · Öğretmen işaret ediyor 2"),
 G("Yusuf komşusuyla karşılaştı. Ne der? Balona yaz.",T2("T.K.2.3",5),ikon="konus",gyuk=40,genislik="yarim",satir=1,cevap="Ör. Günaydın Ayşe teyze, nasılsınız?"),
 G("Ece dedesine çay ikram ediyor. Ne der? Dedesi ne cevap verir?",T2("T.K.2.3",12),ikon="konus",gyuk=40,genislik="yarim",satir=2,cevap="Ece: Buyurun dedeciğim, afiyet olsun. Dede: Sağ ol kızım, eline sağlık."),
],[
 G("Bu yerlerde sesimiz nasıl olmalı? Her yerin altına **alçak** ya da **yüksek** yaz.",T2("T.K.2.3",7),kirp=[0,0,1,0.5],ikon="yaz",gyuk=34,cevap="Kütüphane: alçak · Park: yüksek olabilir (oyun oynarken) · Hastane: alçak"),
 ES("Hangi durumda ne söyleriz? Eşleştir.",["Birine çarptığında","Bir şey istediğinde","Hediye aldığında","Yemekten önce"],["Teşekkür ederim.","Afiyet olsun.","Özür dilerim.","Lütfen."],"Özür dilerim · Lütfen · Teşekkür ederim · Afiyet olsun"),
 DY("Doğru davranışlara D, yanlışlara Y işaretle.",[("Konuşurken karşımdakinin gözüne bakarım.","D"),("Arkadaşım konuşurken araya girerim.","Y"),("Kütüphanede alçak sesle konuşurum.","D"),("Büyüklerime adıyla seslenirim.","Y")]),
 ADIM("Konuşma topu",["Halıda halka olun. Top kimdeyse o konuşur.","Konu: “Hafta sonu ne yaptım?”","Konuşan bitirince topu nazikçe bir arkadaşına verir: “Buyur Ece.”"],rozet="Grup",cevap="Gözlem: sırasını bekler, araya girmez, nezaket sözcüğü kullanır."),
]],
oz_degerlendirme=["Söz alarak ve sırayla konuşuyorum.","Nezaket sözcüklerini kullanıyorum.","Sesimi bulunduğum yere göre ayarlıyorum."],
ogretmen=dict(amac="Öğrenci söz alarak, sırasını bekleyerek, göz teması kurarak ve ortama uygun ses tonuyla konuşur; selamlaşma ve nezaket ifadelerini yerinde kullanır.",
 materyal=["Yumuşak top"],
 uygulama=["5. görevde yerler kütüphane, park, hastanedir. Parkta da başkalarını rahatsız etmeyecek kadar yüksek konuşulduğunu ekleyin.","3-4. görevlerde cevapları canlandırma ile sınıfa söyletin.","6. görevde cümleleri birlikte okuyun.","8. görev her sabah 5 dakikalık bir rutin olabilir."],
 farklilastirma=dict(destek="Nezaket sözcüklerini kartlara yazıp sıraya yapıştırın; öğrenci yazmak yerine kartı seçsin.",zengin="Kütüphane, hastane ve park için “ses kuralı” afişleri hazırlasın."),
 olcme="Konuşurken söz alıyor ve sırasını bekliyor mu? Hitap ve nezaket ifadeleri yerinde mi? Ortama göre sesini ayarlıyor mu?")))
E.append(dict(sinif=2,kod="T.K.2.5",no="10",kazanim="Konuşma sürecini değerlendirebilme",baslik="Nasıl Konuştum?",
sayfalar=[[
 G("Ece sahnede konuşuyor. İki resmi karşılaştır. Hangisinde dinleyenler ilgili? Ece ne yapabilir? Yaz.",T2("T.K.2.1",14),ikon="dusun",gyuk=40,satir=2,cevap="1. resimde dinleyenler ilgili. Ece sesini yükseltebilir, dinleyicilere bakabilir, resim gösterebilir."),
 G("Ayşe afişini göstererek anlatıyor. Afişi kullanmak konuşmasını nasıl güzelleştirir? Yaz.",T2("T.K.2.1",5),ikon="dusun",gyuk=40,genislik="yarim",satir=3,cevap="Dinleyiciler konuyu görerek daha iyi anlar; ilgileri artar."),
 G("Konuşmacının yüzü nasıl olmalı? Uygun yüzü daire içine al.",T2("T.K.2.3",10),ikon="gozle",gyuk=30,genislik="yarim",cevap="Mutlu (güler) yüz"),
 TAB("Bir arkadaşının konuşmasını dinle. Ona yıldız ver: her “evet” için bir yıldız boya.",["Arkadaşım…","Evet","Biraz","Hayır"],[["Sesini herkes duydu.","?","?","?"],["Bize baktı.","?","?","?"],["Konuyu sırayla anlattı.","?","?","?"],["Kibar sözcükler kullandı.","?","?","?"]],ikon="isaretle",satir_yuk=9,cevap="Öğrenciye özgü akran değerlendirmesi."),
],[
 TAB("Şimdi kendi konuşmanı değerlendir.",["Ben…","Evet","Biraz","Hayır"],[["Konuşmadan önce plan yaptım.","?","?","?"],["Heyecanımı yendim.","?","?","?"],["Sorulara cevap verdim.","?","?","?"]],ikon="isaretle",satir_yuk=9,cevap="Öğrenciye özgü öz değerlendirme."),
 YAZI("Bir sonraki konuşmamda şunu daha iyi yapacağım:",2,cevap="Öğrenciye özgü bir hedef (ör. daha yüksek sesle konuşacağım)."),
 ADIM("Ayna provası",["Evde aynanın karşısında bir dakika konuş.","Ailenden biri seni dinlesin ve bir öneri versin.","Öneriyi defterine yaz."],ikon="grup",rozet="Ailemle",cevap="Gözlem: geri bildirimi konuşmasına yansıtır."),
]],
oz_degerlendirme=["Kendi konuşmamın güçlü yanını söyleyebiliyorum.","Arkadaşımın konuşmasını nazikçe değerlendiriyorum.","Konuşmamı geliştirmek için hedef koyuyorum."],
ogretmen=dict(amac="Öğrenci kendi konuşmasını ve arkadaşlarının konuşmalarını ses, beden dili, içerik ve nezaket yönünden değerlendirir; gelişim hedefi belirler.",
 materyal=["Boya kalemleri"],
 uygulama=["Bu etkinliği öğrencilerin bir konuşma yaptığı derse ekleyin (ör. T.K.2.1 “Bir dakika sahnesi” sonrası).","4. görevde değerlendirmenin kırıcı olmaması gerektiğini vurgulayın: önce güzel yanlar.","5-6. görevlerde öğrencinin kendine dürüst bakmasını destekleyin; not vermeyin.","8. görevin önerilerini bir sonraki konuşmada hatırlatın."],
 farklilastirma=dict(destek="Tabloları sözlü olarak birlikte doldurun; yalnız iki satır seçin.",zengin="Konuşmacılar için “iyi konuşmanın 5 kuralı” listesi yazsın."),
 olcme="Değerlendirmesi gözleme dayalı mı? Arkadaşına yapıcı dille geri bildirim veriyor mu? Kendine uygun ve somut bir hedef koyuyor mu?")))
tasi(E,"T.K.2.5",0,3,1,0)
SEC=sys.argv[1:]
for d in E:
    if not SEC or d["kod"] in SEC: kaydet(d)
