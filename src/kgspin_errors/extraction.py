"""Extraction-pipeline typed exceptions."""

from __future__ import annotations

from kgspin_errors import KGSpinError


class UnresolvedEntityType(KGSpinError):
    """An extractor produced a span without a resolvable entity type, and no
    safe default exists.

    Raised instead of defaulting the type (for example to ``"PERSON"``),
    which would silently mislabel the span.
    """


class UnknownFanOutMode(KGSpinError):
    """The bundle requested a fan-out mode that the runtime doesn't recognize.

    Raised instead of silently running a different fan-out mode than the
    bundle asked for: the user expected one algorithm, and running another
    without halting would hide that.
    """


class MissingTagScheme(KGSpinError):
    """A BIO / BIES / IOB2 tag scheme was expected but not found.

    Raised instead of falling back to the ``"O"`` tag when a label encoder
    cannot resolve the tag scheme for a span.
    """
