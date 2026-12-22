import unittest

import numpy as np
from matting import closed_form, harmonize, pyramid, trimap


class TestMatting(unittest.TestCase):
    def setUp(self):
        self.f = np.random.default_rng(1).random((81, 103, 3), dtype='float32')
        mask = np.zeros(self.f.shape[:2], 'uint8')
        mask[:, 50:] = 255
        self.mask = mask
        self.t = trimap(mask)

    def test_odd_sizes(self):
        for n in range(1, 5):
            for opacity in (0, 1):
                result = pyramid(self.f, 1-self.f, np.full_like(self.t, opacity, dtype='float32'), n)
                np.testing.assert_allclose(result, self.f if opacity else 1-self.f, atol=1e-6)

    def test_step_edge(self):
        f = np.repeat(self.mask[..., None], 3, axis=2) / 255
        np.testing.assert_allclose(closed_form(f, self.t), f[..., 0], atol=1e-4)

    def test_no_color_variation(self):
        out, _ = harmonize(np.zeros_like(self.f), self.f, self.t)
        self.assertTrue(np.isfinite(out).all())

    def test_uniform_backdrop_keeps_foreground(self):
        bg = self.f.copy()
        bg[self.t == 0] = 0.6
        out, stats = harmonize(self.f, bg, self.t)
        np.testing.assert_array_equal(out, self.f)
        for key, value in stats.items():
            if key.startswith('before_'):
                self.assertEqual(value, stats[key.replace('before_', 'after_')])

    def test_bad_mask(self):
        with self.assertRaises(ValueError):
            trimap(np.zeros_like(self.mask))

    def test_manual(self):
        np.testing.assert_array_equal(trimap(self.t), self.t)
