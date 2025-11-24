#!/usr/bin/env python3

import argparse
import sys

from src.data_loader import load_employees
from src.reports.performance import PerformanceReport
from src.output import print_report


AVAILABLE_REPORTS = {
    'performance': PerformanceReport,
}


def main():
    """Main entry point for the script."""
    parser = argparse.ArgumentParser(
        description='Generate reports from employee data CSV files',
        prog='python main.py'
    )
    parser.add_argument(
        '--files',
        nargs='+',
        required=True,
        help='Paths to CSV files with employee data'
    )
    parser.add_argument(
        '--report',
        required=True,
        choices=list(AVAILABLE_REPORTS.keys()),
        help='Type of report to generate'
    )

    try:
        args = parser.parse_args()
    except SystemExit:
        sys.exit(1)

    try:
        employees = load_employees(args.files)

        if not employees:
            print("Error: No employee data found in the provided files.", file=sys.stderr)
            sys.exit(1)

        report_class = AVAILABLE_REPORTS[args.report]
        report = report_class(employees)
        report_data = report.generate()

        print_report(report_data, report.get_columns(), f"{args.report.capitalize()} Report")

    except FileNotFoundError as e:
        print(f"Error: {e}", file=sys.stderr)
        sys.exit(1)
    except ValueError as e:
        print(f"Error: {e}", file=sys.stderr)
        sys.exit(1)


if __name__ == '__main__':
    main()
