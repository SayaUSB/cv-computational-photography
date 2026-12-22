"""RGB float in [0,1]. Manual trimaps use 0, 128 and 255."""
import cv2 as cv
import numpy as np


def trimap(mask, radius=5):
    if mask.max() <= 1:
        mask = mask * 255
    t = np.where(mask <= 10, 0, np.where(mask >= 245, 255, 128)).astype('uint8')
    if 128 not in t:
        kernel = cv.getStructuringElement(cv.MORPH_ELLIPSE, (2*radius+1,)*2)
        edge = cv.morphologyEx(t, cv.MORPH_GRADIENT, kernel)
        t[edge > 0] = 128
    if not all(v in t for v in (0, 128, 255)):
        raise ValueError("Trimap perlu objek putih, latar hitam dan tepi abu-abu. Coba radius lebih kecil.")
    return t


def closed_form(rgb, t):
    """Levin et al. Eliminate local affine coefficients in each 3x3 window.
    Only windows touching unknown pixels enter the restricted linear system.
    """
    if rgb.shape[:2] != t.shape:
        raise ValueError("Ukuran trimap berbeda dari foto.")
    unknown = t == 128
    windows = np.lib.stride_tricks.sliding_window_view
    active = windows(unknown, (3, 3)).any(axis=(2, 3))
    indices = windows(np.arange(t.size).reshape(t.shape), (3, 3))[active].reshape(-1, 9)
    colors = rgb.reshape(-1, 3)[indices].astype(float)
    colors -= colors.mean(axis=1, keepdims=True)
    transpose = colors.transpose(0, 2, 1)
    inverse = np.linalg.inv(transpose @ colors + 1e-7 * np.eye(3))
    projection = inverse @ transpose
    ids = np.full(t.size, -1)
    ids[unknown.ravel()] = np.arange(unknown.sum())
    local = ids[indices]
    free = local >= 0
    rows = local[free]

    def laplacian(values):
        slopes = projection @ values[..., None]
        residual = values - values.mean(axis=1, keepdims=True) - (colors @ slopes)[..., 0]
        return np.bincount(rows, weights=residual[free], minlength=x.size)

    # Conjugate gradients with fixed Dirichlet constraints.
    alpha = (t == 255).astype(float)
    x = np.full(unknown.sum(), 0.5)
    alpha[unknown] = x
    r = -laplacian(alpha.ravel()[indices])
    direction = r.copy()
    norm = np.sum(r*r)
    delta = np.zeros(indices.shape)
    for _ in range(400):
        if norm < 1e-12 * x.size:
            break
        delta[free] = direction[rows]
        product = laplacian(delta)
        step = norm / max(np.sum(direction*product), 1e-30)
        x += step * direction
        r -= step * product
        updated = np.sum(r*r)
        direction = r + updated / norm * direction
        norm = updated
    else:
        print("Peringatan: batas iterasi tercapai. Periksa trimap dan tepi.")
    alpha[unknown] = x.clip(0, 1)
    return alpha.astype('float32')


def mix(fg, bg, a):
    return bg + a[..., None] * (fg - bg)


def pyramid(fg, bg, alpha, levels):
    bands = []
    for _ in range(levels):
        size = fg.shape[1::-1]
        small_f, small_b = cv.pyrDown(fg), cv.pyrDown(bg)
        lap_f = fg - cv.pyrUp(small_f, dstsize=size)
        lap_b = bg - cv.pyrUp(small_b, dstsize=size)
        bands.append(mix(lap_f, lap_b, alpha))
        fg, bg, alpha = small_f, small_b, cv.pyrDown(alpha)
    result = mix(fg, bg, alpha)
    for band in reversed(bands):
        result = cv.pyrUp(result, dstsize=band.shape[1::-1]) + band
    return result.clip(0, 1)


def harmonize(fg, bg, t):
    source, target = [cv.cvtColor(x, cv.COLOR_RGB2Lab) for x in (fg, bg)]
    obj = t == 255
    backdrop = target[t == 0]
    if np.all(backdrop == backdrop[0]):
        print("Koreksi Lab dilewati karena latar seragam. Gunakan --bg dengan foto latar untuk menguji Lab.")
        mean, std = backdrop[0], np.zeros(3, dtype=backdrop.dtype)
        corrected = fg.copy()
    else:
        mean, std = backdrop.mean(0), backdrop.std(0)
        adjusted = (source - source[obj].mean(0)) * (std / source[obj].std(0).clip(1e-4)) + mean
        corrected = cv.cvtColor(adjusted, cv.COLOR_Lab2RGB).clip(0, 1)
    stats = {}
    for label, lab in [('before', source), ('after', cv.cvtColor(corrected, cv.COLOR_RGB2Lab))]:
        for key, gap in [('mean', lab[obj].mean(0)-mean), ('std', lab[obj].std(0)-std)]:
            stats.update({f'{label}_{key}_{c}': float(abs(v)) for c, v in zip('Lab', gap)})
    return corrected, stats


def composite(fg, bg, t, sigma=1.5, levels=4):
    alpha = closed_form(fg, t)
    corrected, stats = harmonize(fg, bg, t)
    soft = cv.GaussianBlur(alpha, (0, 0), sigma)
    outputs = {}
    for name, image in [('', fg), ('_lab', corrected)]:
        outputs['feather'+name] = mix(image, bg, soft)
        outputs['pyramid'+name] = pyramid(image, bg, alpha, levels)
    return alpha, corrected, outputs, stats
