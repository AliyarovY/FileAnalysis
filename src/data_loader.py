import csv
from pathlib import Path
from typing import List

from src.models import Employee


def load_employees(file_paths: List[str]) -> List[Employee]:
    """
    Load employee data from multiple CSV files.

    Args:
        file_paths: List of paths to CSV files

    Returns:
        List of Employee objects

    Raises:
        FileNotFoundError: If any file doesn't exist
        ValueError: If any file format is invalid
    """
    employees = []

    for file_path in file_paths:
        path = Path(file_path)
        if not path.exists():
            raise FileNotFoundError(f"File not found: {file_path}")

        try:
            with open(path, newline='', encoding='utf-8') as f:
                reader = csv.DictReader(f)
                if reader.fieldnames is None:
                    raise ValueError(f"CSV file is empty: {file_path}")

                for row in reader:
                    employee = Employee(
                        name=row['name'],
                        position=row['position'],
                        completed_tasks=int(row['completed_tasks']),
                        performance=float(row['performance']),
                        skills=row['skills'],
                        team=row['team'],
                        experience_years=int(row['experience_years'])
                    )
                    employees.append(employee)
        except KeyError as e:
            raise ValueError(f"Missing required column {e} in file: {file_path}")
        except (ValueError, TypeError) as e:
            raise ValueError(f"Invalid data format in file {file_path}: {e}")

    return employees
