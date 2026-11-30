import socket 
import errno

from models import ScanResult
from concurrent.futures import ThreadPoolExecutor


def get_service_name(port:int) -> str:
    """
    Return the well-known service name for port, or 'unknown'.
    """
    try:
        return socket.getservbyport(port,"tcp")
    except OSError:
        return "unknown"

#def probe(host:str,port:int,timeout:float=1.0) -> bool:
#    with socket.socket(socket.AF_INET,socket.SOCK_STREAM) as sock:
#        sock.settimeout(timeout)
#        return sock.connect_ex((host,port)) == 0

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

#def scan_ports(host,start,end):
#    results = []
#    for port in range(start,end+1):
#        if probe(host,port):
#            name = get_service_name(port)
#            results.append((port,name))
#    return results

#print(get_service_name(90))
#print(probe("127.0.0.1",80))

#if __name__ == "__main__":
#    print(get_service_name(80))
#    print(probe("127.0.0.1",443))

#def scan_ports(host:str,start:int,end:int,timeout:float=3.0) -> list[ScanResult]:
#    """Scan a port range and return ScanResult for each open port"""
#    results = []
#    for port in range(start,end+1):
#        status = get_status(host,port,timeout)
#
#        if status == "open":
#            service = get_service_name(port)
#
#            results.append(ScanResult(
#            port=port,
#            service = service,
#            status = status
#            ))
#    return results

def scan_ports(host,start,end,timeout=3.0,maxworkers=100):
    """Scan a port range and return ScanResult for each open port"""
    ports = range(start,end+1)

    with ThreadPoolExecutor(max_workers=maxworkers) as pool:
        statuses = list(pool.map(lambda p: get_status(host,p,timeout),ports))

    results = []

    for port,status in zip(ports,statuses):
        if status == "open":
            service = get_service_name(port)
            results.append(ScanResult(
                            port=port,
                            service=service,
                            status=status
                )
            )
    return results 





#scan_ports("127.0.0.1",1,80)
#print(get_status("127.0.0.1",8000))
#print(get_status("127.0.0.1",9999))
#print(get_status("10.255.255.1",80,timeout=1.0))

if __name__ == "__main__":
    for r in scan_ports("127.0.0.1",7995,8005):
        print(r) 