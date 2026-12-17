export const meta = {
  name: 'femily-kp-devam',
  description: 'Femily KP devam (parti başına akış): Grafit karşılanmayan MEB/MEBİ maddelerine yeni soru yazar; Platin, Titrasyon-Denetim ve Codex kör çözer; Argon-Denetim ve Rodyum denetler; bulgular Grafit\'e döner',
  phases: [{ title: 'Grafit' }, { title: 'Kurul' }, { title: 'Revizyon' }, { title: 'Yeniden denetim' }],
}
const R = '/Users/ykp/Desktop/FeWrite'
const KOK = R + '/soru-havuzu/revizyon/kp-bosluk/v1'
const ETK = R + '/soru-havuzu/revizyon/kaynak-etiketi/v1'
const ITEMS = args
const ORTAK = `Ortam: Proje kullanıcının Mac'inde. Mac dosyaları için Bash, Read, Write, Edit çağrılarına "_host": "yakup-macbook-pro" ekle, mutlak yol kullan. Mac zsh kullanır; uzun işlerde python3 betiği yaz. Kaynak metinleri (başlıklar BASILI sayfa): ${ETK}/_kaynak/meb9_basili.txt, meb10_basili.txt, meb11_basili.txt, mebi9_basili.txt, mebi10_basili.txt, program_basili.txt. Asıl havuza (soru-havuzu/taslak, soru-havuzu/kaynak), ORTAK_GUNLUK.md'ye ve git'e DOKUNMA. Alt ajan çalıştırma. Her şey Türkçe.`
const BULGU = { type: 'object', properties: { ajan: { type: 'string' }, kural_kodu: { type: 'string' }, soru: { type: 'string' }, kanit: { type: 'string' }, oneri: { type: 'string' }, agirlik: { type: 'string', enum: ['kritik', 'onemli', 'kucuk'] } }, required: ['kural_kodu', 'soru', 'kanit', 'oneri', 'agirlik'] }
const DEN = { type: 'object', properties: { cozumler: { type: 'array', items: { type: 'object', properties: { soru: { type: 'string' }, cevap: { type: 'string' }, gerekce: { type: 'string' } }, required: ['soru', 'cevap'] } }, bulgular: { type: 'array', items: BULGU }, not: { type: 'string' } }, required: ['bulgular', 'not'] }
const YAZ = { type: 'object', properties: { sayi: { type: 'number' }, anahtar: { type: 'array', items: { type: 'object', properties: { soru: { type: 'string' }, c: { type: 'string' } }, required: ['soru', 'c'] } }, madde: { type: 'array', items: { type: 'object', properties: { grup: { type: 'string' }, kaynak: { type: 'string' }, sorular: { type: 'array', items: { type: 'string' } } }, required: ['grup', 'kaynak', 'sorular'] } }, not: { type: 'string' } }, required: ['sayi', 'anahtar', 'madde', 'not'] }

const ad = p => p.map(g => g.grup).join('_')
const dosya = (p, t) => `${KOK}/${ad(p)}/${t}`

