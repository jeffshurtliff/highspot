# -*- coding: utf-8 -*-
"""
:Module:            tests.test_version
:Synopsis:          Tests for the package version utilities
:Created By:        Jeff Shurtliff
:Last Modified:     Jeff Shurtliff
:Modified Date:     13 Dec 2026
"""

from importlib import metadata
from pathlib import Path

import pytest

import highspot
from highspot.utils import version

PYPROJECT_PATH = Path(__file__).resolve().parents[1] / 'pyproject.toml'


def test_version_matches_package_metadata():
    assert highspot.__version__ == metadata.version('highspot')
    assert version.get_full_version() == metadata.version('highspot')


def test_version_from_pyproject_matches_package_metadata():
    assert version.get_version_from_pyproject(str(PYPROJECT_PATH)) == metadata.version('highspot')


def test_falls_back_to_pyproject_when_package_is_not_installed(monkeypatch):
    def _not_installed(_name):
        raise metadata.PackageNotFoundError(_name)
    monkeypatch.setattr(version, 'version', _not_installed)
    monkeypatch.setattr(version, 'get_version_from_pyproject', lambda: '9.9.9')
    assert version.get_full_version() == '9.9.9'


def test_parses_pyproject_without_tomllib(monkeypatch):
    monkeypatch.setattr(version, 'tomllib', None)
    assert version.get_version_from_pyproject(str(PYPROJECT_PATH)) == metadata.version('highspot')


@pytest.mark.parametrize('content, expected', [
    ('[project]\nname = "highspot"\nversion = "1.2.3"\n', '1.2.3'),
    ('[tool.poetry]\nname = "highspot"\nversion = "4.5.6"\n', '4.5.6'),
    ('[project]\nname = "highspot"\n\n[tool.other]\nversion = "9.9.9"\n', '0.0.0'),
])
@pytest.mark.parametrize('use_tomllib', [True, False])
def test_version_from_pyproject_layouts(tmp_path, monkeypatch, content, expected, use_tomllib):
    if not use_tomllib:
        monkeypatch.setattr(version, 'tomllib', None)
    elif version.tomllib is None:
        pytest.skip('tomllib is not available in this Python version')
    pyproject = tmp_path / 'pyproject.toml'
    pyproject.write_text(content, encoding='utf-8')
    assert version.get_version_from_pyproject(str(pyproject)) == expected


def test_missing_pyproject_falls_back_to_default(tmp_path):
    assert version.get_version_from_pyproject(str(tmp_path / 'missing.toml')) == version.FALLBACK_VERSION


@pytest.mark.parametrize('full_version, expected', [('3.0.0.dev0', '3.0'), ('3.1', '3.1'), ('3', '3')])
def test_major_minor_version(full_version, expected):
    assert version.get_major_minor_version(full_version) == expected
