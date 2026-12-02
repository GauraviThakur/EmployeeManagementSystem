
"""Business logic for employee salary analytics."""

from decimal import Decimal

from app.models.employee import Employee
from app.repositories.employee import (
    get_average_salary,
    get_highest_paid_employee,
)


def get_salary_analytics() -> tuple[Employee | None, Decimal]:
    """Retrieve employee salary analytics.

    Returns:
        A tuple containing the highest-paid employee and the
        average salary. The employee will be None if no employees exist.
    """
    highest_paid_employee = get_highest_paid_employee()
    average_salary = get_average_salary()

    return highest_paid_employee, average_salary
