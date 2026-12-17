export const meta = {
  name: 'femily-kaynak-etiketi',
  description: 'Femily: Kobalt her soruya KE etiketi ve konuya KP kapsama yazar; Rodyum bağımsız denetler (yazmaz); bulgular Kobalt\'a döner, Rodyum yeniden bakar',
  phases: [{ title: 'Kobalt' }, { title: 'Rodyum' }, { title: 'Revizyon' }],
}
const KOK = '/Users/ykp/Desktop/FeWrite/soru-havuzu/revizyon/kaynak-etiketi/v1'
const ORTAK = `Ortam: Projedeki dosyalar kullanıcının Mac'inde. Bütün Bash, Read, Write, Edit çağrılarına "_host": "yakup-macbook-pro" ekle ve mutlak yol kullan. Mac'te pdftotext yok; kaynak metinleri hazır. Mac zsh kullanır; uzun işler için python3 betiği yaz.
Kaynak metinleri (sayfa başlıkları BASILI sayfa numarasıdır, etikete bu numara yazılır): ${KOK}/_kaynak/meb9_basili.txt, meb10_basili.txt, meb11_basili.txt, mebi9_basili.txt, mebi10_basili.txt (MEBİ 11 yok), program_basili.txt (öğretim programı). Başlık örneği: "===== MEB 9 s. 114 (PDF 115) =====" → etikette "MEB 9 s. 114". grep -n ile ara, sonra ilgili sayfayı sed -n ile oku.
Kurallar (standart/Mufredat_ve_MEB_Mantigi.md §4, KE1–KE5, KP1–KP5):
- Etikette YALNIZ MEB ders kitabı, MEBİ ve öğretim programı anılır. Ferrum, Orbital, Oktet, Bilgi Sarmal, Palme, Apotemi ya da herhangi bir piyasa yayını HİÇBİR ZAMAN yazılmaz. OGM Materyal'e erişimimiz yok; anma.
- Biçim: "<kaynak> s. <basılı sayfa> · <bölüm ve numara>[/<soru no>] [ve s. … · …] — <ilişki>". İlişki: benzeri (aynı soru kalıbı), ölçer (etkinliğin, kontrol noktasının ya da konu sayfasının kazandırdığını), uyarlaması (aynı olay ya da veri, yeni soru), devamı (aynı deney, yeni koşul). Örnekler: "MEB 9 s. 133 · Kontrol Noktası 2.3/2 ve s. 219 · Ölçme ve Değerlendirme 15 — benzeri" · "MEB 9 s. 127 · Etkinlik 2.6 — ölçer" · "MEBİ 9 s. 193 · ortak elektron çiftleri — ölçer".
- Sayfayı açıp görmeden yazma; uydurma sayfa kesinlikle yok.
- HİÇBİR ETİKET BOŞ YA DA "karşılığı yok" OLMAZ (kullanıcı kararı). MEB ve MEBİ'de karşılık bulunamazsa etikete sorunun öğretim programındaki DAYANAĞI yazılır: program metninde (program_basili.txt) kazanımı ve alt maddeyi aç, sorunun neden bu konuya konduğunu gösteren alt madde içeriğini kısaca yaz. Biçim: "Program KİM.9.2.1 b · <alt maddenin bu soruyla ilgili içeriği, programdaki ifadeye yakın> — dayanak". Örnek: "Program KİM.9.2.1 b · metallerin işlenebilirlik ve iletkenliğinin metalik bağ modeliyle açıklanması — dayanak". "karşılığı yok", "bulunamadı", "kaynakta yok" gibi ifadeler YASAK.
- Mümkün olduğunca en somut karşılığı bul: önce aynı kalıptaki resmî soru (Kontrol Noktası, Ölçme ve Değerlendirme, MEBİ testleri/Değerlendiriyorum), yoksa etkinlik, yoksa konu anlatım sayfası (ölçer).
- Asıl havuz dosyalarına (soru-havuzu/taslak, soru-havuzu/kaynak, denemeler.json) ve ORTAK_GUNLUK.md'ye DOKUNMA; git kullanma; yalnız sana verilen çıktı dosyasını yaz. Alt ajan çalıştırma. Tüm metin Türkçe.`

