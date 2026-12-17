"""Draws synthetic layout drawings for the browser tests. Run: python3 tests/make_layouts.py <out dir>
Each drawing has ten plots, 11 to 20, in two rows with a road between them.
variant 'sy'  : plot 17 is labelled 100 SY
variant 'sft' : plot 17 is labelled 900 SFT
variant 'nounit' : every plot is labelled 200 with no unit, so nothing can be saved without review
The other labels cover joined and split tokens, no unit, SQ alone, two labels that disagree, and no size."""
import sys, os
from PIL import Image, ImageDraw, ImageFont

def font(sz, bold=False):
    for f in (['DejaVuSans-Bold.ttf', 'LiberationSans-Bold.ttf'] if bold else ['DejaVuSans.ttf', 'LiberationSans-Regular.ttf']):
        for d in ('/usr/share/fonts/truetype/dejavu/', '/usr/share/fonts/truetype/liberation/', ''):
            try: return ImageFont.truetype(d + f, sz)
            except OSError: pass
    return ImageFont.load_default()

LABELS = {11: ['100 SY'], 12: ['150 SQ.YDS'], 13: ['120SY'], 14: ['900 SFT'], 15: ['1350 SQ FT'],
          16: ['200'], 17: None, 18: ['100 SQ'], 19: ['100 SY', '950 SFT'], 20: []}

def draw(variant, path):
    # Drawn large (4400 px wide) with small lettering, like a scanned drawing: the app reads text from the
    # full-size image and finds outlines on a reduced copy, where the lettering must be finer than a plot.
    W, H = 4400, 2420
    im = Image.new('RGB', (W, H), 'white'); d = ImageDraw.Draw(im)
    d.rectangle([40, 40, W - 40, H - 40], outline='black', width=8)
    d.text((W // 2, 150), 'SAMPLE LAYOUT PLAN', font=font(44, True), fill='black', anchor='mm')
    pw, ph, x0, y1 = 750, 660, 325, 300
    rows = [(y1, range(11, 16)), (y1 + ph + 350, range(16, 21))]
    d.text((W // 2, y1 + ph + 175), "40' WIDE ROAD", font=font(36), fill='black', anchor='mm')
    for y, nums in rows:
        for i, n in enumerate(nums):
            x = x0 + i * pw
            d.rectangle([x, y, x + pw, y + ph], outline='black', width=8)
            d.text((x + pw // 2, y + 230), str(n), font=font(40, True), fill='black', anchor='mm')
            lab = LABELS[n]
            if lab is None: lab = ['100 SY'] if variant == 'sy' else ['900 SFT']
            if variant == 'nounit': lab = ['200']   # every size is printed without a unit
            for k, s in enumerate(lab):
                d.text((x + pw // 2, y + 340 + k * 70), s, font=font(32), fill='black', anchor='mm')
    im.save(path)

if __name__ == '__main__':
    out = sys.argv[1] if len(sys.argv) > 1 else os.path.join(os.path.dirname(__file__), 'out')
    os.makedirs(out, exist_ok=True)
    for v in ('sy', 'sft', 'nounit'):
        draw(v, os.path.join(out, 'layout_' + v + '.png'))
    print('wrote', out)
