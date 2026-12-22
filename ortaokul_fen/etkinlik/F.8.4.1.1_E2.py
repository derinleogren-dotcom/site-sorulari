SON = " Clean flat vector-style educational illustration, soft natural colors, crisp outlines. No text, no letters, no numbers, no watermark. Do NOT draw any empty box, frame or blank band; the picture fills the whole width."
K = {3: ("Lityum", "Yumuşak, parlak katı", "Suyla tepkimeye girer", 1), 4: ("Berilyum", "Sert, gri katı", "Soğuk suyla tepkime vermez", 2), 9: ("Flor", "Açık sarı gaz, keskin kokulu", "Hemen her maddeyle tepkimeye girer", 1), 10: ("Neon", "Renksiz, kokusuz gaz", "Tepkimeye girmez", 0),
     11: ("Sodyum", "Yumuşak, parlak katı", "Suyla hızlı tepkimeye girer", 1), 12: ("Magnezyum", "Sert, gri katı", "Soğuk suyla çok yavaş tepkime verir", 2), 17: ("Klor", "Sarı yeşil gaz, keskin kokulu", "Pek çok maddeyle tepkimeye girer", 1), 18: ("Argon", "Renksiz, kokusuz gaz", "Tepkimeye girmez", 0),
     19: ("Potasyum", "Yumuşak, parlak katı", "Suyla çok hızlı tepkimeye girer", 1), 20: ("Kalsiyum", "Sert, gri katı", "Soğuk suyla yavaş tepkime verir", 2), 35: ("Brom", "Kızıl kahve sıvı, keskin kokulu", "Pek çok maddeyle tepkimeye girer", 1), 36: ("Kripton", "Renksiz, kokusuz gaz", "Olağan koşullarda tepkimeye girmez", 0)}
def kartlar(nolar, en=5):
    h = '<div style="display:grid;grid-template-columns:repeat(%d,1fr);border:.3mm dashed #777;border-width:.3mm 0 0 .3mm">' % en
    for n in nolar:
        a, g, t, b = K[n]
        h += f'<div style="border:.3mm dashed #777;border-width:0 .3mm .3mm 0;padding:2mm 2.2mm;min-height:72mm;font-size:9.4pt;line-height:1.25;display:flex;flex-direction:column;justify-content:space-between"><div style="display:flex;justify-content:space-between;align-items:baseline;border-bottom:.5mm solid #0b5e44"><b style="font:800 18pt Barlow;color:#0b5e44">{n}</b><b>{a}</b></div><div>{g}</div><div>{t}</div><div>1 atomu <b>{b if b else "hiç"}</b> hidrojen atomu{"yla birleşir" if b else " bağlamaz"}</div></div>'
    return h + '</div>'
