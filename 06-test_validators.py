import pytest 

from validators import validate_ip, validate_port_range

def test_validate_ip_accepts_valid_address():
    assert validate_ip("192.168.1.10") == "192.168.1.10"

def test_validate_ip_strips_whitespace():
    assert validate_ip(" 127.0.0.1  ") == "127.0.0.1"

def test_validate_ip_rejects_bad_octet():
    with pytest.raises(ValueError):
        validate_ip("999.1.1.1")

def test_validate_ip_rejects_empty_string():
    with pytest.raises(ValueError):
        validate_ip("")

def test_validate_port_range_accepts_single_port():
    validate_port_range(80,80)

def test_validate_port_range_rejects_reversed_range():
    with pytest.raises(ValueError):
        validate_port_range(100,80)
