export const meta = {
  name: 'femily-oyss-acik',
  description: 'Femily OYSS toplu düzeltme: açık kalan önemli bulguları Grafit düzeltir, Platin yeniden denetler (en çok 2 tur)',
  phases: [{ title: 'Revizyon' }, { title: 'Yeniden denetim' }],
}
const R = '/Users/ykp/Desktop/FeWrite'
const KOK = R + '/soru-havuzu/revizyon/oyss/v1'
const OY = '/home/user/femily/oyss'
const ORTAK = `Ortam: Proje kullanıcının Mac'inde. Mac dosyaları için Bash, Read, Write, Edit çağrılarına "_host": "yakup-macbook-pro" ekle, mutlak yol kullan (Mac zsh). OYSS kural dosyası BULUTTA (_host YOK): ${OY}/OYSS_Yazim_ve_Puanlama_Kurallari.md. Asıl havuza (soru-havuzu/taslak, soru-havuzu/kaynak), ORTAK_GUNLUK.md'ye ve git'e DOKUNMA. Alt ajan çalıştırma. Her şey Türkçe.`
const BULGU = { type: 'object', properties: { ajan: { type: 'string' }, kural_kodu: { type: 'string' }, soru: { type: 'string' }, kanit: { type: 'string' }, oneri: { type: 'string' }, agirlik: { type: 'string', enum: ['kritik', 'onemli', 'kucuk'] } }, required: ['kural_kodu', 'soru', 'kanit', 'oneri', 'agirlik'] }
const DNT = { type: 'object', properties: { bulgular: { type: 'array', items: BULGU }, not: { type: 'string' } }, required: ['bulgular', 'not'] }
const DZL = { type: 'object', properties: { sayi: { type: 'number' }, not: { type: 'string' } }, required: ['not'] }
const ad = p => `${p.grup}/p${p.parca}`
const dosya = p => `${KOK}/${p.grup}/p${p.parca}.json`

const duzelt = (p, b, tur) => `Sen Femily sisteminde GRAFİT'sin. Rol: Mac'te ${R}/skills/femily/ajanlar/grafit.md. OYSS ${ad(p)} parçasında açık kalan bulguları işle (toplu düzeltme, tur ${tur}).
${ORTAK}
Dosya: ${dosya(p)}. Önce ${KOK}/${p.grup}/toplu-tur${tur}/p${p.parca}.json olarak kopyala (sürüm; hedefte dosya zaten varsa üzerine YAZMA), sonra düzelt. Kurallar: ${OY}/OYSS_Yazim_ve_Puanlama_Kurallari.md.
Bu bulguların bir kısmı sonraki Codex karşı denetim turunda zaten giderilmiş olabilir: önce dosyanın şimdiki hâline bak; giderilmişse 'zaten giderilmiş' de, değiştirme. Haklı ve açık olanları düzelt (anahtar, alternatif, kısmi puan notu, görev metni ya da bağlam verisi); haksızsa kanıtla reddet. Bilimsel doğruluğu kendin çözerek doğrula. Soru sayısını, id'leri, ÖÇ ve zr dağılımını bozma. Puan toplamları, analitikte kısmi toplamı = tam, SIFIR cümlesi birebir ve X.Y numaraları için python denetimini yeniden çalıştır.
Bulgular: ${JSON.stringify(b)}
Döndür: sayi, not (her bulgu: düzeltildi / zaten giderilmiş / reddedildi + gerekçe).`

const denetle = (p, b, d, tur) => `Sen Femily sisteminde PLATİN'sin (bağımsız bilim denetçisi). Rol: Mac'te ${R}/skills/femily/ajanlar/platin.md. DOSYA YAZMAZSIN.
${ORTAK}
Görev: OYSS ${ad(p)} (${dosya(p)}) için toplu düzeltme turu ${tur} sonrası denetim. Aşağıdaki bulguların her biri için dosyanın ŞİMDİKİ hâlinde sorun giderilmiş mi bak; Grafit'in reddettiği bulgularda gerekçeyi bağımsız değerlendir (kendi çözümünle). Ayrıca düzeltmelerin dokunduğu alt sorularda yeni bir bilimsel ya da puanlama hatası doğmuş mu bak (puan toplamı, kısmi = tam, görev–ölçüt uyumu).
Bulgular: ${JSON.stringify(b)}
Grafit'in notu: ${JSON.stringify(d && d.not || '').slice(0, 6000)}
Yalnız HÂLÂ AÇIK olanları ve yeni doğanları döndür: {ajan:"platin", kural_kodu, soru:"<id>/<no>", kanit, oneri, agirlik}. Hepsi kapandıysa bulgular boş. not: kısa özet.`

const sonuc = await pipeline(args, async p => {
  let acik = p.bulgular, gecmis = []
  for (let tur = 1; tur <= 2 && acik.length; tur++) {
    const d = await agent(duzelt(p, acik, tur), { label: `grafit:toplu:${ad(p)}#${tur}`, phase: 'Revizyon', schema: DZL })
    if (!d) return { parca: ad(p), durum: 'düzeltme yapılamadı', gecmis, acik }
    const k = await agent(denetle(p, acik, d, tur), { label: `platin:toplu:${ad(p)}#${tur}`, phase: 'Yeniden denetim', schema: DNT })
    if (!k) return { parca: ad(p), durum: 'denetim eksik', gecmis, acik }
    const agir = k.bulgular.filter(x => x.agirlik !== 'kucuk')
    gecmis.push({ tur, giren: acik.length, kalan: agir.length, kucuk: k.bulgular.length - agir.length })
    acik = agir
  }
  return { parca: ad(p), durum: acik.length ? 'açık bulgu' : 'temiz', gecmis, acik }
})
return sonuc
