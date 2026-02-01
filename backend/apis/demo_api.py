"""教学示例 API（基础示例）.

覆盖 uvapi 的核心能力演示：
- action：多类型参数与返回
- attributes：状态/进度推送
- notice：推送平台通知（带按钮回调到 action）
- logging：向平台打印日志
- pyvisa_uv：最简 SCPI 执行器（ResourceManager('@uv')）
"""

from __future__ import annotations

import hashlib
import threading
import time
from typing import Any, Dict, Optional

import pyvisa

from uvapi import (
    UV_APP,
    UV_LOGGER,
    UV_NOTICE,
    UVNoticeButtonController,
    UVNoticeCallback,
    UVNoticePrimaryButtonController,
)

from ..models import DemoTaskAttributes
from ..models.demo_models import (
    DemoActionPayload,
    DemoActionResult,
    DemoScpiQueryRequest,
    DemoScpiQueryResult,
)


app = UV_APP

# =========================
# action 示例：多类型回显
# =========================


@app.action(description='[Demo] action 多类型参数回显/校验示例')
def demo_action_echo(payload: DemoActionPayload) -> DemoActionResult:
    """回显入参并对二进制 payload 做摘要，展示解析/序列化能力。"""
    payload_len = 0
    preview_hex = ''
    note = 'ok'

    if payload.payload_bytes:
        try:
            raw = payload.payload_bytes
            payload_len = len(raw)
            preview_hex = raw[:16].hex()
            # 轻量摘要（避免超长 hash 输出）
            digest = hashlib.sha256(raw).hexdigest()[:16]
            note = f'payload decoded, len={payload_len}, sha256_prefix={digest}'
        except Exception as e:
            UV_LOGGER.exception(e)
            note = f'payload_bytes process failed: {e}'

    return DemoActionResult(
        echo=payload,
        payload_bytes_len=payload_len,
        payload_preview_hex=preview_hex,
        note=note,
    )


# =========================
# attributes 示例：模拟任务
# =========================

_demo_task_lock = threading.Lock()
_demo_task_stop_event = threading.Event()
_demo_task_thread: Optional[threading.Thread] = None


def _demo_task_worker(total_steps: int, interval_s: float) -> None:
    attrs = DemoTaskAttributes()
    try:
        attrs.status = 'running'
        attrs.total_steps = total_steps
        attrs.current_step = 0
        attrs.progress_percent = 0.0
        attrs.message = '任务开始'
        attrs.steps = []

        for i in range(total_steps):
            if _demo_task_stop_event.is_set():
                attrs.status = 'stopped'
                attrs.message = '任务已停止'
                return

            step_no = i + 1
            attrs.current_step = step_no
            attrs.progress_percent = round(step_no / total_steps * 100.0, 2)
            attrs.message = f'执行步骤 {step_no}/{total_steps}'

            current = list(attrs.steps)
            current.append(f'step-{step_no}: ok')
            attrs.steps = current

            time.sleep(interval_s)

        attrs.status = 'completed'
        attrs.message = '任务完成'
        attrs.progress_percent = 100.0
    except Exception as e:
        attrs.status = 'error'
        attrs.message = f'任务异常: {e}'
        UV_LOGGER.exception(e)


@app.action(description='[Demo] attributes 启动模拟任务（状态/进度推送）')
def demo_task_start(total_steps: int = 10, interval_s: float = 0.5) -> bool:
    """启动后台线程更新 DemoTaskAttributes，从而推送到前端。"""
    global _demo_task_thread
    with _demo_task_lock:
        if _demo_task_thread and _demo_task_thread.is_alive():
            return False

        _demo_task_stop_event.clear()
        _demo_task_thread = threading.Thread(
            target=_demo_task_worker, args=(max(1, total_steps), max(0.1, interval_s)), daemon=True
        )
        _demo_task_thread.start()
        return True


@app.action(description='[Demo] attributes 停止模拟任务')
def demo_task_stop() -> bool:
    """请求停止后台任务。"""
    _demo_task_stop_event.set()
    return True


