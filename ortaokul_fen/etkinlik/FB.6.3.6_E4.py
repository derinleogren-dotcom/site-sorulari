SON = " Clean flat vector-style educational illustration, soft natural colors, crisp outlines. No text, no letters, no numbers, no watermark. Do NOT draw any empty box, frame or blank band; the picture fills the whole width."
PLAN = '''<svg viewBox="0 0 600 300" width="150mm"><rect x="4" y="4" width="592" height="292" fill="#fffdf6" stroke="#8a7a55" stroke-width="2"/>
<path d="M150 28c-44 0-66 30-62 62 3 24 16 34 30 42l0 22c-30 6-50 16-56 36l-14 104h204l-10-80 60 20 150 6c12 0 14-26 2-28l-150-14-86-38c-10-6-22-8-34-10v-18c22-10 36-30 34-56-2-30-26-48-68-48z" fill="#f1f1f3" stroke="#aaa" stroke-width="1.6"/>
<ellipse cx="146" cy="66" rx="42" ry="28" fill="#f2a7b5" stroke="#b0566a" stroke-width="2"/><ellipse cx="118" cy="98" rx="17" ry="11" fill="#8fc78f" stroke="#3f7f3f" stroke-width="2"/><ellipse cx="144" cy="108" rx="8" ry="13" fill="#f0c04a" stroke="#9a7410" stroke-width="2"/><rect x="138" y="122" width="12" height="160" rx="6" fill="#b79be0" stroke="#6b4aa0" stroke-width="2"/>
<path d="M150 192L438 222" stroke="#2f6fd0" stroke-width="3.4" stroke-dasharray="9 5" fill="none"/><path d="M150 218L280 222" stroke="#c01f1f" stroke-width="3.4" fill="none"/><path d="M196 88L184 76" stroke="#2f6fd0" stroke-width="3.4"/>
<circle cx="445" cy="223" r="7" fill="#fff" stroke="#222" stroke-width="2"/><rect x="279" y="215" width="26" height="14" rx="5" fill="#d98880" stroke="#8a2f2f" stroke-width="2"/><circle cx="200" cy="92" r="6" fill="#fff" stroke="#222" stroke-width="2"/>
<g font-size="14"><text x="230" y="40">Beyin (pembe)</text><path d="M226 36L188 56" stroke="#555"/><text x="230" y="66">Kulak düğmesi</text><path d="M226 64L207 87" stroke="#555"/><text x="10" y="150">Beyincik</text><text x="10" y="166">(yeşil)</text><path d="M44 137L106 104" stroke="#555"/><text x="230" y="120">Omurilik soğanı (sarı)</text><path d="M226 116L153 109" stroke="#555"/><text x="230" y="152">Omurilik (mor), 20 cm</text><path d="M226 148L152 156" stroke="#555"/><text x="472" y="220">Parmak</text><text x="472" y="236">düğmesi</text><text x="292" y="256" text-anchor="middle">Kol kası</text>
<text x="420" y="34" font-weight="700">İpler</text><path d="M420 48h36" stroke="#2f6fd0" stroke-width="3.4" stroke-dasharray="9 5"/><text x="462" y="53">Mavi: duyu</text><path d="M420 70h36" stroke="#c01f1f" stroke-width="3.4"/><text x="462" y="75">Kırmızı: hareket</text></g></svg>'''
q = lambda s: ("?", s)
E = dict(
 kod="FB.6.3.6", sinif=6, tur="Deney (model kurma ve gözlem)", baslik="İp Cambazını Kim Yönetiyor?", bicim="Model · Grup (4 kişi)", sure="40 dakika",
 kazanim="Sinir sisteminin görevlerini model üzerinde bilimsel olarak gözlemleyebilme",
 amac="Sinir sisteminin modelini kurmak, iletilerin izlediği yolu model üzerinde gözleyip ölçmek.",
 istem={"FB.6.3.6_E4_G1": "A tightrope walker, a woman about thirty in a simple red and white costume, walks along a rope stretched between two wooden poles above an open village square at a traditional Turkish festival. She holds a long horizontal wooden balance pole with both hands, one foot on the rope, the other foot just lifted; her body leans slightly to the left and the pole tilts to the right to keep balance. A wide safety net is stretched under the rope. On the ground at the right, an assistant with a raised hand is calling to her, mouth open. A few spectators below. Side view, landscape 16:9." + SON},
 sayfalar=[[
  dict(t="uyaran", gorsel="FB.6.3.6_E4_G1", en=74, metin="<p>Cambaz Elvan ipin üstünde yürüyor. Dengesini sopasıyla koruyor, düzenli nefes alıyor. Yardımcısının “Dur!” sesini duyunca adım atmıyor. O sırada parmağına sopadan kıymık batıyor ve parmağı bir anda geri çekiliyor.</p><p>Bütün bunları sinir sisteminin hangi bölümü yönetiyor? Modelini kurup iletilerin yolunu izleyeceksiniz.</p>"),
  dict(t="iki", b=[
   dict(t="guv", m=["Makası oturarak kullanınız, uzatırken sapından veriniz.", "Oyun hamurunu ağzınıza götürmeyiniz.", "İpleri boynunuza ya da parmağınıza dolamayınız."]),
   dict(t="mal", m=["A3 kâğıt: 1 adet (yatay)", "Oyun hamuru: pembe, yeşil, sarı, mor", "Mavi ve kırmızı ip: birer metre", "Düğme: 2 adet · Pul ya da küçük boncuk: 1 adet", "Bant, makas, cetvel, kalem"])]),
  dict(t="uyaran", metin=f'<div class="cz">{PLAN}</div>'),
  dict(t="bas", m=["Kâğıda baş, gövde ve tek kol çiziniz. Hamurla beyni, beyinciği, omurilik soğanını ve 20 cm’lik omuriliği yapınız.", "Bir düğmeyi parmağa, ötekini kulağa bantlayınız. Hamurdan kol kasını yapınız.", "Parmaktan omuriliğin ortasına 25 cm mavi ip, omurilikten kol kasına 15 cm kırmızı ip uzatınız.", "Kulaktan beyne kısa bir mavi ip uzatınız.", "Boncuk, taşınan iletidir. Boncuğu iplerin ve omuriliğin üstünde yürütünüz."]),
  dict(t="gorev", no=1, tur="Tahmin et", k="“Parmağa kıymık battı, el çekildi.” ve “Parmak sopadaki pürüzü duydu, Elvan elini bilerek kaydırdı.” Boncuk hangisinde daha kısa yol gider? Tahmininizi nedeniyle yazınız.", satir=2,
       cev="Örnek: Kıymık batınca daha kısa yol gider; çünkü hareket çok ani olur. (Her gerekçeli tahmin kabul edilir.)"),
 ],[
  dict(t="gorev", no=2, tur="Modelde izle ve kaydet", k="Boncuğu her olay için modelde yürütünüz. Olayı yöneten yapıyı ve görevini yazınız.",
       tablo=dict(yuk=13, gen=["58mm", "36mm", "", "30mm"], bas=["Elvan’ın yaşadığı", "Yöneten yapı", "Bu yapının görevi", "İsteyerek mi?"], satir=[
        [("o", "“Dur!” sesini duyup durmaya karar verdi."), ("o", "Beyin"), ("o", "Duyuları değerlendirir, düşünür, karar verir."), ("o", "İsteyerek")],
        ["Sopasını eğip düşmeden dengede kaldı.", q("Beyincik"), q("Dengeyi ve kasların uyumlu çalışmasını sağlar."), ("o", "Büyük oranda kendiliğinden")],
        ["Yürürken nefesi ve kalp atışı sürdü.", q("Omurilik soğanı"), q("Solunum, kalp atışı gibi olayları düzenler."), q("İstemsiz")],
        ["Kıymık batınca parmağı ansızın çekildi.", q("Omurilik"), q("Refleksleri yönetir; beyin ile vücut arasında ileti taşır."), q("İstemsiz (refleks)")]])),
  dict(t="gorev", no=3, tur="Ölç", k="İki yolun uzunluğunu cetvelle ölçünüz.",
       tablo=dict(yuk=11, gen=["34mm", "", "26mm"], bas=["Hareket", "Boncuğun durakları", "Yol (cm)"], satir=[
        ["Kıymık batınca el çekildi", "Parmak → omurilik → kol kası", q("40")],
        ["Elini bilerek kaydırdı", "Parmak → omurilik → beyin → omurilik → kol kası", q("72")]])),
  dict(t="gorev", no=4, tur="Sonuca ulaş", k="Ölçümünüzü kullanarak refleksin neden daha çabuk gerçekleştiğini açıklayınız. Bunun vücuda yararını da belirtiniz.", satir=4,
       cev="Reflekste ileti beyne çıkıp dönmeden omurilikte yanıtlanır; modelde 40 cm, istemli harekette 72 cm yol gidilmiştir. Yol kısa olduğu ve karar beklenmediği için el çabuk çekilir, zarar görme olasılığı azalır."),
  dict(t="gorev", no=5, tur="Ayır", k="Modelin parçalarını iki gruba ayırınız.<br><span style='font-weight:400'>Beyin · mavi ipler · omurilik · beyincik · kırmızı ip · omurilik soğanı</span>",
       tablo=dict(yuk=15, gen=["50%", "50%"], bas=["Merkezî sinir sistemi", "Çevresel sinir sistemi"], satir=[[q("Beyin, beyincik, omurilik soğanı, omurilik"), q("Mavi ipler (duyu sinirleri), kırmızı ip (hareket siniri)")]])),
  dict(t="gorev", no=6, tur="İpi kes, gözle", k="Kol kasına giden kırmızı ipi modelden çıkarınız. Parmağına kıymık batan Elvan’da ne değişir, ne aynı kalır? Yazınız.", satir=3,
       cev="Elini çekemez, çünkü kasa hareket iletisi gitmez. Duyu iletisi beyne ulaştığı için acıyı yine duyar."),
 ],[
  dict(t="gorev", no=7, tur="Hata kaynağını bul", k="Bir grup, kıymık batması için 72 cm ölçmüş. Grubun boncuğu nerede yanlış yürüttüğünü ve doğrusunu yazınız.", satir=4,
       cev="Boncuğu omurilikten beyne çıkarıp geri indirmiştir. Refleksin yanıtı omurilikte verilir; boncuk parmaktan omuriliğe gelip doğrudan kol kasına gitmelidir."),
  dict(t="gorev", no=8, tur="Modelin sınırını bul", k="Modeliniz gerçek sinir sisteminden hangi yönleriyle farklı? İki fark yazınız.", satir=5,
       cev="Örnek: Gerçekte binlerce sinir bütün vücuda dağılır, modelde üç ip var. İletiyi elimizle yürüttük, gerçekte saniyenin çok küçük bir bölümünde kendiliğinden gider. Beyin ile omurilik kafatası ve omurgayla korunur, modelde koruma yok."),
  dict(t="gorev", no=9, tur="Benzetme kur", k="Sinir sistemini bir gösteri ekibine benzetip çiziniz. Dört yapıya birer görevli bulup nedenini yanına yazınız.", kutu=80,
       cev="Örnek: Beyin yönetmendir, karar verir. Beyincik denge antrenörüdür. Omurilik soğanı makine dairesindeki görevlidir, nefes ve kalbi sürekli çalıştırır. Omurilik hem haberci hem hızlı güvenlik görevlisidir. Sinirler telsizlerdir."),
  dict(t="rubrik", m=[["Model", "Yapıların çoğu eksik ya da yanlış yerde", "Bir yapı eksik ya da yanlış yerde", "Bütün yapılar ve ipler doğru yerde"], ["Yapı ve görev", "Bir eşleştirme doğru", "İki eşleştirme doğru", "Üç yapı ve görevi doğru"], ["Ölçüm ve sonuç", "Ölçüm yok", "Ölçüm var, açıklama eksik", "Refleks ölçümle açıklanmış"], ["Benzetme", "Görevlerle ilgisiz", "İki ya da üç yapı uygun", "Dört yapı da görevine uygun"]]),
 ]],
 ogretmen=[
  ("Süreç bileşenleri", "a) özellikleri tanımlama (2, 5), b) model üzerinde inceleme (kurulum, 3, 6), c) görevleri açıklama (2, 4, 9)."),
  ("Hazırlık ve süre", ["İpleri 25 cm ve 15 cm kesip dağıtırsanız kurulum 12 dakikada biter.", "Kurulum ve 1. görev 15 dk, 2–6. görev 15 dk, 7–9. görev 10 dk. Süre yetmezse 9. görev eve verilir.", "Beş grup için: 5 A3 kâğıt, 5 takım hamur, 5’er metre mavi ve kırmızı ip, 10 düğme, 5 boncuk."]),
  ("Beklenen ölçüm", "Refleks: 25 + 15 = 40 cm. İstemli: 25 + 16 + 16 + 15 = 72 cm (omuriliğin ortasından beyne yaklaşık 16 cm). Omurilik ile beyin arası gruba göre birkaç santimetre değişir; istemli yolun uzun olması değişmez."),
  ("Malzeme yoksa", "Kâğıt üstündeki planı büyütüp renkli kalemle çizdiriniz; boncuk yerine parmak kullanılır. 3. görevin kırmızı değerleri hazır veridir."),
  ("Kabul edilen farklı yanıtlar", ["2. görev: Omurilik soğanı için “yutma, öksürme” de yazılabilir.", "6. görev: “Acıyı duyar ama elini kıpırdatamaz.” yeterlidir."]),
  ("Olası yanılgılar ve sorulacak soru", ["“Her hareketin emrini beyin verir.” Sorunuz: Kıymık batınca boncuk beyne çıktı mı?", "“Refleks sırasında acı hiç duyulmaz.” Sorunuz: Duyu iletisi omurilikte biter mi, yoksa beyne de gider mi?", "“Omurilik ile omurga aynı şeydir.” Sorunuz: Modelde omuriliği koruyan kemik nerede?"]),
  ("Puanlama", "Dört ölçüt, her biri 1–3 puan. Not = toplam ÷ 12 × 100."),
  ("Destek", "2. görevde yapı adlarını karışık sırayla tahtaya yazınız; öğrenci yalnız eşleştirsin."),
  ("Zenginleştirme", "Modele bacak ekleyip yeni bir refleks (diz kapağı refleksi) için boncuğun yolunu göstersinler."),
  ("Atık", "Hamur kutusuna, ipler ve düğmeler gelecek yıl için zarfa konur."),
  ("Dayanak", "Program FB.6.3.6. Elvan’ın öyküsü ve örnek ölçümler kurgudur. Beynin ayrıntılı yapısına ve sinir hücresine girilmez. Refleks çoğu zaman öğrenilmeden olur; ileti ayrıca beyne de ulaşır."),
 ])
