export const meta = {
  name: 'femily-oyss-etiket',
  description: 'OYSS kaynak etiketi: Kobalt 207 OYSS sorusuna KE etiketi yazar (MEB/MEBİ/OGM/program, sayfa doğrulamalı), Rodyum denetler; sonra havuza yazılır ve kartta Kaynak satırı gösterilir',
  phases: [{ title: 'Kobalt' }, { title: 'Rodyum' }, { title: 'Revizyon' }, { title: 'Yazım' }],
}
const R = '/Users/ykp/Desktop/FeWrite'
const KE = R + '/soru-havuzu/revizyon/kaynak-etiketi/v1'
const KOK = KE + '/oyss'
const ORTAK = `Ortam: Proje kullanıcının Mac'inde. Mac dosyaları için Bash/Read/Write/Edit çağrılarına "_host": "yakup-macbook-pro" ekle, mutlak yol kullan (zsh; python3 betiği yaz; /tmp'ye yazma; dosya yazmak için Write aracı, Bash heredoc değil).
Kaynak metinleri Mac'te (sayfa başlıkları BASILI sayfa numarasıdır): ${KE}/_kaynak/meb9_basili.txt, meb10_basili.txt, meb11_basili.txt, mebi9_basili.txt, mebi10_basili.txt (MEBİ 11 yok), program_basili.txt. Başlık örneği "===== MEB 9 s. 114 (PDF 115) =====" → etikette "MEB 9 s. 114". grep -n ile ara, sed -n ile oku.
OGM Materyal "Yazılıya Hazırlanıyorum" (OYSS) kitapçıklarının sayfa görüntüleri BULUTTA (_host YOK, Read ile resim olarak aç): /home/user/femily/oyss/meb9/g-NN.png (9. sınıf), /home/user/femily/oyss/meb10/, /home/user/femily/oyss/meb11/ ve kılavuz /home/user/femily/oyss/kilavuz/. Etikette kitapçığın basılı sayfa numarası yazılır (görüntüde görünen); emin olamazsan sayfa yerine yalnız soru numarası.
Kurallar: ${R}/standart/Mufredat_ve_MEB_Mantigi.md §4 KE1–KE5. Etikette yalnız MEB ders kitabı, MEBİ, OGM Materyal ve öğretim programı. Piyasa yayını ve Ferrum adı HİÇBİR ZAMAN. Biçim: "<kaynak> s. <sayfa> · <bölüm ve numara>[/<soru no>] [ve …] — <ilişki>" (benzeri/ölçer/uyarlaması/devamı/dayanak). Etiket boş ya da "karşılığı yok" olamaz; resmî kitaplarda karşılık yoksa program dayanağı ("Program KİM.x.y.z b · <alt madde içeriği> — dayanak"). Sayfayı açıp görmeden yazma.
OYSS'ye özgü: Havuzdaki öbür sorular gibi her OYSS sorusu, ölçtüğü işin MEB ders kitabı ya da MEBİ karşılığını taşımalı (etkinlik, kontrol noktası, ölçme ve değerlendirme, konu sayfası — en somutu). Soru bir OGM kitapçık sorusunun benzeriyse o da " ve " ile eklenir (ör. "MEB 10 s. 58 · Etkinlik 1.6 — ölçer ve OGM Materyal · Yazılıya Hazırlanıyorum Kimya 10 (1. Dönem 1. Yazılı) s. 2 · Soru 1 — benzeri"). Yalnız "Program … — dayanak" etiketi, MEB/MEBİ'de gerçekten karşılık yoksa kalır.
Asıl havuza (soru-havuzu/taslak, kaynak), ORTAK_GUNLUK.md'ye ve git'e bu adımda DOKUNMA; yalnız verilen çıktı dosyasını yaz. Alt ajan çalıştırma. Türkçe.`
const OZET = { type: 'object', properties: { grup: { type: 'string' }, soru: { type: 'number' }, etiketli: { type: 'number' }, meb_mebi: { type: 'number' }, ogm: { type: 'number' }, dayanak: { type: 'number' }, not: { type: 'string' } }, required: ['grup', 'soru', 'etiketli', 'not'] }
const BUL = { type: 'object', properties: { grup: { type: 'string' }, bakilan: { type: 'number' }, eksik_id: { type: 'number' }, yasak_ad: { type: 'number' }, bulgular: { type: 'array', items: { type: 'object', properties: { anahtar: { type: 'string' }, kural_kodu: { type: 'string' }, kanit: { type: 'string' }, oneri: { type: 'string' }, agirlik: { type: 'string', enum: ['kritik', 'onemli', 'kucuk'] } }, required: ['anahtar', 'kural_kodu', 'kanit', 'oneri', 'agirlik'] } }, karar: { type: 'string', enum: ['tamam', 'sorunlu'] }, not: { type: 'string' } }, required: ['grup', 'bakilan', 'bulgular', 'karar', 'not'] }
const DZ = { type: 'object', properties: { duzeltilen: { type: 'array', items: { type: 'string' } }, reddedilen: { type: 'array', items: { type: 'object', properties: { anahtar: { type: 'string' }, gerekce: { type: 'string' } }, required: ['anahtar', 'gerekce'] } } }, required: ['duzeltilen', 'reddedilen'] }
const OZ = { type: 'object', properties: { yapilan: { type: 'array', items: { type: 'string' } }, dosyalar: { type: 'array', items: { type: 'string' } }, dogrulama: { type: 'string' }, acik: { type: 'array', items: { type: 'string' } } }, required: ['yapilan', 'dosyalar', 'dogrulama', 'acik'] }