const OZET = { type: 'object', properties: {
  grup: { type: 'string' }, soru: { type: 'number' }, etiketli: { type: 'number' },
  karsiliksiz: { type: 'number' }, kapsama_madde: { type: 'number' }, karsilanmayan: { type: 'number' },
  not: { type: 'string' } }, required: ['grup', 'soru', 'etiketli', 'karsiliksiz', 'kapsama_madde', 'karsilanmayan', 'not'] }
const DOG = { type: 'object', properties: {
  grup: { type: 'string' }, bakilan: { type: 'number' }, duzeltilen: { type: 'number' },
  eksik_id: { type: 'number' }, yasak_ad: { type: 'number' }, karar: { type: 'string', enum: ['tamam', 'sorunlu'] },
  not: { type: 'string' } }, required: ['grup', 'bakilan', 'duzeltilen', 'eksik_id', 'yasak_ad', 'karar', 'not'] }

function yaz(g) {
  const konu = g.split('-').length === 3
  const girdi = g === '9-3-1'
    ? `Sorular: /Users/ykp/Desktop/FeWrite/soru-havuzu/revizyon/9-3/v1/konu/9-3-1/sorular.json ve baglamlar.json (revizyon sürümü; anahtar "9-3-1/<id>"). Hazır kaynak haritası: /Users/ykp/Desktop/FeWrite/soru-havuzu/revizyon/9-3/v1/KAYNAK_HARITASI.md — kullan ama sayfaları basılı numarayla yeniden doğrula. 169–172'nin etiketleri hazır ve doğrulanmış: 169 "MEB 9 s. 114 · Görsel 2.4 ve Kontrol Noktası 2.1 — ölçer", 170 "MEBİ 9 s. 189 · Uyarı (iyonların yeri sabittir, yeni tanecik oluşmaz) — ölçer".`
    : `Sorular: ${KOK}/_girdi/${g}.json — {"<anahtar>": {"soru": {...}, "baglam": {...}|null, "yer": ...}}. Anahtarların HEPSİ etiketlenecek.`
  const kapsama = konu
    ? `2) KP1 kapsama tablosu: sorulardaki kaz alanından konunun kazanım(lar)ını bul. Program metninde kazanımın alt maddelerini (a, b, c…) oku. MEB ve MEBİ kitaplarında bu kazanıma ait BÜTÜN resmî soruları listele: MEB'deki etkinlik soruları, Kontrol Noktaları, tema sonu Ölçme ve Değerlendirme maddeleri; MEBİ'deki Değerlendiriyorum/Öğrendiklerim/test soruları. Her madde: kaynak (KE biçiminde sayfa ve no), biçim (çoktan seçmeli/D-Y/eşleştirme/açık uçlu/tablo tamamlama…), ölçtüğü iş (kısa), karşılayan havuz soruları (anahtarlar). Bir madde, aynı bilgi ve beceriyi ölçen bir havuz sorusu varsa karşılanmış sayılır; o sorunun etiketi o maddeyi anmalı. Karşılanmayan maddeler için kısa yeni soru önerisi yaz (kopya değil, yeni olay/veri).`
    : `2) Bu bir bölüm/deneme grubudur: kapsama tablosu yazma ("kapsama": [], "karsilanmayan": []). Her sorunun kaz alanına göre ilgili kitap sayfasını bul.`
  return `Sen Femily sisteminde KOBALT'sın. Önce rol dosyanı oku ve uy: /Users/ykp/Desktop/FeWrite/skills/femily/ajanlar/kobalt.md (kartın: /Users/ykp/Desktop/FeWrite/standart/Femily_Yayin_Sistemi.md).
Ferrum Yayınları kimya soru havuzunda "${g}" grubunun her sorusuna öğretmen için kaynak etiketi yazacaksın${konu ? ' ve konunun MEB kapsama tablosunu çıkaracaksın' : ''}.
${ORTAK}
${girdi}
İş:
1) Her soruyu oku (on, ks, öncüller, sec/tb, bağlam metni). Sınıfına göre (9/10/11) ilgili MEB ve MEBİ sayfalarını grep ile bul, sayfayı oku, en uygun KE etiketini yaz.
${kapsama}
3) Çıktıyı python ile yaz: ${KOK}/${g}.json
{"grup": "${g}", "kazanimlar": [...], "etiketler": {"<anahtar>": "<etiket>"}, "kapsama": [{"kaynak": "...", "bicim": "...", "is": "...", "karsilayan": ["<anahtar>"]}], "karsilanmayan": [{"kaynak": "...", "bicim": "...", "is": "...", "oneri": "..."}], "erisilemeyen": ["OGM Materyal"]}
4) Yazdıktan sonra python ile denetle: her anahtar etiketli mi; hiçbir etikette Ferrum/Orbital/Oktet/Bilgi Sarmal/Palme/Apotemi/PDF yok mu; her etiket "MEB ", "MEBİ " ya da "Program " ile başlıyor ve " — " ile bir ilişki (benzeri/ölçer/uyarlaması/devamı/dayanak) taşıyor mu; "karşılığı yok", "bulunamadı", "kaynakta yok" hiçbir etikette geçmiyor mu.
Dosya büyükse parça parça yaz; yarım dosya varsa kaldığın yerden sürdür. Özeti şemaya göre döndür (karsiliksiz = MEB/MEBİ karşılığı olmayıp "— dayanak" ile biten etiket sayısı).`
}

