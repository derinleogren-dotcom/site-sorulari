def eksen():
    s = '<svg viewBox="0 0 700 250" width="155mm"><g stroke="#ddd">' + "".join(f'<path d="M60 {30+i*24}H685"/>' for i in range(0, 9)) + "".join(f'<path d="M{95+i*62} 30V222"/>' for i in range(10)) + '</g><g font-size="12.5">'
    for i in range(9): s += f'<text x="52" y="{34+i*24}" text-anchor="end">{"0" if i == 0 else "−"+str(i*2)}</text>'
    for i in range(10): s += f'<text x="{95+i*62}" y="22" text-anchor="middle">{2016+i}</text>'
    return s + '<text x="60" y="243">15 Şubat günü sabah 08.00 sıcaklığı (°C)</text></g><path d="M60 30V222M60 30H690" stroke="#333" stroke-width="2" fill="none"/></svg>'
E = dict(
 kod="F.8.1.2.1", sinif=8, tur="Yapılandırma (konu sırasında)", baslik="Karlı Sahne Nerede Çekilmeli?", bicim="Grup çalışması (3–4 kişi)", sure="35 dakika",
 kazanim="İklim ve hava olayları arasındaki farkı açıklar.",
 amac="Bir film ekibinin notlarından hava olayları ile iklim arasındaki farkı kendimiz bulmak.",
 sayfalar=[[
  dict(t="uyaran", gorsel="F.8.1.2.1_E2_G1", en=74, metin="<p>Yapımcı Berna, gelecek yıl çekilecek bir filmin finali için diz boyu kar arıyor. Çekim yerini bir yıl önceden seçmek, çekim gününü ise son anda belirlemek zorunda. Yardımcısı ona altı not getirdi, ama notlar aynı türden bilgi vermiyor.</p>"),
  dict(t="kart", k=3, m=[
   ("1. not", [("Kars, 12 Şubat gecesi", "Sıcaklık −21 °C’ye düştü, sabaha karşı kar yağdı.")]),
   ("2. not", [("Kars ve çevresi, 1991–2020", "Şubatta sıcaklık ortalama −8 °C dolayındadır, kar yerde uzun süre kalır.")]),
   ("3. not", [("Antalya kıyıları, 1991–2020", "Ocakta sıcaklık ortalama 10 °C’dir, kar çok ender görülür.")]),
   ("4. not", [("Antalya, 3 Ocak öğleden sonra", "Sağanak yağdı, iki saat sonra güneş açtı.")]),
   ("5. not", [("Erzurum Havalimanı, dün", "Sis yüzünden uçaklar öğleye kadar kalkamadı.")]),
   ("6. not", [("Doğu Anadolu, uzun yıllar", "Kışlar soğuk ve uzun geçer, karla kaplı gün sayısı çoktur.")])]),
  dict(t="gorev", no=1, tur="Notları incele", k="Her not için tabloyu doldurunuz. İlk satır örnektir.",
       tablo=dict(yuk=8, gen=["16mm", "", "", ""], bas=["Not", "Ne kadar zamanı anlatıyor?", "Yer: dar mı, geniş mi?", "Birkaç saatte değişebilir mi?"], satir=[
        [("o", "1"), ("o", "Bir gece"), ("o", "Dar, bir kent"), ("o", "Evet")],
        ["2", ("?", "30 yıl"), ("?", "Geniş"), ("?", "Hayır")], ["3", ("?", "30 yıl"), ("?", "Geniş"), ("?", "Hayır")],
        ["4", ("?", "Bir öğleden sonra"), ("?", "Dar"), ("?", "Evet")], ["5", ("?", "Yarım gün"), ("?", "Dar"), ("?", "Evet")], ["6", ("?", "Uzun yıllar"), ("?", "Geniş"), ("?", "Hayır")]])),
  dict(t="gorev", no=2, tur="Grupla ve adlandır", k="Birbirine benzeyen notların numaralarını iki gruba ayırınız. “Hava olayları” ve “iklim” adlarını uygun gruba yazınız.",
       tablo=dict(yuk=11, gen=["40mm", "", ""], bas=["", "1. grup", "2. grup"], satir=[["Not numaraları", ("?", "1, 4, 5"), ("?", "2, 3, 6")], ["Grubun adı", ("?", "Hava olayları"), ("?", "İklim")]])),
 ],[
  dict(t="gorev", no=3, tur="Noktala", k="Kars’ta on yılın 15 Şubat sabahlarında ölçülen sıcaklıklar sırayla −3, −14, −9, −6, −12, −1, −10, −8, −15 ve −12 °C’dir. Bunları noktalarla gösteriniz, ortalama olan −9 °C’ye yatay bir çizgi çekiniz.", ciz=eksen(),
       cev="Noktalar −1 ile −15 °C arasında dağılır; yalnız 2018 noktası (−9) çizginin üstündedir, 2022 (−10) ve 2023 (−8) çok yakındır."),
  dict(t="gorev", no=4, tur="Grafiğini yorumla", k="Ortalama çizgisi, gelecek yılın 15 Şubat sabahı için ne söyler, ne söyleyemez? Noktaları kullanarak yazınız.", satir=3,
       cev="O sabahın büyük olasılıkla sıfırın altında, soğuk olacağını söyler. Sıcaklığın tam kaç derece olacağını söyleyemez; çünkü noktalar ortalamanın çevresinde 14 derecelik bir aralığa dağılmıştır."),
  dict(t="gorev", no=5, tur="Farkı sen yaz", k="1–4. görevlerden yararlanarak hava olayları ile iklim arasındaki farkı kendi cümlelerinizle yazınız. <span style='font-weight:400'>Süre, yer ve değişme hızı yazınızda geçsin.</span>", satir=3,
       cev="Hava olayları dar bir yerde, kısa sürede görülür ve çabuk değişir. İklim ise geniş bir bölgede uzun yıllar boyunca görülen hava olaylarının ortalamasıdır; kısa sürede değişmez."),
  dict(t="gorev", no=6, tur="Farkı kullan", k="Ekibin dört sorusu için hava tahminine mi, iklim bilgisine mi bakılacağını nedeniyle yazınız.",
       tablo=dict(yuk=8, gen=["70mm", "32mm", ""], bas=["Ekibin sorusu", "Hangi bilgi?", "Nedeni"], satir=[
        ["Gelecek kış karlı sahne için hangi ile gidelim?", ("?", "İklim"), ("?", "Uzun yıllarda karın çok görüldüğü yer aranıyor.")],
        ["Yarın sabah kamerayı dışarı kuralım mı?", ("?", "Hava tahmini"), ("?", "Tek bir sabahın havası merak ediliyor.")],
        ["Oyunculara şubat için hangi giysileri diktirelim?", ("?", "İklim"), ("?", "Bölgenin genel şubat koşulları gerekiyor.")],
        ["Bu akşamki uçak sis yüzünden kalkmayabilir mi?", ("?", "Hava tahmini"), ("?", "Sis kısa süreli, yerel bir olaydır.")]])),
  dict(t="gorev", no=7, tur="Hatayı düzelt", k="Yardımcı, “30 yıllık kayıtlara baktım, 15 Şubat’ta saat 10’da kesin kar yağacak.” diyor. Bu cümleyi düzeltip nedenini yazınız.", satir=3,
       cev="Doğrusu: “30 yıllık kayıtlara göre Kars’ta şubat soğuk ve karlı geçer.” Kayıtlar genel durumu gösterir, belirli bir gün ve saati bildirmez. O gün için çekime yakın hava tahminine bakılır."),
 ]],
 istem={"F.8.1.2.1_E2_G1": "Wide 16:9 outdoor winter scene on a snowy plain in eastern Turkey with low stone houses and distant white mountains. In the centre one film camera on a tripod stands in knee-deep snow. To the left of the camera one woman producer in a long green coat holds an open notebook and looks up at the sky. To the right one crew member in a blue parka holds a reflector. The sky shows a clear change: the left half is bright blue with sunshine, while from the right one large dark grey snow cloud is approaching, with snowflakes already falling under it over the houses on the right. Exactly two people. Clean flat vector-style educational illustration, soft natural colors, crisp outlines. No text, no letters, no numbers, no watermark. Do NOT draw any empty box, frame or blank band; the picture fills the whole width."},
 ogretmen=[
  ("Düşünme yolu", "İnceleme (1) → gruplama (2) → veriyi gösterme (3 ve 4) → farkı kendi cümlesiyle yazma (5) → yeni durumda sınama (6 ve 7)."),
  ("Uygulama", ["12 dk: 1 ve 2. görev grupça.", "10 dk: 3 ve 4. görev; her öğrenci kendi grafiğini yapar.", "13 dk: 5. görev önce bireysel yazılır, sonra 6 ve 7. görev grupça tamamlanır."]),
  ("Dikkat", "Fark 5. görevden önce söylenmez. 3. görevde on yıl, noktalamak kolay olsun diye seçilmiştir; iklim için en az 30 yıllık kayıt kullanıldığını sonunda belirtiniz."),
  ("Kabul edilen farklı yanıtlar", ["1. görev: 2. not için “şubat ayları, 30 yıl” denebilir. 5. not için yerin “havalimanı ve çevresi” olması yeterlidir.", "2. görevde grupların sırası yer değiştirebilir.", "6. görev: “Giysi” sorusunda çekime yakın tahmine de bakılacağı söylenirse kabul edilir."]),
  ("Olası yanılgılar ve sorulacak soru", ["“Bir gün çok soğuksa o yerin iklimi soğuktur.” Sorunuz: 1. ve 2. nottan hangisi tek geceyi anlatıyor?", "“İklim, uzun süreli hava tahminidir.” Sorunuz: Grafikteki ortalama kaç yılda o günün sıcaklığını tam tutturdu?", "“Yalnız sıcaklık iklimi belirler.” Sorunuz: 2 ve 6. notta sıcaklıktan başka ne anlatılıyor?"]),
  ("İsteğe bağlı puanlama", "Gruplama (2), farkı yazma (5) ve sınama (6) için 1–3 puan; toplam 9 puan."),
  ("Destek", "1. görevde zaman bildiren sözlerin altını çizdiriniz: gece, dün, uzun yıllar."),
  ("Zenginleştirme", "Yaşadıkları yer için bir hava olayı cümlesi, bir iklim cümlesi yazıp arkadaşlarına hangisi olduğunu buldursunlar."),
  ("Dayanak", "Program F.8.1.2.1. Film ekibi, 1, 4 ve 5. not ile grafikteki sıcaklıklar kurgudur. 2 ve 3. nottaki ortalamalar gerçeğe yakın yuvarlak değerlerdir."),
 ])