const yaz = g => `Sen Femily sisteminde KOBALT'sın. Rol dosyan: ${R}/skills/femily/ajanlar/kobalt.md.
OYSS (açık uçlu yazılı) "${g}" grubundaki her soruya KE kaynak etiketi yazacaksın, havuzdaki öbür sorular gibi.
${ORTAK}
Sorular: ${R}/soru-havuzu/taslak/oyss/${g}/oyss.json (okuma). Her soruda şimdiki "kaynak" alanı Grafit'in yazdığı taslak etikettir; doğrulamadan kullanma. Bağlamı (on, tb), parçaları (görevler) ve kaz/sb alanını oku; sınıfına göre MEB ve MEBİ sayfalarını bul ve aç; OGM benzerliği iddiası varsa kitapçık görüntüsünü aç ve doğrula.
Çıktı (python ile, Write aracıyla da olur): ${KOK}/${g}.json → {"grup":"${g}","etiketler":{"<id>":"<etiket>"},"eski":{"<id>":"<önceki kaynak>"},"not":"..."}. Sonra python ile denetle: her id etiketli; yasak ad yok; her etiket "MEB ", "MEBİ ", "OGM Materyal" ya da "Program " ile başlıyor ve " — <ilişki>" taşıyor; "karşılığı yok" yok.
Döndür: özet (meb_mebi = MEB/MEBİ içeren etiket sayısı, ogm = OGM içeren, dayanak = yalnız program dayanağı olan).`
const dogrula = (g, odak) => `Sen Femily sisteminde RODYUM'sun (bağımsız kaynak denetçisi). Rol: ${R}/skills/femily/ajanlar/rodyum.md. DOSYA YAZMAZSIN; yalnız bulgu döndürürsün.
${ORTAK}
Etiketler: ${KOK}/${g}.json. Sorular: ${R}/soru-havuzu/taslak/oyss/${g}/oyss.json.
${odak ? 'YENİDEN DENETİM: yalnız şu id\'lere bak, sayfaları yeniden aç: ' + JSON.stringify(odak) : `a) python: eksik id, yasak ad, KE3 biçimi. b) En az 12 etiketi (grup küçükse hepsini) sayfasında aç: anılan bölüm/numara o sayfada var mı, soru aynı işi ölçüyor mu, ilişki sözcüğü doğru mu; OGM iddialarında kitapçık görüntüsünü aç; "dayanak" etiketlerinde MEB/MEBİ'de gerçekten karşılık olmadığını kısa taramayla sına. c) 12'de 3'ten fazla hata varsa hepsini tara.`}
Her hata: {anahtar (id), kural_kodu, kanit (sayfa + alıntı), oneri (doğru etiket), agirlik}. Karar: bulgu yoksa ya da yalnız küçükse "tamam".`
const duzelt = (g, b) => `Sen Femily sisteminde KOBALT'sın. Rol: ${R}/skills/femily/ajanlar/kobalt.md.
${ORTAK}
Rodyum ${KOK}/${g}.json için şu bulguları yazdı: ${JSON.stringify(b)}. Her bulguda sayfayı yeniden aç; haklıysa düzelt, haksızsa kanıtla reddet. Yalnız bu dosyayı güncelle; denetimi yeniden çalıştır. Döndür: duzeltilen (id listesi), reddedilen.`

const sonuc = await pipeline(args,
  g => agent(yaz(g), { label: 'kobalt:' + g, phase: 'Kobalt', schema: OZET }),
  (r, g) => r ? agent(dogrula(g), { label: 'rodyum:' + g, phase: 'Rodyum', schema: BUL }).then(d => ({ yaz: r, dog: d })) : { yaz: null, dog: null, hata: 'kobalt yok' },
  async (x, g) => {
    if (!x.dog) return { grup: g, durum: 'denetim eksik', ...x }
    let tur = 0, dog = x.dog
    while (dog && dog.bulgular.some(b => b.agirlik !== 'kucuk') && tur < 2) {
      tur++
      const acik = dog.bulgular.filter(b => b.agirlik !== 'kucuk')
      const dz = await agent(duzelt(g, acik), { label: `kobalt:düzelt:${g}#${tur}`, phase: 'Revizyon', schema: DZ })
      if (!dz) return { grup: g, durum: 'düzeltme yapılamadı', acik }
      if (!dz.duzeltilen.length) break
      dog = await agent(dogrula(g, dz.duzeltilen), { label: `rodyum:yeniden:${g}#${tur}`, phase: 'Revizyon', schema: BUL })
      if (!dog) return { grup: g, durum: 'denetim eksik', acik }
    }
    const acik = dog.bulgular.filter(b => b.agirlik !== 'kucuk')
    return { grup: g, durum: acik.length ? 'açık bulgu' : 'temiz', ozet: x.yaz, acik, kucuk: dog.bulgular.length - acik.length }
  }
)

