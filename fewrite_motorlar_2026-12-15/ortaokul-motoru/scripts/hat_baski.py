"""Hat JSON kaynağını Ferrum dizgisiyle A4 provaya dönüştürür."""
from __future__ import annotations

import argparse
from base64 import b64encode
from html import escape
import json
from pathlib import Path
import re
import tempfile
import sys

import cozum_pdf as dz11
import ferrum_dizgi as ferrum
import hat_dizgi

ROOT = Path(__file__).resolve().parents[2]
MEDIA = {".svg": "image/svg+xml", ".png": "image/png", ".jpg": "image/jpeg",
         ".jpeg": "image/jpeg", ".webp": "image/webp"}
INLINE = re.compile(r"&lt;(/?(?:sub|sup|b|i|u|strong|em))&gt;")
OPTION_SEPARATOR = " · "
OPTION_PART_LABEL = re.compile(r"\b(?:III|II|I|IV|V):")
CSS = """
@page { size: A4; margin: 16mm 15mm 17mm;
  @bottom-left { content: "Ferrum"; color: #555; font: 8pt Arial }
  @bottom-right { content: counter(page); color: #555; font: 8pt Arial }
}
body { max-width: 180mm; margin: 0 auto; background: #fff; color: #17191c; font: 9pt/1.31 Arial,sans-serif }
sub, sup { font-size: .72em; line-height: 0 }
sub { vertical-align: -.22em } sup { vertical-align: .38em }
header { border-top: 1.1mm solid #b71f18; border-bottom: .25mm solid #d3958e;
  margin-bottom: 6mm; padding: 4mm 0 3mm; break-after: avoid }
.veri-sayfasi { margin-bottom: 4mm; break-inside: avoid; break-after: avoid }
h1 { font-size: 14pt; line-height: 1.13; margin: 1.5mm 0 2mm; color: #7d140f }
h2 { break-after: avoid }
.kunye { color: #48565f; font-size: 9pt }
.hat-sutunlar { column-count: 2; column-gap: 8mm; column-rule: .25mm solid #dc8f8a }
.kitapcik { position: relative; padding-left: 6.5mm; margin-bottom: 3mm;
  border-bottom: .2mm solid #e5d5d1; padding-bottom: 2mm; break-inside: avoid }
.kitapcik p { text-align: justify; margin: 0 0 1.5mm; overflow-wrap: anywhere }
.kitapcik:lang(en) p { hyphens: auto }
.kitapcik .ft { width: auto; max-width: 100%; margin: 1mm 0 2mm }
.kitapcik .ft.genis { width: 100% }
.ft tr { break-inside: avoid } .ft th,.ft td { overflow-wrap: anywhere }
.kitapcik .basno { position: absolute; left: 0; color: #7d140f }
.hat-sutunlar .secenek { display: grid; grid-template-columns: minmax(0, 1fr); gap: .6mm }
.hat-sutunlar .secenek > .secenek-satiri {
  display: grid; gap: 1.2mm; grid-template-columns: repeat(var(--secenek-sutun), minmax(0, 1fr));
}
.hat-sutunlar .secenek .secim { display: flex; gap: 1.2mm; min-width: 0; overflow-wrap: anywhere }
.secenek .sh { flex: none; width: auto }
.secenek .secim > span:last-child { min-width: 0 }
.secenek.olcum .secim { width: max-content; flex: none; white-space: nowrap }
.secenek .parca { white-space: nowrap }
.hat-cozum { break-before: page }
.altlar { margin-top: 3mm }
.gorsel { margin: 2mm auto 3mm; text-align: center }
.gorsel img { display: block; margin: auto; max-width: 100%; max-height: 85mm }
.bekliyor { border: .3mm dashed #aa7771; color: #734a44; border-radius: 1.2mm;
  padding: 3mm; margin: 2mm 0; text-align: center; background: #fff7f4 }
.hat-cozum.kcz { display: block; position: static; width: auto; height: auto;
  padding: 0; break-after: auto; overflow: visible; font: inherit }
.hat-cozum header { position: relative; padding-top: 28mm }
.hat-cozum header .cz-ust { height: 25mm }
.hat-cozum h1 { font-size: 14pt }
.hat-cozum .kutu { min-height: 0; margin: 3mm 0 0; padding: 3mm;
  overflow: visible; break-inside: avoid }
.hat-cozum .kutu p { margin: 0 0 1.8mm; line-height: 1.4 }
.hat-cozum .kutu .cvp { padding-top: 1mm }
.hat-cozum .secenek .dogru .sh::before { top: -.35mm; left: -.8mm; width: 4.7mm; height: 4.1mm }
.hat-cozum .kutu p:last-child { margin-bottom: 0 }
"""

