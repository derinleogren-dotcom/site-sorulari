MV, KR = "#4b74c9", "#d9455f"
def serit(m, k, w=128):
    """turnusol şeritleri: üst yarı ilk renk, alt yarı sıvıya değen uç"""
    ad = {MV: "mavi", KR: "kırmızı"}; o = f'<svg viewBox="0 0 {w} 50" style="width:34mm;display:block;margin:.6mm auto">'
    for x, ilk, son in ((4, MV, m), (72, KR, k)):
        o += f'<rect x="{x}" y="2" width="16" height="23" fill="{ilk}" stroke="#333"/><rect x="{x}" y="25" width="16" height="23" fill="{son}" stroke="#333"/><text x="{x+19}" y="17" font-size="11">{ad[ilk]}</text><text x="{x+19}" y="42" font-size="11" font-weight="700">{ad[son]}</text>'
    return o + "</svg>"
def k(ad, m, kr, not_, akim, mermer, iyon):
    return (ad + serit(m, kr).join(['<div style="background:#fff;margin:1mm -2.4mm -1.2mm;padding:.4mm 0">', '</div>']), [("Kayıt", not_), ("Akım ölçer", akim), ("Mermer tozu", mermer), ("Sudaki iyon", iyon)])
KART = [
 k("K · Acılık giderme suyu", MV, MV, "Eldivende kayganlık bırakır.", "Akım geçiyor.", "Değişme yok.", "OH⁻ bulunur."),
 k("L · Olgun salamura", KR, KR, "Tadı ekşi olarak bilinir.", "Akım geçiyor.", "Köpürüyor.", "H⁺ bulunur."),
 k("M · Limon tuzlu su", KR, KR, "Tadı ekşi olarak bilinir.", "Akım geçiyor.", "Köpürüyor.", "H⁺ bulunur."),
 k("N · Kireçli su", MV, MV, "Eldivende kayganlık bırakır.", "Akım geçiyor.", "Değişme yok.", "OH⁻ bulunur."),
 k("P · Arı su", MV, KR, "Tadı ve kayganlığı yok.", "Akım yok denecek kadar az.", "Değişme yok.", "H⁺ ve OH⁻ eşit, çok az."),
 k("R · Sirkeli su", KR, KR, "Tadı ekşi olarak bilinir.", "Akım geçiyor.", "Köpürüyor.", "H⁺ bulunur.")]
