"""bake-letters.py: draws the letters of Inter once, as grey dots, into skill/scripts/src/letters.mjs. So Node and every browser draw the same dots.

  python3 tools/bake-letters.py FOLDER-WITH-INTER      needs Pillow. Only for whoever changes the letters: the result is in the repository.
"""
import base64, json, sys, zlib
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont, features
SETS = {'huge': ('Bold', 68), 'large': ('Bold', 48), 'strong': ('Bold', 32), 'text': ('Regular', 32), 'small': ('Bold', 24)}
CODES = [*range(0x20, 0x7f), *range(0xa1, 0xad), *range(0xae, 0x149), *range(0x14a, 0x180), 0x218, 0x219, 0x21a, 0x21b, 0x2013, 0x2018, 0x2019, 0x201c, 0x201d, 0x2026, 0x20ac]
head, dots = {}, bytearray()
for name, (weight, size) in SETS.items():
    font = ImageFont.truetype(str(Path(sys.argv[1]) / f'Inter-{weight}.otf'), size, layout_engine=ImageFont.Layout.BASIC); ascent, descent = font.getmetrics(); glyphs = []
    missing = bytes(font.getmask('\U0010fffd'))
    for code in CODES:
        c = chr(code); x0, y0, x1, y1 = font.getbbox(c); w, h = max(0, x1 - x0), max(0, y1 - y0); wide = round(font.getlength(c))
        if code != 0x20 and bytes(font.getmask(c)) == missing: raise SystemExit(f'Inter has no U+{code:04X}')
        im = Image.new('L', (w or 1, h or 1)); ImageDraw.Draw(im).text((-x0, -y0), c, font=font, fill=255)
        glyphs.append([code, wide, x0, y0, w, h])
        if w and h: dots += im.tobytes()
    head[name] = {'height': ascent + descent, 'glyphs': glyphs}
h = json.dumps(head, separators=(',', ':')).encode(); packed = zlib.compress(len(h).to_bytes(4, 'big') + h + bytes(dots), 9)
out = Path(__file__).parent.parent / 'skill' / 'scripts' / 'src' / 'letters.mjs'
out.write_text("/* letters.mjs: made by tools/bake-letters.py, do not edit. The letters are Inter, Copyright The Inter Project Authors, SIL Open Font License 1.1: see letters-LICENSE.txt */\nexport default '" + base64.b64encode(packed).decode() + "'\n")
print(len(CODES), 'letters,', out.stat().st_size, 'bytes, FreeType', features.version('freetype2'))