OPTION_LAYOUT = """<script>
for (const options of document.querySelectorAll('.secenek')) {
    const choices = [...options.children];
    const split = Math.ceil(choices.length / 2);
    const perRow = options.classList.contains('parcali') ? 1 : measuredRowSize(options, choices, split);
    options.style.setProperty('--secenek-sutun', perRow);
    for (let start = 0; start < choices.length; start += perRow) {
        const row = document.createElement('div');
        row.className = 'secenek-satiri';
        row.append(...choices.slice(start, start + perRow));
        options.append(row);
    }
}

function measuredRowSize(options, choices, split) {
    const available = options.getBoundingClientRect().width;
    const measure = document.createElement('div');
    measure.className = 'secenek-satiri';
    measure.style.setProperty('--secenek-sutun', 1);
    options.classList.add('olcum');
    options.append(measure);
    measure.append(...choices);
    const gap = parseFloat(getComputedStyle(measure).columnGap);
    const widest = Math.max(...choices.map(choice => choice.getBoundingClientRect().width));
    const fits = count => widest * count + gap * (count - 1) <= available;
    const perRow = !options.classList.contains('oncullu') && fits(choices.length) ? choices.length
        : fits(split) ? split : 1;
    options.classList.remove('olcum');
    measure.remove();
    return perRow;
}
</script>"""


def inline(value):
    text = escape(str(value), quote=False)
    text = INLINE.sub(r"<\1>", text).replace("&lt;br&gt;", "<br>")
    return re.sub(r"\*\*([^*\n]+)\*\*", r"<strong>\1</strong>", text)


def multipart_option(option):
    return OPTION_SEPARATOR in option or bool(OPTION_PART_LABEL.search(option))


def option_html(option):
    text = inline(option)
    if not multipart_option(str(option)):
        return text
    # Keep each label and chemical expression together. The dot stays with
    # the preceding part, so a continuation starts with the next label.
    parts = text.split(OPTION_SEPARATOR)
    return "<wbr> ".join(
        f'<span class="parca">{part}{" ·" if index < len(parts) - 1 else ""}</span>'
        for index, part in enumerate(parts)
    )


def paragraphs(value):
    return "".join(f"<p>{inline(p).replace(chr(10), '<br>')}</p>"
                   for p in re.split(r"\n\s*\n", value.strip()) if p.strip())


def table_html(table):
    def row(cells, tag):
        return "<tr>" + "".join(f"<{tag}>{inline(x)}</{tag}>" for x in cells) + "</tr>"

    head = table.get("baslik", [])
    body = table.get("satirlar", [])
    if not head or any(len(cells) != len(head) for cells in body):
        raise ValueError("Tablo başlığı ve satırları aynı sütun sayısında olmalı.")
    note = paragraphs(str(table["not"])) if table.get("not") else ""
    css_class = "ft genis" if len(head) >= 4 else "ft"
    return (f'<table class="{css_class}"><thead>' + row(head, "th") + "</thead><tbody>"
            + "".join(row(cells, "td") for cells in body) + "</tbody></table>" + note)


def legacy_text(value):
    """Eski klasik sınavların metin ve puanlama tablolarını biçimlendirir."""
    pipe = "\ue000"
    lines = []
    for line in value.splitlines():
        candidate = line.strip()
        if candidate.startswith("|") and candidate.endswith("|"):
            cells = candidate[1:-1].replace(r"\|", pipe)
            # Eski bilimsel tablolarda dikey çizgi, hücre içinde mutlak değeri de gösterir.
            if re.search(r"\s\|\s", cells):
                cells = re.sub(r"(?<!\s)\||\|(?!\s)", pipe, cells)
            line = "|" + cells + "|"
        lines.append(line)
    remaining, table = hat_dizgi.tablo_ayir("\n".join(lines))
    remaining = remaining.replace(pipe, "|")
    if table is None:
        return paragraphs(re.sub(r"(?m)^---\s*$", "", value))
    table["baslik"] = [cell.replace(pipe, "|") for cell in table["baslik"]]
    table["satirlar"] = [[cell.replace(pipe, "|") for cell in row] for row in table["satirlar"]]
    paragraphs_before = table["paragraf"]
    blocks = re.split(r"\n\s*\n", remaining) if remaining else []
    return (paragraphs("\n\n".join(blocks[:paragraphs_before])) + table_html(table)
            + legacy_text("\n\n".join(blocks[paragraphs_before:])))