VENN = '''<svg viewBox="0 14 680 222" width="168mm"><ellipse cx="238" cy="125" rx="226" ry="104" fill="#fdeef0" fill-opacity=".75" stroke="#d9455f" stroke-width="2.2"/><ellipse cx="442" cy="125" rx="226" ry="104" fill="#e9f0fd" fill-opacity=".6" stroke="#4b74c9" stroke-width="2.2"/>
<g font-size="14" font-weight="700" text-anchor="middle"><text x="130" y="60">Yalnız asitler</text><text x="340" y="60">İkisi de</text><text x="550" y="60">Yalnız bazlar</text></g>
<g stroke="#a8a8a8"><path d="M48 92H200M34 120H202M36 148H204M60 176H206"/><path d="M232 92H448M226 120H454M228 148H452M238 176H442"/><path d="M480 92H632M478 120H646M476 148H644M474 176H620"/></g></svg>'''
E = dict(
 kod="F.8.4.4.1", sinif=8, tur="Yapılandırma (konu sırasında)", baslik="Yeşil Zeytinin Acısı Nasıl Gider?", bicim="Grup çalışması (3 kişi)", sure="35 dakika",
 kazanim="Asit ve bazların genel özelliklerini ifade eder.",
 amac="Bir zeytin işletmesinin test kartlarını karşılaştırıp asitlerin ve bazların genel özelliklerini kendimiz bulmak.",
 sayfalar=[[
  dict(t="uyaran", gorsel="F.8.4.4.1_E2_G1", en=70, metin="<p>Dalından koparılan yeşil zeytin yenemeyecek kadar acıdır. Bir işletmede zeytinler önce acılığı gideren bir suda bekletiliyor, sonra birkaç kez yıkanıp salamuraya alınıyor. Salamura haftalar içinde ekşiyor.</p><p>Laboratuvar görevlisi Sevgi, altı fıçıdaki sıvıyı aynı testlerden geçirip birer kart hazırlamış. Hiçbirinin tadına bakmamış, tat bilgisini kitaptan yazmış.</p>"),
  dict(t="kart", k=3, m=KART),
  dict(t="gorev", no=1, tur="Renkle grupla", k="Şeritlerin alt ucu sıvıya değmiştir. Test sonuçları birbirine benzeyen kartların başlığını aynı renkle işaretleyiniz, sonra grupları yazınız.",
       tablo=dict(yuk=14, gen=["33%","33%","34%"], bas=["L’ye benzeyenler", "K’ye benzeyenler", "İki gruba da uymayan"], satir=[[("?", "M ve R"), ("?", "N"), ("?", "P")]])),
  dict(t="gorev", no=2, tur="Ortak sonucu bul", k="Her grubun bütün kartlarında aynı çıkan sonucu yazınız.",
       tablo=dict(yuk=13, gen=["34mm","","","",""], bas=["", "Mavi turnusol", "Kırmızı turnusol", "Mermer tozu", "Sudaki iyon"], satir=[
        ["<b>L’nin grubu</b>", ("?", "Kırmızıya döner"), ("?", "Değişmez"), ("?", "Köpürür"), ("?", "H⁺")],
        ["<b>K’nin grubu</b>", ("?", "Değişmez"), ("?", "Maviye döner"), ("?", "Değişmez"), ("?", "OH⁻")]])),
 ],[
  dict(t="gorev", no=3, tur="Şemaya yerleştir", k="L’nin grubundaki maddelere <b>asit</b>, K’nin grubundakilere <b>baz</b> denir. Kartlarda gördüğünüz özellikleri şemanın uygun bölmesine yazınız.", ciz=VENN,
       cev="<b>Yalnız asitler:</b> Mavi turnusolü kırmızıya çevirir, tadı ekşidir, mermerle köpürür (gaz çıkarır), suda H⁺ bulunur. <b>İkisi de:</b> Sulu çözeltisi elektrik akımını iletir, turnusolle tanınır. <b>Yalnız bazlar:</b> Kırmızı turnusolü maviye çevirir, ele kayganlık verir, suda OH⁻ bulunur."),
  dict(t="gorev", no=4, tur="Kuralını yaz", k="“Bir sıvının asit ya da baz olduğunu … anlarım.” cümlesini genişletiniz. Asit için ve baz için birer tam cümle yazınız.", satir=4,
       cev="Örnek: Bir sıvı mavi turnusolü kırmızıya çeviriyor ve mermeri köpürtüyorsa asittir; suda H⁺ iyonu bulunur. Kırmızı turnusolü maviye çeviriyor ve kayganlık veriyorsa bazdır; suda OH⁻ iyonu bulunur."),
  dict(t="gorev", no=5, tur="Kuralını sına", k="İşletmeye iki yeni fıçı geldi. Kuralınızı kullanarak boş kutuları tahminlerinizle doldurunuz.",
       tablo=dict(yuk=12, gen=["40mm","","","","" ], bas=["Bilinen sonuç", "Akım ölçer", "Mermer tozu", "Sudaki iyon", "Asit, baz ya da hiçbiri"], satir=[
        ["<b>S:</b> Kırmızı turnusolü maviye çevirdi.", ("?", "Akım geçer"), ("?", "Değişmez"), ("?", "OH⁻"), ("?", "Baz")],
        ["<b>T:</b> Tuzlu su. İki turnusolün de rengi değişmedi.", "Akım geçiyor.", ("?", "Değişmez"), "Na⁺ ve Cl⁻", ("?", "Hiçbiri")]])),
  dict(t="gorev", no=6, tur="Yanlışı düzelt", k="Yeni işçi Tuncay, “Akım geçiren sıvı asittir.” diyor. Tuncay’ın yanıldığını iki fıçıyı örnek göstererek açıklayınız.", satir=3,
       cev="K ve N fıçıları da akımı geçiriyor ama bunlar bazdır. T fıçısındaki tuzlu su da akımı geçirir, asit de baz da değildir. Akım geçirmek yalnız asitlere özgü değildir; turnusole bakmak gerekir."),
  dict(t="gorev", no=7, tur="Çıkış sorusu", k="Acılık giderme suyundan çıkan zeytinler, bu sıvıdan eser kalmayana kadar yıkanmalıdır. Sevgi, yıkamanın yettiğini hangi testle ve nasıl anlar?", satir=3,
       cev="Son yıkama suyuna kırmızı turnusol batırır. Kâğıt maviye dönüyorsa suda hâlâ baz vardır, yıkama sürer. Rengi değişmiyorsa yıkama yeterlidir."),
 ]],
 ogretmen=[
  ("Uygulama", ["5 dk: Metin ve kartlar okunur. Şeridin üst yarısı ilk rengi, alt yarısı sıvıya değen ucu gösterir.", "10 dk: 1 ve 2. görev grupça.", "10 dk: 3 ve 4. görev; önce bireysel cümle, sonra grup uzlaşısı.", "10 dk: 5–7. görev; 7. görev çıkış yanıtıdır."]),
  ("Güvenlik", "Acılık giderme suyunda sodyum hidroksit vardır, yakıcıdır; sınıfa getirilmez. Gösteri yapacaksanız yalnız sirkeli su, limonlu su ve kalıp sabunlu su ile turnusol kullanınız. Hiçbir sıvı tadılmaz."),
  ("Dikkat", "Hangi grubun asit, hangisinin baz olduğu ancak 3. görevde söylenir; önce kartlar gruplansın. pH değeri bu etkinlikte kullanılmaz."),
  ("Kabul edilen farklı yanıtlar", ["3. görevde “temizlikte kullanılır”, “aşındırır” gibi doğru ek özellikler kabul edilir.", "7. görevde “kayganlık kalmayınca” yanıtı doğru bir özelliğe dayanır, ama çıplak elle denemenin güvenli olmadığı söylenir."]),
  ("Olası yanılgılar ve sorulacak soru", ["“Mavi turnusol değişmediyse sıvı bazdır.” Sorunuz: P fıçısında da değişmedi, P baz mı?", "“Bazlar akımı iletmez.” Sorunuz: K kartındaki akım ölçer ne gösteriyor?", "“Asit yalnız tehlikeli sıvıdır.” Sorunuz: Zeytin salamurası hangi grupta?"]),
  ("İsteğe bağlı puanlama", "Gruplama, kuralı yazma ve sınama için 1–3 puan; toplam 9 puan."),
  ("Destek", "Kartların başlığına asitler için kırmızı, bazlar için mavi nokta koydurunuz; şemaya yalnız anahtar sözcük yazılabilir."),
  ("Zenginleştirme", "Yalnız mavi turnusolü olan biri asit, baz ve arı suyu nasıl ayırır? (Kâğıdı önce asitle kırmızıya çevirir, sonra öteki iki sıvıda dener: Maviye çeviren bazdır.)"),
  ("Dayanak", "Program F.8.4.4.1. İşletme, kişiler ve kartlar kurgudur. Yeşil zeytinin sodyum hidroksitli suda bekletilip yıkanması ve salamurada laktik asit oluşması, uygulanan bir sofralık zeytin yöntemidir."),
 ])
E["istem"] = {"F.8.4.4.1_E2_G1": "Interior of a small table-olive workshop. Exactly six blue plastic barrels stand in one row against a stone wall, their open tops filled with bright green olives in liquid. In front of them a woman wearing a white coat, blue gloves, hair net and safety glasses stands at a small table; she holds a pair of tweezers with one thin paper strip whose upper half is blue and whose lower half is red. On the table: one glass beaker with slightly cloudy liquid, a small wooden crate of fresh green olives with a few leaves. Horizontal 16:9. Clean flat vector-style educational illustration, soft natural colors, crisp outlines. No text, no letters, no numbers, no watermark. Do NOT draw any empty box, frame or blank band; the picture fills the whole width."}
