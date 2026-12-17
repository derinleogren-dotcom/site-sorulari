export const meta = {
  name: 'osym-dizgi-analizi',
  description: 'ÖSYM TYT kitapçıklarından (2018–2021, 2026) yazım ve dizgi kurallarını çıkar; sentezle; mevcut Ferrum standartlarıyla karşılaştır; kör doğrula',
  phases: [{ title: 'İnceleme' }, { title: 'Sentez' }, { title: 'Doğrulama' }, { title: 'Son' }],
}
const O = '/home/user/femily/osym'
const R = '/Users/ykp/Desktop/FeWrite'
const PDF = {
  2018: '/root/.claude/uploads/2300cc99-d5a4-5201-961d-d14c1e0fbaa2/031ccfd0-TYT_01072018-2.pdf',
  2019: '/root/.claude/uploads/2300cc99-d5a4-5201-961d-d14c1e0fbaa2/7da5bc6e-tyt_yks_2019_web.pdf',
  2020: '/root/.claude/uploads/2300cc99-d5a4-5201-961d-d14c1e0fbaa2/678af088-tyt_yks_2020.pdf',
  2021: '/root/.claude/uploads/2300cc99-d5a4-5201-961d-d14c1e0fbaa2/eb44fb7e-tyt_yks_2021.pdf',
  2026: '/root/.claude/uploads/2300cc99-d5a4-5201-961d-d14c1e0fbaa2/8721a83f-2026_TYT_.pdf',
}
const KANIT = { type: 'object', properties: { yil: { type: 'string' }, sayfa: { type: 'number' }, soru: { type: 'string' }, alinti: { type: 'string' } }, required: ['yil', 'sayfa', 'alinti'] }
const KURAL = { type: 'object', properties: {
  alan: { type: 'string', enum: ['kok', 'giris', 'oncul', 'secenek', 'olumsuz', 'vurgu', 'birim_simge', 'tablo', 'grafik_gorsel', 'sayfa_duzen', 'numaralama', 'noktalama', 'dil', 'cevap_dagilimi', 'diger'] },
  kural: { type: 'string' }, sayi: { type: 'number' }, istisna: { type: 'string' }, kanitlar: { type: 'array', items: KANIT } }, required: ['alan', 'kural', 'sayi', 'kanitlar'] }
const INC = { type: 'object', properties: {
  yil: { type: 'string' }, bolum: { type: 'string' }, bakilan_sayfa: { type: 'array', items: { type: 'number' } },
  kurallar: { type: 'array', items: KURAL },
  kok_kaliplari: { type: 'array', items: { type: 'object', properties: { kalip: { type: 'string' }, sayi: { type: 'number' }, ornek: { type: 'string' } }, required: ['kalip', 'sayi'] } },
  secenek_dizilimi: { type: 'array', items: { type: 'object', properties: { bicim: { type: 'string' }, sayi: { type: 'number' }, ne_zaman: { type: 'string' } }, required: ['bicim', 'sayi'] } },
  cevaplar: { type: 'array', items: { type: 'object', properties: { soru: { type: 'string' }, harf: { type: 'string' }, emin: { type: 'number' } }, required: ['soru', 'harf'] } },
  not: { type: 'string' } }, required: ['yil', 'bolum', 'kurallar', 'kok_kaliplari', 'secenek_dizilimi', 'not'] }

const ORTAK = `Bu iş bulut makinesinde: _host KULLANMA. Dosya değiştirme, yalnız oku. Her şey Türkçe.
Kaynak: ÖSYM TYT soru kitapçığı. Sayfa görüntüleri (110 dpi PNG): ${O}/<yıl>/g-NN.png (NN iki haneli sayfa no). Metin dökümü (konum + ** kalın değil! Bu PDF'lerde yazı tipi kalınlığı metinde KODLANMAMIŞ; kalınlığı yalnız GÖRÜNTÜDEN anla. __ ile işaretli kısımlar PDF'te altı çizgi olarak tespit edilmiş çizgilerdir): ${O}/<yıl>/sNN.txt.
Görüntüyü Read ile aç ve dikkatle bak: hangi parçalar kalın (bold), hangileri altı çizili, italik; seçenek harfleri (A) B) …) kalın mı normal mi; öncül numaraları (I. II. III.) nasıl; giriş cümlesi, soru kökü, öncüller, seçenekler arasındaki boşluk ve hizalama; seçeneklerin dizilimi (tek sütun / 2 / 3 sütun / 3+2 vb.) ve hangi durumda hangisi; tablo, grafik, birim, kimyasal formül, alt-üst simge yazımı; olumsuz kelimelerin (değildir, yanlıştır, olamaz, yoktur, hangisi … değildir, ulaşılamaz…) biçimi; "Buna göre," kullanımı; kökte soru işareti; "I, II ve III" yazımı; sayfa düzeni (iki sütun, ayırıcı çizgi, soru no konumu). Her kural için SAYI ver (kaç soruda gördün) ve en az 2 kanıt (yıl, sayfa, soru no, kısa alıntı). Gözlemediğin şeyi kural yazma; emin olmadığını "istisna/not" alanına yaz.`

