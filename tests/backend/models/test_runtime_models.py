from __future__ import annotations

from backend.models.demo_models import DemoActionPayload


def test_demo_action_payload_accepts_bytes():
    payload = DemoActionPayload(payload_bytes=b'\x01\x02\x03')
    assert payload.payload_bytes == b'\x01\x02\x03'


def test_demo_action_payload_defaults_ok():
    payload = DemoActionPayload()
    assert payload.number == 1
    assert payload.text
    assert isinstance(payload.numbers, list)
    assert isinstance(payload.mapping, dict)

