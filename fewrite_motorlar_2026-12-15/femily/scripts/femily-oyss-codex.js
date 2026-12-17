export const meta = {
  name: 'femily-oyss-codex',
  description: 'Femily OYSS karşı denetim: Codex açık uçlu alt soruları puanlama anahtarını görmeden cevaplar; Platin TAM PUAN anahtarıyla karşılaştırır; ayrılıkları Grafit düzeltir, Platin yeniden bakar',
  phases: [{ title: 'Paket' }, { title: 'Codex' }, { title: 'Karşılaştırma' }, { title: 'Revizyon' }, { title: 'Yeniden denetim' }],
}
const R = '/Users/ykp/Desktop/FeWrite'
const KOK = R + '/soru-havuzu/revizyon/oyss/v1'
const OY = '/home/user/femily/oyss'
const BUL = '/home/user/femily/is/oyss'
const ORTAK = `Ortam: Proje kullanıcının Mac'inde. Mac dosyaları için Bash, Read, Write, Edit çağrılarına "_host": "yakup-macbook-pro" ekle, mutlak yol kullan (Mac zsh). Codex çalışma klasörleri ve OYSS kural dosyaları BULUTTA (_host YOK): ${BUL}, ${OY}/OYSS_Yazim_ve_Puanlama_Kurallari.md. Asıl havuza (soru-havuzu/taslak, soru-havuzu/kaynak), ORTAK_GUNLUK.md'ye ve git'e DOKUNMA. Alt ajan çalıştırma. Her şey Türkçe.`
const BULGU = { type: 'object', properties: { ajan: { type: 'string' }, kural_kodu: { type: 'string' }, soru: { type: 'string' }, kanit: { type: 'string' }, oneri: { type: 'string' }, agirlik: { type: 'string', enum: ['kritik', 'onemli', 'kucuk'] } }, required: ['kural_kodu', 'soru', 'kanit', 'oneri', 'agirlik'] }
const PKT = { type: 'object', properties: { tamam: { type: 'boolean' }, klasor: { type: 'string' }, soru: { type: 'number' }, alt_soru: { type: 'number' }, not: { type: 'string' } }, required: ['tamam', 'not'] }
const CDX = { type: 'object', properties: { tamam: { type: 'boolean' }, cevaplar: { type: 'array', items: { type: 'object', properties: { soru: { type: 'string' }, cevap: { type: 'string' } }, required: ['soru', 'cevap'] } }, bulgular: { type: 'array', items: BULGU }, not: { type: 'string' } }, required: ['tamam', 'not'] }
const KRS = { type: 'object', properties: { bulgular: { type: 'array', items: BULGU }, uyusan: { type: 'number' }, ayrilan: { type: 'number' }, not: { type: 'string' } }, required: ['bulgular', 'not'] }
const DZL = { type: 'object', properties: { sayi: { type: 'number' }, not: { type: 'string' } }, required: ['not'] }
const ad = p => `${p.grup}/p${p.parca}`
const dosya = p => `${KOK}/${p.grup}/p${p.parca}.json`
const dirOf = p => `${BUL}/${p.grup}_p${p.parca}`

