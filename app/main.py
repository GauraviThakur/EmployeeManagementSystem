
"""Application entry point for the Employee Management System."""

from pathlib import Path

from fastapi import FastAPI
from fastapi.staticfiles import StaticFiles

from app.routers import pages


app = FastAPI(
    title="Employee Management System",
    description="A web application for employee salary analytics.",
    version="1.0.0",
)

STATIC_DIRECTORY = Path(__file__).resolve().parent / "static"

app.mount(
    "/static",
    StaticFiles(directory=str(STATIC_DIRECTORY)),
    name="static",
)

app.include_router(pages.router)
