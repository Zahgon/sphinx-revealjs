"""Deprecated notes."""

from __future__ import annotations

import sys
import textwrap
from typing import TYPE_CHECKING

from packaging import version
from sphinx.util import logging

if TYPE_CHECKING:
    from sphinx.application import Sphinx
    from sphinx.config import Config

logger = logging.getLogger(__name__)


def _get_python_version() -> version.Version:
    """Retrieve version object of Python."""
    pass


def _get_sphinx_version() -> version.Version:
    """Retrieve version object of Sphinx."""
    from sphinx import __version__

    return version.parse(__version__)


def _to_single_message(msg: str) -> str:
    """Re-format from triple-quoted string to single-line string."""
    pass


def handle(app: Sphinx, config: Config):
    """Monitor dependencies and log deprecated messages."""
    pass
