from typing import List, Dict, Any
from tabulate import tabulate


def print_report(report_data: List[Dict[str, Any]], columns: List[str], report_name: str) -> None:
    """
    Print report data as a table in the console.

    Args:
        report_data: List of dictionaries with report data
        columns: List of column names
        report_name: Name of the report to display
    """
    print(f"\n{report_name}")
    print("=" * 50)
    print(tabulate(report_data, headers="keys", tablefmt="grid"))
    print()
