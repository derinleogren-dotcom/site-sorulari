#!/usr/bin/env python3
"""Femily iş panosu: workflow günlüklerinden durum çıkarır, index.html yazar.
Kullanım: python3 yap.py '<saat>' '<kp_sayilari_json>'"""
import json, sys, collections, html
W = '/root/.claude/projects/-home-user/2300cc99-d5a4-5201-961d-d14c1e0fbaa2/subagents/workflows/'
RUNS = json.load(open('/home/user/femily/pano/runs.json'))
saat = sys.argv[1]
kp = json.loads(sys.argv[2]) if len(sys.argv) > 2 else {}
oy = json.loads(sys.argv[3]) if len(sys.argv) > 3 else {}

def oku(run):
    """Etiket başına en son başlatılan ajanı esas alır: sınırda düşüp yeniden başlatılanların eski kayıtları sayılmaz."""
    st, bt = collections.Counter(), collections.Counter()
    son, res = {}, set()
    try:
        for l in open(W + run + '/journal.jsonl'):
            try: j = json.loads(l)
            except Exception: continue
            if j.get('type') == 'started': son[j.get('label')] = (j.get('agentId'), j.get('phase'))
            elif j.get('type') == 'result': res.add(j.get('agentId'))
    except FileNotFoundError: pass
    calisan = []
    import os, time
    simdi = time.time()
    for lab, (aid, ph) in son.items():
        st[ph] += 1
        if aid in res: bt[ph] += 1
        else:
            f = W + run + f'/agent-{aid}.jsonl'
            # yalnız son 15 dakikada transkripti değişen ajan "çalışıyor" sayılır; sınırda düşmüş eski kayıtlar sayılmaz
            if os.path.exists(f) and simdi - os.path.getmtime(f) < 900: calisan.append(lab)
            else: st[ph] -= 1
    return st, bt, calisan

