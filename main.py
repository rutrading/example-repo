"""
Main FastAPI application module.
"""

from fastapi import FastAPI

app = FastAPI()


@app.get("/")
def read_root():
    """Return a welcome message."""
    return {"message": "Hello, World!"}


@app.get("/health")
def health_check():
    """Return the health status of the API."""
    return {"status": "healthy"}


@app.get("/add/{a}/{b}")
def add_numbers(a: int, b: int):
    """
    Add two numbers together.

    Args:
        a: First integer.
        b: Second integer.

    Returns:
        JSON with the sum result.
    """
    return {"result": a + b}
