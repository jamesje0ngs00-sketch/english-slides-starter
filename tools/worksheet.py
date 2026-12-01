#!/usr/bin/env python3
"""deck.json → 학생용 학습지(docx). 슬라이드의 주요 표현·어휘와 같은 문구, 같은 빈칸.

사용법:  python tools/worksheet.py decks/andy
  슬라이드를 만드는 deck.json을 그대로 읽는다. 문구나 ((빈칸))을 고치고 다시 돌리면 슬라이드와 항상 같다.
  따로 설치할 것 없음(파이썬만 있으면 됨).
"""
import json, os, re, sys, zipfile
from xml.sax.saxutils import escape

FONT = '맑은 고딕'   # 어느 윈도우 PC에나 있음
TOK = re.compile(r'\(\((.+?)(?:\|[^()]*)?\)\)|\*([^*]+)\*')
W = 'xmlns:w="http://schemas.openxmlformats.org/wordprocessingml/2006/main"'
CM = 567   # 1cm = 567 twip


def run(text, size=12, bold=False, color=None):
    return (f'<w:r><w:rPr><w:rFonts w:ascii="{FONT}" w:hAnsi="{FONT}" w:eastAsia="{FONT}" w:cs="{FONT}"/>'
            + ('<w:b/>' if bold else '') + (f'<w:color w:val="{color}"/>' if color else '')
            + f'<w:sz w:val="{size*2}"/><w:szCs w:val="{size*2}"/></w:rPr><w:t xml:space="preserve">{escape(text)}</w:t></w:r>')


def blank(answer):
    """빈칸: 답 길이에 맞춘 괄호(줄이 바뀌지 않게 붙는 공백)."""
    n = max(5, round(sum(1 if ord(c) > 0x2E80 else .55 for c in answer) * 1.6))
    return '(' + ' ' * round(n * 2.2) + ')'


def rich(text, size=12):
    out, pos = '', 0
    for m in TOK.finditer(text):
        out += run(text[pos:m.start()], size) if m.start() > pos else ''
        out += run(blank(m.group(1)), size) if m.group(1) is not None else run(m.group(2), size, True)
        pos = m.end()
    return out + (run(text[pos:], size) if pos < len(text) else '')


def para(body, before=40, after=40, line=250, extra=''):
    return f'<w:p><w:pPr>{extra}<w:spacing w:before="{before}" w:after="{after}" w:line="{line}" w:lineRule="auto"/></w:pPr>{body}</w:p>'


def cell(body, w, fill=None):
    shd = f'<w:shd w:val="clear" w:color="auto" w:fill="{fill}"/>' if fill else ''
    return f'<w:tc><w:tcPr><w:tcW w:w="{round(w*CM)}" w:type="dxa"/>{shd}<w:vAlign w:val="center"/></w:tcPr>{body}</w:tc>'


def table(rows, widths, border='8A8580'):
    b = ''.join(f'<w:{s} w:val="single" w:sz="4" w:space="0" w:color="{border}"/>' for s in ('top', 'left', 'bottom', 'right', 'insideH', 'insideV'))
    grid = ''.join(f'<w:gridCol w:w="{round(w*CM)}"/>' for w in widths)
    trs = ''.join('<w:tr><w:trPr><w:cantSplit/></w:trPr>' + ''.join(r) + '</w:tr>' for r in rows)
    return (f'<w:tbl><w:tblPr><w:tblW w:w="{round(sum(widths)*CM)}" w:type="dxa"/><w:jc w:val="center"/><w:tblBorders>{b}</w:tblBorders>'
            f'<w:tblLayout w:type="fixed"/><w:tblCellMar><w:left w:w="110" w:type="dxa"/><w:right w:w="80" w:type="dxa"/></w:tblCellMar></w:tblPr><w:tblGrid>{grid}</w:tblGrid>{trs}</w:tbl>')


GAP = para('', 0, 0, 160)


