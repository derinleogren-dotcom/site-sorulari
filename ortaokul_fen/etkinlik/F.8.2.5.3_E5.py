SON = " Clean flat vector-style educational illustration, soft natural colors, crisp outlines. No text, no letters, no numbers, no watermark. Do NOT draw any empty box, frame or blank band; the picture fills the whole width."
V=("?","✓"); X=("?","✗")
def merdiven():
    s = '<svg viewBox="0 0 640 128" width="170mm">'
    for i, (a, r) in enumerate((("Laboratuvarda", "#e6f5ef"), ("Serada", "#c5e8da"), ("Tarla denemesinde", "#94d2bb"), ("Çiftçinin elinde", "#5fbc9a"))):
        x, y = 10 + i * 156, 96 - i * 18
        s += f'<path d="M{x} {y}H{x+156}V124H{x}z" fill="{r}" stroke="#0b5e44"/><text x="{x+78}" y="118" font-size="13" font-weight="700" text-anchor="middle">{a}</text>'
    return s + '<path d="M40 60L330 12m-10-5l12 5-8 9" fill="none" stroke="#c01f1f" stroke-width="2"/><text x="60" y="26" font-size="12.5" fill="#c01f1f">Kanıt artıyor</text></svg>'
def serit():
    s = '<svg viewBox="0 -20 640 120" width="172mm"><path d="M20 62H620m-9-5l10 5-10 5" fill="none" stroke="#333" stroke-width="2"/>'
    for i, y in enumerate(range(2025, 2065, 5)): s += f'<path d="M{40+i*78} 55v14" stroke="#333" stroke-width="2"/><text x="{40+i*78}" y="86" font-size="13" text-anchor="middle">{y}</text>'
    return s + '</svg>'