function yazPrompt(p) {
  const liste = p.map(g => `- ${g.grup}: ${ETK}/${g.grup}.json içindeki "karsilanmayan" dizisinin ${g.madde} maddesi; bu grupta EN AZ ${g.kota} soru (her maddeye en az 2, bir maddeye 3)`).join('\n')
  return `Sen Femily sisteminde GRAFİT'sin (soru yazarı); çeldiricilerde TİTRASYON kurallarını da uygularsın. Önce rol dosyalarını oku ve uy: ${R}/skills/femily/ajanlar/grafit.md ve ${R}/skills/femily/ajanlar/titrasyon.md. Sonra ${R}/skills/soru-motoru/SKILL.md ve onun references/ dosyalarından gerekenleri (Soru_Sinifi_ve_Turu_Standardi.md, Tip_Katalogu.md, Soru_Tipleri_Yazim_Standardi.md Bölüm 0, Mufredat_ve_MEB_Mantigi.md, Kimya_Ogrenme_Ciktilari.md) oku. Bağlam gerekirse ${R}/skills/baglam-motoru/SKILL.md.
${ORTAK}
GÖREV (kullanıcı: "131 madde içinde en az 270 soru yaz"): Kaynak etiketi çalışmasında havuzda hiçbir soruyla karşılanmadığı bulunan resmî MEB/MEBİ maddeleri için yeni sorular yaz. Bu partide:
${liste}
Her maddenin "kaynak" alanındaki sayfayı kaynak metninde AÇ ve oku: madde neyi ölçüyor? Yeni soru o bilgi ve beceriyi ölçmeli ama resmî sorunun kopyası olmamalı (yeni olay, yeni veri, yeni bağlam; maddedeki "oneri" yalnız fikir). Programın sınırlarını aş­ma (Kimya_Ogrenme_Ciktilari.md: Program/Hesap/Sınır satırları).
Havuzdaki mevcut sorularla örtüşme olmasın: ${ETK}/_girdi/<grup>.json içindeki soruları tara; aynı veri/olay/kalıbı tekrar etme.
Soru biçimi: o grubun havuz sorularıyla aynı alanlar (örnek için _girdi'deki birkaç soruya bak): id, alt, kaz, sb, uy, kk, zr, tip, sinif, fbab, aile, on, (onc + os  ya da  sec), ks, c, cz; gerekirse tb/gr/cizim (çizim yalnız tarif: Krom sonra çizer; mümkünse tablo ya da sözel tercih et). Ek alanlar: "kaynak" (KE biçimi, ilgili maddeye: "<MEB/MEBİ> s. <basılı> · <bölüm/no> — ölçer" ya da aynı kalıpsa "— benzeri"), "kp_madde" (maddenin kaynak dizgesi aynen), "grup".
id: her grupta 901'den başlayarak sırayla (901, 902, …); anahtar "<grup>/<id>". alt = grup kodunun üçüncü sayısı.
Çeşitlilik: tek doğru, öncüllü (os S1–S6 standart şablonları: standart/araclar/havuz.py OS sözlüğü), olumsuz kök, tablo/grafik okuma karışık; zorluk K/O/Z dengeli; doğru cevap harfleri A–E arasında dengeli dağılsın (hiçbir harf %30'u geçmesin). Her soruda tek doğru cevap, çeldiriciler gerçek kavram yanılgılarına dayalı; cz'de doğru cevabın gerekçesi ve en güçlü çeldiricinin neden yanlış olduğu.
Çıktı (python ile yaz, mkdir -p):
1) ${dosya(p, 'sorular.json')} — tam sorular dizisi.
2) ${dosya(p, 'paket.json')} — CEVAPSIZ paket: her soruda yalnız öğrencinin gördüğü alanlar (anahtar, on, onc, ks, sec, tb, gr, cizim) ve öncüllü sorularda os kodunun açılmış hâli "secenek": {"A": "Yalnız I", …}. c, cz, kaynak, kp_madde, aile YOK.
3) python ile denetle: sayılar (her madde ≥2, grup kotası), id tekilliği, harf dağılımı, paket'te c/cz yok.
Döndür: sayi, anahtar [{soru: "<grup>/<id>", c}], madde [{grup, kaynak, sorular: [anahtarlar]}], not.`
}

function kurulPrompt(ajan, p, odak, tur) {
  const kor = ajan === 'platin' || ajan === 'titrasyon-denetim'
  const gorev = {
    'platin': 'bilimsel doğruluk, tek doğru cevap, eksik veri, programın dışına taşma',
    'titrasyon-denetim': 'ölçme kalitesi: çeldiricilerin işlevi, ipucu sızıntısı, kimya bilmeden çözülebilirlik, zorluk etiketi, kök ve seçenek kuralları (Soru_Tipleri_Yazim_Standardi.md Bölüm 0, Tip_Katalogu.md)',
    'argon-denetim': 'dil ve dizgi: Türkçe, açıklık, uzunluk dengesi, çift olumsuz, simge/birim yazımı (standart/Dizgi_Standardi.md)',
    'rodyum': `özgünlük ve kaynak: havuzdaki sorularla örtüşme (${ETK}/_girdi/<grup>.json), resmî sorunun kopyası olma, her sorunun gerçekten bağlı olduğu maddeyi ölçüp ölçmediği (maddeler: ${ETK}/<grup>.json "karsilanmayan"; sorulardaki eşleşme için ${dosya(p, 'madde.json')} varsa onu kullan) ve kaynak etiketinin KE biçimi. Bu iş için ${dosya(p, 'sorular.json')} dosyasındaki kaynak ve kp_madde alanlarına bakabilirsin ama c ve cz alanlarını KULLANMA`,
  }[ajan]
  return `Sen Femily sisteminde ${ajan.toUpperCase()}'sın (bağımsız denetçi). Önce rol dosyanı oku ve uy: ${R}/skills/femily/ajanlar/${ajan}.md. Kural listen: ${R}/standart/Femily_Kural_Matrisi.md içinde denetçisi "${ajan}" olan kurallar. DOSYA YAZMAZSIN, DÜZELTMEZSİN; yalnız bulgu döndürürsün. Yazarın gerekçesini görmüyorsun.
${ORTAK}
Paket (cevapsız): ${dosya(p, 'paket.json')}${tur > 1 ? ` (tur ${tur}: düzeltilmiş sürüm)` : ''}.${odak ? ` YALNIZ şu sorulara bak: ${JSON.stringify(odak)}.` : ''}
Odak: ${gorev}.
${kor ? 'Önce her soruyu KENDİN çöz (cevap anahtarı sende yok) ve cozumler dizisinde {soru, cevap (A–E), gerekce} döndür.' : 'cozumler boş kalabilir.'}
Her sorun ayrı bulgu: {ajan: "${ajan}", kural_kodu, soru: "<grup>/<id>", kanit (alıntı), oneri (somut düzeltme), agirlik: kritik (yanlış bilgi, iki doğru, cevapsız) | onemli | kucuk}.`
}

