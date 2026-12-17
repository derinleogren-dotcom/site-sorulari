import json, sys
sys.path.insert(0, "/mnt/project-files/ilkokul_etkinlik/_betik")
OUT="/mnt/project-files/ilkokul_etkinlik/matematik/1/"
def G(k,v): return f"/mnt/project-files/gorseller/matematik_ilk/1/{k}/{k}_V{v:02d}.png"
def K(*vals, on=None, ok=False):
    r={"degerler":[{"cevap":str(v[1:])} if isinstance(v,str) and v.startswith("?") else str(v) for v in vals],"ok":ok}
    if on: r["on"]=on
    return r
def kut(*satirlar, **kw): return dict({"tip":"kutular","satirlar":list(satirlar)}, **kw)
def g(k,v,yon,ikon="boya",cevap=None,**kw):
    d={"tip":"gorsel","ikon":ikon,"yonerge":yon,"gorsel":G(k,v)}; d.update(kw)
    if cevap: d["cevap"]=cevap
    return d
def kaydet(d):
    json.dump(d,open(OUT+d["kod"]+"_E1.json","w"),ensure_ascii=False,indent=1)

T1="1. sınıf öğrencisi henüz okuyamaz; bütün yönergeleri siz yüksek sesle okuyun ve resimdeki yeri parmakla gösterin."

# ---------- MAT.1.3.1
k="MAT.1.3.1"
kaydet({"ders_kod":"matematik","sinif":1,"kod":k,"no":"01","bicim":"bireysel","sure":"2 ders saati",
 "kazanim":"Hedefe ulaşmak için mesafeleri ve yönleri içeren yönergeleri çözümleyebilme","baslik":"Yolumu Buluyorum",
 "sayfalar":[[
  g(k,1,"Rafa bak. En üst raftaki topu maviye boya. En alt raftaki arabayı daire içine al.",gyuk=58,cevap="Üst raftaki top mavi; alt raftaki araba daire içinde."),
  g(k,2,"Ece’ye en yakın çocuğu boya. En uzaktaki çocuğa X koy.",ikon="isaretle",genislik="yarim",gyuk=40,cevap="En yakın Kerem (boyalı), en uzak Ayşe (X)."),
  g(k,3,"Öğretmenin hemen arkasındaki çocuğu boya. En arkadakini daire içine al.",genislik="yarim",gyuk=40,cevap="Öğretmenin arkasında Kerem; en arkada Yusuf."),
  g(k,8,"Ağaçtan başla. Ayak izlerini parmağınla izle. Hediyeyi bul ve boya.",gyuk=44,cevap="Çiçeğin solundaki hediye kutusu.")
 ],[
  g(k,4,"Kırmızı yolu evden okula kadar kalemle izle. Yolda kaç kez döndün? O kadar daireyi boya.",ikon="ciz",gyuk=52,
    alt=[kut(K("○","○","○","○"))],cevap="2 kez döner (önce sola, sonra sağa); 2 daire boyanır."),
  g(k,5,"Yusuf taşlara basarak Ayşe’ye gidecek. Her taşın üstüne bir nokta koy. Kaç taşa bastı? O kadar daire boya.",genislik="yarim",gyuk=34,
    alt=[kut(K("○","○","○","○","○","○","○"))],cevap="5 taş; 5 daire boyanır."),
  g(k,7,"İkinci resimde masanın altında olanı boya, masanın üstünde olanı daire içine al.",genislik="yarim",gyuk=34,cevap="Altında top (boyalı), üstünde kedi (daire)."),
  {"tip":"adimlar","ikon":"grup","yonerge":"Sınıfça oynayalım: <u>Robot Oyunu</u>","adimlar":["Bir çocuk robot olsun, gözleri açık.","Öğretmen ya da bir arkadaş yön versin: “İleri 3 adım. Sağa dön. 2 adım.”","Robot hedefe (kapı, pano, çöp kutusu) ulaşınca yeni robot seçilsin."]}
 ]],
 "oz_degerlendirme":["Üstünde, altında, yanında sözcüklerini doğru kullanırım.","Yakın ve uzak olanı gösterebilirim.","Bana söylenen yönergeyle hedefi bulurum."],
 "ogretmen":{"amac":"Öğrenci konum (üstünde, altında, yanında, önünde, arkasında) ve yön (sağa, sola, ileri) bildiren yönergeleri izleyerek hedefi bulur; yakın-uzak karşılaştırması yapar.",
  "materyal":["Boya kalemleri","Sınıfta boş bir alan (oyun için)"],
  "uygulama":[T1,"1-3. görevlerde önce sözlü sorun (“Top hangi rafta?”), sonra boyatın.","5. görevde kroki üzerinde yolu öğrencinin parmağıyla birlikte izleyin; her dönüşte durup “Sağa mı sola mı?” diye sorun.","6. görevde taşları birlikte sayın; adım ile taş sayısının aynı olduğunu fark ettirin.","Robot oyununu sınıfın arkasında ya da bahçede oynatın."],
  "farklilastirma":{"destek":"Yönergeyi tek adıma indirin (“Topu boya.”) ve gerçek nesnelerle (sıra, kalem kutusu) tekrar edin.","zengin":"Öğrenci sınıf krokisi üzerinde kendi sırasından kapıya giden yolu çizip yönergeyi arkadaşına söylesin."},
  "olcme":"Öğrenci üstünde-altında ve sağ-sol kavramlarını karıştırıyor mu? Çok adımlı yönergede adımları sırayla izleyebiliyor mu?"}})

