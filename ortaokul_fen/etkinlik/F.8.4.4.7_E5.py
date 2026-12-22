SON = " Clean flat vector-style educational illustration, soft natural colors, crisp outlines. No text, no letters, no numbers, no watermark. Do NOT draw any empty box, frame or blank band; the picture fills the whole width."
def koy(x, y, ad, ph): return f'<path d="M{x-13} {y+10}v-13l13-11 13 11v13z" fill="#f3d9b0" stroke="#7a5a30" stroke-width="1.5"/><text x="{x}" y="{y+25}" font-size="13" text-anchor="middle" font-weight="700">{ad} köyü</text><text x="{x}" y="{y+40}" font-size="12.5" font-weight="700" text-anchor="middle" fill="#1d4f91">Yağmur pH’ı: {ph}</text>'
HARITA = ('<svg viewBox="0 0 700 190" width="172mm"><rect x="2" y="2" width="696" height="186" rx="8" fill="#eef6e6" stroke="#9dbb86" stroke-width="2"/><path d="M0 150C160 120 260 176 400 150S600 120 698 146" fill="none" stroke="#9fd0ea" stroke-width="7"/>'
 '<g stroke="#7a3b2a" stroke-width="1.5"><path d="M268 96v-22l16 10v-10l16 10v-10l16 10v12z" fill="#d98a6b"/><path d="M302 80v-40h9v46z" fill="#b5654a"/></g><text x="292" y="114" font-size="13" text-anchor="middle" font-weight="700">Kiremit fabrikası</text>'
 + koy(90, 78, "Ceviz", "5,6") + koy(425, 78, "Kiraz", "4,3") + koy(590, 78, "Dut", "4,9") + koy(192, 24, "Elma", "5,5") +
 '<g transform="translate(664,36)" fill="none" stroke="#333" stroke-width="2"><path d="M0 22V-10m-5 8l5-9 5 9"/></g><text x="664" y="18" font-size="12.5" text-anchor="middle" font-weight="700">Kuzey</text></svg>')
def grafik(dolu):
    y = lambda v: 160 - v * 0.9
    s = '<svg viewBox="0 0 620 200" preserveAspectRatio="xMidYMid meet"%s><g stroke="#d9d9d9">' % (' width="150mm"' if dolu else '')
    for v in range(0, 161, 10): s += f'<path d="M60 {y(v):.0f}H600"/>'
    s += '</g><g font-size="12" text-anchor="end">' + "".join(f'<text x="54" y="{y(v)+4:.0f}">{v}</text>' for v in range(0, 161, 20)) + '</g><path d="M60 14V160H604" fill="none" stroke="#333" stroke-width="2"/>'
    veri = [("Bugün", 140), ("A", 140), ("B", 50), ("C", 21), ("D", 140)]
    for i, (ad, v) in enumerate(veri):
        x = 85 + i * 104
        if i == 0 or dolu: s += f'<rect x="{x}" y="{y(v):.0f}" width="54" height="{v*0.9:.0f}" fill="{"#8a8a8a" if i == 0 else "#c01f1f"}" opacity=".75"/>'
        s += f'<text x="{x+27}" y="177" font-size="13" font-weight="700" text-anchor="middle">{ad}</text>'
    return s + '<text x="330" y="195" font-size="12.5" text-anchor="middle">Öneri</text><text transform="translate(18,90) rotate(-90)" font-size="12.5" text-anchor="middle">Günlük toplam gaz (kg)</text></svg>'