E = dict(
 kod="F.8.2.5.3", sinif=8, tur="Karar etkinliği (konu sonu)", baslik="2045’te Kahveyi Kim Yetiştirecek?", bicim="Grup çalışması (3–4 kişi)", sure="40 dakika",
 kazanim="Gelecekteki genetik mühendisliği ve biyoteknoloji uygulamalarının neler olabileceği hakkında tahminde bulunur.",
 amac="Bugünkü çalışmaları kanıt olarak kullanıp gelecekteki biyoteknoloji uygulamaları hakkında dayanaklı tahminler yapmak.",
 istem={"F.8.2.5.3_E5_G1": "One wide scene of a coffee farm on a mountain slope, side view. Coffee shrubs grow in rows from the bottom of the slope to the top. On the hot lower third (bottom left), the shrubs are dry, with brown drooping leaves and no fruit, and the soil is cracked. On the cooler upper third (top right), near light mist, the shrubs are green and full of red coffee cherries. In the middle a farmer in a straw hat carries one small potted green coffee seedling uphill, looking at the dry shrubs below." + SON},
 sayfalar=[[
  dict(t="uyaran", gorsel="F.8.2.5.3_E5_G1", en=74, metin="<p>Dünyada en çok içilen kahve türü serin dağ yamaçlarını sever. Hava ısındıkça alçak yamaçlarda verim düşüyor, yaprak hastalıkları yayılıyor. Kahve kavurucusu Selin, çiftçilere yardım için bir fon kurdu.</p><p>Fon, 2045’in kahvesi için dört çalışmadan birini destekleyecek. Siz fonun bilim ekibisiniz.</p>"),
  dict(t="kart", k=2, m=[
   ("Kart A · Geni düzenlenmiş kahve", [("Nasıl", "Kahvenin sıcaktan zarar görmesinde etkili bir gen değiştirilir."), ("Bugünkü durum", "Birkaç yüz bitki serada denendi, sıcağa çok iyi dayandı. Tarlaya çıkmadı."), ("Çiftçiye etkisi", "Çiftçi bahçesinde kahve yetiştirmeyi sürdürür."), ("Ne kadar sürer", "Tarla denemeleri ve izinler 15 yılı aşabilir.")]),
   ("Kart B · Tankta kahve hücresi", [("Nasıl", "Yapraktan alınan hücreler bir tankta çoğaltılır, kurutulup kavrulur."), ("Bugünkü durum", "Laboratuvarda ilk fincan içildi. Henüz bahçede yetişen kahvenin tadını vermiyor."), ("Çiftçiye etkisi", "Bahçeye ve çiftçiye gerek kalmaz."), ("Ne kadar sürer", "Büyük fabrikalar 10 yıl içinde kurulabilir.")]),
   ("Kart C · Unutulmuş yabani tür", [("Nasıl", "Sıcağı seven yabani bir kahve türünün iyi bitkileri seçilip çaprazlanır."), ("Bugünkü durum", "Küçük tarla denemeleri sürüyor. Tadı beğenildi."), ("Çiftçiye etkisi", "Çiftçi alçak yamaçta da kahve yetiştirebilir."), ("Ne kadar sürer", "Bitki sayısı çok az. Yeterli tohum için 15 yıldan uzun süre gerekir.")]),
   ("Kart D · Çoğaltılan melez", [("Nasıl", "İki kahve bitkisi çaprazlanır. En iyi melez, laboratuvarda parçalarından binlerce kez çoğaltılır."), ("Bugünkü durum", "Bazı ülkelerde fideler çiftçilere dağıtıldı; verimli, hastalığa dayanıklı."), ("Çiftçiye etkisi", "Çiftçi bahçesini yeni fidelerle yeniler."), ("Ne kadar sürer", "Yılda yaklaşık bir milyon fide üretilebiliyor. Fide pahalı.")])]),
  dict(t="gorev", no=1, tur="Merdivene yerleştir", k="Her kartın harfini, bugün ulaştığı basamağın üstüne yazınız.", ciz=merdiven(),
       cev="Laboratuvarda B · Serada A · Tarla denemesinde C · Çiftçinin elinde D"),
  dict(t="gorev", no=2, tur="Zaman şeridinde tahmin et", k="Dört uygulama sizce hangi yılda yaygınlaşır? Harfleri şeridin üstüne yerleştiriniz.", ciz=serit(),
       cev="Örnek: D 2030–2035, B 2035–2040, A ve C 2045 sonrası. Kartlardaki süreyle çelişmeyen her sıralama kabul edilir."),
  ],[
  dict(t="gorev", no=3, tur="Ölçütlerle sına", k="Fonun üç ölçütü var. Kartlardaki bilgiye göre ölçütü karşılayana ✓, karşılamayana ✗ koyunuz.",
       tablo=dict(yuk=8, gen=["", "20mm", "20mm", "20mm", "20mm"], bas=["Ölçüt", "A", "B", "C", "D"], satir=[
        ["Bugünkü kahve çiftçileri işini sürdürebilmeli", V, X, V, V], ["Sera ya da laboratuvar dışında denenmiş olmalı", X, X, V, V], ["Önümüzdeki 10 yılda bol fide ya da ürün verebilmeli", X, V, X, V]])),
  dict(t="gorev", no=4, tur="Kararını savun", k="Fon hangi çalışmayı desteklemeli? Kararınızı kanıtıyla yazınız, elediğiniz en güçlü rakibi de belirtiniz.", satir=4,
       cev="D desteklenmelidir. Üç ölçütü de yalnız D karşılar: çiftçi bahçesini sürdürür, fideler tarlada denenmiştir, yılda bir milyon fide üretilebilir. Örnek rakip: A sıcağa çok iyi dayanıyor ama yalnız serada denendi ve 15 yılı aşabilir."),
  dict(t="gorev", no=5, tur="Geleceğin haberini yaz", k="Kahve dışında bir sorun seçiniz (hastalık, kirlilik, besin …). 2045’te bu sorunu azaltan bir biyoteknoloji uygulamasını anlatan kısa haberin bölümlerini doldurunuz.",
       tablo=dict(yuk=16, gen=["58mm", ""], bas=["Haberin bölümü", "Metnimiz"], satir=[
        ["<b>Başlık</b> (sorun ve uygulama)", ("?", "Örnek: Plastik yiyen bakteriler çöp sahasında işbaşında")],
        ["<b>Bugünkü dayanak</b><br>Bugün bilinen hangi çalışmadan yola çıktık?", ("?", "Bugün bazı bakterilerin belli bir plastik türünü yavaşça parçalayabildiği biliniyor.")],
        ["<b>Tahmin cümlesi</b><br>“… olabilir” diliyle", ("?", "Genleri değiştirilerek daha hızlı çalışan bakteriler, 2045’te atık tesislerinde kullanılabilir.")],
        ["<b>Olası bir sorun</b>", ("?", "Bakteriler tesis dışına yayılırsa kullanılan plastiklere zarar verebilir.")]])),
  dict(t="gorev", no=6, tur="Tahminin sınırı", k="Hangi yeni bilgi 4. görevdeki kararınızı değiştirirdi? Bir örnek veriniz.", satir=2,
       cev="Örnek: Melez fidelerin sıcak yıllarda kuruduğunun görülmesi ya da A kartındaki bitkinin tarlada da başarılı olması."),
  dict(t="rubrik", m=[["Kanıtı okuma", "Merdivende 2’den çok hata", "1–2 hata var", "Dört kart da doğru basamakta"], ["Ölçüt kullanma", "Ölçütlere bakılmamış", "1–2 hatalı işaret", "Tabloda hata yok"], ["Karar ve gerekçe", "Gerekçe yok", "Gerekçe tek ölçüte dayanıyor", "Üç ölçüt ve rakip değerlendirilmiş"], ["Tahmin", "Dayanağı yok, hayal ürünü", "Dayanağı var, dili kesin", "Dayanaklı, “olabilir” dilinde, sorunu da yazılmış"]]),
 ]],
 ogretmen=[
  ("Uygulama", ["8 dk: Metin ve kartlar; her üye bir kartı anlatır.", "7 dk: 1 ve 2. görev.", "10 dk: 3 ve 4. görev; her grup kararını bir cümleyle söyler.", "15 dk: 5 ve 6. görev; bir iki haber sesli okunur."]),
  ("Kararın anahtarı", "Üç ölçütü yalnız D karşılar. A “sıcağa çok iyi dayandı”, B “ilk fincan içildi” bilgisiyle öğrenciyi çeker; bu bilgiler doğrudur ama ölçütleri karşılamaya yetmez."),
  ("Dikkat", "2 ve 5. görevde tek doğru yoktur. Tahminin iyi olmasını sağlayan, bugünkü bir çalışmaya dayanması ve kesin konuşmamasıdır."),
  ("Olası yanılgılar ve sorulacak soru", ["“Laboratuvarda olan, tarlada da olur.” Sorunuz: Serada bulunmayan hangi koşullar tarlada vardır?", "“Tahmin, hayal kurmaktır.” Sorunuz: Haberinizin dayanağı bugünkü hangi çalışma?", "“Klonlanan fideler her hastalığa dayanır.” Sorunuz: Hepsi aynı yapıdaysa yeni bir hastalık gelince ne olur?"]),
  ("Puanlama", "Dört ölçüt, her biri 1–3 puan. Not = toplam ÷ 12 × 100."),
  ("Destek", "Kartlarda “Bugünkü durum” satırının altını çizdiriniz. Haberin konusu olarak plastik atık örneğini veriniz."),
  ("Zenginleştirme", "Fonun parası ikiye bölünebilseydi ikinci çalışma hangisi olurdu? 2045 sonrası için gerekçeleriyle yazsınlar."),
  ("Bilgi notu", "Hücreden kahve 2021’de Finlandiya’da üretildi. C kartı, sıcağı seven <i>Coffea stenophylla</i> türünden esinlenmiştir. Laboratuvarda çoğaltılan melez fideler Orta Amerika’da çiftçilere dağıtılmıştır."),
  ("Dayanak", "Program F.8.2.5.3. Selin, fon ve ölçütler kurgudur. Kartlar gerçek çalışmalardan sadeleştirilmiştir; A kartındaki sera denemesi ile kartlardaki gelecek süreleri örnek veridir."),
 ])
