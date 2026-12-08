"""LLM-call typed exceptions."""

from __future__ import annotations

from kgspin_errors import KGSpinError


class LLMCallError(KGSpinError):
    """An LLM API call failed in a way the caller cannot transparently retry.

    Wrap any third-party LLM SDK exception in this. Callers may catch and
    decide retry vs. halt explicitly; never let an LLM failure silently
    become an empty string or empty list at the call site.
    """


class LLMTimeoutError(LLMCallError):
    """LLM call did not return within the configured deadline."""


class LLMQuotaExceededError(LLMCallError):
    """LLM call rejected by the provider for quota / rate-limit reasons."""
