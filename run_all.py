"""Track M: five household objects and shared backgrounds."""
import argparse
import csv
import random
from pathlib import Path

import cv2 as cv
import numpy as np
from PIL import Image, ImageOps, ImageDraw

from demo import prepare, read, save
from matting import composite, pyramid

RAW = Path('data/raw')
ANN = Path('data/annotations')
OUT = Path('outputs')
SEED = 1001
BACKGROUNDS = {'01':'wall_bg', '02':'wall_bg', '03':'card_bg', '04':'card_bg', '05':'card_bg'}
MATTE_SETS = ('01', '03')


def write(name, rows):
    with (OUT / name).open('w', newline='') as f:
        writer = csv.DictWriter(f, fieldnames=rows[0])
        writer.writeheader()
        writer.writerows(rows)


def check(preview=False):
    files = {}
    errors = []
    with open('data/checklist.csv') as f:
        roles = [row['role'] for row in csv.DictReader(f)]
    for role in roles:
        for suffix in ('', '_nrp'):
            stem = role+suffix
            matches = [p for p in RAW.glob(stem+'.*') if p.suffix.lower() in ('.jpg', '.jpeg')]
            if len(matches) != 1:
                errors.append(stem+'.jpg')
                continue
            files[stem] = matches[0]
            with Image.open(matches[0]) as im:
                if not im.getexif():
                    errors.append(stem+' tanpa EXIF')
    for case in BACKGROUNDS:
        for key in (['trimap', 'alpha'] if case in MATTE_SETS and not preview else ['trimap']):
            path = ANN / f'{case}_{key}.png'
            if not path.exists():
                errors.append(str(path))
    if errors:
        raise SystemExit('Data belum lengkap atau ganda:\n'+'\n'.join(errors))
    return files


def metrics(x, y):
    # SSIM per RGB channel, 11x11 Gaussian, valid region only.
    def smooth(a):
        return cv.GaussianBlur(a, (11, 11), 1.5)
    x, y = x.astype(float), y.astype(float)
    u, v = smooth(x), smooth(y)
    cov = smooth(x*y) - u*v
    var = smooth(x*x) - u*u + smooth(y*y) - v*v
    similarity = ((2*u*v + .01**2) * (2*cov + .03**2) /
                  ((u*u + v*v + .01**2) * (var + .03**2)))
    mse = ((x-y)**2).mean()
    return dict(psnr_db=-10*np.log10(mse) if mse else float('inf'),
                ssim=similarity[5:-5, 5:-5].mean())


def load_lpips():
    import torch
    import lpips
    torch.manual_seed(SEED)
    import hashlib
    import io
    # LPIPS 0.1.4 uses legacy serialization. Only load its exact bundled calibration.
    weights = (Path(lpips.__file__).parent / 'weights/v0.1/alex.pth').read_bytes()
    if hashlib.sha256(weights).hexdigest() != 'df73285e35b22355a2df87cdb6b70b343713b667eddbda73e1977e0c860835c0':
        raise ValueError('Bobot LPIPS berbeda dari paket lpips 0.1.4.')
    model = lpips.LPIPS(net='alex', pretrained=False).eval()
    state = torch.load(io.BytesIO(weights), map_location='cpu', weights_only=False)
    if set(state) != {f'lin{i}.model.1.weight' for i in range(5)}:
        raise ValueError('Kalibrasi LPIPS tidak lengkap.')
    model.load_state_dict(state, strict=False)

    @torch.no_grad()
    def score(a, b):
        def tensor(rgb):
            return torch.from_numpy(rgb).permute(2, 0, 1)[None] * 2 - 1
        return model(tensor(a), tensor(b)).item()
    return score


