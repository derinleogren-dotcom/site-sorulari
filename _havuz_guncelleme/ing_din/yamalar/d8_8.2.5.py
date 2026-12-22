# Din 8 · 8.2.5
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
M1 = "“Gördün mü, o hesap ve ceza gününü yalanlayanı!”"
M4 = "“Yazıklar olsun o namaz kılanlara ki,”"
M5 = "“Onlar namazlarını ciddiye almazlar.”"
M6 = "“Onlar (namazlarıyla) gösteriş yaparlar.”"
M7 = "“Ufacık bir yardıma bile engel olurlar.”"
def cz(f): return lambda yol: svgyaz(yol, f())
def seccade3():
    """T47: 1 ikindi vaktinin son dakikaları, 2 gelişigüzel serilmiş seccade, 3 tozlu katlı seccade"""
    import math
    o = ""
    for i in range(3):
        x = 8 + i * 139
        o += f'<rect x="{x}" y="8" width="126" height="118" fill="#f3ece0"/><rect x="{x}" y="92" width="126" height="34" fill="#c99f73"/>'
        if i == 0:
            cx, cy = x + 36, 48
            o += f'<circle cx="{cx}" cy="{cy}" r="27" fill="#fff" stroke="{C.KIR}" stroke-width="4"/>' + "".join(f'<path d="M{cx + 20 * math.sin(a):.1f} {cy - 20 * math.cos(a):.1f}L{cx + 23 * math.sin(a):.1f} {cy - 23 * math.cos(a):.1f}" stroke="{C.MET}" stroke-width="1.6"/>' for a in [j * math.pi / 6 for j in range(12)])
            for a, r, w in ((math.radians(50 * 6), 18, 2.2), (math.radians((7 + 50 / 60) * 30), 12, 3.4)): o += f'<path d="M{cx} {cy}L{cx + r * math.sin(a):.1f} {cy - r * math.cos(a):.1f}" stroke="{C.MET}" stroke-width="{w}"/>'
            o += f'<rect x="{x + 72}" y="22" width="46" height="54" fill="#f6b26b" stroke="#6b4420" stroke-width="3"/><circle cx="{x + 95}" cy="66" r="10" fill="#e8603c"/><rect x="{x + 73.5}" y="66" width="43" height="8.5" fill="#5f7f4a"/><path d="M{x + 95} 22V76" stroke="#6b4420" stroke-width="2"/>' + C.kutu(x + 7, 98, 112, 22, "Akşam ezanı: 20.00", 10, "#fff", C.KOYU, True, C.KOYU, 4, 30)
        if i == 1: o += f'<g transform="rotate(-14 {x + 62} 102)"><rect x="{x + 22}" y="90" width="80" height="26" fill="#a83a2c" stroke="#5e1d14" stroke-width="1.5"/><rect x="{x + 27}" y="94" width="70" height="18" fill="none" stroke="#f0c36a" stroke-width="1.6"/></g><path d="M{x + 88} 86l16 -7 2 12z" fill="#7f2a1f" stroke="#5e1d14"/>'
        if i == 2: o += "".join(f'<rect x="{x + 28}" y="{yy}" width="70" height="10" rx="3" fill="#a83a2c" stroke="#5e1d14" stroke-width="1.3"/>' for yy in (100, 90, 80)) + "".join(f'<circle cx="{x + 32 + (j * 17) % 62}" cy="{83 + (j * 7) % 26}" r="1.7" fill="#d9d4c8"/>' for j in range(22)) + f'<path d="M{x + 30} 80q8 -6 16 -1t16 -1t16 0t16 2" fill="none" stroke="#a39c8c" stroke-width="3"/><path d="M{x + 126} 8L{x + 96} 8M{x + 126} 8L{x + 126} 38M{x + 126} 8L{x + 104} 30M{x + 108} 8Q{x + 112} 22 {x + 126} 26M{x + 98} 8Q{x + 104} 30 {x + 126} 36" fill="none" stroke="#8d8d8d" stroke-width="1.1"/>'
        o += f'<rect x="{x}" y="8" width="126" height="118" fill="none" stroke="#8fa5ad"/>' + C.t(x + 63, 144, str(i + 1), 13, b=True, c=C.KOYU)
        if i < 2: o += C.ok(x + 127, 66, x + 138, 66)
    return C.svg(420, 152, o)
