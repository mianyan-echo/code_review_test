"""平坦度综合示例的数据库模型（SQLModel）."""

from __future__ import annotations

import json
from datetime import datetime
from typing import Optional

from pydantic import BaseModel
from sqlmodel import Field, SQLModel


class FlatnessRun(SQLModel, table=True):
    """一次平坦度测试运行的摘要记录."""

    id: Optional[int] = Field(default=None, primary_key=True)
    created_at: datetime = Field(default_factory=datetime.now, description='创建时间')

    # 测试参数（来自 start_flatness_test）
    start_frequency: float = Field(default=0.0, description='起始频率 (Hz)')
    stop_frequency: float = Field(default=0.0, description='终止频率 (Hz)')
    scan_points: int = Field(default=0, description='扫描点数')

    # 运行环境（来自 attributes）
    dut_visa_address: str = Field(default='', description='DUT VISA 地址')
    rsa_visa_address: str = Field(default='', description='RSA VISA 地址')
    dg_visa_address: str = Field(default='', description='DG VISA 地址')

    # 结果统计
    dut_flatness: Optional[float] = Field(default=None, description='DUT 平坦度 (dB)')
    rsa_flatness: Optional[float] = Field(default=None, description='RSA 平坦度 (dB)')

    # 为简化教学示例，曲线点以 JSON 字符串存储
    points_json: str = Field(default='[]', description='测试数据点 JSON')
    note: str = Field(default='', description='备注')

    @staticmethod
    def encode_points(points: list[dict]) -> str:
        return json.dumps(points, ensure_ascii=False)


class FlatnessRunRead(BaseModel):
    """读取 FlatnessRun 的响应模型."""

    id: int
    created_at: datetime
    start_frequency: float
    stop_frequency: float
    scan_points: int
    dut_visa_address: str
    rsa_visa_address: str
    dg_visa_address: str
    dut_flatness: Optional[float]
    rsa_flatness: Optional[float]
    points_json: str
    note: str