function incele(yil, bolum, sayfalar) {
  const kaynak = yil === '2021'
    ? `2021 kitapçığının görüntüleri hazırlanamadı (poppler yazı tiplerini çizemiyor). PDF'i doğrudan Read ile pages parametresiyle aç: ${PDF[2021]} (en çok 20 sayfa/çağrı). Açılmazsa ya da yazılar eksik görünüyorsa bunu not'a yaz ve yalnız görebildiğini raporla; uydurma.`
    : `Bakılacak sayfalar: ${sayfalar.join(', ')} (görüntüler ${O}/${yil}/g-NN.png; metin ${O}/${yil}/sNN.txt).`
  const fen = bolum === 'Fen'
  return `ÖSYM ${yil} TYT kitapçığında ${fen ? 'FEN BİLİMLERİ testinin (fizik, kimya, biyoloji; KİMYA sorularına ayrıca dikkat) bütün sayfalarını' : 'Türkçe, Sosyal Bilimler ve Matematik testlerinden örnek sayfaları (dizgi ve kök yazımı kuralları için)'} incele ve yazım/dizgi kurallarını çıkar.
${ORTAK}
${kaynak}
${fen ? 'Fen testindeki 20 sorunun her birini çöz ve cevaplar dizisinde {soru: "<no>", harf, emin (0–1)} ver (cevap harfi dağılımı için; kitapçıkta anahtar yok).' : 'Türkçe testinde olumsuz kök ve vurgu biçimleri çok; bunları say. Cevap çözmen gerekmez.'}
Kök kalıplarını (soru cümlesinin kalıbı: "… hangisidir?", "… hangileri doğrudur?", "Buna göre, … hangisi …?", "… yargılarından hangileri kesinlikle doğrudur?" vb.) sayılarıyla listele. Seçenek dizilimlerini sayılarıyla listele.`
}

phase('İnceleme')
const ISLER = [
  ['2018', 'Fen', [33, 34, 35, 36, 37, 38, 39, 40, 41]], ['2019', 'Fen', [34, 35, 36, 37, 38, 39, 40, 41, 42]],
  ['2020', 'Fen', [35, 36, 37, 38, 39, 40, 41, 42, 43]], ['2026', 'Fen', [36, 37, 38, 39, 40, 41, 42, 43, 44]],
  ['2021', 'Fen', []],
  ['2018', 'Genel', [2, 3, 4, 5, 8, 9, 14, 15, 20, 21, 26, 27]], ['2026', 'Genel', [2, 3, 4, 5, 9, 10, 15, 16, 22, 23, 28, 29]],
  ['2019', 'Genel', [3, 4, 6, 10, 16, 22, 28]], ['2020', 'Genel', [3, 4, 6, 10, 16, 22, 28]],
]
const inc = (await parallel(ISLER.map(([y, b, s]) => () => agent(incele(y, b, s), { label: `incele:${y}:${b}`, phase: 'İnceleme', schema: INC })))).filter(Boolean)
log(`İnceleme: ${inc.length}/${ISLER.length} rapor`)

phase('Sentez')
const SENT = { type: 'object', properties: {
  kurallar: { type: 'array', items: { type: 'object', properties: { kod: { type: 'string' }, alan: { type: 'string' }, kural: { type: 'string' }, sayi: { type: 'string' }, kanit: { type: 'string' }, ferrum_durum: { type: 'string', enum: ['uyuyor', 'aykiri', 'eksik', 'belirsiz'] }, ferrum_kanit: { type: 'string' }, uygulama: { type: 'string' } }, required: ['kod', 'alan', 'kural', 'kanit', 'ferrum_durum', 'uygulama'] } },
  dosya: { type: 'string' }, not: { type: 'string' } }, required: ['kurallar', 'dosya', 'not'] }
