# -*- coding: utf-8 -*-
"""
:Module:            highspot.utils.version
:Synopsis:          Utilities for working with the package version
:Created By:        Jeff Shurtliff
:Last Modified:     Jeff Shurtliff
:Modified Date:     13 Dec 2026
"""

from __future__ import annotations

import re
from importlib.metadata import PackageNotFoundError, version
from pathlib import Path

from . import log_utils

try:
    import tomllib
except ModuleNotFoundError:     # pragma: no cover - tomllib is only available in Python 3.11 and newer
    tomllib = None

# Initialize logging
logger = log_utils.initialize_logging(__name__)

# Define the default version used when it cannot be retrieved
FALLBACK_VERSION = '0.0.0'


def get_full_version() -> str:
    """This function returns the current full version of the ``highspot`` package.

    .. versionchanged:: 3.0.0
       The function now retrieves the version from the installed package metadata, or from the
       ``pyproject.toml`` file if the package is not installed, rather than from a hardcoded
       ``__version__`` special variable.

    :returns: The current package version as a string
    :rtype: str
    """
    try:
        return version('highspot')
    except PackageNotFoundError:
        # This can happen if the package is not installed in the environment
        # (e.g. running from a source checkout without an editable install)
        logger.debug('Package is not installed and version will be retrieved from pyproject.toml file')
        return get_version_from_pyproject()


def get_major_minor_version(full_version: str | None = None) -> str:
    """This function returns the current major.minor (i.e. X.Y) version of the ``highspot`` package.

    .. versionchanged:: 3.0.0
       The function now uses :py:func:`highspot.utils.version.get_full_version` to get the package
       version and accepts an optional full version if already defined.

    :param full_version: The full package version (e.g. X.Y.Z)
    :type full_version: str, None
    :returns: The current package version (X.Y) as a string
    :rtype: str
    """
    if not full_version:
        full_version = get_full_version()
    parts = full_version.split('.')
    if len(parts) >= 2:
        return '.'.join(parts[:2])
    return full_version


def get_version_from_pyproject(pyproject_path: str | None = None) -> str:
    """This function retrieves the current version from the ``pyproject.toml`` file.

    .. versionadded:: 3.0.0

    :param pyproject_path: The path to the ``pyproject.toml`` file (the repository root file by default)
    :type pyproject_path: str, None
    :returns: The current package version as a string (``0.0.0`` if it cannot be retrieved)
    :rtype: str
    """
    path = Path(pyproject_path) if pyproject_path else Path(__file__).resolve().parents[3] / 'pyproject.toml'
    try:
        if tomllib is None:
            return _parse_version_without_tomllib(path.read_text(encoding='utf-8'))

        # Prefer tomllib.load() with a binary file handle to avoid encoding pitfalls
        with path.open('rb') as fp:
            data = tomllib.load(fp)
    except OSError as exc:
        logger.warning(f"The pyproject.toml file could not be read: {exc}")
        return FALLBACK_VERSION

    # PEP 621
    project_version = data.get('project', {}).get('version')
    if project_version:
        return str(project_version)

    # Poetry legacy layout
    project_version = data.get('tool', {}).get('poetry', {}).get('version')
    if project_version:
        return str(project_version)

    logger.warning(f"highspot version could not be retrieved; falling back to '{FALLBACK_VERSION}' as version")
    return FALLBACK_VERSION


def _parse_version_without_tomllib(pyproject_text: str) -> str:
    """This function retrieves the version from the ``pyproject.toml`` text when :py:mod:`tomllib` is unavailable.

    .. versionadded:: 3.0.0

    This is only used in Python 3.10, which does not include :py:mod:`tomllib`. It reads the ``version``
    key from the ``[project]`` table, falling back to the ``[tool.poetry]`` table.

    :param pyproject_text: The contents of the ``pyproject.toml`` file
    :type pyproject_text: str
    :returns: The current package version as a string (``0.0.0`` if it cannot be retrieved)
    :rtype: str
    """
    for table in ('project', 'tool.poetry'):
        section = re.search(rf'^\[{re.escape(table)}\]\s*$(.*?)(?=^\[|\Z)', pyproject_text, re.MULTILINE | re.DOTALL)
        if section:
            match = re.search(r'''^version\s*=\s*["']([^"']+)["']''', section.group(1), re.MULTILINE)
            if match:
                return match.group(1)
    logger.warning(f"highspot version could not be retrieved; falling back to '{FALLBACK_VERSION}' as version")
    return FALLBACK_VERSION


# Define __version__ for backward compatibility and to utilize as needed
__version__ = get_full_version()
