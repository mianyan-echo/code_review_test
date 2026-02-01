from __future__ import annotations

import types

from backend.apis.flatness.test_executor import FlatnessTestExecutor
from backend.models.flatness_models import TestStatus


class _FakeDG:
    is_connected = True

    def configure_output(self, frequency, power_dbm):
        return True

    def set_output(self, on: bool):
        return True


class _FakeRSA:
    is_connected = True

    def configure(self, center_freq, span=1000.0, rbw=1.0, ref_level=0.0):
        return True

    def read_peak_power(self):
        return -20.0


class _FakeDUT:
    is_connected = True

    def configure_for_frequency(self, frequency):
        return True

    def read_waveform(self):
        # 固定波形：Vrms=1V（近似），测试 calculate_power 走通
        return [1.0, -1.0] * 50

    def calculate_power(self, waveform, impedance=50.0):
        return -10.0


def test_executor_check_instruments_connected_fail():
    ex = FlatnessTestExecutor()
    ex._dut_driver = None
    ex._rsa_driver = None
    ex._dg_driver = None
    ok = ex._check_instruments_connected()
    assert ok is False
    assert ex.progress.status in (TestStatus.ERROR, TestStatus.IDLE)


def test_executor_test_loop_produces_result(monkeypatch):
    # 避免真实 sleep
    monkeypatch.setattr('backend.apis.flatness.test_executor.time.sleep', lambda *_args, **_kw: None)

    ex = FlatnessTestExecutor()
    ex._dut_driver = _FakeDUT()
    ex._rsa_driver = _FakeRSA()
    ex._dg_driver = _FakeDG()

    # 直接调用内部循环（绕开线程）
    import numpy as np

    freqs = np.array([1e6, 2e6, 3e6], dtype=float)
    ex._test_loop(freqs)

    assert ex.result.data_points is not None
    assert len(ex.result.data_points) >= 1
    assert ex.result.dut_flatness is not None
    assert ex.progress.status in (TestStatus.COMPLETED, TestStatus.STOPPED, TestStatus.ERROR)