def stem_html(question, field):
    text = question.get(field) or ""
    tables = hat_dizgi.tablolar(question)
    if not tables:
        return legacy_text(text)
    blocks = [part for part in re.split(r"\n\s*\n", text) if part.strip()]
    at = [[] for _ in range(len(blocks) + 1)]
    for table in tables:
        position = table.get("paragraf", max(len(blocks) - 1, 0))
        at[max(0, min(position, len(blocks)))].append(table_html(table))
    return "".join("".join(group) + paragraphs(block) for group, block in zip(at, blocks + [""]))


def figure_html(question, directory, exam=False, english=False):
    figure = question.get("figure") or {}
    reference = question.get("gorsel") or figure.get("dosya") or figure.get("gorsel") or figure.get("path") or figure.get("src")
    if reference:
        path = (directory / reference).resolve()
        if not path.is_relative_to(directory):
            raise ValueError(f"Görsel bölüm klasörü dışında: {reference}")
        mime = MEDIA.get(path.suffix.lower())
        if not mime:
            raise ValueError(f"Desteklenmeyen görsel biçimi: {reference}")
        if path.is_file():
            data = b64encode(path.read_bytes()).decode("ascii")
            alt = "Question figure" if english else "Soru görseli"
            return f'<figure class="gorsel"><img alt="{alt}" src="data:{mime};base64,{data}"></figure>'
    if reference or question.get("cizim") or question.get("gorsel_tarifi") or figure.get("cizim") or figure.get("durum") == "cizilecek":
        label = "Figure in preparation" if english else "Görsel çiziliyor"
        return None if exam else f'<div class="bekliyor">{label}</div>'
    return ""


def figure_directory(question, source):
    section = question.get("_klasor") or (question.get("bolum") if source.parent.name == "sinavlar" else None)
    if section:
        if Path(section).name != section:
            raise ValueError(f"Geçersiz bölüm adı: {section}")
        tracks = ("universite", "olimpiyat", "ib")
        track = next((base for base in tracks if source.is_relative_to(ROOT / base)), None)
        for base in (track,) if track else tracks:
            candidate = ROOT / base / "kimya" / section
            if candidate.is_dir():
                return candidate.resolve()
    return source.parent


def solutions(question, english):
    answer = question.get("cevap") or question.get("correct")
    body = "".join(
        f"<p><strong>{label}</strong> {inline(question[key])}</p>"
        for key, label in zip(("ilke", "veri", "sonuc"),
                              ("Principle", "Data", "Result") if english else ("İlke", "Veri", "Sonuç"))
        if question.get(key)
    )
    marks = "".join(paragraphs(mark["point"]) for mark in question.get("markscheme") or []
                    if mark.get("point"))
    if english:
        if marks:
            body += "<p><strong>Markscheme</strong></p>" + marks
    else:
        body += "".join(legacy_text(question[key]) for key in ("aciklama", "explanation", "anahtar")
                        if question.get(key))
        body += marks
        distractors = question.get("celdiriciler") or question.get("distractors") or {}
        if distractors:
            body += '<p><strong>Çeldiriciler</strong></p>'
            body += "".join(f"<p><strong>{inline(letter)})</strong> {inline(reason)}</p>"
                            for letter, reason in distractors.items())
    if not (answer or body):
        return ""
    label = "Answer" if english else "Cevap"
    result = f'<p class="cvp"><span>{label}: {inline(answer)}</span></p>' if answer else ""
    return f'<aside class="kutu">{body}{result}</aside>'


