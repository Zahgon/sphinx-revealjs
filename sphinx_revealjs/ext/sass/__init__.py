"""SASS compile bridge.

Some features of this are copied from https://github.com/attakei-lab/sphinxcontrib-sass/blob/main/sphinxcontrib/sass.py
"""

from __future__ import annotations

import subprocess
from os import PathLike
from pathlib import Path
from typing import TYPE_CHECKING

from sphinx.util import logging

from ...utils import get_revealjs_path
from .dart_sass import setup_dart_sass

if TYPE_CHECKING:
    from typing import Optional, Union

    from sphinx.application import Sphinx
    from sphinx.environment import BuildEnvironment

SUB_ROOT = Path(__file__).parent

Targets = dict[PathLike, PathLike]


logger = logging.getLogger(__name__)


def configure_path(conf_dir: PathLike, src: Optional[Union[PathLike, Path]]) -> Path:
    pass


def build_sass_sources(app: Sphinx, env: BuildEnvironment):
    pass


def setup(app: Sphinx):
    pass
