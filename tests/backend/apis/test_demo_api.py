from __future__ import annotations

from backend.apis.demo_api import demo_action_echo
from backend.models.demo_models import DemoActionPayload


def test_demo_action_echo_without_bytes():
    payload = DemoActionPayload(payload_bytes=None)
    res = demo_action_echo(payload)
    assert res.payload_bytes_len == 0
    assert res.payload_preview_hex == ''
    assert 'ok' in res.note


def test_demo_action_echo_with_bytes():
    payload = DemoActionPayload(payload_bytes=b'\x00\x01\x02\x03\x04')
    res = demo_action_echo(payload)
    assert res.payload_bytes_len == 5
    assert res.payload_preview_hex.startswith('00010203')
    assert 'sha256_prefix' in res.note

