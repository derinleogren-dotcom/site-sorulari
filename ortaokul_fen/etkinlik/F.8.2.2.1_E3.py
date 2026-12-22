def tavuk(x, y, no, kod, gor):
    """gor: (gül mü, paçalı mı, beyaz bacak mı)"""
    g, p, b = gor; r = "#f6f1e6" if b else "#f2b300"
    o = f'<g transform="translate({x},{y})"><rect width="224" height="149" rx="7" fill="#fff" stroke="#b9d9cd" stroke-width="1.5"/><circle cx="20" cy="20" r="13" fill="#0b5e44"/><text x="20" y="25.5" font-size="16" font-weight="700" fill="#fff" text-anchor="middle">{no}</text>'
    for l in (98, 120):
        o += f'<path d="M{l} 88v26M{l} 114l-9 6M{l} 114l2 8M{l} 114l11 5" fill="none" stroke="#444" stroke-width="7" stroke-linecap="round"/><path d="M{l} 88v26M{l} 114l-9 6M{l} 114l2 8M{l} 114l11 5" fill="none" stroke="{r}" stroke-width="4.4" stroke-linecap="round"/>'
        if p: o += "".join(f'<path d="M{l+3} {92+k*6}q9 2 13 9q-9 1-13-4zM{l-3} {92+k*6}q-6 3-8 9q6 0 8-4z" fill="#a8642f" stroke="#5d3413" stroke-width="1"/>' for k in range(3))
    o += '<path d="M62 62Q38 48 40 22Q58 26 74 44Q100 62 122 40Q126 20 142 20Q160 20 160 38Q158 56 154 70Q146 96 108 96Q72 94 62 62Z" fill="#a8642f" stroke="#5d3413" stroke-width="2"/><path d="M84 66q22 18 44-2q-4 24-24 22q-16-2-20-20z" fill="#8a4d20"/><path d="M159 34l14 6-14 5z" fill="#e6a020" stroke="#7a5200"/><circle cx="149" cy="35" r="2.8" fill="#222"/><path d="M156 46q8 6 3 13q-8-2-7-11z" fill="#d42a2a"/>'
    o += ('<path d="M128 22q-6-1-12-6q8-1 10-3q3-6 9-5q4-4 9-1q6-1 8 4q6 3 3 9q-12-4-27 2z" fill="#d42a2a" stroke="#8d1414" stroke-width="1.3"/><g fill="#8d1414"><circle cx="131" cy="15" r="1.5"/><circle cx="138" cy="12" r="1.5"/><circle cx="145" cy="12" r="1.5"/><circle cx="150" cy="16" r="1.5"/></g>' if g else '<path d="M126 28L122 10L132 17L135 2L142 14L150 2L152 15L161 9L157 28Q142 14 126 28Z" fill="#d42a2a" stroke="#8d1414" stroke-width="1.3"/>')
    return o + f'<text x="112" y="142" font-size="14.5" font-weight="700" text-anchor="middle">{kod}</text></g>'
