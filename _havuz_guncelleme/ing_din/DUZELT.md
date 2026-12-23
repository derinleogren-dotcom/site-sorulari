# 7-8. sınıf düzeltme turu · iş tarifi

Bağımsız çözücüler 1.355 soruyu cevap anahtarını görmeden çözdü; bütün cevaplar anahtarla aynı çıktı ama bazı sorularda kusur yazdı. İş: hattının kusurlarını yamalarda gidermek.

1. `BRIEF.md` ve `yama.py` başını oku. Kusurlar: `python3 - ` ile `/tmp/kor/<hat>_*_cevap.json` içinde `sorun` alanı dolu kayıtlar (`<hat>/<birim>/<no>`).
2. Her kayda karar ver ve `yamalar/<hat>_<birim>.py` içinde düzelt:
   - Cevabı etkileyen belirsizlik, yanlış olgu, çelişki: mutlaka düzelt. Kökü, şıkkı ya da çizimi en küçük değişiklikle netleştir.
   - "Ders bilgisi olmadan çözülüyor": veriyi koru, soruyu kazanımın bilgisini isteyecek biçimde yeniden kur (`yenile`).
   - Çizim kusuru: kodla çizilen belge ya da grafikse yeniden çiz. Sahne kusuruysa (havada telefon, yanlış saat, kesik yüz) `istem` yaz (Gemini üretecek) ve eldeki kusurlu görsel yanıltıyorsa `gorsel=None` ile ya da kart/belge olarak kodla çizilmiş görselle değiştir. Kök, görsel gelmeden de çözülmeli. Kaydın zaten `istem`i varsa istemin kusuru giderdiğini doğrula, yeter.
   - Çözücü haksızsa bırak, raporda bir cümleyle gerekçesini yaz.
   - Birimin görsel oranı %60'ın altına düşmesin.
3. Sana verilen "doğrulanacak bilgiler" listesini WebSearch/WebFetch ile denetle (TDV İslam Ansiklopedisi, Diyanet, resmî kurumlar öncelikli). Yanlışsa ya da doğrulanamıyorsa düzelt.
4. Her değişen birim: `sina` TEMİZ, `pafta` gözle bak, sonra `yaz`. Değişen soruları cevabına bakmadan yeniden çöz.
5. Değişen test sorularının listesini `/tmp/kor/degisen_<hat>.json` olarak yaz: `["<hat>/<birim>/<no>", ...]`.

Sınırlar: yalnız kendi hattının yamaları. git komutu, PDF, alt ajan yok; `/mnt/project-files` altına yazma. Kitlere ve `yama.py`'ye dokunma. Rapor kısa: düzeltilen sayı, bırakılanlar ve nedeni, doğrulanamayan bilgi, öğretmen bakması gereken fıkıh konuları.
