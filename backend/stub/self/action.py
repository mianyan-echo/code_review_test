from .action import *
# Python Action Stub
#
# Generated at: 2026-01-09 00:25:02
# SDK Version: 0.12.0
# App Name: code_review
# App Version: 0.1.0
# Author: RIGOL Technology
#
# This file is auto-generated. Do not edit manually.

from typing import Any, List, Dict, Optional, Union, Tuple
from pydantic import BaseModel
from uvapi import BaseActionProxy
from uvapi.modules import ActionInfo, AppConfig, AppRuntimeConfig


class DemoActionPayload(BaseModel):
    """action 示例入参（覆盖多类型）."""

    number: "int" = 1
    text: "str" = 'hello'
    numbers: "List[float]" = [1.0, 2.0, 3.0]
    mapping: "Dict[str, Any]" = {'a': 1, 'b': 2.5, 'c': 'x'}
    when: "datetime"
    payload_bytes: "Optional[Any]"


class DemoActionResult(BaseModel):
    """action 示例返回（回显+摘要）."""

    echo: "DemoActionPayload"
    payload_bytes_len: "int" = 0
    payload_preview_hex: "str" = ''
    note: "str" = ''


class ConnectResponse(BaseModel):
    """连接仪器响应."""

    success: "bool"
    instrument_type: "Any"
    message: "str" = ''
    idn: "str" = ''


class StopTestResponse(BaseModel):
    """停止测试响应."""

    success: "bool"
    message: "str" = ''


class DemoScpiQueryRequest(BaseModel):
    """pyvisa_uv 最简 SCPI 查询入参."""

    visa_address: "str"
    command: "str" = '*IDN?'
    timeout_ms: "int" = 5000


class StartTestRequest(BaseModel):
    """启动测试请求."""

    start_frequency: "float"
    stop_frequency: "float"
    scan_points: "int"


class TestDataPoint(BaseModel):
    """单个测试数据点."""

    frequency: "float"
    dut_power: "Optional[float]"
    rsa_power: "Optional[float]"


class TestResult(BaseModel):
    """测试结果."""

    data_points: "List[TestDataPoint]"
    dut_max_power: "Optional[float]"
    dut_min_power: "Optional[float]"
    dut_flatness: "Optional[float]"
    rsa_max_power: "Optional[float]"
    rsa_min_power: "Optional[float]"
    rsa_flatness: "Optional[float]"


class ConnectRequest(BaseModel):
    """连接仪器请求."""

    instrument_type: "Any"
    visa_address: "str"
    channel: "Any"


class FlatnessRunRead(BaseModel):
    """读取 FlatnessRun 的响应模型."""

    id: "int"
    created_at: "datetime"
    start_frequency: "float"
    stop_frequency: "float"
    scan_points: "int"
    dut_visa_address: "str"
    rsa_visa_address: "str"
    dg_visa_address: "str"
    dut_flatness: "Optional[float]"
    rsa_flatness: "Optional[float]"
    points_json: "str"
    note: "str"


class TestProgress(BaseModel):
    """测试进度."""

    status: "Any"
    current_point: "int" = 0
    total_points: "int" = 0
    current_frequency: "float" = 0.0
    progress_percent: "float" = 0.0
    message: "str" = ''


class TestStatusResponse(BaseModel):
    """测试状态响应."""

    progress: "TestProgress"
    result: "TestResult"


class DemoScpiQueryResult(BaseModel):
    """pyvisa_uv 最简 SCPI 查询结果."""

    ok: "bool"
    visa_address: "str"
    command: "str"
    result: "str" = ''
    error: "str" = ''


