from __future__ import annotations

import json

from backend.models.flatness_db_models import FlatnessRun

def test_flatness_run_encode_points():
    points = [{'frequency': 1.0, 'dut_power': -10.0, 'rsa_power': -11.0}]
    s = FlatnessRun.encode_points(points)
    assert isinstance(s, str)
    assert json.loads(s) == points

