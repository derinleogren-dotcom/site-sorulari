SON = " Horizontal 16:9. Clean flat vector-style educational illustration, soft natural colors, crisp outlines. No text, no letters, no numbers, no watermark. Do NOT draw any empty box, frame or blank band; the picture fills the whole width."
def huc(x, y, r, d, k): return f'<ellipse cx="{x}" cy="{y}" rx="{r}" ry="{r*.8:.0f}" fill="{d}" stroke="{k}" stroke-width="1.8"/><circle cx="{x}" cy="{y}" r="{r*.32:.1f}" fill="{k}"/>'
def bob(x, y, s, ters=1): return f'<g transform="translate({x},{y}) scale({s*ters},{s})"><path d="M16-30c-26-16-44 6-42 32c2 26 24 42 40 28c10-9-6-16-6-30c0-14 17-21 8-30z" fill="#b5483a" stroke="#6e2219" stroke-width="2"/></g>'
def kalp(x, y, s): return f'<g transform="translate({x},{y}) scale({s})"><path d="M-6-36v-14M8-36v-12" stroke="#c0392b" stroke-width="9"/><path d="M0-22C-8-42-38-36-34-6C-31 16-6 32 6 42C24 26 38 8 34-12C30-36 6-40 0-22Z" fill="#d9534a" stroke="#7a1f19" stroke-width="2"/><path d="M4-18C-2 4 4 20 8 32" stroke="#7a1f19" fill="none" stroke-width="1.6"/></g>'
def govde(ic): return f'<path d="M-10-58h20v10c26 2 36 8 38 24v84h-96v-84c2-16 12-22 38-24z" fill="#f2f2f2" stroke="#999" stroke-width="1.6"/><circle cx="0" cy="-70" r="16" fill="#f2f2f2" stroke="#999" stroke-width="1.6"/>{ic}'
insan = '<g fill="#f3c9a5" stroke="#8a5a34" stroke-width="2"><circle cx="0" cy="-46" r="15"/><path d="M-16-28h32l14 40-10 4-8-22v66h-10v-32h-4v32h-10v-66l-8 22-10-4z"/></g>'
def kucult(x): return f'<g transform="translate(0,2) scale(.74)">{x}</g>'
def kare(i, h, ic, yazi):
    x, y = (i % 5) * 140 + 2, (i // 5) * 172 + 2
    return f'<g transform="translate({x},{y})"><rect width="136" height="168" fill="#fff" stroke="#777" stroke-width="1.4" stroke-dasharray="6 4"/><rect x="5" y="5" width="22" height="22" rx="4" fill="#0b5e44"/><text x="16" y="21" text-anchor="middle" fill="#fff" font-weight="700" font-size="14">{h}</text><g transform="translate(68,78)">{ic}</g><g font-size="12" text-anchor="middle"><text x="68" y="146">{yazi[0]}</text><text x="68" y="161">{yazi[1]}</text></g></g>'
doku1 = "".join(huc(-38 + 19 * (i % 5), -28 + 19 * (i // 5), 10.5, "#f4c6b8", "#a0402f") for i in range(20))
def lif(x, y): return f'<g transform="translate({x},{y})"><path d="M-22-7h44v14h-44z" fill="#f2b0a8" stroke="#8c2d25" stroke-width="1.5"/><path d="M-14-7v14M-7-7v14M8-7v14M15-7v14" stroke="#8c2d25" stroke-width=".9"/><ellipse rx="4.5" ry="3.5" fill="#6b1d17"/></g>'
doku2 = "".join(lif(-23 + 45 * (i % 2) + (6 if (i // 2) % 2 else -4), -32 + 14.5 * (i // 2)) for i in range(10))
bos = govde(f'<g transform="translate(0,-6)">{bob(-22,-10,.42)}{bob(22,-10,.42,-1)}<path d="M-14-2C-12 18-6 26-4 34M14-2C12 18 6 26 4 34" fill="none" stroke="#c9822b" stroke-width="3"/><ellipse cx="0" cy="42" rx="13" ry="10" fill="#f0c04a" stroke="#8a6a18" stroke-width="1.6"/></g>')
dol = govde(f'<path d="M-3-24V-72M5-24V-74M-3 0V52M5 0V54M-3-26C-24-34-34-20-36 20M6-26C26-34 34-20 36 20" fill="none" stroke="#c0392b" stroke-width="2.6"/><path d="M1 0V54M-6-26C-20-30-30-14-31 20" fill="none" stroke="#2f62a8" stroke-width="2"/>{kalp(2,-12,.42)}')
SIRA = [("A", kucult(bos), ("böbrekler, idrar", "boruları, mesane")), ("B", lif(0, 0).replace("translate(0,0)", "scale(2.1)"), ("tek başına, kendi", "zarı var")), ("C", bob(6, 0, 1.35), ("böbrek; içinde birkaç", "çeşit katman var")), ("D", doku2, ("yan yana dizilmiş", "aynı çeşit parçalar")), ("E", f'<g transform="translate(0,-2) scale(.86)">{insan}</g>', ("tek bir insan,", "bütün vücudu")),
        ("F", kalp(0, 2, 1.15), ("kalp; içinde birkaç", "çeşit katman var")), ("G", huc(0, 0, 32, "#f4c6b8", "#a0402f"), ("tek başına, kendi", "zarı var")), ("H", kucult(dol), ("kalp ve bütün", "damarlar")), ("I", doku1, ("yan yana dizilmiş", "aynı çeşit parçalar"))]
KART = '<svg viewBox="0 0 700 346" width="184mm">' + "".join(kare(i, *k) for i, k in enumerate(SIRA)) + '<g transform="translate(562,174)" font-size="13" fill="#444"><text x="8" y="40">Kesikli çizgilerden</text><text x="8" y="58">kesiniz.</text><text x="8" y="92">G ve I böbrekten,</text><text x="8" y="110">B ve D kalpten</text><text x="8" y="128">alındı.</text></g></svg>'
DONGU = '<svg viewBox="0 0 700 150" width="172mm"><g font-size="14" text-anchor="middle"><g fill="#e6f5ef" stroke="#15936b" stroke-width="2"><rect x="20" y="50" width="170" height="50" rx="10"/><rect x="265" y="50" width="170" height="50" rx="10"/><rect x="510" y="50" width="170" height="50" rx="10"/></g><g font-weight="700"><text x="105" y="80">Solunum sistemi</text><text x="350" y="80">Dolaşım sistemi</text><text x="595" y="80">Boşaltım sistemi</text></g></g></svg>'
E = dict(
 kod="FB.5.3.2", sinif=5, tur="Yapılandırma (konu sırasında)", baslik="Helikopterle Gelen Böbrek", bicim="Grup çalışması (3 kişi)", sure="35 dakika",
 kazanim="Hücre-doku-organ-sistem-organizma kavramlarını yapılandırabilme",
 amac="Vücudu oluşturan yapıların birbirinden nasıl kurulduğunu kartlarla bulmak ve kuralı kendi cümlemizle yazmak.",
 sayfalar=[[
  dict(t="uyaran", gorsel="FB.5.3.2_E2_G1", en=74, metin="<p>Gece yarısı hastanenin çatısına bir helikopter iniyor. Soğuk kutuda, bağışlanmış bir böbrek var. Doktor Aslı onu, böbreği çalışmayan Murat Bey’e takacak.</p><p>Avuç içi kadar bir parça, koca bir insanı nasıl iyileştirir? Yanıtı bulmak için böbreği ve kalbi adım adım büyütülmüş dokuz kartı inceleyiniz.</p>"),
  dict(t="uyaran", metin=f'<div class="cz">{KART}</div>'),
  dict(t="gorev", no=1, tur="Kes ve diz", k="Kartları kesip en küçük parçadan başlayarak iki sıra kurunuz. Sıranızı aşağıya harflerle yazınız.",
       tablo=dict(yuk=10.5, gen=["36mm", "", "", "", "", ""], bas=["", "1. basamak", "2. basamak", "3. basamak", "4. basamak", "5. basamak"], satir=[["<b>Böbrek sırası</b>", ("o", "G"), ("?", "I"), ("?", "C"), ("?", "A"), ("?", "E")], ["<b>Kalp sırası</b>", ("?", "B"), ("?", "D"), ("?", "F"), ("?", "H"), ("?", "E")]])),
  dict(t="gorev", no=2, tur="Ortak noktayı bul", k="İki sıranın son kartı neden aynı? Bir cümleyle açıklayınız.", satir=2,
       cev="Çünkü iki sistem de aynı insanın vücudundadır; insan bütün sistemlerin birleşmesiyle oluşur."),
 ],[
  dict(t="gorev", no=3, tur="Kuralını yaz", k="Bir basamaktan ötekine geçerken ne oluyor? İki sıraya da uyan bir kural yazınız.", satir=3,
       cev="Örnek: Her basamaktaki yapı, bir önceki basamaktaki yapıların bir araya gelmesiyle oluşur. Benzer parçalar birleşir, daha karmaşık ve daha çok iş yapan bir yapı ortaya çıkar."),
  dict(t="gorev", no=4, tur="Etiketle ve benzet", k="Bilim insanlarının kullandığı beş adı basamaklara yerleştiriniz: <b>doku, organizma, hücre, sistem, organ</b>. Sonra her basamağı bir apartmanın ya da bir takımın parçalarına benzetiniz.",
       tablo=dict(yuk=10, gen=["34mm", "", "", "", "", ""], bas=["", "1", "2", "3", "4", "5"], satir=[["<b>Bilimdeki adı</b>", ("?", "Hücre"), ("?", "Doku"), ("?", "Organ"), ("?", "Sistem"), ("?", "Organizma")], ["<b>Benzetmemiz</b>", ("?", "Tuğla"), ("?", "Duvar"), ("?", "Oda"), ("?", "Daire"), ("?", "Apartman")]])),
  dict(t="gorev", no=5, tur="Kuralını sına", k="İki yeni örneği kuralınıza göre inceleyiniz. Boş yerleri doldurunuz.",
       tablo=dict(yuk=17, gen=["66mm", "38mm", ""], bas=["Yeni örnek", "Hangi basamak?", "Nereden anladınız?"], satir=[
        ["<b>Akciğer:</b> Hava keseciklerinin zarı, kaslar ve damarlar gibi farklı dokulardan yapılmıştır.", ("?", "Organ"), ("?", "Birkaç çeşit dokunun birleşmesinden oluşuyor.")],
        ["<b>Terliksi:</b> Gölde yaşar. Tek hücresiyle beslenir, hareket eder, çoğalır.", ("?", "Hem hücre hem organizma"), ("?", "Tek hücrelidir ama kendi başına yaşayan bir canlıdır. Ara basamakları yoktur.")]])),
  dict(t="gorev", no=6, tur="Bütünü çiz", k="Üç sistem birbirine muhtaçtır. Kutular arasına oklar çizip her okun üstüne neyin taşındığını yazınız.", ciz=DONGU,
       cev="Solunumdan dolaşıma: oksijen. Dolaşımdan boşaltıma: oksijen ve zararlı madde taşıyan kan. Boşaltımdan dolaşıma: temizlenmiş kan. Dolaşımdan solunuma: karbondioksit. İki doğru ok yeterlidir."),
  dict(t="gorev", no=7, tur="Hikâyeye dön", k="Murat Bey’e yalnız bir organ takıldı. Bütün vücudunun iyileşmesini, kurduğunuz basamakları kullanarak açıklayınız.", satir=4,
       cev="Örnek: Yeni böbrek, boşaltım sisteminin yeniden çalışmasını sağlar. Kan temizlenince öteki sistemlerin hücreleri de zararlı maddelerden korunur. Organizma uyumlu bir bütün olduğu için bir organın iyileşmesi hepsini etkiler."),
 ]],
 istem={"FB.5.3.2_E2_G1": "Night scene on the flat roof of a hospital. LEFT: a white and orange rescue helicopter has just landed on the round helipad, its side door open. CENTER: two medical workers in blue scrubs walk quickly to the right, together carrying one small white insulated cooler box with a simple red kidney-shaped symbol on its side. RIGHT: a woman surgeon in green scrubs waits at the lit open door of the hospital. City lights far in the background, dark blue sky." + SON},
 ogretmen=[
  ("Süreç bileşenleri", "a) hiyerarşik ilişkiyi ortaya koyar: 1–4. görevler. b) bilgileri uyumlu bir bütün olarak ortaya koyar: 5–7. görevler."),
  ("Uygulama", ["İlk sayfayı tek yüzlü çoğaltınız, her gruba makas veriniz (küt uçlu).", "15 dk: 1–3. görevler. Önce herkes kuralını kendi yazar, sonra grup uzlaşır.", "20 dk: 4–7. görevler. Kartlar 4. görevde masada dizili kalsın."]),
  ("Dikkat", "Beş kavramın tanımını 3. görev bitmeden söylemeyiniz. Kartlardaki çizimler aynı ölçekte değildir; hücre gözle görülmez, bunu sorunuz."),
  ("Kabul edilen farklı yanıtlar", ["1. görev: E kartı iki sırada da kullanılır; kart tek olduğu için iki sıra E’de birleşir.", "4. görev: Ülke, kitap, orkestra, futbol takımı gibi her tutarlı benzetme olur. Her basamak bir öncekinden oluşmalıdır.", "5. görev: Terliksi için yalnız “organizma” ya da yalnız “hücre” yazana ikinci yanıtı sorunuz."]),
  ("Olası yanılgılar ve sorulacak soru", ["“Doku, küçük bir organdır.” Sorunuz: I kartında kaç çeşit parça var? C kartında?", "“Her canlıda beş basamağın hepsi vardır.” Sorunuz: Terliksinin kalbi var mı?", "“Organlar birbirinden bağımsız çalışır.” Sorunuz: Kalp dursa böbreğe kan gider mi?"]),
  ("İsteğe bağlı puanlama", "Diziyi kurma, kuralı yazma, sınama için 1–3 puan. Toplam 9 puan."),
  ("Destek", "Önce yalnız böbrek sırasını yapsınlar; kalp sırasını ona bakarak kursunlar."),
  ("Zenginleştirme", "Bir ağacın yaprağı için kendi dört kartlarını çizsinler: yaprak hücresi, yaprak dokusu, yaprak, ağaç."),
  ("Dayanak", "Program FB.5.3.2. Olay kurgudur; böbreklerin soğuk kutuda, hava yoluyla taşınması gerçek bir uygulamadır. Sistemlerin ayrıntısı istenmez."),
 ])