function paketPrompt(p) {
  const dir = dirOf(p)
  return `Görev: OYSS cevapsız paket (Codex puanlama anahtarını görmez, Femily §5).
${ORTAK}
1) Mac'te python3 ile ${dosya(p)} dosyasını oku ve her soru için YALNIZ şu alanları al: id, no, kaz, sinif, on, tb, gr, gs, varsayim, yonerge, parcalar (her parçada yalnız no, harf, gorev, puan, cevap.tur, cevap.satir). puanlama, alternatif, oyss_sistem, kaynak, aile, cz, not ve cevap metni gibi alanlar ASLA girmesin. Çıktıyı JSON olarak yazdır (ensure_ascii=False).
2) Bulutta mkdir -p ${dir} ve bu JSON'u ${dir}/paket.json olarak yaz (Mac çıktısını Read/Bash ile al, bulutta Write). python ile doğrula: soru sayısı ve alt soru sayısı Mac dosyasıyla aynı; paket metninde "puanlama", "TAM PUAN", "KISMİ", "SIFIR" geçmiyor.
3) Bulutta ${dir}/GOREV.md yaz:
"# Codex görevi: OYSS ${ad(p)} karşı çözüm
paket.json'daki her ana sorunun her alt sorusunu (parcalar[].no, ör. 1.1) bir kimya öğretmeni gibi TAM PUAN alacak biçimde cevapla: kısa, kesin, hesap varsa adımlarıyla. Puanlama anahtarı sana verilmedi; arama.
Ayrıca her soruda sorun görürsen ayrı bulgu yaz: bilimsel hata, bağlamda eksik ya da çelişen veri, birden çok doğru cevaba açık görev, görev fiili ile istenen cevap uyumsuz, program dışı bilgi, puanla görev ağırlığı uyumsuz.
Çıktılar (bu klasöre):
- codex_cevap.json: [{\\"soru\\": \\"<id>/<no>\\", \\"cevap\\": \\"...\\", \\"emin\\": 0-1}]
- codex_rapor.md: bulgular, her biri {kural, yer (<id>/<no>), kanit, oneri, agirlik: kritik|onemli|kucuk}; sonunda kısa özet.
Bana soru sorma; karar gereken yerde en makul seçeneği uygula ve rapora yaz."
Döndür: tamam, klasor (${dir}), soru, alt_soru, not.`
}

function codexPrompt(p, etiket) {
  const dir = dirOf(p)
  return `Görev: Codex karşı çözüm çalıştırması (${etiket}). Hepsi BULUTTA (_host YOK). Klasör: ${dir}.
1) Başlat: cd ${dir} && rm -f codex_bitti && (nohup bash -c 'bash /home/user/femily/femily_codex.sh denetle ${dir}; echo $? > ${dir}/codex_bitti' > ${dir}/codex_calistir.log 2>&1 &)
2) Bekle: şu komutu codex_bitti oluşana kadar tekrarla (her biri en çok ~9,5 dk; toplam en çok 8 kez): timeout 570 bash -c 'until [ -f ${dir}/codex_bitti ]; do sleep 20; done'; ls -la ${dir} | tail -15
3) Bitince: cat ${dir}/codex_bitti; codex_cevap.json ve codex_rapor.md dosyalarını oku. Çıkış 0 değilse ya da codex_cevap.json yoksa codex_err_denetle.log son 30 satırını oku ve bir kez daha 1–3'ü uygula.
Codex'in yazdığını değiştirme.
Döndür: tamam (codex_cevap.json var), cevaplar [{soru: "<id>/<no>", cevap}], bulgular (codex_rapor.md'deki her bulgu: {ajan:"codex", kural_kodu, soru: "<id>/<no>", kanit, oneri, agirlik}), not.`
}

function karsilastirPrompt(p, c, tur, odak) {
  return `Sen Femily sisteminde PLATİN'sin (bağımsız bilim denetçisi). Rol: Mac'te ${R}/skills/femily/ajanlar/platin.md. DOSYA YAZMAZSIN; yalnız bulgu döndürürsün.
${ORTAK}
Görev (tur ${tur}): OYSS ${ad(p)} sorularında Codex'in anahtarı görmeden verdiği cevapları, Mac'teki ${dosya(p)} dosyasındaki puanlama anahtarıyla (puanlama[].tam, alternatif, kismi) karşılaştır.${odak ? ` YALNIZ şu alt sorulara bak: ${JSON.stringify(odak)}.` : ''}
Her alt soru için: Codex'in cevabı TAM PUAN alır mı? Almıyorsa kimin haklı olduğunu bilimsel olarak KENDİN çözerek karar ver:
- Anahtar yanlış ya da eksikse, ya da görev iki farklı doğru cevaba açıksa → bulgu, agirlik kritik (kural_kodu "kör ayrılık").
- Codex'in cevabı da doğru ama anahtarda yoksa → bulgu, agirlik onemli (kural_kodu "alternatif eksik"; öneri: alternatif alanına ekle ya da görevi daralt).
- Codex yanlışsa ve anahtar doğruysa → bulgu yok (uyusan say).
Ayrıca Codex'in kendi bulgularını değerlendir: haklı olanları kendi bulgun olarak ekle (ajan "platin", kanıtla), haksızları ele.
Codex cevapları: ${JSON.stringify((c && c.cevaplar) || []).slice(0, 60000)}
Codex bulguları: ${JSON.stringify((c && c.bulgular) || []).slice(0, 30000)}
Bulgu: {ajan:"platin", kural_kodu, soru: "<id>/<no>", kanit (alıntı + kendi çözümün), oneri (somut), agirlik}. Döndür: bulgular, uyusan, ayrilan, not.`
}

