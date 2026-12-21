"""Export RGB crops for independent manual alpha annotation, without solving alpha."""
import csv
from pathlib import Path

from demo import prepare, save

out = Path('outputs/annotation')
with open('data/crops.csv') as f:
    for row in csv.DictReader(f):
        case = row['case'].zfill(2)
        x, y = int(row['x']), int(row['y'])
        photos = list(Path('data/raw').glob(case + '_fg.*'))
        if len(photos) != 1:
            raise SystemExit('Periksa foto sumber set ' + case)
        fg, _, t = prepare(photos[0], Path('data/annotations') / (case+'_trimap.png'))
        save(out / (case+'_full.png'), fg)
        roi = t[y:y+200, x:x+200]
        if min(x,y) < 0 or roi.shape != (200,200) or 128 not in roi:
            print(case, 'Pilih ulang x,y pada foto _full.png agar crop memuat tepi.')
            continue
        save(out / (case+'_crop.png'), fg[y:y+200, x:x+200])
        print(case, 'OK', x, y)
