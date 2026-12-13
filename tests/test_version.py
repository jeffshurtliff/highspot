# -*- coding: utf-8 -*-
"""
:Module:            tests.test_version
:Synopsis:          Checks that the package version is defined consistently
:Created By:        Jeff Shurtliff
:Last Modified:     Jeff Shurtliff
:Modified Date:     13 Dec 2026
"""

from importlib import metadata

import highspot


def test_version_matches_package_metadata():
    assert highspot.__version__ == metadata.version('highspot')
