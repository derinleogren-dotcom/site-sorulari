import math
SON = " Horizontal 16:9. Clean flat vector-style educational illustration, soft natural colors, crisp outlines. No text, no letters, no numbers, no watermark. Do NOT draw any empty box, frame or blank band; the picture fills the whole width."
ZEMIN = '<svg viewBox="0 0 400 130" preserveAspectRatio="xMidYMid meet"><circle cx="372" cy="65" r="20" fill="#ffe08a" stroke="#d99a1c" stroke-width="2"/><text x="372" y="100" font-size="11" text-anchor="middle">Güneş</text><circle cx="180" cy="65" r="15" fill="#7db7e0" stroke="#2f6a94" stroke-width="2"/><text x="180" y="96" font-size="11" text-anchor="middle">Dünya (bakan kişi)</text></svg>'
def plan():
    s = '<svg viewBox="112 12 440 238" width="112mm"><circle cx="230" cy="131" r="96" fill="none" stroke="#888" stroke-width="1.6" stroke-dasharray="5 4"/><circle cx="230" cy="131" r="22" fill="#7db7e0" stroke="#2f6a94" stroke-width="2"/><g font-size="13" text-anchor="middle"><text x="230" y="135">Dünya</text>'
    for i in range(8):
        a = math.radians(45 * i); x, y = 230 + 96 * math.cos(a), 131 - 96 * math.sin(a)
        s += f'<circle cx="{x:.0f}" cy="{y:.0f}" r="15" fill="#fff" stroke="#c01f1f" stroke-width="2"/><text x="{x:.0f}" y="{y+4.5:.0f}" font-weight="700" fill="#c01f1f">{i+1}</text>'
    s += '<path d="M354 104q-5-20-16-35m0 11l-1-12 11 6" fill="none" stroke="#555" stroke-width="2.2"/>'
    s += '<rect x="484" y="30" width="60" height="202" rx="5" fill="#fff3cf" stroke="#d99a1c" stroke-width="2"/><circle cx="514" cy="131" r="22" fill="#ffd35c" stroke="#d99a1c" stroke-width="2"/><text x="514" y="172">Güneş</text><text x="514" y="188">resmi</text><g stroke="#e0a21f" stroke-width="2.4" fill="none"><path d="M474 80h-46m7-5l-8 5 8 5M474 131h-46m7-5l-8 5 8 5M474 182h-46m7-5l-8 5 8 5"/></g>'
    return s + "</g></svg>"
