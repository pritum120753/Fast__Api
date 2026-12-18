"""Backward-compatible entry point: `uvicorn main:api --reload`."""

from app.main import api

__all__ = ["api"]
