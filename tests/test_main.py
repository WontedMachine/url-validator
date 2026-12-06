import pytest

from app.main import is_valid_url


@pytest.mark.parametrize("address, expected", [
    ("https://google.com", True),
    ("http://example.com", True),
    ("https://www.example.com", True),
    ("https://example.com/path", True),
    ("https://example.com/page?id=123", True),
    ("https://example.com/page#section", True),
    ("https://sub.example.com", True),
    ("https://example.co.uk", True),
    ("https://192.168.1.1", True),
    ("https://example.com:8080", True),
    ("    https://google.com", True),
    ("https://google.com   ", True),
    ("   https://google.com   ", True),
    ("https://example.com/", True),
    ("https://EXAMPLE.COM", True),
    ("ftp://example.com", True),
    ("https://example.com?query=", True),
    ("https://example.com:443", True),
    ("https://user:pass@example.com", True),

    ("google.com", False),
    ("not a url", False),
    ("https://", False),
    ("http://", False),
    ("https:///example.com", False),
    ("https://example", False),
    ("https://-example.com", False),
    ("https://example..com", False),
    ("https://example.com:abc", False),
    ("https://example.com\\", False),
    ("", False),
    (" ", False),
    ("\n", False),
    (123, False),
    (None, False),
    ("https://example.com/path with spaces", False)


])
def test_is_valid_url(address, expected):
    assert is_valid_url(address) is expected