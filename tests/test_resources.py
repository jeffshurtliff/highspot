# -*- coding: utf-8 -*-
"""
:Module:            tests.test_resources
:Synopsis:          Smoke tests for the resource methods of the core Highspot object
:Created By:        Jeff Shurtliff
:Last Modified:     Jeff Shurtliff
:Modified Date:     13 Dec 2026
"""

import pytest

from highspot.errors import exceptions

from .conftest import BASE_URL


def test_me(mocked_responses, hs):
    mocked_responses.get(f'{BASE_URL}/me', json={'id': 'u1', 'email': 'user@example.com'})
    assert hs.users.me()['email'] == 'user@example.com'


def test_get_users_builds_the_query_string(mocked_responses, hs):
    mocked_responses.get(f'{BASE_URL}/users', json={'collection': []})
    hs.users.get_users(email='user@example.com', list_type='all', with_fields=['a', 'b'])
    url = mocked_responses.calls[0].request.url
    assert 'email=user%40example.com' in url or 'email=user@example.com' in url
    assert 'list=all' in url
    assert 'with-fields=a%2Cb' in url or 'with-fields=a,b' in url


def test_get_users_rejects_an_invalid_list_type(hs):
    with pytest.raises(exceptions.InvalidFieldError):
        hs.users.get_users(list_type='bogus')


def test_get_groups_rejects_an_invalid_filter(hs):
    with pytest.raises(exceptions.InvalidFieldError):
        hs.groups.get_groups(role_filter='bogus')


def test_get_item(mocked_responses, hs):
    mocked_responses.get(f'{BASE_URL}/items/item1', json={'id': 'item1', 'title': 'Deck'})
    assert hs.items.get_item('item1')['title'] == 'Deck'
