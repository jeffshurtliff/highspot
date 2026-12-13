# Highspot Python SDK
A Python toolset for utilizing the Highspot API

> **Python Version Requirement**<br>
> Highspot SDK `2.0.0` and newer require Python `3.10` or newer. Version `3.0.0` adds support for Python `3.14`
> and `3.15`.<br>
> Version `1.0.0` is the final release that supports Python versions older than `3.10`, and can be installed
> using `pip install "highspot<2"`.

## Installation
The package can be installed via pip using the syntax below.

```sh
pip install highspot --upgrade
```

You may also clone the repository and install from source using [Poetry](https://python-poetry.org/) as shown below.

```sh
git clone git://github.com/jeffshurtliff/highspot.git
cd highspot/
poetry install
```

## Usage
This section provides basic usage instructions for the package.

### Importing the package
Rather than importing the base package, it is recommended that you import the primary `Highspot` class using the syntax
below.

```python
from highspot import Highspot
```

### Initializing a Highspot object instance
The primary `Highspot` object serves many purposes, the most important being to establish a connection to the 
Highspot environment with which you intend to interact. As such, when initializing an instance of the `Highspot` 
object, you will need to pass it the API credentials it will use to authenticate so that the connection can be 
established.

#### Authenticating with an API key and secret
The recommended way to authenticate is with an API client key and secret. A Highspot administrator issues these
in Highspot under **Settings > Developer > Basics**. This method also works for users who sign in with company
single sign-on (SSO) and can't set a Highspot password.

```python
hs = Highspot(api_key='a1b2c3d4e5', api_secret='abc123DEF456')
```

By default, the key and secret are sent as HTTP Basic credentials. If your Highspot environment expects them in
request headers instead, set `auth_type='headers'` and give the header names from Highspot's developer
documentation.

```python
hs = Highspot(api_key='a1b2c3d4e5', api_secret='abc123DEF456', auth_type='headers',
              api_key_header='<key header name>', api_secret_header='<secret header name>')
```

#### Authenticating with a username and password
You can also authenticate with a username and password using HTTP Basic authentication.

```python
hs = Highspot(username='user@example.com', password='abc123DEF456')
```

You can't use a username and password and an API key and secret at the same time.

#### Connecting to a different API host or version
The SDK connects to `https://api-su2.highspot.com` with API version `0.5` by default. If your Highspot tenant uses
a different API host, such as one in another region, pass its root URL with the `base_url` argument. You can also
choose the API version with the `api_version` argument.

```python
hs = Highspot(api_key='a1b2c3d4e5', api_secret='abc123DEF456',
              base_url='https://api-<instance>.highspot.com', api_version='1.0')
```

If the API rejects the credentials, the SDK raises `highspot.errors.exceptions.APIAuthenticationError`.

## License
[MIT License](https://github.com/jeffshurtliff/highspot/blob/main/LICENSE)

## Changelog
Refer to the [changelog](https://highspot.readthedocs.io/en/latest/changelog.html) for version change information.

## Reporting Issues
Issues can be reported within the [GitHub repository](https://github.com/jeffshurtliff/highspot/issues).

## Donations
If you would like to donate to this project then you can do so using 
[this PayPal link](https://www.paypal.com/cgi-bin/webscr?cmd=_donations&business=XDZ8M6UV6EFK6&item_name=highspot&currency_code=USD).

## Disclaimer
This package is considered unofficial and is in no way endorsed or supported by 
[Highspot](https://www.highspot.com).
