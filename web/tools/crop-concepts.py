"""Cut placeholder scene art and portraits out of the Act 1 concept sheet.

Run once:  python3 -I web/tools/crop-concepts.py path/to/concept-sheet.webp
Writes web/art/scenes/*.webp and web/art/portraits/*.webp. Real per-scene
images (see web/art/BRIEF.md) replace these by using the same file names.
Boxes are in pixels of the 1672x941 sheet.
"""
import sys
from pathlib import Path
from PIL import Image

OUT = Path(__file__).resolve().parent.parent / 'art'
SCENES = {
    'bedroom': (8, 82, 594, 382),
    'kitchen': (602, 82, 1106, 382),
    'map_drizzleton': (1113, 82, 1664, 382),
    'vape': (8, 428, 506, 696),
    'pub': (516, 428, 1080, 696),
    'studio': (1088, 428, 1664, 696),
}
# head-and-shoulders squares from the "Key characters" strip
PORTRAITS = {'you': 973, 'mum': 1058, 'dean': 1142, 'darren': 1226, 'mike': 1310}
PY, PS = 755, 80

def main(sheet):
    im = Image.open(sheet).convert('RGB')
    for name, box in SCENES.items():
        im.crop(box).save(OUT / 'scenes' / f'{name}.webp', quality=88)
    for name, x in PORTRAITS.items():
        im.crop((x, PY, x + PS, PY + PS)).resize((160, 160), Image.LANCZOS).save(OUT / 'portraits' / f'{name}.webp', quality=88)
    print('wrote', len(SCENES), 'scenes and', len(PORTRAITS), 'portraits to', OUT)

if __name__ == '__main__':
    main(sys.argv[1])
