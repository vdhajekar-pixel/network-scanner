from dataclasses import dataclass

@dataclass
class ScanResult:
    port:int
    service:str
    status:str
    banner:str = ""