@app.action(description='[Demo] attributes 重置模拟任务状态')
def demo_task_reset() -> bool:
    """重置属性组状态。"""
    _demo_task_stop_event.set()
    attrs = DemoTaskAttributes()
    attrs.status = 'idle'
    attrs.progress_percent = 0.0
    attrs.current_step = 0
    attrs.total_steps = 0
    attrs.message = ''
    attrs.steps = []
    return True


# =========================
# notice 示例：平台通知（带按钮回调）
# =========================


@app.action(description='[Demo] notice 发送一条带按钮的通知')
def demo_notice_send(title: str = 'Demo 通知', content: str = '这是一条带按钮回调的通知') -> bool:
    """向平台通知中心推送一条通知，按钮点击回调到当前应用 action。"""
    callbacks = [
        UVNoticeCallback(
            name='确认',
            description='点击后回调到 self.demo_notice_ack(action="confirm")',
            controller=UVNoticePrimaryButtonController(attrs={'content': '确认', 'theme': 'primary'}),
            path='self.demo_notice_ack',
            parameters={'action': 'confirm'},
        ),
        UVNoticeCallback(
            name='稍后处理',
            description='点击后回调到 self.demo_notice_ack(action="later")',
            controller=UVNoticeButtonController(attrs={'content': '稍后'}),
            path='self.demo_notice_ack',
            parameters={'action': 'later'},
        ),
    ]

    UV_NOTICE.info(title=title, content=content, callbacks=callbacks)
    return True


@app.action(description='[Demo] notice 按钮回调处理')
def demo_notice_ack(action: str) -> Dict[str, Any]:
    """由 notice 按钮回调触发，用于展示平台回调链路。"""
    UV_LOGGER.info(f'[notice_ack] action={action}', 0x200001)
    return {'ok': True, 'action': action, 'ts': time.time()}


# =========================
# logging 示例：向平台打印日志
# =========================


@app.action(description='[Demo] logging 输出一串 info/error 日志')
def demo_logging_emit(lines: int = 8) -> bool:
    """输出多条日志，便于在平台日志面板观察。"""
    n = max(1, min(int(lines), 50))
    for i in range(n):
        UV_LOGGER.info(f'[demo_logging] info line {i + 1}/{n}', 0x300000 + i)
        if i == n // 2:
            UV_LOGGER.error('[demo_logging] error sample', 0x3FFFFF)
    return True


# =========================
# pyvisa_uv 示例：最简 SCPI 执行器
# =========================


@app.action(description='[Demo] pyvisa_uv SCPI 查询（query）', timeout=20)
def demo_scpi_query(request: DemoScpiQueryRequest) -> DemoScpiQueryResult:
    """最简 SCPI 查询：打开资源 -> query -> 关闭资源。"""
    try:
        rm = pyvisa.ResourceManager('@uv')
        inst = rm.open_resource(request.visa_address)
        inst.timeout = max(100, int(request.timeout_ms))
        # socket 场景常用终止符
        if '::SOCKET' in request.visa_address.upper():
            inst.read_termination = '\n'
            inst.write_termination = '\n'

        result = str(inst.query(request.command)).strip()
        try:
            inst.close()
        except Exception:
            pass

        return DemoScpiQueryResult(
            ok=True, visa_address=request.visa_address, command=request.command, result=result
        )
    except Exception as e:
        return DemoScpiQueryResult(
            ok=False, visa_address=request.visa_address, command=request.command, error=str(e)
        )


@app.action(description='[Demo] pyvisa_uv SCPI 写入（write）', timeout=20)
def demo_scpi_write(visa_address: str, command: str, timeout_ms: int = 5000) -> bool:
    """最简 SCPI 写入：打开资源 -> write -> 关闭资源。"""
    rm = pyvisa.ResourceManager('@uv')
    inst = rm.open_resource(visa_address)
    inst.timeout = max(100, int(timeout_ms))
    if '::SOCKET' in visa_address.upper():
        inst.read_termination = '\n'
        inst.write_termination = '\n'
    inst.write(command)
    try:
        inst.close()
    except Exception:
        pass
    return True
