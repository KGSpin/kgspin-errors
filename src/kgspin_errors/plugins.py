"""Plugin-registry typed exceptions."""

from __future__ import annotations

from kgspin_errors import KGSpinError


class PluginNotFoundError(KGSpinError):
    """A bundle / config requested a plugin that is not registered.

    Raised instead of skipping the plugin with a warning.
    """


class PluginVersionMismatchError(KGSpinError):
    """A plugin is registered but at a version incompatible with the request."""
