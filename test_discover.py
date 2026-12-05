import pytest
from discovery import discover_hosts

def test_discover_hosts_rejects_large_network():
    with pytest.raises(ValueError,match="too large"):
        discover_hosts("10.0.0.0/8")

def test_discover_hosts_rejects_invalid_cidr():
    with pytest.raises(ValueError):
        discover_hosts("abc")  
