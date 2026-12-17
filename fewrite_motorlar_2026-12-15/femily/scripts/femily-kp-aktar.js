export const meta = {
  name: 'femily-kp-aktar',
  description: 'KP boşluk soruları: açık bulgusu kalmayan soruları ÖSYM biçimine getirip ana havuza aktarır (yedek → aktarım → ham() doğrulama → derle.py) ve bağımsız denetler',
  phases: [{ title: 'Aktarım' }, { title: 'Denetim' }],
}
const R = '/Users/ykp/Desktop/FeWrite'
const KP = R + '/soru-havuzu/revizyon/kp-bosluk/v1'
const ORTAK = `Ortam: Proje kullanıcının Mac'inde. Mac dosyaları için Bash/Read/Write/Edit çağrılarına "_host": "yakup-macbook-pro" ekle, mutlak yol kullan (zsh). Mac korumalı alanı /tmp'ye yazmayı reddeder; geçici dosyaları ${KP}/_aktar/_gecici/ altına yaz, bitince sil. Dosya yazmak için Write aracını kullan (Bash heredoc değil). ORTAK_GUNLUK.md'ye ve git'e DOKUNMA. Alt ajan çalıştırma. Türkçe.`
const OZ = { type: 'object', properties: { yapilan: { type: 'array', items: { type: 'string' } }, aktarilan: { type: 'number' }, atlanan: { type: 'array', items: { type: 'string' } }, dosyalar: { type: 'array', items: { type: 'string' } }, dogrulama: { type: 'string' }, acik: { type: 'array', items: { type: 'string' } } }, required: ['yapilan', 'aktarilan', 'dosyalar', 'dogrulama', 'acik'] }

phase('Aktarım')
const aktar = await agent(`KP boşluk sorularını ANA HAVUZA aktar (kullanıcı onayı var: "onay gereken her şeyi onaylıyorum").
${ORTAK}
Girdi: aktarılacak sorular listesi (parti → temiz soru kimlikleri "<grup>/<9xx>") aşağıda. Sorular ${KP}/<parti>/sorular.json dosyalarında (önce yapısını incele). Açık bulgulu sorular ve 10-4-2 partisinin tamamı AKTARILMAZ (listede yok).
Hedef: ${R}/soru-havuzu/taslak/konu/<grup>/sorular.json (grup = soru kimliğinin ilk kısmı, ör. 9-1-4). Havuzun yapısını ve okuyucusunu incele: ${R}/denetim/tarama/kaynak.py (ham()), ${R}/soru-havuzu/kaynak/derle.py, konular.json. Grubun klasörü yoksa ya da grup konular.json'da yoksa aktarma, 'acik'a yaz.
Adımlar:
1) Yedek: etkilenecek her sorular.json'u ${KP}/_aktar/_yedek/ altına klasör yapısıyla kopyala, bayt bayt doğrula.
2) Kimlik: her soruya hedef dosyada çakışmayan yeni sayısal id ver (dosyadaki en büyük id + 1'den sırayla). Eski KP kimliğini (ör. "9-1-4/905") soru kaydında bir kaynak/not alanına (havuzda böyle bir alan varsa onu kullan; yoksa 'kp_kaynak') yaz. Kaynak etiketi (MEB/MEBİ ilişkisi) alanını koru.
3) ÖSYM biçimi (standart/OSYM_Yazim_ve_Dizgi_Kurallari.md): öncül girişi (ks2) kalın ve noktalamasız ("Buna göre," → "Buna göre"), kök vurgusu ÖY-V1/V2 (olumsuz yüklem altı çizili __değildir__, 'hatalıdır' da çizilir; 'yanlış verilmiştir' gibi hata bulma kalıpları çizilmez), gövde cümlesi ks2'de kalmışsa on'a. Yaptığın her dönüşümü listele.
4) Cevap harfi dağılımı: aktarılan sorularda grup içinde aynı harf art arda 3'ten fazla gelmesin; gerekiyorsa seçenek sırasını karıştırıp anahtarı güncelle (içerik değişmez; 'Yalnız I / I ve II…' gibi sıralı seçeneklerin sırasını bozma).
5) Betik ${KP}/_aktar/aktar.py: --kuru ile dene, sonra yaz. JSON biçimini (girinti, ensure_ascii) mevcut dosyayla aynı tut.
6) Doğrula: kaynak.ham() ile toplam soru sayısı önce + aktarılan = sonra; her aktarılan soru ham() içinde id'siyle bulunuyor ve anahtarı KP dosyasındakiyle (karıştırıldıysa yeni anahtarla) tutarlı; başka soru değişmedi. Sonra ${R}/soru-havuzu/kaynak/derle.py çalıştır (çıkış 0).
7) ${KP}/RAPOR.md yaz: parti parti yazılan/temiz/aktarılan/açık bulgulu sayıları (açık bulgulu soruların listesi ve bulgu dosyası yolları: bulutta /home/user/femily/setler/devam/kp_acik_<parti>.json — bu dosyaları okuyamazsın, yalnız yolunu yaz), eski→yeni id eşlemesi, ÖSYM dönüşümleri.
Aktarılacaklar: ${JSON.stringify(args.liste)}
Parti sonuç özetleri: ${JSON.stringify(args.ozet)}
Döndür: yapilan, aktarilan, atlanan (neden), dosyalar, dogrulama, acik.`, { label: 'aktar', phase: 'Aktarım', schema: OZ })

phase('Denetim')
const den = await agent(`Sen Femily sisteminde ARGON-DENETİM'sin: ${R}/skills/femily/ajanlar/argon-denetim.md. KP sorularının ana havuza aktarımını bağımsız denetle; DOSYA DEĞİŞTİRME (geçici betikleri ${KP}/_aktar/_gecici/ altında çalıştır, sonra sil).
${ORTAK}
Kontrol: (1) ${KP}/_aktar/_yedek/ ile hedef dosyaları karşılaştır: yalnız yeni sorular eklenmiş, eski sorular bayt düzeyinde aynı mı; (2) aktarılan her soru listede var mı, listede olmayan (açık bulgulu ya da 10-4-2) soru aktarılmış mı; (3) id çakışması var mı; (4) ÖSYM biçimi: ks2 noktalamasız, kök vurgusu doğru, gövde on'da; (5) anahtar harfi: karıştırılan sorularda doğru seçenek içeriği aynı mı; (6) kaynak.ham() ve derlenmiş HTML (${R}/soru-havuzu/Ferrum_Soru_Havuzu.html) yeni soruları içeriyor mu; (7) RAPOR.md sayıları tutarlı mı.
Liste: ${JSON.stringify(args.liste)}
Aktarım özeti: ${JSON.stringify(aktar).slice(0, 5000)}
Bulgu biçimi: {yer, sorun, oneri, agirlik: kritik|onemli|kucuk}. Sonunda 'temiz' ya da bulgu listesi.`, { label: 'aktar-denetim', phase: 'Denetim' })
return { aktar, den }
