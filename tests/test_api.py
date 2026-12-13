# -*- coding: utf-8 -*-
"""
:Module:            tests.test_api
:Synopsis:          Tests for URL construction and request handling in the highspot.api module
:Created By:        Jeff Shurtliff
:Last Modified:     Jeff Shurtliff
:Modified Date:     13 Dec 2026
"""

import pytest
import requests

from highspot import Highspot
from highspot.errors import exceptions

from .conftest import BASE_URL


def test_default_base_url(hs):
    assert hs.base_url == BASE_URL


@pytest.mark.parametrize('base_url', ['https://api-eu1.highspot.com', 'https://api-eu1.highspot.com/'])
def test_custom_base_url_and_api_version(base_url):
    hs = Highspot(api_key='key', api_secret='secret', base_url=base_url, api_version='1.0')
    assert hs.base_url == 'https://api-eu1.highspot.com/v1.0'


def test_custom_base_url_is_used_for_requests(mocked_responses):
    mocked_responses.get('https://api-eu1.highspot.com/v1.0/me', json={'id': 'u1'})
    hs = Highspot(api_key='key', api_secret='secret', base_url='https://api-eu1.highspot.com', api_version='1.0')
    assert hs.get('me') == {'id': 'u1'}


def test_unauthorized_response_raises(mocked_responses, hs):
    mocked_responses.get(f'{BASE_URL}/me', body='Could not authenticate user.', status=401,
                         content_type='text/plain')
    with pytest.raises(exceptions.APIAuthenticationError, match='Could not authenticate user.'):
        hs.users.me()


def test_unauthorized_response_raises_for_raw_responses(mocked_responses, hs):
    mocked_responses.get(f'{BASE_URL}/me', body='Could not authenticate user.', status=401)
    with pytest.raises(exceptions.APIAuthenticationError):
        hs.get('/me', return_json=False)


def test_authentication_error_is_an_api_request_error():
    assert issubclass(exceptions.APIAuthenticationError, exceptions.APIRequestError)


def test_raw_response_is_returned_when_json_is_not_requested(mocked_responses, hs):
    mocked_responses.get(f'{BASE_URL}/me', body='plain text')
    response = hs.get('/me', return_json=False)
    assert isinstance(response, requests.Response)
    assert response.text == 'plain text'


def test_repeated_connection_errors_raise(mocked_responses, hs):
    mocked_responses.get(f'{BASE_URL}/me', body=requests.exceptions.ConnectionError('refused'))
    with pytest.raises(exceptions.APIConnectionError):
        hs.users.me()
    assert len(mocked_responses.calls) == 6


def test_non_connection_errors_are_not_retried(mocked_responses, hs):
    mocked_responses.get(f'{BASE_URL}/me', body=ValueError('unexpected'))
    with pytest.raises(RuntimeError, match='ValueError: unexpected'):
        hs.users.me()
    assert len(mocked_responses.calls) == 1
