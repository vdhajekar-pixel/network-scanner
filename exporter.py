import csv
from models import ScanResult

def export_to_csv(results: list[ScanResult], filename:str) -> None:
    """Write scan results to a CSV file with a header row"""
    with open(filename,"w",newline="",encoding="utf-8") as file:
        writer = csv.writer(file)
        writer.writerow(["port","service","status","banner"])
        for result in results:
            writer.writerow([result.port,result.service,result.status,result.banner])