ISLER = [
  dict(ad='Kaynak etiketi · 5.192 soru', run=None, bitti=True,
       ozet='5.192 sorunun 5.178’ine MEB/MEBİ/program etiketi yazıldı, ana havuza aktarıldı, sayfada “Kaynak:” satırı görünüyor. 9-3-1’de metni değişen 14 soru revizyonla gelecek.',
       asamalar=[('Kobalt yazdı', 1, 1), ('Rodyum denetledi', 1, 1), ('Havuza aktarıldı', 1, 1), ('HTML derlendi', 1, 1)]),
  dict(ad='B1–B7 bağlam setleri · 26 soru', run=None, bitti=True, durum='Bitti · kapı geçmedi',
       ozet='9-3-1 metalik bağ bağlam setleri 6 tur kurul + Codex kör çözüm + düzeltmeden geçti; kapı geçmedi: 15 önemli bulgu açık (B1 seti 169–172, 190, 191; 170 iki cevaplı). Havuza aktarılmadı. 193→A, 194→D anahtarları uzlaşıyla belirlendi. Rapor: revizyon/9-3/v1/femily/B1-B7/t6/FEMILY_RAPOR.md.',
       asamalar=[('Kurul + Codex kör çözüm', 1, 1), ('Düzeltme ve yeniden denetim', 1, 1), ('Kapı ve rapor', 1, 1)]),
  dict(ad='KP boşlukları · 131 madde → 310 yeni soru', run=None, bitti=True, durum='Bitti · aktarım sırada',
       ozet='17 parti, 310 soru; her parti Platin, Titrasyon-Denetim, Codex kör çözümü, Argon-Denetim ve Rodyum ile 3 tur denetlendi. Açık bulgusu kalmayan 141 soru ana havuza aktarılacak (ÖSYM 3. tur bitince; yedek + ham() doğrulama + derle.py + Argon-Denetim). 10-4-2 partisi aktarılmıyor (konu 10-4-1 ile zaten karşılanmış). 169 açık bulgulu soru listelendi.',
       asamalar=[('Grafit yazdı (310)', 1, 1), ('Kurul + Codex kör çözüm', 1, 1), ('2 düzeltme turu', 1, 1), ('141 temiz soru seçildi', 1, 1)]),
  dict(ad='Codex görselleri · 9-3-1 B1–B7 bağlam sahneleri', run=RUNS['gorsel'],
       ozet='Codex bulutta çiziyor: her sahne kendi akışında (7). Krom çizim görevini yazar (t6 sürümündeki sahne tarifi, cevapsız paket), Codex gerçekçi katmanı imagegen ile, etiket ve tanecikleri vektörle çizer; Prizma bağımsız denetler (tarife uyum, bilimsel doğruluk, okunurluk, ÖSYM dizgisi); en çok 2 düzeltme turu. B1 yalnız tarif değiştiyse yeniden çizilir.',
       fazlar=['Krom', 'Codex', 'Prizma', 'Düzeltme', 'Teslim'], sonraki='Önizleme sayfası (PNG) yayımlanacak; KP ve OYSS görselleri ile OYSS Codex karşı denetimi sırada.'),
  dict(ad='OYSS kök ve uyaran kataloğu', run=None, bitti=True, asamalar=[('Tarama: 722 Ferrum + 88 MEB alt soru', 1, 1), ('Katalog: 22 uyaran, 28 kök', 1, 1), ('Argon-Denetim: temiz', 1, 1), ('Standart + skill, commit 5b06eff', 1, 1)],
       ozet='207 Ferrum OYSS sorusunun 722 alt sorusu ile MEB/OGM OYSS kitapçıkları taranıyor: görev kökleri (açıklayınız, karşılaştırınız, gerekçelendiriniz…) ve uyaran türleri (önerme, genelleme, hipotez, iddia, tahmin, model, tablo, grafik, deney…). Katalog, Ferrum–MEB farkı ve yazım kuralları; Argon-Denetim doğrular.',
       fazlar=['Tarama', 'Sentez', 'Doğrulama', 'Düzeltme', 'Yeniden denetim', 'İşleme', 'Denetim', 'Kapanış'], sonraki='Çıktı: revizyon/oyss/uyaran/OYSS_Kok_ve_Uyaran_Katalogu.md; onaylanınca standarda ve skill’lere.'),
  dict(ad='OYSS kaynak etiketi · 207 soru', run=None, bitti=True, asamalar=[('Kobalt: 207/207 etiket', 1, 1), ('Rodyum: 17 grup temiz', 1, 1), ('Havuza yazıldı, kartta Kaynak satırı', 1, 1), ('Yerel commit a720aea', 1, 1)],
       ozet='Havuzdaki öbür sorular gibi her OYSS sorusuna KE etiketi: MEB/MEBİ ders kitabı karşılığı (sayfa açılarak), varsa OGM Materyal benzeri, yoksa program dayanağı. Kobalt yazar, Rodyum denetler (en çok 2 düzeltme turu); sonra oyss.json’a yazılır, OYSS kartında “Kaynak:” satırı, derleme.',
       fazlar=['Kobalt', 'Rodyum', 'Revizyon', 'Yazım'], sonraki='Bitince günlük kapanır, Mac’te yerel commit.'),
  dict(ad='Toparlama · skill, son derleme, günlük, commit', run=None, bitti=True, asamalar=[('OYSS kuralları skill’lere, 16 paket', 1, 1), ('Son derleme (207 OYSS + 123 KP)', 1, 1), ('Günlük kapandı, yerel commit 1844e88', 1, 1)],
       ozet='OYSS kuralları standart/ ve skill’lere; ÖSYM 3. tur, OYSS ve KP denetimlerinden kalan küçük düzeltmeler; skill_derle --paket; Ferrum_Soru_Havuzu.html son derleme; ORTAK_GUNLUK kapanış; Mac’te yerel commit (push kullanıcıda).',
       fazlar=['Skill', 'Kapanış'], sonraki='GitHub: Mac’te uzak depo tanımlı değil; push komutları kullanıcıya verildi.'),
  dict(ad='KP aktarımı · 123 soru → ana havuz', run=None, bitti=True, asamalar=[('123 soru aktarıldı (ham 5192→5315)', 1, 1), ('18 soru: id aralığı dolu, bekliyor', 1, 1), ('Argon-Denetim: kritik yok', 1, 1)],
       ozet='Açık bulgusu kalmayan 141 KP sorusu ÖSYM biçiminde taslak/konu/<grup>/sorular.json’a yeni id’lerle eklenir; yedek, ham() doğrulama, derle.py, RAPOR.md; Argon-Denetim denetler.',
       fazlar=['Aktarım', 'Denetim'], sonraki='Sonra toparlama: OYSS kuralları skill’lere, skill paketleri, son derleme, günlük, yerel commit.'),
  dict(ad='OYSS aktarımı · 207 soru → havuz sayfası', run=None, bitti=True, asamalar=[('taslak/oyss (17 grup)', 1, 1), ('window.OYSS + OYSS sekmesi', 1, 1), ('Prizma: 5 küçük', 1, 1)],
       ozet='taslak/oyss/<grup>/oyss.json (hazırlık sorusu, zümre için değil); derle.py window.OYSS gömer; havuz sayfasına OYSS sekmesi (kart, X.Y alt sorular, puan rozetleri, öğretmen anahtarı). Prizma denetler.',
       fazlar=['Aktarım', 'Sayfa', 'Denetim'], sonraki='Sonra KP aktarımı (141 soru) ÖSYM 3. tur bitince.'),
  dict(ad='ÖSYM kuralları · 3. tur', run=None, bitti=True, durum='Bitti · son düzeltmeler toparlamada', asamalar=[('Standart + araç + sayfa', 1, 1), ('hatalıdır: 3 kök çizildi', 1, 1), ('Prizma son denetim', 1, 1)],
       ozet='2. tur Prizma bulguları (soru_tipleri.json virgüllü kalıplar, dizgi aracında satır başlığı) + kararlar: "hatalıdır" altı çizilir; soru içi veri tabloları ince düz siyah çerçeve, köşesiz. Dizgi aracı ve havuz sayfası bitti; veri listesi → Argon-Denetim onayı → yazım → Prizma.',
       fazlar=['Hazırlık', 'Onay', 'Yazım', 'Son denetim'], sonraki='Bitince sırayla: KP aktarımı (141 soru), OYSS aktarımı (207 soru) + havuz sayfasına OYSS sekmesi.'),
  dict(ad='ÖSYM kuralları · 2. tur', run=None, bitti=True,
       ozet='Kural matrisine 38 ÖY kuralı; eski standartlar virgülsüz; dizgi aracında 2+2+1 ve tablo başlığı; havuz sayfasında içerik türüne göre dizilim; 104 veri kaydı (Argon onayı) yazıldı. Prizma: kritik yok.',
       asamalar=[('Hazırlık', 1, 1), ('Argon-Denetim onayı', 1, 1), ('Yazım + derleme', 1, 1), ('Prizma son denetim', 1, 1)]),
  dict(ad='ÖSYM kurallarını uygulama (1. tur)', run=None, bitti=True,
       ozet='Havuz sayfası: seçenek harfi normal, öncül girişi kalın, asılı girinti, 4 dizilim, tablo başlığı krem. PDF dizgisi. Standartlar ve skill\'ler. Veri: 1.682 dönüşüm (girişler ks2\'ye, "Buna göre" virgülsüz, olumsuz köke çizgi, öbek öncül noktalaması); 13 red. HTML derlendi. Prizma son denetimi yapıldı.',
       asamalar=[('Hazırlık (4 ajan)', 1, 1), ('Argon-Denetim onayı', 1, 1), ('Yazım + derleme', 1, 1), ('Prizma son denetim', 1, 1)]),
  dict(ad='ÖSYM yazım ve dizgi kuralları (inceleme)', run=None, bitti=True,
       ozet='TYT 2018–2026: 38 kural (kök, öncül, seçenek, vurgu, birim, tablo, sayfa, cevap dağılımı); 22 doğru, 15 düzeltilerek doğrulandı. Belge: standart/OSYM_Yazim_ve_Dizgi_Kurallari.md.',
       asamalar=[('9 ajan inceledi', 1, 1), ('Birleştirme + Ferrum karşılaştırma', 1, 1), ('2 bağımsız doğrulama', 1, 1)]),
  dict(ad='OYSS havuzu · 69 ÖÇ → 207 yeni açık uçlu soru', run=None, bitti=True, durum='Bitti · aktarım sırada',
       ozet='27 parça, 207 soru (kolay/orta/zor; MEB biçimi, TAM/KISMİ/SIFIR puanlama). Platin + Argon-Denetim, Codex anahtarı görmeden karşı çözüm, 31 açık bulgu toplu düzeltmeyle kapandı: 27/27 temiz. Sırada: taslak/oyss aktarımı, derle.py window.OYSS, havuz sayfasına OYSS sekmesi (hazırlık sorusu, zümre için değil).',
       asamalar=[('Grafit yazdı', 1, 1), ('Platin + Argon-Denetim', 1, 1), ('Codex karşı denetim (27)', 1, 1), ('Toplu düzeltme (19 parça)', 1, 1)]),
  dict(ad='OYSS kuralları ve havuz planı', run=None, bitti=True,
       ozet='Kılavuz + MEB 9/10/11 hazırlık kitapçıkları: 54 kural (27 doğru, 27 düzeltildi). En büyük açıklar: KISMİ başlığı (0/111), SIFIR cümlesi (33/111 birebir), X.Y numaralama, yönerge (0/36), güçlük alanı, zümre taahhüdü. Plan: 69 ÖÇ, genişletilmiş hedef 243.',
       asamalar=[('Kitapçık incelemesi', 1, 1), ('Birleştirme + Ferrum karşılaştırma', 1, 1), ('Bağımsız doğrulama', 1, 1)]),
]
FAZ_AD = {'Paket': 'Cevapsız paket', 'Kurul': 'Kurul + Codex kör çözüm', 'Revizyon': 'Düzeltme', 'Yeniden denetim': 'Yeniden denetim', 'Tartışma': 'Tartışma', 'Kapı': 'Kapı ve rapor',
          'Grafit': 'Grafit yazıyor', 'Krom': 'Krom çizim görevi', 'Codex': 'Codex çiziyor', 'Prizma': 'Prizma denetimi', 'Düzeltme': 'Krom düzeltme notu', 'Teslim': 'Mac revizyonuna teslim', 'Denetim': 'Platin + Argon-Denetim', 'İnceleme': 'Kitapçık incelemesi', 'Sentez': 'Birleştirme + Ferrum karşılaştırma', 'Doğrulama': 'Bağımsız doğrulama', 'Son': 'Son belge'}
