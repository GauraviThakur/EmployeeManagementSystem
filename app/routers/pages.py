
"""Page routes for the Employee Management System."""

from pathlib import Path

from fastapi import APIRouter, Request
from fastapi.templating import Jinja2Templates

from app.services.employee import get_salary_analytics


router = APIRouter()

TEMPLATE_DIRECTORY = Path(__file__).resolve().parents[1] / "templates"

templates = Jinja2Templates(directory=str(TEMPLATE_DIRECTORY))


@router.get("/")
def home(request: Request):
    """Display the Employee Management System homepage.

    Args:
        request: The incoming HTTP request.

    Returns:
        An HTML response containing the homepage.
    """
    return templates.TemplateResponse(
        request=request,
        name="home.html",
        context={},
    )


@router.get("/salary")
def salary_analytics(request: Request):
    """Display employee salary analytics.

    Args:
        request: The incoming HTTP request.

    Returns:
        An HTML response containing salary analytics.
    """
    highest_paid_employee, average_salary = get_salary_analytics()

    return templates.TemplateResponse(
        request=request,
        name="salary.html",
        context={
            "highest_paid_employee": highest_paid_employee,
            "average_salary": average_salary,
        },
    )