function duzeltPrompt(p, bulgular, tur) {
  return `Sen Femily sisteminde GRAFİT'sin. Rol: Mac'te ${R}/skills/femily/ajanlar/grafit.md. Codex karşı çözümünden çıkan ve Platin'in onayladığı bulguları işle.
${ORTAK}
Dosya: ${dosya(p)}. Önce ${KOK}/${p.grup}/codex-tur${tur}/p${p.parca}.json olarak kopyala (sürüm; hedefte dosya zaten varsa üzerine YAZMA), sonra düzelt. Kurallar: ${OY}/OYSS_Yazim_ve_Puanlama_Kurallari.md (bulutta).
Her bulgu: haklıysa düzelt (anahtar, alternatif, görev metni ya da bağlam verisi); haksızsa kanıtla reddet. Soru sayısını, id'leri, ÖÇ ve zr dağılımını bozma. Puan toplamları, analitikte kısmi toplamı = tam, SIFIR cümlesi birebir ve X.Y numaraları için python denetimini yeniden çalıştır.
Bulgular: ${JSON.stringify(bulgular)}
Döndür: sayi, not (her bulgu: düzeltildi / reddedildi + gerekçe).`
}

const sonuc = await pipeline(args, async p => {
  const k = await agent(paketPrompt(p), { label: `paket:${ad(p)}`, phase: 'Paket', effort: 'low', model: 'haiku', schema: PKT })
  if (!k || !k.tamam) return { parca: ad(p), durum: 'paket yok', not: k && k.not }
  let c = await agent(codexPrompt(p, '1'), { label: `codex:${ad(p)}`, phase: 'Codex', effort: 'low', model: 'haiku', schema: CDX })
  if (!c || !c.tamam) return { parca: ad(p), durum: 'codex çalışmadı', not: c && c.not }
  const gecmis = []
  let k1 = await agent(karsilastirPrompt(p, c, 1, null), { label: `platin:karşılaştır:${ad(p)}#1`, phase: 'Karşılaştırma', schema: KRS })
  if (!k1) return { parca: ad(p), durum: 'denetim eksik', gecmis }
  let b = k1.bulgular || []
  let agir = b.filter(x => x.agirlik !== 'kucuk')
  gecmis.push({ tur: 1, uyusan: k1.uyusan, ayrilan: k1.ayrilan, bulgu: b.length, agir: agir.length })
  for (let tur = 1; tur <= 2 && agir.length; tur++) {
    const d = await agent(duzeltPrompt(p, b, tur), { label: `grafit:düzelt:${ad(p)}#${tur}`, phase: 'Revizyon', schema: DZL })
    if (!d) return { parca: ad(p), durum: 'düzeltme yapılamadı', gecmis, acik: agir }
    const odak = [...new Set(agir.map(x => x.soru))]
    const k2 = await agent(karsilastirPrompt(p, c, tur + 1, odak), { label: `platin:karşılaştır:${ad(p)}#${tur + 1}`, phase: 'Yeniden denetim', schema: KRS })
    if (!k2) return { parca: ad(p), durum: 'denetim eksik', gecmis }
    b = k2.bulgular || []
    agir = b.filter(x => x.agirlik !== 'kucuk')
    gecmis.push({ tur: tur + 1, bulgu: b.length, agir: agir.length })
  }
  return { parca: ad(p), durum: agir.length ? 'açık bulgu' : 'temiz', gecmis, acik: agir, kucuk: b.filter(x => x.agirlik === 'kucuk').length }
})
return sonuc.filter(Boolean)
