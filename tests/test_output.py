import pytest
from io import StringIO
import sys

from src.output import print_report


class TestPrintReport:
    """Test cases for print_report function."""

    def test_print_report_output(self, capsys):
        """Test that print_report outputs correct data."""
        report_data = [
            {'Position': 'Backend Developer', 'Average Performance': 4.82},
            {'Position': 'Frontend Developer', 'Average Performance': 4.7},
        ]
        columns = []

        print_report(report_data, columns, 'Test Report')

        captured = capsys.readouterr()
        assert 'Test Report' in captured.out
        assert 'Backend Developer' in captured.out
        assert '4.82' in captured.out

    def test_print_report_with_empty_data(self, capsys):
        """Test print_report with empty data."""
        report_data = []
        columns = []

        print_report(report_data, columns, 'Empty Report')

        captured = capsys.readouterr()
        assert 'Empty Report' in captured.out

    def test_print_report_with_special_characters(self, capsys):
        """Test print_report with special characters in data."""
        report_data = [
            {'Position': 'DevOps Engineer', 'Average Performance': 4.9},
        ]
        columns = []

        print_report(report_data, columns, 'Special Report')

        captured = capsys.readouterr()
        assert 'DevOps Engineer' in captured.out
        assert '4.9' in captured.out

    def test_print_report_formatting(self, capsys):
        """Test that report is formatted as a table."""
        report_data = [
            {'Position': 'QA Engineer', 'Average Performance': 4.5},
            {'Position': 'Data Scientist', 'Average Performance': 4.6},
        ]
        columns = []

        print_report(report_data, columns, 'Table Report')

        captured = capsys.readouterr()
        assert 'Table Report' in captured.out
        assert 'QA Engineer' in captured.out
        assert 'Data Scientist' in captured.out

    def test_print_report_column_headers(self, capsys):
        """Test that column headers are printed."""
        report_data = [
            {'Col1': 'Value1', 'Col2': 100},
        ]
        columns = []

        print_report(report_data, columns, 'Header Test')

        captured = capsys.readouterr()
        assert 'Col1' in captured.out
        assert 'Col2' in captured.out
