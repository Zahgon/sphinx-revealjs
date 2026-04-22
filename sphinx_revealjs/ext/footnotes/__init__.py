"""Extension to add custom CSS for footnotes."""

from __future__ import annotations

from pathlib import Path
from typing import TYPE_CHECKING

from sphinx.util.logging import getLogger

from ... import __version__ as core_version
from ...builders import RevealjsHTMLBuilder

if TYPE_CHECKING:
    from sphinx.application import Sphinx


here = Path(__file__).parent
logger = getLogger(__name__)


def register_extra_static_path(app: Sphinx):
    pass


def register_css_context(app: Sphinx, ctx: dict):
    """Inject config values into builder's globalcontext."""
    pass


def setup(app: Sphinx):
    """Entrypoint."""
    pass