E = dict(
 kod="F.8.4.1.1", sinif=8, tur="Yapılandırma (konu sırasında)", baslik="Koleksiyoncunun Devrilen Dolabı", bicim="Grup çalışması (3–4 kişi)", sure="35 dakika",
 kazanim="Periyodik sistemde, grup ve periyotların nasıl oluşturulduğunu açıklar.",
 amac="Element kartlarını dizerek periyodik sistemdeki grup ve periyotların nasıl oluştuğunu kendimiz bulmak.",
 istem={"F.8.4.1.1_E2_G1": "A hobby collector's study at home, side view. A tall wooden display cabinet with many small square glass-fronted compartments leans open; most compartments are empty. On the floor in front of it lie about ten small sealed glass display jars and tubes in a jumble: some hold shiny silvery soft metal lumps under clear oil, some hold hard grey metal pieces, one sealed ampoule holds a reddish-brown liquid, one holds pale yellow-green gas, some look completely clear and empty. A puzzled middle-aged man with glasses kneels beside them, holding two jars, one in each hand, comparing them. A tabby cat sits on top of the cabinet." + SON},
 sayfalar=[[
  dict(t="uyaran", gorsel="F.8.4.1.1_E2_G1", metin="<p>Bazı insanlar pul değil, element toplar. Cenk Bey de kapalı cam kaplardaki elementlerini camlı bir dolapta saklıyor. Kedisi dolabı devirince kaplar yere saçılmış. Dolapta hangi kabın nerede durduğunu bilmiyor. Elinde yalnız her kabın bilgi kartı var.</p><p>Dolabı yeniden düzenlemesine yardım edeceksiniz.</p>"),
  dict(t="yonerge", m=["3. sayfadaki 10 kartı çizgilerden kesiniz. Alttaki iki <b>gizli kartı</b> kesmeden katlayınız, 5. göreve kadar açmayınız.", "Kartların sol üstündeki sayı, elementin atom numarasıdır."]),
  dict(t="gorev", no=1, tur="Aileleri bul", k="Kartları özelliklerine göre dört aileye ayırınız. Her ailenin ortak özelliğini yazınız.",
       tablo=dict(yuk=11, gen=["20mm", "52mm", ""], bas=["Aile", "Atom numaraları", "Ortak özellikleri"], satir=[
        [("o", "1"), ("o", "3, 11, 19"), ("o", "Yumuşak, parlak katı; suyla tepkimeye girer")],
        ["2", ("?", "4, 20"), ("?", "Sert, gri katı; 1 atomu 2 hidrojen atomuyla birleşir")],
        ["3", ("?", "9, 35"), ("?", "Renkli, keskin kokulu; pek çok maddeyle tepkimeye girer")],
        ["4", ("?", "10, 18, 36"), ("?", "Renksiz, kokusuz gaz; tepkimeye girmez")]])),
  dict(t="gorev", no=2, tur="Kartları diz", k="Kartları masada öyle diziniz ki hem atom numarası sırası bozulmasın hem de aynı aileden kartlar bir hizada dursun. Dizilişinizi, yalnız atom numaralarını yazarak buraya çiziniz.", kutu=70, kutu_gizle=1,
       cev="<table style='width:auto;font-size:10pt'><tr><td>3</td><td>4</td><td>9</td><td>10</td></tr><tr><td>11</td><td>boş</td><td>boş</td><td>18</td></tr><tr><td>19</td><td>20</td><td>35</td><td>36</td></tr></table>Satırlar ile sütunların yer değiştirdiği diziliş de iki koşulu sağlar; kabul edilir. Bu grup, 4. görevden önce kartları bir kez çevirip günümüz tablosuna benzetir."),
  ],[
  dict(t="gorev", no=3, tur="Boşluğu tahmin et", k="Dizilişinizde iki yer boş kaldı. Kartı elinizde olmayan bu elementlerin özelliklerini, komşu kartlara bakarak tahmin ediniz.",
       tablo=dict(yuk=13, gen=["40mm", "45mm", "", "38mm"], bas=["Boş yer", "Atom numarası hangi sayılar arasında?", "Görünüşü ve tepkimesi nasıl olabilir?", "Gizli kart ne diyor? (5. görevde)"], satir=[
        ["4 ile 20’nin arasındaki yer", ("?", "11 ile 18 arasında"), ("?", "Sert, gri katı; suyla yavaş tepkime verir ya da hiç vermez."), ("?", "12, magnezyum; uyuyor")],
        ["9 ile 35’in arasındaki yer", ("?", "11 ile 18 arasında, ötekinden büyük"), ("?", "Renkli, keskin kokulu; pek çok maddeyle tepkimeye girer."), ("?", "17, klor; uyuyor")]])),
  dict(t="gorev", no=4, tur="Kuralını yaz", k="Periyodik sistemde dikey sıralara <b>grup</b>, yatay sıralara <b>periyot</b> denir. Dizilişinize bakarak grupların ve periyotların nasıl oluştuğunu iki cümleyle yazınız.", satir=4,
       cev="Elementler artan atom numarasına göre soldan sağa dizilir; benzer özellikli bir element gelince yeni satıra geçilir, böylece periyotlar oluşur. Benzer kimyasal özellik gösteren elementler alt alta gelir, böylece gruplar oluşur."),
  dict(t="gorev", no=5, tur="Kuralını sına", k="Gizli kartları açıp 3. görevin son sütununu doldurunuz. Sonra koleksiyona yeni katılan iki elementin yerini kuralınızla bulunuz.",
       tablo=dict(yuk=14, gen=["70mm", "38mm", ""], bas=["Yeni element", "Hangi kartın altına gelir?", "Kuralımla gerekçem"], satir=[
        ["<b>Rubidyum, 37:</b> Yumuşak, parlak katı. Suyla çok hızlı tepkimeye girer.", ("?", "19 (potasyum)"), ("?", "Atom numarası 36’dan büyük, yeni periyot başlar. Özellikleri 3, 11 ve 19’a benzer.")],
        ["<b>Ksenon, 54:</b> Renksiz, kokusuz gaz. Olağan koşullarda tepkimeye girmez.", ("?", "36 (kripton)"), ("?", "37 ile aynı periyottadır, atom numarası daha büyük olduğu için sağdadır. 10, 18 ve 36’ya benzer.")]])),
  dict(t="gorev", no=6, tur="Hatayı düzelt", k="Cenk Bey’in yeğeni “Argon atomu potasyum atomundan ağırdır. O hâlde argon (18) potasyumdan (19) sonra gelmeli.” diyor. Bu yer değişikliği yapılırsa dizilişte nelerin bozulacağını yazınız.", satir=4,
       cev="Argon, suyla tepkimeye giren yumuşak katıların (3, 11) altına; potasyum, tepkimeye girmeyen gazların (10) altına gelirdi. Benzer özellikliler aynı grupta kalmazdı. Günümüz tablosunda sıralama kütleye değil, atom numarasına göredir."),
  dict(t="gorev", no=7, tur="Çıkış sorusu", k="1869’da Mendeleyev de tablosunda boş yerler bırakmıştı. Boş yer bırakmanın neden işe yaradığını kendi dizilişinizden örnekle açıklayınız.", satir=3,
       cev="Benzer özelliklileri aynı hizada tutmak için boş yer gerekir. Boş yerin komşularına bakarak bilinmeyen elementin özellikleri tahmin edilebilir; biz magnezyum ve klorun özelliklerini kartı görmeden tahmin ettik."),
 ],[
  dict(t="uyaran", metin="<b>Kesim sayfası.</b> Yalnız 10 kartı kesiniz. Gizli kartları kesik çizgiden arkaya katlayınız."),
  dict(t="uyaran", metin=kartlar([19, 10, 4, 35, 3, 18, 9, 20, 36, 11])),
  dict(t="uyaran", metin='<div style="border-top:.6mm dashed #c01f1f;color:#c01f1f;text-align:center;font-weight:700;margin:7mm 0 5mm">Buradan arkaya katlayınız · Gizli kartlar 5. görevde açılır</div>' + kartlar([17, 12], 2)),
 ]],
 ogretmen=[
  ("Hazırlık", "Grup başına bir kesim sayfası ve makas yeter. 3. sayfa tek yüze basılmalıdır. Kartlar bilerek karışık sıradadır."),
  ("Uygulama", ["5 dk: Metin okunur, kartlar kesilir.", "12 dk: 1 ve 2. görev; önce herkes bir öneri söyler, sonra grup uzlaşır.", "10 dk: 3 ve 4. görev.", "8 dk: 5–7. görev."]),
  ("Dikkat", "Kural öğrenciye baştan verilmez. Grup takılırsa yalnız şunu sorunuz: “3, 4, 9, 10 yan yanaysa 11’i nereye koyarsan 3’e benzediği görülür?”"),
  ("Tablonun tamamı", "Bu 12 kart örnektir. 4 ile 9 ve 20 ile 35 arasında başka elementler ve gruplar vardır; etkinlik sonunda gerçek periyodik sistemde kartların yerini gösteriniz. Dört aile sırasıyla 1, 2, 17 ve 18. gruptur."),
  ("Olası yanılgılar ve sorulacak soru", ["“Aynı satırdakiler birbirine benzer.” Sorunuz: 9 ile 10’un özelliklerini karşılaştırır mısın?", "“Aynı gruptakiler atom numarası ardışık olanlardır.” Sorunuz: 3’ün altına neden 4 gelmedi?", "“Tablo elementlerin ağırlığına göre dizilmiştir.” Sorunuz: Argon ile potasyum yer değişse ne olurdu?"]),
  ("Kabul edilen farklı yanıtlar", "3. görevde atom numarası için 11–18 arasındaki her aralık kabul edilir; kesin sayı beklenmez."),
  ("İsteğe bağlı puanlama", "Örüntüyü bulma, kuralı yazma ve sınama için 1–3 puan; toplam 9 puan."),
  ("Destek", "Dört aileyi dört renk kalemle işaretletip yalnız sıralamayı isteyiniz."),
  ("Zenginleştirme", "Aynı sütundaki atom numaralarının farklarını bulsunlar (3–11–19: 8 ve 8; 9–17–35: 8 ve 18). Farkın neden değiştiğini gerçek tabloda arasınlar."),
  ("Güvenlik", "Gerçek element örneği kullanılmaz; kart yeter. Flor, klor ve brom zehirlidir. Makas oturarak kullanılır."),
  ("Dayanak", "Program F.8.4.1.1. Atom numaraları ve özellikler gerçektir, Cenk Bey ve dolabı kurgudur. Mendeleyev ilk tablosunu 1869’da yayımlamıştır."),
 ])
