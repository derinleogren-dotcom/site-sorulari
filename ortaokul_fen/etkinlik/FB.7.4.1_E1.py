USTTEN = '''<svg viewBox="0 0 520 120" width="150mm"><rect x="30" y="20" width="8" height="80" fill="#fff" stroke="#444"/><path d="M48 45v30m-6-8l6 9 6-9" fill="none" stroke="#e8761c" stroke-width="4"/><text x="34" y="116" font-size="12" text-anchor="middle">Ok kartı</text>
<circle cx="230" cy="60" r="42" fill="#d6ecf8" stroke="#3b7ea6" stroke-width="2"/><text x="230" y="116" font-size="12" text-anchor="middle">Su dolu bardak</text>
<path d="M452 60q18-20 36 0q-18 20-36 0z" fill="#fff" stroke="#444" stroke-width="2"/><circle cx="463" cy="60" r="6" fill="#444"/><text x="470" y="116" font-size="12" text-anchor="middle">Göz</text>
<circle cx="60" cy="40" r="3.5" fill="#c01f1f"/><text x="68" y="36" font-size="12" fill="#c01f1f">Başlangıç noktası</text></svg>'''
E = dict(
 kod="FB.7.4.1", sinif=7, tur="Keşif (konudan önce)", baslik="Ok Neden Ters Döndü?", bicim="İkili çalışma", sure="10 dakika",
 kazanim="Ortam değiştiren ışığın izlediği yolu gözlemleyerek kırılma olayına yönelik bilimsel çıkarım yapabilme",
 amac="Su dolu bir bardağın arkasındaki şekillerin görünüşünü gözlemlemek, nedeniyle ilgili bir tahmin ortaya koymak.",
 sayfalar=[[
  dict(t="uyaran", gorsel="FB.7.4.1_E1_G1", en=96, metin="<p>Zeynep, lokantada yemeğini beklerken masadaki kartın üzerinde sağı gösteren bir ok görür. Garson, kartın önündeki boş bardağı suyla doldurunca Zeynep aynı karta yeniden bakar. Karta kimse dokunmamıştır ama ok artık sola dönüktür.</p>"),
  dict(t="gorev", no=1, tur="Gözlem", k="İki resmi karşılaştırınız. Değişen ve değişmeyen birer özellik yazınız.", satir=2,
       cev="Değişen: Bardağın içinde su var ve ok ters yöne bakıyor. Değişmeyen: Kart, okun kartın üstündeki yönü, bardağın ve kartın yeri."),
  dict(t="gorev", no=2, tur="Tahmin et, sonra dene", k="Bir kâğıda ok çizip su dolu düz bir bardağın arkasına tutacaksınız. Önce ilk iki sütunu doldurunuz, sonra deneyip gördüğünüzü yazınız.",
       tablo=dict(yuk=10.5, gen=["36mm", "30mm", "42mm", "40mm", ""], bas=["Durum", "Tahminim", "Gerekçem", "Denedim, gördüğüm", "Konu sonunda: Düzeltmem"], satir=[
        ["Ok kâğıdı bardaktan bir karış geride", ("?", "Öğrenciye göre değişir"), ("?", "Öğrenciye göre değişir"), ("?", "Ok ters yöne bakar."), ("?", "Konu bitince")],
        ["Ok kâğıdı bardağa yapışık", ("?", ""), ("?", ""), ("?", "Ok ters dönmez, daha geniş görünür."), ("?", "")],
        ["Bardak yarıya kadar dolu, ok bir karış geride", ("?", ""), ("?", ""), ("?", "Suyun arkasında ters, suyun üstünde kalan boş kısımda düz."), ("?", "")],
        ["Ok yukarıyı gösteriyor, bir karış geride", ("?", ""), ("?", ""), ("?", "Ok yine yukarıyı gösterir."), ("?", "")]])),
  dict(t="gorev", no=3, tur="Düşünceni çiz", k="Düzeneğe yukarıdan bakıldığını düşününüz. Kırmızı noktadan çıkan ışığın göze ulaşırken izlediği yolu tahmin ederek çiziniz.", ciz=USTTEN,
       cev="Bu aşamada her gerekçeli çizim kabul edilir. Konu sonunda beklenen: Işık havada düz gider; bardağa girerken ve bardaktan çıkarken doğrultu değiştirir. Işınlar bardağın arkasında kesiştiği için sağ ile sol yer değiştirir."),
  dict(t="gorev", no=4, tur="Bağ kur", k="Su ya da camın arkasındaki bir şeyi olduğundan farklı gördüğünüz bir anı yazınız.", satir=2,
       cev="Örnek: Su dolu kaptaki kaşığın kırık görünmesi, akvaryumdaki balığın köşeden iki tane görünmesi, havuzun sığ görünmesi."),
 ]],
 ogretmen=[
  ("Dersteki yeri", "Işığın kırılması konusuna girmeden hemen önce yapılır, puanlanmaz. Öğrencinin kâğıdında “kırılma” sözcüğü bilerek geçmez; tahminler görülmeden siz de kullanmayınız."),
  ("Hazırlık", ["Her ikiliye düz kenarlı, silindir biçimli saydam bir bardak, su ve ok çizilmiş bir kâğıt.", "Kenarı desenli ya da çok kalın bardak görüntüyü bozar; önceden deneyiniz.", "Dökülen su hemen silinir. Cam yerine saydam plastik bardak kullanılabilir."]),
  ("Beklenen açıklama", "Işık havadan suya ve sudan havaya eğik geçerken doğrultusunu değiştirir. Su dolu yuvarlak bardakta sağdan ve soldan gelen ışınlar bardağı geçtikten sonra çaprazlaşır; bu yüzden uzaktaki ok ters görünür. Bardak yalnız sağa sola doğru yuvarlak olduğu için yukarı ok ters dönmez."),
  ("Olası yanılgılar ve sorulacak soru", ["“Su ayna gibi yansıtıyor.” Sorunuz: Kâğıdı bardağa yapıştırınca ok neden ters dönmedi?", "“Oku ters çeviren camdır.” Sorunuz: Bardak boşken cam yine vardı, ok neden dönmedi?", "“Işık suda durur ya da kaybolur.” Sorunuz: Işık suyu geçmeseydi arkadaki oku görebilir miydik?"]),
  ("Geri dönüş", "Işığın havadan suya ve sudan havaya geçişi işlendikten sonra 2. görevin son sütunu doldurulur, 3. görevdeki çizim farklı renk kalemle düzeltilir."),
  ("Destek", "Tahmin yazmakta zorlanan öğrenciye üç seçenek söyleyiniz: ok aynı kalır, ters döner, kaybolur. Gerekçesini sözlü alınız."),
  ("Zenginleştirme", "Kâğıdı bardaktan yavaş yavaş uzaklaştırıp okun hangi uzaklıkta ters döndüğünü cetvelle ölçsünler; geniş ve dar bardakla karşılaştırsınlar."),
  ("Dayanak", "Program FB.7.4.1. Bağlam kurgudur, gözlemler sınıfta denenerek görülebilir."),
 ])
