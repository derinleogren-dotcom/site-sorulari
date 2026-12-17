export const meta = {
  name: 'femily-oyss-devam',
  description: 'Femily OYSS: Grafit açık uçlu OYSS soruları yazar; Platin ve Argon-Denetim bağımsız denetler; Grafit düzeltir',
  phases: [{ title: 'Grafit' }, { title: 'Denetim' }, { title: 'Revizyon' }],
}
const R = '/Users/ykp/Desktop/FeWrite'
const KOK = R + '/soru-havuzu/revizyon/oyss/v1'
const OY = '/home/user/femily/oyss'
const ORTAK = `Ortam: Proje kullanıcının Mac'inde. Mac dosyaları için Bash, Read, Write, Edit çağrılarına "_host": "yakup-macbook-pro" ekle, mutlak yol kullan (Mac zsh). OYSS kural ve örnek dosyaları BULUTTA (_host YOK): ${OY}/OYSS_Yazim_ve_Puanlama_Kurallari.md (54 OY-* kuralı; ana başvuru), ${OY}/oyss_kurallar.json, ${OY}/oyss_plan.json (soru_alanlari, denetim), MEB örnek kitapçık metinleri ${OY}/meb9/metin.txt, ${OY}/meb10/metin.txt, ${OY}/meb11/metin.txt, kılavuz ${OY}/kilavuz/metin.txt. Asıl havuza (soru-havuzu/taslak, soru-havuzu/kaynak), ORTAK_GUNLUK.md'ye ve git'e DOKUNMA. Alt ajan çalıştırma. Her şey Türkçe.`
const BULGU = { type: 'object', properties: { ajan: { type: 'string' }, kural_kodu: { type: 'string' }, soru: { type: 'string' }, kanit: { type: 'string' }, oneri: { type: 'string' }, agirlik: { type: 'string', enum: ['kritik', 'onemli', 'kucuk'] } }, required: ['kural_kodu', 'soru', 'kanit', 'oneri', 'agirlik'] }
const DEN = { type: 'object', properties: { bulgular: { type: 'array', items: BULGU }, not: { type: 'string' } }, required: ['bulgular', 'not'] }
const YAZ = { type: 'object', properties: { sayi: { type: 'number' }, ids: { type: 'array', items: { type: 'number' } }, oc_dagilim: { type: 'string' }, zr_dagilim: { type: 'string' }, not: { type: 'string' } }, required: ['sayi', 'ids', 'not'] }
const ad = p => `${p.grup}/p${p.parca}`
const dosya = p => `${KOK}/${p.grup}/p${p.parca}.json`