T = [("GG pp Bb",(1,0,1)),("gg Pp BB",(0,1,1)),("Gg PP bb",(1,1,0)),("gg pp bb",(0,0,0)),("Gg Pp Bb",(1,1,1)),("GG PP bb",(1,1,0)),("gg PP Bb",(0,1,1)),("Gg pp BB",(1,0,1)),("gg Pp bb",(1,1,0))]
KUMES = '<svg viewBox="0 0 700 468" width="176mm">' + "".join(tavuk(4+i%3*234, 4+i//3*155, i+1, *t) for i, t in enumerate(T)) + '</svg>'
E = dict(
 kod="F.8.2.2.1", sinif=8, tur="Pekiştirme (konu bitince)", baslik="Kümesin Kilidi Kaçla Açılır?", bicim="İkili çalışma · Oyun", sure="15 dakika",
 kazanim="Kalıtım ile ilgili kavramları tanımlar.",
 amac="Kalıtım kavramlarını bir kümesin künyelerinde kullanmak ve kendi cümlemizle tanımlamak.",
 sayfalar=[[
  dict(t="uyaran", gorsel="F.8.2.2.1_E3_G1", en=56, metin="<p>Tavuk yetiştiricisi Hatice Hanım, kümesinin kapısına dört haneli bir kilit takmış. Şifreyi unutmamak için ipuçlarını dokuz tavuğunun künyesine saklamış.</p><p><b>İbik:</b> G gül ibik, g balta ibik<br><b>Paça:</b> P paçalı, p paçasız<br><b>Bacak rengi:</b> B beyaz, b sarı<br>Büyük harfli genler baskındır.</p>"),
  dict(t="uyaran", metin=f'<div class="cz">{KUMES}</div>'),
  dict(t="gorev", no=1, tur="Şifreyi çöz", k="Her ipucu yalnız bir tavuğu gösterir. Tavuğun numarasını ve onu nasıl bulduğunuzu yazınız. <span style='font-weight:400'>(Rakamların toplamı 28 ise kilit açılır.)</span>",
       tablo=dict(yuk=11, gen=["72mm","20mm",""], bas=["İpucu", "Tavuk no", "Nasıl bulduk?"], satir=[
        ["<b>1.</b> Üç karakter bakımından da melez döl", ("?","5"), ("?","Bütün gen çiftleri farklı iki genden oluşuyor: Gg Pp Bb")],
        ["<b>2.</b> Yalnız ibik bakımından melez döl, bacak renginde baskın özellik gösteriyor", ("?","8"), ("?","Gg melez, pp ve BB saf döl; bacağı beyaz (3’ün bacağı sarı)")],
        ["<b>3.</b> Üç karakter bakımından da saf döl, yalnız birinde çekinik özellik gösteriyor", ("?","6"), ("?","GG PP bb; çekinik özellik yalnız sarı bacak (4’te üçü de çekinik)")],
        ["<b>4.</b> Künyesindeki genotip, fenotipine uymuyor", ("?","9"), ("?","gg yazıyor ama tavuk gül ibikli; gg olsaydı balta ibikli olurdu")]])),
  ],[
  dict(t="gorev", no=2, tur="Kümesin sözlüğünü yaz", k="Kavramları kendi cümlenizle tanımlayınız. Her birine kümesten bir örnek veriniz.",
       tablo=dict(yuk=18, gen=["32mm","",  "56mm"], bas=["Kavram", "Benim tanımım", "Kümesten örnek"], satir=[
        ["<b>Gen</b>", ("o","DNA’nın, canlının bir özelliğiyle ilgili bilgi taşıyan bölümü"), ("o","İbik şeklini belirleyen G ya da g")],
        ["<b>Genotip</b>", ("?","Bir canlının taşıdığı genlerin tamamı; gen yapısı"), ("?","1 numaranın bacak rengi için Bb olması")],
        ["<b>Fenotip</b>", ("?","Canlının dışarıdan gözlenebilen özelliği; genotip ve çevrenin etkisiyle oluşur"), ("?","2 numaranın balta ibikli olması")],
        ["<b>Baskın gen</b>", ("?","Çekinik genin yanında da etkisini gösteren gen"), ("?","P geni: Pp olan 2 numara paçalıdır.")],
        ["<b>Çekinik gen</b>", ("?","Etkisini yalnız iki tanesi bir aradayken gösteren gen"), ("?","b geni: bb olan 3 numara sarı bacaklıdır.")],
        ["<b>Saf döl</b>", ("?","Bir karakter için aynı iki geni taşıyan birey"), ("?","4 numara: gg pp bb")],
        ["<b>Melez döl</b>", ("?","Bir karakter için farklı iki geni taşıyan birey"), ("?","7 numara bacak rengi bakımından: Bb")]])),
  dict(t="gorev", no=3, tur="Yanlışı düzelt", k="Komşular kümesi gezerken üç cümle kuruyor, üçü de yanlış. Her cümleyi çürüten bir tavuk gösteriniz ve cümlenin doğrusunu yazınız.",
       tablo=dict(yuk=23, gen=["52mm","42mm",""], bas=["Komşunun sözü", "Çürüten tavuk", "Doğrusu"], satir=[
        ["“Gül ibikli tavukların hepsi saf döldür.”", ("?","3, 5 ya da 8 numara (Gg)"), ("?","Gül ibikli tavuk saf döl (GG) de melez döl (Gg) de olabilir.")],
        ["“Paçalı bir tavukta paçasızlık geni bulunamaz.”", ("?","2 ya da 5 numara (Pp)"), ("?","Paçalı tavuk çekinik p genini taşıyabilir; P baskın olduğu için p’nin etkisi görünmez.")],
        ["“Bir tavuk ya tümüyle saf döldür ya da tümüyle melez döldür.”", ("?","1, 2, 3, 7 ya da 8 numara"), ("?","Saf ya da melez olmak karaktere göre söylenir. Bir tavuk ibikte saf döl, bacak renginde melez döl olabilir (1 numara).")]])),
 ]],
 ogretmen=[
  ("Uygulama", ["6 dk: Şifre oyunu. İkililer yarışabilir; şifreyi bulan, 4. ipucunun gerekçesini anlatır.", "5 dk: Sözlük. Kavramlar ikilide paylaşılır, tanımlar birbirine okunur.", "4 dk: Yanlış cümleler."]),
  ("Şifre", "<b>5869</b> (5 + 8 + 6 + 9 = 28). 9 numaranın künyesi bilerek yanlıştır; gül ibikli olduğu için Gg ya da GG olmalıdır."),
  ("Kabul edilen farklı yanıtlar", ["2. görevde kavramı doğru gösteren her tavuk kabul edilir. 9 numara ibik için örnek verilmez, künyesi hatalıdır.", "“Genotip” için “canlının gen yapısı” yeterlidir."]),
  ("Olası yanılgılar ve sorulacak soru", ["“Baskın özellik, en çok görülen özelliktir.” Sorunuz: Köy tavuklarının çoğu balta ibikliyse bu, balta ibiği baskın yapar mı?", "“Fenotipe bakınca genotip her zaman anlaşılır.” Sorunuz: 1 ile 3’ün ibiği aynı, genleri de aynı mı?", "“Çekinik gen zayıf ya da kötü gendir.” Sorunuz: Sarı bacak tavuğa bir zarar veriyor mu?"]),
  ("Puanlama", "Doğru tavuk 4, tanım 6, düzeltilen cümle 3 puan; toplam 13 puan."),
  ("Destek", "Her tavuğun gen çiftlerini iki renkle işaretletiniz: aynı iki harf yeşil, farklı iki harf turuncu."),
  ("Zenginleştirme", "İkililer aynı kümesten yeni bir ipucu yazıp başka bir ikiliye sorsun. İpucu yalnız bir tavuğu göstermelidir."),
  ("Dayanak", "Program F.8.2.2.1. Tavukta gül ibik balta ibiğe, beyaz deri ve bacak rengi sarıya, paçalılık paçasızlığa baskındır. Gerçekte bacak rengi ile paçada başka genler de etkilidir, burada her karakter tek gen çiftiyle sadeleştirilmiştir. Yetiştirici ve künyeler kurgudur."),
 ],
 istem={"F.8.2.2.1_E3_G1": "Wide 16:9 scene of a village backyard chicken coop. On the left, a smiling middle-aged Turkish woman in a headscarf and apron stands beside the closed wooden coop door, holding a round combination padlock on the door latch with her right hand. On the right, exactly three brown hens stand on the straw: the first has a flat, wide, bumpy rose comb; the second has a tall upright single comb with pointed teeth; the third has a single comb and feathered legs and feet. Correct hen anatomy, two legs each. Clean flat vector-style educational illustration, soft natural colors, crisp outlines. No text, no letters, no numbers, no watermark. Do NOT draw any empty box, frame or blank band; the picture fills the whole width."},
)
