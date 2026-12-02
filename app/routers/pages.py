"""Page routes for the Employee Management System."""

from fastapi import APIRouter

router = APIRouter()


@router.get("/")
def home() -> dict[str, str]:
    """Display the Employee Management System homepage.

    Returns:
        A dictionary containing the homepage welcome message.
    """
    return {"message": "Welcome to the Employee Management System"}