import pytest
from banner import parse_server_header

def test_parse_server_header_case_insensitive():
    assert parse_server_header("HTTP/1.0 200 OK\r\nServer: nginx\r\n") == "nginx"

def test_parse_server_header_empty_input():
    assert parse_server_header("") == ""

def test_parse_server_header_found():
    text = "HTTP/1.0 200 OK\r\nServer: SimpleHTTP/0.6 Python/3.14.6\r\n"
    assert parse_server_header(text) == "SimpleHTTP/0.6 Python/3.14.6"

def test_parse_server_header_missing():
    assert parse_server_header("HTTP/1.0 200 OK\r\n") == ""