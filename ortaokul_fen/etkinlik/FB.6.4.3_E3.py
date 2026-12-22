SON = " Clean flat vector-style educational illustration, soft natural colors, crisp outlines. No text, no letters, no numbers, no watermark. Do NOT draw any empty box, frame or blank band; the picture fills the whole width."
def cizim():
    s = '<svg viewBox="0 0 720 262" width="180mm">'
    f = '<g transform="translate({x},{y})"><path d="M0-34L16-8H8L20 14H-20L-8-8H-16Z" fill="#4c9a6a" stroke="#2c5f40" stroke-width="1.5"/><rect x="-4" y="14" width="8" height="14" fill="#8a6230"/></g>'
    s += '<rect x="2" y="28" width="104" height="206" rx="6" fill="#f5f8f7" stroke="#cfdcd7"/><text x="54" y="48" font-size="13" font-weight="700" text-anchor="middle">Biblonun</text><text x="54" y="64" font-size="13" font-weight="700" text-anchor="middle">kendisi</text>' + f.format(x=54, y=124)
    for i, (a, b) in enumerate((("Düz ayna", "biblo yakında"), ("Tümsek ayna", "biblo yakında"), ("Çukur ayna", "biblo çok yakında"), ("Çukur ayna", "biblo çok uzakta"))):
        x = 116 + i * 152
        s += f'<text x="{x+70}" y="16" font-size="14" font-weight="700" text-anchor="middle" fill="#0b5e44">{a}</text><text x="{x+70}" y="252" font-size="13" text-anchor="middle">{b}</text><rect x="{x}" y="28" width="140" height="206" rx="10" fill="#f3f9fd" stroke="#3b7ea6" stroke-width="2.5"/>'
    return s + '</svg>'
