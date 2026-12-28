"""sheet.py <dir> <scene> <first> <last> <step> <cols> <width> <out>"""
import sys
from PIL import Image, ImageDraw
d, s, a, b, st, cols, w, out = sys.argv[1], sys.argv[2], *map(int, sys.argv[3:8]), sys.argv[8]
fr = list(range(a, b + 1, st))
h = w * 16 // 9
rows = -(-len(fr) // cols)
im = Image.new('RGB', (cols * (w + 4), rows * (h + 4)), 'black')
dr = ImageDraw.Draw(im)
for i, f in enumerate(fr):
    try:
        t = Image.open(f'{d}/{s}_{f:03d}.png').convert('RGB').resize((w, h), Image.LANCZOS)
    except Exception:
        continue
    x, y = (i % cols) * (w + 4), (i // cols) * (h + 4)
    im.paste(t, (x, y))
    dr.rectangle((x, y, x + 26, y + 13), fill='black')
    dr.text((x + 2, y + 1), str(f), fill='yellow')
im.save(out)
print(im.size)