def grid(path, pictures, columns, cell=(320, 240)):
    w, h = cell
    canvas = Image.new('RGB', (w*columns, (h+22)*((len(pictures)+columns-1)//columns)), 'white')
    for i, (label, picture) in enumerate(pictures.items()):
        x, y = i % columns*w, i // columns*(h+22)
        im = Image.fromarray(np.uint8(np.clip(picture*255, 0, 255)))
        canvas.paste(ImageOps.pad(im, cell, color='white'), (x, y))
        ImageDraw.Draw(canvas).text((x+8, y+h+2), label, fill='black', font_size=16)
    canvas.save(path)


def form_votes(key, source):
    # Semua pengisi Google Form melihat urutan R1 yang sama untuk tiap objek.
    mapping = {r['case']: r for r in key if r['person'] == 1}
    votes = []
    for row in csv.DictReader(source):
        case = row['case'].zfill(2)
        if case not in mapping:
            raise ValueError(f'Set tidak dikenal atau ganda: {case}')
        order = mapping.pop(case)
        tally = {order[k]: int(row[k]) for k in 'ABCD'}
        if min(tally.values()) < 0 or sum(tally.values()) != 8:
            raise ValueError(f'Set {case} harus memuat 8 suara yang valid.')
        votes.append(dict(case=case, feather=tally['feather'], pyramid=tally['pyramid'],
                          feather_lab=tally['feather_lab'], pyramid_lab=tally['pyramid_lab']))
    if mapping:
        raise ValueError('Rekap Google Form belum lengkap.')
    return votes


def survey(cases, count=5):
    rng = random.Random(SEED)
    key, votes = [], []
    for number in range(1, count+1):
        for case, variants in cases.items():
            names = list(variants)
            rng.shuffle(names)
            mapping = dict(zip('ABCD', names))
            grid(OUT / f'R{number}_{case}.jpg', {k: variants[v] for k,v in mapping.items()}, 2, (540, 405))
            key.append(dict(person=number, case=case, **mapping))
    write('key.csv', key)
    source = Path('data/votes.csv')
    if not source.exists():
        with open('data/form_counts.csv', encoding='utf-8-sig') as f:
            write('votes.csv', form_votes(key, f))
        return
    answers = {}
    with source.open(encoding='utf-8-sig') as f:
        for row in csv.DictReader(f):
            pair = int(row['person']), row['case'].zfill(2)
            if pair in answers or row['choice'] not in list('ABCD'):
                raise ValueError(f'Jawaban ganda atau pilihan salah {pair}')
            answers[pair] = row['choice']
    if set(answers) != {(r['person'], r['case']) for r in key}:
        raise ValueError("Lengkapi semua pilihan responden sesuai key.csv.")
    for case, variants in cases.items():
        tally = dict.fromkeys(variants, 0)
        for row in key:
            if row['case'] == case:
                tally[row[answers[row['person'], case]]] += 1
        votes.append(dict(case=case, **tally))
    write('votes.csv', votes)


def run(files, score, count):
    import matplotlib
    matplotlib.use('Agg')
    import matplotlib.pyplot as plt
    OUT.mkdir(parents=True, exist_ok=True)
    rows, errors, colors, ablation, cases = [], [], [], [], {}
    for suffix in ('', '_nrp'):
        photos = {k: np.array(ImageOps.pad(Image.fromarray(read(p)), (320, 240), color='white'))/255
                  for k,p in files.items() if k.endswith('_nrp') == bool(suffix)}
        grid(OUT / ('photos'+suffix+'.jpg'), photos, 4)
    with open('data/crops.csv') as f:
        crops = {r['case'].zfill(2): (int(r['x']), int(r['y'])) for r in csv.DictReader(f)}
    for case, background in BACKGROUNDS.items():
        print('Set', case, flush=True)
        folder = OUT / case
        fg, bg, t = prepare(files[case+'_fg'], ANN / f'{case}_trimap.png', files[background])
        x, y = crops[case]
        # Align the dinosaur nose to the reference at width 960. Crop coordinates refer to the original.
        if case == '01':
            shift = 94
            fg = cv.copyMakeBorder(fg[:,shift:], 0, 0, 0, shift, cv.BORDER_REPLICATE)
            t = cv.copyMakeBorder(t[:,shift:], 0, 0, 0, shift, cv.BORDER_CONSTANT)
            x -= shift
        roi = np.s_[y:y+200, x:x+200]
        unknown = t[roi] == 128
        if min(x,y) < 0 or unknown.shape != (200, 200) or not unknown.any():
            raise ValueError(f'Crop {case} harus 200 x 200 dan memuat tepi abu-abu.')
        alpha, corrected, variants, stats = composite(fg, bg, t)
        cases[case] = {k: cv.resize(v, (540, round(540*v.shape[0]/v.shape[1])),
                                    interpolation=cv.INTER_AREA) for k,v in variants.items()}
        colors.append(dict(case=case, **stats))
        pictures = dict(fg=fg, bg=bg, alpha=np.repeat(alpha[..., None], 3, axis=2), **variants)
        if case == '01':
            ref = read(files[case+'_ref'])
            if ref.shape != read(files[case+'_fg']).shape:
                raise ValueError('Foto acuan dan objek harus sejajar dan sama ukuran.')
            ref = cv.resize(ref, fg.shape[1::-1], interpolation=cv.INTER_AREA).astype('float32')/255
            pictures['ref'] = ref
            for method, image in variants.items():
                rows.append(dict(case=case, method=method, **metrics(image, ref), lpips=score(image, ref)))
            for n in range(1, 5):
                image = pyramid(corrected, bg, alpha, n)
                ablation.append(dict(case=case, reductions=n, **metrics(image, ref)))
        if case in MATTE_SETS and (ANN / f'{case}_alpha.png').exists():
            truth = read(ANN / f'{case}_alpha.png', 'L') / 255
            if truth.shape != (200, 200):
                raise ValueError('Anotasi alpha manual harus 200 x 200.')
            diff = (alpha[roi] - truth)[unknown]
            errors.append(dict(case=case, pixels=diff.size, sad=abs(diff).sum(), mse=(diff**2).mean()))
        save(folder / 'alpha.png', alpha)
        for name, image in variants.items():
            save(folder / (name+'.png'), image)
        grid(folder / 'grid.jpg', pictures, 4)
        grid(folder / 'zoom.png', {k:v[roi] for k,v in pictures.items()}, 4, (300,300))
    for name, records in [('composite', rows), ('matte', errors), ('lab', colors), ('ablation', ablation)]:
        if records:
            write(name+'.csv', records)
        else:
            (OUT / (name+'.csv')).unlink(missing_ok=True)
    scores = [[r['ssim'] for r in ablation if r['reductions'] == n] for n in range(1, 5)]
    plt.plot(range(1, 5), np.ravel(scores), 'o-', label='Set 01 (perkiraan posisi)')
    plt.xticks(range(1,5))
    plt.xlabel('Jumlah reduksi piramida')
    plt.ylabel('SSIM terhadap foto acuan')
    plt.legend()
    plt.tight_layout()
    plt.savefig(OUT / 'ablation.png', dpi=160)
    plt.close()
    survey(cases, count)


if __name__ == '__main__':
    parser = argparse.ArgumentParser()
    parser.add_argument('--preview', action='store_true', help='Lewati LPIPS untuk pratinjau offline')
    parser.add_argument('--pending-alpha', action='store_true', help='Hitung LPIPS sambil menunggu anotasi manual')
    parser.add_argument('--respondents', type=int, default=5)
    args = parser.parse_args()
    if args.respondents < 5:
        parser.error('Minimal 5 responden')
    files = check(args.preview or args.pending_alpha)
    if args.preview:
        OUT = Path('outputs/preview')
    elif args.pending_alpha:
        OUT = Path('outputs/experiment')
    run(files, (lambda a,b: '') if args.preview else load_lpips(), args.respondents)

