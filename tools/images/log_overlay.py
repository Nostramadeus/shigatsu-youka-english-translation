"""Draw the English "log open" notice グラフィック/システム/ログ表示中.gal in the original's style (2026-12-13).

    PYTHONUTF8=1 uv run --no-project --with pylivemaker python tools/images/log_overlay.py ORIG.gal OUT.png
    uv run --no-project --with pylivemaker python tools/images/gal_write.py ORIG.gal OUT.png \
        "work/グラフィック/システム/ログ表示中.gal" --comp zip --verify

ORIG.gal = the Japanese picture (300 x 111, pulled from the game archive). The game shows it at x 639, y 210 over the
story and over the Text Log while a log is open (00001F8A idx 76-80, through ログ表示.lcm); it sits on top of the text.
The first English version (batch job scene-log-overlay, heavy gothic, solid outline) was about twice as visible
as the Japanese, so it hid more of the log text (friend report 2026-12-13). This redraw copies the original's look:
measured from ORIG.gal: line 1 in y 12-61, an underline at y 62-64 from x 12 to 283, line 2 in y 72-102; yellow core
(about 240,240,30) with no outline, a soft light-blue glow (about 165,225,240 at alpha 30-100). Font: Segoe UI
Semibold Italic (the original lettering is a slanted, medium-weight face). Nothing from the Japanese picture is kept.
"""
import sys
from pathlib import Path

from PIL import Image, ImageDraw, ImageFilter, ImageFont

sys.path.insert(0, str(Path(__file__).resolve().parent))
from gal_decode import open_gal  # noqa: E402

FONT = 'C:/Windows/Fonts/seguisbi.ttf'
CORE = (240, 240, 40, 255)
GLOW = (140, 210, 240)
GLOW_MAX = 110            # peak glow alpha (the original's glow is 30-100)
X0, X1 = 12, 283          # underline and text span
LINES = [("Viewing the log", 14, 60), ("Right-click to close", 73, 101)]   # text, top, bottom (ink box)
UNDERLINE = (62, 64)


def fit(text, top, bottom):
    """Largest size whose ink box fits X1 - X0 wide and bottom - top high."""
    for size in range(60, 8, -1):
        f = ImageFont.truetype(FONT, size)
        l, t, r, b = f.getbbox(text)
        if r - l <= X1 - X0 and b - t <= bottom - top:
            return f, (l, t, r, b)
    raise SystemExit('does not fit: %s' % text)


def main(orig, out):
    w, h = open_gal(open(orig, 'rb').read()).size
    assert (w, h) == (300, 111), (w, h)
    mask = Image.new('L', (w, h), 0)
    d = ImageDraw.Draw(mask)
    for text, top, bottom in LINES:
        f, (l, t, r, b) = fit(text, top, bottom)
        x = X0 + (X1 - X0 - (r - l)) // 2 - l
        y = bottom - b                      # sit the ink on the bottom of its band, like the original
        d.text((x, y), text, font=f, fill=255)
        print('%-22s size %d ink x %d-%d y %d-%d' % (text, f.size, x + l, x + r, y + t, y + b))
    d.rectangle([X0, UNDERLINE[0], X1, UNDERLINE[1]], fill=255)
    glow_a = mask.filter(ImageFilter.MaxFilter(7)).filter(ImageFilter.GaussianBlur(5))
    peak = glow_a.getextrema()[1] or 1
    glow_a = glow_a.point(lambda v: v * GLOW_MAX // peak)
    img = Image.new('RGBA', (w, h), GLOW + (0,))
    img.putalpha(glow_a)
    core = Image.new('RGBA', (w, h), CORE)
    core.putalpha(mask)
    img.alpha_composite(core)
    img.save(out)
    print('wrote', out)


if __name__ == '__main__':
    main(sys.argv[1], sys.argv[2])
