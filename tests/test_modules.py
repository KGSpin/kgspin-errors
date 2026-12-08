"""Per-module exception class smoke tests."""

from __future__ import annotations

import pytest

from kgspin_errors import (
    BundleCompileError,
    BundleLoadError,
    KGSpinError,
    LLMCallError,
    LLMQuotaExceededError,
    LLMTimeoutError,
    MissingFieldError,
    MissingTagScheme,
    MissingTypeError,
    PluginNotFoundError,
    PluginVersionMismatchError,
    PreprocessingError,
    UnknownFanOutMode,
    UnresolvedEntityType,
)

ALL_SUBCLASSES = [
    BundleCompileError,
    BundleLoadError,
    MissingFieldError,
    MissingTagScheme,
    MissingTypeError,
    LLMCallError,
    LLMQuotaExceededError,
    LLMTimeoutError,
    PluginNotFoundError,
    PluginVersionMismatchError,
    PreprocessingError,
    UnknownFanOutMode,
    UnresolvedEntityType,
]


@pytest.mark.parametrize("cls", ALL_SUBCLASSES)
def test_each_subclass_inherits_from_kgspin_error(cls: type[KGSpinError]) -> None:
    assert issubclass(cls, KGSpinError)


@pytest.mark.parametrize("cls", ALL_SUBCLASSES)
def test_each_subclass_constructs_and_renders(cls: type[KGSpinError]) -> None:
    err = cls("boom", context={"k": "v"})
    assert err.message == "boom"
    assert err.context == {"k": "v"}
    s = str(err)
    assert "boom" in s
    assert "k" in s


def test_llm_quota_inherits_from_llm_call_error() -> None:
    """Catch the family at one boundary, not three."""
    err = LLMQuotaExceededError("429", context={"provider": "gemini"})
    assert isinstance(err, LLMCallError)
    assert isinstance(err, KGSpinError)


def test_llm_timeout_inherits_from_llm_call_error() -> None:
    err = LLMTimeoutError("slow", context={"deadline_ms": 30000})
    assert isinstance(err, LLMCallError)


def test_can_catch_family_via_base() -> None:
    with pytest.raises(KGSpinError):
        raise PreprocessingError("ixbrl-strip failed", context={"stage": "parse"})

    with pytest.raises(LLMCallError):
        raise LLMTimeoutError("deadline_exceeded")