V = ("?", "✓"); X = ("?", "✗")
E = dict(
 kod="F.8.4.4.7", sinif=8, tur="Karar etkinliği (konu sonu)", baslik="Kiraz Bahçelerini Kim Kurtaracak?", bicim="Grup çalışması (4 kişi)", sure="40 dakika",
 kazanim="Asit yağmurlarının önlenmesine yönelik çözüm önerileri sunar.",
 amac="Asit yağmurunun kaynağını kanıtlardan bulmak, çözüm önerilerini ölçütlerle sınamak ve kendi önerilerimizi sunmak.",
 istem={"F.8.4.4.7_E5_G1": "Wide 16:9 landscape of a green valley seen from the side, daytime. In the CENTER stands one small brick roof-tile factory with a single tall chimney; dark grey smoke leaves the chimney and drifts clearly to the RIGHT. LEFT side of the valley (no smoke above it): five healthy cherry trees with full green leaves and red cherries. RIGHT side of the valley, under the drifting smoke and grey clouds with light rain: five sick cherry trees with sparse yellow-brown spotted leaves, bare branch tips and leaves on the ground. No people." + SON},
 sayfalar=[[
  dict(t="uyaran", gorsel="F.8.4.4.7_E5_G1", en=76, metin="<p>Kirazıyla tanınan bir vadide, fırınlarını kömürle ısıtan bir kiremit fabrikası var. Son yıllarda bazı bahçelerde yapraklar beneklenip dökülüyor, ürün azalıyor. Komşu bahçelerde ise ağaçlar sağlıklı.</p><p>Siz valiliğin çevre kurulusunuz. Önce sorunun kaynağını bulacak, sonra dört öneriden birini seçeceksiniz.</p>"),
  dict(t="gorev", no=1, tur="Haritada iz sür", k="Köylerin yağmur ölçümlerini inceleyip haritaya vadide en sık esen rüzgârın yönünü okla çiziniz. Yağmuru en asidik olan köyü daire içine alınız.", ciz=HARITA,
       cev="Ok batıdan doğuya (soldan sağa) çizilir; Kiraz köyü daire içine alınır (pH 4,3). Fabrikanın doğusundaki Kiraz ve Dut’un yağmuru, batıdaki ve kuzeydeki köylerinkinden daha asidiktir. Bacadan çıkan gazları rüzgâr doğuya taşımaktadır."),
  dict(t="kart", k=4, m=[
   ("A · Bacayı yükseltmek", [("Nasıl", "Baca iki kat uzatılır. Gazlar daha yüksekten havaya karışır, yakındaki köylere daha az çöker."), ("Kükürt dioksit", "Günde 100 kg"), ("Azot oksitler", "Günde 40 kg"), ("Hazır olması", "2 ay"), ("Bedeli", "3 milyon lira")]),
   ("B · Baca gazını yıkamak", [("Nasıl", "Gaz bacadan çıkmadan önce kireç taşı karıştırılmış suyla yıkanır."), ("Kükürt dioksit", "Günde 10 kg"), ("Azot oksitler", "Günde 40 kg"), ("Hazır olması", "5 ay"), ("Bedeli", "8 milyon lira")]),
   ("C · Doğal gaza geçmek", [("Nasıl", "Vadiye boru hattı döşenir, fırınlar kömür yerine doğal gazla ısıtılır."), ("Kükürt dioksit", "Günde 1 kg"), ("Azot oksitler", "Günde 20 kg"), ("Hazır olması", "3 yıl"), ("Bedeli", "9 milyon lira")]),
   ("D · Toprağa kireç dökmek", [("Nasıl", "Ağaç diplerine dökülen kireç, toprağın asitliğini azaltır. İşlem her yıl yinelenir."), ("Kükürt dioksit", "Günde 100 kg"), ("Azot oksitler", "Günde 40 kg"), ("Hazır olması", "1 ay"), ("Bedeli", "1 milyon lira")])]),
  dict(t="gorev", no=2, tur="Grafiğe dök", k="Bugün fabrikadan günde 100 kg kükürt dioksit, 40 kg azot oksit çıkıyor. Her öneride çıkacak <u>toplam</u> gazı bulup sütununu çiziniz.", kutu=55, kutu_gizle=1, zemin=grafik(0),
       cev="<div style='display:flex;gap:6mm;align-items:center'><div>A: 140 kg<br>B: 50 kg<br>C: 21 kg<br>D: 140 kg</div>" + grafik(1).replace('150mm', '120mm').replace("<svg ", "<svg style='flex:none' ", 1) + "</div>"),
 ],[
  dict(t="gorev", no=3, tur="Ölçütlerle sına", k="Valilik üç ölçüt belirledi. Öneri ölçütü karşılıyorsa ✓, karşılamıyorsa ✗ koyunuz.",
       tablo=dict(yuk=7, gen=["", "22mm", "22mm", "22mm", "22mm"], bas=["Ölçüt", "A", "B", "C", "D"], satir=[
        ["Çıkan toplam gaz bugünkünün yarısından az olmalı.", X, V, V, X], ["Bir yıl içinde çalışmaya başlamalı.", V, V, X, V], ["Bedeli 10 milyon lirayı geçmemeli.", V, V, V, V]])),
  dict(t="gorev", no=4, tur="Valiye öneri sun", k="Üç ölçütü de karşılayan öneriyi seçip valiye sunacağınız notu tamamlayınız.",
       tablo=dict(yuk=12, gen=["44mm", ""], bas=["Notun bölümü", "Kurulumuzun yazdığı"], satir=[
        ["<b>Önerimiz</b>", ("?", "Baca gazı, kireç taşlı suyla yıkanmalıdır (B).")],
        ["<b>Kanıtımız</b><br>Kart ve grafikten", ("?", "Toplam gaz 140 kg’dan 50 kg’a iner, 5 ayda hazır olur, 8 milyon lira tutar.")],
        ["<b>Gerekçemiz</b><br>Yağmur nasıl değişir?", ("?", "Kükürt dioksit havaya karışmadan tutulursa yağmurda daha az asit oluşur. C üç yıl sürer; A ve D’de gaz miktarı hiç azalmaz.")]])),
  dict(t="gorev", no=5, tur="Yanlış savunmayı çürüt", k="Fabrika müdürü “Bacayı yükseltirsek Kiraz köyü kurtulur, asit yağmuru sorunu biter.” diyor. Müdürün gözden kaçırdığı noktayı haritadan yararlanarak açıklayınız.", satir=3,
       cev="Yüksek baca gazı azaltmaz, rüzgârla daha uzağa taşınmasına yol açar. Kiraz köyüne daha az asit düşebilir ama doğudaki Dut köyü ve daha uzaktaki yerler asit yağmuru almayı sürdürür."),
  dict(t="gorev", no=6, tur="Kendi çözümünü üret", k="Vadideki öteki kaynaklar için kendi önerinizi yazınız.",
       tablo=dict(yuk=12, gen=["50mm", "", "44mm"], bas=["Kaynak", "Önerimiz", "En çok hangi gaz azalır?"], satir=[
        ["Köylerde kömürle ısınan evler", ("?", "Örnek: Evlere ısı yalıtımı yapmak, güneş ve rüzgâr enerjisinden yararlanmak"), ("?", "Kükürt dioksit")],
        ["Kiraz ve kiremit taşıyan eski kamyonlar", ("?", "Örnek: Yükleri birleştirip sefer sayısını azaltmak, demir yolu ya da elektrikli araç kullanmak"), ("?", "Azot oksitler")]])),
  dict(t="gorev", no=7, tur="Kararın sınırı", k="Kartlardaki hangi bilgi değişseydi başka bir öneriyi seçerdiniz? Nedenini belirtiniz.", satir=2,
       cev="Örnek: Doğal gaz hattı bir yıldan kısa sürede bitseydi C’yi seçerdik. C de üç ölçütü karşılar ve en az gazı çıkarırdı."),
  dict(t="rubrik", m=[["Kanıtı okuma", "Rüzgâr yönü ve grafik yanlış", "Biri doğru", "Rüzgâr yönü ve bütün sütunlar doğru"], ["Ölçüt kullanma", "Ölçütlere bakılmamış", "1–2 hatalı işaret", "Tabloda hata yok"], ["Karar ve gerekçe", "Gerekçe yok", "Gerekçede asit oluşumu eksik", "Kanıt ve asit oluşumu birlikte kullanılmış"], ["Kendi çözümü", "Zararı onaran öneri", "Bir uygun öneri", "Kaynağı azaltan iki öneri ve doğru gaz"]]),
 ]],
 ogretmen=[
  ("Uygulama", ["5 dk: Resim ve harita birlikte incelenir.", "10 dk: Her üye bir kartın toplam gazını bulur, grafik ortak çizilir.", "10 dk: 3 ve 4. görev; gruplar kararını bir cümleyle söyler.", "10 dk: 5 ve 6. görev; öneriler tahtada toplanır.", "5 dk: 7. görev bireysel yazılır."]),
  ("Kararın anahtarı", "Üç ölçütü yalnız B karşılar. C en az gazı çıkarır ama üç yıl sürer. A ve D ucuz ve hızlıdır; bu yüzden öğrenciyi çeker, oysa gaz miktarını değiştirmez."),
  ("Kabul edilen farklı yanıtlar", ["6. görev: Kaynaktan çıkan gazı azaltan her öneri uygundur. Şemsiye, kireçleme, dayanıklı ağaç dikme zararı azaltır, asit yağmurunu önlemez.", "7. görev: “B daha pahalı olsaydı” diyen, kalan önerilerin ölçütlere uymadığını da fark etmelidir."]),
  ("Olası yanılgılar ve sorulacak soru", ["“Yüksek baca havayı temizler.” Sorunuz: A kartında günlük gaz miktarı değişmiş mi?", "“Asit yağmuru yalnız fabrikanın yanına düşer.” Sorunuz: Dut köyünün yağmuru neden 4,9?", "“Temiz yağmurun pH’ı 7’dir.” Sorunuz: Fabrikadan etkilenmeyen Ceviz’de kaç ölçülmüş?"]),
  ("Puanlama", "Dört ölçüt, her biri 1–3 puan. Not = toplam ÷ 12 × 100."),
  ("Destek", "2. görevde toplama işlemini A için birlikte yapınız: 100 + 40 = 140."),
  ("Zenginleştirme", "B ve C art arda uygulanırsa beş yıl boyunca çıkan gazı tahmin eden bir çizgi çizsinler."),
  ("Dayanak", "Program F.8.4.4.7. Vadi, gaz miktarları, süre ve bedeller kurgudur. Yıkama kulelerinin kükürt dioksidin çoğunu tuttuğu, azot oksitleri ise pek tutmadığı; doğal gazda kükürdün çok az olduğu bilgisi gerçektir. Temiz yağmur, havadaki karbon dioksit yüzünden yaklaşık pH 5,6’dır."),
 ])
