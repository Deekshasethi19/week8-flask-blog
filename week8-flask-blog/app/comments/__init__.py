"""
This file creates the Comments Blueprint.
"""

from flask import Blueprint

# Create blueprint
comments_bp = Blueprint(
    "comments",
    __name__
)

# Import routes
from app.comments import routes