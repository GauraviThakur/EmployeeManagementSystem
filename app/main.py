"""Application entry point for the Employee Management System."""

from fastapi import FastAPI

from app.routers import pages


app = FastAPI(
    title="Employee Management System",
    description="A web application for employee salary analytics.",
    version="1.0.0",
)

app.include_router(pages.router)