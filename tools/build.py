#!/usr/bin/env python3
"""deck.json → 글꼴이 내장된 단일 HTML 슬라이드.

사용법:  python3 tools/build.py examples/manbok
결과:    examples/manbok/out/<제목>.html

필요: pip install fonttools brotli
"""
import base64, glob, io, json, os, shutil, subprocess, sys, tempfile

KIT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
FONT_DIR = os.path.join(KIT, 'fonts')

# 한자 글꼴 후보 (있는 것 하나를 씀. 없으면 한자는 시스템 글꼴로 표시)
HANJA_CANDIDATES = [
    ('/usr/share/fonts/opentype/noto/NotoSansCJK-Medium.ttc', 1),
    ('/usr/share/fonts/opentype/noto/NotoSansCJK-Regular.ttc', 1),
    ('C:/Windows/Fonts/malgun.ttf', None),
    ('/mnt/c/Windows/Fonts/malgun.ttf', None),
    ('/System/Library/Fonts/AppleSDGothicNeo.ttc', 0),
    ('/Library/Fonts/NanumMyeongjo.ttf', None),
]


def ksx1001_hangul():
    out = set()
    for b1 in range(0xB0, 0xC9):
        for b2 in range(0xA1, 0xFF):
            try:
                out.add(bytes([b1, b2]).decode('euc-kr'))
            except UnicodeDecodeError:
                pass
    return out


def subset(src, chars, font_number=None):
    with tempfile.TemporaryDirectory() as td:
        txt, out = os.path.join(td, 'c.txt'), os.path.join(td, 'o.woff2')
        open(txt, 'w', encoding='utf-8').write(''.join(sorted(chars)))
        cmd = [sys.executable, '-m', 'fontTools.subset', src, f'--text-file={txt}', '--flavor=woff2',
               f'--output-file={out}', '--layout-features=*']
        if font_number is not None:
            cmd.append(f'--font-number={font_number}')
        subprocess.run(cmd, check=True)
        return base64.b64encode(open(out, 'rb').read()).decode()


IMG_EXT = {'.jpg': 'jpeg', '.jpeg': 'jpeg', '.png': 'png', '.webp': 'webp'}


def data_uri(path):
    """그림을 WebP(품질 80)로 줄여 data URI로. 원본 jpg는 그대로 두고, WebP가 더 크면 원본을 쓴다."""
    raw, ext = open(path, 'rb').read(), os.path.splitext(path)[1].lower()
    try:
        from PIL import Image
        buf = io.BytesIO()
        Image.open(path).save(buf, 'WEBP', quality=80, method=6)
        if buf.tell() < len(raw):
            raw, ext = buf.getvalue(), '.webp'
    except Exception:
        pass
    return f'data:image/{IMG_EXT[ext]};base64,' + base64.b64encode(raw).decode()


def embed_images(deck, deck_dir):
    """deck.json 안의 그림 경로("img/파일.jpg" 꼴 문자열)를 모두 찾아 HTML 한 파일에 넣는다.
    img 칸뿐 아니라 예고편(meta.trailer)의 key·shots처럼 어디에 있든 바꾼다.
    같은 그림을 여러 곳에서 써도 한 번만 넣도록, 그림은 deck['_img']에 모으고 쓰는 곳에는 '@img:경로'만 남긴다
    (템플릿이 열 때 되돌려 놓음)."""
    imgs = {}

    def conv(v):
        ext = os.path.splitext(v)[1].lower()
        if ext in IMG_EXT and not v.startswith('data:') and os.path.isfile(os.path.join(deck_dir, v)):
            if v not in imgs:
                imgs[v] = data_uri(os.path.join(deck_dir, v))
            return '@img:' + v
        return v

    def walk(node):
        items = node.items() if isinstance(node, dict) else enumerate(node) if isinstance(node, list) else []
        for k, v in list(items):
            node[k] = conv(v) if isinstance(v, str) else walk(v)
        return node
    walk(deck)
    deck['_img'] = imgs
    return deck


def main(deck_dir):
    deck = json.load(open(os.path.join(deck_dir, 'deck.json'), encoding='utf-8'))
    embed_images(deck, deck_dir)
    meta = deck.get('meta', {})
    tpl_name = meta.get('template', 'literature')
    t = open(os.path.join(KIT, 'templates', tpl_name + '.html'), encoding='utf-8').read()
    data = json.dumps(deck, ensure_ascii=False).replace('</', '<\\/')
    t = t.replace('__DATA__', data).replace('__TITLE__', meta.get('title', 'slides'))

    allc = set(t) | ksx1001_hangul() | set(chr(c) for c in range(0x20, 0x7F)) | set('‘’“”…·→←↔○×△①②③④⑤㉠㉡㉢㉣㉤「」『』°—')
    han = {c for c in allc if 0x4E00 <= ord(c) <= 0x9FFF or 0xF900 <= ord(c) <= 0xFAFF}
    base = {c for c in allc if ord(c) >= 32 and c not in han}
    for w, key in [('Regular', '__F_REG__'), ('SemiBold', '__F_SEMI__'), ('Bold', '__F_BOLD__')]:
        t = t.replace(key, subset(os.path.join(FONT_DIR, f'Pretendard-{w}.otf'), base))
    hanja_b64 = ''
    if han:
        for path, idx in HANJA_CANDIDATES:
            if os.path.exists(path):
                try:
                    hanja_b64 = subset(path, han, idx)
                    break
                except subprocess.CalledProcessError:
                    continue
    if hanja_b64:
        t = t.replace('__F_HANJA__', hanja_b64)
    else:
        t = t.replace('@font-face{font-family:"HanjaE";src:url(data:font/woff2;base64,__F_HANJA__) format("woff2")}', '')
        if han:
            print('[알림] 한자 글꼴을 찾지 못해 한자는 시스템 글꼴로 표시됩니다.')

    os.makedirs(os.path.join(deck_dir, 'out'), exist_ok=True)
    name = meta.get('file') or (meta.get('title', 'slides').replace(' ', '_') + '_HTML슬라이드')
    out = os.path.join(deck_dir, 'out', name + '.html')
    open(out, 'w', encoding='utf-8').write(t)
    print(f'{out}  ({len(t)//1024} KB)')
    # 완성본은 사용자 다운로드 폴더에도 저장한다 (2026-10-28 사용자 지시)
    dl = os.path.join(os.path.expanduser('~'), 'Downloads')
    if os.path.isdir(dl):
        shutil.copyfile(out, os.path.join(dl, name + '.html'))
        print(f'다운로드에 저장: {os.path.join(dl, name + ".html")}')


if __name__ == '__main__':
    if len(sys.argv) != 2:
        sys.exit(__doc__)
    main(sys.argv[1])