def render_question(question, source, number, solved, visual, english):
    field = next((key for key in ("kok", "stem", "prompt", "metin") if key in question), "kok")
    stimulus = question.get("stimulus")
    content = ""
    if isinstance(stimulus, str):
        content = legacy_text(stimulus)
    elif stimulus and not ((question.get("figure") or {}).get("tablonun_yerine")
                          and visual.startswith("<figure")):
        content = table_html({"baslik": stimulus["headers"], "satirlar": stimulus["rows"]})
    content += visual + stem_html(question, field)
    options = question.get("secenekler") or question.get("options") or []
    if options:
        letters = dict(zip("ABCDE", options))
        answer = (question.get("cevap") or question.get("correct")) if solved else None
        stem = question.get(field) or ""
        premises = question.get("kok_tipi") == "öncüllü" or (
            re.search(r"^\s*I\.\s", stem, re.M) and re.search(r"^\s*II\.\s", stem, re.M)
        )
        layout = " oncullu" if premises else ""
        if any(multipart_option(str(option)) for option in letters.values()):
            layout += " parcali"
        content += f'<div class="secenek{layout}">' + "".join(
            f'<div class="secim{" dogru" if letter == answer else ""}"><span class="sh">{letter})</span>'
            f'<span>{option_html(option)}</span></div>' for letter, option in letters.items()
        ) + "</div>"
    parts = question.get("parts") or []
    if parts:
        content += '<div class="altlar">' + "".join(
            render_question(part, source, part.get("label", index), solved,
                            figure_html(part, figure_directory(question, source), english=english), english)
            for index, part in enumerate(parts, 1)) + "</div>"
    if solved:
        content += solutions(question, english)
    return f'<article class="kitapcik"><b class="basno">{inline(number)}.</b><div>{content}</div></article>'


def document(source, data, solved):
    rows = data.get("sorular", data.get("items", []))
    if not rows:
        raise ValueError("Kaynakta sorular veya items listesi boş.")
    path = source.relative_to(ROOT) if source.is_relative_to(ROOT) else source
    english = "ib" in path.parts or ("items" in data and "block" in data)
    if english:
        track = "IB Chemistry"
    elif "olimpiyat" in path.parts:
        track = "Kimya Olimpiyatı"
    else:
        track = "Üniversite Kimyası"
    topic = data.get("title") or data.get("blok") or data.get("baslik") or source.stem
    code = data.get("block") if english else data.get("ders")
    exam = source.parent.name == "sinavlar" or "tohum" in data
    olympiad = track == "Kimya Olimpiyatı"
    title_track = track
    if exam and olympiad:   # "Olimpiyat · Tam deneme 2" → "Kimya Olimpiyatı · Tam deneme 2"
        topic = re.sub(r"^\s*(?:Kimya\s+)?Olimpiyat[ıi]?\s*·\s*", "", str(topic))
    title = " · ".join(dict.fromkeys(str(part) for part in (title_track, code, topic) if part))
    notice = "TÜBİTAK ile bağlantılı değildir"

    def prepared(questions):
        result = []
        for question in questions:
            visual = figure_html(question, figure_directory(question, source), exam, english)
            if olympiad and (visual is None or visual.startswith('<div class="bekliyor">')):
                raise ValueError(f"Görseli eksik soru: {question.get('_klasor', source.parent.name)} #{question.get('no', '?')}")
            if visual is not None:
                result.append((question, visual))
            else:
                print(f"Görseli eksik sınav sorusu atlandı: {question.get('_klasor', '')} #{question.get('no', '?')}",
                      file=sys.stderr)
        return result

    main_rows = prepared(rows)
    if not main_rows:
        raise ValueError("Basıma uygun ana soru kalmadı.")
    groups = [("", [(i if exam or "items" in data else q.get("no", i), q, visual)
                    for i, (q, visual) in enumerate(main_rows, 1)])]
    for key, heading in zip(("kopru", "klasik"),
                            ("Bridge questions", "Structured questions") if english
                            else ("Köprü soruları", "Klasik sorular")):
        if data.get(key):
            groups.append((heading, [(f"K{i}", q, visual)
                                    for i, (q, visual) in enumerate(prepared(data[key]), 1)]))

    def section(with_answers):
        count = len(main_rows)
        label = ("question" if count == 1 else "questions") if english else "ana soru"
        meta = f'{count} {label}'
        if data.get("sure_dk"):
            meta += f' · {data["sure_dk"]} {"min" if english else "dk"}'
        banner = dz11.ust(track) if with_answers else ""
        heading = inline(title) + ((" - Solutions" if english else " - Çözüm") if with_answers else "")
        if olympiad:
            meta += f" · {notice}"
        independence = ('<div class="kunye">Developed independently; not endorsed by the '
                        'International Baccalaureate (IB).</div>') if english else ""
        header = f'<header>{banner}<h1>{heading}</h1><div class="kunye">{inline(meta)}</div>{independence}</header>'
        if not with_answers and data.get("veri_sayfasi"):
            header += f'<div class="veri-sayfasi">{legacy_text(data["veri_sayfasi"])}</div>'
        body = "".join((f"<h2>{label}</h2>" if label else "") + "".join(
            render_question(q, source, number, with_answers, visual, english) for number, q, visual in entries
        ) for label, entries in groups)
        if not english:
            body = ferrum.tip(body)
        return f'{header}<div class="hat-sutunlar">{body}</div>'

    content = section(False)
    if solved:
        content += '<main class="kcz hat-cozum">' + section(True) + "</main>"
    footer = f'@page {{ @bottom-center {{ content: "{notice}"; color: #555; font: 8pt Arial }} }}' if olympiad else ""
    return (f'<!doctype html><html lang="{"en" if english else "tr"}"><head><meta charset="utf-8">'
            f'<title>{inline(title)}</title><style>{ferrum.CSS}{dz11.CSS if solved else ""}{CSS}{footer}</style></head><body>'
            + content + OPTION_LAYOUT + "</body></html>")


