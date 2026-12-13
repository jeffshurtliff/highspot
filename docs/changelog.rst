#########
Changelog
#########
This project uses a curated changelog to highlight notable changes by release.
Detailed commit history remains available in `GitHub <https://github.com/jeffshurtliff/highspot/commits/main>`_.

The format is based on the `Keep a Changelog <https://keepachangelog.com/en/1.1.0/>`_ guidelines,
and this project adheres to `Semantic Versioning <https://semver.org/spec/v2.0.0.html>`_.

----

.. _relnotes-unreleased:

**********
Unreleased
**********

.. _unreleased-added:

Added
=====
* None yet.

.. _unreleased-changed:

Changed
=======
* None yet.

.. _unreleased-fixed:

Fixed
=====
* None yet.

.. _unreleased-security:

Security
========
* None yet.

.. _relnotes-3-0-0:

******************
3.0.0 - 2026-12-13
******************
This release adds API key authentication, so users who sign in to Highspot with single sign-on (SSO) can use the
SDK. It also adds support for Python 3.14 and 3.15. Python 3.10 or newer is required.

.. important:: A ``401`` (unauthorized) response now raises
               :py:exc:`highspot.errors.exceptions.APIAuthenticationError` rather than a JSON decoding error. Code
               that caught the previous error should catch this exception (or its parent,
               :py:exc:`highspot.errors.exceptions.APIRequestError`) instead.

.. _release-3-0-0-added:

Added
=====
* API key authentication. The ``Highspot`` object now accepts the ``api_key`` and ``api_secret`` arguments
  (the API client key and secret issued in Highspot under *Settings > Developer > Basics*) as an alternative to
  ``username`` and ``password``. (`#4 <https://github.com/jeffshurtliff/highspot/issues/4>`_)
* The ``auth_type`` argument selects how the API key and secret are sent. By default (``basic``) they are sent
  as HTTP Basic credentials. With ``headers``, they are sent in the request headers named by the
  ``api_key_header`` and ``api_secret_header`` arguments.
  (`#4 <https://github.com/jeffshurtliff/highspot/issues/4>`_)
* The ``base_url`` argument connects to Highspot API hosts other than the default
  ``https://api-su2.highspot.com``, such as tenants in other regions.
* The :py:exc:`highspot.errors.exceptions.APIAuthenticationError` and
  :py:exc:`highspot.errors.exceptions.InvalidAuthDataError` exceptions.
* Support for Python 3.14 and 3.15.
* The :py:func:`highspot.utils.version.get_version_from_pyproject` function, which reads the package version
  from the ``pyproject.toml`` file.
* An offline test suite (``pytest`` with mocked HTTP responses), which runs without a connection to Highspot.
* A GitHub Actions workflow that runs the test suite on Python 3.10 through 3.15 and checks the documentation and
  package builds.

.. _release-3-0-0-changed:

Changed
=======
* The supported Python versions are now ``>=3.10`` with no upper limit.
* A ``401`` (unauthorized) response now raises :py:exc:`highspot.errors.exceptions.APIAuthenticationError`
  instead of a JSON decoding error.
* The changelog is restructured to follow the Keep a Changelog format.
* The package version is no longer hardcoded in the :py:mod:`highspot.utils.version` module. It is now read from
  the installed package metadata, or from the ``pyproject.toml`` file when the package is not installed, so
  ``pyproject.toml`` is the single source of the version.
* The :py:func:`highspot.utils.version.get_major_minor_version` function now accepts an optional full version.

.. _relnotes-2-0-1:

******************
2.0.1 - 2026-12-13
******************
This release raises the minimum ``certifi`` version so that installations use the current Mozilla CA bundle.

.. _release-2-0-1-changed:

Changed
=======
* The minimum ``certifi`` version was raised from ``2024.7.4`` to ``2026.10.19`` so that installations use the
  current Mozilla CA bundle. (`#6 <https://github.com/jeffshurtliff/highspot/pull/6>`_)
* The ``requirements.txt`` file now matches the ``certifi`` minimum version defined in ``pyproject.toml``.

.. _relnotes-2-0-0:

******************
2.0.0 - 2026-09-24
******************
This release modernizes the packaging and raises the minimum dependency versions to address known security
advisories. It requires Python 3.10 or newer.

.. warning:: Version 2.0.0 and newer require Python 3.10 or newer. Version 1.0.0 is the final release that
             supports older Python versions.

.. _release-2-0-0-changed:

Changed
=======
* The minimum supported Python version is now ``3.10`` (``>=3.10,<3.14``).
* The minimum versions of the ``requests``, ``urllib3``, ``idna`` and ``certifi`` dependencies were raised to
  address known security advisories.
* The project now uses ``poetry`` and ``pyproject.toml`` for packaging rather than ``setup.py`` and ``setuptools``.

.. _release-2-0-0-removed:

Removed
=======
* The unused ``setuptools`` runtime dependency.
* The ``sphinx`` extras group, as the documentation dependencies are now defined as a Poetry development group.
