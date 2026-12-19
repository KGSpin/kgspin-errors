"""kgspin-errors — typed exception classes shared by the kgspin packages."""

from __future__ import annotations

from typing import Any


class KGSpinError(Exception):
    """Base class for every kgspin exception.

    Catch this to swallow any kgspin-typed failure at a pipeline boundary
    (orchestrator, CLI entry-point, FastAPI exception handler, etc.). Inside
    library code, catch the specific subclass.

    All subclasses accept a ``context`` kwarg holding structured triage info
    (input shape, parser stage, payload hash, etc.). The context is exposed
    as ``err.context`` and rendered as part of ``str(err)`` so logs always
    show it without callers having to format it manually.
    """

    def __init__(self, message: str = "", *, context: dict[str, Any] | None = None) -> None:
        super().__init__(message)
        self.message = message
        self.context: dict[str, Any] = dict(context) if context else {}

    def __str__(self) -> str:
        # str(), as the builtin Exception does: a message that is not a string (None, a number) still renders, so
        # logging the error never raises a second one
        if not self.context:
            return str(self.message)
        return f"{self.message} | context={self.context!r}"


# The topic modules import KGSpinError from this package, so they are imported
# only after the base class above is defined.
from kgspin_errors.bundle import (
    BundleCompileError,
    BundleLoadError,
    MissingFieldError,
)
from kgspin_errors.extraction import (
    MissingTagScheme,
    UnknownFanOutMode,
    UnresolvedEntityType,
)
from kgspin_errors.llm import (
    LLMCallError,
    LLMQuotaExceededError,
    LLMTimeoutError,
)
from kgspin_errors.plugins import (
    PluginNotFoundError,
    PluginVersionMismatchError,
)
from kgspin_errors.preprocessing import PreprocessingError
from kgspin_errors.tuning import MissingTypeError

__all__ = [
    "KGSpinError",
    "BundleCompileError",
    "BundleLoadError",
    "MissingFieldError",
    "MissingTagScheme",
    "UnknownFanOutMode",
    "UnresolvedEntityType",
    "LLMCallError",
    "LLMQuotaExceededError",
    "LLMTimeoutError",
    "PluginNotFoundError",
    "PluginVersionMismatchError",
    "PreprocessingError",
    "MissingTypeError",
]

__version__ = "0.1.1"