e = html.escape
kart = []; bit = []
ISLER = [i for i in ISLER if not i.get('bitti')] + [i for i in ISLER if i.get('bitti')]
toplam_aktif = 0
for i in ISLER:
    satir = []
    if i.get('bitti'):
        durum, renk = i.get('durum', 'Bitti'), 'ok'
        for a, b, t in i['asamalar']:
            satir.append(f'<div class="f"><span>{e(a)}</span><b class="bar"><i style="width:100%"></i></b><em>tamam</em></div>')
        calisan = []
    else:
        runs = i['run'] if isinstance(i['run'], list) else [i['run']]
        st, bt, calisan = collections.Counter(), collections.Counter(), []
        for r in runs:
            a, b, c = oku(r); st.update(a); bt.update(b); calisan += c
        for r in i.get('eski', []):
            a, b, c = oku(r); st.update(b); bt.update(b)
        toplam_aktif += len(calisan)
        durum, renk = 'Sürüyor', 'go'
        for f in i['fazlar']:
            s, b = st.get(f, 0), bt.get(f, 0)
            if not s and f in ('Tartışma',): continue
            w = 0 if not s else round(100 * b / s)
            ne = 'sırada' if not s else (f'{b}/{s} ajan bitti')
            satir.append(f'<div class="f{" bos" if not s else ""}"><span>{e(FAZ_AD.get(f, f))}</span><b class="bar"><i style="width:{w}%"></i></b><em>{ne}</em></div>')
    ek = ''
    if i.get('hedef'):
        d = oy if i.get('say') == 'oyss' else kp
        n = sum(d.values())
        ek = f'<p class="sayi"><strong>{n}</strong> / {i["hedef"]} soru yazıldı · {len(d)}/{i.get("parti", 17)} parti</p>'
    cal = ''.join(f'<li>{e(x)}</li>' for x in calisan[:14]) + (f'<li>… ve {len(calisan) - 14} ajan daha</li>' if len(calisan) > 14 else '')
    (bit if i.get('bitti') else kart).append(f'''<article class="{renk}"><header><h2>{e(i["ad"])}</h2><span class="d">{durum}</span></header>
<p>{e(i["ozet"])}</p>{ek}<div class="fz">{"".join(satir)}</div>
{f'<p class="k">Şu an çalışan ajan: {len(calisan)}</p><ul>{cal}</ul>' if cal else ''}
{f'<p class="n"><b>Sonra:</b> {e(i["sonraki"])}</p>' if i.get("sonraki") else ''}</article>''')

