"""Vercel and ASGI entrypoint exposing the FastAPI application."""

from src.api import app

__all__ = ["app"]