const sent = await agent(`ÖSYM TYT kitapçıklarından çıkarılmış ham dizgi/yazım gözlemlerini birleştir ve FeWrite/Ferrum standartlarıyla karşılaştır.
Ham raporlar (${inc.length} ajan): ${JSON.stringify(inc)}
1) Aynı kuralı birleştir; yıllar arası tutarlılığı (kaç yıl, kaç soru) yaz; yıllara göre değişen kuralı ayrıca belirt (2026 en güncel). Çelişkili gözlemde görüntüyü kendin aç (${O}/<yıl>/g-NN.png) ve karar ver.
2) Kod ver: ÖY-K (kök), ÖY-G (giriş/öncül), ÖY-S (seçenek), ÖY-V (vurgu: kalın/altı çizili/olumsuz), ÖY-B (birim/simge/formül), ÖY-T (tablo/grafik/görsel), ÖY-D (sayfa düzeni), ÖY-C (cevap dağılımı: Fen çözümlerinden harf sayıları, her test için en çok/en az harf; ardışık aynı harf).
3) Mevcut Ferrum standartlarını Mac'ten oku ("_host": "yakup-macbook-pro"): ${R}/standart/Dizgi_Standardi.md, ${R}/standart/Soru_Tipleri_Yazim_Standardi.md (Bölüm 0), ${R}/skills/soru-motoru/references/Tip_Katalogu.md (kök kalıpları), ${R}/standart/Test_Yapisi_Standardi.md (A1–A10, cevap dağılımı), ve havuz sayfasının CSS'i ${R}/soru-havuzu/kaynak/app.html (satır 75–110 ve 215–260: .kok, .secenek .h, .dz11-*; soru kartı oluşturan fonksiyon ~4150–4300). Ayrıca havuzdan örnek: ${R}/soru-havuzu/taslak/konu/9-1-1/sorular.json ilk 15 soru (on, ks, onc, sec alanları; kalın/altı çizili işaretleri ** ve __ ile yazılır). Her ÖSYM kuralı için ferrum_durum (uyuyor/aykırı/eksik/belirsiz) ve kanıtı yaz.
Kullanıcının gözlemi (ekran görüntüsü): havuz sayfasında seçenek harfleri kalın görünüyor; öncüllü soruda giriş ("Kimyanın alt disiplinleriyle ilgili,") normal, kök kalın; olumsuz kelimelerin altı çizili değil. Kullanıcı ÖSYM'de bunların farklı olduğunu söylüyor — kanıtla doğrula ya da düzelt.
4) uygulama alanı: bu kural havuza nasıl uygulanır — (a) yalnız görüntüleme (app.html CSS/şablon), (b) veri dönüşümü (sorular.json/js metinlerinde ** __ işaretleri, kök kalıbı değişimi — otomatik betikle mi, soru soru elle mi), (c) yazım standardı/skill kuralı (yeni sorular için), (d) PDF dizgisi (ferrum_dizgi.py).
5) Belgeyi bulutta yaz: ${O}/OSYM_Yazim_ve_Dizgi_Kurallari.md — başlık, kaynak (5 kitapçık, hangi sayfalar), kural tablosu (kod, kural, sıklık, kanıt), cevap dağılımı tablosu, kök kalıpları sıklık tablosu, seçenek dizilim tablosu, Ferrum ile fark listesi ve uygulama planı. Tüm metin Türkçe; uydurma yok; 2021 görülemediyse yaz.`, { label: 'sentez', phase: 'Sentez', schema: SENT })

phase('Doğrulama')
const VER = { type: 'object', properties: { kararlar: { type: 'array', items: { type: 'object', properties: { kod: { type: 'string' }, karar: { type: 'string', enum: ['dogru', 'duzelt', 'yanlis'] }, kanit: { type: 'string' }, duzeltme: { type: 'string' } }, required: ['kod', 'karar', 'kanit'] } } }, required: ['kararlar'] }
const ks = sent ? sent.kurallar : []
const yarim = [ks.filter((_, i) => i % 2 === 0), ks.filter((_, i) => i % 2 === 1)]
const dog = (await parallel(yarim.map((parca, i) => () => agent(`Bağımsız denetçisin (Femily: Argon-Denetim rolü, ${R}/skills/femily/ajanlar/argon-denetim.md — Mac'ten "_host": "yakup-macbook-pro" ile oku). Aşağıdaki ÖSYM dizgi kurallarının her birini ÇÜRÜTMEYE çalış: kitapçık sayfa görüntülerini kendin aç (${O}/<yıl>/g-NN.png; yıllar 2018, 2019, 2020, 2026; Fen sayfaları sonlarda, Türkçe başta) ve en az 3 farklı sayfada kontrol et. Özellikle kalın/normal ve altı çizili iddialarına, seçenek harflerinin kalınlığına, öncüllü sorularda giriş cümlesinin biçimine, kök kalıplarının sıklığına bak. ferrum_durum iddiasını da Mac'teki dosyadan kontrol et.
${ORTAK}
Kurallar: ${JSON.stringify(parca)}
Her kural için karar: dogru | duzelt (doğru hâlini yaz) | yanlis (kanıtla).`, { label: `dogrula:${i + 1}`, phase: 'Doğrulama', schema: VER })))).filter(Boolean)

phase('Son')
const son = await agent(`${O}/OSYM_Yazim_ve_Dizgi_Kurallari.md belgesini denetçi kararlarına göre son hâline getir: "yanlis" kuralları çıkar, "duzelt" kurallarını düzelt, her kurala "doğrulandı" sütunu ekle. Kararlar: ${JSON.stringify(dog)}. Bulutta yaz (_host yok). Son kural listesini JSON olarak da ${O}/osym_kurallar.json dosyasına yaz. Döndür: kısa özet (Türkçe): kaç kural, en önemli 10 fark (Ferrum'a aykırı olanlar), uygulama planı maddeleri.`, { label: 'son', phase: 'Son' })
return { inceleme: inc.length, kural: ks.length, dogrulama: dog, son }
