"""Root module for sphinx-revealjs."""

from __future__ import annotations

__version__ = "3.2.1"

from typing import TYPE_CHECKING

from sphinx.util import logging

from sphinx_revealjs import deprecated
from sphinx_revealjs.builders import (
    DirectoryRevealjsHTMLBuilder,
    RevealjsHTMLBuilder,
    convert_reveal_js_files,
)
from sphinx_revealjs.directives import (
    RevealjsBreak,
    RevealjsFragments,
    RevealjsSection,
    RevealjsSlide,
    RevealjsVertical,
)
from sphinx_revealjs.nodes import (
    revealjs_break,
    revealjs_fragments,
    revealjs_section,
    revealjs_slide,
    revealjs_vertical,
)
from sphinx_revealjs.themes import get_theme_path
from sphinx_revealjs.writers import (
    depart_revealjs_break,
    not_write,
    skip_node,
    visit_revealjs_break,
)

if TYPE_CHECKING:
    from sphinx.application import Sphinx
    from sphinx.config import Config


logger = logging.getLogger(__name__)

BEHVIOR_FOR_BUILDERS: dict[str, dict] = {
    "skip_contents": {
        "html": (skip_node, None),
        "latex": (skip_node, None),
        "text": (skip_node, None),
        "texinfo": (skip_node, None),
        "revealjs": (skip_node, None),
        "dirrevealjs": (skip_node, None),
    },
    "walk_contents": {
        "html": (not_write, not_write),
        "latex": (not_write, not_write),
        "text": (not_write, not_write),
        "texinfo": (not_write, not_write),
        "revealjs": (not_write, not_write),
        "dirrevealjs": (not_write, not_write),
    },
}


def inherit_extension_nodes(app: Sphinx, config: Config):
    """Inherit behaviors of nodes from other sphinx extensions.

    .. note::

        I want to use add_node with override option,
        but sphinx app manage only names of nodes, not class types.
    """
    pass


def setup(app: Sphinx):
    """Set up function called by Sphinx."""
    pass