def print_pdf(html, output):
    chrome = ferrum.chrome()
    if not chrome:
        raise RuntimeError("PDF için Chrome veya Chromium gerekli.")
    with tempfile.TemporaryDirectory(prefix="ferrum-hat-") as temp:
        source = Path(temp) / "prova.html"
        pdf = source.with_suffix(".pdf")
        source.write_text(html, encoding="utf-8")
        ferrum.calistir(chrome, [f"--print-to-pdf={pdf}"],
                        lambda _: pdf.is_file() and pdf.read_bytes().rstrip().endswith(b"%%EOF"),
                        source.as_uri())
        if not pdf.is_file() or not pdf.read_bytes().rstrip().endswith(b"%%EOF"):
            raise RuntimeError("Geçerli PDF üretilemedi.")
        output.write_bytes(pdf.read_bytes())


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("kaynak", type=Path, help="Blok klasörü, sınav JSON'u veya IB havuz.json")
    parser.add_argument("-o", "--cikti", type=Path, help="PDF veya HTML çıktı dosyası")
    parser.add_argument("--html", action="store_true", help="Chrome çalıştırmadan HTML üret")
    mode = parser.add_mutually_exclusive_group()
    mode.add_argument("--ogrenci", action="store_true", help="Yalnızca soru kitapçığını bas (varsayılan)")
    mode.add_argument("--cozumlu", action="store_true", help="Kitapçığın ardına DZ11 çözüm sayfalarını ekle")
    args = parser.parse_args()
    source = args.kaynak.resolve()
    if source.is_dir():
        regular = source / "sorular.json"
        source = regular if regular.is_file() else source / "havuz.json"
    name = source.parent.name if source.name in {"sorular.json", "havuz.json"} else source.stem
    suffix = "cozumlu" if args.cozumlu else "ogrenci"
    extension = ".html" if args.html else ".pdf"
    output = (args.cikti or Path(f"{name}-{suffix}{extension}")).resolve()
    if output.suffix.lower() != extension:
        parser.error(f"Çıktı uzantısı {extension} olmalı.")
    try:
        data = json.loads(source.read_text(encoding="utf-8"))
        html = document(source, data, args.cozumlu)
        output.parent.mkdir(parents=True, exist_ok=True)
        if args.html:
            output.write_text(html, encoding="utf-8")
        else:
            print_pdf(html, output)
    except (OSError, ValueError, RuntimeError) as error:
        parser.exit(1, f"{error}\n")
    print(output)


if __name__ == "__main__":
    main()
