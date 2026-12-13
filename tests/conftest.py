# -*- coding: utf-8 -*-
"""
:Module:            tests.conftest
:Synopsis:          Shared pytest fixtures that keep the test suite offline
:Created By:        Jeff Shurtliff
:Last Modified:     Jeff Shurtliff
:Modified Date:     13 Dec 2026
"""

import pytest
import responses

from highspot import Highspot

BASE_URL = 'https://api-su2.highspot.com/v0.5'


@pytest.fixture(autouse=True)
def mocked_responses():
    """This fixture mocks all HTTP calls made with requests so that no test can reach the network.

    Requests to URLs that were not registered raise :py:exc:`requests.exceptions.ConnectionError`.
    """
    with responses.RequestsMock(assert_all_requests_are_fired=False) as rsps:
        yield rsps


@pytest.fixture
def hs():
    """This fixture returns a Highspot object that authenticates with a dummy API key and secret."""
    return Highspot(api_key='test-key', api_secret='test-secret')
