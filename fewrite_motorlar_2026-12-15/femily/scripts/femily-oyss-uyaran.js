export const meta = {
  name: 'femily-oyss-uyaran',
  description: 'OYSS soru kökleri ve uyaran türleri: 207 Ferrum OYSS sorusu ile MEB/OGM OYSS kitapçıkları taranır; kök kalıpları ve uyaran türleri (önerme, genelleme, hipotez, iddia…) kataloglanır, bağımsız doğrulanır',
  phases: [{ title: 'Tarama' }, { title: 'Sentez' }, { title: 'Doğrulama' }],
}
const R = '/Users/ykp/Desktop/FeWrite'
const OUT = R + '/soru-havuzu/revizyon/oyss/uyaran'
const ORTAK = `Ortam: Proje kullanıcının Mac'inde; Mac dosyaları için Bash/Read/Write/Edit çağrılarına "_host": "yakup-macbook-pro" ekle, mutlak yol (zsh, python3; /tmp'ye yazma; dosya yazmak için Write aracı). Bulut dosyaları (_host YOK): MEB/OGM OYSS "Yazılıya Hazırlanıyorum" kitapçık sayfa görüntüleri /home/user/femily/oyss/meb9/g-NN.png, meb10/, meb11/ ve kılavuz /home/user/femily/oyss/kilavuz/ (Read ile resim olarak aç); OYSS kuralları /home/user/femily/oyss/OYSS_Yazim_ve_Puanlama_Kurallari.md ve Mac'te ${R}/standart/OYSS_Yazim_ve_Puanlama_Kurallari.md. Havuz dosyalarına, ORTAK_GUNLUK.md'ye ve git'e DOKUNMA; yalnız ${OUT}/ altına yaz. Alt ajan çalıştırma. Türkçe.
Terimler: KÖK = alt sorudaki görev cümlesi (kalın; ör. "…açıklayınız", "…karşılaştırınız", "…gerekçelendiriniz"). UYARAN = öğrenciye verilen ve üzerinde iş yapılan malzeme: önerme, genelleme, hipotez, iddia/öğrenci görüşü, tahmin, model/çizim, veri tablosu, grafik, deney düzeneği/işlem basamakları, gözlem kaydı, kavram haritası, metin/haber, formül/denklem, karşı örnek vb. Bir alt soruda birden çok uyaran olabilir.`
const KAT = { type: 'object', properties: {
  kok_kaliplari: { type: 'array', items: { type: 'object', properties: { kalip: { type: 'string' }, fiil: { type: 'string' }, adet: { type: 'number' }, ornekler: { type: 'array', items: { type: 'string' } }, olctugu: { type: 'string' } }, required: ['kalip', 'adet', 'ornekler'] } },
  uyaranlar: { type: 'array', items: { type: 'object', properties: { tur: { type: 'string' }, tanim: { type: 'string' }, adet: { type: 'number' }, tipik_kok: { type: 'array', items: { type: 'string' } }, ornekler: { type: 'array', items: { type: 'string' } } }, required: ['tur', 'tanim', 'adet', 'ornekler'] } },
  dosya: { type: 'string' }, not: { type: 'string' } }, required: ['kok_kaliplari', 'uyaranlar', 'not'] }