E = dict(
 kod="FB.6.4.3", sinif=6, tur="Pekiştirme (konu bitince)", baslik="Karavanda Kaç Çeşit Ayna Var?", bicim="İkili çalışma", sure="20 dakika",
 kazanim="Günlük hayattaki ayna çeşitlerine ilişkin bilimsel çıkarım yapabilme",
 amac="Bir karavandaki aynaların çeşidini görüntüden tanımak ve her aynanın işini açıklamak.",
 istem={"FB.6.4.3_E3_G1": "A white camper van parked in a sunny pine forest, shown in side view with the side wall cut away so the inside is visible. Four mirrors are clearly visible and well separated. 1) Far left, outside, next to the driver's window: a round bulging (convex) mirror on an arm, turned toward the viewer; in it the whole campsite with several trees and one tent appears very small and upright. 2) Inside, in the small bathroom: a flat rectangular wall mirror above a sink; a girl stands in front of it brushing her hair and her face appears in it upright and the same size as her real face. 3) Inside, on a small table next to the window blind: a round shaving mirror on a stand, held very close by an older man with shaving foam on his cheek; it shows only his eye and foamy cheek, upright and clearly much larger than in reality. 4) Far right, outside on the grass: a big shiny bowl-shaped (concave) dish solar cooker, its hollow side facing up toward the sky, with a small black pot held at its centre, steam rising from the pot." + SON},
 sayfalar=[[
  dict(t="uyaran", gorsel="FB.6.4.3_E3_G1", en=100, metin="<p>Tuna ailesi bütün yaz karavanda yaşıyor. Karavanın içinde ve dışında dört ayna var. Dördü de ışığı yansıtıyor ama her biri başka bir iş görüyor. Bu yüzden birini ötekinin yerine takmak pek akıllıca değil!</p>"),
  dict(t="gorev", no=1, tur="Görselde bul ve sınıflandır", k="Aynadaki görüntüye ya da aynanın yaptığı işe bakınız. Aynanın çeşidini ve kanıtınızı yazınız.",
       tablo=dict(yuk=11.5, gen=["55mm", "36mm", ""], bas=["Karavandaki ayna", "Çeşidi (düz, çukur, tümsek)", "Kanıtım: Görselde ne görüyorum?"], satir=[
        ["Banyo duvarındaki ayna", ("?", "Düz"), ("?", "Kızın yüzü düz ve kendi boyunda")],
        ["Sürücü camının yanındaki ayna", ("?", "Tümsek"), ("?", "Bütün kamp yeri küçük ve düz görünüyor")],
        ["Masadaki tıraş aynası", ("?", "Çukur"), ("?", "Yakından bakan adamın yüzü büyük ve düz")],
        ["Dışarıdaki güneş ocağının çanağı", ("?", "Çukur"), ("?", "Işığı tencerede topluyor, tencere buharlaşıyor")]])),
  dict(t="gorev", no=2, tur="Görüntüyü çiz", k="Çocuklar çam ağacı biblosunu dört kez aynaya tuttu. Aynada görünecek ağacın boyuna ve yönüne dikkat ederek boş aynaları doldurunuz.", ciz=cizim(),
       cev="Düz ayna: düz, aynı boyda. · Tümsek ayna: düz, daha küçük. · Çukur ayna, çok yakın: düz, daha büyük. · Çukur ayna, çok uzak: ters (tepesi aşağıda), daha küçük."),
  ],[
  dict(t="gorev", no=3, tur="İlandaki yanlışları düzelt", k="Aile karavanı satmak için ilan yazdı. Cümle doğruysa D, yanlışsa Y yazınız. Yanlışlarda altı çizili sözcüğü düzeltiniz.",
       tablo=dict(yuk=14, gen=["", "13mm", "36mm"], bas=["İlandaki cümle", "D / Y", "Doğrusu"], satir=[
        ["Banyo aynasından uzaklaşsanız da görüntünüzün boyu sizinkine <u>eşittir</u>.", ("?", "D"), ("?", "")],
        ["Sürücü camının yanındaki ayna, arkadaki araçları olduğundan <u>büyük</u> gösterir.", ("?", "Y"), ("?", "küçük")],
        ["Tıraş aynasına çok uzaktan bakarsanız kendinizi <u>ters</u> görürsünüz.", ("?", "D"), ("?", "")],
        ["Sürücü camının yanındaki ayna, düz aynadan daha <u>geniş</u> bir alanı gösterir.", ("?", "D"), ("?", "")],
        ["Güneş ocağı <u>tümsek</u> aynadır; ışığı tencerede toplar.", ("?", "Y"), ("?", "çukur")]])),
  dict(t="gorev", no=4, tur="Aileye ayna seç", k="Aile üç yeni ayna alacak. Her iş için uygun aynayı ve nedenini yazınız.",
       tablo=dict(yuk=20, gen=["66mm", "34mm", ""], bas=["Yapılacak iş", "Hangi ayna?", "Neden?"], satir=[
        ["Elbiseyi baştan ayağa, gerçek boyunda görmek", ("?", "Düz"), ("?", "Görüntü düzdür ve boyu bizimkiyle aynıdır.")],
        ["Karavanın arkasındaki kör köşeden gelen çocukları görmek", ("?", "Tümsek"), ("?", "Görüntüler küçük olur, geniş bir alan görünür.")],
        ["Yakından bakıp parmaktaki küçük kıymığı görmek", ("?", "Çukur"), ("?", "Çok yakındaki cismi büyük ve düz gösterir.")]])),
  dict(t="gorev", no=5, tur="Karar ver", k="Tıraş aynası kırıldı. Yerine sürücü camının yanındaki aynanın eşi takılırsa iş görür mü? Nedenini yazınız.", satir=3,
       cev="Hayır. O ayna tümsektir, yüzü hep küçük gösterir. Tıraş için yakındaki yüzü büyüten çukur ayna gerekir."),
 ]],
 ogretmen=[
  ("Uygulama", ["5 dk: 1. görev, ikiliyle.", "5 dk: 2. görev bireysel çizilir, çizimler değiştirilip kontrol edilir.", "10 dk: 3, 4 ve 5. görev."]),
  ("Hazırlık", "Özel malzeme gerekmez. İsterseniz çizimleri küçük bir düz ayna ve parlak bir çorba kaşığıyla sınatınız: kaşığın içi çukur, sırtı tümsek ayna gibidir."),
  ("Kabul edilen farklı yanıtlar", ["2. görevde görüntünün boyu ölçülmez; “büyük, küçük, eşit” ve “düz, ters” ayrımı yeterlidir.", "1. görevde güneş ocağı için “ışığı bir yere topluyor” demek yeterlidir.", "Bibloda sağ ve sol aynı göründüğü için sağ sol değişimi beklenmez."]),
  ("Olası yanılgılar ve sorulacak soru", ["“Çukur ayna hep büyütür.” Sorunuz: Kaşığın içine kol boyu uzaktan bakınca ne görüyorsun?", "“Düz aynadan uzaklaşınca görüntü kısalır.” Sorunuz: Uzaktaki arkadaşının boyu gerçekten kısalır mı? Öyleyse görüntünün boyu neden kısalsın?", "“Tümsek ayna görüntüyü büyütür, çünkü çok yer gösterir.” Sorunuz: Küçücük aynaya bütün kamp yeri nasıl sığdı?"]),
  ("Puanlama", "1. görev 8, 2. görev 4, 3. görev 7 (5 karar, 2 düzeltme), 4. görev 6, 5. görev 2 puan; toplam 27 puan."),
  ("Güvenlik", "Çukur ayna Güneş ışığını toplayıp yakabilir. Güneş altında çukur ayna denemesi yaptırmayınız."),
  ("Destek", "2. görevden önce her aynanın altına “büyük, küçük, eşit” ve “düz, ters” sözcüklerinden uygun ikisini yazdırınız."),
  ("Zenginleştirme", "Biblo çukur aynaya çok yakındayken yavaş yavaş uzaklaştırılıyor. Görüntünün değişimini üç karelik çizgi roman olarak çizsinler."),
  ("Dayanak", "Program FB.6.4.3; ışınla görüntü çizimi istenmez. Karavan ailesi kurgudur, aynaların kullanım yerleri gerçektir."),
 ])
