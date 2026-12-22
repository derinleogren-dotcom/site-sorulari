# Din 8 · 8.2.4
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
def simge13():
    """O13: solda dört simge (terazi, kuyu, ağaçlar, çatlak bina), sağda kavramlar"""
    k = C.KOYU; o = ""
    for i, s in enumerate(["Kavmin helak edilmesi", "Eyke halkının yurdu", "Ölçü ve tartıda hile", "?"]):
        y = 8 + i * 74
        o += f'<rect x="22" y="{y}" width="150" height="66" rx="6" fill="#fff8e6" stroke="#c9b06a" stroke-width="1.4"/>'
        o += C.kutu(248, y, 164, 66, s, 22 if s == "?" else 12.5, C.KIRA if s == "?" else C.ACIK, C.KIR if s == "?" else C.ANA, True, C.KIR if s == "?" else k)
        o += f'<circle cx="182" cy="{y + 33}" r="3.5" fill="{k}"/><circle cx="238" cy="{y + 33}" r="3.5" fill="{k}"/><rect x="8" y="{y + 4}" width="26" height="22" rx="4" fill="#fff" stroke="{k}"/>' + C.t(21, y + 20, str(i + 1), 12.5, b=True, c=k)
    # 1 terazi
    o += f'<path d="M97 18V64M82 66H112M66 26H128" stroke="{k}" stroke-width="3.5" fill="none"/>' + "".join(f'<path d="M{x} 26L{x - 13} 48M{x} 26L{x + 13} 48" stroke="#6b7a82" stroke-width="1.3"/><path d="M{x - 16} 48h32a16 9 0 0 1 -32 0z" fill="#9fc6d4" stroke="{k}"/>' for x in (66, 128))
    # 2 kuyu
    o += '<path d="M76 94V126M118 94V126" stroke="#6b4420" stroke-width="4"/><path d="M68 97L97 86L126 97z" fill="#b4442f" stroke="#6b2a1d"/><path d="M74 104H120" stroke="#6b4420" stroke-width="3"/><path d="M97 104V114" stroke="#55534a" stroke-width="1.5"/><path d="M91 113h12l-2 10h-8z" fill="#8fa5ad" stroke="#44525a"/><rect x="68" y="125" width="58" height="19" fill="#b9b3a4" stroke="#55534a"/><path d="M68 134H126M82 125V134M97 134V144M112 125V134" stroke="#55534a"/>'
    # 3 ağaçlar
    o += "".join(f'<rect x="{x - 3}" y="{y}" width="6" height="{214 - y}" fill="#8a5a33" stroke="#5b3a1e" stroke-width=".8"/><circle cx="{x}" cy="{y - 9}" r="{r}" fill="{f}" stroke="#234d20"/>' for x, y, r, f in ((58, 194, 15, "#5c9a4a"), (138, 194, 15, "#5c9a4a"), (78, 190, 17, "#3f7f3a"), (118, 190, 17, "#3f7f3a"), (98, 187, 18, "#5c9a4a"))) + '<path d="M44 214H152" stroke="#6b8f3f" stroke-width="3"/>'
    # 4 çatlak bina: tek, kalın ve koyu çatlak
    o += '<g><path d="M72 238H122V290H72z" fill="#e9dcc0" stroke="#4d3118" stroke-width="2"/>' + "".join(f'<rect x="{x}" y="{y}" width="9" height="9" fill="#7d94a0" stroke="#4d3118"/>' for x in (77, 108) for y in (244, 259, 274)) + '<path d="M95 237L101 237L98 250L106 259L95 270L103 280L96 291L91 291L96 280L88 270L98 259L90 250z" fill="#1d1208"/><path d="M98 259L112 256M95 270L82 272" stroke="#1d1208" stroke-width="2.2"/><path d="M58 291l7 -8 9 8zM118 291l9 -10 9 10zM134 291l5 -5 6 5z" fill="#b7a688" stroke="#4d3118"/><path d="M50 291H148" stroke="#4d3118" stroke-width="2"/></g>'
    return C.svg(420, 304, o)
