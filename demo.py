import argparse
from pathlib import Path

import cv2 as cv
import numpy as np
from PIL import Image, ImageOps

from matting import composite, trimap


def read(path, mode='RGB'):
    with Image.open(path) as im:
        return np.array(ImageOps.exif_transpose(im).convert(mode))


def save(path, a):
    path.parent.mkdir(parents=True, exist_ok=True)
    Image.fromarray(np.rint(a.clip(0, 1)*255).astype('uint8')).save(path)


def prepare(image, mask, background=None, width=960, radius=5):
    rgb, labels = read(image), read(mask, 'L')
    if rgb.shape[:2] != labels.shape:
        raise ValueError("Mask harus sesuai ukuran foto setelah orientasi EXIF.")
    scale = min(1, width / max(labels.shape))
    size = tuple(round(d*scale) for d in labels.shape[::-1])
    fg = cv.resize(rgb, size, interpolation=cv.INTER_AREA).astype('float32') / 255
    t = trimap(cv.resize(labels, size, interpolation=cv.INTER_NEAREST), radius)
    if (t == 128).sum() > 150000:
        raise ValueError("Area abu-abu terlalu luas. Persempit trimap atau kurangi --size.")
    if background:
        bg = ImageOps.fit(Image.fromarray(read(background)), size)
        bg = np.asarray(bg, dtype='float32') / 255
    else:
        bg = np.full_like(fg, 0.6)
    return fg, bg, t


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description="Demo Track M")
    parser.add_argument('image', type=Path)
    parser.add_argument('mask', type=Path)
    parser.add_argument('--bg', type=Path)
    parser.add_argument('--size', type=int, default=960)
    parser.add_argument('--radius', type=int, default=5)
    parser.add_argument('--levels', type=int, choices=range(1, 7), default=4)
    parser.add_argument('--sigma', type=float, default=1.5)
    parser.add_argument('--out', type=Path, default=Path('outputs/demo'))
    args = parser.parse_args()
    if args.size < 64 or args.radius < 1 or args.sigma <= 0:
        parser.error("size >= 64, radius >= 1, sigma > 0")
    fg, bg, t = prepare(args.image, args.mask, args.bg, args.size, args.radius)
    alpha, _, results, _ = composite(fg, bg, t, args.sigma, args.levels)
    save(args.out / 'alpha.png', alpha)
    save(args.out / 'trimap.png', t / 255)
    for name, result in results.items():
        save(args.out / (name+'.png'), result)
    save(args.out / 'compare.png', np.vstack([np.hstack(pair) for pair in
         [(fg, bg), (results['feather'], results['pyramid']),
          (results['feather_lab'], results['pyramid_lab'])]]))
    print(args.out.resolve())
