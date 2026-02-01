"""测试执行器.

提供平坦度测试的流程控制和数据采集功能。
"""

import threading
import time
from typing import Optional, List, Callable
import numpy as np

from uvapi import UV_LOGGER

from ...models import (
    DGConfig,
    DUTConfig,
    RSAConfig,
    TestDataPoint,
    TestProgress,
    TestResult,
    TestStatus,
)
from .instrument_driver import DUTDriver, RSADriver, DGDriver


class FlatnessTestExecutor:
    """平坦度测试执行器."""

    def __init__(self) -> None:
        """初始化测试执行器."""
        self._dut_driver: Optional[DUTDriver] = None
        self._rsa_driver: Optional[RSADriver] = None
        self._dg_driver: Optional[DGDriver] = None

        self._test_thread: Optional[threading.Thread] = None
        self._stop_event = threading.Event()

        self._progress = TestProgress()
        self._result = TestResult()

        self._on_progress_update: Optional[Callable[[TestProgress], None]] = None
        self._on_data_update: Optional[Callable[[TestDataPoint], None]] = None

    @property
    def progress(self) -> TestProgress:
        """获取进度."""
        return self._progress

    @property
    def result(self) -> TestResult:
        """获取结果."""
        return self._result

    @property
    def is_running(self) -> bool:
        """获取是否正在运行."""
        return self._progress.status == TestStatus.RUNNING

    def set_progress_callback(self, callback: Callable[[TestProgress], None]) -> None:
        """设置进度更新回调."""
        self._on_progress_update = callback

    def set_data_callback(self, callback: Callable[[TestDataPoint], None]) -> None:
        """设置数据更新回调."""
        self._on_data_update = callback

    def connect_dut(self, config: DUTConfig) -> tuple[bool, str]:
        """连接 DUT 示波器."""
        self._dut_driver = DUTDriver(config.visa_address, config.channel.value)
        success, msg = self._dut_driver.connect()
        if success:
            self._dut_driver.initialize()
        return success, msg

    def connect_rsa(self, config: RSAConfig) -> tuple[bool, str]:
        """连接 RSA 频谱仪."""
        self._rsa_driver = RSADriver(config.visa_address, config.channel.value)
        success, msg = self._rsa_driver.connect()
        if success:
            self._rsa_driver.initialize()
        return success, msg

    def connect_dg(self, config: DGConfig) -> tuple[bool, str]:
        """连接 DG 信号源."""
        self._dg_driver = DGDriver(config.visa_address, config.channel.value)
        success, msg = self._dg_driver.connect()
        if success:
            self._dg_driver.initialize()
        return success, msg

    def disconnect_all(self) -> None:
        """断开所有仪器."""
        if self._dut_driver:
            self._dut_driver.disconnect()
            self._dut_driver = None
        if self._rsa_driver:
            self._rsa_driver.disconnect()
            self._rsa_driver = None
        if self._dg_driver:
            self._dg_driver.disconnect()
            self._dg_driver = None

    def start_test(self, start_freq: float, stop_freq: float, scan_points: int) -> bool:
        """启动测试."""
        if self.is_running:
            UV_LOGGER.debug('测试已在运行中')
            return False

        # 检查仪器连接状态
        if not self._check_instruments_connected():
            return False

        # 重置状态
        self._stop_event.clear()
        self._result = TestResult()
        self._progress = TestProgress(
            status=TestStatus.RUNNING,
            total_points=scan_points,
            current_point=0,
            progress_percent=0.0,
            message='测试启动中...',
        )

        # 生成频率点
        frequencies = np.linspace(start_freq, stop_freq, scan_points)

        # 启动测试线程
        self._test_thread = threading.Thread(target=self._test_loop, args=(frequencies,), daemon=True)
        self._test_thread.start()

        return True

    def stop_test(self) -> bool:
        """停止测试."""
        if not self.is_running:
            return False

        self._stop_event.set()
        self._progress.status = TestStatus.STOPPED
        self._progress.message = '测试已停止'
        self._notify_progress()

        # 关闭信号源输出
        if self._dg_driver and self._dg_driver.is_connected:
            self._dg_driver.set_output(False)

        return True

    def _check_instruments_connected(self) -> bool:
        """检查所有仪器是否已连接."""
        if not self._dut_driver or not self._dut_driver.is_connected:
            self._progress.status = TestStatus.ERROR
            self._progress.message = 'DUT 未连接'
            self._notify_progress()
            return False
        if not self._rsa_driver or not self._rsa_driver.is_connected:
            self._progress.status = TestStatus.ERROR
            self._progress.message = 'RSA 未连接'
            self._notify_progress()
            return False
        if not self._dg_driver or not self._dg_driver.is_connected:
            self._progress.status = TestStatus.ERROR
            self._progress.message = 'DG 未连接'
            self._notify_progress()
            return False
        return True

    def _test_loop(self, frequencies: np.ndarray) -> None:
        """测试主循环."""
        UV_LOGGER.debug(f'开始平坦度测试, 共 {len(frequencies)} 个频率点')

        data_points: List[TestDataPoint] = []
        dut_powers: List[float] = []
        rsa_powers: List[float] = []

        try:
            for idx, freq in enumerate(frequencies):
                if self._stop_event.is_set():
                    break

                # 更新进度
                self._progress.current_point = idx + 1
                self._progress.current_frequency = float(freq)
                self._progress.progress_percent = (idx + 1) / len(frequencies) * 100
                self._progress.message = f'测试频率: {freq / 1e6:.2f} MHz'
                self._notify_progress()

                # 1. 配置信号源输出
                power_dbm = 0.5  # 功率，Vpp
                if not self._dg_driver.configure_output(freq, power_dbm=power_dbm):
                    UV_LOGGER.debug(f'配置信号源失败: {freq} Hz')
                    continue
                time.sleep(0.2)

                # 2. 配置 RSA
                span = 2000.0
                rbw = 40.0
                ref_level = 0.0  # 参考电平
                if not self._rsa_driver.configure(freq, span=span, rbw=rbw, ref_level=ref_level):
                    # if not self._rsa_driver.configure(freq, span=1000.0, rbw=1.0, ref_level=-60.0):
                    UV_LOGGER.debug(f'配置频谱仪失败: {freq} Hz')
                    continue

                # 3. 配置 DUT 并读取波形
                self._dut_driver.configure_for_frequency(freq)
                time.sleep(0.3)
                waveform = self._dut_driver.read_waveform()
                dut_power = self._dut_driver.calculate_power(waveform)

                # 4. 读取 RSA 峰值功率
                rsa_power = self._rsa_driver.read_peak_power()

                # 记录数据点
                data_point = TestDataPoint(frequency=float(freq), dut_power=dut_power, rsa_power=rsa_power)
                data_points.append(data_point)

                if dut_power is not None:
                    dut_powers.append(dut_power)
                if rsa_power is not None:
                    rsa_powers.append(rsa_power)

                # 通知数据更新
                self._notify_data(data_point)

                UV_LOGGER.debug(f'频率: {freq / 1e6:.2f} MHz, DUT: {dut_power} dBm, RSA: {rsa_power} dBm')

            # 计算结果统计
            self._result.data_points = data_points
            if dut_powers:
                self._result.dut_max_power = max(dut_powers)
                self._result.dut_min_power = min(dut_powers)
                self._result.dut_flatness = self._result.dut_max_power - self._result.dut_min_power
            if rsa_powers:
                self._result.rsa_max_power = max(rsa_powers)
                self._result.rsa_min_power = min(rsa_powers)
                self._result.rsa_flatness = self._result.rsa_max_power - self._result.rsa_min_power

            # 更新完成状态
            if not self._stop_event.is_set():
                self._progress.status = TestStatus.COMPLETED
                self._progress.message = '测试完成'
                self._progress.progress_percent = 100.0
            else:
                self._progress.status = TestStatus.STOPPED
                self._progress.message = '测试已停止'

        except Exception as e:
            UV_LOGGER.exception(f'测试过程中发生错误: {e}')
            self._progress.status = TestStatus.ERROR
            self._progress.message = f'测试错误: {str(e)}'
        finally:
            # 关闭信号源输出
            if self._dg_driver and self._dg_driver.is_connected:
                self._dg_driver.set_output(False)

            self._notify_progress()
            UV_LOGGER.debug(f'测试结束, 状态: {self._progress.status.value}')

    def _notify_progress(self) -> None:
        """通知进度更新."""
        if self._on_progress_update:
            try:
                self._on_progress_update(self._progress)
            except Exception as e:
                UV_LOGGER.debug(f'进度回调失败: {e}')

    def _notify_data(self, data_point: TestDataPoint) -> None:
        """通知数据更新."""
        if self._on_data_update:
            try:
                self._on_data_update(data_point)
            except Exception as e:
                UV_LOGGER.debug(f'数据回调失败: {e}')


# 全局测试执行器实例
_executor: Optional[FlatnessTestExecutor] = None


def get_executor() -> FlatnessTestExecutor:
    """获取测试执行器单例."""
    global _executor
    if _executor is None:
        _executor = FlatnessTestExecutor()
    return _executor
