import argparse
import time
from datetime import datetime 

from scanner import scan_ports
from validators import validate_ip, validate_port_range
from exporter import export_to_csv
from discovery import discover_hosts

def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(description="Simple TCP port scanner")
    parser.add_argument("host",nargs="?",help="target IPv4 address")
    parser.add_argument("-d","--discover",metavar="CIDR",
                        help= "find live hosts in a range 192.168.79.0/29")
    parser.add_argument("-s","--start",type=int,default=1,help="start port")
    parser.add_argument("-e","--end",type=int,default=1024,help="end port")
    parser.add_argument("-t","--timeout",type=float,default=3.0,help="timeout in seconds")
    parser.add_argument("-o","--output",default=None,help="CSV output filename")

    args = parser.parse_args()
    if bool(args.host) == bool(args.discover):
        parser.error("give either a HOST or --discover CIDR, not both or neither")
    return args

def main() -> None:
    args = parse_args()

    if args.discover:
        try:
            alive = discover_hosts(args.discover,timeout=args.timeout)
        except ValueError as error:
            print(f"Input error: {error}")
            return
        print(f"Live hosts: {len(alive)}")
        for address in alive:
            print(address)
        return


    try: 
        host = validate_ip(args.host)
        validate_port_range(args.start,args.end)
    except (ValueError,TypeError) as error:
        print(f"Input error: {error}")
        return 

    print(f"Scanning {host} ports {args.start} - {args.end}...")

    begin = time.perf_counter()
    results = scan_ports(host,args.start,args.end,args.timeout)
    elapsed = time.perf_counter() - begin

    for result in results:
        print(f"{result.port:<8}{result.service} {result.banner}")

    if not results:
        print("No open ports found in this range") 

    print(f"Open ports found : {len(results)}")
    print(f"scan time: {elapsed:.2f} seconds")

    stamp = datetime.now().strftime("%Y%m%d_%H%M%S")
    filename = args.output or f"scan_{host}_{stamp}.csv"

    try:
        export_to_csv(results,filename)
        print(f"Results saved to {filename}")
    except OSError as e:
        print(f"Could not save the scan results: {e}")
    

if __name__ == "__main__":
    main()