def section(title, rows, widths, beige=(0,), size=12):
    head = table([[cell(para(run(title, 13, True, 'FFFFFF'), 20, 20, extra='<w:keepNext/>'), sum(widths), '3A3A3A')]], [sum(widths)], '3A3A3A')
    body = table([[cell(para(rich(x, size)), widths[i], 'EDEAE5' if i in beige else None) for i, x in enumerate(r)] for r in rows], widths)
    # 띠와 표가 한 표로 붙지 않게 아주 얇은 줄을 둔다
    return head + '<w:p><w:pPr><w:keepNext/><w:spacing w:before="0" w:after="0" w:line="20" w:lineRule="exact"/></w:pPr></w:p>' + body + GAP


def document(deck):
    m = deck['meta']
    sub = re.sub(r'^.*?·\s*', '', m.get('kick', ''))
    b = para(run(m['title'], 16, True) + run(f"   {sub}", 11, False, '555555') + '<w:r><w:tab/></w:r>'
             + run('(　　)학년 (　　)반  이름 (　　　　　)', 11), 0, 120,
             extra=f'<w:tabs><w:tab w:val="right" w:pos="{round(18.4*CM)}"/></w:tabs>')
    for k in deck.get('concept_order', []):
        c = deck['concepts'][k]
        if c.get('type') == 'expr':
            b += section(c['title'], c['rows'], [8.9, 9.5])
    w = deck.get('words') or []
    if w:
        n = (len(w) + 1) // 2   # 왼쪽 줄을 먼저 채운다
        rows = [[w[i][0], w[i][1], *(w[i + n][:2] if i + n < len(w) else ('', ''))] for i in range(n)]
        b += section('어휘', rows, [3.4, 5.8, 3.4, 5.8], (0, 2), 11)
    mar = round(1.27 * CM)
    return (f'<?xml version="1.0" encoding="UTF-8" standalone="yes"?><w:document {W}><w:body>{b}<w:sectPr><w:pgSz w:w="{21*CM}" w:h="{round(29.7*CM)}"/>'
            f'<w:pgMar w:top="{mar}" w:right="{mar}" w:bottom="{mar}" w:left="{mar}" w:header="0" w:footer="0" w:gutter="0"/></w:sectPr></w:body></w:document>')


def build(deck_dir):
    deck = json.load(open(os.path.join(deck_dir, 'deck.json'), encoding='utf-8'))
    out = os.path.join(deck_dir, 'out'); os.makedirs(out, exist_ok=True)
    name = (deck['meta'].get('file') or 'slides').replace('_slides', '') + '_worksheet.docx'
    paths = [os.path.join(out, name)]
    dl = os.path.join(os.path.expanduser('~'), 'Downloads')
    if os.path.isdir(dl): paths.append(os.path.join(dl, name))
    for q in paths:
        with zipfile.ZipFile(q, 'w', zipfile.ZIP_DEFLATED) as z:
            z.writestr('[Content_Types].xml', '<?xml version="1.0" encoding="UTF-8"?><Types xmlns="http://schemas.openxmlformats.org/package/2006/content-types"><Default Extension="rels" ContentType="application/vnd.openxmlformats-package.relationships+xml"/><Default Extension="xml" ContentType="application/xml"/><Override PartName="/word/document.xml" ContentType="application/vnd.openxmlformats-officedocument.wordprocessingml.document.main+xml"/></Types>')
            z.writestr('_rels/.rels', '<?xml version="1.0" encoding="UTF-8"?><Relationships xmlns="http://schemas.openxmlformats.org/package/2006/relationships"><Relationship Id="rId1" Type="http://schemas.openxmlformats.org/officeDocument/2006/relationships/officeDocument" Target="word/document.xml"/></Relationships>')
            z.writestr('word/document.xml', document(deck))
        print('학습지:', q)


if __name__ == '__main__':
    if len(sys.argv) != 2: sys.exit(__doc__)
    build(sys.argv[1])
