"""平坦度测试属性组定义.

定义实时推送到前端的属性组。
"""
from __future__ import annotations

from pydantic import Field
from uvapi import BaseAttrGroup, TrackedList, UV_APP


@UV_APP.register_attributes()
class FlatnessTestAttributes(BaseAttrGroup):
    """平坦度测试属性组.

    用于实时推送测试状态、进度和数据到前端。
    """

    # ===== 仪器连接状态 =====
    dut_connected: bool = False
    dut_visa_address: str = ''
    rsa_connected: bool = False
    rsa_visa_address: str = ''
    dg_connected: bool = False
    dg_visa_address: str = ''

    # ===== 测试状态 =====
    test_status: str = 'idle'  # idle, running, completed, error, stopped
    current_point: int = 0
    total_points: int = 0
    current_frequency: float = 0.0  # Hz
    progress_percent: float = 0.0
    status_message: str = ''

    # ===== 测试数据 (实时更新) =====
    frequencies: TrackedList = Field(default_factory=lambda: TrackedList([]))  # MHz
    dut_powers: TrackedList = Field(default_factory=lambda: TrackedList([]))  # dBm
    rsa_powers: TrackedList = Field(default_factory=lambda: TrackedList([]))  # dBm

    # ===== 测试结果统计 =====
    dut_flatness: float = 0.0  # dB
    rsa_flatness: float = 0.0  # dB


@UV_APP.register_attributes()
class DemoTaskAttributes(BaseAttrGroup):
    """模拟任务属性组（状态、进度、步骤）."""

    status: str = 'idle'  # idle, running, stopped, completed, error
    progress_percent: float = 0.0
    current_step: int = 0
    total_steps: int = 0
    message: str = ''
    steps: TrackedList = Field(default_factory=lambda: TrackedList([]))
