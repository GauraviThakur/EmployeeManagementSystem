
"""Employee data model for the Employee Management System."""

from dataclasses import dataclass
from datetime import date
from decimal import Decimal


@dataclass(frozen=True)
class Employee:
    """Represent an employee record.

    Attributes:
        id: Unique database-generated employee ID.
        employee_code: Unique employee identification code.
        full_name: Employee's full name.
        email: Employee's email address.
        department: Department in which the employee works.
        designation: Employee's job title.
        salary: Employee's salary.
        joining_date: Date on which the employee joined.
    """

    id: int
    employee_code: str
    full_name: str
    email: str
    department: str
    designation: str
    salary: Decimal
    joining_date: date