phase('Tarama')
const [ferrum, meb] = await parallel([
  () => agent(`Ferrum'un 207 OYSS sorusunun köklerini ve uyaranlarını çıkar.
${ORTAK}
Veri: ${R}/soru-havuzu/taslak/oyss/*/oyss.json (her soruda on = bağlam, tb = tablolar, gr/gs = görsel tarifleri, parcalar[] = alt sorular: görev metni, cevap türü; puanlama). python ile 722 alt sorunun görev metnini çıkar; kök fiillerini ve kalıplarını sınıflandır (fiil + nesne kalıbı, ör. "X'i Y açısından karşılaştırınız"); her alt soruda kullanılan uyaranı/uyaranları belirle (bağlam ve görevden). Gerekirse elle örnekle. Ham sınıflamayı ${OUT}/ferrum_siniflama.json olarak yaz (alt soru başına: id/no, kök fiil, kalıp, uyaran türleri).
Döndür: kök kalıpları (sıklıkla), uyaran türleri (tanım, sıklık, tipik kök, 2–3 gerçek örnek, id/no ile), not (dengesizlikler: hangi uyaran az/çok, hangi sınıf/ÖÇ'de hiç yok).`, { label: 'ferrum-tarama', phase: 'Tarama', schema: KAT }),
  () => agent(`MEB/OGM OYSS örnek kitapçıklarının köklerini ve uyaranlarını çıkar.
${ORTAK}
Kitapçık görüntülerini (meb9 27, meb10 24, meb11 23 sayfa, kılavuz) Read ile tek tek aç; her alt sorunun kök cümlesini aynen yaz, uyaranını belirle. Sayfa ve soru numarasıyla ${OUT}/meb_siniflama.json olarak yaz (kitapçık, sayfa, soru/alt soru, kök, kalıp, uyaran türleri).
Döndür: kök kalıpları (sıklık, gerçek örnekler sayfa numarasıyla), uyaran türleri (tanım, sıklık, tipik kök, örnekler), not (MEB'in sık kullandığı ama ayırt edici kalıplar; kılavuzun kök ve uyaran hakkında söyledikleri).`, { label: 'meb-tarama', phase: 'Tarama', schema: KAT }),
])

phase('Sentez')
const sentez = await agent(`OYSS kök ve uyaran kataloğu yaz.
${ORTAK}
Girdiler: Ferrum taraması ${JSON.stringify(ferrum).slice(0, 14000)} | MEB taraması ${JSON.stringify(meb).slice(0, 14000)} | ham dosyalar ${OUT}/ferrum_siniflama.json, ${OUT}/meb_siniflama.json.
${OUT}/OYSS_Kok_ve_Uyaran_Katalogu.md yaz:
1) Uyaran türleri kataloğu: her tür için kod (U1, U2…), ad (önerme, genelleme, hipotez, iddia/görüş, tahmin, model, veri tablosu, grafik, deney/işlem basamakları, gözlem, kavram haritası, metin, denklem, karşı örnek… — veriden ne çıkıyorsa), tanım, nasıl yazılır (biçim kuralı: ör. önerme kutusu, öğrenci adıyla iddia), uygun kökler, MEB örneği (kitapçık/sayfa/soru), Ferrum örneği (id/no), MEB sıklığı – Ferrum sıklığı.
2) Kök kalıpları kataloğu: kod (K1…), fiil ve kalıp, ölçtüğü beceri/süreç bileşeni, hangi uyaranla eşleşir, MEB ve Ferrum örneği, sıklıklar; kaçınılacak kökler (belirsiz, çok parçalı, cevabı veren).
3) Uyaran × kök eşleşme tablosu.
4) Ferrum ile MEB farkı: Ferrum'da az/çok/hiç kullanılmayan uyaranlar ve kökler; öneriler (ör. "genelleme sınama" uyaranı artırılmalı).
5) Yazım kuralları: her uyaran türü için 2–4 maddelik "nasıl yazılır" (OY kurallarıyla çelişmeden; çelişki varsa belirt).
Gerçek örnek dışında örnek uydurma; sayıları ham dosyadan say. Döndür: dosya yolu ve kısa özet (kaç uyaran türü, kaç kök kalıbı, en büyük 5 fark).`, { label: 'sentez', phase: 'Sentez' })

phase('Doğrulama')
const dog = await agent(`Sen Femily sisteminde ARGON-DENETİM'sin (dil ve biçim denetçisi): ${R}/skills/femily/ajanlar/argon-denetim.md. DOSYA YAZMA.
${ORTAK}
${OUT}/OYSS_Kok_ve_Uyaran_Katalogu.md'yi bağımsız denetle: (1) en az 10 MEB örneğini kitapçık görüntüsünde aç (alıntı birebir mi, sayfa doğru mu); (2) en az 10 Ferrum örneğini oyss.json'da bul; (3) sıklıkları ham sınıflama dosyalarından python ile yeniden say; (4) uyaran tanımları birbirinden ayrık mı, aynı şeye iki ad verilmiş mi; (5) yazım kuralları OYSS_Yazim_ve_Puanlama_Kurallari.md ile çelişiyor mu.
Bulgu: {yer, sorun, oneri, agirlik: kritik|onemli|kucuk}. Sonunda 'temiz' ya da bulgu listesi.`, { label: 'argon-dogrulama', phase: 'Doğrulama' })
return { ferrum, meb, sentez, dog }
