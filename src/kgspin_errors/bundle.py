"""Bundle / compile-time typed exceptions."""

from __future__ import annotations

from kgspin_errors import KGSpinError


class BundleLoadError(KGSpinError):
    """A bundle YAML / artifact failed validation at load time.

    Raised instead of logging a warning and continuing with an invalid
    bundle.
    """


class BundleCompileError(KGSpinError):
    """Compilation of a bundle source (canonical YAML → ExtractionBundle)
    failed in a way that produces a corrupt or partially-valid bundle.
    """


class MissingFieldError(KGSpinError):
    """A required field was absent from a dict-shaped config / payload.

    Raise this when a required key is absent, instead of reading it with
    ``.get(key, default)`` and carrying on with the default. This package
    only provides the exception.
    """
