#!/usr/bin/env python3
"""교재 줄(book.json) + 장면 계획(plan) → deck.json의 segs (교재 줄 그대로, 형광 아래 주석).

사용법:  python tools/book_segs.py decks/manbok
  decks/<slug>/book.json : {"lines": [[쪽, 줄, 모양, 글], ...]}
  decks/<slug>/plan.json : {"segs": [{"title", "scene", "img", "concept", "from": [쪽, 줄], "to": [쪽, 줄],
                                      "marks": [[구절, 주석 번호], ...], "notes": ["주석", ...]}]}
  - 같은 장면을 여러 장으로 나누면 두 번째 장부터 "cont": true (장면 그림·캡션은 첫 장 것을 씀)
  - 시는 book.json에 "stanzas": {작품: [[연의 시행…]…]}를 두면 연 첫 줄에 표시가 붙는다(templates/poem.html이 연 사이를 띄움)
  - 구절은 띄어쓰기·줄 바꿈과 상관없이 찾는다. 줄을 넘는 구절은 줄마다 나눠 칠하고, 주석은 가장 긴 조각 아래에 단다.
"""
import json, os, re, sys

MARKUP = re.compile(r'\[\[|\]\]|\*|_|¦')  # ¦ = 끊어 읽기 표시(영어판, 낱말 사이 빈칸 자리)


def plain_map(raw):
    """raw 글에서 꾸밈 기호를 뺀 글자들과, 그 글자의 raw 위치."""
    out, pos, i = [], [], 0
    while i < len(raw):
        m = MARKUP.match(raw, i)
        if m:
            i = m.end(); continue
        out.append(raw[i]); pos.append(i); i += 1
    return out, pos