# ---------- MAT.1.3.2
k="MAT.1.3.2"
kaydet({"ders_kod":"matematik","sinif":1,"kod":k,"no":"02","bicim":"bireysel","sure":"2 ders saati",
 "kazanim":"Nesnelerin eşliğini değerlendirebilme","baslik":"Eşini Bul",
 "sayfalar":[[
  g(k,1,"İpteki çoraplara bak. Eş olan iki çorabı aynı renge boya. Başka eş çift varsa onu da başka renge boya.",gyuk=48,cevap="2 eş çift: büyük mavi çizgili çift ve küçük kırmızı düz çift. Sarı ve küçük mavi çizgili tek kalır."),
  g(k,2,"Birinci kupanın eşini daire içine al.",ikon="isaretle",genislik="yarim",gyuk=36,cevap="3. kupa"),
  g(k,6,"Yerdeki çantalardan eş olan ikisini boya.",genislik="yarim",gyuk=36,cevap="Aynı boydaki iki çanta; küçük çanta eş değil."),
  g(k,4,"Yapbozdaki boşluğa tam uyan parçayı boya.",gyuk=52,cevap="Aynı boy ve aynı çıkıntılı parça.")
 ],[
  g(k,5,"Duvardan iki karo düştü. Yerlerine uyan iki karoyu daire içine al.",ikon="isaretle",gyuk=46,cevap="Aynı boy ve aynı çiçek desenli iki karo."),
  g(k,8,"Ece’nin elindeki uçurtmanın eşi olan uçurtmalara X koy.",ikon="isaretle",genislik="yarim",gyuk=36,cevap="Aynı boydaki uçurtma ve eğik duran ama aynı boydaki uçurtma (2 tane)."),
  g(k,3,"Alt raftaki dondurmalara bak. Ters duran dondurma ötekilerin eşi mi?",ikon="isaretle",genislik="yarim",gyuk=36,
    alt=[{"tip":"isaretle","secenekler":[{"metin":"Evet, eşi.","dogru":True},{"metin":"Hayır, eşi değil."}]}],cevap="Evet, eşi. Döndürmek eşliği bozmaz."),
  {"tip":"adimlar","ikon":"grup","yonerge":"İkili oynayalım: <u>Eşini Bul</u>","adimlar":["Öğretmenin verdiği kartları ters çevirip masaya dizin.","Sırayla iki kart açın. Kartlar eşse alın, değilse geri kapatın.","En çok eş çift bulan kazanır."]}
 ]],
 "oz_degerlendirme":["Eş olan nesneleri bulabilirim.","Boyu ya da deseni farklı olanın eş olmadığını bilirim.","Döndürülen nesnenin eşini tanırım."],
 "ogretmen":{"amac":"Öğrenci nesneleri renk, desen, biçim ve boyuna göre karşılaştırarak eş olanları belirler; döndürmenin eşliği bozmadığını fark eder.",
  "materyal":["Boya kalemleri","Eşli resim kartları (ikili oyun için, en az 6 çift)"],
  "uygulama":[T1,"1. görevde “Bu iki çorap neden eş? Rengi mi aynı, boyu mu?” diye sorarak ölçütü söyletin.","4. görevde öğrenciler parmakla parçayı boşluğa “yerleştirerek” denesin.","7. görevden önce bir kitabı döndürüp “Hâlâ aynı kitap mı?” diye sorun.","İkili oyunu ders sonunda 10 dakika oynatın."],
  "farklilastirma":{"destek":"Gerçek nesnelerle başlayın (iki aynı kalem, bir farklı kalem). Önce yalnız renge, sonra boya bakmasını isteyin.","zengin":"Öğrenci sınıfta eş olan iki nesne bulup neden eş olduklarını anlatsın."},
  "olcme":"Öğrenci yalnız renge bakıp boyu gözden kaçırıyor mu? Döndürülmüş nesneyi eş kabul ediyor mu?"}})

