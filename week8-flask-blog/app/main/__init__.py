"""
This file creates the main blueprint.
"""

# Import Blueprint
from flask import Blueprint

# Create blueprint
main_bp = Blueprint(
    "main",
    __name__
)

# Import routes
from app.main import routes