sayfa = f'''<!DOCTYPE html><html lang="tr"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><meta http-equiv="refresh" content="150">
<title>Femily iş panosu</title>
<meta name="claude:search" content="Ferrum Yayınları soru havuzu işlerinin durum panosu. Her iş için aşamalar, ilerleme çubukları ve şu an çalışan ajanlar görünür. Proje takip ve iş izleme ekranı.">
<link href="https://fonts.googleapis.com/css2?family=Red+Hat+Display:wght@800&family=Red+Hat+Text:wght@400;600&display=swap" rel="stylesheet">
<style>
:root{{color-scheme:dark;--bg:#0b1433;--ink:#eef1ff;--mute:#9aa6d6;--line:#22306a;--a:#4fc1c6;--b:#f7e463;--c:#e8452c;--p:#121d47}}
*{{box-sizing:border-box;min-width:0}}
body{{margin:0;background:var(--bg);color:var(--ink);font:16px/1.55 "Red Hat Text",system-ui,sans-serif;overflow-x:clip}}
main{{max-width:1240px;margin:auto;padding:28px 18px 48px}}
h1{{font:800 clamp(32px,5vw,50px)/1.05 "Red Hat Display",sans-serif;margin:0 0 6px}}
.ust{{display:flex;flex-wrap:wrap;gap:8px 24px;align-items:baseline;color:var(--mute);margin-bottom:22px}}
.ust strong{{color:var(--b);font-size:22px}}
.grid{{display:grid;grid-template-columns:repeat(auto-fit,minmax(min(100%,520px),1fr));gap:16px}}
article{{background:var(--p);border:1px solid var(--line);border-radius:14px;padding:18px 18px 14px}}
article.ok{{border-color:#2f6b5c}}
header{{display:flex;justify-content:space-between;gap:12px;align-items:flex-start}}
h2{{font:800 21px/1.2 "Red Hat Display",sans-serif;margin:0}}
.d{{flex:none;font-weight:600;font-size:13px;padding:3px 10px;border-radius:99px;background:var(--b);color:#0b1433}}
.ok .d{{background:var(--a)}}
article>p{{color:var(--mute);margin:8px 0 12px;font-size:15px}}
.sayi{{color:var(--ink)!important}}.sayi strong{{font-size:28px;color:var(--b)}}
.f{{display:grid;grid-template-columns:minmax(0,190px) minmax(0,1fr) auto;gap:10px;align-items:center;margin:7px 0;font-size:14px}}
.f.bos{{opacity:.5}}
.bar{{display:block;height:10px;background:#1b2760;border-radius:99px;overflow:hidden}}
.bar i{{display:block;height:100%;background:linear-gradient(90deg,var(--a),var(--b))}}
.ok .bar i{{background:var(--a)}}
.f em{{font-style:normal;color:var(--mute);font-size:13px;white-space:nowrap}}
.k{{margin:12px 0 4px;font-size:13px;color:var(--mute)}}
ul{{margin:0;padding:0;list-style:none;display:flex;flex-wrap:wrap;gap:6px}}
li{{font-size:13px;background:#1b2760;border-radius:6px;padding:2px 8px}}
.n{{margin:12px 0 0;font-size:14px;color:var(--ink)}}
h3{{font:800 24px/1.1 "Red Hat Display",sans-serif;margin:34px 0 12px;color:var(--a)}}
footer{{margin-top:26px;color:var(--mute);font-size:13px}}
@media(max-width:600px){{.f{{grid-template-columns:1fr auto}}.f .bar{{grid-column:1/-1;order:3}}}}
</style></head><body><main>
<h1>Femily iş panosu</h1>
<div class="ust"><span>Son güncelleme <strong>{e(saat)}</strong></span><span>Şu an çalışan ajan: <strong>{toplam_aktif}</strong></span></div>
<div class="grid">{"".join(kart)}</div>
{f'<h3>Biten işler</h3><div class="grid">{"".join(bit)}</div>' if bit else ""}
<footer>Asıl havuz yalnız onayınızla değişir; yeni sorular sürümlü klasörlere yazılır. GitHub’a gönderim onay bekliyor. Pano her gelişmede yenilenir.</footer>
</main></body></html>'''
open('/home/user/femily/pano/index.html', 'w').write(sayfa)
print('ok', toplam_aktif)
