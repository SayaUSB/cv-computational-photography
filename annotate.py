"""Paint an independent 200 px alpha reference directly on the RGB crop."""
import argparse
from pathlib import Path

import cv2 as cv
import numpy as np


def paint(case):
    rgb = cv.imread(f'outputs/annotation/{case}_crop.png')
    if rgb is None or rgb.shape[:2] != (200, 200):
        raise SystemExit('Jalankan prepare_crops.py dahulu.')
    path = Path(f'data/annotations/{case}_alpha.png')
    if path.exists():
        raise SystemExit(f'{path} sudah ada. Pindahkan dahulu jika ingin menggambar ulang.')
    alpha = np.zeros((200, 200), np.uint8)
    undo = []
    last = None
    title = 'Alpha ' + case
    cv.namedWindow(title)
    cv.createTrackbar('Alpha', title, 255, 255, lambda _: None)
    cv.createTrackbar('Radius', title, 6, 30, lambda _: None)

    def brush(event, x, y, flags, _):
        nonlocal last
        if event in (cv.EVENT_LBUTTONDOWN, cv.EVENT_RBUTTONDOWN):
            undo.append(alpha.copy())
            last = None
        if not flags & (cv.EVENT_FLAG_LBUTTON | cv.EVENT_FLAG_RBUTTON) or x >= 600 or y >= 600:
            last = None
            return
        pos = (x // 3, y // 3)
        value = 0 if flags & cv.EVENT_FLAG_RBUTTON else cv.getTrackbarPos('Alpha', title)
        radius = cv.getTrackbarPos('Radius', title)
        cv.line(alpha, last or pos, pos, value, max(1, 2 * radius))
        last = pos

    cv.setMouseCallback(title, brush)
    while cv.getWindowProperty(title, cv.WND_PROP_VISIBLE) >= 1:
        overlay = rgb.copy()
        overlay[:, :, 2] = alpha
        view = np.hstack([cv.addWeighted(rgb, .55, overlay, .45, 0), cv.cvtColor(alpha, cv.COLOR_GRAY2BGR)])
        cv.imshow(title, cv.resize(view, (1200, 600), interpolation=cv.INTER_NEAREST))
        key = cv.waitKey(30) & 255
        if key == 27:
            break
        if key == ord('u') and undo:
            alpha[:] = undo.pop()
        if key == ord('s'):
            if alpha.min() != 0 or alpha.max() != 255:
                print('Tandai bagian objek putih dan latar hitam.')
                continue
            with path.open('xb') as f:
                f.write(cv.imencode('.png', alpha)[1].tobytes())
            print(path)
            break
    cv.destroyAllWindows()


if __name__ == '__main__':
    parser = argparse.ArgumentParser()
    parser.add_argument('case', choices=['01', '03'])
    paint(parser.parse_args().case)
