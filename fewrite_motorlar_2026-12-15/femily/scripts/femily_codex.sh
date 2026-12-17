#!/usr/bin/env bash
# Femily → Codex köprüsü (bulut oturumunda çalışır; Mac'te Codex sandbox yüzünden çalışmıyor).
# Kullanım:
#   femily_codex.sh coz    <is_klasoru>   # paket.json (cevapsız) → codex_cevap.json: her soru için {id, cevap, gerekce, bulgular[]}
#   femily_codex.sh denetle <is_klasoru>  # GOREV.md'deki görsel/teknik denetim → codex_rapor.md
#   femily_codex.sh tartis <is_klasoru>   # TARTISMA.md (Claude'un gerekçesi) → codex_tartis.md (bir kez yanıt)
#   femily_codex.sh ciz    <is_klasoru>   # GOREV.md / DUZELTME_n.md → çizim (SVG, PNG, PDF, RAPOR.md)
# Codex'e cevap anahtarı, çözüm ve üretim geçmişi verilmez (Femily §5). Akıl yürütme düzeyi: xhigh.
set -euo pipefail
kip="$1"; is="$(cd "$2" && pwd)"; cd "$is"
ORTAK="Türkçe yaz. Bu klasör dışında dosya değiştirme. Cevap anahtarı ya da çözüm arama; sana verilmedi. Bakamadığın şeyi 'bakılamadı' yaz, uydurma."
case "$kip" in
  coz) P="paket.json içindeki her kimya sorusunu cevap anahtarını görmeden çöz. Her soru için gerekçeni yaz; bilimsel hata, iki doğru cevap, eksik veri, ipucu sızıntısı, öğretilmemiş bilgi, görselle metin uyumsuzluğu gibi bulguları ayrı ayrı yaz. Sonucu codex_cevap.json dosyasına yaz: [{\"id\":..., \"cevap\":\"A-E\", \"emin\":0-1, \"gerekce\":\"...\", \"bulgular\":[{\"kural\":\"...\",\"kanit\":\"...\",\"oneri\":\"...\",\"agirlik\":\"kritik|onemli|kucuk\"}]}]. $ORTAK"; out=codex_cevap.json;;
  denetle) P="GOREV.md'deki denetim görevini yap; bulguları codex_rapor.md dosyasına {kural, yer, kanit, oneri, agirlik} biçiminde yaz. $ORTAK"; out=codex_rapor.md;;
  tartis) P="TARTISMA.md'de senin önceki görüşün ve Claude denetçisinin karşı görüşü var. Gerekçeleri karşılaştır. Haklı olduğun yerde kanıtınla dur, yanıldığın yerde açıkça kabul et. Sonucu codex_tartis.md dosyasına yaz: her madde için 'uzlaşı: ...' ya da 'ayrılık: benim gerekçem ...'. $ORTAK"; out=codex_tartis.md;;
  ciz) son=$(ls DUZELTME_*.md 2>/dev/null | sort -V | tail -1 || true); g=${son:-GOREV.md}; P="$g dosyasındaki çizim görevini yap. Çıktıları bu klasöre yaz ve RAPOR.md'yi güncelle. $ORTAK"; out=RAPOR.md;;
  *) echo "kip: coz|denetle|tartis|ciz"; exit 2;;
esac
[ -d .git ] || git init -q
[ -f "$out" ] && mv "$out" "$out.onceki"
codex exec --skip-git-repo-check -s workspace-write -c approval_policy='"never"' \
  -c sandbox_workspace_write.network_access=true -c model_reasoning_effort='"xhigh"' \
  --json -o "codex_son_${kip}.txt" "$P" < /dev/null > "codex_log_${kip}.jsonl" 2> "codex_err_${kip}.log"
[ -s "$out" ] && echo "tamam: $is/$out" || { echo "Codex çıktı yazmadı: $is/$out (bkz. codex_err_${kip}.log)"; exit 1; }
