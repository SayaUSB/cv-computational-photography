import csv
import io
import unittest
from pathlib import Path
from tempfile import TemporaryDirectory
from unittest.mock import patch

import run_all


class TestSurvey(unittest.TestCase):
    def test_google_form_uses_one_shared_order(self):
        methods = ['feather', 'pyramid', 'feather_lab', 'pyramid_lab']
        cases = {case: dict.fromkeys(methods) for case in run_all.BACKGROUNDS}
        with TemporaryDirectory() as folder, patch.object(run_all, 'OUT', Path(folder)), patch.object(run_all, 'grid'):
            run_all.survey(cases)
            with (Path(folder) / 'votes.csv').open() as f:
                rows = list(csv.DictReader(f))
        self.assertEqual([int(r['feather']) for r in rows], [7, 7, 5, 7, 6])
        self.assertEqual([sum(int(r[m]) for r in rows) for m in methods], [32, 8, 0, 0])

    def test_negative_count_rejected(self):
        key = [dict(person=1, case='01', A='feather', B='pyramid', C='feather_lab', D='pyramid_lab')]
        with self.assertRaises(ValueError):
            run_all.form_votes(key, io.StringIO('case,A,B,C,D\n01,9,-1,0,0\n'))
