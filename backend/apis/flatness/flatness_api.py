"""平坦度测试 API（组合示例）.

提供仪器连接、测试控制、结果落库等 Action。
"""

from __future__ import annotations

import json
from typing import List, Optional

import pyvisa
from sqlmodel import Session, select

from uvapi import UV_APP, UV_LOGGER

from ...db import ensure_db
from ...models import (
    ChannelOption,
    ConnectRequest,
    ConnectResponse,
    DGConfig,
    DUTConfig,
    InstrumentType,
    RSAConfig,
    StartTestRequest,
    StopTestResponse,
    TestDataPoint,
    TestProgress,
    TestResult,
    TestStatus,
    TestStatusResponse,
)
from ...models.attributes import FlatnessTestAttributes
from ...models.flatness_db_models import FlatnessRun, FlatnessRunRead
from .test_executor import get_executor


app = UV_APP

# 记录最近一次 start_flatness_test 的参数，便于保存到数据库（教学示例用）
_last_start_frequency: Optional[float] = None
_last_stop_frequency: Optional[float] = None
_last_scan_points: Optional[int] = None


# ============ 仪器管理 API ============


@app.action(description='获取可用的VISA资源列表', timeout=20)
def list_visa_resources() -> List[str]:
    """获取可用的VISA资源列表."""
    try:
        rm = pyvisa.ResourceManager('@uv')
        resources = list(rm.list_resources())
        UV_LOGGER.debug(f'找到 {len(resources)} 个VISA资源')
        return resources
    except Exception as e:
        UV_LOGGER.debug(f'获取VISA资源列表失败: {e}')
        return []


@app.action(description='连接仪器', timeout=30)
def connect_instrument(request: ConnectRequest) -> ConnectResponse:
    """连接指定的仪器."""
    executor = get_executor()
    instrument_type = request.instrument_type
    visa_address = request.visa_address
    channel = request.channel

    UV_LOGGER.debug(f'连接仪器: {instrument_type.value}, 地址: {visa_address}, 通道: {channel.value}')

    success = False
    message = ''
    idn = ''

    try:
        if instrument_type == InstrumentType.DUT:
            config = DUTConfig(visa_address=visa_address, channel=channel, connected=False)
            success, message = executor.connect_dut(config)
            if success:
                idn = message
                message = 'DUT 连接成功'
                # 更新属性
                attrs = FlatnessTestAttributes()
                attrs.dut_connected = True
                attrs.dut_visa_address = visa_address

        elif instrument_type == InstrumentType.RSA:
            config = RSAConfig(visa_address=visa_address, channel=channel, connected=False)
            success, message = executor.connect_rsa(config)
            if success:
                idn = message
                message = 'RSA 连接成功'
                attrs = FlatnessTestAttributes()
                attrs.rsa_connected = True
                attrs.rsa_visa_address = visa_address

        elif instrument_type == InstrumentType.DG:
            config = DGConfig(visa_address=visa_address, channel=channel, connected=False)
            success, message = executor.connect_dg(config)
            if success:
                idn = message
                message = 'DG 连接成功'
                attrs = FlatnessTestAttributes()
                attrs.dg_connected = True
                attrs.dg_visa_address = visa_address

    except Exception as e:
        UV_LOGGER.exception(f'连接仪器失败: {e}')
        message = str(e)

    return ConnectResponse(success=success, instrument_type=instrument_type, message=message, idn=idn)


@app.action(description='断开仪器连接')
def disconnect_instrument(instrument_type: InstrumentType) -> ConnectResponse:
    """断开指定仪器的连接."""
    executor = get_executor()
    attrs = FlatnessTestAttributes()

    try:
        if instrument_type == InstrumentType.DUT:
            if executor._dut_driver:
                executor._dut_driver.disconnect()
                executor._dut_driver = None
            attrs.dut_connected = False
            attrs.dut_visa_address = ''

        elif instrument_type == InstrumentType.RSA:
            if executor._rsa_driver:
                executor._rsa_driver.disconnect()
                executor._rsa_driver = None
            attrs.rsa_connected = False
            attrs.rsa_visa_address = ''

        elif instrument_type == InstrumentType.DG:
            if executor._dg_driver:
                executor._dg_driver.disconnect()
                executor._dg_driver = None
            attrs.dg_connected = False
            attrs.dg_visa_address = ''

        return ConnectResponse(
            success=True, instrument_type=instrument_type, message=f'{instrument_type.value} 已断开'
        )
    except Exception as e:
        UV_LOGGER.exception(f'断开仪器失败: {e}')
        return ConnectResponse(success=False, instrument_type=instrument_type, message=str(e))


@app.action(description='断开所有仪器')
def disconnect_all_instruments() -> StopTestResponse:
    """断开所有仪器连接."""
    executor = get_executor()
    executor.disconnect_all()

    attrs = FlatnessTestAttributes()
    attrs.dut_connected = False
    attrs.dut_visa_address = ''
    attrs.rsa_connected = False
    attrs.rsa_visa_address = ''
    attrs.dg_connected = False
    attrs.dg_visa_address = ''

    return StopTestResponse(success=True, message='所有仪器已断开')


# ============ 测试控制 API ============