const BUL = { type: 'object', properties: {
  grup: { type: 'string' }, bakilan: { type: 'number' }, eksik_id: { type: 'number' }, yasak_ad: { type: 'number' },
  bulgular: { type: 'array', items: { type: 'object', properties: { anahtar: { type: 'string' }, kural_kodu: { type: 'string' }, kanit: { type: 'string' }, oneri: { type: 'string' }, agirlik: { type: 'string', enum: ['kritik', 'onemli', 'kucuk'] } }, required: ['anahtar', 'kural_kodu', 'kanit', 'oneri', 'agirlik'] } },
  karar: { type: 'string', enum: ['tamam', 'sorunlu'] }, not: { type: 'string' } }, required: ['grup', 'bakilan', 'eksik_id', 'yasak_ad', 'bulgular', 'karar', 'not'] }
function dogrula(g, odak) {
  return `Sen Femily sisteminde RODYUM'sun (bağımsız özgünlük ve kaynak denetçisi). Önce rol dosyanı oku ve uy: /Users/ykp/Desktop/FeWrite/skills/femily/ajanlar/rodyum.md. DOSYA YAZMAZSIN, DÜZELTMEZSİN; yalnız bulgu döndürürsün. Etiketleri Kobalt yazdı; onun gerekçesini görmüyorsun.
${ORTAK}
Etiket dosyası: ${KOK}/${g}.json. Sorular: ${g === '9-3-1' ? '/Users/ykp/Desktop/FeWrite/soru-havuzu/revizyon/9-3/v1/konu/9-3-1/sorular.json' : KOK + '/_girdi/' + g + '.json'}.
${odak ? 'YENİDEN DENETİM: yalnız Kobalt\'ın düzelttiği şu anahtarlara bak: ' + JSON.stringify(odak) + ' — her birinde sayfayı yeniden aç.' : `Yap:
a) python ile: sorulardaki her anahtar etiketli mi (eksik_id); yasak ad ya da ifade var mı (Ferrum, piyasa yayınları, "PDF", "karşılığı yok", "bulunamadı"); biçim KE3'e uyuyor mu (ilişki: benzeri/ölçer/uyarlaması/devamı/dayanak).
b) Rastgele 20 etiket seç (farklı sayfalardan); her birinde sayfayı kaynak metninde aç: anılan bölüm/numara o sayfada gerçekten var mı, soruyla aynı bilgiyi/beceriyi ölçüyor mu, ilişki sözcüğü doğru mu? "dayanak" etiketlerinde kazanım kodu ve alt madde programda bu içerikle var mı?
c) Kapsama varsa: 6 kapsama satırını ve bütün "karsilanmayan" maddeleri sayfada aç; sayfa/no doğru mu, "karsilayan" sorular gerçekten karşılıyor mu, karşılanmayan madde aslında havuzda karşılanıyor mu? Kitapta bu kazanıma ait olup tabloda hiç olmayan resmî soru var mı (Kontrol Noktası, Ölçme ve Değerlendirme, MEBİ testleri) — kısa tarama; eksikleri bulgu yaz (anahtar: "kapsama").
d) 20 örnekte 4'ten fazla hata varsa bütün etiketleri tara.`}
Her hata ayrı bulgu: {anahtar, kural_kodu (KE2/KE3/KE4/KP1/KP2…), kanit (sayfa ve alıntı), oneri (doğru sayfa/etiket), agirlik}. Karar: bulgu yoksa ya da yalnız küçükse "tamam", değilse "sorunlu".`
}
function duzelt(g, bulgular) {
  return `Sen Femily sisteminde KOBALT'sın. Rol dosyan: /Users/ykp/Desktop/FeWrite/skills/femily/ajanlar/kobalt.md.
