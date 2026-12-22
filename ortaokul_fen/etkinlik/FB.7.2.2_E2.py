def dron(x, y, ad, v, m):
    k = 1.0 if m == 2 else 1.35
    o = f'<g transform="translate({x},{y}) scale({k})"><path d="M-20-9h40M-14-9v7M14-9v7" stroke="#444" stroke-width="2.5"/><ellipse cx="-14" cy="-10" rx="11" ry="2.4" fill="#8bb"/><ellipse cx="14" cy="-10" rx="11" ry="2.4" fill="#8bb"/><rect x="-14" y="-4" width="28" height="9" rx="4" fill="#0b5e44"/><rect x="-8" y="6" width="16" height="11" fill="#d9a35b" stroke="#8a6230"/></g>'
    o += f'<text x="{x}" y="{y-20*k:.0f}" font-size="14" font-weight="700" text-anchor="middle">{ad}</text>'
    if v: o += f'<path d="M{x+26*k:.0f} {y}h{v*5}m-7-4l8 4-8 4" fill="none" stroke="#c01f1f" stroke-width="2.4"/><text x="{x+26*k+v*2.5:.0f}" y="{y+16}" font-size="11.5" fill="#c01f1f" text-anchor="middle">{v} m/s</text>'
    else: o += f'<text x="{x+26*k:.0f}" y="{y+5}" font-size="11.5" fill="#c01f1f">havada duruyor</text>'
    return o + f'<text x="{x}" y="{y+17*k+14:.0f}" font-size="11.5" text-anchor="middle">{m} kg</text>'