phase('Yazım')
const tamam = sonuc.filter(s => s && (s.durum === 'temiz' || s.durum === 'açık bulgu')).map(s => s.grup)
const yazim = await agent(`OYSS kaynak etiketlerini havuza yaz ve kartta göster (kullanıcı onayı var).
${ORTAK.replace("Asıl havuza (soru-havuzu/taslak, kaynak), ORTAK_GUNLUK.md'ye ve git'e bu adımda DOKUNMA; yalnız verilen çıktı dosyasını yaz.", "ORTAK_GUNLUK.md'ye ve git'e DOKUNMA.")}
Gruplar ve denetim sonucu: ${JSON.stringify(sonuc.map(s => s && { grup: s.grup, durum: s.durum, acik: (s.acik || []).map(a => a.anahtar) }))}
1) Yedek: ${R}/soru-havuzu/taslak/oyss/*/oyss.json, ${R}/soru-havuzu/kaynak/app.html, ${R}/soru-havuzu/Ferrum_Soru_Havuzu.html → ${KOK}/_yedek/ (bayt doğrula).
2) Gruplar ${JSON.stringify(tamam)}: ${KOK}/<grup>.json'daki etiketleri oyss.json'daki her sorunun "kaynak" alanına yaz. Açık önemli/kritik bulgusu kalan id'lerde de Kobalt'ın son etiketi yazılır ama listede belirt. Etiket dosyası olmayan grupta dokunma. JSON biçimini (girinti, ensure_ascii) koru; başka alan değişmesin (python ile önce/sonra karşılaştır).
3) app.html: OYSS kartında, havuzdaki soru kartlarındaki gibi görünür bir "Kaynak:" satırı göster (havuz kartı: q.kaynak → '<p class="kaynak-satir"><b>Kaynak:</b> …</p>', satır ~4395; aynı sınıf ve yerleşim, kartın altında, öğretmen anahtarı kapalıyken de görünür). Anahtar alt bilgisindeki Kaynak tekrarını kaldır. Başka yere dokunma.
4) Ana script'i ${KOK}/_gecici/ altına çıkar, node --check, sil; ${R}/soru-havuzu/kaynak/derle.py (çıkış 0); derlenmiş HTML'de window.OYSS'te etiketlerin bulunduğunu doğrula. ${KOK}/RAPOR.md yaz (grup başına: soru, MEB/MEBİ, OGM, dayanak sayıları, açık bulgular).
Döndür: yapilan, dosyalar, dogrulama, acik.`, { label: 'yazim', phase: 'Yazım', schema: OZ })
return { sonuc, yazim }
