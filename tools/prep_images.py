#!/usr/bin/env python3
"""장면 그림 원본(art/*.png) → 슬라이드용 jpg(img/*.jpg, 장당 300KB 이하).

사용법:  python tools/prep_images.py decks/manbok
  그림은 자르지 않고 원본 비율 그대로 줄인다.
  긴 변 1200 (장면 그림·줄거리 컷 모두 화면 가득 보이므로)

필요: pip install pillow
"""
import glob, io, os, sys
from PIL import Image

LIMIT = 300 * 1024


def crop_to(im, ratio):
    w, h = im.size
    if w / h > ratio:
        nw = round(h * ratio)
        return im.crop(((w - nw) // 2, 0, (w - nw) // 2 + nw, h))
    nh = round(w / ratio)
    return im.crop((0, (h - nh) // 2, w, (h - nh) // 2 + nh))


def main(deck_dir):
    out_dir = os.path.join(deck_dir, 'img')
    os.makedirs(out_dir, exist_ok=True)
    for src in sorted(glob.glob(os.path.join(deck_dir, 'art', '*.png'))):
        name = os.path.splitext(os.path.basename(src))[0]
        if name.startswith('ref_'):  # 인물 참조용 원본은 슬라이드에 쓰지 않음
            continue
        im = Image.open(src).convert('RGB')
        # 그림은 자르지 않는다 (원본 비율 그대로)
        im.thumbnail((1200, 1200), Image.LANCZOS); size = im.size  # 줄거리 컷도 클릭하면 화면 가득 커지므로 같은 크기
        for q in (85, 80, 75, 70, 65, 60):
            buf = io.BytesIO()
            im.save(buf, 'JPEG', quality=q, optimize=True, progressive=True)
            if buf.tell() <= LIMIT:
                break
        open(os.path.join(out_dir, name + '.jpg'), 'wb').write(buf.getvalue())
        print(f'{name}.jpg  {size[0]}×{size[1]}  q{q}  {buf.tell() // 1024} KB')


if __name__ == '__main__':
    if len(sys.argv) != 2:
        sys.exit(__doc__)
    main(sys.argv[1])
