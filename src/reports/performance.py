from typing import List, Dict, Any
from collections import defaultdict

from src.reports.base import Report


class PerformanceReport(Report):
    """Generate performance report showing average performance by position."""

    def generate(self) -> List[Dict[str, Any]]:
        """
        Generate performance report data.

        Returns:
            List of dictionaries with position and average performance,
            sorted by performance in descending order
        """
        performance_by_position = defaultdict(list)

        for employee in self.employees:
            performance_by_position[employee.position].append(employee.performance)

        report_data = []
        for position, performances in performance_by_position.items():
            avg_performance = sum(performances) / len(performances)
            report_data.append({
                'Position': position,
                'Average Performance': round(avg_performance, 2)
            })

        report_data.sort(key=lambda x: x['Average Performance'], reverse=True)

        return report_data

    def get_columns(self) -> List[str]:
        """Get column names for the performance report."""
        return ['Position', 'Average Performance']
