import socket

def grab_banner(host:str,port:int,timeout:float = 3.0) -> str:
    try:
        with socket.socket(socket.AF_INET,socket.SOCK_STREAM) as sock:
            sock.settimeout(timeout)
            sock.connect((host,port))

            sock.settimeout(1.0)
            try:
                data = sock.recv(1024)
            except socket.timeout:
                sock.settimeout(timeout)
                sock.sendall(b"HEAD / HTTP/1.0\r\n\r\n")
                data = sock.recv(1024)
            return data.decode("utf-8",errors="rplace").strip()
    except OSError:
        return ""

def parse_server_header(response:str) -> str:
    """Return the server header value, or '' if absent"""
    for line in response.splitlines():
        if line.lower().startswith("server:"):
            return line.split(":",1)[1].strip()

    return ""