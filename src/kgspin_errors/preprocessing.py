"""Preprocessor pipeline typed exceptions."""

from __future__ import annotations

from kgspin_errors import KGSpinError


class PreprocessingError(KGSpinError):
    """A document preprocessor failed.

    Raised by document preprocessors (for example html-to-text, ixbrl-strip,
    table-to-sentences, html-entity-decode, xbrl-taxonomy-strip, financial)
    when the input cannot be parsed. Replaces the prior "return raw input
    unchanged" fail-soft behavior — the consumer pipeline must decide
    halt-vs-skip explicitly.

    ``context`` SHOULD include:
        - ``preprocessor``: the plugin name (e.g., "html_to_text")
        - ``stage``: parser stage at which failure occurred
        - ``input_shape``: type/length of the offending input
        - ``payload_hash``: short SHA for triage correlation (no raw payload)
    """
