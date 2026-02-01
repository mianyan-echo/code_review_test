"""教学示例数据模型（Pydantic）.

用于向开发者展示 uvapi action 支持的多种参数类型与返回格式。
"""

from __future__ import annotations

from datetime import datetime
from typing import Any, Dict, List, Optional

from pydantic import BaseModel, Field


class DemoActionPayload(BaseModel):
    """action 示例入参（覆盖多类型）."""

    number: int = Field(default=1, description='整数示例')
    text: str = Field(default='hello', description='字符串示例')
    numbers: List[float] = Field(default_factory=lambda: [1.0, 2.0, 3.0], description='数组示例')
    mapping: Dict[str, Any] = Field(
        default_factory=lambda: {'a': 1, 'b': 2.5, 'c': 'x'},
        description='字典示例（Any）',
    )
    when: datetime = Field(default_factory=datetime.now, description='时间示例（ISO字符串或时间戳）')
    payload_bytes: Optional[bytes] = Field(
        default=None,
        description='二进制示例：MessagePack bin（前端建议传 Uint32Array/Uint8Array，后端收到 bytes）',
    )


class DemoActionResult(BaseModel):
    """action 示例返回（回显+摘要）."""

    echo: DemoActionPayload
    payload_bytes_len: int = 0
    payload_preview_hex: str = ''
    note: str = ''


class DemoScpiQueryRequest(BaseModel):
    """pyvisa_uv 最简 SCPI 查询入参."""

    visa_address: str
    command: str = '*IDN?'
    timeout_ms: int = 5000


class DemoScpiQueryResult(BaseModel):
    """pyvisa_uv 最简 SCPI 查询结果."""

    ok: bool
    visa_address: str
    command: str
    result: str = ''
    error: str = ''
