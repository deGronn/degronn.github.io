"""Zen Old Mincho から、サイトで使う文字だけを抜き出して fonts/ に書き出す。

日本語の文章に新しい文字を足したら実行する。
  pip install fonttools brotli
  python tools/subset_fonts.py <ZenOldMincho-*.ttf があるフォルダー>
"""
import pathlib
import sys

from fontTools import subset
from fontTools.ttLib import TTFont

ROOT = pathlib.Path(__file__).resolve().parent.parent
PAGES = ["index.html", "ja/index.html", "404.html"]
WEIGHTS = {"SemiBold": "zen-old-mincho-semibold.woff2", "Bold": "zen-old-mincho-bold.woff2"}

source = pathlib.Path(sys.argv[1])
chars = {ord(c) for page in PAGES for c in (ROOT / page).read_text(encoding="utf-8") if c.isprintable()}
# かな、句読点、全角英数字は、使っていない字も入れておく
chars |= {*range(0x20, 0x7F), *range(0x3000, 0x3100), *range(0xFF01, 0xFF5F)}

for weight, output in WEIGHTS.items():
    font = TTFont(source / f"ZenOldMincho-{weight}.ttf")
    missing = "".join(chr(c) for c in sorted(chars - font.getBestCmap().keys()) if not 0x3000 <= c < 0x3100)
    options = subset.Options()
    options.flavor = "woff2"
    subsetter = subset.Subsetter(options)
    subsetter.populate(unicodes=chars)
    subsetter.subset(font)
    path = ROOT / "fonts" / output
    subset.save_font(font, str(path), options)
    print(f"{output}: {path.stat().st_size / 1024:.0f}KB, 元の書体にない文字: {missing or 'なし'}")
