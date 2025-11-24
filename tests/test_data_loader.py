import pytest
import os

from src.data_loader import load_employees
from src.models import Employee


@pytest.fixture
def test_data_path():
    """Return path to test fixtures directory."""
    return os.path.join(os.path.dirname(__file__), 'fixtures')


class TestLoadEmployees:
    """Test cases for load_employees function."""

    def test_load_single_file(self, test_data_path):
        """Test loading employees from a single CSV file."""
        file_path = os.path.join(test_data_path, 'employees1.csv')
        employees = load_employees([file_path])

        assert len(employees) == 3
        assert all(isinstance(emp, Employee) for emp in employees)
        assert employees[0].name == "Alex Ivanov"
        assert employees[0].position == "Backend Developer"
        assert employees[0].performance == 4.8

    def test_load_multiple_files(self, test_data_path):
        """Test loading employees from multiple CSV files."""
        file_paths = [
            os.path.join(test_data_path, 'employees1.csv'),
            os.path.join(test_data_path, 'employees2.csv'),
        ]
        employees = load_employees(file_paths)

        assert len(employees) == 6
        assert all(isinstance(emp, Employee) for emp in employees)

    def test_load_nonexistent_file(self):
        """Test that FileNotFoundError is raised for nonexistent file."""
        with pytest.raises(FileNotFoundError):
            load_employees(['nonexistent_file.csv'])

    def test_load_multiple_files_with_missing_file(self, test_data_path):
        """Test that FileNotFoundError is raised when one of multiple files doesn't exist."""
        file_paths = [
            os.path.join(test_data_path, 'employees1.csv'),
            'nonexistent_file.csv',
        ]
        with pytest.raises(FileNotFoundError):
            load_employees(file_paths)

    def test_employee_data_types(self, test_data_path):
        """Test that loaded employee data has correct types."""
        file_path = os.path.join(test_data_path, 'employees1.csv')
        employees = load_employees([file_path])

        employee = employees[0]
        assert isinstance(employee.name, str)
        assert isinstance(employee.position, str)
        assert isinstance(employee.completed_tasks, int)
        assert isinstance(employee.performance, float)
        assert isinstance(employee.skills, str)
        assert isinstance(employee.team, str)
        assert isinstance(employee.experience_years, int)

    def test_load_employees_preserves_all_fields(self, test_data_path):
        """Test that all fields are correctly loaded."""
        file_path = os.path.join(test_data_path, 'employees1.csv')
        employees = load_employees([file_path])

        employee = employees[0]
        assert employee.name == "Alex Ivanov"
        assert employee.position == "Backend Developer"
        assert employee.completed_tasks == 45
        assert employee.performance == 4.8
        assert employee.skills == "Python, Django, PostgreSQL, Docker"
        assert employee.team == "API Team"
        assert employee.experience_years == 5

    def test_load_empty_file(self, tmp_path):
        """Test loading from empty CSV file."""
        empty_file = tmp_path / "empty.csv"
        empty_file.write_text("")

        with pytest.raises(ValueError):
            load_employees([str(empty_file)])

    def test_load_file_with_invalid_performance(self, tmp_path):
        """Test loading CSV with invalid performance value."""
        invalid_file = tmp_path / "invalid.csv"
        invalid_file.write_text(
            "name,position,completed_tasks,performance,skills,team,experience_years\n"
            "John,Backend,45,not_a_number,Python,Team,5\n"
        )

        with pytest.raises(ValueError):
            load_employees([str(invalid_file)])
