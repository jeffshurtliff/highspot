# -*- coding: utf-8 -*-
"""
:Module:            tests.test_auth
:Synopsis:          Tests for the authentication options of the core Highspot object
:Created By:        Jeff Shurtliff
:Last Modified:     Jeff Shurtliff
:Modified Date:     13 Dec 2026
"""

import base64

import pytest

from highspot import Highspot
from highspot.errors import exceptions

from .conftest import BASE_URL


def _basic_header(user, secret):
    """This function returns the expected HTTP Basic ``Authorization`` header value."""
    return 'Basic ' + base64.b64encode(f'{user}:{secret}'.encode()).decode()


def test_password_auth_sends_basic_credentials(mocked_responses):
    mocked_responses.get(f'{BASE_URL}/me', json={'id': 'u1'})
    hs = Highspot(username='user@example.com', password='pass')
    assert hs.auth_method == 'password'
    assert hs.users.me() == {'id': 'u1'}
    request = mocked_responses.calls[0].request
    assert request.headers['Authorization'] == _basic_header('user@example.com', 'pass')


def test_password_auth_still_accepts_positional_arguments():
    hs = Highspot('user@example.com', 'pass')
    assert hs.auth == ('user@example.com', 'pass')
    assert hs.headers == {}


def test_api_key_auth_defaults_to_basic_credentials(mocked_responses, hs):
    mocked_responses.get(f'{BASE_URL}/me', json={'id': 'u1'})
    assert hs.auth_method == 'api_key'
    hs.users.me()
    request = mocked_responses.calls[0].request
    assert request.headers['Authorization'] == _basic_header('test-key', 'test-secret')


def test_api_key_auth_with_headers(mocked_responses):
    mocked_responses.get(f'{BASE_URL}/me', json={'id': 'u1'})
    hs = Highspot(api_key='test-key', api_secret='test-secret', auth_type='headers',
                  api_key_header='X-Key', api_secret_header='X-Secret')
    assert hs.auth is None
    hs.users.me()
    request = mocked_responses.calls[0].request
    assert request.headers['X-Key'] == 'test-key'
    assert request.headers['X-Secret'] == 'test-secret'
    assert 'Authorization' not in request.headers


def test_no_credentials_raises():
    with pytest.raises(exceptions.MissingAuthDataError, match='authentication data was not provided'):
        Highspot()


@pytest.mark.parametrize('kwargs, missing', [
    ({'username': 'user'}, 'password'),
    ({'password': 'pass'}, 'username'),
    ({'api_key': 'key'}, 'api_secret'),
    ({'api_secret': 'secret'}, 'api_key'),
    ({'api_key': 'key', 'api_secret': 'secret', 'auth_type': 'headers'}, 'api_key_header'),
    ({'api_key': 'key', 'api_secret': 'secret', 'auth_type': 'headers', 'api_key_header': 'X-Key'},
     'api_secret_header'),
])
def test_partial_credentials_raise(kwargs, missing):
    with pytest.raises(exceptions.MissingAuthDataError, match=f'The {missing} was not provided'):
        Highspot(**kwargs)


def test_conflicting_credentials_raise():
    with pytest.raises(exceptions.InvalidAuthDataError, match='not both'):
        Highspot(username='user', password='pass', api_key='key', api_secret='secret')


def test_invalid_auth_type_raises():
    with pytest.raises(exceptions.InvalidAuthDataError, match="auth_type 'oauth'"):
        Highspot(api_key='key', api_secret='secret', auth_type='oauth')