# ---------- MAT.1.1.1
k="MAT.1.1.1"
kaydet({"ders_kod":"matematik","sinif":1,"kod":k,"no":"03","bicim":"bireysel","sure":"2 ders saati",
 "kazanim":"Rakamları ve 20’ye kadar olan sayıları (20 dâhil), niceliklerin büyüklüklerini temsil etmek için kullanabilme","baslik":"Sayılarla Tanışıyorum",
 "sayfalar":[[
  g(k,1,"Çiftlikteki hayvanları say. Sayılarını kutulara yaz.",ikon="yaz",gyuk=52,
    alt=[{"tip":"tablo","baslik":["İnek","Tavuk","Koyun","Civciv"],"satir_yuk":12,"satirlar":[[{"cevap":"3"},{"cevap":"5"},{"cevap":"2"},{"cevap":"7"}]]}]),
  g(k,2,"Her satırdaki nesneleri say. Sayıyı satırın sonundaki karta yaz.",ikon="yaz",genislik="yarim",gyuk=58,cevap="6 elma, 9 yıldız, 3 balon, 8 kalem"),
  g(k,3,"Onluk çerçevelerdeki pulları say. Hepsi kaç tane?",ikon="yaz",genislik="yarim",gyuk=30,alt=[kut(K("?17",on="Hepsi:"))]),
  {"tip":"kutular","ikon":"yaz","yonerge":"Rakamları sırayla yaz.","satirlar":[K("0","1","?2","3","?4","5","?6","7","?8","9",ok=True)]}
 ],[
  g(k,7,"Her kuledeki küpleri say. Sayıyı altındaki kutuya yaz.",ikon="yaz",gyuk=46,alt=[kut(K("?5","?8","?12","?15"))]),
  g(k,9,"Kerem bir kartı yanlış yazmış. O kartı daire içine al. Doğrusunu kutuya yaz.",ikon="isaretle",gyuk=40,alt=[kut(K("?7",on="Doğrusu:"))],cevap="7 balonun altındaki 6 yanlış; doğrusu 7."),
  g(k,5,"Sayı doğrusundaki boş kutulara yaz.",ikon="yaz",gyuk=28,cevap="13 ve 17"),
  {"tip":"cizim","ikon":"ciz","yonerge":"Bir pasta çiz. Pastana yaşın kadar mum koy. Yaşını köşeye yaz.","yuk":44,"etiket":"Yaşım: ......"}
 ]],
 "oz_degerlendirme":["Rakamları doğru yazarım.","20’ye kadar nesneleri sayarım.","Saydığım nesnelerin sayısını yazarım."],
 "ogretmen":{"amac":"Öğrenci 20’ye kadar nesneleri sayar, çokluğu rakam ve sayıyla gösterir; onluk çerçeve, küp kulesi ve sayı doğrusu gibi temsilleri kullanır.",
  "materyal":["Kalem","Saymak için pul, fasulye ya da küp"],
  "uygulama":[T1,"Sayma sırasında her nesneye dokunarak saymayı (birebir eşleme) gösterin.","3. görevde dolu çerçevenin 10 olduğunu fark ettirin; 10’dan sonra saymaya devam etsinler.","5. görevde kulelerdeki renk değişiminin beşerli gruplar olduğunu söyleyin.","Rakam yazımında yazım yönünü tahtada gösterin."],
  "farklilastirma":{"destek":"10’a kadar sayılarla başlayın, somut nesneyle sayıp sonra resme geçin.","zengin":"Öğrenci evde 20’ye kadar olan bir nesne grubunu sayıp resmini çizsin."},
  "olcme":"Öğrenci aynı nesneyi iki kez sayıyor mu? 6-9 ve 2-5 rakamlarını ters yazıyor mu? 10’dan sonraki sayıları sırayla söyleyebiliyor mu?"}})

