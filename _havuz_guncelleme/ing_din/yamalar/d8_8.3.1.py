# Din 8 · 8.3.1
import sys
sys.dont_write_bytecode = True
sys.path.append("/mnt/project-files/ortaokul_din/havuz/_betikler/faz2_din5")
import ciz5 as Z                                     # tablo, not_kagidi, serit, pano, ikon_kart (okunur)
_s = sec
def ok_(cd, il, ve, so, **k):                        # onar: gerekçe + çözüm (cd=None ise şıklar **sec ile gelir)
    d = dict(karar="onar", ilke=il, veri=ve, sonuc=so, **k)
    if cd: d["celdiriciler"] = cd
    return d
def ye(kg, ba, neden, kok, s, il, ve, so, g=None, gi=None, uy="metin", **k):   # yenile; g=None → görselsiz, g="kal" → eldeki görsel
    d = dict(karar="yenile", kurgu=kg, baglam_alani=ba, neden=neden, kok=kok, ilke=il, veri=ve, sonuc=so, uyaran=uy, **s, **k)
    if gi: d["gorsel_islev"] = gi
    if g is None: d["gorsel"] = None
    elif g != "kal": d["g"] = lambda yol: svgyaz(yol, g())
    return d
def oy(*p, **k): return dict(karar="onar", parts=list(p), **k)
def oyy(kg, ba, neden, kok, *p, g=None, gi=None, uy="metin", **k):
    d = dict(karar="yenile", kurgu=kg, baglam_alani=ba, neden=neden, kok=kok, parts=list(p), uyaran=uy, **k)
    if gi: d["gorsel_islev"] = gi
    if g is None: d["gorsel"] = None
    elif g != "kal": d["g"] = lambda yol: svgyaz(yol, g())
    return d
K = " Bu anlamdaki farklı ifadeler de doğru kabul edilir."
def tb3(y, baslik, kol, sat, ws, fs=12):
    """üç sütunlu tablo; ws = sütun genişlikleri"""
    o = C.kutu(6, 6, 408, 24, baslik, 13, C.KOYU, C.KOYU, True, "#fff", 5, 60); yy = 34
    for r, s in enumerate([kol] + sat):
        P = [C.sar(x, int((w - 12) / (fs * .54))) for x, w in zip(s, ws)]; h = max(map(len, P)) * 15 + 11; x = 6
        for k, (p, w) in enumerate(zip(P, ws)):
            o += f'<rect x="{x}" y="{yy}" width="{w}" height="{h}" fill="{C.ANA if r == 0 else "#fff" if r % 2 else C.ACIK}" stroke="#8fb3b5"/>'
            o += "".join(C.t(x + w / 2, yy + h / 2 - (len(p) - 1) * 7.5 + 4.3 + j * 15, l, fs, b=r == 0 or k == 0, c="#fff" if r == 0 else C.MET) for j, l in enumerate(p)); x += w
        yy += h
    svgyaz(y, C.svg(420, yy + 6, o))
