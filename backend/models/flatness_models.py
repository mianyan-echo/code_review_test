"""平坦度测试数据模型定义.

包含仪器配置、测试配置和测试结果的数据模型。
"""

from enum import Enum
from typing import Optional, List

from pydantic import BaseModel, Field


__all__ = [
    'InstrumentType',
    'TestStatus',
    'ChannelOption',
    'InstrumentConfig',
    'DUTConfig',
    'RSAConfig',
    'DGConfig',
    'TestConfig',
    'TestDataPoint',
    'TestProgress',
    'TestResult',
    'ConnectRequest',
    'ConnectResponse',
    'StartTestRequest',
    'StopTestResponse',
    'TestStatusResponse',
]


class InstrumentType(str, Enum):
    """仪器类型枚举."""

    DUT = 'DUT'  # 被测示波器
    RSA = 'RSA'  # 频谱分析仪
    DG = 'DG'  # 信号发生器


class TestStatus(str, Enum):
    """测试状态枚举."""

    # pytest 会把以 Test 开头的类当作测试类尝试收集；这里显式关闭测试收集
    __test__ = False

    IDLE = 'idle'  # 空闲
    RUNNING = 'running'  # 运行中
    PAUSED = 'paused'  # 暂停
    COMPLETED = 'completed'  # 已完成
    ERROR = 'error'  # 错误
    STOPPED = 'stopped'  # 已停止


class ChannelOption(str, Enum):
    """通道选项枚举."""

    CH1 = 'CH1'
    CH2 = 'CH2'
    CH3 = 'CH3'
    CH4 = 'CH4'


class InstrumentConfig(BaseModel):
    """仪器配置基类."""

    visa_address: str = Field(default='', description='VISA资源描述符')
    channel: ChannelOption = Field(default=ChannelOption.CH1, description='输入/输出通道')
    connected: bool = Field(default=False, description='连接状态')


class DUTConfig(InstrumentConfig):
    """被测示波器(DUT)配置."""

    bandwidth_limit: str = Field(default='20M', description='带宽限制')
    coupling: str = Field(default='DC', description='耦合方式')


class RSAConfig(InstrumentConfig):
    """频谱分析仪(RSA)配置."""

    reference_level: float = Field(default=0.0, description='参考电平 (dBm)')
    span: float = Field(default=1000.0, description='频率跨度 (Hz)')
    rbw: float = Field(default=1.0, description='分辨率带宽 (Hz)')


class DGConfig(InstrumentConfig):
    """信号发生器(DG)配置."""

    output_power: float = Field(default=0.0, description='输出功率 (dBm)')
    impedance: int = Field(default=50, description='输出阻抗 (Ω)')


class TestConfig(BaseModel):
    """测试配置."""

    start_frequency: float = Field(default=1e6, description='起始频率 (Hz)')
    stop_frequency: float = Field(default=200e6, description='终止频率 (Hz)')
    scan_points: int = Field(default=100, ge=2, le=1000, description='扫描点数')
    dut: DUTConfig = Field(default_factory=DUTConfig, description='DUT配置')
    rsa: RSAConfig = Field(default_factory=RSAConfig, description='RSA配置')
    dg: DGConfig = Field(default_factory=DGConfig, description='DG配置')


class TestDataPoint(BaseModel):
    """单个测试数据点."""

    frequency: float = Field(description='频率 (Hz)')
    dut_power: Optional[float] = Field(default=None, description='DUT测量功率 (dBm)')
    rsa_power: Optional[float] = Field(default=None, description='RSA测量功率 (dBm)')


class TestProgress(BaseModel):
    """测试进度."""

    status: TestStatus = Field(default=TestStatus.IDLE, description='测试状态')
    current_point: int = Field(default=0, description='当前测试点')
    total_points: int = Field(default=0, description='总测试点数')
    current_frequency: float = Field(default=0.0, description='当前频率 (Hz)')
    progress_percent: float = Field(default=0.0, ge=0, le=100, description='进度百分比')
    message: str = Field(default='', description='状态消息')


class TestResult(BaseModel):
    """测试结果."""

    data_points: List[TestDataPoint] = Field(default_factory=list, description='测试数据点列表')
    dut_max_power: Optional[float] = Field(default=None, description='DUT最大功率 (dBm)')
    dut_min_power: Optional[float] = Field(default=None, description='DUT最小功率 (dBm)')
    dut_flatness: Optional[float] = Field(default=None, description='DUT平坦度 (dB)')
    rsa_max_power: Optional[float] = Field(default=None, description='RSA最大功率 (dBm)')
    rsa_min_power: Optional[float] = Field(default=None, description='RSA最小功率 (dBm)')
    rsa_flatness: Optional[float] = Field(default=None, description='RSA平坦度 (dB)')


# API 请求/响应模型


class ConnectRequest(BaseModel):
    """连接仪器请求."""

    instrument_type: InstrumentType = Field(description='仪器类型')
    visa_address: str = Field(description='VISA资源描述符')
    channel: ChannelOption = Field(default=ChannelOption.CH1, description='通道')


class ConnectResponse(BaseModel):
    """连接仪器响应."""

    success: bool = Field(description='是否成功')
    instrument_type: InstrumentType = Field(description='仪器类型')
    message: str = Field(default='', description='消息')
    idn: str = Field(default='', description='仪器标识')


class StartTestRequest(BaseModel):
    """启动测试请求."""

    start_frequency: float = Field(description='起始频率 (Hz)')
    stop_frequency: float = Field(description='终止频率 (Hz)')
    scan_points: int = Field(ge=2, le=1000, description='扫描点数')


class StopTestResponse(BaseModel):
    """停止测试响应."""

    success: bool = Field(description='是否成功')
    message: str = Field(default='', description='消息')


class TestStatusResponse(BaseModel):
    """测试状态响应."""

    progress: TestProgress = Field(description='测试进度')
    result: TestResult = Field(description='测试结果')