function codexPrompt(p, tur) {
  const B = `/home/user/femily/is/kp/${ad(p)}/t${tur}`
  return `Görev: Codex kör çözümü. ${dosya(p, 'paket.json')} dosyasını Mac'ten ("_host": "yakup-macbook-pro") Read ile oku ve bulutta (_host YOK) ${B}/paket.json olarak aynen yaz (mkdir -p ${B}). Paket büyükse Bash ile Mac'te base64 parça parça okuyup bulutta birleştir; md5 eşleşmesini doğrula.
Komut (bulutta): bash /home/user/femily/femily_codex.sh coz ${B}  (zaman aşımı 900000 ms; başarısızsa bir kez yeniden dene).
Sonra ${B}/codex_cevap.json oku ve döndür: cozumler = [{soru: "<grup>/<id>" (paketteki anahtar), cevap, gerekce}], bulgular = her bulgu {ajan:"codex", kural_kodu, soru, kanit, oneri, agirlik}. Codex'in yazdığını değiştirme.`
}

function duzeltPrompt(p, bulgular, tur, ekDosya) {
  return `Sen Femily sisteminde GRAFİT'sin. Rol: ${R}/skills/femily/ajanlar/grafit.md ve titrasyon.md. Bağımsız kurulun ve kör çözücülerin bulgularını işle.
${ORTAK}
Dosyalar: ${dosya(p, 'sorular.json')} ve ${dosya(p, 'paket.json')}. Önce ikisini ${KOK}/${ad(p)}/tur${tur - 1}/ altına kopyala (sürüm; hedefte dosya zaten varsa üzerine YAZMA, önceki yarım kalmış bir deneme o sürümü almıştır), sonra düzelt.
Bulgular: ${JSON.stringify(bulgular)}
${ekDosya ? `Ayrıca bu turun önceki akışta tamamlanmış kurul bulguları BULUTTA (_host YOK) ${ekDosya} dosyasında (JSON dizi): Read ile oku, onları da aynı şekilde işle.\n` : ''}Her bulguyu ele al: haklıysa düzelt; haksızsa kanıtla reddet (bilimsel kaynakla). "kör ayrılık" bulgusunda çözücünün cevabı anahtardan farklı: soruyu yeniden çöz; anahtar yanlışsa düzelt, soru belirsizse yeniden yaz. Kota ve madde eşlemesini bozma; harf dağılımını koru. paket.json'u yeniden üret (cevapsız, os açık). ${dosya(p, 'madde.json')} yoksa soru–madde eşlemesini oraya yaz.
Döndür: sayi, anahtar (güncel, tamamı), madde, not (her bulgu: düzeltildi / reddedildi + gerekçe).`
}

