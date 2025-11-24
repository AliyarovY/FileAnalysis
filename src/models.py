from dataclasses import dataclass


@dataclass
class Employee:
    """Represents an employee with their performance data."""
    name: str
    position: str
    completed_tasks: int
    performance: float
    skills: str
    team: str
    experience_years: int
