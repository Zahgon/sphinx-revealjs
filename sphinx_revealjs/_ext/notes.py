"""Internal extension for Speaker view or Reveal.js."""

from __future__ import annotations

import html
from typing import TYPE_CHECKING

from docutils import nodes
from docutils.parsers.rst.directives.admonitions import BaseAdmonition
from sphinx.util.docutils import SphinxDirective

from .. import __version__
from ..builders import RevealjsHTMLBuilder
from ..writers import not_write

if TYPE_CHECKING:
    from sphinx.application import Sphinx
    from sphinx.writers.html5 import HTML5Translator


class revealjs_notes(nodes.Admonition, nodes.Element):  # noqa: D101
    pass


class RevealjsNotes(BaseAdmonition, SphinxDirective):  # noqa: D101
    has_content = True
    node_class = revealjs_notes

    def run(self):  # noqa: D102
        pass


def visit_revealjs_notes(self: HTML5Translator, node: revealjs_notes):  # noqa: D103
    pass


def depart_revaljs_notes(self: HTML5Translator, node: revealjs_notes):  # noqa: D103
    pass


def setup(app: Sphinx):  # noqa: D103
    pass