# ---------- MAT.1.1.2
k="MAT.1.1.2"
kaydet({"ders_kod":"matematik","sinif":1,"kod":k,"no":"04","bicim":"bireysel","sure":"2 ders saati",
 "kazanim":"Ögeleri dağınık veya düzenli bir şekilde bulunan bir nesne grubunu sayarken parçalar arasında ilişkileri çözümleyebilme","baslik":"Parçalar ve Bütün",
 "sayfalar":[[
  g(k,1,"Serçeleri say. Kutulara yaz.",ikon="yaz",gyuk=50,alt=[kut(K("?5",on="Dalda:"),K("?3",on="Yerde:"),K("?8",on="Hepsi:"),yan=True)]),
  g(k,3,"İki taraftaki yıldızları say. Hangi tarafı saymak daha kolay? O tarafı daire içine al.",ikon="gozle",gyuk=36,
    alt=[kut(K("?9",on="Solda:"),K("?9",on="Sağda:"),yan=True)],cevap="İki tarafta da 9 yıldız. Düzenli (3’lü sıralar) taraf daha kolay sayılır."),
  g(k,7,"Kolideki yumurtaları say.",ikon="yaz",genislik="yarim",gyuk=34,alt=[kut(K("?6",on="Dolu:"),K("?4",on="Boş:"),K("?10",on="Hepsi:"),yan=True)]),
  g(k,4,"İki parçadaki pulları say. Hepsinin sayısını büyük daireye yaz.",ikon="yaz",genislik="yarim",gyuk=58,cevap="5 ve 3 → 8")
 ],[
  g(k,12,"İpte 9 boncuk var. Bazıları bardağın altında saklı. Bardağın altında kaç boncuk var?",ikon="dusun",gyuk=36,alt=[kut(K("?4",on="Görünen:"),K("?5",on="Saklı:"),yan=True)]),
  g(k,13,"Kitaplıktaki kitapları say.",ikon="yaz",genislik="yarim",gyuk=40,alt=[kut(K("?6",on="Üst:"),K("?5",on="Alt:"),K("?11",on="Hepsi:"),yan=True)]),
  {"tip":"cizim","ikon":"boya","genislik":"yarim","yonerge":"Tabağa 7 elma çiz. Bir kısmını kırmızıya, kalanını yeşile boya.","yuk":58,"cevap":"Örnek: 4 kırmızı + 3 yeşil; toplam 7 olmalı."},
  {"tip":"adimlar","ikon":"grup","yonerge":"İkili oynayalım: <u>Avucumda Kaç Tane?</u>","adimlar":["10 fasulyeyi masaya koyun. Arkadaşın gözünü kapatsın.","Bir kısmını avucuna sakla, kalanını masada bırak.","Arkadaşın masadakileri sayıp avucundakileri tahmin etsin. Sonra yer değiştirin."]}
 ]],
 "oz_degerlendirme":["Dağınık nesneleri kaçırmadan sayarım.","Parçaları sayıp hepsini bulurum.","Saklı parçayı tahmin ederim."],
 "ogretmen":{"amac":"Öğrenci bir nesne grubunu parçalara ayırarak sayar, parçalar ile bütün arasındaki ilişkiyi görür; düzenli dizilişin saymayı kolaylaştırdığını fark eder.",
  "materyal":["Kalem, kırmızı ve yeşil boya","Fasulye ya da düğme (her ikiliye 10 tane)"],
  "uygulama":[T1,"Bu etkinlikte “+” işareti kullanılmaz; “dalda, yerde, hepsi” diye konuşun.","2. görevde iki tarafı sayma süresini karşılaştırın.","5. görevde öğrenciler önce görünenleri sayıp sonra 9’a kadar parmakla saysın.","Oyunda öğrenciler “4 ve 6 bir araya gelince 10 olur” gibi cümleler kursun."],
  "farklilastirma":{"destek":"Gerçek nesnelerle iki tabağa ayırıp sayma yapın; sayı 10’u geçmesin.","zengin":"Öğrenci 10’u kaç farklı biçimde iki parçaya ayırabileceğini küplerle göstersin."},
  "olcme":"Öğrenci bütünü bulmak için baştan mı sayıyor, yoksa bir parçadan devam mı ediyor (devam ederek sayma)? Saklı parçayı nasıl buluyor?"}})
print("ok")
