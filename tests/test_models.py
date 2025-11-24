import pytest

from src.models import Employee


class TestEmployee:
    """Test cases for Employee model."""

    def test_employee_creation(self):
        """Test creating an Employee instance."""
        employee = Employee(
            name="John Doe",
            position="Backend Developer",
            completed_tasks=45,
            performance=4.8,
            skills="Python, Django",
            team="API Team",
            experience_years=5
        )

        assert employee.name == "John Doe"
        assert employee.position == "Backend Developer"
        assert employee.completed_tasks == 45
        assert employee.performance == 4.8
        assert employee.skills == "Python, Django"
        assert employee.team == "API Team"
        assert employee.experience_years == 5

    def test_employee_with_different_types(self):
        """Test that Employee accepts correct data types."""
        employee = Employee(
            name="Alice",
            position="QA Engineer",
            completed_tasks=30,
            performance=4.5,
            skills="Testing",
            team="QA Team",
            experience_years=3
        )

        assert isinstance(employee.name, str)
        assert isinstance(employee.position, str)
        assert isinstance(employee.completed_tasks, int)
        assert isinstance(employee.performance, float)
        assert isinstance(employee.experience_years, int)