class ActionProxy(BaseActionProxy):
    """Action Proxy for RPC-like calls"""

    def __init__(self, target_id: str = '67f1967728e748d790ddd5465326bcf3', service=None):
        super().__init__(target_id, service)
        # 设置每个 action 的返回类型映射
        self._action_return_types = {
            'get_app_config': AppConfig,
            'demo_action_echo': DemoActionResult,
            'demo_notice_ack': Dict[str, Any],
            'demo_scpi_query': DemoScpiQueryResult,
            'list_visa_resources': List[str],
            'connect_instrument': ConnectResponse,
            'disconnect_instrument': ConnectResponse,
            'disconnect_all_instruments': StopTestResponse,
            'start_flatness_test': StopTestResponse,
            'stop_flatness_test': StopTestResponse,
            'get_test_status': TestStatusResponse,
            'get_test_result': TestResult,
            'clear_test_data': StopTestResponse,
            'list_flatness_runs': List[FlatnessRunRead],
            'get_flatness_run': FlatnessRunRead,
        }

    def get_app_config(self) -> "AppConfig":
        """get app info"""
        return self('get_app_config')

    def get_all_action_details(self) -> "Dict[str, ActionInfo]":
        """get app action details"""
        return self('get_all_action_details')

    def get_all_attribute_groups(self) -> "List[str]":
        """get all attribute groups"""
        return self('get_all_attribute_groups')

    def trig_attributes_snapshot(self, group_name: "str") -> "bool":
        """trigger once attributes snapshot push for a group"""
        return self('trig_attributes_snapshot', group_name=group_name)

    def get_attribute(self, attribute_path: "str") -> "Any":
        """get attribute value by path"""
        return self('get_attribute', attribute_path=attribute_path)

    def set_attribute(self, attribute_path: "str", value: "Any") -> "bool":
        """set attribute value by path"""
        return self('set_attribute', attribute_path=attribute_path, value=value)

    def demo_action_echo(self, payload: "DemoActionPayload") -> "DemoActionResult":
        """[Demo] action 多类型参数回显/校验示例"""
        return self('demo_action_echo', payload=payload)

    def demo_task_start(self, total_steps: "int", interval_s: "float") -> "bool":
        """[Demo] attributes 启动模拟任务（状态/进度推送）"""
        return self('demo_task_start', total_steps=total_steps, interval_s=interval_s)

    def demo_task_stop(self) -> "bool":
        """[Demo] attributes 停止模拟任务"""
        return self('demo_task_stop')

    def demo_task_reset(self) -> "bool":
        """[Demo] attributes 重置模拟任务状态"""
        return self('demo_task_reset')

    def demo_notice_send(self, title: "str", content: "str") -> "bool":
        """[Demo] notice 发送一条带按钮的通知"""
        return self('demo_notice_send', title=title, content=content)

    def demo_notice_ack(self, action: "str") -> "Dict[str, Any]":
        """[Demo] notice 按钮回调处理"""
        return self('demo_notice_ack', action=action)

    def demo_logging_emit(self, lines: "int") -> "bool":
        """[Demo] logging 输出一串 info/error 日志"""
        return self('demo_logging_emit', lines=lines)

    def demo_scpi_query(self, request: "DemoScpiQueryRequest") -> "DemoScpiQueryResult":
        """[Demo] pyvisa_uv SCPI 查询（query）"""
        return self('demo_scpi_query', request=request, _timeout=20)

    def demo_scpi_write(self, visa_address: "str", command: "str", timeout_ms: "int") -> "bool":
        """[Demo] pyvisa_uv SCPI 写入（write）"""
        return self('demo_scpi_write', visa_address=visa_address, command=command, timeout_ms=timeout_ms, _timeout=20)

    def list_visa_resources(self) -> "List[str]":
        """获取可用的VISA资源列表"""
        return self('list_visa_resources', _timeout=20)

    def connect_instrument(self, request: "ConnectRequest") -> "ConnectResponse":
        """连接仪器"""
        return self('connect_instrument', request=request, _timeout=30)

    def disconnect_instrument(self, instrument_type: "Any") -> "ConnectResponse":
        """断开仪器连接"""
        return self('disconnect_instrument', instrument_type=instrument_type)

    def disconnect_all_instruments(self) -> "StopTestResponse":
        """断开所有仪器"""
        return self('disconnect_all_instruments')

    def start_flatness_test(self, request: "StartTestRequest") -> "StopTestResponse":
        """启动平坦度测试"""
        return self('start_flatness_test', request=request)

    def stop_flatness_test(self) -> "StopTestResponse":
        """停止平坦度测试"""
        return self('stop_flatness_test')

    def get_test_status(self) -> "TestStatusResponse":
        """获取测试状态"""
        return self('get_test_status')

    def get_test_result(self) -> "TestResult":
        """获取测试结果"""
        return self('get_test_result')

    def clear_test_data(self) -> "StopTestResponse":
        """清空测试数据"""
        return self('clear_test_data')

    def save_flatness_run(self, note: "str") -> "int":
        """[Flatness] 保存当前测试结果到数据库"""
        return self('save_flatness_run', note=note)

    def list_flatness_runs(self, limit: "int") -> "List[FlatnessRunRead]":
        """[Flatness] 查询历史测试记录（最近 N 条）"""
        return self('list_flatness_runs', limit=limit)

    def get_flatness_run(self, run_id: "int") -> "FlatnessRunRead":
        """[Flatness] 获取一条历史记录详情（含 points_json）"""
        return self('get_flatness_run', run_id=run_id)
