import random
def mercek(cx, ad, al, pr, ur, seed):
    r = random.Random(seed); n = al + pr + ur; yer = []
    while len(yer) < n:
        yer = []
        for _ in range(4000):
            x, y = r.uniform(-62, 62), r.uniform(-62, 62)
            if x*x + y*y < 60**2 and all((x-a)**2 + (y-b)**2 > 23**2 for a, b in yer): yer.append((x, y))
            if len(yer) == n: break
    o = f'<circle cx="{cx}" cy="82" r="76" fill="#fdf8ee" stroke="#555" stroke-width="3"/>'
    for i, (x, y) in enumerate(yer):
        x += cx; y += 82
        if i < al: o += f'<circle cx="{x:.0f}" cy="{y:.0f}" r="9" fill="#d23b3b"/><circle cx="{x:.0f}" cy="{y:.0f}" r="3.5" fill="#b02525"/>'
        elif i < al + pr: o += f'<rect x="{x-7:.0f}" y="{y-7:.0f}" width="14" height="14" fill="#4b7fc4"/>'
        else: o += f'<path d="M{x:.0f} {y-8:.0f}l8 14h-16z" fill="#e0a100" stroke="#8a6400"/>'
    return o + f'<text x="{cx}" y="176" font-size="13" font-weight="700" text-anchor="middle">{ad}</text>'
MERCEK = '<svg viewBox="0 0 700 208" width="160mm">' + mercek(115, "Böbreğe gelen kan", 6, 4, 8, 3) + mercek(350, "Böbrekten çıkan kan", 6, 4, 6, 8) + mercek(585, "Üreterdeki idrar", 0, 0, 14, 5) + '<g font-size="12.5"><circle cx="205" cy="197" r="7" fill="#d23b3b"/><text x="217" y="202">Alyuvar</text><rect x="295" y="190" width="13" height="13" fill="#4b7fc4"/><text x="314" y="202">Büyük protein</text><path d="M424 189l8 14h-16z" fill="#e0a100" stroke="#8a6400"/><text x="438" y="202">Üre</text></g></svg>'
def eksen():
    s = '<svg viewBox="0 0 640 250" width="165mm"><g stroke="#ddd">' + "".join(f'<path d="M70 {210-i*23:.1f}H610"/>' for i in range(1, 9)) + '</g>'
    for i in range(0, 9, 2): s += f'<text x="62" y="{214-i*23:.0f}" font-size="12" text-anchor="end">{i*50}</text>'
    for i, a in enumerate(["10.00", "10.30", "11.00", "11.30", "11.40"]): s += f'<path d="M{125+i*108} 210v5" stroke="#333"/><text x="{125+i*108}" y="228" font-size="12.5" text-anchor="middle">{a}</text>'
    return s + '<path d="M70 14V210H615" fill="none" stroke="#333" stroke-width="2"/><text x="70" y="9" font-size="12">İdrar (mL)</text><text x="610" y="246" font-size="12" text-anchor="end">Saat</text></svg>'
