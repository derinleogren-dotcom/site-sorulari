export const meta = {
  name: 'femily-uyaran-standart',
  description: 'OYSS kök ve uyaran kataloğunu standarda ve skill\'lere işle, paketle, denetle, yerel commit',
  phases: [{ title: 'İşleme' }, { title: 'Denetim' }, { title: 'Kapanış' }],
}
const R = '/Users/ykp/Desktop/FeWrite'
const U = R + '/soru-havuzu/revizyon/oyss/uyaran'
const ORTAK = `Ortam: Proje kullanıcının Mac'inde; Bash/Read/Write/Edit çağrılarına "_host": "yakup-macbook-pro" ekle, mutlak yol (zsh, python3; /tmp'ye yazma; dosya yazmak için Write aracı). Git push YOK. Alt ajan çalıştırma. Türkçe.`
const OZ = { type: 'object', properties: { yapilan: { type: 'array', items: { type: 'string' } }, dosyalar: { type: 'array', items: { type: 'string' } }, dogrulama: { type: 'string' }, acik: { type: 'array', items: { type: 'string' } } }, required: ['yapilan', 'dosyalar', 'dogrulama', 'acik'] }

phase('İşleme')
const isle = await agent(`OYSS kök ve uyaran kataloğunu standarda ve skill'lere işle (kullanıcı istedi; her izin var).
${ORTAK}
Kaynak: ${U}/OYSS_Kok_ve_Uyaran_Katalogu.md (Argon-Denetim: temiz). Önce şu 3 küçük bulguyu gider: (1) §1.2 "Etiket ile işlevin ayrıştığı kayıtlar" tablosunda 2107 7.3 önerisini "genelleme" yap, hipoteze çevrilecek kayıt sayısını 3'e indir (2105 5.4, 2106 6.3, 2107 7.1), U6 kartındaki sayıyı buna göre düzelt; (2) §1.2 işlev ölçütü tablosuna U1/U3 karar kuralı ekle: tek ifade, iki değişken arasında ilişki ve görev "test et" ise U3; set içinde ya da ilişki dışı bildirim ve görev "destekleniyor mu / ele" ise U1; (3) ${U}/_katalog_sayim.py satır ~139 bağlayıcı ifade etiket metnine "Belirlediğiniz" ve "Elde ettiğiniz" ekle, betiği yeniden çalıştır, sayılar katalogla aynı mı bak.
Sonra:
a) ${R}/standart/OYSS_Kok_ve_Uyaran_Katalogu.md olarak kopyala (başa: '> Kaynak: 207 Ferrum OYSS sorusu (722 alt soru) ve MEB/OGM Yazılıya Hazırlanıyorum kitapçıkları (88 alt soru) taraması; Argon-Denetim doğruladı (14.12.2026). Ham veri ve sayım betiği: soru-havuzu/revizyon/oyss/uyaran/.').
b) ${R}/standart/OYSS_Yazim_ve_Puanlama_Kurallari.md'ye kısa bir bölüm ekle: "Kök ve uyaran kataloğu" — OYSS sorusu yazarken uyaran türü (U-kodu) ve kök kalıbı (K-kodu) bu katalogdan seçilir; kaçınılacak kökler; Ferrum–MEB farkından çıkan 3–5 yazım önceliği (gerekçelendirme köklerini artır, model/diyagram uyaranı ekle, tabloya atıf yap, genellemeyi sına→geliştir→uygula zinciri vb. — katalogdaki önerilerden al).
c) ${R}/standart/skill_derle.py PLAN'ındaki OYSS listesine katalogu ekle (soru-motoru ve femily references). skills/femily/ajanlar/grafit.md ve argon-denetim.md'deki OYSS satırına katalogu da an.
d) python3 ${R}/standart/skill_derle.py --paket (çıkış 0, uyarı yok); skills/*/references kopyalarının standart/ ile aynı olduğunu cmp ile doğrula; femily.skill ve soru-motoru.skill içinde katalog var mı bak.
Döndür: yapilan, dosyalar, dogrulama, acik.`, { label: 'isle', phase: 'İşleme', schema: OZ })

phase('Denetim')
const den = await agent(`Sen Femily sisteminde ARGON-DENETİM'sin: ${R}/skills/femily/ajanlar/argon-denetim.md. DOSYA YAZMA.
${ORTAK}
İşleme özeti: ${JSON.stringify(isle).slice(0, 5000)}
Kontrol: 3 küçük bulgu giderilmiş mi; standart/OYSS_Kok_ve_Uyaran_Katalogu.md revizyondaki katalogla (baş satır dışında) aynı mı; OYSS_Yazim_ve_Puanlama_Kurallari.md'ye eklenen bölüm katalogla ve mevcut OY kurallarıyla çelişiyor mu; skill kopyaları ve paketler güncel mi; skill_derle.py değişikliği yalnız katalog eklemesi mi.
Bulgu: {yer, sorun, oneri, agirlik}. Son satır: 'SONUÇ: temiz' ya da bulgu listesi.`, { label: 'denetim', phase: 'Denetim' })

phase('Kapanış')
const kap = await agent(`Kapanış.
${ORTAK}
1) ${R}/ORTAK_GUNLUK.md sonuna yeni kayıt ekle: '## 2026-12-14 · Claude · bitti (OYSS kök ve uyaran kataloğu)' + İş (207 Ferrum OYSS sorusu ve MEB/OGM kitapçıkları tarandı; 22 uyaran türü, 28 kök kalıbı, kaçınılacak 6 kök; Ferrum–MEB farkı; Argon-Denetim doğruladı), Dosyalar (standart/OYSS_Kok_ve_Uyaran_Katalogu.md, standart/OYSS_Yazim_ve_Puanlama_Kurallari.md, standart/skill_derle.py, skills/femily/ajanlar/grafit.md, argon-denetim.md, skills/*, paket/*.skill, soru-havuzu/revizyon/oyss/uyaran/), Sonuç (denetim: ${String(den).slice(-400).replace(/`/g, "'")}).
2) git (dal ortak-calisma): yalnız bu işin dosyalarını ve günlüğü ekle (git add ile adları ver; _yedek altındaki büyük HTML kopyalarını, .DS_Store, .claude/settings.local.json ve standart/aktar/ ekleme). Tek yerel commit; başlık 'OYSS kök ve uyaran kataloğu: standart ve skill\\'lere'; gövdede kısa döküm; sonuna:
Co-Authored-By: Claude Opus 5.5 <noreply@anthropic.com>
Claude-Session: https://claude.ai/code/session_01Ty1uPdAyBXqhRjtxnG1uDP
PUSH YAPMA. Döndür: commit hash, dosyalar, açık kalanlar.`, { label: 'kapanis', phase: 'Kapanış', schema: OZ })
return { isle, den, kap }
