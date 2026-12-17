export const meta = {
  name: 'femily-hatti',
  description: 'Femily: bağımsız denetim kurulu (Platin, Titrasyon-Denetim, Argon-Denetim, Rodyum, Prizma) + Codex kör çözümü, tartışma, revizyon ve yeniden denetim',
  whenToUse: 'Ferrum soru, bağlam seti, konu anlatımı ya da görsel bağımsız denetlenecek ya da bulgulu içerik düzeltilecekse',
  phases: [{ title: 'Paket' }, { title: 'Kurul' }, { title: 'Tartışma' }, { title: 'Revizyon' }, { title: 'Yeniden denetim' }, { title: 'Kapı' }],
}
// args: {
//   ad: 'B1-pilot',                         // iş adı (klasör adı)
//   sorular: '/Users/.../sorular.json',     // Mac yolu: soru dizisi
//   baglamlar: '/Users/.../baglamlar.json', // Mac yolu (isteğe bağlı)
//   idler: [169,170],                       // denetlenecek soru id'leri
//   gorseller: ['/home/user/...pdf'],       // isteğe bağlı: Prizma'nın bakacağı PDF/PNG (bulut ya da Mac yolu)
//   cikti: '/Users/.../revizyon/.../femily/B1-pilot', // Mac: rapor ve (kip duzelt ise) düzeltilmiş kopya
//   kurul: ['platin','titrasyon-denetim','argon-denetim','rodyum','prizma'],
//   codex: true,                            // Codex kör çözümü ve tartışma (yalnız bulut oturumunda)
//   kip: 'denetim' | 'duzelt',              // duzelt: bulgular sahibine gider, kopya düzeltilir, yeniden denetlenir
//   tur: 3,                                 // en çok revizyon turu
//   havuz: '/Users/.../sorular.json',       // isteğe bağlı: sızıntı/tekrar karşılaştırması için aynı ÖÇ'nin öteki soruları (Rodyum, Titrasyon-Denetim)
//   onceki_bulgular_dosya: '/home/user/...json', // isteğe bağlı: aynı içerik bulut dosyasından
//   onceki_bulgular: [...]                  // isteğe bağlı: önceki denetimden açık bulgular (BULGU biçimi); revizyona kurulunkilerle birlikte girer
// }
const A = args
const MAC = 'yakup-macbook-pro'
const ROL = n => `/Users/ykp/Desktop/FeWrite/skills/femily/ajanlar/${n}.md`
const BULUT = `/home/user/femily/is/${A.ad}`
const KURUL = A.kurul || ['platin', 'titrasyon-denetim', 'argon-denetim', 'rodyum', 'prizma']
const ORTAM = `Ortam: proje dosyaları kullanıcının Mac'inde; Mac'teki her Bash/Read/Write/Edit çağrısına "_host": "${MAC}" ekle, mutlak yol kullan. Bulut yolları (/home/user/...) için _host ekleme. Alt ajan açma.`

const BULGU = { type: 'object', properties: {
  ajan: { type: 'string' }, kural_kodu: { type: 'string' }, soru: { type: 'string' }, alan: { type: 'string' },
  kanit: { type: 'string' }, oneri: { type: 'string' }, agirlik: { type: 'string', enum: ['kritik', 'onemli', 'kucuk'] } },
  required: ['ajan', 'kural_kodu', 'soru', 'kanit', 'oneri', 'agirlik'] }
const DENETIM = { type: 'object', properties: {
  cozumler: { type: 'array', items: { type: 'object', properties: { soru: { type: 'string' }, cevap: { type: 'string' }, emin: { type: 'number' }, gerekce: { type: 'string' } }, required: ['soru', 'cevap', 'gerekce'] } },
  bulgular: { type: 'array', items: BULGU },
  bakilanlar: { type: 'string', description: 'neye bakıldı, neye bakılamadı' } }, required: ['bulgular', 'bakilanlar'] }