def daireler():
    s = '<svg viewBox="0 0 700 280" width="182mm"><g font-size="13" text-anchor="middle">'
    for i in range(8):
        x, y = 92 + (i % 4) * 175, 50 + (i // 4) * 140
        s += f'<circle cx="{x}" cy="{y}" r="46" fill="#fff" stroke="#444" stroke-width="2"/><text x="{x-62}" y="{y-26}" font-size="15" font-weight="700" fill="#c01f1f">{i+1}</text><path d="M{x-60} {y+76}h120" stroke="#aaa" stroke-width="1.2"/>'
    return s + "</g></svg>"
def defter():
    s = '<svg viewBox="0 0 700 150" width="178mm"><g font-size="13" text-anchor="middle">'
    for i, (g, t) in enumerate([("1. gün", "k"), ("8. gün", "?"), ("15. gün", "d"), ("22. gün", "?"), ("26. gün", "?")]):
        x = 70 + i * 140
        s += f'<rect x="{x-62}" y="4" width="124" height="142" rx="5" fill="{"#fffdf2" if t != "?" else "#e8f1f6"}" stroke="#a99b6d" stroke-width="1.6"/><text x="{x}" y="24" font-weight="700">{g}</text><circle cx="{x}" cy="72" r="34" fill="{"#333" if t == "k" else "#fff"}" stroke="#444" stroke-width="2"/>'
        s += f'<text x="{x}" y="130">{"yeni ay" if t == "k" else "dolunay" if t == "d" else ""}</text>' + (f'<path d="M{x-48} 134h96" stroke="#888"/>' if t == "?" else "")
    return s + "</g></svg>"
E = dict(
 kod="FB.5.1.3", sinif=5, tur="Model yapımı ve gözlem", baslik="Fener Bekçisinin Islanan Sayfaları", bicim="Model yapımı · Grup (4 kişi)", sure="40 dakika",
 kazanim="Ay’ın evrelerini temsil eden bilimsel model oluşturabilme",
 amac="Ay’ın evrelerini gösteren bir model önermek, modeli yeni kanıta göre yenilemek ve bir gözlem defterini tamamlamak.",
 istem={"FB.5.1.3_E4_G1": "Inside a small lighthouse watch room at night. An old lighthouse keeper with a white beard and a navy sweater sits at a wooden table by a big round window. On the table lies one wide open notebook whose left page has a neat pencil drawing of a white full circle and whose right page is wrinkled, with blue ink running and water drops on it. A tipped-over glass lies beside the notebook and a puddle of water spreads on the table. Through the round window: the dark sea and in the sky a half Moon whose RIGHT half is bright and LEFT half is dark." + SON},
 sayfalar=[[
  dict(t="uyaran", gorsel="FB.5.1.3_E4_G1", en=74, metin="<p>Deniz feneri bekçisi Rıfat Dede, her hafta Ay’a bakıp gördüğünü defterine çiziyor. Bu gece devrilen su bardağı üç sayfayı ıslatıyor, çizimler siliniyor.</p><p>Bir model yapıp Rıfat Dede’nin silinen çizimlerini yeniden oluşturacaksınız.</p>"),
  dict(t="iki", b=[
   dict(t="mal", m=["1 beyaz pinpon topu ya da köpük top", "Siyah keçeli kalem, 1 tahta çubuk, bant", "Güneş resmi (duvara asılacak)", "Tebeşir ya da kâğıt bant (yere çember için)"]),
   dict(t="guv", m=["Çemberin içinde çanta ve sandalye bırakmayınız.", "Çubuğu yüzünüze yaklaştırmayınız.", "Yürürken yavaş hareket ediniz."])]),
  dict(t="kart", k=3, m=[("1. ölçüt · Parçalar", [("Belli olmalı", "Güneş, Dünya ve Ay’ın ne ile gösterildiği")]), ("2. ölçüt · Hareket", [("Ay topu", "Dünya’nın çevresinde tam bir tur atar.")]), ("3. ölçüt · Görünüş", [("Dünya’dan bakan", "Turda birbirinden farklı Ay görünüşleri görür.")])]),
  dict(t="gorev", no=1, tur="Model öner", k="Ay topunun Dünya’nın çevresinde izleyeceği yolu ve topun üç farklı yerini çiziniz. Her topta karanlık yarıyı karalayınız.", kutu=48, zemin=ZEMIN,
       cev="Bu aşamada her düşünülmüş çizim kabul edilir. Beklenen: Dünya’nın çevresinde bir çember; topların Güneş’e bakan yarısı beyaz, öteki yarısı karalı."),
  dict(t="bas", m=["Topun tam yarısını siyaha boyayınız, topu çubuğa bantlayınız. Beyaz yarı Ay’ın aydınlık yarısıdır.", "Yere yaklaşık 2 metre genişliğinde bir çember çizip ortasına “Dünya” yazınız. Güneş resmini duvara asınız.", "Bir kişi Dünya’da dursun. Bir kişi topu göz hizasında tutup çember üzerinde kendi planınıza göre bir tur atsın."]),
  dict(t="gorev", no=2, tur="İlk modeli sına", k="Dünya’daki kişi top ilerledikçe gördüğünü söylesin. Sonucu tabloya yazınız.",
       tablo=dict(yuk=11, gen=["", "", ""], bas=["Kaç farklı görünüş gördünüz?", "Beyaz yarı tur boyunca nereye baktı?", "3. ölçüt karşılandı mı?"], satir=[[("?", "Örnek: 1 (hep bembeyaz)"), ("?", "Örnek: Hep bakan kişiye"), ("?", "Örnek: Hayır")]])),
 ],[
  dict(t="kart", k=1, m=[("Yeni kanıt · Uzay aracından gelen bilgi", [("Gözlem 1", "Uzay aracı Ay’ı yolunun birçok yerinde görüntüledi. Ay’ın <u>Güneş’e bakan</u> yarısı her zaman aydınlıktı."), ("Gözlem 2", "Kuzeyden bakıldığında Ay, Dünya’nın çevresinde saat yönünün <u>tersine</u> dolanıyordu.")])]),
  dict(t="gorev", no=3, tur="Modeli yenile", k="İlk modelinizi yeni kanıtla karşılaştırıp uyuyorsa ✓, uymuyorsa ✗ koyunuz. Yapacağınız değişikliği yazınız.",
       tablo=dict(yuk=16, gen=["58mm", "30mm", ""], bas=["Modelin özelliği", "Kanıta uyuyor mu?", "Değişikliğimiz"], satir=[
        ["Topun beyaz yarısının baktığı yer", ("?", "Örnek: ✗"), ("?", "Beyaz yarıyı artık hep Güneş resmine tutacağız.")],
        ["Topun yürüme yönü", ("?", "Örnek: ✗"), ("?", "Saat yönünün tersine yürüyeceğiz.")]])),
  dict(t="uyaran", en=112, metin=f'<div style="display:grid;grid-template-columns:1fr 112mm;gap:4mm;align-items:center"><div><p><b>Yenilenmiş modelin planı</b></p><p>Plan yukarıdan çizilmiştir. Ay’ı taşıyan kişi 1’den başlar, ok yönünde ilerler. Beyaz yarı <b>hep duvardaki Güneş resmine</b> bakar.</p><p>Dünya’daki kişi, topu görmek için olduğu yerde döner.</p></div><div class="cz">{plan()}</div></div>'),
  dict(t="gorev", no=4, tur="Gözle ve çiz", k="Dünya’daki kişi her durakta ne görüyor? Karanlık görünen kısmı karalayınız, altına evrenin adını yazınız.<br><span style='font-weight:400'>yeni ay · hilal (iki kez) · ilk dördün · şişkin ay (iki kez) · dolunay · son dördün</span>", ciz=daireler(),
       cev="<b>1</b> yeni ay (hepsi karanlık) · <b>2</b> hilal (sağda ince aydınlık) · <b>3</b> ilk dördün (sağ yarı aydınlık) · <b>4</b> şişkin ay (yalnız solda ince karanlık) · <b>5</b> dolunay (hepsi aydınlık) · <b>6</b> şişkin ay (yalnız sağda ince karanlık) · <b>7</b> son dördün (sol yarı aydınlık) · <b>8</b> hilal (solda ince aydınlık)"),
 ],[
  dict(t="gorev", no=5, tur="Islanan sayfaları tamamla", k="Ay, yeni aydan yeniden yeni aya yaklaşık 29 günde gelir. Modelinizden yararlanarak mavi sayfalardaki Ay’ı çizip evresini yazınız.", ciz=defter(),
       cev="8. gün: ilk dördün, sağ yarı aydınlık (durak 3). 22. gün: son dördün, sol yarı aydınlık (durak 7). 26. gün: hilal, solda ince aydınlık (durak 8)."),
  dict(t="gorev", no=6, tur="Hata kaynağını bul", k="Bir grubun modelinde yeni aydan sonra hilalin aydınlık kısmı <u>solda</u> göründü. Grubun yürürken yaptığı hatayı bulup açıklayınız.", satir=3,
       cev="Ay’ı taşıyan kişi saat yönünde yürümüştür. Ters yönde ilerleyince 1. duraktan sonra 8. durağa gelinir, orada aydınlık kısım soldadır. Saat yönünün tersine yürümelidir."),
  dict(t="gorev", no=7, tur="Modelin sınırını göster", k="Modelinizin gerçeğe benzeyen ve benzemeyen birer yönünü yazınız.",
       tablo=dict(yuk=20, gen=["50%", "50%"], bas=["Gerçeğe benziyor, çünkü …", "Gerçeğe benzemiyor, çünkü …"], satir=[[("?", "Örnek: Ay’ın Güneş’e bakan yarısı hep aydınlıktır. Ay, Dünya’nın çevresinde dolanır."), ("?", "Örnek: Topun beyaz yarısı boyalıdır, gerçekte orayı Güneş aydınlatır. Uzaklıklar ve büyüklükler gerçek oranda değildir.")]])),
  dict(t="gorev", no=8, tur="Sonuca ulaş", k="Rıfat Dede’ye bir not yazınız: Ay’ın bize görünen şekli neden değişir?", satir=3,
       cev="Ay’ın hep yarısı aydınlıktır. Ay, Dünya’nın çevresinde dolandıkça aydınlık yarısının bize görünen kısmı değişir. Bu düzen yaklaşık her ay yinelenir."),
  dict(t="rubrik", m=[["Model önerisi (1, 2)", "Parçalar ya da yol eksik", "Yol çizilmiş, karanlık yarılar düşünülmemiş", "Yol ve karanlık yarılar çizilmiş, model sınanmış"], ["Yenileme (3)", "Değişiklik kanıta bağlı değil", "Kanıtlardan biri kullanılmış", "İki kanıta göre de denetlenmiş"], ["Gözlem (4, 5)", "En çok 5 çizim doğru", "6–8 çizim doğru", "9–11 çizim doğru"], ["Sonuç (6, 7, 8)", "Yalnız “Ay değişiyor” denmiş", "Dolanma ya da ışık yazılmış", "Dolanma ve aydınlık yarı birlikte açıklanmış"]]),
 ]],
 ogretmen=[
  ("Hazırlık (10 dk)", ["5 grup için: 5 top, 5 siyah kalem, 5 tahta çubuk, 5 Güneş resmi. Topları önceden çubuğa siz takınız; delme işi öğrenciye bırakılmaz.", "Karanlık oda ve lamba gerekmez. Yer darsa çember 1 metre genişlikte olur, gruplar sırayla çalışır.", "“Beyaz yarı Güneş’e bakar” bilgisini ilk denemede söylemeyiniz."]),
  ("Süre", "10 dk öneri ve ilk deneme, 5 dk yeni kanıt ve yenileme, 12 dk sekiz durak, 13 dk defter ve sonuç."),
  ("Beklenen gözlem", "Çoğu grup ilk denemede beyaz yarıyı bakan kişiye tutar ve hep dolunay görür. Yenilenen modelde 1–5. duraklarda aydınlık kısım büyür (sağdan başlar), 5–8. duraklarda küçülür (solda kalır). Görünüşler Türkiye’den bakışa göredir."),
  ("Malzeme yoksa", "Bir portakalın ya da kâğıt topun yarısını kâğıtla kaplayınız. Bu da olmazsa 4. görevin yanıtlarındaki tarifi okuyup sekiz daireyi çizdiriniz; 5–8. görevler bu çizimlerle yapılır."),
  ("Hata kaynakları", ["Beyaz yarının Güneş resminden kayması", "Saat yönünde yürünmesi", "Topun göz hizasından yukarıda ya da aşağıda tutulması"]),
  ("Olası yanılgılar ve sorulacak soru", ["“Evreleri Dünya’nın gölgesi yapar.” Sorunuz: Modelde karanlık yarıyı kim gölgeledi? Siz 3. durakta araya girdiniz mi?", "“Yeni ayda Ay yok olur.” Sorunuz: 1. durakta top nerede? Beyaz yarısını kim görür?", "“Ay’ın şekli değişir.” Sorunuz: Top bütün duraklarda aynı top değil mi?"]),
  ("Puanlama", "Dört ölçüt, her biri 1–3 puan. Not = toplam ÷ 12 × 100. Gözlemde 11 çizim vardır (8 durak, 3 sayfa)."),
  ("Destek", "4. görevde önce 1, 3, 5 ve 7. durakları çizdiriniz, ara durakları sonra ekletiniz."),
  ("Zenginleştirme", "Bir ay boyunca, yetişkinle birlikte, haftada iki akşam Ay’ı çizsinler ve defteri modelle karşılaştırsınlar."),
  ("Dayanak", "Program FB.5.1.3. Bekçi ve defter kurgudur. Evre süresi yaklaşık 29,5 gündür; defter günleri buna göre yuvarlanmıştır. Atık yoktur, topu saklayınız."),
 ])
