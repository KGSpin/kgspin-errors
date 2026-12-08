"""Typed exceptions raised by bundle-tuning tools."""

from __future__ import annotations

from kgspin_errors import KGSpinError


class MissingTypeError(KGSpinError):
    """A mutation generator asked for a type that doesn't exist in the bundle.

    Raised instead of skipping the type silently, which would produce a
    bundle that looks complete but is missing categories that should have
    been mutated.
    """
