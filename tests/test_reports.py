import pytest
import os

from src.models import Employee
from src.reports.performance import PerformanceReport
from src.data_loader import load_employees


@pytest.fixture
def sample_employees():
    """Create sample employees for testing."""
    return [
        Employee(
            name="Alex",
            position="Backend Developer",
            completed_tasks=45,
            performance=4.8,
            skills="Python, Django",
            team="API Team",
            experience_years=5
        ),
        Employee(
            name="Maria",
            position="Frontend Developer",
            completed_tasks=38,
            performance=4.7,
            skills="React, TypeScript",
            team="Web Team",
            experience_years=4
        ),
        Employee(
            name="David",
            position="Backend Developer",
            completed_tasks=48,
            performance=4.85,
            skills="Python, FastAPI",
            team="API Team",
            experience_years=6
        ),
        Employee(
            name="Anna",
            position="DevOps Engineer",
            completed_tasks=52,
            performance=4.9,
            skills="AWS, Kubernetes",
            team="Infrastructure Team",
            experience_years=6
        ),
    ]


class TestPerformanceReport:
    """Test cases for PerformanceReport class."""

    def test_performance_report_generation(self, sample_employees):
        """Test that performance report is generated correctly."""
        report = PerformanceReport(sample_employees)
        report_data = report.generate()

        assert len(report_data) == 3  # Three different positions
        assert all('Position' in row and 'Average Performance' in row for row in report_data)

    def test_performance_report_calculates_average(self, sample_employees):
        """Test that average performance is calculated correctly."""
        report = PerformanceReport(sample_employees)
        report_data = report.generate()

        backend_report = next((row for row in report_data if row['Position'] == 'Backend Developer'), None)
        assert backend_report is not None
        expected_avg = round((4.8 + 4.85) / 2, 2)
        assert backend_report['Average Performance'] == expected_avg

    def test_performance_report_sorting(self, sample_employees):
        """Test that report is sorted by performance in descending order."""
        report = PerformanceReport(sample_employees)
        report_data = report.generate()

        performances = [row['Average Performance'] for row in report_data]
        assert performances == sorted(performances, reverse=True)

    def test_performance_report_columns(self, sample_employees):
        """Test that correct columns are returned."""
        report = PerformanceReport(sample_employees)
        columns = report.get_columns()

        assert columns == ['Position', 'Average Performance']

    def test_performance_report_with_single_employee_per_position(self):
        """Test performance report with single employee per position."""
        employees = [
            Employee(
                name="Alice",
                position="QA Engineer",
                completed_tasks=30,
                performance=4.5,
                skills="Testing",
                team="QA Team",
                experience_years=3
            ),
            Employee(
                name="Bob",
                position="DevOps Engineer",
                completed_tasks=40,
                performance=4.7,
                skills="Docker, K8s",
                team="Infrastructure Team",
                experience_years=5
            ),
        ]

        report = PerformanceReport(employees)
        report_data = report.generate()

        assert len(report_data) == 2
        qa_report = next((row for row in report_data if row['Position'] == 'QA Engineer'), None)
        assert qa_report['Average Performance'] == 4.5

    def test_performance_report_with_real_data(self):
        """Test performance report with real CSV data."""
        test_data_path = os.path.join(os.path.dirname(__file__), 'fixtures')
        file_paths = [
            os.path.join(test_data_path, 'employees1.csv'),
            os.path.join(test_data_path, 'employees2.csv'),
        ]
        employees = load_employees(file_paths)
        report = PerformanceReport(employees)
        report_data = report.generate()

        assert len(report_data) > 0
        assert all('Position' in row and 'Average Performance' in row for row in report_data)

    def test_performance_report_rounding(self, sample_employees):
        """Test that average performance is properly rounded to 2 decimal places."""
        report = PerformanceReport(sample_employees)
        report_data = report.generate()

        for row in report_data:
            performance = row['Average Performance']
            assert isinstance(performance, float)
            assert len(str(performance).split('.')[-1]) <= 2

    def test_empty_employees_list(self):
        """Test performance report with empty employees list."""
        report = PerformanceReport([])
        report_data = report.generate()

        assert len(report_data) == 0


class TestReportBase:
    """Test cases for Report base class."""

    def test_report_initialization(self, sample_employees):
        """Test that Report is initialized with employees."""
        report = PerformanceReport(sample_employees)
        assert report.employees == sample_employees
        assert len(report.employees) == 4
