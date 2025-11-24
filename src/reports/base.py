from abc import ABC, abstractmethod
from typing import List, Dict, Any

from src.models import Employee


class Report(ABC):
    """Base class for all reports."""

    def __init__(self, employees: List[Employee]):
        """
        Initialize report with employee data.

        Args:
            employees: List of Employee objects
        """
        self.employees = employees

    @abstractmethod
    def generate(self) -> List[Dict[str, Any]]:
        """
        Generate report data.

        Returns:
            List of dictionaries with report data
        """
        pass

    @abstractmethod
    def get_columns(self) -> List[str]:
        """
        Get column names for the report.

        Returns:
            List of column names
        """
        pass