SISTEM = '''<svg viewBox="20 0 310 330" width="60mm"><path d="M70 6Q50 60 58 150Q60 220 44 324M230 6Q250 60 242 150Q240 220 256 324" fill="none" stroke="#c9b8a6" stroke-width="2.5"/>
<g fill="#b5653f" stroke="#7a3d20" stroke-width="2"><path d="M112 60q-34 2-34 42q0 40 34 42q16-2 10-22q-8-20 0-40q6-20-10-22z"/><path d="M188 60q34 2 34 42q0 40-34 42q-16-2-10-22q8-20 0-40q-6-20 10-22z"/></g>
<g fill="none" stroke="#e8c46a" stroke-width="9"><path d="M119 104q14 40 10 90q0 26 8 38"/><path d="M181 104q-14 40-10 90q0 26-8 38"/></g><g fill="none" stroke="#fff8df" stroke-width="5"><path d="M119 104q14 40 10 90q0 26 8 38"/><path d="M181 104q-14 40-10 90q0 26-8 38"/></g>
<path d="M144 278h12v40h-12z" fill="#fff8df" stroke="#b08a2c" stroke-width="2"/><path d="M112 246q0-22 38-22t38 22q0 30-32 34h-12q-32-4-32-34z" fill="#fff8df" stroke="#b08a2c" stroke-width="3"/>
<g font-size="16.5"><path d="M222 90L262 78M171 180L262 176M188 250L262 250M156 304L262 308" stroke="#555"/><text x="266" y="82">Böbrek</text><text x="266" y="181">Üreter</text><text x="266" y="250">İdrar</text><text x="266" y="268">kesesi</text><text x="266" y="313">Üretra</text></g></svg>'''
E = dict(
 kod="FB.7.3.8", sinif=7, tur="Yapılandırma (konu sırasında)", baslik="Ultrason Ekranında Ne Doluyor?", bicim="Grup çalışması (3–4 kişi)", sure="35 dakika",
 kazanim="Boşaltım sistemini oluşturan yapı ve organların görevlerini açıklayabilme",
 amac="Bir hastanın inceleme kayıtlarından boşaltım yapılarının görevlerini kendimiz bulmak.",
 sayfalar=[[
  dict(t="uyaran", gorsel="FB.7.3.8_E2_G1", en=70, metin="<p>Karın ultrasonu çekilecek hastalardan çoğu zaman önce su içmeleri istenir. Nuri Bey de saat 10.00’da üç bardak su içti. Doktor Aylin Hanım, onu sırtüstü yatırıp ekranda aynı yapıları iki saate yakın izledi. Kan ve idrar örnekleri de laboratuvarda incelendi.</p><p>Bu kayıtlardan her yapının ne iş yaptığını siz çıkaracaksınız.</p>"),
  dict(t="gorev", no=1, tur="Say ve karşılaştır", k="Eşit hacimli üç örneğin büyütülmüş çizimi verilmiştir. Tanecikleri sayıp tabloya yazınız.", ciz=MERCEK,
       tablo=dict(yuk=6.6, bas=["Örnek", "Alyuvar", "Büyük protein", "Üre"], satir=[["Böbreğe gelen kan", ("o", "6"), ("?", "4"), ("?", "8")], ["Böbrekten çıkan kan", ("?", "6"), ("?", "4"), ("?", "6")], ["Üreterdeki idrar", ("?", "0"), ("?", "0"), ("?", "14")]])),
  dict(t="gorev", no=2, tur="Sütun grafiği çiz", k="İdrar kesesindeki idrar 10.00’da 30, 10.30’da 90, 11.00’de 230, 11.30’da 400 mL’dir. Nuri Bey 11.35’te tuvalete gitmiş, 11.40’ta 20 mL ölçülmüştür. Bu değerleri sütun grafiğiyle gösteriniz.", ciz=eksen(),
       cev="Sütunlar 30, 90, 230 ve 400 mL’ye kadar yükselir; 11.40 sütunu 20 mL’ye iner."),
 ],[
  dict(t="iki", b=[
   dict(t="gorev", no=3, tur="Yolu çiz", k="İdrarın yolunu iki böbrekten başlatıp vücut dışına kadar oklarla çiziniz.", ciz=SISTEM, cev="İki koldan: böbrek → üreter → idrar kesesi. Sonra tek yoldan: üretra → vücut dışı."),
   dict(t="gorev", no=4, tur="Ekran notunu yorumla", k="<span style='font-weight:400'><b>Aylin Hanım’ın notu:</b> “İki üreterin keseye açılan ucunda, birkaç saniyede bir küçük bir idrar fışkırması görüyorum. Hasta yatarken de sürüyor.”</span><br><br>İdrar keseye yalnız aşağı doğru aktığı için mi ulaşıyor? İlk sayfadaki görselde hastanın duruşunu da kullanarak açıklayınız.", satir=5, cev="Hayır. Hasta sırtüstü yattığı hâlde idrar kesesine idrar gelmeye devam ediyor. Demek ki üreterler idrarı kendileri iterek keseye taşıyor."),
  ]),
  dict(t="gorev", no=5, tur="Görevini sen yaz", k="1–4. görevlerdeki kayıtlara bakarak her yapının görevini kendi cümlenizle yazınız.",
       tablo=dict(yuk=10, gen=["30mm", "", ""], bas=["Yapı", "Bunu gösteren gözlem", "Görevi"], satir=[
        [("o", "Atardamar"), ("o", "Gelen kanda üre daha çok."), ("o", "Böbreğe kan getirir.")],
        ["Böbrekler", ("?", "Çıkan kanda üre azalmış; idrarda üre var, alyuvar yok."), ("?", "Kanı süzer, atıkları ayırıp idrarı oluşturur.")],
        ["Üreterler", ("?", "Kese ucunda sürekli idrar fışkırıyor."), ("?", "İdrarı böbreklerden idrar kesesine taşır.")],
        ["İdrar kesesi", ("?", "İdrar 30 mL’den 400 mL’ye çıkmış, sonra boşalmış."), ("?", "İdrarı bir süre depolar.")],
        ["Üretra", ("?", "Tuvalete gidince idrar dışarı çıkmış."), ("?", "İdrarı vücut dışına ulaştırır.")]])),
  dict(t="gorev", no=6, tur="Yeni organlarda sına", k="Organın vücuttan atık uzaklaştırıp uzaklaştırmadığına karar veriniz, gözleme dayanarak nedenini yazınız.",
       tablo=dict(yuk=11.5, gen=["72mm", "34mm", ""], bas=["Organ ve gözlem", "Uzaklaştırıyor mu?", "Nedeni"], satir=[
        ["<b>Deri:</b> Terin içinde su, tuz ve az miktarda üre var.", ("?", "Evet"), ("?", "Bu maddeleri terle dışarı atar.")],
        ["<b>Akciğer:</b> Verilen havada karbondioksit ve su buharı alınan havadakinden çok.", ("?", "Evet"), ("?", "Bu maddeleri soluk verirken dışarı atar.")],
        ["<b>Karaciğer:</b> Giren kanda amonyak çok; çıkan kanda amonyak az, üre çok.", ("?", "Hayır, dönüştürüyor"), ("?", "Amonyağı daha az zararlı üreye çevirir. Üreyi böbrekler uzaklaştırır.")]])),
  dict(t="gorev", no=7, tur="Hatayı düzelt", k="Nuri Bey, “İçtiğim su doğrudan keseme indi.” diyor. Bu cümleyi iki gözlem kullanarak düzeltiniz.", satir=3,
       cev="Su önce sindirim kanalından kana geçer. Böbrekler kanı süzüp idrarı oluşturur (idrarda üre var). İdrar üreterlerle keseye gelir ve kese yavaş yavaş dolar (90 dakikada 30 mL’den 400 mL’ye)."),
 ]],
 istem={"FB.7.3.8_E2_G1": "Wide 16:9 scene in a calm hospital ultrasound room. One middle-aged man with a moustache lies flat on his back, horizontally, on an examination bed, head to the left, feet to the right, wearing a grey t-shirt lifted slightly at the waist and dark trousers. One female doctor in a white coat sits behind the bed facing us and holds one ultrasound probe on his lower belly with her right hand. To the right of her, one ultrasound machine with a screen showing a simple grey fan-shaped image with one large dark round area in the middle. On a small side table in the left foreground stand exactly three empty drinking glasses in a row and one half-empty water jug. Clean flat vector-style educational illustration, soft natural colors, crisp outlines. No text, no letters, no numbers, no watermark. Do NOT draw any empty box, frame or blank band; the picture fills the whole width."},
 ogretmen=[
  ("Süreç bileşenleri", "Nitelikleri tanımlama (1. ve 2. görev), inceleyip kaydetme (3. ve 4. görev), görevleri açıklama ve yeni organlara uygulama (5–7. görev)."),
  ("Uygulama", ["12 dk: 1 ve 2. görev; grup üyeleri sayma ve çizmeyi paylaşır.", "8 dk: 3 ve 4. görev bireysel yapılır, sonra karşılaştırılır.", "10 dk: 5. görevde önce herkes kendi cümlesini söyler, grup ortak cümleyi yazar.", "5 dk: 6 ve 7. görev."]),
  ("Dikkat", "Yapıların görevini 5. görevden önce söylemeyiniz. Böbreğin iç yapısına ve hastalıklara girilmez. Çizimde su, glikoz ve tuz gösterilmemiştir; sayılar temsilîdir."),
  ("Kabul edilen farklı yanıtlar", ["Üreter yerine “idrar borusu”, üretra yerine “idrar kanalı”, kese yerine “mesane” denebilir.", "Böbrek için “kandaki üreyi ayırır” yeterlidir.", "Karaciğer satırında “yardım eder ama kendisi dışarı atmaz” yanıtı kabul edilir."]),
  ("Olası yanılgılar ve sorulacak soru", ["“İdrarı kese üretir.” Sorunuz: Üreterdeki idrar keseye gelmeden önce nerede oluşmuş?", "“Böbrek üreyi kandan tamamen temizler.” Sorunuz: Böbrekten çıkan kanda kaç üre saydın?", "“Üreter ile üretra aynı yapıdır.” Sorunuz: Şemada hangisinden iki, hangisinden bir tane var?"]),
  ("İsteğe bağlı puanlama", "Kayıt (1–2), görev cümleleri (5) ve sınama (6) için 1–3 puan; toplam 9 puan."),
  ("Destek", "5. görevde her satıra bakılacak görev numarasını söyleyiniz: böbrekler 1, üreterler 4, kese 2, üretra 2."),
  ("Zenginleştirme", "Nuri Bey üç bardak suyu hiç içmeseydi 2. görevdeki grafik nasıl değişirdi? Aynı eksene farklı renkle tahminlerini çizsinler."),
  ("Dayanak", "Program FB.7.3.8 ve uygulama açıklaması (deri, akciğer ve karaciğerin yardımcı görevi). Hasta öyküsü, tanecik sayıları ve ölçümler kurgudur."),
 ])
