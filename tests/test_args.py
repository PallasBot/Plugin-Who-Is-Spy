# ruff: noqa: E402
from __future__ import annotations

import nonebot
import pytest

nonebot.init()

from pallas_plugin_who_is_spy.args import parse_start_args


def _parse(text: str) -> tuple[int, int, bool]:
    return parse_start_args(
        text,
        default_undercovers=1,
        default_blanks=0,
        default_show_role=False,
    )


def test_valid_start_args() -> None:
    assert _parse("") == (1, 0, False)
    assert _parse("2 白板 明牌") == (2, 1, True)
    assert _parse("白板2 暗牌") == (1, 2, False)
    assert _parse("无白板") == (1, 0, False)


def test_invalid_start_args_raise_clear_messages() -> None:
    with pytest.raises(ValueError, match="卧底人数只能是 1～3 人"):
        _parse("9")
    with pytest.raises(ValueError, match="白板最多 2 个"):
        _parse("白板3")
    with pytest.raises(ValueError, match="看不懂「明」"):
        _parse("明")
