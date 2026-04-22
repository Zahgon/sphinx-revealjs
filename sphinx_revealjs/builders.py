"""Definition for sphinx custom builder."""

from __future__ import annotations

import copy
import logging
from typing import TYPE_CHECKING

from sphinx import version_info as sphinx_version
from sphinx.builders.dirhtml import DirectoryHTMLBuilder
from sphinx.builders.html import StandaloneHTMLBuilder
from sphinx.locale import __

from sphinx_revealjs.directives import raw_json
from sphinx_revealjs.writers import RevealjsSlideTranslator

from .contexts import RevealjsPlugin, RevealjsProjectContext
from .utils import get_internal_static_path, static_resource_uri

if TYPE_CHECKING:
    from typing import Any, Optional

    from sphinx.application import Sphinx
    from sphinx.config import Config
    from sphinx.environment import BuildEnvironment

    from .nodes import revealjs_slide


logger = logging.getLogger(__name__)


class RevealjsHTMLBuilder(StandaloneHTMLBuilder):
    """Sphinx builder class to generate Reveal.js presentation HTML.

    This manage theme path and configure default options.
    """

    name = "revealjs"
    default_translator_class = RevealjsSlideTranslator
    search = False

    def __init__(self, app, env: BuildEnvironment):  # noqa: D107
        super().__init__(app, env)
        self.revealjs_slide: Optional[revealjs_slide] = None

    def init(self):  # noqa
        # Create RevealjsProjectContext
        pass

    def init_css_files(self) -> None:  # noqa
        pass

    def init_js_files(self) -> None:  # noqa
        pass

    def get_theme_config(self) -> tuple[str, dict]:
        """Find and return configuration about theme (name and option params).

        Find theme and merge options.
        """
        pass

    def get_doc_context(self, docname, body, metatags):
        """Return customized context.

        if source has ``revealjs_slide`` property, add configures.
        """
        pass

    def update_page_context(
        self, pagename: str, templatename: str, ctx: dict, event_arg: Any
    ) -> None:  # noqa
        pass

    def configure_theme(self, ctx: dict):
        """Find and add theme css from conf and directive."""
        pass

    def configure_page_script_conf(self) -> list[str]:  # noqa
        pass

    def prepare_writing(self, docnames: set[str]):
        pass


class DirectoryRevealjsHTMLBuilder(DirectoryHTMLBuilder, RevealjsHTMLBuilder):
    """Custom RevealjsHTMLBuilder to generate all HTML pages as ``index.html``.

    This does not have specific features, only inherit base builders.
    """

    name = "dirrevealjs"


def convert_reveal_js_files(app: Sphinx, config: Config) -> None:
    """Convert string styled html_js_files to tuple styled one.

    Original is :py:func:`sphinx.builders.html.convert_html_js_files`.
    """
    revealjs_js_files: list[tuple[str, dict]] = []
    for entry in config.revealjs_js_files:
        if isinstance(entry, str):
            revealjs_js_files.append((entry, {}))
        else:
            try:
                filename, attrs = entry
                revealjs_js_files.append((filename, attrs))
            except Exception:
                logger.warning(__("invalid js_file: %r, ignored"), entry)
                continue
    config.revealjs_js_files = revealjs_js_files