// 1) Cevapsız paket: anahtar yalnız akışta kalır, denetçilere gitmez.
phase('Paket')
const pk = await agent(`${ORTAM}
Femily'nin paket hazırlayıcısısın. python3 ile (Mac'te) ${A.sorular}${A.baglamlar ? ' ve ' + A.baglamlar : ''} dosyalarından id'si ${JSON.stringify(A.idler)} olan soruları al.
1) CEVAPSIZ paketi YALNIZ şu betikle üret (elle paket yazma, alan ekleme/çıkarma yapma): python3 /Users/ykp/Desktop/FeWrite/standart/araclar/kor_paket.py <sorular.json> <baglamlar.json ya da -> <id,id,...> ${A.cikti}/paket.json — betik yalnız öğrencinin gördüğü alanları beyaz listeyle geçirir, os kodunu secenek olarak açar ve anahtarı stdout'a yazar. Betik hata verirse düzeltme yapma, hatayı not'a yaz ve dur. Sonra Mac'teki paket.json'ı bulutta (_host'suz) ${BULUT}/paket.json olarak AYNEN kopyala (mkdir -p; md5 karşılaştır).
2) Anahtarı yalnız döndür (dosyaya yazma): her soru için {soru: "<id>", c: "<harf>", cz: "<çözüm>"}.${A.onceki_bulgular_dosya ? `\n3) Bulutta (_host'suz) ${A.onceki_bulgular_dosya} JSON dosyasını oku ve dizisini olduğu gibi "onceki" alanında döndür (denetçilere gitmez).` : ''}`,
  { label: 'paket', phase: 'Paket', effort: 'low', schema: { type: 'object', properties: {
    anahtar: { type: 'array', items: { type: 'object', properties: { soru: { type: 'string' }, c: { type: 'string' }, cz: { type: 'string' } }, required: ['soru', 'c'] } },
    sayi: { type: 'number' }, onceki: { type: 'array', items: BULGU } }, required: ['anahtar', 'sayi'] } })
const ANAHTAR = Object.fromEntries(pk.anahtar.map(x => [String(x.soru), x]))