BT = [12, 28, 34]
BO = [12]
T = {
1: ok_(None, "Maûn, komşuların birbirinden istediği basit eşya ve küçük yardımlar demektir.", "Kartta mealdeki karşılığı 'ufacık bir yardım', örnekleri tencere, kova, balta, tuz ve iğne-iplik.", "Surenin adı bu küçük yardımları anlatır.",
  **sec("A", "Komşular arasında ödünç verilen basit eşya ve yardımlar", [
    ("Yoksullara her yıl belirli oranda verilen mal ve para", "Maûnu zekâtla karıştırır; karttaki örnekler günlük kullanım eşyalarıdır."),
    ("Komşuların evlerinde sakladığı değerli eşya ve takılar", "Eşya sözünü değerli mal diye anlar; tuz ve iğne-iplik değerli takı değildir."),
    ("Misafirler için hazırlanan sofralar ve verilen hediyeler", "Tencere ve tuza bakıp ikramı düşünür; kartta istenen ve ödünç verilen eşya anlatılıyor.")])),
2: ok_({"A": "Surenin mushaftaki sırası olan 107'yi ayet sayısı sanır.", "C": "Tabloda namazdan söz eden son satırı sayar, yardımla ilgili satırları eklemez.", "D": "Satır sayısını saymak yerine tahmin eder; tabloda yedi anlam satırı var."},
  "Tablodaki her satır bir ayettir; son satırın numarası surenin ayet sayısını verir.", "Numarası silinen satır 6. ayetten hemen sonra geliyor; yani 7. ayettir ve son satırdır.", "Surenin ayet sayısı 7'dir."),
3: ok_(None, "Maûn suresinde yoksula yedirmeyi özendirmeyenler kınanır; başkalarını da doyurmaya teşvik etmek bunun tersidir.", "Anne hem Yaşar Amca'yı sofraya çağırıyor hem de komşuların aşevi listesine yazılmasını istiyor.", "Davranış, yoksula yedirmeyi özendirmemenin tersidir.",
  **sec("C", "Yoksula yedirmeyi özendirmemek", [
    ("Namazlarıyla gösteriş yapmak", "Apartmana duyurmayı gösteriş sayar; anne kendini değil aşevini duyuruyor."),
    ("Hesap gününü yalanlamak", "Surenin ilk ayetini seçer; mesajlarda ahiret inancından söz edilmiyor."),
    ("Namazlarını ciddiye almamak", "Akşam vaktini namazla ilişkilendirir; yazışmanın konusu sofra ve aşevidir.")])),
4: ok_(None, "Maûn suresinde namazlarıyla gösteriş yapanlar kınanır; ibadet Allah için yapılır.", "Taslakta 'Bakın ne kadar dindarım' yazıyor, beğeni hedefi 500 ve paylaşım saati en çok kişiye göre seçilmiş.", "Taslak, ibadeti başkaları görsün diye yapmayı çağrıştırır.",
  **sec("A", "İbadeti Allah için değil, başkaları görsün diye yapmayı", [
    ("İbadeti aceleyle ve vaktini geçirerek önemsemeden yapmayı", "5. ayetteki tutumla karıştırır; taslakta geç kalma değil beğeni isteği var."),
    ("İbadet ederken ihtiyacı olan komşulara yardım etmeyi", "Paylaşım sözcüğünü yardım diye okur; paylaşılan bir fotoğraftır."),
    ("İbadeti tek başına değil, toplulukla birlikte yapmayı", "'Herkes' sözüne takılır; genç cemaati değil izleyenleri düşünüyor.")])),
5: ok_({"A": "Kınanan bir tutum olduğunu görür; kayıtta ibadet ya da gösteriş yok.", "B": "Surenin ilk ayetini genel uyarı sayar; kayıtta ahiret inancı anlatılmıyor.", "C": "Önemsememe sözünü komşuya uygular; bu ayet namazla ilgilidir."},
  "Surenin son ayeti, küçük yardımları esirgeyenleri kınar.", "Komşunun merdiveni var, istenen iş yalnız ampul değiştirmek; 'kimseye vermem' diyor.", "Bu davranış ufacık bir yardıma engel olmaktır."),
6: ok_({"A": "Surenin en uzun bölümünü seçer; çizelgede yetim ya da yoksul yok.", "B": "Namazla ilgili ayetleri karıştırır; Kerem namazını kimseye göstermiyor.", "C": "Dizi ve oyunu engel olmakla ilişkilendirir; ayet yardıma engel olmayı anlatır."},
  "Namazı ciddiye almamak; geciktirmek, unutmak ve özensiz kılmakla kendini gösterir.", "Kerem son dakikada aceleyle kılmış, oyundan dolayı unutmuş, 'Nasılsa sonra kılarım' deyip kılmamış.", "Durum, namazlarını ciddiye almayanları anlatan ayetle ilişkilidir."),
7: ok_(None, "Maûn, kolayca ödünç verilebilen basit eşya ve küçük yardımları kapsar.", "Panodaki tuzluk, kova ve iğne-iplik ucuz, günlük kullanılan ve geri verilebilen şeyler.", "Aynı özelliği taşıyan, ödünç istenen baltadır.",
  **sec("B", "“Odun kıracağım, baltanızı ödünç alabilir miyim?”", [
    ("“Yazlığımızı bu yaz için kiraya veriyoruz.”", "Eşyanın kullanıma verilmesine bakar; kiralamak ödünç vermek değildir."),
    ("“Altın bileziğim satılıktır, isteyen arasın.”", "Panoya asılan her ilanı uygun görür; satış bir yardım isteği değildir."),
    ("“Apartman aidatlarını ayın beşine kadar yatırın.”", "Apartmanla ilgili olmasını yeterli sayar; aidat ödünç alınan bir eşya değildir.")])),
8: ye("KG4", "atlanan ayet", "20 ve 33 ile aynı boş satırlı ayet tablosu",
  "Sena, Maûn suresinin anlamını ezberden sırayla deftere yazdı. Kontrol edince bir ayeti atladığını gördü.\n\n**Sena'nın atladığı ayet ve bu ayetin yeri aşağıdakilerin hangisinde doğru verilmiştir?**",
  sec("C", M5 + " – 4. ayetten sonra", [
    (M4 + " – 3. ayetten sonra", "Sırayı doğru düşünür ama defterde bu ayetin yazılı olduğunu gözden kaçırır."),
    (M7 + " – 6. ayetten sonra", "Son ayetin eksik kaldığını varsayar; defterin son satırında bu ayet var."),
    (M5 + " – 6. ayetten sonra", "Atlanan ayeti bulur, yerini karıştırır; namazı ciddiye almamak gösterişten önce gelir.")]),
  "Maûn suresi yedi ayettir; 4, 5 ve 6. ayetler namaz kılanların kınanan tutumlarını anlatır.",
  "Defterde altı satır var. 4. ayet olan 'Yazıklar olsun…' sözünden sonra doğrudan gösteriş ayetine geçilmiş; aradaki 5. ayet yazılmamış.",
  "Atlanan, namazlarını ciddiye almayanları anlatan 5. ayettir; yeri 4. ayetten sonradır.",
  lambda: Z.not_kagidi("Maûn suresinin anlamı", ["Gördün mü, o hesap ve ceza gününü yalanlayanı!", "İşte o, yetimi itip kakan,", "yoksula yedirmeyi özendirmeyen kimsedir.", "Yazıklar olsun o namaz kılanlara ki,", "Onlar (namazlarıyla) gösteriş yaparlar.", "Ufacık bir yardıma bile engel olurlar."]),
  "Hangi ayetin atlandığı yalnız defter sayfasından bulunur.", "belge"),
9: ok_({"B": "II'yi atlar; surenin 6. ayetinde namazlarıyla gösteriş yapanlar kınanır.", "C": "Ölçü ve tartıda hileyi bu surede sanır; o uyarı Mutaffifîn suresindedir.", "D": "Kur'an'da kınanan her davranışı bu surede arar; IV başka bir surenin konusudur."},
  "Maûn suresinde yetimi itip kakmak, yoksulu gözetmemek, namazda gaflet ve gösteriş, küçük yardıma engel olmak kınanır.", "I 2. ayette, II 6. ayette, III 7. ayette geçiyor. IV Mutaffifîn suresinin konusudur.", "Surede kınananlar I, II ve III'tür."),
10: ok_(None, "Aynı iyilik, niyete göre ihlaslı ya da gösterişli olabilir.", "Aslı yardımını kimseye söylemiyor. Cemre 'Bakın ne kadar yardımseverim' diyerek övülmek istiyor.", "Aslı'da ihlas, Cemre'de surede kınanan gösteriş vardır.",
  **sec("C", "Aslı'nın davranışında ihlas, Cemre'ninkinde kınanan gösteriş vardır.", [
    ("Aslı'nın davranışında gösteriş, Cemre'ninkinde ise ihlas vardır.", "Kavramları ters kullanır; övülmek için paylaşmak ihlas değildir."),
    ("İkisi de yardım ettiği için davranışlarının değeri birbirine eşittir.", "Yalnız yapılan işe bakar; surede gösteriş niyeti kınanıyor."),
    ("Cemre'nin yardımı daha çok duyulduğu için surenin mesajına daha yakındır.", "Duyurmayı özendirmek sayar; Cemre kampanyayı değil kendini övüyor.")])),
11: ok_({"B": "Konuyu doğru bulur; Maûn'un Mekke sütununda verildiğine bakmaz.", "C": "Dönemi doğru bulur; miras hukuk konusudur ve Medine sütunundadır.", "D": "Medine sütununu okur; orada Bakara, Nisâ ve Enfâl var, Maûn yok."},
  "Mekke döneminde inen surelerde daha çok iman, ahiret ve ahlak konuları işlenir.", "Maûn, tabloda Mekke dönemi örnekleri arasında. İlk ayeti hesap ve ceza gününü yalanlayandan söz eder.", "Cevap Mekke dönemi ve ahirete inanmaktır."),
13: ok_(None, "Ayetler inanç ile davranışı birbirine bağlar.", "Hesap gününü yalanlayan kişi, 'işte o' denilerek yetimi itip kakan ve yoksulu gözetmeyen kişi olarak tanıtılıyor.", "Ahirete inanmamak, insanlara karşı tutumu da bozar.",
  **sec("C", "Ahirete inanmamak, kişinin yetime ve yoksula karşı tutumunu bozabilir.", [
    ("Yetimin ve yoksulun ihtiyaçlarını karşılamak önce yakınlarının görevidir.", "Sorumluluğu akrabaya verir; ayetlerde böyle bir ayrım yapılmıyor."),
    ("Yoksula yardım eden herkes hesap gününe inandığını göstermiş olur.", "Bağlantıyı tersinden kurar; ayet inanmayanın davranışını anlatıyor."),
    ("Yetim ve yoksullar, ahirette ötekilerden daha az hesap verecektir.", "Hesap günü ile yetimi yan yana görüp bağ kurar; ayette böyle bir bilgi yok.")])),
14: ok_({"A": "Artışı doğru bulur, toplamı eksik yapar: 8 + 14 + 20 + 26 = 68.", "B": "Son haftanın değerini toplam sanır, artışı doğru bulur.", "C": "Toplamı doğru bulur; ilk haftanın değerini artış miktarı sanır."},
  "Toplam, sütunların değerleri toplanarak; artış, ardışık haftalar arasındaki farkla bulunur.", "8 + 14 + 20 + 26 = 68. 14 − 8 = 6, 20 − 14 = 6, 26 − 20 = 6.", "Toplam 68, haftalık artış 6'dır."),
15: ye("KG10", "ayet levhasının yeri", "5, 31 ve 39 ile aynı 'hangi ayet' sorusu",
  "Okulun Kur'an kulübü, Maûn suresinin son ayetini bir levhaya yazdı: " + M7 + " Levha, bu ayetin öğüdünün her gün yaşandığı bir yere asılacak.\n\n**Levha için en uygun yer aşağıdakilerden hangisidir?**",
  sec("B", "Öğrencilerin kalem ve cetvel ödünç aldığı rafın yanı", [
    ("Yarışmalarda kazanılan kupaların durduğu dolabın yanı", "Çok kişinin göreceği yeri seçer; ayet başarıyı değil küçük yardımı anlatır."),
    ("Kantinde satılan yiyeceklerin fiyat listesinin yanı", "Alışverişi yardımla karıştırır; satılan yiyecek ödünç verilen eşya değildir."),
    ("Yazılı sınav tarihlerinin ilan edildiği panonun yanı", "Her gün bakılan yeri uygun görür; sınav takvimi yardımlaşmayla ilgili değildir.")]),
  "Son ayet, küçük bir yardımı bile esirgemeyi kınar; öğüdü, basit eşyayı ihtiyacı olana vermektir.",
  "Kalem ve cetvel, bugünün maûnudur: basit, ucuz ve ödünç verilebilir eşyalar.",
  "En uygun yer, ödünç rafının yanıdır."),
16: ok_(None, "Surede yetimi itip kakanlar kınanır; yetime sahip çıkmak herkesin sorumluluğudur.", "Kerem'in babası vefat etmiş ve onunla alay ediliyor. Birinci seçenekte Kerem oyuna katılıyor, alay edenler uyarılıyor.", "Uygun olan, birinci seçenek ve yetimi koruma gerekçesidir.",
  **sec("D", "Birinci seçenek; çünkü yetimi incitmek kınanır, ona sahip çıkılmalıdır.", [
    ("İkinci seçenek; çünkü yetime sahip çıkmak akrabalarının görevidir.", "Sorumluluğu aileye bırakır; sure bunu okuyan herkese söylüyor."),
    ("Birinci seçenek; çünkü Kerem ileride bu iyiliğin karşılığını verebilir.", "Seçeneği doğru bulur, iyiliği karşılık beklentisine bağlar."),
    ("İkinci seçenek; çünkü alayı başlatan kişi kendisi değildir.", "Gülmeyi zararsız sayar; alay edenlere gülmek yetimi incitmeye ortak olmaktır.")])),
17: ye("KG7", "yargı–dayanak tablosu", "36 ile aynı D/Y ağacı",
  "Burak, Maûn suresinden üç yargı çıkardı ve her birinin karşısına dayandığı ayetin numarasını yazdı.\n\n**Burak hangi yargıların dayanağını doğru yazmıştır?**",
  sec("B", "I ve III", [
    ("Yalnız I", "7. ayetin konusunu hatırlamaz; 'ufacık bir yardım' küçük iyilikleri anlatır."),
    ("II ve III", "5. ayeti ahiretle ilgili sanır, 6. ayetteki gösterişi atlar."),
    ("I, II ve III", "Yargıların doğru olmasına bakar; II doğru bir yargıdır ama dayanağı 1-3. ayetlerdir.")]),
  "Bir yargının dayanağı, o konuyu doğrudan anlatan ayettir.",
  "I: 6. ayet gösterişi anlatır, doğru. II: 5. ayet namazı ciddiye almamayla ilgilidir; ahiret ve davranış ilişkisi 1-3. ayetlerdedir. III: 7. ayet ufacık yardımdır, doğru.",
  "Dayanağı doğru yazılanlar I ve III'tür.",
  lambda: Z.tablo(["", "Yargı", "Dayandığı ayet"], [["I", "İbadet, başkaları görsün diye yapılmamalıdır.", "6. ayet"], ["II", "Ahiret inancı, insanlara davranışı etkiler.", "5. ayet"], ["III", "Küçük yardımlar da esirgenmemelidir.", "7. ayet"]], baslik="Burak'ın notları", sol_w=60),
  "Yargılar ve yazılan ayet numaraları yalnız tablodadır.", "tablo"),
18: ok_(None, "Bir öğüt, kınanan davranışın tersini ister.", "Duhâ suresinde 'yetimi ezme' ve 'isteyeni azarlama' buyruluyor. Maûn suresinde kınanan, yetimi itip kakmaktır.", "Öğüt, yetimi itip kakmanın karşıtıdır.",
  **sec("A", "Yetimi itip kakmak", [
    ("Namazla gösteriş yapmak", "Kınanan tutumlardan birini seçer; Duhâ ayetlerinde ibadetten söz edilmiyor."),
    ("Hesap gününü yalanlamak", "Surenin ilk ayetine bakar; verilen ayetlerin konusu yetim ve isteyendir."),
    ("Namazı önemsememek", "Emir biçimindeki sözü namaz emri sanır; ayetler insanlara davranışla ilgilidir.")])),
19: ye("KG9", "gıda kolisi kampanyası planı", "49 ile aynı olumsuz soru; gösteriş örneği bariz",
  "Bir okul, ihtiyaç sahibi ailelere gıda kolisi dağıtacak. Planda şunlar yazıyor: “Koliler cuma günü ailelerin evine bırakılacak. Kolileri alan ailelerin fotoğrafları okulun sayfasında yayımlanacak.” Rehber öğretmen, planın bir bölümünün Maûn suresinin mesajıyla uyuşmadığını söyledi.\n\n**Planı surenin mesajına uygun hâle getirecek değişiklik hangisidir?**",
  sec("D", "Fotoğraf yerine kaç koli toplandığını yayımlamak", [
    ("Dağıtımı ailelerin evi yerine okul bahçesinde yapmak", "Dağıtım yerini sorun sanır; bahçede vermek ailelerin görünmesini artırır."),
    ("Fotoğraflara kolileri hazırlayan öğrencileri de eklemek", "Emeği göstermek ister; gösteriş artar, aileler yine paylaşılmış olur."),
    ("Kolilerin üzerine bağış yapanların adlarını yazmak", "Teşekkür etmeyi düşünür; yardım, verenin adını duyurma aracına dönüşür.")]),
  "Surede gösteriş kınanır; ihtiyaç sahibi de incitilmemelidir. Yardım, kimseyi teşhir etmeden de duyurulabilir.",
  "Sorun, ailelerin fotoğraflarının yayımlanmasıdır. Koli sayısı kampanyayı duyurur ama aileleri ve verenleri öne çıkarmaz.",
  "Uygun değişiklik, fotoğraf yerine koli sayısını yayımlamaktır."),
20: ok_({"A": "Dün ve önceki gün ezberlenen 2 ve 3. ayetleri seçer.", "B": "Takvimde üç gün tamamlandığını görür, sayarken 4. günü atlayıp 5. ayete geçer.", "D": "Boş satır son satır olduğu için surenin son ayetini yazar."},
  "Her gün bir ayet ezberleniyorsa dördüncü gün 4. ayete gelinir.", "Pazartesi 1, salı 2, çarşamba 3; perşembe 4. ayet: 'Yazıklar olsun o namaz kılanlara ki,'", "Bugün ezberlenecek olan 4. ayettir.",
  g=cz(lambda: Z.tablo(["Gün", "Ezberlenecek ayet", "Durum"], [["Pazartesi", "1. ayet", "✓"], ["Salı", "2. ayet", "✓"], ["Çarşamba", "3. ayet", "✓"], ["Perşembe (bugün)", "?", "–"]], baslik="Zehra'nın ezber takvimi", sol_w=190)), gorsel_islev="Hangi ayetlerin ezberlendiği yalnız takvimdedir."),
21: ye("KG14", "eksik kalan yazı", "dört öğrencinin görüş kartı kalıbı",
  "Duygu, Maûn suresini tanıtan yazısında şöyle dedi: “Sure, yardımlaşmayı öğütler. Yetimi koruyan, yoksulu doyuran, komşusuna eşyasını ödünç veren kişi surenin istediği her şeyi yapmış olur.” Öğretmeni, surenin bir yönünün yazıda hiç yer almadığını söyledi.\n\n**Yazıya hangi cümle eklenirse bu eksik giderilir?**",
  sec("C", "“Bu kişi, ibadetini de özenle ve gösterişten uzak yapmalıdır.”", [
    ("“Bu kişi, yardımına en yakın komşusundan başlamalıdır.”", "Yardım konusunu genişletir; yazıda zaten yardımlaşma var, eksik olan ibadettir."),
    ("“Bu kişi, ödünç verdiği eşyanın geri gelmesini beklememelidir.”", "Son ayeti ayrıntılandırır; surede böyle bir şart da yoktur."),
    ("“Bu kişi, yetimler için çevresinden destek toplamalıdır.”", "Yetim konusunu tekrarlar; yazı bu yönü zaten anlatıyor.")]),
  "Maûn suresi inancı, ibadeti ve insanlarla ilişkiyi birlikte ele alır.",
  "Yazıda yetim, yoksul ve ödünç verme var. 4-6. ayetlerdeki namazı ciddiye alma ve gösterişten kaçınma hiç anılmıyor.",
  "Eksik, ibadetle ilgili cümleyle giderilir."),
22: ok_(None, "İlk ayetteki 'din' kelimesi hesap ve ceza gününü anlatır.", "Ayet, bu günü yalanlayan yani ahirette hesap verileceğine inanmayan kişiden söz ediyor.", "Kınanan, ahirette hesap verileceğine inanmayan kişidir.",
  **sec("A", "Ahirette hesap verileceğine inanmayan kişi", [
    ("Dinî bilgileri yeterince öğrenmemiş olan kişi", "'Din' kelimesini din bilgisi diye anlar; mealde hesap günü olarak verilmiş."),
    ("Başka bir dine inanan insanlarla yaşayan kişi", "'Din' kelimesini günümüzdeki anlamıyla alır; ayette bu anlam yok."),
    ("Borçlarının hesabını düzenli tutmayan kişi", "'Hesap' sözünü para hesabı sanır; anlatılan ahiretteki hesaptır.")])),
23: ok_(None, "Hesap vereceğine inanmayan kişide sorumluluk duygusu zayıflar.", "İlk kutuda inanmamak, son kutuda yetimi itip kakmak var; boş kutu bu ikisini bağlamalı.", "Boş yere, kişinin sorumluluk duymaması yazılır.",
  **sec("A", "Yaptıklarından sorulacağını düşünmediği için sorumluluk duymaz.", [
    ("Ahirette karşılığını almak için çevresindekilere yardım eder.", "İnanan kişinin tutumunu yazar; ilk kutuda inanmamak var."),
    ("Yetim ve yoksulların kendisinden daha çok hakkı olduğunu düşünür.", "Son kutudaki kişileri görür; bu düşünce itip kakmaya yol açmaz."),
    ("Namazını başkalarının göreceği yerlerde kılmaya başlar.", "Surenin sonraki ayetlerine geçer; bu, yetime davranışı açıklamaz.")])),
24: ok_({"A": "Kasım'dan aralığa artışı bulur: (70 − 50) ÷ 50 = %40.", "C": "Sayı farkı olan 30'u yüzde olarak yazar.", "D": "Ekim'den kasıma artışı bulur: (50 − 40) ÷ 40 = %25."},
  "Yüzde artış, artan miktarın başlangıç değerine oranıdır.", "Ekim 40, Aralık 70 koli: 70 − 40 = 30 artış. 30 ÷ 40 = 0,75.", "Artış %75'tir."),
25: ok_(None, "Hadis, komşusunun açlığına ilgisiz kalanı uyarır; Maûn suresi de yoksulu gözetmeyeni kınar.", "'Komşusu açken tok yatan' sözü ile 'yoksula yedirmeyi özendirmeyen' ifadesi aynı ilgisizliği anlatır.", "En yakın ayetler 2 ve 3. ayetlerdir.",
  **sec("D", "2 ve 3. ayetler: yetim ve yoksula ilgisizlik", [
    ("1. ayet: hesap ve ceza gününü yalanlama", "'Bizden değildir' sözünü inançla ilişkilendirir; hadis davranışı uyarıyor."),
    ("5. ayet: namazları ciddiye almama", "Gece yatmayı namazla ilişkilendirir; hadisin konusu aç komşudur."),
    ("6. ayet: namazlarıyla gösteriş yapma", "Kınanan her tutumu eş tutar; hadiste gösterişten söz edilmiyor.")])),
26: ok_({"B": "İhlası görür; son ayetteki ufacık yardımı not II ile ilişkilendirmez.", "C": "Namaz ile davranışı ayrı sayar; surede namaz kılıp yardıma engel olanlar kınanır.", "D": "Notların tümünü onaylar; III, surenin asıl mesajıyla çelişir."},
  "Sure, ibadette ihlası ve insanlara yardımı birlikte ister.", "I 6. ayetle, II 7. ayetle uyumlu. III ise namaz kılıp yardıma engel olanların kınanmasına aykırı.", "Uyumlu olanlar I ve II'dir."),
27: ok_(None, "Maûn, küçük yardımlarla komşuluk bağlarını güçlendirir.", "Komşusunun adını bilen hane 6'dan 21'e, 'Komşuma güvenirim' diyenler %30'dan %75'e çıkmış.", "En önemli katkı, güven ve dayanışmanın güçlenmesidir.",
  **sec("D", "Komşular arasında güven ve dayanışmayı güçlendirmesi", [
    ("Ailelerin yeni eşya almasını tümüyle ortadan kaldırması", "Ödünç verilen eşyanın artmasından bunu çıkarır; ankette satın alma sorulmamış."),
    ("Apartmana daha çok ailenin taşınmasını sağlaması", "6'dan 21'e artışı yeni aile sanır; bu, komşusunun adını bilenlerin sayısıdır."),
    ("Dolaptaki eşyaların daha uzun süre dayanmasını sağlaması", "Eşya sayısına bakar; tabloda eşyaların durumuyla ilgili bilgi yok.")])),
29: ok_(None, "Maûn anlayışı, basit eşyanın ihtiyacı olanla karşılıksız paylaşılmasıdır.", "Levhada tuz, kova ve balta gibi eşyaların komşudan rahatça istendiği yazıyor.", "Benzer uygulama, ortak alet dolabıdır.",
  **sec("D", "Apartmandakilerin merdiven ve matkabı ortak dolapta paylaşması", [
    ("Bir mağazanın merdiven ve matkabı günlük ücretle kiralaması", "Eşyanın elden ele geçmesine bakar; kiralamada para karşılığı var."),
    ("Komşuların kullanmadıkları eşyaları pazarda satması", "Eski eşyanın değerlenmesini görür; satmak ödünç vermek değildir."),
    ("Apartmana yeni bir güvenlik kamerası taktırılması", "Komşulukla ilgili her işi uygun sayar; kamera paylaşılan bir eşya değildir.")])),
30: ye("KG16", "ayetler ve ters davranışlar", "12 ve 40 ile aynı eşleştirme kalıbı",
  "Bir öğrenci, Maûn suresindeki dört ayeti seçip her birinin karşısına ayette kınanan tutumun tersi olan bir davranış yazdı. Satırlardan birinde davranış, karşısındaki ayete ait değildir.\n\n**Yanlış yazılan satır hangisidir?**",
  sec("D", "7. ayetin satırı", [
    ("2. ayetin satırı", "Maça çağırmayı önemsiz bulur; yetimi yalnız bırakmamak itip kakmanın tersidir."),
    ("3. ayetin satırı", "Gönüllü aramayı yardım saymaz; başkalarını yedirmeye özendirmek tam da ayetin istediğidir."),
    ("5. ayetin satırı", "Oyunu durdurmayı ibadetle ilişkilendirmez; vakte önem vermek namazı ciddiye almaktır.")]),
  "Her davranış, kınanan tutumun karşıtı olmalıdır: itip kakmak–sahip çıkmak, esirgemek–vermek gibi.",
  "7. ayet ufacık yardıma engel olmayı anlatır; tersi yardım etmektir. İbadeti anlatmamak ise 6. ayetteki gösterişin tersidir.",
  "Yanlış satır 7. ayetin satırıdır.",
  lambda: Z.tablo(["Ayet", "Tersi olan davranış"], [["2. ayet", "Babası vefat eden arkadaşını maça çağırmak"], ["3. ayet", "Aşevi için arkadaşlarından gönüllü bulmak"], ["5. ayet", "Namaz vakti gelince oyunu durdurmak"], ["7. ayet", "Kıldığı namazı kimseye anlatmamak"]], baslik="Ayetler ve davranışlar", sol_w=110),
  "Ayetlerin karşısına yazılan davranışlar yalnız tablodadır.", "tablo"),
31: ye("KG5", "kan bağışı paylaşımları", "15 ile aynı sohbet; 4 ile aynı fotoğraf paylaşma olayı",
  "Muhtar Sami ile Fikret kan bağışında bulundu; ikisi de bağış anının fotoğrafını paylaştı. Fotoğrafların altına yazdıkları aşağıda verilmiştir.\n\n**Maûn suresinde kınanan gösteriş kimin paylaşımında ve hangi nedenle görülmektedir?**",
  sec("C", "Fikret'in; çünkü amacı övülmek ve beğeni almaktır.", [
    ("Muhtar Sami'nin; çünkü yaptığı iyiliği başkalarına duyurmuştur.", "Her duyuruyu gösteriş sayar; Sami kendini değil kan ihtiyacını anlatıyor."),
    ("İkisinin de; çünkü iyilik paylaşılınca gösterişe dönüşür.", "Yalnız fotoğraf paylaşılmasına bakar; belirleyici olan paylaşma amacıdır."),
    ("Fikret'in; çünkü başkalarının kan vermesine engel olmuştur.", "Kişiyi doğru bulur, nedeni yanlış yazar; Fikret kimseyi engellememiştir.")]),
  "Gösteriş, iyiliğin duyulması değil, övülmek amacıyla yapılmasıdır.",
  "Sami 'Siz de gelin' diyerek başkalarını iyiliğe çağırıyor. Fikret 'Benim kadar veren yok' diyerek beğeni bekliyor.",
  "Gösteriş, övülmek isteyen Fikret'in paylaşımındadır.",
  lambda: Z.balon([("Muhtar Sami", "Hastanede kana ihtiyaç var, sıra yok. Siz de gelin."), ("Fikret", "Bu mahallede benim kadar kan veren yok! Beğenilerinizi bekliyorum.")]),
  "Paylaşımların altına yazılanlar yalnız konuşma balonlarındadır.", "belge"),
32: ok_(None, "Hadis tebessümü sadaka sayar; Maûn suresi ufacık yardımı esirgemeyi kınar.", "Tebessüm de ufacık yardım da küçük görünen iyiliklerdir. Biri övülüyor, ötekini esirgemek kınanıyor.", "Küçük iyilikler değerlidir ve esirgenmemelidir.",
  **sec("D", "Küçük görünen iyilikler de değerlidir ve esirgenmemelidir.", [
    ("Güler yüzlü olan kişinin eşya ile yardım etmesine gerek kalmaz.", "Tebessümü öteki yardımların yerine koyar; sure eşya yardımını da ister."),
    ("Yapılan iyiliğin değeri, karşılanan ihtiyacın büyüklüğüyle ölçülür.", "Büyük yardımı üstün tutar; iki metin de küçük iyilikten söz ediyor."),
    ("Bir iyiliğin sadaka sayılması için kardeşler arasında yapılması gerekir.", "'Kardeşine' sözünü yalnız öz kardeş sanır; hadis bütün müminleri anlatır.")])),
33: ok_({"A": "4. ayetteki 'yazıklar olsun' sözünü inançla, 7. ayeti ibadetle ilişkilendirir; ayet yardımı anlatır.", "C": "İki etiketi yer değiştirerek yazar; namaz ibadet, ufacık yardım sosyal konudur.", "D": "4. ayeti doğru etiketler; 7. ayeti ilk ayetle aynı konuda sanır."},
  "Namazla ilgili ayetler ibadet, insanlara yardımla ilgili ayetler sosyal konuya girer.", "4. ayet namaz kılanlardan, 7. ayet ufacık yardıma engel olmaktan söz ediyor.", "Sırasıyla İbadet ve Sosyal yazılır."),
35: ok_(None, "Maûn suresi, yoksulu doyurmayı ve buna özendirmeyi ister.", "Aile her akşam ihtiyaç sahibi komşuları için üç fazla tabak koyuyor; gelemeyenlere yemek bırakıyor.", "Aynı amaca hizmet eden uygulama askıda ekmektir.",
  **sec("A", "Fırınlarda ihtiyaç sahipleri için “askıda ekmek” bırakılması", [
    ("Restoranların iftar menülerini erken rezervasyonla ucuzlatması", "Ramazan ve yemek konusuna bakar; indirim ihtiyaç sahibini doyurmaz."),
    ("Komşuların sırayla birbirlerine iftar yemeği daveti vermesi", "Sofra paylaşmayı yeterli sayar; aile özellikle ihtiyaç sahiplerini gözetiyor."),
    ("Ailelerin artan yemekleri ertesi gün için dolapta saklaması", "İsrafı önlemeyi aynı amaç sanır; burada başkasını doyurmak yok.")])),
36: ok_({"A": "I'i doğru sayıp D-D-D yolunu izler; Maûn suresi Mekke döneminde inmiştir.", "B": "III'ü yanlış sayıp Y-D-Y yoluna girer; yoksulu gözetmemek 3. ayette kınanır.", "D": "II'yi yanlış sayıp Y-Y-D yoluna girer; gösteriş 6. ayette kınanır."},
  "Maûn suresi Mekke döneminde inmiştir; gösterişi ve yoksulu gözetmemeyi kınar.", "I yanlış, II doğru, III doğru. Ağaçta Y-D-D yolu izlenir.", "Merve 5 numaralı çıkışa ulaşır."),
37: ye("KG8", "gezi parası", "16 ile aynı yol ayrımı şeması; gösteriş konusu yineleniyor",
  "Sınıf gezisine katılmak isteyen Elif, babası vefat ettiği için gezi ücretini ödeyemeyeceğini yalnız öğretmenine söyledi.\n\n**Maûn suresinin yetimlerle ilgili uyarısına göre öğretmenin en uygun davranışı hangisidir?**",
  sec("D", "Ücreti okul aile birliğinden sessizce karşılatmak", [
    ("Elif için sınıfta para toplanacağını duyurmak", "Yardım etmeyi yeterli görür; herkesin önünde duyurmak Elif'i incitir."),
    ("Elif'e gezi günü okulda başka bir görev vermek", "Sorunu gizlice çözer ama Elif'i geziden, yani arkadaşlarından ayırır."),
    ("Elif'in ücreti gelecek yıl ödemesini istemek", "Süre vermeyi çözüm sanır; borç, Elif'in yükünü kaldırmaz.")]),
  "Surede yetimi itip kakmak kınanır; yetime yardım ederken onuru da korunmalıdır.",
  "Elif durumu yalnız öğretmenine söylemiş; duyulmasını istemiyor. Ücretin sessizce karşılanması hem katılmasını sağlar hem onu incitmez.",
  "En uygun davranış, ücreti sessizce karşılatmaktır."),
38: ye("KG17", "otobüste şarj aleti", "5 ve 28 ile aynı davranış kartları",
  "Uzun bir otobüs yolculuğunda telefonunun şarjı biten yaşlı bir yolcu, ailesini arayabilmek için dört gençten şarj aleti istedi. Dördünün de çantasında alet vardı.\n\n**Hangi gencin davranışı Maûn suresinin son ayetindeki uyarıya uygundur?**",
  sec("C", "Aleti verip inerken geri almak istediğini söyleyen Aylin", [
    ("Aletin yanında olmadığını söyleyip özür dileyen Berke", "Kibar konuşmasına bakar; Berke aleti olduğu hâlde vermiyor."),
    ("Aleti yarım saati elli liraya kullandıran Çağan", "İhtiyacın giderilmesini yeterli sayar; ücret istemek ödünç vermek değildir."),
    ("Görevliden istemesini önerip müziğine dönen Defne", "Yol göstermeyi yardım sayar; Defne elindeki küçük yardımı esirgiyor.")]),
  "Son ayet, elindeki küçük yardımı esirgemeyi kınar. Ödünç verilen eşyanın geri istenmesi doğaldır.",
  "Aylin aleti karşılıksız veriyor. Berke saklıyor, Çağan para istiyor, Defne başkasına yönlendiriyor.",
  "Uygun davranan Aylin'dir."),
39: ye("KG11", "namaz uygulamasının özelliği", "5, 6 ve 15 ile aynı 'hangi ayet' sorusu",
  "Bir grup öğrenci, namaz vakitlerini gösteren bir telefon uygulaması tasarlıyor. Maûn suresinin 6. ayetinde şöyle buyrulur: " + M6 + "\n\n**Uygulamaya önerilen özelliklerden hangisi, ayette kınanan tutuma yol açabilir?**",
  sec("D", "Kılınan namazlara puan verip kullanıcıları sıralayan liste", [
    ("Namaz vaktine on dakika kala uyarı veren bildirim", "Her hatırlatmayı gösteriş sayar; bildirim yalnız kullanıcıya gelir."),
    ("Bulunulan yere göre kıble yönünü gösteren pusula", "Teknolojiyi sakıncalı sanır; kıbleyi bulmak namaz için gereklidir."),
    ("Namazda okunan surelerin anlamını veren sayfa", "Bilgi vermeyi övünmek sayar; anlamını bilmek namazı özenli kılmaya yardım eder.")]),
  "Gösteriş, ibadeti başkalarının beğenisi için yapmaktır.",
  "Sıralama listesi, kılınan namazı herkese gösterir ve yarışa dönüştürür. Öteki özellikler yalnız kullanıcının ibadetine yardım eder.",
  "Gösterişe yol açabilecek özellik, puanlı sıralama listesidir."),
40: ok_({"B": "İki yardım durumunu değiştirir; makas ufacık yardıma, aşevi yoksulu doyurmaya aittir.", "C": "Yetim ile yoksulu karıştırır; babası vefat etmiş çocuk yetimdir.", "D": "İbadetle ilgili iki durumu değiştirir; son ana bırakmak önemsememektir."},
  "Her durum, tarif ettiği kınanan tutumla eşleştirilir.", "Yetim: babası vefat etmiş çocuk (c). Yoksul: aşevi (e). Önemsememe: son ana bırakma (d). Gösteriş: duyurma (a). Esirgeme: makas (b).", "Eşleştirme 1-c, 2-e, 3-d, 4-a, 5-b olur."),
41: ye("KG13", "camiye giderken", "O9 ile aynı söz; 15 ile aynı sohbet kalıbı",
  "Yusuf camiye giderken poşeti yırtılan yaşlı bir kadının dökülen eşyalarını topladı ve onu evine kadar götürdü. Cemaate yetişemeyince namazını tek başına kıldı. Arkadaşı, “Senin işin ibadetti, yardımı başkası yapardı.” dedi.\n\n**Maûn suresine dayanan Yusuf'un arkadaşına vereceği en uygun cevap hangisidir?**",
  sec("B", "“İbadet ile insanlara yardım birbirinden ayrılmaz, ikisi de görevimdir.”", [
    ("“Yardım ettiğim için bugünkü namazı kılmasam da olurdu.”", "Yardımı namazın yerine koyar; sure ibadeti de ciddiye almayı ister."),
    ("“Yolda beni gören çok kişi vardı, yardım etmem gerekirdi.”", "Yardımı görülmeye bağlar; bu, surede kınanan gösteriş düşüncesidir."),
    ("“O kadın akrabam olsaydı yardım etmem daha doğru olurdu.”", "Yardımı yakınlıkla sınırlar; surede böyle bir ayrım yoktur.")]),
  "Maûn suresi, namaz kılıp insanlara yardımı esirgeyenleri kınar; ibadet ile iyilik birlikte yaşanır.",
  "Yusuf hem yardım etmiş hem namazını kılmış. Arkadaşı ise ibadet ile yardımı ayrı işler gibi görüyor.",
  "Uygun cevap, ikisinin birbirinden ayrılmadığını söyleyendir."),
42: ye("KG16", "ödünç dolabının kuralları", "23 ile aynı '?' akış şeması",
  "Bir apartmanda herkesin kullanacağı bir ödünç dolabı kuruldu. Yönetici, dolabın kapağına asılacak kuralları yazdı; son kuralı komşulara bıraktı.\n\n**Son kural olarak hangisi yazılırsa dolap “maûn” anlayışına uygun olur?**",
  sec("B", "Komşular, ihtiyaç duydukları eşyayı ücretsiz alır.", [
    ("Komşular, eşya koydukları kadar eşya alabilir.", "Eşitliği şart sayar; eşyası olmayan komşu yardım alamaz."),
    ("Komşular, aldıkları her eşya için kiraya katılır.", "Masrafı paylaşmayı düşünür; maûn karşılıksız verilen küçük yardımdır."),
    ("Komşular, eşyayı yöneticinin yakınları aracılığıyla alır.", "Düzen kurmayı amaçlar; yardımın yolunu gereksiz yere zorlaştırır.")]),
  "Maûn, basit eşyanın ihtiyacı olana karşılıksız ödünç verilmesidir.",
  "İlk üç kural eşyanın korunmasıyla ilgili. Son kural, eşyayı kimin ve nasıl alacağını söylemeli; maûn anlayışında bunun ölçüsü ihtiyaçtır.",
  "Uygun kural, ihtiyaç duyulan eşyanın ücretsiz alınmasıdır.",
  lambda: Z.not_kagidi("Ödünç dolabı kuralları", ["Aldığın eşyanın adını deftere yaz.", "Eşyayı temiz geri getir.", "Bozulan eşyayı yöneticiye haber ver.", "?"], numara=True),
  "Yazılmış kurallar yalnız görseldedir.", "belge"),
43: ok_({"A": "Toplamın en çok arttığı günü yanlış okur, 24 kişiyi yüzde sanır.", "B": "Perşembe çizginin düz olmasını azalma sayar; cuma artışını 24 − 15 = 9 yerine 6 bulur.", "C": "Artışların 5, 6, 0 ve 9 olduğunu hesaplamaz, 24'ü sınıfın tamamı sayar."},
  "Grafik toplam sayıyı gösterdiği için o gün ezberleyenler, önceki günle farktan bulunur.", "Perşembe: 15 − 15 = 0. Cuma: 24 kişi; 24 ÷ 30 = 0,80.", "Perşembe yeni ezberleyen yok, cuma sınıfın %80'i tamamlamış."),
44: ok_(None, "Hadiste hayırlı olmanın ölçüsü insanlara faydalı olmaktır.", "Surede kınananlar yetimi itip kakıyor, yoksulu gözetmiyor, ufacık yardıma engel oluyor; kimseye faydaları yok.", "Bu kişiler hadisteki tanımdan uzaktır.",
  **sec("C", "Yetime, yoksula ve komşuya faydaları olmadığı için hadisteki tanımdan uzaktırlar.", [
    ("Namaz kıldıkları için insanlara faydaları olmasa da hadisteki tanıma uyarlar.", "İbadeti yeterli görür; hadis ölçü olarak insanlara faydayı alıyor."),
    ("Yaptıklarıyla çevrelerinde tanındıkları için hadisteki tanıma yaklaşırlar.", "Gösterişle gelen ünü fayda sanır; tanınmak insanlara yarar sağlamaz."),
    ("Yoksul oldukları için yardım edemezler, bu yüzden tanımın dışında kalırlar.", "Yardım etmemeyi imkânsızlıkla açıklar; ufacık yardıma engel oluyorlar.")])),
45: ok_({"A": "Kartı doğrudan okur; 107. sıradan önce 106 sure olduğunu hesaplamaz.", "C": "Mekke döneminde inmeyi ilk sure olmak sanır, I'i de gözden kaçırır.", "D": "II'yi atlar; Mekke dönemi hicretten önceki dönemdir. III ise kartla çelişir."},
  "Karttaki bilgiden doğrudan okunan ya da basit bir hesapla bulunan yargılara ulaşılır.", "I: ayet sayısı 7. II: Mekke dönemi hicretten önce. IV: 107 − 1 = 106. III: 107. sure ilk sure olamaz.", "I, II ve IV'e ulaşılır."),
46: ok_(None, "Hadis, kardeşine yardım edenin Allah'ın yardımını göreceğini bildirir.", "Hatice Teyze tencere, matkap, merdiven ödünç vermiş; tuz ve ekmek götürmüş. Hepsi kardeşine yardımdır.", "Yardım ettikçe Allah'ın yardımını umabilir.",
  **sec("B", "Komşularına yardım ettiği sürece Allah'ın yardımını umabilir.", [
    ("Verdiklerini yazdığı için yaptığı iyiliklerin değeri azalır.", "Defter tutmayı gösteriş sayar; defter eşyaların kimde olduğunu gösterir."),
    ("Eşyaları geri geldiğinde yardım etmiş sayılmaktan çıkar.", "Yardımı eşyayı bütünüyle vermek sanır; ödünç vermek de yardımdır."),
    ("Yardım ettiği komşuları ona aynı eşyaları vermek zorundadır.", "Karşılığı komşulardan bekler; hadiste karşılık Allah'ın yardımıdır.")])),
47: ok_(None, "Namazı ciddiye almamak; vaktini geçirmek, özensiz kılmak ve giderek bırakmaktır.", "Birinci karede saat 19.50, akşam ezanı 20.00: ikindi vakti çıkmak üzere. İkincide seccade gelişigüzel bırakılmış, üçüncüde katlı seccade toz tutmuş.", "Kınanan, namazı önemsemeyip zamanla terk etmektir.",
  g=lambda y: svgyaz(y, seccade3()),
  **sec("A", "Namazı önemsemeden kılıp zamanla terk etmek", [
    ("Namazı başkalarına göstermek için uzatmak", "6. ayetteki gösterişle karıştırır; resimlerde izleyen kimse yok."),
    ("Namazdan sonra seccadeyi katlayıp kaldırmak", "Katlı seccadeyi düzen olarak okur; üzerindeki toz kullanılmadığını gösterir."),
    ("Namazı vaktinin ilk dakikalarında kılmak", "Saati vakte özen sanır; birinci karede vakit geçmek üzere.")])),
48: ok_(None, "İki ayet aynı konuya iki yönden bakar: biri emreder, öteki tersini kınar.", "Mâide suresinde 'yardımlaşın' buyruluyor; Maûn suresinde ufacık yardıma engel olanlar kınanıyor.", "Ortak mesaj, yardımlaşmak ve yardımı esirgememektir.",
  **sec("B", "İyilikte yardımlaşmak istenir, yardımı esirgemek kınanır.", [
    ("Yardım, önce yakın akrabalara sonra komşulara yapılır.", "Ayetlere sıralama ekler; ikisinde de böyle bir sıra yok."),
    ("Yardımın değerini, verilen eşyanın büyüklüğü belirler.", "'Ufacık' sözünü önemsiz diye okur; ayet küçük yardımı da önemser."),
    ("Yardım edilen kişi, aldığı yardımın karşılığını verir.", "'Yardımlaşmayı' karşılık vermek sanır; ayetler karşılık istemiyor.")])),
49: ye("KG10", "sunuma başlık", "19 ile aynı olumsuz soru kalıbı",
  "Bir öğrenci; Maûn suresinin inanç, ibadet ve yardımla ilgili ayetlerini birlikte anlatan bir sunum hazırladı.\n\n**Bu sunuma en uygun başlık aşağıdakilerden hangisidir?**",
  sec("A", "“İnanan Kişi, İbadetinde Samimi, İnsanlara Yardımcıdır”", [
    ("“Ölçüyü ve Tartıyı Doğru Yapan Tüccar, Güven Kazanır”", "Kınanan başka bir davranışı düşünür; ölçü ve tartı Mutaffifîn suresinin konusudur."),
    ("“Eski Kavimlerin Başına Gelenler, Bugün İçin Bir Derstir”", "Kur'an kıssalarını düşünür; Maûn suresinde bir kavmin kıssası yok."),
    ("“Namazın Kılınışı: Farzlar, Vacipler ve Sünnetler”", "Yalnız namazı görür; surede namazın nasıl kılınacağı anlatılmıyor.")]),
  "Başlık, içeriğin bütününü kapsamalıdır.",
  "Sunumda inanç, ibadet ve yardım var. İnanan kişi inancı, samimi ibadet gösterişsiz namazı, yardımcı olmak son ayeti karşılar.",
  "Üç konuyu da kapsayan başlık, ilk seçenektekidir."),
50: ye("KG3", "ödünç verme anketi", "5 ile aynı geri çevrilen istek ve sohbet ekranı",
  "Bir sitede 40 haneye, “Komşunuz merdiveninizi istese verir misiniz?” diye soruldu. Maûn suresinin son ayeti, elinde imkân olduğu hâlde ufacık bir yardımı esirgeyenleri kınar.\n\n**Grafiğe göre merdiveni olan hanelerin yüzde kaçı ayette kınanan tutumu göstermektedir?**",
  sec("C", "%20", [
    ("%6", "'Var, vermem' diyen 6 haneyi doğrudan yüzde olarak yazar."),
    ("%15", "6'yı bütün hanelere böler: 6 ÷ 40; merdiveni olmayanları da hesaba katar."),
    ("%25", "Merdiveni olmayanların oranını bulur: 10 ÷ 40; onlar yardımı esirgemiş sayılmaz.")]),
  "Kınanan, imkânı olduğu hâlde vermeyendir; bu yüzden oran merdiveni olanlar içinde aranır.",
  "Merdiveni olan: 24 + 6 = 30 hane. Vermeyen 6 hane: 6 ÷ 30 = 0,20.",
  "Merdiveni olanların %20'si bu tutumu gösteriyor.",
  lambda: C.sutun(["Var, veririm", "Var, vermem", "Merdivenim yok"], {"Hane": [24, 6, 10]}, "Hane sayısı", ymax=30, adim=5),
  "Verilen cevapların sayıları yalnız grafiktedir.", "grafik"),
}
O = {
1: oy(("Boş duraklara gelmesi gereken anahtar kelimeleri yazınız.", "2. durak: yetim. 5. durak: namazı ciddiye almamak (gaflet). 7. durak: ufacık yardım (maûn) (her biri 2 puan).", 6, (4, "Doğru yazılan her durak 2 puandır; iki durağı doğru dolduran cevap 4 puan alır.")),
  ("Surenin ibadetle ilgili ayetlerinin ardından yardımla ilgili bir ayetle bitmesinin ne anlattığını yorumlayınız.", "İbadet, insanlara iyilikle tamamlanır; namaz kılan kişi küçük bir yardımı bile esirgememelidir." + K, 3, (1, "\"Yardım önemlidir\" yazıp ibadetle bağını kurmayan cevap 1 puan alır."))),
2: oy(("Her başlığın altına surede kınanan bir davranışı yazınız.", "İnanç: hesap ve ceza gününü yalanlamak. İbadet: namazı ciddiye almamak ya da gösteriş yapmak. Toplum: yetimi itip kakmak, yoksula yedirmeyi özendirmemek ya da ufacık yardıma engel olmak (her biri 3 puan).", 9, (6, "Doğru doldurulan her başlık 3 puandır; iki başlığı doğru yazan cevap 6 puan alır.")),
  ("Bu üç başlığın tek bir surede birlikte anlatılmasının nedenini açıklayınız.", "İman, ibadet ve ahlak birbirinden ayrılmaz; doğru inanç ibadete ve insanlara iyiliğe yansımalıdır." + K, 3, (1, "\"Hepsi önemli olduğu için\" gibi aralarındaki bağı açıklamayan cevap 1 puan alır."))),
3: oy(("Ayetlerde hesap ve ceza gününü yalanlayan kişinin anlatılan iki davranışını yazınız.", "Yetimi itip kakması ve yoksula yedirmeyi özendirmemesi (her biri 2 puan).", 4, (2, "Davranışlardan birini yazan cevap 2 puan alır; \"hesap gününü yalanlar\" davranış sayılmaz.")),
  ("Ahirete inanmanın insanların birbirine karşı davranışlarını nasıl etkilediğini bir örnekle açıklayınız.", "Hesap vereceğine inanan kişi sorumluluk duyar. Kimse görmese de düşürdüğü komşu saksısını haber verip yenisini alır; yetimi ve yoksulu gözetir." + K, 5, (3, "Sorumluluk duygusunu açıklayıp örnek vermeyen ya da yalnız örnek veren cevap 3 puan alır."))),
4: oy(("Davranışları “surenin mesajına uygun” ve “surede kınanan” olarak iki gruba ayırınız.", "Uygun: 1, 3, 5. Kınanan: 2, 4, 6 (her doğru yerleştirme 1 puan).", 6, (5, "Doğru yerleştirilen her davranış 1 puandır; bir davranışı yanlış gruba yazan cevap 5 puan alır.")),
  ("Kınanan davranışlardan birinin hangi ayetle ilişkili olduğunu nedeniyle yazınız.", "6. davranış son ayetle ilişkilidir; kalem, ufacık bir yardımdır ve esirgenmiştir. 2. davranış 5. ayetle (namazı ciddiye almamak), 4. davranış gösterişi anlatan 6. ayetle ilişkilidir.", 3, (2, "Ayeti doğru yazıp nedenini belirtmeyen cevap 2 puan alır."))),
5: oy(("İkinci resimdeki davranışı Maûn suresinin 3. ayetiyle ilişkilendiriniz.", "Surede yoksula yedirmeyi özendirmeyenler kınanır. Kapısını açıp sofrasına fazladan tabak koyan aile bunun tersini yapmaktadır." + K, 5, (3, "Yalnız resmi anlatan ya da yalnız ayetin anlamını yazan cevap 3 puan alır.")),
  ("Günümüzde bu davranışa benzeyen bir uygulama yazıp benzer yönünü açıklayınız.", "Askıda yemek: Lokantada yemeğin parası önceden ödenir, ihtiyacı olan yer. İkisinde de sofrada, gelecek kişi için yer ayrılmıştır. Aşevi ve iftar sofrası da kabul edilir.", 4, (2, "Uygulamanın adını yazıp benzer yönünü açıklamayan cevap 2 puan alır.")),
  istem="Two panels side by side separated by a thin vertical line, the same small village house interior seen through the open front wall, evening light. Left panel: the wooden front door is closed; a low round table with exactly four plates of food and four cushions around it. Right panel: the same room, the front door is wide open with light falling on the path outside; the same round table has exactly five plates and five cushions, the fifth plate and spoon clean and waiting. Do not show people, animals, religious symbols or any writing. Leave an empty white strip under each panel."),
6: oy(("Resimleri ihlas ve riya (gösteriş) kavramlarıyla açıklayınız.", "Birinci resim ibadetin yalnız Allah rızası için yapılmasını (ihlas), ikinci resim başkaları görsün diye yapılmasını (riya) çağrıştırır (her biri 2 puan).", 4, (2, "Resimlerden yalnız birini doğru kavramla açıklayan cevap 2 puan alır.")),
  ("Gösteriş kaygısının ibadetin değerine etkisini ayetle ilişkilendirerek yazınız.", "Gösteriş için yapılan ibadet, Allah rızası amacından sapar. Ayette namazlarıyla gösteriş yapanların kınanması, bu ibadetin değerini yitirdiğini gösterir." + K, 6, (3, "\"Değeri azalır\" yazıp nedenini ya da ayetle bağını belirtmeyen cevap 3 puan alır."))),
7: oyy("KG3", "iyilik haftası planı", "test 14 ile aynı ödünç dolabı grafiği",
  "Bir sınıf, Maûn suresinden yola çıkarak “İyilik Haftası” planladı. Plandaki çalışmalar, her gün görev alacak öğrenci sayısı ve süreleri tabloda verilmiştir. Bir öğrencinin bir gün çalışması “1 görev” sayılıyor.",
  ("Plandaki toplam görev sayısını işlemlerinizle bulunuz.", "Alışveriş: 4 × 5 = 20. Ders desteği: 6 × 3 = 18. Aşevi: 10 × 2 = 20. Toplam 58 görev.", 4, (2, "İki çalışmanın görev sayısını doğru bulan ya da sayıları çarpmadan toplayan ama işlemini gösteren cevap en çok 2 puan alır.")),
  ("Çalışmalardan birini seçip surenin bir ayetiyle ilişkilendiriniz.", "Aşevine yardım, yoksula yedirmeyi özendirmeyenlerin kınandığı 3. ayetle ilişkilidir; öğrenciler bunun tersini yapıyor. Alışveriş yardımı 7. ayetle ilişkilendirilebilir.", 4, (2, "Çalışma ile ayeti yazıp aralarındaki bağı açıklamayan cevap 2 puan alır.")),
  ("Bu haftayı, surenin 6. ayetindeki uyarıya dikkat ederek duyuran bir cümle yazınız.", "“Mahallemizde yardıma ihtiyacı olanlar için gönüllü arıyoruz, sen de katıl.” Övünme içermeyen ve iyiliğe çağıran her cümle kabul edilir.", 3, (1, "Haftayı duyuran ama sınıfı öven bir cümle yazan cevap 1 puan alır.")),
  g=lambda: Z.tablo(["Çalışma", "Öğrenci", "Süre"], [["Yaşlı komşunun alışverişi", "4", "5 gün"], ["Arkadaşlara ders desteği", "6", "3 gün"], ["Aşevine yardım", "10", "2 gün"]], baslik="İyilik Haftası planı", sol_w=260),
  gi="Çalışmaların öğrenci sayısı ve süresi yalnız tablodadır.", uy="tablo"),
8: oy(("Ankebût suresinin 45. ayetine göre namazın kişi üzerindeki etkisini yazınız.", "Namaz, insanı hayâsızlıktan ve kötülükten alıkor.", 3, (1, "\"İyi bir insan yapar\" gibi genel bir ifade yazan cevap 1 puan alır.")),
  ("Namaz kılan bir kişinin yine de Maûn suresinde kınanmasının nedenini iki ayeti birlikte düşünerek açıklayınız.", "Namazı ciddiye almadan ve gösteriş için kıldığından namazı amacına ulaşmaz; onu kötülükten alıkoymaz, insanlara iyiliğe de yansımaz." + K, 6, (3, "Yalnız gösterişi ya da ciddiye almamayı yazıp namazın alıkoyma etkisiyle bağ kurmayan cevap 3 puan alır."))),
9: oy(("Furkan'ın düşüncesindeki hatayı Maûn suresine dayanarak yazınız.", "Maûn suresi ibadet ile insanlara iyiliği birbirinden ayırmaz; yetimi itip kakan, yoksula yedirmeyi özendirmeyenleri kınar." + K, 5, (3, "Hatayı yazıp sureden bir dayanak göstermeyen cevap 3 puan alır.")),
  ("Furkan'a mahallesinde yapabileceği iki iyilik öneriniz.", "Yetim bir arkadaşına ders desteği vermek, yardım kampanyasına katılmak, yaşlı komşunun alışverişine yardım etmek (her biri 2 puan)." + K, 4, (2, "Bir uygun öneri yazan cevap 2 puan alır; \"iyi insan ol\" gibi davranış belirtmeyen ifade puan almaz."))),
10: oy(("İkinci karedeki davranışın Maûn suresinin hangi ayetinde kınandığını yazınız.", "7. ayette: “Ufacık bir yardıma bile engel olurlar.”", 3, (2, "Ayetin anlamını yazıp numarasını yanlış veren cevap 2 puan alır.")),
  ("“Maûn” kelimesinin anlamını açıklayıp birinci karedeki davranışın komşuluk ilişkilerine etkisini yazınız.", "Maûn, ödünç verilen basit eşya ve küçük yardım demektir (3 puan). Ödünç vermek komşular arasında güveni, sevgiyi ve dayanışmayı artırır (4 puan)." + K, 7, (4, "Yalnız kelimenin anlamını yazan cevap 3, yalnız komşuluğa etkisini açıklayan cevap 4 puan alır.")),
  istem="Two panels side by side separated by a thin vertical line, showing the same two neighbouring wooden doors on an apartment landing. Left panel: both doors are open, on the doormat between them stands a large shiny cooking pot with a lid and a small packet of salt on top. Right panel: one door is open with an empty basket on its doormat, the other door is firmly closed, and through the small window beside the closed door two unused pots are visible on a shelf. Do not show people, hands, door numbers or any writing."),
11: oyy("KG15", "okul gazetesindeki haber", "her birimde yinelenen 'hatalı notları bul' kalıbı",
  "Okul gazetesinde, yetim çocuklar için düzenlenen kampanyayla ilgili bir haber yayımlandı. Rehber öğretmen, kampanyayı beğendiğini ama haberin Maûn suresinin mesajına göre yeniden yazılması gerektiğini söyledi.",
  ("Haberin surenin hangi uyarısıyla çeliştiğini haberden bir ifade göstererek açıklayınız.", "Gösteriş uyarısıyla çelişir. 'En cömert sınıf biziz' ve bağışçıların sıralanması, yardımı övünme aracına dönüştürüyor. Çocukların adının verilmesi de yetimi incitir.", 5, (3, "Gösterişi ya da yetimi incitmeyi yazıp haberden ifade göstermeyen cevap 3 puan alır.")),
  ("Haberi surenin mesajına uygun biçimde iki cümleyle yeniden yazınız.", "“Okulumuzda yetim çocuklar için 240 kitap toplandı. Kampanya ay sonuna kadar sürüyor, siz de katılabilirsiniz.” Övünme ve ad içermeyen her haber kabul edilir.", 4, (2, "Övünmeyi kaldırıp yardım alan çocukların adını bırakan ya da tek cümle yazan cevap 2 puan alır.")),
  ("Bir iyiliği duyurmanın yararlı olacağı bir durum yazınız ve gösterişten farkını belirtiniz.", "Kan ihtiyacını duyurmak gibi. Amaç övülmek değil, başkalarını da iyiliğe katmaktır." + K, 3, (1, "Durumu yazıp gösterişten farkını belirtmeyen cevap 1 puan alır.")),
  g=lambda: C.afis("En cömert sınıf biziz!", ["Kampanyada 240 kitabın 90'ını 8-A topladı.", "En çok kitap veren üç öğrencimizi alkışlıyoruz.", "Kitaplar, babasını kaybeden Ali ve Naz'a verildi."], "Okul gazetesi, 12. sayı"),
  gi="Haberin başlığı ve ayrıntıları yalnız görseldedir.", uy="belge"),
13: oy(("Boş kutuya gelebilecek bir eşya yazıp bu eşyaların ortak özelliğini açıklayınız.", "Balta, merdiven ya da makas (2 puan). Hepsi günlük hayatta gereken, kolayca ödünç verilebilen basit eşyalardır (4 puan)." + K, 6, (4, "Yalnız ortak özelliği açıklayan cevap 4, yalnız uygun bir eşya yazan cevap 2 puan alır.")),
  ("Günümüzde “maûn” anlayışının eşya dışında kapsayabileceği iki yardımı örnekle yazınız.", "Yol sormak isteyen birine yolu göstermek, ders anlatmak, yaşlı komşunun telefonunu ayarlamak (her biri 3 puan)." + K, 6, (3, "Bir örnek yazan ya da iki örneğinden biri yine eşya olan cevap 3 puan alır."))),
14: oyy("KG6", "yeni taşınan ailenin notu", "8.2.3 ile aynı X ve Y mahallesi karşılaştırması",
  "Apartmana yeni taşınan aile asansöre bir not astı: “Dolabımızı kurmak için bir tornavidaya ihtiyacımız var. 2 numara.” Üç komşu notun altına cevap yazdı.",
  ("Hangi komşunun cevabının surenin son ayetinde kınanan tutuma girdiğini nedeniyle yazınız.", "4 numara. Tornavidası olduğu hâlde vermiyor; ufacık bir yardımı esirgiyor.", 4, (2, "\"4 numara\" yazıp eşyasının olduğunu ya da yardımı esirgediğini belirtmeyen cevap 2 puan alır.")),
  ("5 numaranın tornavidası olmadığı hâlde “maûn” anlayışına uygun davrandığını açıklayınız.", "Maûn yalnız eşya vermek değildir. 5 numara elinden gelen yardımı yapıyor; başka birinden bulmayı üstleniyor." + K, 4, (2, "\"Yardım etmek istiyor\" yazıp maûnun küçük yardımları da kapsadığını belirtmeyen cevap 2 puan alır.")),
  ("4 numaranın kaygısını giderecek bir çözüm öneriniz.", "Eşyanın kimde olduğu bir deftere yazılır, bozulursa alan kişi yenisini getirir. Böylece komşu eşyasını güvenle verebilir." + K, 3, (1, "\"Yine de versin\" gibi kaygıya çözüm getirmeyen cevap 1 puan alır.")),
  g=lambda: C.kartlar([("4 numara", "Bizde var ama bozulmasın diye kimseye vermiyoruz."), ("5 numara", "Bizde yok. Kardeşime sorarım, akşama getiririm."), ("7 numara", "Buyurun, işiniz bitince kapımıza bırakırsınız.")]),
  gi="Komşuların cevapları yalnız kartlardadır.", uy="belge"),
15: oy(("Surenin ana mesajını kendi cümlelerinizle yazınız.", "Ahirete inanan kişi ibadetini gösterişsiz yapmalı, yetime ve yoksula sahip çıkmalı, küçük yardımları bile esirgememelidir." + K, 6, (4, "İnanç, ibadet ve yardım konularından ikisini içeren cevap 4, yalnız birini içeren cevap 2 puan alır.")),
  ("Bu mesajı kendi hayatınıza uygulamak için bu hafta yapabileceğiniz iki davranış yazınız.", "Ödünç isteyen arkadaşa kalemini vermek, namazı son ana bırakmadan kılmak, ihtiyaç sahibine gizlice yardım etmek (her biri 2 puan)." + K, 4, (2, "Bir davranış yazan cevap 2 puan alır; \"iyi olacağım\" gibi genel ifadeler puan almaz."))),
}
