"""Extension to inject oEmbed items for presentations.

This is optional extension.
You need install extra and configure to use it.
"""

from __future__ import annotations

import json
from pathlib import Path
from typing import TYPE_CHECKING

from docutils import nodes
from sphinx.util.logging import getLogger

if TYPE_CHECKING:
    from typing import Any, Optional

    from sphinx.application import Sphinx

from .. import __version__ as core_version

logger = getLogger(__name__)
_targets: dict[str, dict[str, str]] = dict()


def create_oembed_content(
    app: Sphinx,
    pagename: str,
    templatename: str,
    context: dict[str, Any],
    doctree: Optional[nodes.document],
) -> None:
    pass


def setup(app: Sphinx):
    """Entrypoint."""
    pass