async function kurul(p, anahtar, tur, odak, ekler, h) {
  const H = h || { yapan: [] }
  const kim = (tur === 1 ? ['platin', 'titrasyon-denetim', 'argon-denetim', 'rodyum'] : [...new Set(['platin', 'titrasyon-denetim', ...(ekler || []).filter(a => ['argon-denetim', 'rodyum'].includes(a))])]).filter(a => !H.yapan.includes(a))
  const isler = kim.map(a => () => agent(kurulPrompt(a, p, odak, tur), { label: `${a}:${ad(p)}#${tur}`, phase: tur === 1 ? 'Kurul' : 'Yeniden denetim', schema: DEN, ...(['argon-denetim', 'rodyum'].includes(a) ? { model: 'sonnet' } : {}) }).then(r => r && { ad: a, ...r }))
  if (!H.yapan.includes('codex')) isler.push(() => agent(codexPrompt(p, tur), { label: `codex:${ad(p)}#${tur}`, phase: tur === 1 ? 'Kurul' : 'Yeniden denetim', effort: 'low', model: 'haiku', schema: DEN }).then(r => r && { ad: 'codex', ...r }))
  const s = isler.length ? (await parallel(isler)).filter(Boolean) : []
  const A = Object.fromEntries(anahtar.map(k => [k.soru, k.c]))
  const b = s.flatMap(x => (x.bulgular || []).map(y => ({ ...y, ajan: y.ajan || x.ad })))
  for (const x of s) for (const c of x.cozumler || []) {
    const hh = String(c.cevap || '').trim().toUpperCase().slice(0, 1)
    if (A[c.soru] && hh && hh !== A[c.soru] && (!odak || odak.includes(c.soru)))
      b.push({ ajan: x.ad, kural_kodu: 'kör ayrılık', soru: c.soru, kanit: `kör cevap ${hh}, anahtar ${A[c.soru]}: ${c.gerekce || ''}`.slice(0, 1500), oneri: 'yeniden çöz; anahtar ya da soru düzeltilsin', agirlik: 'kritik' })
  }
  const beklenen = [...kim, ...(H.yapan.includes('codex') ? [] : ['codex'])]
  const eksik = beklenen.filter(a => !s.some(x => x.ad === a))
  return { bulgular: b, yapan: [...H.yapan, ...s.map(x => x.ad)], h: H.dosya ? H : null, eksik }
}

const sonuc = await pipeline(ITEMS,
  it => it.y ? it.y : agent(yazPrompt(it.p), { label: `grafit:${ad(it.p)}`, phase: 'Grafit', schema: YAZ }),
  async (y, it) => {
    const p = it.p
    if (!y) return { parti: ad(p), hata: 'yazılmadı' }
    let anahtar = y.anahtar, sayi = y.sayi, madde = y.madde || null, gecmis = []
    let k = await kurul(p, anahtar, 1, null, null, it.h1)
    let tur = 1
    while (tur <= 3) {
      const zorunlu = (k.eksik || []).filter(a => a !== 'codex')
      if (zorunlu.length) return { parti: ad(p), sayi, gecmis, durum: 'denetim eksik', eksik: k.eksik, tur }
      const agir = k.bulgular.filter(b => b.agirlik !== 'kucuk')
      const hA = k.h ? k.h.agir_n : 0, hK = k.h ? k.h.kucuk_n : 0
      gecmis.push({ tur, yapan: k.yapan, agir: agir.length + hA, kucuk: k.bulgular.length - agir.length + hK })
      if ((!agir.length && !hA) || tur === 3) { return { parti: ad(p), sayi, gecmis, durum: (!agir.length && !hA) ? 'temiz' : 'açık bulgu', eksik_codex: (k.eksik || []).includes('codex'), acik: agir, acik_dosya: k.h && hA ? k.h.dosya : undefined, kucuk: k.bulgular.filter(b => b.agirlik === 'kucuk') } }
      tur++
      const d = await agent(duzeltPrompt(p, k.bulgular, tur, k.h ? k.h.dosya : null), { label: `grafit:düzelt:${ad(p)}#${tur}`, phase: 'Revizyon', schema: YAZ })
      if (!d) return { parti: ad(p), sayi, gecmis, durum: 'düzeltme yapılamadı', tur }
      anahtar = d.anahtar; sayi = d.sayi; madde = d.madde
      const odak = [...new Set([...agir.map(b => b.soru), ...(k.h ? k.h.agir_soru : [])].filter(Boolean))]
      const ekl = [...agir.map(b => b.ajan), ...(k.h ? k.h.agir_ajan : [])]
      k = await kurul(p, anahtar, tur, odak, ekl)
    }
  })
const tamam = sonuc.filter(Boolean)
log(`Toplam soru: ${tamam.reduce((a, x) => a + (x.sayi || 0), 0)}; açık ağır bulgu: ${tamam.reduce((a, x) => a + (x.acik || []).length, 0)}`)
return tamam
