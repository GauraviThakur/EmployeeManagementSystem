
"""Database connection management for the Employee Management System."""

from collections.abc import Generator
from typing import Any

import psycopg
from psycopg.rows import dict_row

from app.core.config import settings


def get_database_connection() -> Generator[
    psycopg.Connection[dict[str, Any]], None, None
]:
    """Provide a PostgreSQL database connection.

    Yields:
        An active PostgreSQL connection that returns rows as dictionaries.

    Raises:
        psycopg.OperationalError: If a connection to PostgreSQL cannot
            be established.
    """
    with psycopg.connect(
        host=settings.database_host,
        port=settings.database_port,
        dbname=settings.database_name,
        user=settings.database_user,
        password=settings.database_password,
        row_factory=dict_row,
    ) as connection:
        yield connection
