
"""Application configuration management."""

import os
from dataclasses import dataclass
from pathlib import Path

from dotenv import load_dotenv


PROJECT_ROOT = Path(__file__).resolve().parents[2]

load_dotenv(PROJECT_ROOT / ".env")


@dataclass(frozen=True)
class Settings:
    """Store and validate application configuration settings.

    Attributes:
        database_host: PostgreSQL server hostname.
        database_port: PostgreSQL server port.
        database_name: Name of the application database.
        database_user: Database username.
        database_password: Database password.

    Raises:
        ValueError: If required database settings are missing
            or the database port is outside the valid range.
    """

    database_host: str = os.getenv("DATABASE_HOST", "localhost")
    database_port: int = int(os.getenv("DATABASE_PORT", "5432"))
    database_name: str = os.getenv("DATABASE_NAME", "")
    database_user: str = os.getenv("DATABASE_USER", "")
    database_password: str = os.getenv("DATABASE_PASSWORD", "")

    def __post_init__(self) -> None:
        """Validate the database configuration after initialization.

        Raises:
            ValueError: If required settings are missing or invalid.
        """
        required_settings = {
            "DATABASE_NAME": self.database_name,
            "DATABASE_USER": self.database_user,
            "DATABASE_PASSWORD": self.database_password,
        }

        missing_settings = [
            name
            for name, value in required_settings.items()
            if not value.strip()
        ]

        if missing_settings:
            raise ValueError(
                "Missing required environment variables: "
                + ", ".join(missing_settings)
            )

        if not 1 <= self.database_port <= 65535:
            raise ValueError(
                "DATABASE_PORT must be between 1 and 65535."
            )


settings = Settings()
