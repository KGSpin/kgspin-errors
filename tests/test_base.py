"""Base KGSpinError contract tests."""

from __future__ import annotations

import pytest

from kgspin_errors import (
    BundleCompileError,
    KGSpinError,
    PreprocessingError,
    UnknownFanOutMode,
)


def test_base_class_constructs_with_message_only() -> None:
    err = KGSpinError("boom")
    assert err.message == "boom"
    assert err.context == {}
    assert str(err) == "boom"


def test_base_class_constructs_with_context() -> None:
    err = KGSpinError("boom", context={"path": "/tmp/foo", "stage": "load"})
    assert err.context == {"path": "/tmp/foo", "stage": "load"}
    assert "context=" in str(err)
    assert "/tmp/foo" in str(err)


def test_context_kwarg_is_copied_not_aliased() -> None:
    """Mutating the caller's dict after construction must not change err.context."""
    src = {"k": "v"}
    err = KGSpinError("m", context=src)
    src["k"] = "MUTATED"
    assert err.context == {"k": "v"}


def test_every_subclass_inherits_from_kgspin_error() -> None:
    for cls in (PreprocessingError, UnknownFanOutMode, BundleCompileError):
        assert issubclass(cls, KGSpinError)
        # Can be raised and caught via the base.
        with pytest.raises(KGSpinError):
            raise cls("boom", context={"x": 1})


def test_chaining_with_from_preserves_cause() -> None:
    inner = ValueError("inner")
    try:
        try:
            raise inner
        except ValueError as ve:
            raise PreprocessingError("outer", context={"stage": "x"}) from ve
    except PreprocessingError as outer:
        assert outer.__cause__ is inner
        assert outer.context == {"stage": "x"}


@pytest.mark.parametrize("message", [None, 42])
def test_str_renders_a_message_that_is_not_a_string(message) -> None:
    """str() must never raise: logging an error calls it. Rendered as the builtin Exception renders it."""
    assert str(KGSpinError(message)) == str(Exception(message))
    assert str(KGSpinError(message, context={"k": 1})) == f"{message} | context={{'k': 1}}"
