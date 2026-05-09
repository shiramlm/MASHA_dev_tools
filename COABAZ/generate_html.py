#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Generate HTML viewer for COABAZ sequences (same style as YAHAB HTML).
"""
import re
import html as html_mod
import sys

INPUT  = r"C:\Users\User\Documents\GitHub\MASHA\COABAZ\רצפים כחב''ז.txt"
OUTPUT = r"C:\Users\User\Documents\GitHub\MASHA\COABAZ\רצפים כחב''ז.html"

HEADER = """\
<!doctype html>
<html lang="he" dir="rtl">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>רצפים כחב&apos;&apos;ז</title>
<style>
:root {
  --bg: #111827;
  --panel: #1f2937;
  --line: #374151;
  --text: #f9fafb;
  --muted: #9ca3af;
  --accent: #312e81;
  --hover: #273449;
}
* { box-sizing: border-box; }
html, body { margin: 0; padding: 0; background: var(--bg); color: var(--text); font-family: Arial, sans-serif; }
body { direction: rtl; }
.jump-panel { padding: 10px 12px 0; display: flex; justify-content: flex-end; }
.jump-controls { display: flex; gap: 8px; align-items: center; direction: rtl; flex-direction: row; justify-content: flex-end; }
.jump-controls label { font-weight: 700; text-align: right; }
.jump-controls input { width: 84px; padding: 8px 10px; border: 1px solid var(--line); border-radius: 8px; font-size: 14px; background: var(--panel); color: var(--text); }
main { padding: 12px; }
.sequence { background: var(--panel); border: 1px solid var(--line); border-radius: 12px; margin-bottom: 14px; overflow: visible; }
.sequence-title { text-align: right; font-weight: 700; padding: 10px 12px; border-bottom: 1px solid var(--line); background: rgba(255,255,255,0.02); }
.seq-body { padding: 0 0 6px; }
.line { display: flex; align-items: flex-start; gap: 10px; padding: 0 12px; }
.lineno { width: 58px; flex: 0 0 58px; text-align: left; color: var(--muted); font: 13px/1.6 Consolas, Monaco, 'Courier New', monospace; padding-top: 2px; direction: ltr; }
.content { flex: 1; white-space: pre; overflow-x: auto; font: 14px/1.6 Consolas, Monaco, 'Courier New', monospace; direction: ltr; text-align: left; }
.guide-line { position: sticky; top: 56px; z-index: 20; border-bottom: 1px dashed var(--line); padding-top: 6px; padding-bottom: 6px; background: var(--panel); }
.guide-line .content { overflow: visible; }
.guide-content { position: relative; min-height: 1.6em; width: 100%; }
.guide-label { position: absolute; top: 0; white-space: nowrap; color: #c7d2fe; font-weight: 700; }
.sequence:target { box-shadow: 0 0 0 2px var(--accent) inset; }
</style>
</head>
<body>
<main>
"""

FOOTER = """\
</main>
<script>
(function(){
  var inp = document.getElementById('jump-input');
  if (!inp) return;
  inp.addEventListener('keydown', function(e){
    if (e.key !== 'Enter') return;
    var v = inp.value.trim().padStart(2,'0');
    var el = document.getElementById('seq-'+v);
    if (el) { el.scrollIntoView({behavior:'smooth'}); inp.value=''; }
  });
})();
</script>
</body>
</html>
"""

GUIDE_LINE = (
    '  <div class="lineno"></div>\n'
    '  <div class="content guide-content">'
    '<span class="guide-label" style="left:0ch;" dir="rtl">פקודה</span>'
    '<span class="guide-label" style="left:13ch;" dir="rtl">פרמטר 1</span>'
    '<span class="guide-label" style="left:24ch;" dir="rtl">פרמטר 2</span>'
    '<span class="guide-label" style="left:35ch;" dir="rtl">פרמטר 3</span>'
    '<span class="guide-label" style="left:46ch;" dir="rtl">פרמטר 4</span>'
    '<span class="guide-label" style="left:57ch;" dir="rtl">תוצאה</span>'
    '</div>'
)

SECTION_HEADER = re.compile(r'^=====\s*(\d+)\.TXT\s*=====')


def esc(s):
    return html_mod.escape(s)


def render_content(text):
    """Escape HTML but keep the raw line text as-is (LTR monospace)."""
    if not text.strip():
        return '&#160;'
    return esc(text)


def parse_sequences(path):
    """Return list of (num_str, title_str, [content_lines]) tuples."""
    with open(path, encoding='utf-8') as f:
        raw = f.readlines()

    sequences = []
    current_num = None
    current_title = None
    current_lines = []

    for raw_line in raw:
        line = raw_line.rstrip('\n').rstrip('\r')
        m = SECTION_HEADER.match(line)
        if m:
            if current_num is not None:
                sequences.append((current_num, current_title, current_lines))
            current_num = m.group(1).zfill(2)
            # Extract Hebrew title from the rest of the header line
            after = line[m.end():].strip()
            # after looks like "===== רצף NN ===="
            title_m = re.search(r'רצף\s+\S+', after)
            if title_m:
                current_title = title_m.group(0)
            else:
                current_title = f'רצף {current_num}'
            current_lines = []
        elif current_num is not None:
            current_lines.append(line)

    if current_num is not None:
        sequences.append((current_num, current_title, current_lines))

    return sequences


def strip_leading_trailing_blank(lines):
    """Remove leading/trailing empty lines from content."""
    while lines and not lines[0].strip():
        lines = lines[1:]
    while lines and not lines[-1].strip():
        lines = lines[:-1]
    return lines


def render_sequence(num, title, raw_lines):
    lines = strip_leading_trailing_blank(raw_lines)

    parts = []
    parts.append(f'<section class="sequence" id="seq-{num}" data-seq="{num}">')
    parts.append(f'<div class="sequence-title">{esc(title)}</div>')
    parts.append('<div class="guide-line line">')
    parts.append(GUIDE_LINE)
    parts.append('</div>')
    parts.append('<div class="seq-body">')

    # Header row
    parts.append('<div class="line"><div class="lineno">0001</div><div class="content">התחלה</div></div>')
    parts.append('<div class="line"><div class="lineno">0002</div><div class="content">&#160;</div></div>')

    lineno = 3
    for line in lines:
        content = render_content(line)
        parts.append(
            f'<div class="line">'
            f'<div class="lineno">{lineno:04d}</div>'
            f'<div class="content">{content}</div>'
            f'</div>'
        )
        lineno += 1

    # Footer row
    parts.append(
        f'<div class="line">'
        f'<div class="lineno">{lineno:04d}</div>'
        f'<div class="content">סיום</div>'
        f'</div>'
    )

    parts.append('</div>')
    parts.append('</section>')
    return '\n'.join(parts)


def main():
    print(f"Reading: {INPUT}")
    sequences = parse_sequences(INPUT)
    print(f"Found {len(sequences)} sequences: {[s[0] for s in sequences]}")

    html_parts = [HEADER]

    # Jump panel
    html_parts.append(
        '<div class="jump-panel">'
        '<div class="jump-controls">'
        '<label>קפוץ לרצף:</label>'
        '<input id="jump-input" type="text" placeholder="מס׳ רצף" maxlength="3">'
        '</div>'
        '</div>'
    )

    for num, title, raw_lines in sequences:
        html_parts.append(render_sequence(num, title, raw_lines))

    html_parts.append(FOOTER)

    output = '\n'.join(html_parts)
    with open(OUTPUT, 'w', encoding='utf-8') as f:
        f.write(output)

    print(f"Written: {OUTPUT}")
    print(f"Size: {len(output):,} bytes")


if __name__ == '__main__':
    main()
