SON = " Horizontal 16:9. Clean flat vector-style educational illustration, soft natural colors, crisp outlines. No text, no letters, no numbers, no watermark. Do NOT draw any empty box, frame or blank band; the picture fills the whole width."
KUR = '''<svg viewBox="0 0 640 132" width="158mm"><g font-size="13"><rect x="20" y="92" width="600" height="12" fill="#e9d9b8" stroke="#8a7a55" stroke-width="2"/><text x="320" y="124" text-anchor="middle">Denenen yüzey</text>
<rect x="60" y="34" width="56" height="58" fill="#f2a65a" stroke="#8a5320" stroke-width="2"/><rect x="116" y="34" width="56" height="58" fill="#f7c48b" stroke="#8a5320" stroke-width="2"/><text x="116" y="24" text-anchor="middle">Bantlanmış iki meyve suyu kutusu</text>
<path d="M172 80H380" stroke="#c0392b" stroke-width="5"/><circle cx="386" cy="80" r="7" fill="none" stroke="#444" stroke-width="2.5"/><text x="276" y="70" text-anchor="middle" fill="#c0392b">Paket lastiği</text>
<path d="M400 80h90m-14-7l14 7-14 7" fill="none" stroke="#1f4e8c" stroke-width="4"/><text x="445" y="66" text-anchor="middle" fill="#1f4e8c">Yavaşça çekiniz</text>
<path d="M172 48H380M172 42v12M380 42v12" stroke="#333" stroke-width="1.6"/><text x="276" y="40" text-anchor="middle">Lastiğin boyu (cm)</text></g></svg>'''
def eksen():
    s = '<svg viewBox="0 0 640 210" preserveAspectRatio="xMidYMid meet"><g stroke="#dcdcdc">'
    for i in range(9): s += f'<path d="M70 {172-i*18}H620"/>'
    s += '</g><path d="M70 20V172H624" fill="none" stroke="#333" stroke-width="2"/><g font-size="13"><text x="8" y="14">Lastiğin boyu (cm)</text>'
    for i in range(0, 9, 2): s += f'<text x="62" y="{177-i*18}" text-anchor="end">{i*3}</text>'
    for i, a in enumerate(["Kalemler", "Masa", "Havlu", "Zımpara"]): s += f'<text x="{140+i*138}" y="192" text-anchor="middle">{a}</text>'
    return s + '</g></svg>'