function yazPrompt(p) {
  const oc = p.oc.map(o => `- ${o.oc}: ${o.adet} soru${o.yazili1 ? ' (1. yazılı kapsamında)' : ''}; süreç bileşeni ${o.bilesen}`).join('\n')
  return `Sen Femily sisteminde GRAFİT'sin (soru yazarı). Önce rol dosyanı oku: ${R}/skills/femily/ajanlar/grafit.md. Sonra ${OY}/OYSS_Yazim_ve_Puanlama_Kurallari.md dosyasının TAMAMINI oku (bulutta) ve MEB örnek kitapçıklarından en az birini (${OY}/meb${p.grup.split('-')[0]}/metin.txt) incele: bağlam, X.Y alt soru, kalın görev, "Buna göre … cevaplayınız" yönergesi, TAM/KISMİ/SIFIR puanlama dili. Mac'te ${R}/skills/soru-motoru/references/Kimya_Ogrenme_Ciktilari.md (ÖÇ metni, süreç bileşenleri, Program/Sınır satırları) ve ${R}/skills/soru-motoru/references/Soru_Sinifi_ve_Turu_Standardi.md (Sınıf5 OYSS bölümü) oku. Mevcut eski OYSS örneği: ${R}/soru-havuzu/taslak/${p.grup}/deneme.json varsa "oyss" alanı (biçim fikri; YENİ kurallar OY-* dosyasındakilerdir, çelişkide OY-* geçerli). Aynı grubun konu soruları: ${R}/soru-havuzu/taslak/konu/${p.grup}/sorular.json (örtüşmeyi önlemek için tara).
${ORTAK}
GÖREV (kullanıcı: "oyss havuzunu da yapalım"): Grup ${p.grup}, parça ${p.parca} için TAM ${p.kota} yeni OYSS ana sorusu yaz:
${oc}
Her ÖÇ'nün soruları farklı güçlükte olsun: zr alanı K/O/Z (3 soruluk ÖÇ'de birer; 4–5 soruda dengeli). Her soru MEB biçiminde: bir bağlam (gerçekçi durum, veri, tablo/grafik tarifi ya da deney), "Buna göre aşağıdaki soruları cevaplayınız." türü yönerge, 2–4 alt soru (X.Y numaralama, ör. ${p.id0}'in no'su 1 ise 1.1, 1.2), her alt soruda kalın tek görev (OY-F kuralları: bileşik görev yalnız MEB örneğindeki ölçüde), puan; ana soru toplamı güçlüğe uygun (OY kurallarındaki aralık; kimya için aralık yoksa K≈10–15, O≈15–20, Z≈20–25 hedefle, uyarı düzeyinde).
Puanlama her alt soru için OY-P kurallarına BİREBİR uy: "TAM PUAN (n PUAN):" + beklenen cevap; analitikte "KISMİ PUAN (a/b PUAN):" ve kısmi toplamı = tam; derecelide "KISMİ PUAN (n PUAN):" tek sayı; SIFIR cümlesi MEB cümlesiyle birebir (OY-P3'teki metin); alternatif doğru cevaplar "alternatif" alanında.
Alanlar (oyss_plan.json soru_alanlari): id (${p.id0}'den başlayarak sırayla, ${p.id0}…${p.id0 + p.kota - 1}), no (grup içinde değil, bu dosyada 1'den), kaz (ÖÇ kodu), sb (süreç bileşeni harfleri), fbab (yalnız kod; ÖÇ'nün programdaki becerisiyle eşleşsin: MEB kitapçığında o ÖÇ için verilen beceri kodu varsa onu kullan, ör. 11.1.4 → KB2.11), sinif: "Sınıf5", zr, kullanim: "hazirlik", zumre_uygun: false, kaynak (KE biçimi: ÖÇ'nün MEB kitapçığında örneği varsa "MEB OYSS Hazırlık <sınıf> s. <n> · <no> — benzeri", yoksa "Program <ÖÇ> — dayanak"), on (bağlam), tb/gr/gs gerekirse (çizim yalnız tarif), varsayim (gerekirse), yonerge, parcalar [{no:"1.1", harf:"a", gorev (kalın görev ** ** ile), puan, cevap:{tur:"kisa|uzun|hesap|cizim|tablo", satir}}], puanlama [{no, harf, tur:"analitik|dereceli", tam, alternatif, kismi, sifir, not}], aile (aynı ÖÇ'nün K/O/Z sürümleri aynı aile adı), eski: false. Kimyasal formüller ve birimler havuz yazımıyla ({Ca^2+}, {H_2O} gibi süslü ayraç yazımı, eski örnekteki gibi).
Bilimsel doğruluk birinci kural; programın sınırını aşma; bir anahtar cevap tek ve doğrulanabilir olsun, öğrencinin farklı ama doğru yolları alternatifte.
ÖNCE: ${dosya(p)} Mac'te zaten var mı bak (önceki bir akış yarıda kalmış olabilir). Varsa ve geçerli JSON ise ve içinde ${p.kota} soru varsa YENİDEN YAZMA: aşağıdaki python denetimini çalıştır, hataları düzelt ve döndür. Varsa ama eksik ya da bozuksa eksikleri tamamla ya da yeniden yaz.
Çıktı: python ile ${dosya(p)} yaz (mkdir -p): {"grup":"${p.grup}","parca":${p.parca},"sorular":[…]}. Sonra python ile denetle: sayı = ${p.kota}, ÖÇ adetleri, id aralığı, her ana soruda puan toplamı = parçalar toplamı, analitikte kısmi toplamı = tam, SIFIR birebir, X.Y numaraları yönergeyle tutarlı, zr/kaynak/yonerge dolu. Hataları düzelt.
Döndür: sayi, ids, oc_dagilim, zr_dagilim, not.`
}

