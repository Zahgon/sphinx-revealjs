"""Custom write module."""

from __future__ import annotations

import posixpath
from typing import TYPE_CHECKING

from docutils.nodes import (
    SkipChildren,
    SkipNode,
    image,
    section,
    title,
)
from sphinx.writers.html5 import HTML5Translator

from .nodes import (
    revealjs_section,
    revealjs_slide,
    revealjs_vertical,
)

if TYPE_CHECKING:
    from typing import Union

    from docutils.nodes import (
        Element,
        comment,
        literal_block,
    )
    from sphinx.builders.html import StandaloneHTMLBuilder

    from .nodes import revealjs_break


def build_attributes_str(
    node: Union[revealjs_section, revealjs_break, revealjs_vertical],
    builder: StandaloneHTMLBuilder,
) -> str:
    node = node.deepcopy()
    img_idx = node.first_child_matching_class(image)
    if img_idx is not None:
        img: image = node.children[img_idx]  # type: ignore[assignment]
        if "data-background-image" in node.attributes:
            node["data-background-image"] = posixpath.join(
                builder.imgpath, builder.images[img["uri"]]
            )
        if "data-background-video" in node.attributes:
            node["data-background-video"] = posixpath.join(
                builder.imgpath, builder.images[img["uri"]]
            )
        if "data-background-iframe" in node.attributes:
            node["data-background-iframe"] = posixpath.join(
                builder.imgpath, builder.images[img["uri"]]
            )
    return node.attributes_str()


class RevealjsSlideTranslator(HTML5Translator):
    """Translate Reveal.js HTML class."""

    permalink_text = False

    def __init__(self, builder, *args, **kwds):  # noqa: D107
        super().__init__(builder, *args, **kwds)
        self.builder.add_permalinks = False
        self._nest_step = 0

    def visit_section(self, node: section):
        """Begin ``section`` node.

        - Find first ``revealjs_section`` node and build attributes string.
        - When enter next section, nest level.
        """
        pass

    def depart_section(self, node: section):
        """End ``section``.

        Dedent section level
        """
        pass

    def visit_comment(self, node: Element):
        """Begin ``comment`` node.

        comment node render as speaker note.
        """
        pass

    def depart_comment(self, node: comment):
        """End ``comment`` node.

        Close speaker note.
        """
        pass

    def visit_literal_block(self, node: Element):
        """Begin ``literal_block`` .

        Override base method, and open simply ``pre`` and ``code`` tags.
        """
        pass

    def depart_literal_block(self, node: literal_block):
        """End ``literal_block``.

        Override base method, and close begun tags.
        """
        pass


def not_write(self, node):
    """visit/depart function for declare "no write"."""
    pass


def skip_node(self, node):
    """Skip child nodes if it is exists.

    This is used to explicit that it does not have sub tontents in nodes.
    """
    raise SkipNode()


def visit_revealjs_break(self, node: revealjs_break):
    """Close current section."""
    self.body.append("</section>\n")
    raise SkipChildren


def depart_revealjs_break(self, node: revealjs_break):
    """Open as next section.

    If node does not have attribute 'notitle',
    render title from current original section.
    """
    attrs = build_attributes_str(node, self.builder)
    self.body.append(f"<section {attrs}>\n")
    if "notitle" not in node.attributes:
        idx = node.parent.first_child_matching_class(title)
        if idx is None:
            return
        # NOTE: It has possibility to work side effect because re-walk for used nodes.
        node.parent.children[idx].walkabout(self)
        self.body.append("\n")