BT = [35]
BO = [8, 12, 13]
T = {
1: ok_({"B": "Etki halkasını yönetimle ilişkilendirir; tabloda devletle ilgili bir bilgi yok.", "C": "Yakın çevreyi merkez sanır; akrabalar aileyle birlikte orta halkadadır.", "D": "En geniş halkayı en içteki yerine yazar; toplum dış halkada verilmiştir."},
  "Dinin etkisi önce kişinin kendisinde başlar, sonra aileye ve topluma yayılır.", "En içteki halkada Ahmet'in iç huzuru anlatılıyor; bu, tek bir kişinin durumudur.", "Boş yere birey yazılır."),
2: ok_({"A": "Halka açık bir yapı olduğu için seçer; hamam yıkanmak için kullanılır.", "B": "İmaretlerden öğrencilerin de yararlanmasına bakar; medrese eğitim yapısıdır.", "C": "Yemek dağıtımını çarşıyla ilişkilendirir; bedesten değerli malların satıldığı yerdir."},
  "İmaret, ihtiyaç sahiplerine ücretsiz yemek verilen yapıdır.", "Boş satırın karşısında ücretsiz sıcak yemek verildiği yazıyor; tablodaki öteki yapıların işlevi farklı.", "Yapının adı imarettir."),
3: ok_(None, "Ayet, inananların birlik içinde olmasını ister; ortak ibadet ve gelenekler bunu destekler.", "İftarda 180 kişi buluşmuş, bayramda komşular bayramlaşmış, kurban eti 120 haneye ulaşmış.", "Bu gelenekler toplumsal birliği güçlendirir.",
  **sec("A", "Ortak ibadet ve gelenekler, insanları bir araya getirip birliği güçlendirir.", [
    ("Dinî gelenekler, katılan kişi sayısı arttıkça daha değerli bir ibadet olur.", "180 ve 120 sayılarını değer ölçüsü sayar; ayet sayıdan değil birlikten söz eder."),
    ("Dinî gelenekler, ihtiyaç sahiplerinin bir yıllık geçimini karşılamak için yapılır.", "Et dağıtımına bakıp hepsini yardım sayar; bayramlaşma ve iftar buluşmadır."),
    ("Ortak ibadetler, bireylerin evlerinde yaptıkları ibadetlerin yerini tutar.", "'Hep birlikte' sözünü bireysel ibadeti kaldırmak sanır; ayette böyle bir bilgi yok.")])),
4: ok_(None, "Dinin öğütlediği doğruluk, emanet ve hak gözetme gibi ilkeler ortak yaşamı düzenler.", "Sözleşmeden sonra teslim edilen kayıp eşya 3'ten 18'e çıkmış, kavga 12'den 3'e inmiş, geri verilmeyen ödünç 15'ten 2'ye düşmüş.", "Ortak ahlak kuralları toplumda düzen sağlar.",
  **sec("D", "Ortak ahlak kuralları toplumda düzen sağlar.", [
    ("Kurallar, ceza verildiği sürece işe yarar.", "Azalan kavgayı cezayla açıklar; tabloda ve metinde cezadan söz edilmiyor."),
    ("Öğrenciler zamanla eşyalarını kaybetmez olur.", "Teslim edilen eşyayı kaybolan eşya sayısı sanır; artan, emanete sahip çıkanlardır."),
    ("Okulda ödünç eşya verilmesi giderek azalır.", "Geri verilmeyenlerin azalmasını ödüncün azalması diye okur; tabloda ödünç sayısı yok.")])),
5: ok_({"A": "Eserlerin satılabileceğini düşünür; tabloda alım satımla ilgili bilgi yok.", "B": "Tezhip ve çinideki bitki desenlerine takılır; bunlar tarımı değil süslemeyi gösterir.", "D": "Eserlerin farklı yerlerde bulunmasını taşımacılıkla ilişkilendirir; konu eserlerin kendisidir."},
  "Ebru, hat, çini ve tezhip, İslam kültürüyle gelişen sanat dallarıdır.", "Tablo, bu eserlerin kitaplarda, cami duvarlarında ve levhalarda kullanıldığını gösteriyor.", "Bu, dinin sanat üzerindeki etkisidir."),
6: ok_(None, "İnanç, ahlaklı davranışa dönüştüğünde toplumu etkiler.", "Şema inançla başlayıp toplumsal huzurla bitiyor. Aradaki halka, inancın topluma ulaşmasını sağlayan davranıştır.", "Boş yere doğruluk, adalet ve yardımlaşmanın yansıtılması yazılır.",
  **sec("B", "Doğruluk, adalet ve yardımlaşmayı davranışlarına yansıtır.", [
    ("İbadetlerini yerine getirip iç huzuruna kavuşur.", "Bireysel etkide durur; toplumsal huzur için başkalarına yönelen bir davranış gerekir."),
    ("Çevresindekilerin inancını ve ibadetini denetler.", "Toplumu etkilemeyi denetlemek sanır; bu huzuru değil gerginliği artırır."),
    ("Toplumun kendisine iyi davranmasını bekler.", "Yönü ters çevirir; şemada etki bireyden topluma doğru gidiyor.")])),
7: ok_({"A": "Bayramı kişisel sevinç sayar; gelenek yaşatmak topluma ait bir etkidir.", "B": "Kurumu tek kişinin kurduğunu düşünür; kurumlar toplumsal hayatı düzenler.", "D": "Komşuluğu kişinin duygusu sayar; komşuluk insanlar arasındaki ilişkidir."},
  "Bireye etki, kişinin iç dünyasında ve kendi hayatında görülür.", "Umut ve sabır, kişinin zorluk karşısında hissettikleridir. Öteki üç ifade insanlar arasındaki ilişkilerle ilgili.", "Bireye etkiler sütununa umut ve sabır yazılır.",
  g=lambda y: svgyaz(y, Z.tablo(["Bireye etkisi", "Topluma etkisi"], [["Hayatına anlam ve amaç katar", "İnsanlar arasında yardımlaşmayı artırır"], ["İç huzur verir", "Haksızlıkların önlenmesine katkı sağlar"], ["?", "İnsanlara ortak değerler kazandırır"]], baslik="Esra'nın sınıflandırma tablosu", sol_w=200))),
8: ok_(None, "Bir işin parçalarını paylaşan kurumlar birbirini tamamlar.", "Muhtarlık listeyi, cami bağışı, okul kolileri, aileler dağıtımı üstlenmiş; biri olmazsa kampanya eksik kalır.", "Kurumlar birbirini tamamlayarak toplumu bir arada tutar.",
  **sec("D", "Toplumu oluşturan kurumlar birbirini tamamlar ve bir arada tutar.", [
    ("Bir kampanyada en önemli görevi bağışı toplayan kurum üstlenir.", "Görevleri önem sırasına koyar; liste ya da dağıtım olmadan da yardım ulaşmaz."),
    ("Kurumlar aynı görevi üstlenince yardım daha çabuk ulaştırılır.", "Birlikte çalışmayı aynı işi yapmak sanır; tabloda görevler birbirinden farklı."),
    ("Yardım çalışmaları, muhtarlığın görevleri arasında yer alır.", "İlk satıra bakıp genelleme yapar; tabloda üç kurum daha görev almış.")])),
9: ok_({"B": "I'i bulur; umut ve tesellinin de bireyin iç dünyasına etki olduğunu görmez.", "C": "III'ü olumlu sayar; din, insana sorumluluk bilinci kazandırır.", "D": "Notların hepsini onaylar; sorumluluktan uzaklaşmak olumlu bir etki değildir."},
  "Din; insana anlam, umut, teselli ve sorumluluk bilinci kazandırır.", "I hayatın anlamını, II umut ve teselliyi anlatıyor. III, sorumluluk bilincinin tersini söylüyor.", "Olumlu etkiler I ve II'dir."),
10: ok_(None, "İnanç, zor zamanda insana umut ve yeniden başlama gücü verir.", "Selin 'Elimden geleni yaptım, gerisini Allah'a bıraktım' deyip yeniden çalışacak. Bora çalışmayı bırakmış.", "Selin'in inancı ona umut ve sabır kazandırmıştır.",
  **sec("D", "Selin'in inancı ona umut vermiş, zorluğu yeni bir başlangıca çevirmiştir.", [
    ("Selin, sonucu Allah'a bıraktığı için çalışmanın gereksiz olduğunu düşünmüştür.", "Tevekkülü çalışmamak sanır; Selin yeniden çalışacağını söylüyor."),
    ("Bora, yarışmaya Selin'den daha çok önem verdiği için daha çok üzülmüştür.", "Üzüntüyü önemle ölçer; metinde verdikleri önemi karşılaştıran bilgi yok."),
    ("İkisi de sonucu kabullenmiş, bu yüzden aynı tutumu göstermiştir.", "Bora'nın vazgeçmesini kabullenme sayar; biri çalışmaya devam ediyor, öteki bırakıyor.")])),
11: ok_(None, "Din, şehirlerin kuruluşunu da etkilemiş; cami çoğu yerde merkeze yapılmıştır.", "Resimde cami ortada, evler ve çarşı tezgâhları onun çevresinde yer alıyor.", "Resim, yerleşim düzeni üzerindeki etkiyi gösterir.",
  **sec("A", "Şehirlerin yerleşim düzeni", [
    ("Yazı ve süsleme sanatı", "Caminin süslerini düşünür; resim yakından bir süsleme değil şehrin düzenini gösteriyor."),
    ("Aile içindeki görevler", "Evleri görüp aileyi seçer; resimde aile hayatıyla ilgili bir ayrıntı yok."),
    ("Giyim ve yemek kültürü", "Çarşı tezgâhlarına takılır; tezgâhlar burada şehrin bir parçası olarak yer alıyor.")]),
  istem="An old Anatolian town seen from a hill, slightly from above. In the exact centre a large stone mosque with one big dome and two minarets; around it an open square with a fountain; next to the square a row of eight small market stalls with striped awnings; beyond them, in rings, about thirty small houses with red tiled roofs, the narrow streets all leading to the square. Daylight, green hills behind. Do not show people, animals, vehicles, flags, religious writing or any other writing."),
12: ok_({"A": "Hiçbir yapıyı işleviyle eşlemez; cami konaklama yeri olarak yazılmış.", "C": "Cami ile imaretin işlevini değiştirir; imarette yemek dağıtılır.", "D": "Camiyi doğru eşler, imaret ile kervansarayı değiştirir."},
  "Cami toplu ibadet, imaret yemek dağıtma, kervansaray konaklama yeridir.", "Cami b ile, imaret c ile, kervansaray a ile eşleşir.", "Doğru eşleştirme 1-b, 2-c, 3-a olur."),
13: ok_(None, "Ayete göre Allah'ı anmak kalbe huzur verir.", "'Kalpler ancak Allah'ı anmakla huzur bulur' sözü, kişinin iç dünyasındaki rahatlığı anlatıyor.", "Vurgulanan, iç huzur ve gönül rahatlığıdır.",
  **sec("D", "İnsana iç huzur ve gönül rahatlığı kazandırması", [
    ("İnsana başkalarının haklarını koruma bilinci vermesi", "Dinin başka bir etkisini yazar; bu ayette insanlar arası haklar anlatılmıyor."),
    ("İnsanı akrabalarıyla daha sık görüşmeye yöneltmesi", "'Huzur' sözünü aile huzuru sanır; ayette huzur bulan kalptir."),
    ("İnsanın karşılaştığı sorunları ortadan kaldırması", "Huzuru sorunsuzluk sayar; ayet kalbin rahatlamasından söz ediyor.")])),
14: ok_({"A": "Katı doğru hesaplar, artan yardımlaşmayı insanların uzaklaşması diye yorumlar.", "B": "Etkiyi doğru bulur, bölmeyi yanlış yapar: 45 ÷ 15 = 3.", "D": "Bölmek yerine çıkarır: 45 − 15 = 30; ayrıca konu sanat değildir."},
  "Kat, iki sayının bölümüyle bulunur; Ramazan'daki ortak ibadetler yardımlaşmayı artırır.", "Ramazan ayı 45, önceki ay 15 faaliyet: 45 ÷ 15 = 3.", "3 katıdır ve yardımlaşmanın arttığını gösterir."),
15: ye("KG18", "yabancı öğrencinin günlüğü", "39 ve 40 ile aynı iki kişilik konuşma kalıbı",
  "Değişim programıyla Türkiye'ye gelen Lena günlüğüne şunu yazdı: “Ev sahibim yemeğe “Bismillah” diyerek başlıyor. Beni okula “Allah'a emanet ol” diye uğurluyor. Komşular iyi bir haber alınca “Çok şükür” diyor.”\n\n**Lena'nın yazdıkları, dinin hangi alandaki etkisini göstermektedir?**",
  sec("D", "Dil", [
    ("Sanat", "Etkili sözleri edebiyat eseri sanır; bunlar günlük konuşmada kullanılan sözler."),
    ("Mimari", "Ev ve okul sözcüklerine takılır; günlükte bir yapı anlatılmıyor."),
    ("Ticaret", "Komşu ilişkisini alışveriş sayar; metinde alım satım yok.")]),
  "Din, bir toplumun günlük konuşmasına yerleşen söz ve dilekleri de etkiler.",
  "Lena'nın aktardığı üç örnek de insanların kullandığı sözlerdir: başlarken, uğurlarken ve şükrederken.",
  "Günlük, dinin dile etkisini gösterir."),
16: ok_(None, "Bayramlar, kırgınlıkların giderildiği ve insanların kaynaştığı günlerdir.", "Ali küs olduğu komşusuyla bayram sabahı karşılaşıyor; birinci seçenekte ilk adımı atıp bayramlaşıyor.", "Uygun olan birinci seçenek ve küslüğü bitirme gerekçesidir.",
  **sec("B", "Birinci seçenek; çünkü bayramlar küslükleri bitirme fırsatıdır.", [
    ("İkinci seçenek; çünkü barışmak için iki tarafın da hazır olması gerekir.", "Karşı tarafı beklemeyi doğru bulur; barışma birinin ilk adımıyla başlar."),
    ("İkinci seçenek; çünkü bayramda önce akrabalar ziyaret edilmelidir.", "Ziyaret sırasını düşünür; Ali komşusuyla zaten karşılaşmış durumda."),
    ("Birinci seçenek; çünkü selam vermeyen kişi bayram ikramı alamaz.", "Seçeneği doğru bulur, gerekçeyi ikram beklentisine bağlar.")])),
17: ye("KG17", "iddiayı çürüten örnek", "41 ile aynı D/Y ağacı",
  "Bir münazarada konuşmacı, “Dinin etkisi kişinin iç dünyasında kalır, topluma yansımaz.” dedi. Karşı takım, bu iddiayı çürütecek bir örnek arıyor.\n\n**Karşı takım hangi örneği kullanmalıdır?**",
  sec("B", "Bir köyde hayır için yaptırılan çeşmeden yüz yıldır herkesin yararlanması", [
    ("Ameliyata girecek bir hastanın dua ettikten sonra sakinleşmesi", "Dinle ilgili her örneği yeterli sayar; bu örnek iddiayı destekler."),
    ("Bir gencin inancı sayesinde hayatına yön verecek bir amaç bulması", "Önemli bir etkiyi seçer; anlatılan yine tek kişinin iç dünyasıdır."),
    ("Yakınını kaybeden birinin ahiret inancıyla teselli bulması", "Teselliyi toplumsal destek sanır; kişiye güç veren burada kendi inancıdır.")]),
  "Bir iddia, onun yok saydığı şeyi gösteren örnekle çürütülür.",
  "İddia topluma etki olmadığını söylüyor. Hayır için yapılan çeşme, inancın yüz yıldır bütün köye yarar sağladığını gösterir.",
  "Kullanılması gereken örnek köy çeşmesidir."),
18: ok_(None, "Ayet adaleti, iyiliği ve yakınlara yardımı emreder; fenalık ve azgınlığı yasaklar.", "Tarafları dinleyip kayırmadan karar vermek adaletin gereğidir.", "Ayetteki emirlere uygun olan bu davranıştır.",
  **sec("C", "Anlaşmazlıkta iki tarafı da dinleyip kayırmadan karar vermek", [
    ("Akrabası haksız olsa da onu üzmemek için haklı çıkarmak", "'Yakınlara yardım' emrini kayırma diye anlar; bu, adalet emrine aykırıdır."),
    ("Kendisine iyilik yapanlara iyilik, ötekilere kayıtsızlık göstermek", "İyiliği karşılıklı sayar; ayette iyilik yapmak koşula bağlanmıyor."),
    ("Kendisine haksızlık yapana aynı haksızlıkla karşılık vermek", "Eşit karşılığı adalet sanır; ayet fenalığı yasaklıyor.")])),
19: ye("KG7", "bir kasabanın üç geleneği", "olumsuz kalıp; doğru şık okunmadan bulunuyordu",
  "Bir araştırmacı, aynı kasabada dinin etkisiyle yaşayan üç geleneği not etti.\n\n**Tabloda verilen geleneklerin üçünü de açıklayan etki aşağıdakilerden hangisidir?**",
  sec("D", "Sevinçte de üzüntüde de elindekini başkalarıyla paylaşmayı öğretmesi", [
    ("Yakınını kaybeden insanlara acılı günlerinde destek olmayı öğretmesi", "Yalnız ilk geleneği açıklar; düğün ve hasat acılı günler değildir."),
    ("Topraktan elde edilen üründen her yıl pay ayırmayı öğretmesi", "Yalnız üçüncü geleneği açıklar; cenaze ve düğünde ürün payı yoktur."),
    ("Yaşlıları ziyaret edip onların gönlünü almayı öğretmesi", "Huzurevi sözüne takılır; öteki iki gelenek yaşlılarla ilgili değildir.")]),
  "Ortak bir açıklama, örneklerin tümünü kapsamalıdır.",
  "Cenaze evine yemek, düğün yemeğinden pay ve hasattan pay: üçünde de elindekini başkasına verme var.",
  "Üçünü de açıklayan etki, sevinçte ve üzüntüde paylaşmaktır.",
  lambda: Z.tablo(["Olay", "Gelenek"], [["Cenaze", "Komşular, cenaze evine günlerce yemek götürür."], ["Düğün", "Yemeğin bir bölümü huzurevine gönderilir."], ["Hasat", "Çiftçiler, üründen ihtiyaç sahiplerine pay ayırır."]], baslik="Kasabanın gelenekleri", sol_w=120),
  "Gelenekler yalnız tablodadır.", "tablo"),
20: ok_(None, "Vakıf eserleri, Allah rızası için halkın yararına sunulur.", "Cami, kervansaray, çeşme ve imaretin hepsinde yararlananlar halktan kişiler, hizmet ücretsiz.", "Ortak özellik, hayır için yapılıp herkese açılmalarıdır.",
  g=lambda y: tb3(y, "Vakfiyelerden notlar", ["Yapı", "Kimin yararına?", "Ücret"], [["Cami", "Herkes", "Alınmaz"], ["Kervansaray", "Dini, dili ne olursa olsun bütün yolcular", "3 gün alınmaz"], ["Çeşme", "Yoldan geçen herkes, kuşlar ve öteki hayvanlar", "Alınmaz"], ["İmaret", "Yoksullar, öğrenciler, yolcular", "Alınmaz"]], [92, 232, 84]),
  **sec("A", "Hayır amacıyla yaptırılıp herkesin yararına sunulmaları", [
    ("Yolcuların konaklama ve yemek ihtiyacını karşılamaları", "Kervansaray ve imarete bakar; cami ve çeşmenin işlevi bu değildir."),
    ("Yapımından sonra gelirleriyle kurucusuna kazanç sağlamaları", "Vakfı ticari işletme sanır; tabloda hizmet için ücret alınmadığı yazıyor."),
    ("Şehirlerin merkezinde birbirine bitişik yapılmış olmaları", "Külliyeyle karıştırır; tabloda yapıların yeriyle ilgili bilgi yok.")])),
21: ye("KG9", "komşuluk araştırmasının sorusu", "dört öğrencinin görüş kartı kalıbı",
  "Ravza, “Ramazan ayı, mahallemizde komşuluğu artırıyor mu?” sorusunu araştırıyor. Komşularına bir anket uygulayacak.\n\n**Ravza'nın bu soruya cevap bulabilmesi için ankette hangi soru yer almalıdır?**",
  sec("D", "“Ramazan'da ve öteki aylarda komşularınızla haftada kaç kez görüşüyorsunuz?”", [
    ("“Ramazan'da kaç gün oruç tuttunuz, kaç kez teravih namazına katıldınız?”", "Ramazan'la ilgili soruyu yeterli görür; bu bilgi ibadeti ölçer, komşuluğu değil."),
    ("“Mahallemizde kaç yıldır oturuyorsunuz, kaç komşunuzun adını biliyorsunuz?”", "Komşuluğu ölçer ama Ramazan ile öteki ayları karşılaştırmaz."),
    ("“Ramazan'da komşuluğun arttığını siz de düşünüyor musunuz?”", "Araştırma sorusunu aynen sorar; bu, görüşmeyi değil kişisel kanıyı ölçer.")]),
  "Bir etkinin olup olmadığını anlamak için, o etkinin bulunduğu ve bulunmadığı zamanlar karşılaştırılır.",
  "Komşuluk görüşme sayısıyla ölçülebilir. Ramazan ile öteki aylar aynı soruda karşılaştırılırsa fark görülür.",
  "Ankette iki dönemi karşılaştıran soru yer almalıdır."),
22: ok_({"A": "Osmanlı ile ilgili bir kurum seçer; Divan, devlet işlerinin görüşüldüğü meclistir.", "B": "Toplum yararını meslek dayanışmasıyla karıştırır; lonca esnafın birliğidir.", "C": "Ahlak ve yardımlaşma yönüne bakar; Ahilik mal bağışıyla kurulmaz."},
  "Vakıf, bir malın Allah rızası için süresiz olarak toplum yararına ayrılmasıdır.", "Metinde malın süresiz ayrıldığı ve cami, okul, çeşme gibi eserlerin bu yolla yapıldığı yazıyor.", "Sözü edilen kuruluş vakıftır."),
23: ok_(None, "Bayram ziyaretleri kırgınlıkları giderip insanları yakınlaştırır.", "İlk kutuda ziyaret, son kutuda kardeşliğin güçlenmesi var; aradaki adım gönüllerin alınmasıdır.", "Boş yere kırgınlıkların giderilmesi yazılır.",
  **sec("A", "Kırgınlıklar giderilir ve gönüller alınır.", [
    ("Bayram için evlerde ikramlar hazırlanır.", "Bayramla ilgili başka bir olay yazar; hazırlık ziyaretten önce yapılır."),
    ("Tatilin uzaması için izinler birleştirilir.", "Bayramı tatil olarak düşünür; bu adım kardeşliği açıklamaz."),
    ("Çocuklar topladıkları harçlıkları sayar.", "Bayram geleneğini bilir; harçlık saymak kardeşliğe yol açan adım değildir.")])),
24: ok_({"A": "Kişi farkı olan 30'u yüzde olarak yazar.", "B": "Yalnız ilk yılın artışını hesaplar: (60 − 50) ÷ 50 = %20.", "C": "Artışı başlangıca değil son değere böler: 30 ÷ 80 = %37,5."},
  "Yüzde artış, artan miktarın başlangıç değerine bölünmesiyle bulunur.", "2022'de 50, 2025'te 80 gönüllü: 80 − 50 = 30. 30 ÷ 50 = 0,60.", "Artış %60'tır."),
25: ok_(None, "Hadis, müminleri birbirinin acısını hisseden tek bir vücuda benzetir.", "Bir organ hastalanınca öteki organların da uykusuz kalması, başkasının sıkıntısına ortak olmayı anlatır.", "İlke, sevinci ve acıyı paylaşmaktır.",
  **sec("B", "Bireyler birbirinin sevincine ve acısına ortak olmalıdır.", [
    ("Bireyler hastalıktan korunmak için sağlığına özen göstermelidir.", "Benzetmeyi gerçek bir sağlık öğüdü sanır; hadis toplumsal dayanışmayı anlatır."),
    ("Toplumda her bireyin görevi bir organ gibi belirlenmiş olmalıdır.", "Organların görevine odaklanır; hadiste vurgulanan, acının paylaşılmasıdır."),
    ("Sıkıntı yaşayan bireyler bunu çevresinden gizlemelidir.", "Ötekilerin rahatsız olmasını istemez; hadis bu paylaşmayı övüyor.")])),
26: ok_({"A": "Halka açık ve ücretsiz olmasına bakar; kütüphane kitap verir, imaret yemek.", "B": "Yolcuların da yararlanmasına bakar; oteller ücretlidir ve işlevi konaklamadır.", "D": "Ücretsiz bir hayır olduğu için seçer; su sebili çeşmenin işlevine benzer."},
  "İmaret, ihtiyaç sahiplerine ücretsiz yemek veren hayır kurumudur.", "Kartta sabah ve akşam çorba ile ekmeğin öğrencilere, yoksullara ve yolculara ücretsiz verildiği yazıyor.", "Günümüzdeki benzeri aşevidir."),
27: ok_(None, "Kurban, etin aile, komşu ve ihtiyaç sahipleriyle paylaşılmasıyla toplumsal dayanışma sağlar.", "Tabloda etin üçte biri akraba ve komşuya, üçte biri ihtiyaç sahiplerine ayrılmış.", "Aynı işlevi, vekâletle kesilen kurbanın yoksullara ulaştırılması görür.",
  **sec("B", "Vekâletle kesilen kurban etinin uzaktaki yoksullara ulaştırılması", [
    ("Bayramdan önce büyük marketlerde etin indirimli satılması", "Ucuz etin yoksula yardım olduğunu düşünür; satışta paylaşma yok."),
    ("Kurban etinin derin dondurucuda aylarca saklanması", "Etin değerlendirilmesine bakar; saklamak başkalarıyla paylaşmak değildir."),
    ("Kurbanlık hayvanların internetten seçilip satın alınması", "Kurbanla ilgili yeni bir uygulamayı seçer; bu, alışveriş kolaylığıdır.")])),
28: ok_(None, "Hayrat, Allah rızası için herkesin ücretsiz yararlanmasına sunulan hizmettir.", "Kitabede çeşmeden herkesin, kuşların ve öteki hayvanların içebileceği, para alınmayacağı yazıyor.", "En çok benzeyen, herkese açık su sebilidir.",
  g=lambda y: svgyaz(y, C.afis("Çeşme kitabesi (günümüz Türkçesiyle)", ["Bu çeşmeyi Allah rızası için yaptırdım.", "Yoldan geçen herkes, kuşlar ve öteki hayvanlar ondan içsin.", "Suyu için kimseden para alınmasın; bakım masrafı vakfımdan ödensin."], alt="Hicrî 1190 · Bir hayırsever")),
  **sec("D", "Bir kişinin bahçesinin önüne yoldan geçenler için su sebili koyması", [
    ("Bir kafenin alışveriş yapan müşterilerine ücretsiz su ikram etmesi", "Ücretsiz suya bakar; ikram yalnız müşteriye yapılıyor, herkese açık değil."),
    ("Bir sitenin yöneticisinin site sakinleri için kuyu açtırması", "Ortak kullanımı yeterli görür; sudan site dışındakiler yararlanamıyor."),
    ("Bir firmanın sattığı her şişe su için reklamını yaptığı ormana fidan dikmesi", "Yararlı bir iş olmasına bakar; su satılıyor ve amaç tanıtımdır.")])),
29: ok_({"B": "I'i bulur; ekrandaki ortak değerlerle ilgili bilgiyi okumaz.", "C": "II'yi bulur, III'ü çürüten notu görmez; I de ekranda yazılıdır.", "D": "Üçünü de onaylar; 'iç huzuru bulan çevresine iyilik yapar' notu III'ü çürütür."},
  "Bireydeki olumlu değişim, çevresine davranışıyla topluma yansır.", "I ve II ekrandaki bilgilerden okunuyor. Nota göre iç huzuru bulan kişi çevresine iyilik yapıyor; yani etkiler birbirine bağlı.", "I ve II'ye ulaşılır."),
30: ok_({"B": "Duayı okulla ilişkilendirip toplumsal sayar; II ve IV'teki paylaşmayı atlar.", "C": "III'ü toplumsal sayar, camideki bayramlaşmayı gözden kaçırır.", "D": "Dört örneği de aynı türden görür; III yalnız öğrencinin iç dünyasıyla ilgilidir."},
  "Toplumsal etki, insanlar arasındaki ilişkide; bireysel etki, kişinin iç dünyasında görülür.", "I bayramlaşma, II burs, IV ortak iftar insanları buluşturuyor. III'te öğrenci dua edip kendi rahatlıyor.", "Toplumsal örnekler I, II ve IV'tür."),
31: ye("KG11", "görevlisiz tezgâh", "4 ve 48 ile aynı 'kurala uyulan–uyulmayan yer' karşılaştırması",
  "Bir köy yolunda, başında kimsenin durmadığı bir meyve tezgâhı var. Her poşet 50 TL; alan kişi parayı kutuya bırakıyor. Tezgâhın sahibi üç günün kaydını tuttu.\n\n**Kayıtlar, dinin öğütlediği hangi ahlak ilkesinin yaşandığını nasıl göstermektedir?**",
  sec("D", "Doğruluk; satılan poşet ile kutudaki para her gün birbirini tutmaktadır.", [
    ("Doğruluk; kutudaki para salı günü en yüksek değere ulaşmıştır.", "İlkeyi doğru bulur, kanıtı yanlış seçer; çok para, çok satıştan da olabilir."),
    ("Cömertlik; alıcılar kutuya meyvenin fiyatından fazlasını bırakmıştır.", "Paraları poşet sayısıyla karşılaştırmaz; hiçbir gün fazla para yok."),
    ("Yardımlaşma; tezgâhın sahibi meyveleri ücretsiz dağıtmıştır.", "Başında kimse olmamasını bedava sanır; her poşetin fiyatı 50 TL'dir.")]),
  "Doğruluk, kimse görmese de başkasının hakkını eksiksiz vermektir.",
  "Pazartesi 20 × 50 = 1000, salı 30 × 50 = 1500, çarşamba 16 × 50 = 800. Kutudaki para her gün aynı çıkmış.",
  "Satış ile paranın tutması, alıcıların doğru davrandığını gösterir.",
  lambda: Z.tablo(["Gün", "Alınan poşet", "Kutudaki para"], [["Pazartesi", "20", "1000 TL"], ["Salı", "30", "1500 TL"], ["Çarşamba", "16", "800 TL"]], baslik="Tezgâh kayıtları"),
  "Poşet ve para sayıları yalnız tablodadır.", "tablo"),
32: ok_({"A": "Mahalleleri karıştırır; B'de artış 16 − 12 = 4, A'da 30 − 10 = 20 ailedir.", "C": "Sütunların başlangıç ve bitişine bakar; iki mahallede de Ramazan sütunu daha yüksektir.", "D": "Ramazan'dan sonraki düşüşü Ramazan öncesiyle karıştırır; 20, 10'dan büyüktür."},
  "Değişim, dönemlerin farkıyla; kalıcılık, Ramazan sonrası ile öncesi karşılaştırılarak bulunur.", "A: 10 → 30 → 20; artış 20 ve sonra yine 10'un üstünde. B: 12 → 16 → 12; artış 4 ve sonra eski düzey.", "A'da artış daha fazla ve kalıcıdır."),
33: ok_({"A": "Ebru ile hattı değiştirir; 1. kartta su üzerindeki boya, 2. kartta kalem var.", "B": "Çini ile tezhibi değiştirir; tabak 3. karttadır.", "D": "Hat ile çiniyi değiştirir; kalemle yazı yazılır, tabağa desen işlenir."},
  "Ebru suda, hat kalemle, çini pişmiş toprakta, tezhip kitap sayfasında yapılır.", "1 ebru (a), 2 hat kalemi (b), 3 çini tabak (c), 4 süslü sayfa tezhip (d).", "Doğru eşleştirme 1-a, 2-b, 3-c, 4-d olur."),
34: ok_({"A": "Ev ile okulu değiştirir; değerler ilk olarak ailede öğrenilir.", "C": "Cami ile muhtarlığı değiştirir; toplu ibadet camide yapılır.", "D": "Muhtarlık ve okulu doğru eşler; ev ile camiyi değiştirir."},
  "Her kurumun toplumda kendine özgü bir işlevi vardır.", "Ev: değerlerin ilk öğrenildiği yer (b). Cami: toplu ibadet (d). Okul: bilgi aktarımı (a). Muhtarlık: yerel işler (c).", "Doğru eşleştirme 1-b, 2-d, 3-a, 4-c olur."),
36: ye("KG7", "fotoğraf sergisi", "6, 23 ve 49 ile aynı '?' akış şeması",
  "Belediye, “Takvimde Dinî Günler” adlı bir fotoğraf sergisi açtı. Serginin ilk bölümü Ramazan ayına ayrıldı.\n\n**Hangi fotoğraf bu bölüme konmalıdır?**",
  sec("B", "Sokakta kurulan uzun sofrada iftarı bekleyen komşular", [
    ("Kestikleri kurbanın etini komşularına dağıtan bir aile", "Paylaşmayı Ramazan'a özgü sanır; kurban, Kurban Bayramı'nda kesilir."),
    ("Otobüsün önünde hacı adaylarını uğurlayan mahalleli", "Dinî bir uğurlama olmasına bakar; hac, Ramazan'da yapılmaz."),
    ("Büyük kazanda pişen aşureyi kâselere dolduran gönüllüler", "Birlikte yemek hazırlamayı iftarla karıştırır; aşure Muharrem ayının geleneğidir.")]),
  "Ramazan ayının toplumdaki görünen yönleri oruç, iftar sofraları, fitre ve teravihtir.",
  "İftar, Ramazan'da oruç açma vaktidir. Kurban, hac ve aşure başka dinî günlerle ilgilidir.",
  "Ramazan bölümüne iftar sofrası fotoğrafı konur."),
37: ok_(None, "Külliyeler, camiyi eğitim, yardım ve ticaretle birleştirmiştir.", "Tabloda caminin çevresinde medrese, imaret, sıbyan mektebi, hamam ve çarşı var.", "Cami, ibadetle birlikte sosyal hayatın da merkezidir.",
  **sec("C", "Caminin ibadetin yanında sosyal hayatın da merkezi olması", [
    ("Caminin şehirdeki en eski yapı olarak korunmak istenmesi", "Tarihî değeri neden sayar; tabloda yapıların yapım tarihi yok."),
    ("Çevredeki yapıların camiden daha küçük yapılmasının zorunlu olması", "Resimlerdeki büyüklüğü düşünür; tabloda böyle bir kural bulunmuyor."),
    ("Medrese ve çarşının cami yapılmadan önce kurulmuş olması", "Yapılış sırası uydurur; tablo yapıların işlevini anlatıyor.")])),
38: ye("KG4", "depremden sonra yazılan mektup", "21 ile aynı dört öğrenci kartı kalıbı",
  "Deprem yaşayan bir çocuk, arkadaşına yazdığı mektupta şöyle diyor: “(1) İlk gece komşularımız bize çadırlarını açtı. (2) Cami avlusunda hep birlikte yemek yedik. (3) Uyumadan önce dua edince korkum azalıyor, içim rahatlıyor. (4) Uzak illerden bize koli koli yardım geldi.”\n\n**Mektubun kaçıncı cümlesi dinin bireyin iç dünyasına etkisini anlatmaktadır?**",
  sec("C", "3. cümle", [
    ("1. cümle", "Çocuğun mutlu olduğunu düşünür; cümle komşuların dayanışmasını anlatıyor."),
    ("2. cümle", "Cami sözcüğünü görüp seçer; burada birlikte yemek yeme var."),
    ("4. cümle", "Yardımın sevindirmesini iç huzur sayar; bu, toplumsal yardımlaşmadır.")]),
  "Dinin bireye etkisi; umut, teselli ve huzur gibi duygularda görülür.",
  "3. cümlede çocuk dua ettiğinde korkusunun azaldığını söylüyor. Ötekilerde insanların birbirine desteği var.",
  "Bireyin iç dünyasını 3. cümle anlatır."),
39: ye("KG14", "yurt dışında bayram sabahı", "15 ve 40 ile aynı iki öğrencinin konuşması",
  "Selma'nın dedesi, gençliğinde çalışmak için Almanya'ya gitmişti. Bir bayramı torununa şöyle anlattı: “Namaz için bir yemekhaneyi kiraladık. Farklı şehirlerden gelmiştik, birbirimizi o sabah tanıdık. Sonra hastaları ziyaret eden, cenazelerde yardımlaşan bir dernek kurduk.”\n\n**Metinde dinin toplum hayatındaki hangi etkisi öne çıkmaktadır?**",
  sec("A", "Ortak dinî günlerin insanları kaynaştırıp dayanışmaya yöneltmesi", [
    ("Dinî yapıların, bulundukları şehrin mimarisini değiştirmesi", "Yemekhaneyi yeni bir yapı sanır; metinde bir bina yapılmıyor, kiralanıyor."),
    ("Dinî bilginin okullarda düzenli olarak öğretilmesi", "Derneği eğitim kurumu sayar; dernek ziyaret ve yardımlaşma için kurulmuş."),
    ("Dinî inancın, kişiye yalnızken de iç huzuru vermesi", "Gurbetteki yalnızlığa odaklanır; metinde anlatılan bir araya gelmedir.")]),
  "Bayram gibi ortak dinî günler insanları buluşturur; bu buluşmalar kalıcı dayanışmaya dönüşebilir.",
  "Birbirini tanımayan işçiler bayram sabahı tanışmış, ardından yardımlaşma derneği kurmuş.",
  "Öne çıkan etki, kaynaşma ve dayanışmadır."),
40: ok_({"A": "Dinin bireysel etkisini anlatan ayeti seçer; Ceren farklılıklardan söz ediyor.", "C": "Birlik konusuna yakın bulur; bu ayette farklı topluluklardan söz edilmez.", "D": "Genel bir ahlak ayeti olduğu için seçer; adalet ve iyilik konuşmanın konusu değildir."},
  "Hucurât suresinin 13. ayeti, insanların farklı topluluklara tanışmaları için ayrıldığını bildirir.", "Ceren, farklılıkların insanların birbirini tanıması için olduğunu söylüyor.", "Dayandığı ayet Hucurât suresinin 13. ayetidir."),
41: ye("KG3", "vakıf gelirinin dağılımı", "17 ile aynı D/Y ağacı",
  "Bir vakfiyeye göre vakfın yıllık geliri dört ayrı işe harcanıyordu. Gelirin dağılımı grafikte akçe olarak gösterilmiştir.\n\n**Grafiğe göre vakfın gelirini kullanmasıyla ilgili hangi yargı doğrudur?**",
  sec("C", "Yemeğe ayrılan pay, öteki üç payın toplamına eşittir.", [
    ("Gelirin tamamı insanların ihtiyaçları için ayrılmıştır.", "Kuş yemi payını atlar; vakıf hayvanlar için de 100 akçe ayırmıştır."),
    ("Eğitime ayrılan pay, yemeğe ayrılan paydan fazladır.", "Payları karşılaştırırken yanılır; öğrenciler 300, yemek 600 akçedir."),
    ("Yolculara ayrılan pay, kuşlara ayrılan payın üç katıdır.", "Bölmeyi yanlış yapar: 200 ÷ 100 = 2, yani iki katıdır.")]),
  "Vakıflar gelirini yemek, eğitim ve konaklama gibi işlere, hatta hayvanların bakımına ayırırdı.",
  "Yemek 600 akçe. Öğrenciler, yolcular ve kuşlar: 300 + 200 + 100 = 600.",
  "Yemek payı öteki üç payın toplamına eşittir.",
  lambda: C.sutun(["Yemek", "Öğrenciler", "Yolcular", "Kuş yemi"], {"Akçe": [600, 300, 200, 100]}, "Akçe", ymax=700, adim=100),
  "Payların büyüklüğü yalnız grafiktedir.", "grafik"),
42: ye("KG8", "cenaze ve doğum günü", "16 ile aynı yol ayrımı şeması",
  "Deniz, cumartesi akşamı evde kalabalık bir doğum günü kutlaması planladı. Cumartesi sabahı alt kattaki komşularının vefat ettiğini öğrendi.\n\n**Dinin komşu hakkıyla ilgili öğütlerine en uygun davranış aşağıdakilerden hangisidir?**",
  sec("D", "Kutlamayı erteleyip komşularına başsağlığına gitmek", [
    ("Müziği kısıp kutlamayı erken saatte bitirmek", "Gürültüyü sorun sanır; acılı komşunun yanında kutlama yapılmış olur."),
    ("Kutlamadan önce cenaze evinden izin istemek", "İzin almayı saygı sayar; acılı aileyi bir de karar vermek zorunda bırakır."),
    ("Kutlamayı yapıp başsağlığına ertesi gün gitmek", "Başsağlığını yeterli görür; komşunun acısını en ağır gününde görmezden gelir.")]),
  "Komşu hakkı, komşunun acısını paylaşmayı ve onu incitmemeyi gerektirir.",
  "Aynı binada bir cenaze var. Kutlama başka gün yapılabilir, komşunun acısına ortak olmak ise ertelenemez.",
  "En uygun davranış, kutlamayı erteleyip başsağlığına gitmektir."),
43: ye("KG10", "huzurevine gelen ziyaretçiler", "24 ile aynı aşevi grafiği",
  "Bir huzurevi, üç farklı haftada gelen ziyaretçilerin sayısını kaydetti. Müdür, dinî günlerin yaşlılara ilgiyi artırdığını gösteren bir haber başlığı yazacak.\n\n**Grafikteki bilgilere uygun başlık aşağıdakilerden hangisidir?**",
  sec("C", "“Bayramda gelenler, öteki iki haftanın toplamını aştı”", [
    ("“Ramazan'da gelenler, bayramda gelenlerin yarısını buldu”", "150'nin yarısını hesaplamaz; yarısı 75'tir, Ramazan'da 60 kişi gelmiştir."),
    ("“Ramazan'da ziyaretçi sayısı olağan haftanın üç katına çıktı”", "Katı yanlış bulur: 60 ÷ 30 = 2, yani iki katıdır."),
    ("“Üç haftada huzurevine iki yüz on ziyaretçi geldi”", "Olağan haftayı toplama katmaz: 60 + 150 = 210; toplam 240'tır.")]),
  "Başlıktaki bilgi, grafikteki sayılardan hesaplanarak doğrulanabilmelidir.",
  "Olağan 30, Ramazan 60, bayram 150. 30 + 60 = 90 ve 150 > 90.",
  "Bayramdaki sayının öteki iki haftanın toplamını aştığını söyleyen başlık doğrudur.",
  lambda: C.sutun(["Olağan hafta", "Ramazan'da bir hafta", "Bayram haftası"], {"Ziyaretçi": [30, 60, 150]}, "Ziyaretçi sayısı", ymax=180, adim=30),
  "Haftalara göre ziyaretçi sayıları yalnız grafiktedir.", "grafik"),
44: ok_(None, "Ayet, inananların ayrılığa düşmeyip birlikte hareket etmesini ister.", "Komşular iki gruba ayrılmış ve konuşmuyor. Ayetteki 'hep birlikte' öğüdü önce konuşmayı gerektirir.", "Yapılması gereken, bir araya gelip ortak karar almaktır.",
  **sec("A", "Bir araya gelip konuşarak ortak bir karar almak", [
    ("Bahçeyi ikiye bölüp her yarısını bir gruba bırakmak", "Kavgayı bitirmeyi yeterli sayar; bölmek ayrılığı kalıcı hâle getirir."),
    ("Kalabalık olan grubun isteğini tartışmadan uygulamak", "Çokluğu haklılık sayar; konuşmadan alınan karar öteki grubu dışlar."),
    ("Konu unutulana kadar bahçeye dokunmamak", "Beklemeyi barış sanır; komşular yine konuşmuyor.")])),
45: ok_(None, "Hadise göre Müslüman, sözüyle ve davranışıyla kimseye zarar vermeyen kişidir.", "'Elinden ve dilinden emin olmak', o kişiden zarar gelmeyeceğine güvenmek demektir.", "Öne çıkan ilke, zarar vermemek ve güvendir.",
  **sec("A", "İnsanların birbirine zarar vermemesi, güvenin oluşması", [
    ("İnsanların birbirini sürekli uyarması, hatanın azalması", "'Dil' sözcüğünü öğüt vermek diye anlar; hadis zarar vermemeyi anlatır."),
    ("İnsanların el emeğiyle geçinmesi, çalışmanın artması", "'El' sözcüğünü çalışmak diye anlar; konu başkasına zarar vermemektir."),
    ("İnsanların aynı dili konuşması, anlaşmanın kolaylaşması", "'Dil' sözcüğünü konuşulan dil sanır; hadiste söz ve davranış anlatılıyor.")])),
46: ok_(None, "Hadis, kardeşine yardım edenin Allah'ın yardımını göreceğini bildirir.", "Okulda depremzedeler için kampanya var. Hadis, imkânı ölçüsünde bu yardıma katılmaya özendirir.", "Beklenen, gücü ölçüsünde destek olmaktır.",
  **sec("C", "Gücü ölçüsünde kampanyaya katılıp destek olmak", [
    ("Yardım için ailesinin karar vermesini beklemek", "Yardımı büyüklere bırakır; öğrenci de harçlığı ya da emeğiyle katılabilir."),
    ("Kampanyaya en çok bağış yapan sınıf olmaya çalışmak", "Yardımı yarış hâline getirir; hadiste ölçü kardeşinin yardımında olmaktır."),
    ("Kendi başına bir afet gelirse yardım göreceğini hesaplamak", "Karşılığı insanlardan bekler; hadis Allah'ın yardımından söz ediyor.")])),
47: ok_(None, "Hadis, komşusunun durumundan habersiz kalmayı uyarır.", "Yaşlı komşu birkaç gündür görünmüyor; ihtiyacı olabilir. Ayşe Hanım bunu ancak sorarak öğrenebilir.", "Yapılması gereken, ziyaret edip ihtiyacını sormaktır.",
  **sec("A", "Komşusunu ziyaret edip ihtiyacını sormak", [
    ("Komşusunun yardım istemesini beklemek", "İstenmeden sormayı rahatsızlık sayar; hadis komşuyu gözetmeyi ister."),
    ("Komşusunun çocuklarının geleceğini düşünmek", "Sorumluluğu aileye bırakır; hadis doğrudan komşuya sesleniyor."),
    ("Komşusunun durumunu apartman grubuna yazmak", "Duyurmayı ilgi sayar; önce kapısını çalıp durumunu öğrenmek gerekir.")])),
48: ye("KG15", "sitenin yıllık giderleri", "4 ve 31 ile aynı kurala uyulan–uyulmayan yer karşılaştırması",
  "Bir sitede son bir yılda ortak eşyalar izinsiz alınmaya, ödünç verilenler geri getirilmemeye başladı. Yönetim, iki yılın giderlerini karşılaştırdı.\n\n**Tabloya ve metne göre bu değişim siteyi nasıl etkilemiştir?**",
  sec("B", "Birbirinin hakkı gözetilmeyince ortak yarar için ayrılan para güvenliğe kaymıştır.", [
    ("Güvenliğe ayrılan para arttığı için bahçe ve oyun alanına ayrılan para da artmıştır.", "Bütün giderlerin arttığını varsayar; bu kalem 40 bin TL'den 15 bin TL'ye düşmüştür."),
    ("Toplam gider aynı kaldığı için sitede yaşayanlar bu durumdan etkilenmemiştir.", "Toplamları hesaplamaz: ilk yıl 50, ikinci yıl 75 bin TL'dir."),
    ("Güvenlik önlemleri alındığı için komşular arasındaki güven eskisinden daha çok artmıştır.", "Kamerayı güven sayar; önlem, güven azaldığı için alınmıştır.")]),
  "Doğruluk ve emanete sahip çıkma gibi ilkeler zayıflayınca, toplum güvensizliğin bedelini öder.",
  "Güvenlik 10 bin TL'den 60 bin TL'ye çıkmış, bahçe ve oyun alanı 40 bin TL'den 15 bin TL'ye inmiş.",
  "Ortak yarara ayrılan para güvenliğe kaymıştır.",
  lambda: Z.tablo(["Gider", "Önceki yıl", "Bu yıl"], [["Kamera, kilit, bekçi", "10 bin TL", "60 bin TL"], ["Bahçe ve oyun alanı", "40 bin TL", "15 bin TL"]], baslik="Sitenin yıllık giderleri", sol_w=220),
  "Giderlerin nasıl değiştiği yalnız tablodadır.", "tablo"),
49: ye("KG12", "trafik ışığı benzetmesi", "6, 23 ve 36 ile aynı '?' akış şeması",
  "Öğretmen, “Dinin öğütlediği ahlak ilkeleri, kalabalık bir kavşaktaki trafik ışıkları gibidir.” dedi.\n\n**Bu benzetmeye göre ışıkların sönmesi toplumda hangi duruma karşılık gelir?**",
  sec("B", "Hakların çiğnenmesine ve güvenin azalmasına", [
    ("İnsanların ibadet için bir araya gelmesine", "Kalabalık kavşağı toplu ibadete benzetir; soruda ilkelerin ortadan kalkması var."),
    ("İnsanların daha özgür ve rahat yaşamasına", "Işıksız kavşakta herkesin geçebileceğini düşünür; kaza ve karmaşa olur."),
    ("İnsanların başka şehirlere göç etmesine", "Araçların yola devam etmesine takılır; benzetme yolculuğu değil düzeni anlatır.")]),
  "Benzetmede ışıklar ahlak ilkelerini, araçlar bireyleri, kavşaktaki düzen toplum düzenini anlatır.",
  "Işıklar sönünce kimin geçeceği belli olmaz, sürücüler birbirinin hakkını çiğner. İlkeler kalkınca toplumda da aynısı olur.",
  "Bu durum, hakların çiğnenmesi ve güvenin azalmasıdır."),
50: ok_({"A": "Bireyin iç dünyasıyla ilgili ifadeyi toplumsal sayar; umut kişinin duygusudur.", "B": "Yardım eden kişiyi düşünür; ifadede toplumda artan yardımlaşma anlatılıyor.", "D": "Birliği kişisel bir duygu sanır; birlik insanlar arasındaki bağdır."},
  "Kurumlar toplumun ihtiyacı için kurulur; bu yüzden toplumsal etkidir.", "Nehir, 'Vakıf kurumlarını oluşturur' ifadesini bireye etkiler sütununa yazmış. Öteki ifadeler yerinde.", "Yanlış sütundaki ifade vakıflarla ilgili olandır."),
}
O = {
1: oy(("Kutulara gelmesi gereken kavramları yazınız.", "Üst kutu (dış halka): toplum. Orta kutu (kalp): birey. Alt kutu (orta halka): aile (her biri 1 puan).", 3, (2, "Doğru yazılan her kavram 1 puandır; aile ile toplumun yerini değiştiren cevap 1 puan alır.")),
  ("Dinin etkisinin bireyden topluma nasıl genişlediğini bir örnekle açıklayınız.", "Dürüstlüğü benimseyen kişi bunu ailesinde yaşar, çocuklarına öğretir; dürüst aileler çoğaldıkça toplumda güven artar." + K, 6, (3, "Bireyden aileye geçişi anlatıp topluma ulaşan etkiyi yazmayan cevap 3 puan alır."))),
2: oy(("Her başlık için ikişer örnek yazınız.", "Bireye: iç huzur, umut ve sabır, hayata anlam, sorumluluk bilinci. Topluma: yardımlaşma, birlik, ortak ahlak kuralları, kurumlar ve sanat (her biri 2 puan)." + K, 8, (4, "Doğru yazılan her örnek 2 puandır; yalnız bir başlığı tamamlayan cevap 4 puan alır.")),
  ("Bireye etkilerden birinin topluma nasıl yansıyabileceğini açıklayınız.", "İç huzuru olan kişi çevresine sabırlı ve hoşgörülü davranır; bu da toplumda huzuru artırır." + K, 4, (2, "Bireysel etkiyi yazıp başkalarına nasıl yansıdığını açıklamayan cevap 2 puan alır."))),
3: oy(("Ayette vurgulanan, dinin birey üzerindeki etkisini yazınız.", "Allah'ı anmanın kalbe huzur vermesi, yani iç huzuru.", 4, (2, "\"İnsanı mutlu eder\" gibi Allah'ı anmakla ilişkilendirilmemiş cevap 2 puan alır.")),
  ("Bu etkinin bir öğrencinin günlük hayatına nasıl yansıyabileceğini örneklendiriniz.", "Taşındığı şehirde kendini yalnız hisseden öğrenci dua edip rahatlar, yeni arkadaşlar edinmek için kendinde güç bulur." + K, 5, (3, "Örneği yazıp öğrencinin davranışındaki değişimi belirtmeyen cevap 3 puan alır."))),
4: oy(("Örnekleri “bireye etkisi” ve “topluma etkisi” olarak iki gruba ayırınız.", "Bireye: 1, 3, 5. Topluma: 2, 4, 6 (her doğru yerleştirme 1 puan).", 6, (5, "Doğru yerleştirilen her örnek 1 puandır; bir örneği yanlış gruba yazan cevap 5 puan alır.")),
  ("Topluma etki örneklerinden birinin toplumsal birliğe katkısını açıklayınız.", "İftar sofraları, birbirini tanımayan komşuları aynı sofrada buluşturur; tanışan insanlar zor günlerinde birbirine destek olur." + K, 3, (1, "\"Birliği artırır\" yazıp bunun nasıl olduğunu açıklamayan cevap 1 puan alır."))),
5: oy(("Öğretmenin bu benzetmeyle anlatmak istediği düşünceyi yazınız.", "Ortak ahlak kurallarına uyulan toplumda düzen olur; uyulmayan toplumda karmaşa ortaya çıkar." + K, 5, (2, "Yalnız ayakkabıların düzenini anlatıp toplumla bağ kurmayan cevap 2 puan alır.")),
  ("Dinin öğütlediği iki ahlak ilkesi yazıp birinin toplum düzenini nasıl sağladığını açıklayınız.", "Doğruluk, adalet, emanete sahip çıkma ya da başkasının hakkına saygı (her biri 1 puan). Emanete sahip çıkılırsa insanlar eşyasını güvenle bırakır, tartışmalar azalır (2 puan)." + K, 4, (2, "İki ilkenin adını yazıp açıklama yapmayan cevap 2 puan alır.")),
  istem="Two panels side by side separated by a thin vertical line, the same school entrance hall with a wooden shoe rack and a doormat. Left panel: about ten pairs of children's shoes scattered over the floor, some upside down, blocking the doorway, the rack empty. Right panel: the same ten pairs placed neatly side by side on the rack, the floor and the doorway clear. Do not show people, feet, bags or any writing. Leave an empty white strip under each panel."),
6: oy(("Resimlerdeki gelenekleri adlandırınız.", "I: iftar sofrası. II: bayramlaşma ya da bayram ikramı. III: kurban (her biri 1 puan).", 3, (2, "Doğru adlandırılan her gelenek 1 puandır; \"Ramazan\" ya da \"bayram\" gibi yalnız zamanını yazan cevap o gelenek için puan alamaz.")),
  ("Bu geleneklerin ayette öğütlenen birlik anlayışına katkısını açıklayınız.", "İftarda ve bayramda insanlar buluşur, küslükler biter; kurban eti paylaşılır. Böylece insanlar ayetteki gibi 'hep birlikte' hareket eder." + K, 7, (4, "Geleneklerin yararını yazıp ayetteki birlik öğüdüyle bağ kurmayan cevap 4 puan alır."))),
7: oyy("KG3", "zor zamanda güç kaynağı anketi", "test 14 ile aynı gönüllü faaliyet grafiği",
  "Bir dergi 200 okuruna, “Zor bir gün yaşadığınızda size en çok ne güç verir?” diye sordu. Her okur bir cevap seçti.",
  ("“Dua ve ibadet” diyenlerin yüzdesini hesaplayınız.", "90 ÷ 200 = 0,45; yani %45.", 3, (1, "Doğru oranı kurup (90/200) yüzdeye çeviremeyen cevap 1 puan alır.")),
  ("Bu sonucu dinin birey üzerindeki etkisi açısından yorumlayınız.", "Okurların en büyük bölümü zorlukta dua ve ibadetten güç alıyor; din insana umut, sabır ve teselli veriyor." + K, 4, (2, "Yalnız sayıyı tekrarlayan ya da yalnız etkiyi yazan cevap 2 puan alır.")),
  ("“Aile desteği diyenler dinden etkilenmemiştir.” sonucunun çıkarılıp çıkarılamayacağını açıklayınız.", "Çıkarılamaz. Her okur yalnız bir cevap seçti; ayrıca aile içinde destek olmak da dinin öğütlediği bir davranıştır." + K, 4, (2, "\"Çıkarılamaz\" yazıp nedenini eksik açıklayan cevap 2 puan alır.")),
  g=lambda: C.sutun(["Dua ve ibadet", "Aile desteği", "Arkadaşlar", "Hobiler"], {"Okur": [90, 60, 30, 20]}, "Okur sayısı", ymax=100, adim=20),
  gi="Cevapların sayıları yalnız grafiktedir.", uy="grafik"),
9: oy(("Mert'in düşüncesindeki hatayı yazınız.", "Dinin toplumsal yönünü yok saymaktadır. Din yardımlaşma, bayramlar, ortak ahlak kuralları ve kurumlarla toplumu da etkiler." + K, 4, (2, "\"Din toplumu da etkiler\" yazıp hiçbir alan belirtmeyen cevap 2 puan alır.")),
  ("Mert'in görüşünü düzeltmek için iki somut örnek veriniz.", "Vakıfların yaptırdığı çeşme ve imaretler, Ramazan'da kurulan iftar sofraları, bayramlaşma, cami merkezli şehir düzeni (her biri 3 puan)." + K, 6, (3, "Bir somut örnek veren ya da ikinci örneği bireysel etkiden seçen cevap 3 puan alır."))),
10: oy(("Kartlardaki yapıların adlarını yazınız.", "Cami, kervansaray, çeşme (sebil), imaret (her biri 1 puan).", 4, (3, "Doğru yazılan her yapı 1 puandır; kervansaray ile imareti karıştıran cevap 2 puan alır.")),
  ("Bu yapıların çoğunun vakıflar aracılığıyla yaptırılmasının toplum hayatına katkısını açıklayınız.", "Vakıflar ibadet, konaklama, su ve yemek gibi ihtiyaçları ücretsiz karşılamış; yardımlaşmayı kişilere bağlı kalmadan sürdürüp dayanışmayı güçlendirmiştir." + K, 6, (3, "Yapıların işlevlerini yazıp vakıfla sürekli ve ücretsiz oluşuna değinmeyen cevap 3 puan alır."))),
11: oyy("KG12", "müzede üç nesne", "her birimde yinelenen 'hatalı notları bul' kalıbı",
  "Bir müzenin “Dinin Kültürümüzdeki İzleri” salonunda üç nesne sergileniyor. Nesnelerin tanıtım bilgileri tabloda verilmiştir.",
  ("Nesnelerden ikisini seçip dinin toplum hayatında hangi alanı etkilediğini yazınız.", "Hat levhası: sanat. Kuş evi: mimari ve hayvanlara merhamet. Mahya: Ramazan gelenekleri ve şehir hayatı (her biri 3 puan).", 6, (3, "Bir nesneyi doğru alanla açıklayan ya da iki nesneyi yalnız betimleyen cevap 3 puan alır.")),
  ("Binaların duvarına kuş evi yapılmasının dinin hangi öğüdünü yansıttığını açıklayınız.", "Canlılara merhamet etmeyi yansıtır. İnsanlar yaptıkları binada kuşların barınmasını da düşünmüştür." + K, 3, (1, "\"Güzel görünsün diye\" ya da yalnız \"iyilik\" yazan cevap 1 puan alır.")),
  ("Bugün yapılacak bir okul binasına aynı anlayışla ekleyebileceğiniz bir öge önerip nedenini yazınız.", "Bahçe duvarına kediler ve kuşlar için su kabı konabilir; böylece canlılar yazın susuz kalmaz, öğrenciler merhameti her gün görür." + K, 3, (1, "Ögeyi yazıp nedenini açıklamayan cevap 1 puan alır.")),
  g=lambda: Z.tablo(["Nesne", "Tanıtım bilgisi"], [["Hat levhası", "Bir ayetin güzel yazıyla yazıldığı, çerçeveli levha"], ["Kuş evi", "Taş binaların dış duvarına kuşlar barınsın diye yapılan küçük ev"], ["Mahya", "Ramazan'da iki minare arasına ışıklarla yazılan yazı"]], baslik="Salondaki nesneler", sol_w=150),
  gi="Nesnelerin tanıtım bilgileri yalnız tablodadır.", uy="tablo"),
14: oyy("KG13", "sitenin ortak alanları", "8.2.3 ve 8.2.5 ile aynı X ve Y mahallesi karşılaştırması",
  "Yeni yapılan 300 haneli bir sitede ortak alanlar için 500 bin TL ayrıldı. Sakinler, komşuların birbirini tanımadığından yakınıyor. Öneriler ve maliyetleri tabloda verilmiştir.",
  ("Bütçeyi aşmadan yapılabilecek en az iki alan seçip toplam maliyetini hesaplayınız.", "Mescit ve ortak mutfak: 250 + 150 = 400 bin TL. Mescit, ortak mutfak ve çocuk parkı: 500 bin TL. 500 bin TL'yi aşmayan her seçim kabul edilir.", 3, (1, "Bütçeyi aşan ya da toplamı hesaplanmayan bir seçim 1 puan alır.")),
  ("Seçiminizin komşular arasındaki birliği nasıl güçlendireceğini, dinin toplumdaki etkisinden yararlanarak açıklayınız.", "Mescitte komşular namazda buluşur, tanışır. Ortak mutfakta iftar hazırlanır, cenaze evine yemek yapılır; böylece dayanışma artar." + K, 6, (3, "Yalnız bir alanın katkısını açıklayan ya da dinle bağ kurmadan \"tanışırlar\" yazan cevap 3 puan alır.")),
  ("Seçmediğiniz bir alanı isteyen komşunuza, onu da gözeten bir cevap yazınız.", "“Otopark da ihtiyaç; ama önce birbirimizi tanıyacağımız bir yer kuralım, gelecek yılın bütçesinde otoparkı birlikte planlayalım.” Saygılı ve gerekçeli her cevap kabul edilir.", 3, (1, "Gerekçe göstermeden isteği reddeden cevap 1 puan alır.")),
  g=lambda: Z.tablo(["Öneri", "Maliyet"], [["Mescit", "250 bin TL"], ["Ortak mutfak", "150 bin TL"], ["Kapalı otopark", "300 bin TL"], ["Çocuk parkı", "100 bin TL"]], baslik="Ortak alan önerileri"),
  gi="Önerilerin maliyetleri yalnız tablodadır.", uy="tablo"),
15: oy(("Hadis ve ayetin toplum hayatına ilişkin ortak mesajını kendi cümlelerinizle yazınız.", "İnsanlar farklılıklarına rağmen birbirini tanımalı, sevmeli ve birbirinin derdine ortak olmalıdır." + K, 6, (3, "Yalnız ayetteki tanışmayı ya da yalnız hadisteki dayanışmayı yazan cevap 3 puan alır.")),
  ("Bu mesajı okulunuzda uygulamak için yapabileceğiniz iki davranış yazınız.", "Başka şehirden gelen arkadaşı oyuna katmak; hastalanan arkadaşına ders notlarını götürmek (her biri 2 puan)." + K, 4, (2, "Bir davranış yazan cevap 2 puan alır; \"herkesi sevmek\" gibi genel ifadeler puan almaz."))),
}
T[7]["kok"] = "Dinin bireye ve topluma etkilerini sınıflandıran Esra, bir tablo hazırladı; bireye etkiler sütununda bir satırı boş bıraktı.\n\n**Esra'nın boş bıraktığı satıra hangi etki uygundur?**"