def build(deck_dir):
    book = json.load(open(os.path.join(deck_dir, 'book.json'), encoding='utf-8'))
    lines = book['lines']
    plan = json.load(open(os.path.join(deck_dir, 'plan.json'), encoding='utf-8'))
    key = {(p, n): i for i, (p, n, c, t) in enumerate(lines)}
    # 다음 교재 줄이 이어지는 줄(c·q)이면 양쪽 정렬(교재처럼 오른쪽 끝을 맞춤). 문단 끝 줄은 그대로
    jf = [1 if i + 1 < len(lines) and lines[i + 1][2] in ('c', 'q') else 0 for i in range(len(lines))]
    # 시: book.json의 stanzas(작품별 연 목록, 시행 순서대로)가 있으면 연이 시작되는 줄에 표시(시 틀이 연 사이를 띄움)
    stz = set()
    if 'stanzas' in book:
        k = 0
        for work in book['stanzas'].values():
            for stanza in work:
                stz.add(k); k += len(stanza)
        if k != len(lines):
            raise SystemExit(f'stanzas의 시행 수({k})가 book.json 줄 수({len(lines)})와 다름')
    segs = []
    for s in plan['segs']:
        a, b = key[tuple(s['from'])], key[tuple(s['to'])]
        rows = [list(x) + [jf[i]] for i, x in enumerate(lines[a:b + 1], a)]
        # 띄어쓰기를 뺀 글자 순서로 (줄, raw 위치)를 기억
        flat = []
        for r, (p, n, c, t, j) in enumerate(rows):
            chars, pos = plain_map(t)
            flat += [(ch, r, ps) for ch, ps in zip(chars, pos) if not ch.isspace()]
        text = ''.join(ch for ch, r, ps in flat)
        used = [False] * len(flat)
        ins = {}  # (줄, raw 위치) -> 넣을 기호 목록
        # marks: [구절, 주석 번호] 또는 [구절, 주석 번호, {"s": "o"|"box", "n": 몇 번째, "at": true}]
        #  - 주석 번호 = 클릭 순서(수업에서 설명하는 순서). 같은 번호 여러 곳 = 한 클릭에 함께(묶음)
        #  - s: 밑줄 대신 동그라미(o)·네모(box). n: 이 장에서 몇 번째로 나오는 것(1부터). at: 주석을 이 구절 아래에 닮
        def find(q, nth, busy):
            j = text.find(q)
            if nth:
                for _ in range(nth - 1):
                    if j >= 0: j = text.find(q, j + 1)
                return j
            while j >= 0 and any(busy[j:j + len(q)]):
                j = text.find(q, j + 1)
            return j
        used, pused = [False] * len(flat), [False] * len(flat)
        anchored = {m[1] for m in s['marks'] if len(m) > 2 and m[2].get('at')}
        first = set()
        items = sorted(s['marks'], key=lambda m: 1 if len(m) > 2 and m[2].get('s') else 0)  # 밑줄 먼저, 펜은 그 안쪽
        for m in items:
            phrase, k, o = m[0], m[1], (m[2] if len(m) > 2 else {})
            q = re.sub(r'\s', '', MARKUP.sub('', phrase))
            busy = pused if o.get('s') else used
            j = find(q, o.get('n'), busy)
            if j < 0:
                raise SystemExit(f'구절을 찾지 못함: {phrase} ({s["title"]})')
            for x in range(j, j + len(q)): busy[x] = True
            pieces = {}
            for ch, r, ps in flat[j:j + len(q)]:
                pieces.setdefault(r, [ps, ps])[1] = ps
            longest = max(pieces, key=lambda r: pieces[r][1] - pieces[r][0])
            # 주석 자리('!'): at 표시한 구절, 없으면 이 번호의 첫 구절
            anchor = (k in anchored and o.get('at')) or (k not in anchored and k not in first)
            first.add(k)
            pre = ('o' if o.get('s') == 'o' else 'b') if o.get('s') else ''
            if pre and len(pieces) != 1:
                raise SystemExit(f'동그라미·네모는 한 줄 안에서만: {phrase}')
            for r, (st, en) in pieces.items():
                tt = rows[r][3]
                en = en + 1
                while en < len(tt) and tt[en] == '*' and tt[:en].count('*') % 2 == 1:
                    en += 1
                # 구절이 굵은 글씨(*…*) 바로 안쪽에서 시작하면 여는 '*' 앞에서 시작(형광과 굵은 글씨가 엇갈려 줄이 깨지지 않게)
                if st > 0 and tt[st - 1] == '*' and tt[:st - 1].count('*') % 2 == 0:
                    st -= 1
                if pre:
                    ins.setdefault((r, st), []).append('{%s%d%s|' % (pre, k, '!' if anchor else ''))
                    ins.setdefault((r, en), []).insert(0, '}')
                else:
                    ins.setdefault((r, st), []).append('{%d%s|' % (k, '!' if (anchor and r == longest) else ''))
                    ins.setdefault((r, en), []).insert(0, '}')
        for r in range(len(rows)):
            t = rows[r][3]
            for ps in sorted({ps for (rr, ps) in ins if rr == r}, reverse=True):
                t = t[:ps] + ''.join(ins[(r, ps)]) + t[ps:]
            rows[r][3] = t
        seg = {k: v for k, v in s.items() if k not in ('from', 'to', 'marks', 'notes', 'pens')}
        if stz:
            for i, r in enumerate(rows, a): r.append(1 if i in stz else 0)
        seg['book'] = rows
        # 소설 지문의 [A]·[B]: book.json "brackets": [[이름, [쪽, 줄], [쪽, 줄]]] → 이 장에 걸친 부분만 [이름, 시작 행, 끝 행]
        brk = []
        for lab, f, t in book.get('brackets', []):
            x, y = max(key[tuple(f)], a), min(key[tuple(t)], b)
            if x <= y: brk.append([lab, x - a, y - a])
        if brk: seg['brk'] = brk
        seg['notes'] = [[n, []] for n in s['notes']]
        segs.append(seg)
    p = os.path.join(deck_dir, 'deck.json')
    deck = json.load(open(p, encoding='utf-8'))
    deck['segs'] = segs
    json.dump(deck, open(p, 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
    print(f'지문 분석 {len(segs)}장을 교재 줄로 만들었습니다.')


if __name__ == '__main__':
    if len(sys.argv) != 2:
        sys.exit(__doc__)
    build(sys.argv[1])
