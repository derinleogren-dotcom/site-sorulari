SON = " Horizontal 16:9. Clean flat vector-style educational illustration, soft natural colors, crisp outlines. No text, no letters, no numbers, no watermark. Do NOT draw any empty box, frame or blank band; the picture fills the whole width."
def mito(x, y, r=0): return f'<g transform="translate({x},{y}) rotate({r})"><ellipse rx="17" ry="9" fill="#f3a35c" stroke="#a3541a" stroke-width="1.6"/><path d="M-11 0l4-5 4 9 4-9 4 9 4-6" fill="none" stroke="#a3541a" stroke-width="1.4"/></g>'
HUC = f'''<svg viewBox="0 0 700 262" width="176mm"><g font-size="13.5"><rect x="30" y="30" width="270" height="190" rx="8" fill="#6faa4f" stroke="#3c6b25" stroke-width="2"/><rect x="42" y="42" width="246" height="166" rx="6" fill="#f3f9e6" stroke="#d08a2c" stroke-width="2.5"/>
<circle cx="78" cy="78" r="21" fill="#b79ad3" stroke="#5d3f80" stroke-width="2"/><circle cx="82" cy="75" r="6" fill="#5d3f80"/>{mito(255,185,-20)}{mito(75,185,15)}
<text x="165" y="20" text-anchor="middle" font-weight="700">K · Deniz çayırının yaprağı</text>
<g stroke="#444" stroke-width="1.3"><path d="M296 120H322M286 150H322M99 78H108M268 192L322 192"/></g><g><text x="326" y="124">Hücre duvarı</text><text x="326" y="154">Hücre zarı</text><text x="326" y="196">Mitokondri</text><text x="112" y="83">Çekirdek</text></g>
<path d="M470 60C520 26 620 34 655 84C686 130 660 200 600 214C540 228 470 214 452 160C442 124 446 78 470 60Z" fill="#fdeee4" stroke="#d08a2c" stroke-width="2.5"/>{mito(620,180,-30)}{mito(498,180,25)}<circle cx="600" cy="72" r="9" fill="#bfe3f3" stroke="#3b7ea6" stroke-width="1.6"/><circle cx="640" cy="140" r="7" fill="#bfe3f3" stroke="#3b7ea6" stroke-width="1.6"/>
<text x="555" y="20" text-anchor="middle" font-weight="700">L · Deniz şakayığının kolu</text><g stroke="#444" stroke-width="1.3"><path d="M322 150L352 0" stroke-width="0"/><path d="M400 150L452 152M400 192L481 182M604 63L618 46"/></g><text x="622" y="42">Küçük koful</text>
<text x="170" y="248" text-anchor="middle" fill="#0b5e44">Eksik 2 yapı var.</text><text x="555" y="248" text-anchor="middle" fill="#0b5e44">Eksik 2 yapı var.</text></g></svg>'''
V = ("?", "✓"); B = ("?", "")
E = dict(
 kod="FB.5.3.1", sinif=5, tur="Pekiştirme (konu bitince)", baslik="Deniz Şakayığı Çiçek mi?", bicim="İkili çalışma", sure="20 dakika",
 kazanim="Bitki ve hayvan hücrelerini temel kısımları ve özellikleri açısından karşılaştırabilme",
 amac="Bitki ve hayvan hücrelerinin ortak ve farklı yapılarını kullanarak bir canlının hangi gruba girdiğini kanıtlamak.",
 sayfalar=[[
  dict(t="uyaran", gorsel="FB.5.3.1_E3_G1", en=86, metin="<p>Dalgıç Derya, Akdeniz’in dibinde iki canlı fotoğrafladı. Biri uzun yeşil şeritler hâlinde sallanıyordu. Ötekinin taç yaprağa benzeyen renkli kolları vardı ve bir kayaya tutunmuştu.</p><p>Derya defterine “İki deniz bitkisi buldum.” yazdı. Araştırma gemisindeki biyolog, iki canlıdan birer hücreyi mikroskopla inceledi.</p>"),
  dict(t="gorev", no=1, tur="Çizimi tamamla", k="Biyoloğun çizimleri yarım kalmış. Her hücrede eksik olan iki yapıyı yerine çizip adlarını yazınız.", ciz=HUC,
       cev="K hücresi: Ortaya büyük bir <b>koful</b>, kenarlara yeşil <b>kloroplastlar</b>. L hücresi: Yuvarlak <b>çekirdek</b> ve çekirdeğin yakınına <b>sentrozom</b>. Çizimin yeri ve büyüklüğü tam tutmayabilir; kofulun K’de belirgin biçimde büyük olması yeterlidir."),
  dict(t="gorev", no=2, tur="Görevinden tanı, yerini işaretle", k="Görevi verilen yapının adını yazınız. Yapı hangi hücrede varsa o sütuna ✓ koyunuz.",
       tablo=dict(yuk=9.4, gen=["", "50mm", "28mm", "28mm"], bas=["Görevi", "Yapının adı", "K hücresi", "L hücresi"], satir=[
        [("o", "Madde giriş çıkışını denetler."), ("o", "Hücre zarı"), ("o", "✓"), ("o", "✓")],
        ["Hücreyi yönetir.", ("?", "Çekirdek"), V, V], ["Hücreye enerji sağlar.", ("?", "Mitokondri"), V, V], ["Işıkla besin üretir.", ("?", "Kloroplast"), V, B],
        ["Hücreye dayanıklılık ve biçim verir, en dıştadır.", ("?", "Hücre duvarı"), V, B], ["Su ve atık maddeleri depolar.", ("?", "Koful"), ("?", "✓ (büyük)"), ("?", "✓ (küçük)")], ["Hücre bölünürken görev alır.", ("?", "Sentrozom"), B, V]])),
 ],[
  dict(t="gorev", no=3, tur="Defteri düzelt", k="Derya’nın üç notunda da yanlış var. Notların doğrusunu yazıp hücre çizimlerinden bir kanıt gösteriniz.",
       tablo=dict(yuk=36, gen=["56mm", "", ""], bas=["Derya’nın notu", "Doğrusu", "Hücredeki kanıt"], satir=[
        ["“Şakayık yerinden ayrılmıyor ve çiçeğe benziyor. Demek ki bitkidir.”", ("?", "Deniz şakayığı bir hayvandır."), ("?", "Hücresinde hücre duvarı ve kloroplast yok, sentrozom var.")],
        ["“Deniz çayırı bitki olduğu için hücresinde hücre zarı değil, hücre duvarı var.”", ("?", "Bitki hücresinde ikisi de vardır."), ("?", "K çiziminde duvarın hemen içinde zar görülüyor.")],
        ["“Bitki besinini kendi üretir. Mitokondriye ihtiyacı yoktur.”", ("?", "Bitki hücresinde de mitokondri vardır; hücrenin enerjiye ihtiyacı sürer."), ("?", "K ve L çizimlerinin ikisinde de mitokondri var.")]])),
  dict(t="gorev", no=4, tur="Levhayı hazırla", k="Derya fotoğraflarını sergileyecek. Şakayığın levhası için tamamlanmış hücresini çiziniz ve altına “Bu bir hayvandır, çünkü …” diye başlayan cümleyi yazınız.", kutu=88, kutu_gizle=1,
       cev="Çizimde hücre zarı, sitoplazma, çekirdek, mitokondri, küçük kofullar ve sentrozom bulunur; hücre duvarı ve kloroplast bulunmaz. Örnek cümle: Bu bir hayvandır, çünkü hücresinde hücre duvarı ve kloroplast yoktur, sentrozom vardır."),
 ]],
 istem={"FB.5.3.1_E3_G1": "Underwater Mediterranean sea floor in clear blue light. LEFT half: a meadow of seagrass, many long flat ribbon-like bright green leaves growing up from sand and bending gently to the right. RIGHT half: one large sea anemone attached to a grey rock, thick short column and about twenty soft pink-purple tentacles spread in a circle so that it looks very much like a flower; a tiny fish is caught between two of its tentacles. In the middle background one scuba diver with a camera looks at the anemone." + SON},
 ogretmen=[
  ("Uygulama", ["3 dk metin, 5 dk 1. görev, 5 dk 2. görev, 7 dk 3 ve 4. görev.", "Etkinlik mikroskop dersinden hemen sonra yapılır. Kitaptaki hücre çizimi kapalı kalsın, kontrolde açılsın."]),
  ("Kabul edilen farklı yanıtlar", ["Kloroplast yerine “yeşil yuvarlaklar” yazan öğrenciden adını isteyiniz.", "2. görevde koful için iki sütuna da ✓ konur; “büyük” ve “küçük” ayrıntısı yazılmasa da doğru sayılır.", "3. görevde bir kanıt yeterlidir."]),
  ("Olası yanılgılar ve sorulacak soru", ["“Hareketsiz canlı bitkidir.” Sorunuz: Resimdeki şakayığın kolları arasında ne var? Bitki balık yakalar mı?", "“Hücre duvarı, hücre zarının yerine geçer.” Sorunuz: K çiziminde duvarın iç tarafındaki ince çizgi ne?", "“Bütün bitki hücreleri yeşildir.” Sorunuz: Deniz çayırının kum altındaki kökü ışık alır mı?"]),
  ("Puanlama (isteğe bağlı)", "1. görev 4, 2. görev 6 (satır başına 1), 3. görev 6 (satır başına 2), 4. görev 4 puan. Toplam 20 puan."),
  ("Destek", "1. görev için dört eksik yapının adını karışık sırayla tahtaya yazınız."),
  ("Zenginleştirme", "Sinekkapan bitkisi böcek yakalar. “Öyleyse hayvandır.” diyen birine hangi hücre yapılarını göstereceklerini çizsinler."),
  ("Bilgi notu", "Deniz çayırı yosun değil, çiçek açan bir bitkidir. Deniz şakayığı denizanası ve mercanın akrabası bir hayvandır. Bazı şakayıkların içinde çok küçük yosunlar yaşar; yeşil renk şakayığın kendi kloroplastından gelmez. Bazı çiçeksiz bitkilerin hücrelerinde sentrozom görülebilir; bu ayrıntı kapsam dışıdır."),
  ("Dayanak", "Program FB.5.3.1. Derya’nın dalışı ve hücre çizimleri kurgudur; canlıların bilgisi gerçektir."),
 ])
