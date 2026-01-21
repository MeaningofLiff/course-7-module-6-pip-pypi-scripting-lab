from datetime import datetime
from typing import List


def generate_log(log_data: List[str]) -> str:
    """
    Creates a log file named log_YYYYMMDD.txt and writes each
    entry in log_data on its own line.
    """
    if log_data is None:
        raise ValueError("log_data cannot be None")

    if not isinstance(log_data, list):
        raise ValueError("log_data must be a list")

    filename = f"log_{datetime.now().strftime('%Y%m%d')}.txt"

    with open(filename, "w", encoding="utf-8") as file:
        for entry in log_data:
            file.write(f"{entry}\n")

    print(f"Log written to {filename}")
    return filename
 