function denPrompt(ajan, p, tur) {
  const odak = ajan === 'platin'
    ? 'bilimsel doğruluk: bağlamdaki veriler tutarlı mı, her alt sorunun TAM PUAN cevabı doğru ve tek mi, hesaplar doğru mu (her hesabı KENDİN yap), alternatif doğru cevaplar eksik mi, program sınırı aşılıyor mu (Mac: skills/soru-motoru/references/Kimya_Ogrenme_Ciktilari.md), görev bağlamdan çözülebilir mi, ÖÇ (kaz) ve süreç bileşeni (sb) gerçekten ölçülüyor mu, zr etiketi gerçekçi mi'
    : `OYSS biçim ve dil kuralları (${OY}/OYSS_Yazim_ve_Puanlama_Kurallari.md tüm OY-* kuralları): yönerge, X.Y numaralama, kalın tek görev, görev fiili, TAM/KISMİ/SIFIR başlık biçimi ve SIFIR birebir cümlesi, analitikte kısmi toplamı = tam, derecelide tek sayı, puan toplamları ve güçlük–puan aralığı, fbab kodunun ÖÇ becerisiyle eşleşmesi, kullanim/zumre_uygun/kaynak alanları, Türkçe ve dizgi (Mac: standart/Dizgi_Standardi.md)`
  return `Sen Femily sisteminde ${ajan.toUpperCase()}'sın (bağımsız denetçi). Rol dosyan: ${R}/skills/femily/ajanlar/${ajan}.md. DOSYA YAZMAZSIN, DÜZELTMEZSİN; yalnız bulgu döndürürsün.
${ORTAK}
Dosya: ${dosya(p)}${tur > 1 ? ' (düzeltilmiş sürüm)' : ''}.
Odak: ${odak}.
Her sorun ayrı bulgu: {ajan:"${ajan}", kural_kodu (OY-* kodu ya da kısa ad), soru: "<id>/<alt soru no>", kanit (alıntı), oneri (somut düzeltme), agirlik: kritik (yanlış bilgi/anahtar, cevapsız ya da iki farklı doğru, puan tutarsızlığı) | onemli | kucuk}. Sorun yoksa boş dizi.`
}

function duzPrompt(p, b, tur) {
  return `Sen Femily sisteminde GRAFİT'sin. Rol: ${R}/skills/femily/ajanlar/grafit.md. Bağımsız denetçilerin bulgularını işle.
${ORTAK}
Dosya: ${dosya(p)}. Önce ${KOK}/${p.grup}/tur${tur}/p${p.parca}.json olarak kopyala (sürüm; hedefte dosya zaten varsa üzerine YAZMA, önceki yarım kalmış bir deneme o sürümü almıştır), sonra düzelt.
Bulgular: ${JSON.stringify(b)}
Her bulgu: haklıysa düzelt; haksızsa kanıtla reddet. Kural dosyası: ${OY}/OYSS_Yazim_ve_Puanlama_Kurallari.md (bulutta). Sayıyı (${p.kota}), id'leri ve ÖÇ dağılımını bozma. Sonra python denetimini yeniden çalıştır (puan toplamları, kısmi toplamı, SIFIR birebir, X.Y tutarlılığı).
Döndür: sayi, ids, not (her bulgu: düzeltildi / reddedildi + gerekçe).`
}

const P = args
const sonuc = await pipeline(P,
  p => p.y ? p.y : agent(yazPrompt(p), { label: `grafit:${ad(p)}`, phase: 'Grafit', schema: YAZ }),
  async (y, p) => {
    if (!y) return { parca: ad(p), hata: 'yazım yok' }
    let tur = 1, gecmis = []
    while (true) {
      const H = tur === 1 ? (p.d1 || {}) : {}
      const kim = (tur === 1 ? ['platin', 'argon-denetim'] : ['platin']).filter(a => !H[a])
      const ds = await parallel(kim.map(a => () => agent(denPrompt(a, p, tur), { label: `${a}:${ad(p)}#${tur}`, phase: 'Denetim', schema: DEN, ...(a === 'argon-denetim' ? { model: 'sonnet' } : {}) }).then(r => r && { ad: a, ...r })))
      const eksik = kim.filter((a, i) => !ds[i])
      if (eksik.length) return { parca: ad(p), sayi: y.sayi, gecmis, durum: 'denetim eksik', eksik, tur }
      const d = [...Object.entries(H).map(([a, r]) => ({ ad: a, ...r })), ...ds.filter(Boolean)]
      const b = d.flatMap(x => (x.bulgular || []).map(z => ({ ...z, ajan: z.ajan || x.ad })))
      const agir = b.filter(z => z.agirlik !== 'kucuk')
      gecmis.push({ tur, bulgu: b.length, agir: agir.length, kritik: b.filter(z => z.agirlik === 'kritik').length })
      if (tur > 1 && agir.length === 0) return { parca: ad(p), sayi: y.sayi, gecmis, durum: 'temiz' }
      if (b.length === 0) return { parca: ad(p), sayi: y.sayi, gecmis, durum: 'temiz' }
      if (tur >= 3) return { parca: ad(p), sayi: y.sayi, gecmis, durum: 'açık bulgu', acik: agir }
      const r = await agent(duzPrompt(p, tur === 1 ? b : agir, tur), { label: `düzelt:${ad(p)}#${tur}`, phase: 'Revizyon', schema: YAZ })
      if (!r) return { parca: ad(p), sayi: y.sayi, gecmis, durum: 'düzeltme yapılamadı', tur }
      if (tur === 1 && agir.length === 0) return { parca: ad(p), sayi: y.sayi, gecmis, durum: 'küçükler düzeltildi', not: r && r.not }
      tur++
    }
  })
return sonuc