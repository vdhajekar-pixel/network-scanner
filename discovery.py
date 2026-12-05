import ipaddress
from scanner import get_status
from concurrent.futures import ThreadPoolExecutor

COMMON_PORTS = (80,443,22,445)

def is_host_alive(host:str,ports=COMMON_PORTS,timeout:float=1.0) -> bool:
    """Return True if any probed port is open or refused"""
    for port in ports:
        status = get_status(host,port,timeout)

        if status in ("open","closed"):
            return True

    return False

def discover_hosts(cidr:str,timeout:float=1.0,max_workers:int=50) -> list[str]:
    """Return the addresses in a CIDR range that appear to be alive"""
    network = ipaddress.ip_network(cidr,strict=False)

    if network.num_addresses > 1024:
        raise ValueError(
            "Nwetwork is too large. Please use a /22 or smaller subnet"
        )

    hosts = [str(h) for h in network.hosts()]

    with ThreadPoolExecutor(max_workers=max_workers) as pool:
        alive_results = list(
            pool.map(
                lambda h: is_host_alive(h,timeout=timeout),hosts
            )
        )

    return [
        host for host,alive in zip(hosts,alive_results)
        if alive
    ]