@app.action(description='启动平坦度测试')
def start_flatness_test(request: StartTestRequest) -> StopTestResponse:
    """启动平坦度测试."""
    executor = get_executor()
    global _last_start_frequency, _last_stop_frequency, _last_scan_points
    _last_start_frequency = request.start_frequency
    _last_stop_frequency = request.stop_frequency
    _last_scan_points = request.scan_points

    # 设置回调函数
    def on_progress(progress: TestProgress) -> None:
        attrs = FlatnessTestAttributes()
        attrs.test_status = progress.status.value
        attrs.current_point = progress.current_point
        attrs.total_points = progress.total_points
        attrs.current_frequency = progress.current_frequency
        attrs.progress_percent = progress.progress_percent
        attrs.status_message = progress.message

    def on_data(data_point: TestDataPoint) -> None:
        attrs = FlatnessTestAttributes()
        # 追加数据点到列表
        current_freqs = list(attrs.frequencies)
        current_dut = list(attrs.dut_powers)
        current_rsa = list(attrs.rsa_powers)

        current_freqs.append(data_point.frequency / 1e6)  # 转换为 MHz
        if data_point.dut_power is not None:
            current_dut.append(data_point.dut_power)
        if data_point.rsa_power is not None:
            current_rsa.append(data_point.rsa_power)

        attrs.frequencies = current_freqs
        attrs.dut_powers = current_dut
        attrs.rsa_powers = current_rsa

    executor.set_progress_callback(on_progress)
    executor.set_data_callback(on_data)

    # 清空之前的数据
    attrs = FlatnessTestAttributes()
    attrs.frequencies = []
    attrs.dut_powers = []
    attrs.rsa_powers = []

    # 启动测试
    success = executor.start_test(
        start_freq=request.start_frequency,
        stop_freq=request.stop_frequency,
        scan_points=request.scan_points,
    )

    if success:
        return StopTestResponse(success=True, message='测试已启动')
    else:
        return StopTestResponse(success=False, message='测试启动失败，请检查仪器连接')


@app.action(description='停止平坦度测试')
def stop_flatness_test() -> StopTestResponse:
    """停止平坦度测试."""
    executor = get_executor()
    success = executor.stop_test()

    if success:
        return StopTestResponse(success=True, message='测试已停止')
    else:
        return StopTestResponse(success=False, message='没有正在运行的测试')


@app.action(description='获取测试状态')
def get_test_status() -> TestStatusResponse:
    """获取当前测试状态."""
    executor = get_executor()
    return TestStatusResponse(progress=executor.progress, result=executor.result)


@app.action(description='获取测试结果')
def get_test_result() -> TestResult:
    """获取测试结果."""
    executor = get_executor()
    return executor.result


@app.action(description='清空测试数据')
def clear_test_data() -> StopTestResponse:
    """清空测试数据."""
    attrs = FlatnessTestAttributes()
    attrs.frequencies = []
    attrs.dut_powers = []
    attrs.rsa_powers = []
    attrs.test_status = TestStatus.IDLE.value
    attrs.current_point = 0
    attrs.total_points = 0
    attrs.progress_percent = 0.0
    attrs.status_message = ''

    return StopTestResponse(success=True, message='测试数据已清空')


# ============ Database（综合示例） ============


@app.action(description='[Flatness] 保存当前测试结果到数据库')
def save_flatness_run(note: str = '') -> int:
    """把当前 executor.result 落库（教学示例：一键保存 + 历史查询）。"""
    ensure_db()

    executor = get_executor()
    attrs = FlatnessTestAttributes()

    points = []
    for p in executor.result.data_points or []:
        try:
            # p 是 Pydantic 模型
            points.append(p.model_dump(mode='json'))
        except Exception:
            points.append({'frequency': getattr(p, 'frequency', 0), 'dut_power': None, 'rsa_power': None})

    run = FlatnessRun(
        start_frequency=_last_start_frequency or 0.0,
        stop_frequency=_last_stop_frequency or 0.0,
        scan_points=_last_scan_points or len(points),
        dut_visa_address=attrs.dut_visa_address,
        rsa_visa_address=attrs.rsa_visa_address,
        dg_visa_address=attrs.dg_visa_address,
        dut_flatness=executor.result.dut_flatness,
        rsa_flatness=executor.result.rsa_flatness,
        points_json=json.dumps(points, ensure_ascii=False),
        note=note,
    )

    if not app.db_engine:
        raise RuntimeError('db_engine not initialized')

    with Session(app.db_engine) as session:
        session.add(run)
        session.commit()
        session.refresh(run)
        return int(run.id or 0)


@app.action(description='[Flatness] 查询历史测试记录（最近 N 条）')
def list_flatness_runs(limit: int = 50) -> List[FlatnessRunRead]:
    """查询历史记录摘要（不做复杂分页，教学示例用）。"""
    ensure_db()
    if not app.db_engine:
        return []

    n = max(1, min(int(limit), 200))
    with Session(app.db_engine) as session:
        runs = session.exec(select(FlatnessRun).order_by(FlatnessRun.id.desc()).limit(n)).all()
        return [
            FlatnessRunRead.model_validate(r, from_attributes=True)  # type: ignore[arg-type]
            for r in runs
        ]


@app.action(description='[Flatness] 获取一条历史记录详情（含 points_json）')
def get_flatness_run(run_id: int) -> FlatnessRunRead:
    ensure_db()
    if not app.db_engine:
        raise RuntimeError('db_engine not initialized')

    with Session(app.db_engine) as session:
        run = session.get(FlatnessRun, run_id)
        if not run:
            raise ValueError('记录不存在')
        return FlatnessRunRead.model_validate(run, from_attributes=True)  # type: ignore[arg-type]