SEMA = '<svg viewBox="0 0 700 235" width="172mm"><g stroke="#bbb" stroke-dasharray="5 4"><path d="M50 60H690M50 135H690"/></g><path d="M50 210H690" stroke="#7a5a30" stroke-width="4"/><g font-size="12" text-anchor="end"><text x="44" y="64">20 m</text><text x="44" y="139">10 m</text><text x="44" y="214">Yer</text></g>' + dron(100,135,"K",5,2)+dron(220,60,"L",5,2)+dron(335,135,"M",10,2)+dron(475,135,"N",5,4)+dron(580,60,"P",0,2) + "</svg>"
E = dict(
 kod="FB.7.2.2", sinif=7, tur="Yapılandırma (konu sırasında)", baslik="Kurye Dronlarının Enerjisi", bicim="Grup çalışması (3–4 kişi)", sure="30 dakika",
 kazanim="Enerji çeşitlerinden kinetik ve potansiyel enerjiyi karşılaştırabilme",
 amac="Kinetik ve potansiyel enerjinin hangi özelliklere bağlı olduğunu verilerden kendimiz bulmak, iki enerjiyi karşılaştırmak.",
 sayfalar=[[
  dict(t="uyaran", gorsel="FB.7.2.2_E2_G1", en=62, metin="<p>Bir sahil kasabasında ilaç ve küçük paketler dronlarla taşınıyor. Operatör Defne, aynı anda havada olan beş dronun kütlesini, yerden yüksekliğini ve süratini ekrandan izliyor. Bilgisayar her dronun kinetik enerjisini ve yere göre çekim potansiyel enerjisini hesaplıyor.</p><p>Defne, bu enerjilerin neye göre değiştiğini merak ediyor.</p>"),
  dict(t="gorev", no=1, tur="Şemayı ve verileri incele", k="Şema ile tablo aynı beş drona aittir. Tablodaki boş yerleri şemaya bakarak tamamlayınız.", ciz=SEMA,
       tablo=dict(yuk=8.2, bas=["Dron", "Kütle (kg)", "Yükseklik (m)", "Sürat (m/s)", "Kinetik enerji (J)", "Potansiyel enerji (J)"], satir=[
        ["K", "2", "10", "5", "25", "200"], ["L", "2", ("?", "20"), "5", "25", "400"], ["M", "2", "10", ("?", "10"), "100", "200"], ["N", ("?", "4"), "10", "5", "50", "400"], ["P", "2", "20", ("?", "0"), "0", "400"]])),
  dict(t="gorev", no=2, tur="Tek farkı bul", k="Her satırdaki iki dronun yalnız bir özelliği farklıdır. İlk satırı örnek alarak tabloyu doldurunuz.",
       tablo=dict(yuk=11, bas=["Karşılaştırma", "Farklı olan özellik", "Kinetik enerji", "Potansiyel enerji"], satir=[
        [("o", "K’den L’ye"), ("o", "Yükseklik arttı"), ("o", "Değişmedi"), ("o", "Arttı")],
        ["K’den M’ye", ("?", "Sürat arttı"), ("?", "Arttı"), ("?", "Değişmedi")],
        ["K’den N’ye", ("?", "Kütle arttı"), ("?", "Arttı"), ("?", "Arttı")],
        ["L’den P’ye", ("?", "Sürat azaldı, sıfır oldu"), ("?", "Azaldı, sıfır oldu"), ("?", "Değişmedi")]])),
  ],[
  dict(t="gorev", no=3, tur="Kuralını yaz", k="Tablodan çıkardığınız kuralı iki cümleyle yazınız: Kinetik enerji nelere bağlıdır? Potansiyel enerji nelere bağlıdır?", satir=4,
       cev="Bir cismin kinetik enerjisi kütlesine ve süratine bağlıdır; kütle ya da sürat arttıkça artar. Çekim potansiyel enerjisi ağırlığına (kütlesine) ve yüksekliğine bağlıdır; kütle ya da yükseklik arttıkça artar."),
  dict(t="gorev", no=4, tur="Karşılaştır", k="Özellikleri uygun bölmeye yerleştiriniz, sonra her bölmeye kendiniz birer özellik ekleyiniz. <br><span style='font-weight:400'>Kütle arttıkça artar · Sürate bağlıdır · Yüksekliğe bağlıdır · Birimi joule’dür · Hareketsiz cisimde sıfırdır</span>",
       tablo=dict(yuk=30, gen=["33%","34%","33%"], bas=["Yalnız kinetik enerji", "İkisinde de ortak", "Yalnız çekim potansiyel enerjisi"], satir=[[("?", "Sürate bağlıdır.<br>Hareketsiz cisimde sıfırdır.<br>Ek örnek: Hareketli cisimlerde bulunur."), ("?", "Kütle arttıkça artar.<br>Birimi joule’dür.<br>Ek örnek: Başka enerjiye dönüşebilir."), ("?", "Yüksekliğe bağlıdır.<br>Ek örnek: Hareketsiz cisimde de bulunabilir.")]])),
  dict(t="gorev", no=5, tur="Kuralını sına", k="Filoya iki yeni dron katıldı. Hesap yapmadan, yalnız kuralınızı kullanarak “büyük”, “küçük” ya da “eşit” yazınız.",
       tablo=dict(yuk=11, gen=["52mm","","",""], bas=["Yeni dron", "Karşılaştır", "Kinetik enerjisi", "Potansiyel enerjisi"], satir=[
        ["<b>R:</b> 4 kg, 20 m yükseklikte, 5 m/s", "N’ye göre", ("?", "Eşit"), ("?", "Büyük")],
        ["<b>S:</b> 2 kg, pistte (yerde) 5 m/s ile ilerliyor", "K’ye göre", ("?", "Eşit"), ("?", "Küçük (yere göre sıfır)")]])),
  dict(t="gorev", no=6, tur="Hatayı düzelt", k="Stajyer Ege, P dronu için “Havada duruyor, hareket etmiyor. Demek ki enerjisi yok.” diyor. Ege’nin yanıldığı noktayı tablodan bir sayı kullanarak açıklayınız.", satir=4,
       cev="P dronunun yalnız kinetik enerjisi sıfırdır. Yerden 20 m yüksekte olduğu için 400 J çekim potansiyel enerjisi vardır. Hareketsiz olmak, enerjinin hiç olmadığı anlamına gelmez."),
  dict(t="gorev", no=7, tur="Çıkış sorusu", k="Defne, K dronunun iki enerjisini de artırmak istiyor. Tek bir değişiklik önerip gerekçesini yazınız.", satir=3,
       cev="Drona daha ağır bir paket yüklemek. Kütle iki enerjiyi de etkileyen tek ortak özelliktir (K’den N’ye geçişte ikisi de artmıştır)."),
 ]],
 ogretmen=[
  ("Süreç bileşenleri", "Karşılaştırma: niteliklerini belirleme (1, 2 ve 3. görev), benzerlikleri ve farklılıkları listeleme (4. görev), yeni durumda kullanma (5–7. görev)."),
  ("Uygulama", ["5 dk: Metin ve 1. görev bireysel yapılır.", "10 dk: 2 ve 3. görevde önce herkes kendi cümlesini yazar, sonra grup ortak cümlede uzlaşır.", "10 dk: 4 ve 5. görev grupça yapılır.", "5 dk: 6 ve 7. görev bireysel çıkış yanıtı olarak alınır."]),
  ("Dikkat", "Kural ve bağıntı öğrenciye baştan verilmez, 3. görevde kendileri yazar. Program bu düzeyde enerji hesabı istemediği için sayılar hazır verilmiştir."),
  ("Kabul edilen farklı yanıtlar", ["3. görev: “Kütle” yerine “ağırlık” denebilir (potansiyel enerji için).", "7. görev: “Paketi büyütmek” yanıtı, kütlenin arttığı belirtilirse kabul edilir. “Hem hızlansın hem yükselsin” iki değişiklik olduğu için kabul edilmez."]),
  ("Olası yanılgılar ve sorulacak soru", ["“Duran cismin enerjisi yoktur.” Sorunuz: P dronunun motorları dursa ne olur?", "“Yüksekteki dronun kinetik enerjisi de büyüktür.” Sorunuz: K ile L’nin kinetik enerjisi neden aynı?", "“Kütle yalnız kinetik enerjiyi etkiler.” Sorunuz: K ile N’nin potansiyel enerjilerini karşılaştırır mısın?"]),
  ("İsteğe bağlı puanlama", "Örüntüyü bulma, kuralı yazma ve sınama için 1–3 puan; toplam 9 puan."),
  ("Destek", "2. görevde karşılaştırılan iki satırı renkli kalemle işaretletip yalnız farklı sayıyı daire içine aldırınız."),
  ("Zenginleştirme", "K ile M’yi karşılaştırsınlar: Sürat iki katına çıkınca kinetik enerji de iki katına mı çıktı? (25 J’den 100 J’ye, dört katına.)"),
  ("Dayanak", "Program FB.7.2.2. Dron verileri kurgudur; enerjiler yer seviyesi ve 10 N/kg çekim alınarak hesaplanmıştır."),
 ])
