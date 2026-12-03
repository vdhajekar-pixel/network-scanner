import socket 
import errno

from models import ScanResult
from concurrent.futures import ThreadPoolExecutor
from banner import grab_banner, parse_server_header

def get_service_name(port:int) -> str:
    """
    Return the well-known service name for port, or 'unknown'.
    """
    try:
        return socket.getservbyport(port,"tcp")
    except OSError:
        return "unknown"


def get_status(host:str,port:int,timeout:float=3.0) -> str:
    """Return 'open', 'closed', or 'filterd' for one TCP port."""
    try:
        with socket.socket(socket.AF_INET,socket.SOCK_STREAM) as sock:
            sock.settimeout(timeout)
            code = sock.connect_ex((host,port))
    except OSError:
        return "error"

    if code == 0:
        return "open"
    if code == errno.ECONNREFUSED:
        return "closed"
    return "filtered"


def scan_ports(host,start,end,timeout=3.0,max_workers=100):
    """Scan a port range and return ScanResult for each open port"""
    ports = range(start,end+1)

    with ThreadPoolExecutor(max_workers=max_workers) as pool:
        statuses = list(pool.map(lambda p: get_status(host,p,timeout),ports))

    open_ports = [p for p,s in zip(ports,statuses) if s == "open"]
    
    with ThreadPoolExecutor(max_workers=max_workers) as pool:
        banners = list(pool.map(lambda p: grab_banner(host,p),open_ports ))
    results = []

    for port,banner in zip(open_ports,banners):
        service = get_service_name(port)

        results.append(
            ScanResult(
                port=port,
                service=service,
                status = "open",
                banner=parse_server_header(banner)
            )
        )
    return results 


if __name__ == "__main__":
    for r in scan_ports("127.0.0.1",7995,8005):
        print(r) 