BT = [8, 27, 42, 44]
BO = [10, 12]
T = {
1: ok_({"A": "Kutsal şehir olarak bilinen Kudüs'ü seçer; ekrandaki Hz. Şuayb bilgisini kullanmaz.", "C": "Hicaz'da bulunduğu için seçer; Taif halkına gönderilen peygamber Hz. Şuayb değildir.", "D": "Eski bir şehir olmasına bakar; Babil Mezopotamya'dadır, bu yolun üzerinde değildir."},
  "Hz. Şuayb, Mısır ile Hicaz arasındaki ticaret yolunda bulunan Medyen halkına gönderilmiştir.", "Ekranda durağın Mısır ile Mekke arasında olduğu ve halkına Hz. Şuayb'ın gönderildiği yazıyor.", "Adı gizlenen şehir Medyen'dir."),
2: ye("KG16", "ayetin iki emri ve iki tutanak", "8, 22, 27 ve 44 ile aynı eksik tartım tablosu",
  "Zabıta, bir ilçe pazarında iki olay için tutanak tuttu. Hz. Şuayb kavmine şöyle seslenmiştir: " + AYET.ARAF85 + "\n\n**Tutanaklardaki olaylar, ayetteki hangi uyarılara aykırıdır?**",
  sec("A", "1: Ölçüyü ve tartıyı tam yapma – 2: Bozgunculuk etmeme", [
    ("1: Bozgunculuk etmeme – 2: Ölçüyü ve tartıyı tam yapma", "İki uyarıyı ters eşleştirir; gizli ağırlık tartıyla, yol kesme düzenle ilgilidir."),
    ("1: Ölçüyü ve tartıyı tam yapma – 2: Ölçüyü ve tartıyı tam yapma", "Pazarda geçtiği için iki olayı da tartı hilesi sayar; ikincide tartım yok."),
    ("1: Bozgunculuk etmeme – 2: Bozgunculuk etmeme", "İki olayı da genel olarak kötülük diye okur; ayetteki tartı uyarısını kullanmaz.")]),
  "Ayette ölçü ve tartıyı tam yapma, insanların malını eksiltmeme ve bozgunculuk etmeme uyarıları vardır.",
  "1. olayda teraziye gizli ağırlık konmuş; bu tartı hilesidir. 2. olayda yol kesilip insanlar korkutulmuş; bu, düzeni bozmaktır.",
  "1. olay ölçü ve tartı, 2. olay bozgunculuk uyarısına aykırıdır.",
  lambda: Z.tablo(["Tutanak", "Olay"], [["1", "Satıcı, terazinin kefesinin altına gizlice ağırlık yapıştırmış."], ["2", "Üç kişi, pazara mal getiren kamyonların yolunu kesip para istemiş."]], baslik="Zabıta tutanakları", sol_w=110),
  "Eşleştirilecek olaylar yalnız tutanak tablosundadır.", "belge"),
3: ok_(None, "Ayetler, kendi hakkını tam alıp başkasınınkini eksik verenleri kınar.", "Tüccar alırken ölçeği ağzına kadar doldurup 12 kg almış, satarken üç parmak boş bırakıp 10 kg vermiş.", "Tüccarın davranışı ayette kınanan davranışın aynısıdır.",
  **sec("A", "Hakkını tam alıp başkasınınkini eksik verdiği için ayette kınananlara benzer.", [
    ("Alırken de satarken de aynı kabı kullandığı için ölçüde eşit davranmıştır.", "Kabın aynı olmasına bakar; doldurulan miktarların 12 kg ve 10 kg olduğunu atlar."),
    ("Az ürünle çok kazanmayı başardığı için tutumlu bir tüccar örneğidir.", "Kazancı başarı sayar; kazanç müşterinin hakkından alınmıştır."),
    ("Yaptığı işi defterine açıkça yazdığı için ayetteki uyarının dışında kalır.", "Deftere yazmayı dürüstlük sanır; müşteri eksik aldığını bilmiyor.")])),
4: ok_(None, "Hadis, alışverişte her türlü aldatmayı yasaklar.", "Bildirimlerde gizlenen çürük ürün, eksik tartım ve görünmeyen terazi var. Üçü de müşteriyi yanıltıyor.", "Satıcı doğru tartmalı ve kusuru gizlememelidir.",
  **sec("B", "Ürünü müşterinin gördüğü yerde doğru tartmalı, kusurunu söylemelidir.", [
    ("Çürük elmaları ayırmalı, teraziyi ise bulunduğu köşede bırakmalıdır.", "Tek şikâyeti çözer; eksik tartım ve görünmeyen terazi sürer."),
    ("Şikâyet eden müşterilere indirim yapmalı, satış düzenini korumalıdır.", "Şikâyeti susturmayı yeterli görür; öteki müşteriler aldatılmaya devam eder."),
    ("Fiyatları düşürmeli, tartılan ürünün eksik olabileceğini düşünmelidir.", "Ucuzluğun eksik tartımı telafi ettiğini sanır; müşteri yine yanıltılır.")])),
5: ok_({"A": "Tablonun ilk satırında verilen kavmi seçer; Lût kavminin peygamberi Hz. Lût'tur.", "B": "Kum tepelerinde yaşayan kavmi seçer; Ad kavmine Hz. Hûd gönderilmiştir.", "C": "Kayalara ev oyan kavmi seçer; Semûd kavmine Hz. Salih gönderilmiştir."},
  "Hz. Şuayb Medyen halkının yanında Eyke halkını da uyarmıştır; Eyke, sık ağaçlık yer demektir.", "Boş satırda yer 'sık ağaçlık, ormanlık bölge', peygamber Hz. Şuayb olarak verilmiş.", "Topluluk Eyke halkıdır."),
6: ok_(None, "Peygamberler, toplumlarında yaygın olan yanlışları düzeltmeye çalışır; Medyen'de geçim ticarete dayanıyordu.", "Tabloda üç kervan da mal getirip mal alıyor; altındaki notta malların ölçek ve teraziyle satıldığı yazıyor.", "Böyle bir şehirde ölçü ve tartının doğruluğu öne çıkar.",
  **sec("A", "Alışverişte ölçü ve tartının doğru yapılması", [
    ("Kervanlardan alınan malların azaltılması", "Ticaretin kendisini yanlış sayar; Hz. Şuayb ticareti değil hileyi yasaklamıştır."),
    ("Yabancı tüccarların şehre alınmaması", "Sorunu dışarıdan gelenlerde arar; uyarı Medyen halkının davranışınadır."),
    ("Hayvancılık yerine tarımla uğraşılması", "Tablodaki koyun ve deriye takılır; tebliğde meslek değiştirme çağrısı yoktur.")])),
7: ok_({"A": "İki peygamberi bulur, sıralarını ters yazar; Medyen halkına gönderilen Hz. Şuayb'dır.", "C": "4. sırayı doğru bulur, kuyu başındaki yardımı Hz. İsa'ya ait sanır.", "D": "5. sırayı doğru bulur, Medyen'e gönderilen peygamberi Hz. Hûd ile karıştırır."},
  "Hz. Şuayb Medyen halkının peygamberidir; Hz. Musa Mısır'dan ayrılınca Medyen'e gelmiştir.", "4. sıra Medyen halkı: Hz. Şuayb. 5. sıra kuyu başında iki kıza yardım: Hz. Musa.", "Sırasıyla Hz. Şuayb ve Hz. Musa yazılır."),
9: ok_(None, "Kıssadaki her sahne, anlattığı olay ya da toplulukla eşleştirilir.", "1 eksik ölçme: hile (c). 2 kuyu başındaki yardım: Hz. Musa (d). 3 sık ağaçlık: Eyke (b). 4 sarsıntı: helak (a).", "Doğru eşleştirme 1-c, 2-d, 3-b, 4-a olur."),
10: ok_(None, "Hatip, topluluğa güzel ve etkili konuşan kişidir.", "Lakabın anlamı 'peygamberlerin hatibi' olarak verilmiş; hatiplik konuşma ile ilgilidir.", "Lakap, Hz. Şuayb'ın güzel ve etkili konuşmasını öne çıkarır.",
  **sec("D", "Düşüncelerini güzel ve etkili anlatması", [
    ("Peygamberlerin en yaşlısı olması", "'Peygamberlerin' sözüne bakıp yaş üstünlüğü çıkarır; hatip konuşan kişidir."),
    ("Ticaret hayatını yakından tanıması", "Medyen'in ticaret şehri olmasından yola çıkar; lakap meslek bildirmez."),
    ("Kavmine karşı sabırlı davranması", "Hz. Şuayb'ın başka bir özelliğini seçer; lakap sabrı anlatmaz.")])),
11: ye("KG4", "sesli kitap bölümleri", "dört öğrencinin görüş kartı kalıbı",
  "Bir sesli kitap ekibi, Hz. Şuayb kıssasını dört bölüme ayırdı. Editör, bir bölümün başlığının içeriğiyle uyuşmadığını fark etti.\n\n**Başlığı değiştirilmesi gereken bölüm hangisidir?**",
  sec("C", "3. bölüm", [
    ("1. bölüm", "Tebliğin yalnız ticaretle ilgili olduğunu sanır; Hz. Şuayb önce tevhide çağırmıştır."),
    ("2. bölüm", "Ölçü ve tartıyı ticaret ahlakıyla ilişkilendirmez; başlık içeriğe uygundur."),
    ("4. bölüm", "Helak olayından ders çıkarılmayacağını düşünür; başlık ile içerik uyumludur.")]),
  "Başlık, bölümde anlatılan olayı doğru özetlemelidir.",
  "3. bölümde ileri gelenler daveti reddedip inananları tehdit ediyor; başlık ise davetin kabul edildiğini söylüyor.",
  "Başlığı değiştirilmesi gereken 3. bölümdür.",
  lambda: Z.pano("Sesli kitabın bölümleri", [("1. Tek Allah'a kulluk", "Medyen halkı putlara tapmayı bırakmaya çağrılıyor."), ("2. Dürüst ticaret", "Halk, ölçü ve tartıda hileden sakındırılıyor."), ("3. Kabul edilen davet", "İleri gelenler, inananları yurttan çıkarmakla tehdit ediyor."), ("4. Israrın sonu", "Haksızlığı sürdüren kavim helak oluyor.")]),
  "Bölümlerin başlık ve içerikleri yalnız panodadır.", "belge"),
12: ok_({"B": "Hile ile putperestliği görür; yol kesme ve düzeni bozmanın da anlatıldığını atlar.", "C": "Kitabın yakılmasını gerçek sayar; kıssada böyle bir olay geçmez.", "D": "Bütün notları doğru kabul eder; dördüncü maddenin kaynağını sorgulamaz."},
  "Kur'an'da Medyen halkının yanlışları putperestlik, ölçü ve tartıda hile ile bozgunculuktur.", "I, II ve III bu üç yanlışı veriyor. IV'teki kitap yakma olayı kıssada anlatılmaz.", "Doğru notlar I, II ve III'tür."),
13: ok_(None, "Uyarılara karşı inkârda ve haksızlıkta direnmek, kavmin helakine yol açmıştır.", "Boş yer, çağrı ile helak arasındadır; kavmin çağrıya verdiği olumsuz karşılık yazılmalıdır.", "Uygun olay, ileri gelenlerin inkâr ve tehdididir.",
  **sec("A", "İleri gelenler inkârda direnip inananları yurttan çıkarmakla tehdit eder.", [
    ("Kavmin tamamı uyarıları kabul edip ölçü ve tartıda hileyi bırakır.", "Çağrının başarıyla sonuçlandığını sanır; o zaman helak edilmezlerdi."),
    ("Hz. Şuayb, dinleyen olmayınca tebliği bırakıp kavmini kendi hâline bırakır.", "Helaki tebliğin bitmesine bağlar; Hz. Şuayb uyarmayı sürdürmüştür."),
    ("Kervanlar Medyen'e uğramaz olur, halk başka bir şehre göç eder.", "Helaki ekonomik çöküş gibi yorumlar; kıssada göç anlatılmaz.")])),
14: ok_({"A": "Son yıl yerine 2024'ü kullanır: (24 − 10) ÷ 24 ≈ %58.", "B": "Azalan oranı değil kalan oranı bulur: 6 ÷ 24 = %25.", "C": "Sayı farkı olan 18'i doğrudan yüzde olarak yazar."},
  "Yüzde azalma, azalan miktarın başlangıç değerine oranıdır.", "2022'de 24, 2025'te 6 esnaf: 24 − 6 = 18 azalma. 18 ÷ 24 = 0,75.", "Azalma %75'tir."),
15: ok_({"A": "Kazanç konusunu görüp çalışma ayetini seçer; komşu esnaf hileden söz ediyor.", "B": "Tanıdık bir emir olduğu için seçer; ayet namaz ve zekâtı bildirir.", "C": "Komşuluğu kardeşlikle ilişkilendirir; konuşmada dayanak ölçü ve tartı hilesidir."},
  "Mutaffifîn suresi, ölçü ve tartıda hile yapanları kınayarak başlar.", "Komşu esnaf: 'Kur'an'da ölçüde ve tartıda hile yapanlar açıkça kınanır.'", "Dayandığı ayet Mutaffifîn suresinin 1. ayetidir."),
16: ok_(None, "Hz. Şuayb'ın 'İnsanların mallarını eksiltmeyin' uyarısı, haksızlık bilinmese de geçerlidir.", "Yunus terazinin eksik tarttığını biliyor. Susarsa müşterilerin zararı sürer, bildirirse durur.", "Uygun olan, birinci seçenek ve hakkı koruma gerekçesidir.",
  **sec("C", "Birinci seçenek; çünkü kimse fark etmese de müşterinin hakkı korunmalıdır.", [
    ("İkinci seçenek; çünkü müşteri fark etmediği sürece bir haksızlık oluşmaz.", "Haksızlığı fark edilmeye bağlar; müşteri bilmeden de eksik ürün almaktadır."),
    ("İkinci seçenek; çünkü teraziyi bozan kişi Yunus değildir, sorumluluğu yoktur.", "Sorumluluğu bozanla sınırlar; Yunus bildiği hâlde eksik tartmayı sürdürür."),
    ("Birinci seçenek; çünkü onarılan terazi marketin daha çok kazanmasını sağlar.", "Seçeneği doğru bulur, gerekçeyi kazanca bağlar; uyarı insan hakkıyla ilgilidir.")])),
17: ye("KG7", "ilke–örnek defteri", "39 ile aynı D/Y ağacı",
  "Levent, Hz. Şuayb kıssasından üç ilke çıkardı ve her birinin karşısına günlük hayattan bir örnek yazdı.\n\n**Levent hangi ilkelerin karşısına uygun örnek yazmıştır?**",
  sec("C", "II ve III", [
    ("Yalnız II", "III'teki konuşmayı tebliğle ilişkilendirmez; nazik uyarı güzel söze örnektir."),
    ("I ve II", "Harçlık biriktirmeyi mal hakkına örnek sayar; burada başkasının malı yoktur."),
    ("I, II ve III", "Örneklerin hepsi iyi davranış olduğu için onaylar; I'de ilke ile örnek uyuşmaz.")]),
  "Örnek, iyi bir davranış olmakla kalmamalı, karşısındaki ilkeyi de göstermelidir.",
  "I: Kendi harçlığını biriktirmek başkasının malıyla ilgili değildir. II: Kasiyer fark etmediği hâlde söylüyor. III: Arkadaşını nazikçe uyarıyor.",
  "Uygun örnekler II ve III'tedir.",
  lambda: Z.tablo(["", "İlke", "Örnek"], [["I", "Başkasının malını eksiltmemek", "Harçlığını kumbarada biriktirmek"], ["II", "Fark edilmese de doğru davranmak", "Kasiyerin okutmayı unuttuğu ürünü söylemek"], ["III", "Güzel sözle uyarmak", "Yere çöp atan arkadaşıyla baş başa, nazikçe konuşmak"]], baslik="Levent'in defteri", sol_w=60),
  "İlke ve örnekler yalnız defter tablosundadır.", "tablo"),
18: ok_(None, "Islah, gücü ölçüsünde düzeltmeye çalışmak; tevekkül, elinden geleni yapıp sonucu Allah'tan beklemektir.", "'Gücüm yettiğince düzeltmek istiyorum' sözü çabayı, 'Başarım ancak Allah'ın yardımı iledir' sözü tevekkülü gösterir.", "İki tutumu birlikte veren seçenek doğrudur.",
  **sec("A", "Gücü ölçüsünde düzeltmeye çalışıp başarıyı Allah'tan bilmesi", [
    ("Başarı Allah'tan olduğu için çabalamayı gereksiz görmesi", "Yalnız ikinci cümleyi okur; ilk cümlede düzeltmek için çalıştığını söylüyor."),
    ("Gücüne güvendiği için kavmini kısa sürede değiştireceğine inanması", "'Gücüm yettiğince' sözünü güç gösterisi sanır; bu, sınırını bildiğini anlatır."),
    ("Kavmini düzeltmenin kendi görevi olmadığını düşünmesi", "'Sadece' sözcüğünü geri çekilme sayar; ayette düzeltme isteği açıkça geçiyor.")])),
19: ok_({"B": "Taksimetreyi terazi olmadığı için uyarının dışında sayar; yolcudan haksız ücret alınıyor.", "C": "Paketin kapalı olmasını yeterli görür; yazan ağırlıktan az ürün eksik tartıdır.", "D": "Akaryakıtı ölçü konusu saymaz; pompayla oynamak müşterinin malını eksiltmektir."},
  "Hz. Şuayb'ın uyarısı, ödenenin karşılığını gizlice eksik vermeyi kapsar; araç değişse de hüküm değişmez.", "Taksimetre, paket ve pompa örneklerinde müşteri aldatılıyor. Kusuru söyleyip indirim yapan satıcı ise gizlemiyor.", "Uyarılan davranışa örnek olmayan, kusuru söylemektir."),
20: ok_(None, "Ayetin öğüdü yalnız teraziyle sınırlı değildir; hak sahibine hakkını tam vermeyi ister.", "'Ölçüyü tam yapın', 'eksik verenlerden olmayın' ve 'doğru terazi ile tartın' cümleleri hep başkasının hakkını korur.", "En kapsamlı ilke, başkasının hakkını tam vermektir.",
  **sec("B", "Ticarette ve ilişkilerde başkasının hakkını tam vermek adaletin gereğidir.", [
    ("Satıcılar terazilerini yılda bir kez ayar kurumuna göstermelidir.", "Asıldığı kuruma bakıp tek uygulamaya indirger; ayet daha genel bir ilke bildirir."),
    ("Ticaretle uğraşanlar kazançlarının bir bölümünü ihtiyaç sahiplerine vermelidir.", "Ticaret konusunu zekâtla karıştırır; ayette yardım değil tam ölçme isteniyor."),
    ("Müşteriler aldıkları her ürünü evde yeniden tartarak denetlemelidir.", "Sorumluluğu müşteriye yükler; ayet ölçen ve tartan kişiye seslenir.")])),
21: ok_(None, "Kıssalardaki ortak yön, iki olayda da bulunan davranıştır.", "Medyen halkı hileyi, Firavun zulmü sürdürmüş; ikisi de peygamberini dinlememiş ve helak olmuş.", "Ortak özellik, uyarıyı reddedip haksızlıkta direnmektir.",
  **sec("A", "Peygamberlerinin uyarılarını reddedip haksızlıkta ısrar etmeleri", [
    ("Kazançlarını ölçü ve tartıda hile yaparak elde etmeleri", "Medyen halkının özelliğini ikisine de yükler; Firavun için anlatılan zulümdür."),
    ("Aynı peygamber tarafından farklı zamanlarda uyarılmaları", "Hz. Musa'nın Medyen'de yaşamasından bunu çıkarır; Medyen'e Hz. Şuayb gönderilmiştir."),
    ("Kendi halklarından bir topluluğu köle olarak çalıştırmaları", "Firavun'un zulmünü Medyen'e de taşır; metinde böyle bir bilgi yoktur.")])),
22: ye("KG15", "küçülen paket", "2, 8, 27 ve 44 ile aynı 1 kg'lık tartım karşılaştırması",
  "Bir firma, deterjan paketini küçülttü. Paketin önüne büyük harflerle “Fiyatımız değişmedi!” yazdı; yeni ağırlığı ise arkaya küçük harflerle koydu. Peygamberimiz şöyle buyurmuştur: " + AYET.ALDATAN + "\n\nI. Ürünün kilogram fiyatı 100 TL'den 125 TL'ye çıkmıştır.\nII. Müşteri, paketin önüne bakarak eskisi kadar ürün aldığını sanabilir.\nIII. Fiyat aynı kaldığı için müşterinin bir kaybı olmamıştır.\n\n**Tabloya ve metne göre yargılardan hangileri doğrudur?**",
  sec("B", "I ve II", [
    ("Yalnız I", "Hesabı doğru yapar; ön yüzdeki yazının müşteriyi yanıltabileceğini düşünmez."),
    ("I ve III", "Kilogram fiyatının arttığını bulur ama ödenen paranın aynı kalmasını kayıpsızlık sanır."),
    ("II ve III", "Yanıltmayı görür, aynı paraya 200 gram az ürün alındığını hesaba katmaz.")]),
  "Aynı paraya daha az ürün veriliyorsa birim fiyat artmıştır; bunu gizleyen anlatım müşteriyi yanıltır.",
  "I: 100 ÷ 0,8 = 125 TL. II: 'Fiyatımız değişmedi' yazısı öne, yeni ağırlık arkaya konmuş. III: Müşteri 200 g eksik alıyor.",
  "Doğru yargılar I ve II'dir.",
  lambda: Z.tablo(["", "Ağırlık", "Fiyat"], [["Eski paket", "1000 g", "100 TL"], ["Yeni paket", "800 g", "100 TL"]], baslik="Deterjan paketleri", sol_w=150),
  "Ağırlık ve fiyatlar yalnız tablodadır.", "tablo"),
23: ok_(None, "Ölçü ve tartıda adalet, araçların doğru çalışmasını gerektirir; denetim bunu sağlar.", "Etikette muayene eden kurum, son muayene, geçerlilik tarihi ve damga var.", "Bu, terazilerin denetlenip ayarının onaylanmasıdır.",
  **sec("C", "Terazilerin belirli aralıklarla denetlenip ayarının damgayla onaylanması", [
    ("Tezgâhlardaki ürünlerin fiyatlarının her gün belediyece belirlenmesi", "Resmî kurum olmasına bakar; etiket fiyatla ilgili bilgi vermiyor."),
    ("Pazar yerinde satış yapacak esnafın her yıl yeniden kaydedilmesi", "Geçerlilik tarihini esnaf kaydı sanır; tarih terazinin muayenesine aittir."),
    ("Bozulan tezgâh araçlarının ücretsiz olarak yenisiyle değiştirilmesi", "Mühür bozulması uyarısını onarım hizmeti sanır; etikette değişim yazmıyor.")])),
24: ok_(None, "Hadis, dürüst tüccarın Allah katındaki değerini bildirerek ticarette doğruluğa özendirir.", "Doğru ve güvenilir tüccar; peygamberler, sıddıklar ve şehitlerle birlikte anılıyor.", "Vurgulanan, ticarette doğruluk ve güvenin değeridir.",
  **sec("D", "Ticarette doğruluk ve güvenin Allah katında değerli olduğu", [
    ("Ticaretin öteki mesleklerden daha üstün tutulduğu", "Tüccarın anılmasını meslek üstünlüğü sayar; övülen doğruluk ve güvendir."),
    ("Peygamberlerin çoğunun ticaretle geçimini sağladığı", "Birlikte anılmayı meslek ortaklığı sanır; hadis ahiretteki beraberliği anlatır."),
    ("Tüccarların kazandıkça sevaplarının da arttığı", "Sevabı kazanca bağlar; hadiste ölçü, kazanç değil güvenilirliktir.")])),
25: ok_({"A": "Medyen'in ticaret şehri olmasından bunu çıkarır; metinde bir ailenin yanında çalıştığı yazıyor.", "B": "Hz. Musa'nın sonraki görevini Medyen'e taşır; Firavun Mısır'dadır.", "C": "Dönüşü öne alır; metinde yıllarca kalıp evlendiği anlatılıyor."},
  "Bir metinden çıkarılacak sonuç, metindeki olayların bütününe dayanmalıdır.", "Hz. Musa Mısır'dan ayrılıp Medyen'e gitmiş, bir eve kabul edilmiş, çalışmış ve evlenmiş.", "Medyen onun için sığınma ve yeni bir hayat yeri olmuştur."),
26: ok_(None, "Medyen, Mısır ile Hicaz arasındaki ticaret yolunda kervanların uğrak yeriydi.", "Şemada kervan hem giderken hem dönerken Medyen'de duruyor; su ve yem alıp alışveriş yapıyor.", "Medyen, kervanların uğradığı bir duraktır.",
  **sec("B", "Bölgeler arasında gidip gelen kervanların uğradığı bir duraktır.", [
    ("Kervanların yola çıktığı ve yükünü ilk aldığı başlangıç yeridir.", "Şemanın ilk adımını Medyen sanır; kervan Mısır'dan yola çıkıyor."),
    ("Kervanların mallarını satıp yolculuğu bitirdiği son yerdir.", "Alışveriş sözünden bunu çıkarır; mallar Mekke'de satılıyor, yol sürüyor."),
    ("Kervanların yalnız dönüş yolunda dinlenmek için seçtiği yerdir.", "4. adıma bakar; 2. adımda gidişte de Medyen'de durulduğunu atlar.")])),
28: ok_(None, "Eyke, sık ağaçlık yer anlamına gelir; Ashâb-ı Eyke, Eyke halkı demektir.", "Belgeselde sık ağaçlarla kaplı bir yer gösteriliyor ve topluluğun adı buradan geliyor.", "Eyke, ağaçlık ve ormanlık yer demektir.",
  **sec("D", "Ağaçlık, ormanlık yer", [
    ("Kayalara oyulmuş ev", "Semûd kavminin evleriyle karıştırır; görüntüde kaya ya da ev yok."),
    ("Rüzgârlı kum tepesi", "Ad kavminin yurduyla karıştırır; görüntüde kumluk bir alan yok."),
    ("Kervanların pazar yeri", "Medyen'in ticaretini düşünür; görüntüde pazar değil ağaçlar var.")]),
  istem="A dense green oasis forest in a desert region, seen from slightly above: tall trees growing close together, their crowns touching, every trunk clearly rooted in the ground with no gap under it, a narrow sandy path entering between the trunks, a small spring with clear water at the edge of the forest. Bare brown rocky hills far in the background. Bright daylight. Do not show people, animals, houses, ruins or any writing."),
29: ok_(None, "Ticaret güvene dayanır; hile ortaya çıktıkça alıcılar o yerden uzaklaşır.", "Medyen, kervanların uğradığı bir ticaret şehridir. Şehir bu alışverişle geçiniyor, halk ise tartıda hile yapıyor.", "Uzun vadede güven sarsılır, ticaret zarar görür.",
  kok="Medyen, kervan yollarının kavşağında bulunan bir ticaret şehriydi. Medyen halkı, buradan geçen kervanlarla alışveriş yaparken ölçü ve tartıda hile yapıyordu.\n\n**Bu davranışın uzun vadede Medyen'in ticaretine en olası etkisi aşağıdakilerden hangisidir?**", gorsel=None, uyaran="metin", gorsel_islev=None,
  **sec("B", "Tüccarların güveni sarsılır, şehrin ticareti zarar görür.", [
    ("Az mala çok para alındığı için şehir kalıcı olarak zenginleşir.", "Kısa süreli kazancı kalıcı sayar; aldatılan tüccarın yeniden gelmeyeceğini düşünmez."),
    ("Kervanlar Medyen'e mecbur olduğundan ticaret aynı biçimde sürer.", "Yolun değişmeyeceğini varsayar; tüccarlar başka yerlerden alışveriş yapabilir."),
    ("Öteki şehirler de hile yapmaya başlar, Medyen öne geçer.", "Hilenin yayılmasını Medyen'in yararı sanır; metin bunu desteklemez.")]),
  istem="A trade caravan of six loaded camels walking in a line along a sandy desert road towards a small ancient town of low flat-roofed mud-brick houses with a simple wall and an open gate. Next to the gate a market corner with sacks of grain, clay jars and a simple hand-held balance scale resting on a wooden table. Bare brown hills behind, bright daylight. Do not show people, ox carts, wagons, domes, minarets, decorated stone portals, flags or any writing."),
30: ok_({"A": "Kitap verilen bir peygamber olmasına bakar; Hz. Davud'a Zebur verilmiştir.", "B": "Mısır'da yaşamasına bakar; Hz. Yusuf Firavun'a karşı gönderilip Medyen'e sığınmamıştır.", "D": "İsrailoğullarına gönderilmesine bakar; Hz. İsa'ya verilen kitap İncil'dir."},
  "Hz. Musa Firavun'a ve İsrailoğullarına gönderilmiş, kendisine Tevrat verilmiştir.", "Kartta Firavun, Medyen'e sığınma, kuyu başındaki yardım ve Tevrat bilgileri var.", "Tanıtılan peygamber Hz. Musa'dır."),
31: ye("KG1", "üç kavmin sonu", "13 ve 42 ile aynı helak nedeni; şıkları bariz",
  "Kur'an'daki bazı toplulukların peygamberlerine karşı tutumu ve sonları tabloda karşılaştırılıyor.\n\n**Tabloda soru işaretli yere aşağıdakilerden hangisi yazılmalıdır?**",
  sec("B", "Şiddetli bir sarsıntıyla helak oldu.", [
    ("Büyük bir tufanla helak oldu.", "Nuh kavminin sonunu yazar; tabloda bu bilgi ilk satırda verilmiştir."),
    ("Uyarıları dinleyip helakten kurtuldu.", "Medyen halkının hileyi bıraktığını sanır; tabloda uyarıları reddettiği yazıyor."),
    ("Denizde boğularak helak oldu.", "Firavun ve ordusunun sonuyla karıştırır; o bilgi ikinci satırdadır.")]),
  "Uyarıları reddeden Medyen halkı şiddetli bir sarsıntıyla helak olmuştur.",
  "Tufan Nuh kavminin, denizde boğulma Firavun'un sonudur. Medyen halkı uyarıyı reddettiği için kurtulmamıştır.",
  "Boş yere şiddetli sarsıntı yazılır.",
  lambda: Z.tablo(["Topluluk", "Uyarıya tepkisi", "Sonu"], [["Nuh kavmi", "Alay edip reddetti.", "Tufan"], ["Firavun ve ordusu", "Büyüklenip reddetti.", "Denizde boğulma"], ["Medyen halkı", "İnkâr ve hilede direndi.", "?"]], baslik="Uyarılan topluluklar", sol_w=170),
  "Toplulukların tepkileri ve sonları yalnız tablodadır.", "tablo"),
32: ok_(None, "Hile ortaya çıkınca güven kaybolur; bu, hile yapanın kazancını da azaltır.", "Müşteri sayısı martta 130 iken hile duyulunca nisanda 60'a, mayısta 45'e düşmüş.", "Hile, yapan kişiye de zarar vermiştir.",
  g=lambda y: svgyaz(y, C.cizgi(["Ocak", "Şubat", "Mart", "Nisan", "Mayıs"], {"m": [120, 125, 130, 60, 45]}, "Günlük ortalama müşteri sayısı", ymax=150, adim=30, H=250)),
  **sec("D", "Ölçü ve tartıda hile, güveni yok ederek hile yapana da zarar verir.", [
    ("Ölçü ve tartıda hile müşteriyi etkiler, satıcının kazancı değişmez.", "Yalnız müşterinin zararını düşünür; satıcı günde 85 müşteri kaybetmiştir."),
    ("Hile bir süre sonra unutulur, müşteriler eski satıcısına geri döner.", "Düşüşün geçici olduğunu varsayar; mayısta sayı daha da azalmıştır."),
    ("Müşteri sayısı hile duyulmadan önce de her ay düzenli azalmıştır.", "Grafiğin ilk bölümünü ters okur; ocaktan marta sayı artmıştır.")])),
33: ye("KG10", "tüketici haftası sloganı", "15 ile aynı ayet seçtirme; dört kart kalıbı",
  "Okulda Tüketici Hakları Haftası için bir afiş hazırlanacak. Afişte, Hz. Şuayb'ın “İnsanların mallarını eksiltmeyin.” uyarısını özetleyen bir slogan yer alacak.\n\n**Bu afişe en uygun slogan aşağıdakilerden hangisidir?**",
  sec("A", "“Parasını ödeyen, karşılığını tam almalı!”", [
    ("“İhtiyacın kadar al, israftan uzak dur!”", "Alışverişle ilgili başka bir öğüdü seçer; bu slogan israfı anlatır."),
    ("“Pazarlık etmeden sakın alma!”", "Müşterinin kazancını düşünür; uyarı satıcının eksik vermemesiyle ilgilidir."),
    ("“Yerli ürün al, ülkene destek ol!”", "Alışverişi destekleyen her sözü uygun görür; hakkın eksiltilmesinden söz etmiyor.")]),
  "Slogan, uyarının özünü yansıtmalıdır: başkasına ait olanı eksik vermemek.",
  "'Mallarını eksiltmeyin' uyarısı, ödenen paranın karşılığının tam verilmesini ister.",
  "En uygun slogan, ödeyenin karşılığını tam alması gerektiğini söyleyendir."),
34: ye("KG11", "ikinci el bisiklet ilanı", "4 ile aynı kasa altında çürük meyve olayı",
  "Umut, bisikletini internette satışa çıkardı. Kardeşi, ilandaki bilgileri bisikletin gerçek durumuyla karşılaştırdı. Peygamberimiz şöyle buyurmuştur: " + AYET.ALDATAN + "\n\n**Umut'un hadise uygun davranması için ilandaki hangi bilgiyi düzeltmesi gerekir?**",
  sec("A", "Fren bilgisini", [
    ("Vites bilgisini", "Ayrıntıları tek tek karşılaştırmaz; ilandaki 21 vites gerçekle aynıdır."),
    ("Fiyat bilgisini", "Satıştan kazanç sağlamayı aldatma sayar; fiyat benzer ilanlarla uyumludur."),
    ("Lastik bilgisini", "Lastiklerin eski olmasına takılır; bu durum ilanda gizlenmemiştir.")]),
  "Satılan malın kusurunu gizlemek alıcıyı aldatmaktır.",
  "İlanda frenlerin sağlam olduğu yazıyor, gerçekte ise ön fren tutmuyor. Vites, fiyat ve lastik bilgileri gerçekle uyumlu.",
  "Düzeltilmesi gereken fren bilgisidir.",
  lambda: Z.tablo(["", "İlanda yazan", "Gerçek durum"], [["Fren", "Sağlam", "Ön fren tutmuyor."], ["Vites", "21 vites", "21 vites"], ["Lastik", "Eski, değişmesi gerekir.", "Eski ve yıpranmış"], ["Fiyat", "3000 TL", "Benzerleri 2900–3200 TL"]], baslik="Bisiklet ilanı", sol_w=100),
  "İlan ile gerçek durum arasındaki fark yalnız tablodadır.", "tablo"),
35: ok_({"A": "I'i bulur; hak eksiltme ile bozgunculuğun ayette art arda geldiğini görmez.", "B": "III'ü doğru sayar; ayet 'insanların' diyerek herkesi kapsar.", "D": "I ve II'yi bulur, III'teki sınırlamanın ayette olup olmadığını sorgulamaz."},
  "Ayet, ölçüde dürüstlüğü ve toplum düzenini birlikte ele alır; insanlar arasında ayrım yapmaz.", "'Mallarını eksiltmeyin' ile 'bozgunculuk etmeyin' art arda gelir: I ve II çıkar. 'İnsanların' sözü III'ü çürütür.", "I ve II'ye ulaşılır."),
36: ye("KG14", "Medyen ve iki peygamber", "7, 25 ve 30 ile aynı Hz. Musa'nın Medyen yılları",
  "Selin, Medyen şehrinin iki peygamberin hayatındaki yerini gösteren bir tablo hazırlıyor; Hz. Şuayb ile ilgili satır henüz boş.\n\n**Selin'in tablosundaki boş yere aşağıdakilerden hangisi yazılmalıdır?**",
  sec("B", "Halkını tevhide ve dürüst ticarete çağırdı.", [
    ("Firavun'un zulmünden kaçıp buraya sığındı.", "Hz. Musa'nın geliş nedenini Hz. Şuayb'a yazar; tabloda bu bilgi öteki satırdadır."),
    ("Kervanlarla mal taşıyan bir tüccar olarak geldi.", "Şehrin geçim kaynağını peygamberin görevi sanır; o, peygamber olarak gönderildi."),
    ("Halkını denizi geçerek Mısır'dan kurtardı.", "Hz. Musa'nın İsrailoğullarını kurtarmasıyla karıştırır; olay Medyen'le ilgili değildir.")]),
  "Hz. Şuayb Medyen halkına peygamber olarak gönderilmiş, onları tevhide ve dürüst ticarete çağırmıştır.",
  "Tabloda Hz. Musa için sığınma ve çalışma yazıyor; Hz. Şuayb için peygamberlik görevi yazılmalıdır.",
  "Boş yere halkını tevhide ve dürüst ticarete çağırdığı yazılır.",
  lambda: Z.tablo(["Peygamber", "Medyen'le ilgisi"], [["Hz. Musa", "Mısır'dan ayrılınca geldi, yıllarca çalışıp burada evlendi."], ["Hz. Şuayb", "?"]], baslik="Medyen ve iki peygamber", sol_w=150),
  "Karşılaştırmanın öteki satırı yalnız tablodadır.", "tablo"),
37: ye("KG13", "grup ödevinde pay", "15 ile aynı iki kişilik konuşma kalıbı",
  "Dört öğrencinin hazırladığı ödevde herkese 6 sayfa düştü; ödevin tamamı için dördü de aynı notu aldı. Öğretmen, Hz. Şuayb'ın “İnsanların mallarını eksiltmeyin.” uyarısının emek için de geçerli olduğunu söyledi.\n\n**Çizelgeye göre emeğinin karşılığı eksiltilen öğrenci kimdir ve bunun nedeni nedir?**",
  sec("A", "Melis; Arda'nın yazmadığı sayfaları da yazıp onunla aynı notu almıştır.", [
    ("Arda; öteki öğrencilerden daha az sayfa yazmasına izin verilmiştir.", "En küçük sayıya bakar; Arda payını yapmadığı hâlde aynı notu almıştır."),
    ("Can; payını tamamladığı hâlde Melis'ten daha az sayfa yazmıştır.", "Sayıları Melis'le karşılaştırır; Can kendi payı kadar çalışıp karşılığını almıştır."),
    ("Ece; başkasının sayfalarını üstlenmediği için notu düşük kalmıştır.", "Yardım etmemeyi kayıp sayar; Ece'nin notu öteki öğrencilerle aynıdır.")]),
  "Hakkı eksiltmek yalnız malla ilgili değildir; başkasının emeğinden karşılıksız yararlanmak da haksızlıktır.",
  "Arda 6 yerine 2 sayfa yazmış, eksik 4 sayfayı Melis tamamlayıp 10 sayfa yazmış. Notlar ise aynı.",
  "Emeğinin karşılığı eksiltilen Melis'tir.",
  lambda: Z.tablo(["Öğrenci", "Payına düşen", "Yazdığı"], [["Arda", "6 sayfa", "2 sayfa"], ["Melis", "6 sayfa", "10 sayfa"], ["Can", "6 sayfa", "6 sayfa"], ["Ece", "6 sayfa", "6 sayfa"]], baslik="Grup ödevi çizelgesi"),
  "Kimin ne kadar yazdığı yalnız çizelgededir.", "tablo"),
38: ye("KG8", "ödünç alınan top", "16 ile aynı yol ayrımı şeması",
  "Zehra, komşusunun çocuğundan ödünç aldığı topu oynarken patlattı. Komşusu evde yoktu ve olayı gören olmadı.\n\n**Hz. Şuayb'ın “İnsanların mallarını eksiltmeyin.” uyarısına en uygun davranış aşağıdakilerden hangisidir?**",
  sec("D", "Olanı anlatıp topun yerine yenisini almayı önermek", [
    ("Topu söndürüp kapının önüne bırakarak eve dönmek", "Geri vermeyi yeterli görür; top artık işe yaramıyor ve neden söylenmiyor."),
    ("Topun zaten eski olduğunu söyleyip özür dilemek", "Özrü yeterli sayar; zararı küçük göstermek hakkı geri vermez."),
    ("Topu soran olana kadar bu konudan söz etmemek", "Görülmemeyi sorumluluktan kurtulmak sanır; komşunun malı yine eksilmiştir.")]),
  "Başkasının malına verilen zarar, kimse görmese de sahibine bildirilip karşılanmalıdır.",
  "Top Zehra'nın elindeyken patlamış. Yenisini önermek ve gerçeği söylemek komşunun hakkını tam olarak geri verir.",
  "Uyarıya uygun olan, olanı anlatıp yenisini almayı önermektir."),
39: ok_({"A": "III'ü doğru sayıp D-D-D yolunu izler; kavmin çoğu hileyi bırakmamıştır.", "C": "II'yi yanlış sayıp D-Y-Y yoluna girer; tebliğin temeli tek Allah'a inanmaktır.", "D": "I'i yanlış sayıp Y-D-Y yoluna girer; 'peygamberlerin hatibi' onun lakabıdır."},
  "Hz. Şuayb güzel konuşmasıyla tanınmış, kavmini tevhide çağırmış; kavmi ise hilede direnmiştir.", "I doğru, II doğru, III yanlış. Ağaçta D-D-Y yolu izlenir.", "Emir 2 numaralı çıkışa ulaşır."),
40: ok_({"A": "İlk peygamberi doğru eşler; Hz. Musa ile Hz. Muhammed'in topluluklarını değiştirir.", "B": "Hz. Musa'yı doğru eşler; Hz. Şuayb ile Hz. Muhammed'in topluluklarını değiştirir.", "D": "Hz. Muhammed'i doğru eşler; Hz. Şuayb ile Hz. Musa'nın topluluklarını değiştirir."},
  "Her peygamber bir topluluğa gönderilmiş, Hz. Muhammed'in çağrısı ise bütün insanlığa yönelmiştir.", "Hz. Şuayb: Medyen ve Eyke halkı (b). Hz. Musa: Firavun ve İsrailoğulları (c). Hz. Muhammed: Mekke ve bütün insanlık (a).", "Doğru sıra b – c – a olur."),
41: ye("KG3", "internet mağazalarının üç yılı", "32 ile aynı dürüst ve hileli dükkân karşılaştırması",
  "İkinci el eşya satan iki internet mağazasından K, ürünlerin kusurunu ilanda yazıyor; L ise kusurları gizliyor. Mağazaların yıllık satışları grafikte gösterilmiştir.\n\n**Grafikten ve metinden hangi sonuç çıkarılır?**",
  sec("C", "Kusuru gizlemek başta çok sattırsa da satışlar zamanla azalmıştır.", [
    ("L mağazası, üç yılın toplamında K mağazasından daha çok satış yapmıştır.", "İlk yıldaki üstünlüğe bakar; toplamlar K için 1200, L için 950'dir."),
    ("K mağazası, kusurları yazdığı için her yıl L'den daha çok satmıştır.", "Dürüstlüğün hemen kazandıracağını varsayar; ilk yıl 200'e karşı 500 satılmıştır."),
    ("İki mağazanın satışları ikinci yılda birbirine eşit olmuştur.", "Çizgilerin kesiştiği yeri ikinci yıl sanır; o yıl 400 ve 300 satış vardır.")]),
  "Müşterinin güveni zamanla oluşur ya da kaybolur; satışların yönü bunu gösterir.",
  "L: 500, 300, 150 ile düşüyor. K: 200, 400, 600 ile artıyor. L kusurları gizleyen mağazadır.",
  "Kusuru gizleyen mağaza başta çok satsa da satışları azalmıştır.",
  lambda: C.cizgi(["1. yıl", "2. yıl", "3. yıl"], {"K mağazası": [200, 400, 600], "L mağazası": [500, 300, 150]}, "Satış sayısı", ymax=700, adim=100),
  "Yıllık satış sayıları yalnız grafiktedir.", "grafik"),
43: ye("KG7", "alırken tam, verirken eksik", "3 ile aynı ayet ve aynı soru",
  "Kur'an-ı Kerim'de şöyle buyrulur: " + AYET.MUTAFFIFIN1_3 + "\n\n**Ayetlerde kınanan tutumun iş hayatındaki örneği aşağıdakilerden hangisidir?**",
  sec("A", "Çalışanından tam gün iş isteyip ücretini eksik ödeyen işveren", [
    ("Aldığı ve sattığı ürünleri aynı teraziyle doğru tartan manav", "Ölçme işini görmek yeterli sanır; manav iki durumda da tam ölçüyor."),
    ("Müşterisine istediği miktardan biraz fazla fındık koyan kuruyemişçi", "Farklı ölçmeyi hile sayar; kuruyemişçi kendi malından fazla veriyor."),
    ("Alacağını gününde isteyip borcunu da gününde ödeyen toptancı", "Alacağını istemeyi haksızlık sanır; toptancı kendi borcunu da ödüyor.")]),
  "Kınanan, kendi hakkını tam alırken başkasınınkini eksik vermektir.",
  "İşveren emeği tam alıyor, karşılığını eksik veriyor. Öteki üç kişi başkasının hakkını eksiltmiyor.",
  "Ayetteki tutumun örneği bu işverendir."),
45: ye("KG9", "eksik kontrol maddesi", "19 ve 49 ile aynı 'olamaz' kalıbı; işaretler boş kutu çıkıyordu",
  "Bir manav, dürüst satış için sabahları uyguladığı kontrol listesini hazırladı. Hafta sonunda müşterilerden üç şikâyet geldi:\n\nI. “Terazi eksik tartıyor.”\nII. “Çürük meyve sağlamların arasındaydı.”\nIII. “Etikette 30 TL yazan ürün için kasada 35 TL alındı.”\n\n**Listede karşılığı olmayan şikâyeti önlemek için hangi madde eklenmelidir?**",
  sec("B", "Etiketteki fiyat ile kasadaki fiyat karşılaştırılacak.", [
    ("Terazi, ağırlığı bilinen bir ürünle denenecek.", "I. şikâyete çözüm yazar; terazi ayarı listede zaten birinci maddedir."),
    ("Meyveler tezgâha konmadan tek tek ayıklanacak.", "II. şikâyete çözüm yazar; kusurlu meyveler listede ikinci maddedir."),
    ("Kefelerin altında ağırlık olup olmadığına bakılacak.", "Tartı hilesini düşünür; bu denetim listede üçüncü madde olarak var.")]),
  "Her şikâyet listedeki maddeyle eşleştirilir; karşılığı olmayan için yeni madde gerekir.",
  "I için 1 ve 3. maddeler, II için 2. madde var. Etiket ile kasa fiyatının farklı olması hiçbir maddede yer almıyor.",
  "Eklenmesi gereken, fiyatların karşılaştırılmasıdır.",
  lambda: Z.not_kagidi("Sabah kontrol listesi", ["Terazinin ayarı denenecek.", "Kusurlu meyveler ayrı sepete konacak.", "Kefelerin altı kontrol edilecek."], numara=True),
  "Listedeki maddeler yalnız görseldedir.", "belge"),
46: ok_(None, "Hz. Şuayb gücü yettiğince düzeltmeye çalışmış, başarıyı Allah'tan beklemiştir.", "Ece'nin projesine bir kısım arkadaşı ilgisiz. Ayete göre çabayı bırakmamalı, sonucu da kendine bağlamamalıdır.", "Çabayı sürdürüp sonucu Allah'a bırakmalıdır.",
  **sec("C", "Gücü yettiğince çalışmayı sürdürmeli, sonucu Allah'a bırakmalıdır.", [
    ("Herkes katılana kadar projeyi durdurmalı, uygun zamanı beklemelidir.", "Tevekkülü beklemek sanır; ayette önce düzeltmek için çalışma var."),
    ("Katılmayanların adlarını duyurmalı, onları katılmaya mecbur bırakmalıdır.", "Düzeltmeyi zorlamak sanır; Hz. Şuayb 'gücüm yettiğince' diyerek öğüt vermiştir."),
    ("Proje başarısız olursa bunun kendi yetersizliğinden olduğunu kabul etmelidir.", "Sonucu yalnız kişiye bağlar; ayet başarının Allah'ın yardımıyla olduğunu söyler.")])),
47: ok_(None, "Hatiplik; düşünceyi güzel, açık ve ikna edici biçimde anlatmaktır.", "Hz. Şuayb kavmini kırmadan, sözle uyarmıştır. Örnek davranışta da uyarı, nezaket ve gerekçe birlikte bulunmalıdır.", "Kırıcı olmadan gerekçe göstererek konuşmak bu özelliği örnek alır.",
  **sec("D", "Yanlış yapan arkadaşıyla kırıcı olmadan, gerekçe göstererek konuşmak", [
    ("Arkadaşının yanlışını sınıfta herkesin önünde yüksek sesle söylemek", "Uyarmayı yeterli görür; herkesin önünde söylemek kişiyi incitir, ikna etmez."),
    ("Arkadaşı üzülmesin diye yanlışını görmezden gelip konuyu değiştirmek", "Kırmamayı susmak sanır; Hz. Şuayb yanlışı açıkça dile getirmiştir."),
    ("Arkadaşına bir daha yaparsa öğretmene söyleyeceğini bildirmek", "Korkutarak vazgeçirmeyi ikna sayar; burada gerekçe ve güzel söz yok.")])),
48: ok_(None, "Ayette kınanan, kendisi için bir ölçü, başkası için başka bir ölçü kullanmaktır.", "Öğrenci rakibin hafif itişine 'penaltı', kendi arkadaşının sert itişine 'faul değil' diyor.", "Aynı çifte ölçü, kendi hatasını küçük, başkasınınkini büyük görmede vardır.",
  **sec("D", "Arkadaşı geç kalınca kızıp kendi geç kalmasını önemsiz saymak", [
    ("Oyunda kuralı hem kendisine hem rakibine aynı biçimde uygulamak", "Oyun konusuna bakar; burada iki tarafa tek ölçü kullanılıyor."),
    ("Arkadaşından ödünç aldığı kitabı söylediği günde geri vermek", "Alma ve verme sözcüklerini arar; kitap tam ve zamanında veriliyor."),
    ("Kendi hatası için özür dileyip arkadaşınınkini hoş görmek", "İki kişiye farklı davranmayı çifte ölçü sayar; burada kendini kayırma yok.")])),
49: ye("KG17", "inananların varlığını gösteren bilgi", "19 ve 45 ile aynı 'söylenemez' kalıbı",
  "Kıssayı okuyan Yaman, “Medyen'de Hz. Şuayb'a kimse inanmamış.” dedi. Öğretmeni, kıssadaki bir bilginin bu düşünceyi çürüttüğünü söyledi.\n\n**Öğretmenin söz ettiği bilgi aşağıdakilerden hangisidir?**",
  sec("C", "İleri gelenlerin, inananları yurttan çıkarmakla tehdit etmesi", [
    ("Halkın ölçü ve tartıda hile yapmayı alışkanlık hâline getirmesi", "Halkın yanlışını kanıt sayar; bu bilgi inananlar olup olmadığını göstermez."),
    ("Hz. Şuayb'ın kavmini güzel sözlerle uyarmayı sürdürmesi", "Tebliğin sürmesini inanç belirtisi sanır; uyarı, dinlenmese de sürebilir."),
    ("Haksızlıkta direnenlerin şiddetli bir sarsıntıyla helak olması", "Helaki kanıt sayar; bu bilgi inanmayanların sonunu anlatır.")]),
  "Bir düşünceyi çürüten bilgi, onun tersini zorunlu kılan bilgidir.",
  "Tehdit edilen kişiler 'inananlar'dır. Kimse inanmasaydı yurttan çıkarılmakla korkutulacak bir topluluk olmazdı.",
  "İnananların tehdit edilmesi, Yaman'ın düşüncesini çürütür."),
50: ok_(None, "Benzetmede aranan ortak özellik, farklı bölgelerden gelen ticaret mallarının uğradığı yer olmaktır.", "Kartta yolların kesiştiği yer, farklı bölgelerden kervanlar ve alışveriş–konaklama bilgileri var.", "Bugün bu işlevi liman ve gümrük kapıları görür.",
  **sec("B", "Farklı ülkelerden gemi ve tırların uğradığı bir liman ve gümrük kapısı", [
    ("Kendi ürettiği sebze ve meyveyi haftada bir satan bir köy pazarı", "Alışveriş yapılmasını yeterli görür; köy pazarında bölgeler arası yol yok."),
    ("Her yıl çok sayıda turistin deniz ve güneş için geldiği bir sahil", "Dışarıdan gelenlere bakar; gelenlerin amacı ticaret değildir."),
    ("Tek bir ürünün işlenip paketlendiği büyük bir fabrika bölgesi", "Ekonomik canlılığı ölçüt alır; fabrika kervanların buluştuğu bir durak değildir.")])),
}
O = {
1: oy(("Soru işaretiyle gösterilen şehrin adını yazınız.", "Medyen.", 3, None),
  ("Bu şehrin iki bölge arasında bulunmasının, halkının geçim yolunu nasıl etkilediğini açıklayınız.", "Şehir, Mısır ile Hicaz arasındaki ticaret yolu üzerindeydi; kervanlar uğradığı için halk büyük ölçüde ticaretle geçinirdi." + K, 5, (2, "\"Ticaretle geçinirlerdi\" yazıp bunu kervan yoluyla ilişkilendirmeyen cevap 2 puan alır."))),
2: oy(("Her başlığın altına Hz. Şuayb'ın bu konudaki çağrısını yazınız.", "İnanç: Yalnız Allah'a kulluk etmek, putlara tapmayı bırakmak. Ticaret: Ölçü ve tartıyı tam yapmak. Toplum: Bozgunculuk yapmamak, yol kesip insanları korkutmamak (her biri 3 puan)." + K, 9, (6, "Doğru yazılan her başlık 3 puandır; iki başlığı doğru dolduran cevap 6 puan alır.")),
  ("Bu çağrılardan birinin günümüzde de geçerli olduğunu bir örnekle açıklayınız.", "Ticaret: İnternetten alınan ürün eksik gelirse müşterinin hakkı eksiltilmiş olur; ölçüyü tam yapma çağrısı bugün de geçerlidir. İnanç ve toplum başlıklarından örnekler de kabul edilir.", 3, (1, "\"Bugün de geçerlidir\" yazıp örnek vermeyen cevap 1 puan alır."))),
3: oy(("Ayette yasaklanan iki davranışı yazınız.", "İnsanların mallarını eksiltmek ve yeryüzünde bozgunculuk etmek (her biri 2 puan).", 4, (2, "Davranışlardan yalnız birini yazan ya da \"ölçüyü tam yapmak\" gibi emredileni yasak diye yazan cevap en çok 2 puan alır.")),
  ("Ölçü ve tartıda hilenin toplumda “bozgunculuğa” nasıl yol açabileceğini açıklayınız.", "Hile güveni yok eder; insanlar birbirinden şüphelenir, tartışma ve kavgalar artar, toplum düzeni bozulur." + K, 5, (3, "Güvenin azaldığını yazıp bunun düzeni nasıl bozduğunu açıklamayan cevap 3 puan alır."))),
4: oy(("Davranışları “Hz. Şuayb'ın çağrısına uygun” ve “uygun olmayan” olarak iki gruba ayırınız.", "Uygun: 1, 3, 5. Uygun olmayan: 2, 4, 6 (her doğru yerleştirme 1 puan).", 6, (5, "Doğru yerleştirilen her davranış 1 puandır; bir davranışı yanlış gruba yazan cevap 5 puan alır.")),
  ("Uygun olmayan davranışlardan birinin kimin hangi hakkını çiğnediğini açıklayınız.", "4. davranış, müşterinin ödediği paranın karşılığını tam alma hakkını çiğner. 2. davranışta alıcının ürünün kusurunu bilme hakkı, 6. davranışta ödediği ağırlıkta ürün alma hakkı çiğnenir.", 3, (1, "\"Müşterinin hakkını yer\" yazıp hangi hak olduğunu belirtmeyen cevap 1 puan alır."))),
5: oy(("Resimdeki tüccarın davranışını ayetle ilişkilendirerek anlatınız.", "Tüccar alırken kabı ağzına kadar doldurtuyor, verirken eksik dolduruyor. Ayette kınanan da alırken tam alıp verirken eksik verenlerin davranışıdır." + K, 5, (3, "İki ölçek arasındaki farkı anlatıp ayetle bağ kurmayan cevap 3 puan alır.")),
  ("Bu tüccara, Hz. Şuayb'ın öğütleri doğrultusunda gerekçeli bir tavsiye yazınız.", "Alırken de satarken de aynı ölçüyü kullan; çünkü eksik verdiğin her avuç, insanların malını eksiltmektir." + K, 4, (2, "\"Hile yapma\" gibi bir tavsiye yazıp gerekçe göstermeyen cevap 2 puan alır.")),
  istem="Two panels side by side separated by a thin vertical line, inside an old market shop with wooden shelves. In both panels there is exactly the same cylindrical wooden grain measure standing on the same wooden counter, next to an open sack of wheat. Left panel: the measure is heaped full of wheat above its rim. Right panel: the same measure is filled only to about two thirds, the empty upper part of the inside is clearly visible. Do not show people, hands, scales, coins or any writing. Leave an empty white strip under each panel for a caption."),
6: oy(("Hangi görseldeki satıcının ayete uygun davrandığını gerekçesiyle yazınız.", "I. görseldeki satıcı. Terazi dengededir, müşteri ödediğinin karşılığını tam almıştır.", 4, (2, "\"I. görsel\" yazıp terazinin dengede olmasını gerekçe göstermeyen cevap 2 puan alır.")),
  ("Öteki satıcının davranışının müşteri ve satıcı açısından sonuçlarını açıklayınız.", "Müşteri ödediğinden az ürün alır, aldatılmış olur. Satıcı haksız kazanç elde eder, güveni kaybeder ve kul hakkına girer (her biri 3 puan)." + K, 6, (3, "Yalnız müşterinin ya da yalnız satıcının durumunu açıklayan cevap 3 puan alır."))),
7: oyy("KG3", "ölçüm araçlarının denetimi", "test 8 ile aynı dört müşteri grafiği",
  "Ölçüler ve ayar birimi, bir ilde kullanılan ölçüm araçlarını denetledi. Hz. Şuayb kavmine şöyle seslenmiştir: " + AYET.SUARA181_182,
  ("Hangi araç türünde ayarı bozuk olanların oranının en yüksek olduğunu işlemleriyle gösteriniz.", "Pazar terazisi: 15/100 = %15. Taksimetre: 10/50 = %20. Akaryakıt pompası: 2/40 = %5. En yüksek oran taksimetrededir.", 4, (2, "Oranları hesaplamadan en büyük sayıya bakıp pazar terazisi yazan cevap 1; oranlardan ikisini doğru bulan cevap 2 puan alır.")),
  ("Ayette yalnız teraziden söz edildiği hâlde uyarının taksimetre ve pompa için de geçerli olmasını açıklayınız.", "Ayetin amacı ödenenin karşılığının tam verilmesidir. Taksimetre ve pompa da ölçüm yapar; ayarı bozuksa insanların parası haksız yere alınır." + K, 4, (2, "\"Onlar da ölçü aletidir\" yazıp hak kaybıyla ilişkilendirmeyen cevap 2 puan alır.")),
  ("“Ayarı bozuk çıkan her aracın sahibi hile yapmıştır.” yargısını değerlendiriniz.", "Bu yargıya ulaşılamaz. Araç zamanla ya da kullanımla bozulmuş olabilir; hile, bilerek bozmak ya da bozuk olduğunu bilip kullanmaktır." + K, 3, (1, "\"Doğru değildir\" yazıp başka bir neden göstermeyen cevap 1 puan alır.")),
  g=lambda: Z.tablo(["Araç", "Denetlenen", "Ayarı bozuk"], [["Pazar terazisi", "100", "15"], ["Taksimetre", "50", "10"], ["Akaryakıt pompası", "40", "2"]], baslik="Denetim sonuçları", sol_w=180),
  gi="Oran hesabı için gereken sayılar yalnız tablodadır.", uy="tablo"),
8: oy(("Hz. Şuayb'ın bu sözlerinde öne çıkan iki tutumu yazınız.", "Gücü ölçüsünde toplumu düzeltmeye çalışması (ıslah) ve başarıyı Allah'ın yardımına bağlaması (tevekkül) (her biri 2 puan).", 4, (2, "İki tutumdan yalnız birini yazan cevap 2 puan alır.")),
  ("Kavminin çoğu uyarıları dinlemediği hâlde Hz. Şuayb'ın tebliğe devam etmesinin nedenini açıklayınız.", "Peygamberin görevi tebliğ etmektir; sonucu Allah'a bırakır. İnsanların doğru yola gelmesini istediği için uyarmayı sürdürmüştür." + K, 5, (3, "\"Görevi buydu\" ya da \"Sabırlıydı\" yazıp sonucu Allah'a bırakmasına değinmeyen cevap 3 puan alır."))),
9: oy(("Kerem'in düşüncesindeki hatayı yazınız.", "Uyarıyı yalnız teraziyle sınırlamıştır. Oysa ilke, başkasının hakkını tam vermektir ve herkesi kapsar." + K, 4, (2, "\"Herkesi kapsar\" yazıp Kerem'in uyarıyı teraziyle sınırladığını belirtmeyen cevap 2 puan alır.")),
  ("Bu ilkenin bir öğrencinin hayatındaki iki karşılığını örnekleyiniz.", "Grup ödevinde payına düşeni tam yapmak; ödünç aldığı eşyayı eksiksiz geri vermek; sınavda başkasının emeğini kendi emeği gibi göstermemek (her biri 3 puan)." + K, 6, (3, "Yalnız bir örnek yazan cevap 3 puan alır; \"dürüst olmak\" gibi davranış belirtmeyen ifadeler 1 puandır."))),
11: oyy("KG8", "kermeste limonata tezgâhı", "her birimde yinelenen 'hatalı notları bul' kalıbı",
  "Elçin, okul kermesinde arkadaşının hazır tozdan yaptığı limonatayı “Taze sıkılmış!” diye sattığını gördü. Geliri köpek barınağına verilecek olan tezgâhta arkadaşı, “İyi bir iş için satıyoruz, sorun olmaz.” dedi.\n\nHz. Şuayb'ın sözü: " + AYET.HUD88,
  ("Gelirin iyi bir işe verilmesinin bu satışı doğru yapıp yapmayacağını gerekçesiyle değerlendiriniz.", "Yapmaz. Amaç iyi olsa da alıcı yanlış bilgiyle aldatılmaktadır; Hz. Şuayb'ın uyarısı ve 'Bizi aldatan bizden değildir' hadisi her satışta geçerlidir." + K, 4, (2, "\"Doğru yapmaz\" yazıp alıcının aldatıldığını belirtmeyen cevap 2 puan alır.")),
  ("Elçin'in, Hz. Şuayb'ın güzel konuşma özelliğini örnek alarak arkadaşına söyleyebileceği iki üç cümle yazınız.", "Barınak için uğraşman çok güzel. Ama insanlar taze sıkılmış sanıp alıyor; “hazır limonata” yazarsak hem dürüst oluruz hem yine satarız. Kırıcı olmayan ve gerekçe içeren her konuşma kabul edilir.", 5, (3, "Nazik ama gerekçesiz bir uyarı 3 puan; suçlayan ya da korkutan bir konuşma 1 puan alır.")),
  ("Arkadaşı onu dinlemezse Elçin'in ayete göre nasıl davranması gerektiğini açıklayınız.", "Kendi üzerine düşeni yapmayı sürdürür: yanlış satışa katılmaz, gerekirse öğretmenine danışır; sonucu Allah'a bırakır, ümidini yitirmez." + K, 3, (1, "\"Vazgeçmemeli\" yazıp ne yapacağını belirtmeyen cevap 1 puan alır.")), uy="metin"),
13: oy(("Simgeleri sağdaki kavramlarla eşleştiriniz; kavramı verilmeyen simge için boş kutuya uygun bir kavram yazınız.", "1 – Ölçü ve tartıda hile. 3 – Eyke halkının yurdu. 4 – Kavmin helak edilmesi. 2 (kuyu) – Hz. Musa'nın Medyen'de kuyu başında yardım etmesi (her biri 2 puan).", 8, (6, "Doğru yazılan her eşleştirme 2 puandır; üç simgeyi doğru eşleştirip kuyuyu boş bırakan cevap 6 puan alır.")),
  ("Çatlak bina simgesinin anlattığı olaydan çıkarılabilecek bir dersi gerekçesiyle yazınız.", "Haksızlıkta ve inkârda ısrar eden toplumlar ayakta kalamaz; Medyen halkı uyarıları dinlemediği için helak olmuştur." + K, 4, (2, "\"Hile yapmamalıyız\" gibi bir ders yazıp olayla ilişkilendirmeyen cevap 2 puan alır.")), g=lambda yol: svgyaz(yol, simge13())),
14: oyy("KG11", "internette bal satışı", "test 41 ile aynı dürüst ve hileli çarşı karşılaştırması",
  "Bir müşteri, internet mağazasından 600 TL'ye bal aldı. Kavanozu boşaltıp tarttığında kavanozun 300 gram geldiğini gördü. Şikâyet edince satıcı, “İlanın altında yazıyordu.” dedi.",
  ("Müşterinin kaç gram bal aldığını ve ilana göre kaç gram bal bekleyeceğini yazınız.", "Aldığı bal: 1000 − 300 = 700 g. Beklediği bal: 1 kg, yani 1000 g (her biri 2 puan).", 4, (2, "Yalnız beklenen miktarı ya da yalnız alınan miktarı doğru yazan cevap 2 puan alır.")),
  ("Satıcının savunmasının Hz. Şuayb'ın uyarıları karşısında geçerli olup olmadığını gerekçesiyle açıklayınız.", "Geçerli değildir. Bilgi küçük yazıyla verilip başlıkta 1 kg bal denmiştir; alıcı ödediğinin karşılığını eksik almış, malı eksiltilmiştir." + K, 4, (2, "\"Geçerli değildir\" yazıp küçük yazının alıcıyı yanılttığını açıklamayan cevap 2 puan alır.")),
  ("Böyle bir haksızlığı önlemek için alışveriş sitesine konabilecek bir kural öneriniz ve nasıl işe yarayacağını yazınız.", "Başlıkta ürünün kabı olmadan net ağırlığı yazılsın. Böylece alıcı neye para ödediğini baştan görür, satıcı bilgiyi gizleyemez." + K, 4, (2, "Kuralı yazıp nasıl işe yarayacağını açıklamayan cevap 2 puan alır.")),
  g=lambda: C.afis("1 KG SÜZME BAL", ["Fiyatı: 600 TL", "Aynı gün kargo"], "Not: Ağırlığa cam kavanoz dâhildir."),
  gi="İlandaki ağırlık bilgisi ve alttaki not yalnız görseldedir.", uy="belge"),
15: oy(("İki hadisin ticaret ahlakı hakkında verdiği ortak mesajı kendi cümlelerinizle yazınız.", "Ticarette doğruluk ve güvenilirlik çok değerlidir; aldatmak ise Müslümana yakışmaz." + K, 5, (3, "Yalnız bir hadisin mesajını yazan cevap 3 puan alır.")),
  ("Bu mesajı Hz. Şuayb'ın kavmine yaptığı uyarılarla ilişkilendirerek açıklayınız.", "Hz. Şuayb da kavmini ölçü ve tartıda hileden sakındırıp dürüst ticarete çağırmıştır; hadisler aynı ilkeyi sürdürür." + K, 5, (3, "Hz. Şuayb'ın uyarısını yazıp hadislerle ortak yönünü belirtmeyen cevap 3 puan alır."))),
}
