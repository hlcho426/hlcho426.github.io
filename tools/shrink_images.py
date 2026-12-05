"""블로그에 올릴 사진을 WebP로 줄인다.

    py tools/shrink_images.py assets/img/Diet/Diet_202612
    py tools/shrink_images.py 사진1.png 사진2.png --delete-original

- 폴더를 주면 그 안의 .png/.jpg/.jpeg를 모두 바꾼다. (.webp는 건너뛴다)
- 가로가 MAX_WIDTH보다 크면 비율을 지키며 줄인다. 투명한 부분은 그대로 둔다.
- 같은 자리에 같은 이름의 .webp를 만든다. 원본은 --delete-original을 줘야 지운다.
- 필요한 것: Pillow (py -m pip install --user pillow)
"""

import argparse
import sys
from pathlib import Path

from PIL import Image

MAX_WIDTH = 2400
QUALITY = 82
SOURCE_SUFFIXES = {".png", ".jpg", ".jpeg"}


def collect(paths):
    for raw in paths:
        path = Path(raw)
        if path.is_dir():
            yield from sorted(p for p in path.rglob("*") if p.suffix.lower() in SOURCE_SUFFIXES)
        elif path.suffix.lower() in SOURCE_SUFFIXES:
            yield path
        else:
            print(f"건너뜀: {path}", file=sys.stderr)


def shrink(src: Path) -> Path:
    dst = src.with_suffix(".webp")
    with Image.open(src) as img:
        img.load()
        if img.width > MAX_WIDTH:
            height = round(img.height * MAX_WIDTH / img.width)
            img = img.resize((MAX_WIDTH, height), Image.LANCZOS)
        if img.mode not in ("RGB", "RGBA"):
            img = img.convert("RGBA" if "A" in img.getbands() or "transparency" in img.info else "RGB")
        img.save(dst, "WEBP", quality=QUALITY, method=6)
    return dst


def main():
    if hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(encoding="utf-8")
    parser = argparse.ArgumentParser(description="블로그 사진을 WebP로 줄인다.")
    parser.add_argument("paths", nargs="+", help="사진 파일이나 폴더")
    parser.add_argument("--delete-original", action="store_true", help="바꾼 뒤 원본을 지운다")
    args = parser.parse_args()

    before = after = count = 0
    for src in collect(args.paths):
        size = src.stat().st_size
        dst = shrink(src)
        new_size = dst.stat().st_size
        before += size
        after += new_size
        count += 1
        print(f"{src} -> {dst.name}  {size / 1e6:.1f}MB -> {new_size / 1e6:.2f}MB")
        if args.delete_original:
            src.unlink()

    if count:
        print(f"\n{count}장: {before / 1e6:.1f}MB -> {after / 1e6:.1f}MB")
    else:
        print("바꿀 사진이 없다.")


if __name__ == "__main__":
    main()
