"""What the text of a connection shows (no network, made-up values)."""

import dataclasses
import pprint

import pytest

from azuredol.base import AccountStore
from azuredol.connection import AzureConnection

SECRET = "MADE-UP-VALUE"
USER_INFO = f"user:{SECRET}"
USER_INFO_WITH_SLASH = f"user:p/{SECRET}"
CONNECTION_STRING = (
    "DefaultEndpointsProtocol=https;AccountName=name;AccountKey=MADE-UP-VALUE"
)
FIELDS = [
    f.name for f in dataclasses.fields(AzureConnection) if f.name != "client_kwargs"
]


@dataclasses.dataclass
class _Extended(AzureConnection):
    """A dataclass gets a repr of its own"""

    extra: int = 0


@pytest.mark.parametrize(
    "value",
    [
        SECRET,
        CONNECTION_STRING,
        f"https://name.example.invalid/?sig={SECRET}",
        f"https://name.example.invalid/#{SECRET}",
        f"https://{USER_INFO}@name.example.invalid",
        f"https://{USER_INFO_WITH_SLASH}@name.example.invalid",
        f"https://name.example.invalid;AccountKey={SECRET}",
        f"https://{USER_INFO}%40name.example.invalid",
        f"https://{USER_INFO}",
        f"https://name.example.invalid,{SECRET}",
        f"https://name.example.invalid\nAccountKey:{SECRET}",
        f"https://name.example.invalid/%3Fsig%3D{SECRET}",
        f"https://name.example.invalid/a={SECRET}",
        f"https://name.example.invalid/ {SECRET}",
        f"ftp://name.example.invalid/{SECRET}",
        SECRET.encode(),
        [f"https://name.example.invalid/{SECRET}"],
        {"account_key": SECRET},
    ],
    ids=str,
)
@pytest.mark.parametrize("name", FIELDS)
def test_no_field_shows_a_secret(name, value):
    connection = AzureConnection(**{name: value})
    extended = _Extended(**{name: value})
    assert SECRET not in repr(extended) and SECRET not in pprint.pformat(extended)
    for text in (repr(connection), str(connection), f"{connection}", f"{[connection]}"):
        assert SECRET not in text


def test_client_options_are_named_without_their_values():
    text = repr(
        AzureConnection(client_kwargs={"proxies": {"https": SECRET}, "retry_total": 3})
    )
    assert "proxies" in text and "retry_total" in text and SECRET not in text


@pytest.mark.parametrize(
    "options, shown",
    [
        (None, ""),
        ({}, ""),
        ([SECRET], "client_kwargs='***'"),
        (SECRET, "client_kwargs='***'"),
        ({"b": 1, "a": 2}, "client_kwargs=['a', 'b']"),
        ({f"{SECRET}=": 1}, "client_kwargs=['***']"),
        ({1: SECRET}, "client_kwargs=['***']"),
    ],
    ids=str,
)
def test_odd_client_options(options, shown):
    assert repr(AzureConnection(client_kwargs=options)) == f"AzureConnection({shown})"


@pytest.mark.parametrize(
    "url",
    [
        "https://name.example.invalid",
        "HTTP://127.0.0.1:10000/devstoreaccount1",
        "https://[::1]:8081/",
        "https://my_host/a/b-c.d~e",
    ],
)
def test_a_plain_address_is_shown(url):
    assert (
        repr(AzureConnection(account_url=url))
        == f"AzureConnection(account_url={url!r})"
    )
    assert (
        repr(AzureConnection(account_url=url + "?a=b#c"))
        == f"AzureConnection(account_url={url!r})"
    )


@pytest.mark.parametrize("name", ["credential", "connection_string", "account_key"])
@pytest.mark.parametrize("value", [SECRET, ""])
def test_a_secret_that_is_set_is_said_to_be_set(name, value):
    assert repr(AzureConnection(**{name: value})) == f"AzureConnection({name}='***')"


def test_nothing_set():
    assert repr(AzureConnection()) == "AzureConnection()"


def test_an_unsupported_source_is_named_by_its_type():
    with pytest.raises(TypeError, match="from bytes") as error:
        AzureConnection.from_anything(CONNECTION_STRING.encode())
    assert SECRET not in str(error.value)


def test_a_wrapped_client_has_a_repr():
    connection = AzureConnection.__new__(AzureConnection)
    for name in FIELDS:
        setattr(connection, name, None)
    connection.client_kwargs = {}
    assert repr(connection) == "AzureConnection()"


@pytest.mark.parametrize(
    "url, shown",
    [
        ("https://name.blob.core.windows.net", "name"),
        (f"https://{USER_INFO}@name.blob.core.windows.net", "***"),
    ],
)
def test_an_account_store_shows_a_plain_name_only(url, shown):
    store = AccountStore({"account_url": url, "account_key": "a2V5"})
    assert repr(store) == f"AccountStore(account={shown!r})"
