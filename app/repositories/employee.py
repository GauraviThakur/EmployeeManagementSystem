
"""Database operations for employee records."""

from decimal import Decimal
from typing import Any

import psycopg

from app.database.connection import get_database_connection
from app.models.employee import Employee


def get_highest_paid_employee() -> Employee | None:
    """Retrieve the employee with the highest salary.

    Returns:
        The highest-paid employee, or None if no employees exist.

    Raises:
        psycopg.Error: If a database operation fails.
    """
    with get_database_connection() as connection:
        row: dict[str, Any] | None = connection.execute(
            """
            SELECT
                id,
                employee_code,
                full_name,
                email,
                department,
                designation,
                salary,
                joining_date
            FROM employees
            ORDER BY salary DESC, employee_code ASC
            LIMIT 1
            """
        ).fetchone()

    if row is None:
        return None

    return Employee(**row)


def get_average_salary() -> Decimal:
    """Calculate the average salary of all employees.

    Returns:
        The average employee salary. Returns Decimal('0') if the
        employees table is empty.

    Raises:
        psycopg.Error: If a database operation fails.
    """
    with get_database_connection() as connection:
        row: dict[str, Any] = connection.execute(
            """
            SELECT AVG(salary) AS average_salary
            FROM employees
            """
        ).fetchone()

    average_salary = row["average_salary"]

    if average_salary is None:
        return Decimal("0")

    return average_salary