E = dict(
 kod="FB.5.2.4", sinif=5, tur="Deney", baslik="Dev Heykeli Kim Kaydırdı?", bicim="Deney · Grup (4 kişi)", sure="40 dakika",
 kazanim="Sürtünme kuvvetinin çeşitli ortamlardaki etkilerine yönelik tümevarımsal akıl yürütebilme",
 amac="Katı yüzeylerde, suda ve havada hareketi nelerin zorlaştırdığını denemek, denemelerden bir genelleme çıkarmak.",
 sayfalar=[[
  dict(t="uyaran", gorsel="FB.5.2.4_E4_G1", en=84, metin="<p>Yaklaşık 4000 yıl önce Mısır’da dev bir heykel kızakla taşındı. İşçiler bu anı bir mezarın duvarına resmetti. Resimde kızağın önünde duran biri, kuma bir şey döküyor.</p><p>Tekerlek yok, motor yok. Heykeli kaydırmayı ne kolaylaştırdı? Önce küçük bir yükle deneyiniz.</p>"),
  dict(t="iki", b=[
   dict(t="guv", m=["Lastiği yüzünüzden uzak tutunuz, 25 cm’den fazla germeyiniz.", "Dökülen suyu hemen siliniz.", "Kâğıtları ayakta bırakınız, sandalyeye çıkmayınız."]),
   dict(t="mal", m=["2 dolu meyve suyu kutusu (200 mL), bant", "1 ince paket lastiği (kesilip açılmış), cetvel", "1 havlu, 1 yaprak kalın zımpara, 6 yuvarlak kalem", "Geniş kap, su, plastik cetvel, 2 A4 kâğıdı"])]),
  dict(t="gorev", no=1, tur="Tahmin et ve sırala", k="Kutuları dört yüzeyde çekeceksiniz. Lastiğin en az uzayacağını düşündüğünüz yüzeye 1, en çok uzayacağına 4 yazınız.",
       tablo=dict(yuk=9, bas=["", "Kalemlerin üstü", "Çıplak masa", "Havlu", "Zımpara"], satir=[["<b>Tahminimiz</b>", ("?", "Serbest (1)"), ("?", "Serbest (2)"), ("?", "Serbest (3)"), ("?", "Serbest (4)")]])),
  dict(t="uyaran", metin=f'<div class="cz">{KUR}</div>'),
  dict(t="bas", ad="A deneyi · Katı yüzeyler", m=["İki kutuyu yan yana bantlayınız, lastiği kutulara bantla tutturunuz.", "Kutuları masada <b>yavaşça ve hep aynı hızla</b> çekiniz.", "Kutular kayarken lastiğin boyunu cetvelle ölçünüz. Ölçümü bir kez daha yapınız.", "Aynı işi havluda, zımparada ve yan yana dizilmiş kalemlerin üstünde yineleyiniz."]),
  dict(t="gorev", no=2, tur="Deneyi planla", k="A deneyindeki değişkenleri yazınız.",
       tablo=dict(yuk=11, bas=["Değiştirdiğimiz", "Ölçtüğümüz", "Aynı tuttuğumuz iki şey"], satir=[[("?", "Yüzeyin cinsi"), ("?", "Lastiğin boyu"), ("?", "Kutular (ağırlık) ve lastik; çekme hızı")]])),
 ],[
  dict(t="gorev", no=3, tur="Ölç ve kaydet", k="Lastiğin boyunu iki ölçümde de yazınız.",
       tablo=dict(yuk=8.5, gen=["40mm", "", "", "", ""], bas=["Lastiğin boyu (cm)", "Kalemler", "Masa", "Havlu", "Zımpara"], satir=[["1. ölçüm", ("?", "11"), ("?", "13"), ("?", "16"), ("?", "19")], ["2. ölçüm", ("?", "11"), ("?", "14"), ("?", "16"), ("?", "20")]])),
  dict(t="gorev", no=4, tur="Grafiğe dök", k="1. ölçümün sütun grafiğini çiziniz.", kutu=64, zemin=eksen(),
       cev="Sütunlar soldan sağa uzar: kalemler 11, masa 13, havlu 16, zımpara 19 cm."),
  dict(t="bas", ad="B ve C deneyleri · Su ve hava", m=["<b>B, su:</b> Plastik cetveli suya daldırınız. Önce ince kenarı, sonra geniş yüzü öne gelecek biçimde aynı hızla ilerletiniz.", "<b>C, hava:</b> İki kâğıttan birini top yapınız. İkisini aynı yükseklikten aynı anda bırakınız."]),
  dict(t="gorev", no=5, tur="Gözle ve karşılaştır", k="Gördüğünüzü ve elinizde hissettiğinizi tabloya yazınız.",
       tablo=dict(yuk=12, gen=["28mm", "", "", "46mm"], bas=["Ortam", "Küçük yüzey öndeyken", "Büyük yüzey öndeyken", "Hareketi zorlaştıran"], satir=[
        ["<b>Su</b> (cetvel)", ("?", "Cetvel suda kolay ilerler."), ("?", "Cetveli itmek zorlaşır."), ("?", "Su direnci")],
        ["<b>Hava</b> (kâğıt)", ("?", "Top yapılan kâğıt önce düşer."), ("?", "Düz kâğıt salınarak geç düşer."), ("?", "Hava direnci")]])),
  dict(t="gorev", no=6, tur="Genelleme yap", k="Üç deneyin ortak sonucunu iki cümleyle yazınız: Hareketi zorlaştıran kuvvet hangi ortamlarda vardır? Ne zaman büyür?", satir=3,
       cev="Hareketi zorlaştıran kuvvet katıda, suda ve havada vardır. Katıda yüzey pürüzlü olunca, suda ve havada harekete karşı duran yüzey genişleyince büyür."),
 ],[
  dict(t="gorev", no=7, tur="Hata kaynağını bul", k="Bir grup masada bir kez 13 cm, bir kez 21 cm ölçmüş. Grup nerede hata yapmış olabilir? İki olasılık yazınız.", satir=3,
       cev="Örnek: Kutuları birden, hızla çekmiş olabilirler. Kutular durgunken ölçmüş, masada ıslak ya da yapışkan bir yer bulunmuş, cetveli yanlış yerden tutmuş olabilirler."),
  dict(t="gorev", no=8, tur="Heykelin sırrını çöz", k="Resme yeniden bakınız. Heykeli çeken işçiler için sürtünme her yerde az mı olmalı? Her satıra “az” ya da “çok” yazıp nedenini belirtiniz.",
       tablo=dict(yuk=15, gen=["48mm", "28mm", ""], bas=["Birbirine değen yüzeyler", "Az mı, çok mu?", "Neden?"], satir=[
        ["Kızak ile kum", ("?", "Az"), ("?", "Kızak kolay kaysın.")], ["İşçinin ayağı ile yer", ("?", "Çok"), ("?", "İşçi kaymadan yeri itebilsin.")], ["İşçinin eli ile ip", ("?", "Çok"), ("?", "İp elden kaymasın.")]])),
  dict(t="gorev", no=9, tur="Kendi çözümünü çiz", k="Heykeli daha kolay taşımak için kızağa ya da yola bir değişiklik yapınız. Çiziminize nedenini ekleyiniz.", kutu=64, kutu_gizle=1,
       cev="Örnek: Kızağın altına yuvarlak kütükler dizilir ya da tahta yola yağ sürülür. Yüzeyler birbirine daha az sürtünür, kızak daha küçük kuvvetle çekilir. Kumu biraz ıslatmak da kabul edilir."),
  dict(t="rubrik", m=[["Plan", "Değişkenler yazılmamış", "Bir ya da ikisi doğru", "Üçü de doğru"], ["Ölçüm ve kayıt", "Ölçümler eksik", "Ölçüm var, grafik eksik", "Ölçümler ve grafik tam"], ["Genelleme", "Yalnız bir deneyi anlatıyor", "İki ortamı birleştiriyor", "Üç ortamı ve kuvveti büyüten nedeni birleştiriyor"], ["Çözüm", "Çizim var, neden yok", "Neden sürtünmeye bağlı değil", "Çizim ve neden uyumlu"]]),
 ]],
 istem={"FB.5.2.4_E4_G1": "Ancient Egyptian desert scene in strict side view. In the CENTER a very large pale stone statue of a seated man, tied with ropes, stands on a flat wooden sledge with NO wheels. On the RIGHT two rows of about twelve workers in white kilts lean forward and pull thick ropes toward the right; their hands grip the ropes and their bare feet push against the ground. On the front tip of the sledge, just at the feet of the statue, one man stands and pours water from a clay jar onto the sand directly in front of the sledge; the wet sand there is clearly darker than the dry sand elsewhere. Low sun, a few palm trees far behind." + SON},
 ogretmen=[
  ("Hazırlık (10 dk)", ["5 grup için 10 meyve suyu kutusu, 5 lastik, 5 zımpara, 5 havlu, 30 yuvarlak kalem, 5 geniş kap.", "Lastiği siz kesiniz. Kutular kaymadan önce lastik 25 cm’yi geçiyorsa tek kutu kullanınız.", "Köşeli kalem dönmez; yuvarlak kalem ya da pipet veriniz."]),
  ("Süre", "5 dk metin ve tahmin, 15 dk A deneyi ve kayıt, 5 dk grafik, 5 dk B ve C, 10 dk genelleme ve 7–9. görevler. 9. görev evde tamamlanabilir."),
  ("Beklenen sonuç", "Kırmızı sayılar örnektir (gerilmemiş lastik 10 cm). Lastiğe ve yüzeye göre sayılar değişir. Kalemlerin üstü en kolay, kalın zımpara en zor çıkar. Masa ile havlunun arası küçükse ölçüm yinelenir."),
  ("Malzeme yoksa", "Kırmızı sayıları tahtaya yazınız. Su ve hava deneyini öğretmen masasında bir kez gösteriniz. Öğrenciler 4–9. görevleri bu veriyle yapar."),
  ("Heykelin sırrı", "Kuma dökülen su. Hafif ıslak kum taneleri birbirine tutunur, kızağın önünde yığılmaz; kızak daha kolay kayar. Çok su ise kumu çamurlaştırır. Yanıtı 8. görevden önce söylemeyiniz."),
  ("Kabul edilen farklı yanıtlar", ["6. görev: “Sürtünme kuvveti” yerine “engelleyen kuvvet” denebilir; katı, su ve hava birlikte geçmelidir.", "9. görev: Yağ, kütük, düzgün tahta, ıslak kum. “Daha çok işçi” sürtünmeyi değiştirmez, geri çevriniz."]),
  ("Hata kaynakları", ["Kutuları ani çekmek", "Kutular durgunken ölçmek", "Lastiği eğik tutmak", "Kalemlerin aralıklı dizilmesi"]),
  ("Olası yanılgılar ve sorulacak soru", ["“Sürtünme hep zararlıdır.” Sorunuz: İşçilerin ayağı kaysaydı heykel yürür müydü?", "“Sürtünme yalnız katılarda olur.” Sorunuz: Cetvelin geniş yüzünü suda iterken elin ne hissetti?", "“Düz kâğıt ağır olduğu için geç düştü.” Sorunuz: İki kâğıt aynı defterden değil mi?"]),
  ("Atık ve temizlik", "Su bitkilere verilir, kâğıt geri dönüşüme atılır. Kutular açılmadan saklanır."),
  ("Puanlama", "Dört ölçüt, her biri 1–3 puan. Not = toplam ÷ 12 × 100."),
  ("Destek", "Yalnız masa ve zımparayı denesinler, öteki iki ölçümü başka gruptan alsınlar."),
  ("Zenginleştirme", "Kutuya üçüncü bir kutu ekleyip masadaki ölçümü yinelesinler: Yük artınca lastik ne kadar uzadı?"),
  ("Dayanak", "Program FB.5.2.4. Olay, Mısırlı yönetici Cehutihotep’in mezarındaki resme dayanır; ıslak kumun etkisi 2014’te Amsterdam Üniversitesinde kızakla sınanmıştır. Ölçümler kurgudur."),
 ])
