# Network Scanner

A command-line TCP port scanner written in Python. It scans a range of ports on an IPv4 address, reports which are open with their service names, and exports the results to CSV. 

## Features

- Scans a user defined port rnage using `socket.connect_ex()`
- Distinguiushes open, closed and filtered ports.
- Looks up service names (for exapmle 80 -> http).
- Validates the IP address and port range before scanning.
- Scans in parallel with a thread pool.
- Prints the scan execution time.
- Exports open ports (port,service,status,banner) to a timestamped CSV file.
- Includes pytest test for the validators.
- Identifies services by grabbing banners and parsing the HTTP `Server` header.

## Requirements

- Python 3.9 or newer 
- No third-party packages (pytest is needed only to run the tests)

## Usage 

```
python main.py HOST [-s START] [-e END] [-t TIMEOUT] [-o OUTPUT]
``` 

| Option | Meaning | Default |
| --------- | --------- | --------- |
| HOST | Target IPv4 address | required | 
|`-s` , `--start` | First Port | 1 |
|`-e` , `--end` | Last Port | 1024 |
|`-t` , `--timeout` | Seconds to wait per port | 3.0 | 
|`-o` , `--output` | CSV Filename | `scan_<host>_<timestamp>.csv` |
|`-d` , `--discover` | CIDR range to check for live hosts (instead of HOST) | none |  

Example:

```
python main.py 127.0.0.1 -s 7995 -e 8005
``` 

Output (with a local test server on port 8000)

```
Scanning 127.0.0.1 ports 7995-8005...
8000    unknown  SimpleHTTP/0.6 Python/3.14.6
Open ports found : 1
scan time : 3.06 seconds
Results saved to scan_127.0.0.1_<timestamp>.csv
``` 
## Project Structure

```
main.py          -   command-line interface, timing, CSV call 
validators.py    -   IP and port-range validation 
scanner.py       -   get_status, get_service_name, scan_ports 
models.py        -   ScanResult dataclass 
exporter.py      -   CSV exporter 
banner.py        -   grab_banner, parse_server_header
test_validators.py 
test_banner.py
``` 

## Design Choices

- **`connect()` over `connect_ex()`:** A closed port is an expected outcome of a scan, not an exception. `connect_ex()` return an error code instead of raising, which also lets the scanner tell closed ports (connectin refused) from filtered ones (timed out).

- **Separate Validation module:** `validators.py` raises `ValueError`, where bad input is detected, and `main()` catches it and decides how to show it. This keeps the validators reusable under any interface.

- **Timeout default of 3.0 seconds:** On Windows, a 1-second timeout made closed ports return `10035` (timed out) instead of the refusal code `10061`, so they were reported as filtered. At 3 seconds the result was correct. The timeout affects accuracy, not just speed, so it is configurable with `-t`.

- **Threads:** Each probe mostly waits on the network, so a thread pool overlaps the waits. An 11-port scan fell from about 20 seconds to about 2 seconds.

- **Open ports only:** This keeps output short but loses information. An empty results look the same whether all ports are closed or the host is unreachable. A future option could report closed and filtered counts.

- **Timestamped CSV Filenames:** Each scan writes a new file, so earlier results are never overwritten and scans can be compared later. `-o` lets the user choose a name.

- **Banner grabbing:** The services table only maps port numbers to conventional names, so a web server on port 8000 shows as `unknown`. After a port is found open, the scanner connects again and reads the service's response, then extracts the `Server` header. Port 8000 now reports `SimpleHTTP/0.6 Python3.14.6`.

- **Passive read, then active probe:** Some services (SSH,FTP) speaks first, while HTTP waits for the client. The scanner listens for 1 second, and if nothing arrives it sends a `HEAD` request. The short passive wait cut the scan of a small range from about 5 seconds to about 3.

- **Two-stage scan:** Stage 1 checks every port's status. Stage 2 grabs banners only for the open ports, so the banner timeouts are not paid on thousands of closed ports. Both stages use the thread pool.

- **Pure parser, separate from the network code:** `parse_server_header()` only works on text, so it can be unit tested without a live server. `grab_banner()` never raises and returns an empty sting on failure.

## Testing

```
pip install pytest
pytest 
``` 

## Limitations

- A banner is the what the service claims about itself. Administrators can change or remove it, so treat it as a hint, not proof.

- Only the HTTP `Server` header is parsed. Services that send other grettings (SSH, FTP) are captured but not parsed yet.

- Encrypted ports such as 443 need a TLS handshake before they respond, so they currently return no banner.

- Only open ports are reported, so an empty result can't tell "all closed" from "host unreachable".

- Host discovery probes a few common TCP ports, so it can miss hosts that answer slowly or drop all traffic to those ports.


## Legal Note

Only scan systems you own or have explicit permission to test. Unauthorized port scanning may be illegal. 