${ORTAK}
Bağımsız denetçi Rodyum ${KOK}/${g}.json için şu bulguları yazdı: ${JSON.stringify(bulgular)}.
Her bulguda sayfayı yeniden aç; haklıysa düzelt, haksızsa kanıtla reddet. Yalnız bu dosyayı (${KOK}/${g}.json) python ile güncelle; bulgusuz etiketlere dokunma. Sonra eksik/yasak ifade denetimini yeniden çalıştır.
Döndür: duzeltilen (anahtar listesi), reddedilen (anahtar + gerekçe).`
}
const DZ = { type: 'object', properties: { duzeltilen: { type: 'array', items: { type: 'string' } }, reddedilen: { type: 'array', items: { type: 'object', properties: { anahtar: { type: 'string' }, gerekce: { type: 'string' } }, required: ['anahtar', 'gerekce'] } } }, required: ['duzeltilen', 'reddedilen'] }

const sonuc = await pipeline(args,
  g => agent(yaz(g), { label: 'kobalt:' + g, phase: 'Kobalt', schema: OZET }),
  (r, g) => agent(dogrula(g), { label: 'rodyum:' + g, phase: 'Rodyum', schema: BUL }).then(d => ({ yaz: r, dog: d })),
  async (x, g) => {
    let tur = 0, dog = x.dog, gecmis = []
    while (dog && dog.bulgular.some(b => b.agirlik !== 'kucuk') && tur < 2) {
      tur++
      const acik = dog.bulgular.filter(b => b.agirlik !== 'kucuk')
      const dz = await agent(duzelt(g, acik), { label: `kobalt:düzelt:${g}#${tur}`, phase: 'Revizyon', schema: DZ })
      gecmis.push({ tur, bulgu: acik.length, dz })
      if (!dz || !dz.duzeltilen.length) break
      dog = await agent(dogrula(g, dz.duzeltilen), { label: `rodyum:yeniden:${g}#${tur}`, phase: 'Revizyon', schema: BUL })
    }
    return { ...x, son: dog, revizyon: gecmis, acik: dog ? dog.bulgular.filter(b => b.agirlik !== 'kucuk').length : null }
  }
)
return sonuc.map((s, i) => ({ grup: args[i], ...(s || { hata: true }) }))