function kurulIstemi(ad, idler) {
  return `${ORTAM}
Önce rol dosyanı oku ve ona harfiyen uy: ${ROL(ad)} (bağımsız denetçisin; dosya yazmazsın). Sonra /Users/ykp/Desktop/FeWrite/standart/Femily_Yayin_Sistemi.md içinde kendi kartını ve §5'i, /Users/ykp/Desktop/FeWrite/standart/Femily_Kural_Matrisi.md içinde denetçisi "${ad}" olan bütün kuralları oku.
Denetlenecek cevapsız paket: ${A.cikti}/paket.json (yalnız şu soru id'leri: ${JSON.stringify(idler)}). Cevap anahtarı ve çözüm sende yok ve aranmayacak: asıl soru dosyasını AÇMA.
${ad === 'platin' ? 'Her soruyu kendin çöz: cozumler dizisine {soru, cevap (A–E), emin (0–1), gerekce}. Sonra bilimsel bulgular.' : ''}${ad === 'titrasyon-denetim' ? 'Her soruda tek doğru var mı, kendi cevabını da cozumler dizisine yaz (alternatif yorumu ara).' : ''}${ad === 'prizma' ? `Görseller: ${JSON.stringify(A.gorseller || [])} — PDF ise sayfaları PNG'ye çevirip (bulutta pdftoppm -r 110) Read ile bak; görsel yoksa yalnız cizim tariflerini metinle karşılaştır ve "görsel dosyası yok" yaz.` : ''}
${A.havuz && ['rodyum', 'titrasyon-denetim'].includes(ad) ? `Sızıntı ve tekrar için aynı ÖÇ'nin öteki soruları: ${A.havuz} (bunlar başka sorular; anahtarlarını kullanma, yalnız paketteki sorularla karşılaştır: aynı veri, aynı yanılgı, bir sorunun ötekinin cevabını vermesi, aynı kalıp).` : ''}
Matris: /Users/ykp/Desktop/FeWrite/standart/Femily_Kural_Matrisi.md (kendi bölümün) ya da tam liste /Users/ykp/Desktop/FeWrite/standart/femily_matris/*.tsv (sütunlar: dosya, kod, kural, üretici, denetçi, kontrol, ikinci).
Matristeki kurallarının her birine bak. Bulguyu kanıtla yaz (soru id, alan, alıntı). Bulgu yoksa boş dizi ve neye baktığını yaz.`
}

async function codexCoz(idler, tur) {
  if (!A.codex) return null
  return agent(`Codex köprüsünü bulutta çalıştır (bu çağrılarda _host KULLANMA). ${BULUT}/paket.json hazır${tur > 1 ? `; önce python ile paket.json'ı yalnız şu id'lerle süz: ${JSON.stringify(idler)} (yedeği paket_tam.json)` : ''}.
Komut: bash /home/user/femily/femily_codex.sh coz ${BULUT}   (birkaç dakika sürer; zaman aşımı 900000 ms ver). Başarısızsa bir kez yeniden dene; yine olmazsa codex_err_coz.log son 20 satırını not'a yaz.
Sonra ${BULUT}/codex_cevap.json dosyasını oku ve olduğu gibi döndür: cozumler = [{soru, cevap, emin, gerekce}], bulgular = her bulgu {ajan:"codex", kural_kodu, soru, kanit, oneri, agirlik}. Codex'in yazdığını değiştirme, yorum ekleme.`,
    { label: `codex:kör#${tur}`, phase: tur > 1 ? 'Yeniden denetim' : 'Kurul', effort: 'low', schema: { ...DENETIM, properties: { ...DENETIM.properties, not: { type: 'string' } } } })
}

async function kurul(idler, tur, kimler) {
  const isler = kimler.map(ad => () => agent(kurulIstemi(ad, idler), { label: `${ad}#${tur}`, phase: tur > 1 ? 'Yeniden denetim' : 'Kurul', schema: DENETIM })
    .then(r => r && { ad, ...r }))
  if (A.codex && (kimler.includes('platin') || kimler.includes('titrasyon-denetim'))) isler.push(() => codexCoz(idler, tur).then(r => r && { ad: 'codex', ...r }))
  return (await parallel(isler)).filter(Boolean)
}

function karsilastir(sonuclar) {
  // Kör çözümleri anahtarla karşılaştır (anahtar denetçilere gitmedi; karşılaştırma burada, sonradan).
  const ayri = []
  for (const s of sonuclar) for (const c of (s.cozumler || [])) {
    const k = ANAHTAR[String(c.soru)]
    if (k && c.cevap && c.cevap.trim().toUpperCase()[0] !== k.c.trim().toUpperCase()[0]) ayri.push({ cozen: s.ad, soru: String(c.soru), cevap: c.cevap, anahtar: k.c, gerekce: c.gerekce })
  }
  return ayri
}

phase('Kurul')
let sonuc = await kurul(A.idler, 1, KURUL)
let ayrilik = karsilastir(sonuc)
let bulgular = sonuc.flatMap(s => (s.bulgular || []).map(b => ({ ...b, ajan: b.ajan || s.ad }))).concat(A.onceki_bulgular || pk.onceki || [])
log(`Kurul: ${sonuc.map(s => s.ad).join(', ')} · bulgu ${bulgular.length} · anahtarla ayrılık ${ayrilik.length}`)
const yapilmayan = KURUL.filter(a => !sonuc.some(s => s.ad === a)).concat(A.codex && !sonuc.some(s => s.ad === 'codex') ? ['codex'] : [])

// 3) Tartışma: anahtardan ayrılan kör çözümler. Yazar çözümü ancak şimdi gösterilir (kural 8).
phase('Tartışma')
const kararlar = await parallel([...new Set(ayrilik.map(a => a.soru))].map(id => async () => {
  const bu = ayrilik.filter(a => a.soru === id), k = ANAHTAR[id]
  let codexYanit = null
  if (A.codex && bu.some(a => a.cozen === 'codex')) {
    codexYanit = await agent(`Bulutta (_host'suz) ${BULUT}/TARTISMA.md dosyasını yaz: soru ${id}. Yazarın anahtarı ${k.c}, çözümü: ${JSON.stringify(k.cz || '')}. Codex'in kör cevabı ve gerekçesi: ${JSON.stringify(bu.find(a => a.cozen === 'codex'))}. Diğer kör çözümler: ${JSON.stringify(bu.filter(a => a.cozen !== 'codex'))}.
Sonra çalıştır: bash /home/user/femily/femily_codex.sh tartis ${BULUT} (zaman aşımı 900000). ${BULUT}/codex_tartis.md içeriğini olduğu gibi döndür.`, { label: `codex:tartış:${id}`, phase: 'Tartışma', effort: 'low' })
  }
  return agent(`${ORTAM}
Femily'nin hakemisin (kural 10: bilimsel konuda kanıt, müfredatta resmî kaynak, biçimde kullanıcı kararı). Soru ${id}: paket ${A.cikti}/paket.json.
Yazarın anahtarı: ${k.c}. Yazarın çözümü: ${JSON.stringify(k.cz || '')}.
Anahtardan ayrılan bağımsız kör çözümler: ${JSON.stringify(bu)}.
${codexYanit ? 'Codex tartışma yanıtı: ' + JSON.stringify(codexYanit) : ''}
Soruyu kendin de çöz. Karar ver: "anahtar dogru" (ayrılan çözücü yanıldı; soru yine de yanıltıcıysa bulgu yaz), "anahtar yanlis", "iki cevap" ya da "belirsiz/veri eksik". Gerekçeyi kanıtla yaz. Uzlaşı yoksa kullaniciya: true.`,
    { label: `hakem:${id}`, phase: 'Tartışma', schema: { type: 'object', properties: { soru: { type: 'string' }, karar: { type: 'string' }, gerekce: { type: 'string' }, kullaniciya: { type: 'boolean' }, bulgu: BULGU }, required: ['soru', 'karar', 'gerekce', 'kullaniciya'] } })
}))
for (const k of kararlar.filter(Boolean)) if (k.karar !== 'anahtar dogru' || k.bulgu) bulgular.push(k.bulgu || { ajan: 'hakem', kural_kodu: 'tek-dogru', soru: k.soru, kanit: k.gerekce, oneri: 'soruyu düzelt', agirlik: 'kritik' })

// 4–5) Revizyon ve yeniden denetim (yalnız kip duzelt). Asıl dosya değişmez; düzeltilmiş kopya cikti/ altında.
const SAHIP = { 'platin': 'grafit', 'titrasyon-denetim': 'titrasyon', 'argon-denetim': 'argon', 'rodyum': 'kobalt', 'prizma': 'krom', 'codex': 'grafit', 'hakem': 'grafit' }
let tur = 1
while (A.kip === 'duzelt' && bulgular.some(b => b.agirlik !== 'kucuk') && tur <= (A.tur || 3)) {
  phase('Revizyon')
  const acik = bulgular.filter(b => b.agirlik !== 'kucuk')
  const gruplar = {}
  for (const b of acik) (gruplar[SAHIP[b.ajan] || 'grafit'] ||= []).push(b)
  // Aynı dosyaya iki ajan aynı anda yazmasın: sıralı.
  const degisen = new Set()
  for (const [uretici, bl] of Object.entries(gruplar)) {
    const r = await agent(`${ORTAM}
Önce rol dosyanı oku: ${ROL(uretici)}. Femily bu bulguları sana gönderdi (tur ${tur}): ${JSON.stringify(bl)}.
Çalışma kopyası: ${A.cikti}/v${tur}/sorular.json${A.baglamlar ? ' ve baglamlar.json' : ''} (yoksa python ile ${A.sorular}${A.baglamlar ? ' ve ' + A.baglamlar : ''} dosyalarından önceki sürümü kopyala: v${tur - 1} varsa oradan, yoksa asıldan). ASIL DOSYAYA YAZMA.
Kendi alanındaki her bulguyu düzelt ya da kanıtla reddet; alanın dışındakini "başka ajana" diye işaretle. Kabul edilmiş, bulgusuz kısımlara dokunma. Değiştirdiğin soru id'lerini ve her bulgu için yaptığını döndür.`,
      { label: `${uretici}:düzelt#${tur}`, phase: 'Revizyon', schema: { type: 'object', properties: { degisen: { type: 'array', items: { type: 'string' } }, yanit: { type: 'string' } }, required: ['degisen', 'yanit'] } })
    if (r) r.degisen.forEach(x => degisen.add(String(x)))
  }
  if (!degisen.size) break
  phase('Yeniden denetim')
  tur++
  // Yeni paket (değişenler + aynı bağlamdaki kardeşler) ve yalnız ilgili denetçiler.
  const yp = await agent(`${ORTAM}
python3 ile ${A.cikti}/v${tur - 1}/sorular.json${A.baglamlar ? ' ve baglamlar.json' : ''} dosyasından şu soruları ve aynı bg'deki kardeşlerini al: ${JSON.stringify([...degisen])}. Cevapsız paketi YALNIZ şu betikle üret: python3 /Users/ykp/Desktop/FeWrite/standart/araclar/kor_paket.py <v${tur - 1}/sorular.json> <v${tur - 1}/baglamlar.json ya da -> <id,...> ${A.cikti}/paket.json (önce eski paket.json'ı paket_v${tur - 1}.json diye sakla). Elle alan ekleme/çıkarma yapma; betik hata verirse not'a yaz. Mac'teki paket.json'ı bulutta ${BULUT}/paket.json üzerine AYNEN kopyala (md5). Betiğin stdout'undaki anahtarı döndür. Anahtarı döndür.`,
    { label: `paket#${tur}`, phase: 'Yeniden denetim', effort: 'low', schema: { type: 'object', properties: { idler: { type: 'array', items: { type: 'string' } }, anahtar: { type: 'array', items: { type: 'object', properties: { soru: { type: 'string' }, c: { type: 'string' }, cz: { type: 'string' } }, required: ['soru', 'c'] } } }, required: ['idler', 'anahtar'] } })
  for (const x of yp.anahtar) ANAHTAR[String(x.soru)] = x
  const ilgili = [...new Set(acik.map(b => b.ajan === 'codex' || b.ajan === 'hakem' ? 'platin' : b.ajan).filter(a => KURUL.includes(a)).concat(['platin']))]
  sonuc = await kurul(yp.idler, tur, ilgili)
  ayrilik = karsilastir(sonuc)
  bulgular = sonuc.flatMap(s => (s.bulgular || []).map(b => ({ ...b, ajan: b.ajan || s.ad })))
  for (const a of ayrilik) bulgular.push({ ajan: 'hakem', kural_kodu: 'tek-dogru', soru: a.soru, kanit: `${a.cozen} kör cevabı ${a.cevap}, anahtar ${a.anahtar}: ${a.gerekce}`, oneri: 'tartış ve düzelt', agirlik: 'kritik' })
  log(`Tur ${tur}: bulgu ${bulgular.length}, ayrılık ${ayrilik.length}`)
}

// 6) Kapı ve rapor
phase('Kapı')
const acikKalan = bulgular.filter(b => b.agirlik !== 'kucuk')
const rapor = await agent(`${ORTAM}
Femily'nin rapor yazarısın. ${A.cikti}/FEMILY_RAPOR.md dosyasını yaz (Türkçe, kısa; tablo):
- İş: ${A.ad}, kip ${A.kip || 'denetim'}, soru ${JSON.stringify(A.idler)}, tur ${tur}.
- Çalışan denetçiler ve kullanılan düşünme düzeyi (rol dosyalarındaki effort): ${JSON.stringify(sonuc.map(s => s.ad))}. Yapılmayan denetim: ${JSON.stringify(yapilmayan)}.
- Kör çözüm–anahtar ayrılıkları ve hakem kararları: ${JSON.stringify(kararlar.filter(Boolean))}.
- Açık bulgular (kritik/önemli): ${JSON.stringify(acikKalan)}.
- Küçük bulgular: ${JSON.stringify(bulgular.filter(b => b.agirlik === 'kucuk'))}.
- Kapı: ${acikKalan.length ? 'GEÇMEDİ — taslak' : 'geçti (kullanıcı onayı bekliyor)'}.
Sonra dosya yolunu döndür.`, { label: 'rapor', phase: 'Kapı', effort: 'low' })
return { kapi: acikKalan.length ? 'gecmedi' : 'gecti', tur, yapilmayan, ayrilik: kararlar.filter(Boolean), acik: acikKalan, kucuk: bulgular.filter(b => b.agirlik === 'kucuk').length, rapor }
